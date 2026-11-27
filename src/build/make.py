import os, re, shutil
OUT = '/home/claude/host/capitalestates-hosting'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
CE, SO = '/home/claude/ce/', '/home/claude/site/out/'
PAGES = {
 'index.html': CE+'index.html',
 'homes-for-sale/index.html': SO+'homes-for-sale.html',
 'buy-and-sell/index.html': SO+'buy-and-sell.html',
 'investor-services/index.html': SO+'investor-services.html',
 'renovation-remodeling/index.html': SO+'renovation.html',
 'resources-guides/index.html': SO+'learn.html',
 'client-portal/index.html': CE+'portal.html',
 'get-pre-approved/index.html': CE+'quick-apply.html',
 'get-pre-approved/next/index.html': SO+'get-pre-approved-next.html',
 'book/index.html': SO+'book.html',
 'contact/index.html': SO+'contact.html',
 'client-signup/index.html': SO+'client-signup.html',
 'agent-signup/index.html': SO+'agent-signup.html',
 'privacy-policy/index.html': SO+'privacy-policy.html',
 'terms-of-services/index.html': SO+'terms-of-services.html',
}
D = 'https://capitalestates.org'
PORTAL_URL = 'https://vrxuxctgwrynm26ulvr8.app.clientclub.net/'  # GoHighLevel Client Portal sign-in
MAP = [  # old path -> new path (also used for server redirects)
 ('/renovation-%26-remodeling', '/renovation-remodeling'),
 ('/resources-%26-guides', '/resources-guides'),
 ('/m/bookings', '/book'), ('/quick-apply', '/get-pre-approved'), ('/m/create-account', '/contact'), ('/m/account', '/client-portal'),
 ('/capital-concierge%E2%84%A2', '/contact'), ('/partner-with-us', '/agent-signup'),
 ('/join-our-team', '/client-portal#agents'), ('/faq', '/resources-guides'), ('/blog', '/resources-guides'),
 ('/about-us', '/contact'), ('/testimonials', '/'), ('/professional-services', '/'),
 ('/mobile-%26-remote-closings', '/contact'), ('/en-espa%C3%B1ol', '/'),
]
def rewrite(h):
    for old, new in MAP:
        # keep any #hash/?query that follows, but a mapped hash wins
        if '#' in new:
            h = re.sub(re.escape(D + old) + r'(?:#[\w-]*)?(?=["\'\s<)])', new, h)
        h = h.replace(D + old, new)
    h = h.replace(D + '/', '/').replace('"' + D + '"', '""').replace("'" + D + "'", "''")
    return h
for dst, src in PAGES.items():
    p = os.path.join(OUT, dst); os.makedirs(os.path.dirname(p), exist_ok=True)
    h = rewrite(open(src).read()).replace('clientSignup: "/contact"', 'clientSignup: "/client-signup"')
    for _f in ('https://api.leadconnectorhq.com/widget/form/P6DwD7RJ8IPc2agdTng5', 'https://api.leadconnectorhq.com/widget/form/Ah0V88K9BkwzB70Rdof7'):
        h = h.replace(_f, PORTAL_URL)
    if True:
        h = h.replace('https://api.leadconnectorhq.com/widget/form/GNkXNFyIJ5Qfe8HKWc8b', '/get-pre-approved')
    h = re.sub(r'(BOOKING_URL\s*=\s*)"/contact"', r'\1"/book"', h).replace('booking: "/contact"', 'booking: "/book"')
    if dst == 'get-pre-approved/next/index.html':
        h = h.replace('<head>', '<head>\n<meta name="robots" content="noindex">', 1)
    open(p, 'w').write(h)
shutil.copy('/home/claude/pkg/capital-estates-website/capital-estates-logo-white.png', OUT)
# 404 page = contact page shell with a not-found hero
c = open(os.path.join(OUT, 'contact/index.html')).read()
c = c.replace('<title>Contact Capital Estates — Vienna, VA</title>', '<title>Page not found — Capital Estates</title><meta name="robots" content="noindex">')
c = re.sub(r'<h1 data-i>Contact Capital Estates</h1>', '<h1>Page not found</h1>', c)
c = c.replace('<p class="lede" data-i>Call, visit or send a message.', '<p class="lede">That page has moved or no longer exists. <a href="/" style="color:#e8c890">Go to the homepage</a>, or reach us below. <span hidden>', 1)
c = c.replace('in VA, DC, MD and beyond.</p>', 'in VA, DC, MD and beyond.</span></p>', 1)
open(os.path.join(OUT, '404.html'), 'w').write(c)
# redirects: Netlify / Cloudflare Pages
red = ['# Old GoDaddy URLs -> new pages (301 = permanent)']
for old, new in MAP:
    red.append(f'{old}  {new}  301')
    if '%' in old:
        from urllib.parse import unquote
        red.append(f'{unquote(old)}  {new}  301')
red.append('/index.html  /  301')
open(os.path.join(OUT, '_redirects'), 'w').write('\n'.join(red) + '\n')
# Apache (.htaccess) for GoDaddy cPanel / most shared hosting
from urllib.parse import unquote
ht = ['ErrorDocument 404 /404.html', 'Options -Indexes', 'DirectoryIndex index.html', 'RewriteEngine On',
      '# Force HTTPS', 'RewriteCond %{HTTPS} off', 'RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]',
      '# Old GoDaddy URLs -> new pages']
for old, new in MAP:
    pat = re.escape(unquote(old).lstrip('/'))
    ht.append(f'RewriteRule ^{pat}/?$ {new.replace("#", "%23") if False else new} [R=301,L,NE]')
ht += ['<IfModule mod_deflate.c>', 'AddOutputFilterByType DEFLATE text/html text/css application/javascript', '</IfModule>']
open(os.path.join(OUT, '.htaccess'), 'w').write('\n'.join(ht) + '\n')
print('done')
shutil.copy('/home/claude/host/DEPLOY.md', OUT)
# --- GoHighLevel chat widget on every page ---
CHAT = ('<style>@media(max-width:767px){.mbar{padding-right:84px!important}}'
        'body.menu-open chat-widget,body.menu-open [id^="lc_text-widget"]{display:none!important}</style>\n'
        '<script src="https://widgets.leadconnectorhq.com/loader.js" data-resources-url="https://widgets.leadconnectorhq.com/chat-widget/loader.js" data-widget-id="6a90535723454f63fe51884c"></script>\n')
import glob
for f in glob.glob(OUT + '/**/*.html', recursive=True):
    s = open(f).read()
    if 'data-widget-id=' not in s:
        i = s.rfind('</body>'); s = s[:i] + CHAT + s[i:]; open(f, 'w').write(s)
print('chat added')
