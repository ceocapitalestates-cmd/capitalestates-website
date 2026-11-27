// POST /api/auth/request  { email }  → emails a 6-digit sign-in code through GoHighLevel.
// Always answers the same way, so nobody can use it to discover who is a client.
import { getStore } from "@netlify/blobs";
import { handle, json, ghl, findContactByEmail, normEmail, code6, hash, addNote, AGENT_TAG, mortgagePipeline, locationId, HttpError } from "../lib/ghl.mjs";

const SAME = { ok: true, message: "If that email has portal access, a sign-in code is on its way." };

export default handle(async (req) => {
  if (req.method !== "POST") throw new HttpError(405, "Method not allowed");
  const { email: raw } = await req.json().catch(() => ({}));
  const email = normEmail(raw);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) throw new HttpError(400, "Enter a valid email address.");

  const store = getStore("portal-codes");
  const prev = await store.get(hash(email), { type: "json" });
  if (prev && Date.now() - prev.sentAt < 60e3) return json(SAME);           // one code per minute

  const contact = await findContactByEmail(email);
  if (!contact) return json(SAME);
  const tags = (contact.tags || []).map((t) => String(t).toLowerCase());
  const isAgent = tags.includes(AGENT_TAG);
  let allowed = isAgent || tags.includes("client-portal");
  if (!allowed) {                                                            // or anyone with a mortgage file
    const p = await mortgagePipeline();
    const o = await ghl("/opportunities/search", { query: { location_id: locationId(), contact_id: contact.id, pipeline_id: p.id, limit: 1 } });
    allowed = (o.opportunities || []).length > 0;
  }
  if (!allowed) return json(SAME);

  const code = code6();
  const first = contact.firstName || contact.firstNameRaw || "there";
  // Send first; only remember the code if the email actually went out (so a retry sends a new one).
  await ghl("/conversations/messages", { method: "POST", body: {
    type: "Email", contactId: contact.id,
    subject: `Your Capital Estates sign-in code: ${code}`,
    html: `<div style="font-family:Arial,sans-serif;color:#0b1424;max-width:480px">
      <p>Hi ${first.replace(/[<>&]/g, "")},</p>
      <p>Your Capital Estates portal sign-in code is:</p>
      <p style="font-size:30px;font-weight:bold;letter-spacing:6px;color:#04152F">${code}</p>
      <p>It expires in 10 minutes. If you didn't request it, you can ignore this email.</p>
      <p style="color:#4f5b6e;font-size:12px">Capital Estates · 8609 Westwood Center Dr, Suite 110, Vienna, VA 22182 · (571) 582-5005</p></div>`
  }});
  await store.setJSON(hash(email), { code: hash(code + email), contactId: contact.id, role: isAgent ? "agent" : "client", exp: Date.now() + 10 * 60e3, tries: 0, sentAt: Date.now() });
  await addNote(contact.id, `Portal: sign-in code requested (${isAgent ? "agent" : "client"}).`);
  return json(SAME);
});

export const config = { path: "/api/auth/request" };
