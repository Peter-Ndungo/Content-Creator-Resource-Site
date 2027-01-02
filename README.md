# Nightshift

An independent resource centre for the adult content industry and adult products (18+).
Static HTML, CSS and JavaScript. No build step required to serve, no dependencies, no tracking.

## Run it

```sh
python3 tools/preview.py        # static server on port 12000, no-store headers
# or, for the VM preview on port 3000:
python3 -m http.server 3000 --bind 0.0.0.0
```

Then open <http://localhost:12000/> (or the port 3000 preview). Edits show on reload.

## Pages

| Page | What it is |
| --- | --- |
| `index.html` | Home: intro, work sections, product categories, featured essay, guides, about |
| `business-finance.html` | Work section: pricing, payouts, tax, budgeting (has the published essay) |
| `content-creation.html` | Work section: planning, photography, lighting, editing (has a published guide) |
| `platforms-marketing.html` | Work section: platform choice, audience, promotion, analytics (has a published guide) |
| `safety-wellbeing.html` | Work section: privacy, security, boundaries, leaks, support (has a published guide) |
| `stories-interviews.html` | Work section: planned first-hand interviews |
| `dildos.html` | Product guide: types, shapes, materials, features, care |
| `vibrators.html` | Product guide: designs, motors, controls, power, care |
| `lubricants.html` | Product guide: water/silicone/hybrid, ingredients, compatibility |
| `lingerie.html` | Product guide: styles, fabrics, construction, fit, care, styling |
| `guides.html` | Field Guide: six real downloadable templates and worked examples |
| `article.html` | Published essay, "What a fan is actually paying for" (Business & Finance) |
| `planning-a-shoot.html` | Published guide, "A shoot you can finish in one evening" (Content Creation) |
| `choosing-a-platform.html` | Published guide, "Choose a platform by how you can leave it" (Platforms & Marketing) |
| `handling-a-leak.html` | Published guide, "The first 48 hours after a leak" (Safety & Wellbeing) |
| `about.html` | About, editorial standards, privacy and age confirmation |

The homepage, category pages and article pages are generated from `tools/build.py`, `tools/content.py` and `tools/articles.py`.
To change shared chrome (header, footer, age gate) or category copy, edit those and run:

```sh
python3 tools/build.py
```

Sections that do not have published articles yet show an honest note and a clearly
labelled list of planned coverage. Do not add article cards or bylines for content
that does not exist.

## Structure

```
assets/css/site.css       design tokens, reset, header, footer, buttons
assets/css/home.css       homepage sections, hero, marquee, footer wordmark
assets/css/pages.css      article, category, guide, about
assets/css/redesign.css   two-row header, cards, coverage lists, age gate, reduced motion
assets/js/site.js         age gate, reveal, parallax, drawer, search, share, copy link
assets/art/*.svg          original art-direction plates
assets/downloads/*.txt    the six Field Guide templates (real files, real content)
tools/build.py            static page generator
tools/content.py          categories, navigation, templates data
tools/articles.py         metadata for the four published articles
tools/article_body*.html  article bodies used by the generator
```

## Notes

- Design tokens, typography and QA notes live in [AGENTS.md](AGENTS.md).
- Search is a client-side index in `assets/js/site.js`; add new pages there too.
- The age gate is a self-declared 18+ confirmation stored in `localStorage`
  (`nightshift_age_confirmed`). Nothing else is stored or collected.
- No newsletter form: there is no subscription service connected.
