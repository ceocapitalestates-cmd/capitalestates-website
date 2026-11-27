from common import BASE

STATES_ALL = '<option value="">Select</option><option>Virginia</option><option>District of Columbia</option><option>Maryland</option><option>Pennsylvania</option><option>North Carolina</option><option>West Virginia</option><option>Florida</option><option>Alaska</option><option>Other</option>'

def contact_fields():
    return """
<div class="f"><label for="{p}fn" data-i>First name</label><input id="{p}fn" name="firstName" autocomplete="given-name" required><span class="em" data-i>Required.</span></div>
<div class="f"><label for="{p}ln" data-i>Last name</label><input id="{p}ln" name="lastName" autocomplete="family-name" required><span class="em" data-i>Required.</span></div>
<div class="f"><label for="{p}em" data-i>Email</label><input id="{p}em" name="email" type="email" autocomplete="email" required><span class="em" data-i>Enter a valid email.</span></div>
<div class="f"><label for="{p}ph" data-i>Mobile phone</label><input id="{p}ph" name="phone" type="tel" autocomplete="tel" required><span class="em" data-i>Enter a 10-digit phone number.</span></div>"""

def consent(p):
    return """<label class="chk f full"><input type="checkbox" name="smsConsent" value="Yes"><span data-i>Optional: Capital Estates may text me about this request, including automated texts. Message frequency varies; message and data rates may apply. Reply STOP to opt out. Consent is not a condition of any service.</span></label>"""

# ------------------------------------------------------------------ BUY & SELL
BUY = """
<section class="page-hero"><div class="wrap">
 <div class="crumbs"><a href="%(B)s/" data-i>Home</a> / <span data-i>Buy &amp; sell</span></div>
 <h1 data-i>Buy or Sell a Home</h1>
 <p class="lede" data-i>Explore homes, prepare for your next purchase, or connect with a licensed real estate professional to discuss selling.</p>
</div></section>

<section class="band"><div class="wrap">
 <div class="cards">
  <article class="card"><div class="kicker" data-i>Shop</div><h3 data-i>Browse homes</h3><p data-i>See homes from our approved listing source, then request details or a tour for a specific property.</p><a class="go" href="%(B)s/homes-for-sale"><span data-i>Browse homes</span> →</a></article>
  <article class="card"><div class="kicker" data-i>Buy</div><h3 data-i>Buying a home</h3><p data-i>Follow the steps from setting a budget and getting preapproved to closing day.</p><a class="go" href="#buying"><span data-i>See the steps</span> →</a></article>
  <article class="card"><div class="kicker" data-i>Sell</div><h3 data-i>Selling a home</h3><p data-i>Learn how pricing, preparing, listing and reviewing offers work, then talk to a licensed professional.</p><a class="go" href="#selling"><span data-i>Request a home value consultation</span> →</a></article>
  <article class="card"><div class="kicker" data-i>Both</div><h3 data-i>Buying and selling at the same time</h3><p data-i>Plan the order, the timing and how your sale may help fund your next home.</p><a class="go" href="#both"><span data-i>Discuss your next move</span> →</a></article>
 </div>
</div></section>

<section class="band alt" id="buying"><div class="wrap">
 <div class="sec-head"><div><h2 data-i>Buying a home</h2><p class="lede" data-i>Six steps from budget to keys.</p></div></div>
 <ol class="roadmap">
  <li><h3 data-i>Set your budget</h3><p>Add up your income, monthly debts and savings for the down payment, closing costs and a cushion. An affordability calculator gives you a starting range.</p></li>
  <li><h3 data-i>Get preapproved</h3><p>A lender reviews your income, assets and credit and issues a letter for an amount. It shows sellers you're ready, and it's still subject to final approval.</p></li>
  <li><h3 data-i>Search for homes</h3><p>Browse listings and tour homes with a licensed real estate agent who can explain the local market.</p></li>
  <li><h3 data-i>Make an offer</h3><p>Your agent prepares the offer: price, earnest money deposit, contingencies and your target closing date.</p></li>
  <li><h3 data-i>Inspection and appraisal</h3><p>A home inspector checks the property's condition for you. The lender orders an appraisal to confirm its value.</p></li>
  <li><h3 data-i>Close</h3><p>You receive your Closing Disclosure at least three business days before closing. Review it, sign your documents and get your keys.</p></li>
 </ol>
 <div class="cta-row"><a class="btn btn-g" data-link="preapproval" href="#" data-i>Start preapproval</a><a class="btn btn-s" href="%(B)s/homes-for-sale" data-i>Browse homes</a></div>
</div></section>

<section class="band" id="selling"><div class="wrap split">
 <div>
  <h2 data-i>Selling a home</h2>
  <p class="lede" data-i>What to expect, step by step.</p>
  <ul class="ticks">
   <li><span><b>Pricing.</b> A licensed agent compares recent nearby sales and current competition to suggest a list price.</span></li>
   <li><span><b>Preparing the home.</b> Plan repairs, cleaning and staging, and gather the disclosures your state requires.</span></li>
   <li><span><b>Listing.</b> Your listing agent markets the home, schedules showings and answers buyer questions.</span></li>
   <li><span><b>Reviewing offers.</b> Compare price, contingencies, financing and closing dates, not just the top number.</span></li>
   <li><span><b>Closing.</b> The buyer's lender and the title or settlement company finish the paperwork, and your loan is paid off from the proceeds.</span></li>
  </ul>
  <p class="note" data-i>A licensed real estate professional can discuss your home's market value. This consultation is not an appraisal.</p>
 </div>
 <form class="fcard" data-form="sellerConsultation" novalidate aria-labelledby="sell-h">
  <h3 id="sell-h" data-i>Request a home value consultation</h3>
  <div class="fgrid2">%(CONTACT_S)s
   <div class="f full"><label for="s-addr" data-i>Property address</label><input id="s-addr" name="propertyAddress" autocomplete="street-address" required><span class="em" data-i>Required.</span></div>
   <div class="f"><label for="s-city" data-i>City</label><input id="s-city" name="city" autocomplete="address-level2"></div>
   <div class="f"><label for="s-st" data-i>State</label><select id="s-st" name="state">%(ST)s</select></div>
   <div class="f"><label for="s-time" data-i>When do you hope to sell?</label><select id="s-time" name="timeline"><option data-i>Within 3 months</option><option data-i>3–6 months</option><option data-i>6–12 months</option><option data-i>Just exploring</option></select></div>
   <div class="f"><label for="s-buy" data-i>Also buying a home?</label><select id="s-buy" name="alsoBuying"><option data-i>Not sure</option><option data-i>Yes</option><option data-i>No</option></select></div>
   %(CONSENT)s
  </div>
  <button class="btn btn-n" type="submit" style="margin-top:16px;width:100%%" data-i>Request a home value consultation</button>
  <p class="fnote" data-i>A licensed real estate professional will contact you. This is not an appraisal or a listing agreement.</p>
 </form>
</div></section>

<section class="band alt" id="both"><div class="wrap split">
 <div>
  <h2 data-i>Buying and selling at the same time</h2>
  <p class="lede" data-i>Plan the order before you list or make an offer.</p>
  <h3 data-i>What to plan first</h3>
  <p>Decide whether you'd rather sell first (more certainty about your budget, possibly a short-term move) or buy first (less disruption, possibly two housing payments for a while). Some buyers make an offer contingent on selling their current home.</p>
  <h3 data-i>How sale proceeds may factor in</h3>
  <p>Your equity is roughly the sale price minus your mortgage payoff and selling costs. It may fund your next down payment, but it's usually only available once your sale closes, so the timing of the two closings matters.</p>
  <h3 data-i>Questions to ask</h3>
  <ul class="ticks">
   <li><span>Can I qualify while I still own my current home?</span></li>
   <li><span>Should my offer depend on my sale closing first?</span></li>
   <li><span>Could I rent back my current home for a short time after closing?</span></li>
   <li><span>Is short-term or bridge financing worth discussing for my situation?</span></li>
  </ul>
 </div>
 <form class="fcard" data-form="nextMove" novalidate aria-labelledby="both-h">
  <h3 id="both-h" data-i>Discuss your next move</h3>
  <div class="fgrid2">%(CONTACT_B)s
   <div class="f"><label for="b-cur" data-i>Where is your current home?</label><input id="b-cur" name="currentHomeArea" placeholder="City, state"></div>
   <div class="f"><label for="b-next" data-i>Where are you moving?</label><input id="b-next" name="targetArea" placeholder="City, state"></div>
   <div class="f full"><label for="b-time" data-i>Timeline</label><select id="b-time" name="timeline"><option data-i>Within 3 months</option><option data-i>3–6 months</option><option data-i>6–12 months</option><option data-i>Just exploring</option></select></div>
   %(CONSENT)s
  </div>
  <button class="btn btn-n" type="submit" style="margin-top:16px;width:100%%" data-i>Discuss your next move</button>
  <p class="fnote" data-i>A licensed professional will contact you to talk through timing and financing.</p>
 </form>
</div></section>

<section class="band"><div class="wrap">
 <p class="note">Brokerage representation, tours and listing services are provided by appropriately licensed real estate professionals. Capital Estates does not act as your real estate broker. Mortgage services are provided by United 1 Mortgage Corporation, Company NMLS #1460211.</p>
</div></section>
""" % {"B": BASE, "ST": STATES_ALL, "CONTACT_S": contact_fields().replace("{p}", "s-"), "CONTACT_B": contact_fields().replace("{p}", "b-"), "CONSENT": consent("")}
BUY_MBAR = '<a class="btn btn-s" href="%s/homes-for-sale" data-i>Browse homes</a><a class="btn btn-g" data-link="preapproval" href="#" data-i>Start preapproval</a>' % BASE

# ------------------------------------------------------------------ HOMES FOR SALE
HOMES = """
<section class="page-hero"><div class="wrap">
 <div class="crumbs"><a href="%(B)s/" data-i>Home</a> / <a href="%(B)s/buy-and-sell" data-i>Buy &amp; sell</a> / <span data-i>Browse homes</span></div>
 <h1 data-i>Homes for Sale</h1>
 <p class="lede" data-i>Browse homes from our approved listing source. Ask about any home or request a tour, and a licensed real estate professional will follow up.</p>
</div></section>

<section class="band" id="browse"><div class="wrap">
 <form class="filters" id="filters" aria-label="Filter homes" onsubmit="return false">
  <div class="f"><label for="q" data-i>City, ZIP or neighborhood</label><input id="q" placeholder="e.g. Fairfax"></div>
  <div class="f"><label for="pmin" data-i>Min price</label><select id="pmin"><option value="">Any</option><option value="300000">$300,000</option><option value="500000">$500,000</option><option value="750000">$750,000</option><option value="1000000">$1,000,000</option></select></div>
  <div class="f"><label for="pmax" data-i>Max price</label><select id="pmax"><option value="">Any</option><option value="500000">$500,000</option><option value="750000">$750,000</option><option value="1000000">$1,000,000</option><option value="1500000">$1,500,000</option></select></div>
  <div class="f"><label for="beds" data-i>Beds</label><select id="beds"><option value="">Any</option><option value="1">1+</option><option value="2">2+</option><option value="3">3+</option><option value="4">4+</option></select></div>
  <div class="f"><label for="baths" data-i>Baths</label><select id="baths"><option value="">Any</option><option value="1">1+</option><option value="2">2+</option><option value="3">3+</option></select></div>
 </form>
 <p class="count muted" id="count" aria-live="polite"></p>
 <div class="grid-l" id="grid"></div>

 <div class="empty" id="empty" hidden>
  <h2 data-i>No homes to show right now</h2>
  <p>We only show homes from an approved, regularly updated listing source, so you won't see a home that has already sold. Tell us what you're looking for and a licensed real estate professional will contact you with homes that fit.</p>
 </div>
</div></section>

<section class="band alt" id="detail" hidden><div class="wrap">
 <a class="back" href="#browse" id="backList">← <span data-i>Back to homes</span></a>
 <div class="detail" id="detailBody"></div>
</div></section>

<section class="band alt" id="ask"><div class="wrap split">
 <div>
  <h2 id="ask-h" data-i>Tell us what you're looking for</h2>
  <p class="lede" id="ask-sub" data-i>A licensed real estate professional will follow up with homes that match.</p>
  <p class="note" id="tour-note" hidden data-i>A tour request isn't a confirmed appointment. We'll contact you to confirm a time.</p>
  <p class="muted">Already shopping? Getting preapproved first shows sellers you're ready.</p>
  <a class="btn btn-s" data-link="preapproval" href="#" data-i>Start preapproval</a>
 </div>
 <form class="fcard" data-form="agentConnection" id="askForm" novalidate aria-labelledby="ask-h">
  <input type="hidden" name="listingId" id="h-id"><input type="hidden" name="listingAddress" id="h-addr"><input type="hidden" name="requestType" id="h-type" value="Home search help">
  <p class="chip-l" id="askFor" hidden></p>
  <div class="fgrid2">%(CONTACT_H)s
   <div class="f" data-search><label for="h-area" data-i>Areas you're considering</label><input id="h-area" name="areas" placeholder="City, state"></div>
   <div class="f" data-search><label for="h-price" data-i>Price range</label><select id="h-price" name="priceRange"><option data-i>Not sure yet</option><option>Under $400,000</option><option>$400,000 – $700,000</option><option>$700,000 – $1,000,000</option><option>Over $1,000,000</option></select></div>
   <div class="f" data-tour hidden><label for="h-when" data-i>Preferred days and times</label><input id="h-when" name="preferredTimes" placeholder="e.g. Saturday morning"></div>
   <div class="f full"><label for="h-notes" data-i>Questions or notes</label><textarea id="h-notes" name="notes"></textarea></div>
   %(CONSENT)s
  </div>
  <button class="btn btn-n" type="submit" id="askBtn" style="margin-top:16px;width:100%%" data-i>Connect with an agent</button>
  <p class="fnote">Tours, showings and brokerage representation are provided by appropriately licensed real estate professionals. Capital Estates does not act as your real estate broker.</p>
 </form>
</div></section>
""" % {"B": BASE, "CONTACT_H": contact_fields().replace("{p}", "h-"), "CONSENT": consent("")}
HOMES_MBAR = '<a class="btn btn-g" href="#ask" data-i>Ask an agent</a><a class="btn btn-s" data-link="preapproval" href="#" data-i>Start preapproval</a>'
HOMES_CSS = """
.filters{display:grid;grid-template-columns:2fr repeat(4,minmax(0,1fr));gap:12px;margin-bottom:10px}
.grid-l{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px}
.lcard{background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column}
.lcard .ph{aspect-ratio:4/3;background:var(--alt) center/cover no-repeat;display:grid;place-items:center;color:var(--muted);font-size:13px}
.lcard .bd{padding:16px;display:grid;gap:4px}
.lcard .pr{font:700 22px Montserrat,sans-serif}
.lcard .facts{font-size:14.5px;color:var(--muted)}
.lcard .attr{font-size:12.5px;color:var(--muted);margin-top:6px}
.lcard .acts{display:flex;gap:8px;padding:0 16px 16px;flex-wrap:wrap}.lcard .acts .btn{flex:1;min-height:44px;font-size:14.5px;padding:0 12px}
.status{display:inline-block;font-size:12px;font-weight:600;padding:3px 9px;border-radius:99px;background:#E3F4EA;color:#11653c;justify-self:start}
.status.pend{background:#FFF1D6;color:#7A5A1F}
.empty{border:1px dashed var(--line);border-radius:16px;padding:32px;text-align:center;background:var(--alt)}.empty p{margin-inline:auto}
.back{display:inline-block;margin-bottom:18px;font-weight:600;text-decoration:none}
.detail{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:28px}
.gal{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.gal img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px}.gal img:first-child{grid-column:1/-1}
.chip-l{background:#F6EEDF;color:#4a3a14;border-radius:10px;padding:10px 12px;font-size:14px;margin:0 0 14px}
@media(max-width:800px){.filters{grid-template-columns:repeat(2,minmax(0,1fr))}.filters .f:first-child{grid-column:1/-1}.detail{grid-template-columns:minmax(0,1fr)}}
"""
HOMES_JS = r"""
/* ===== Listings: load ONLY from an approved, maintained listing source (IDX/MLS feed). =====
   Leave empty until that source is connected. Each listing needs: id, address, city, state, price, beds, baths,
   sqft (optional), status ("Active" | "Pending" | "Coming soon"), brokerage (listing brokerage attribution), photos [urls], description. */
const LISTINGS = [];
const usd = n => "$" + Math.round(n).toLocaleString("en-US");
const grid = document.getElementById("grid"), empty = document.getElementById("empty"), count = document.getElementById("count");
const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
function facts(l) { return [l.beds != null ? l.beds + " " + T("bd") : "", l.baths != null ? l.baths + " " + T("ba") : "", l.sqft ? Number(l.sqft).toLocaleString("en-US") + " " + T("sq ft") : ""].filter(Boolean).join(" · "); }
function render() {
  const q = document.getElementById("q").value.trim().toLowerCase(), mn = +document.getElementById("pmin").value || 0, mx = +document.getElementById("pmax").value || Infinity, bd = +document.getElementById("beds").value || 0, ba = +document.getElementById("baths").value || 0;
  const list = LISTINGS.filter(l => (!q || [l.address, l.city, l.state, l.zip, l.neighborhood].join(" ").toLowerCase().includes(q)) && l.price >= mn && l.price <= mx && (l.beds || 0) >= bd && (l.baths || 0) >= ba);
  document.getElementById("filters").hidden = !LISTINGS.length;
  empty.hidden = LISTINGS.length > 0;
  count.textContent = LISTINGS.length ? list.length + " " + T(list.length === 1 ? "home" : "homes") : "";
  grid.innerHTML = list.map(l => `<article class="lcard"><a class="ph" href="#listing-${esc(l.id)}" style="${l.photos && l.photos[0] ? `background-image:url('${esc(l.photos[0])}')` : ""}" aria-label="${esc(l.address)}">${l.photos && l.photos[0] ? "" : T("Photo on the detail page")}</a><div class="bd"><span class="status ${l.status === "Active" ? "" : "pend"}">${esc(T(l.status))}</span><div class="pr">${usd(l.price)}</div><div>${esc(l.address)}, ${esc(l.city)}, ${esc(l.state)}</div><div class="facts">${facts(l)}</div><div class="attr">${T("Listing courtesy of")} ${esc(l.brokerage)}</div></div><div class="acts"><a class="btn btn-s" href="#listing-${esc(l.id)}">${T("View details")}</a></div></article>`).join("");
}
function showDetail(id) {
  const l = LISTINGS.find(x => String(x.id) === id); const d = document.getElementById("detail");
  if (!l) { d.hidden = true; return; }
  d.hidden = false;
  document.getElementById("detailBody").innerHTML = `<div class="gal">${(l.photos || []).map((p, i) => `<img src="${esc(p)}" alt="${esc(l.address)} photo ${i + 1}" loading="lazy">`).join("") || `<div class="empty">${T("Photos not provided")}</div>`}</div><div><span class="status ${l.status === "Active" ? "" : "pend"}">${esc(T(l.status))}</span><h2 style="margin-top:10px">${usd(l.price)}</h2><p><b>${esc(l.address)}</b><br>${esc(l.city)}, ${esc(l.state)} ${esc(l.zip || "")}</p><p class="muted">${facts(l)}</p><p>${esc(l.description || "")}</p><p class="muted" style="font-size:13px">${T("Listing courtesy of")} ${esc(l.brokerage)}. ${T("Information deemed reliable but not guaranteed.")}</p><div class="cta-row"><button type="button" class="btn btn-g" data-req="info">${T("Request property information")}</button><button type="button" class="btn btn-s" data-req="tour">${T("Request a tour")}</button></div></div>`;
  d.querySelectorAll("[data-req]").forEach(b => b.addEventListener("click", () => ask(l, b.dataset.req)));
  d.scrollIntoView({behavior: "smooth"});
}
function ask(l, type) {
  const tour = type === "tour";
  document.getElementById("h-id").value = l ? l.id : ""; document.getElementById("h-addr").value = l ? `${l.address}, ${l.city}, ${l.state}` : "";
  document.getElementById("h-type").value = l ? (tour ? "Tour request" : "Property information") : "Home search help";
  document.getElementById("askForm").dataset.form = l ? (tour ? "tourRequest" : "propertyInquiry") : "agentConnection";
  document.getElementById("askForm").dataset.ok = tour ? "Thanks. Your tour request was received. It isn't a confirmed appointment; we'll contact you to confirm a time." : "Thanks. We received your request and will contact you within one business day.";
  const af = document.getElementById("askFor"); af.hidden = !l; af.textContent = l ? `${T(tour ? "Tour request for" : "Information request for")}: ${l.address}, ${l.city} (${T("listing")} ${l.id})` : "";
  document.getElementById("tour-note").hidden = !tour;
  document.querySelectorAll("[data-search]").forEach(e => e.hidden = !!l); document.querySelectorAll("[data-tour]").forEach(e => e.hidden = !tour);
  document.getElementById("ask-h").textContent = T(l ? (tour ? "Request a tour" : "Request property information") : "Tell us what you're looking for");
  document.getElementById("askBtn").textContent = T(l ? (tour ? "Request a tour" : "Request property information") : "Connect with an agent");
  document.getElementById("ask").scrollIntoView({behavior: "smooth"});
}
document.getElementById("filters").addEventListener("input", render);
function route() { const m = location.hash.match(/^#listing-(.+)$/); if (m) showDetail(decodeURIComponent(m[1])); else document.getElementById("detail").hidden = true; }
window.addEventListener("hashchange", route);
document.getElementById("backList").addEventListener("click", () => { document.getElementById("detail").hidden = true; });
render(); route();
"""
