# -*- coding: utf-8 -*-
"""Build the Nightshift static site.

Run from the repository root:  python3 tools/build.py
Writes HTML files next to the assets folder. No dependencies.
"""
import html as html_lib
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from content import NAV, CATS, CATS_BY_SLUG, RESOURCE_SLUGS, PRODUCT_SLUGS, TEMPLATES  # noqa: E402
from articles import ARTICLES, ARTICLES_BY_FILE  # noqa: E402

FONT_LINK = (
    '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..900;'
    '1,9..144,300..900&family=Instrument+Sans:ital,wght@0,400..700;1,400..700&family=Spline+Sans+Mono:'
    'wght@300..600&display=swap" rel="stylesheet">'
)

YEAR_NOTE = "© <span data-year>2026</span> Nightshift"


def head(title, description, og_type="website"):
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0D090B">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="{og_type}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONT_LINK}
<link rel="stylesheet" href="assets/css/site.css?v=12">
<link rel="stylesheet" href="assets/css/home.css?v=12">
<link rel="stylesheet" href="assets/css/pages.css?v=12">
<link rel="stylesheet" href="assets/css/redesign.css?v=12">
<noscript><style>.reveal{{opacity:1;transform:none}}</style></noscript>
</head>'''


def brand(href="index.html"):
    return f'<a class="brand" href="{href}" aria-label="Nightshift, home">night<em>shift</em><span class="bz" aria-hidden="true">✳</span></a>'


SEARCH_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.4 15.4 5.1 5.1"/></svg>'
CLOSE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg>'
MENU_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M3 7h18M3 12h18M3 17h18"/></svg>'


def header(active):
    def link(label, href):
        cur = ' aria-current="page"' if href == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    sections = [link(label, href) for label, href, p in NAV if not p]
    products = [link(label, href) for label, href, p in NAV if p]
    return f'''
<a class="skip" href="#main">Skip to content</a>

<div class="topline">
  <div class="wrap">
    <span>Nightshift Resource Centre</span>
    <span class="topline__mid">Independent &amp; educational · <b>18+</b> only</span>
    <span>Articles · Guides · Product information</span>
  </div>
</div>

<header class="site-head">
  <div class="wrap site-head__row">
    {brand()}
    <div class="head-tools">
      <button class="icon-btn" data-search-open aria-label="Search Nightshift" aria-haspopup="dialog">{SEARCH_SVG}</button>
      <button class="icon-btn menu-btn" data-menu-open aria-expanded="false" aria-controls="drawer" aria-label="Open menu">{MENU_SVG}</button>
    </div>
  </div>
  <div class="site-head__nav">
    <div class="wrap site-head__main">
      <nav class="mainnav" aria-label="Main sections">
        {''.join(sections)}
      </nav>
    </div>
    <div class="wrap site-head__sub">
      <nav class="mainnav mainnav--products" aria-label="Product categories">
        <span class="mainnav__label" aria-hidden="true">Products</span>
        {''.join(products)}
      </nav>
    </div>
  </div>
</header>'''


SEARCH_OVERLAY = f'''
<div class="search" data-search aria-hidden="true" role="dialog" aria-modal="true" aria-label="Search Nightshift">
  <div class="wrap search__wrap">
    <div class="search__top">
      <p class="search__brand">night<em>shift</em><i>Search the resource centre</i></p>
      <button class="icon-btn" data-search-close aria-label="Close search">{CLOSE_SVG}</button>
    </div>
    <div class="search__body">
      <label class="search__label" for="search-input">Search articles, sections and guides</label>
      <input id="search-input" type="search" placeholder="pricing, lighting, safety, lingerie…" autocomplete="off" data-search-input>
      <div class="search__suggest">
        <span>Try</span>
        <button type="button" data-q="pricing">Pricing</button>
        <button type="button" data-q="lighting">Lighting</button>
        <button type="button" data-q="safety">Safety</button>
        <button type="button" data-q="lingerie">Lingerie</button>
      </div>
      <p class="search__count" data-search-count aria-live="polite"></p>
      <ul class="search__results" data-search-results></ul>
    </div>
    <div class="search__foot">
      <span>Press Esc to close · / to open</span>
      <span>Nightshift Resource Centre</span>
    </div>
  </div>
</div>'''


def drawer(active):
    ordered = [n for n in NAV if not n[2]] + [n for n in NAV if n[2]]
    links = []
    for i, (label, href, is_product) in enumerate(ordered, 1):
        if is_product and i == len([n for n in NAV if not n[2]]) + 1:
            links.append('<p class="drawer__label">Products</p>')
        cur = ' aria-current="page"' if href == active else ""
        links.append(f'<a href="{href}"{cur}>{label} <span>{i:02d}</span></a>')
    return f'''
<div class="drawer" id="drawer" aria-hidden="true">
  <div class="drawer__top">
    {brand()}
    <button class="icon-btn" data-menu-close aria-label="Close menu">{CLOSE_SVG}</button>
  </div>
  <nav class="drawer__links" aria-label="Mobile sections">
    {''.join(links)}
  </nav>
  <div class="drawer__foot">
    <p class="newsletter__fine">Nightshift Resource Centre · 18+ only</p>
  </div>
</div>'''


AGE_GATE = f'''
<div class="agegate" data-agegate role="dialog" aria-modal="true" aria-labelledby="agegate-title" aria-describedby="agegate-desc">
  <div class="agegate__panel">
    <div class="agegate__top">
      {brand()}
      <span class="agegate__tag">Adults only · 18+</span>
    </div>
    <p class="agegate__title" id="agegate-title">Are you <em>18 or older?</em></p>
    <p class="agegate__text" id="agegate-desc">Nightshift is an educational resource about the adult content industry and adult products. It includes mature product information and is intended for adults aged 18 and over.</p>
    <p class="agegate__text">Please confirm your age to continue.</p>
    <div class="agegate__actions">
      <button class="btn btn--solid" type="button" data-age-yes>I am 18 or older <span class="arw">→</span></button>
      <button class="btn btn--ghost" type="button" data-age-no>I am under 18</button>
    </div>
    <div class="agegate__deny" hidden>
      <h2 tabindex="-1">Nightshift is for adults only.</h2>
      <p>Thank you for your honesty. Please close this page and come back when you are 18 or older.</p>
    </div>
    <p class="agegate__note">This is a self-declared age confirmation, not identity verification. It is stored in this browser only. Nightshift collects no personal details.</p>
  </div>
</div>'''


def footer():
    return f'''
<footer class="site-foot">
  <div class="wrap">
    <div class="site-foot__grid">
      <div>
        {brand()}
        <p class="site-foot__blurb">An independent resource centre for the adult content industry and adult products. Clear, educational information for adults aged 18 and over.</p>
        <span class="site-foot__badge">18+ · Adult industry resource</span>
        <p class="site-foot__note">Nightshift publishes general education, not legal, financial or medical advice. Product coverage is independent. Affiliate links, where used, are disclosed in the article that contains them.</p>
      </div>
      <div class="foot-col">
        <h4>Work &amp; craft</h4>
        <a href="business-finance.html">Business &amp; Finance</a>
        <a href="content-creation.html">Content Creation</a>
        <a href="platforms-marketing.html">Platforms &amp; Marketing</a>
        <a href="safety-wellbeing.html">Safety &amp; Wellbeing</a>
        <a href="stories-interviews.html">Stories &amp; Interviews</a>
        <a href="guides.html">Guides &amp; templates</a>
      </div>
      <div class="foot-col">
        <h4>Products &amp; care</h4>
        <a href="dildos.html">Dildos</a>
        <a href="vibrators.html">Vibrators</a>
        <a href="lubricants.html">Lubricants</a>
        <a href="lingerie.html">Lingerie</a>
      </div>
      <div class="foot-col">
        <h4>Nightshift</h4>
        <a href="about.html">About Nightshift</a>
        <a href="about.html#standards">Editorial standards</a>
        <a href="about.html#privacy">Privacy &amp; age confirmation</a>
        <a href="article.html">Featured essay</a>
        <a href="guides.html#templates">Free templates</a>
      </div>
    </div>
    <div class="site-foot__mast">
      <span>{YEAR_NOTE}</span>
      <span>Set in Fraunces, Instrument Sans &amp; Spline Sans Mono</span>
      <span>Made for adults, by adults</span>
      <a href="#main">Back to top ↑</a>
    </div>
    <div class="site-foot__word" aria-hidden="true">night<em>shift</em></div>
  </div>
</footer>'''


def shell(title, description, active, body, og_type="website", progress=False):
    prog = '<div class="progress" aria-hidden="true"></div>\n' if progress else ''
    return f'''{head(title, description, og_type)}
<body>
{AGE_GATE}
{header(active)}

<main id="main">
{body}
</main>
{footer()}
{SEARCH_OVERLAY}
{drawer(active)}
<script src="assets/js/site.js?v=11" defer></script>
</body>
</html>
'''


def sec_head(sec_id, title, aside="", dark=False, link=None, link_text="", hid=None):
    cls = "sec-head sec-head--dark reveal" if dark else "sec-head reveal"
    aside_html = ""
    if aside or link:
        aside_html = '<div class="sec-head__aside">'
        if aside:
            aside_html += aside
        if link:
            aside_html += f'<br><a class="tlink" href="{link}">{link_text} <span class="arw">→</span></a>'
        aside_html += '</div>'
    return f'''<div class="{cls}">
        <div>
          <p class="sec-head__id">{sec_id}</p>
          <h2 class="sec-head__title"{' id="' + hid + '"' if hid else ''}>{title}</h2>
        </div>
        {aside_html}
      </div>'''


def write(name, html):
    path = os.path.join(ROOT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", name)


def reading_minutes(body_html):
    """Reading time from the main prose only, at about 225 words per minute."""
    prose = []
    for m in re.finditer(r'<div class="article__main">', body_html):
        start = m.end()
        depth = 1
        for tag in re.finditer(r'<(/?)div\b[^>]*>', body_html[start:]):
            depth += -1 if tag.group(1) else 1
            if depth == 0:
                prose.append(body_html[start:start + tag.start()])
                break
    text = html_lib.unescape(re.sub(r"<[^>]+>", " ", " ".join(prose)))
    words = re.findall(r"[A-Za-z0-9][A-Za-z0-9’'\-]*", text)
    return max(1, math.ceil(len(words) / 225))


def article_minutes(body_file):
    with open(os.path.join(HERE, body_file), encoding="utf-8") as f:
        return reading_minutes(f.read())


def plain_title(html_title):
    return html_lib.unescape(re.sub(r"<[^>]+>", "", html_title))


# =====================================================================
# HOME
# =====================================================================

def build_home():
    essay_min = article_minutes(ARTICLES_BY_FILE["article.html"]["body_file"])
    rc_cards = []
    for i, slug in enumerate(RESOURCE_SLUGS, 1):
        c = CATS_BY_SLUG[slug]
        rc_cards.append(f'''<a class="rcard reveal" style="--d:{(i - 1) % 3 * 70}ms" href="{c['slug']}.html">
          <span class="rcard__k">Section {i:02d} · {c['kicker']}</span>
          <span class="rcard__t">{c['name']}</span>
          <span class="rcard__d">{c['deck']}</span>
          <span class="rcard__go">Open section <span class="arw">→</span></span>
        </a>''')
    rc_cards.append('''<a class="rcard reveal" style="--d:140ms" href="guides.html">
          <span class="rcard__k">Section 06 · Downloads</span>
          <span class="rcard__t">Guides &amp; templates</span>
          <span class="rcard__d">Six plain-text templates for pricing, leaks, boundaries, tax and custom work. Free, no account needed.</span>
          <span class="rcard__go">Open the guides <span class="arw">→</span></span>
        </a>''')

    pcards = []
    product_blurbs = {
        "dildos": "Types, shapes, sizes, materials, features, cleaning and safety.",
        "vibrators": "Designs, motors, controls, power, materials and maintenance.",
        "lubricants": "Water-based, silicone-based and hybrid, ingredients and compatibility.",
        "lingerie": "Styles, fabrics, construction, fit, care, styling and photography.",
    }
    for i, slug in enumerate(PRODUCT_SLUGS):
        c = CATS_BY_SLUG[slug]
        pcards.append(f'''<a class="pcard reveal" style="--d:{i * 70}ms" href="{c['slug']}.html">
          <div class="plate"><img src="{c['art']}" alt="{c['art_alt']}" width="1000" height="1250"></div>
          <div class="pcard__body">
            <span class="pcard__k">Product guide</span>
            <span class="pcard__t">{c['name']}</span>
            <span class="pcard__d">{product_blurbs[slug]}</span>
            <span class="pcard__go">Explore {c['name']} <span class="arw">→</span></span>
          </div>
        </a>''')

    guide_items = []
    for n, slug, title, meta, desc in TEMPLATES[:3]:
        guide_items.append(f'''<a class="guide-item" href="guides.html#templates">
            <span class="guide-item__n">{n}</span>
            <span>
              <span class="guide-item__title">{title}</span>
              <span class="guide-item__desc">{desc}</span>
              <span class="guide-item__meta"><i>TXT</i> · {meta.replace('TXT · ', '')}</span>
            </span>
          </a>''')

    body = f'''
  <section class="hero grain" aria-labelledby="hero-title">
    <div class="wrap hero__inner">
      <div class="hero__copy">
        <div class="hero__eyebrow">
          <span class="tag">Nightshift Resource Centre</span>
          <span class="issue">Featured resource · Adults 18+</span>
        </div>
        <h1 class="hero__title" id="hero-title">
          <span class="l1 thin">The business</span>
          <span class="l2">of being <em>wanted</em>.</span>
        </h1>
        <p class="hero__deck">A resource centre for adults who work in, or want to understand, the adult content industry. Clear guides on money, craft, platforms, safety and the products around them — written for people who take the work seriously.</p>
        <div class="hero__meta">
          <span class="m">Practical articles</span><span class="dot"></span>
          <span class="m">Free templates</span><span class="dot"></span>
          <span class="m">Product information</span>
        </div>
        <div class="hero__cta">
          <a class="btn btn--solid" href="article.html">Read the featured essay <span class="arw">→</span></a>
          <a class="tlink" href="#categories">Explore all categories <span class="arw">→</span></a>
        </div>
      </div>

      <div class="hero__figure reveal" data-parallax>
        <figure class="hero__plate">
          <div class="plate plate--crop-top">
            <img src="assets/art/window.svg" alt="Low-key portrait study: a figure seen from behind, lit by slatted window light and the warm edge of a lamp." width="1000" height="1250">
            <figcaption class="hero__caption"><b>Featured essay</b> — What a fan is actually paying for<br>Business &amp; Finance · {essay_min} min read</figcaption>
          </div>
        </figure>
      </div>
    </div>

    <div class="hero__rail">
      <div class="wrap">
        <a class="rail-item" href="article.html">
          <span class="rail-item__n">01</span>
          <span>
            <span class="rail-item__title">What a fan is actually paying for</span>
            <span class="rail-item__cat">Business &amp; Finance — {essay_min} min</span>
          </span>
        </a>
        <a class="rail-item" href="guides.html">
          <span class="rail-item__n">02</span>
          <span>
            <span class="rail-item__title">Six free templates for the practical parts of the job</span>
            <span class="rail-item__cat">Guides — downloads</span>
          </span>
        </a>
        <a class="rail-item" href="dildos.html">
          <span class="rail-item__n">03</span>
          <span>
            <span class="rail-item__title">Dildos, Vibrators, Lubricants and Lingerie</span>
            <span class="rail-item__cat">Product guides — four sections</span>
          </span>
        </a>
      </div>
    </div>
  </section>

  <div class="marquee" aria-hidden="true">
    <div class="marquee__track">
      <div class="marquee__seq">
        <span>Attention is a business. Treat it like one.</span><i>✳</i>
        <span>Charge like a professional. Rest like a human.</span><i>✳</i>
        <span>Nobody buys a fantasy from someone who isn’t there.</span><i>✳</i>
      </div>
    </div>
  </div>

  <section class="section section--cream" id="categories" aria-labelledby="cat-h">
    <div class="wrap">
      {sec_head('No. 01 <i>/</i> Work &amp; craft', 'Start with <em>the work</em>', 'Five sections on the business and craft of adult content, plus the guides you can download and use today.', link='guides.html', link_text='All guides &amp; templates', hid='cat-h')}
      <div class="rcards">
        {''.join(rc_cards)}
      </div>
    </div>
  </section>

  <section class="section product-band grain" id="products" aria-labelledby="prod-h">
    <div class="wrap">
      {sec_head('No. 02 <i>/</i> Product guides', 'Products, <em>explained</em>', 'Four independent product categories. Each covers types, materials, features, compatibility and care as content is published.', dark=True, hid='prod-h')}
      <div class="pcards">
        {''.join(pcards)}
      </div>
    </div>
  </section>

  <section class="section section--paper" aria-labelledby="lead-h">
    <div class="wrap">
      {sec_head('No. 03 <i>/</i> Featured resource', 'Read the <em>featured essay</em>', 'The featured essay on pricing creative work, plus full guides in Content Creation, Platforms &amp; Marketing and Safety &amp; Wellbeing.', link='business-finance.html', link_text='Business &amp; Finance', hid='lead-h')}
      <div class="lead">
        <div class="lead__media reveal">
          <span class="lead__badge">Business &amp; Finance / Essay</span>
          <div class="plate plate--crop-low">
            <img src="assets/art/drapery.svg" alt="Wine-coloured silk in low light, folds catching a narrow band of warm light." width="1800" height="1150">
          </div>
          <div class="lead__cap">
            <p class="caption">Winter set, studio still. <b>Silk study no. 3</b></p>
            <p class="caption" style="text-align:right">Original<br>illustration</p>
          </div>
        </div>
        <div class="lead__body reveal" style="--d:120ms">
          <p class="kicker kicker--wine">Business &amp; Finance — Essay</p>
          <h3 class="lead__title">What a fan is <em>actually</em> paying for</h3>
          <p class="lead__excerpt">It isn’t the photograph. It’s the eight minutes in which someone is thinking only about you. A pricing essay for people who hate the word “pricing”.</p>
          <div class="lead__byline">
            <span class="av">N</span>
            <span>Words by <b>Nightshift editorial</b><br>Illustration by the Nightshift studio</span>
          </div>
          <div class="lead__actions">
            <a class="btn btn--wine" href="article.html">Read the essay <span class="arw">→</span></a>
            <span class="lead__read">{essay_min} min read</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--cream" aria-labelledby="guide-h">
    <div class="wrap">
      {sec_head('No. 04 <i>/</i> The Field Guide', 'Useful <em>by design</em>', 'Templates, scripts and calculators you can open, edit and keep. No account needed, no email required.', link='guides.html', link_text='Open the Field Guide', hid='guide-h')}
      <div class="guide">
        <div class="guide__media reveal">
          <div class="plate">
            <img src="assets/art/studio.svg" alt="A quiet work desk at night: books, a mug, a notebook and a phone glowing warmly under a lamp." width="1800" height="1150">
          </div>
          <span class="guide__note">The desk, 2:09 a.m. — everything you need, nothing you don’t</span>
        </div>
        <div class="guide__list reveal" style="--d:100ms">
          {''.join(guide_items)}
        </div>
      </div>
    </div>
  </section>

  <section class="section section--wine-deep grain" aria-labelledby="about-h">
    <div class="wrap">
      <div class="interview" style="grid-template-columns:minmax(0,4fr) minmax(0,8fr)">
        <div class="interview__media reveal" style="max-width:420px">
          <div class="plate plate--crop-top">
            <img src="assets/art/room.svg" alt="A dressing-room mirror ringed with warm bulbs, reflected light on a dark table." width="1000" height="1250">
          </div>
        </div>
        <div class="reveal" style="--d:120ms">
          <p class="kicker kicker--champagne">About Nightshift</p>
          <h2 class="sec-head__title" id="about-h" style="margin:.5em 0 .55em">An independent resource, <em style="color:var(--champagne)">not an agency</em>.</h2>
          <p class="interview__text" style="max-width:36rem">Nightshift exists to answer the useful questions about the adult content industry and adult products: money, craft, platforms, safety and the things people buy. We are not an agency, a platform or a shop. The information is free, and it is written for adults.</p>
          <a class="btn btn--ghost" href="about.html">About Nightshift <span class="arw">→</span></a>
        </div>
      </div>
    </div>
  </section>
'''
    write("index.html", shell(
        "Nightshift — The business of being wanted",
        "Nightshift is a resource centre for the adult content industry and adult products: articles, free guides and product information for adults aged 18 and over.",
        "index.html", body))


# =====================================================================
# CATEGORY PAGES
# =====================================================================

def build_category(c):
    published_html = ""
    if c["published"]:
        cards = []
        for p in c["published"]:
            art = ARTICLES_BY_FILE[p["href"]]
            meta = [art["format"], f"{article_minutes(art['body_file'])} min read"]
            if p.get("feature"):
                pts = "".join(f"<li>{x}</li>" for x in p.get("points", []))
                cards.append(f'''<a class="cat-feature reveal" href="{p['href']}">
        <div class="plate plate--crop-low">
          <img src="{p['img']}" alt="{p['alt']}" width="1800" height="1150">
        </div>
        <div class="cat-feature__body">
          <p class="kicker kicker--wine">{p['kicker']}</p>
          <h3 class="cat-feature__title">{p['title']}</h3>
          <p class="cat-feature__desc deck" style="margin-bottom:1.4em">{p['desc']}</p>
          <div class="cat-meta">{' <i>·</i> '.join('<span>' + m + '</span>' for m in meta)}</div>
          <div class="feature-list">
            <p class="feature-list__label">{p.get('points_label', 'In this article')}</p>
            <ul>{pts}</ul>
          </div>
          <p style="margin-top:1.4em"><span class="tlink">{p['cta']} <span class="arw">→</span></span></p>
        </div>
      </a>''')
        published_html = f'''
      <div style="margin-bottom:clamp(34px,4.4vw,56px)">
        {sec_head('01 <i>/</i> Published now', 'In this <em>section</em>', 'Full articles published on Nightshift.')}
        {''.join(cards)}
      </div>'''
    elif c.get("empty"):
        e = c["empty"]
        paras = "".join(f"<p>{p}</p>" for p in e["body"])
        published_html = f'''
      {sec_head('01 <i>/</i> Published now', 'What is <em>published</em>', 'An honest note about what exists in this section today.')}
      <div class="empty-note reveal">
        <div>
          <p class="empty-note__k">{e['kicker']}</p>
          <h3 class="empty-note__t">{e['title']}</h3>
        </div>
        <div>
          {paras}
          <p style="margin-top:1.1em"><a class="tlink" href="{e['link_href']}">{e['link_text']} <span class="arw">→</span></a></p>
        </div>
      </div>'''

    topics = "".join(
        f'<div class="topic"><span class="topic__n">{i:02d}</span><div><h3 class="topic__t">{t}</h3><p class="topic__d">{d}</p></div></div>'
        for i, (t, d) in enumerate(c["topics"], 1)
    )
    related = "".join(
        f'''<a class="relcard reveal" style="--d:{i * 70}ms" href="{href}">
          <span class="relcard__k">{k}</span>
          <span class="relcard__t">{t}</span>
          <span class="relcard__d">{d}</span>
        </a>''' for i, (k, t, d, href) in enumerate(c["related"])
    )
    disclosure = ""
    if c.get("disclosure"):
        disclosure = f'<p class="disclosure reveal"><b>Disclosure</b><span>{c["disclosure"]}</span></p>'

    if c["published"]:
        count = len(c["published"])
        stat = f"{count} article" + ("" if count == 1 else "s")
        pub_label = "Published now"
    else:
        stat = "In preparation"
        pub_label = "Articles"

    body = f'''
  <header class="cat-head grain {c['theme']}">
    <div class="wrap">
      <nav class="cat-head__crumbs" aria-label="Breadcrumb">
        <a href="index.html">Nightshift</a><span>/</span><span>{'Product guides' if c.get('product') else 'Sections'}</span><span>/</span><span>{c['name']}</span>
      </nav>
      <div class="cat-head__grid">
        <div>
          <p class="kicker kicker--champagne">{c['kicker']}</p>
          <h1 class="cat-head__title">{c['h1']}</h1>
          <p class="cat-head__deck">{c['deck']}</p>
        </div>
        <div class="cat-head__aside">
          <div><span class="k">{pub_label}</span><span class="v">{stat}</span></div>
          <div><span class="k">Coverage</span><span class="v">{len(c['topics'])} planned topics</span></div>
          <div><span class="k">Audience</span><span class="v">Adults 18+</span></div>
        </div>
      </div>
    </div>
  </header>

  <section class="section section--paper" aria-labelledby="intro-h">
    <div class="wrap">
      <div class="cat-intro reveal">
        <h2 class="cat-intro__lead" id="intro-h">{c['lead']}</h2>
        <div class="cat-intro__body">
          {''.join(f'<p>{p}</p>' for p in c['intro'])}
          <p class="note-line">Nightshift publishes general education. It is not a substitute for advice from a qualified professional in your country.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--cream" aria-labelledby="cov-h">
    <div class="wrap">
      {published_html}
      {sec_head('02 <i>/</i> Planned coverage', c['topics_title'], c['topics_aside'], hid='cov-h')}
      <div class="topics reveal">
        {topics}
      </div>
      {disclosure}
    </div>
  </section>

  <section class="section section--bone" aria-labelledby="rel-h">
    <div class="wrap">
      {sec_head('03 <i>/</i> Keep going', c['related_title'], c['related_aside'], hid='rel-h')}
      <div class="relcards">
        {related}
      </div>
    </div>
  </section>
'''
    slug = c["slug"]
    write(f"{slug}.html", shell(
        f"{c['name']} — Nightshift",
        c["deck"],
        f"{slug}.html", body))


# =====================================================================
# GUIDES
# =====================================================================

def build_guides():
    tpls = []
    for i, (n, fname, title, meta, desc) in enumerate(TEMPLATES):
        tpls.append(f'''<a class="tpl reveal" style="--d:{(i % 3) * 60}ms" href="assets/downloads/{fname}" download>
          <div class="tpl__top"><span class="tpl__n">{n}</span><span class="tpl__type">{meta}</span></div>
          <h3 class="tpl__t">{title}</h3>
          <p class="tpl__d">{desc}</p>
          <span class="tpl__cta">Download <span class="arw">↓</span></span>
        </a>''')

    body = f'''
  <header class="cat-head grain cat-head--aubergine">
    <div class="wrap">
      <nav class="cat-head__crumbs" aria-label="Breadcrumb">
        <a href="index.html">Nightshift</a><span>/</span><span>Guides</span><span>/</span><span>Guides &amp; templates</span>
      </nav>
      <div class="cat-head__grid">
        <div>
          <p class="kicker kicker--champagne">Guides · Downloads</p>
          <h1 class="cat-head__title">Guides &amp; <em>templates</em></h1>
          <p class="cat-head__deck">Plain-text templates, scripts and worked examples for the practical parts of the job. Free to download, editable, and no account required.</p>
        </div>
        <div class="cat-head__aside">
          <div><span class="k">Templates</span><span class="v">Six</span></div>
          <div><span class="k">Format</span><span class="v">Plain text</span></div>
          <div><span class="k">Access</span><span class="v">Free</span></div>
        </div>
      </div>
    </div>
  </header>

  <section class="section section--paper" aria-labelledby="start-h">
    <div class="wrap">
      {sec_head('01 <i>/</i> Start here', 'The first <em>three hours</em>', 'Before you buy a light, a course or a second phone. Three documents that will do more for your month than another posting schedule.', hid='start-h')}
      <div class="steps">
        <div class="step reveal">
          <span class="step__n">01</span>
          <h3 class="step__t">Write the rate card</h3>
          <p class="step__d">One page. Everything you sell, in order of how much you enjoy it. If a service makes you sigh, it is priced too low or it should not exist.</p>
          <a class="tlink" href="#templates">Get the template <span class="arw">→</span></a>
        </div>
        <div class="step reveal" style="--d:80ms">
          <span class="step__n">02</span>
          <h3 class="step__t">Read the payout statement</h3>
          <p class="step__d">Once, with the document open and the set-aside sheet beside it. Fees and currency losses are spread across several lines, and they are easy to miss.</p>
          <a class="tlink" href="#templates">The set-aside sheet <span class="arw">→</span></a>
        </div>
        <div class="step reveal" style="--d:160ms">
          <span class="step__n">03</span>
          <h3 class="step__t">Decide the no</h3>
          <p class="step__d">What you will not do, at any price, and how you will say it. Written on a calm day, it becomes usable on a bad one.</p>
          <a class="tlink" href="#scripts">Take the scripts <span class="arw">→</span></a>
        </div>
      </div>
    </div>
  </section>

  <section class="interlude grain" aria-label="A note on templates">
    <div class="wrap interlude__grid">
      <div class="plate plate--crop-low">
        <img src="assets/art/glass.svg" alt="A glass of red wine on a dark table, lit from one side." width="1800" height="1350">
      </div>
      <div>
        <p class="kicker kicker--champagne">An aside</p>
        <p class="interlude__q">“A template is a decision you only have to make once, on a day when you had the time.”</p>
        <p class="interlude__c">Nightshift Field Guide</p>
      </div>
    </div>
  </section>

  <section class="section section--cream" id="templates" aria-labelledby="tpl-h">
    <div class="wrap">
      {sec_head('02 <i>/</i> The documents', 'Six things <em>already written</em>', 'Plain text files. Editable, printable, no account required, because a template you cannot open is a brochure.', hid='tpl-h')}
      <div class="tpl-grid">
        {''.join(tpls)}
      </div>

      <div class="ratecard reveal">
        <div>
          <p class="kicker kicker--wine">Worked example</p>
          <h3 class="ratecard__t">A rate card that <em>holds up</em></h3>
          <p class="ratecard__d">Printed and pinned above the desk, this is the whole business. Note what is missing: anything priced by the minute, and anything you would dread delivering.</p>
          <p class="ratecard__note">Figures are illustrative and before platform fees. Yours will be different, and that is the point.</p>
        </div>
        <table class="data-table data-table--card">
          <caption class="sr">Illustrative rate card lines</caption>
          <thead><tr><th scope="col">Line</th><th scope="col">Price</th><th scope="col">Time</th></tr></thead>
          <tbody>
            <tr><td>Monthly subscription</td><td class="num">£12</td><td class="num">—</td></tr>
            <tr><td>Custom set of ten</td><td class="num">£45</td><td class="num">40 min</td></tr>
            <tr><td>Single custom</td><td class="num">£18</td><td class="num">15 min</td></tr>
            <tr><td>Fifteen-minute call</td><td class="num">£30</td><td class="num">15 min</td></tr>
            <tr><td>Archive unlock</td><td class="num">£12</td><td class="num">—</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section section--dark grain" id="scripts" aria-labelledby="scr-h">
    <div class="wrap">
      {sec_head('03 <i>/</i> The scripts', 'Say it <em>once</em>, kindly', 'Copy, edit for your voice, send without apologising. Politeness is not the same as discount.', dark=True, hid='scr-h')}
      <div class="scripts">
        <div class="script reveal">
          <p class="script__label">01 — The custom you don’t want</p>
          <p class="script__body">“Not one for me, but thank you for asking — I’d rather say no than deliver something half-hearted. If it helps, the closest thing I do is [X], and it’s [price].”</p>
        </div>
        <div class="script reveal" style="--d:80ms">
          <p class="script__label">02 — The discount request</p>
          <p class="script__body">“I keep one price so nobody has to negotiate for it. What I can do is a smaller version at [price], or a three-month bundle at [price]. Both are real options, not a sales tactic.”</p>
        </div>
        <div class="script reveal" style="--d:160ms">
          <p class="script__label">03 — The boundary, again</p>
          <p class="script__body">“I’ve said this once and I won’t keep repeating it: that’s outside what I offer. If it comes up again I’ll close the conversation for the night. I’d rather keep you here than police you.”</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--bone" aria-labelledby="next-h">
    <div class="wrap">
      {sec_head('04 <i>/</i> Use the guides with', 'Where these <em>fit in</em>', 'The templates support the longer guidance in these sections.', hid='next-h')}
      <div class="relcards">
        <a class="relcard reveal" href="business-finance.html">
          <span class="relcard__k">Section · Money</span>
          <span class="relcard__t">Business &amp; Finance</span>
          <span class="relcard__d">Pricing, payouts, tax and the featured essay on what a fan is actually paying for.</span>
        </a>
        <a class="relcard reveal" style="--d:70ms" href="safety-wellbeing.html">
          <span class="relcard__k">Section · Care</span>
          <span class="relcard__t">Safety &amp; Wellbeing</span>
          <span class="relcard__d">Privacy, boundaries, leaks and support for people who work online.</span>
        </a>
        <a class="relcard reveal" style="--d:140ms" href="content-creation.html">
          <span class="relcard__k">Section · Craft</span>
          <span class="relcard__t">Content Creation</span>
          <span class="relcard__d">Planning, photography, lighting and presentation for work you are proud of.</span>
        </a>
      </div>
    </div>
  </section>
'''
    write("guides.html", shell(
        "Guides & templates — Nightshift",
        "Free plain-text templates and scripts for adult-content creators: rate card, leak plan, boundaries, tax set-aside, custom briefs and price-rise messages.",
        "guides.html", body))


# =====================================================================
# ABOUT
# =====================================================================

def build_about():
    body = f'''
  <header class="about-head grain">
    <div class="wrap">
      <p class="kicker kicker--champagne">About Nightshift</p>
      <h1 class="about-head__title">Not an agency.<br>Not a platform.<br><em>Not a fan page.</em></h1>
      <p class="about-head__deck">Nightshift is an independent resource centre for people who work in, or want to understand, the adult content industry — and for anyone exploring the products around it.</p>
      <div class="about-head__meta">
        <div><span class="k">Sections</span><span class="v">Ten</span></div>
        <div><span class="k">Templates</span><span class="v">Six</span></div>
        <div><span class="k">Access</span><span class="v">Free</span></div>
        <div><span class="k">Audience</span><span class="v">Adults 18+</span></div>
      </div>
    </div>
  </header>

  <section class="section section--paper" aria-labelledby="mani-h">
    <div class="wrap">
      {sec_head('01 <i>/</i> The idea', 'What Nightshift is <em>for</em>', 'A short note on what this site publishes, who it is for and what it does not do.', hid='mani-h')}

      <div class="manifesto reveal">
        <p class="manifesto__lead">Our subject is the business of adult content: the work, the money, the craft, the products and the people who make it. <span class="accent">Not explicit imagery.</span></p>
        <div class="manifesto__body">
          <p>Nightshift publishes practical articles, guides and product information for adults aged 18 and over. The work sections cover money, content creation, platforms, safety and first-hand stories. The product sections cover dildos, vibrators, lubricants and lingerie as consumer and fashion subjects: types, materials, features, fit, care and comparisons.</p>
          <p>There are already plenty of places that will tell you how to get rich on a subscription page. Many of them are selling something: an agency retainer, a course, a management contract with a clause you will read too late. Nightshift is simpler. It is a place that answers useful questions without asking for a cut, a sign-up or your personal details.</p>
          <p>We are not an agency, a platform or a shop. We do not manage creators and we do not sell products. Where content has not been written yet, we say so plainly. Where a section is being built, we list the coverage that is planned rather than dressing up empty pages as articles.</p>
          <p>The writing is general education, not legal, financial or medical advice. Rules, fees and product formulations change, so check current official guidance and product labels before you act on anything you read here.</p>
        </div>
      </div>

      <div class="principles">
        <div class="principle reveal">
          <span class="principle__n">01</span>
          <h3 class="principle__t">Independence</h3>
          <p class="principle__d">No platform money, no agency commissions, no sponsored “guides”. Nightshift does not currently publish affiliate links. When it does, they will be disclosed at the top of the article, and they will never decide the result of a review.</p>
        </div>
        <div class="principle reveal" style="--d:60ms">
          <span class="principle__n">02</span>
          <h3 class="principle__t">Useful before viral</h3>
          <p class="principle__d">If a piece will not help you on Monday morning, it does not belong here. We would rather be keepable than shareable.</p>
        </div>
        <div class="principle reveal" style="--d:120ms">
          <span class="principle__n">03</span>
          <h3 class="principle__t">Adults, addressed as adults</h3>
          <p class="principle__d">No coy euphemisms, no moralising, no explicit descriptions or imagery. Direct sentences about a legal industry and the products around it.</p>
        </div>
        <div class="principle reveal" style="--d:180ms">
          <span class="principle__n">04</span>
          <h3 class="principle__t">Honest about what exists</h3>
          <p class="principle__d">Only content that has actually been written is presented as published. Planned coverage is labelled as planned. Figures are labelled as examples when they are examples.</p>
        </div>
        <div class="principle reveal" style="--d:240ms">
          <span class="principle__n">05</span>
          <h3 class="principle__t">Privacy by default</h3>
          <p class="principle__d">No accounts, no cookies, no analytics and no newsletter list. The only thing Nightshift stores in your browser is your 18+ confirmation.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--wine-deep grain" aria-label="Editorial statement">
    <div class="wrap">
      <div class="interview" style="grid-template-columns:minmax(0,4fr) minmax(0,8fr)">
        <div class="interview__media reveal" style="max-width:420px">
          <div class="plate plate--crop-top">
            <img src="assets/art/room.svg" alt="A dressing-room mirror ringed with warm bulbs, reflected light on a dark table." width="1000" height="1250">
          </div>
        </div>
        <div class="reveal" style="--d:120ms">
          <p class="kicker kicker--champagne">Editorial statement</p>
          <blockquote class="interview__quote" style="margin-top:1.1em">“Independence is the product. A resource that owes a platform, an agency or a brand a favour has no business explaining <em style="color:var(--champagne)">your business to you.</em>”</blockquote>
          <div class="interview__who"><span class="line"></span><span class="mono">Nightshift editorial principles</span></div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--cream" id="standards" aria-labelledby="stand-h">
    <div class="wrap">
      {sec_head('02 <i>/</i> Editorial standards', 'How Nightshift is <em>organised</em>', 'Four parts of the site, each with a clear job and its own standards.', hid='stand-h')}
      <div class="standards">
        <div class="standard reveal">
          <span class="standard__n">01 — Work &amp; craft</span>
          <h3 class="standard__t">Five sections on the job</h3>
          <p class="standard__d">Business &amp; Finance, Content Creation, Platforms &amp; Marketing, Safety &amp; Wellbeing and Stories &amp; Interviews. Each has its own subject and its own planned coverage.</p>
        </div>
        <div class="standard reveal" style="--d:60ms">
          <span class="standard__n">02 — Products</span>
          <h3 class="standard__t">Four independent guides</h3>
          <p class="standard__d">Dildos, Vibrators, Lubricants and Lingerie are permanent sections. Reviews and comparisons will state their criteria and disclose any affiliate links at the top.</p>
        </div>
        <div class="standard reveal" style="--d:120ms">
          <span class="standard__n">03 — Guides</span>
          <h3 class="standard__t">Free, usable templates</h3>
          <p class="standard__d">Six plain-text templates that open in any editor or print cleanly. No account, no email address and no paywall.</p>
        </div>
        <div class="standard reveal" style="--d:180ms">
          <span class="standard__n">04 — Corrections</span>
          <h3 class="standard__t">Fixed in public</h3>
          <p class="standard__d">Errors are corrected as soon as they are found. You can report a problem through the project repository linked below.</p>
        </div>
      </div>

      <p class="reveal" style="margin-top:clamp(22px,2.6vw,32px);display:flex;gap:12px 28px;flex-wrap:wrap">
        <a class="tlink" href="guides.html">Start with the guides <span class="arw">→</span></a>
        <a class="tlink" href="article.html">Read the featured essay <span class="arw">→</span></a>
        <a class="tlink" href="dildos.html">Browse product guides <span class="arw">→</span></a>
      </p>

      <div class="cat-note reveal" style="margin-top:clamp(34px,4vw,54px)" id="privacy">
        <h2 class="cat-note__t">Privacy &amp; <em>age confirmation</em></h2>
        <div>
          <p>Nightshift is intended for adults aged 18 and over. Before you enter the site, you confirm that you are at least 18. This is a self-declared confirmation, not formal identity verification, and it does not collect your name, date of birth or any other personal detail. The confirmation is stored in this browser only so that returning visitors are not asked again.</p>
          <p>Nightshift does not use accounts, cookies, analytics or tracking scripts. It loads fonts from Google Fonts and stores nothing else in your browser. Product information on the site is general education; it is not medical, legal or financial advice.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="colophon" aria-labelledby="colo-h">
    <div class="wrap">
      <div>
        <h3 id="colo-h">Colophon</h3>
        <p>Nightshift is set in Fraunces, drawn by Undercase Type, with Instrument Sans for body text and Spline Sans Mono for small print and labels.</p>
        <p>The artwork is original vector illustration made for this site. There is no photographic imagery, no stock library and no tracking.</p>
      </div>
      <div>
        <h3>Corrections &amp; project</h3>
        <p>Nightshift is an independent, static website. To report an error or suggest a correction, open an issue in the project repository: <a href="https://github.com/peter-ndungo/Content-Creator-Resource-Site" target="_blank" rel="noopener" style="border-bottom:1px solid rgba(169,38,75,.4);color:var(--wine)">github.com/peter-ndungo/Content-Creator-Resource-Site</a>.</p>
        <p>Nightshift publishes education about the adult content industry and adult products. It contains no explicit imagery. It is intended for readers aged 18 and over.</p>
      </div>
    </div>
  </section>
'''
    write("about.html", shell(
        "About Nightshift — an independent resource centre",
        "Nightshift is an independent resource centre for the adult content industry and adult products. What it publishes, its editorial standards, privacy and age confirmation.",
        "about.html", body))


# =====================================================================
# ARTICLE
# =====================================================================

def build_article(a):
    with open(os.path.join(HERE, a["body_file"]), encoding="utf-8") as f:
        body_html = f.read()
    minutes = reading_minutes(body_html)
    tags = "\n".join(
        f'            <a href="{a["section_slug"]}.html">{t}</a>' for t in a["tags"]
    )
    related = "\n".join(
        f'''        <a class="relcard reveal" style="--d:{i * 70}ms" href="{href}">
          <span class="relcard__k">{k}</span>
          <span class="relcard__t">{t}</span>
          <span class="relcard__d">{d}</span>
        </a>''' for i, (k, t, d, href) in enumerate(a["related"])
    )
    body = f'''
  <article>
    <header class="art-head grain">
      <div class="wrap">
        <div class="art-head__top">
          <nav class="art-head__crumbs" aria-label="Breadcrumb">
            <a href="index.html">Nightshift</a><i>/</i>
            <a href="{a['section_slug']}.html">{a['section_name']}</a><i>/</i>
            <span>{a['format']}</span>
          </nav>
          <div class="art-head__share">
            <span>Share</span>
            <a href="#" data-share="x" target="_blank" rel="noopener" aria-label="Share on X">X</a>
            <a href="#" data-share="in" target="_blank" rel="noopener" aria-label="Share on LinkedIn">in</a>
            <button type="button" data-copy aria-label="Copy link"><svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="4" y="4" width="11" height="11" rx="1.5"/><rect x="9" y="9" width="11" height="11" rx="1.5"/></svg></button>
          </div>
        </div>

        <div class="art-head__grid">
          <div>
            <p class="kicker kicker--champagne">{a['kicker']}</p>
            <h1 class="art-head__title">{a['title']}</h1>
            <p class="art-head__stand">{a['stand']}</p>
          </div>
          <div class="art-head__side">
            <dl>
              <div><dt>Words by</dt><dd>Nightshift editorial</dd></div>
              <div><dt>Section</dt><dd>{a['section_name']}</dd></div>
              <div><dt>Format</dt><dd>{a['format']}</dd></div>
              <div><dt>Reading time</dt><dd>{minutes} minutes</dd></div>
            </dl>
          </div>
        </div>
      </div>

      <div class="wrap art-hero">
        <figure>
          <div class="plate plate--crop-low">
            <img src="{a['image']}" alt="{a['image_alt']}" width="1800" height="1150">
          </div>
          <figcaption class="art-hero__cap">
            <p class="caption caption--light"><b>Above</b> — {a['image_caption']}</p>
            <p class="caption caption--light">{a['section_name']}</p>
          </figcaption>
        </figure>
      </div>
    </header>

    <div class="article">
      <div class="wrap article__grid">
{body_html}
        <div class="art-end">
          <div class="art-author">
            <span class="mono-av">N</span>
            <div>
              <b>Nightshift editorial</b>
              <p>Words by the Nightshift editorial team. Nightshift publishes educational articles and guides about the adult content industry.</p>
            </div>
          </div>
          <nav class="art-tags" aria-label="Article tags">
{tags}
          </nav>
        </div>
      </div>
    </div>
  </article>

  <section class="section section--cream" aria-labelledby="rel-h">
    <div class="wrap">
      {sec_head('Keep going', 'Next on <em>Nightshift</em>', a['related_aside'], hid='rel-h')}
      <div class="relcards">
{related}
      </div>
    </div>
  </section>
'''
    write(a["file"], shell(
        f"{plain_title(a['title'])} — Nightshift",
        a["description"],
        f"{a['section_slug']}.html", body, og_type="article", progress=True))


def main():
    build_home()
    for c in CATS:
        build_category(c)
    build_guides()
    build_about()
    for a in ARTICLES:
        build_article(a)


if __name__ == "__main__":
    main()
