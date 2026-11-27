// Shared helpers for the Capital Estates portal functions.
// Talks to GoHighLevel API v2 with the Private Integration token stored in Netlify
// (Keys and secrets: GHL_PRIVATE_TOKEN, GHL_LOCATION_ID). Nothing here runs in the browser.
import crypto from "node:crypto";

export const API = "https://services.leadconnectorhq.com";
export const VERSION = "2021-07-28";
export const PIPELINE_NAME = process.env.PORTAL_PIPELINE_NAME || "Mortgage ONLY";
export const WEBHOOK_URL = process.env.PORTAL_WEBHOOK_URL ||
  "https://services.leadconnectorhq.com/hooks/vrxUXCtGWrYnm26UlvR8/webhook-trigger/3RQr82BocwCiSjayjmwx";
export const AGENT_TAG = process.env.PORTAL_AGENT_TAG || "agent-approved";

const env = (k) => {
  const v = (typeof Netlify !== "undefined" && Netlify.env && Netlify.env.get(k)) || process.env[k];
  if (!v) throw new HttpError(500, `Server setting ${k} is missing.`);
  return v;
};
export const locationId = () => env("GHL_LOCATION_ID");

export class HttpError extends Error {
  constructor(status, message) { super(message); this.status = status; }
}

export async function ghl(path, { method = "GET", query, body } = {}) {
  const url = new URL(API + path);
  if (query) Object.entries(query).forEach(([k, v]) => v !== undefined && v !== null && v !== "" && url.searchParams.set(k, v));
  const r = await fetch(url, {
    method,
    headers: {
      Authorization: `Bearer ${env("GHL_PRIVATE_TOKEN")}`,
      Version: VERSION,
      Accept: "application/json",
      ...(body ? { "Content-Type": "application/json" } : {})
    },
    body: body ? JSON.stringify(body) : undefined
  });
  const text = await r.text();
  let data; try { data = text ? JSON.parse(text) : {}; } catch { data = { raw: text }; }
  if (!r.ok) {
    const err = new HttpError(r.status === 401 || r.status === 403 ? 502 : r.status, `GoHighLevel ${method} ${path} failed (${r.status})`);
    err.detail = data; throw err;
  }
  return data;
}

/* ---------- JSON responses ---------- */
export const json = (data, status = 200, headers = {}) =>
  new Response(JSON.stringify(data), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...headers } });

export function handle(fn) {
  return async (req, ctx) => {
    try { return await fn(req, ctx); }
    catch (e) {
      const status = e.status || 500;
      console.error("[portal]", e.message, e.detail ? JSON.stringify(e.detail).slice(0, 500) : "");
      return json({ error: status >= 500 ? "Something went wrong. Please try again or call (571) 582-5005." : e.message }, status);
    }
  };
}

/* ---------- sessions: signed, httpOnly cookie ---------- */
const COOKIE = "ce_portal";
const SESSION_HOURS = 12;
const key = () => crypto.createHash("sha256").update("ce-portal-session:" + env("GHL_PRIVATE_TOKEN")).digest();
const b64 = (b) => Buffer.from(b).toString("base64url");

export function makeSession(payload) {
  const body = b64(JSON.stringify({ ...payload, exp: Date.now() + SESSION_HOURS * 3600e3 }));
  const sig = b64(crypto.createHmac("sha256", key()).update(body).digest());
  return `${COOKIE}=${body}.${sig}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${SESSION_HOURS * 3600}`;
}
export const clearSession = () => `${COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`;

export function readSession(req) {
  const m = (req.headers.get("cookie") || "").match(new RegExp(`(?:^|; )${COOKIE}=([^;]+)`));
  if (!m) throw new HttpError(401, "Please sign in.");
  const [body, sig] = m[1].split(".");
  const good = b64(crypto.createHmac("sha256", key()).update(body || "").digest());
  if (!sig || sig.length !== good.length || !crypto.timingSafeEqual(Buffer.from(sig), Buffer.from(good))) throw new HttpError(401, "Please sign in.");
  const s = JSON.parse(Buffer.from(body, "base64url").toString());
  if (!s.exp || s.exp < Date.now()) throw new HttpError(401, "Your session ended. Please sign in again.");
  return s;
}

/* ---------- small utilities ---------- */
export const hash = (s) => crypto.createHash("sha256").update(String(s)).digest("hex");
export const code6 = () => String(crypto.randomInt(0, 1e6)).padStart(6, "0");
export const normEmail = (e) => String(e || "").trim().toLowerCase();
export const norm = (s) => String(s || "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();

export async function findContactByEmail(email) {
  const d = await ghl("/contacts/search/duplicate", { query: { locationId: locationId(), email } });
  return d.contact || null;
}

/* ---------- who may use the portal ---------- */
// Agents: tagged agent-approved. Clients: tagged client-portal, or have a deal in the mortgage pipeline.
export async function portalAccess(email) {
  const contact = await findContactByEmail(email);
  if (!contact) return null;
  const tags = (contact.tags || []).map((t) => String(t).toLowerCase());
  if (tags.includes(AGENT_TAG)) return { contact, role: "agent" };
  if (tags.includes("client-portal")) return { contact, role: "client" };
  const p = await mortgagePipeline();
  const o = await ghl("/opportunities/search", { query: { location_id: locationId(), contact_id: contact.id, pipeline_id: p.id, limit: 1 } });
  return (o.opportunities || []).length ? { contact, role: "client" } : null;
}

/* ---------- passwords (scrypt, salted; only the hash is stored) ---------- */
export function passwordProblem(pw) {
  pw = String(pw || "");
  if (pw.length < 8) return "Use at least 8 characters.";
  if (pw.length > 200) return "That password is too long.";
  if (!/[a-z]/i.test(pw) || !/[0-9]/.test(pw)) return "Use at least one letter and one number.";
  return "";
}
export function hashPassword(pw) {
  const salt = crypto.randomBytes(16);
  const h = crypto.scryptSync(String(pw), salt, 64, { N: 16384, r: 8, p: 1 });
  return `scrypt$${salt.toString("base64")}$${h.toString("base64")}`;
}
export function checkPassword(pw, stored) {
  const [alg, salt, h] = String(stored || "").split("$");
  if (alg !== "scrypt" || !salt || !h) return false;
  const want = Buffer.from(h, "base64");
  const got = crypto.scryptSync(String(pw), Buffer.from(salt, "base64"), want.length, { N: 16384, r: 8, p: 1 });
  return crypto.timingSafeEqual(got, want);
}

/* ---------- sign-in tracking in GHL: note, tag and "Last Portal Visit" (if that field exists) ---------- */
export async function trackSignIn(contactId, role, how) {
  const when = new Date().toISOString();
  await addNote(contactId, `Portal: ${how} as ${role} (${when}).`);
  await addTags(contactId, ["portal-active"]);
  try {
    const map = await customFieldMap();
    const id = map["key:last portal visit"] || map["name:last portal visit"];
    if (id) await ghl(`/contacts/${contactId}`, { method: "PUT", body: { customFields: [{ id, field_value: when.slice(0, 10) }] } });
  } catch (e) { console.warn("last visit", e.message); }
}

export async function addNote(contactId, body) {
  try { await ghl(`/contacts/${contactId}/notes`, { method: "POST", body: { body } }); } catch (e) { console.warn("note failed", e.message); }
}
export async function addTags(contactId, tags) {
  try { await ghl(`/contacts/${contactId}/tags`, { method: "POST", body: { tags } }); } catch (e) { console.warn("tag failed", e.message); }
}

// Send an event to the website webhook so the existing GHL workflow can route it.
export async function toWorkflow(payload) {
  try {
    await fetch(WEBHOOK_URL, { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ...payload, submittedAt: new Date().toISOString(), source: "portal" }) });
  } catch (e) { console.warn("webhook failed", e.message); }
}

/* ---------- custom fields: id <-> key ---------- */
let cfCache = null;
export async function customFieldMap() {
  if (cfCache) return cfCache;
  const map = {};
  for (const model of ["contact", "opportunity"]) {
    try {
      const d = await ghl(`/locations/${locationId()}/customFields`, { query: { model } });
      (d.customFields || []).forEach((f) => {
        const k = norm((f.fieldKey || f.name || "").replace(/^(contact|opportunity)\./, ""));
        map[f.id] = k; map["name:" + norm(f.name)] = f.id; map["key:" + k] = f.id;
      });
    } catch (e) { console.warn("customFields", model, e.message); }
  }
  return (cfCache = map);
}
// Read a custom field value by key (e.g. "loan type") from an object's customFields array.
export function cf(obj, map, wanted) {
  const arr = obj && (obj.customFields || obj.customField) || [];
  const w = norm(wanted);
  for (const f of arr) {
    const k = map[f.id] || norm(f.key || f.fieldKey || "");
    if (k === w || k === w.replace(/ /g, "_") || k.replace(/ /g, "") === w.replace(/ /g, "")) {
      const v = f.value ?? f.fieldValue ?? f.field_value ?? f.fieldValueString ?? f.fieldValueArray ?? f.fieldValueDate;
      return Array.isArray(v) ? v.join(", ") : v;
    }
  }
  return undefined;
}

/* ---------- pipeline + stage mapping ---------- */
// Client step bar (6 steps) and agent board columns, matched by stage NAME so typos/renames are tolerated.
export const STEPS = ["Getting started", "Documents", "Pre-approval", "Processing", "Underwriting", "Closing"];
const RULES = [
  // [step index, agent column, keywords]
  [0, "New referral", ["new mortgage", "attempted contact", "contacted", "intake", "application started", "new lead"]],
  [1, "New referral", ["documents requested", "documents partially", "documents complete", "documents"]],
  [2, "Pre-approved", ["lo review", "pre approval in progress", "pre approved", "property identified", "pre approval"]],
  [3, "Under contract", ["under contract", "initial disclosures", "disclosure signed", "processing", "appraisal"]],
  [4, "Under contract", ["submit underwriting", "sumbit underwriting", "underwriting", "conditional approval", "conditions submitted"]],
  [5, "Closing", ["clear to close", "closing disclosure", "closing scheduled", "closed", "funded", "post closing"]]
];
const MESSAGES = [
  "We're getting your file started. Your loan officer will reach out about next steps.",
  "We're collecting your documents. Upload anything requested in your secure application.",
  "Your loan officer is reviewing your file for pre-approval.",
  "Your loan is in processing: disclosures, appraisal and file review.",
  "Your file is with underwriting. We'll let you know if anything else is needed.",
  "You're in the closing stretch. We'll confirm your closing details with you."
];
export function mapStage(stageName) {
  const n = norm(stageName);
  for (const [i, col, kws] of RULES) if (kws.some((k) => n.includes(k))) return { step: i, column: col, message: MESSAGES[i] };
  return { step: 0, column: "New referral", message: MESSAGES[0] };
}

let pipeCache = null;
export async function mortgagePipeline() {
  if (pipeCache) return pipeCache;
  const d = await ghl("/opportunities/pipelines", { query: { locationId: locationId() } });
  const list = d.pipelines || [];
  const p = list.find((x) => norm(x.name) === norm(PIPELINE_NAME)) || list.find((x) => norm(x.name).includes("mortgage"));
  if (!p) throw new HttpError(500, `Pipeline "${PIPELINE_NAME}" not found.`);
  const stages = {}; (p.stages || []).forEach((s) => (stages[s.id] = s.name));
  return (pipeCache = { id: p.id, name: p.name, stages });
}

export const fmtMoney = (n) => (n || n === 0) && !isNaN(n) ? "$" + Math.round(Number(n)).toLocaleString("en-US") : "";
export const fmtDate = (d) => { if (!d) return ""; const t = new Date(d); return isNaN(t) ? String(d) : t.toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric", timeZone: "America/New_York" }); };
export const fmtDateTime = (d) => { if (!d) return ""; const t = new Date(d); return isNaN(t) ? String(d) : t.toLocaleString("en-US", { weekday: "short", month: "short", day: "numeric", hour: "numeric", minute: "2-digit", timeZone: "America/New_York" }); };
