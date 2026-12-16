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

  /* ---------------- the desktop: icons, windows, dock ---------------- */
  const os = $('.os-screen');
  const desk = $('.os-desk');
  const free = () => matchMedia('(min-width: 760px) and (pointer: fine)').matches;
  let z = 10, cascade = 0;
  const setCat = c => {
    if (!os) return;
    os.dataset.cat = c;
    $$('.os-folder').forEach(f => f.classList.toggle('on', f.dataset.cat === c));
    $$('.os-set').forEach(st => { st.hidden = st.dataset.set !== c; });
    $$('.os-where [data-cat]').forEach(w => { w.hidden = w.dataset.cat !== c; });
    $$('.os-win').forEach(w => { if (w.dataset.cat !== c) w.hidden = true; });
    os.classList.toggle('has-win', $$('.os-win').some(x => !x.hidden));
    layIcons();
    if (!reduce) $$('.os-set:not([hidden]) .ic').forEach((ic, k) => ic.animate([{ opacity: 0, transform: 'translateY(12px) scale(.9)' }, { opacity: 1, transform: 'none' }], { duration: 380, delay: k * 50, easing: 'cubic-bezier(.34,1.4,.5,1)', fill: 'backwards' }));
  };
  /* place the icons of the visible set in a loose grid (desktop only) */
  const layIcons = () => {
    const st = $('.os-set:not([hidden])');
    if (!st || !desk) return;
    const ics = $$('.ic', st);
    if (!free()) { ics.forEach(ic => { ic.style.left = ''; ic.style.top = ''; }); return; }
    const W = desk.clientWidth, H = desk.clientHeight;
    const big = ics.filter(i => i.classList.contains('big'));
    const small = ics.filter(i => !i.classList.contains('big'));
    big.forEach((ic, k) => {
      if (ic.dataset.moved) return;
      ic.style.left = (30 + k * 172) + 'px';
      ic.style.top = (36 + (k % 2) * 30) + 'px';
    });
    const ln = $('.l-now', st), lp = $('.l-past', st);
    if (ln) { ln.style.left = '34px'; ln.style.top = '10px'; }
    if (lp) { lp.style.left = '34px'; lp.style.top = '222px'; }
    const cols = Math.max(3, Math.floor((W - 40) / 120));
    small.forEach((ic, k) => {
      if (ic.dataset.moved) return;
      const r = Math.floor(k / cols), cl = k % cols;
      const y0 = big.length ? 250 : 34;
      ic.style.left = Math.min(W - 112, 28 + cl * 120 + (r % 2) * 24) + 'px';
      ic.style.top = Math.min(H - 124, y0 + r * 124) + 'px';
    });
  };
  const front = w => { w.style.zIndex = ++z; $$('.os-win').forEach(x => x.classList.toggle('top', x === w)); };
  const openWin = id => {
    const w = $(`.os-win[data-win="${id}"]`);
    if (!w) return;
    if (w.dataset.cat !== os.dataset.cat) setCat(w.dataset.cat);
    const wasOpen = !w.hidden;
    w.hidden = false;
    front(w);
    if (!wasOpen && free() && !w.style.left) {
      const W = desk.clientWidth, H = desk.clientHeight;
      const ww = Math.min(470, W - 40);
      w.style.width = ww + 'px';
      w.style.left = Math.max(16, W - ww - 36 - (cascade % 4) * 30) + 'px';
      w.style.top = Math.max(12, Math.min(H - 320, 18 + (cascade % 4) * 26)) + 'px';
      cascade++;
    }
    if (!reduce && !wasOpen) w.animate([{ opacity: 0, transform: 'scale(.92) translateY(12px)' }, { opacity: 1, transform: 'none' }], { duration: 340, easing: 'cubic-bezier(.34,1.4,.5,1)' });
    $$('.ow-media video', w).forEach(v => { if (!v.src && v.dataset.src) v.src = v.dataset.src; if (!reduce) v.play().catch(() => {}); });
    $$('.ic').forEach(ic => ic.classList.toggle('sel', ic.dataset.item === id));
    os.classList.add('has-win');
    if (!free()) { $('.ow-body', w).scrollTop = 0; os.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }
  };
  const closeWin = w => {
    $$('video', w).forEach(v => v.pause());
    const done = () => {
      w.hidden = true; w.classList.remove('max');
      os.classList.toggle('has-win', $$('.os-win').some(x => !x.hidden));
      $$('.ic').forEach(ic => { if (ic.dataset.item === w.dataset.win) ic.classList.remove('sel'); });
    };
    if (reduce) done(); else w.animate([{ opacity: 1 }, { opacity: 0, transform: 'scale(.94)' }], { duration: 170 }).onfinish = done;
  };
  /* drag: icons and window title bars (mouse, desktop only) */
  const drag = (el, handle, onTap) => {
    handle.addEventListener('pointerdown', e => {
      if (e.button !== 0 || e.target.closest('.ow-dots button, .ow-nav button')) return;
      const sx = e.clientX, sy = e.clientY, ox = el.offsetLeft, oy = el.offsetTop;
      let moved = false;
      const mv = ev => {
        if (!free() || el.classList.contains('max')) return;
        const dx = ev.clientX - sx, dy = ev.clientY - sy;
        if (!moved && Math.hypot(dx, dy) < 5) return;
        moved = true; el.classList.add('dragging');
        el.style.left = Math.max(-el.offsetWidth + 90, Math.min(desk.clientWidth - 70, ox + dx)) + 'px';
        el.style.top = Math.max(0, Math.min(desk.clientHeight - 44, oy + dy)) + 'px';
      };
      const up = () => {
        window.removeEventListener('pointermove', mv);
        window.removeEventListener('pointerup', up);
        el.classList.remove('dragging');
        if (moved) el.dataset.moved = 1; else if (onTap) onTap();
      };
      window.addEventListener('pointermove', mv);
      window.addEventListener('pointerup', up);
      if (el.classList.contains('os-win')) front(el);
    });
  };
  if (os) {
    $$('.ic').forEach(ic => {
      drag(ic, ic, () => openWin(ic.dataset.item));
      ic.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openWin(ic.dataset.item); } });
    });
    $$('.os-win').forEach(w => {
      drag(w, $('.ow-bar', w));
      w.addEventListener('pointerdown', () => front(w));
      $('.ow-close', w).addEventListener('click', () => closeWin(w));
      $('.ow-max', w).addEventListener('click', () => w.classList.toggle('max'));
      $('.ow-bar', w).addEventListener('dblclick', () => w.classList.toggle('max'));
      $$('[data-step]', w).forEach(b => b.addEventListener('click', () => {
        const sib = $$(`.os-win[data-cat="${w.dataset.cat}"]`);
        const n = sib[(sib.indexOf(w) + Number(b.dataset.step) + sib.length) % sib.length];
        $$('video', w).forEach(v => v.pause());
        const max = w.classList.contains('max');
        n.style.left = w.style.left; n.style.top = w.style.top; n.style.width = w.style.width;
        w.hidden = true; w.classList.remove('max');
        n.classList.toggle('max', max);
        openWin(n.dataset.win);
        $('.ow-body', n).scrollTop = 0;
      }));
    });
    $$('.os-folder').forEach(f => f.addEventListener('click', () => setCat(f.dataset.cat)));
    document.addEventListener('keydown', e => {
      if (e.key !== 'Escape' || document.querySelector('dialog[open]')) return;
      const top = $$('.os-win').filter(w => !w.hidden).sort((a, b) => b.style.zIndex - a.style.zIndex)[0];
      if (top) closeWin(top);
    });
    window.addEventListener('resize', layIcons);
    layIcons();
    new IntersectionObserver((es, o) => es.forEach(e => {
      if (!e.isIntersecting) return;
      o.disconnect();
      layIcons();
      if (!reduce) $$('.os-set:not([hidden]) .ic').forEach((ic, k) => ic.animate([{ opacity: 0, transform: 'translateY(14px) scale(.9)' }, { opacity: 1, transform: 'none' }], { duration: 420, delay: 120 + k * 70, easing: 'cubic-bezier(.34,1.4,.5,1)', fill: 'backwards' }));
    }), { threshold: .3 }).observe(os);
    const ck = $('#osclock');
    const tick = () => { if (ck) ck.textContent = new Date().toLocaleTimeString('fr-CH', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Zurich' }); };
    tick(); setInterval(tick, 30000);
  }
  /* ribbon: group names switch the desktop folder, bars open their window */
  document.addEventListener('click', e => {
    const g = e.target.closest('[data-cat-go]');
    if (!g || !os) return;
    setCat(g.dataset.catGo);
    document.getElementById('parcours').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
  });
  $$('.bar').forEach(b => b.addEventListener('click', e => {
    const id = b.getAttribute('href').slice(1);
    if (!os || !$(`.os-win[data-win="${id}"]`)) return;
    e.preventDefault();
    document.getElementById('parcours').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
    setTimeout(() => openWin(id), reduce ? 0 : 450);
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
