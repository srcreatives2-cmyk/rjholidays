"""Shared header / footer / fonts for the v6 design. Imported by build_inner.py."""
WA = '919317618833'
FONTS = ('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400;1,500;1,600'
         '&family=Jost:wght@300;400;500;600;700&display=swap')

LINKS = [('/', 'Home', 'home'), ('destinations.html', 'Destinations', 'destinations'), ('packages.html', 'Packages', 'packages'),
         ('gallery.html', 'Gallery', 'gallery'), ('blog.html', 'Blog', 'blog'), ('taxi-service-dharamshala.html', 'Taxi Service', 'taxi'),
         ('/#about', 'About Us', 'about'), ('/#reviews', 'Reviews', 'reviews'), ('contact.html', 'Contact', 'contact')]


def header(active=''):
    a = ''.join('<a href="%s"%s>%s</a>' % (h, ' class="active"' if k == active else '', t) for h, t, k in LINKS)
    return f'''<header class="rj-header" id="navbar">
    <div class="rj-header-in">
      <a href="/" class="rj-brand" aria-label="RJ Holidays home"><span class="rj-mark"><i>RJ</i></span><span class="rj-brand-t"><b>Holidays</b><small>Travel Studio</small></span></a>
      <nav class="rj-nav" id="navLinks" aria-label="Main">{a}
        <div class="rj-nav-foot"><a href="tel:+{WA}">+91 93176 18833</a><a href="mailto:rjholidays9@gmail.com">rjholidays9@gmail.com</a></div>
      </nav>
      <a class="rj-call" href="tel:+{WA}" aria-label="Call RJ Holidays"><i class="fa-solid fa-phone"></i></a>
      <a href="https://wa.me/{WA}?text=Hi%20RJ%20Holidays%2C%20I%20want%20a%20custom%20tour%20quote!" class="rj-btn terra rj-cta-d" target="_blank" rel="noopener noreferrer">Book Now</a>
      <button class="rj-burger" id="hamburger" aria-label="Toggle menu" aria-expanded="false"><span></span><span></span></button>
    </div>
  </header>'''


FLOATS = f'''
  <a href="https://wa.me/{WA}?text=Hi%20RJ%20Holidays%2C%20I%20want%20to%20plan%20a%20trip!" class="whatsapp-float" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp"><i class="fa-brands fa-whatsapp"></i></a>
  <button id="backToTop" class="back-to-top" aria-label="Back to top"><i class="fa-solid fa-chevron-up"></i></button>'''


def footer(floats=True):
    f = f'''<footer class="rj-footer">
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
  </footer>'''
    return f + (FLOATS if floats else '')
