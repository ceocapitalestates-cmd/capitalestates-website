import re, json, base64
from i18n_assets import LANG_CSS, META, FONTS, UTIL_LANG, HEAD_LANG
BASE = "https://capitalestates.org"
LOGO = re.search(r'src="(data:image/png;base64,[^"]+)"', open('/home/claude/ce/index.html').read()).group(1)

# ---------- navigation (single source of truth) ----------
NAV = [
  ("Home loans", BASE + "/#loans", None),
  ("Buy & sell", BASE + "/buy-and-sell", [
     ("Shop", [("Browse homes", BASE + "/homes-for-sale", "Homes from our approved listing source"),
               ("Buying a home", BASE + "/buy-and-sell#buying", "From budget and preapproval to closing")]),
     ("Sell", [("Selling a home", BASE + "/buy-and-sell#selling", "Pricing, preparing, listing and offers"),
               ("Buying and selling at the same time", BASE + "/buy-and-sell#both", "Timing, proceeds and financing")])]),
  ("Investors", BASE + "/investor-services", [
     ("Strategies", [("Rental property & DSCR", BASE + "/investor-services#rental", "Buy or refinance a rental"),
                     ("Fix-and-flip & hard money", BASE + "/investor-services#fixflip", "Renovate and resell"),
                     ("Bridge financing", BASE + "/investor-services#bridge", "Short-term financing for a gap")]),
     ("More", [("Investor refinance", BASE + "/investor-services#refinance", "Rate, term or cash out"),
               ("Commercial lending", BASE + "/investor-services#commercial", "Buy or refinance commercial property"),
               ("Request an investor financing review", BASE + "/investor-services#review", "Tell us about your deal")])]),
  ("Renovation", BASE + "/renovation-%26-remodeling", [
     ("Your project", [("Renovate a home you own", BASE + "/renovation-%26-remodeling#own", "HELOC, refinance or renovation loan"),
                       ("Buy and renovate", BASE + "/renovation-%26-remodeling#buy", "One plan for purchase and repairs"),
                       ("Rehab an investment property", BASE + "/renovation-%26-remodeling#rehab", "Investor rehab financing")]),
     ("Plan", [("Project checklist", BASE + "/renovation-%26-remodeling#checklist", "Scope, estimates, contingency, timing")])]),
  ("Learn", BASE + "/resources-%26-guides", [
     ("Guides", [("Buying a home", BASE + "/resources-%26-guides#buying", "Checklists and first steps"),
                 ("Selling a home", BASE + "/resources-%26-guides#selling", "Costs, offers and closing"),
                 ("Mortgage basics", BASE + "/resources-%26-guides#basics", "Preapproval, LTV and more")]),
     ("More", [("Refinancing & home equity", BASE + "/resources-%26-guides#equity", "HELOCs and cash out"),
               ("Investing & renovation", BASE + "/resources-%26-guides#investing", "Investor and rehab planning"),
               ("Calculators", BASE + "/resources-%26-guides#calculators", "Payment, affordability, LTV")])]),
]
PORTALS = [("Client portal", BASE + "/client-portal#clients"), ("Agent portal", BASE + "/client-portal#agents")]
CC_TEL, CC_NUM = "5715825005", "(571) 582-5005"
AI_TEL, AI_NUM = "5715833406", "(571) 583-3406"
AI_LABEL = "AI receptionist · 24/7 appointment scheduling and FAQs"

GLOBE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'
CHEV = '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
EHL = '<svg width="36" height="36" viewBox="0 0 40 40" aria-hidden="true" fill="#fff"><path d="M20 3L2 15v4h3v18h30V19h3v-4L20 3zm11 30H9V17.5L20 10l11 7.5V33z"/><rect x="13" y="19" width="14" height="3.5"/><rect x="13" y="25.5" width="14" height="3.5"/></svg>'

def nav_css():
    return LANG_CSS + """
@media(max-width:1180px){.lp-head{display:inline-flex}}
.lang-note{background:#F6EEDF;color:#4a3a14;font-size:14px;padding:10px max(5vw,20px);text-align:center;max-width:none;margin:0}
[dir=rtl] p,[dir=rtl] li,[dir=rtl] h1,[dir=rtl] h2,[dir=rtl] h3,[dir=rtl] small,[dir=rtl] label,[dir=rtl] summary,[dir=rtl] .kicker{unicode-bidi:plaintext}
[dir=rtl] .roadmap li::before{margin-inline-end:0}

/* ===== shared header / navigation ===== */
.util{background:#020d1f;color:#c9d2e3;font-size:13px;padding:0 max(5vw,20px)}
.util .wrap{display:flex;gap:22px;align-items:center;min-height:36px;flex-wrap:wrap}
.util a{text-decoration:none;color:inherit}.util a:hover{color:#fff}
.util .r{margin-inline-start:auto;display:flex;gap:22px;align-items:center}
.util .ai-num{color:#c9d2e3}
.hdr{position:sticky;top:0;z-index:40;background:var(--navy);color:#fff;border-bottom:1px solid rgba(255,255,255,.08);padding:0 max(5vw,20px)}
.hdr .wrap{display:flex;align-items:center;gap:26px;min-height:72px}
.logo{display:flex;flex-direction:column;align-items:center;gap:9px;text-decoration:none;flex:none}
.logo img{display:block;height:12px;width:auto}.logo i{display:block;width:34px;height:1.5px;background:var(--gold)}
.xnav{display:flex;gap:4px;font-size:15px;font-weight:500;align-items:stretch;height:72px}
.xnav>li{list-style:none;position:relative;display:flex;align-items:center}
.xnav{margin:0;padding:0}
.xnav>li>a,.xnav>li>button{white-space:nowrap;display:flex;align-items:center;gap:6px;height:100%;padding:0 10px;color:#fff;text-decoration:none;background:none;border:0;font:inherit;cursor:pointer;border-bottom:2px solid transparent}
.xnav>li>a:hover,.xnav>li>button:hover,.xnav>li>button[aria-expanded=true],.xnav>li.cur>a,.xnav>li.cur>button{border-bottom-color:var(--gold)}
.xnav>li>button svg,.mrow svg{flex:none;display:block;transform-origin:50% 50%;transform-box:fill-box}
.xnav>li>button svg{transition:transform .15s}.xnav>li>button[aria-expanded=true] svg{transform:rotate(180deg)}
.mega{position:absolute;top:100%;inset-inline-start:-12px;background:#fff;color:#0b1424;border-radius:0 0 14px 14px;box-shadow:0 24px 50px -20px rgba(2,13,31,.5);padding:20px 22px 18px;min-width:520px;display:none;border-top:3px solid var(--gold)}
.mega.open{display:block}
.mega .ov{display:flex;justify-content:space-between;align-items:center;gap:16px;padding-bottom:14px;margin-bottom:14px;border-bottom:1px solid #e1e5ec;font-weight:600;color:#0b1424;text-decoration:none}
.mega .ov span:last-child{color:#7A5A1F;font-size:14px}
.mega .cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 28px}
.mega h4{margin:0 0 6px;font:600 12px Inter,sans-serif;color:#6b7686;letter-spacing:.02em}
.mega ul{list-style:none;margin:0 0 6px;padding:0}
.mega li a{display:block;padding:8px 10px;margin:0 -10px;border-radius:8px;text-decoration:none;color:#0b1424}
.mega li a:hover,.mega li a:focus-visible{background:#F4F6FA}
.mega li a b{display:block;font-weight:600;font-size:14.5px}.mega li a small{color:#5b6677;font-size:13px}
.hdr .acts{margin-inline-start:auto;display:flex;gap:10px;align-items:center}
.hdr .acts .btn{white-space:nowrap;padding:0 18px}
.lang-m{display:none!important}
.lang-mini{display:inline-flex;align-items:center;gap:6px;color:#fff}
.lang-mini select{background:transparent;color:inherit;border:1px solid rgba(255,255,255,.3);border-radius:8px;font:500 14px Inter,sans-serif;min-height:40px;padding:0 6px;cursor:pointer}
.lang-mini select option{color:#0b1424}
.menu-btn{display:none;background:none;border:0;color:#fff;width:44px;height:44px;cursor:pointer;margin-inline-start:4px}
.mmenu{display:none;background:var(--navy);color:#fff;padding:4px max(5vw,20px) 24px;max-height:calc(100vh - 108px);overflow:auto}
.mmenu.open{display:block}
.mmenu a{color:#fff;text-decoration:none}
.mrow{display:flex;justify-content:space-between;align-items:center;width:100%;min-height:52px;border:0;border-bottom:1px solid rgba(255,255,255,.12);background:none;color:#fff;font:500 17px Inter,sans-serif;text-align:start;padding:0;cursor:pointer}
.mrow svg{transition:transform .15s}.mrow[aria-expanded=true] svg{transform:rotate(180deg)}
.msub{display:none;padding:6px 0 10px 14px;border-bottom:1px solid rgba(255,255,255,.12)}
.msub.open{display:block}
.msub a{display:block;padding:11px 0;font-size:15.5px;color:#dfe5f0}
.msub a.ovl{color:#e8c890;font-weight:600}
.mphones{margin:18px 0;display:grid;gap:12px;font-size:15px}
.mphones a{font-weight:600}.mphones small{display:block;color:#b9c3d6;font-size:13px}
.mbtns{display:grid;gap:10px}
.menu-open .mbar{display:none!important}
.menu-open{overflow:hidden}
@media(max-width:1180px){.xnav,.hdr .acts .btn{display:none}.menu-btn{display:block}.util .r,.util .ai-num{display:none}.lang-m{display:inline-flex!important}}
@media(min-width:1181px){.mmenu{display:none!important}}
/* page-specific mobile actions */
.mbar{display:none}
@media(max-width:767px){.mbar{display:flex;gap:8px;position:fixed;inset:auto 0 0 0;z-index:30;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:var(--bg,#fff);border-top:1px solid var(--line,#e1e5ec)}.mbar .btn{flex:1;min-width:0;padding:0 10px}body.has-mbar{padding-bottom:76px}}
"""

def mega(label, url, groups, idx):
    cols = "".join("<div><h4 data-i>%s</h4><ul>%s</ul></div>" % (g, "".join('<li><a href="%s"><b data-i>%s</b><small data-i>%s</small></a></li>' % (u, t, d) for t, u, d in items)) for g, items in groups)
    return ('<li><button type="button" aria-expanded="false" aria-controls="mega-%d"><span data-i>%s</span>%s</button>'
            '<div class="mega" id="mega-%d"><a class="ov" href="%s"><span><span data-i>%s</span> <span data-i>overview</span></span><span aria-hidden="true">→</span></a><div class="cols">%s</div></div></li>') % (idx, label, CHEV, idx, url, label, cols)

def header(current, lang_select_html=None, util_lang=UTIL_LANG, head_lang=HEAD_LANG):
    items = []
    for i, (label, url, groups) in enumerate(NAV):
        cur = ' class="cur"' if label == current else ''
        if groups: items.append(mega(label, url, groups, i).replace('<li>', '<li%s>' % cur, 1))
        else: items.append('<li%s><a href="%s" data-i>%s</a></li>' % (cur, url, label))
    lang = lang_select_html or ('<label class="lang-mini">%s<span class="vh" data-i>Language</span><select data-lang aria-label="Language"><option value="en">English</option><option value="es" lang="es">Español</option></select></label>' % GLOBE)
    lang_short = lang_select_html or ('<label class="lang-mini lang-m">%s<span class="vh" data-i>Language</span><select data-lang aria-label="Language"><option value="en">EN</option><option value="es" lang="es">ES</option></select></label>' % GLOBE)
    msecs = []
    for i, (label, url, groups) in enumerate(NAV):
        if not groups:
            msecs.append('<a class="mrow" href="%s"><span data-i>%s</span></a>' % (url, label)); continue
        links = "".join('<a href="%s" data-i>%s</a>' % (u, t) for g, its in groups for t, u, d in its)
        msecs.append('<button type="button" class="mrow" aria-expanded="false" aria-controls="msub-%d"><span data-i>%s</span>%s</button><div class="msub" id="msub-%d"><a class="ovl" href="%s"><span data-i>View overview</span> →</a>%s</div>' % (i, label, CHEV, i, url, links))
    msecs += ['<a class="mrow" href="%s"><span data-i>%s</span></a>' % (u, t) for t, u in PORTALS]
    return """
<div class="util"><div class="wrap">
 <a href="tel:%s"><span data-i>Customer Care</span>: %s</a>
 <a class="ai-num" href="tel:%s">Capital Concierge™: %s</a>
 <div class="r">%s<a href="%s" data-i>Client portal</a><a href="%s" data-i>Agent portal</a><span>United 1 Mortgage Corp. NMLS #1460211</span></div>
</div></div>
<header class="hdr"><div class="wrap">
 <a class="logo" href="%s/" aria-label="Capital Estates home"><img src="%s" alt="Capital Estates" width="188" height="12"><i></i></a>
 <ul class="xnav" aria-label="Main">%s</ul>
 <div class="acts">%s<a class="btn btn-w" data-link="booking" href="#" data-i>Book a call</a><a class="btn btn-g" data-link="preapproval" href="#" data-i>Start preapproval</a></div>
 <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mmenu" aria-label="Open menu"><svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true"><path d="M3 7h20M3 13h20M3 19h20" stroke="currentColor" stroke-width="2"/></svg></button>
</div>
<nav class="mmenu" id="mmenu" aria-label="Mobile">%s
 <div class="mphones">
  <a href="tel:%s"><span data-i>Customer Care</span>: %s</a>
  <a href="tel:%s">Capital Concierge™: %s<small data-i>%s</small></a>
 </div>
 <div class="mbtns"><a class="btn btn-g" data-link="preapproval" href="#" data-i>Start preapproval</a><a class="btn btn-w" data-link="booking" href="#" data-i>Book a call</a></div>
</nav></header>""" % (CC_TEL, CC_NUM, AI_TEL, AI_NUM, util_lang if util_lang else (lang if not lang_select_html else ""), PORTALS[0][1], PORTALS[1][1],
                      BASE, LOGO, "".join(items), head_lang or lang_short, "".join(msecs), CC_TEL, CC_NUM, AI_TEL, AI_NUM, AI_LABEL)

def footer():
    cols = "".join('<div><h4><a href="%s" data-i>%s</a></h4>%s</div>' % (url, label, "<ul>%s</ul>" % "".join('<li><a href="%s" data-i>%s</a></li>' % (u, t) for g, its in groups for t, u, d in its) if groups else "") for label, url, groups in NAV[1:])
    return """
<footer class="sfoot"><div class="wrap">
 <div class="fgrid">
  <div class="fbrand">
   <a class="logo" href="%s/" style="align-items:flex-start"><img src="%s" alt="Capital Estates" width="188" height="12"><i></i></a>
   <p>8609 Westwood Center Dr, Suite 110<br>Vienna, VA 22182<br><span data-i>Open daily, 9 am – 5 pm</span></p>
   <p><a href="tel:%s"><span data-i>Customer Care</span>: %s</a><br><a href="tel:%s">Capital Concierge™: %s</a><br><small data-i>%s</small><br><a href="mailto:info@capitalestates.org">info@capitalestates.org</a></p>
  </div>
  <div><h4><a href="%s" data-i>Home loans</a></h4><ul><li><a data-link="preapproval" href="#" data-i>Start preapproval</a></li><li><a href="%s/get-pre-approved#refinance" data-i>Refinance</a></li><li><a href="%s/get-pre-approved#heloc" data-i>Home equity</a></li><li><a href="%s" data-i>Client portal</a></li><li><a href="%s" data-i>Agent portal</a></li></ul></div>
  %s
 </div>
 <div class="badges">
  <a href="https://www.hud.gov/program_offices/fair_housing_equal_opp">%s<span data-i>Equal Housing Lender</span></a>
  <a href="https://www.nmlsconsumeraccess.org/EntityDetails.aspx/COMPANY/1460211"><span class="nmls-box">NMLS</span>United 1 Mortgage Corporation · NMLS #1460211</a>
 </div>
 <div class="disc">
  <p>Capital Estates &amp; Investments LLC d/b/a Capital Estates · 8609 Westwood Center Dr, Suite 110, Vienna, VA 22182. Mortgage services provided by United 1 Mortgage Corporation, Company NMLS #1460211. NMLS #1460211 is United 1 Mortgage Corporation's license identifier; verify it at <a href="https://www.nmlsconsumeraccess.org/EntityDetails.aspx/COMPANY/1460211">NMLS Consumer Access</a>. Equal Housing Lender.</p>
  <p>Real estate brokerage representation, tours and listing services are provided by appropriately licensed real estate professionals. Capital Estates does not act as your real estate broker. Renovation financing guidance is not contracting or construction work.</p>
  <p>Estimates and calculator results are for illustration only and are not rate quotes, loan offers, prequalification, approvals or commitments to lend. All loans are subject to credit approval, underwriting guidelines and property eligibility.</p>
  <p>© 2026 Capital Estates &amp; Investments LLC · <a href="%s/privacy-policy" data-i>Privacy policy</a> · <a href="%s/terms-of-services" data-i>Terms of service</a> · <a href="%s/contact" data-i>Contact</a></p>
 </div>
</div></footer>""" % (BASE, LOGO, CC_TEL, CC_NUM, AI_TEL, AI_NUM, AI_LABEL, NAV[0][1], BASE, BASE, PORTALS[0][1], PORTALS[1][1], cols, EHL, BASE, BASE, BASE)

PAGE_CSS = """
:root{color-scheme:light;--navy:#04152F;--gold:#D0A466;--gold-ink:#7A5A1F;--ok:#178A52;--err:#B42318;--bg:#ffffff;--alt:#F4F6FA;--ink:#0b1424;--muted:#4f5b6e;--line:#E1E5EC;--card:#fff}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
html{scroll-behavior:smooth;scroll-padding-top:96px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,-apple-system,Segoe UI,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:Montserrat,Inter,sans-serif;font-weight:700;line-height:1.15;letter-spacing:-.015em;text-wrap:balance;margin:0 0 .45em}
h1{font-size:clamp(30px,3.8vw,46px)}h2{font-size:clamp(24px,2.6vw,32px)}h3{font-size:18px;font-weight:600;letter-spacing:-.005em}
p{margin:0 0 1em;max-width:66ch}a{color:inherit}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.wrap{max-width:1180px;margin:0 auto}
.band{padding:clamp(48px,6vw,80px) max(5vw,20px)}
.alt{background:var(--alt)}
.muted{color:var(--muted)}.lede{font-size:18px;color:var(--muted)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 22px;border-radius:8px;font:600 16px/1.1 Inter,sans-serif;text-decoration:none;border:1.5px solid transparent;cursor:pointer;text-align:center;transition:background .2s,border-color .2s}
.btn-g{background:var(--gold);color:#04152F}.btn-g:hover{background:#e0b97f}
.btn-n{background:var(--navy);color:#fff}.btn-n:hover{background:#0d2a55}
.btn-w{border-color:rgba(255,255,255,.45);color:#fff;background:transparent}.btn-w:hover{background:rgba(255,255,255,.1)}
.btn-s{border-color:var(--line);background:#fff;color:var(--ink)}.btn-s:hover{border-color:var(--ink)}
:focus-visible{outline:3px solid #6aa8ff;outline-offset:3px}
.page-hero{background:var(--navy);color:#fff;padding:clamp(40px,5vw,64px) max(5vw,20px)}
.page-hero .lede{color:#c9d2e3;max-width:60ch}
.crumbs{font-size:13.5px;color:#b9c3d6;margin-bottom:14px}.crumbs a{color:#e8c890;text-decoration:none}
.cta-row{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px}
.card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:22px;display:flex;flex-direction:column}
.card p{color:var(--muted);font-size:15px}
.card .go{margin-top:auto;font-weight:600;text-decoration:none;color:var(--ink);display:inline-flex;gap:6px;align-items:center;border-bottom:2px solid var(--gold);align-self:flex-start;padding-bottom:2px}
.card .kicker{font-size:13px;font-weight:600;color:var(--gold-ink);margin-bottom:6px}
.sec-head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:14px;margin-bottom:26px}
.sec-head p{margin:0}
.roadmap{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;counter-reset:r}
.roadmap li{counter-increment:r;border-top:3px solid var(--line);padding-top:14px}
.roadmap li::before{content:counter(r);display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--navy);color:#fff;font-weight:600;font-size:14px;margin-bottom:10px}
.roadmap p{color:var(--muted);font-size:15px;margin:0}
.note{border-inline-start:3px solid var(--gold);background:#FBF8F2;padding:14px 18px;border-radius:0 10px 10px 0;font-size:15px;margin:22px 0;max-width:80ch}
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,64px);align-items:start}
.ticks{list-style:none;padding:0;margin:0}
.ticks li{padding:12px 0;border-bottom:1px solid var(--line);display:grid;grid-template-columns:18px minmax(0,1fr);gap:12px;font-size:15.5px}
.ticks li::before{content:"";width:10px;height:10px;margin-top:8px;background:var(--gold);border-radius:2px}
/* forms */
.fcard{background:#fff;border:1px solid var(--line);border-radius:16px;padding:clamp(20px,3vw,30px)}
.fgrid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 16px}
.f{display:flex;flex-direction:column}.f.full{grid-column:1/-1}
.f label{font-size:14.5px;font-weight:500;margin-bottom:6px}
.f input,.f select,.f textarea{width:100%;min-height:48px;border:1px solid var(--line);border-radius:10px;background:#fff;color:var(--ink);font:16px Inter,sans-serif;padding:0 12px}
.f textarea{min-height:96px;padding:10px 12px;resize:vertical}
.f input:focus,.f select:focus,.f textarea:focus{outline:2px solid var(--gold);border-color:var(--gold)}
.f .em{display:none;color:var(--err);font-size:13px;margin-top:4px}.f.bad input,.f.bad select{border-color:var(--err)}.f.bad .em{display:block}
.f small{color:var(--muted);font-size:13px;margin-top:4px}
.chk{display:grid;grid-template-columns:22px minmax(0,1fr);gap:10px;font-size:14px;margin-top:6px;align-items:start}.chk input{width:20px;height:20px;margin:2px 0 0;accent-color:var(--navy)}
.fnote{font-size:13.5px;color:var(--muted);margin:14px 0 0}
.fmsg{border-radius:10px;padding:12px 14px;font-size:15px;margin-top:14px}
.fmsg.ok{background:#E8F5EE;color:#0f5132}.portal-offer{margin-top:14px;border:1px solid var(--line,#E1E5EC);border-radius:12px;padding:16px}.po-h{margin:0 0 4px;font-weight:600;font-size:16px}.po-t{margin:0 0 12px;font-size:14px;color:#4f5b6e}.po-b{display:flex;flex-wrap:wrap;gap:10px}.po-b .btn{flex:1 1 180px}.fmsg.err{background:#FEF3F2;color:#7a1d16}.fmsg.prev{background:#FFF6E6;color:#5a4410}
.fcard .btn[disabled]{opacity:.6;cursor:not-allowed}
/* footer */
.sfoot{background:#020d1f;color:#c3cbdb;font-size:14px;padding:52px max(5vw,20px) 40px}
.sfoot a{text-decoration:none;color:inherit}.sfoot a:hover{text-decoration:underline}
.fgrid{display:grid;grid-template-columns:1.5fr repeat(5,minmax(0,1fr));gap:28px}
.sfoot h4{margin:0 0 12px;font:600 15px Inter,sans-serif;color:#fff}
.sfoot ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.fbrand p{margin:14px 0 0}.fbrand small{color:#93a0b8}
.badges{display:flex;flex-wrap:wrap;gap:14px 28px;align-items:center;margin-top:34px;padding-top:24px;border-top:1px solid #1d2a45}
.badges a{display:inline-flex;align-items:center;gap:10px;color:#fff;font-weight:600}
.nmls-box{border:2px solid #fff;padding:2px 7px;font-weight:700;font-size:12px;letter-spacing:.04em}
.disc{font-size:12.5px;color:#93a0b8;margin-top:16px}.disc p{max-width:125ch;margin:0 0 8px}
.lang-note{background:#F6EEDF;color:#4a3a14;font-size:14px;padding:10px max(5vw,20px);text-align:center}
@media(max-width:1000px){.fgrid{grid-template-columns:repeat(3,minmax(0,1fr))}.fbrand{grid-column:1/-1}.roadmap{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:700px){.split,.fgrid2{grid-template-columns:minmax(0,1fr)}.fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}.roadmap{grid-template-columns:minmax(0,1fr)}h1{font-size:30px}.cta-row .btn{flex:1 1 100%}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
"""

def shared_js(es_dict, extra=""):
    return """<script>
{
/* ===== Settings: shared by every page ===== */
const SUBMIT_URL = "https://services.leadconnectorhq.com/hooks/vrxUXCtGWrYnm26UlvR8/webhook-trigger/3RQr82BocwCiSjayjmwx";          // GoHighLevel inbound webhook (same workflow as the questionnaire). Empty = preview mode.
async function ceSend(url, obj) {
  // one readable text block with every answer, so GHL can save it in a single note variable: {{inboundWebhookRequest.summary}}
  if (!obj.summary) { obj = Object.assign({}, obj); obj.summary = Object.keys(obj).filter(k => obj[k] !== "" && obj[k] != null && typeof obj[k] !== "object").map(k => k + ": " + obj[k]).join("\\n"); }
  // 1) normal JSON post to the GoHighLevel inbound webhook
  try { const r = await fetch(url, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(obj), keepalive: true}); return r.ok; }
  catch (e) {
    // 2) the browser blocked reading GHL's reply (CORS) or the network hiccuped: resend as a plain form post, which browsers always allow
    try { const flat = {}; Object.keys(obj).forEach(k => flat[k] = obj[k] == null ? "" : String(obj[k]));
      await fetch(url, {method: "POST", mode: "no-cors", body: new URLSearchParams(flat), keepalive: true}); return true; }
    catch (e2) { return false; }
  }
}
const BOOKING_URL = "/book";         // active scheduling calendar (GoHighLevel mortgage consultation)
const PREAPPROVAL_URL = "/get-pre-approved";     // approved United 1 Mortgage application
const FALLBACK = {booking: "%s/m/bookings", preapproval: "%s/get-pre-approved"};  // current working pages until the approved links are set
/* =========================================== */
const LINK = {booking: BOOKING_URL || FALLBACK.booking, preapproval: PREAPPROVAL_URL || FALLBACK.preapproval};
document.querySelectorAll("[data-link]").forEach(a => { if (LINK[a.dataset.link]) a.href = LINK[a.dataset.link]; });

/* desktop dropdowns */
const megaBtns = [...document.querySelectorAll(".xnav>li>button")];
function closeMegas(except) { megaBtns.forEach(b => { if (b !== except) { b.setAttribute("aria-expanded", "false"); document.getElementById(b.getAttribute("aria-controls")).classList.remove("open"); } }); }
megaBtns.forEach(b => {
  const panel = document.getElementById(b.getAttribute("aria-controls"));
  let hoverAt = 0;
  b.addEventListener("click", e => { e.stopPropagation(); const isOpen = b.getAttribute("aria-expanded") === "true"; const open = !isOpen || Date.now() - hoverAt < 400; closeMegas(b); b.setAttribute("aria-expanded", open); panel.classList.toggle("open", open); });
  b.parentElement.addEventListener("mouseenter", () => { if (matchMedia("(hover:hover)").matches) { hoverAt = Date.now(); closeMegas(b); b.setAttribute("aria-expanded", "true"); panel.classList.add("open"); } });
  b.parentElement.addEventListener("mouseleave", () => { if (matchMedia("(hover:hover)").matches) { b.setAttribute("aria-expanded", "false"); panel.classList.remove("open"); } });
});
document.addEventListener("click", e => { if (!e.target.closest(".xnav")) closeMegas(); });
document.addEventListener("keydown", e => { if (e.key === "Escape") { closeMegas(); setMenu(false); } });

/* mobile menu */
const mbtn = document.querySelector(".menu-btn"), mmenu = document.getElementById("mmenu");
function setMenu(open) { if (!mbtn) return; mmenu.classList.toggle("open", open); mbtn.setAttribute("aria-expanded", open); mbtn.setAttribute("aria-label", open ? "Close menu" : "Open menu"); document.body.classList.toggle("menu-open", open); }
if (mbtn) mbtn.addEventListener("click", () => setMenu(!mmenu.classList.contains("open")));
document.querySelectorAll(".mrow[aria-controls]").forEach(r => r.addEventListener("click", () => { const open = r.getAttribute("aria-expanded") !== "true"; r.setAttribute("aria-expanded", open); document.getElementById(r.getAttribute("aria-controls")).classList.toggle("open", open); }));
mmenu && mmenu.addEventListener("click", e => { if (e.target.closest("a")) setMenu(false); });

/* forms -> GoHighLevel */
document.querySelectorAll("form[data-form]").forEach(form => {
  let sid = null, sending = false;
  form.addEventListener("submit", async e => {
    e.preventDefault(); if (sending) return;
    form.querySelectorAll(".f.bad").forEach(f => f.classList.remove("bad"));
    let ok = true;
    form.querySelectorAll("[required]").forEach(el => {
      if (el.disabled || el.closest("[hidden]")) return;
      let bad = el.type === "checkbox" ? !el.checked : !el.value.trim();
      if (!bad && el.type === "email") bad = !/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(el.value.trim());
      if (!bad && el.type === "tel") bad = el.value.replace(/\\D/g, "").length < 10;
      if (bad) { ok = false; (el.closest(".f") || el.parentElement).classList.add("bad"); }
    });
    const msg = form.querySelector(".fmsg") || form.appendChild(Object.assign(document.createElement("p"), {className: "fmsg"}));
    msg.setAttribute("role", "status");
    if (!ok) { msg.className = "fmsg err"; msg.textContent = T("Please complete the highlighted fields."); const f = form.querySelector(".f.bad input,.f.bad select,.f.bad textarea"); f && f.focus(); return; }
    if (!sid) sid = crypto.randomUUID ? crypto.randomUUID() : Date.now().toString(36) + Math.random().toString(36).slice(2);
    const data = {formType: form.dataset.form, submissionId: sid, page: location.pathname, language: lang, submittedAt: new Date().toISOString()};
    [...form.elements].forEach(el => { if (!el.name || el.disabled || el.closest("[hidden]")) return; if ((el.type === "checkbox" || el.type === "radio") && !el.checked) return; if (el.value.trim()) data[el.name] = el.value.trim(); });
    if (!SUBMIT_URL) { msg.className = "fmsg prev"; msg.textContent = T("Preview only: this form isn't connected yet, so nothing was sent."); return; }
    const btn = form.querySelector("button[type=submit]"); const label = btn.textContent; sending = true; btn.disabled = true; btn.textContent = T("Sending…");
    try { if (!(await ceSend(SUBMIT_URL, data))) throw 0;
      msg.className = "fmsg ok"; msg.textContent = T(form.dataset.ok || "Thanks. We received your request and will contact you within one business day."); form.querySelectorAll("input:not([type=hidden]):not([type=checkbox]),textarea").forEach(i => i.value = ""); sid = null;
      try { sessionStorage.setItem("ce-prefill", JSON.stringify({fn: data.firstName || "", ln: data.lastName || "", em: data.email || "", ph: data.phone || ""})); } catch (_) {}
      if (!/PortalSignup$/.test(form.dataset.form || "") && !form.querySelector(".portal-offer")) {
        const po = document.createElement("div"); po.className = "portal-offer";
        po.innerHTML = '<p class="po-h"></p><p class="po-t"></p><div class="po-b"><a class="btn btn-n" href="/client-signup"></a><a class="btn btn-s" href="/agent-signup"></a></div>';
        po.querySelector(".po-h").textContent = T("Create your portal account?");
        po.querySelector(".po-t").textContent = T("Track your request, upload documents and message your advisor. We've filled in your details.");
        const [c, a] = po.querySelectorAll("a"); c.textContent = T("Client account"); a.textContent = T("I'm a real estate agent");
        msg.after(po);
      }
    } catch (_) { msg.className = "fmsg err"; msg.textContent = T("We couldn't send your request, so nothing was saved. Please try again, or call Customer Care at (571) 582-5005."); }
    sending = false; btn.disabled = false; btn.textContent = label;
  });
  form.addEventListener("input", e => { const f = e.target.closest(".f"); f && f.classList.remove("bad"); });
});

%s
%s
}
</script>""" % (BASE, BASE, engine_js(es_dict), extra)

def page(title, current, body, mbar_html, es, extra_js="", extra_css=""):
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
/* VOICE: plain-language resource center for a mortgage and real estate firm; calm, specific, no hype.
   IDEA: each hub is a signpost: pick what you want to do next, see the steps, take one clear action.
   PICTURE: path cards and numbered roadmaps; the forms themselves on the action sections.
   COLOUR and TYPE: navy #04152F header and footer, white and soft-gray pages, champagne-gold #D0A466 for primary actions; Montserrat + Inter.
   LAYOUT: utility bar, mega-menu header, navy page hero, alternating sections, compliance footer, page-specific mobile actions. */
%s%s%s
</style>
</head>
<body class="has-mbar">
%s
<p class="lang-note" id="lang-note" role="note" hidden></p>
<main>%s</main>
%s
<div class="mbar">%s</div>
%s
</body>
</html>""" % (title, PAGE_CSS, nav_css(), extra_css, header(current), body, footer(), mbar_html, shared_js(es, extra_js))


def nav_js(booking_fallback=True):
    """Dropdowns, mobile menu and [data-link] buttons, for pages that keep their own script."""
    m = re.search(r"/\* desktop dropdowns \*/.*?mmenu && mmenu\.addEventListener\([^\n]*\n", shared_js({}), re.S).group(0)
    return """<script>
{
/* Booking and preapproval links used by the site navigation. Set the approved links here. */
const BOOKING_URL = "/book";       // active scheduling calendar (GoHighLevel mortgage consultation)
const PREAPPROVAL_URL = "/get-pre-approved";   // approved United 1 Mortgage application
const LINK = {booking: BOOKING_URL || "%s/m/bookings", preapproval: PREAPPROVAL_URL || "%s/get-pre-approved"};
document.querySelectorAll("[data-link=booking],[data-link=preapproval]").forEach(a => a.href = LINK[a.dataset.link]);
%s}
</script>""" % (BASE, BASE, m)

def footer_cols_html():
    """Footer link columns for pages that keep their own footer styles."""
    cols = "".join('<div><h4><a href="%s">%s</a></h4><ul>%s</ul></div>' % (url, label, "".join('<li><a href="%s">%s</a></li>' % (u, t) for g, its in groups for t, u, d in its)) for label, url, groups in NAV[1:])
    return cols


def engine_js(dicts):
    """13-language engine shared by every page (same behaviour as the homepage)."""
    return """
/* ===== Languages: 13, translated in place; legal disclosures (.disc) stay in English ===== */
const META = %s;
const FONTS = %s;
const DICT = %s;
let lang = "en";
try { const v = localStorage.getItem("ce-lang"); if (v && META[v]) lang = v; } catch (e) {}
const LOW = {}; const lookup = (d, k) => { if (d[k]) return d[k]; if (!LOW[lang]) { LOW[lang] = {}; for (const x in d) LOW[lang][x.toLowerCase()] = d[x]; } return LOW[lang][k.toLowerCase()]; };
const T = k => (lang !== "en" && DICT[lang] && lookup(DICT[lang], k)) || k;
window.ceT = T;
const orig = new WeakMap(), origAttr = new WeakMap(), loadedF = {};
function loadFont(l) { const f = FONTS[l]; if (!f || loadedF[f]) return; loadedF[f] = 1; const k = document.createElement("link"); k.rel = "stylesheet"; k.href = "https://fonts.googleapis.com/css2?family=" + f + ":wght@400;500;600;700&display=swap"; document.head.appendChild(k); }
function apply(root) {
  const d = DICT[lang] || {};
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const p = n.parentElement; if (!p || p.closest("script,style,select,.disc")) continue;
    if (!orig.has(n)) orig.set(n, n.nodeValue);
    const src = orig.get(n), key = src.trim().replace(/\\s+/g, " ");
    const tr = lang !== "en" ? lookup(d, key) : null; n.nodeValue = tr ? src.replace(src.trim(), tr) : src;
  }
  root.querySelectorAll("[aria-label],[alt],[placeholder]").forEach(el => {
    if (el.closest(".disc")) return;
    if (!origAttr.has(el)) origAttr.set(el, {"aria-label": el.getAttribute("aria-label"), alt: el.getAttribute("alt"), placeholder: el.getAttribute("placeholder")});
    const o = origAttr.get(el);
    for (const a in o) { const v = o[a]; if (v == null) continue; el.setAttribute(a, lang !== "en" && d["@" + v] ? d["@" + v] : v); }
  });
}
function setLang(l) {
  if (!META[l]) l = "en"; lang = l;
  const m = META[l], root = document.documentElement;
  root.lang = m.tag; root.dir = m.dir;
  const intl = !!FONTS[l]; root.classList.toggle("intl", intl);
  root.style.setProperty("--lf", intl ? '"' + FONTS[l].replace(/\\+/g, " ") + '"' : "Inter");
  loadFont(l);
  try { localStorage.setItem("ce-lang", l); } catch (e) {}
  apply(document.body);
  document.querySelectorAll("[data-lang-sel],[data-lang]").forEach(x => { x.value = l; });
  document.querySelectorAll(".lp-code").forEach(c => { c.textContent = (l === "prs" ? "FA-AF" : l).toUpperCase(); });
  const note = document.getElementById("lang-note"), dd = DICT[l] || {};
  if (note) { if (l === "en" || !dd["#NOTICE"]) note.hidden = true; else { note.hidden = false; note.textContent = dd["#NOTICE"]; note.lang = m.tag; } }
}
window.ceApply = r => { if (lang !== "en") apply(r || document.body); };
document.querySelectorAll("[data-lang-sel],[data-lang]").forEach(x => x.addEventListener("change", () => setLang(x.value)));
setLang(lang);
""" % (META, FONTS, json.dumps(dicts, ensure_ascii=False))
