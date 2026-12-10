# LiquidSpace Design System

Unified style guide (v5) for the website, Search & Browse, Operations and Workplace Strategist.

## v5.1 (draft for review, Dec 10, 2026)

- **Guide:** `guide/index.html`, live at https://liquidspace-design-system.vercel.app (the site root opens the guide).
- **Tokens:** `tokens/tokens.json` is the source of truth. `tokens/liquidspace.css` (CSS variables) is generated from it; `tokens/components.css` holds the component classes; `tokens/components.js` (optional) adds chart tooltips, carousels and feature tabs.
- **Audit (step 1):** `audit/`, at /audit/.

Rebuild after editing tokens or the guide:

```bash
python3 tokens/build.py && python3 guide/build.py
```
- **Proof screens (step 4):** `proof/`, at /proof/. The home page, Workplace Manager dashboard and Strategist portfolio restyled with v5 as complete pages, with before and after. Rebuild with `python3 proof/build.py`.

### Changes

- **v5.1 (Dec 10):** patterns from the complete proof pages added to the guide and `components.css`: key and value list, decision timeline, ranked list, person cell, link card, table footer, pull quote, carousel, testimonial, logo band, feature tabs on Deep Sea, column, donut, bar list and status breakdown charts, summary figures, and map marks.
- **v5.0.1 (Dec 10):** core and context, heading roles, quiet status, less pastel.
