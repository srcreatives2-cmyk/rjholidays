# Builds destinations.html + contact.html, rebuilds the packages.html grid, and syncs shared footer / nav links.
import re, glob, json, html
R='/home/claude/rj/rjholidays-main/'
rd=lambda f: open(R+f,encoding='utf8').read()
def wr(f,s): open(R+f,'w',encoding='utf8').write(s)
WA='https://wa.me/919317618833'

# ---------- shared footer ----------
FOOTER='''  <footer class="footer">
    <div class="footer-top">
      <div class="container">
        <div class="footer-grid">
          <div class="footer-brand">
            <div class="footer-logo"><span class="logo-rj">RJ</span><span class="logo-holidays">Holidays</span></div>
            <p>Dharamshala's most trusted travel agency, crafting unforgettable journeys across the Himalayas since 2013.</p>
            <h4 class="fc-title">Contact Details</h4>
            <ul class="footer-contact">
              <li><i class="fa-solid fa-location-dot"></i> Dharamshala Road, Himachal Pradesh 176215</li>
              <li><i class="fa-solid fa-phone"></i> <a href="tel:+919317618833">+91 93176 18833</a></li>
              <li><i class="fa-solid fa-envelope"></i> <a href="mailto:rjholidays9@gmail.com">rjholidays9@gmail.com</a></li>
            </ul>
            <a class="footer-wa" href="https://wa.me/919317618833?text=Hi%20RJ%20Holidays%2C%20I%20want%20to%20plan%20a%20trip!" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp"></i> Instant WhatsApp Support</a>
            <div class="social-links">
              <a href="https://www.facebook.com/rjholidays" aria-label="Facebook" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-facebook-f"></i></a>
              <a href="https://www.instagram.com/rjholidays9" aria-label="Instagram" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-instagram"></i></a>
              <a href="https://wa.me/919317618833" aria-label="WhatsApp" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp"></i></a>
              <a href="https://g.page/r/CWxcRDSsEXpLEBM/review" aria-label="Google Reviews" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-google"></i></a>
            </div>
          </div>
          <div class="footer-col">
            <h4>Quick Links</h4>
            <ul>
              <li><a href="/">Home</a></li>
              <li><a href="destinations.html">Destinations</a></li>
              <li><a href="packages.html">Packages</a></li>
              <li><a href="gallery.html">Gallery &amp; Testimonials</a></li>
              <li><a href="blog.html">Blog</a></li>
              <li><a href="taxi-service-dharamshala.html">Taxi Service</a></li>
              <li><a href="/#about">About Us</a></li>
              <li><a href="/#reviews">Reviews</a></li>
              <li><a href="contact.html">Contact</a></li>
            </ul>
          </div>
          <div class="footer-col">
            <h4>Popular Destinations</h4>
            <ul>
              <li><a href="kashmir-tour-package.html">Kashmir</a></li>
              <li><a href="himachal-tour-package.html">Himachal Pradesh</a></li>
              <li><a href="uttarakhand-tour-package.html">Uttarakhand</a></li>
              <li><a href="sikkim-tour-package.html">Sikkim</a></li>
              <li><a href="ladakh-tour-package.html">Ladakh</a></li>
              <li><a href="nepal-tour-package.html">Nepal</a></li>
            </ul>
          </div>
          <div class="footer-col">
            <h4>Policies &amp; Care</h4>
            <ul>
              <li><a href="terms-conditions.html">Terms &amp; Conditions</a></li>
              <li><a href="privacy-policy.html">Privacy Policy</a></li>
              <li><a href="contact.html">Get Custom Itinerary Quote</a></li>
            </ul>
          </div>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="container">
        <p>&copy; 2013–<span id="year">2026</span> RJ Holidays. All rights reserved. | <a href="privacy-policy.html">Privacy Policy</a> | <a href="terms-conditions.html">Terms &amp; Conditions</a> | Designed with <i class="fa-solid fa-heart" style="color:#ff2079"></i> in Dharamshala</p>
      </div>
    </div>
  </footer>'''

# ---------- head template (from packages.html) ----------
pk=rd('packages.html')
HEAD_T=pk[:pk.index('</head>')]
def head(title,desc,path,schema):
    h=HEAD_T
    h=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',h,flags=re.S)
    h=re.sub(r'(<meta name="description" content=")[^"]*',r'\g<1>'+desc,h)
    h=re.sub(r'(<meta name="keywords" content=")[^"]*',r'\g<1>'+'Himalayan tour packages, Dharamshala travel agency, RJ Holidays',h)
    h=h.replace('https://rjholidays.online/packages.html','https://rjholidays.online/'+path)
    h=re.sub(r'(<meta property="og:title" content=")[^"]*',r'\g<1>'+title,h)
    h=re.sub(r'(<meta property="og:description" content=")[^"]*',r'\g<1>'+desc,h)
    h=re.sub(r'(<meta name="twitter:title" content=")[^"]*',r'\g<1>'+title,h)
    h=re.sub(r'(<meta name="twitter:description" content=")[^"]*',r'\g<1>'+desc,h)
    h=re.sub(r'\s*<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
    return h+'\n  <script type="application/ld+json">\n'+json.dumps(schema,indent=2,ensure_ascii=False)+'\n  </script>\n</head>\n'
NAV=pk[pk.index('<body>') if '<body>' in pk else pk.index('<body'):pk.index('  <main id="main-content">')]
TAIL='''  <a href="https://wa.me/919317618833?text=Hi%20RJ%20Holidays%2C%20I%20want%20to%20plan%20a%20trip!" class="whatsapp-float" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp"><i class="fa-brands fa-whatsapp"></i></a>
  <button id="backToTop" class="back-to-top" aria-label="Back to top"><i class="fa-solid fa-chevron-up"></i></button>
  <div class="mobile-cta" id="mobileCta">
    <a class="mc-wa" href="https://wa.me/919317618833?text=Hi%20RJ%20Holidays%2C%20I%20want%20to%20plan%20a%20trip!" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp"></i> WhatsApp</a>
    <a class="mc-call" href="tel:+919317618833"><i class="fa-solid fa-phone"></i> Call Now</a>
  </div>
  <script src="js/main.js" defer></script>
  <script src="js/theme.js" defer></script>
</body>
</html>
'''
def hero(crumb,eyebrow,h1,em,desc):
    return f'''  <section class="page-hero">
    <div class="container">
      <div class="breadcrumb-row"><a href="/">Home</a><span>/</span><span>{crumb}</span></div>
      <p class="hero-eyebrow">{eyebrow}</p>
      <h1>{h1} <em>{em}</em></h1>
      <p class="ph-desc">{desc}</p>
    </div>
  </section>
'''
# ---------- DESTINATIONS ----------
D=[('Kashmir','kashmir','The Paradise on Earth','https://i.ibb.co/Psj80BLK/Kashmir-Tour-Package-IMGCentury.jpg','Srinagar · Gulmarg · Pahalgam · Sonamarg'),
('Himachal Pradesh','himachal',"Land of Gods & Mountains",'https://i.ibb.co/LDZ0JNqR/Himachal-Tour-Package.jpg','Shimla · Manali · Dharamshala · Dalhousie'),
('Uttarakhand','uttarakhand','Land of Spirituality and Adventure','https://i.ibb.co/357XMB54/Uttarakhand-Tour-Package.jpg','Nainital · Ranikhet · Almora · Kausani · Jim Corbett'),
('Ladakh','ladakh','The Land of High Passes','https://i.ibb.co/gZ82K2kx/Ladakh-Tour-Package.jpg','Leh · Nubra Valley · Pangong Tso · Tso Moriri'),
('Sikkim','sikkim','The Land of Mystical Beauty','https://i.ibb.co/ynSK7Gzm/Sikkim-Tour-Package.jpg','Gangtok · Tsomgo · Pelling · Lachung · Ravangla'),
('Nepal','nepal','Land of the Himalayas','https://i.ibb.co/cSfXKmTY/Nepal-Tour-Package.jpg','Kathmandu · Pokhara · Chitwan · Nagarkot')]
cards=''
for n,s,t,img,pl in D:
    cards+=f'''
        <article class="dest-tile">
          <a class="dt-img" href="{s}-tour-package.html" tabindex="-1" aria-hidden="true"><img src="{img}" alt="{n} tour packages" loading="lazy" /><span class="dt-chip"><i class="fa-solid fa-location-dot"></i> {n}</span></a>
          <div class="dt-body">
            <h2>{n}</h2>
            <p class="dt-places">{" | ".join(pl.split(" · "))}</p>
            <p class="dt-desc">{html.escape(t,quote=False)}</p>
            <a class="dt-btn" href="{s}-tour-package.html">View Guide &amp; Packages <i class="fa-solid fa-arrow-right"></i></a>
          </div>
        </article>'''
dest_main=hero('Destinations','Top Recommendations','Popular','Destinations','Six Himalayan regions, planned end-to-end by RJ Holidays. Pick a destination to see its guide, itinerary and package prices.')+f'''
  <section class="section dest-page">
    <div class="container">
      <div class="dp-head">
        <p class="section-eyebrow">Where Do You Want To Go?</p>
        <h2 class="section-title">Famous &amp; Most Visited <em>Destinations</em></h2>
        <p class="section-desc">From snow-capped peaks to serene valleys — every journey with RJ Holidays is crafted for memories that last a lifetime.</p>
      </div>
      <div class="dt-grid">{cards}
      </div>
      <div class="pkg-viewall">
        <a href="packages.html" class="btn-pill dark">View All Packages <i class="fa-solid fa-arrow-right"></i></a>
      </div>
    </div>
  </section>

'''
sch_d={"@context":"https://schema.org","@graph":[{"@type":"CollectionPage","@id":"https://rjholidays.online/destinations.html#page","url":"https://rjholidays.online/destinations.html","name":"Himalayan Destinations | RJ Holidays","isPartOf":{"@id":"https://rjholidays.online/#website"}},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://rjholidays.online/"},{"@type":"ListItem","position":2,"name":"Destinations","item":"https://rjholidays.online/destinations.html"}]},{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":d[0],"url":f"https://rjholidays.online/{d[1]}-tour-package.html"} for i,d in enumerate(D)]}]}
wr('destinations.html',head('Himalayan Destinations – Kashmir, Himachal, Ladakh, Sikkim, Nepal | RJ Holidays','Explore RJ Holidays destinations: Kashmir, Himachal Pradesh, Uttarakhand, Ladakh, Sikkim and Nepal. View each destination guide and tour package prices.','destinations.html',sch_d)+NAV+'  <main id="main-content">\n\n'+dest_main+'  </main>\n'+FOOTER+'\n'+TAIL)

# ---------- CONTACT ----------
idx=rd('index.html')
form=idx[idx.index('        <div class="contact-form-wrap">'):idx.index('      </div>\n      <div class="map-block"')]
iframe=idx[idx.index('          <iframe'):idx.index('        </div>\n        <a href="https://wa.me/919317618833?text=Hi%20RJ%20Holidays%2C%20I%20want%20to%20plan%20a%20trip!" class="btn-pill')]
form=form.replace('<label for="name">','<label for="name">').replace('Send Enquiry','Get Free Quote on WhatsApp')
contact_main=hero('Contact','Local Office Support','Get Your Free','Custom Quote','Tell us your dates, budget and destination — our travel experts will reply with a transparent itinerary and quotation.')+'''
  <section class="section contact-page">
    <div class="container">
      <div class="cp-grid">
        <div class="cp-left">
          <p class="section-eyebrow">Local Office Support</p>
          <h2 class="section-title">We Are Always <em>Available For You</em></h2>
          <p class="section-desc">Whether you need a quick weather check before packing, advice on a route, or a custom itinerary for family or honeymoon, our team is at your service.</p>
          <a href="https://wa.me/919317618833" class="cp-row wa" target="_blank" rel="noopener noreferrer"><span><i class="fa-brands fa-whatsapp"></i> WhatsApp:</span><strong>+91 93176 18833</strong></a>
          <a href="tel:+919317618833" class="cp-row"><span><i class="fa-solid fa-phone"></i> Call:</span><strong>+91 93176 18833</strong></a>
          <a href="mailto:rjholidays9@gmail.com" class="cp-row"><span><i class="fa-solid fa-envelope"></i> Email:</span><strong>rjholidays9@gmail.com</strong></a>
          <div class="cp-row"><span><i class="fa-solid fa-location-dot"></i> Base:</span><strong>Dharamshala Road, Dharamshala, Himachal Pradesh 176215, India</strong></div>
          <div class="cp-row"><span><i class="fa-regular fa-clock"></i> Hours:</span><strong>Monday – Sunday: 9:00 AM – 6:00 PM</strong></div>
          <div class="cp-map">
            <div class="cp-map-title"><i class="fa-solid fa-location-dot"></i> Office Location • Dharamshala</div>
            <div class="map-wrap">
'''+iframe+'''            </div>
          </div>
          <div class="trust-box">
            <h3>Why Book With Us?</h3>
            <ul>
              <li><i class="fa-solid fa-circle-check"></i> Free itinerary planning</li>
              <li><i class="fa-solid fa-circle-check"></i> No booking fees</li>
              <li><i class="fa-solid fa-circle-check"></i> Transparent pricing</li>
              <li><i class="fa-solid fa-circle-check"></i> 24/7 support on-trip</li>
              <li><i class="fa-solid fa-circle-check"></i> 100% customisable tours</li>
            </ul>
          </div>
        </div>
'''+form+'''      </div>
    </div>
  </section>

'''
sch_c={"@context":"https://schema.org","@graph":[{"@type":"ContactPage","@id":"https://rjholidays.online/contact.html#page","url":"https://rjholidays.online/contact.html","name":"Contact RJ Holidays","isPartOf":{"@id":"https://rjholidays.online/#website"}},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://rjholidays.online/"},{"@type":"ListItem","position":2,"name":"Contact","item":"https://rjholidays.online/contact.html"}]}]}
wr('contact.html',head('Contact RJ Holidays – Get a Free Custom Tour Quote | Dharamshala','Contact RJ Holidays in Dharamshala for a free custom tour quote. Call or WhatsApp +91 93176 18833, email rjholidays9@gmail.com or send an enquiry.','contact.html',sch_c)+NAV+'  <main id="main-content">\n\n'+contact_main+'  </main>\n'+FOOTER+'\n'+TAIL)

# ---------- PACKAGES grid rebuild ----------
p=rd('packages.html')
g0=p.index('      <div class="pkg-grid">'); g1=p.index('    </div>\n  </section>',g0)
grid=p[g0:g1]
out=''
for m in re.finditer(r'<div class="pkg-card">(.*?)\n        </div>\n(?=\n|      </div>)',grid,flags=re.S):
    c=m.group(1)
    g=lambda pat,d='': (re.search(pat,c,flags=re.S).group(1).strip() if re.search(pat,c,flags=re.S) else d)
    img=g(r'<img src="([^"]+)"'); alt=g(r'<img [^>]*alt="([^"]*)"'); badge=g(r'<span class="pkg-badge[^"]*">([^<]*)')
    rating=g(r'pkg-rating"><i[^>]*></i>\s*([\d.]+)'); dur=g(r'fa-clock"></i>\s*([^<]+)'); pax=g(r'fa-users"></i>\s*([^<]+)')
    title=g(r'<h2>(.*?)</h2>'); desc=g(r'<h2>.*?</h2>\s*<p>(.*?)</p>'); price=g(r'</span>\s*(₹[\d,]+)<em>')
    url=g(r'href="([^"]+-tour-package\.html)"'); enq=g(r'class="btn-pkg" [^>]*?href="([^"]+)"') or g(r'href="(https://wa\.me[^"]+)"')
    q=WA+'?text=Hi%2C%20I%27d%20like%20an%20instant%20quote%20for%20the%20'+re.sub(r'\W+','%20',title)+'%20package.'
    bd=f'<span class="pk-badge">{badge}</span>' if badge else ''
    out+=f'''
        <article class="pk-card">
          <div class="pk-top">
            <img src="{img}" alt="{alt}" loading="lazy" />
            {bd}
            <h2>{title}</h2>
          </div>
          <div class="pk-body">
            <div class="pk-row"><span class="pk-dur"><i class="fa-regular fa-clock"></i> {dur}</span><span class="pk-rate"><span class="stars" aria-hidden="true">★★★★★</span><b>{rating}</b></span></div>
            <div class="pk-price-row"><div><small>From (per person)</small><strong>{price}</strong></div><span class="pk-pax"><i class="fa-solid fa-users"></i> {pax}</span></div>
            <p class="pk-desc">{desc}</p>
            <div class="pk-actions">
              <a class="pk-wa" aria-label="Enquire about {title} package" href="{enq}" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp"></i> WhatsApp</a>
              <a class="pk-call" href="tel:+919317618833"><i class="fa-solid fa-phone"></i> Call</a>
              <a class="pk-quote" href="{q}" target="_blank" rel="noopener noreferrer"><i class="fa-solid fa-bolt"></i> Instant Quote</a>
            </div>
            <a class="pk-more" href="{url}" aria-label="View details for {title}">View Complete Package Details <i class="fa-solid fa-arrow-right"></i></a>
          </div>
        </article>'''
n=out.count('<article')
print('packages converted:',n, 'orig cards:',grid.count('class="pkg-card"'))
assert n==grid.count('class="pkg-card"')
p=p[:g0]+'      <div class="pk-grid pk-grid-2">'+out+'\n      </div>\n'+p[g1:]
# hero header -> page-hero
h0=p.index('  <section class="pkg-hero-header">'); h1_=p.index('  </section>',h0)+len('  </section>\n')
p=p[:h0]+hero('Packages','Hand-Crafted Itineraries','All Our Tour','Packages','Six Himalayan journeys, all-inclusive and designed by travel experts who have personally explored every route. Pick a destination below or get a custom quote on WhatsApp.')+p[h1_:]
wr('packages.html',p)

# ---------- shared footer + nav links on every page ----------
for f in glob.glob(R+'*.html'):
    fn=f.split('/')[-1]
    s=open(f,encoding='utf8').read(); o=s
    if '<footer class="footer">' in s and fn not in ('destinations.html','contact.html'):
        s=re.sub(r'  <footer class="footer">.*?</footer>',lambda m:FOOTER,s,count=1,flags=re.S)
    def fixnav(m):
        b=m.group(0)
        b=re.sub(r'href="(?:/|index\.html)?#destinations"','href="destinations.html"',b)
        b=re.sub(r'href="(?:/|index\.html)?#contact"','href="contact.html"',b)
        return b
    s=re.sub(r'<nav class="nav-links".*?</nav>',fixnav,s,flags=re.S)
    if s!=o: open(f,'w',encoding='utf8').write(s); print('synced',fn)
# sitemap
sm=rd('sitemap.xml')
for path,pr in (('destinations.html','0.8'),('contact.html','0.7')):
    if path not in sm:
        sm=sm.replace('</urlset>',f'  <url><loc>https://rjholidays.online/{path}</loc><lastmod>2026-12-18</lastmod><priority>{pr}</priority><changefreq>monthly</changefreq></url>\n</urlset>')
wr('sitemap.xml',sm)
