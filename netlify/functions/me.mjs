// GET /api/me → everything the signed-in client or agent sees, read live from GoHighLevel.
import { handle, json, ghl, readSession, locationId, mortgagePipeline, mapStage, STEPS, customFieldMap, cf,
  fmtMoney, fmtDate, fmtDateTime, normEmail, norm } from "../lib/ghl.mjs";

const UNITED1 = "https://united1mortgage.my1003app.com/register";
const strip = (h) => String(h || "").replace(/<style[\s\S]*?<\/style>/gi, "").replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/\s+/g, " ").trim();
const short = (c) => {                     // agents see first name + last initial only
  const parts = String(c.name || [c.firstName, c.lastName].filter(Boolean).join(" ")).trim().split(/\s+/).filter(Boolean);
  if (!parts.length) return "Client";
  return parts.length > 1 ? `${parts[0]} ${parts[parts.length - 1][0]}.` : parts[0];
};

async function teamMember(userId) {
  if (!userId) return null;
  try { const u = await ghl(`/users/${userId}`); return { name: [u.firstName, u.lastName].filter(Boolean).join(" ") || u.name, email: u.email, phone: u.phone }; }
  catch { return null; }
}

async function latestMessage(contactId) {
  try {
    const s = await ghl("/conversations/search", { query: { locationId: locationId(), contactId, limit: 1 } });
    const conv = (s.conversations || [])[0]; if (!conv) return null;
    const m = await ghl(`/conversations/${conv.id}/messages`, { query: { limit: 10 } });
    const list = (m.messages && (m.messages.messages || m.messages)) || [];
    const fromTeam = list.find((x) => x.direction === "outbound" && !/sign-in code/i.test(x.subject || "") && (x.body || x.message || x.html));
    if (!fromTeam) return null;
    return { text: strip(fromTeam.body || fromTeam.message || fromTeam.html).slice(0, 400), at: fmtDateTime(fromTeam.dateAdded) };
  } catch { return null; }
}

async function appointments(contactId) {
  try {
    const d = await ghl(`/contacts/${contactId}/appointments`);
    return (d.events || d.appointments || [])
      .filter((e) => new Date(e.startTime) > new Date() && !/cancel/i.test(e.appointmentStatus || e.status || ""))
      .sort((a, b) => new Date(a.startTime) - new Date(b.startTime)).slice(0, 3)
      .map((e) => ({ title: e.title || "Appointment", at: fmtDateTime(e.startTime) }));
  } catch { return []; }
}

function parseTasks(text) {
  return String(text || "").split(/\r?\n/).map((l) => l.trim()).filter(Boolean).slice(0, 12).map((l) => {
    const done = /^\[(x|✓)\]/i.test(l);
    const t = l.replace(/^\[( |x|✓)?\]\s*/i, "");
    const [label, due] = t.split("|").map((s) => s.trim());
    return { label, due: due || "", done };
  });
}

async function clientView(s) {
  const [contactRes, pipe, map] = await Promise.all([ghl(`/contacts/${s.cid}`), mortgagePipeline(), customFieldMap()]);
  const c = contactRes.contact || contactRes;
  const o = await ghl("/opportunities/search", { query: { location_id: locationId(), contact_id: s.cid, pipeline_id: pipe.id, limit: 20 } });
  const opps = (o.opportunities || []).sort((a, b) => new Date(b.updatedAt || b.createdAt) - new Date(a.updatedAt || a.createdAt));
  const opp = opps.find((x) => x.status === "open") || opps[0] || null;

  let loan = null;
  if (opp) {
    const stageName = pipe.stages[opp.pipelineStageId] || "";
    const m = mapStage(stageName);
    const onHold = opp.status === "lost" || opp.status === "abandoned";
    const closed = opp.status === "won";
    loan = {
      name: opp.name, step: closed ? STEPS.length : m.step, steps: STEPS, status: closed ? "Closed" : onHold ? "On hold" : "On track",
      message: closed ? "Congratulations, your loan has closed!" : onHold ? "Your file is on hold. Contact your loan officer to pick back up." : m.message,
      amount: fmtMoney(opp.monetaryValue), type: cf(opp, map, "loan type") || "", property: cf(opp, map, "property address") || "",
      targetClose: fmtDate(cf(opp, map, "target close date")),
      tasks: parseTasks(cf(opp, map, "client tasks"))
    };
  }
  const [appts, msg, lo] = await Promise.all([appointments(s.cid), latestMessage(s.cid), teamMember((opp && opp.assignedTo) || c.assignedTo)]);
  return { role: "client", firstName: c.firstName || "", loan, appointments: appts, message: msg, team: lo ? [{ role: "Loan officer", ...lo }] : [], applyUrl: UNITED1 };
}

async function agentView(s) {
  const [pipe, map, contactRes] = await Promise.all([mortgagePipeline(), customFieldMap(), ghl(`/contacts/${s.cid}`)]);
  const me = contactRes.contact || contactRes;
  const email = normEmail(s.email || me.email);
  const all = []; let startAfter, startAfterId;
  for (let page = 0; page < 6; page++) {                       // up to 600 files
    const d = await ghl("/opportunities/search", { query: { location_id: locationId(), pipeline_id: pipe.id, limit: 100, startAfter, startAfterId } });
    all.push(...(d.opportunities || []));
    if (!d.meta || !d.meta.startAfterId || (d.opportunities || []).length < 100) break;
    startAfter = d.meta.startAfter; startAfterId = d.meta.startAfterId;
  }
  const shared = all.filter((o) => normEmail(cf(o, map, "referring agent email")) === email &&
    /^(y|yes|true|1)$/i.test(String(cf(o, map, "share status with agent") || "").trim()) && o.status !== "lost" && o.status !== "abandoned");

  const columns = { "New referral": [], "Pre-approved": [], "Under contract": [], "Closing": [] };
  const closings = [], alerts = [];
  for (const o of shared) {
    const stageName = pipe.stages[o.pipelineStageId] || "";
    const m = mapStage(stageName); const who = short(o.contact || {});
    const status = o.status === "won" ? "Closed" : STEPS[m.step];
    columns[o.status === "won" ? "Closing" : m.column].push({ who, status });
    const tc = cf(o, map, "target close date");
    if (m.column === "Closing" && tc) closings.push({ who, date: fmtDate(tc), t: new Date(tc).getTime() || 0 });
    const changed = new Date(o.lastStageChangeAt || o.updatedAt || 0);
    if (Date.now() - changed < 7 * 864e5) alerts.push({ text: `${who}: ${status}`, when: fmtDate(changed), t: changed.getTime() });
  }
  closings.sort((a, b) => a.t - b.t); alerts.sort((a, b) => b.t - a.t);
  return { role: "agent", firstName: me.firstName || "", columns, closings: closings.slice(0, 5), alerts: alerts.slice(0, 6), count: shared.length };
}

export default handle(async (req) => {
  const s = readSession(req);
  return json(s.role === "agent" ? await agentView(s) : await clientView(s));
});

export const config = { path: "/api/me" };
