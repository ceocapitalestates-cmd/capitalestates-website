# Capital Estates: hosting the full site

Upload the contents of this folder as it is. The folder layout matches the web addresses (`/contact`, `/buy-and-sell`, and so on), so every menu link, form and language switch works without changes.

## Before you switch
1. **Privacy Policy and Terms** are filled in with your current text.
2. **Check email first:** changing only the website records (A / CNAME) does **not** affect email. Don't change the MX records.

## Option A: Netlify (free, easiest)
1. Go to app.netlify.com, choose **Add new site > Deploy manually**, and drag this whole folder in (to update an existing site, use **Drop new files** / Deploys).
2. Test the temporary `*.netlify.app` address: menus, languages, forms and the questionnaire.
3. Turn off team login protection under **Project configuration > Access & security > Visitor access**.
4. In **Domain management**, add `capitalestates.org` and `www.capitalestates.org`. Netlify shows you the DNS records to set.
5. In GoDaddy, go to **Domains > capitalestates.org > DNS**. Replace the `@` A record and the `www` CNAME with the Netlify values. Leave the MX/TXT email records alone.
6. Netlify issues HTTPS automatically. The `_redirects` file sends old GoDaddy addresses to the new pages.

## Option B: GoDaddy Web Hosting (cPanel)
1. Buy or open a cPanel hosting plan, then go to **File Manager > public_html**.
2. Upload all files, including the hidden `.htaccess` (turn on "Show hidden files"). It handles HTTPS, the 404 page and the old-URL redirects.
3. In GoDaddy's Website Builder, unpublish the old site (or disconnect the domain) so the domain points to the hosting plan.

## After the switch
- Submit one test on each form, then confirm it arrives in GoHighLevel (webhook) and the workflows fire.
- In GoHighLevel, add `capitalestates.org` to any allowed-domain lists for forms or chat.
- Re-submit your sitemap in Google Search Console if you use it.

## GoHighLevel setup checklist
1. **Get pre-approved = the step-by-step questionnaire** (goal → details → About you → income → finances → review) at `/get-pre-approved`. The GHL form is no longer embedded. Deep links still work: `/get-pre-approved#purchase`, `#refinance`, `#heloc`, `#rental`, `#fixflip`, `#commercial`, `#jumbo-purchase`, `#jumbo-refinance`. `/quick-apply` redirects here.
2. **United 1 handoff:** after a successful submit, Purchase, Refinance, HELOC and Rental go to `/get-pre-approved/next`, which opens `https://united1mortgage.my1003app.com/register`. Fix-and-flip, Commercial and "Not sure" get a thank-you screen instead. Nobody reaches United 1 without submitting.
3. **Know when the United 1 application is finished:** ARIVE (the system behind my1003app.com) can send a "Loan Application Submitted in POS" event to Zapier. Zap: ARIVE trigger → LeadConnector *Add/Update Contact* (match by email) + tag `application-submitted`. Zapier credentials come from an ARIVE company admin or an LO on the Pro plan.
4. **Booking calendar:** the website shows `https://api.leadconnectorhq.com/widget/bookings/capital-estates` (Round Robin).
5. **Portal accounts:** Sites → Client Portal → Communities, two private groups "Clients" and "Agents". `clientPortalSignup` → *Grant Group Access* (Clients); `agentPortalSignup` → task to verify the license → *Grant Group Access* (Agents). Sign-in buttons open the Capital Estates portal at `/my` (CORE for clients, OpsHub for agents), which reads live from GoHighLevel. The GHL Client Portal (portal.capitalestates.org) stays available for communities.

## Funnel every form into GoHighLevel
Every form on the site posts to ONE inbound webhook:
`https://services.leadconnectorhq.com/hooks/vrxUXCtGWrYnm26UlvR8/webhook-trigger/3RQr82BocwCiSjayjmwx`

Each submission is sent as JSON. If the browser blocks that, it is re-sent automatically as a standard form post (same fields), so nothing is lost. `submissionId` lets you de-duplicate.

**Every submission includes:** `formType`, `submissionId`, `firstName`, `lastName`, `email`, `phone`, `smsConsent`, `page`, `language`, `submittedAt`.

| formType | Page | Extra fields |
|---|---|---|
| quickApplyStarted | /get-pre-approved (sent when "About you" is completed) | name, goal |
| quickApply | /get-pre-approved (final submit) | purpose, goalLabel, programInterest, stage, refiGoal, firstTime, military, rentalAction, commAction, state, city, propertyType, occupancy, price, downPayment, homeValue, currentBalance, cashOut, helocAmount, monthlyRent, rehabBudget, afterRepairValue, exitStrategy, loanRequested, goalNotes, coBorrower, borrowingAs, employment, timeInJob, annualIncome, monthlyDebts, creditRange, assets, qualifyWith, experience, timeline, agent, estimateLoanAmount(Display), estimateRatioMetric/Raw/Display, estimateSummary, ratioLTV, ratioCLTV, ratioLTC, ratioLTARV |
| contactRequest | /contact | topic, message |
| sellerConsultation | /buy-and-sell | propertyAddress, city, state, timeline, alsoBuying |
| nextMove | /buy-and-sell | currentHomeArea, targetArea, timeline |
| agentConnection | /homes-for-sale | listingId, listingAddress, requestType, areas, priceRange, preferredTimes, notes |
| investorReview | /investor-services | state, city, propertyType, strategy, priceOrValue, requestedAmount, monthlyRent, rehabBudget, afterRepairValue, exitPlan, notes |
| renovationFinancing | /renovation-remodeling | renovationPath, state, projectBudget, valueOrPrice, currentBalance, timeline |
| clientPortalSignup | /client-signup | workingOn, existingFile, preferredLanguage |
| agentPortalSignup | /agent-signup | brokerage, licenseNumber, licensedStates, transactionsPerYear, referralSource |

**Setup in GHL (one time):**
1. Settings → Custom Fields: create the fields you want to keep on the contact (e.g. Loan Goal, Purchase Price, Down Payment, Credit Range, Timeline, Estimated Loan Amount, LTV, Form Type, License Number, Brokerage).
2. Automation → Workflows → new workflow → trigger **Inbound Webhook** with the URL above. Click *Fetch sample request* after sending one test from the website, so GHL learns the fields.
3. Action **Create/Update Contact**: map firstName, lastName, email, phone, and each custom field to the matching webhook field.
4. Action **Add Contact Note** with the body `Website form: {{inboundWebhookRequest.formType}}` followed by `{{inboundWebhookRequest.summary}}`. Every submission includes `summary`, a ready-made text block with every answer, so one note works for all forms.
5. Add **If/Else** on `formType` to branch: tag (e.g. `form-quickApply`), pipeline stage, assignment, notifications and follow-up per form. `smsConsent = Yes` is the only case where automated texts should be sent.

## Old address → new page (301 redirects)
| Old | New |
|---|---|
| /renovation-&-remodeling | /renovation-remodeling |
| /resources-&-guides, /faq, /blog | /resources-guides |
| /m/bookings | /book |
| /m/create-account, /capital-concierge™, /about-us, /mobile-&-remote-closings | /contact |
| /m/account | /client-portal |
| /partner-with-us | /agent-signup |
| /join-our-team | /client-portal#agents |
| /testimonials, /professional-services, /en-español | / |

If you'd rather keep any of those old pages (About, FAQ, Testimonials, Blog), send me the content and I'll build them in the new design.
