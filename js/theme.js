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
