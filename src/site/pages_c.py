from common import BASE
from pages_a import contact_fields, consent

CONTACT = """
<section class="page-hero"><div class="wrap">
 <p class="crumbs"><a href="%(B)s/" data-i>Home</a> / <span data-i>Contact</span></p>
 <h1 data-i>Contact Capital Estates</h1>
 <p class="lede" data-i>Call, visit or send a message. We help with buying, selling, refinancing and investment financing in VA, DC, MD and beyond.</p>
 <div class="cta-row">
  <a class="btn btn-g" href="tel:5715825005" data-i>Call Customer Care</a>
  <a class="btn btn-w" href="tel:5715833406" data-i>Book with Capital Concierge™</a>
 </div>
</div></section>

<section class="band" id="book"><div class="wrap split">
 <div>
  <h2 data-i>Ways to reach us</h2>
  <ul class="ticks">
   <li><span><b data-i>Customer Care</b><br><a href="tel:5715825005">(571) 582-5005</a></span></li>
   <li><span><b data-i>Capital Concierge™</b><br><a href="tel:5715833406">(571) 583-3406</a><br><span class="muted" data-i>AI receptionist · 24/7 appointment scheduling and FAQs</span></span></li>
   <li><span><b data-i>Email</b><br><a href="mailto:info@capitalestates.org">info@capitalestates.org</a></span></li>
   <li><span><b data-i>Office</b><br>8609 Westwood Center Dr, Suite 110<br>Vienna, VA 22182<br><a href="https://www.google.com/maps/search/?api=1&amp;query=8609+Westwood+Center+Dr+Suite+110+Vienna+VA+22182" target="_blank" rel="noopener" data-i>Get directions</a></span></li>
   <li><span><b data-i>Hours</b><br><span data-i>Open daily, 9 am – 5 pm</span></span></li>
  </ul>
  <p class="note" data-i>To book an appointment any time, call Capital Concierge™ at (571) 583-3406, or send the form and we'll contact you to set a time.</p>
 </div>
 <form class="fcard" data-form="contactRequest" novalidate aria-labelledby="c-h">
  <h3 id="c-h" data-i>Send us a message</h3>
  <div class="fgrid2">
%(F)s
   <div class="f full"><label for="c-topic" data-i>How can we help?</label><select id="c-topic" name="topic"><option data-i>Buying a home</option><option data-i>Selling a home</option><option data-i>Refinancing</option><option data-i>Investor financing</option><option data-i>Renovation</option><option data-i>Book an appointment</option><option data-i>Something else</option></select></div>
   <div class="f full"><label for="c-msg" data-i>Message</label><textarea id="c-msg" name="message" rows="4"></textarea></div>
   %(C)s
  </div>
  <button class="btn btn-n" type="submit" style="margin-top:16px;width:100%%" data-i>Send message</button>
  <p class="fnote" data-i>Please don't include Social Security numbers or account numbers in this form.</p>
 </form>
</div></section>
""" % {"B": BASE, "F": contact_fields().replace("{p}", "c-"), "C": consent("c-")}

CONTACT_MBAR = '<a class="btn btn-s" href="tel:5715825005" data-i>Call</a><a class="btn btn-g" href="#book" data-i>Send a message</a>'

def legal(title, slug):
    return """
<section class="page-hero"><div class="wrap">
 <p class="crumbs"><a href="%(B)s/" data-i>Home</a> / <span>%(T)s</span></p>
 <h1>%(T)s</h1>
</div></section>
<section class="band"><div class="wrap legal-text">
<!-- ===== PASTE YOUR CURRENT %(U)s TEXT BELOW (replace this whole block) ===== -->
<p class="paste-me">[PASTE YOUR %(U)s HERE — copy it from your current GoDaddy page at capitalestates.org/%(S)s before switching hosting.]</p>
<!-- ===== END ===== -->
</div></section>
""" % {"B": BASE, "T": title, "U": title.upper(), "S": slug}

LEGAL_CSS = ".legal-text{max-width:76ch}.legal-text h2{font-size:22px;margin-top:1.4em}.paste-me{background:#FFF4E5;border:1px dashed #D0A466;padding:16px;border-radius:8px}"
LEGAL_MBAR = '<a class="btn btn-s" href="tel:5715825005" data-i>Call</a><a class="btn btn-g" href="%s/contact" data-i>Contact</a>' % BASE
