#!/usr/bin/env python3
"""v6 design for the inner pages. Run from the repo root AFTER tools/build_rj.py:  python3 tools/build_inner.py

* packages.html / destinations.html / contact.html  -> rebuilt with the new components. <head> (SEO, schema, GTM)
  is kept; hero copy, package data, destination copy, contact details, form and map are taken from the old page.
* every other page (package guides, taxi, gallery, blog, legal, blog template) -> header + footer swapped for the
  new ones, theme.css replaced by css/rj-shell.css (palette + type + header/footer). Page content is untouched.
Idempotent: pages already converted are skipped.
"""
import re, sys, glob, os
sys.path.insert(0, os.path.dirname(__file__))
from rj_parts import WA, FONTS, header, footer, FLOATS

S = re.S
ACTIVE = {'packages': 'packages', 'destinations': 'destinations', 'contact': 'contact', 'gallery': 'gallery', 'blog': 'blog', 'blog-post': 'blog',
          'taxi-service-dharamshala': 'taxi'}
LOADER = '''<div id="rjLoader" role="status" aria-live="polite" aria-label="Loading">
    <div class="rjl-brand"><b>RJ</b> Holidays</div>
    <div class="rjl-bar" aria-hidden="true"><i></i></div>
    <noscript><style>#rjLoader{display:none!important}</style></noscript>
  </div>
  <!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-5X8W599C"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
'''


def fonts(h):
    h = re.sub(r'https://fonts\.googleapis\.com/css2\?[^"\']*', FONTS, h)
    return h


def swap_css(h, new):
    h = re.sub(r'\s*<link rel="stylesheet" href="css/(?:style|theme|blog|gallery)\.css"\s*/?>', lambda m: m.group(0) if 'blog' in m.group(0) or 'gallery' in m.group(0) else '', h)
    h = re.sub(r'(</head>)', f'  <link rel="stylesheet" href="css/{new}" />\n\\1', h, count=1)
    return fonts(h)


def head_of(h):
    return h[:h.index('<body')]


def inline_style_strip(head):
    # old hub pages carried a small scoped <style> (breadcrumb / page-hero) that the new design does not use
    return re.sub(r'\s*<style>\s*/\* Minimal, scoped additions.*?</style>', '', head, flags=S)


def hub_shell(old, active, body_main, scripts='<script src="js/main.js" defer></script>'):
    head = swap_css(inline_style_strip(head_of(old)), 'rj.css')
    head = re.sub(r'\s*<link rel="stylesheet" href="css/(?:gallery|blog)\.css"\s*/?>', '', head)
    return (head + '<body class="rj">\n  ' + LOADER + '\n  ' + header(active) + '\n  <main id="main-content">\n' + body_main + '\n  </main>\n\n  ' + footer(True) +
            f'\n  {scripts}\n  <script src="js/theme.js" defer></script>\n  <script src="js/rj.js" defer></script>\n</body>\n</html>\n')


def page_hero(crumb, eyebrow, h1, desc):
    return f'''  <section class="rj-page-hero">
    <div class="rj-wrap">
      <nav class="rj-crumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><span>{crumb}</span></nav>
      <p class="rj-eyebrow gold">{eyebrow}</p>
      <h1 class="rj-h2">{h1}</h1>
      <p class="rj-lead">{desc}</p>
    </div>
  </section>'''


def hero_bits(old):
    g = lambda p: re.search(p, old, S).group(1)
    return g(r'class="hero-eyebrow">(.*?)</p>'), g(r'<section class="page-hero">.*?<h1>(.*?)</h1>'), g(r'class="ph-desc">(.*?)</p>')


def conv_em(h1):  # old <em> styling -> same markup, new CSS colours it
    return h1


LEGACY = """
/* ---- legacy pages: re-map the old palette tokens to the new one ---- */
body.rj-legacy{--brand:#b86633;--brand-dark:#a2562a;--brand-light:#f5e8dc;--gold:#b86633;--gold-light:#e8c89c;--gold-dark:#a2562a;--champagne:#d3b177;
  --dark:#101e2a;--text:#101e2a;--muted:#6b747c;--light-bg:#f8f4ed;--cream:#f8f4ed;--ivory:#f8f4ed;--navy:#101e2a;--navy-mid:#17293a;--navy-light:#1e3d50;
  --border:#e4ddcf;--pink:#b86633;--pink-2:#d3b177;--lavender:#f8f4ed;--peach:#f8f4ed;--violet:#1e3d50;--radius:16px;--radius-lg:22px;--radius-md:16px;
  --font-display:'Cormorant Garamond',Georgia,serif;--font-body:'Jost',system-ui,sans-serif;--grad:linear-gradient(90deg,#b86633,#d3b177);--grad-cta:#b86633;
  font-family:var(--sans);background:var(--cream);color:var(--ink);-webkit-font-smoothing:antialiased}
body.rj-legacy h1,body.rj-legacy h2,body.rj-legacy h3,body.rj-legacy h4{font-family:var(--serif);font-weight:500;letter-spacing:0}
body.rj-legacy h1 em,body.rj-legacy h2 em,body.rj-legacy h3 em{font-style:italic;color:var(--terra)}
body.rj-legacy :is(.btn-primary,.btn-nav,.btn-pill,.btn-whatsapp,.btn-outline,.btn-pkg,.pk-wa,.pk-call,.pk-quote){border-radius:999px}
body.rj-legacy :is(.btn-primary,.btn-nav){background:var(--terra);border-color:var(--terra);color:#fff}
body.rj-legacy :is(.section-eyebrow,.hero-eyebrow){font-family:var(--sans);letter-spacing:.3em;text-transform:uppercase;color:var(--terra)}
body.rj-legacy .rj-header a{text-decoration:none}
body.rj-legacy :is(.rj-nav,.rj-brand,.rj-footer) a{text-decoration:none}
body.rj-legacy .rj-footer ul{list-style:none;margin:0;padding:0}
body.rj-legacy .rj-footer :is(h4,p){font-family:var(--sans)}
body.rj-legacy .rj-footer h4{font-weight:700}
body.rj-legacy .rj-footer .mark{font-family:var(--serif)}
body.rj-legacy .rj-brand-t b{font-family:var(--serif);font-weight:500}
body.rj-legacy main{padding-top:0}
body.rj-legacy :is(.page-hero,.pkg-hero-header,.article-hero,.gallery-hero,.dest-hero,.hero:not(.rj-hero)){scroll-margin-top:100px}
body.rj-legacy :is(.page-hero,.legal-hero){padding-top:max(var(--hero-pt,0px),150px)}
"""


def make_shell_css():
    s = open('css/rj.css', encoding='utf8').read()
    def sl(a, b):
        i = s.index(a); j = s.index(b, i) if b else len(s)
        return s[i:j]
    out = ('/* RJ Holidays v6 shell: tokens + header + footer + loader for pages that keep their own layout CSS.\n   GENERATED from css/rj.css by tools/build_inner.py - edit rj.css, not this file. */\n'
           + sl(':root{', '/* ---------- eyebrow') + sl('/* ---------- buttons', '/* ---------- hero') .split('/* ---------- hero')[0]
           + sl('/* ---------- header', '/* ---------- hero') + sl('/* ---------- footer', '/* ---------- reveal') + ':focus-visible{outline:2px solid var(--terra);outline-offset:3px}\n' + LEGACY)
    # the first slice ends before eyebrow; header slice stops before hero. de-duplicate accidental repeats is not needed (disjoint ranges)
    open('css/rj-shell.css', 'w', encoding='utf8').write(out)


# ------------------------------------------------------------------ packages
def build_packages():
    old = open('packages.html', encoding='utf8').read()
    if 'class="rj"' in old: return 'packages (already v6)'
    idx = open('index.html', encoding='utf8').read()
    grid = re.search(r'<div class="rj-chips".*?<div class="rj-more">', idx, S).group(0)
    grid = grid.rsplit('<div class="rj-more">', 1)[0]
    ey, h1, desc = hero_bits(old)
    main = page_hero('Packages', ey, h1, desc) + f'''
  <section class="rj-sec rj-pk packages">
    <div class="rj-wrap">
      {grid}
      <div class="rj-more" style="margin-top:44px;flex-direction:column;align-items:center;gap:14px;text-align:center">
        <p class="rj-lead" style="margin:0">Want something different? We will build it around your dates and budget.</p>
        <a href="https://wa.me/{WA}?text=Hi%20RJ%20Holidays%2C%20I%20want%20a%20custom%20tour%20quote!" class="rj-btn terra" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp"></i> Get a custom quote</a>
      </div>
    </div>
  </section>'''
    # old grid classes pk-grid-2 not needed; keep package pk-card data identical to the homepage
    open('packages.html', 'w', encoding='utf8').write(hub_shell(old, 'packages', main))
    return 'packages'


# ------------------------------------------------------------------ destinations
def build_destinations():
    old = open('destinations.html', encoding='utf8').read()
    if 'class="rj"' in old: return 'destinations (already v6)'
    tiles = re.findall(r'<article class="dest-tile">(.*?)</article>', old, S)
    assert len(tiles) == 6, len(tiles)
    out = ''
    for t in tiles:
        g = lambda p: re.search(p, t, S).group(1)
        href = g(r'class="dt-img" href="([^"]+)"'); img = g(r'<img src="([^"]+)"'); alt = g(r'alt="([^"]*)"')
        chip = (re.search(r'class="dt-chip">(.*?)</span>', t, S) or [None, ''])[1]
        name = g(r'<h2>(.*?)</h2>'); places = g(r'class="dt-places">(.*?)</p>').replace(' | ', ' · '); desc = g(r'class="dt-desc">(.*?)</p>')
        btn = g(r'class="dt-btn"[^>]*>(.*?)<i')
        out += f'''
        <article class="dest-tile rj-rv">
          <a class="dt-img" href="{href}" tabindex="-1" aria-hidden="true"><img src="{img}" alt="{alt}" loading="lazy" />{('<span class="dt-chip">'+chip+'</span>') if chip else ''}</a>
          <div class="dt-body">
            <span class="pk-reg">{places}</span>
            <h2>{name}</h2>
            <p class="dt-desc">{desc}</p>
            <a class="dt-btn" href="{href}">{btn.strip()} <i class="fa-solid fa-arrow-right"></i></a>
          </div>
        </article>'''
    ey, h1, desc = hero_bits(old)
    head_ey = re.search(r'class="section-eyebrow">(.*?)</p>', old).group(1)
    head_t = re.search(r'<h2 class="section-title">(.*?)</h2>', old, S).group(1)
    head_d = re.search(r'class="section-desc">(.*?)</p>', old, S).group(1)
    main = page_hero('Destinations', ey, h1, desc) + f'''
  <section class="rj-sec rj-pk dest-page">
    <div class="rj-wrap">
      <div class="rj-rv"><p class="rj-eyebrow">{head_ey}</p><h2 class="rj-h2">{head_t}</h2><p class="rj-lead">{head_d}</p></div>
      <div class="dt-grid">{out}
      </div>
    </div>
  </section>'''
    open('destinations.html', 'w', encoding='utf8').write(hub_shell(old, 'destinations', main))
    return 'destinations'


# ------------------------------------------------------------------ contact
def build_contact():
    old = open('contact.html', encoding='utf8').read()
    if 'class="rj"' in old: return 'contact (already v6)'
    form = re.search(r'<form class="contact-form".*?</form>', old, S).group(0)
    form = form.replace('class="btn-primary btn-full"', 'class="btn-primary"')
    iframe = re.search(r'<iframe[^>]*google\.com/maps.*?</iframe>', old, S).group(0)
    ey, h1, desc = hero_bits(old)
    s_ey = re.search(r'class="section-eyebrow">(.*?)</p>', old).group(1)
    s_t = re.search(r'<h2 class="section-title">(.*?)</h2>', old, S).group(1)
    s_d = re.search(r'class="section-desc">(.*?)</p>', old, S).group(1)
    main = page_hero('Contact', ey, h1, desc) + f'''
  <section class="rj-sec rj-contact dark" id="contact">
    <div class="rj-wrap">
      <div class="rj-contact-grid">
        <div class="rj-rv">
          <p class="rj-eyebrow gold">{s_ey}</p>
          <h2 class="rj-h2">{s_t}</h2>
          <p class="rj-lead">{s_d}</p>
          <div style="margin-top:22px">
            <a href="https://wa.me/{WA}" class="cl-row" target="_blank" rel="noopener noreferrer"><span>WhatsApp</span><strong>+91 93176 18833</strong></a>
            <a href="tel:+{WA}" class="cl-row"><span>Call</span><strong>+91 93176 18833</strong></a>
            <a href="mailto:rjholidays9@gmail.com" class="cl-row"><span>Email</span><strong>rjholidays9@gmail.com</strong></a>
            <div class="cl-row"><span>Base</span><strong>Dharamshala Road, Dharamshala, Himachal Pradesh 176215, India</strong></div>
            <div class="cl-row"><span>Hours</span><strong>Monday – Sunday: 9:00 AM – 6:00 PM</strong></div>
          </div>
          <div class="trust-box"><h3>Why Book With Us?</h3><ul>
            <li><i class="fa-solid fa-circle-check"></i> Free itinerary planning</li><li><i class="fa-solid fa-circle-check"></i> No booking fees</li>
            <li><i class="fa-solid fa-circle-check"></i> Transparent pricing</li><li><i class="fa-solid fa-circle-check"></i> 24/7 support on-trip</li>
            <li><i class="fa-solid fa-circle-check"></i> 100% customisable tours</li></ul></div>
        </div>
        <div class="contact-form-wrap rj-rv">
{form}
        </div>
      </div>
      <div class="map-block"><p class="rj-eyebrow gold">Office Location • Dharamshala</p>
        <div class="map-wrap">{iframe}</div>
      </div>
    </div>
  </section>'''
    open('contact.html', 'w', encoding='utf8').write(hub_shell(old, 'contact', main))
    return 'contact'


# ------------------------------------------------------------------ everything else
def migrate(path):
    h = open(path, encoding='utf8').read()
    if 'css/rj-shell.css' in h: return path + ' (already v6)'
    name = os.path.basename(path)[:-5]
    is_tpl = path.endswith('blog_template.html')
    h = re.sub(r'\s*<link rel="stylesheet" href="css/theme\.css"\s*/?>', '', h)
    h = re.sub(r'(</head>)', '  <link rel="stylesheet" href="css/rj-shell.css" />\n\\1', h, count=1)
    h = fonts(h)
    h = re.sub(r'<body(\s[^>]*)?>', '<body class="rj-legacy">', h, count=1)
    # header / footer
    nav, n1 = re.subn(r'<header class="navbar".*?</header>', lambda m: header(ACTIVE.get(name, '')), h, count=1, flags=S)
    h = nav
    h, n2 = re.subn(r'<footer class="footer">.*?</footer>', lambda m: footer(False), h, count=1, flags=S)
    if not is_tpl: assert n1 == 1 and n2 == 1, (path, n1, n2)
    # old fixed mobile contact bar is unstyled now -> drop (floating WhatsApp button replaces it)
    h = re.sub(r'\s*<!-- Mobile quick-contact bar -->\s*<div class="mobile-cta" id="mobileCta">.*?</div>', '', h, flags=S)
    h = re.sub(r'\s*<div class="mobile-cta" id="mobileCta">.*?</div>', '', h, flags=S)
    # pages that load main.js need #backToTop (main.js dereferences it); every page gets a WhatsApp button
    add = ''
    if 'class="whatsapp-float"' not in h and 'whatsapp-float' not in h.split('</footer>')[-1] and not is_tpl: add += FLOATS.split('\n  <button')[0]
    if 'main.js' in h and 'id="backToTop"' not in h and not is_tpl: add += '\n  <button id="backToTop" class="back-to-top" aria-label="Back to top"><i class="fa-solid fa-chevron-up"></i></button>'
    h = h.replace('</body>', add + '\n  <script src="js/rj.js" defer></script>\n</body>', 1)
    open(path, 'w', encoding='utf8').write(h)
    return path


if __name__ == '__main__':
    make_shell_css()
    done = [build_packages(), build_destinations(), build_contact()]
    skip = {'index.html', 'packages.html', 'destinations.html', 'contact.html'}
    for p in sorted(glob.glob('*.html') + glob.glob('blog/*.html') + ['tools/blog_template.html']):
        if os.path.basename(p) in skip and '/' not in p: continue
        if os.path.basename(p).startswith('google'): continue
        done.append(migrate(p))
    print('\n'.join(done))
