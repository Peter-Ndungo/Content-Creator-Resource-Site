# Nightshift

An independent magazine design prototype about the business of the adult creator economy
(18+). Issue 07 · Winter 2026.

Static HTML, CSS and JavaScript. No build step, no dependencies, no tracking.

> **This is a demonstration edition.** The masthead, bylines, quotes and figures are
> invented; the editorial thinking is real. See the note in the footer of any page.

## Run it

```sh
python3 tools/preview.py        # static server, no-store headers
```

Then open <http://localhost:12000/>. Edits show on reload; there is no build step.

## Pages

| Page | What it is |
| --- | --- |
| `index.html` | Cover: lead essay, departments, numbers, interview, Field Guide, archive |
| `article.html` | Feature essay — "What a fan is actually paying for" |
| `category.html` | The Ledger — department archive with working category filters |
| `guide.html` | The Field Guide — downloadable templates, scripts and checklists |
| `about.html` | Publication manifesto |

## Structure

```
assets/css/site.css      design tokens, reset, header, footer, drawer, buttons
assets/css/home.css      homepage sections, hero, marquee, numbers, newsletter
assets/css/pages.css     article, category, guide, about
assets/js/site.js        reveal, parallax, drawer, search overlay, filters,
                         share intents, copy link, newsletter
assets/art/*.svg         original art-direction plates
assets/downloads/*.txt   the six Field Guide templates (real files, real content)
```

## Notes

- Design tokens, typography scale and QA commands live in [AGENTS.md](AGENTS.md).
- Search is a client-side index in `assets/js/site.js`; add new articles there too.
- Accessibility target: zero axe-core WCAG 2 A/AA violations, no horizontal scroll at
  390 / 1024 / 1440 px.
