#!/usr/bin/env python3
"""Rebuilds the homepage in the v6 "Travel Studio" design.
Head (SEO / schema / GTM) is kept untouched; only fonts + stylesheet links change.
All visible content is pulled from the existing index.html / packages.html / package pages.
Run from repo root:  python3 tools/build_rj.py
"""
import re, json, html, glob, sys, os

SRC = open('index.html', encoding='utf8').read()
if 'class="rj"' in SRC:
    sys.exit('index.html is already v6 - restore the previous index.html first if you want to regenerate.')
WA = '919317618833'

FONTS = ('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400;1,500;1,600'
         '&family=Jost:wght@300;400;500;600;700&display=swap')

# ---------------------------------------------------------------- shared pieces
def header(active=''):
    links = [('/', 'Home', 'home'), ('destinations.html', 'Destinations', 'destinations'), ('packages.html', 'Packages', 'packages'),
             ('gallery.html', 'Gallery', 'gallery'), ('blog.html', 'Blog', 'blog'), ('taxi-service-dharamshala.html', 'Taxi Service', 'taxi'),
             ('/#about', 'About Us', 'about'), ('/#reviews', 'Reviews', 'reviews'), ('contact.html', 'Contact', 'contact')]
    a = ''.join(f'<a href="{h}"{" class=\"active\"" if k == active else ""}>{t}</a>' for h, t, k in links)
    return f'''<header class="rj-header" id="navbar">
    <div class="rj-header-in">
      <a href="/" class="rj-brand" aria-label="RJ Holidays home"><span class="rj-mark"><i>RJ</i></span><span class="rj-brand-t"><b>Holidays</b><small>Travel Studio</small></span></a>
      <nav class="rj-nav nav-links" id="navLinks" aria-label="Main">{a}
        <div class="rj-nav-foot"><a href="tel:+{WA}">+91 93176 18833</a><a href="mailto:rjholidays9@gmail.com">rjholidays9@gmail.com</a></div>
      </nav>
      <a class="rj-call" href="tel:+{WA}" aria-label="Call RJ Holidays"><i class="fa-solid fa-phone"></i></a>
      <a href="https://wa.me/{WA}?text=Hi%20RJ%20Holidays%2C%20I%20want%20a%20custom%20tour%20quote!" class="rj-btn terra rj-cta-d" target="_blank" rel="noopener noreferrer">Book Now</a>
      <button class="rj-burger hamburger" id="hamburger" aria-label="Toggle menu" aria-expanded="false"><span></span><span></span></button>
    </div>
  </header>'''

def footer():
    return f'''<footer class="rj-footer">
    <div class="top"><div class="rj-wrap">
      <div class="rj-fgrid">
        <div style="grid-column:1/-1;max-width:430px">
          <a href="/" class="rj-brand"><span class="rj-mark"><i>RJ</i></span><span class="rj-brand-t"><b>Holidays</b><small>Travel Studio</small></span></a>
          <p class="brandp">Dharamshala's most trusted travel agency, crafting unforgettable journeys across the Himalayas since 2013.</p>
          <div class="rj-social">
            <a href="https://www.instagram.com/rjholidays9" aria-label="Instagram" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-instagram"></i></a>
            <a href="https://www.facebook.com/rjholidays" aria-label="Facebook" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-facebook-f"></i></a>
            <a href="https://wa.me/{WA}" aria-label="WhatsApp" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp"></i></a>
            <a href="https://g.page/r/CWxcRDSsEXpLEBM/review" aria-label="Google Reviews" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-google"></i></a>
          </div>
        </div>
        <div><h4>Quick Links</h4><ul>
          <li><a href="/">Home</a></li><li><a href="destinations.html">Destinations</a></li><li><a href="packages.html">Packages</a></li>
          <li><a href="gallery.html">Gallery &amp; Testimonials</a></li><li><a href="blog.html">Blog</a></li><li><a href="taxi-service-dharamshala.html">Taxi Service</a></li>
          <li><a href="/#about">About Us</a></li><li><a href="/#reviews">Reviews</a></li><li><a href="contact.html">Contact</a></li></ul></div>
        <div><h4>Popular Destinations</h4><ul>
          <li><a href="kashmir-tour-package.html">Kashmir</a></li><li><a href="himachal-tour-package.html">Himachal Pradesh</a></li>
          <li><a href="uttarakhand-tour-package.html">Uttarakhand</a></li><li><a href="sikkim-tour-package.html">Sikkim</a></li>
          <li><a href="ladakh-tour-package.html">Ladakh</a></li><li><a href="nepal-tour-package.html">Nepal</a></li></ul></div>
        <div><h4>Policies &amp; Care</h4><ul>
          <li><a href="terms-conditions.html">Terms &amp; Conditions</a></li><li><a href="privacy-policy.html">Privacy Policy</a></li>
          <li><a href="contact.html">Get Custom Itinerary Quote</a></li></ul>
          <div class="rj-fc">
            <span><i class="fa-solid fa-location-dot"></i> Dharamshala Road, Himachal Pradesh 176215</span>
            <a href="tel:+{WA}"><i class="fa-solid fa-phone"></i> +91 93176 18833</a>
            <a href="mailto:rjholidays9@gmail.com"><i class="fa-solid fa-envelope"></i> rjholidays9@gmail.com</a>
          </div></div>
      </div>
      <div class="mark" aria-hidden="true"><b>RJ</b> Holidays</div>
    </div></div>
    <div class="rj-wrap"><div class="rj-fbot">
      <span>&copy; 2013&ndash;<span id="year">2026</span> RJ Holidays. All rights reserved.</span>
      <a href="privacy-policy.html">Privacy Policy</a><a href="terms-conditions.html">Terms &amp; Conditions</a>
    </div></div>
  </footer>
  <a href="https://wa.me/{WA}?text=Hi%20RJ%20Holidays%2C%20I%20want%20to%20plan%20a%20trip!" class="whatsapp-float" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp"><i class="fa-brands fa-whatsapp"></i></a>
  <button id="backToTop" class="back-to-top" aria-label="Back to top"><i class="fa-solid fa-chevron-up"></i></button>'''

if __name__ != '__main__':
    raise SystemExit

# ---------------------------------------------------------------- pull existing content
def cut(a, b, s=SRC):
    i = s.index(a); j = s.index(b, i)
    return s[i:j]

# packages (from packages.html - carries all six with full details)
pk_html = open('packages.html', encoding='utf8').read()
cards = re.findall(r'<article class="pk-card">(.*?)</article>', pk_html, re.S)
CATS = {'kashmir': 'honeymoon family', 'himachal': 'family adventure', 'nepal': 'family adventure',
        'uttarakhand': 'adventure pilgrimage', 'ladakh': 'adventure', 'sikkim': 'honeymoon family'}
REGION = {'kashmir': 'Kashmir', 'himachal': 'Himachal Pradesh', 'nepal': 'Nepal', 'uttarakhand': 'Uttarakhand', 'ladakh': 'Ladakh', 'sikkim': 'Sikkim'}
pk = []
for c in cards:
    g = lambda p: (re.search(p, c, re.S) or [None, ''])[1]
    more = g(r'class="pk-more" href="([^"]+)"')
    slug = more.split('-')[0]
    pk.append(dict(img=g(r'<img src="([^"]+)"'), alt=g(r'<img[^>]*alt="([^"]*)"'), badge=g(r'pk-badge">([^<]*)'), title=g(r'<h[23]>([^<]*)'),
                   dur=g(r'</i>\s*([0-9]+ Nights[^<]*)'), rate=g(r'<b>([^<]*)</b>'), price=g(r'<strong>([^<]*)'),
                   pax=g(r'</i>\s*([0-9]+[–-][0-9]+ pax)'), desc=g(r'pk-desc">(.*?)</p>'), more=more,
                   wa=g(r'class="pk-wa"[^>]*href="([^"]+)"'), quote=g(r'class="pk-quote"[^>]*href="([^"]+)"'),
                   slug=slug, region=REGION[slug], cat=CATS[slug]))
assert len(pk) == 6 and all(p['title'] and p['price'] and p['wa'] for p in pk), pk
pk_cards = ''
for p in pk:
    nights = re.match(r'(\d+) Nights / (\d+) Days', p['dur'])
    short = f'{nights.group(1)}N / {nights.group(2)}D' if nights else p['dur']
    badge = f'<span class="pk-badge">{p["badge"]}</span>' if p['badge'] else ''
    pk_cards += f'''
        <article class="pk-card rj-rv" data-cat="{p['cat']}">
          <div class="pk-top"><img src="{p['img']}" alt="{p['alt']}" loading="lazy" />{badge}<span class="pk-dur" title="{p['dur']}">{short}</span></div>
          <div class="pk-body">
            <span class="pk-reg">{p['region']}</span>
            <h3>{p['title']}</h3>
            <p class="pk-desc">{p['desc']}</p>
            <div class="pk-tags"><span>{p['dur']}</span><span><i class="fa-solid fa-star"></i><span class="pk-rate">{p['rate']}</span></span><span><i class="fa-solid fa-users"></i>{p['pax']}</span></div>
            <div class="pk-foot">
              <div class="pk-from"><small>From</small><strong>{p['price']}</strong><em>per person</em></div>
              <div class="pk-cta"><a class="pk-more" href="{p['more']}" aria-label="View complete package details for {p['title']}">Itinerary</a>
              <a class="pk-enq" href="{p['wa']}" target="_blank" rel="noopener noreferrer" aria-label="Enquire about {p['title']} on WhatsApp">Enquire</a></div>
            </div>
            <div class="pk-sub"><a href="tel:+{WA}"><i class="fa-solid fa-phone"></i> Call</a><a href="{p['quote']}" target="_blank" rel="noopener noreferrer"><i class="fa-solid fa-bolt"></i> Instant Quote</a></div>
          </div>
        </article>'''

# destination cards (keep exact images / copy / links)
dest = cut('<div class="dest-grid carousel-track" id="destCarousel">', '<button type="button" class="carousel-nav carousel-next"')
dest_cards = re.findall(r'<div class="dest-card">.*?</div>\s*</div>\s*</div>', dest, re.S)
assert len(dest_cards) == 6, len(dest_cards)
dest_inner = '\n        '.join(dest_cards)

# diary + reel
diary = cut('<div class="dg-grid">', '<div class="pkg-viewall">', cut('<section class="section diary"', '<!-- ===== GOOGLE REVIEWS'))
reel_video = re.search(r'<div class="reel-card">.*?</div>', SRC, re.S).group(0)

# FAQ (verbatim from the existing package-page FAQPage schema)
want = [('kashmir-tour-package.html', 'Is it safe to travel to Kashmir in 2026?'),
        ('kashmir-tour-package.html', 'How do I reach Kashmir from Dharamshala?'),
        ('ladakh-tour-package.html', 'Do I need a permit to visit Pangong Tso, Nubra Valley or Tso Moriri?'),
        ('nepal-tour-package.html', 'Do Indian citizens need a visa or passport to visit Nepal?'),
        ('himachal-tour-package.html', 'Can I combine Himachal Pradesh with Uttarakhand in one trip?'),
        ('uttarakhand-tour-package.html', 'Can this package be customized?')]
faqs = []
for f, q in want:
    h = open(f, encoding='utf8').read()
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try: d = json.loads(m.group(1))
        except Exception: continue
        for it in d.get('@graph', [d]):
            if it.get('@type') == 'FAQPage':
                for e in it['mainEntity']:
                    if e['name'].strip() == q: faqs.append((e['name'].strip(), e['acceptedAnswer']['text'].strip()))
assert len(faqs) == 6, [q for _, q in want if q not in [x[0] for x in faqs]]
faq_html = ''.join(f'''
        <div class="rj-q"><button type="button" aria-expanded="false"><span>{html.escape(q)}</span><i class="fa-solid fa-plus"></i></button><div class="a" role="region"><p>{html.escape(a)}</p></div></div>''' for q, a in faqs)

DESTS = ['Kashmir', 'Himachal Pradesh', 'Uttarakhand', 'Ladakh', 'Sikkim', 'Nepal']
dest_opts = ''.join(f'<option>{d}</option>' for d in DESTS)
marq = ''.join(f'<span>{d}</span>' for d in DESTS)
marq2 = marq + marq

BODY = f'''<body class="rj">
  <div id="rjLoader" role="status" aria-live="polite" aria-label="Loading">
    <div class="rjl-emoji" aria-hidden="true"></div>
    <div class="rjl-brand"><b>RJ</b> Holidays</div>
    <div class="rjl-bar" aria-hidden="true"><i></i></div>
    <noscript><style>#rjLoader{{display:none!important}}</style></noscript>
  </div>
  <!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-5X8W599C"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->

  {header('home')}
  <main id="main-content">

  <!-- ===== HERO ===== -->
  <section class="rj-hero hero" id="home">
    <div class="rj-hero-bg">
      <video id="heroVideo" class="hero-video" autoplay muted loop playsinline preload="metadata" poster="images/hero-reel-poster.webp" aria-hidden="true">
        <source src="videos/hero-reel.mp4" type="video/mp4" />
      </video>
      <img class="hero-fallback" src="images/hero-main.webp" alt="Himalayan mountain camping under snow-capped peaks – RJ Holidays Dharamshala" width="2000" height="725" fetchpriority="high" />
    </div>
    <div class="rj-wrap">
      <div class="rj-hero-grid">
        <div>
          <p class="rj-eyebrow gold">Dharamshala's Most Trusted Travel Agency</p>
          <h1 class="rj-h1">Discover India's<br /><em>Most Breathtaking</em><br />Destinations</h1>
          <p class="sub">Kashmir · Himachal Pradesh · Uttarakhand · Ladakh · Sikkim · Nepal</p>
          <div class="rj-hero-actions" style="display:flex;flex-wrap:wrap;gap:12px;margin-bottom:26px">
            <a href="#packages" class="rj-btn terra">Explore Packages</a>
            <a href="https://wa.me/{WA}?text=Hi%20RJ%20Holidays%2C%20I%20want%20a%20custom%20tour%20quote!" class="rj-btn ghost" style="color:#fff" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp"></i> Get Custom Quote</a>
          </div>
        </div>
        <form class="rj-search" id="heroSearch" aria-label="Plan my trip">
          <div class="rj-field"><label for="hsDest">Where to?</label><select id="hsDest"><option value="">Kashmir, Ladakh, Nepal…</option>{dest_opts}</select></div>
          <div class="rj-field"><label for="hsWhen">When?</label><select id="hsWhen"><option>Flexible</option></select></div>
          <div class="rj-field"><label>Travellers</label><div class="rj-step"><button type="button" data-step="-1" aria-label="Fewer travellers">&minus;</button><output id="hsPax" aria-live="polite">2</output><button type="button" data-step="1" aria-label="More travellers">+</button></div></div>
          <div class="rj-field"><label for="hsStyle">Trip style</label><select id="hsStyle"><option>Not sure yet</option><option>Honeymoon</option><option>Family</option><option>Adventure</option><option>Pilgrimage</option></select></div>
          <button type="submit" class="rj-btn terra full">Plan my trip &rarr;</button>
        </form>
      </div>
      <a class="rj-scroll" href="#destinations" aria-label="Scroll to explore"><i></i>Scroll to explore</a>
    </div>
    <div class="rj-hero-progress" aria-hidden="true"><span id="heroProgress"></span></div>
  </section>

  <div class="rj-marq" aria-hidden="true">
    <div class="rj-marq-row">{marq2}</div>
    <div class="rj-marq-row rev">{marq2}</div>
  </div>

  <!-- ===== ABOUT ===== -->
  <section class="rj-sec rj-about" id="about">
    <div class="rj-wrap"><div class="rj-about-grid">
      <div class="rj-rv">
        <p class="rj-eyebrow">Our Story</p>
        <div class="rj-who"><span class="av"></span><span><b>Team RJ Holidays</b><b>Your travel planners</b></span></div>
        <p class="rj-big">RJ Holidays was founded by local <em>Himachali</em> travel enthusiasts who wanted to share the magic of the mountains with the world. Based on Dharamshala Road, we've been crafting unforgettable journeys since 2013.</p>
        <p class="more">We're not a large faceless corporation — we're your personal travel family. Every itinerary is hand-designed, every hotel is personally inspected, and every driver and guide is vetted for professionalism and passion.</p>
        <div class="rj-stats">
          <div><b>2,500<sup>+</sup></b><span>Happy Travellers</span></div>
          <div><b>50<sup>+</sup></b><span>Tour Packages</span></div>
          <div><b>4.9<sup>★</sup></b><span>Google Rating</span></div>
          <div><b>10<sup>+</sup></b><span>Years of Excellence in Tourism</span></div>
        </div>
        <ul class="rj-ticks">
          <li><i class="fa-solid fa-circle-check"></i> Registered Travel Agency, Himachal Pradesh</li>
          <li><i class="fa-solid fa-circle-check"></i> 2,500+ Happy Travellers Across India</li>
          <li><i class="fa-solid fa-circle-check"></i> 10+ Years of Excellence in Tourism</li>
          <li><i class="fa-solid fa-circle-check"></i> No Hidden Costs – Complete Transparency</li>
        </ul>
        <p style="margin-top:30px"><a href="https://wa.me/{WA}?text=Hi%20RJ%20Holidays%2C%20I%20want%20to%20know%20more%20about%20your%20packages!" class="rj-btn dark" target="_blank" rel="noopener noreferrer">Talk to Our Experts <i class="fa-solid fa-arrow-right"></i></a></p>
      </div>
      <div class="rj-about-img rj-rv">
        <img src="https://i.ibb.co/3bJZ76Q/RJ-Holidays-Dharamshala-Trusted-Travel-Agency.jpg" alt="RJ-Holidays-Dharamshala-Trusted-Travel-Agency" loading="lazy" />
        <div class="badge"><strong>10+</strong> Years in Travel</div>
      </div>
    </div></div>
  </section>

  <!-- ===== DESTINATIONS ===== -->
  <section class="rj-sec rj-dest dark" id="destinations">
    <div class="rj-wrap rj-dest-head rj-rv">
      <p class="rj-eyebrow gold">Where Do You Want to Go?</p>
      <h2 class="rj-h2">Popular <em>Destinations</em></h2>
      <p class="rj-lead">From snow-capped peaks to serene valleys — every journey with RJ Holidays is crafted for memories that last a lifetime.</p>
    </div>
    <div class="carousel-wrap">
      <button type="button" class="carousel-nav carousel-prev" data-carousel-target="destCarousel" aria-label="Previous destination"><i class="fa-solid fa-chevron-left"></i></button>
      <div class="rj-dest-track dest-grid carousel-track" id="destCarousel">
        {dest_inner}
      </div>
      <button type="button" class="carousel-nav carousel-next" data-carousel-target="destCarousel" aria-label="Next destination"><i class="fa-solid fa-chevron-right"></i></button>
    </div>
    <div class="rj-dest-more"><a href="destinations.html" class="rj-btn ghost" style="color:#fff">All destinations <i class="fa-solid fa-arrow-right"></i></a></div>
  </section>

  <!-- ===== PACKAGES ===== -->
  <section class="rj-sec rj-pk packages" id="packages">
    <div class="rj-wrap">
      <div class="rj-rv">
        <p class="rj-eyebrow">Hand-Crafted Itineraries</p>
        <h2 class="rj-h2">Our Most Loved <em>Packages</em></h2>
        <p class="rj-lead">A few traveller favourites to start with — all-inclusive, designed by experts who have personally explored every route.</p>
      </div>
      <div class="rj-chips" id="pkChips" role="group" aria-label="Filter packages"></div>
      <p class="rj-showing" id="pkShowing" aria-live="polite"></p>
      <div class="pk-grid" id="pkGrid">{pk_cards}
      </div>
      <div class="rj-more"><a href="packages.html" class="rj-btn dark">View All 6 Packages <i class="fa-solid fa-arrow-right"></i></a></div>
    </div>
  </section>

  <!-- ===== TRIP STYLES ===== -->
  <section class="rj-sec rj-styles" id="trip-styles">
    <div class="rj-wrap">
      <div class="rj-rv"><p class="rj-eyebrow">Travel Your Way</p>
      <h2 class="rj-h2">One travel desk. <em>Every kind of trip.</em></h2></div>
      <div class="rj-style-grid">
        <button type="button" class="rj-style s1 rj-rv" data-style="honeymoon"><i class="fa-solid fa-heart"></i><b>Honeymoon</b><small>Romantic escapes for two</small></button>
        <button type="button" class="rj-style s2 rj-rv" data-style="family"><i class="fa-solid fa-people-roof"></i><b>Family</b><small>Easy, comfortable and fun</small></button>
        <button type="button" class="rj-style s3 rj-rv" data-style="adventure"><i class="fa-solid fa-mountain"></i><b>Adventure</b><small>Treks, passes and thrills</small></button>
        <button type="button" class="rj-style s4 rj-rv" data-style="pilgrimage"><i class="fa-solid fa-dharmachakra"></i><b>Pilgrimage</b><small>Sacred journeys</small></button>
        <button type="button" class="rj-style s5 rj-rv" data-style="custom"><i class="fa-solid fa-wand-magic-sparkles"></i><b>Custom</b><small>Tell us your idea</small></button>
      </div>
    </div>
  </section>

  <!-- ===== WHY CHOOSE US ===== -->
  <section class="rj-sec rj-why" id="why">
    <div class="rj-wrap">
      <div class="rj-rv"><p class="rj-eyebrow">Why Travellers Trust Us</p>
      <h2 class="rj-h2">The RJ Holidays <em>Difference</em></h2></div>
      <div class="rj-why-grid">
        <div class="why-card"><span class="n">01</span><h3>Local Expertise</h3><p>Born and raised in Dharamshala, our team knows every hidden gem across the Himalayas that guidebooks miss.</p></div>
        <div class="why-card"><span class="n">02</span><h3>Handpicked Hotels &amp; Stays</h3><p>We carefully select hotels, resorts, and homestays based on quality, comfort, location, and guest reviews to ensure a memorable stay.</p></div>
        <div class="why-card"><span class="n">03</span><h3>Best Price Guarantee</h3><p>Direct partnerships with hotels, airlines, and transport providers mean you always get the best value.</p></div>
        <div class="why-card"><span class="n">04</span><h3>100% Customisable</h3><p>Your trip, your way. From budget backpacking to luxury retreats — every itinerary is built around you.</p></div>
      </div>
    </div>
  </section>

  <!-- ===== HOW IT WORKS ===== -->
  <section class="rj-sec rj-how" id="how">
    <div class="rj-wrap">
      <div class="rj-rv"><p class="rj-eyebrow">How It Works</p>
      <h2 class="rj-h2">From first hello <em>to final sunset.</em></h2></div>
      <ol class="rj-steps" style="list-style:none;padding:0">
        <li class="rj-rv"><span class="ico"><i class="fa-regular fa-comments"></i></span><small>Step 01</small><h3>Tell us the dream</h3><p>Share your dates, budget and the kind of trip you want, on a call or on WhatsApp.</p></li>
        <li class="rj-rv"><span class="ico"><i class="fa-regular fa-map"></i></span><small>Step 02</small><h3>Get your plan</h3><p>We send a day-by-day itinerary with hotel options, transfers and one clear price.</p></li>
        <li class="rj-rv"><span class="ico"><i class="fa-solid fa-sliders"></i></span><small>Step 03</small><h3>Tweak &amp; confirm</h3><p>Change anything until it feels right, then confirm and we lock it in.</p></li>
        <li class="rj-rv"><span class="ico"><i class="fa-solid fa-plane-departure"></i></span><small>Step 04</small><h3>Travel worry-free</h3><p>Your planner stays on call throughout the trip, so you can simply enjoy it.</p></li>
      </ol>
    </div>
  </section>

  <!-- ===== BUDGET PLANNER ===== -->
  <section class="rj-sec rj-plan" id="planner">
    <div class="rj-wrap">
      <div class="rj-rv"><p class="rj-eyebrow">Trip Budget Planner</p>
      <h2 class="rj-h2">What will my <em>trip cost?</em></h2>
      <p class="rj-lead">Move the sliders for an indicative estimate, then send it to us for an exact, all-in quote.</p></div>
      <div class="rj-plan-grid">
        <form class="rj-panel" id="planForm" onsubmit="return false">
          <div class="rj-field"><label for="bpDest">Destination</label><select id="bpDest">{dest_opts}</select></div>
          <div class="rj-row2">
            <div class="rj-field"><label>Nights</label><div class="rj-step"><button type="button" data-t="bpNights" data-d="-1" aria-label="Fewer nights">&minus;</button><output id="bpNights">5</output><button type="button" data-t="bpNights" data-d="1" aria-label="More nights">+</button></div></div>
            <div class="rj-field"><label>Adults 12+</label><div class="rj-step"><button type="button" data-t="bpAdults" data-d="-1" aria-label="Fewer adults">&minus;</button><output id="bpAdults">2</output><button type="button" data-t="bpAdults" data-d="1" aria-label="More adults">+</button></div></div>
          </div>
          <div class="rj-field"><label>Children 2–11</label><div class="rj-step"><button type="button" data-t="bpKids" data-d="-1" aria-label="Fewer children">&minus;</button><output id="bpKids">0</output><button type="button" data-t="bpKids" data-d="1" aria-label="More children">+</button></div></div>
          <span class="rj-lbl">Stay</span>
          <div class="rj-tier">
            <label><input type="radio" name="bpTier" value="3"><span>3★<small>&nbsp;</small></span></label>
            <label><input type="radio" name="bpTier" value="4" checked><span>4★<small>Most popular</small></span></label>
            <label><input type="radio" name="bpTier" value="5"><span>5★<small>&nbsp;</small></span></label>
          </div>
          <span class="rj-lbl">Add-ons</span>
          <div class="rj-add">
            <label><input type="checkbox" id="bpFlights"> Return flights <small>quoted separately</small></label>
            <label><input type="checkbox" id="bpSight"> Sightseeing &amp; activities <small id="bpSightNote"></small></label>
            <label><input type="checkbox" id="bpIns"> Travel insurance <small id="bpInsNote"></small></label>
          </div>
        </form>
        <aside class="rj-sum" aria-live="polite">
          <h3>Your trip, at a glance</h3>
          <dl>
            <div><dt>From</dt><dd>Dharamshala</dd></div>
            <div><dt>To</dt><dd id="sumTo"></dd></div>
            <div><dt>Nights</dt><dd id="sumNights"></dd></div>
            <div><dt>Guests</dt><dd id="sumGuests"></dd></div>
            <div><dt>Stay</dt><dd id="sumStay"></dd></div>
          </dl>
          <small style="font:600 11px var(--sans);letter-spacing:.22em;text-transform:uppercase;color:rgba(255,255,255,.55)">Estimated total</small>
          <div class="rj-total" id="sumTotal">₹0</div>
          <p class="note">Indicative only. Final price depends on dates, hotels and availability.</p>
          <a class="rj-btn terra full" id="planQuote" href="https://wa.me/{WA}" target="_blank" rel="noopener noreferrer">Get my exact quote</a>
        </aside>
      </div>
    </div>
  </section>

  <!-- ===== REEL ===== -->
  <section class="rj-sec rj-reel" id="reels">
    <div class="rj-wrap">
      <div class="rj-rv"><p class="rj-eyebrow">RJ Holidays On Reel</p>
      <h2 class="rj-h2">Travel Moments <em>In Motion</em></h2>
      <p class="rj-lead">A glimpse of the journeys we plan across the Himalayas.</p></div>
      {reel_video}
      <div class="rj-more"><a href="https://www.instagram.com/rjholidays9" class="rj-btn dark" target="_blank" rel="noopener noreferrer">Follow Us on Instagram <i class="fa-solid fa-arrow-right"></i></a></div>
    </div>
  </section>

  <!-- ===== PHOTO DIARY ===== -->
  <section class="rj-sec rj-diary" id="diary">
    <div class="rj-wrap">
      <div class="rj-rv"><p class="rj-eyebrow">Visual Travel Diary</p>
      <h2 class="rj-h2">Moments From <em>Our Journeys</em></h2>
      <p class="rj-lead">Photographs from across the Himalayas. Click any photo to view full-screen.</p></div>
      {diary}
      <div class="rj-more"><a href="gallery.html" class="rj-btn dark">View Full Photo Gallery <i class="fa-solid fa-arrow-right"></i></a></div>
    </div>
  </section>

  <!-- ===== GOOGLE REVIEWS ===== -->
  <section class="rj-sec rj-rev dark" id="reviews">
    <div class="rj-wrap">
      <div class="rj-rv"><p class="rj-eyebrow gold">What Travellers Say</p>
      <h2 class="rj-h2">Google <em>Reviews</em></h2>
      <div class="reviews-aggregate">
        <div class="agg-stars"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i></div>
        <span class="agg-score">4.9 / 5</span><span class="agg-count">Based on 120+ Google Reviews</span>
      </div></div>
      <div class="carousel-wrap" id="reviewsCarouselWrap">
        <button type="button" class="carousel-nav carousel-prev" data-carousel-target="reviewsCarousel" aria-label="Previous review" hidden><i class="fa-solid fa-chevron-left"></i></button>
        <div class="reviews-grid carousel-track" id="reviewsCarousel" aria-live="polite"><p class="reviews-status" id="reviewsStatus">Loading genuine Google reviews…</p></div>
        <button type="button" class="carousel-nav carousel-next" data-carousel-target="reviewsCarousel" aria-label="Next review" hidden><i class="fa-solid fa-chevron-right"></i></button>
      </div>
      <div class="reviews-cta"><a href="https://g.page/r/CWxcRDSsEXpLEBM/review" target="_blank" rel="noopener noreferrer" class="btn-reviews"><img src="https://i.ibb.co/LDvF75yX/Google-Review.png" alt="Google-Review" class="google-logo" /> View All Google Reviews <i class="fa-solid fa-arrow-up-right-from-square"></i></a></div>
    </div>
  </section>

  <!-- ===== FAQ ===== -->
  <section class="rj-sec rj-faq" id="faq">
    <div class="rj-wrap"><div class="rj-faq-wrap">
      <div class="rj-rv"><p class="rj-eyebrow">Good To Know</p>
      <h2 class="rj-h2">Questions, <em>answered.</em></h2></div>
      <div class="rj-faq-list" id="faqList">{faq_html}
      </div>
    </div></div>
  </section>

  <!-- ===== CONTACT + MAP ===== -->
  <section class="rj-sec rj-contact dark" id="contact">
    <div class="rj-wrap">
      <div class="rj-contact-grid">
        <div class="rj-rv">
          <p class="rj-eyebrow gold">Plan Your Trip</p>
          <h2 class="rj-h2">Get in <em>Touch</em></h2>
          <p class="rj-lead">Have a destination in mind? Drop us a message and our travel experts will craft the perfect itinerary for you.</p>
          <div style="margin-top:22px">
          <a href="tel:+{WA}" class="cl-row"><span>Call</span><strong>+91 93176 18833</strong></a>
          <a href="https://wa.me/{WA}" class="cl-row" target="_blank" rel="noopener noreferrer"><span>WhatsApp</span><strong>+91 93176 18833</strong></a>
          <a href="mailto:rjholidays9@gmail.com" class="cl-row"><span>Email</span><strong>rjholidays9@gmail.com</strong></a>
          <div class="cl-row"><span>Address</span><strong>Dharamshala Road, Dharamshala, Himachal Pradesh 176215, India</strong></div>
          <div class="cl-row"><span>Hours</span><strong>Monday – Sunday: 9:00 AM – 6:00 PM</strong></div></div>
          <div class="trust-box"><h3>Why Book With Us?</h3><ul>
            <li><i class="fa-solid fa-circle-check"></i> Free itinerary planning</li><li><i class="fa-solid fa-circle-check"></i> No booking fees</li>
            <li><i class="fa-solid fa-circle-check"></i> Transparent pricing</li><li><i class="fa-solid fa-circle-check"></i> 24/7 support on-trip</li>
            <li><i class="fa-solid fa-circle-check"></i> 100% customisable tours</li></ul></div>
        </div>
        <div class="contact-form-wrap rj-rv">
{cut('<form class="contact-form"', '</form>')}</form>
        </div>
      </div>
      <div class="map-block" id="findus">
        <p class="rj-eyebrow gold">Visit Our Office</p>
        <h2 class="rj-h2">Find <em>Us</em></h2>
        <div class="map-wrap">
{re.search(r'<iframe[^>]*google\.com/maps.*?</iframe>', SRC, re.S).group(0)}
        </div>
        <a href="https://wa.me/{WA}?text=Hi%20RJ%20Holidays%2C%20I%20want%20to%20plan%20a%20trip!" class="rj-btn terra" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp"></i> Chat on WhatsApp</a>
      </div>
    </div>
  </section>
  </main>

  {footer()}
  <script src="js/main.js" defer></script>
  <script src="js/theme.js" defer></script>
  <script src="js/rj.js" defer></script>
</body>
</html>
'''

# ---------------------------------------------------------------- splice into the existing document
head = SRC[:SRC.index('<body>')]
head = re.sub(r'<link rel="preload" href="https://fonts\.googleapis\.com/css2\?[^"]*"', f'<link rel="preload" href="{FONTS}"', head)
head = re.sub(r'(<noscript><link rel="stylesheet" href=")https://fonts\.googleapis\.com/css2\?[^"]*', r'\1' + FONTS, head)
head = head.replace('<link rel="stylesheet" href="css/style.css" />\n  <link rel="stylesheet" href="css/theme.css" />',
                    '<link rel="stylesheet" href="css/rj.css" />')
assert 'css/rj.css' in head and 'Cormorant' in head
open('index.html', 'w', encoding='utf8').write(head + BODY)
print('index.html rebuilt', len(head + BODY), 'bytes')
