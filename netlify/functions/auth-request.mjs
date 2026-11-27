// POST /api/auth/request  { email, purpose: "setup" | "reset" }
// Emails a 6-digit verification code (through GoHighLevel) so the person can create or reset their password.
// Always answers the same way, so nobody can use it to discover who is a client.
import { getStore } from "@netlify/blobs";
import { handle, json, ghl, normEmail, code6, hash, addNote, portalAccess, HttpError } from "../lib/ghl.mjs";

const SAME = { ok: true, message: "If that email has portal access, a verification code is on its way." };

export default handle(async (req) => {
  if (req.method !== "POST") throw new HttpError(405, "Method not allowed");
  const { email: raw, purpose } = await req.json().catch(() => ({}));
  const email = normEmail(raw);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) throw new HttpError(400, "Enter a valid email address.");
  const reset = purpose === "reset";

  const store = getStore("portal-codes");
  const prev = await store.get(hash(email), { type: "json" });
  if (prev && Date.now() - prev.sentAt < 60e3) return json(SAME);           // one code per minute

  const access = await portalAccess(email);
  if (!access) return json(SAME);
  const { contact, role } = access;

  const code = code6();
  const first = (contact.firstName || contact.firstNameRaw || "there").replace(/[<>&]/g, "");
  const what = reset ? "reset your portal password" : "create your portal password";
  // Send first; only remember the code if the email actually went out (so a retry sends a new one).
  await ghl("/conversations/messages", { method: "POST", body: {
    type: "Email", contactId: contact.id,
    subject: `Your Capital Estates verification code: ${code}`,
    html: `<div style="font-family:Arial,sans-serif;color:#0b1424;max-width:480px">
      <p>Hi ${first},</p>
      <p>Use this code to ${what}:</p>
      <p style="font-size:30px;font-weight:bold;letter-spacing:6px;color:#04152F">${code}</p>
      <p>It expires in 10 minutes. If you didn't request it, you can ignore this email. Your account has not changed.</p>
      <p style="color:#4f5b6e;font-size:12px">Capital Estates · 8609 Westwood Center Dr, Suite 110, Vienna, VA 22182 · (571) 582-5005</p></div>`
  }});
  await store.setJSON(hash(email), { code: hash(code + email), contactId: contact.id, role, exp: Date.now() + 10 * 60e3, tries: 0, sentAt: Date.now() });
  await addNote(contact.id, `Portal: verification code sent to ${reset ? "reset" : "create"} password (${role}).`);
  return json(SAME);
});

export const config = { path: "/api/auth/request" };
