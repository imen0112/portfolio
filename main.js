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

  // videos: autoplay muted when visible, unless the visitor paused it; native controls for play/pause/sound
  const vids = [...document.querySelectorAll('video')];
  const vio = new IntersectionObserver((es) => es.forEach(e => {
    const v = e.target;
    if (e.isIntersecting) { if (!v.dataset.userPaused && v.hasAttribute('data-auto')) v.play().catch(() => {}); }
    else if (!v.paused) { v.dataset.autoPause = '1'; v.pause(); }
  }), { threshold: 0.35 });
  vids.forEach(v => {
    if (v.hasAttribute('data-auto')) v.muted = true;
    vio.observe(v);
    v.addEventListener('pause', () => { if (v.dataset.autoPause) { delete v.dataset.autoPause; } else { v.dataset.userPaused = '1'; } });
    v.addEventListener('play', () => { delete v.dataset.userPaused; });
    v.addEventListener('volumechange', () => { if (!v.muted) vids.forEach(o => { if (o !== v) o.muted = true; }); });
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
