// Mobile nav toggle
const toggle = document.querySelector('.nav-toggle');
const nav = document.querySelector('.nav');
if (toggle && nav) {
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('is-open');
    toggle.setAttribute('aria-expanded', open);
  });
}


// Featured Menu carousel arrows
document.querySelectorAll('.carousel').forEach(carousel => {
  const track = carousel.querySelector('.carousel__track');
  const prev = carousel.querySelector('.carousel__btn--prev');
  const next = carousel.querySelector('.carousel__btn--next');
  const step = () => track.clientWidth * 0.85;
  const update = () => {
    prev.disabled = track.scrollLeft <= 4;
    next.disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 4;
  };
  prev.addEventListener('click', () => track.scrollBy({ left: -step() }));
  next.addEventListener('click', () => track.scrollBy({ left: step() }));
  track.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
  update();
});


// ---------- Parallax & motion ----------
(() => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  document.documentElement.classList.add('motion');

  const layers = [...document.querySelectorAll('[data-speed]')];
  const heroContent = document.querySelector('[data-hero-content]');
  const hero = document.querySelector('[data-hero]');
  const marquees = [...document.querySelectorAll('[data-marquee]')];
  const finePointer = window.matchMedia('(pointer: fine)').matches;
  let mx = 0, my = 0, tx = 0, ty = 0, ticking = false;

  const render = () => {
    ticking = false;
    const y = window.scrollY;
    // ease the mouse offset so layers glide
    tx += (mx - tx) * 0.08; ty += (my - ty) * 0.08;
    for (const el of layers) {
      const speed = parseFloat(el.dataset.speed) || 0;
      const depth = parseFloat(el.dataset.depth) || 0;
      el.style.transform = `translate3d(${(tx * depth).toFixed(1)}px, ${(y * speed + ty * depth).toFixed(1)}px, 0)`;
    }
    if (hero && heroContent) {
      const p = Math.min(1, Math.max(0, y / hero.offsetHeight));
      heroContent.style.transform = `translate3d(0, ${(p * 120).toFixed(1)}px, 0) scale(${(1 - p * 0.08).toFixed(3)})`;
      heroContent.style.opacity = (1 - p * 1.3).toFixed(3);
    }
    for (const row of marquees) {
      const dir = parseFloat(row.dataset.marquee) || 1;
      const top = row.parentElement.getBoundingClientRect().top;
      const shift = (window.innerHeight - top) * 0.35 * dir;
      row.style.transform = `translate3d(${(dir > 0 ? -shift : shift - row.scrollWidth / 2).toFixed(1)}px, 0, 0)`;
    }
    if (Math.abs(mx - tx) > 0.001 || Math.abs(my - ty) > 0.001) request();
  };
  const request = () => { if (!ticking) { ticking = true; requestAnimationFrame(render); } };
  window.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', request);
  if (finePointer && hero) {
    window.addEventListener('mousemove', (e) => {
      mx = (e.clientX / window.innerWidth - 0.5) * -1;
      my = (e.clientY / window.innerHeight - 0.5) * -1;
      request();
    }, { passive: true });
  }
  request();

  // Reveal sections as they scroll into view
  const targets = document.querySelectorAll(
    '.featured__head, .carousel__track li, .card, .menu-section, .item, .page-hero, .about__text, .about__photos img, .contact > *, .map'
  );
  const io = new IntersectionObserver((entries) => {
    for (const en of entries) if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  targets.forEach((el) => {
    const sibs = el.parentElement ? [...el.parentElement.children].filter((c) => c.matches?.(el.tagName.toLowerCase())) : [];
    el.style.setProperty('--d', `${Math.min(sibs.indexOf(el), 8) * 0.06}s`);
    el.classList.add('reveal');
    io.observe(el);
  });

  // Featured tiles tilt toward the pointer
  if (finePointer) {
    document.querySelectorAll('.carousel__track li a').forEach((a) => {
      a.addEventListener('mousemove', (e) => {
        const r = a.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5;
        const y = (e.clientY - r.top) / r.height - 0.5;
        a.style.transform = `perspective(700px) rotateY(${(x * 10).toFixed(2)}deg) rotateX(${(-y * 10).toFixed(2)}deg) translateY(-4px)`;
      });
      a.addEventListener('mouseleave', () => { a.style.transform = ''; });
    });
  }
})();
