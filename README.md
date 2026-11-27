# capitalestates.org

Static website + client/agent portal, hosted on Netlify.

| Folder | What it is |
|---|---|
| `public/` | The live website (what Netlify publishes) |
| `public/my/` | The portal (CORE for clients, OpsHub™ for agents) |
| `netlify/functions/` | Secure server code for the portal (talks to GoHighLevel) |
| `netlify/lib/ghl.mjs` | Shared GoHighLevel helpers, stage mapping, sessions |
| `src/` | Source files used to generate the website pages (for future edits) |

## Netlify settings (Keys and secrets)
- `GHL_PRIVATE_TOKEN`: GoHighLevel Private Integration token (secret). Scopes: contacts read/write, opportunities read, calendars/events read, conversations read/write, conversation messages read/write, locations/custom fields read, users read.
- `GHL_LOCATION_ID`: `vrxUXCtGWrYnm26UlvR8`
- Optional: `PORTAL_PIPELINE_NAME` (default `Mortgage ONLY`), `PORTAL_AGENT_TAG` (default `agent-approved`).

## How the portal works
- **Sign in:** `/my` → email + password → signed, httpOnly session cookie (12 hours). Access is re-checked in GHL at every sign-in. 5 wrong passwords lock the account for 15 minutes.
- **Create / reset password:** "First time? Create your password" or "Forgot password?" → 6-digit code emailed through GoHighLevel (10 minutes, 5 tries, one per minute) → choose a password. Passwords are stored only as salted scrypt hashes in Netlify Blobs (`portal-users`); codes are stored hashed (`portal-codes`).
- **Who can sign in:** contacts tagged `client-portal`, contacts with an opportunity in the Mortgage pipeline, and agents tagged `agent-approved`.
- **Client view** (`/api/me`): opportunity stage → 6-step bar, monetary value → loan amount, opportunity custom fields *Loan Type, Property Address, Target Close Date, Client Tasks*, upcoming appointments, latest message from the team, assigned user.
- **Agent view:** opportunities in the Mortgage pipeline where *Referring Agent Email* = the agent's email **and** *Share Status With Agent* = Yes. Names shown as first name + last initial.
- **Tracking in GHL:** each sign-in adds a note, the `portal-active` tag and updates *Last Portal Visit*; portal messages add a note and post `formType: portalMessage` to the website webhook.
- **Setup check:** open `/api/health` to confirm the token, pipeline, stage mapping and custom fields.

### Client Tasks format (one per line, in the opportunity's Client Tasks field)
```
[x] Two recent pay stubs
Homeowner's insurance quote | Due Fri
Sign appraisal disclosure | Due Mon
```
