# RJ Holidays redesign – what changed
- NEW  css/theme.css  – whole design layer (colours, fonts, header, hero, cards, forms, footer). Loaded last on every page.
- NEW  js/theme.js    – hero video controls, active nav link.
- NEW  videos/hero-reel.mp4, images/hero-reel-poster.webp – hero video (muted, looping, 0.5 MB).
- NEW  tools/apply-theme.mjs – idempotent script that links theme.css/fonts on every HTML page (`node tools/apply-theme.mjs`).
- EDIT index.html – homepage rebuilt in the reference structure (hero, why/about + numbered cards, packages, destinations, reel, photo diary, reviews, contact + map). All original text, prices, links and schema kept.
- EDIT all other *.html – only: theme.css link, new Google Fonts, mobile Call/WhatsApp bar (pages without their own sticky bar).
Not touched: URLs, titles, meta, canonical, JSON-LD, sitemap.xml, robots.txt, CNAME, main.js, form/CRM logic.

## Round 2 – packages, destinations, contact
- NEW destinations.html – reference-style destination cards (the 6 existing destinations, with the place lists already on each package page). Added to sitemap.xml.
- NEW contact.html – local-office support rows, map, quote form (same form + WhatsApp/CRM logic as the homepage). Added to sitemap.xml.
- EDIT packages.html – hero + card grid rebuilt to the reference card design. All 6 packages keep price, duration, links and descriptions.
- EDIT all pages – shared footer (brand block, Quick Links, Popular Destinations, Policies & Care); nav "Destinations" and "Contact" now open destinations.html / contact.html.
- tools/build_pages.py regenerates the above (run only on the original packages.html structure).

## v4 additions
- Page loader (`#rjLoader`, CSS in theme.css, logic in theme.js): shows on every page load and on each internal link click. Auto-hides after 5s if anything fails.
- Welcome popup (homepage only, theme.js): opens 2.5s after load, once per browser (localStorage key `rj_welcome_seen_v1`). To test again, clear site data or remove that key.
- Popup submits through the existing `submitEnquiryToBackend` and opens WhatsApp (919317618833).
- v4.1: welcome popup closes ONLY via the X button (no backdrop click, no Esc, no auto-timeout). It is marked "seen" when the X is clicked, so a visitor who reloads without closing sees it again.
