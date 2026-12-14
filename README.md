# LiquidSpace Design System

Unified style guide (v5) for the website, Search & Browse, Operations and Workplace Strategist.

## Scope and the Self-Serve prototype (David, Dec 14, 2026)
The Self-Serve prototype (`~/Desktop/Self-Serve Prototype`) is a separate project and is likely to be released before v5.
It may be read as a reference (the audit does), but is not edited from here and is not a v5 migration target until after
its release. Its later migration is a separate step.

## v5.2 (draft for review, Dec 10, 2026)

- **Guide:** `guide/index.html`, live at https://liquidspace-design-system.vercel.app (the site root opens the guide).
- **Tokens:** `tokens/tokens.json` is the source of truth. `tokens/liquidspace.css` (CSS variables) is generated from it; `tokens/components.css` holds the component classes; `tokens/components.js` adds the behaviour: modals and side sheets, menus, toasts, tooltips, popovers, tabs, combobox, chart tooltips, carousels and feature tabs.
- **Audit (step 1):** `audit/`, at /audit/.

Rebuild after editing tokens or the guide:

```bash
python3 tokens/build.py && python3 guide/build.py
```
- **Proof screens (step 4):** `proof/`, at /proof/. The home page, Workplace Manager dashboard and Strategist portfolio restyled with v5 as complete pages, with before and after. Rebuild with `python3 proof/build.py`.

### Changes

- **v5.2 (Dec 10):** after review. New guide sections **Modals and menus** and **Tables and density**, from the v3 and v4 Operations guides and a read of Transaction Manager. One modal shell (native dialog; sizes 480, 640, 960 and record), confirms, discard check, side sheets, phone bottom sheets; one menu panel for row actions, status change, filter, sort and account menus with full keyboard support; combobox; toasts, popovers and tooltips with fixed timings; a table of what changes from today. Tables: one line per cell, detail in its own column or in Details. Density: cards as tall as their content. Proofs: no wrapping in the Strategist table, fuller cards, website mega menus and account menu on the home page.
- **v5.1 (Dec 10):** patterns from the complete proof pages added to the guide and `components.css`: key and value list, decision timeline, ranked list, person cell, link card, table footer, pull quote, carousel, testimonial, logo band, feature tabs on Deep Sea, column, donut, bar list and status breakdown charts, summary figures, and map marks.
- **v5.0.1 (Dec 10):** core and context, heading roles, quiet status, less pastel.
