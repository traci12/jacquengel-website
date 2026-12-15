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


// ---------- Pinned parallax scene & motion ----------
(() => {
  const calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('motion');

  const scene = document.querySelector('[data-scene]');
  const movers = scene ? [...scene.querySelectorAll('[data-x]')] : [];
  const finePointer = window.matchMedia('(pointer: fine)').matches;
  let mx = 0, my = 0, tx = 0, ty = 0, queued = false;
  const ease = (t) => 1 - Math.pow(1 - t, 2);

  const render = () => {
    queued = false;
    if (scene) {
      const r = scene.getBoundingClientRect();
      const run = Math.max(1, r.height - window.innerHeight);
      const p = ease(Math.min(1, Math.max(0, -r.top / run)));
      tx += (mx - tx) * 0.08; ty += (my - ty) * 0.08;
      for (const el of movers) {
        const x = +el.dataset.x * p, y = +el.dataset.y * p;
        const s = 1 + (+el.dataset.s - 1) * p, rot = (+el.dataset.r || 0) * p;
        const d = el.classList.contains('scene__title') ? 6 : el.classList.contains('sc-stain') ? 10 : 28;
        el.style.transform = `translate3d(calc(${x.toFixed(2)}vw + ${(tx * d).toFixed(1)}px), calc(${y.toFixed(2)}vh + ${(ty * d).toFixed(1)}px), 0) scale(${s.toFixed(3)}) rotate(${rot.toFixed(1)}deg)`;
        if (el.hasAttribute('data-fade')) el.style.opacity = Math.max(0, 1 - Math.max(0, p - 0.6) * 2.2).toFixed(3);
      }
      if (Math.abs(mx - tx) > 0.002 || Math.abs(my - ty) > 0.002) request();
    }
  };
  const request = () => { if (!queued) { queued = true; requestAnimationFrame(render); } };
  window.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', request);
  if (finePointer && scene && !calm) {
    window.addEventListener('mousemove', (e) => {
      mx = 0.5 - e.clientX / window.innerWidth;
      my = 0.5 - e.clientY / window.innerHeight;
      request();
    }, { passive: true });
  }
  request();

  // Reveal sections as they scroll into view
  if (!calm) {
    const targets = document.querySelectorAll(
      '.featured__head, .carousel__track li, .card, .menu-section, .page-hero, .about__text, .about__photos img, .contact > *, .map'
    );
    const io = new IntersectionObserver((entries) => {
      for (const en of entries) if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    targets.forEach((el) => {
      const i = el.parentElement ? [...el.parentElement.children].indexOf(el) : 0;
      el.style.setProperty('--d', `${Math.min(i, 8) * 0.06}s`);
      el.classList.add('reveal');
      io.observe(el);
    });
  }

  // Featured tiles tilt toward the pointer
  if (finePointer && !calm) {
    document.querySelectorAll('.carousel__track li a').forEach((a) => {
      a.addEventListener('mousemove', (e) => {
        const b = a.getBoundingClientRect();
        const x = (e.clientX - b.left) / b.width - 0.5, y = (e.clientY - b.top) / b.height - 0.5;
        a.style.transform = `perspective(700px) rotateY(${(x * 12).toFixed(2)}deg) rotateX(${(-y * 12).toFixed(2)}deg) translateY(-6px)`;
      });
      a.addEventListener('mouseleave', () => { a.style.transform = ''; });
    });
  }
})();


// ---------- Featured Menu: pinned horizontal gallery ----------
(() => {
  const gallery = document.querySelector('[data-gallery]');
  if (!gallery) return;
  const track = gallery.querySelector('[data-track]');
  const bar = gallery.querySelector('[data-bar]');
  const cards = [...track.children];
  const phone = window.matchMedia('(max-width: 760px)');
  let queued = false;

  const size = () => {
    // Desktop/tablet: tall section so vertical scrolling drives the sideways slide.
    gallery.style.height = phone.matches ? '' : `${track.scrollWidth - window.innerWidth + window.innerHeight}px`;
    request();
  };
  const render = () => {
    queued = false;
    const vw = window.innerWidth;
    let p;
    if (phone.matches) {
      track.style.transform = '';
      const max = track.scrollWidth - track.clientWidth;
      p = max > 0 ? track.scrollLeft / max : 0;
    } else {
      const r = gallery.getBoundingClientRect();
      const run = Math.max(1, r.height - window.innerHeight);
      p = Math.min(1, Math.max(0, -r.top / run));
      track.style.transform = `translate3d(${(-p * (track.scrollWidth - vw)).toFixed(1)}px, 0, 0)`;
    }
    bar.style.transform = `scaleX(${p.toFixed(4)})`;
    for (const c of cards) {
      const b = c.getBoundingClientRect();
      const d = ((b.left + b.width / 2) - vw / 2) / vw; // -0.5 … 0.5 across the screen
      // Cards fade and shrink toward the screen edges, full and sharp in the middle.
      const far = Math.min(1, Math.abs(d) * 2);
      c.style.opacity = (1 - far * 0.85).toFixed(3);
      c.style.transform = `translate3d(0, ${(far * 30).toFixed(1)}px, 0) scale(${(1 - far * 0.22).toFixed(3)})`;
    }
  };
  const request = () => { if (!queued) { queued = true; requestAnimationFrame(render); } };
  window.addEventListener('scroll', request, { passive: true });
  track.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', size);
  phone.addEventListener?.('change', size);
  window.addEventListener('load', size);
  size();
})();
