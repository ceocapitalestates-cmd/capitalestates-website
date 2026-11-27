/* ==========================================================
   Capital Estates · GHL Client Portal quick actions
   Paste into: Sites → Client Portal → Settings → Branding →
   Advanced → Custom JS
   Adds a row of four tiles (like the mockup's action buttons)
   at the top of every signed-in page. It uses no personal data.
   ========================================================== */
(function () {
  var TILES = [
    { cls: "ce-primary", title: "Start or continue pre-approval", sub: "Secure application", href: "https://capitalestates.org/get-pre-approved" },
    { title: "Book a call", sub: "Pick a time with our team", href: "https://capitalestates.org/book" },
    { title: "Customer Care", sub: "(571) 582-5005 · daily 9–5", href: "tel:5715825005" },
    { title: "Capital Concierge™", sub: "24/7 scheduling & FAQs", href: "tel:5715833406" }
  ];

  function isLoginPage() {
    var p = location.pathname.toLowerCase();
    return /login|signin|sign-in|signup|sign-up|register|reset|auth/.test(p) ||
      !!document.querySelector('input[type="password"]');
  }

  function build() {
    var row = document.createElement("div");
    row.id = "ce-quick";
    row.setAttribute("aria-label", "Quick actions");
    TILES.forEach(function (t) {
      var a = document.createElement("a");
      a.href = t.href;
      if (t.cls) a.className = t.cls;
      if (/^https?:/.test(t.href)) { a.target = "_blank"; a.rel = "noopener"; }
      var b = document.createElement("b"); b.textContent = t.title;
      var s = document.createElement("small"); s.textContent = t.sub;
      a.appendChild(b); a.appendChild(s); row.appendChild(a);
    });
    return row;
  }

  function place() {
    var existing = document.getElementById("ce-quick");
    if (isLoginPage()) { if (existing) existing.remove(); return; }
    if (existing) return;
    var main = document.querySelector("main") || document.querySelector('[role="main"]') ||
      document.querySelector('[class*="content" i]');
    if (!main) return;
    main.insertBefore(build(), main.firstChild);
  }

  // The portal is a single-page app: re-check after each navigation.
  var timer;
  new MutationObserver(function () { clearTimeout(timer); timer = setTimeout(place, 300); })
    .observe(document.documentElement, { childList: true, subtree: true });
  window.addEventListener("load", place);
  setTimeout(place, 1200);
})();
