"""Generates the JacqueNgel static pages (shared header/footer, menu from data)."""
import sys, html, pathlib, hashlib, datetime
YEAR = datetime.date.today().year

# Short fingerprint of each file: its address changes whenever its content does.
_HERE = pathlib.Path(__file__).resolve().parent
ASSET_V = {n: hashlib.sha1((_HERE / n).read_bytes()).hexdigest()[:10] for n in ("styles.css", "site.js")}
OUT = pathlib.Path(sys.argv[1])

ADDRESS = "Rodriguez St., Centro 6, Claveria, Cagayan"
FB_URL = "https://www.facebook.com/jacquengel"
FB_TEXT = "facebook.com/jacquengel"

MSG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2C6.4 2 2 6.1 2 11.2c0 2.9 1.4 5.5 3.7 7.2V22l3.4-1.9c.9.3 1.9.4 2.9.4 5.6 0 10-4.1 10-9.3S17.6 2 12 2zm1 12.4-2.6-2.7-5 2.7 5.5-5.8 2.6 2.7 4.9-2.7-5.4 5.8z"/></svg>'
CLOCK_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm0 18a8 8 0 1 1 0-16 8 8 0 0 1 0 16zm.5-13H11v6l5.2 3.1.8-1.2-4.5-2.7V7z"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-1.6 19.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.3v7A10 10 0 0 0 12 2z"/></svg>'
PIN_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
CUP_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h13v5a6 6 0 0 1-6 6H10a6 6 0 0 1-6-6V8zm13 1h1.5a2.5 2.5 0 0 1 0 5H17v-2h1.5a.5.5 0 0 0 0-1H17V9zM3 20h16v2H3v-2zM8 2c1 1 1 2 0 3s-1 2 0 3H6.5c-1-1-1-2 0-3s1-2 0-3H8zm4 0c1 1 1 2 0 3s-1 2 0 3h-1.5c-1-1-1-2 0-3s1-2 0-3H12z"/></svg>'

SITE = "https://jacquengel.web.app"
PIN_LAT, PIN_LNG = 18.6108531, 121.0857476
PLACE_URL = "https://maps.google.com/?cid=17739842546133205343"
CLEAN = {"index.html": "/"}

# Business details Google reads for Search and Maps.
BUSINESS_JSON = """{
  "@context": "https://schema.org",
  "@type": "CafeOrCoffeeShop",
  "name": "JacqueNgel",
  "url": "%(site)s/",
  "logo": "%(site)s/assets/logo.png",
  "image": "%(site)s/assets/share.jpg",
  "description": "Café in Claveria, Cagayan serving iced coffee, milk tea lattes, fruit milk, iced tea, fruit soda and comfort food.",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Rodriguez St., Centro 6",
    "addressLocality": "Claveria",
    "addressRegion": "Cagayan",
    "addressCountry": "PH"
  },
  "geo": {"@type": "GeoCoordinates", "latitude": %(lat)s, "longitude": %(lng)s},
  "hasMap": "%(map)s",
  "hasMenu": "%(site)s/menu",
  "servesCuisine": ["Coffee", "Milk tea", "Filipino"],
  "priceRange": "₱30–₱150",
  "currenciesAccepted": "PHP",
  "sameAs": ["https://www.facebook.com/jacquengel"]
}""" % {"site": SITE, "lat": PIN_LAT, "lng": PIN_LNG, "map": PLACE_URL}

PAGES = [("home", "Home"), ("menu", "Menu"), ("about", "About"), ("rewards", "Rewards"), ("contact", "Visit Us")]


def page(filename, title, desc, body):
    nav = "\n".join(
        f'        <a href="#{f}" data-spy="{f}"{" class=\"nav__cta\"" if f == "contact" else ""}{" aria-current=\"true\"" if f == "home" else ""}>{n}</a>' for f, n in PAGES)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{SITE}{CLEAN[filename]}">
  <link rel="icon" type="image/png" sizes="64x64" href="assets/favicon-64.png">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
  <meta name="theme-color" content="#311402">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="JacqueNgel">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{SITE}{CLEAN[filename]}">
  <meta property="og:image" content="{SITE}/assets/share.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="en_PH">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">
{BUSINESS_JSON}
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Kaushan+Script&family=Roboto:wght@400;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="styles.css?v={ASSET_V['styles.css']}">
</head>
<body>
  <div class="scroll-progress" aria-hidden="true"><span data-progress></span></div>
  <header class="site-header">
    <div class="wrap site-header__inner">
      <a class="brand" href="#home">
        <img src="assets/logo.webp" alt="">
        <span>JACQUENGEL</span>
      </a>
      <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="site-nav">&#9776;</button>
      <nav class="nav" id="site-nav" aria-label="Main">
{nav}
      </nav>
    </div>
  </header>

  <main>
{body}
  </main>

  <footer class="site-footer">
    <div class="wrap foot">
      <div class="foot__brand">
        <a class="brand" href="#home"><img src="assets/logo.webp" alt=""><span>JACQUENGEL</span></a>
        <p>Iced lattes, milk tea, fruit sodas and comfort food in Claveria, Cagayan.</p>
        <a class="foot__social" href="{FB_URL}" target="_blank" rel="noopener">{FB_SVG}{FB_TEXT}</a>
      </div>
      <nav class="foot__col" aria-label="Footer">
        <h2>Explore</h2>
        <a href="#menu">Menu</a>
        <a href="#about">About us</a>
        <a href="#rewards">Rewards card</a>
        <a href="#contact">Visit us</a>
      </nav>
      <div class="foot__col">
        <h2>Visit</h2>
        <p>{PIN_SVG}<span>Rodriguez St., Centro 6,<br>Claveria, Cagayan</span></p>
        <a href="https://www.google.com/maps/dir/?api=1&amp;destination=JacqueNgel%2C%20Rodriguez%20Street%2C%20Claveria%2C%20Cagayan&amp;travelmode=driving" target="_blank" rel="noopener" data-directions>Get directions &rarr;</a>
        <a href="https://m.me/jacquengel" target="_blank" rel="noopener">Message us on Messenger &rarr;</a>
      </div>
    </div>
    <div class="foot__bar"><div class="wrap">&copy; {YEAR} JacqueNgel. All rights reserved.</div></div>
  </footer>
  <script src="site.js?v={ASSET_V['site.js']}"></script>
</body>
</html>
"""


# ---------------- Menu data (from "JacqueNgel full menu" board) ----------------
# item: (name, description, photo or None, [(size, price), ...])
O16 = "16 oz"
MENU_LEFT = [
    ("classic", "Iced Coffee", [
        ("Iced Café Latte", "Smooth coffee over chilled milk and ice — simple, refreshing, and balanced.", "iced-cafe-latte", [(O16, 70)]),
        ("Iced Vanilla Latte", "Fragrant vanilla syrup blended with coffee and milk for a light, mellow flavor.", "iced-vanilla-latte", [(O16, 80)]),
        ("Iced Caramel Latte", "Sweet caramel mixed with coffee and creamy milk for a comforting treat.", "iced-caramel-latte", [(O16, 80)]),
        ("Iced Hazelnut Latte", "Nutty aroma and rich coffee combined for a smooth, toasty finish.", "iced-hazelnut-latte", [(O16, 80)]),
        ("Iced Mocha Latte", "Coffee with chocolate and milk — a cool, chocolatey delight.", "iced-mocha-latte", [(O16, 80)]),
        ("Iced Butterscotch Latte", "Butterscotch syrup with coffee and milk — caramelized and cozy.", "iced-butterscotch-latte", [(O16, 80)]),
    ]),
    ("milk-tea-latte", "Milk Tea Latte", [
        ("Matcha Latte", "Earthy Japanese matcha whisked with fresh milk — rich, creamy, and calming in every sip.", "matcha-latte", [(O16, 70)]),
        ("Thai Latte", "Authentic Thai black tea brewed to perfection, sweetened and blended with creamy milk for that signature orange glow.", "thai-latte", [(O16, 70)]),
        ("Strawberry Matcha Latte", "Layers of sweet strawberry puree, fresh milk, and earthy matcha — a beautiful mix of fruit and tea in one cup.", "strawberry-matcha-latte", [(O16, 80)]),
        ("Mango Thai Latte", "A tropical twist on Thai tea — smooth caramel tea flavor meets sweet, sunny mango for a refreshing fusion.", "mango-thai-latte", [(O16, 80)]),
    ]),
    ("fruit-milk", "Fruit Milk", [
        ("Strawberry Milk", "Sweet and refreshing — made with fresh strawberry puree blended in creamy milk.", "strawberry-milk", [(O16, 70)]),
        ("Blueberry Milk", "Smooth and slightly tangy — rich blueberry flavor swirled in chilled milk for a cool, fruity treat.", "blueberry-milk", [(O16, 70)]),
        ("Mango Milk", "Tropical goodness in a glass — ripe mango blended with milk for a creamy, sunshine-sweet drink.", "mango-milk", [(O16, 70)]),
    ]),
    ("iced-tea", "Iced Tea", [
        ("Classic Iced Tea", "Freshly brewed black tea, lightly sweetened and poured over ice — crisp, cool, and refreshing.", "classic-iced-tea", [(O16, 50)]),
        ("Iced Milk Tea", "Smooth black tea blended with creamy milk and a touch of sweetness for a rich, mellow sip.", "iced-milk-tea", [(O16, 55)]),
        ("Honey Calamansi Iced Tea", "Black tea with freshly squeezed calamansi and real honey — tangy, naturally sweet, and thirst-quenching.", "honey-calamansi-iced-tea", [(O16, 60)]),
    ]),
]
SML = lambda s, m, l: [("Small", s), ("Medium", m), ("Large", l)]
SODA = [("8 oz", 40), (O16, 70)]
MENU_RIGHT = [
    ("fruit-soda", "Fruit Soda", [
        ("Strawberry Soda", "Fizzy soda swirled with sweet strawberry flavor.", "strawberry-soda", SODA),
        ("Blueberry Soda", "Fizzy soda swirled with tangy blueberry flavor.", "blueberry-soda", SODA),
        ("Mango Soda", "Fizzy soda swirled with tropical mango flavor.", "mango-soda", SODA),
    ]),
    ("main-dish", "Main Dish", [
        ("Fried Chicken with Rice", "Crispy fried chicken with a cup of plain rice and ketchup or mustard sauce.", "fried-chicken-rice", [("", 100)]),
        ("Fried Chicken & Salad", "Crispy fried chicken with a fresh fruit and veggie salad and ketchup or mustard sauce.", "fried-chicken-salad", [("", 150)]),
        ("Fried Porkchop with Rice", "Crispy fried porkchop with a cup of plain rice and ketchup or mustard sauce.", "fried-porkchop-rice", [("", 100)]),
        ("Fried Porkchop & Salad", "Crispy fried porkchop with a fresh fruit and veggie salad and ketchup or mustard sauce.", "fried-porkchop-salad", [("", 150)]),
    ]),
    ("nachos", "Nachos", [
        ("Nachos Overload", "Crunchy nachos with savory pork, cucumber and tomatoes, plus garlic or cheese sauce.", "nachos-overload", SML(75, 100, 120)),
    ]),
    ("french-fries", "French Fries", [
        ("Regular Fries", "Crispy golden fries in your choice of cheese, sour cream or barbeque flavor.", "fries-regular", SML(30, 50, 75)),
        ("Fries Overload", "Golden fries with savory pork, cucumber and tomatoes, plus garlic or cheese sauce.", "fries-overload", SML(75, 100, 120)),
    ]),
    ("cookies", "Cookies", [
        ("Chocolate Cookies", "A classic cookie loaded with chocolate chips in every bite.", "chocolate-cookies", [("", 35)]),
        ("Rolled Oat Cookies", "Hearty rolled oats with walnuts and chocolate chips, chewy, nutty and sweet.", "rolled-oat-cookies", [("", 40)]),
    ]),
    ("cupcakes", "Cupcakes", [
        ("Banana Carrot Cupcake", "Soft banana carrot cupcake topped with chocolate chips and walnuts.", "banana-carrot-cupcake", [("", 40)]),
    ]),
    ("per-serving", "Pasta &amp; Pudding", [
        ("Bread Pudding", "Soft, rich bread pudding topped with glazed fruits and walnuts.", "bread-pudding", [("", 60)]),
        ("Lasagna", "Layers of pasta with savory meat, mushrooms and carrots in a hearty sauce.", "lasagna", [("", 150)]),
    ]),
]

# Featured Menu tiles = the menu's section headers. (id, name, image, is_illustration)
FEATURED = [
    ("classic", "Classic", "menu/iced-caramel-latte.jpg", False),
    ("milk-tea-latte", "Milk Tea Latte", "menu/thai-latte.jpg", False),
    ("fruit-milk", "Fruit Milk", "menu/strawberry-milk.jpg", False),
    ("iced-tea", "Iced Tea", "menu/classic-iced-tea.jpg", False),
    ("fruit-soda", "Fruit Soda", "menu/strawberry-soda.jpg", False),
    ("main-dish", "Main Dish", "menu/fried-chicken-rice.jpg", False),
    ("nachos", "Nachos", "menu/nachos-overload.jpg", False),
    ("french-fries", "French Fries", "menu/fries-regular.jpg", False),
    ("cookies", "Cookies", "menu/chocolate-cookies.jpg", False),
    ("cupcakes", "Cupcakes", "menu/banana-carrot-cupcake.jpg", False),
    ("per-serving", "Per Serving", "menu/lasagna.jpg", False),
]

e = html.escape


def render_item(name, desc, photo, prices):
    if photo:
        img = f'<div class="item__img"><img src="assets/menu/{photo}.jpg" alt="{e(name)}" loading="lazy"></div>'
    else:
        img = '<div class="item__img item__img--none"><img src="assets/cup-iced.webp" alt="" loading="lazy"></div>'
    rows = "".join(f'<span class="size">{e(s)}</span><span class="price">&#8369;{p}</span>' for s, p in prices)
    single = len(prices) == 1 and not prices[0][0]
    return f"""            <li class="item{' item--single' if single else ''}">
              {img}
              <div><h3>{e(name)}</h3><p>{e(desc)}</p></div>
              <div class="prices">{rows}</div>
            </li>"""


def render_card(name, desc, photo, prices):
    if photo:
        img = f'<img src="assets/menu/{photo}.jpg" alt="{e(name)}" loading="lazy">'
        cls = "mcard__img"
    else:
        img = '<img src="assets/cup-iced.webp" alt="" loading="lazy">'
        cls = "mcard__img mcard__img--none"
    tags = "".join(
        f'<span class="mcard__price">{"<small>" + e(sz) + "</small>" if sz else ""}&#8369;{p}</span>' for sz, p in prices)
    return f"""            <li class="mcard">
              <div class="{cls}">{img}</div>
              <div class="mcard__body">
                <h4>{e(name)}</h4>
                <p>{e(desc)}</p>
                <div class="mcard__prices">{tags}</div>
              </div>
            </li>"""


# Five groups for the menu (chip label, heading, categories in order).
GROUPS = [
    ("coffee", "Coffee", "Iced Coffee", ["classic"]),
    ("milk-tea", "Milk Tea", "Milk Tea &amp; Fruit Milk", ["milk-tea-latte", "fruit-milk"]),
    ("tea-soda", "Tea &amp; Soda", "Iced Tea &amp; Soda", ["iced-tea", "fruit-soda"]),
    ("meals", "Meals", "Meals &amp; Snacks", ["main-dish", "nachos", "french-fries"]),
    ("sweets", "Sweets", "Sweets &amp; Pasta", ["cookies", "cupcakes", "per-serving"]),
]


def render_menu():
    cats = {sid: (title, items) for col in (MENU_LEFT, MENU_RIGHT) for sid, title, items in col}
    assert sorted(c for g in GROUPS for c in g[3]) == sorted(cats)
    out = []
    for gid, _chip, heading, sids in GROUPS:
        items_all = [it for sid in sids for it in cats[sid][1]]
        lo = min(p for it in items_all for _, p in it[3])
        n = len(items_all)
        subs = []
        for sid in sids:
            title, items = cats[sid]
            cards = "\n".join(render_card(*it) for it in items)
            label = "" if len(sids) == 1 else f'\n          <h4 class="mcat__sub">{e(title)}</h4>'
            subs.append(f"""        <div class="mcat__part" id="{sid}">{label}
          <ul class="mcat__grid">
{cards}
          </ul>
        </div>""")
        out.append(f"""      <section class="mcat" id="{gid}" aria-labelledby="{gid}-h">
        <header class="mcat__head">
          <h3 class="script-title" id="{gid}-h">{heading}</h3>
          <span class="mcat__meta">{n} item{"s" if n != 1 else ""} &middot; from &#8369;{lo}</span>
        </header>
{chr(10).join(subs)}
      </section>""")
    return "\n".join(out)


# ---------------- Pages ----------------
ITEM_COUNT = sum(len(items) for col in (MENU_LEFT, MENU_RIGHT) for _, _, items in col)
MIN_PRICE = {sid: min(pr for it in items for _, pr in it[3]) for col in (MENU_LEFT, MENU_RIGHT) for sid, _, items in col}
PICKS = ["iced-caramel-latte", "mango-thai-latte", "honey-calamansi-iced-tea", "strawberry-milk", "nachos-overload"]  # by photo slug
_ALL = {it[2]: (sid, title, it) for col in (MENU_LEFT, MENU_RIGHT) for sid, title, items in col for it in items if it[2]}
def render_pick(name):
    sid, cat, (nm, desc, photo, prices) = _ALL[name]
    lo = min(p for _, p in prices)
    return f"""          <li class="pick"><a href="#{sid}">
            <span class="pick__img"><img src="assets/menu/{photo}.jpg" alt="" loading="lazy"></span>
            <span class="pick__cat">{e(cat)}</span>
            <span class="pick__name">{e(nm)}</span>
            <span class="pick__price">&#8369;{lo}</span>
          </a></li>"""
featured_tiles = "\n".join(render_pick(n) for n in PICKS)

home = f"""    <section class="scene" id="home" data-scene>
      <div class="scene__sticky">
        <img class="sc-stain sc-stain--a" src="assets/stains.webp" alt="" aria-hidden="true" data-x="-7" data-y="-9" data-s="1.5" data-r="-20">
        <img class="sc-stain sc-stain--b" src="assets/stains.webp" alt="" aria-hidden="true" data-x="8" data-y="10" data-s="1.6" data-r="30">
        <div class="scene__title" data-x="0" data-y="-14" data-s="0.86" data-fade>
          <img class="hero__logo" src="assets/logo.webp" alt="JacqueNgel logo">
          <h1>Iced Lattes &amp; Comfort Food</h1>
          <p>Iced lattes, Thai and matcha milk tea, honey calamansi iced tea and fizzy fruit sodas &mdash; plus fried chicken, nachos and lasagna, made fresh in Claveria.</p>
          <div class="hero__actions">
            <a class="btn btn--lg" href="#menu">See the Menu</a>
            <a class="btn btn--ghost" href="https://www.google.com/maps/dir/?api=1&amp;destination=JacqueNgel%2C%20Rodriguez%20Street%2C%20Claveria%2C%20Cagayan&amp;travelmode=driving" target="_blank" rel="noopener" data-directions>Get Directions</a>
          </div>
          <ul class="hero__facts" aria-label="Quick facts">
            <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg><a href="#contact">Rodriguez St., Claveria</a></li>
            <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19h16v2H4zM18 3H6v10a4 4 0 0 0 4 4h4a4 4 0 0 0 4-4v-1h1a3 3 0 0 0 0-6h-1V3zm0 5h1a1 1 0 0 1 0 2h-1V8z"/></svg><a href="#menu">Drinks from &#8369;40</a></li>
            <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6H4a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2zm0 10H4v-4h16v4zm0-6H4V8h16v2z"/></svg><a href="#rewards">Earn rewards points</a></li>
          </ul>
        </div>
        <div class="sc-layer" aria-hidden="true">
        <img class="sc-cup sc-cup--hot" src="assets/cup-hot.webp" alt="" data-x="-15" data-y="6" data-s="1.45" data-r="-12">
        <img class="sc-cup sc-cup--iced" src="assets/cup-iced.webp" alt="" data-x="15" data-y="-4" data-s="1.5" data-r="12">
        <img class="sc-photo sc-p1" src="assets/menu/iced-hazelnut-latte.jpg" alt="" data-x="-23" data-y="-20" data-s="1.7" data-r="-24">
        <img class="sc-photo sc-p2" src="assets/menu/mango-milk.jpg" alt="" data-x="22" data-y="-22" data-s="1.6" data-r="22">
        <img class="sc-photo sc-p3" src="assets/menu/fries-regular.jpg" alt="" data-x="-25" data-y="19" data-s="1.8" data-r="18">
        <img class="sc-photo sc-p4" src="assets/menu/fried-chicken-rice.jpg" alt="" data-x="24" data-y="20" data-s="1.7" data-r="-20">
        <img class="sc-photo sc-p5" src="assets/menu/matcha-latte.jpg" alt="" data-x="-7" data-y="-30" data-s="1.4" data-r="-10">
        <img class="sc-photo sc-p6" src="assets/menu/chocolate-cookies.jpg" alt="" data-x="8" data-y="31" data-s="1.5" data-r="14">
        </div>
        <a class="hero__scroll" href="#featured-title" aria-label="Scroll to the featured menu"><span></span></a>
      </div>
    </section>

    <section class="picks" aria-labelledby="featured-title">
      <div class="wrap">
        <div class="picks__head">
          <h2 id="featured-title">Try these first</h2>
          <a class="picks__all" href="#menu">Full menu &rarr;</a>
        </div>
        <ul class="picks__row">
{featured_tiles}
        </ul>
      </div>
    </section>"""

menu = f"""    <section class="sec sec--menu" id="menu">
    <header class="sec-hero">
      <span class="sec-hero__word" aria-hidden="true" data-px="-0.25">Menu</span>
      <img class="sec-hero__stain" src="assets/stains.webp" alt="" aria-hidden="true" data-py="0.18">
      <div class="wrap">
        <h2 class="script-title" data-anim="up">Our Menu</h2>
        <p class="sec-hero__sub" data-anim="up">All prices in Philippine pesos.</p>
      </div>
    </header>
    <nav class="menu-chips" aria-label="Menu sections">
      <div class="wrap menu-chips__row" data-chips>
{{CHIPS}}
      </div>
    </nav>
    <div class="wrap menu-cats">
{render_menu()}
    </div>
    </section>"""

about = f"""    <section class="sec sec--about" id="about">
    <header class="sec-hero">
      <div class="wrap">
        <h2 class="script-title" data-anim="up">About Us</h2>
        
      </div>
    </header>
    <div class="wrap bento">
      <div class="bento__story" data-anim="up">
        <p class="bento__lead">A cozy neighborhood caf&eacute; on Rodriguez St., Centro 6, Claveria &mdash; for a cold latte or a hearty meal with friends and family.</p>
        <p>Our drinks are made to order: iced coffee lattes, matcha and Thai milk tea, creamy fruit milks, fizzy fruit sodas and classic brewed iced teas. Hungry? We've got crispy fried chicken and porkchop meals, loaded nachos and fries, lasagna, and homemade-style cookies, cupcakes and bread pudding.</p>
        <p>Whether you're grabbing a quick drink or staying a while, we'd love to have you. Come say hi!</p>
        <a class="btn" href="#menu">See the Menu</a>
      </div>
      <figure class="bento__tile bento__photo" data-anim="up"><img src="assets/menu/iced-mocha-latte.jpg" alt="Iced mocha latte"><figcaption>Iced lattes</figcaption></figure>
      <div class="bento__tile bento__stat" data-anim="up" style="--d:.06s"><strong>{ITEM_COUNT}</strong><span>drinks, meals &amp; treats on the menu</span></div>
      <figure class="bento__tile bento__photo" data-anim="up" style="--d:.1s"><img src="assets/menu/fried-porkchop-salad.jpg" alt="Fried porkchop and salad"><figcaption>Hearty meals</figcaption></figure>
      <div class="bento__tile bento__stat bento__stat--dark" data-anim="up" style="--d:.14s"><span>Drinks from</span><strong>&#8369;40</strong></div>
      <figure class="bento__tile bento__photo" data-anim="up" style="--d:.18s"><img src="assets/menu/rolled-oat-cookies.jpg" alt="Rolled oat cookies"><figcaption>Sweet treats</figcaption></figure>
      <figure class="bento__tile bento__photo" data-anim="up" style="--d:.22s"><img src="assets/menu/strawberry-matcha-latte.jpg" alt="Strawberry matcha latte"><figcaption>Milk tea lattes</figcaption></figure>
      <figure class="bento__tile bento__photo" data-anim="up" style="--d:.26s"><img src="assets/menu/blueberry-milk.jpg" alt="Blueberry milk"><figcaption>Fruit milks</figcaption></figure>
      <figure class="bento__tile bento__photo" data-anim="up" style="--d:.3s"><img src="assets/menu/banana-carrot-cupcake.jpg" alt="Banana carrot cupcake"><figcaption>Cupcakes</figcaption></figure>
    </div>
    </section>"""

PIN = "18.6108531,121.0857476"  # JacqueNgel pin on Google Maps
PLACE_CID = "17739842546133205343"  # Google Maps place id (cid) for JacqueNgel
rewards = """    <section class="sec sec--rewards" id="rewards">
    <header class="sec-hero">
      <div class="wrap">
        <h2 class="script-title" data-anim="up">JacqueNgel Rewards</h2>
        <p class="sec-hero__sub" data-anim="up">Every order brings you closer to your next treat. Collect points with your Rewards Value Card and use them like cash on your next visit.</p>
      </div>
    </header>
    <div class="wrap rewards">
      <div class="rewards__card" data-anim="zoom">
        <button class="flip" type="button" data-flip aria-label="Flip the sample card to see the other side">
          <span class="flip__inner">
            <img class="flip__face flip__front" src="assets/rewards/sample-card-front.webp" width="694" height="454" alt="Front of the JacqueNgel Rewards Value Card">
            <img class="flip__face flip__back" src="assets/rewards/sample-card-back.webp" width="694" height="454" alt="Back of the JacqueNgel Rewards Value Card with menu QR code, earning rules and barcode">
          </span>
        </button>
        <p class="rewards__badge">Sample card &middot; tap to flip</p>
        <p class="rewards__note">This is a <strong>sample</strong> of our Rewards Value Card. Its barcode is not a working card. Get your own card at the counter.</p>
      </div>

      <div class="rewards__info">
        <ol class="steps">
          <li data-anim="up"><span class="steps__n">1</span><div><h3>Get your card</h3><p>Ask our cashier for a JacqueNgel Rewards Value Card. Each card has its own barcode and code starting with <strong>JN</strong>.</p></div></li>
          <li data-anim="up" style="--d:.08s"><span class="steps__n">2</span><div><h3>Earn as you order</h3><p>Show your card every time you order. You earn <strong>1 point for every &#8369;100</strong> you pay. Extra pesos carry over, so &#8369;150 today and &#8369;50 next time still adds up to another point.</p></div></li>
          <li data-anim="up" style="--d:.16s"><span class="steps__n">3</span><div><h3>Spend like cash</h3><p>Each point is worth <strong>&#8369;1 off</strong>. Tell the cashier how many points to use and they come straight off your bill.</p></div></li>
        </ol>
        <div class="rewards__facts" data-anim="up">
          <div><strong>70 points</strong><span>= a free Iced Caf&eacute; Latte</span></div>
          <div><strong>&#8369;100</strong><span>spent = 1 point</span></div>
          <div><strong>No sign-up</strong><span>just ask at the counter</span></div>
        </div>
        <details class="faq" data-anim="up">
          <summary>How do I check my points?</summary>
          <p>Hand your card to the cashier. They scan the barcode and tell you your balance before you pay.</p>
        </details>
        <details class="faq" data-anim="up">
          <summary>What if I lose my card?</summary>
          <p>Points stay on the card, so keep it safe like cash. Cards are non-transferable and remain the property of JacqueNgel.</p>
        </details>
        <details class="faq" data-anim="up">
          <summary>What's the QR code on the back for?</summary>
          <p>Scan it with your phone camera to open our menu at jacquengel.web.app.</p>
        </details>
      </div>
    </div>
    </section>"""

contact = f"""    <section class="sec sec--contact" id="contact">
    <header class="sec-hero">
      <div class="wrap">
        <h2 class="script-title" data-anim="up">Visit Us</h2>
        <p class="sec-hero__sub" data-anim="up">Drop by for a drink or a meal, or message us on Facebook.</p>
      </div>
    </header>
    <div class="wrap visit">
      <div class="visit__map" data-anim="zoom">
        <iframe title="Map showing JacqueNgel on Rodriguez St., Centro 6, Claveria, Cagayan" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
          src="https://maps.google.com/maps?q=JacqueNgel&amp;ll={PIN}&amp;z=17&amp;output=embed"></iframe>
        <div class="visit__panel" data-anim="left">
          <div class="visit__brand">
            <img src="assets/logo.webp" alt="" width="56" height="56">
            <div>
              <h3>JacqueNgel</h3>
              <p>Café &middot; Claveria, Cagayan</p>
            </div>
          </div>
          <p class="visit__addr">{PIN_SVG}<span>Rodriguez St., Centro 6,<br>Claveria, Cagayan</span></p>
          <p class="visit__addr visit__hours">{CLOCK_SVG}<span>Opening hours: <a href="https://m.me/jacquengel" target="_blank" rel="noopener">message us</a></span></p>
          <div class="visit__actions">
            <a class="btn" href="https://www.google.com/maps/dir/?api=1&amp;destination=JacqueNgel%2C%20Rodriguez%20Street%2C%20Claveria%2C%20Cagayan&amp;travelmode=driving" target="_blank" rel="noopener" data-directions>Get directions</a>
          </div>
          <button class="visit__copy" type="button" data-copy="JacqueNgel, Rodriguez St., Centro 6, Claveria, Cagayan">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3h9a2 2 0 0 1 2 2v11h-2V5H8V3zm-3 4h9a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2zm0 2v11h9V9H5z"/></svg>
            <span data-copy-label>Copy address</span>
          </button>
        </div>
      </div>

      <div class="visit__cards">
        <a class="vcard" href="https://m.me/jacquengel" target="_blank" rel="noopener" data-anim="up">
          <span class="vcard__icon">{MSG_SVG}</span>
          <span><strong>Message us</strong><small>Ask about today&rsquo;s hours, orders and new drinks on Messenger.</small></span>
          <span class="vcard__go" aria-hidden="true">&rarr;</span>
        </a>
        <a class="vcard" href="{FB_URL}" target="_blank" rel="noopener" data-anim="up" style="--d:.08s">
          <span class="vcard__icon">{FB_SVG}</span>
          <span><strong>Follow our page</strong><small>{FB_TEXT}</small></span>
          <span class="vcard__go" aria-hidden="true">&rarr;</span>
        </a>
      </div>
    </div>
    </section>"""

CHIPS = "\n".join(f'        <a class="chip" href="#{gid}" data-chip="{gid}">{chip}</a>' for gid, chip, _, _ in GROUPS)
menu = menu.replace("{CHIPS}", CHIPS)
body = home + "\n\n" + menu + "\n\n" + about + "\n\n" + rewards + "\n\n" + contact
(OUT / "index.html").write_text(page("index.html", "JacqueNgel — Café in Claveria, Cagayan",
    "JacqueNgel café in Claveria, Cagayan: iced coffee, milk tea lattes, fruit drinks, meals and treats. See the menu and find us.", body), encoding="utf-8")
from PIL import Image as _Image
import re as _re
_dims = {}
def _with_size(m):
    tag, src = m.group(0), m.group(1)
    if " width=" in tag or src.startswith("http"):
        return tag
    if src not in _dims:
        try:
            with _Image.open(OUT / src) as im:
                _dims[src] = im.size
        except OSError:
            _dims[src] = None
    if not _dims[src]:
        return tag
    w, h = _dims[src]
    return tag.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
_idx = OUT / "index.html"
_idx.write_text(_re.sub(r'<img [^>]*?src="([^"]+)"[^>]*>', _with_size, _idx.read_text(encoding="utf-8")), encoding="utf-8")
print("wrote index.html")

# Share links with their own preview picture. Facebook and Messenger ignore
# "#rewards" in a link, so /rewards etc. carry their own title and image,
# then send visitors on to that section of the page.
SHARE = {
    "menu": ("Our Menu — JacqueNgel", "Iced lattes, milk tea, fruit sodas, hearty meals and sweet treats at JacqueNgel in Claveria, Cagayan."),
    "about": ("About JacqueNgel — Café in Claveria, Cagayan", "A cozy neighborhood café on Rodriguez St., Centro 6, Claveria, Cagayan for cold lattes and hearty meals."),
    "rewards": ("JacqueNgel Rewards — Earn points on every order", "Earn 1 point for every ₱100 you spend. Each point is ₱1 off your next order. Get your card at the counter."),
    "contact": ("Visit JacqueNgel — Rodriguez St., Claveria, Cagayan", "Find JacqueNgel on Rodriguez St., Centro 6, Claveria, Cagayan. Get directions or message us on Facebook."),
}
for sid, (t, d) in SHARE.items():
    (OUT / f"{sid}.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(t)}</title>
  <meta name="description" content="{e(d)}">
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="{SITE}/">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="JacqueNgel">
  <meta property="og:title" content="{e(t)}">
  <meta property="og:description" content="{e(d)}">
  <meta property="og:url" content="{SITE}/{sid}">
  <meta property="og:image" content="{SITE}/assets/share/{sid}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="en_PH">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#311402">
  <link rel="icon" type="image/png" sizes="64x64" href="assets/favicon-64.png">
  <script>location.replace('/#{sid}')</script>
</head>
<body style="background:#311402;color:#fff;font-family:sans-serif;text-align:center;padding:3rem">
  <p><a href="/#{sid}" style="color:#f3d19c">Continue to {e(t)}</a></p>
</body>
</html>
""", encoding="utf-8")
print("wrote share pages:", ", ".join(SHARE))
