// POST /api/auth/verify  { email, code }  → sets the signed session cookie and logs the visit in GHL.
import { getStore } from "@netlify/blobs";
import { handle, json, ghl, normEmail, hash, makeSession, addNote, addTags, customFieldMap, HttpError } from "../lib/ghl.mjs";

export default handle(async (req) => {
  if (req.method !== "POST") throw new HttpError(405, "Method not allowed");
  const { email: raw, code } = await req.json().catch(() => ({}));
  const email = normEmail(raw);
  const store = getStore("portal-codes");
  const rec = await store.get(hash(email), { type: "json" });
  const bad = () => new HttpError(400, "That code isn't right or has expired. Request a new one.");
  if (!rec || rec.exp < Date.now() || rec.tries >= 5) { if (rec) await store.delete(hash(email)); throw bad(); }
  if (hash(String(code || "").trim() + email) !== rec.code) { rec.tries++; await store.setJSON(hash(email), rec); throw bad(); }
  await store.delete(hash(email));

  // Tracking in GHL: note, tag and "Last Portal Visit" (if that custom field exists).
  const when = new Date().toISOString();
  await addNote(rec.contactId, `Portal: signed in as ${rec.role} (${when}).`);
  await addTags(rec.contactId, ["portal-active"]);
  try {
    const map = await customFieldMap();
    const id = map["key:last portal visit"] || map["name:last portal visit"];
    if (id) await ghl(`/contacts/${rec.contactId}`, { method: "PUT", body: { customFields: [{ id, field_value: when.slice(0, 10) }] } });
  } catch (e) { console.warn("last visit", e.message); }

  return json({ ok: true, role: rec.role }, 200, { "Set-Cookie": makeSession({ cid: rec.contactId, role: rec.role, email }) });
});

export const config = { path: "/api/auth/verify" };
