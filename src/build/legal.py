import re, html
P='/home/claude/host/capitalestates-hosting/'
def esc(s): return html.escape(s, quote=False)
def render(blocks):
    out=[]
    for kind, txt in blocks:
        if kind=='h': out.append(f'<h2>{esc(txt)}</h2>')
        elif kind=='p': out.append(f'<p>{txt if txt.startswith("<") else esc(txt)}</p>')
        elif kind=='ul': out.append('<ul>'+''.join(f'<li>{esc(i)}</li>' for i in txt)+'</ul>')
        elif kind=='raw': out.append(txt)
    return '\n'.join(out)
ADDR = '<address>Capital Estates &amp; Investments LLC d/b/a Capital Estates<br>8609 Westwood Center Dr<br>Vienna, VA 22182<br>Phone: <a href="tel:5715833406">(571) 583-3406</a><br>Email: <a href="mailto:ceo.capitalestates@gmail.com">ceo.capitalestates@gmail.com</a></address>'
ADDR2 = ADDR.replace('(571) 583-3406','571-583-3406')
PRIV = [
('p','Capital Estates & Investments LLC d/b/a Capital Estates provides real estate, property, investment, and related services. This Privacy Policy describes how we collect, use, and protect information you provide when using our website, contacting us, requesting information, submitting inquiries, or communicating with us.'),
('h','Information We Collect'),
('p','We may collect information that you voluntarily provide through our website, such as your name, email address, telephone number, property or real estate interests, housing preferences, and information included in your inquiries or requests.'),
('h','How We Use Your Information'),
('p','We may use information collected through our website to:'),
('ul',['Respond to inquiries and requests;','Schedule appointments and support;','Provide information about requested real estate, investment, renovation, or related services;','Communicate regarding applications, transactions, appointments, and service updates;','Provide marketing or promotional communications where you have provided appropriate consent;','Operate, maintain, and improve our website and services;','Prevent fraud, protect our business, and comply with applicable legal and regulatory requirements.']),
('h','SMS/Text Message Communications'),
('p','If you voluntarily provide your telephone number and separately consent to receive text messages, Capital Estates & Investments LLC d/b/a Capital Estates may send you SMS/text communications according to the type of consent you provide.'),
('p','Non-marketing messages may include communications regarding inquiries, appointments, applications, transactions, requested services, and account or service updates.'),
('p','Marketing messages may include information regarding real estate services, property opportunities, market updates, events, special offers, and related promotions.'),
('p','Message frequency may vary. Message and data rates may apply. Reply STOP to opt out of text messages or HELP for assistance.'),
('p','Consent to receive marketing text messages is not a condition of purchasing any property, product, or service.'),
('h','SMS Data and Consent'),
('p','No mobile information will be shared with third parties/affiliates for marketing/promotional purposes. Information sharing to subcontractors in support services, such as customer service, is permitted. All other use case categories exclude text messaging originator opt-in data and consent; this information will not be shared with any third parties.'),
('h','Sharing of Information'),
('p','We may share information when reasonably necessary to provide services you request, operate our business, comply with applicable law, protect our rights, or work with service providers that perform functions on our behalf.'),
('p','We may also disclose information when required by law, regulation, legal process, or governmental request.'),
('p','SMS opt-in consent and phone numbers collected specifically for SMS communications will not be shared with third parties or affiliates for their marketing purposes.'),
('h','Data Security'),
('p','We use reasonable administrative, technical, and organizational measures designed to protect personal information from unauthorized access, use, alteration, or disclosure. However, no internet transmission or electronic storage system can be guaranteed to be completely secure.'),
('h','Your Choices'),
('p','You may choose not to provide certain information, although doing so may limit our ability to provide requested services.'),
('p','You may opt out of marketing emails by using the unsubscribe instructions contained in those communications.'),
('p','For SMS communications, reply STOP to opt out. You may reply HELP for assistance.'),
('h','Third-Party Services and Links'),
('p','Our website may contain links to or integrations with third-party websites and services. Their privacy practices are governed by their own privacy policies, and Capital Estates is not responsible for the privacy practices of third-party websites or services.'),
('h','Changes to This Privacy Policy'),
('p','We may update this Privacy Policy periodically. Changes will be posted on this page with an updated “Last Updated” date.'),
('h','Contact Us'),
('p','If you have questions about this Privacy Policy or our privacy practices, contact:'),
('raw',ADDR),
]
TERMS = [
('p','Capital Estates & Investments LLC d/b/a Capital Estates provides real estate, property, investment, and related services. When you opt in to SMS communications, you may receive messages regarding real estate inquiries, requested property information, appointment confirmations and reminders, transaction-related updates, and, where separately authorized, marketing and promotional communications.'),
('h','SMS Terms of Service'),
('p','By opting in to SMS communications from Capital Estates & Investments LLC d/b/a Capital Estates, you agree to the following:'),
('raw','<h3>Opt-Out:</h3>'),
('p','You can cancel the SMS service at any time. Just text "STOP" to 571-583-3406. After you send the SMS message "STOP" to us, we will send you an SMS message confirming that you have been unsubscribed. After this, you will no longer receive SMS messages from us. If you want to join again, simply sign up as you did the first time, and we will start sending SMS messages to you again.'),
('raw','<h3>Help:</h3>'),
('p','<span>If you are experiencing issues with the messaging program, you can reply with the keyword HELP for more assistance, or you can contact us directly at <a href="mailto:ceo.capitalestates@gmail.com">ceo.capitalestates@gmail.com</a> or <a href="tel:5715833406">571-583-3406</a>.</span>'),
('raw','<h3>Carrier Disclaimer:</h3>'),
('p','Carriers are not liable for delayed or undelivered messages.'),
('raw','<h3>Message and Data Rates:</h3>'),
('p','Message and data rates may apply for any messages sent to you from us and to us from you. Message frequency varies based on your interactions with us and the communications you have consented to receive. If you have questions about your text or data plan, please contact your wireless provider.'),
('raw','<h3>Consent:</h3>'),
('p','Consent to receive SMS messages is optional and is not a condition of purchasing any property, product, or service. Marketing and non-marketing SMS consent are collected separately. Consent applies only to communications from Capital Estates & Investments LLC d/b/a Capital Estates and is not transferred to third parties for their marketing or promotional purposes.'),
('raw','<h3>Privacy:</h3>'),
('p','<span>If you have questions regarding privacy, please review our Privacy Policy: <a href="/privacy-policy">Capital Estates Privacy Policy</a></span>'),
('h','Contact Information'),
('raw',ADDR2),
]
for folder, blocks in (('privacy-policy',PRIV),('terms-of-services',TERMS)):
    f=P+folder+'/index.html'; s=open(f).read()
    s2=re.sub(r'<!-- ===== PASTE.*?<!-- ===== END ===== -->', lambda m: render(blocks), s, flags=re.S)
    open(f,"w").write(s2)
print('ok')
for folder in ('privacy-policy','terms-of-services'):
    f=P+folder+'/index.html'; s=open(f).read()
    s=re.sub(r'\.paste-me\{[^}]*\}', '.legal-text h3{font-size:16px;margin:1.2em 0 .3em}.legal-text ul{padding-left:1.2em;margin:0 0 1em}.legal-text li{margin:.3em 0}.legal-text address{font-style:normal;line-height:1.7}.legal-text a{color:#0d2a55}', s)
    open(f,'w').write(s)
