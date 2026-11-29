(() => {
  const root = document.documentElement;

  // header + menu
  const top = document.querySelector('.top');
  const onScroll = () => top.classList.toggle('scrolled', scrollY > 30);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  const nav = document.querySelector('.nav');
  document.querySelector('.menu-btn').addEventListener('click', () => nav.classList.toggle('open'));
  nav.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', () => nav.classList.remove('open')));

  // projects dropdown (tap / keyboard)
  document.querySelectorAll('.dd-toggle').forEach(t => t.addEventListener('click', e => {
    e.stopPropagation(); const d = t.closest('.dd'); const o = d.classList.toggle('open'); t.setAttribute('aria-expanded', o);
  }));
  document.addEventListener('click', e => { if (!e.target.closest('.dd')) document.querySelectorAll('.dd.open').forEach(d => d.classList.remove('open')); });

  // reveal
  const io = new IntersectionObserver((es) => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.rv').forEach(el => io.observe(el));

  // videos: play only when visible
  const vio = new IntersectionObserver((es) => es.forEach(e => {
    const v = e.target;
    if (e.isIntersecting) { v.play().catch(() => {}); } else { v.pause(); }
  }), { threshold: 0.35 });
  document.querySelectorAll('video[data-auto]').forEach(v => { v.muted = true; vio.observe(v); });

  // sound toggles
  document.querySelectorAll('.snd').forEach(btn => {
    btn.addEventListener('click', () => {
      const v = btn.parentElement.querySelector('video');
      const on = v.muted;
      document.querySelectorAll('video').forEach(o => { o.muted = true; });
      document.querySelectorAll('.snd').forEach(b => b.textContent = '🔇');
      v.muted = !on; btn.textContent = on ? '🔊' : '🔇';
      if (on) v.play().catch(() => {});
    });
  });

  // lightbox
  const lb = document.querySelector('.lb');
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
