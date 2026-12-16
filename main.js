/* Imen Ketata · portfolio */
(() => {
  const root = document.documentElement;
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const fr = root.lang === 'fr';

  /* opening animation: a click or a key skips it */
  if (root.classList.contains('intro')) {
    const skip = () => root.classList.add('intro-skip');
    addEventListener('pointerdown', skip, { once: true });
    addEventListener('keydown', skip, { once: true });
    setTimeout(() => root.classList.remove('intro'), 2900);
  }

  /* reveal on scroll */
  $$('.glance .bar').forEach((b, i) => b.style.setProperty('--i', i));
  $$('.pt-grid .pt').forEach((b, i) => b.style.setProperty('--k', i));
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
  $$('.rv').forEach(el => io.observe(el));

  /* active year + active section */
  const years = $$('.yr');
  const secLinks = $$('[data-sec]');
  const sections = ['parcours', 'savoir-faire', 'contact'].map(id => document.getElementById(id));
  let ticking = false;
  const onScroll = () => {
    ticking = false;
    const mid = innerHeight * .42;
    let cur = null;
    years.forEach(y => { const r = y.getBoundingClientRect(); if (r.top < mid && r.bottom > mid) cur = y; });
    years.forEach(y => y.classList.toggle('on', y === cur));
    let sec = null;
    sections.forEach(s => { if (s && s.getBoundingClientRect().top < mid) sec = s.id; });
    secLinks.forEach(a => a.classList.toggle('on', a.dataset.sec === sec));
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  /* phone dock hides while reading down */
  const dock = $('.dock');
  let lastY = scrollY;
  addEventListener('scroll', () => {
    if (!dock) return;
    const y = scrollY;
    if (y > lastY + 8 && y > 300) dock.classList.add('hide');
    else if (y < lastY - 8) dock.classList.remove('hide');
    lastY = y;
  }, { passive: true });

  /* on narrow screens the ribbon opens on the recent years */
  const rbs = $('.rb-scroll');
  if (rbs && rbs.scrollWidth > rbs.clientWidth) rbs.scrollLeft = rbs.scrollWidth;

  /* ---------------- journey blocks: the ribbon leads to its block or project ---------------- */
  const flash = el => {
    if (reduce) return;
    el.animate([{ boxShadow: '0 0 0 0 rgba(255,90,54,0)' }, { boxShadow: '0 0 0 6px rgba(255,90,54,.35)' }, { boxShadow: '0 0 0 0 rgba(255,90,54,0)' }],
      { duration: 1400, delay: 450, easing: 'ease-out' });
  };
  document.addEventListener('click', e => {
    const g = e.target.closest('[data-cat-go]');
    if (!g) return;
    const el = document.getElementById('b-' + (g.dataset.catGo === 'rech' ? 'edu' : g.dataset.catGo));
    if (el) el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
  });
  $$('.bar').forEach(b => b.addEventListener('click', e => {
    const el = document.getElementById(b.getAttribute('href').slice(1));
    if (!el) return;
    e.preventDefault();
    el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
    flash(el.classList.contains('yl-row') ? $('.yl-card', el) : el);
  }));

  /* ---------------- project window: a logo opens what I did, then the full project ---------------- */
  const pw = $('#pwin');
  if (pw) {
    const cards = $$('.pw-card', pw);
    let cur = null;
    const showCard = (id, dir) => {
      const c = cards.find(x => x.dataset.card === id);
      if (!c) return;
      if (cur && cur !== c) { $$('video', cur).forEach(v => v.pause()); cur.hidden = true; }
      cur = c; c.hidden = false;
      $('.ow-body', c).scrollTop = 0;
      $$('.ow-media video', c).forEach(v => { if (!v.src && v.dataset.src) v.src = v.dataset.src; if (!reduce) v.play().catch(() => {}); });
      if (!pw.open) { pw.showModal(); document.body.style.overflow = 'hidden'; }
      if (!reduce) c.animate(dir ? [{ opacity: 0, transform: `translateX(${dir * 36}px)` }, { opacity: 1, transform: 'none' }]
        : [{ opacity: 0, transform: 'translateY(26px) scale(.96)' }, { opacity: 1, transform: 'none' }],
        { duration: dir ? 260 : 420, easing: 'cubic-bezier(.34,1.3,.5,1)' });
    };
    const closePw = () => {
      if (cur) $$('video', cur).forEach(v => v.pause());
      const done = () => { pw.close(); pw.classList.remove('closing'); document.body.style.overflow = ''; };
      if (reduce) done(); else { pw.classList.add('closing'); setTimeout(done, 220); }
    };
    $$('[data-win]').forEach(b => b.addEventListener('click', () => showCard(b.dataset.win)));
    cards.forEach(c => {
      $('.ow-close', c).addEventListener('click', closePw);
      $$('[data-step]', c).forEach(btn => btn.addEventListener('click', () => {
        const d = Number(btn.dataset.step);
        showCard(cards[(cards.indexOf(c) + d + cards.length) % cards.length].dataset.card, d);
      }));
    });
    pw.addEventListener('cancel', e => { e.preventDefault(); closePw(); });
    pw.addEventListener('click', e => { if (e.target === pw) closePw(); });
    pw.addEventListener('keydown', e => {
      if (!cur) return;
      if (e.key === 'ArrowRight') $('[data-step="1"]', cur).click();
      if (e.key === 'ArrowLeft') $('[data-step="-1"]', cur).click();
    });
    /* "See the project" closes the window and opens the full panel */
    pw.addEventListener('click', e => { if (e.target.closest('[data-panel]')) { if (cur) $$('video', cur).forEach(v => v.pause()); pw.close(); document.body.style.overflow = ''; } }, true);
  }

  /* lazy autoplay for muted cover loops */
  const loopIO = new IntersectionObserver(es => es.forEach(e => {
    const v = e.target;
    if (e.isIntersecting) {
      if (!v.src && v.dataset.src) v.src = v.dataset.src;
      if (!reduce) v.play().catch(() => {});
    } else v.pause();
  }), { threshold: .25 });
  $$('.cv-vid video').forEach(v => loopIO.observe(v));

  /* ---------------- video player ---------------- */
  const fmt = s => { s = Math.max(0, Math.floor(s || 0)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  const pauseAll = except => $$('.vid video').forEach(v => { if (v !== except) v.pause(); });
  $$('.vid').forEach(fig => {
    const v = $('video', fig), seek = $('.vc-seek', fig), tt = $('.vc-t', fig);
    const toggle = () => { if (v.paused) { pauseAll(v); v.play(); } else v.pause(); };
    $('.vid-big', fig).addEventListener('click', toggle);
    $('.vc-play', fig).addEventListener('click', toggle);
    v.addEventListener('click', toggle);
    $('.vc-back', fig).addEventListener('click', () => { v.currentTime = Math.max(0, v.currentTime - 5); });
    $('.vc-fwd', fig).addEventListener('click', () => { v.currentTime = Math.min(v.duration || 0, v.currentTime + 5); });
    $('.vc-mute', fig).addEventListener('click', () => { v.muted = !v.muted; fig.classList.toggle('muted', v.muted); });
    $('.vc-fs', fig).addEventListener('click', () => {
      const box = $('.vid-box', fig);
      if (document.fullscreenElement) document.exitFullscreen();
      else if (box.requestFullscreen) box.requestFullscreen();
      else if (v.webkitEnterFullscreen) v.webkitEnterFullscreen();
    });
    let dragging = false;
    seek.addEventListener('input', () => {
      dragging = true;
      if (v.duration) { v.currentTime = seek.value / 1000 * v.duration; }
      seek.style.setProperty('--p', seek.value / 10 + '%');
    });
    seek.addEventListener('change', () => { dragging = false; });
    v.addEventListener('timeupdate', () => {
      if (!v.duration) return;
      const p = v.currentTime / v.duration;
      if (!dragging) seek.value = Math.round(p * 1000);
      seek.style.setProperty('--p', p * 100 + '%');
      tt.textContent = fmt(v.currentTime) + ' / ' + fmt(v.duration);
    });
    v.addEventListener('loadedmetadata', () => { tt.textContent = '0:00 / ' + fmt(v.duration); });
    v.addEventListener('play', () => fig.classList.add('playing', 'started'));
    v.addEventListener('pause', () => fig.classList.remove('playing'));
    v.addEventListener('ended', () => fig.classList.remove('playing'));
    fig.addEventListener('keydown', e => {
      if (e.target === seek) return;
      if (e.key === 'ArrowRight') { v.currentTime += 5; e.preventDefault(); }
      if (e.key === 'ArrowLeft') { v.currentTime -= 5; e.preventDefault(); }
    });
  });

  /* ---------------- project panels ---------------- */
  let openPanel = null;
  const sheet = $('#sheet');
  const loadHero = p => $$('.pn-hero video', p).forEach(v => {
    if (!v.src) v.src = v.dataset.src;
    if (!reduce) v.play().catch(() => {});
  });
  const show = (id, push = true) => {
    const p = document.getElementById('p-' + id);
    if (!p) return false;
    if (sheet && sheet.open) sheet.close();
    if (openPanel && openPanel !== p) { pauseAll(); openPanel.close(); }
    if (!p.open) p.showModal();
    $('.pn', p).scrollTop = 0;
    openPanel = p;
    document.body.style.overflow = 'hidden';
    loadHero(p);
    if (push) history.replaceState(null, '', '#' + id);
    $('.pn-x', p).focus({ preventScroll: true });
    return true;
  };
  const hide = () => {
    const p = openPanel;
    if (!p) return;
    pauseAll();
    $$('.pn-hero video', p).forEach(v => v.pause());
    const done = () => { p.classList.remove('closing'); p.close(); document.body.style.overflow = ''; };
    if (reduce) done(); else { p.classList.add('closing'); setTimeout(done, 330); }
    openPanel = null;
    history.replaceState(null, '', location.pathname + location.search);
  };
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-panel]');
    if (b) { e.preventDefault(); show(b.dataset.panel); }
  });
  $$('.panel').forEach(p => {
    $('[data-close]', p).addEventListener('click', hide);
    p.addEventListener('cancel', e => { e.preventDefault(); hide(); });
    p.addEventListener('click', e => { if (e.target === p) hide(); });
  });
  const fromHash = () => {
    const id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    if (!show(id, false)) {
      const el = document.getElementById(id);
      if (el) setTimeout(() => el.scrollIntoView({ block: 'start' }), 60);
    }
  };
  addEventListener('hashchange', fromHash);
  fromHash();

  /* phone: projects sheet */
  const dp = $('.dock-proj');
  if (dp && sheet) {
    dp.addEventListener('click', () => sheet.showModal());
    $('[data-close]', sheet).addEventListener('click', () => sheet.close());
    sheet.addEventListener('click', e => { if (e.target === sheet) sheet.close(); });
  }

  /* ---------------- lightbox ---------------- */
  const lb = $('#lb'), lbImg = $('img', lb), lbPdf = $('.lb-pdf', lb);
  let group = [], idx = 0;
  const showLb = () => {
    const b = group[idx];
    lbImg.src = b.dataset.full;
    lbImg.alt = ($('img', b) || {}).alt || '';
    if (b.dataset.pdf) { lbPdf.href = b.dataset.pdf; lbPdf.textContent = fr ? 'Ouvrir le PDF ↗' : 'Open the PDF ↗'; lbPdf.hidden = false; } else lbPdf.hidden = true;
    lb.classList.toggle('single', group.length < 2);
  };
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-full]');
    if (!b || b.closest('.lb')) return;
    e.preventDefault();
    const box = b.closest('.gal,.mini,.certs,.brandboard,.shot,.pn-b') || b.parentElement;
    group = $$('[data-full]', box); idx = Math.max(0, group.indexOf(b));
    showLb();
    lb.showModal();
  });
  const step = d => { idx = (idx + d + group.length) % group.length; showLb(); };
  $('.lb-p', lb).addEventListener('click', () => step(-1));
  $('.lb-n', lb).addEventListener('click', () => step(1));
  $('.lb-x', lb).addEventListener('click', () => lb.close());
  lb.addEventListener('click', e => { if (e.target === lb || e.target.tagName === 'FIGURE') lb.close(); });
  lb.addEventListener('keydown', e => { if (e.key === 'ArrowRight') step(1); if (e.key === 'ArrowLeft') step(-1); });
  let sx = null;
  lb.addEventListener('touchstart', e => { sx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', e => {
    if (sx === null) return;
    const dx = e.changedTouches[0].clientX - sx;
    if (Math.abs(dx) > 50 && group.length > 1) step(dx < 0 ? 1 : -1);
    sx = null;
  });

  /* clock + year */
  const clock = $('#clock');
  if (clock) {
    const f = new Intl.DateTimeFormat(fr ? 'fr-CH' : 'en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Zurich' });
    const tick = () => { clock.textContent = f.format(new Date()); };
    tick(); setInterval(tick, 30000);
  }
  const yr = $('#yr'); if (yr) yr.textContent = new Date().getFullYear();
})();

/* CV: choose French or English, then open it and download it */
(() => {
  const close = () => document.querySelectorAll('.cvw.open').forEach(w => { w.classList.remove('open'); w.querySelector('.cv-btn').setAttribute('aria-expanded', 'false'); });
  document.addEventListener('click', e => {
    const btn = e.target.closest('.cv-btn');
    if (btn) { const w = btn.parentElement, was = w.classList.contains('open'); close(); if (!was) { w.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); } return; }
    const a = e.target.closest('.cvm a');
    if (a) { const d = document.createElement('a'); d.href = a.href; d.download = a.dataset.cv; document.body.appendChild(d); d.click(); d.remove(); setTimeout(close, 50); return; }
    if (!e.target.closest('.cvw')) close();
  });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
})();

/* custom cursor: a small dot and a soft ring that follows, desktop only */
(() => {
  if (!matchMedia('(hover:hover) and (pointer:fine)').matches || matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  const dot = document.createElement('div'), ring = document.createElement('div');
  dot.className = 'cur-dot'; ring.className = 'cur-ring';
  document.body.append(ring, dot);
  document.documentElement.classList.add('has-cur');
  let x = innerWidth / 2, y = innerHeight / 2, rx = x, ry = y, shown = false;
  addEventListener('mousemove', e => {
    x = e.clientX; y = e.clientY;
    dot.style.transform = `translate(${x}px,${y}px)`;
    if (!shown) { shown = true; rx = x; ry = y; document.documentElement.classList.add('cur-on'); }
    const t = e.target.closest('a,button,[data-win],[data-panel],.cert,summary,label,input,select,textarea,video');
    ring.classList.toggle('big', !!t && !t.matches('input,textarea'));
    const tile = e.target.closest('.pt');
    ring.style.setProperty('--rc', tile ? getComputedStyle(tile).getPropertyValue('--bb') || '' : '');
  }, { passive: true });
  addEventListener('mousedown', () => ring.classList.add('press'));
  addEventListener('mouseup', () => ring.classList.remove('press'));
  document.addEventListener('mouseleave', () => document.documentElement.classList.remove('cur-on'));
  document.addEventListener('mouseenter', () => document.documentElement.classList.add('cur-on'));
  (function loop() {
    rx += (x - rx) * 0.18; ry += (y - ry) * 0.18;
    ring.style.transform = `translate(${rx}px,${ry}px)`;
    requestAnimationFrame(loop);
  })();
})();
