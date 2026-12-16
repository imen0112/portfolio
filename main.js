(() => {
  const root = document.documentElement;

  root.classList.add('js');
  // header + mobile menu
  const top = document.querySelector('.top');
  const onScroll = () => top.classList.toggle('scrolled', scrollY > 10);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  const nav = document.querySelector('.nav');
  const mb = document.querySelector('.menu-btn');
  mb.addEventListener('click', () => { const o = nav.classList.toggle('open'); mb.setAttribute('aria-expanded', o); document.body.classList.toggle('menu-open', o); });
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => { nav.classList.remove('open'); mb.setAttribute('aria-expanded', false); document.body.classList.remove('menu-open'); }));

  // project index: floating preview follows the cursor
  if (matchMedia('(hover:hover) and (min-width:861px)').matches) {
    document.querySelectorAll('.row').forEach(row => {
      const pk = row.querySelector('.peek'); if (!pk) return;
      const move = (e) => {
        const w = pk.offsetWidth, h = pk.offsetHeight;
        let x = e.clientX + 28, y = e.clientY - h / 2;
        if (x + w > innerWidth - 16) x = e.clientX - w - 28;
        y = Math.max(80, Math.min(y, innerHeight - h - 16));
        row.style.setProperty('--px', x + 'px'); row.style.setProperty('--py', y + 'px');
      };
      row.addEventListener('mouseenter', e => { move(e); row.classList.add('peeking'); });
      row.addEventListener('mousemove', move);
      row.addEventListener('mouseleave', () => row.classList.remove('peeking'));
    });
  }

  // case pages: highlight the section being read in the table of contents
  const toc = [...document.querySelectorAll('.toc a')];
  if (toc.length) {
    const map = new Map(toc.map(a => [a.getAttribute('href').slice(1), a]));
    const tio = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { toc.forEach(a => a.classList.remove('on')); map.get(e.target.id)?.classList.add('on'); }
    }), { rootMargin: '-20% 0px -70% 0px' });
    map.forEach((a, id) => { const el = document.getElementById(id); if (el) tio.observe(el); });
  }

  // hero collage: gentle 3D tilt that follows the pointer
  const col = document.querySelector('.collage');
  if (col && matchMedia('(hover:hover) and (min-width:1081px)').matches && !matchMedia('(prefers-reduced-motion:reduce)').matches) {
    const inner = document.createElement('div'); inner.className = 'collage-in';
    while (col.firstChild) inner.appendChild(col.firstChild); col.appendChild(inner);
    const hero = document.querySelector('.hero');
    hero.addEventListener('mousemove', e => {
      const r = col.getBoundingClientRect();
      const x = (e.clientX - (r.left + r.width / 2)) / r.width, y = (e.clientY - (r.top + r.height / 2)) / r.height;
      inner.style.setProperty('--tx', (x * 7).toFixed(2) + 'deg'); inner.style.setProperty('--ty', (-y * 6).toFixed(2) + 'deg');
    });
    hero.addEventListener('mouseleave', () => { inner.style.setProperty('--tx', '0deg'); inner.style.setProperty('--ty', '0deg'); });
  }

  // key figures count up once when they come into view
  const counters = [...document.querySelectorAll('[data-count]')];
  if (counters.length && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion:reduce)').matches) {
    const cio = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return; cio.unobserve(e.target);
      const el = e.target, end = +el.dataset.count, t0 = performance.now(), dur = 1100 + Math.min(end, 600);
      const tick = (t) => { const k = Math.min(1, (t - t0) / dur); el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(tick); };
      el.textContent = '0'; requestAnimationFrame(tick);
    }), { threshold: .6 });
    counters.forEach(c => cio.observe(c));
  }

  // Lausanne local time
  const clock = document.getElementById('clock');
  if (clock) {
    const fmt = new Intl.DateTimeFormat('fr-CH', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Zurich' });
    const upd = () => { clock.textContent = fmt.format(new Date()); }; upd(); setInterval(upd, 30000);
  }

  // case pages: reading progress in the project colour
  const prog = document.querySelector('.pg-case .progress i');
  if (prog) {
    const cw = document.querySelector('.case-wrap');
    if (cw) prog.style.setProperty('--pc', getComputedStyle(cw).getPropertyValue('--c'));
    const up = () => { const h = document.documentElement.scrollHeight - innerHeight; prog.style.setProperty('--p', h > 0 ? (scrollY / h).toFixed(4) : 0); };
    addEventListener('scroll', up, { passive: true }); up();
  }

  // opening animation: click or key skips it
  if (root.classList.contains('intro')) {
    const skip = () => root.classList.add('intro-skip');
    addEventListener('pointerdown', skip, { once: true }); addEventListener('keydown', skip, { once: true });
    setTimeout(() => root.classList.remove('intro'), 3200);
  }

  // children of grids and strips appear one after another
  document.querySelectorAll('.grid.rv, .strip.rv, .flow.rv, .skills, .recos.rv, .t-groups, .scenarios, .fig-row.rv').forEach(g => {
    g.classList.add('stagger');
    if (!g.classList.contains('rv')) g.classList.add('rv');
    [...g.children].forEach((c, i) => c.style.setProperty('--i', i));
  });
  document.querySelectorAll('.skills .skill.rv').forEach(s => s.classList.remove('rv'));
  document.querySelectorAll('.index li').forEach((li, i) => li.style.transitionDelay = (Math.min(i, 6) * 60) + 'ms');

  // header slides away while reading down, comes back on the way up
  let lastY = scrollY;
  addEventListener('scroll', () => {
    const y = scrollY, open = document.querySelector('.nav.open');
    top.classList.toggle('away', !open && y > 400 && y > lastY + 4);
    if (y < lastY - 4 || y < 400) top.classList.remove('away');
    lastY = y;
  }, { passive: true });

  // hero collage drifts slightly with scroll (desktop)
  const pcs = [...document.querySelectorAll('.pc')];
  if (pcs.length && matchMedia('(min-width:1081px)').matches && !matchMedia('(prefers-reduced-motion:reduce)').matches) {
    const speeds = [-.06, .05, -.09, .08, -.04];
    let ticking = false;
    addEventListener('scroll', () => {
      if (ticking) return; ticking = true;
      requestAnimationFrame(() => { const y = Math.min(scrollY, 900); pcs.forEach((p, i) => p.style.setProperty('--sy', (y * speeds[i % speeds.length]).toFixed(1) + 'px')); ticking = false; });
    }, { passive: true });
  }

  // reveal
  const io = new IntersectionObserver((es) => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.rv').forEach(el => io.observe(el));

  // videos: autoplay muted when visible, unless the visitor paused it; native controls for play/pause/sound
  const vids = [...document.querySelectorAll('video')];
  const vio = new IntersectionObserver((es) => es.forEach(e => {
    const v = e.target;
    if (e.isIntersecting) { if (!v.dataset.userPaused && v.hasAttribute('data-auto')) v.play().catch(() => {}); }
    else if (!v.paused) { v.dataset.autoPause = '1'; v.pause(); }
  }), { threshold: 0.35 });
  vids.forEach(v => {
    if (v.hasAttribute('data-auto')) v.muted = true;
    v.removeAttribute('controls'); v.addEventListener('click', () => v.paused ? v.play().catch(() => {}) : v.pause());
    vio.observe(v);
    v.addEventListener('pause', () => { if (v.dataset.autoPause) { delete v.dataset.autoPause; } else { v.dataset.userPaused = '1'; } });
    v.addEventListener('play', () => { delete v.dataset.userPaused; });
    v.addEventListener('volumechange', () => { if (!v.muted) vids.forEach(o => { if (o !== v) o.muted = true; }); });
  });

  // always-visible play/pause + sound buttons on every video
  const ICON = {
    play: '<svg viewBox="0 0 24 24" width="16" height="16"><path d="M7 5l12 7-12 7z" fill="currentColor"/></svg>',
    pause: '<svg viewBox="0 0 24 24" width="16" height="16"><path d="M6 5h4v14H6zM14 5h4v14h-4z" fill="currentColor"/></svg>',
    off: '<svg viewBox="0 0 24 24" width="16" height="16"><path d="M4 9h4l5-4v14l-5-4H4z" fill="currentColor"/><path d="M16 9l5 6M21 9l-5 6" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"/></svg>',
    on: '<svg viewBox="0 0 24 24" width="16" height="16"><path d="M4 9h4l5-4v14l-5-4H4z" fill="currentColor"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'
  };
  vids.forEach(v => {
    const host = v.parentElement; host.classList.add('vhost');
    const bar = document.createElement('div'); bar.className = 'vctl';
    const bp = document.createElement('button'); bp.type = 'button';
    const bs = document.createElement('button'); bs.type = 'button';
    const sync = () => {
      bp.innerHTML = v.paused ? ICON.play : ICON.pause; bp.setAttribute('aria-label', v.paused ? 'Lecture / Play' : 'Pause');
      bs.innerHTML = v.muted ? ICON.off : ICON.on; bs.setAttribute('aria-label', v.muted ? 'Activer le son / Sound on' : 'Couper le son / Mute');
    };
    bp.addEventListener('click', e => { e.stopPropagation(); v.paused ? v.play().catch(() => {}) : v.pause(); });
    bs.addEventListener('click', e => { e.stopPropagation(); v.muted = !v.muted; if (!v.muted && v.paused) v.play().catch(() => {}); });
    ['play', 'pause', 'volumechange'].forEach(ev => v.addEventListener(ev, () => vids.forEach(() => {}) || sync()));
    bar.append(bp, bs); host.appendChild(bar); sync();
    v.addEventListener('volumechange', () => document.querySelectorAll('.vctl').forEach(b => b.dispatchEvent(new Event('sync'))));
    bar.addEventListener('sync', sync);
  });

  // lightbox
  const lb = document.querySelector('.lb');
  if (!('IntersectionObserver' in window)) document.querySelectorAll('.rv').forEach(el => el.classList.add('in'));
  const lbImg = lb.querySelector('img');
  document.querySelectorAll('.zoom').forEach(el => el.addEventListener('click', () => {
    const img = el.tagName === 'IMG' ? el : el.querySelector('img');
    lbImg.src = img.currentSrc || img.src; lbImg.alt = img.alt;
    lb.classList.add('open');
  }));
  lb.addEventListener('click', () => lb.classList.remove('open'));
  addEventListener('keydown', e => { if (e.key === 'Escape') lb.classList.remove('open'); });

  document.getElementById('yr').textContent = new Date().getFullYear();
})();
