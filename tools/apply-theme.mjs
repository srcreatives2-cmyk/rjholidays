// DEPRECATED (v6): the magenta theme layer was replaced by css/rj.css + css/rj-shell.css (see tools/build_inner.py).
// Running the old script would re-link css/theme.css, so it now exits.
console.error('apply-theme.mjs is retired. Use: python3 tools/build_inner.py'); process.exit(1);
/* ---- original script kept below for reference ----
// Idempotent: links theme.css, adds new fonts and the mobile contact bar on every page.
import fs from 'node:fs';
const FONT = 'family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,700;1,9..144,600;1,9..144,700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800';
const BAR = `
  <!-- Mobile quick-contact bar -->
  <div class="mobile-cta" id="mobileCta">
    <a class="mc-wa" href="https://wa.me/919317618833?text=Hi%20RJ%20Holidays%2C%20I%20want%20to%20plan%20a%20trip!" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp"></i> WhatsApp</a>
    <a class="mc-call" href="tel:+919317618833"><i class="fa-solid fa-phone"></i> Call Now</a>
  </div>
`;
for (const f of fs.readdirSync('.').filter(n => n.endsWith('.html'))) {
  let h = fs.readFileSync(f, 'utf8'), o = h;
  if (!h.includes('css/theme.css')) {
    const re = /(<link rel="stylesheet" href="css\/(?:style|blog|gallery|package-pages)\.css"\s*\/?>)(?![\s\S]*<link rel="stylesheet" href="css\/(?:style|blog|gallery|package-pages)\.css")/;
    if (re.test(h)) h = h.replace(re, '$1\n  <link rel="stylesheet" href="css/theme.css" />');
    else h = h.replace('</head>', '  <link rel="stylesheet" href="css/theme.css" />\n</head>'); // pages with inline-only CSS
  }
  if (!h.includes('Fraunces')) h = h.split('family=Playfair+Display:wght@400;600;700').join('family=Playfair+Display:wght@400;600;700&' + FONT);
  if (!h.includes('id="mobileCta"') && !h.includes('class="sticky-cta')) h = h.replace('</body>', BAR + '</body>');
  if (h !== o) { fs.writeFileSync(f, h); console.log('updated', f); }
}

*/
