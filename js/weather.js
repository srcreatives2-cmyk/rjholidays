/* RJ Holidays — Live Weather Forecast (Open-Meteo, no API key).
   Coordinates verified against the Open-Meteo geocoding API on 29 Dec 2026
   (GeoNames-backed); small valley/village places use their documented
   town centre (Kaza for Spiti Valley, Bir for Bir Billing, Gushaini for
   Tirthan Valley, Spangmik for Pangong Lake, Hunder for Nubra Valley,
   Padum for Zanskar, Lachen, Yumthang Valley, Doodhpathri, Yusmarg,
   Auli and Chopta/Tungnath). Never shows dummy weather: on any fetch
   failure it shows the "temporarily unavailable" state instead. */
(function () {
  'use strict';
  if (window.__rjWxLoaded) return; window.__rjWxLoaded = true;

  var REGIONS = [
    { id: 'hp', name: 'Himachal Pradesh', places: [
      { n: 'Shimla', lat: 31.1044, lon: 77.1666 }, { n: 'Manali', lat: 32.2390, lon: 77.1890 },
      { n: 'Dharamshala', lat: 32.2190, lon: 76.3200 }, { n: 'McLeodganj', lat: 32.2396, lon: 76.3255 },
      { n: 'Dalhousie', lat: 32.5522, lon: 75.9466 }, { n: 'Khajjiar', lat: 32.5459, lon: 76.0595 },
      { n: 'Kasol', lat: 32.0099, lon: 77.3142 }, { n: 'Kullu', lat: 31.9584, lon: 77.1082 },
      { n: 'Spiti Valley', lat: 32.2260, lon: 78.0720, hi: 1 }, { n: 'Chamba', lat: 32.5553, lon: 76.1265 },
      { n: 'Bir Billing', lat: 32.0410, lon: 76.7240, hi: 1 }, { n: 'Tirthan Valley', lat: 31.6400, lon: 77.4500 } ] },
    { id: 'jk', name: 'Kashmir', places: [
      { n: 'Srinagar', lat: 34.0857, lon: 74.8056 }, { n: 'Gulmarg', lat: 34.0536, lon: 74.3819, hi: 1 },
      { n: 'Pahalgam', lat: 34.0159, lon: 75.3190 }, { n: 'Sonamarg', lat: 34.3037, lon: 75.2982, hi: 1 },
      { n: 'Doodhpathri', lat: 33.9200, lon: 74.5600 }, { n: 'Yusmarg', lat: 33.8300, lon: 74.6600 } ] },
    { id: 'ld', name: 'Ladakh', places: [
      { n: 'Leh', lat: 34.1650, lon: 77.5840, hi: 1 }, { n: 'Nubra Valley', lat: 34.5800, lon: 77.4800, hi: 1 },
      { n: 'Pangong Lake', lat: 33.9300, lon: 78.4500, hi: 1 }, { n: 'Turtuk', lat: 34.8500, lon: 76.8300, hi: 1 },
      { n: 'Kargil', lat: 34.5577, lon: 76.1262, hi: 1 }, { n: 'Zanskar', lat: 33.4600, lon: 76.8800, hi: 1 } ] },
    { id: 'uk', name: 'Uttarakhand', places: [
      { n: 'Dehradun', lat: 30.3244, lon: 78.0339 }, { n: 'Mussoorie', lat: 30.4550, lon: 78.0707 },
      { n: 'Nainital', lat: 29.3974, lon: 79.4469 }, { n: 'Rishikesh', lat: 30.1078, lon: 78.2926 },
      { n: 'Haridwar', lat: 29.9479, lon: 78.1603 }, { n: 'Auli', lat: 30.5300, lon: 79.5700, hi: 1 },
      { n: 'Chopta', lat: 30.4900, lon: 79.2100, hi: 1 }, { n: 'Jim Corbett', lat: 29.3925, lon: 79.1283 },
      { n: 'Kedarnath', lat: 30.7202, lon: 79.0683, hi: 1 }, { n: 'Badrinath', lat: 30.7394, lon: 79.4941, hi: 1 } ] },
    { id: 'sk', name: 'Sikkim & Darjeeling', places: [
      { n: 'Gangtok', lat: 27.3257, lon: 88.6122 }, { n: 'Pelling', lat: 27.3016, lon: 88.2327 },
      { n: 'Lachung', lat: 27.6934, lon: 88.7443, hi: 1 }, { n: 'Lachen', lat: 27.7170, lon: 88.5570, hi: 1 },
      { n: 'Yumthang Valley', lat: 27.8300, lon: 88.7000, hi: 1 }, { n: 'Namchi', lat: 27.1649, lon: 88.3638 },
      { n: 'Darjeeling', lat: 27.0333, lon: 88.2667 }, { n: 'Kalimpong', lat: 27.0346, lon: 88.6308 } ] },
    { id: 'np', name: 'Nepal', places: [
      { n: 'Kathmandu', lat: 27.7017, lon: 85.3206 }, { n: 'Pokhara', lat: 28.2669, lon: 83.9685 },
      { n: 'Nagarkot', lat: 27.7152, lon: 85.5208 }, { n: 'Chitwan', lat: 27.5800, lon: 84.4900 },
      { n: 'Lumbini', lat: 27.4862, lon: 83.2771 }, { n: 'Bandipur', lat: 27.9388, lon: 84.4069 } ] }
  ];
  var ALL = [];
  REGIONS.forEach(function (r) { r.places.forEach(function (p) { p.region = r.name; p.regionId = r.id; ALL.push(p); }); });
  var CACHE_TTL = 30 * 60 * 1000, CACHE_KEY = 'rjwx-cache-v1';
  var MOUNTAIN_NOTE = 'Mountain weather can change rapidly \u2014 check road, pass and travel conditions separately before travelling.';

  /* WMO weather codes -> label + icon (day/night aware for clear/partly cloudy) */
  function cond(code, isDay) {
    var m = { 0: ['Clear sky', '☀️', '🌙'], 1: ['Mainly clear', '🌤️', '🌙'], 2: ['Partly cloudy', '⛅', '☁️'],
      3: ['Overcast', '☁️', '☁️'], 45: ['Foggy', '🌫️', '🌫️'], 48: ['Foggy, icy', '🌫️', '🌫️'],
      51: ['Light drizzle', '🌧️', '🌧️'], 53: ['Drizzle', '🌧️', '🌧️'], 55: ['Dense drizzle', '🌧️', '🌧️'],
      56: ['Freezing drizzle', '🌧️', '🌧️'], 57: ['Freezing drizzle', '🌧️', '🌧️'],
      61: ['Light rain', '🌧️', '🌧️'], 63: ['Rain', '🌧️', '🌧️'], 65: ['Heavy rain', '🌧️', '🌧️'],
      66: ['Freezing rain', '🌧️', '🌧️'], 67: ['Freezing rain', '🌧️', '🌧️'],
      71: ['Light snowfall', '🌨️', '🌨️'], 73: ['Snowfall', '🌨️', '🌨️'], 75: ['Heavy snowfall', '❄️', '❄️'],
      77: ['Snow grains', '🌨️', '🌨️'], 80: ['Light rain showers', '🌧️', '🌧️'],
      81: ['Rain showers', '🌧️', '🌧️'], 82: ['Heavy rain showers', '⛈️', '⛈️'],
      85: ['Snow showers', '🌨️', '🌨️'], 86: ['Heavy snow showers', '❄️', '❄️'],
      95: ['Thunderstorm', '⛈️', '⛈️'], 96: ['Thunderstorm, hail', '⛈️', '⛈️'], 99: ['Thunderstorm, hail', '⛈️', '⛈️'] };
    var e = m[code] || ['Cloudy', '☁️', '☁️'];
    return { label: e[0], icon: isDay === 0 ? e[2] : e[1] };
  }
  function fmtTemp(v) { return Math.round(v) + '°C'; }
  function fmtTime(iso) { if (!iso) return '—'; var d = new Date(iso); var h = d.getHours(), m = ('0' + d.getMinutes()).slice(-2); var ap = h >= 12 ? 'pm' : 'am'; h = h % 12 || 12; return h + ':' + m + ' ' + ap; }
  function dayName(iso, i) { if (i === 0) return 'Today'; var d = new Date(iso + 'T12:00:00'); return ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'][d.getDay()]; }

  /* ---------- cache ---------- */
  function cacheGet(key) {
    try { var c = JSON.parse(localStorage.getItem(CACHE_KEY) || '{}'); var e = c[key]; if (e && Date.now() - e.at < CACHE_TTL) return e; } catch (_) {}
    return null;
  }
  function cacheSet(key, data) {
    try { var c = JSON.parse(localStorage.getItem(CACHE_KEY) || '{}'); c[key] = { at: Date.now(), data: data }; localStorage.setItem(CACHE_KEY, JSON.stringify(c)); } catch (_) {}
  }

  /* ---------- fetch (live only) ---------- */
  function fetchWx(p) {
    var key = p.lat.toFixed(3) + ',' + p.lon.toFixed(3);
    var hit = cacheGet(key);
    if (hit) return Promise.resolve({ data: hit.data, cachedAt: hit.at });
    var url = 'https://api.open-meteo.com/v1/forecast?latitude=' + p.lat + '&longitude=' + p.lon +
      '&current=temperature_2m,relative_humidity_2m,apparent_temperature,is_day,weather_code,wind_speed_10m' +
      '&daily=weather_code,temperature_2m_max,temperature_2m_min,sunrise,sunset,precipitation_probability_max,snowfall_sum' +
      '&timezone=auto&forecast_days=7';
    return fetch(url).then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then(function (d) { cacheSet(key, d); return { data: d, cachedAt: Date.now() }; });
  }

  /* ---------- DOM ---------- */
  var overlay, bodyEl, curPlace = null, curRegion = 'hp', curQuery = '', lastReq = 0;
  function el(html) { var d = document.createElement('div'); d.innerHTML = html; return d.firstChild; }

  function buildUI() {
    if (overlay) return;
    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'rj-wx-btn'; btn.id = 'rjWxBtn';
    btn.setAttribute('aria-label', 'Weather forecast'); btn.setAttribute('aria-haspopup', 'dialog');
    btn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="10" cy="10" r="4.2" fill="#f2b544"/><g stroke="#b86633" stroke-width="1.7" stroke-linecap="round"><line x1="10" y1="2.5" x2="10" y2="4.6"/><line x1="10" y1="15.4" x2="10" y2="17.5"/><line x1="2.5" y1="10" x2="4.6" y2="10"/><line x1="15.4" y1="10" x2="17.5" y2="10"/><line x1="4.7" y1="4.7" x2="6.2" y2="6.2"/><line x1="15.3" y1="15.3" x2="16.8" y2="16.8"/></g><path d="M10 19.5h6.5a3.25 3.25 0 0 0 .6-6.44 4.5 4.5 0 0 0-8.7-1.2A3 3 0 0 0 10 19.5z" fill="#1e3d50"/></svg><span class="rj-wx-temp" id="rjWxTemp" hidden></span>';
    var headerIn = document.querySelector('.rj-header-in');
    var burger = document.getElementById('hamburger');
    if (headerIn) { if (burger) headerIn.insertBefore(btn, burger); else headerIn.appendChild(btn); }
    btn.addEventListener('click', openPanel);

    overlay = el('<div class="rjwx" id="rjWx" role="dialog" aria-modal="true" aria-label="Weather forecast">' +
      '<div class="rjwx-card">' +
      '<button class="rjwx-x" type="button" aria-label="Close weather">×</button>' +
      '<span class="rjwx-tag">Live weather · Open-Meteo</span>' +
      '<h2 class="rjwx-title" id="rjWxTitle">Weather forecast</h2>' +
      '<p class="rjwx-sub" id="rjWxSub">Choose a destination to see live conditions and the 7-day forecast.</p>' +
      '<input class="rjwx-search" id="rjWxSearch" type="search" placeholder="Search a destination — e.g. Leh, Manali, Pokhara…" aria-label="Search destinations" autocomplete="off" />' +
      '<div class="rjwx-chips" id="rjWxChips" role="tablist" aria-label="Destination regions"></div>' +
      '<div class="rjwx-places" id="rjWxPlaces"></div>' +
      '<div class="rjwx-body" id="rjWxBody"></div>' +
      '</div></div>');
    document.body.appendChild(overlay);
    overlay.querySelector('.rjwx-x').addEventListener('click', closePanel);
    overlay.addEventListener('click', function (e) { if (e.target === overlay) closePanel(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && overlay.classList.contains('open')) closePanel(); });
    overlay.querySelector('#rjWxSearch').addEventListener('input', function (e) { curQuery = e.target.value.trim().toLowerCase(); renderPlaces(); });
    renderChips(); renderPlaces();
  }

  function renderChips() {
    var box = overlay.querySelector('#rjWxChips'); box.innerHTML = '';
    REGIONS.forEach(function (r) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rjwx-chip' + (r.id === curRegion ? ' on' : '');
      b.textContent = r.name; b.setAttribute('role', 'tab'); b.setAttribute('aria-selected', r.id === curRegion ? 'true' : 'false');
      b.addEventListener('click', function () { curRegion = r.id; curQuery = ''; overlay.querySelector('#rjWxSearch').value = ''; renderChips(); renderPlaces(); });
      box.appendChild(b);
    });
  }
  function renderPlaces() {
    var box = overlay.querySelector('#rjWxPlaces'); box.innerHTML = '';
    var list = curQuery ? ALL.filter(function (p) { return p.n.toLowerCase().indexOf(curQuery) > -1 || p.region.toLowerCase().indexOf(curQuery) > -1; })
      : REGIONS.filter(function (r) { return r.id === curRegion; })[0].places;
    if (!list.length) { box.innerHTML = '<p class="rjwx-none">No destination matches that search.</p>'; return; }
    list.forEach(function (p) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rjwx-place' + (curPlace === p ? ' on' : '');
      b.textContent = p.n; b.addEventListener('click', function () { selectPlace(p); }); box.appendChild(b);
    });
  }

  function openPanel() {
    buildUI();
    var nav = document.getElementById('navLinks');
    if (nav && nav.classList.contains('open')) { nav.classList.remove('open'); var bg = document.getElementById('hamburger'); if (bg) { bg.classList.remove('open'); bg.setAttribute('aria-expanded', 'false'); } var hd = document.querySelector('.rj-header'); if (hd) hd.classList.remove('menu-open'); document.body.style.overflow = ''; }
    overlay.classList.add('open'); document.body.style.overflow = 'hidden';
    if (!curPlace) selectPlace(ALL.filter(function (p) { return p.n === 'Dharamshala'; })[0] || ALL[0]);
    else overlay.querySelector('#rjWxSearch').focus();
  }
  function closePanel() { overlay.classList.remove('open'); document.body.style.overflow = ''; }

  function selectPlace(p) {
    curPlace = p; curRegion = p.regionId; renderChips(); renderPlaces();
    overlay.querySelector('#rjWxTitle').textContent = p.n;
    overlay.querySelector('#rjWxSub').textContent = p.region + ' · Live weather & 7-day forecast';
    loadWx(p);
  }

  function loadWx(p) {
    var req = ++lastReq, box = overlay.querySelector('#rjWxBody');
    box.innerHTML = '<div class="rjwx-loading"><i></i>Fetching live weather for ' + p.n + '…</div>';
    fetchWx(p).then(function (res) {
      if (req !== lastReq) return;
      renderWx(p, res.data, res.cachedAt);
    }).catch(function () {
      if (req !== lastReq) return;
      box.innerHTML = '<div class="rjwx-err"><b>Live weather is temporarily unavailable.</b><br/>We could not reach the weather service just now. Please check your connection and try again in a few minutes.<br/><button type="button" id="rjWxRetry">Try again</button></div>';
      box.querySelector('#rjWxRetry').addEventListener('click', function () { loadWx(p); });
    });
  }

  function renderWx(p, d, cachedAt) {
    var box = overlay.querySelector('#rjWxBody');
    var c = d.current, dy = d.daily, today = cond(dy.weather_code[0], c.is_day);
    var cur = cond(c.weather_code, c.is_day);
    var snow7 = 0, maxProb = 0;
    dy.snowfall_sum.forEach(function (s) { snow7 += s || 0; });
    dy.precipitation_probability_max.forEach(function (v) { if (v != null && v > maxProb) maxProb = v; });
    var alerts = [];
    if (snow7 > 0) alerts.push('<b>Snowfall expected</b> in the next 7 days — ' + snow7.toFixed(1) + ' cm in total.');
    if (dy.precipitation_probability_max[0] != null && dy.precipitation_probability_max[0] >= 70) alerts.push('<b>High chance of rain today</b> (' + dy.precipitation_probability_max[0] + '%).');
    if (dy.temperature_2m_min[0] <= -5) alerts.push('<b>Extreme cold today</b> — as low as ' + fmtTemp(dy.temperature_2m_min[0]) + '.');
    if (c.wind_speed_10m >= 50) alerts.push('<b>Strong winds now</b> — ' + Math.round(c.wind_speed_10m) + ' km/h.');
    var days = '';
    for (var i = 0; i < 7; i++) {
      var dc = cond(dy.weather_code[i], 1);
      var prob = dy.precipitation_probability_max[i];
      days += '<div class="rjwx-day"><span class="d">' + dayName(dy.time[i], i) + '</span><span class="ic">' + dc.icon + '</span><span>' + dc.label + '</span>' +
        '<span class="pc">' + (prob == null ? '' : '💧 ' + prob + '%') + (dy.snowfall_sum[i] > 0 ? ' · ❄️ ' + dy.snowfall_sum[i].toFixed(1) + ' cm' : '') + '</span>' +
        '<span class="mm2">' + fmtTemp(dy.temperature_2m_max[i]) + ' <span>/ ' + fmtTemp(dy.temperature_2m_min[i]) + '</span></span></div>';
    }
    var updated = new Date(cachedAt);
    var hh = ('0' + updated.getHours()).slice(-2), mm = ('0' + updated.getMinutes()).slice(-2);
    box.innerHTML =
      '<div class="rjwx-now"><span class="ic">' + cur.icon + '</span><div><div class="t">' + fmtTemp(c.temperature_2m) + '</div>' +
      '<div class="c">' + cur.label + '</div><div class="fl">Feels like ' + fmtTemp(c.apparent_temperature) + '</div></div>' +
      '<div class="mm">High <b>' + fmtTemp(dy.temperature_2m_max[0]) + '</b><br/>Low <b>' + fmtTemp(dy.temperature_2m_min[0]) + '</b></div></div>' +
      '<div class="rjwx-grid">' +
      '<div class="rjwx-stat"><small>Humidity</small>' + c.relative_humidity_2m + '%</div>' +
      '<div class="rjwx-stat"><small>Wind</small>' + Math.round(c.wind_speed_10m) + ' km/h</div>' +
      '<div class="rjwx-stat"><small>Chance of rain / snow · today</small>' + (dy.precipitation_probability_max[0] == null ? '—' : dy.precipitation_probability_max[0] + '%') + '</div>' +
      '<div class="rjwx-stat"><small>Snowfall · 7 days</small>' + snow7.toFixed(1) + ' cm</div></div>' +
      '<div class="rjwx-sun"><div><small>Sunrise</small>🌅 ' + fmtTime(dy.sunrise[0]) + '</div><div><small>Sunset</small>🌇 ' + fmtTime(dy.sunset[0]) + '</div></div>' +
      (alerts.length ? '<div class="rjwx-alert">⚠️ ' + alerts.join('<br/>') + '</div>' : '') +
      '<div class="rjwx-days"><h3>7-day forecast</h3>' + days + '</div>' +
      '<p class="rjwx-meta">Live data: Open-Meteo · Last updated ' + hh + ':' + mm + '</p>' +
      (p.hi ? '<p class="rjwx-disc">⛰️ High-altitude destination. ' + MOUNTAIN_NOTE + '</p>' : '<p class="rjwx-disc">' + MOUNTAIN_NOTE + '</p>');
    var chip = document.getElementById('rjWxTemp');
    if (chip) { chip.hidden = false; chip.textContent = Math.round(c.temperature_2m) + '°'; }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', buildUI);
  else buildUI();
})();
