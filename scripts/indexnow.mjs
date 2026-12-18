// Tells search engines (Bing, Yandex, Seznam, Naver and others that use IndexNow) which pages changed.
// Usage: node scripts/indexnow.mjs <old-sitemap.xml> <new-sitemap.xml>
// Compares the live sitemap from before this publish with the new one and submits new, edited and removed URLs.
// Set SUBMIT_ALL=1 to submit every URL in the new sitemap.
import fs from 'node:fs';

const KEY = '79dff21dc0d006a9af81ab0317cb260a';
const HOST = 'gangeshchawla.com';
const [oldFile, newFile] = process.argv.slice(2);

const parse = f => {
  let xml = '';
  try { xml = fs.readFileSync(f, 'utf8'); } catch {}
  const map = new Map();
  for (const m of xml.matchAll(/<url>\s*<loc>([^<]+)<\/loc>(?:\s*<lastmod>([^<]*)<\/lastmod>)?/g)) map.set(m[1].trim(), (m[2] || '').trim());
  return map;
};
const before = parse(oldFile), after = parse(newFile);
if (!after.size) { console.log('New sitemap is empty or missing; nothing to submit'); process.exit(0); }

let changed;
if (process.env.SUBMIT_ALL === '1' || !before.size) {
  changed = [...after.keys()];
} else {
  changed = [...after].filter(([u, d]) => before.get(u) !== d).map(([u]) => u);
  changed.push(...[...before.keys()].filter(u => !after.has(u)));   // removed or hidden essays
}
changed = [...new Set(changed)].filter(u => new URL(u).host === HOST);
if (!changed.length) { console.log('No pages changed; nothing to submit'); process.exit(0); }

console.log('Submitting to IndexNow:\n  ' + changed.join('\n  '));
const res = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json; charset=utf-8' },
  body: JSON.stringify({ host: HOST, key: KEY, keyLocation: `https://${HOST}/${KEY}.txt`, urlList: changed })
});
console.log(`IndexNow answered ${res.status} ${res.statusText}`);
if (![200, 202].includes(res.status)) { console.log(await res.text()); process.exitCode = 1; }
