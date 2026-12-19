/* RJ Holidays v6 – interactions: hero search, package filter, trip styles,
   budget planner, FAQ accordion, scroll reveal. Enquiry/CRM logic stays in main.js. */
(function () {
  'use strict';
  var WA = '919317618833';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var wa = function (t) { return 'https://wa.me/' + WA + '?text=' + encodeURIComponent(t); };
  var inr = function (n) { return '\u20B9' + Math.round(n).toLocaleString('en-IN'); };

  /* header: scrolled state; keep burger / header in sync after whichever handler toggled the menu */
  var header = $('.rj-header'), burger = $('#hamburger'), nav = $('#navLinks');
  if (header) {
    var onScroll = function () { header.classList.toggle('scrolled', window.scrollY > 40); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
    if (burger && nav) {
      var sync = function () {
        var open = nav.classList.contains('open');
        burger.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); header.classList.toggle('menu-open', open);
        document.body.style.overflow = open ? 'hidden' : '';
      };
      var before = false;
      document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('#hamburger')) before = nav.classList.contains('open'); }, true);
      burger.addEventListener('click', function () {
        requestAnimationFrame(function () {
          if (nav.classList.contains('open') === before) nav.classList.toggle('open'); // no other script handled the click (privacy/terms pages)
          sync();
        });
      });
      $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { nav.classList.remove('open'); sync(); }); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { nav.classList.remove('open'); sync(); } });
    }
  }
  /* active link on same-page / path match for pages that do not set it */
  if (nav && !$('a.active', nav)) {
    var here = location.pathname.split('/').pop() || 'index.html';
    $$('a', nav).forEach(function (a) { var h = a.getAttribute('href'); if (h && h.indexOf('#') < 0 && h !== '/' && h === here) a.classList.add('active'); });
  }
  /* shared extras for pages that do not load main.js */
  if (!$('script[src*="main.js"]')) {
    var ye = $('#year'); if (ye) ye.textContent = new Date().getFullYear();
    var bt = $('#backToTop');
    if (bt) { window.addEventListener('scroll', function () { bt.classList.toggle('visible', window.scrollY > 400); }, { passive: true }); bt.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); }); }
  }
  /* loader: hide once the page has loaded (theme.js does the same on pages that load it; this is idempotent) */
  var loader = $('#rjLoader');
  if (loader) {
    var hide = function () { loader.classList.add('done'); };
    if (document.readyState === 'complete') setTimeout(hide, 250); else window.addEventListener('load', function () { setTimeout(hide, 350); });
    window.addEventListener('pageshow', function (e) { if (e.persisted) hide(); });
  }

  /* stepper buttons */
  function bindSteppers(root, getOut, min, max) {
    $$('button[data-t],button[data-step]', root).forEach(function (b) {
      b.addEventListener('click', function () {
        var out = b.dataset.t ? document.getElementById(b.dataset.t) : getOut(); if (!out) return;
        var lim = { bpNights: [1, 30], bpAdults: [1, 20], bpKids: [0, 10] }[out.id] || [min, max];
        var v = Math.min(lim[1], Math.max(lim[0], (+out.textContent || 0) + (+(b.dataset.d || b.dataset.step))));
        out.textContent = v; out.dispatchEvent(new Event('change', { bubbles: true }));
        if (out.id.indexOf('bp') === 0) calc();
      });
    });
  }

  /* hero search -> WhatsApp enquiry + jump to contact */
  var hs = $('#heroSearch');
  if (hs) {
    bindSteppers(hs, function () { return $('#hsPax'); }, 1, 20);
    var when = $('#hsWhen');
    if (when) {
      var now = new Date(), mo = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
      for (var i = 0; i < 9; i++) { var d = new Date(now.getFullYear(), now.getMonth() + i, 1); var o = document.createElement('option'); o.textContent = mo[d.getMonth()] + ' ' + d.getFullYear(); when.appendChild(o); }
    }
    hs.addEventListener('submit', function (e) {
      e.preventDefault();
      var dest = $('#hsDest').value || 'a destination I am still deciding';
      var msg = 'Hi RJ Holidays, I want to plan a trip to ' + dest + '. When: ' + when.value + '. Travellers: ' + $('#hsPax').textContent + '. Trip style: ' + $('#hsStyle').value + '.';
      window.open(wa(msg), '_blank', 'noopener');
    });
  }

  /* package filter chips */
  var grid = $('#pkGrid'), chips = $('#pkChips'), showing = $('#pkShowing');
  if (grid && chips) {
    var cards = $$('.pk-card', grid);
    var cats = [['all', 'All trips'], ['honeymoon', 'Honeymoon'], ['family', 'Family'], ['adventure', 'Adventure'], ['pilgrimage', 'Pilgrimage']];
    var count = function (k) { return k === 'all' ? cards.length : cards.filter(function (c) { return c.dataset.cat.split(' ').indexOf(k) > -1; }).length; };
    cats.forEach(function (c) {
      if (!count(c[0])) return;
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rj-chip' + (c[0] === 'all' ? ' on' : ''); b.dataset.k = c[0];
      b.innerHTML = c[1] + '<sup>' + count(c[0]) + '</sup>'; b.setAttribute('aria-pressed', c[0] === 'all');
      chips.appendChild(b);
    });
    var apply = function (k) {
      var n = 0;
      cards.forEach(function (c) { var ok = k === 'all' || c.dataset.cat.split(' ').indexOf(k) > -1; c.hidden = !ok; if (ok) { n++; c.classList.add('in'); } });
      $$('.rj-chip', chips).forEach(function (b) { var on = b.dataset.k === k; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
      showing.textContent = 'Showing ' + n + ' of ' + cards.length + ' packages';
    };
    chips.addEventListener('click', function (e) { var b = e.target.closest('.rj-chip'); if (b) apply(b.dataset.k); });
    apply('all');
    $$('.rj-style').forEach(function (s) {
      s.addEventListener('click', function () {
        var k = s.dataset.style;
        if (k === 'custom') { window.open(wa('Hi RJ Holidays, I have my own trip idea and want a custom itinerary.'), '_blank', 'noopener'); return; }
        apply(k); document.getElementById('packages').scrollIntoView({ behavior: 'smooth' });
      });
    });
  }

  /* budget planner. Base = the package's own "from" price per person / nights (3-star level) */
  var BASE = {};
  $$('.pk-card').forEach(function (c) {
    var reg = ($('.pk-reg', c) || {}).textContent, price = +(($('.pk-from strong', c) || {}).textContent || '').replace(/[^\d]/g, '');
    var m = (($('.pk-tags span', c) || {}).textContent || '').match(/(\d+)\s*Nights/);
    if (reg && price && m) BASE[reg] = price / (+m[1]);
  });
  var TIER = { 3: 1, 4: 1.28, 5: 1.75 }, CHILD = 0.6, SIGHT = 1100, INS = 0.03;
  function calc() {
    var dest = $('#bpDest'); if (!dest) return;
    var n = +$('#bpNights').textContent, a = +$('#bpAdults').textContent, k = +$('#bpKids').textContent;
    var tier = +($('input[name=bpTier]:checked') || {}).value || 4;
    var pp = (BASE[dest.value] || 3000) * n * TIER[tier];
    var base = pp * (a + k * CHILD);
    var sight = $('#bpSight').checked ? SIGHT * Math.ceil(n * 0.6) * (a + k * CHILD) : 0;
    var ins = $('#bpIns').checked ? (base + sight) * INS : 0;
    var total = base + sight + ins;
    $('#bpSightNote').textContent = '~' + inr(SIGHT) + ' / person / day';
    $('#bpInsNote').textContent = '~3% of trip cost';
    $('#sumTo').textContent = dest.value; $('#sumNights').textContent = n + (n === 1 ? ' night' : ' nights');
    $('#sumGuests').textContent = a + (a === 1 ? ' adult' : ' adults') + (k ? ', ' + k + (k === 1 ? ' child' : ' children') : '');
    $('#sumStay').textContent = tier + '-star';
    $('#sumTotal').textContent = inr(total);
    var flights = $('#bpFlights').checked ? ' Return flights needed too.' : '';
    $('#planQuote').href = wa('Hi RJ Holidays, I used your budget planner: ' + dest.value + ', ' + n + ' nights, ' + $('#sumGuests').textContent + ', ' + tier + '-star stay. Estimate ' + inr(total) + '.' + flights + ' Please send me an exact quote.');
  }
  if ($('#planForm')) {
    bindSteppers($('#planForm'), null, 0, 30);
    $$('#planForm select, #planForm input').forEach(function (el) { el.addEventListener('change', calc); });
    calc();
  }

  /* FAQ accordion (one open at a time) */
  $$('.rj-q').forEach(function (q) {
    var btn = $('button', q), a = $('.a', q);
    btn.addEventListener('click', function () {
      var open = !q.classList.contains('open');
      $$('.rj-q.open').forEach(function (o) { o.classList.remove('open'); $('.a', o).style.maxHeight = 0; $('button', o).setAttribute('aria-expanded', 'false'); });
      if (open) { q.classList.add('open'); a.style.maxHeight = a.scrollHeight + 'px'; btn.setAttribute('aria-expanded', 'true'); }
    });
  });

  /* scroll reveal */
  var rv = $$('.rj-rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: .12, rootMargin: '0px 0px -40px 0px' });
    rv.forEach(function (el) { io.observe(el); });
  } else rv.forEach(function (el) { el.classList.add('in'); });

})();
