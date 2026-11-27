import { json, clearSession } from "../lib/ghl.mjs";
export default async () => json({ ok: true }, 200, { "Set-Cookie": clearSession() });
export const config = { path: "/api/auth/logout" };
