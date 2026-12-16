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
    setTimeout(() => root.classList.remove('intro'), 2300);
  }

  /* reveal on scroll */
  $$('.glance .bar').forEach((b, i) => b.style.setProperty('--i', i));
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

  /* journey filters: all / pro / edu / rech / asso (chips and ribbon group names) */
  const glance = $('.glance');
  const chips = $$('.filters [data-filter]');
  const setFilter = f => {
    chips.forEach(c => c.classList.toggle('on', c.dataset.filter === f));
    $$('.journey [data-cat]').forEach(el => el.classList.toggle('hid', f !== 'all' && el.dataset.cat !== f));
    years.forEach(y => y.classList.toggle('empty', !$$('[data-cat]', y).some(el => !el.classList.contains('hid'))));
    if (glance) {
      if (f === 'all') glance.removeAttribute('data-f'); else glance.dataset.f = f;
      $$('.lane', glance).forEach(l => l.toggleAttribute('data-on', l.dataset.cat === f));
    }
    $$('.journey .rv').forEach(el => el.classList.add('in'));
    onScroll();
  };
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-filter]');
    if (!b) return;
    const f = b.closest('.lane') && glance && glance.dataset.f === b.dataset.filter ? 'all' : b.dataset.filter;
    setFilter(f);
    if (b.closest('.lane')) document.getElementById('parcours').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
  });

  /* ribbon bars glide to their step and flash it */
  $$('.bar').forEach(b => b.addEventListener('click', e => {
    const el = document.getElementById(b.getAttribute('href').slice(1));
    if (!el) return;
    e.preventDefault();
    if (el.classList.contains('hid')) setFilter('all');
    el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
    el.animate([{ boxShadow: '0 0 0 0 rgba(255,90,54,.0)' }, { boxShadow: '0 0 0 6px rgba(255,90,54,.35)' }, { boxShadow: '0 0 0 0 rgba(255,90,54,0)' }],
      { duration: 1400, delay: 450, easing: 'ease-out' });
  }));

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
