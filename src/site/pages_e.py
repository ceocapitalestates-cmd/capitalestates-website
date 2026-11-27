from common import BASE

UNITED1_APP_URL = "https://united1mortgage.my1003app.com/register"
FORM_ID = "GNkXNFyIJ5Qfe8HKWc8b"
BOOKING_WIDGET = "https://api.leadconnectorhq.com/widget/bookings/capital-estates"

EMBED_CSS = """
.embed-card{background:#fff;border:1px solid var(--line,#E1E5EC);border-radius:16px;padding:8px;box-shadow:0 10px 30px rgba(4,21,47,.06)}
.embed-card iframe{display:block;width:100%;border:0;border-radius:10px}
.steps3{list-style:none;margin:0;padding:0;display:grid;gap:14px;counter-reset:s}
.steps3 li{display:grid;grid-template-columns:36px 1fr;gap:12px;align-items:start}
.steps3 li::before{counter-increment:s;content:counter(s);width:32px;height:32px;border-radius:50%;background:#D0A466;color:#04152F;font-weight:700;display:flex;align-items:center;justify-content:center}
.steps3 b{display:block;font-size:16px;margin-bottom:2px}
.steps3 span{color:#4f5b6e;font-size:15px}
.qa-card{margin-top:20px;border:2px solid #D0A466;border-radius:14px;padding:20px;background:#fff}.qa-card .qa-k{margin:0 0 4px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#7A5A1F}.qa-card h3{margin:0 0 6px;font-size:19px}.qa-card p{margin:0 0 14px;color:#4f5b6e;font-size:14px}
.go-card{max-width:560px;margin:0 auto;text-align:center;background:#fff;border:1px solid var(--line,#E1E5EC);border-radius:16px;padding:32px 24px}
.go-card .spin{width:44px;height:44px;margin:0 auto 16px;border-radius:50%;border:4px solid #E1E5EC;border-top-color:#D0A466;animation:sp 1s linear infinite}
@keyframes sp{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.go-card .spin{animation:none}}
"""

PREAPPROVE = f"""
<section class="page-hero"><div class="wrap">
 <p class="crumbs"><a href="{BASE}/" data-i>Home</a> / <span data-i>Get pre-approved</span></p>
 <h1 data-i>Get pre-approved</h1>
 <p class="lede" data-i>Start with your name and contact details. Then we'll take you straight to the secure United 1 Mortgage application.</p>
 <div class="cta-row">
  <a class="btn btn-g" href="#start" data-i>Send my info</a>
  <a class="btn btn-w" href="{BASE}/quick-apply" data-i>Start quick apply</a>
 </div>
</div></section>

<section class="band" id="start"><div class="wrap split">
 <div>
  <h2 data-i>How it works</h2>
  <ol class="steps3">
   <li><div><b data-i>Tell us who you are</b><span data-i>First name, last name, email and phone. About 30 seconds.</span></div></li>
   <li><div><b data-i>Complete the secure application</b><span data-i>You'll go to United 1 Mortgage's secure application to create your account and finish your pre-approval.</span></div></li>
   <li><div><b data-i>A loan advisor follows up</b><span data-i>We review your application, explain your options and let you know what's needed for your pre-approval letter.</span></div></li>
  </ol>
  <p class="note" data-i>Please don't enter your Social Security number or account numbers in this first form. You'll provide those only in the secure application.</p>
  <div class="qa-card">
  <p class="qa-k" data-i>Quick apply</p>
  <h3 data-i>Prefer to answer a few quick questions first?</h3>
  <p data-i>About 5 minutes · No Social Security number · No credit check</p>
  <a class="btn btn-n" href="{BASE}/quick-apply" data-i>Start quick apply</a>
 </div>
 </div>
 <div class="embed-card">
  <iframe src="https://api.leadconnectorhq.com/widget/form/{FORM_ID}" style="width:100%;min-height:640px;border:none;border-radius:10px" id="inline-{FORM_ID}" data-layout="{{'id':'INLINE'}}" data-trigger-type="alwaysShow" data-trigger-value="" data-activation-type="alwaysActivated" data-activation-value="" data-deactivation-type="neverDeactivate" data-deactivation-value="" data-form-name="Pre-approval" data-height="640" data-layout-iframe-id="inline-{FORM_ID}" data-form-id="{FORM_ID}" title="Pre-approval form"></iframe>
 </div>
</div>
<div class="wrap"><p class="disc">Mortgage services provided by United 1 Mortgage Corporation, NMLS #1460211. Equal Housing Lender. Submitting this form is not an application for credit and does not guarantee a pre-approval or loan.</p></div>
</section>
<script src="https://link.msgsndr.com/js/form_embed.js"></script>
"""
PREAPPROVE_MBAR = '<a class="btn btn-s" href="tel:5715825005" data-i>Call</a><a class="btn btn-g" href="#start" data-i>Start now</a>'

NEXT = f"""
<section class="band"><div class="wrap">
 <div class="go-card" role="status">
  <div class="spin" aria-hidden="true"></div>
  <h1 style="font-size:26px;margin:0 0 8px" data-i>Taking you to your secure application…</h1>
  <p class="lede" style="color:#4f5b6e;margin:0 0 20px" data-i>Thanks! Next, create your account with United 1 Mortgage and complete your application.</p>
  <a class="btn btn-g" id="go-now" href="{UNITED1_APP_URL}" style="width:100%" data-i>Continue to the application</a>
  <p class="note" style="margin-top:16px" data-i>You're leaving capitalestates.org for United 1 Mortgage's secure application site.</p>
 </div>
 <p class="disc" style="text-align:center">Mortgage services provided by United 1 Mortgage Corporation, NMLS #1460211. Equal Housing Lender.</p>
</div></section>
"""
NEXT_JS = f"""
(function () {{
  // If GoHighLevel loaded this page inside the embedded form, take over the whole window first.
  try {{ if (window.top !== window.self) {{ window.top.location.href = location.href; return; }} }} catch (_) {{}}
  // Only continue if the visitor actually sent a form: the GHL form redirects here with ?ok=1,
  // and Quick apply sets a flag in this browser tab. Anyone else goes back to the start.
  var ok = /[?&]ok=1/.test(location.search);
  try {{ ok = ok || sessionStorage.getItem("ce-preapp") === "1"; }} catch (_) {{}}
  if (!ok) {{ location.replace("/get-pre-approved"); return; }}
  try {{ sessionStorage.setItem("ce-preapp", "1"); }} catch (_) {{}}
  var APP = "{UNITED1_APP_URL}";
  var t = setTimeout(function () {{ location.href = APP; }}, 3500);
  document.getElementById("go-now").addEventListener("click", function () {{ clearTimeout(t); }});
}})();
"""
NEXT_MBAR = '<a class="btn btn-s" href="tel:5715825005" data-i>Call</a><a class="btn btn-g" href="%s" data-i>Continue to the application</a>' % UNITED1_APP_URL

BOOK = f"""
<section class="page-hero"><div class="wrap">
 <p class="crumbs"><a href="{BASE}/" data-i>Home</a> / <span data-i>Book a call</span></p>
 <h1 data-i>Book a free strategy call</h1>
 <p class="lede" data-i>Pick a time that works for you. The next available member of our team will call you at the time you choose.</p>
</div></section>

<section class="band" id="calendar"><div class="wrap split">
 <div class="embed-card">
  <iframe src="{BOOKING_WIDGET}" style="width:100%;min-height:760px;border:none;overflow:hidden" scrolling="no" id="capital-estates_booking" title="Book a call with Capital Estates"></iframe>
 </div>
 <div>
  <h2 data-i>What to expect</h2>
  <ul class="ticks">
   <li><span data-i>You'll get a confirmation by email, and by text if you opt in.</span></li>
   <li><span data-i>Talk through buying, selling, refinancing, investing or renovating.</span></li>
   <li><span data-i>No cost and no obligation.</span></li>
  </ul>
  <h2 style="margin-top:28px" data-i>Prefer to call?</h2>
  <ul class="ticks">
   <li><span><b data-i>Capital Concierge™</b><br><a href="tel:5715833406">(571) 583-3406</a><br><span class="muted" data-i>AI receptionist · 24/7 appointment scheduling and FAQs</span></span></li>
   <li><span><b data-i>Customer Care</b><br><a href="tel:5715825005">(571) 582-5005</a><br><span class="muted" data-i>Open daily, 9 am – 5 pm</span></span></li>
  </ul>
 </div>
</div></section>
<script src="https://link.msgsndr.com/js/form_embed.js"></script>
"""
BOOK_MBAR = '<a class="btn btn-s" href="tel:5715833406" data-i>Call</a><a class="btn btn-g" href="#calendar" data-i>Pick a time</a>'
