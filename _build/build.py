"""Generates index.html and the case pages from shared templates.

Run from the repo root:  python3 _build/build.py
"""
from pathlib import Path
import hashlib
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
SITE = "https://alextritecky.github.io/submarine_portfolio/"
MAIL = "mailto:project@submarineagency.com.ua?subject=%D0%9A%D0%BE%D0%BD%D1%81%D1%83%D0%BB%D1%8C%D1%82%D0%B0%D1%86%D1%96%D1%8F"
LENIS = "https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"

SIZES_FULL = "(min-width: 1440px) 1280px, calc(100vw - 2 * var(--gutter, 20px))"
SIZES_CARD3 = "(min-width: 1100px) 410px, (min-width: 700px) 50vw, 100vw"
SIZES_CARD2 = "(min-width: 1440px) 630px, (min-width: 700px) 50vw, 100vw"


def ver(path):
    """Short content hash so browsers fetch the new file after each deploy."""
    return hashlib.md5((ROOT / path).read_bytes()).hexdigest()[:8]


def dims(name):
    w, h = Image.open(IMG / f"{name}.webp").size
    return f'width="{w}" height="{h}"'


def img(name, alt="", sizes=SIZES_FULL, cls="", priority=False):
    path = IMG / f"{name}.webp"
    w, h = Image.open(path).size
    srcset = ""
    variants = []  # one file per image for now (no srcset)
    variants = [f"assets/img/{p.relative_to(IMG).as_posix()} {v}w" for v, p in variants if p.exists()]
    if variants:
        srcset = f' srcset="{", ".join(variants + [f"assets/img/{name}.webp {w}w"])}" sizes="{sizes}"'
    load = ' fetchpriority="high"' if priority else ' loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="assets/img/{name}.webp"{srcset} alt="{alt}" width="{w}" height="{h}"{load}>'


# ---------------------------------------------------------------- cases data
CASES = {
    "okko": dict(
        title="OKKO: 8 років у режимі non-stop",
        year="2018–2025",
        kpi="+199 095 підписників",
        tags="АЗК · Стратегія · SMM · Креатив · Продакшн",
        niche="auto",
        service="strategy smm creative production special",
        alt="OKKO — людина тримає шаурму у фірмовій упаковці",
        hero="okko/okko-shawarma-branded-packaging",
    ),
    "samokus": dict(
        title="Samokus: морозимо для тих, кого любимо",
        year="2026",
        kpi="162 119 переглядів",
        tags="Pet Care · SMM · Key visual · Інфлюенс",
        niche="pet",
        service="strategy smm-strategy smm creative production kv influence branding",
        alt="Три стаканчики морозива для собак Samokus на шкіряному дивані",
        hero="samokus/samokus-dog-ice-cream-cups",
    ),
    "kuriar": dict(
        title="Куріяр: від виробництва до вашої стрічки",
        year="2026 — дотепер",
        kpi="×4 аудиторія в Instagram",
        tags="FMCG · SMM · Креатив · Продакшн",
        niche="fmcg",
        service="smm-strategy smm creative production influence ads",
        alt="Мариновані курячі гомілки Куріяр на дерев’яній дошці зі спеціями",
        hero="kuriar/kuriar-marinated-chicken-drumsticks",
    ),
    "svizhyna": dict(
        title="Галицька Свіжина: свіжий погляд на м’ясний SMM",
        year="2026 — дотепер",
        kpi="15+ виїзних зйомок",
        tags="FMCG · SMM · Креатив · Продакшн · Реклама",
        niche="fmcg",
        service="smm creative production ads influence",
        alt="Мариноване м’ясо на тарілці та крафтовий пакет Галицької Свіжини",
        hero="svizhyna/halytska-svizhyna-marinated-meat",
    ),
    "flexident": dict(
        title="Flexident: follow the smile — навігація для клініки",
        year="2026",
        kpi="3 концепції навігації",
        tags="Health Care · Key visual · Дизайн · 3D-візуалізація",
        niche="health",
        service="kv",
        alt="Фіолетовий лайтбокс Flexident «02 поверх» на стіні клініки",
        hero="flexident/flexident-navigation-pack-cover",
    ),
    "mamash": dict(
        title="MAMASH: поки інші знімали косметику, ми вигадували історії",
        year="2023–2025",
        kpi="2 роки лімітованих історій",
        tags="Beauty · Стратегія · SMM · Креатив · Продакшн · Мерч",
        niche="beauty",
        service="strategy merch smm creative production ads influence",
        alt="Жінка тримає біля обличчя тюбик крему MAMASH",
        hero="mamash/mamash-cream-tube-model",
    ),
}
CASES["nepoborna"] = dict(
    title="NEPOBORNA: репозиціонування бренду в чутливому контексті",
    year="2024",
    kpi="Нова комунікаційна концепція",
    tags="FMCG · SMM-guide · Продакшн",
    niche="fmcg",
    service="smm-strategy production",
    alt="Пляшка NEPOBORNA в брилі льоду на воді",
    hero="nepoborna/nepoborna-bottle-in-ice-block",
)
ORDER = ["okko", "samokus", "kuriar", "svizhyna", "flexident", "mamash", "nepoborna"]


def card(key, sizes=SIZES_CARD3, heading="h3", i=0):
    c = CASES[key]
    return f'''<a class="case-card" href="{key}.html" style="--i:{i}" data-cursor data-niche="{c["niche"]}" data-service="{c["service"]}">
        <div class="media">{img(c["hero"], c["alt"], sizes)}</div>
        <div class="case-card__body">
          <div class="case-card__row"><span>{c["year"]}</span><span class="case-card__kpi">{c["kpi"]}</span></div>
          <{heading} class="card-title">{c["title"]}</{heading}>
          <p class="tags">{c["tags"]}</p>
        </div>
      </a>'''


# ---------------------------------------------------------------- layout
def head(title, desc, og_image, path):
    url = SITE + path
    return f'''<!doctype html>
<html lang="uk">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#1e2126">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="uk_UA">
  <meta property="og:site_name" content="Submarine Creative Agency">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}assets/og/{og_image}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
  <link rel="icon" href="assets/icon-192.png" sizes="192x192" type="image/png">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="styles.css?v={ver("styles.css")}">
  <script>(function(d){{d.classList.add('js');try{{if(sessionStorage.getItem('pt')){{d.classList.add('pt-enter');sessionStorage.removeItem('pt')}}}}catch(e){{}}}})(document.documentElement);</script>
</head>
<body>
<div class="page-transition" aria-hidden="true"></div>
<div class="cursor" aria-hidden="true"><span>Дивитись</span></div>
'''


def header(home):
    cases = "#cases" if home else "index.html#cases"
    logo = "#top" if home else "index.html"
    return f'''
<header class="topbar">
  <a href="{logo}" class="topbar__logo" aria-label="Submarine — на головну">
    <img src="assets/img/site/submarine-logo.webp" alt="" width="44" height="44">
  </a>
  <nav class="topbar__nav" aria-label="Навігація">
    <a href="{cases}">Кейси</a>
    <a href="#contacts">Контакти</a>
  </nav>
  <a class="btn btn--pink btn--sm" href="{MAIL}" data-magnetic>Обговорити проєкт</a>
</header>
'''


FOOTER = f'''
<footer class="footer layer" id="contacts" data-scroll>
  <div class="container">
    <h2 class="footer__word" aria-label="Дякуємо"><span class="line"><span class="line__in">ДЯКУЄМО</span></span></h2>
    <div class="footer__cta">
      <p>Маєте задачу для бренду? Напишіть нам — обговоримо.</p>
      <a class="btn btn--pink btn--lg" href="{MAIL}" data-magnetic>Забронювати консультацію</a>
    </div>
    <ul class="footer__contacts" data-stagger>
      <li><span>Instagram</span><a href="https://www.instagram.com/submarine_agency/" target="_blank" rel="noopener">@submarine_agency</a></li>
      <li><span>Сайт</span><a href="https://submarineagency.com.ua" target="_blank" rel="noopener">submarineagency.com.ua</a></li>
      <li><span>Пошта</span><a href="mailto:project@submarineagency.com.ua">project@submarineagency.com.ua</a></li>
      <li><span>Адреса</span><a href="https://www.google.com/maps/search/?api=1&amp;query=%D0%B2%D1%83%D0%BB.+%D0%A8%D0%BE%D0%BF%D0%B5%D0%BD%D0%B0+10,+%D0%9B%D1%8C%D0%B2%D1%96%D0%B2" target="_blank" rel="noopener">Україна, м. Львів, вул. Шопена, 10</a></li>
    </ul>
    <div class="footer__bottom">
      <span>© 2026 SUBMARINE</span>
      <a class="to-top" href="#top">Нагору ↑</a>
    </div>
  </div>
</footer>

<script src="{LENIS}" defer></script>
<script src="main.js?v={ver("main.js")}" defer></script>
</body>
</html>
'''


def page(path, title, desc, og, body, home=False):
    out = head(title, desc, og, "" if path == "index.html" else path) + header(home)
    out += f'\n<main id="top">\n{body}\n</main>\n' + FOOTER
    (ROOT / path).write_text(out, encoding="utf-8")


# ---------------------------------------------------------------- home
FILTER_NICHES = [
    ("fmcg", "FMCG / Продукти та напої"), ("horeca", "HoReCa"), ("pet", "Pet Care"),
    ("auto", "АЗК та автомобільний сектор"), ("beauty", "Косметика та Beauty"), ("edu", "Освіта"),
    ("health", "Медицина та Health Care"), ("public", "Громадські простори"),
    ("realty", "Нерухомість та девелопмент"), ("furniture", "Меблі та інтер’єр"),
]
FILTER_SERVICES = [
    ("strategy", "Стратегія"), ("smm-strategy", "SMM-стратегія"), ("smm", "Комплексний SMM"),
    ("branding", "Брендинг"), ("kv", "Key visual"), ("merch", "Мерч"), ("creative", "Креатив"),
    ("production", "Продакшн"), ("influence", "Медіа та інфлюенс-маркетинг"),
    ("ads", "Рекламні кампанії"), ("special", "Спецпроєкти"),
]


def filter_menu(key, label, all_label, items):
    opts = "\n".join(f'          <li><button type="button" data-value="{v}">{t}</button></li>' for v, t in items)
    return f'''<div class="filter" data-filter="{key}">
        <button class="filter__toggle" type="button" aria-expanded="false" aria-haspopup="listbox">
          <span class="filter__name">{label}</span><span class="filter__value"></span>
        </button>
        <ul class="filter__menu" role="listbox" aria-label="{label}">
          <li><button type="button" data-value="">{all_label}</button></li>
{opts}
        </ul>
      </div>'''


MARQUEE_ITEMS = ["Стратегія", "Креатив", "SMM", "Інфлюенс", "Продакшн", "Key visual"]
marquee_run = "".join(f"<span>{t}</span><i>✿</i>" for t in MARQUEE_ITEMS)

HOME = f'''
  <section class="hero pin" data-scroll>
    <div class="container hero__inner">
      <h1 class="hero__word" aria-label="Портфоліо">
        <span class="line"><span class="line__in">ПОРТ</span></span>
        <span class="line-row"><span class="line"><span class="line__in">ФОЛІО</span></span><img class="hero__flower" src="assets/img/site/submarine-logo.webp" alt="" width="300" height="300"></span>
      </h1>
      <div class="hero__side">
        <div class="hero__meta">
          <p>2018—2026</p>
          <p class="hero__agency">Submarine Creative Agency</p>
          <p>Стратегія · Креатив · SMM · Інфлюенс</p>
        </div>
        <a class="hero__collage" href="#cases" data-cursor aria-label="Дивитися кейси">
          {img(CASES["kuriar"]["hero"], CASES["kuriar"]["alt"], "(min-width: 900px) 30vw, 60vw", "hero__shot hero__shot--1", priority=True)}
          {img(CASES["samokus"]["hero"], CASES["samokus"]["alt"], "(min-width: 900px) 30vw, 60vw", "hero__shot hero__shot--2", priority=True)}
          {img(CASES["okko"]["hero"], CASES["okko"]["alt"], "(min-width: 900px) 30vw, 60vw", "hero__shot hero__shot--3", priority=True)}
        </a>
      </div>
      <div class="hero__bottom">
        <p class="hero__lead">Систематизуємо комунікацію брендів з 2018 року. Створюємо проєкти, які хочеться бачити, читати та обговорювати. Від стратегії та креативної ідеї — до контенту, кампаній та інфлюенс-маркетингу.</p>
        <div class="hero__actions">
          <a class="btn btn--pink" href="{MAIL}" data-magnetic>Обговорити проєкт</a>
          <a class="btn btn--ghost" href="#cases">Дивитися кейси</a>
        </div>
      </div>
    </div>
  </section>

  <div class="marquee layer" aria-hidden="true">
    <div class="marquee__track">{marquee_run}{marquee_run}</div>
  </div>

  <section class="section layer" id="popular" data-scroll>
    <div class="container">
      <h2 class="display">Популярні кейси</h2>
      <div class="cards cards--2">
      {card("okko", SIZES_CARD2)}
      {card("svizhyna", SIZES_CARD2, i=1)}
      </div>
    </div>
  </section>

  <section class="section layer" id="cases" data-scroll>
    <div class="container">
      <h2 class="display">Всі кейси Submarine</h2>

      <div class="filters">
        <span class="filters__label">Фільтри</span>
      {filter_menu("niche", "Ніші", "Усі ніші", FILTER_NICHES)}
      {filter_menu("service", "Послуги", "Усі послуги", FILTER_SERVICES)}
        <button class="filters__reset" type="button" hidden>Скинути ✕</button>
      </div>

      <div class="cards cards--2 cases-grid">
      {"".join(card(k, SIZES_CARD2, i=n % 2) for n, k in enumerate(ORDER))}
      </div>
      <p class="cases-empty" hidden>У цій категорії кейси вже в роботі — скоро покажемо. <button type="button" class="link-btn" data-reset>Показати всі</button></p>
    </div>
  </section>
'''


# ---------------------------------------------------------------- case pages
def fig(name, alt):
    return f'''
      <figure class="figure" data-scroll><div class="container">{img(name, alt)}</div></figure>'''


def feed_set(main, posts, index):
    """One Instagram set: big lead post on the left, a 3×3 grid of posts on the right."""
    main_name, main_alt = main
    cols = [posts[i::3] for i in range(3)]  # column-wise, like the original slide
    col_html = "\n".join(
        '              <div class="feed__col">'
        + "".join(f'<figure class="feed__post" style="--d:{c + 1 + r * 0.6:g};--r:{(-1) ** (c + r) * 3}deg">{img(n, a, "(min-width: 900px) 18vw, 30vw")}</figure>'
                  for r, (n, a) in enumerate(col))
        + "</div>"
        for c, col in enumerate(cols))
    return f'''
          <div class="feed__set" data-set="{index}">
            <div class="feed__inner">
              <div class="feed__lead"><figure class="feed__post feed__post--main" style="--d:0;--r:-4deg">{img(main_name, main_alt, "(min-width: 900px) 34vw, 60vw")}</figure></div>
              <div class="feed__grid">
{col_html}
              </div>
            </div>
          </div>'''


def feed(label, *sets):
    """Pinned stage: while it scrolls by, each set of posts flies in, then leaves for the next one."""
    body = "".join(feed_set(m, posts, i) for i, (m, posts) in enumerate(sets))
    bars = "".join('<i class="feed__bar"></i>' for _ in sets)
    return f'''
      <section class="feed" aria-label="{label}" style="--sets:{len(sets)}">
        <div class="feed__stage container">{body}
          <div class="feed__progress" aria-hidden="true"><b class="feed__count">01</b><span>/ {len(sets):02d}</span>{bars}</div>
        </div>
      </section>'''


PLAY_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.6v12.8a1 1 0 0 0 1.52.85l10.2-6.4a1 1 0 0 0 0-1.7L9.52 4.75A1 1 0 0 0 8 5.6z" fill="currentColor"/></svg>'
PAUSE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1.2" fill="currentColor"/><rect x="14" y="5" width="4" height="14" rx="1.2" fill="currentColor"/></svg>'
SOUND_ON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z" fill="currentColor"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
SOUND_OFF = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z" fill="currentColor"/><path d="M16 9.5l5 5m0-5l-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'


def reels(label, *items):
    """Inline 9:16 videos: poster + play button, they play right in the card."""
    cards = "\n".join(f'''          <figure class="reel">
            <video class="reel__video" src="assets/video/{src}.mp4" poster="assets/video/{src}.webp" preload="none" playsinline loop aria-label="{alt}"></video>
            <button class="reel__play" type="button" aria-label="Відтворити: {alt}"><span class="reel__icon reel__icon--play">{PLAY_ICON}</span><span class="reel__icon reel__icon--pause">{PAUSE_ICON}</span></button>
            <button class="reel__sound" type="button" aria-label="Вимкнути звук"><span class="reel__icon reel__icon--on">{SOUND_ON}</span><span class="reel__icon reel__icon--off">{SOUND_OFF}</span></button>
            <span class="reel__bar" aria-hidden="true"><i></i></span>
          </figure>''' for src, alt in items)
    return f'''
      <section class="reels" aria-label="{label}" data-scroll>
        <div class="container reels__grid" style="--n:{len(items)}" data-stagger>
{cards}
        </div>
      </section>'''


def loop_video(src, alt):
    """Muted autoplay loop, full container width (starts when on screen)."""
    return f'''
      <figure class="figure loop" data-scroll><div class="container">
        <video class="loop__video" src="assets/video/{src}.mp4" poster="assets/video/{src}.webp" muted loop playsinline preload="none" aria-label="{alt}"></video>
      </div></figure>'''


def triptych(*items):
    """Three slides side by side (strategy / moodboard pages)."""
    cells = "".join(f'<figure class="triptych__item">{img(n, a, "(min-width: 900px) 30vw, 90vw")}</figure>' for n, a in items)
    return f'''
      <div class="triptych" data-scroll><div class="container triptych__grid" data-stagger>{cells}</div></div>'''


def gallery(*items, flat=False, numbered=False):
    """Separate images in one row, columns sized to each image so heights match.
    Item: (name, alt) or (name, alt, opts); opts: label (shown above instead of the
    number below), note (text under the image), flat (overrides the gallery's).
    flat: the image already sits on the page background (no card, no radius)."""
    items = [(n, a, o[0] if o else {}) for n, a, *o in items]
    sizes = [Image.open(IMG / f"{n}.webp").size for n, _, _ in items]
    cols = " ".join(f"{w / h:.3f}fr" for w, h in sizes)
    cells = []
    for i, (n, a, o) in enumerate(items, 1):
        mod = " gallery__item--flat" if o.get("flat", flat) else ""
        label = f'<figcaption class="gallery__label">{o["label"]}</figcaption>' if "label" in o else ""
        media = f'<div class="gallery__media">{img(n, a, "(min-width: 900px) 45vw, 80vw")}</div>'
        note = f'<p class="gallery__note">{o["note"]}</p>' if "note" in o else ""
        num = f"<figcaption>{i:02d}</figcaption>" if numbered and not label else ""
        cells.append(f'<figure class="gallery__item{mod}">{label}{media}{num}{note}</figure>')
    return f'''
      <div class="gallery" data-scroll><div class="container gallery__grid" style="--cols:{cols}" data-stagger>{"".join(cells)}</div></div>'''


def maket(num, name, layout_alt, visual_alt, note, layout="", visual=""):
    """A sign concept: flat layout on the left, its visualisation with a description on the right.
    Files: flexident/flexident-{name}-layout.webp and -mockup.webp."""
    base = f"flexident/flexident-{name}"
    return gallery(
        (f"{base}-layout", layout_alt, dict(label=layout or f"Макет {num}", flat=True)),
        (f"{base}-mockup", visual_alt, dict(label=visual or f"Візуалізація {num}", note=note)))


def stage(kicker, title, *paras):
    body = "\n".join(f"            <p>{p}</p>" for p in paras)
    return f'''
      <section class="story section" data-scroll>
        <div class="container story__grid">
          <div>
            <p class="kicker">{kicker}</p>
            <h2 class="story__title">{title}</h2>
          </div>
          <div class="story__text" data-stagger>
{body}
          </div>
        </div>
      </section>'''


def kpis(*items):
    cells = "\n".join(f'          <div class="kpi"><b>{n}</b><span>{t}</span></div>' for n, t in items)
    return f'''
      <div class="kpis section" data-scroll>
        <div class="container kpis__grid" data-stagger>
{cells}
        </div>
      </div>'''


def case_page(key, num, logo, logo_alt, partner, period, tagline, facts, content):
    c = CASES[key]
    i = ORDER.index(key)
    nxt = ORDER[(i + 1) % len(ORDER)]
    niche, services, tools = facts
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    return f'''
  <article class="case">
    <div class="layer">
      <section class="case-hero section" data-scroll>
        <div class="container">
          <div class="case-hero__top"><span>{partner} × SUBMARINE</span><span>Період співпраці: {period}</span></div>
          <div class="case-hero__body">
            <div class="media">{img(c["hero"], c["alt"], "(min-width: 900px) 62vw, 100vw", priority=True)}</div>
            <div class="case-hero__brand">
              <h1 class="case-hero__logo"><img src="assets/img/{logo}.webp" alt="{logo_alt}" {dims(logo)} fetchpriority="high"></h1>
              <p class="case-hero__tagline">{tagline}</p>
              <p class="case-hero__kpi">{c["kpi"]}</p>
            </div>
          </div>
          <dl class="case-facts" data-stagger>
            <div><dt>Ніша</dt><dd>{niche}</dd></div>
            <div><dt>Послуги</dt><dd><ul>{li(services)}</ul></dd></div>
            <div><dt>Інструменти</dt><dd><ul>{li(tools)}</ul></dd></div>
          </dl>
        </div>
      </section>
{content}
    </div>
  </article>

  <nav class="next-case layer section" aria-label="Інші кейси" data-scroll>
    <div class="container next-case__inner">
      <a class="next-case__back" href="index.html#cases">← Всі кейси</a>
      <p class="kicker">Наступний кейс</p>
      <div class="next-case__card">{card(nxt, SIZES_CARD2, "h2")}</div>
    </div>
  </nav>
'''


OKKO = case_page(
    "okko", 1, "okko/okko-logo", "OKKO", "OKKO", "2018–2025", "8 років у режимі non-stop",
    ("АЗК та автомобільний сектор", ["Стратегія", "SMM", "Креатив", "Продакшн", "Спецпроєкти"],
     ["Instagram", "Facebook", "Digital Media"]),
    stage("Задача", "8 років комунікації, яка не зупиняється",
          "SUBMARINE стала частиною щоденної комунікації OKKO: від SMM-стратегії до продакшну, кампаній і спецпроєктів. Ми працювали з продуктами, сервісами, ситуативами та соціальними ініціативами — разом із брендом постійно рухали комунікацію АЗК, зважаючи на настрій аудиторії та світу навколо.")
    + fig("okko/okko-production-stats", "Продакшн OKKO в цифрах: +130 зйомок, +16 000 кадрів, +3800 відео")
    + stage("Ідея", "Ми винайшли тисячі способів не повторюватись та залишатись в контексті",
            "Їжа, сервіси, меми, ситуативи, великі кампанії та соціальні ініціативи — за 8 років співпраці OKKO розповідало про своє життя, ритм та вподобання гостей, завжди залишаючись впізнаваним.")
    + fig("okko/okko-photoshoot-collage", "Колаж кадрів зі зйомок OKKO: їжа, кава, гості на АЗК")
    + stage("Виконання", "Продукти, сервіси, ситуативи та соціальні ініціативи")
    + feed("Публікації OKKO в Instagram", (("okko/okko-post-ice-coffee-menu", "Публікація OKKO «Айс меню»: чотири холодні кавові напої"), [
        ("okko/okko-post-cat-at-gas-station", "Кіт на заправці OKKO: «Сварити OKKO, щоб зробили окремі каси для заправки»"),
        ("okko/okko-post-pulls-diesel-arctic", "Пальне PULLS Diesel «Арктика −32°»: каністра в кризі"),
        ("okko/okko-post-girl-knitted-bag", "Дівчина з брелоками та в’язаною сумкою біля OKKO"),
        ("okko/okko-post-chocolate", "Публікація OKKO: «На АЗК знайдено той самий шоколад»"),
        ("okko/okko-post-fuel-discount-weekend", "Вихідні знижених цін на пальне OKKO"),
        ("okko/okko-post-ice-cream-in-sky", "Морозиво «Твого настрою» від OKKO летить у небі"),
        ("okko/okko-post-ice-cream-cone-figures", "Публікація OKKO «Освіжи ідеї»: ріжок морозива з мініатюрними фігурками"),
        ("okko/okko-post-mini-hot-dogs", "Новинка на OKKO — міні-хотдоги"),
        ("okko/okko-post-wine", "«Маленьке винце»: вина на АЗК OKKO"),
    ]), (("okko/okko-post-eighth-pulstron", "«Восьмий пульстрон готується підсилити військо»: OKKO × Повернись живим"), [
        ("okko/okko-post-ukrarmor-helmet", "OKKO × Ukrarmor: шолом із шевроном «OKKO нСТАХА»"),
        ("okko/okko-post-army-plus-savings", "OKKO: 131 млн грн заощаджено військовими завдяки Армія+ та «Зігріваємо захисників»"),
        ("okko/okko-post-two-pulstrons", "OKKO × Повернись живим: «Одразу два пульстрони підсилили військо»"),
        ("okko/okko-post-dronopad-league", "Публікація OKKO: результати ліги «Дронопад»"),
        ("okko/okko-post-dtek-energy-workers", "OKKO пригощає енергетиків ДТЕК на своїх АЗК"),
        ("okko/okko-post-donation-containers", "OKKO: близько 53 тонни речей для рідних незнайомців у зелених контейнерах"),
        ("okko/okko-post-ninth-pulstron", "OKKO × Повернись живим: «Дев’ятий пульстрон готується підсилити військо»"),
        ("okko/okko-post-warming-defenders", "OKKO «Зігріваємо захисників»: 4 247 427 хотдогів і 7 303 102 чашки кави та чаю"),
        ("okko/okko-post-house-restoration", "Публікація OKKO: відновлення будинку до і після"),
    ]))
    + stage("Результати", "Результати співпраці",
            "Ми фокусувалися не лише на зростанні фанбази, а на побудові активного ком’юніті. Постійно шукали нові теми, формати та приводи для взаємодії, щоб комунікація розвивалася разом із брендом та його аудиторією.",
            "Результат: +199 095 нових підписників на двох платформах і ком’юніті, яке продовжує зростати.")
    + fig("okko/okko-instagram-before-after", "Профіль OKKO в Instagram до та після співпраці"),
)

SAMOKUS = case_page(
    "samokus", 2, "samokus/samokus-logo", "Samokus", "SAMOKUS", "травень–червень 2026",
    "Морозимо для тих, кого любимо",
    ("Pet Care", ["SMM-стратегія", "Комплексний SMM", "Креатив", "Продакшн", "Key visual", "Медіа та інфлюенс-маркетинг"],
     ["Instagram", "UGC / UGC Creators", "Creative Production", "Consulting"]),
    stage("Задача", "Запуск бренду",
          "Виклик: познайомити аудиторію з абсолютно новим брендом та пояснити продукт, про який більшість собачників навіть не чула.",
          "Ми почали з дослідження ринку та аудиторії, розробили стратегію просування, унікальний Tone of Voice та Key Visual. І свідомо відмовившись від звичних для pet-категорії візуальних і вербальних кліше, створили власний характер SAMOKUS.")
    + fig("samokus/samokus-smm-strategy", "Фрагменти стратегії Samokus: цілі, аналіз Tone of Voice, слова та фрази-фішки")
    + fig("samokus/samokus-brand-identity", "Айдентика Samokus: кольорова палітра, аватарки, highlights, шрифти та сторіс")
    + stage("Виконання", "Контент і продакшн",
            "Основою комунікації зробили справжніх собак та їх емоції. AI використовували точково — для легкого розважального контенту, який доповнював живі фото- та відеозйомки.",
            "А коли SAMOKUS почав активно з’являтися на офлайн-подіях — інтегрували їх у контент, знайомлячи з брендом не лише власників собак, а й потенційних B2B-партнерів.")
    + fig("samokus/samokus-dogs-photoshoot", "Фотозйомка собак різних порід із морозивом Samokus")
    + fig("samokus/samokus-instagram-feed", "Публікації Samokus в Instagram: смаки, інструкції, розіграш")
    + reels("Reels Samokus",
            ("samokus/samokus-reel-black-dog-tasting", "Чорний пес куштує морозиво Samokus на вулиці"),
            ("samokus/samokus-reel-singing-dogs", "Собаки співають на сцені Samokus"),
            ("samokus/samokus-reel-doberman-flavours", "Доберман обирає між трьома смаками Samokus"))
    + stage("Інфлюенс", "Слово дегустаторам",
            "Щоб новий продукт швидше знаходив свою аудиторію, ми залучили pet-блогерів та UGC-креаторів: сформували базу релевантних dog-акаунтів і супроводжували бартерні співпраці — від перших домовленостей до виходу контенту.")
    + reels("UGC-відео pet-блогерів",
            ("samokus/samokus-ugc-dog-yellow-panama", "Пес у жовтій панамі куштує морозиво Samokus"),
            ("samokus/samokus-ugc-beach-ice-cream", "«Стоп… собакам морозиво!»: стаканчики Samokus на пляжі"),
            ("samokus/samokus-ugc-french-bulldog-cherry", "Французький бульдог чекає на морозиво Samokus зі смаком вишні"))
    + stage("Результати", "Результати співпраці",
            "За перший місяць ми сформували впізнаваний характер бренду, познайомили людей із новою продуктовою категорією та заклали основу для подальшого розвитку комунікації.")
    + fig("samokus/samokus-doberman-ice-cream", "Доберман тримає лапу на стаканчику морозива Samokus"),
)

KURIAR = case_page(
    "kuriar", 3, "kuriar/kuriar-logo", "Куріяр", "КУРІЯР", "лютий 2026 — дотепер",
    "Від виробництва до вашої стрічки",
    ("FMCG / Продукти та напої", ["SMM-стратегія", "Комплексний SMM", "Креатив", "Продакшн", "Медіа та інфлюенс-маркетинг"],
     ["Instagram", "Facebook", "AI Generation", "Meta Ads", "Фото- та відеопродакшн"]),
    stage("Задача", "Скільки можна говорити про курку? Виявилося, багато",
          "Куріяр прийшов до нас із завданням побудувати системну присутність бренду в Instagram та Facebook. Але просто регулярно показувати курятину — не наш метод.",
          "Ми адаптували бренд-стратегію до соцмереж: розробили SMM-стратегію, визначили принципи комунікації, візуальний напрям і контентні рубрики.",
            "Так з’явилася система, у якій курятина — лише початок розмови. Далі — рецепти, виробництво, люди, партнери та креативні експерименти.")
    + fig("kuriar/kuriar-smm-strategy", "Фрагменти стратегії Куріяр: цілі в соцмережах, мудборд, спосіб споживання")
    + fig("kuriar/kuriar-social-media-identity", "«Спочатку була курка»: обкладинки Facebook, highlights та публікації Куріяр")
    + stage("Виконання", "Контент і продакшн",
            "Знімаємо Куріяр там, де вирує його справжнє життя: на виробництві, у фірмових магазинах, офісі та на виїзних подіях. Показуємо не лише продукт, а й людей, процеси та історії, які стоять за брендом.",
            "А коли реальності стає замало — підключаємо AI. Створюємо контент, експериментуємо із сюжетами та втілюємо ідеї, для яких звичайного знімального майданчика було б недостатньо.",
            "Так у стрічці Куріяру поєднуються справжнє життя бренду та креатив, який виходить за його межі.")
    + loop_video("kuriar/kuriar-content-production", "Зйомки та діджитал Куріяр: пости, виробництво, магазини та AI-візуали")
    + stage("Результати", "Результати співпраці",
            "Системна робота зі стратегією, контентом, продакшном та креативами дає вимірювані результати. За час співпраці ми збільшили аудиторію в Instagram більш ніж у 4 рази, а у Facebook — у 3,5 раза.",
            "І це не фінальні результати. Ми продовжуємо експериментувати з форматами, знаходити нові точки контакту з аудиторією та розвивати присутність бренду в соцмережах.")
    + fig("kuriar/kuriar-instagram-facebook-growth", "Профілі Куріяр до та після: Instagram 471 → 2 007 підписників (+326%), Facebook 1 400 → 4 900 (+250%)"),
)

SVIZHYNA = case_page(
    "svizhyna", 4, "svizhyna/halytska-svizhyna-logo", "Галицька Свіжина", "ГАЛИЦЬКА СВІЖИНА", "липень 2026 — дотепер",
    "Свіжий погляд на м’ясний SMM",
    ("FMCG / Продукти та напої", ["Комплексний SMM", "Креатив", "Продакшн", "Рекламні кампанії", "Медіа та інфлюенс-маркетинг"],
     ["Instagram", "Facebook", "AI Generation", "Фото- та відеопродакшн"]),
    stage("Задача", "Велика мережа — єдині правила комунікації",
          "Масштабна мережа потребує не менш масштабного підходу до комунікації. Тож перш ніж створювати контент, ми заклали для нього міцний фундамент: проаналізували ринок і конкурентів, визначили напрям розвитку соцмереж та сформували внутрішню систему візуальних і комунікаційних правил — від стилю дизайну і тональності повідомлень до принципів подачі продукту, акцій та новин мережі.")
    + triptych(("svizhyna/halytska-svizhyna-visual-rules-macro", "Правила візуалу Галицької Свіжини: макрокадри"),
               ("svizhyna/halytska-svizhyna-moodboard", "Мудборд Галицької Свіжини"),
               ("svizhyna/halytska-svizhyna-visual-rules-red-background", "Правила візуалу Галицької Свіжини: фірмовий червоний фон"))
    + fig("svizhyna/halytska-svizhyna-social-media-identity", "Айдентика соцмереж Галицької Свіжини: стікери «BBQ-сезон разом», обкладинки Facebook, highlights, фони для репостів")
    + stage("Виконання", "Контент і продакшн",
            "Бренд живе в активному ритмі, а ми перетворюємо цей рух на контент. Регулярно організовуємо фото- та відеозйомки, працюємо з різними форматами і завданнями: від продуктових кадрів, що стимулюють продажі, до розважального контенту та креативних рекламних роликів.",
            "Наш підхід — знаходити комунікаційні можливості. Перетворювати події на інфоприводи, продукти — на бажання купити, а щоденне життя великої мережі — на контент, який формує впізнаваність і підтримує інтерес аудиторії.")
    + fig("svizhyna/halytska-svizhyna-product-photoshoot", "Фотозйомка продукції Галицької Свіжини: стейк, ковбаски на грилі, вареники, застілля")
    + feed("Публікації Галицької Свіжини в Instagram", (("svizhyna/posts/halytska-svizhyna-post-roast-chicken", "Пост Галицької Свіжини: «Смаки, які ми пам’ятаємо з дитинства»: запечена курка з томатами"), [
        ("svizhyna/posts/halytska-svizhyna-post-namynaka-sausage", "Пост Галицької Свіжини: ковбаса Наминака серед лаврового листя та перцю"),
        ("svizhyna/posts/halytska-svizhyna-post-meat-express-delivery", "Пост Галицької Свіжини: «М’ясний експрес»: швидка доставка по Львову та околицях"),
        ("svizhyna/posts/halytska-svizhyna-post-come-back-alive-charity", "Пост Галицької Свіжини: 20% з продажу — на підтримку фонду «Повернись живим»"),
        ("svizhyna/posts/halytska-svizhyna-post-namynaka-red-shelves", "Пост Галицької Свіжини: червоні шафки з продукцією Наминака: «нехай смакує!»"),
        ("svizhyna/posts/halytska-svizhyna-post-side-dish-search", "Ідеальний гарнір у Галицькій Свіжині: пошук Google на столі"),
        ("svizhyna/posts/halytska-svizhyna-post-creamy-shashlik-charity", "Пост Галицької Свіжини: шашлик «Вершкова ніжність»: 20% на підтримку «Пташок перемоги»"),
        ("svizhyna/posts/halytska-svizhyna-post-turkey-shashlik", "Пост Галицької Свіжини: «Набрид класичний шашлик? Спробуйте індичку» в брусничному маринаді"),
        ("svizhyna/posts/halytska-svizhyna-post-rump-steak", "Пост Галицької Свіжини: стейк рамп на тлі гір"),
        ("svizhyna/posts/halytska-svizhyna-post-breakfast-sandwiches", "Пост Галицької Свіжини: топ сендвічів на сніданок"),
        ("svizhyna/posts/halytska-svizhyna-post-sausage-sandwich-recipe", "Пост Галицької Свіжини: рецепт сендвіча з напівкопченою ковбаскою"),
        ("svizhyna/posts/halytska-svizhyna-post-grill-sausages", "Пост Галицької Свіжини: мангал з ковбасками для гриля, маринованими овочами та кукурудзою"),
        ("svizhyna/posts/halytska-svizhyna-post-argentine-steak-mistakes", "Пост Галицької Свіжини: 5 помилок, які псують аргентинський стейк"),
    ]))
    + reels("Відео Галицької Свіжини",
            ("svizhyna/halytska-svizhyna-reel-courier-delivery", "Кур’єр із пакетом Галицької Свіжини на порозі"),
            ("svizhyna/halytska-svizhyna-reel-chef-kitchen", "Шеф-кухар і юна помічниця готують на кухні Галицької Свіжини"),
            ("svizhyna/halytska-svizhyna-reel-summer-grill", "Літнє застілля з ковбасками Галицької Свіжини та стравами на грилі"))
    + fig("svizhyna/halytska-svizhyna-vatra-campaign", "Креативна кампанія «Ватра» — гуцул і гаучо: split-screen серія про карпатську ватру та аргентинське асадо, які говорять однією мовою — мовою вогню")
    + stage("Результати", "Результати співпраці",
            "За 4 місяці ми відзняли та запустили рекламну кампанію, організували 2 професійні продакшн-зйомки та понад 15 виїзних зйомок під актуальні потреби бренду. Розробили та реалізували креативну кампанію для запуску нового продукту.",
            "Продовжуємо працювати з новими форматами, ідеями та інфоприводами, перетворюючи активне життя Галицької Свіжини на системну та впізнавану комунікацію."),
)

FLEXIDENT = case_page(
    "flexident", 5, "flexident/flexident-logo", "Flexident", "FLEXIDENT", "2026",
    "Follow the smile: розробка навігації для клініки",
    ("Медицина та Health Care", ["Key visual", "Дизайн"],
     ["Графічний дизайн", "3D-візуалізація", "Дизайн носіїв"]),
    stage("Задача", "Розробка навігаційної системи",
          "Завдання полягало в тому, щоб зробити простір FLEXIDENT інтуїтивно зрозумілим для кожного пацієнта, зберігши впізнаваний характер бренду.",
          "Ми розробили концепцію навігаційної системи, у якій функціональність поєднується з айдентикою клініки: фірмовими кольорами, графічними елементами та візуальною мовою.",
          "Так навігація стає не просто набором вказівників, а органічною частиною брендованого простору.",
          'Designer &amp; concept creator: <a href="https://www.instagram.com/marianavradii/" target="_blank" rel="noopener">@marianavradii</a>')
    + maket("01", "metal-plate-sign", "Макет 01: жовті таблички Flexident «02 поверх» і «Приємна стоматологія» зі стрілкою",
            "Жовта металева табличка Flexident «02 поверх» з рельєфним тисненням на стіні",
            "Навігаційна табличка виконана з листового металу з порошковим фарбуванням. Текстові елементи — рельєфне тиснення металу з невеликою висотою підйому.<br><br>"
            "Монтаж здійснюється двома декоративними болтами через корпус таблички або кріплення прихованого монтажу.")
    + maket("01", "white-sign-yellow-grid", "Біла табличка Flexident зі стрілкою «Приємна стоматологія»",
            "Біла табличка Flexident на жовтій металевій решітці",
            "Ще одна ідея — коли таблички монтуються на металеву решітку у фірмовому кольорі. Цей елемент повторює характерні деталі інтер’єру та рецепції клініки, завдяки чому навігація органічно доповнює стиль клініки.",
            layout="Макет 01 · варіант", visual="На металевій решітці")
    + maket("02", "wall-sign", "Макет 02: фіолетові вивіски Flexident зі стрілками та плашкою «02 поверх»",
            "Фіолетова настінна вивіска Flexident з жовтою стрілкою та плашкою «02 поверх»",
            "Настінна навігаційна вивіска з декількох окремих елементів різної форми. Логотип, номер поверху та навігаційна стрілка об’єднані в єдину композицію. Глянцева або матова поверхня. Без підсвітки.")
    + maket("03", "lightbox-sign", "Макет 03: фіолетові панелі Flexident «Приємна стоматологія» та «02 поверх»",
            "Фіолетовий лайтбокс Flexident «02 поверх» з підсвіткою на стіні",
            "Об’ємна вивіска — лайтбокс, яка кріпиться перпендикулярно до стіни або паралельно (залежить від обраного місця розташування). Корпус виконаний у фірмовому фіолетовому кольорі, а графіка пропускає світло, завдяки чому м’яко підсвічується зсередини.")
    + stage("Простір", "Пропозиції для встановлення навігації")
    + gallery(("flexident/flexident-navigation-lobby-entrance", "Хол біля входу: місце для фіолетової таблички Flexident «02 поверх»"),
              ("flexident/flexident-navigation-staircase", "Сходи на другий поверх: місце для білої таблички Flexident «02 поверх»"),
              ("flexident/flexident-navigation-lobby", "Хол: місце для білої таблички Flexident зі стрілкою «02 поверх»"), flat=True, numbered=True)
    + stage("Вхід", "Пропозиції наліпок для входу")
    + gallery(("flexident/flexident-door-sticker-logo-hours", "Наліпка на скляні двері: логотип Flexident і графік роботи"),
              ("flexident/flexident-door-sticker-smile-arcs", "Наліпка на скляні двері: логотип Flexident і великі фірмові дуги-усмішки"),
              ("flexident/flexident-door-sticker-qr-pattern", "Наліпка на скляні двері: логотип, графік, QR-код і розсип кольорових усмішок"), numbered=True),
)

MAMASH = case_page(
    "mamash", 6, "mamash/mamash-logo", "MAMASH", "MAMASH", "2023–2025",
    "Поки інші знімали косметику, ми вигадували історії",
    ("Косметика та Beauty", ["Стратегія", "Мерч", "Комплексний SMM", "Креатив", "Продакшн", "Рекламні кампанії", "Медіа та інфлюенс-маркетинг"],
     ["Instagram", "Facebook", "Фото- та відеопродакшн"]),
    stage("Задача", "Для кожної лімітки та свята вигадували щось нове",
          "Задача: зробити комунікацію MAMASH такою ж виразною, як і сам бренд.",
          "Ми побудували цілісну систему, у якій стратегія задавала напрям, а креатив дозволяв постійно експериментувати, перетворюючи кожен новий продукт і запуск на окрему історію з впізнаваним характером бренду.")
    + reels("Відео MAMASH",
            ("mamash/mamash-reel-sugar-popcorn-saga", "Дівчина в атласній сукні з відерцем попкорну та гелями The Sugar Popcorn Saga"),
            ("mamash/mamash-reel-nighty-night-bath", "Дівчина у ванні з косметикою MAMASH Nighty Night"),
            ("mamash/mamash-reel-holiday-candlelight", "Пара за столом при свічках: святкова історія MAMASH"),
            ("mamash/mamash-reel-summer-sky-spray", "Дівчина на тлі неба розпилює спрей MAMASH"))
    + gallery(("mamash/mamash-honey-hair-care", "Засоби MAMASH з медом, гребінцем і щіткою на жовтому тлі"),
              ("mamash/mamash-day-cream-water-splash", "Крем MAMASH під струменем води на скляній полиці"),
              ("mamash/mamash-proteins-keratin-mask", "Флакони маски й кондиціонера MAMASH Proteins & Keratin крупним планом"))
    + gallery(("mamash/mamash-face-mask-poppy-glass", "Тюбик маски MAMASH у келиху з квітами маку"),
              ("mamash/mamash-bathroom-shelf-cosmetics", "Косметика MAMASH на скляних полицях у ванній"))
    + gallery(("mamash/mamash-model-popcorn-bucket", "Дівчина в атласній сукні й рукавичках з відерцем попкорну MAMASH"),
              ("mamash/mamash-candle-smoke-stone", "Свічка MAMASH на камені з димом і квітами"),
              ("mamash/mamash-nighty-night-white-socks", "Дівчина в білих шкарпетках тримає спрей MAMASH Nighty Night"))
    + gallery(("mamash/mamash-nighty-night-bottles", "Сині флакони MAMASH Nighty Night на білому пледі"),
              ("mamash/mamash-model-lemons-grass", "Усміхнена дівчина лежить на траві серед лимонів і косметики MAMASH"))
    + stage("Мерч і пакування", "Допомагали ідеям набувати форми",
            "Креатив MAMASH не закінчувався на екрані. Ми долучалися до розробки дизайну етикеток, коробок, стікерпаків і друкованих матеріалів, продовжуючи характер бренду в кожній фізичній точці контакту.",
            "Особливу увагу приділяли лімітованим колекціям: створювали пакування, яке не просто презентувало продукт, а ставало частиною його концепції та досвіду розпакування.",
            'Designer &amp; concept creator: <a href="https://www.instagram.com/marianavradii/" target="_blank" rel="noopener">@marianavradii</a>')
    + gallery(("mamash/mamash-home-perfume-box-dieline", "Розгортка коробки аромату для дому MAMASH"),
              ("mamash/mamash-home-perfume-stand", "Аромат для дому MAMASH на чорній підставці з квіткою маку"),
              ("mamash/mamash-diffuser-candle-packaging", "Аромадифузор і парфумована свічка MAMASH з коробкою"),
              ("mamash/mamash-candle-strawberry", "Свічка MAMASH поруч із полуницею та білою квіткою"))
    + gallery(("mamash/mamash-nighty-night-gift-pack", "Лімітка Nighty Night: спрей, фірмовий пакет з біркою та стікери MAMASH"),
              ("mamash/mamash-nighty-night-bath-model", "Дівчина у ванні з синім спреєм і пакетом MAMASH Nighty Night"))
    + gallery(("mamash/mamash-sugar-popcorn-saga-bucket", "Гелі MAMASH The Sugar Popcorn Saga у відерці з попкорном"),
              ("mamash/mamash-sugar-popcorn-saga-model", "Червоний флакон MAMASH The Sugar Popcorn Saga в руці біля атласної сукні"))
    + stage("Контент", "Одна стратегія, сотні креативних інтерпретацій",
            "Ми створювали контент, який працював на різних етапах взаємодії з аудиторією: від першого знайомства з брендом до презентації новинок і стимулювання продажів.",
            "Поєднували естетику beauty-комунікації з маркетинговими задачами, адаптуючи креативні рішення для соцмереж, рекламних кампаній та сайту. Кожен формат мав свою функцію, але всі разом формували цілісний і впізнаваний образ.")
    + gallery(("mamash/mamash-instagram-feed-home-fragrance", "Стрічка MAMASH в Instagram: аромати для дому, гайд подарунків"),
              ("mamash/mamash-instagram-feed-care-candles", "Стрічка MAMASH в Instagram: догляд, свічки, знижка −40%"),
              ("mamash/mamash-instagram-feed-mamash-girl", "Стрічка MAMASH в Instagram: Mamash Girl, «Жінки для жінок», акція 1+1=3"),
              ("mamash/mamash-instagram-feed-body-care", "Стрічка MAMASH в Instagram: крем для тіла, маски, знижка −40%"))
    + stage("Результати", "Результати співпраці",
            "За два роки співпраці ми допомагали MAMASH розвивати комунікацію, у якій кожна нова колекція отримувала власну історію, а кожен формат — своє місце в загальній системі бренду.")
    + fig("mamash/mamash-ad-creatives-sale", "Рекламні креативи MAMASH: пост, сторіс і банери зі знижками −30%, −40% та акцією 1+1=3"),
)

NP = "nepoborna/nepoborna-"
NEPOBORNA = case_page(
    "nepoborna", 7, f"{NP}logo", "NEPOBORNA", "NEPOBORNA", "січень–квітень 2024",
    "Репозиціонування бренду в чутливому контексті",
    ("FMCG / Продукти та напої", ["SMM-Guide", "Продакшн"], ["Instagram", "Facebook", "Фото- та відеопродакшн"]),
    stage("Продакшн", "Зйомка до ребрендингу")
    + gallery((f"{NP}bottles-on-pedestals-wheat", "Три пляшки NEPOBORNA на бетонних постаментах з колосками пшениці"),
              (f"{NP}bottle-with-appetizers", "Пляшка NEPOBORNA з чарками, лимоном і закусками на столі"),
              (f"{NP}bottle-in-ice-lemons", "Пляшка NEPOBORNA в брилі льоду з лимонами на синьому тлі"))
    + gallery((f"{NP}two-bottles-wheat", "Дві пляшки NEPOBORNA з чаркою та колосками на мокрому камені"),
              (f"{NP}bottle-on-moss", "Пляшка NEPOBORNA на камені з мохом у променях світла"))
    + stage("Задача", "Змінити сприйняття бренду, зберігши його ідентичність",
            "Задача: переосмислити комунікацію NEPOBORNA, назва та первинний дизайн пакування якої викликали в аудиторії асоціації зі спекуляцією на темі війни.",
            "На етапі оновлення дизайну пляшки ми розробили нову комунікаційну концепцію, змістивши фокус із патріотичної риторики на якість продукту, естетику, гастрономічну культуру та соціальну відповідальність.")
    + gallery((f"{NP}strategy-moodboard", "SMM-guide NEPOBORNA: мудборд візуалу — лід, коктейлі, ліття напою"),
              (f"{NP}strategy-photo-content", "SMM-guide NEPOBORNA: правила фотоконтенту з напоєм"),
              (f"{NP}strategy-audience-support", "SMM-guide NEPOBORNA: підтримка ЗСУ та аудиторії, відбиток пальця як графічний прийом"))
    + stage("SMM-guide", "Highlights",
            "Оформлення обкладинок хайлайтс також має підкріплювати айдентику бренду, тим самим сприяючи запам’ятовуванню фірмових елементів.")
    + fig(f"{NP}highlights-covers", "Обкладинки highlights NEPOBORNA до і після: допомога, якість, історія")
    + stage("SMM-guide", "Фони для репостів",
            "Оформлення репостів постів у сторіс та UGC-контенту може супроводжуватись розробленими шаблонами фонів та набором стікерів, якими буде уніфіковуватись поширений контент.")
    + gallery((f"{NP}repost-background-fingerprint", "Фон для репостів NEPOBORNA: відбиток пальця на чорному"),
              (f"{NP}repost-background-blue-water", "Фон для репостів NEPOBORNA: синя вода з рамкою"),
              (f"{NP}repost-background-bottle", "Фон для репостів NEPOBORNA: розмита пляшка на темному тлі"))
    + stage("Контент", "Приклади публікацій")
    + gallery((f"{NP}post-glass-showcase", "Публікація NEPOBORNA: скляна вітрина з пляшками серед скель"),
              (f"{NP}post-adaptive-clothing-donation", "Публікація NEPOBORNA: 100 000 грн на адаптивний одяг"),
              (f"{NP}post-five-reasons-ukrainian-product", "Публікація NEPOBORNA: 5 причин купувати український продукт"))
    + stage("Контент", "Приклад оформлення каруселі")
    + gallery((f"{NP}carousel-cover", "Обкладинка каруселі NEPOBORNA «Непідробна класика»"),
              (f"{NP}carousel-vesper", "Карусель NEPOBORNA: рецепт коктейлю «Веспер»"),
              (f"{NP}carousel-bloody-mary", "Карусель NEPOBORNA: рецепт коктейлю «Кривава Мері»"),
              (f"{NP}carousel-long-island", "Карусель NEPOBORNA: рецепт коктейлю «Лонг-Айленд»")),
)

page("index.html", "Портфоліо — Submarine Creative Agency",
     "Портфоліо Submarine Creative Agency: стратегія, креатив, SMM та інфлюенс-маркетинг з 2018 року.",
     "home", HOME, home=True)
page("okko.html", "OKKO — кейс Submarine", "OKKO × Submarine: 8 років комунікації АЗК у режимі non-stop.", "okko", OKKO)
page("samokus.html", "Samokus — кейс Submarine", "Samokus × Submarine: запуск бренду морозива для собак.", "samokus", SAMOKUS)
page("kuriar.html", "Куріяр — кейс Submarine", "Куріяр × Submarine: системна присутність бренду в Instagram та Facebook.", "kuriar", KURIAR)
page("svizhyna.html", "Галицька Свіжина — кейс Submarine", "Галицька Свіжина × Submarine: свіжий погляд на м’ясний SMM для великої мережі.", "svizhyna", SVIZHYNA)
page("flexident.html", "Flexident — кейс Submarine", "Flexident × Submarine: follow the smile — навігаційна система для стоматологічної клініки.", "flexident", FLEXIDENT)
page("mamash.html", "MAMASH — кейс Submarine", "MAMASH × Submarine: стратегія, SMM, продакшн і пакування лімітованих колекцій beauty-бренду.", "mamash", MAMASH)
page("nepoborna.html", "NEPOBORNA — кейс Submarine", "NEPOBORNA × Submarine: репозиціонування бренду в чутливому контексті — SMM-guide і продакшн.", "nepoborna", NEPOBORNA)
print(f"built {len(ORDER) + 1} pages")
