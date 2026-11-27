// POST /api/auth/login  { email, password }  → signs in with the password the person created.
// Access is re-checked in GHL on every sign-in, so removing a tag or file removes portal access.
import { getStore } from "@netlify/blobs";
import { handle, json, normEmail, hash, makeSession, addNote, trackSignIn, checkPassword, portalAccess, HttpError } from "../lib/ghl.mjs";

const LOCK_AFTER = 5, LOCK_MIN = 15;

export default handle(async (req) => {
  if (req.method !== "POST") throw new HttpError(405, "Method not allowed");
  const { email: raw, password } = await req.json().catch(() => ({}));
  const email = normEmail(raw);
  const bad = new HttpError(401, "That email and password don't match. Try again, or use \"Forgot password\".");
  if (!email || !password) throw bad;

  const users = getStore("portal-users");
  const u = await users.get(hash(email), { type: "json" });
  if (!u) throw bad;
  if (u.lockUntil > Date.now()) throw new HttpError(429, `Too many tries. Wait ${LOCK_MIN} minutes or use "Forgot password".`);

  if (!checkPassword(password, u.pw)) {
    u.fails = (u.fails || 0) + 1;
    if (u.fails >= LOCK_AFTER) { u.fails = 0; u.lockUntil = Date.now() + LOCK_MIN * 60e3; await addNote(u.contactId, "Portal: sign-in locked for 15 minutes after 5 wrong passwords."); }
    await users.setJSON(hash(email), u);
    throw bad;
  }

  const access = await portalAccess(email);
  if (!access) throw new HttpError(403, "Your portal access isn't active right now. Call (571) 582-5005 and we'll help.");
  const role = access.role, cid = access.contact.id;
  await users.setJSON(hash(email), { ...u, role, contactId: cid, fails: 0, lockUntil: 0, lastLogin: Date.now() });
  await trackSignIn(cid, role, "signed in");
  return json({ ok: true, role }, 200, { "Set-Cookie": makeSession({ cid, role, email }) });
});

export const config = { path: "/api/auth/login" };
