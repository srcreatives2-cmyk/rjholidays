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
        if (out.id.indexOf('bp') === 0) calc(true);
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

  /* budget planner.
     Land cost per person per night = the package's own "from" price / nights (these packages are priced ex-Dharamshala, 3-star).
     Getting there = extra road/rail distance versus starting from Dharamshala, at TRAVEL_PER_KM per person (round trip share). */
  var BASE = {};
  $$('.pk-card').forEach(function (c) {
    var reg = ($('.pk-reg', c) || {}).textContent, price = +(($('.pk-from strong', c) || {}).textContent || '').replace(/[^\d]/g, '');
    var m = (($('.pk-tags span', c) || {}).textContent || '').match(/(\d+)\s*Nights/);
    if (reg && price && m) BASE[reg] = price / (+m[1]);
  });
  var TIER = { 3: 1, 4: 1.28, 5: 1.75 }, CHILD = 0.6, TRAVEL_PER_KM = 6;
  var CITY = { 'Dharamshala': [32.219, 76.320], 'Pathankot': [32.274, 75.652], 'Amritsar': [31.634, 74.872], 'Chandigarh': [30.733, 76.779], 'Delhi': [28.614, 77.209],
    'Jammu': [32.727, 74.857], 'Shimla': [31.105, 77.173], 'Manali': [32.239, 77.189], 'Dehradun': [30.316, 78.032], 'Haridwar': [29.946, 78.164], 'Jaipur': [26.912, 75.787],
    'Lucknow': [26.847, 80.947], 'Ahmedabad': [23.023, 72.572], 'Mumbai': [19.076, 72.878], 'Hyderabad': [17.385, 78.487], 'Bengaluru': [12.972, 77.594], 'Chennai': [13.083, 80.271], 'Kolkata': [22.573, 88.364] };
  var HUB = { 'Kashmir': [34.084, 74.797], 'Himachal Pradesh': [31.105, 77.173], 'Uttarakhand': [30.316, 78.032], 'Ladakh': [34.153, 77.577], 'Sikkim': [27.339, 88.612], 'Nepal': [27.717, 85.324] };
  var km = function (a, b) { var r = Math.PI / 180, dLat = (b[0] - a[0]) * r, dLon = (b[1] - a[1]) * r;
    var x = Math.sin(dLat / 2) * Math.sin(dLat / 2) + Math.cos(a[0] * r) * Math.cos(b[0] * r) * Math.sin(dLon / 2) * Math.sin(dLon / 2);
    return 6371 * 2 * Math.atan2(Math.sqrt(x), Math.sqrt(1 - x)) * 1.25; }; // x1.25: road/rail is longer than the straight line
  var plan = $('#planForm');
  function calc(showErr) {
    if (!plan) return;
    var from = $('#bpFrom').value, to = $('#bpDest').value;
    var n = +$('#bpNights').textContent, a = +$('#bpAdults').textContent, k = +$('#bpKids').textContent;
    var tier = +($('input[name=bpTier]:checked') || {}).value || 4;
    var err = $('#bpErr'), quote = $('#planQuote'), tot = $('#sumTotal');
    var msg = !from ? 'Please choose your starting location.' : !to ? 'Please choose your destination.' :
      (!BASE[to] || !HUB[to] || !CITY[from]) ? 'We could not price that route online. Please WhatsApp us for a quote.' : (n < 1 || a < 1) ? 'Please select at least 1 night and 1 adult.' : '';
    $('#bpFrom').parentNode.classList.toggle('bad', !!showErr && !from);
    $('#bpDest').parentNode.classList.toggle('bad', !!showErr && !to);
    $('#sumFrom').textContent = from || '\u2014'; $('#sumTo').textContent = to || '\u2014';
    $('#sumNights').textContent = n + (n === 1 ? ' night' : ' nights');
    $('#sumGuests').textContent = a + (a === 1 ? ' adult' : ' adults') + (k ? ', ' + k + (k === 1 ? ' child' : ' children') : '');
    $('#sumStay').textContent = tier + '-star';
    if (msg) {
      tot.textContent = 'Select your route'; tot.classList.add('muted'); $('#sumTravel').textContent = '\u2014';
      quote.removeAttribute('href'); quote.setAttribute('aria-disabled', 'true');
      err.hidden = !showErr; err.textContent = showErr ? msg : '';
      return false;
    }
    err.hidden = true; err.textContent = ''; tot.classList.remove('muted'); quote.removeAttribute('aria-disabled');
    var guests = a + k * CHILD;
    var extra = Math.max(0, km(CITY[from], HUB[to]) - km(CITY.Dharamshala, HUB[to]));
    var travelPP = Math.round(extra * TRAVEL_PER_KM / 100) * 100, travel = travelPP * guests;
    var land = BASE[to] * n * TIER[tier] * guests, total = land + travel;
    $('#sumTravel').textContent = travel ? '+' + inr(travel) : 'Included';
    tot.textContent = inr(total);
    quote.href = wa('Hi RJ Holidays, I used your budget planner. Route: ' + from + ' to ' + to + ', ' + n + ' nights, ' + $('#sumGuests').textContent + ', ' + tier + '-star stay. Estimate ' + inr(total) + '. Please send me an exact quote.');
    return true;
  }
  if (plan) {
    bindSteppers(plan, null, 0, 30);
    $$('#planForm select, #planForm input').forEach(function (el) { el.addEventListener('change', function () { calc(true); }); });
    $('#planQuote').addEventListener('click', function (e) { if (!calc(true)) { e.preventDefault(); $('#bpErr').scrollIntoView({ block: 'center', behavior: 'smooth' }); } });
    calc(false);
  }


  /* Popular Destinations slider: transform based, seamless loop (3 identical sets), pointer swipe, autoplay with pause. */
  (function initDestSlider() {
    var root = $('#destSlider'), vp = $('#destCarousel'); if (!root || !vp) return;
    var cards = $$('.dest-card', vp), N = cards.length; if (N < 2) return;
    var rail = document.createElement('div'); rail.className = 'dsl-rail';
    var mk = function (c, clone) { var e = clone ? c.cloneNode(true) : c; if (clone) { e.setAttribute('aria-hidden', 'true'); $$('a,button', e).forEach(function (x) { x.tabIndex = -1; }); } return e; };
    cards.forEach(function (c) { vp.removeChild(c); });
    cards.forEach(function (c) { rail.appendChild(mk(c, true)); });   // set A (clones)
    cards.forEach(function (c) { rail.appendChild(c); });             // set B (real)
    cards.forEach(function (c) { rail.appendChild(mk(c, true)); });   // set C (clones)
    vp.appendChild(rail);
    var idx = N, step = 0, anim = true, busy = false, timer = null, hover = false, drag = null, reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var dots = $('#destDots'); for (var d = 0; d < N; d++) dots.appendChild(document.createElement('span'));
    var measure = function () { var c = rail.children[0]; step = c.getBoundingClientRect().width + (parseFloat(getComputedStyle(rail).columnGap) || 0); };
    var place = function (extra) { rail.style.transform = 'translate3d(' + (-idx * step + (extra || 0)) + 'px,0,0)'; };
    var setDots = function () { $$('span', dots).forEach(function (s, i) { s.classList.toggle('on', i === ((idx % N) + N) % N); }); };
    var noAnim = function (fn) { rail.classList.add('no-anim'); fn(); void rail.offsetWidth; rail.classList.remove('no-anim'); };
    var go = function (to) {
      idx = to; busy = true; place(); setDots(); if (reduce) settle();
      clearTimeout(go._t);
      go._t = setTimeout(function () { if (busy) settle(); }, 850); // fallback if transitionend is lost (e.g. relayout cancelled the transition)
    };
    var settle = function () { // after the slide ends, silently jump back into the middle set (identical pixels, so no visible change)
      if (idx >= 2 * N) idx -= N; else if (idx < N) idx += N;
      noAnim(place); busy = false; };
    rail.addEventListener('transitionend', function (e) { if (e.target === rail && e.propertyName === 'transform') settle(); });
    var next = function () { if (!busy) go(idx + 1); }, prev = function () { if (!busy) go(idx - 1); };
    var play = function () { stop(); if (reduce) return; timer = setInterval(function () { if (!hover && !drag && !document.hidden) next(); }, 5000); };
    var stop = function () { if (timer) clearInterval(timer); timer = null; };
    $('#destNext').addEventListener('click', function () { next(); play(); });
    $('#destPrev').addEventListener('click', function () { prev(); play(); });
    root.addEventListener('mouseenter', function () { hover = true; }); root.addEventListener('mouseleave', function () { hover = false; });
    root.addEventListener('focusin', function () { hover = true; }); root.addEventListener('focusout', function () { hover = false; });
    root.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { next(); play(); } else if (e.key === 'ArrowLeft') { prev(); play(); } });
    // swipe / drag
    var moved = false;
    vp.addEventListener('pointerdown', function (e) {
      if (e.pointerType === 'mouse' && e.button !== 0) return;
      if (busy) return; drag = { x: e.clientX, y: e.clientY, t: Date.now(), id: e.pointerId, lock: null }; moved = false; });
    vp.addEventListener('pointermove', function (e) {
      if (!drag || e.pointerId !== drag.id) return;
      var dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      if (drag.lock === null && Math.abs(dx) + Math.abs(dy) > 8) drag.lock = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
      if (drag.lock === 'y') { drag = null; return; }
      if (drag.lock === 'x') { if (!moved) { moved = true; vp.classList.add('dragging'); rail.classList.add('no-anim'); try { vp.setPointerCapture(e.pointerId); } catch (_) {} } place(dx); }
    });
    var end = function (e) {
      if (!drag || (e && e.pointerId !== drag.id)) return;
      var dx = (e ? e.clientX : drag.x) - drag.x, dt = Math.max(1, Date.now() - drag.t); drag = null;
      vp.classList.remove('dragging'); rail.classList.remove('no-anim');
      if (!moved) return;
      var v = Math.abs(dx) / dt; // px/ms
      var steps = Math.round(-dx / step); if (!steps && (Math.abs(dx) > step * 0.18 || v > 0.5)) steps = dx < 0 ? 1 : -1;
      steps = Math.max(-2, Math.min(2, steps));
      if (steps) go(idx + steps); else { busy = true; place(); busy = false; }
      play();
    };
    vp.addEventListener('pointerup', end); vp.addEventListener('pointercancel', end);
    vp.addEventListener('click', function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    vp.addEventListener('dragstart', function (e) { e.preventDefault(); });
    var relayout = function () {
      measure();
      if (!busy) noAnim(place);
      // if busy, skip the re-place: settle() re-places with the new step when the running transition ends
    };
    if (window.ResizeObserver) new ResizeObserver(relayout).observe(vp); else window.addEventListener('resize', relayout);
    $$('img', rail).forEach(function (im) { if (!im.complete) im.addEventListener('load', relayout, { once: true }); });
    document.addEventListener('visibilitychange', function () { if (!document.hidden) play(); });
    // Pause autoplay while the slider is off-screen, so slides don't advance while lazy images are still loading
    if ('IntersectionObserver' in window) {
      var inView = false;
      new IntersectionObserver(function (es) {
        inView = es[0].isIntersecting;
        if (inView) play(); else stop();
      }, { threshold: 0.1 }).observe(root);
    }
    measure(); noAnim(place); setDots(); play();
    root.setAttribute('tabindex', '0');
  })();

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

/* RJ Holidays weather — load the live-weather feature (css + js) on every page.
   Absolute paths so it works from the site root and from /blog/ posts too. */
(function () {
  'use strict';
  if (window.__rjWxBoot) return; window.__rjWxBoot = true;
  if (!document.querySelector('link[href="/css/weather.css"]')) {
    var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = '/css/weather.css';
    document.head.appendChild(l);
  }
  if (!document.querySelector('script[src="/js/weather.js"]')) {
    var s = document.createElement('script'); s.src = '/js/weather.js'; s.defer = true;
    document.head.appendChild(s);
  }
})();
