/* Shared helpers for gangeshchawla.com */
(function (w) {
  var SUBSCRIBE_URL = 'https://script.google.com/macros/s/AKfycbxTe5cpbv3UbevtaCFX1eChNKowsgwbHNUWU22U6TcQQv6cP2fFSJYq9Vq2a2_1BLdr/exec';
  var TAGS = ['Healthcare', 'Strategy', 'MBA Experience', 'Book Summary'];
  // Mailchimp audience (sends new essays by email). These IDs are public: they appear in any Mailchimp signup form.
  var MC = { host: 'https://gangeshchawla.us2.list-manage.com', u: 'f324aa9c5b3df52faed79876d', id: '7006a7c890', f: '0080c1e1f0' };

  // Mailchimp accepts signups from other sites only through JSONP
  function mailchimpSubscribe(email, name) {
    return new Promise(function (resolve, reject) {
      var cb = 'gcmc' + Date.now(), s = document.createElement('script'), done = false;
      var timer = setTimeout(function () { finish(); reject(new Error('timeout')); }, 12000);
      function finish() { done = true; clearTimeout(timer); try { delete w[cb]; } catch (e) { w[cb] = undefined; } s.remove(); }
      w[cb] = function (r) { if (done) return; finish(); resolve(r || {}); };
      s.onerror = function () { if (done) return; finish(); reject(new Error('network')); };
      s.src = MC.host + '/subscribe/post-json?u=' + MC.u + '&id=' + MC.id + '&f_id=' + MC.f +
        '&EMAIL=' + encodeURIComponent(email) + '&FNAME=' + encodeURIComponent(name) +
        '&b_' + MC.u + '_' + MC.id + '=&c=' + cb;
      document.head.appendChild(s);
    });
  }

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function safeUrl(u) {
    u = String(u || '').trim();
    return /^(https?:\/\/|\/|\.\/|#|mailto:)/i.test(u) ? u : '';
  }
  function tagsOf(a) { return Array.isArray(a.tags) ? a.tags : (a.tags ? [a.tags] : []); }
  function chips(a, extra) {
    return (extra || '') + tagsOf(a).map(function (t) { return '<span class="chip">' + esc(t) + '</span>'; }).join('');
  }
  function fmtDate(d, long) {
    var dt = new Date(d);
    if (isNaN(dt)) return '';
    return dt.toLocaleDateString('en-IN', { day: 'numeric', month: long ? 'long' : 'short', year: 'numeric' });
  }
  function isoDate(d) { var dt = new Date(d); return isNaN(dt) ? '' : dt.toISOString().slice(0, 10); }
  function slugify(s) {
    return String(s || '').toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '')
      .replace(/['’]/g, '').replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').replace(/^(.{0,70})(-.*)?$/, '$1').replace(/-+$/, '').slice(0, 70) || 'essay';
  }
  function slugOf(a) { return a.slug ? slugify(a.slug) : slugify(a.title); }
  function essayPath(a) { return '/essays/' + slugOf(a) + '/'; }

  function loadArticles() {
    return fetch('/articles.json?v=' + Date.now(), { cache: 'no-store' })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .catch(function () { try { return JSON.parse(localStorage.getItem('gc_articles') || '[]'); } catch (e) { return []; } })
      .then(function (list) {
        list = (Array.isArray(list) ? list : []).filter(function (a) { return a && a.id !== 'preview_temp'; });
        list.sort(function (a, b) { return new Date(b.date) - new Date(a.date); });
        return list;
      });
  }

  /* ---------- Markdown (small, safe subset) ---------- */
  function inline(s) {
    s = esc(s);
    s = s.replace(/`([^`]+)`/g, '<code>$1</code>');
    s = s.replace(/!\[([^\]]*)\]\(([^)\s]+)\)/g, function (m, alt, u) {
      u = safeUrl(u.replace(/&amp;/g, '&')); return u ? '<img src="' + esc(u) + '" alt="' + alt + '" loading="lazy">' : '';
    });
    s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, function (m, txt, u) {
      u = safeUrl(u.replace(/&amp;/g, '&')); if (!u) return txt;
      var ext = /^https?:/i.test(u) ? ' target="_blank" rel="noopener"' : '';
      return '<a href="' + esc(u) + '"' + ext + '>' + txt + '</a>';
    });
    s = s.replace(/\*\*\s*([^*]+?)\s*\*\*/g, '<strong>$1</strong>');
    s = s.replace(/(^|[^*])\*([^*\s][^*]*?)\*(?!\*)/g, '$1<em>$2</em>');
    s = s.replace(/(^|\W)_([^_\s][^_]*?)_(?=\W|$)/g, '$1<em>$2</em>');
    return s;
  }
  function ytId(u) {
    var m = String(u).match(/(?:youtu\.be\/|v=|embed\/|shorts\/)([\w-]{11})/); return m ? m[1] : '';
  }
  function media(b) {
    if (!b) return '';
    if (b.type === 'youtube') {
      var id = ytId(b.url); if (!id) return '';
      return '<div class="embed"><iframe src="https://www.youtube-nocookie.com/embed/' + id + '" title="Video" loading="lazy" allowfullscreen allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture"></iframe></div>';
    }
    if (b.type === 'slides' || b.type === 'pdf') {
      var u = safeUrl(b.url); if (!u) return '';
      if (b.type === 'slides') u = u.replace(/\/pub(\?|$)/, '/embed$1');
      return '<div class="embed' + (b.type === 'pdf' ? ' tall' : '') + '"><iframe src="' + esc(u) + '" title="' + (b.type === 'pdf' ? 'Document' : 'Slides') + '" loading="lazy" allowfullscreen></iframe></div>';
    }
    if (b.type === 'gallery') {
      return '<div class="gallery">' + (b.images || []).map(function (u) {
        u = safeUrl(u); return u ? '<img src="' + esc(u) + '" alt="" loading="lazy">' : '';
      }).join('') + '</div>';
    }
    return '';
  }
  function markdown(src, blocks) {
    var lines = String(src || '').replace(/\r\n?/g, '\n').split('\n'), out = [], i = 0, para = [];
    function flush() { if (para.length) { out.push('<p>' + inline(para.join(' ')) + '</p>'); para = []; } }
    while (i < lines.length) {
      var l = lines[i], t = l.trim(), m;
      if (!t) { flush(); i++; continue; }
      if ((m = t.match(/^\[MEDIA:(\d+)\]$/i))) { flush(); out.push(media((blocks || [])[+m[1]])); i++; continue; }
      if ((m = t.match(/^(#{1,6})\s+(.*)$/))) { flush(); var lv = Math.min(Math.max(m[1].length, 2), 4); out.push('<h' + lv + '>' + inline(m[2]) + '</h' + lv + '>'); i++; continue; }
      if (/^(-{3,}|\*{3,}|_{3,})$/.test(t)) { flush(); out.push('<hr>'); i++; continue; }
      if (/^>/.test(t)) { flush(); var q = []; while (i < lines.length && /^>/.test(lines[i].trim())) { q.push(lines[i].trim().replace(/^>\s?/, '')); i++; } out.push('<blockquote><p>' + inline(q.join(' ')) + '</p></blockquote>'); continue; }
      if (/^([-*+])\s+/.test(t)) { flush(); var ul = []; while (i < lines.length && /^([-*+])\s+/.test(lines[i].trim())) { ul.push('<li>' + inline(lines[i].trim().replace(/^[-*+]\s+/, '')) + '</li>'); i++; } out.push('<ul>' + ul.join('') + '</ul>'); continue; }
      if (/^\d+[.)]\s+/.test(t)) { flush(); var ol = []; while (i < lines.length && /^\d+[.)]\s+/.test(lines[i].trim())) { ol.push('<li>' + inline(lines[i].trim().replace(/^\d+[.)]\s+/, '')) + '</li>'); i++; } out.push('<ol>' + ol.join('') + '</ol>'); continue; }
      para.push(t); i++;
    }
    flush();
    return out.join('\n');
  }

  /* ---------- Cards ---------- */
  function card(a, opts) {
    opts = opts || {};
    var cover = safeUrl(a.coverImage);
    return '<a class="post' + (opts.compact ? ' compact' : '') + '" href="' + essayPath(a) + '">' +
      '<div class="body">' +
        '<div class="chips">' + chips(a, opts.label ? '<span class="chip hl">' + esc(opts.label) + '</span>' : '') + '</div>' +
        '<h3>' + esc(a.title) + '</h3>' +
        (a.excerpt ? '<p>' + esc(a.excerpt) + '</p>' : '') +
        '<div class="meta"><span><time datetime="' + isoDate(a.date) + '">' + fmtDate(a.date, true) + '</time> · ' + esc(a.readTime || 5) + ' min read</span><b>Read it</b></div>' +
      '</div>' +
      (cover && !opts.compact ? '<div class="cover"><img src="' + esc(cover) + '" alt="" loading="lazy"></div>' : '') +
    '</a>';
  }

  /* ---------- Subscribe (Google Sheet via Apps Script) ---------- */
  var LOADED = Date.now();
  function wireSubscribe(form) {
    if (!form) return;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = (form.querySelector('[name=name]') || {}).value || '';
      var email = (form.querySelector('[name=email]') || {}).value || '';
      var trap = (form.querySelector('[name=website]') || {}).value || '';
      var msg = form.querySelector('.form-msg'), btn = form.querySelector('button');
      email = email.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { msg.textContent = 'Please enter a valid email'; msg.className = 'form-msg err'; return; }
      // Spam trap: bots fill the hidden field or submit within a couple of seconds. Pretend it worked, send nothing.
      if (trap || Date.now() - LOADED < 2500) { form.reset(); msg.textContent = "You're subscribed. Thank you!"; msg.className = 'form-msg ok'; return; }
      btn.disabled = true;
      name = name.trim();
      // Backup copy in the Google Sheet (also what the dashboard links to). Fire and forget.
      fetch(SUBSCRIBE_URL + '?name=' + encodeURIComponent(name || 'Friend') + '&email=' + encodeURIComponent(email), { method: 'GET', mode: 'no-cors' }).catch(function () {});
      mailchimpSubscribe(email, name)
        .then(function (r) {
          var m = String(r.msg || '');
          if (r.result === 'success') {
            form.reset();
            msg.textContent = /confirm/i.test(m) ? 'Almost done. Check your inbox to confirm' : "You're subscribed. Thank you!";
            msg.className = 'form-msg ok';
            if (w.gtag) gtag('event', 'subscribe');
          } else if (/already subscribed/i.test(m)) {
            form.reset(); msg.textContent = "You're already subscribed. Thank you!"; msg.className = 'form-msg ok';
          } else if (/too many/i.test(m)) {
            msg.textContent = 'Too many attempts. Please try again in a few minutes'; msg.className = 'form-msg err';
          } else {
            msg.textContent = 'Please check your email address and try again'; msg.className = 'form-msg err';
          }
        })
        .catch(function () { msg.textContent = 'Something went wrong. Please try again'; msg.className = 'form-msg err'; })
        .then(function () { btn.disabled = false; });
    });
  }

  w.GC = { esc: esc, slugify: slugify, slugOf: slugOf, essayPath: essayPath, safeUrl: safeUrl, tagsOf: tagsOf, chips: chips, fmtDate: fmtDate, isoDate: isoDate, loadArticles: loadArticles, markdown: markdown, card: card, wireSubscribe: wireSubscribe, TAGS: TAGS };
  /* ---------- Contact links are stored encoded so spam bots reading the HTML can't harvest them ---------- */
  function revealContacts() {
    document.querySelectorAll('a[data-x]').forEach(function (a) {
      try { a.href = atob(a.getAttribute('data-x')).split('').reverse().join(''); } catch (e) {}
      if (/^https?:/.test(a.href)) { a.target = '_blank'; a.rel = 'noopener'; }
    });
  }

  /* ---------- Count contact and share clicks in Google Analytics (only the type of click, nothing personal) ---------- */
  function trackClicks() {
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href], #copyBtn'); if (!a || !w.gtag) return;
      var h = a.href || '', ev = null;
      if (a.id === 'copyBtn') ev = 'share_copy';
      else if (/^mailto:/i.test(h)) ev = 'contact_email';
      else if (/wa\.me|whatsapp\.com/i.test(h)) ev = 'contact_whatsapp';
      else if (/linkedin\.com\/sharing/i.test(h)) ev = 'share_linkedin';
      else if (/linkedin\.com\/in\//i.test(h)) ev = 'contact_linkedin';
      if (ev) gtag('event', ev, { transport_type: 'beacon' });
    }, true);
  }

  /* ---------- Essay pages: reading progress line and the contents box that follows the reader ---------- */
  function essayReading() {
    var prose = document.querySelector('.prose'); if (!prose) return;
    var bar = document.createElement('div'); bar.className = 'read-progress'; bar.setAttribute('aria-hidden', 'true');
    document.body.appendChild(bar);
    var toc = document.querySelector('.toc'), links = toc ? toc.querySelectorAll('a') : [], heads = [];
    links.forEach(function (a) { var h = document.getElementById(a.getAttribute('href').slice(1)); if (h) heads.push([h, a]); });
    function update() {
      var r = prose.getBoundingClientRect(), total = r.height - window.innerHeight * 0.6;
      var done = Math.min(1, Math.max(0, -r.top / (total > 0 ? total : 1)));
      bar.style.transform = 'scaleX(' + done + ')';
      if (toc) {
        var past = r.bottom < toc.offsetHeight + 120;  // essay text has ended: hide so it never covers what follows
        toc.classList.toggle('is-pinned', r.top < 90 && !past);
        toc.classList.toggle('is-done', past);
      }
      var cur = null; heads.forEach(function (p) { if (p[0].getBoundingClientRect().top < 160) cur = p[1]; });
      links.forEach(function (a) { a.classList.toggle('is-current', a === cur); });
    }
    window.addEventListener('scroll', update, { passive: true }); window.addEventListener('resize', update); update();
  }

  /* ---------- No single-word last lines in browsers without CSS text-wrap: pretty ---------- */
  function noWidows() {
    if (w.CSS && CSS.supports && CSS.supports('text-wrap', 'pretty')) return;
    document.querySelectorAll('h1,h2,h3,h4,p,li,blockquote,.lede,dd,figcaption').forEach(function (el) {
      var tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), n, last = null;
      while ((n = tw.nextNode())) if (/\S/.test(n.data)) last = n;
      if (!last) return;
      var m = last.data.match(/^([\s\S]*\S)\s+(\S+)(\s*)$/);
      // only bind short pairs, so a long joined chunk can never overflow a narrow phone screen
      if (m && m[2].length <= 10 && m[1].split(/\s+/).pop().length + m[2].length <= 18) last.data = m[1] + '\u00A0' + m[2] + m[3];
    });
  }

  if (w.document && document.querySelectorAll) {
    document.querySelectorAll('form.subscribe').forEach(wireSubscribe);
    noWidows();
    revealContacts();
    trackClicks();
    essayReading();
  }
})(window);
