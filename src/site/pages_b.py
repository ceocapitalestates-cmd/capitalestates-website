from common import BASE, CC_TEL, CC_NUM
from pages_a import contact_fields, consent, STATES_ALL

# ------------------------------------------------------------------ INVESTORS
def strat(id_, kicker, title, used, prep):
    return """<article class="card strat" id="%s" data-strategy="%s"><div class="kicker" data-i>%s</div><h3 data-i>%s</h3><p>%s</p><h4 class="prep" data-i>What to prepare</h4><ul class="ticks sm">%s</ul><a class="go" href="#review" data-pick="%s"><span data-i>Request an investor financing review</span> →</a></article>""" % (id_, id_, kicker, title, used, "".join("<li><span>%s</span></li>" % p for p in prep), id_)

INVEST = """
<section class="page-hero"><div class="wrap">
 <div class="crumbs"><a href="%(B)s/" data-i>Home</a> / <span data-i>Investors</span></div>
 <h1 data-i>Financing for Real Estate Investors</h1>
 <p class="lede" data-i>Explore financing based on what you plan to do with the property—buy a rental, renovate and resell, refinance, or acquire commercial real estate.</p>
 <div class="cta-row"><a class="btn btn-g" href="#review" data-i>Request an investor financing review</a></div>
</div></section>

<section class="band"><div class="wrap">
 <div class="sec-head"><div><h2 data-i>Choose your strategy</h2><p class="lede" data-i>What each option is for, what to prepare and how to start.</p></div></div>
 <div class="cards">%(CARDS)s</div>
 <p class="note">Availability, terms and qualification depend on the property, the borrower and current program guidelines. Our mortgage team will confirm which options fit your deal. We don't publish rates, leverage, down payments or closing timelines here because they change and depend on your situation.</p>
</div></section>

<section class="band alt" id="review"><div class="wrap split">
 <div>
  <h2 id="rev-h" data-i>Request an investor financing review</h2>
  <p class="lede" data-i>Tell us about the property and your plan. A member of our mortgage team will review it and follow up.</p>
  <p class="note" data-i>A review request is not a loan application or a lending decision.</p>
  <p class="muted">Prefer to talk first? Call Customer Care at <a href="tel:%(CCT)s">%(CCN)s</a>.</p>
 </div>
 <form class="fcard" data-form="investorReview" novalidate aria-labelledby="rev-h" data-ok="Thanks. Your investor financing review request was received. A member of our mortgage team will follow up within one business day.">
  <div class="fgrid2">%(CONTACT)s
   <div class="f"><label for="i-st" data-i>Property state</label><select id="i-st" name="state" required>%(ST)s</select><span class="em" data-i>Required.</span></div>
   <div class="f"><label for="i-city" data-i>City or county</label><input id="i-city" name="city" required><span class="em" data-i>Required.</span></div>
   <div class="f"><label for="i-type" data-i>Property type</label><select id="i-type" name="propertyType" required><option value="" data-i>Select</option><option data-i>Single-family</option><option data-i>2–4 units</option><option data-i>Condo or townhouse</option><option data-i>Multifamily (5+ units)</option><option data-i>Mixed-use</option><option data-i>Retail, office or industrial</option><option data-i>Other</option></select><span class="em" data-i>Required.</span></div>
   <div class="f"><label for="i-strat" data-i>Strategy</label><select id="i-strat" name="strategy" required><option value="" data-i>Select</option><option value="rental" data-i>Rental property &amp; DSCR</option><option value="fixflip" data-i>Fix-and-flip &amp; hard money</option><option value="bridge" data-i>Bridge financing</option><option value="refinance" data-i>Investor refinance</option><option value="commercial" data-i>Commercial lending</option></select><span class="em" data-i>Required.</span></div>
   <div class="f"><label for="i-val" data-i>Estimated purchase price or value</label><input id="i-val" name="priceOrValue" inputmode="numeric" placeholder="$" required><span class="em" data-i>Required.</span></div>
   <div class="f"><label for="i-amt" data-i>Requested financing amount</label><input id="i-amt" name="requestedAmount" inputmode="numeric" placeholder="$" required><span class="em" data-i>Required.</span></div>
   <div class="f" data-for="rental refinance commercial" hidden><label for="i-rent" data-i>Estimated monthly rent</label><input id="i-rent" name="monthlyRent" inputmode="numeric" placeholder="$"><small data-i>All units combined. Optional.</small></div>
   <div class="f" data-for="fixflip bridge" hidden><label for="i-rehab" data-i>Rehab budget</label><input id="i-rehab" name="rehabBudget" inputmode="numeric" placeholder="$"></div>
   <div class="f" data-for="fixflip" hidden><label for="i-arv" data-i>Estimated after-repair value</label><input id="i-arv" name="afterRepairValue" inputmode="numeric" placeholder="$"></div>
   <div class="f" data-for="bridge" hidden><label for="i-exit" data-i>How will you repay the bridge loan?</label><select id="i-exit" name="exitPlan"><option data-i>Sale of a property</option><option data-i>Refinance into long-term financing</option><option data-i>Not sure yet</option></select></div>
   <div class="f full"><label for="i-notes" data-i>Anything else we should know?</label><textarea id="i-notes" name="notes"></textarea></div>
   %(CONSENT)s
  </div>
  <button class="btn btn-n" type="submit" style="margin-top:16px;width:100%%" data-i>Request an investor financing review</button>
 </form>
</div></section>
""" % {"B": BASE, "CCT": CC_TEL, "CCN": CC_NUM, "ST": STATES_ALL, "CONTACT": contact_fields().replace("{p}", "i-"), "CONSENT": consent(""), "CARDS": "".join([
  strat("rental", "Buy and hold", "Rental Property & DSCR", "For buying or refinancing a property you rent out. Some programs, often called DSCR loans, look mainly at whether the property's rent covers its debt payments rather than your personal income.",
        ["Property address and type", "Current leases or a rent estimate", "Purchase price or estimated value", "Entity documents if you buy through an LLC", "Bank statements showing reserves"]),
  strat("fixflip", "Renovate and resell", "Fix-and-Flip & Hard Money", "Short-term financing to buy and renovate a property you plan to sell. Approval usually leans on the property and your plan more than your income.",
        ["Purchase contract or target property", "Scope of work and rehab budget", "After-repair value estimate with comparable sales", "Your renovation track record", "Your plan and timeline to sell"]),
  strat("bridge", "Short term", "Bridge Financing", "Temporary financing that covers a gap, such as buying before a sale closes or before long-term financing is in place.",
        ["Details of the property you're buying", "How and when you'll repay: a sale or a refinance", "Estimated values and current loan balances", "Your target timeline"]),
  strat("refinance", "Existing property", "Investor Refinance", "Refinance an investment property to change your rate or term, or to take cash out for your next project.",
        ["Current mortgage statement", "Leases or a rent roll", "Estimated property value", "Insurance and property tax details"]),
  strat("commercial", "Commercial real estate", "Commercial Lending", "Financing to buy or refinance commercial property such as multifamily (5+ units), mixed-use, retail, office or industrial.",
        ["Rent roll and operating statements", "Purchase contract or estimated value", "Entity and ownership documents", "Business financials if your business occupies the property"]),
])}
INVEST_MBAR = '<a class="btn btn-g" href="#review" data-i>Request a review</a>'
INVEST_CSS = ".strat .prep{font:600 14px Inter,sans-serif;margin:4px 0 4px}.ticks.sm li{font-size:14.5px;padding:8px 0}.strat .go{margin-top:16px}"
INVEST_JS = r"""
/* Show only strategies confirmed by the mortgage team. Remove an id here to hide its card and form option. */
const OFFERED = ["rental", "fixflip", "bridge", "refinance", "commercial"];
document.querySelectorAll("[data-strategy]").forEach(c => c.hidden = !OFFERED.includes(c.dataset.strategy));
const sel = document.getElementById("i-strat");
[...sel.options].forEach(o => { if (o.value && !OFFERED.includes(o.value)) o.remove(); });
function strategyFields() { document.querySelectorAll("[data-for]").forEach(f => { f.hidden = !f.dataset.for.split(" ").includes(sel.value); }); }
sel.addEventListener("change", strategyFields);
document.querySelectorAll("[data-pick]").forEach(a => a.addEventListener("click", () => { sel.value = a.dataset.pick; strategyFields(); }));
const qs = new URLSearchParams(location.search).get("strategy"); if (qs && OFFERED.includes(qs)) { sel.value = qs; }
strategyFields();
document.querySelectorAll("input[inputmode=numeric]").forEach(i => i.addEventListener("blur", () => { const v = parseFloat(i.value.replace(/[^0-9.]/g, "")); i.value = isNaN(v) ? "" : "$" + Math.round(v).toLocaleString("en-US"); }));
"""

# ------------------------------------------------------------------ RENOVATION
RENO = """
<section class="page-hero"><div class="wrap">
 <div class="crumbs"><a href="%(B)s/" data-i>Home</a> / <span data-i>Renovation</span></div>
 <h1 data-i>Plan and Finance Your Renovation</h1>
 <p class="lede" data-i>Start with the scope of work and your budget. Then explore financing options based on whether you already own the property or plan to buy it.</p>
 <div class="cta-row"><a class="btn btn-g" href="#discuss" data-i>Discuss renovation financing</a></div>
</div></section>

<section class="band"><div class="wrap">
 <div class="cards">
  <article class="card" id="own"><div class="kicker" data-i>You own the home</div><h3 data-i>Renovate a Home You Own</h3>
   <p>If you have equity, ask about a <b>home equity line of credit (HELOC)</b> when you want to draw funds as the work progresses, or a <b>cash-out refinance</b> when you'd rather replace your mortgage and take a lump sum. A <b>renovation loan</b> can make sense when the work is large and the improved value matters.</p>
   <a class="go" href="#discuss" data-path="own"><span data-i>Discuss renovation financing</span> →</a></article>
  <article class="card" id="buy"><div class="kicker" data-i>You're buying</div><h3 data-i>Buy and Renovate</h3>
   <p>Where offered, a <b>renovation loan</b> can combine the purchase price and the cost of improvements in one mortgage, based on the home's expected value after the work. Plan your scope and contractor estimates before you make an offer.</p>
   <a class="go" href="#discuss" data-path="buy"><span data-i>Discuss renovation financing</span> →</a></article>
  <article class="card" id="rehab"><div class="kicker" data-i>Investment property</div><h3 data-i>Rehab an Investment Property</h3>
   <p>Renovating a rental or a property to resell? <b>Investor rehab financing</b>, such as fix-and-flip or bridge loans, is reviewed by our investor team.</p>
   <a class="go" href="%(B)s/investor-services?strategy=fixflip#review"><span data-i>Request an investor financing review</span> →</a></article>
 </div>
</div></section>

<section class="band alt" id="checklist"><div class="wrap split">
 <div>
  <h2 data-i>Project checklist</h2>
  <p class="lede" data-i>Have these ready before you talk financing.</p>
 </div>
 <ul class="ticks">
  <li><span><b>Scope of work.</b> List each room or system, the finishes you want and the permits it may need.</span></li>
  <li><span><b>Contractor estimates.</b> Get written, itemized bids from licensed and insured contractors. Two or three bids make comparison easier.</span></li>
  <li><span><b>Contingency funds.</b> Set aside a cushion for surprises behind walls and price changes. Many homeowners plan 10%% to 20%% of the project budget.</span></li>
  <li><span><b>Timing.</b> Allow for permits, material lead times and where you'll live during the work. Some renovation loans pay contractors in stages as work is completed.</span></li>
 </ul>
</div></section>

<section class="band" id="discuss"><div class="wrap split">
 <div>
  <h2 id="ren-h" data-i>Discuss renovation financing</h2>
  <p class="lede" data-i>Share your project and a loan officer will walk you through options.</p>
  <p class="note">We provide financing guidance only. Capital Estates does not perform, manage or guarantee contracting or construction work; hire licensed, insured contractors directly.</p>
 </div>
 <form class="fcard" data-form="renovationFinancing" novalidate aria-labelledby="ren-h">
  <div class="fgrid2">%(CONTACT)s
   <div class="f"><label for="r-path" data-i>Your project</label><select id="r-path" name="renovationPath" required><option value="" data-i>Select</option><option value="own" data-i>Renovate a home I own</option><option value="buy" data-i>Buy and renovate</option><option value="rehab" data-i>Rehab an investment property</option></select><span class="em" data-i>Required.</span></div>
   <div class="f"><label for="r-st" data-i>Property state</label><select id="r-st" name="state">%(ST)s</select></div>
   <div class="f"><label for="r-bud" data-i>Estimated project budget</label><input id="r-bud" name="projectBudget" inputmode="numeric" placeholder="$"></div>
   <div class="f"><label for="r-val" data-i>Home value or purchase price</label><input id="r-val" name="valueOrPrice" inputmode="numeric" placeholder="$"></div>
   <div class="f" data-own><label for="r-bal" data-i>Current mortgage balance</label><input id="r-bal" name="currentBalance" inputmode="numeric" placeholder="$"></div>
   <div class="f"><label for="r-time" data-i>When do you want to start?</label><select id="r-time" name="timeline"><option data-i>Within 3 months</option><option data-i>3–6 months</option><option data-i>6–12 months</option><option data-i>Just exploring</option></select></div>
   %(CONSENT)s
  </div>
  <p class="fmsg prev" id="rehabRoute" hidden><span data-i>Investor rehabs are reviewed by our investor team.</span> <a href="%(B)s/investor-services?strategy=fixflip#review" data-i>Go to the investor financing review</a></p>
  <button class="btn btn-n" type="submit" id="renBtn" style="margin-top:16px;width:100%%" data-i>Discuss renovation financing</button>
 </form>
</div></section>
""" % {"B": BASE, "ST": STATES_ALL, "CONTACT": contact_fields().replace("{p}", "r-"), "CONSENT": consent("")}
RENO_MBAR = '<a class="btn btn-g" href="#discuss" data-i>Discuss financing</a>'
RENO_JS = r"""
const rp = document.getElementById("r-path");
function rpSync() { const rehab = rp.value === "rehab"; document.getElementById("rehabRoute").hidden = !rehab; document.getElementById("renBtn").hidden = rehab; document.querySelectorAll("[data-own]").forEach(e => e.hidden = rp.value === "buy"); }
rp.addEventListener("change", rpSync);
document.querySelectorAll("[data-path]").forEach(a => a.addEventListener("click", () => { rp.value = a.dataset.path; rpSync(); }));
document.querySelectorAll("input[inputmode=numeric]").forEach(i => i.addEventListener("blur", () => { const v = parseFloat(i.value.replace(/[^0-9.]/g, "")); i.value = isNaN(v) ? "" : "$" + Math.round(v).toLocaleString("en-US"); }));
rpSync();
"""

# ------------------------------------------------------------------ LEARN
def guide(id_, cats, title, summary, body, next_label, next_href, next_link=None):
    nx = ('<a class="btn btn-s" data-link="%s" href="#">' % next_link if next_link else '<a class="btn btn-s" href="%s">' % next_href) + '<span data-i>%s</span></a>' % next_label
    return """<article class="card guide" id="%s" data-cats="%s"><h3 data-i>%s</h3><p>%s</p><details><summary data-i>Read the guide</summary><div class="gbody">%s</div></details><div class="gnext">%s</div></article>""" % (id_, cats, title, summary, body, nx)

GUIDES = "".join([
 guide("g-prequal", "basics buying", "Prequalification vs. preapproval", "Two early steps that sound alike but carry different weight with sellers.",
  "<ul><li><b>Prequalification</b> is an early estimate based on what you tell a lender. Documents and credit are often not fully reviewed.</li><li><b>Preapproval</b> means the lender has reviewed your income, assets and credit and issued a letter for a specific amount.</li><li>Both are subject to final approval, an appraisal and the property meeting guidelines.</li><li>Sellers usually take a preapproval letter more seriously when comparing offers.</li></ul>",
  "Start preapproval", "", "preapproval"),
 guide("g-first", "buying", "First-time homebuyer checklist", "The steps to take before you start touring homes.",
  "<ul><li>Check your credit reports and fix any errors.</li><li>Set a monthly payment you're comfortable with, including taxes, insurance and any HOA dues.</li><li>Save for the down payment, closing costs and an emergency cushion.</li><li>Gather pay stubs, W-2s or tax returns, and bank statements.</li><li>Get preapproved, then choose a licensed real estate agent.</li><li>Ask about first-time buyer and down payment assistance programs in your state.</li></ul>",
  "Use the affordability calculator", "#calculators"),
 guide("g-calc", "basics", "Mortgage payment and affordability calculators", "How payment and affordability estimates work, and what they leave out.",
  "<ul><li>A monthly payment usually includes principal, interest, property taxes, homeowners insurance and, if required, mortgage insurance and HOA dues.</li><li>Affordability estimates compare your total monthly debts with your income (your debt-to-income ratio).</li><li>Lenders set their own limits by loan program, so treat any calculator result as a starting point.</li></ul>",
  "Use a calculator", "#calculators"),
 guide("g-costs", "buying selling", "Down payments, closing costs, and seller concessions", "What you'll need in cash, and how a seller can help.",
  "<ul><li><b>Down payment</b> requirements depend on the loan program, the property and your situation; some programs allow small or no down payments.</li><li><b>Closing costs</b> include lender fees, appraisal, title, recording and prepaid taxes and insurance. They are often estimated at 2% to 5% of the purchase price; your Loan Estimate lists them.</li><li><b>Seller concessions</b> are amounts a seller agrees to pay toward your closing costs. Loan programs limit how much is allowed.</li></ul>",
  "Book a call", "", "booking"),
 guide("g-ltv", "basics equity", "Loan-to-value and combined loan-to-value", "Two ratios lenders use to compare what you borrow with what the home is worth.",
  "<ul><li><b>LTV</b> = loan amount ÷ home value (or price) × 100. A $180,000 loan on a $200,000 home is 90% LTV.</li><li><b>CLTV</b> adds every loan on the home: (first mortgage + HELOC or second loan) ÷ value × 100.</li><li>Lower ratios generally mean more equity. Each loan program sets its own limits.</li></ul>",
  "Use the LTV calculator", "#calculators"),
 guide("g-equity", "equity", "HELOCs, refinancing, and home equity", "Ways to use the equity you've built.",
  "<ul><li><b>Home equity</b> is your home's value minus what you owe on it.</li><li>A <b>HELOC</b> is a revolving line of credit secured by your home. You draw as needed during a draw period, then repay. Rates are often variable.</li><li>A <b>cash-out refinance</b> replaces your current mortgage with a larger one and pays you the difference.</li><li>A <b>rate-and-term refinance</b> changes your rate or loan length without taking cash out.</li></ul>",
  "Explore home equity", BASE + "/get-pre-approved#heloc"),
 guide("g-close", "buying selling", "Appraisals, inspections, and closing", "What happens between an accepted offer and getting your keys.",
  "<ul><li>An <b>inspection</b> is for you: it checks the home's condition and systems.</li><li>An <b>appraisal</b> is for the lender: it estimates the home's market value.</li><li>You'll receive a <b>Closing Disclosure</b> at least three business days before closing. Compare it with your Loan Estimate.</li><li>At closing you sign the loan and transfer documents, and funds are disbursed.</li></ul>",
  "Browse homes", BASE + "/homes-for-sale"),
 guide("g-invest", "investing", "Investor financing and renovation planning", "How investor loans differ, and how to plan a rehab budget.",
  "<ul><li>Rental (DSCR) programs often focus on the property's rent compared with its payments.</li><li>Fix-and-flip and bridge loans are short term and depend on your plan to sell or refinance.</li><li>Build your budget from itemized contractor bids, then add a contingency for surprises.</li><li>Lenders may release renovation funds in stages as work is completed.</li></ul>",
  "Request an investor financing review", BASE + "/investor-services#review"),
])

LEARN = """
<section class="page-hero"><div class="wrap">
 <div class="crumbs"><a href="%(B)s/" data-i>Home</a> / <span data-i>Learn</span></div>
 <h1 data-i>Mortgage &amp; Homeownership Learning Center</h1>
 <p class="lede" data-i>Find guides, checklists, and calculators to help you plan your next step.</p>
 <div class="cta-row"><a class="btn btn-g" href="#guides" data-i>Browse guides</a><a class="btn btn-w" href="#calculators" data-i>Use a calculator</a><a class="btn btn-w" href="tel:%(CCT)s"><span data-i>Talk to Customer Care</span></a></div>
</div></section>

<section class="band" id="guides"><div class="wrap">
 <div class="chips" role="group" aria-label="Filter guides">
  <button type="button" class="chipb" aria-pressed="true" data-cat="all" data-i>All guides</button>
  <button type="button" class="chipb" aria-pressed="false" data-cat="buying" id="buying" data-i>Buying a Home</button>
  <button type="button" class="chipb" aria-pressed="false" data-cat="selling" id="selling" data-i>Selling a Home</button>
  <button type="button" class="chipb" aria-pressed="false" data-cat="basics" id="basics" data-i>Mortgage Basics</button>
  <button type="button" class="chipb" aria-pressed="false" data-cat="equity" id="equity" data-i>Refinancing &amp; Home Equity</button>
  <button type="button" class="chipb" aria-pressed="false" data-cat="investing" id="investing" data-i>Investing &amp; Renovation</button>
 </div>
 <div class="cards gcards">%(GUIDES)s</div>
</div></section>

<section class="band alt" id="calculators"><div class="wrap">
 <div class="sec-head"><div><h2 data-i>Calculators</h2><p class="lede" data-i>Results are estimates, not quotes or eligibility decisions.</p></div></div>
 <div class="calcs">
  <form class="fcard calc" id="c-pay" onsubmit="return false" aria-labelledby="cp-h">
   <h3 id="cp-h" data-i>Monthly payment</h3>
   <div class="fgrid2">
    <div class="f"><label for="cp-amt" data-i>Loan amount</label><input id="cp-amt" inputmode="numeric" placeholder="$"></div>
    <div class="f"><label for="cp-rate" data-i>Interest rate (%%)</label><input id="cp-rate" inputmode="decimal" placeholder="Rate you were quoted"></div>
    <div class="f"><label for="cp-term" data-i>Term</label><select id="cp-term"><option value="30" data-i>30 years</option><option value="20" data-i>20 years</option><option value="15" data-i>15 years</option></select></div>
    <div class="f"><label for="cp-esc" data-i>Monthly taxes, insurance, HOA</label><input id="cp-esc" inputmode="numeric" placeholder="$ optional"></div>
   </div>
   <div class="res"><span data-i>Estimated monthly payment</span><b id="cp-out">—</b></div>
  </form>
  <form class="fcard calc" id="c-aff" onsubmit="return false" aria-labelledby="ca-h">
   <h3 id="ca-h" data-i>Affordability</h3>
   <div class="fgrid2">
    <div class="f"><label for="ca-inc" data-i>Annual household income</label><input id="ca-inc" inputmode="numeric" placeholder="$"></div>
    <div class="f"><label for="ca-debt" data-i>Monthly debt payments</label><input id="ca-debt" inputmode="numeric" placeholder="$"></div>
    <div class="f"><label for="ca-down" data-i>Down payment available</label><input id="ca-down" inputmode="numeric" placeholder="$"></div>
    <div class="f"><label for="ca-rate" data-i>Interest rate (%%)</label><input id="ca-rate" inputmode="decimal" placeholder="Rate you were quoted"></div>
    <div class="f"><label for="ca-dti" data-i>Debt-to-income limit (%%)</label><input id="ca-dti" inputmode="decimal" value="36"><small data-i>A planning assumption you can change; lender limits vary by program.</small></div>
    <div class="f"><label for="ca-esc" data-i>Monthly taxes, insurance, HOA</label><input id="ca-esc" inputmode="numeric" placeholder="$ optional"></div>
   </div>
   <div class="res"><span data-i>Estimated home price</span><b id="ca-out">—</b></div>
  </form>
  <form class="fcard calc" id="c-ltv" onsubmit="return false" aria-labelledby="cl-h">
   <h3 id="cl-h" data-i>LTV and CLTV</h3>
   <div class="fgrid2">
    <div class="f"><label for="cl-val" data-i>Home value or price</label><input id="cl-val" inputmode="numeric" placeholder="$"></div>
    <div class="f"><label for="cl-first" data-i>First mortgage amount</label><input id="cl-first" inputmode="numeric" placeholder="$"></div>
    <div class="f full"><label for="cl-second" data-i>HELOC or second loan</label><input id="cl-second" inputmode="numeric" placeholder="$ optional"></div>
   </div>
   <div class="res"><span>LTV</span><b id="cl-ltv">—</b><span>CLTV</span><b id="cl-cltv">—</b></div>
  </form>
 </div>
 <p class="fnote" data-i>Estimates for illustration only. They are not rate quotes, loan offers, prequalification, approvals or commitments to lend.</p>
 <div class="cta-row"><a class="btn btn-g" data-link="preapproval" href="#" data-i>Start preapproval</a><a class="btn btn-s" href="tel:%(CCT)s"><span data-i>Talk to Customer Care</span>: %(CCN)s</a></div>
</div></section>
""" % {"B": BASE, "CCT": CC_TEL, "CCN": CC_NUM, "GUIDES": GUIDES}
LEARN_MBAR = '<a class="btn btn-g" href="#calculators" data-i>Calculators</a><a class="btn btn-s" href="tel:%s" data-i>Call Customer Care</a>' % CC_TEL
LEARN_CSS = """
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:22px}
.chipb{min-height:40px;padding:0 16px;border-radius:99px;border:1px solid var(--line);background:#fff;font:500 14.5px Inter,sans-serif;cursor:pointer;color:var(--ink)}
.chipb[aria-pressed=true]{background:var(--navy);color:#fff;border-color:var(--navy)}
.guide details{margin:4px 0 14px}.guide summary{cursor:pointer;font-weight:600;min-height:40px;display:flex;align-items:center;color:var(--gold-ink)}
.gbody ul{padding-inline-start:18px;margin:6px 0;font-size:15px;color:var(--ink)}.gbody li{margin:6px 0}
.gnext{margin-top:auto}.gnext .btn{min-height:44px;font-size:15px}
.calcs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.calc .fgrid2{grid-template-columns:minmax(0,1fr)}
.res{display:grid;grid-template-columns:1fr auto;gap:4px 12px;align-items:baseline;margin-top:16px;padding-top:14px;border-top:1px solid var(--line)}
.res b{font:700 24px Montserrat,sans-serif;text-align:end;font-variant-numeric:tabular-nums}
@media(max-width:1000px){.calcs{grid-template-columns:minmax(0,1fr)}}
"""
LEARN_JS = r"""
const money = id => { const v = document.getElementById(id).value; if (!v.trim()) return NaN; const x = parseFloat(v.replace(/[^0-9.]/g, "")); return isFinite(x) && x >= 0 ? x : NaN; };
const ok = x => isFinite(x); const usd = n => "$" + Math.round(n).toLocaleString("en-US");
const pmt = (P, r, n) => r ? P * r / (1 - (1 + r) ** -n) : P / n;
function calcs() {
  const P = money("cp-amt"), r = money("cp-rate") / 1200, n = +document.getElementById("cp-term").value * 12, esc = document.getElementById("cp-esc").value.trim() ? money("cp-esc") : 0;
  document.getElementById("cp-out").textContent = P > 0 && ok(r) && r > 0 && ok(esc) ? usd(pmt(P, r, n) + esc) : "—";
  const inc = money("ca-inc"), debt = document.getElementById("ca-debt").value.trim() ? money("ca-debt") : 0, down = document.getElementById("ca-down").value.trim() ? money("ca-down") : 0, ar = money("ca-rate") / 1200, dti = money("ca-dti") / 100, aesc = document.getElementById("ca-esc").value.trim() ? money("ca-esc") : 0;
  let out = "—";
  if (inc > 0 && ok(debt) && ok(down) && ok(ar) && ar > 0 && dti > 0 && ok(aesc)) { const pi = inc / 12 * dti - debt - aesc; if (pi > 0) { const loan = pi * (1 - (1 + ar) ** -360) / ar; out = usd(loan + down); } }
  document.getElementById("ca-out").textContent = out;
  const v = money("cl-val"), f1 = money("cl-first"), f2 = document.getElementById("cl-second").value.trim() ? money("cl-second") : 0;
  document.getElementById("cl-ltv").textContent = v > 0 && ok(f1) ? (f1 / v * 100).toFixed(1) + "%" : "—";
  document.getElementById("cl-cltv").textContent = v > 0 && ok(f1) && ok(f2) ? ((f1 + f2) / v * 100).toFixed(1) + "%" : "—";
}
document.querySelectorAll(".calc").forEach(f => f.addEventListener("input", calcs));
/* guide filters */
const chips = [...document.querySelectorAll(".chipb")];
function filt(cat) { chips.forEach(c => c.setAttribute("aria-pressed", c.dataset.cat === cat)); document.querySelectorAll(".guide").forEach(g => g.hidden = cat !== "all" && !g.dataset.cats.split(" ").includes(cat)); }
chips.forEach(c => c.addEventListener("click", () => filt(c.dataset.cat)));
const h = location.hash.slice(1); if (["buying","selling","basics","equity","investing"].includes(h)) filt(h);
window.addEventListener("hashchange", () => { const k = location.hash.slice(1); if (["buying","selling","basics","equity","investing"].includes(k)) filt(k); });
calcs();
"""
