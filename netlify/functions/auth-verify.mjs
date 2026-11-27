// POST /api/auth/verify  { email, code, password }
// Checks the emailed code, saves the new password (hashed) and signs the person in.
import { getStore } from "@netlify/blobs";
import { handle, json, normEmail, hash, makeSession, addNote, trackSignIn, passwordProblem, hashPassword, HttpError } from "../lib/ghl.mjs";

export default handle(async (req) => {
  if (req.method !== "POST") throw new HttpError(405, "Method not allowed");
  const { email: raw, code, password } = await req.json().catch(() => ({}));
  const email = normEmail(raw);
  const problem = passwordProblem(password);
  if (problem) throw new HttpError(400, problem);

  const codes = getStore("portal-codes");
  const rec = await codes.get(hash(email), { type: "json" });
  const bad = () => new HttpError(400, "That code isn't right or has expired. Request a new one.");
  if (!rec || rec.exp < Date.now() || rec.tries >= 5) { if (rec) await codes.delete(hash(email)); throw bad(); }
  if (hash(String(code || "").trim() + email) !== rec.code) { rec.tries++; await codes.setJSON(hash(email), rec); throw bad(); }
  await codes.delete(hash(email));

  const users = getStore("portal-users");
  const existing = await users.get(hash(email), { type: "json" });
  await users.setJSON(hash(email), {
    pw: hashPassword(password), contactId: rec.contactId, role: rec.role,
    createdAt: existing?.createdAt || Date.now(), changedAt: Date.now(), fails: 0, lockUntil: 0
  });
  await addNote(rec.contactId, `Portal: password ${existing ? "reset" : "created"}.`);
  await trackSignIn(rec.contactId, rec.role, "signed in");
  return json({ ok: true, role: rec.role }, 200, { "Set-Cookie": makeSession({ cid: rec.contactId, role: rec.role, email }) });
});

export const config = { path: "/api/auth/verify" };
