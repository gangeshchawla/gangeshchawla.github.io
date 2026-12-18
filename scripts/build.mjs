// Builds the deployable site into _site/ from the repo and articles.json.
// Run locally with: node scripts/build.mjs   (no packages needed)
// GitHub Actions runs it on every push (see .github/workflows/pages.yml).
//
// What it makes:
//   /essays/<slug>/index.html  one static, fully rendered page per essay
//   home + /perspectives/      essay cards rendered into the HTML (links Google can follow)
//   /sitemap.xml               all pages plus every essay not hidden from search
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';
import crypto from 'node:crypto';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const OUT = path.join(ROOT, '_site');
const SITE = 'https://gangeshchawla.com';
const SKIP = new Set(['_site', '_templates', 'scripts', '.github', '.git', 'node_modules', 'README.md', '.DS_Store']);

// ---- Load the browser helpers (assets/site.js) so pages render exactly like the live site ----
const sandbox = { window: {} };
sandbox.window.window = sandbox.window;
vm.createContext(sandbox);
vm.runInContext(fs.readFileSync(path.join(ROOT, 'assets/site.js'), 'utf8'), sandbox);
const GC = sandbox.window.GC;
if (!GC || !GC.markdown) throw new Error('Could not load GC helpers from assets/site.js');

// ---- Read and check essays ----
let articles = JSON.parse(fs.readFileSync(path.join(ROOT, 'articles.json'), 'utf8'));
if (!Array.isArray(articles)) throw new Error('articles.json must be a list');
articles = articles.filter(a => a && a.id && a.title && a.id !== 'preview_temp');
articles.sort((a, b) => new Date(b.date) - new Date(a.date));
const seen = new Map();
for (const a of articles) {
  const s = GC.slugOf(a);
  if (seen.has(s)) throw new Error(`Two essays share the web address /essays/${s}/ ("${seen.get(s)}" and "${a.title}"). Change one title or slug in /admin/.`);
  seen.set(s, a.title);
}

// ---- Copy the repo into _site ----
fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(OUT, { recursive: true });
for (const name of fs.readdirSync(ROOT)) {
  if (SKIP.has(name)) continue;
  fs.cpSync(path.join(ROOT, name), path.join(OUT, name), { recursive: true });
}
fs.writeFileSync(path.join(OUT, '.nojekyll'), '');

const esc = GC.esc;
const attr = s => esc(String(s == null ? '' : s).replace(/\s+/g, ' ').trim());
const full = a => SITE + GC.essayPath(a);
const descOf = a => (a.excerpt || '').trim() || `An essay by Gangesh Chawla: ${a.title}`;
const absImg = u => { u = GC.safeUrl(u); return !u ? '' : (u.startsWith('/') ? SITE + u : u); };
const jsonLd = obj => JSON.stringify(obj, null, 0).replace(/</g, '\\u003c');

// ---- Essay pages ----
const tpl = fs.readFileSync(path.join(ROOT, '_templates/essay.html'), 'utf8');
const ogJobs = [];
for (const a of articles) {
  const url = full(a);
  const desc = descOf(a);
  const cover = GC.safeUrl(a.coverImage);
  // Without a cover image, each essay gets its own share card (made by scripts/og.py after this build)
  const image = absImg(a.coverImage) || `${url}og.png`;
  ogJobs.push({ slug: GC.slugOf(a), title: a.title, excerpt: (a.excerpt || '').trim(), tags: GC.tagsOf(a), readTime: String(a.readTime || 5), cover: !!cover });
  const others = articles.filter(x => x !== a);
  const sameTopic = others.filter(x => GC.tagsOf(x).some(t => GC.tagsOf(a).includes(t)));
  const more = [...sameTopic, ...others.filter(x => !sameTopic.includes(x))].slice(0, 3);
  const ld = {
    '@context': 'https://schema.org',
    '@graph': [
      {
        '@type': 'BlogPosting', '@id': url + '#article', headline: a.title, description: desc,
        datePublished: a.date, dateModified: a.updatedAt || a.date, url, mainEntityOfPage: url,
        image, keywords: GC.tagsOf(a).join(', '), inLanguage: 'en-IN',
        wordCount: String(a.body || '').split(/\s+/).filter(Boolean).length,
        author: { '@type': 'Person', '@id': SITE + '/#person', name: 'Gangesh Chawla', url: SITE + '/about/' },
        publisher: { '@type': 'Person', '@id': SITE + '/#person', name: 'Gangesh Chawla' },
        isPartOf: { '@type': 'Blog', '@id': SITE + '/perspectives/#blog', name: 'Perspectives', url: SITE + '/perspectives/' }
      },
      {
        '@type': 'BreadcrumbList',
        itemListElement: [
          { '@type': 'ListItem', position: 1, name: 'Home', item: SITE + '/' },
          { '@type': 'ListItem', position: 2, name: 'Writing', item: SITE + '/perspectives/' },
          { '@type': 'ListItem', position: 3, name: a.title, item: url }
        ]
      }
    ]
  };
  const vals = {
    TITLE: attr(a.title), DESC: attr(desc), URL: url, IMAGE: esc(image),
    IMAGE_SIZE: cover ? '' : '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="' + attr(a.title) + '">\n',
    ROBOTS: a.hideFromSearch ? 'noindex, follow' : 'index, follow, max-image-preview:large',
    PUBLISHED: esc(a.date), MODIFIED: esc(a.updatedAt || a.date),
    ARTICLE_TAGS: GC.tagsOf(a).map(t => `<meta property="article:tag" content="${attr(t)}">\n`).join(''),
    JSONLD: jsonLd(ld),
    CHIPS: GC.chips(a),
    LEDE: a.excerpt ? `<p class="lede">${esc(a.excerpt)}</p>` : '',
    DATE_ISO: GC.isoDate(a.date), DATE_LONG: GC.fmtDate(a.date, true), READTIME: esc(a.readTime || 5),
    COVER: cover ? `<figure class="hero-img"><img src="${esc(cover)}" alt=""></figure>` : '',
    BODY: a.body ? GC.markdown(a.body, a.mediaBlocks) : `<p>${esc(a.excerpt || '')}</p>`,
    URL_ENC: encodeURIComponent(url), TITLE_ENC: encodeURIComponent(a.title),
    MORE: more.length ? `  <section class="wrap" style="padding-bottom:72px" aria-labelledby="more-h">
    <div class="section-head" style="margin-bottom:0"><div><h2 id="more-h">More essays</h2></div><a class="all-link ul" href="/perspectives/">All essays →</a></div>
    <div class="grid-posts">${more.map(x => GC.card(x, { compact: true })).join('')}</div>
  </section>
` : ''
  };
  const html = tpl.replace(/\{\{([A-Z_]+)\}\}/g, (m, k) => {
    if (!(k in vals)) throw new Error('Unknown template field ' + k);
    return vals[k];
  });
  const dir = path.join(OUT, 'essays', GC.slugOf(a));
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, 'index.html'), html);
}

// ---- Essay cards in the home and Writing pages (same logic as their scripts) ----
function fill(file, marker, html) {
  const p = path.join(OUT, file);
  let s = fs.readFileSync(p, 'utf8');
  const re = new RegExp(`<!--BUILD:${marker}-->[\\s\\S]*?<!--/BUILD:${marker}-->`);
  if (!re.test(s)) throw new Error(`Marker ${marker} missing in ${file}`);
  s = s.replace(re, html);
  fs.writeFileSync(p, s);
  return s;
}
if (articles.length) {
  const feat = articles.filter(a => a.featured);
  const show = (feat.length ? feat : articles).slice(0, 3);
  let home = fill('index.html', 'HOME_POSTS', show.map((a, i) => GC.card(a, { label: a.featured ? 'Featured' : (i === 0 ? 'Latest' : '') })).join('\n'));
  if (show.length > 1) home = home.replace('<div id="posts">', '<div id="posts" class="stack">');
  fs.writeFileSync(path.join(OUT, 'index.html'), home);
} else {
  fill('index.html', 'HOME_POSTS', '');
}
fill('perspectives/index.html', 'FEATURED', articles.filter(a => a.featured).map(a => GC.card(a, { label: 'Featured' })).join('\n'));
let persp = fill('perspectives/index.html', 'LIST', articles.filter(a => !a.featured).map(a => GC.card(a, { compact: true })).join('\n'));
if (!articles.length) persp = persp.replace('<div id="empty" class="empty" hidden>', '<div id="empty" class="empty">');
fs.writeFileSync(path.join(OUT, 'perspectives/index.html'), persp);

// ---- Sitemap ----
const listed = articles.filter(a => !a.hideFromSearch);
// lastmod uses the full timestamp so even a same-day edit counts as a change (used for search-engine pings)
const stamp = d => { const t = new Date(d); return isNaN(t) ? '' : t.toISOString().replace(/\.\d{3}Z$/, 'Z'); };
const BASE = '2026-12-18';
const newest = listed.map(a => stamp(a.updatedAt || a.date)).sort().pop() || '';
const listDate = newest > BASE ? newest : BASE;
const urls = [
  [SITE + '/', listDate],
  [SITE + '/about/', BASE],
  [SITE + '/perspectives/', listDate],
  ...listed.map(a => [full(a), stamp(a.updatedAt || a.date)])
];
fs.writeFileSync(path.join(OUT, 'sitemap.xml'),
  '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  urls.map(([u, d]) => `  <url><loc>${u}</loc>${d ? `<lastmod>${d}</lastmod>` : ''}</url>`).join('\n') +
  '\n</urlset>\n');

fs.writeFileSync(path.join(OUT, 'essays', '_og.json'), JSON.stringify(ogJobs.filter(j => !j.cover)));

// ---- RSS feed (feed readers, and RSS-to-email tools like Mailchimp) ----
const xmlEsc = t => String(t == null ? '' : t).replace(/[<>&'"]/g, c => ({ '<': '&lt;', '>': '&gt;', '&': '&amp;', "'": '&apos;', '"': '&quot;' }[c]));
const cdata = t => '<![CDATA[' + String(t).split(']]>').join(']]]]><![CDATA[>') + ']]>';
const feedItems = listed.slice(0, 30).map(a => {
  const html = (a.body ? GC.markdown(a.body, a.mediaBlocks) : `<p>${esc(a.excerpt || '')}</p>`).replace(/(src|href)="\//g, `$1="${SITE}/`);
  return `    <item>
      <title>${xmlEsc(a.title)}</title>
      <link>${full(a)}</link>
      <guid isPermaLink="true">${full(a)}</guid>
      <pubDate>${new Date(a.date).toUTCString()}</pubDate>
      <dc:creator>Gangesh Chawla</dc:creator>
${GC.tagsOf(a).map(t => `      <category>${xmlEsc(t)}</category>`).join('\n')}
      <description>${xmlEsc(descOf(a))}</description>
      <content:encoded>${cdata(html)}</content:encoded>
    </item>`;
}).join('\n');
fs.writeFileSync(path.join(OUT, 'feed.xml'), `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/">
  <channel>
    <title>Gangesh Chawla</title>
    <link>${SITE}/perspectives/</link>
    <atom:link href="${SITE}/feed.xml" rel="self" type="application/rss+xml"/>
    <description>Essays on how healthcare businesses grow, compete and reach patients. Sometimes about MBA life, strategy and books.</description>
    <language>en-IN</language>
    <lastBuildDate>${(listed[0] ? new Date(listed.map(a => a.updatedAt || a.date).sort().pop()) : new Date('2026-12-18T00:00:00Z')).toUTCString()}</lastBuildDate>
    <image><url>${SITE}/apple-touch-icon.png</url><title>Gangesh Chawla</title><link>${SITE}/</link></image>
${feedItems}
  </channel>
</rss>
`);

// ---- Cache-busting: stamp shared CSS/JS links with a content hash so browsers never mix old and new files ----
const ver = f => crypto.createHash('sha1').update(fs.readFileSync(path.join(OUT, f))).digest('hex').slice(0, 8);
const stamps = { '/assets/site.js': ver('assets/site.js'), '/assets/site.css': ver('assets/site.css') };
(function walk(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p);
    else if (e.name.endsWith('.html')) {
      let s = fs.readFileSync(p, 'utf8');
      for (const [f, v] of Object.entries(stamps)) s = s.split(`"${f}"`).join(`"${f}?v=${v}"`);
      fs.writeFileSync(p, s);
    }
  }
})(OUT);

// ---- Content Security Policy for public pages: only our own scripts (by hash), Google Analytics and the subscribe endpoint ----
// GitHub Pages can't send security headers, so this goes in a <meta> tag. /admin/ and /dashboard/ are skipped (inline handlers, Google sign-in).
const CSP_SKIP = ['admin', 'dashboard'].map(d => path.join(OUT, d) + path.sep);
(function walk(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) { walk(p); continue; }
    if (!e.name.endsWith('.html') || CSP_SKIP.some(d => p.startsWith(d))) continue;
    let s = fs.readFileSync(p, 'utf8');
    const hashes = [...s.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => `'sha256-${crypto.createHash('sha256').update(m[1], 'utf8').digest('base64')}'`);
    const csp = [
      "default-src 'self'",
      `script-src 'self' ${hashes.join(' ')} https://www.googletagmanager.com https://gangeshchawla.us2.list-manage.com`.replace(/\s+/g, ' '),
      "style-src 'self' 'unsafe-inline'",
      "img-src 'self' data: https:",
      "font-src 'self'",
      "connect-src 'self' https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com https://script.google.com https://script.googleusercontent.com",
      "frame-src https://www.youtube-nocookie.com https://docs.google.com https://drive.google.com",
      "object-src 'none'", "base-uri 'self'", "form-action 'self'", 'upgrade-insecure-requests'
    ].join('; ');
    s = s.replace('<meta charset="utf-8">', `<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="${csp}">\n<meta name="referrer" content="strict-origin-when-cross-origin">`);
    fs.writeFileSync(p, s);
  }
})(OUT);

console.log(`Built ${articles.length} essay page(s): ${articles.map(a => GC.essayPath(a)).join(', ') || 'none'}`);
console.log(`Sitemap: ${urls.length} URLs`);
