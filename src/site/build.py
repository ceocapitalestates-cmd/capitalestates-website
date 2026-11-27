import re, json, os
from common import page
import pages_a as A, pages_b as B, pages_c as PC, pages_d as PD, pages_e as PE
ES = json.load(open('es.json')) if os.path.exists('es.json') else {}
exec(open('/home/claude/i18n/core_all.py').read())
DICTS = {l: dict(d) for l, d in CORE_DICT.items()}
DICTS['es'] = {**CORE_DICT['es'], **ES}
from contact_i18n import EXTRA
from portal_i18n import EXTRA as EXTRA2
from flow_i18n import EXTRA as EXTRA3
for _l,_d in EXTRA3.items():
    for _k,_v in _d.items(): DICTS.setdefault(_l,{}).setdefault(_k,_v)
ES = {**EXTRA3['es'], **ES}
for _l,_d in EXTRA2.items():
    for _k,_v in _d.items(): DICTS.setdefault(_l,{}).setdefault(_k,_v)
ES = {**EXTRA2['es'], **ES}
for _l,_d in EXTRA.items():
    for _k,_v in _d.items(): DICTS.setdefault(_l,{}).setdefault(_k,_v)
ES = {**EXTRA['es'], **ES}
SPEC = [
 ("buy-and-sell.html", "Buy or Sell a Home — Capital Estates", "Buy & sell", A.BUY, A.BUY_MBAR, "", ""),
 ("homes-for-sale.html", "Homes for Sale — Capital Estates", "Buy & sell", A.HOMES, A.HOMES_MBAR, A.HOMES_JS, A.HOMES_CSS),
 ("investor-services.html", "Financing for Real Estate Investors — Capital Estates", "Investors", B.INVEST, B.INVEST_MBAR, B.INVEST_JS, B.INVEST_CSS),
 ("renovation.html", "Plan and Finance Your Renovation — Capital Estates", "Renovation", B.RENO, B.RENO_MBAR, B.RENO_JS, ""),
 ("book.html", "Book a Free Strategy Call — Capital Estates", "", PE.BOOK, PE.BOOK_MBAR, "", PE.EMBED_CSS),
 ("get-pre-approved.html", "Get Pre-Approved — Capital Estates", "", PE.PREAPPROVE, PE.PREAPPROVE_MBAR, "", PE.EMBED_CSS),
 ("get-pre-approved-next.html", "Continue to Your Secure Application — Capital Estates", "", PE.NEXT, PE.NEXT_MBAR, PE.NEXT_JS, PE.EMBED_CSS),
 ("client-signup.html", "Create Your Client Portal Account — Capital Estates", "", PD.CLIENT_SIGNUP, PD.MBAR_C, PD.LINKS_JS, ""),
 ("agent-signup.html", "Join the Agent Portal — Capital Estates", "", PD.AGENT_SIGNUP, PD.MBAR_A, PD.LINKS_JS, ""),
 ("contact.html", "Contact Capital Estates — Vienna, VA", "", PC.CONTACT, PC.CONTACT_MBAR, "", ""),
 ("privacy-policy.html", "Privacy Policy — Capital Estates", "", PC.legal("Privacy Policy","privacy-policy"), PC.LEGAL_MBAR, "", PC.LEGAL_CSS),
 ("terms-of-services.html", "Terms of Services — Capital Estates", "", PC.legal("Terms of Services","terms-of-services"), PC.LEGAL_MBAR, "", PC.LEGAL_CSS),
 ("learn.html", "Mortgage & Homeownership Learning Center — Capital Estates", "Learn", B.LEARN, B.LEARN_MBAR, B.LEARN_JS, B.LEARN_CSS),
]
keys = set()
os.makedirs('/home/claude/site/out', exist_ok=True)
JS_STRINGS = ["Please complete the highlighted fields.","Preview only: this form isn't connected yet, so nothing was sent.","Sending…","Thanks. We received your request and will contact you within one business day.","We couldn't send your request, so nothing was saved. Please try again, or call Customer Care at (571) 582-5005.",
 "bd","ba","sq ft","home","homes","Photo on the detail page","Listing courtesy of","View details","Photos not provided","Information deemed reliable but not guaranteed.","Request property information","Request a tour","Tour request for","Information request for","listing","Tell us what you're looking for","Connect with an agent","Active","Pending","Coming soon",
 "Thanks. Your tour request was received. It isn't a confirmed appointment; we'll contact you to confirm a time.","Thanks. Your investor financing review request was received. A member of our mortgage team will follow up within one business day."]
for fn, title, cur, body, mbar, js, css in SPEC:
    html = page(title, cur, body, mbar, DICTS, js, css)
    open('/home/claude/site/out/' + fn, 'w').write(html)
    for m in re.finditer(r'<(\w+)[^>]*\sdata-i(?:\s[^>]*)?>([^<]*)</\1>', html): keys.add(re.sub(r'\s+',' ',m.group(2)).strip().replace('&amp;','&'))
    for m in re.finditer(r'(?:placeholder|aria-label)="([^"]+)"', html): keys.add('@' + m.group(1).replace('&amp;','&'))
keys |= set(JS_STRINGS)
missing = sorted(k for k in keys if k and k not in ES and not k.startswith('@data:'))
json.dump(missing, open('missing.json','w'), ensure_ascii=False, indent=0)
print(len(keys), "keys;", len(missing), "missing ES")
