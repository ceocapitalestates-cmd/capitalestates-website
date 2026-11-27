from common import BASE
from pages_a import contact_fields, consent

def _page(kind):
    c = kind == "client"
    p = "cs-" if c else "as-"
    if c:
        h1 = "Create your client portal account"
        lede = "Tell us who you are and what you're working on. We'll verify your details and email your secure portal invitation within one business day."
        crumb = "Client portal"
        form_h = "Create your account"
        ok = "Thanks. We received your request and will email your portal invitation within one business day."
        fields = f"""
   <div class="f full"><label for="{p}goal" data-i>What are you working on?</label><select id="{p}goal" name="workingOn"><option data-i>Buying a home</option><option data-i>Selling a home</option><option data-i>Refinancing</option><option data-i>Investor financing</option><option data-i>Renovation</option><option data-i>Something else</option></select></div>
   <div class="f"><label for="{p}file" data-i>Do you already have a loan or file with us?</label><select id="{p}file" name="existingFile"><option data-i>No</option><option data-i>Yes</option><option data-i>Not sure</option></select></div>
   <div class="f"><label for="{p}lang" data-i>Preferred language</label><input id="{p}lang" name="preferredLanguage" autocomplete="language"></div>"""
        btn = "Request my portal invite"
        gets = ["Track every milestone from pre-approval to closing", "Upload documents securely from your phone", "Save listings and schedule tours and appointments", "Message your advisor in English or Spanish"]
        nexts = ["We match your request to your file or create a new one.", "You get an email invitation to set your password and sign in.", "Your advisor reaches out to walk you through the portal."]
        have, signin, link = "Already have an account?", "Client sign in", "clientLogin"
        disc = ""
        form_type = "clientPortalSignup"
    else:
        h1 = "Join the Capital Estates agent portal"
        lede = "For real estate agents and referral partners. Tell us about your business and we'll set up your portal access, usually within one business day."
        crumb = "Agent portal"
        form_h = "Apply for agent access"
        ok = "Thanks. We received your request and will email your agent portal invitation within one business day."
        fields = f"""
   <div class="f"><label for="{p}brk" data-i>Brokerage</label><input id="{p}brk" name="brokerage" autocomplete="organization" required><span class="em" data-i>Required.</span></div>
   <div class="f"><label for="{p}lic" data-i>Real estate license number</label><input id="{p}lic" name="licenseNumber" required><span class="em" data-i>Required.</span></div>
   <div class="f"><label for="{p}st" data-i>States where you're licensed</label><input id="{p}st" name="licensedStates" placeholder="VA, DC, MD"></div>
   <div class="f"><label for="{p}vol" data-i>Transactions per year</label><select id="{p}vol" name="transactionsPerYear"><option>1–5</option><option>6–15</option><option>16–30</option><option>31+</option></select></div>
   <div class="f full"><label for="{p}src" data-i>How did you hear about us? (optional)</label><input id="{p}src" name="referralSource"></div>"""
        btn = "Request agent access"
        gets = ["Submit referrals and get pre-approval updates", "See the stage of each shared client's loan", "Get closing dates, conditions and alerts in one place", "Request pre-approval letters for offers"]
        nexts = ["We confirm your license and brokerage.", "You get an email invitation to the agent portal.", "Our loan team schedules a quick intro call to set up how you'll share files."]
        have, signin, link = "Already a partner?", "Agent sign in", "agentLogin"
        disc = '<p class="disc">Capital Estates does not pay or accept fees, kickbacks or anything of value for referrals of mortgage or other settlement services, consistent with RESPA. Portal access is provided to coordinate shared clients.</p>'
        form_type = "agentPortalSignup"
    li = lambda xs: "".join(f'<li><span data-i>{x}</span></li>' for x in xs)
    return f"""
<section class="page-hero"><div class="wrap">
 <p class="crumbs"><a href="{BASE}/" data-i>Home</a> / <a href="{BASE}/client-portal" data-i>{crumb}</a> / <span data-i>{form_h}</span></p>
 <h1 data-i>{h1}</h1>
 <p class="lede" data-i>{lede}</p>
</div></section>

<section class="band" id="signup"><div class="wrap split">
 <form class="fcard" data-form="{form_type}" novalidate aria-labelledby="{p}h" data-ok="{ok}">
  <h2 id="{p}h" data-i>{form_h}</h2>
  <div class="fgrid2">
{contact_fields().replace("{p}", p)}
{fields}
   {consent(p)}
  </div>
  <button class="btn btn-n" type="submit" style="margin-top:16px;width:100%" data-i>{btn}</button>
  <p class="fnote" data-i>Please don't include Social Security numbers or account numbers in this form.</p>
  <p class="fnote"><span data-i>{have}</span> <a data-link="{link}" href="{BASE}/client-portal" data-i>{signin}</a></p>
 </form>
 <div>
  <h2 data-i>What you get</h2>
  <ul class="ticks">{li(gets)}</ul>
  <h2 style="margin-top:32px" data-i>What happens next</h2>
  <ol class="ticks">{li(nexts)}</ol>
  {disc}
 </div>
</div></section>
"""

CLIENT_SIGNUP = _page("client")
AGENT_SIGNUP = _page("agent")
MBAR_C = '<a class="btn btn-s" href="tel:5715825005" data-i>Call</a><a class="btn btn-g" href="#signup" data-i>Create your account</a>'
MBAR_A = '<a class="btn btn-s" href="tel:5715825005" data-i>Call</a><a class="btn btn-g" href="#signup" data-i>Apply for agent access</a>'
LINKS_JS = """document.querySelectorAll('[data-link="clientLogin"]').forEach(a => a.href = "https://api.leadconnectorhq.com/widget/form/P6DwD7RJ8IPc2agdTng5");
document.querySelectorAll('[data-link="agentLogin"]').forEach(a => a.href = "https://api.leadconnectorhq.com/widget/form/Ah0V88K9BkwzB70Rdof7");"""
LINKS_JS += """
try { const pf = JSON.parse(sessionStorage.getItem("ce-prefill") || "null");
  if (pf) { const p = document.querySelector("form[data-form$=PortalSignup] [name=firstName]").id.slice(0, 3);
    [["fn", pf.fn], ["ln", pf.ln], ["em", pf.em], ["ph", pf.ph]].forEach(([k, v]) => { const el = document.getElementById(p + k); if (el && v && !el.value) el.value = v; }); }
} catch (_) {}"""
