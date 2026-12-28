# Nightshift — working notes

An independent magazine prototype about the business of the adult creator economy.
Static HTML/CSS/JS, no build step, no dependencies.

## Run

Live preview: **https://work-1-egizpevemlzdlrib.prod-runtime.all-hands.dev/**
(port 12000 of this sandbox; changes appear on reload, no build step).

```sh
python3 tools/preview.py           # http.server + Cache-Control: no-store
```

Plain fallback, if that script is gone (browsers may cache CSS — hard-refresh):

```sh
python3 -m http.server 12000 --bind 0.0.0.0
```

Pages: `index.html`, `article.html`, `category.html`, `guide.html`, `about.html`.

## Structure

```
assets/
  css/site.css      tokens, reset, header, footer, drawer, buttons
  css/home.css      homepage sections, hero, marquee, numbers, newsletter, footer wordmark
  css/pages.css     article, category, guide, about, shared section furniture
  js/site.js        reveal, parallax, drawer, search overlay, newsletter,
                    filters, share intents, copy link
  art/*.svg         original art-direction plates (window, drapery, studio, room, sheer, glass)
  downloads/*.txt   the six Field Guide templates (real files, real content)
  favicon.svg
```

Search is a client-side index in `site.js` (title, section, minutes, keywords).
When adding an article, add it to that array too.

## Design system

- Colour tokens in `site.css` `:root` — ink `#0D090B`, wine `#4C1524`, aubergine
  `#2A1220`, cream `#FBF7F0`, cream-2 `#EFE6D8`, champagne `#DBBF61`, raspberry `#A9264B`.
  Champagne is for dark grounds; wine/raspberry for text on light.
- Type: Fraunces (display, always italic for accent words), Instrument Sans (body),
  Spline Sans Mono (metadata, labels, captions). Small caps are mono uppercase with
  `.1–.2em` tracking.
- Section rhythm alternates dark (ink/aubergine/wine) and light (cream/paper/bone).
  Sections use `.section` + `.section--cream|paper|bone|dark|aubergine|wine`.
- Images are treated as `figure.plate` with `--crop-high/--crop-low` and
  `--tone-wine` duotone variants. Avoid adding photographic or AI imagery; extend the
  SVG art library instead.
- Typographic plates (`.plate--type`) are used in card rails/archives to break up imagery.

## Conventions

- British English, sentence case, no exclamation marks, no marketing superlatives.
- Copy is credible and specific (numbers, scripts, sources). Keep placeholders like
  `#` links limited to share actions and template downloads.
- Always add `aria-label`s to icon-only buttons; keep focus states intact.
- Test at 1440, 1024 and 390 px; no horizontal scroll.

## QA

Screenshots (Playwright with system chromium):

```sh
python3 - <<'EOF'
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1440, "height": 1000})
    pg.goto("http://localhost:12000/index.html", wait_until="networkidle")
    pg.screenshot(path="/tmp/home.png", full_page=True)
    b.close()
EOF
```

Accessibility check (axe-core, WCAG 2 A/AA):

```sh
python3 - <<'EOF'
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1440, "height": 950})
    pg.goto("http://localhost:12000/index.html", wait_until="networkidle")
    pg.add_script_tag(url="https://cdn.jsdelivr.net/npm/axe-core@4.10.2/axe.min.js")
    res = pg.evaluate("async () => await axe.run(document, {runOnly:{type:'tag',values:['wcag2a','wcag2aa']}})")
    print(len(res["violations"]))
    b.close()
EOF
```

Keep it at zero. The dark-ground micro labels (`--muted` on ink) are the usual
place contrast slips; use rgba(244,238,228,.55) or higher for text under 12px.

## Honesty rules for this prototype

- The masthead, bylines, quotes and figures are invented. Every page footer carries a
  disclosure line (`.site-foot__note`); do not remove it.
- Figures in the numbers strip and the article are labelled illustrative. Do not
  introduce survey counts, sample sizes, awards, reader numbers or "nine years of"
  claims — there is no research behind them.
- Interviews are marked as composite portraits, with names changed.
- Reading times are computed at 225 words per minute from the real body text.
- One published essay exists (`article.html`). Archive entries without a page must link
  to `category.html#contents`, which explains that the rest of the issue is not written.
- Keep cross-page copy distinct: the only strings shared between pages should be chrome
  (nav, footer, newsletter stamp). Check with a sentence-level diff before committing.

## Known fixes

- `[hidden]{display:none!important}` in `site.css` is required — grid/flex cards ignore
  the `hidden` attribute otherwise, which silently broke the category filters.
