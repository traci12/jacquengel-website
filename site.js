// Mobile nav toggle
const toggle = document.querySelector('.nav-toggle');
const nav = document.querySelector('.nav');
const setNav = (open, focusToggle) => {
  nav.classList.toggle('is-open', open);
  toggle.setAttribute('aria-expanded', open);
  toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  toggle.innerHTML = open ? '&times;' : '&#9776;';
  if (focusToggle) toggle.focus();
};
if (toggle && nav) {
  toggle.addEventListener('click', () => setNav(!nav.classList.contains('is-open')));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && nav.classList.contains('is-open')) setNav(false, true);
  });
  document.addEventListener('click', (e) => {
    if (nav.classList.contains('is-open') && !nav.contains(e.target) && !toggle.contains(e.target)) setNav(false);
  });
}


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
    if (scene && !calm) {
      const r = scene.getBoundingClientRect();
      const run = Math.max(r.height - window.innerHeight, window.innerHeight * 0.7);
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
    mark('.mcard');
    mark('.mcat__head');
    mark('.about__text > *');
    const io = new IntersectionObserver((entries) => {
      for (const en of entries) if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    document.querySelectorAll('.reveal, [data-anim]').forEach((el) => io.observe(el));
  } else {
    document.querySelectorAll('[data-anim]').forEach((el) => el.classList.add('is-in'));
  }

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
  const calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let queued = false, lastChip = null;

  // Close the phone menu after picking a section
  links.forEach((a) => a.addEventListener('click', () => { if (nav && toggle) setNav(false); }));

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
    const line = (header?.offsetHeight || 84) + 64 + vh * 0.2;
    for (const s of cats) if (s.getBoundingClientRect().top <= line) cat = s.id;
    if (cat !== lastChip) {
      lastChip = cat;
      chips.forEach((c) => c.classList.toggle('is-active', c.dataset.chip === cat));
      const on = chips.find((c) => c.dataset.chip === cat);
      if (on) on.parentElement.scrollTo({ left: on.offsetLeft - 24, behavior: calm ? 'auto' : 'smooth' });
    }

    // Elements that drift with scroll relative to their place on screen
    if (!calm) for (const el of drift) {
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
    if (btn.classList.contains('is-fallback')) { // second tap: back to normal
      btn.classList.remove('is-fallback'); label.textContent = 'Copy address'; return;
    }
    try {
      await navigator.clipboard.writeText(btn.dataset.copy);
      btn.classList.add('is-done'); label.textContent = 'Address copied!';
      setTimeout(() => { btn.classList.remove('is-done'); label.textContent = 'Copy address'; }, 2500);
    } catch {
      // Clipboard blocked: show the address selected so it can be copied by hand.
      btn.classList.add('is-fallback'); label.textContent = btn.dataset.copy;
      const range = document.createRange(); range.selectNodeContents(label);
      const sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(range);
    }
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
  const front = 'Sample rewards card, front: Rewards Value Card. Flip to see the back.';
  const back = 'Sample rewards card, back: menu QR code, earning rules and a sample barcode. Flip to see the front.';
  const sync = () => {
    const flipped = card.classList.contains('is-flipped');
    card.setAttribute('aria-pressed', flipped);
    card.setAttribute('aria-label', flipped ? back : front);
  };
  sync();
  card.addEventListener('click', () => { tapped = true; card.classList.toggle('is-flipped'); sync(); });
});


// Open now / closed, using the cafe's own time (Philippines, UTC+8). Open daily 8:00am-9:00pm.
document.querySelectorAll('[data-open-status]').forEach((el) => {
  const update = () => {
    const now = new Date(Date.now() + (new Date().getTimezoneOffset() + 480) * 60000);
    const m = now.getHours() * 60 + now.getMinutes();
    const open = m >= 480 && m < 1260;
    const short = el.dataset.openStatus === 'short';
    el.textContent = open ? (short ? 'Open now \u00b7 until 9pm' : 'Open now \u00b7 closes at 9pm')
      : (short ? 'Closed \u00b7 opens 8am' : (m < 480 ? 'Closed now \u00b7 opens at 8am' : 'Closed now \u00b7 opens tomorrow at 8am'));
    el.classList.toggle('is-open', open);
    el.closest('.quickbar__status')?.classList.toggle('is-open', open);
  };
  update();
  setInterval(update, 60000);
});


// Phone quick bar: shows once the opening screen is scrolled past, hides over the Visit section and footer.
(() => {
  const bar = document.querySelector('[data-quickbar]');
  const hero = document.querySelector('[data-scene]');
  const visit = document.getElementById('contact');
  if (!bar || !hero) return;
  let queued = false;
  const render = () => {
    queued = false;
    const past = hero.getBoundingClientRect().bottom < 0;
    const atVisit = visit && visit.getBoundingClientRect().top < window.innerHeight * 0.6;
    bar.classList.toggle('is-shown', past && !atVisit);
  };
  window.addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(render); } }, { passive: true });
  render();
})();
