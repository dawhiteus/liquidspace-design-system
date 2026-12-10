# Design system audit

Step 1 of the LiquidSpace v5 design system: what each source says and does today, where they disagree, what none of them covers, and the decisions needed. No v5 choices are made here. Read on Dec 10, 2026. Open `index.html` for the visual version with swatches and screenshots.

## Summary

- Five reference sources, two families. The website (marketing guide, new home page and site, Assistant) is DM Sans, Deep Sea and Ocean Blue #00609C, blue-grey neutrals, 16px body, 6/10/16 radii and Deep Sea-tinted shadows. Operations and Strategist (ops guide v4, TM and WS builds) are Inter, #005b94, Tailwind greys, 13px body, 8/12/16 radii and black shadows.
- 35 conflicts. The ones that matter most: two primary blues, Deep Sea vs blue for the main button, DM Sans vs Inter, two grey families, three app header styles, and four AI entry points. Most of the rest follows from those.
- Neither family is internally clean. The marketing guide contradicts itself in five places; ops v4 no longer matches what TM ships (v4.1 header) and both app builds drift from it in tables, badges, stat cards and dates.
- 17 gaps. The largest are Search & Browse (no source at all), a single token architecture, density between 16px and 13px, app responsiveness and a shared data-visualisation palette.
- Not references: the current liquidspace.com home page, the current Workplace Manager and the current Search & Browse. They are the old style that v5 refreshes and supersedes. Current Search & Browse is inventoried as legacy so the migration is clear, but it is not weighed in the conflicts.
- Step 2 is done: every decision is settled (David's answers, plus design calls Claude made at his request, all open to review).
- Step 3 result: the v5.0 guide is at /guide/ (draft for review); tokens are in tokens/.

## Sources

| Key | Source | Kind | Date | Covers | Where |
|---|---|---|---|---|---|
| MKT | LiquidSpace Website Style Sheet (marketing) | Guide | Newest brand source (artifact, 2026) | Website: marketing, space type, product, host and pricing pages | claude.ai artifact RQxuWpKuTtaipgHjorFCtr: project/README.md, Patterns.md, Icon-map.md, tokens.css/json |
| WEB | New home page and website as built, with the LiquidSpace Assistant | Built | Snapshots Dec 2; Assistant purchase (.lsa-r-*) Dec 3 to 7 | Website pages and the Assistant panel, including the Teams purchase flow | liquidspace-self-serve.vercel.app/site/home (serves Self-Serve Prototype public/web/*.html, 17 pages), components/site/assistant.css, components/selfserve/selfserve.css |
| OPS4 | LiquidSpace Design System v4.0 (Operations Layer) | Guide | Sep 2026 (supersedes v3.0, Apr 2026); v4.1 header Dec 7 | Transaction Manager, License Administrator, Workplace Manager, Workplace Strategist | dawhiteus.github.io/lsoperationsstyleguide/ls-design-system-v3.html (shared link); v4.0 newer, local at ~/Desktop/lsoperationsstyleguide/ls-design-system-v4.html; v4.1 header in Self-Serve components/PageHeader.tsx |
| TM | Sales demo (Transaction Manager prototype) as built | Built | Read live, Dec 10 | Workplace Manager, License Administrator, Transaction Manager | transaction-manager-git-main…vercel.app: /workplace/dashboard (shared link), /transactions/list, /license/tracker, /workplace/dashboard |
| WS | Workplace Strategist as built | Built | Read live, Dec 10 | Portfolio Compiler, Scenario Modeler, Hub Locator | workplacestrategist-internal.vercel.app/workplace-strategist/portfolio-compiler |

Not references: the current liquidspace.com home page, the current Workplace Manager and the current Search & Browse. They will be updated with v5; their screenshots are kept in `img/` only to show what changes.

Guides were read in full. Built pages were rendered in a browser and measured with computed styles. Screenshots are in `img/`.

## 1. Inventory

### Brand and primary colour

| | Marketing guide | New website | Ops guide v4 | Sales demo | Strategist built |
|---|---|---|---|---|---|
| **Primary blue** | Ocean Blue #00609C (links, eyebrows, hero search, selected, focus) | #00609C | #005b94 "locked", scale ls-50 #e6f1f8 to ls-900 #002238 | #005b94; ls-600 #004d7d for badge/link text | #005b94; #004d7d |
| **Ink / darkest** | Deep Sea #00293A (headlines, primary buttons, footer) | #00293A | ls-900 #002238 (v4.1 page title only) | #002238 page title | — |
| **Accent** | Arctic Blue #A1DED2 (header glow, illustration bars); Arctic-20 #ECF8F6 in build only | #A1DED2, #ECF8F6 (Assistant notes, selected tiles) | Teal #00b8c4 (Strategist, agents, NEW); Purple #7c3aed (Proposal, AI hover) | #00b8c4 Strategist tile | #00b8c4 tile; #7c3aed in bars |
| **Tint** | Sky #E7EFF4 (icon tiles, chips, featured bands, 4 Sky headers) | #E7EFF4; also #EAF3F9, #F3F8FB in Assistant/Self-Serve | ls-50 #e6f1f8 (selected rows, chips, empty-state icon) | #e6f1f8; #e8f0fe | #e6f1f8; #eff6ff |
| **Page header ground** | White + 24px dot grid + Arctic 22% and green #BADF93 20% glows; Sky on 4 pages | As guide | v3 solid #005b94; v4 gradient #004A7C→#005B94→#0071B8; v4.1 white with 1px #e5e7eb rule | v4.1 white | None: 40px context bar |

### Neutrals

| | Marketing guide | New website | Ops guide v4 | Sales demo | Strategist built |
|---|---|---|---|---|---|
| **Body text** | neutral-ink #1F2D36 (subheads), neutral-body #4E5D68 (intros, cards) | #4E5D68, #1F2D36 | text-primary #374151 | #374151; #1f2937 for table first column and stat values (off-guide) | #374151 |
| **Muted text** | neutral-muted #7A8A95 (14px+, meta only) | #7A8A95 | #6b7280; disabled #9ca3af | #6b7280 | #6b7280; #9ca3af for table headers |
| **Borders** | neutral-line #DCE4E9 | #DCE4E9 (1px site, 1.5px Assistant) | #e5e7eb; strong #d1d5db; hairline #f3f4f6 | #e5e7eb, #f3f4f6, #d1d5db | #e5e7eb |
| **Quiet surface** | neutral-wash #F7F9FA | #F7F9FA | page #f8f9fa; muted #faf9f5 | #f8f9fa | #f8f9fa |
| **Illustration grey** | illustration-gray #9AA8B2 (never text) | #9AA8B2 (also used for icons, placeholders) | — | — | — |

### Status, stage and data colours

| | Marketing guide | New website | Ops guide v4 | Sales demo | Strategist built |
|---|---|---|---|---|---|
| **Success** | #1E7B3C text, #29A74A dot, #EBF5ED tint (illustrations only) | As guide in illustrations | #28a745; tint #f0fdf4 / #bbf7d0 / #15803d | #f0fdf4 / #bbf7d0 / #15803d | #059669, #047857, #ecfdf5 |
| **Warning** | #9A5B00 / #E3A23B / #FFF1DE (illustrations only) | #FFF6E5 note; #8A5A00 on #FFF1D6 tag | #ffa500 fills only; text #b45309; tint #fffbeb / #fde68a | #b45309 on #fffbeb | #d97706, #92400e, #fbbf24 |
| **Danger / error** | #B3261E / #D9534F / #FCEBEA; the only status colour allowed outside art is form errors | Assistant #C2362F border, #A42A23 text, #5C1813 on #FDF0EF; Self-Serve #B42318, #D64545 | #dc3545; tint #fef2f2 / #fecaca / #b91c1c | #b91c1c values | #dc2626 |
| **Workflow stages** | — | — | Intake #1E3A5F, Evaluation #0369A1, Proposal #7C3AED, Negotiation #EA580C, Contracting #2563EB, Execution #059669 | Intake blue tint, Evaluation amber tint, Proposal purple tint, Contracting and Execution slate tint | — |
| **Charts** | Arctic for bars and lines, one Ocean highlight, status sets only when needed | As guide | RAG thresholds ≥70 / 40–69 / <40; progress 6px (10px composite). No categorical palette | Agreement types: purple #7c3aed lease, #005b94 dedicated, light blue managed, slate virtual; Tailwind chart-1..5 #005B94 #28a745 #ffa500 #00b8c4 #dc3545 | Stacked bars purple / blue / teal / green / grey; RAG bars red / amber / green |

### Typography

| | Marketing guide | New website | Ops guide v4 | Sales demo | Strategist built |
|---|---|---|---|---|---|
| **Family** | DM Sans 400/500/600/700 | DM Sans | Inter only (v3: "DM Sans deprecated") | Inter | Inter + ui-monospace for figures |
| **Body size** | 16px / 1.6 at every width; no other paragraph size | 16px; also 13, 14, 14.5, 15, 17, 18px in use | 13px working body; 14px page subtitle | 13px | 10.5px (html root is 14px, so rem sizes shrink) |
| **Headings** | display-home 48→82, h1 40→72, h2 32→48 (clamp), h3 20/24; 700; tracking −0.035 to −0.04em | h1 67.6px at 1024, h2 41.9px, h3 20px; Assistant h 34/31px | Page title 28/700 −0.3px (v4.1: 26/700 −0.02em #002238); section 24; modal 18/600; drawer 16/600 | Title 26/700; card titles 20/600–700 | 15.75 / 17.5px |
| **Small and labels** | small 14, eyebrow 12/600 caps +0.12em Ocean, label 16/600 | Button labels 15/600 (guide 16); eyebrow 12–13/600 | Labels 13/600, hints 12, table head 11/600 caps 0.06em, badges 11/600, nav group 10/700 caps | Table head 11/600 #6b7280; badges 12/600; eyebrow 11/600 caps | Table head 10/600 #9ca3af |
| **Numerals** | Not specified | — | tabular-nums; never monospace | Proportional | Monospace |

### Spacing, layout and shape

| | Marketing guide | New website | Ops guide v4 | Sales demo | Strategist built |
|---|---|---|---|---|---|
| **Spacing scale** | 4, 8, 12, 16, 20, 24, 40, 48, 72, 88, 104 (no 32 or 64) | Mostly as guide | 4, 8, 12, 16, 20, 24, 32, 40, 48, 64 | Card padding 22×24 | Card padding 14 |
| **Container / grid** | 1200px incl. 40px gutters (1120 content); gutters 20 / 40; breakpoints 600, 1024 | As guide | content-max 1280; page padding 24 / 32; sidebar 244; AI drawer 424; right rail 300; no breakpoints | Header max-width 1440 default; content ~890–1000 | Full-bleed with 300 right rail |
| **Radii** | sm 6 buttons, md 10 inputs/search/Get demo/tabs, lg 16 cards, pill 999; Home buttons 8 | 16, 10, 6, 12, 8, pill; Assistant 10, 12, 14, 16, 28 | xs 4, sm 8, md 12 (buttons, inputs, nav), xl 16 (cards, modals), pill (v3 also lg 14) | 12 buttons; 10, 9, 8, 6 also in use; 16 cards | 14 buttons; 12, 16, pill |
| **Shadows** | Tinted Deep Sea: card 0 1px 2px .05 + 0 8px 24px .06; float; modal 0 24px 64px .28 | Card as guide plus 3 extra variants (e.g. 0 10px 30px, 0 18px 40px) | Neutral black: card 0 1px 3px .08 + 0 1px 2px .04; menu 0 4px 12px .10; modal 0 20px 60px .15; focus 0 0 0 3px rgba(0,91,148,.12) | As v4 card | None on cards |

### Shell and navigation

| | Marketing guide | New website | Ops guide v4 | Sales demo | Strategist built |
|---|---|---|---|---|---|
| **Top bar** | White sticky header, 56 / 64px, 1px line; logo, 4 menus with mega panels, Get demo, menu button | As guide | No global top bar; per-page header | None | Context bar: enterprise pill, freshness note |
| **Side navigation** | None (phone menu is full screen) | None | 244px white; product pillars with 22px tile; group headers 10/700 caps; items 13px r12; active #005b94 fill | As v4; Marketplace > Search & Browse at the end | Same component; labels differ ("Transactions" vs TM's "Requirements") |
| **Page header** | Hero: eyebrow, H1, body, search or buttons, header art | As guide | v4: gradient band, 28/700 white title, LiquidAI button rightmost. v4.1: white, Ocean eyebrow breadcrumb, 26px title, actions right | v4.1 on all three pages; no LiquidAI button | None |
| **Footer** | Deep Sea footer, 5 columns, accordions on phones | As guide | None | None | None |
| **AI entry** | LiquidSpace Assistant: custom filled sparkle, Deep Sea launcher | Launcher 56px circle bottom right; panel 624px from right, r28 | LiquidAI: zap icon, header button, 424px drawer, user bubble ls-500 r16 | Floating "Ask about this data" pill, sparkles icon | Right Analysis Panel (300px) |

### Components

| | Marketing guide | New website | Ops guide v4 | Sales demo | Strategist built |
|---|---|---|---|---|---|
| **Primary button** | Deep Sea, white, r6, 48px, 16/600, hover Ocean; Home: Ocean r8 56px; hero search Ocean r10 52px; Get demo Deep Sea r10 42px | As guide but 15px labels; Assistant: Deep Sea r12 56px 17/700, or Ocean/Deep Sea r10 52px | #005b94, r12, 30 / 36 / 40px, 13/600, hover #004d7d, pressed #003f66 | #005b94 r12 36px 13/600 | #004d7d / #005b94 r14, 25–28px, 10.5px |
| **Secondary button** | White, 1px Deep Sea border | Assistant: white, 1.5px #DCE4E9, 52px | White, 1px #d1d5db, #374151 13/500 (v3: blue outline) | White, 1px #d1d5db; "Create Collection" r10 1px #99c7e3 blue text | Transparent, 1px #66aad5, r14 |
| **Inputs** | r10, 1px line; hover muted; focus Ocean border + 15% halo; error #B3261E after submit | Assistant 50px r10 1.5px; search bar r10 with 4px Ocean 15% halo | 36px r12, #f8f9fa fill, 1px #d1d5db, labels 13/600, hints 12; styled select, never native | Filter selects 32px r8–10 | — |
| **Chips and filters** | Pill, 14px; selected Sky + 1px Ocean border + Ocean text | Assistant chips pill, 1px Ocean 45% | Filter chips r8 12/500; active ls-50 + ls-500 border; context pills 12/500 pill | Summary chips pill 12px #d1d5db with status dot | Context pill 1px #005b94 |
| **Segmented control / tabs** | Card tabs r10, selected Deep Sea. Phone and Individual/Team/Company switcher: white pill track, Deep Sea thumb | Assistant .lsa-r-seg: r12 track 1.5px, Deep Sea thumb r9 44px; panel tabs: Sky track, white thumb | Not defined (modal tabs only) | Grey track, white thumb, #004d7d 13/600, r9; underline tabs with counts | Pill thumb filled #005b94 |
| **Selectable tiles** | Not defined (selected = Sky + Ocean border) | .lsa-r-tile r12 1.5px; selected Deep Sea border + inset, #ECF8F6 ground, Deep Sea check | Not defined | — | — |
| **Cards** | White, r16, 1px line, shadow-card, 24–26 padding | As guide; Assistant r14 no shadow | White, r16, 1px #e5e7eb, shadow-card, 20 padding | r16, 22×24 padding, shadow-card | r16, 14 padding, no shadow |
| **Stat cards** | Case study stats under a 2px Deep Sea rule; illustration figure 24+/700 | As guide | Left aligned; label 11/600 caps; value 28/700 #374151; detail 12 | Label 11/600 caps; value 28–34/700 #1f2937; trend pill | Icon tile + 10px label + ~17.5px value |
| **Tables** | Pricing comparison only: Ocean ticks, Sky pill group names | As guide | Card r16; header on #f8f9fa 11/600 caps #6b7280; 13px body; 44px rows; tabular numerals | As v4 header; 53px rows; first column #1f2937 13/500; MM/DD/YYYY | Header 10/600 #9ca3af; 10.5px body; monospace figures |
| **Badges** | Tags: pill; status tags only inside illustrations | Placeholder tag r4 caps #8A5A00 on #FFF1D6 | Tinted pill: 50 fill, 200 border, 700 text, 11/600; Draft dashed (v3: solid white-text fills) | Tinted pill 12/600, 24px | Tinted pills 9–10px |
| **Modals and panels** | Log in modal 480px, Deep Sea 55% scrim, shadow-modal; full screen under 1024 | Assistant panel 624px, r28 left corners | White header with hairline, r16, 420 / 640 / 960, black 50% scrim; AI drawer 424 | — | Right rail 300 |
| **Icons** | Lucide ≥0.400, stroke 2; 16 / 20 / 24; Ocean by default; Sky tile r10 36–40; zap = Instant book | As guide; Assistant custom sparkle | Lucide stroke 2; sidebar 15, buttons 14; zap = AI, bot = agent | Lucide; sparkles for AI | Lucide |

### Motion and writing

| | Marketing guide | New website | Ops guide v4 | Sales demo | Strategist built |
|---|---|---|---|---|---|
| **Motion** | 0.15s colour, 0.2s movement; reveal 0.6s rise 24px; header art one 4s pass; reduced motion | As guide | 100 / 150 / 250ms; fade 400ms; drawer 350ms; bar fill 700ms; reduced motion | — | — |
| **Button case** | Sentence case ("Get demo", "Learn about team accounts") | Sentence case | Title Case, 1–3 words | Title Case | Title Case |
| **Dates** | Not specified | — | "Nov 7, 2025"; "May 14" in the same year | 10/15/2026 in tables (off-guide) | "December 10, 2026" |

## 2. Conflicts

Each row: what each source says, and which is newer. Sources not listed agree with a listed one or do not cover the topic.

| # | Area | Topic | Values by source | Newer / note |
|---|---|---|---|---|
| C1 | Colour | Primary blue | **Marketing guide:** #00609C Ocean Blue<br>**Ops guide v4:** #005b94 ("locked")<br>**Sales demo:** #005b94<br>**Strategist built:** #005b94 | Website guide is newer (late 2026) than ops v4 (Sep 2026). The two blues are nearly indistinguishable, so this is a naming and token question more than a visual one. |
| C2 | Colour | Colour of the primary button | **Marketing guide:** Deep Sea #00293A (Home and hero search: Ocean)<br>**New website:** Deep Sea; Assistant purchase Deep Sea<br>**Ops guide v4:** Blue #005b94<br>**Sales demo:** Blue #005b94 | Website guide newer. A customer moving from the Assistant purchase into Workplace Manager sees the main button change from near-black to blue. |
| C3 | Colour | Darkest ink and heading colour | **Marketing guide:** Deep Sea #00293A; neutral-ink #1F2D36<br>**Ops guide v4:** #374151 for headings; v4.1 title #002238<br>**Sales demo:** #002238 title, #1f2937 values, #374151 body | Four near-black values in use. v4.1 (Dec 7) already moved the app title towards Deep Sea. |
| C4 | Colour | Neutral greys | **Marketing guide:** Cool blue-greys #4E5D68, #7A8A95, #DCE4E9, #F7F9FA<br>**Ops guide v4:** Tailwind greys #374151, #6b7280, #e5e7eb, #f8f9fa | Website guide newer. The two families sit side by side in Self-Serve (Assistant then WM). |
| C5 | Colour | Accent colour | **Marketing guide:** Arctic Blue #A1DED2<br>**Ops guide v4:** Teal #00b8c4 (Strategist, agents, NEW) and Purple #7c3aed (Proposal, AI hover) | No overlap: each side has its own second colour. |
| C6 | Colour | Light blue tint | **Marketing guide:** Sky #E7EFF4<br>**New website:** #E7EFF4, #ECF8F6, #EAF3F9, #F3F8FB<br>**Ops guide v4:** ls-50 #e6f1f8<br>**Sales demo:** #e6f1f8, #e8f0fe | Same job, six values. |
| C7 | Colour | Status colours | **Marketing guide:** #1E7B3C / #9A5B00 / #B3261E sets, illustrations only (plus form errors)<br>**New website:** Errors #C2362F, #A42A23, #B42318, #D64545<br>**Ops guide v4:** #28a745 / #ffa500 (text #b45309) / #dc3545 + tints<br>**Strategist built:** #059669, #d97706, #dc2626 | Website restricts status colour to art; apps depend on it. Errors alone have five reds. |
| C8 | Colour | Workflow stage colours | **Ops guide v4:** Six hues: #1E3A5F, #0369A1, #7C3AED, #EA580C, #2563EB, #059669<br>**Sales demo:** Tints: Intake blue, Evaluation amber, Proposal purple, Contracting and Execution slate | Built TM (Dec 10) disagrees with v4 (Sep). Evaluation in amber also reads as a warning. |
| C9 | Colour | Focus ring | **Marketing guide:** README: 3px solid Ocean, 2px offset; tokens.css: Ocean at 35%<br>**Ops guide v4:** 3px rgba(0,91,148,.35) outline; inputs 0 0 0 3px .12 | The marketing guide disagrees with itself; ops v4 is self-consistent. |
| C10 | Type | Typeface | **Marketing guide:** DM Sans<br>**New website:** DM Sans (Self-Serve Getting Started also uses DM Sans headings inside WM)<br>**Ops guide v4:** Inter only; v3 (Apr 2026) deprecated DM Sans<br>**Sales demo:** Inter<br>**Strategist built:** Inter | Website guide newer and reverses the v3 decision. |
| C11 | Type | Base text size | **Marketing guide:** 16px everywhere<br>**Ops guide v4:** 13px (TM text-sm 14)<br>**Sales demo:** 13px<br>**Strategist built:** 10.5px effective (root 14px) | Different jobs (reading vs dense data), but no stated relationship between them. |
| C12 | Type | Heading style | **Marketing guide:** 700, tracking −0.035 to −0.04em, fluid clamp sizes<br>**Ops guide v4:** 28/700 −0.3px; v4.1 26/700 −0.02em<br>**Strategist built:** 15.75 / 17.5px | Different by design; no shared scale. |
| C13 | Type | Numerals | **Ops guide v4:** Tabular, never monospace<br>**Strategist built:** Monospace<br>**Sales demo:** Proportional | Both builds differ from v4. |
| C14 | Shape | Button radius | **Marketing guide:** 6 (Home 8; hero search and Get demo 10)<br>**New website:** Assistant 10 and 12<br>**Ops guide v4:** 12<br>**Strategist built:** 14 | Six values across the journey. |
| C15 | Shape | Button height | **Marketing guide:** 48 (Home 56, Get demo 42, hero search 52)<br>**New website:** Assistant 52 and 56<br>**Ops guide v4:** 30 / 36 / 40<br>**Strategist built:** 25–28 | Different densities; no shared size ladder. |
| C16 | Shape | Input height, radius and border | **Marketing guide:** r10, 1px<br>**New website:** 50px, r10, 1.5px<br>**Ops guide v4:** 36px, r12, 1px, grey fill | Self-Serve and Assistant also use 1.5px borders, which no guide lists. |
| C17 | Shape | Chip and filter radius | **Marketing guide:** Pill<br>**Ops guide v4:** Filter chips r8; context pills pill | Ops v4 uses both on purpose (table filters vs global context). |
| C18 | Shape | Card padding and shadow | **Marketing guide:** 24–26px, Deep Sea-tinted shadow<br>**New website:** Assistant r14, no shadow<br>**Ops guide v4:** 20px, black shadow<br>**Sales demo:** 22×24, black shadow<br>**Strategist built:** 14px, no shadow | Shadow tint (rgba(0,41,58) vs rgba(0,0,0)) differs on every shadow. |
| C19 | Shape | Spacing scale | **Marketing guide:** No 32 or 64; adds 72, 88, 104<br>**Ops guide v4:** Includes 32 and 64 | Easy to merge: one 4px ladder with all steps. |
| C20 | Shell | App page header | **Ops guide v4:** v3 solid blue band → v4 gradient band → v4.1 white with eyebrow (Dec 7)<br>**Sales demo:** v4.1 white<br>**Strategist built:** No header; context bar<br>**Marketing guide:** White hero with dot grid and glows | v4.1 is newest and is what TM ships, but the v4 guide still documents the gradient. WS has not adopted either. |
| C21 | Shell | AI entry point and name | **Marketing guide:** "LiquidSpace Assistant", sparkle, launcher bottom right, 624px panel<br>**Ops guide v4:** "LiquidAI", zap, header button, 424px drawer<br>**Sales demo:** "Ask about this data" floating pill, sparkles<br>**Strategist built:** Analysis Panel, 300px rail | Four treatments. The website's is newest. |
| C22 | Shell | Navigation labels | **Sales demo:** "Requirements" under Transaction Manager<br>**Strategist built:** "Transactions" for the same item | Same sidebar component, different data. |
| C23 | Components | Secondary button | **Marketing guide:** White + 1px Deep Sea border<br>**New website:** White + 1.5px #DCE4E9<br>**Ops guide v4:** White + 1px #d1d5db, grey text (v3: blue outline) | Three styles. |
| C24 | Components | Selected state | **Marketing guide:** Sky ground + Ocean border + Ocean text<br>**New website:** Tiles: Deep Sea border + #ECF8F6 ground; segments: Deep Sea thumb<br>**Ops guide v4:** ls-50 + ls-500 border; nav: solid blue fill<br>**Sales demo:** Segment: white thumb, blue text<br>**Strategist built:** Segment: solid blue thumb | Even the newest website build differs from its guide. |
| C25 | Components | Segmented control | **Marketing guide:** White pill track, Deep Sea thumb<br>**New website:** r12 track, Deep Sea r9 thumb<br>**Sales demo:** Grey track, white thumb<br>**Strategist built:** Solid blue thumb | Not in ops v4 at all. |
| C26 | Components | Badges | **Marketing guide:** Tags as Sky pills; no status badges in UI<br>**Ops guide v4:** Tinted, 11/600, with border<br>**Sales demo:** Tinted, 12/600<br>**Strategist built:** Tinted, 9–10px | Builds drift from v4 in size. |
| C27 | Components | Tables | **Ops guide v4:** 44px rows, 13px, #6b7280 11px header<br>**Sales demo:** 53px rows, #1f2937 first column<br>**Strategist built:** 10px #9ca3af header, 10.5px body | Both builds differ from v4. |
| C28 | Components | Stat cards | **Ops guide v4:** Value 28/700 #374151<br>**Sales demo:** Value 34/700 #1f2937<br>**Strategist built:** Value ~17.5px with icon tile | v4 migration checklist already lists this for TM. |
| C29 | Components | Modal scrim and size | **Marketing guide:** Deep Sea 55%, 480px, shadow .28<br>**Ops guide v4:** Black 50%, 420 / 640 / 960, shadow .15 | Different tint and depth. |
| C30 | Components | Icon meanings | **Marketing guide:** zap = Instant book; Workplace Strategist = line-chart; Assistant = custom sparkle<br>**Ops guide v4:** zap = AI; Strategist tile bar-chart<br>**Sales demo:** sparkles = AI | One icon, two meanings across the journey. |
| C31 | Components | Product colour | **Marketing guide:** No product colours; all icons Ocean<br>**Ops guide v4:** Operations #005b94, Strategist #00b8c4 (sidebar tile only) | Website guide newer. |
| C32 | Writing | Button case | **Marketing guide:** Sentence case<br>**Ops guide v4:** Title Case<br>**Sales demo:** Title Case | Website guide newer. |
| C33 | Writing | Date format | **Ops guide v4:** "Nov 7, 2025"<br>**Sales demo:** 10/15/2026<br>**Strategist built:** "December 10, 2026" | Builds differ from v4. David's own preference is "Nov 8". |
| C34 | Layout | Content width | **Marketing guide:** 1200 incl. gutters (1120 content)<br>**Ops guide v4:** 1280 max<br>**Sales demo:** Header max-width 1440 by default | Minor. |
| C35 | Motion | Durations | **Marketing guide:** 150ms colour, 200ms movement<br>**Ops guide v4:** 100 / 150 / 250ms, drawer 350ms | Minor; easy to merge. |

### Contradictions inside a single source

- **Marketing guide.** Focus ring: README says 3px solid Ocean Blue; tokens.css says Ocean Blue at 35% and a 2px outline.
- **Marketing guide.** Section bands: README says bands alternate white and neutral-wash and Sky is never the alternating band; tokens.css says neutral-wash is never a section band and Sky is the alternating band.
- **Marketing guide.** Home H1 on phones: README 48px; tokens.css comment 40px.
- **Marketing guide.** "There are no other sizes", yet Patterns names 13, 15, 17, 22 and 30px (pricing band, footer, plan cards) and the Home button radius 8 is not a token.
- **Marketing guide.** Patterns refers to "Neutral 3", "Neutral 6", "neutral-text" and "Off-White", which are not token names (the build calls them --neutral-3 etc.).
- **Website build.** Button labels are 15px (guide 16); 13, 14.5, 17 and 18px text and three extra shadows are in use; Assistant uses r12/r14/r28, 1.5px borders and #ECF8F6, none of which the guide lists.
- **Ops v4 guide.** Documents the gradient header, but v4.1 (white header, Dec 7) is what TM and Self-Serve ship. Says LiquidAI is on every header; no built page shows it.
- **Ops v4 guide.** Says WS text-sm is 13px and TM 14px; WS actually renders 10.5px because its root font size is 14px.
- **Ops code.** Self-Serve (seeded from TM) still carries v3 tokens.css (sidebar 256, r-lg 14, solid header) and a Tailwind theme with #e3f2fd accent and an unused .dark block. v4.ts holds the v4 values separately.

### Legacy: Current Search & Browse (liquidspace.com/search)

Current state to be replaced, not a source for v5. Inventoried so the migration is clear; it is not weighed in the conflicts above.

| Aspect | Today (legacy) | What the references say |
|---|---|---|
| **Typeface** | DM Sans 14/400 and 16/700 | Marketing guide: DM Sans, 16px body (D3 decides the family for apps) |
| **Text colours** | Deep Sea #00293A for nearly all text; muted #80899F | Marketing guide neutrals #1F2D36, #4E5D68, #7A8A95 (D4) |
| **Links and pins** | Ocean #00609C links ("Save Search"); map pins as Ocean rings, grey when unavailable | Marketing guide: Ocean links underlined; ocean-glow halo on active pins. Map spec is a gap |
| **Shell** | Dual logo, header search field, 52px left icon rail, "Support" pill bottom right | Website header (marketing guide); app shell sidebar (ops v4). Which shell Search & Browse uses is open (D12) |
| **Search inputs** | 48px, radius 8, 2px Deep Sea border; Hourly and date as dropdown selects | Marketing guide inputs: radius 10, 1px line, Ocean focus with 15% halo |
| **Neighbourhood chips** | Radius 4, 1px #CCCCCC, 14px, transparent | Marketing guide chips: pill, Sky or white, selected Sky + Ocean border |
| **Filters button** | Outlined, radius 8, sliders icon | Marketing guide icon map: sliders-horizontal for All filters |
| **Listing cards** | Photo top, radius 8, price 16/700, rating star, title and address 14px, heart top right, instant-book and verified icons on the photo | Marketing guide cards: radius 16, 1px line, shadow-card; Instant book = zap (conflicts with ops, D9). Listing card spec is a gap |
| **Radii** | 4 and 8 only | Marketing guide 6 / 10 / 16 / pill; ops 8 / 12 / 16 / pill (D6) |
| **Shadows** | 0 5px 20px rgba(0,0,0,.1) | Marketing guide tinted shadows; ops neutral shadows |
| **Button case** | Title Case ("Save Search") | Marketing guide sentence case; ops Title Case (D10) |
| **Map** | Mapbox base, results split beside it, "Update search when map moves" checkbox | Not covered by any reference (gap) |

**Pages to update with v5** (all current Search & Browse pages, reached from liquidspace.com/workfromwhereitworks/main; booking checkout to be mapped when the work starts):

| Page | Path | What is on it |
|---|---|---|
| Portal dashboard | `/{portal}/main` | Find your space (ZIP, dates, people, Desk / Office / Meet), map, Explore Locations carousel (Nearby, Recent, Favorites), This Week, colleague activity, FAQ |
| Search results | `/search` | Map with pins, results grid of listing cards, neighbourhood chips, type and date selects, Filters, Save Search |
| Find Space browse | `/browse/content` | Curated browse entry |
| Venue directory | `/venue/all` | All venues list |
| Venue page | `/{country}/{state}/{city}/{venue}` | Venue detail with its spaces |
| Space page | `/{country}/{state}/{city}/{venue}/{space}` | Space detail, price, booking entry (for example a day pass) |
| Collections | `/{portal}/collections` | Saved spaces |
| Reservations | `/{portal}/reservations` | Upcoming and past bookings |
| Team Connect | `/{portal}/social` | Where colleagues are working |
| Activity | `/{portal}/activity` | Colleague reviews and bookings |
| Messages | `/{portal}/messages` | Member and host messages |
| Settings | `/{portal}/settings` | Member settings |
| Help | `/{portal}/help` | Program FAQ |

## 3. Gaps

1. **Search & Browse.** No reference covers it. The current liquidspace.com search is not a reference: it is one of the screens v5 will update. Listing cards, map pins, filters, date and time pickers, listing detail and checkout are unspecified; the website guide only sketches a Local Search Page recipe.
2. **One token architecture.** Four token formats today (website tokens.css/json, ops ls-tokens-v4.css, Self-Serve v4.ts, Tailwind theme). Nothing separates brand primitives from semantic roles (action, ink, surface, border, status) or from component tokens, so a change to one blue needs edits in many places.
3. **Density.** Website reads at 16px, apps at 13px. No guide says how one maps to the other (a comfortable and a compact mode on the same scale).
4. **App responsiveness.** Ops v4 has no breakpoints or phone layout; the website defines four. Self-Serve admins will arrive on phones from the Assistant.
5. **Semantic colour for product UI.** The website allows status colour only in illustrations; apps need success, warning, danger and info for text, fills, tints and borders, with contrast rules. Info has no colour in either system.
6. **Data visualisation.** No shared categorical palette, sequential scale or RAG rule across website illustrations and app charts. Agreement-type colours (lease purple and so on) and stage colours are undocumented outside TM.
7. **Selection patterns.** Selectable tiles, option cards, the segmented control and stepped purchase flows exist only in the Assistant build. Ops v4 has no segmented control.
8. **Forms end to end.** Validation timing, error text, payment fields, password and SSO buttons are specified only in the website log-in pattern and the Assistant build.
9. **Feedback states for the website.** Toasts, skeletons, empty and loading states exist only in ops v4.
10. **Inverse (dark) surfaces.** Deep Sea footer, closing CTA, price card and the ops intake-dark theme all exist, but there are no inverse tokens. Neither system plans a dark mode.
11. **AI assistant.** No single spec for the assistant across contexts: name, icon, launcher, panel width, message bubbles, chips.
12. **Icon dictionary.** Two icon maps with clashing meanings; no single list of icon to meaning across products.
13. **Brand in the app shell.** Logo lockup, product naming, product colour and favicon rules for the apps.
14. **Accessibility standard.** No shared target (for example WCAG 2.2 AA), focus spec, minimum text size for dense UI (WS renders 9–10.5px) or contrast table for the merged palette.
15. **Email and documents.** Self-Serve onboarding emails and Strategist PDF exports have no style rules.
16. **Maps.** Website pins with halos and the License Tracker map style pins differently; Search & Browse will need a map spec.
17. **Governance.** Who owns the system, how exceptions are approved and how a change reaches each app. The marketing guide has an "Approved exceptions" list; ops v4 has a decision log; neither covers the other.

## 4. Decisions for David

**D1. Which blue is the brand blue?**

> **Decided:** One brand blue: Ocean Blue #00609C, as on the new home page. #005b94 is retired; its ls-50 to ls-900 scale is rebuilt around #00609C.

- a) Ocean Blue #00609C everywhere
- b) #005b94 everywhere
- c) Keep both, one per context
- Note: Obvious one: pick a single value. They differ by about 3% in lightness; keeping two adds cost and no benefit.

**D2. What colour is the primary action?**

> **Decided:** Treated as an option: v5 offers both a Deep Sea and a blue primary button, and each context's guidance says which to use by default.

- a) Deep Sea everywhere (website rule)
- b) Blue everywhere (ops rule)
- c) Deep Sea on the website and in purchase; blue inside the apps

**D3. Which typeface?**

> **Decided:** DM Sans everywhere (David approved Dec 10), using its optical-size axis for small text and tabular figures for numbers. One typeface removes the switch from the Assistant into Workplace Manager. To be checked on the dense ops screens in the proof step; Inter stays the fallback if DM Sans reads poorly at 13px.

- a) DM Sans everywhere
- b) Inter everywhere
- c) DM Sans for the website and headings, Inter for dense app UI
- Note: Reverses the v3 decision if DM Sans reaches the apps.

**D4. Which neutral greys?**

> **Decided:** Website blue-greys everywhere, with two steps added so they pass WCAG AA at app sizes: muted text darkens to #66757F (4.8:1; #7A8A95 is 3.6:1 and fails at 12–14px) and a control border #8796A0 (3.0:1) for inputs and checkboxes. #DCE4E9 stays for card and divider lines. Tailwind greys retire (Claude's call, for review).

- a) Website blue-greys everywhere
- b) Tailwind greys everywhere
- c) Website greys, with app-only steps added where density needs them

**D5. How dense are the apps?**

> **Decided:** One scale, two densities (David approved Dec 10). Comfortable: 16px body (website, Search & Browse, Self-Serve setup). Compact: 14px body, 13px tables (ops and Strategist). Nothing under 12px, which fixes Strategist's 10.5px.

- a) Website scale (16px body) everywhere
- b) Two modes on one scale: comfortable 16px (website, Search & Browse, Self-Serve) and compact 13–14px (ops, Strategist)
- c) Keep separate scales

**D6. One shape language?**

> **Decided:** Website radii everywhere, plus a small step: 4 (checkbox, tag), 6 (buttons), 10 (inputs, menus, nav items, tabs, tiles), 16 (cards, tables, modals, panels), pill (chips, badges, toggles, avatars). Home's 8px button stays a website exception (Claude's call, for review).

- a) Website radii (6 / 10 / 16 / pill)
- b) Ops radii (8 / 12 / 16 / pill)
- c) A merged ladder, for example 8 / 12 / 16 / pill, applied everywhere

**D7. App page header**

> **Decided:** No single strict header. v5 defines a set of header options (for example light with eyebrow, brand band, context bar, website hero) with guidance on when to use each.

- a) v4.1 white header (what TM ships)
- b) v4 gradient band
- c) Website-style light header with eyebrow, adapted for apps
- Note: Also: should Strategist adopt the same header, or keep its context bar only?

**D8. Status and stage colours**

> **Decided:** One set per status, from the website's illustration sets (all pass AA): success #1E7B3C / dot #29A74A / tint #EBF5ED; warning #9A5B00 / #E3A23B / #FFF1DE; danger #B3261E / #D9534F / #FCEBEA; info Ocean #00609C on Sky #E7EFF4; neutral #4E5D68 on #EEF2F5. They become product UI colours, not illustration-only. Badges: tinted pill, no border, 12/600. Workflow stages are progress, not state, so stage badges go neutral (Sky ground, Deep Sea text) and the stepper shows progress; colour is kept for status. This removes the amber Evaluation that reads as a warning (Claude's call, for review).

- a) Website status sets become the product semantics
- b) Ops v4 semantics and tints stay
- c) Merge: one set of text, dot and tint per status
- Note: And for stages: the v4 six hues or the tints TM ships.

**D9. One AI assistant identity**

> **Decided:** Out of scope for now: the AI assistant is removed from v5.0.

- a) "LiquidSpace Assistant" with the sparkle everywhere
- b) "LiquidAI" with zap in apps
- c) One name and icon, with a panel in apps and a launcher on the website
- Note: If zap stays for AI, the website needs another icon for Instant book.

**D10. Writing conventions**

> **Decided:** Dates: "Nov 8, 2026", and "Nov 8" within the current year (left to us). Buttons: sentence case everywhere, as on the website (Claude's call, for review).

- a) Sentence case buttons everywhere
- b) Title Case in apps, sentence case on the website
- Note: Dates: "Nov 8" style everywhere, as you prefer? That one looks obvious.

**D11. Second colour**

> **Decided:** Arctic Blue is the one accent. Teal #00b8c4 and purple #7c3aed retire; product colours in the sidebar go (all product tiles Deep Sea on Sky); agents are shown by the bot icon, not a colour. A small categorical chart palette, led by Ocean and Arctic, is built and contrast-checked in step 3 (Claude's call, for review).

- a) Arctic Blue only
- b) Teal and purple kept for apps (agents, Strategist, AI)
- c) Arctic as brand accent, plus a small categorical palette for data
- Note: Also: keep product colours in the sidebar or not.

**D12. Search & Browse source**

> **Decided:** Once the v5 guide is resolved, build a new proposed Search & Browse experience (David has reference tabs to share) and link to it from the sales demo (transaction-manager…/workplace/dashboard). Not one of the first proof screens.

- a) Design it from the references: the website guide (Local Search Page recipe, chips, cards, map pins) and the demo's table and filter patterns
- b) You send a newer Search & Browse concept, if one exists
- Note: The current production search is not a reference. Needed before the proof screen for that context.

**D13. Who fixes the marketing guide's internal contradictions?**

> **Decided:** v5 supersedes the marketing guide's contradictions: focus ring is 3px solid Ocean at a 2px offset (Arctic on dark grounds); section bands alternate white and wash, with Sky for featured bands; Home's phone H1 is 48px; extra sizes in Patterns get folded into the scale (Claude's call, for review).

- a) The marketing author, before v5
- b) v5 supersedes them and the guide points to v5

**D14. Repository and hosting**

> **Decided:** Created Dec 10: public GitHub repo dawhiteus/liquidspace-design-system, connected to the Vercel project liquidspace-design-system (each push to main deploys).

- a) Create private GitHub repo dawhiteus/liquidspace-design-system and a Vercel project now
- b) Keep local until v5.0 is ready

### Further v5 calls (Claude, Dec 10, for review)

| Topic | Decision |
|---|---|
| **Primary action** | Deep Sea is the default primary button everywhere. Ocean Blue is the search and find action (hero search, Search & Browse) and the optional blue primary (D2). Hover: Ocean on Deep Sea, #004F80 on Ocean. |
| **Secondary and ghost** | Secondary: white, 1px Deep Sea border, Deep Sea text, wash on hover. Ghost (for tables and toolbars): no border, Deep Sea text, wash on hover. |
| **Button sizes** | 32 (small), 36 (compact default), 48 (comfortable default), 56 (Home hero). Labels 14/600 compact, 16/600 comfortable. Disabled is 40% opacity. |
| **Inputs** | White fill, 1px #8796A0 border, radius 10; 36px compact, 48px comfortable. Focus: Ocean border plus a 3px Ocean 15% halo. Errors in #B3261E with words, shown after submit. Selects are styled, never native. |
| **Selected state** | One rule: Sky ground, 1px Ocean border, Ocean text, for chips, filters, tiles, option cards and table rows. Segmented controls and card tabs: Deep Sea thumb, white text. |
| **Side navigation** | Keeps the ops sidebar structure (product pillars, groups, 244px). Active item changes from a solid blue fill to Sky ground with Deep Sea text and an Ocean icon, so the page title stays the strongest element. |
| **Header options** | Four, chosen per page: (1) light header with eyebrow and actions (v4.1, the app default); (2) brand header, a Deep Sea band for landing and overview pages; (3) context bar for analysis canvases such as Strategist; (4) website hero (light, or Sky on explainer pages). |
| **Shadows** | Deep Sea-tinted everywhere: card 0 1px 2px rgba(0,41,58,.05), 0 8px 24px rgba(0,41,58,.06); float 0 2px 6px rgba(0,41,58,.06), 0 16px 36px rgba(0,41,58,.11); modal 0 24px 64px rgba(0,41,58,.28). Compact app cards may use the border alone. |
| **Spacing** | One 4px ladder: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 72, 88, 104. |
| **Type scale** | DM Sans. Comfortable: body 16/1.6, small 14, label 16/600, headings per the website guide. Compact: body 14/1.5, table 13, label 13/600, meta 12, page title 26/700 −0.02em in Deep Sea, section 20/700, card title 16/600. Eyebrows 12/600 caps +0.1em in Ocean. Tabular figures for all numbers. Nothing under 12px. |
| **Tables** | Card at radius 16; header row on wash, 12/600 caps in #4E5D68; body 13px #1F2D36; rows 44px compact, 52px comfortable; hairline #EEF2F5 between rows; selected row Sky. |
| **Stat cards** | Left aligned: label 12/600 caps, value 28/700 Deep Sea with tabular figures, detail 13px. Trend shown with the status colours and words. |
| **Modals** | White, radius 16, shadow-modal, Deep Sea 55% scrim; widths 480 / 640 / 960; full screen under 600px. Footer right aligned, primary last. |
| **Icons** | Lucide, stroke 2, one merged icon map. zap means Instant book; bot means agent. Default colour Ocean; Deep Sea inside text; icon tiles Sky at radius 10. |
| **Inverse surfaces** | Deep Sea is the one dark ground (footer, closing CTA, price card, brand header). White text, Arctic focus ring. No dark mode in v5.0. |
| **Motion** | 150ms colour, 200ms movement, 250ms menus and tooltips, 350ms drawers; reveal 0.6s; everything off with reduced motion. |
| **Layout** | Website container 1200 with 20 / 40px gutters, breakpoints 600 and 1024. Apps fluid to 1280 content, 24 / 32px padding, and the same breakpoints, with the sidebar collapsing under 1024. |
| **Core and context (David, Dec 10)** | One core shared everywhere (colour, type family, spacing, shape, components, writing). A short list may differ by page role: heading size, density, header option, stat size, card padding, icon tiles. |
| **Heading roles (David, Dec 10)** | Display 48–72px for the home hero only; marketing H1 36–56px for product and inner marketing pages; page title 32px on comfortable screens; app title 26px on compact screens. |
| **Less pastel (David, Dec 10)** | Tinted fills are an option, not the default. Status shows as a dot and a word, or a coloured word next to a number; money and counts are bold figures; tints are kept for selection, alerts and one featured card; compact cards drop icon tiles. |

## How this was built

`audit/build/data.py` holds every finding; `python3 audit/build/build.py` writes this file and `index.html`. Edit the data, not the outputs.
