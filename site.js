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

  // Reveal elements as they scroll into view
  if (!calm) {
    const mark = (sel, cls) => document.querySelectorAll(sel).forEach((el) => {
      const i = el.parentElement ? [...el.parentElement.children].indexOf(el) : 0;
      el.style.setProperty('--d', `${Math.min(i, 8) * 0.07}s`);
      el.classList.add('reveal');
      if (cls) el.classList.add(cls);
    });
    mark('.menu-col:first-of-type .item', 'reveal--left');
    mark('.menu-col:last-of-type .item', 'reveal--right');
    mark('.menu-section .script-title');
    mark('.about__text > *');
    const io = new IntersectionObserver((entries) => {
      for (const en of entries) if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    document.querySelectorAll('.reveal, [data-anim]').forEach((el) => io.observe(el));
  } else {
    document.querySelectorAll('[data-anim]').forEach((el) => el.classList.add('is-in'));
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


// ---------- One page: progress bar, active section, section parallax ----------
(() => {
  const bar = document.querySelector('[data-progress]');
  const header = document.querySelector('.site-header');
  const links = [...document.querySelectorAll('[data-spy]')];
  const sections = links.map((a) => document.getElementById(a.dataset.spy)).filter(Boolean);
  const chips = [...document.querySelectorAll('[data-chip]')];
  const cats = chips.map((c) => document.getElementById(c.dataset.chip)).filter(Boolean);
  const drift = [...document.querySelectorAll('[data-py], [data-px]')];
  const nav = document.querySelector('.nav');
  const toggle = document.querySelector('.nav-toggle');
  let queued = false, lastChip = null;

  // Close the phone menu after picking a section
  links.forEach((a) => a.addEventListener('click', () => {
    nav?.classList.remove('is-open'); toggle?.setAttribute('aria-expanded', 'false');
  }));

  const render = () => {
    queued = false;
    const y = window.scrollY, vh = window.innerHeight;
    const max = document.documentElement.scrollHeight - vh;
    if (bar) bar.style.transform = `scaleX(${max > 0 ? (y / max).toFixed(4) : 0})`;
    header?.classList.toggle('is-scrolled', y > 10);

    // Which section is in view
    let current = sections[0]?.id;
    for (const s of sections) if (s.getBoundingClientRect().top <= vh * 0.35) current = s.id;
    links.forEach((a) => a.dataset.spy === current ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));

    // Which menu category is in view
    let cat = null;
    for (const s of cats) if (s.getBoundingClientRect().top <= 180) cat = s.id;
    if (cat !== lastChip) {
      lastChip = cat;
      chips.forEach((c) => c.classList.toggle('is-active', c.dataset.chip === cat));
      const on = chips.find((c) => c.dataset.chip === cat);
      if (on) on.parentElement.scrollTo({ left: on.offsetLeft - 24, behavior: 'smooth' });
    }

    // Elements that drift with scroll relative to their place on screen
    for (const el of drift) {
      const r = el.parentElement.getBoundingClientRect();
      const off = (r.top + r.height / 2) - vh / 2;
      const py = parseFloat(el.dataset.py) || 0, px = parseFloat(el.dataset.px) || 0;
      el.style.transform = `translate3d(${(off * px).toFixed(1)}px, ${(off * py).toFixed(1)}px, 0)`;
    }
  };
  const request = () => { if (!queued) { queued = true; requestAnimationFrame(render); } };
  const measure = () => {
    if (header) document.documentElement.style.setProperty('--hh', `${header.offsetHeight}px`);
    request();
  };
  window.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', measure);
  measure();
})();


// Copy the address
document.querySelectorAll('[data-copy]').forEach((btn) => {
  btn.addEventListener('click', async () => {
    const label = btn.querySelector('[data-copy-label]');
    try {
      await navigator.clipboard.writeText(btn.dataset.copy);
      btn.classList.add('is-done'); label.textContent = 'Address copied!';
    } catch {
      label.textContent = btn.dataset.copy;
    }
    setTimeout(() => { btn.classList.remove('is-done'); label.textContent = 'Copy address'; }, 2500);
  });
});


// Get directions: route from the visitor's current location to JacqueNgel.
// The location prompt is asked here, on this page, so the visitor can see and
// answer it. (Opening a blank tab first hid the prompt behind that tab, and the
// blank tab then waited forever.)
document.querySelectorAll('[data-directions]').forEach((link) => {
  const base = link.href;
  const label = link.textContent;
  let busy = false;
  link.addEventListener('click', (e) => {
    if (link.dataset.ready || !navigator.geolocation) return; // plain link: open Google Maps
    e.preventDefault();
    if (busy) return;
    busy = true;
    link.textContent = 'Finding your location…';
    let done = false;
    const finish = (url, found) => {
      if (done) return;
      done = true;
      busy = false;
      link.href = url;
      const tab = window.open(url, '_blank');
      if (tab) {
        tab.opener = null; // Google Maps can't reach back into this page
        link.textContent = label;
        link.href = base;
      } else {
        // The browser blocked the new tab (the wait was too long): one more tap opens it.
        link.dataset.ready = '1';
        link.textContent = found ? 'Open route in Google Maps' : 'Open Google Maps';
        link.addEventListener('click', () => {
          setTimeout(() => { delete link.dataset.ready; link.textContent = label; link.href = base; }, 500);
        }, { once: true });
      }
    };
    // If the visitor never answers the prompt, don't leave them waiting.
    const giveUp = setTimeout(() => finish(base, false), 15000);
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        clearTimeout(giveUp);
        finish(`${base}&origin=${pos.coords.latitude.toFixed(6)},${pos.coords.longitude.toFixed(6)}`, true);
      },
      () => { clearTimeout(giveUp); finish(base, false); }, // refused or unavailable: Google asks for a start
      { enableHighAccuracy: false, timeout: 10000, maximumAge: 300000 },
    );
  });
});


// Flip the sample rewards card: tap shows the back, tap again shows the front.
document.querySelectorAll('[data-flip]').forEach((card) => {
  let tapped = false;
  card.addEventListener('click', () => { tapped = true; card.classList.toggle('is-flipped'); });
  // A one-time hint flip when first seen, skipped once the visitor taps.
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const io = new IntersectionObserver(([en]) => {
    if (!en.isIntersecting) return;
    io.disconnect();
    setTimeout(() => {
      if (tapped) return;
      card.classList.add('is-flipped');
      setTimeout(() => { if (!tapped) card.classList.remove('is-flipped'); }, 1800);
    }, 900);
  }, { threshold: 0.6 });
  io.observe(card);
});
