# gangeshchawla.com

Personal site of Gangesh Chawla, hosted free on GitHub Pages.

## Pages
- `/` home · `/about/` · `/perspectives/` all essays · `/essays/<web-address>/` one essay
- `/admin/` write and manage essays (not indexed). Each browser sets its own admin password on first visit
- `/privacy/` privacy note · `/feed.xml` RSS feed of essays
- `/dashboard/` Google Analytics and subscriber dashboard (not indexed)
- `/article/?id=…` old essay links; they now forward to `/essays/…` (also used for admin previews)

## Publishing an essay
1. Open `/admin/`, sign in, write the essay and press **Publish**. `articles.json` downloads.
2. Upload it here, replacing the old `articles.json`.
3. That's it. The **Build and publish site** action (Actions tab) runs automatically and, in about two minutes,
   creates the essay's own page, updates the home and Writing pages, regenerates `sitemap.xml`
   and pings Bing and other IndexNow search engines with the pages that changed.
4. Google picks up changes from the sitemap on its own. For a faster pickup: Search Console → URL inspection →
   paste the essay link → Request indexing.

If a build fails (for example a broken `articles.json`), the live site stays as it was and GitHub emails you.

Essays are indexable by default. Tick **Hide from Google** in admin only for a deliberate draft: it then gets
`noindex` and stays out of the sitemap and RSS feed.

## How the build works
- `scripts/build.mjs` (Node, no packages) copies the repo into `_site/`, writes one page per essay from
  `_templates/essay.html`, renders essay cards into `index.html` and `perspectives/index.html`
  (between `<!--BUILD:…-->` markers) and writes `sitemap.xml` from every built page whose meta robots allows
  indexing (lastmod: essay `updatedAt`, otherwise the page's last git commit).
- The build stops with an error if an indexable page lacks a title, description, self-referencing canonical or
  `index, follow`, repeats another page's title or description, or has invalid JSON-LD.
- `.github/workflows/pages.yml` runs the build, publishes `_site/` and runs `scripts/indexnow.mjs` on every push to `main`.
- `scripts/og.py` (Python + Pillow) draws a 1200×630 share card for each essay without a cover image,
  using fonts in `_templates/fonts/`.
- Public pages get a Content Security Policy `<meta>` tag with hashes of their inline scripts, so only
  this site's scripts and Google Analytics can run.
- Email and WhatsApp links are stored encoded (`data-x`) and decoded by `site.js`, to keep them from spam bots.
- `scripts/indexnow.mjs` compares the old and new sitemap and submits new, edited and removed pages to IndexNow.
  The key file `79dff21dc0d006a9af81ab0317cb260a.txt` in the repo root proves the site is yours; don't delete it.
- Try it locally: `node scripts/build.mjs`, then `cd _site && python3 -m http.server`.

## Files
- `assets/site.css`, `assets/site.js` shared styles and scripts (the build reuses `site.js` to render essays)
- `articles.json` all essays (Markdown in `body`, `[MEDIA:n]` places a media block, `slug` is the web address)
- `CNAME` custom domain · `robots.txt` · `sitemap.xml` (regenerated on each build) · `404.html`
