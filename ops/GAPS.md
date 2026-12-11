# Operations restyle: where the v5.2 guide had no answer

Dec 11, 2026. I applied v5.2 (Compact) to the sales demo's app pages: Workplace Manager, License Administrator and Transaction Manager. That's branch `ops-v5` in the demo repo, d8a9d03. Every page, modal, menu and overlay moved onto one modal shell, one menu panel, one confirm and one toast. These are the questions the guide didn't answer, with what the demo did for each. Each one needs a ruling in the guide.

Workplace Strategist (Portfolio Compiler, Scenario Modeler, Hub Locator) isn't in the demo repo. It lives in its own app, `dawhiteus/workplacestrategist`, deployed as workplacestrategist-internal, and isn't covered here.

**P1**: it changes how every page looks or behaves. **P2**: a pattern several pages need. **P3**: small, or only one page.

| # | Area | Question the guide leaves open | What the demo does | Priority |
|---|---|---|---|---|
| 1 | Density | Modals, menus, toasts and side sheets render in a portal, outside `.ls-compact`, so they fall back to Comfortable (48px controls) | Restates the Compact values on `.ls-dlg`, `.ls-dd`, `.ls-side`, tooltips and toasts while an app page is open. The guide should say that layers take the density of the page that opened them | P1 |
| 2 | App shell | No phone pattern for the app sidebar; at 375px the 244px sidebar left pages about 130px | Under 768px the sidebar is hidden; a 56px top bar with a menu button opens it as a left sheet (Escape, focus trap, closes on navigation) | P1 |
| 3 | Forms | Radius of inputs and selects: components.css uses 10 (`--ls-radius-md`), buttons use 6, and the prose doesn't say | Inputs and selects 10, buttons 6, as in components.css | P2 |
| 4 | Status | Pipeline stages (Intake, Evaluation, Proposal, Contracting) were coloured like statuses: amber read as a warning, purple as an accent | Stages share one quiet Ocean tint; green, amber and red are kept for real status (active, due, overdue) | P2 |
| 5 | Tables | How sortable column headers look (icon, active state, direction) | Header text is a button with a small sort icon (Requirements and Tasks) | P2 |
| 6 | Tables | "One line per cell" vs cells with two facts (a date plus "in 30 days") | One line: the second fact follows in muted text | P2 |
| 7 | Modals | A record modal whose tabs save instantly, with one tab (Overview) that needs Save | Footer shows Cancel and Save changes on Overview; on instant-save tabs, Close with a note that changes save as you make them | P2 |
| 8 | Confirms | Should removals inside a modal offer Undo, as list pages do? | List pages: confirm, then a toast with Undo. Inside the requirement modal: confirm only, because Undo could overwrite later edits | P2 |
| 9 | Confirms | Does a payment action ("Initiate payment") need a confirm? | Left as is (no confirm); needs a ruling | P2 |
| 10 | Forms | Inline field errors outside `.ls-field` (custom field layouts) | An error message directly under the control | P3 |
| 11 | Forms | Long option lists (Country): native select or a combobox? | Native select for now | P3 |
| 12 | AI | No accent or pattern for agent (AI) surfaces now that teal is gone | A quiet wash strip with an Ocean icon; the Data Assistant is a Deep Sea pill launcher and a non-modal panel (Escape closes it, bottom sheet on phones) | P2 |
| 13 | Layout | Master-detail list (a team list beside the selected team) | A list card beside the detail card; the selected row is tinted; stacks on phones | P3 |
| 14 | Modals | A vertical timeline inside a modal | A simple dot-and-line timeline in the modal body | P3 |
| 15 | Charts | Colour rules for charts with more than two series (Reservations has five) | Ocean shades, and dashed lines for the "spend" series | P3 |
| 16 | Data | No token for rating stars | Uses the amber status dot colour | P3 |
| 17 | Writing | "British-neutral" spelling is ambiguous (enrolment, programme, licence) | British spellings in new copy | P3 |
| 18 | Buttons and callouts | How wide a call-to-action button should be, and how a recommendation with an action should look (Strategist stretched buttons across the page and kept a green box for a fact that doesn't change) | **In the guide (76997cd).** Buttons size to their label; full width only on phones, bottom sheets and narrow cards. Callout: `.ls-alert` with one action at the right, a dismiss button, and a neutral variant for recommendations; facts that don't change are a meta line | Done |
| 19 | Layout | Whether a dark full-screen step is allowed (Workplace Strategist intake for Portfolio Compiler and Scenario Modeler) | **Decided by David: allowed, in Deep Sea.** A full-screen intake step may use a Deep Sea ground with light text; the rest of the app stays light. The guide should say so | Decided |
