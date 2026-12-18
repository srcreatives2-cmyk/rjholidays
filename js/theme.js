// Theme behaviours: hero video control, hero progress bar, active nav link.
(function () {
  var v = document.getElementById('heroVideo');
  var bar = document.getElementById('heroProgress');
  if (v) {
    var conn = navigator.connection || {};
    var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches || conn.saveData;
    if (calm) { v.removeAttribute('autoplay'); v.pause(); }
    v.addEventListener('error', function () { v.style.display = 'none'; });
    if (bar) v.addEventListener('timeupdate', function () {
      if (v.duration) bar.style.width = (v.currentTime / v.duration * 100) + '%';
    });
  }
  // highlight current page / section in the nav
  var links = document.querySelectorAll('.nav-links a');
  var path = location.pathname.split('/').pop() || 'index.html';
  links.forEach(function (a) {
    var href = a.getAttribute('href') || '';
    if (href === path) a.classList.add('active');
  });
})();

// Photo diary lightbox
(function () {
  var items = Array.prototype.slice.call(document.querySelectorAll('.dg-item'));
  if (!items.length) return;
  var lb = document.createElement('div');
  lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
  lb.innerHTML = '<button class="x" aria-label="Close">&times;</button><button class="pv" aria-label="Previous">&#8249;</button><img alt="" /><button class="nx" aria-label="Next">&#8250;</button><div class="cap"></div>';
  document.body.appendChild(lb);
  var img = lb.querySelector('img'), cap = lb.querySelector('.cap'), i = 0;
  function show(n) { i = (n + items.length) % items.length; var a = items[i]; img.src = a.getAttribute('href'); img.alt = a.querySelector('img').alt; cap.innerHTML = a.getAttribute('data-lb') || ''; lb.classList.add('open'); }
  function hide() { lb.classList.remove('open'); }
  items.forEach(function (a, n) { a.addEventListener('click', function (e) { e.preventDefault(); show(n); }); });
  lb.querySelector('.x').onclick = hide; lb.querySelector('.pv').onclick = function () { show(i - 1); }; lb.querySelector('.nx').onclick = function () { show(i + 1); };
  lb.addEventListener('click', function (e) { if (e.target === lb) hide(); });
  document.addEventListener('keydown', function (e) { if (!lb.classList.contains('open')) return; if (e.key === 'Escape') hide(); if (e.key === 'ArrowLeft') show(i - 1); if (e.key === 'ArrowRight') show(i + 1); });
})();

// ===== Page loader: shows on load and whenever an internal link is clicked =====
(function () {
  var loader = document.getElementById('rjLoader');
  if (!loader) return;
  var started = Date.now(), MIN = 600;
  function hide() { loader.classList.add('done'); }
  function show() { loader.classList.remove('done'); }
  function hideSoon() { setTimeout(hide, Math.max(0, MIN - (Date.now() - started))); }
  if (document.readyState === 'complete') hideSoon(); else window.addEventListener('load', hideSoon);
  setTimeout(hide, 5000); // failsafe
  window.addEventListener('pageshow', function (e) { if (e.persisted) hide(); }); // back/forward cache
  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || (a.target && a.target !== '_self') || a.hasAttribute('download')) return;
    var u; try { u = new URL(a.href, location.href); } catch (_) { return; }
    if (u.origin !== location.origin) return;
    if (u.pathname === location.pathname && u.search === location.search) return; // same-page / anchor links
    started = Date.now(); show();
    setTimeout(hide, 8000); // if navigation is cancelled
  }, false);
})();

// ===== Welcome popup (homepage, first visit only) =====
(function () {
  if (!document.querySelector('.hero') || !document.getElementById('heroVideo')) return;
  var KEY = 'rj_welcome_seen_v1';
  try { if (localStorage.getItem(KEY)) return; } catch (_) {}
  var a = 0, b = 0, ans = 0, el, lastFocus;
  function newQ() { a = 2 + Math.floor(Math.random() * 8); b = 2 + Math.floor(Math.random() * 8); ans = a + b; var q = el.querySelector('.q'); if (q) q.textContent = a + ' + ' + b + ' = ?'; var i = el.querySelector('#rjwAns'); if (i) i.value = ''; }
  function close() { try { localStorage.setItem(KEY, '1'); } catch (_) {} el.classList.remove('open'); document.body.style.overflow = ''; if (lastFocus && lastFocus.focus) lastFocus.focus(); }
  function build() {
    el = document.createElement('div'); el.className = 'rjw'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true'); el.setAttribute('aria-labelledby', 'rjwTitle');
    el.innerHTML = '<div class="rjw-card">' +
      '<button type="button" class="rjw-x" aria-label="Close">&times;</button>' +
      '<span class="rjw-tag">Quote for Himalayan Tour Package</span>' +
      '<div class="rjw-title" id="rjwTitle">Get Instant Package Quote</div>' +
      '<p class="rjw-sub">Submit your details and start a fully customised travel package crafting journey designed for you</p>' +
      '<form id="rjwForm" novalidate>' +
      '<label for="rjwName">Your Name</label><input id="rjwName" type="text" autocomplete="name" placeholder="Enter your full name" />' +
      '<label for="rjwPhone">Mobile / WhatsApp Number <em>*</em></label><input id="rjwPhone" type="tel" inputmode="numeric" autocomplete="tel-national" maxlength="10" placeholder="10-digit mobile number" required />' +
      '<p class="rjw-priv">100% private. We send quotes directly on your phone/WhatsApp.</p>' +
      '<label for="rjwAns">Security Verification <em>*</em></label>' +
      '<div class="rjw-cap"><div class="q" aria-live="polite"></div><input id="rjwAns" type="number" inputmode="numeric" placeholder="Answer" required /><button type="button" class="rf" aria-label="New question">&#8635;</button></div>' +
      '<div class="rjw-err" id="rjwErr" role="alert"></div>' +
      '<button type="submit" class="rjw-go">Submit Quote Request &amp; WhatsApp Me &rarr;</button>' +
      '</form>' +
      '<p class="rjw-call">Prefer direct call? Speak with our travel expert: <a href="tel:+919317618833">+91 93176 18833</a></p>' +
      '</div>';
    document.body.appendChild(el);
    el.querySelector('.rjw-x').onclick = close;
    // Popup closes ONLY via the X button (no backdrop-click / Esc close).
    el.querySelector('.rf').onclick = newQ;
    el.querySelector('#rjwPhone').addEventListener('input', function () { this.value = this.value.replace(/\D/g, '').slice(0, 10); });
    el.querySelector('#rjwForm').addEventListener('submit', submit);
    newQ();
  }
  function submit(e) {
    e.preventDefault();
    var name = el.querySelector('#rjwName').value.trim(), phone = el.querySelector('#rjwPhone').value.trim(), v = el.querySelector('#rjwAns').value.trim(), err = el.querySelector('#rjwErr');
    if (!/^[6-9]\d{9}$/.test(phone)) { err.textContent = 'Please enter a valid 10-digit mobile number.'; return; }
    if (parseInt(v, 10) !== ans) { err.textContent = 'Security answer is incorrect. Please try again.'; newQ(); return; }
    err.textContent = '';
    var btn = el.querySelector('.rjw-go'); btn.disabled = true; btn.textContent = 'Sending...';
    var who = name || 'Website visitor';
    var wa = 'Hi RJ Holidays! \uD83D\uDE4F\n\n*Instant Package Quote Request*\n\uD83D\uDC64 Name: ' + who + '\n\uD83D\uDCF1 Phone: ' + phone + '\n\nPlease send me a customised package quote.';
    var link = 'https://wa.me/919317618833?text=' + encodeURIComponent(wa);
    var p = (typeof submitEnquiryToBackend === 'function')
      ? submitEnquiryToBackend({ name: who, phone: phone, email: '', destination: 'Not specified', travellers: '', message: 'Instant Package Quote request (welcome popup)' })
      : Promise.reject(new Error('backend unavailable'));
    p.then(function () {
      window.open(link, '_blank');
      el.querySelector('.rjw-card').innerHTML = '<button type="button" class="rjw-x" aria-label="Close">&times;</button><div class="rjw-done"><div class="ok">&#10003;</div><h3>Request Received</h3><p>Thank you! Our travel experts will contact you shortly. WhatsApp is opening so you can get a faster reply.</p></div>';
      el.querySelector('.rjw-x').onclick = close;
    }).catch(function () {
      btn.disabled = false; btn.innerHTML = 'Submit Quote Request &amp; WhatsApp Me &rarr;';
      err.textContent = 'We could not save your request. Opening WhatsApp so you can still reach us.';
      window.open(link, '_blank');
    });
  }
  function open() { if (!el) build(); lastFocus = document.activeElement; el.classList.add('open'); document.body.style.overflow = 'hidden'; var n = el.querySelector('#rjwName'); if (n) n.focus({ preventScroll: true }); }
  function schedule() { setTimeout(open, 2500); }
  if (document.readyState === 'complete') schedule(); else window.addEventListener('load', schedule);
})();
