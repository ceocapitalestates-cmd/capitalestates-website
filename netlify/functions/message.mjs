// POST /api/message { text } → sends the client's or agent's message into GHL:
// a contact note plus the website webhook (formType "portalMessage") so the workflow can alert the owner.
import { handle, json, ghl, readSession, addNote, toWorkflow, HttpError } from "../lib/ghl.mjs";

export default handle(async (req) => {
  if (req.method !== "POST") throw new HttpError(405, "Method not allowed");
  const s = readSession(req);
  const { text } = await req.json().catch(() => ({}));
  const msg = String(text || "").trim().slice(0, 2000);
  if (msg.length < 2) throw new HttpError(400, "Write a message first.");
  const r = await ghl(`/contacts/${s.cid}`); const c = r.contact || r;
  await addNote(s.cid, `Portal message from ${s.role}:\n${msg}`);
  await toWorkflow({ formType: "portalMessage", portalRole: s.role, contactId: s.cid, firstName: c.firstName || "", lastName: c.lastName || "",
    email: c.email || s.email, phone: c.phone || "", message: msg, summary: `formType: portalMessage\nrole: ${s.role}\nmessage: ${msg}` });
  return json({ ok: true });
});
export const config = { path: "/api/message" };
