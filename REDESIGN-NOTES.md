# RJ Holidays – v6 "Travel Studio" redesign (follows the rjholidaysworld.com reference)

Look: cream / navy / terracotta palette, Cormorant Garamond + Jost, floating pill header, full-screen mobile menu,
hero with trip-search card, marquee, numbered stats, dark destination carousel, filterable package cards, trip-style tiles,
how-it-works, interactive budget planner, FAQ accordion, reviews, contact + map, big-wordmark footer.

## Files
- css/rj.css         – full design system (homepage, packages, destinations, contact).
- css/rj-shell.css   – GENERATED from rj.css by tools/build_inner.py: tokens + header + footer + loader, plus a "legacy" block that
                       re-maps the old palette tokens for pages that keep their own layout CSS (package guides, taxi, gallery, blog, legal).
- js/rj.js           – hero search -> WhatsApp, package filter chips, trip-style tiles, budget planner, FAQ accordion, reveal-on-scroll,
                       menu sync, loader hide. js/main.js (enquiry/CRM, carousels, Google reviews) and js/theme.js (hero video, lightbox,
                       welcome popup) are unchanged and still used.
- tools/rj_parts.py  – the shared header/footer markup (edit here, then re-run build_inner.py).
- tools/build_rj.py  – one-time generator of the new index.html (refuses to run on an already-converted index).
- tools/build_inner.py – converts packages / destinations / contact and swaps header+footer on every other page. Idempotent.
- tools/build_blog.py – only change: it now recognises the new header/footer when copying them into generated blog posts.
- tools/apply-theme.mjs is retired (it would re-link the old css/theme.css). css/theme.css and css/style.css are no longer
  linked by the converted pages; blog/gallery pages still link style.css, blog.css, gallery.css.

## Unchanged
URLs, page titles, meta descriptions, canonical, Open Graph, JSON-LD, sitemap.xml, robots.txt, CNAME, GTM, enquiry form ids and
backend/WhatsApp logic, package prices/durations/links, destination copy, FAQ text (taken verbatim from the package-page FAQPage schema).

## Budget planner (homepage)
Fields: From (default Dharamshala, 18 cities), To (6 RJ destinations), nights, adults, children, star tier. No add-ons.
Land cost per person per night = each package's own "from" price / nights (priced ex-Dharamshala, 3-star); 4-star x1.28, 5-star x1.75, child x0.6.
"Getting there" = extra road distance versus starting from Dharamshala x Rs 6/km per person (distance = straight line x 1.25), rounded to Rs 100;
origins closer to the destination than Dharamshala show "Included" (no discount). Edit TIER / CHILD / TRAVEL_PER_KM and the CITY / HUB tables at the top of
the planner block in js/rj.js. Missing destination shows an inline error and the quote button stays inactive.

## Destination slider
initDestSlider() in js/rj.js: transform-based, three identical card sets for a seamless loop, pointer/touch swipe, arrows, dots, 5 s autoplay that pauses on
hover/focus/hidden tab/drag, disabled for prefers-reduced-motion. main.js no longer touches #destCarousel (that old scroll-snap + clone-jump code caused the instability).

## Map
Google Maps embed by business name + address (no API key): index.html and contact.html. If you have your exact Google Business Profile share link,
replace the iframe src with its "Share > Embed a map" URL to pin the exact marker.
