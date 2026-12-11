#!/usr/bin/env python3
"""Build guide/index.html, the browsable v5 guide, from tokens/tokens.json.

Run:  python3 tokens/build.py && python3 guide/build.py
Swatches, contrast figures and the migration map are read from the tokens, so they never drift.
"""
import json, pathlib, html, hashlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "tokens" / "tokens.json").read_text())
P = T["primitive"]
M = T["$meta"]
e = html.escape


def ver(rel):
    """Short content hash, so a changed stylesheet is never served from cache."""
    return hashlib.md5((ROOT / rel).read_bytes()).hexdigest()[:8]


# ---------- helpers ----------
def lum(h):
    h = h.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def cr(a, b):
    x, y = sorted([lum(a), lum(b)], reverse=True)
    return (x + 0.05) / (y + 0.05)


def ink(bg):
    return "#FFFFFF" if cr(bg, "#FFFFFF") >= cr(bg, "#00293A") else "#00293A"


ICONS = {
    "chevron": '<path d="m9 18 6-6-6-6"/>',
    "chevron-left": '<path d="m15 18-6-6 6-6"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
    "alert": '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
    "zap": '<path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/>',
    "bot": '<path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2"/><path d="M20 14h2"/><path d="M15 13v2"/><path d="M9 13v2"/>',
    "building": '<path d="M6 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18Z"/><path d="M6 12H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2"/><path d="M18 9h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-2"/><path d="M10 6h4"/><path d="M10 10h4"/><path d="M10 14h4"/><path d="M10 18h4"/>',
    "dashboard": '<rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/><rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    "calendar": '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>',
    "plus": '<path d="M5 12h14"/><path d="M12 5v14"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>',
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "pin": '<path d="M20 10c0 4.99-5.54 10.19-7.4 11.8a1 1 0 0 1-1.2 0C9.54 20.19 4 14.99 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    "chart": '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
    "more": '<circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/><circle cx="5" cy="12" r="1"/>',
    "menu": '<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>',
    "palette": '<circle cx="13.5" cy="6.5" r=".5"/><circle cx="17.5" cy="10.5" r=".5"/><circle cx="8.5" cy="7.5" r=".5"/><circle cx="6.5" cy="12.5" r=".5"/><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.93 0 1.65-.75 1.65-1.69 0-.44-.18-.84-.44-1.13-.29-.29-.44-.65-.44-1.13a1.64 1.64 0 0 1 1.67-1.67h2c3.05 0 5.55-2.5 5.55-5.55C21.97 6.01 17.46 2 12 2"/>',
    "type": '<path d="M4 7V4h16v3"/><path d="M9 20h6"/><path d="M12 4v16"/>',
    "box": '<rect width="18" height="18" x="3" y="3" rx="2"/>',
    "layout": '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M3 9h18"/><path d="M9 21V9"/>',
    "pen": '<path d="M12 20h9"/><path d="M16.38 3.62a1 1 0 0 1 3 3L7.37 18.64a2 2 0 0 1-.86.5l-2.87.84a.5.5 0 0 1-.62-.62l.84-2.87a2 2 0 0 1 .5-.86z"/>',
    "code": '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    "edit": '<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
    "copy": '<rect width="14" height="14" x="8" y="8" rx="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>',
    "trash": '<path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/>',
    "eye": '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
    "user": '<circle cx="12" cy="8" r="5"/><path d="M20 21a8 8 0 0 0-16 0"/>',
    "filter": '<path d="M22 3H2l8 9.46V19l4 2v-8.54L22 3z"/>',
    "sort": '<path d="m3 16 4 4 4-4"/><path d="M7 20V4"/><path d="m21 8-4-4-4 4"/><path d="M17 4v16"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "layers": '<path d="m12 2 10 5-10 5L2 7l10-5Z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
    "logout": '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="m16 17 5-5-5-5"/><path d="M21 12H9"/>',
    "settings": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.6a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1Z"/>',
    "compass": '<circle cx="12" cy="12" r="10"/><path d="m16.24 7.76-2.12 6.36-6.36 2.12 2.12-6.36z"/>',
}


def icon(name, size=None):
    s = f' width="{size}" height="{size}"' if size else ""
    return f'<svg viewBox="0 0 24 24"{s} fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


def swatch(name, hexv, use):
    c = ink(hexv)
    w = cr(hexv, "#FFFFFF")
    return (f'<div class="g-sw"><div class="g-sw__chip" style="background:{hexv};color:{c}">Aa</div>'
            f'<div class="g-sw__body"><span class="g-sw__name">{e(name)}</span><span class="g-sw__hex">{hexv}</span>'
            f'<span class="g-sw__use">{e(use)} · {w:.1f}:1 on white</span></div></div>')


A = []
CUR = ' aria-current="page"'
SEL = ' class="is-selected"'
a = A.append

NAV = [
    ("overview", "Overview", "compass"),
    ("core", "Core and context", "layout"),
    ("color", "Colour", "palette"),
    ("type", "Type and density", "type"),
    ("shape", "Space, shape, depth", "box"),
    ("components", "Components", "layout"),
    ("overlays", "Modals and menus", "layers"),
    ("tables", "Tables and density", "dashboard"),
    ("headers", "Page headers", "file"),
    ("screens", "In context", "dashboard"),
    ("data", "Data and charts", "chart"),
    ("writing", "Writing", "pen"),
    ("use", "Using v5", "code"),
]

# ---------- document head ----------
a(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LiquidSpace Design System v{M["version"]}</title>
<meta name="description" content="One design system for the LiquidSpace website, Search & Browse, Operations and Workplace Strategist.">
<link rel="stylesheet" href="../tokens/liquidspace.css?v={ver("tokens/liquidspace.css")}">
<link rel="stylesheet" href="../tokens/components.css?v={ver("tokens/components.css")}">
<link rel="stylesheet" href="guide.css?v={ver("guide/guide.css")}">
<script defer src="../tokens/components.js?v={ver("tokens/components.js")}"></script>
</head>
<body class="ls">
<div class="g">
<nav class="g-nav" aria-label="Guide">
  <a class="g-brand" href="#overview"><span class="g-mark"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#A1DED2" stroke-width="2.4" stroke-linecap="round"><path d="M5 19V5"/><path d="M5 19h14"/><path d="M10 14c3-1 6-4 7-9"/></svg></span><span><b>LiquidSpace</b><small>Design System v{M["version"]}</small></span></a>
  <button class="ls-btn ls-btn--ghost ls-btn--sm g-menu-btn" type="button" aria-expanded="false" aria-controls="g-links">{icon("menu")} Sections</button>
  <div class="ls-sidenav" id="g-links">''')
for i, (sid, label, ic) in enumerate(NAV):
    cur = ' aria-current="page"' if i == 0 else ""
    a(f'    <a href="#{sid}"{cur}>{icon(ic)}{e(label)}</a>')
a('''    <div class="ls-sidenav__group">Also</div>
    <a href="../proof/">''' + icon("dashboard") + '''Proof screens (step 4)</a>
    <a href="../audit/">''' + icon("search") + '''Audit (step 1)</a>
    <a href="../tokens/tokens.json">''' + icon("code") + '''tokens.json</a>
  </div>
</nav>
<main class="g-main" id="top">''')

# ---------- hero ----------
a(f'''<header class="g-hero" id="overview">
  <p class="ls-eyebrow">LiquidSpace Design System</p>
  <h1>One look and feel, from the home page to the deal desk.</h1>
  <p>v5 brings the website, Search &amp; Browse, Operations (Workplace Manager, Transaction Manager, License Administrator) and Workplace Strategist onto one set of colours, type, shapes and components.</p>
  <div class="g-meta"><span>Version <b>{M["version"]}</b></span><span>Status <b>{e(M["status"])}</b></span><span>Updated <b>Dec 10, 2026</b></span><span>Built from <b>the step 1 audit</b></span></div>
</header>''')

# ---------- overview ----------
a('''<section class="g-sec">
  <p class="ls-eyebrow">Overview</p>
  <h2 class="ls-h2">What changes</h2>
  <p class="g-lead">Until now the website and the apps were two families: different blues, different typefaces, different greys and corners. v5 keeps what was strongest in each and makes it one system.</p>
  <div class="g-grid g-grid--3">''')
PRINCIPLES = [
    ("palette", "One brand blue", "Ocean Blue #00609C, from the new home page, everywhere. Deep Sea #00293A is the ink and the main button. Arctic is the one accent."),
    ("type", "One typeface", "DM Sans across every product, with equal-width figures for numbers. The jump from the Assistant into Workplace Manager goes away."),
    ("layout", "Two densities", "Comfortable (16px body) for the website and Search & Browse. Compact (14px body, 13px tables) for ops and Strategist. Same components, tighter spacing."),
    ("check", "Colour means something", "Green, amber and red mean state, nothing else. Workflow stages show progress, not colour. Products are not colour-coded."),
    ("box", "Calm surfaces", "Blue-grey neutrals, soft Deep Sea shadows, 16px cards. The page title, not the navigation, is the strongest thing on screen."),
    ("users", "Readable by everyone", "Every text colour passes WCAG AA. Nothing under 12px. A visible focus ring on every control. Motion stops when people ask it to."),
]
for ic, h, p in PRINCIPLES:
    a(f'<div class="ls-card"><span class="ls-icon-tile">{icon(ic)}</span><h3 class="g-card-h">{e(h)}</h3><p class="g-card-p">{e(p)}</p></div>')
a('</div>')
a('<h3 class="g-sub">Where each density applies</h3><p class="g-note">Each surface takes one density. The components are the same; only size and spacing change.</p>')
a('<div class="ls-table-wrap"><table class="ls-table"><thead><tr><th>Context</th><th>Density</th><th>Default header</th><th>Default main button</th></tr></thead><tbody>')
for ctx, den, hdr, btn in [
    ("Website and home page", "Comfortable", "Website hero", "Deep Sea"),
    ("Search & Browse", "Comfortable", "Light header", "Ocean (search and find)"),
    ("Self-Serve setup and purchase", "Comfortable", "Light header", "Deep Sea"),
    ("Workplace Manager, License Administrator", "Compact", "Light header", "Deep Sea"),
    ("Transaction Manager", "Compact", "Light header; brand header on overviews", "Deep Sea"),
    ("Workplace Strategist", "Compact", "Context bar", "Deep Sea"),
]:
    a(f'<tr><td><strong>{e(ctx)}</strong></td><td>{den}</td><td>{e(hdr)}</td><td>{e(btn)}</td></tr>')
a('</tbody></table></div></section>')

# ---------- core and context ----------
a('''<section class="g-sec" id="core">
  <p class="ls-eyebrow">Overview</p>
  <h2 class="ls-h2">Core and context</h2>
  <p class="g-lead">v5 has one core that every product shares, and a short list of things that are meant to differ by where a page sits. Anything not on the context list follows the core.</p>
  <div class="g-grid g-grid--2">
  <div class="ls-card"><h3 class="g-card-h" style="margin-top:0">Core: the same everywhere</h3><ul class="g-note" style="padding-left:18px;margin:0;line-height:1.8">
    <li>Colours, including status and chart colours</li><li>Typeface, weights and figures</li><li>Spacing ladder, corners, shadows, focus ring</li>
    <li>Buttons, form controls, selection, menus, dialogs, tables</li><li>Icons, motion, writing rules</li></ul></div>
  <div class="ls-card"><h3 class="g-card-h" style="margin-top:0">Context: allowed to differ</h3><ul class="g-note" style="padding-left:18px;margin:0;line-height:1.8">
    <li>Heading size by page role (below)</li><li>Density: comfortable or compact</li><li>Page header: one of four options</li>
    <li>Stat figures: 40px on marketing pages, 28px in apps</li><li>Card padding: 32px on marketing pages, 20–24px in apps</li><li>Icon tiles: website and comfortable screens; compact screens use the icon alone</li></ul></div>
  </div>
  <h3 class="g-sub">Heading roles</h3><p class="g-note">Every page has one <code>h1</code>; its size comes from the page&rsquo;s role, not the tag. Sections and cards below the title share one scale.</p>
  <div class="g-stage">''')
for cls, tok, where, txt in [("ls-display", "Display · 48–72px", "Home page hero only", "Run your entire portfolio."),
                             ("ls-h1-marketing", "Marketing H1 · 36–56px", "Product and inner marketing pages", "Workplace Strategist"),
                             ("ls-page-title", "Page title · 32px", "Comfortable screens: Search & Browse, Self-Serve", "Spaces in Chicago"),
                             ("ls-app-title", "App title · 26px", "Compact screens: ops and Strategist", "Dashboard")]:
    a(f'<div class="g-spec"><span class="g-spec__k">{e(tok)}<br><span style="font-family:var(--ls-font)">{e(where)}</span></span><span class="{cls}">{e(txt)}</span></div>')
a('''</div>
  <h3 class="g-sub">Use colour sparingly</h3><p class="g-note">Tinted fills are an option, not the default. Too many make a screen look washed out and nothing stands out.</p>
  <div class="g-dd"><div><h4>Do</h4><ul><li>Show status as a dot and a word, or a coloured word next to a number.</li><li>Show money and counts as bold figures.</li><li>Keep tinted fills for jobs: the selected item, alerts, one featured card.</li><li>Use a tinted pill only where status is the point, such as a Status column, and only one kind per view.</li></ul></div>
  <div class="dont"><h4>Don&rsquo;t</h4><ul><li>Put every value in a pill.</li><li>Tint cards, icons and badges in the same view.</li><li>Use green for money or opportunity; green means success.</li><li>Add icon tiles to dense app cards.</li></ul></div></div>
</section>''')

# ---------- colour ----------
a('''<section class="g-sec" id="color">
  <p class="ls-eyebrow">Foundations</p>
  <h2 class="ls-h2">Colour</h2>
  <p class="g-lead">Four brand colours, one blue-grey neutral scale and one set of status colours. Product code uses the semantic names (<code>--ls-text-body</code>, <code>--ls-action-primary</code>), never raw hex.</p>
  <h3 class="g-sub">Brand</h3><p class="g-note">#005b94 and the Tailwind greys from the ops guide are retired.</p>
  <div class="g-grid">''')
for n, hx, u in [("Deep Sea", P["ocean"]["900"], "Headings, main button, dark surfaces"),
                 ("Ocean Blue", P["ocean"]["500"], "Links, focus, selected, search action"),
                 ("Arctic", P["arctic"]["500"], "The one accent; focus ring on dark"),
                 ("Sky", P["ocean"]["100"], "Tinted surfaces, selected ground")]:
    a(swatch(n, hx, u))
a('</div><h3 class="g-sub">Ocean scale</h3><p class="g-note">Rebuilt around #00609C. 500 is the brand blue; 900 is Deep Sea.</p><div class="g-ramp">')
for k, hx in P["ocean"].items():
    a(f'<div style="background:{hx};color:{ink(hx)}">{k}<span>{hx}</span></div>')
a('</div><h3 class="g-sub">Neutrals</h3><p class="g-note">The website&rsquo;s blue-greys. Muted text is #66757F, not #7A8A95, which fails contrast at app sizes. Inputs take the darker #8796A0 border so they read as controls.</p><div class="g-ramp g-ramp--11">')
for k, hx in P["neutral"].items():
    if k == "900":
        continue
    a(f'<div style="background:{hx};color:{ink(hx)}">{k}<span>{hx}</span></div>')
a(f'<div style="background:{P["ocean"]["900"]};color:#fff">900<span>Deep Sea</span></div>')
a('</div>')

# semantic table
a('<h3 class="g-sub">Semantic colours</h3><p class="g-note">The names to use in code. Contrast is against white.</p><div class="ls-table-wrap"><table class="ls-table g-sem"><thead><tr><th>Token</th><th>Value</th><th>Use</th><th class="is-num">On white</th></tr></thead><tbody>')


def deref(v):
    if v.startswith("{"):
        g, k = v.strip("{}").split(".")
        return P[g][k]
    return v


SEM_USE = {
    "text-heading": "Headings, labels, table emphasis", "text-body": "Body text", "text-secondary": "Supporting text, table headers",
    "text-muted": "Meta, placeholders, captions", "text-disabled": "Disabled text only", "text-link": "Links",
    "border-line": "Cards, dividers", "border-hairline": "Table rows", "border-control": "Inputs, checkboxes",
    "action-primary": "Main button", "action-blue": "Blue button, search action", "surface-app": "App background",
    "surface-tint": "Selected ground, tinted cards", "surface-accent": "Accent surfaces", "surface-inverse": "Dark surfaces",
}
for grp, vals in T["semantic"].items():
    if grp in ("status", "focus", "selected"):
        continue
    for k, v in vals.items():
        name = f"{grp}-{k}"
        if name not in SEM_USE:
            continue
        hx = deref(v)
        c = cr(hx, "#FFFFFF")
        need = 3.0 if grp in ("border",) else 4.5
        cls = "g-pass" if c >= need or grp in ("surface",) or name == "text-disabled" else "g-fail"
        ctxt = "n/a" if grp == "surface" else f"{c:.1f}:1"
        a(f'<tr><td><code>--ls-{name}</code></td><td><span class="g-dot" style="background:{hx}"></span>{hx}</td><td>{e(SEM_USE[name])}</td><td class="is-num {cls if grp != "surface" else ""}">{ctxt}</td></tr>')
a('</tbody></table></div>')

# status
a('<h3 class="g-sub">Status</h3><p class="g-note">One set per state: text, dot and tint. Always shown with a word, never colour alone. Status colours are never used for chart series or decoration.</p><div class="g-grid">')
for st, lab in [("success", "Success"), ("warning", "Warning"), ("danger", "Danger"), ("info", "Info"), ("neutral", "Neutral")]:
    s = T["semantic"]["status"][st]
    tx, dt, tn = deref(s["text"]), deref(s["dot"]), deref(s["tint"])
    a(f'<div class="g-sw"><div class="g-sw__chip" style="background:{tn};color:{tx};align-items:center;gap:8px"><span style="width:10px;height:10px;border-radius:50%;background:{dt}"></span>{lab}</div>'
      f'<div class="g-sw__body"><span class="g-sw__name">{lab}</span><span class="g-sw__hex">{tx} · {dt} · {tn}</span><span class="g-sw__use">Text {cr(tx, tn):.1f}:1 on its tint</span></div></div>')
a('</div></section>')

# ---------- type ----------
a('''<section class="g-sec" id="type">
  <p class="ls-eyebrow">Foundations</p>
  <h2 class="ls-h2">Type and density</h2>
  <p class="g-lead">DM Sans, weights 400 to 700. One scale with two densities. Set <code>.ls-compact</code> on an app shell and every component inside tightens.</p>
  <div class="g-grid" style="grid-template-columns:1fr">''')
SPEC = [("type-h1", "ls-h1", "Find a space that works"), ("type-h2", "ls-h2", "Workplace overview"), ("type-h3", "ls-h3", "Upcoming reservations"),
        ("type-body", "ls-body", "Book desks, offices and meeting rooms near your team, with one account."),
        ("type-small", "ls-small", "Prices include taxes and fees."), ("type-meta", "ls-meta", "Updated Nov 8, 2026"),
        ("type-label", "ls-label", "Company name"), ("type-eyebrow", "ls-eyebrow", "Transaction Manager")]
for mode in ("comfortable", "compact"):
    d = T["density"][mode]
    a(f'<div class="g-stage ls-{mode}"><span class="g-tag">{mode.title()} · {e(d["use"])}</span>')
    for tok, cls, txt in SPEC:
        v = d[tok]
        if "clamp(" in v:
            lo = v.split("clamp(")[1].split(",")[0]
            hi = v.split(")/")[0].split(",")[-1].strip()
            size = f"{lo}–{hi}"
        else:
            size = v.split(" ")[1].split("/")[0]
        a(f'<div class="g-spec"><span class="g-spec__k">{tok[5:]} · {e(size)}</span><span class="{cls}">{e(txt)}</span></div>')
    a('</div>')
a('</div>')
a('<div class="g-dd" style="margin-top:24px"><div><h4>Do</h4><ul><li>Use equal-width figures (<code>.ls-num</code>) for prices, counts and dates in tables.</li><li>Keep body text at 14px or more; 13px only in tables; 12px only for meta and badges.</li><li>Use weight, not colour, to make text stand out.</li></ul></div><div class="dont"><h4>Don&rsquo;t</h4><ul><li>Go below 12px, anywhere. Strategist&rsquo;s 10.5px text is retired.</li><li>Mix Inter or a monospace face into product UI.</li><li>Set headings in Ocean Blue; headings are Deep Sea.</li></ul></div></div>')
a('</section>')

# ---------- space, shape, depth ----------
a('''<section class="g-sec" id="shape">
  <p class="ls-eyebrow">Foundations</p>
  <h2 class="ls-h2">Space, shape and depth</h2>
  <p class="g-lead">A 4px spacing ladder, five corner sizes and three Deep Sea-tinted shadows.</p>
  <div class="g-grid g-grid--2"><div class="g-stage"><span class="g-tag">Spacing</span>''')
for k, v in T["space"].items():
    a(f'<div class="g-space"><span>--ls-space-{k}</span><i style="width:{v}"></i><span>{v}</span></div>')
a('</div><div><div class="g-stage"><span class="g-tag">Corners</span><div class="g-grid" style="grid-template-columns:repeat(auto-fill,minmax(96px,1fr))">')
for k, v, u in [("xs", "4px", "Checkbox, tag"), ("sm", "6px", "Buttons"), ("md", "10px", "Inputs, menus"), ("lg", "16px", "Cards, modals"), ("pill", "999px", "Chips, badges")]:
    a(f'<div><div class="g-shape" style="border-radius:{v}">{v if k != "pill" else "pill"}</div><p class="ls-meta" style="margin:6px 0 0">{e(u)}</p></div>')
a('</div></div><div class="g-stage g-stage--wash"><span class="g-tag">Shadows</span><div class="g-grid" style="grid-template-columns:repeat(auto-fill,minmax(120px,1fr))">')
for k, u in [("card", "Raised cards"), ("float", "Menus, popovers"), ("modal", "Dialogs")]:
    a(f'<div><div class="g-shadow" style="box-shadow:var(--ls-shadow-{k})">{k}</div><p class="ls-meta" style="margin:8px 0 0">{e(u)}</p></div>')
a('</div></div></div></div></section>')

# ---------- components ----------
a('''<section class="g-sec ls-comfortable" id="components">
  <p class="ls-eyebrow">Components</p>
  <h2 class="ls-h2">Components</h2>
  <p class="g-lead">Shown at comfortable density. Each class is in <code>tokens/components.css</code>.</p>''')

a('<h3 class="g-sub">Buttons</h3><p class="g-note">Sentence case. Deep Sea is the default main button. Use one main button per view; put it last in a row.</p>')
a(f'''<div class="g-stage"><div class="g-row">
<button class="ls-btn ls-btn--primary">Book space</button>
<button class="ls-btn ls-btn--blue">{icon("search")}Search spaces</button>
<button class="ls-btn ls-btn--secondary">Save for later</button>
<button class="ls-btn ls-btn--ghost">Cancel</button>
<button class="ls-btn ls-btn--danger">Remove member</button>
<button class="ls-btn ls-btn--primary" disabled>Disabled</button>
</div></div>
<div class="g-stage ls-compact"><span class="g-tag">Compact</span><div class="g-row">
<button class="ls-btn ls-btn--primary">{icon("plus")}New requirement</button>
<button class="ls-btn ls-btn--secondary">{icon("download")}Export</button>
<button class="ls-btn ls-btn--ghost">View all</button>
<button class="ls-btn ls-btn--secondary ls-btn--sm">Small</button>
<button class="ls-btn ls-btn--ghost ls-btn--icon" aria-label="More">{icon("more")}</button>
</div></div>
<div class="g-stage" style="background:var(--ls-surface-inverse);border-color:transparent"><div class="g-row"><button class="ls-btn ls-btn--on-dark">Talk to sales</button><button class="ls-btn ls-btn--secondary" style="background:transparent;color:#fff;border-color:rgba(255,255,255,.5)">See pricing</button></div></div>''')

a('<h3 class="g-sub">Button width and labels</h3><p class="g-note">A button is as wide as its label plus padding. Stretched across a card or a page it stops looking like a button and reads as a bar or a divider, and the label ends up far from where the eye starts. Full width is only for phone layouts, bottom sheets and cards narrower than about 400px.</p>')
a('<div class="g-dd"><div><h4>Do</h4><ul><li>Size buttons to their label.</li><li>Put the action where the eye ends: the right of a row, the foot of a card, after the message.</li><li>Name the outcome: Add booking history, Review Sydney lease.</li><li>Use one main button per view; make the rest secondary or ghost.</li></ul></div><div class="dont"><h4>Don&rsquo;t</h4><ul><li>Stretch a button across a wide card or page.</li><li>Centre a lone button in a wide area.</li><li>Name a place when you mean an outcome: Open License Tracker.</li><li>Put a main button inside a tinted box of the same colour.</li></ul></div></div>')

a('<h3 class="g-sub">Form controls</h3><p class="g-note">Labels above, 10px corners, a darker border than cards. Errors appear after submit, in words.</p>')
a(f'''<div class="g-stage"><div class="g-grid g-grid--3">
<div class="ls-field"><label for="f1">Company name</label><input class="ls-input" id="f1" placeholder="Northwind Labs"><span class="ls-hint">As it appears on invoices</span></div>
<div class="ls-field"><label for="f2">Market</label><select class="ls-select" id="f2"><option>Chicago, IL</option><option>Austin, TX</option></select></div>
<div class="ls-field"><label for="f3">Work email</label><input class="ls-input" id="f3" value="pat@" aria-invalid="true"><span class="ls-error">{icon("alert", 14)}Enter a full email address</span></div>
</div><div class="g-row" style="margin-top:20px;gap:24px">
<label class="ls-check"><input type="checkbox" checked> Instant book only</label>
<label class="ls-check"><input type="checkbox"> Include day passes</label>
<label class="ls-check"><input type="radio" name="r" checked> Monthly</label>
<label class="ls-check"><input type="radio" name="r"> Annual</label>
<label class="ls-check"><input type="checkbox" class="ls-toggle" checked style="border:0"> Email me updates</label>
</div></div>''')

a('<h3 class="g-sub">Selection</h3><p class="g-note">One rule for anything selected: Sky ground, Ocean border, Ocean text. Segmented controls use a Deep Sea thumb.</p>')
a(f'''<div class="g-stage"><div class="g-row">
<button class="ls-chip" aria-pressed="true">{icon("check", 14)}Desk</button><button class="ls-chip" aria-pressed="false">Office</button><button class="ls-chip" aria-pressed="false">Meeting room</button><button class="ls-chip" aria-pressed="false">{icon("zap", 14)}Instant book</button>
<span style="flex:1"></span>
<div class="ls-segmented" role="group" aria-label="View"><button aria-pressed="true">List</button><button aria-pressed="false">Map</button></div>
</div>
<div class="g-grid g-grid--3" style="margin-top:20px">
<button class="ls-tile is-selected" aria-pressed="true"><strong>Hourly</strong><span class="ls-small">Meeting rooms and desks by the hour</span></button>
<button class="ls-tile" aria-pressed="false"><strong>Monthly</strong><span class="ls-small">Private offices and memberships</span></button>
<button class="ls-tile" aria-pressed="false"><strong>Dedicated</strong><span class="ls-small">A space of your own, 12 months or more</span></button>
</div>
<div class="ls-tabs" role="tablist" style="margin-top:24px"><button role="tab" aria-selected="true">Overview</button><button role="tab" aria-selected="false">Spaces</button><button role="tab" aria-selected="false">Activity</button></div>
</div>''')

a('<h3 class="g-sub">Status, badges and alerts</h3><p class="g-note">Quiet status (a dot and a word) is the default. Tinted badges are for emphasis, where status is the point. Workflow stages are neutral; the stepper shows progress.</p>')
a('<div class="g-stage"><span class="g-tag">Quiet status: default</span><div class="g-row" style="gap:20px"><span class="ls-status ls-status--success">Active</span><span class="ls-status ls-status--warning">Expiring soon</span><span class="ls-status ls-status--danger">Overdue</span><span class="ls-status">Draft</span><span><b class="ls-num" style="color:var(--ls-text-heading)">79</b> <span class="ls-status ls-status--word ls-status--success">Good</span></span><span class="ls-figure">$2.0–2.8M <small>over 3 years</small></span></div></div>')
a('<span class="g-tag" style="display:block;margin:16px 0 0">Tinted badges: emphasis</span>')
a(f'''<div class="g-stage"><div class="g-row">
<span class="ls-badge ls-badge--success ls-badge--dot">Active</span><span class="ls-badge ls-badge--warning ls-badge--dot">Expiring soon</span><span class="ls-badge ls-badge--danger ls-badge--dot">Overdue</span><span class="ls-badge ls-badge--info">New</span><span class="ls-badge ls-badge--dot">Draft</span><span class="ls-badge ls-badge--stage">Evaluation</span><span class="ls-badge ls-badge--stage">Negotiation</span><span class="ls-badge ls-badge--accent">{icon("bot", 12)}Agent</span>
</div>
<ol class="ls-stepper" style="margin-top:24px"><li class="is-done">Requirement</li><li class="is-done">Sourcing</li><li class="is-current">Evaluation</li><li>Negotiation</li><li>Signed</li></ol>
<div style="display:grid;gap:12px;margin-top:24px">
<div class="ls-alert">{icon("info")}<div><strong>Pricing updates on Jan 1.</strong> Current plans keep their rate until renewal.</div></div>
<div class="ls-alert ls-alert--success">{icon("check")}<div><strong>Reservation confirmed.</strong> We sent the details to your email.</div></div>
<div class="ls-alert ls-alert--warning">{icon("alert")}<div><strong>3 licences expire this month.</strong> Renew them to keep access.</div></div>
</div></div>''')

a('<h3 class="g-sub">Callouts</h3><p class="g-note">A callout is an alert with one action: the message on the left, the action at its natural size on the right (below the message on phones). Recommendations and tips use the neutral ground, so the button carries the weight. Status colours are for status: green only for something that just succeeded, amber and red for things that need attention. A fact that doesn&rsquo;t change, such as where a record came from, isn&rsquo;t a callout; it&rsquo;s a meta line.</p>')
a(f'''<div class="g-stage ls-compact"><span class="g-tag">Compact</span><div style="display:grid;gap:12px">
<div class="ls-alert ls-alert--neutral">{icon("info")}<div class="ls-alert__body"><strong>Recommended next step</strong><p>No booking history in leased cities, so coverage uses headcount instead of real demand.</p></div><div class="ls-alert__actions"><button class="ls-btn ls-btn--secondary ls-btn--sm">Add booking history</button></div><button class="ls-alert__x" aria-label="Dismiss">{icon("x")}</button></div>
<div class="ls-alert ls-alert--warning">{icon("alert")}<div class="ls-alert__body"><strong>3 licences expire this month.</strong><p>Renew them before Dec 31 to keep access.</p></div><div class="ls-alert__actions"><button class="ls-btn ls-btn--primary ls-btn--sm">Review licences</button></div></div>
<div class="ls-alert ls-alert--success">{icon("check")}<div class="ls-alert__body"><strong>Requirement created.</strong><p>REQ-1242 is in Transaction Manager.</p></div><div class="ls-alert__actions"><button class="ls-btn ls-btn--ghost ls-btn--sm">Open REQ-1242</button></div><button class="ls-alert__x" aria-label="Dismiss">{icon("x")}</button></div>
<p class="ls-meta" style="margin:4px 0 0">From Workplace Strategist &middot; REQ-1242 &middot; Nov 23 &middot; <a href="#components" style="color:var(--ls-text-link);font-weight:600">Open in Transaction Manager</a></p>
</div></div>''')
a('<div class="g-dd"><div><h4>Do</h4><ul><li>Say the problem, then give one action that fixes it.</li><li>Use the neutral callout for recommendations; keep it quieter than the main content.</li><li>Show a list of next steps as rows, each row the target, with a chevron and its result.</li><li>Let people dismiss a recommendation; show a success callout only right after the action, then let it go.</li></ul></div><div class="dont"><h4>Don&rsquo;t</h4><ul><li>Put a full-width button in a callout.</li><li>Show more than one main button in a callout.</li><li>Keep a green box on screen for a fact that doesn&rsquo;t change.</li><li>Let a callout outweigh the content it supports.</li></ul></div></div>')

a('<h3 class="g-sub">Cards</h3><p class="g-note">16px corners. Border by default; raised for things that sit above the page; Sky for featured; Deep Sea for a closing call to action.</p>')
a(f'''<div class="g-grid">
<div class="ls-card"><span class="ls-icon-tile">{icon("building")}</span><h3 class="g-card-h">Bordered</h3><p class="g-card-p">Default inside apps.</p></div>
<div class="ls-card ls-card--raised"><span class="ls-icon-tile">{icon("calendar")}</span><h3 class="g-card-h">Raised</h3><p class="g-card-p">Website and dashboards.</p></div>
<div class="ls-card ls-card--tint"><span class="ls-icon-tile" style="background:#fff">{icon("zap")}</span><h3 class="g-card-h">Tinted</h3><p class="g-card-p">Featured or highlighted.</p></div>
<div class="ls-card ls-card--inverse"><span class="ls-icon-tile" style="background:rgba(255,255,255,.1);color:var(--ls-arctic-500)">{icon("users")}</span><h3 class="g-card-h" style="color:#fff">Inverse</h3><p class="g-card-p" style="color:rgba(255,255,255,.75)">Closing calls to action.</p></div>
</div>''')

a('<h3 class="g-sub">Listing card</h3><p class="g-note">For Search &amp; Browse. Image first, name, place, then price with its unit.</p><div class="g-grid">')
for name, place, price, unit, tag, bg in [("Fulton Market Studio", "West Loop, Chicago", "$45", "/ hour", "Instant book", "linear-gradient(135deg,#B8D2E3,#80B0CE)"),
                                          ("Riverside Commons", "Downtown, Austin", "$650", "/ month", "", "linear-gradient(135deg,#ECF8F6,#A1DED2)"),
                                          ("Harbor Point Offices", "Seaport, Boston", "$32", "/ day", "Instant book", "linear-gradient(135deg,#E7EFF4,#4088B5)")]:
    b = f'<span class="ls-badge">{icon("zap", 12)}{tag}</span>' if tag else ""
    a(f'<a class="ls-listing" href="#components"><div class="ls-listing__img" style="background:{bg}">{b}</div><div class="ls-listing__body"><p class="ls-listing__title">{name}</p><span class="ls-meta" style="display:flex;gap:4px;align-items:center">{icon("pin", 13)}{place}</span><p class="ls-listing__price" style="margin-bottom:0">{price} <span>{unit}</span></p></div></a>')
a('</div>')

a('<h3 class="g-sub">Menu, tooltip, empty state</h3>')
a(f'''<div class="g-grid g-grid--3">
<div class="g-stage g-stage--wash"><div class="ls-menu"><button>{icon("file", 16)}Open</button><button>{icon("download", 16)}Export CSV</button><hr><button style="color:var(--ls-status-danger-text)">{icon("x", 16)}Archive</button></div></div>
<div class="g-stage g-stage--wash" style="display:grid;place-items:center"><span class="ls-tooltip">Instant book: confirmed straight away, no host approval</span></div>
<div class="g-stage"><div class="ls-empty" style="padding:16px"><span class="ls-icon-tile">{icon("search")}</span><strong class="ls-label">No spaces match</strong><span class="ls-small">Try a wider area or fewer filters.</span><button class="ls-btn ls-btn--secondary ls-btn--sm">Clear filters</button></div></div>
</div>''')

a('<h3 class="g-sub">Data in cards</h3><p class="g-note">Added after the proof screens: meter, segmented bar with legend, filter control, section label and action list.</p>')
a(f'''<div class="g-stage ls-compact"><div class="g-grid g-grid--2">
<div style="display:grid;gap:14px"><p class="ls-section-label" style="margin:0">Section label</p>
<div class="g-row"><button class="ls-filter">Region: <b>US</b></button><button class="ls-filter">Period: <b>Last 12 months</b></button></div>
<div><div class="g-row" style="justify-content:space-between;font:400 13px var(--ls-font);color:var(--ls-text-secondary)"><span>Adoption rate</span><b style="color:var(--ls-text-heading)">84%</b></div><div class="ls-meter" style="margin-top:6px"><i style="width:84%"></i></div></div>
<div class="ls-meter ls-meter--warning"><i style="width:69%"></i></div>
<div class="ls-segbar"><i style="width:60%;background:var(--ls-chart-categorical-1)"></i><i style="width:18%;background:var(--ls-chart-categorical-2)"></i><i style="width:7%;background:var(--ls-chart-categorical-3)"></i><i style="width:15%;background:var(--ls-chart-categorical-4)"></i></div>
<ul class="ls-legend"><li style="--_c:var(--ls-chart-categorical-1)">Leased <b>60%</b></li><li style="--_c:var(--ls-chart-categorical-2)">Dedicated <b>18%</b></li><li style="--_c:var(--ls-chart-categorical-3)">Managed <b>7%</b></li><li style="--_c:var(--ls-chart-categorical-4)">On demand <b>15%</b></li></ul></div>
<ol class="ls-actions"><li><a href="#components"><span class="n">01</span><span>Right-size Sydney at its lease event</span><span class="ls-figure">$2.0–2.8M</span>{icon("chevron", 16) if "chevron" in ICONS else ""}</a></li><li><a href="#components"><span class="n">02</span><span>Expand platform access</span><span class="ls-figure">3,515 people</span></a></li><li><a href="#components"><span class="n">03</span><span>Plan the New York lease event</span><span class="ls-figure">20 months</span></a></li></ol>
</div></div>''')

a('<h3 class="g-sub">Records and details</h3><p class="g-note">New in v5.1, from the complete proof pages. Key and value list with verified marks, decision timeline, ranked list, person cell, link card and pull quote.</p>')
a(f'''<div class="g-stage ls-compact"><div class="g-grid g-grid--2">
<div class="ls-card"><h4 class="ls-h3">Market snapshot</h4><dl class="ls-kv"><dt>Monthly cost</dt><dd>$320.0K<span class="ls-verified" title="Verified">{icon("check", 13)}</span></dd><dt>Committed seats</dt><dd>380<span class="ls-verified" title="Verified">{icon("check", 13)}</span></dd><dt>Cost per occupied seat-day</dt><dd>$144 / day</dd><dt>End date</dt><dd>Aug 31, 2028</dd></dl></div>
<div class="ls-card"><h4 class="ls-h3">Decision timeline</h4><ol class="ls-timeline"><li class="is-now"><b>Today</b><span class="ls-meta">Dec 10, 2026</span></li><li><b>Notice deadline</b><span class="ls-meta">In 17 months</span></li><li><b>Term ends</b><span class="ls-meta">In 20 months</span></li></ol>
<blockquote class="ls-pullquote">Right-sizing keeps a home base for the teams who use it, and moves the rest to on-demand space.</blockquote></div>
<div class="ls-card"><h4 class="ls-h3" style="margin-bottom:12px">Top markets</h4><ol class="ls-ranked"><li><span class="ls-ranked__n">1</span><div class="ls-ranked__body"><div class="g-row" style="justify-content:space-between"><strong class="ls-label">New York, NY</strong><span class="ls-figure">$96,420</span></div><span class="ls-meta">Northeast · 494 reservations</span><div class="ls-meter"><i style="width:100%"></i></div></div></li><li><span class="ls-ranked__n">2</span><div class="ls-ranked__body"><div class="g-row" style="justify-content:space-between"><strong class="ls-label">Austin, TX</strong><span class="ls-figure">$71,310</span></div><span class="ls-meta">South · 446 reservations</span><div class="ls-meter"><i style="width:74%"></i></div></div></li></ol></div>
<div style="display:grid;gap:12px;align-content:start"><div class="ls-table-wrap"><table class="ls-table"><tbody><tr><td><span class="ls-person"><span class="ls-avatar">AM</span><strong>Alex Morgan</strong></span></td><td class="is-num">34 bookings</td></tr><tr><td><span class="ls-person"><span class="ls-avatar">PS</span><strong>Priya Sharma</strong></span></td><td class="is-num">31 bookings</td></tr></tbody></table><div class="ls-table-foot"><a href="#components">View all employees</a></div></div>
<a class="ls-card ls-linkcard" href="#components"><span class="ls-icon-plain">{icon("chart")}</span><span><strong class="ls-label">Scenario Modeler</strong><span class="ls-small" style="display:block">Model future portfolio configurations.</span></span>{icon("chevron", 16) if "chevron" in ICONS else ""}</a></div>
</div></div>''')

a('<h3 class="g-sub">Website patterns</h3><p class="g-note">Comfortable density. Carousel with round arrow buttons, testimonial card, scrolling logo band and feature tabs on Deep Sea. Behaviour comes from <code>tokens/components.js</code>; the logo band stops for reduced motion.</p>')
a('<div class="g-stage ls-comfortable"><div class="g-row" style="justify-content:space-between;margin-bottom:16px"><strong class="ls-label">Carousel</strong><div class="ls-carousel__nav">' +
  f'<button class="ls-btn ls-btn--secondary ls-btn--icon ls-btn--sm" style="border-radius:50%" data-carousel="g-car" data-dir="-1" aria-label="Previous">{icon("chevron-left", 16) if "chevron-left" in ICONS else "&lsaquo;"}</button>' +
  f'<button class="ls-btn ls-btn--secondary ls-btn--icon ls-btn--sm" style="border-radius:50%" data-carousel="g-car" data-dir="1" aria-label="Next">{icon("chevron", 16) if "chevron" in ICONS else "&rsaquo;"}</button></div></div><div class="ls-carousel ls-carousel--3" id="g-car">')
for q, who, org, m in [("We decide from what people actually do, not from headcount.", "Director of workplace", "Fabrikam", "F"), ("Month-to-month terms mean our space grows with the team, not ahead of it.", "Chief executive", "Adatum", "A"),
                       ("Teams in markets with no office can still get together when they need to.", "Real estate lead", "Northwind Labs", "N"), ("Budgeting for next year takes an afternoon.", "Workplace experience manager", "Contoso", "C")]:
    a(f'<figure class="ls-card ls-testimonial ls-carousel__item"><blockquote>&ldquo;{q}&rdquo;</blockquote><figcaption><span class="ls-avatar">{m}</span><span><b>{who}</b><span class="ls-meta" style="display:block">{org}</span></span></figcaption></figure>')
a('</div><div class="ls-marquee" style="margin-top:28px" aria-label="Customer logos"><div class="ls-marquee__track">' + "".join(f'<span class="g-wordmark">{n}</span>' for n in ["Northwind", "Contoso", "Fabrikam", "Tailspin", "Litware", "Adatum", "Woodgrove", "Proseware"]) * 2 + '</div></div></div>')
a('<div class="g-stage" style="background:var(--ls-surface-inverse);margin-top:16px"><div class="ls-feature-tabs"><div class="ls-feature-tabs__list" role="tablist" aria-label="Products">')
FT = [("Plan your portfolio", "Workplace Strategist", "See where to focus, commit and flex."), ("Track every agreement", "License Administrator", "Stay ahead of every renewal."), ("Control access and spend", "Workplace Manager", "Budgets and booking rules by team.")]
for i, (h, prod, d) in enumerate(FT):
    a(f'<button role="tab" id="g-ft-{i}" aria-controls="g-ftp-{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}"><b>{h}</b><span>{prod}</span></button>')
a('</div>')
for i, (h, prod, d) in enumerate(FT):
    a(f'<div class="ls-feature-tabs__panel" role="tabpanel" id="g-ftp-{i}" aria-labelledby="g-ft-{i}"{"" if i == 0 else " hidden"}><div class="ls-feature-tabs__copy"><p>{d}</p><ul class="ls-ticks"><li>{icon("check", 16)}One record for every location</li><li>{icon("check", 16)}Costed options, fast</li></ul></div><div class="ls-card" style="color:var(--ls-text-body)"><p class="ls-eyebrow">{prod}</p><p class="ls-small" style="margin:6px 0 0">Product example goes here.</p></div></div>')
a('</div></div>')

a('<h3 class="g-sub">Modal</h3><p class="g-note">The small confirm. Every size, type and rule is in <a href="#overlays">Modals and menus</a>.</p>')
a(f'''<div class="g-stage g-stage--wash" style="background:rgba(0,41,58,.55);display:grid;place-items:center;padding:32px 16px"><div class="ls-modal ls-modal--sm" role="dialog" aria-label="Remove member">
<div class="ls-modal__head"><h3 class="ls-h3">Remove Jordan Lee?</h3><button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm" aria-label="Close">{icon("x")}</button></div>
<div class="ls-modal__body">They lose access to company spaces straight away. Their past reservations stay in reports.</div>
<div class="ls-modal__foot"><button class="ls-btn ls-btn--ghost">Cancel</button><button class="ls-btn ls-btn--danger">Remove</button></div></div></div>''')
a('</section>')

# ---------- modals, menus and other overlays ----------
import overlays
A.extend(overlays.section(icon, e))

# ---------- headers ----------
a('''<section class="g-sec" id="headers">
  <p class="ls-eyebrow">Patterns</p>
  <h2 class="ls-h2">Page headers</h2>
  <p class="g-lead">There is no single required header. Choose one of four by what the page is for.</p>''')
a(f'''<h3 class="g-sub">1. Light header</h3><p class="g-note">The app default. Eyebrow names the product or section; title names the page; actions on the right.</p>
<div class="ls-compact" style="border:1px solid var(--ls-border-line);border-radius:var(--ls-radius-lg);overflow:hidden"><div class="ls-header"><div class="ls-header__text"><p class="ls-eyebrow">Workplace Manager</p><h1 class="ls-title">Locations</h1><p>12 locations across 4 markets</p></div><div class="ls-header__actions"><button class="ls-btn ls-btn--secondary">{icon("download")}Export</button><button class="ls-btn ls-btn--primary">{icon("plus")}Add location</button></div></div><div style="height:40px;background:var(--ls-surface-app)"></div></div>
<h3 class="g-sub">2. Brand header</h3><p class="g-note">A Deep Sea band for landing and overview pages, where a page opens a product.</p>
<div class="ls-compact" style="border-radius:var(--ls-radius-lg);overflow:hidden"><div class="ls-header ls-header--brand"><div class="ls-header__text"><p class="ls-eyebrow">Transaction Manager</p><h1 class="ls-title">Good morning, Alex</h1><p>4 requirements need a decision this week</p></div><div class="ls-header__actions"><button class="ls-btn ls-btn--on-dark">{icon("plus")}New requirement</button></div></div></div>
<h3 class="g-sub">3. Context bar</h3><p class="g-note">One slim row for analysis canvases such as Strategist, where the work needs the height.</p>
<div class="ls-compact" style="border:1px solid var(--ls-border-line);border-radius:var(--ls-radius-lg);overflow:hidden"><div class="ls-header ls-header--bar"><div class="ls-header__text"><nav class="ls-crumbs"><a href="#headers">Portfolio</a><span>/</span><span>Scenario B</span></nav></div><div class="ls-header__actions"><div class="ls-segmented"><button aria-pressed="true">Cost</button><button aria-pressed="false">Seats</button></div><button class="ls-btn ls-btn--primary ls-btn--sm">Share</button></div></div><div style="height:40px;background:var(--ls-surface-app)"></div></div>
<h3 class="g-sub">4. Website hero</h3><p class="g-note">Light, or Sky on explainer pages.</p>
<div style="border:1px solid var(--ls-border-line);border-radius:var(--ls-radius-lg);overflow:hidden"><div class="ls-hero ls-hero--sky"><p class="ls-eyebrow">Workplace Strategist</p><h1 class="ls-h2">See every lease, seat and dollar in one place</h1><p>Model your portfolio, compare scenarios and plan the next move with your broker.</p><div class="g-row" style="justify-content:center"><button class="ls-btn ls-btn--primary ls-btn--hero">Get started</button><button class="ls-btn ls-btn--secondary ls-btn--hero">Book a demo</button></div></div></div>''')
a('</section>')

# ---------- in context ----------
a('''<section class="g-sec" id="screens">
  <p class="ls-eyebrow">In context</p>
  <h2 class="ls-h2">A compact app screen</h2>
  <p class="g-lead">Side navigation, light header, stat cards and a table, all at compact density. Example data only.</p>''')
a('<div class="g-app ls-compact"><nav class="ls-sidenav" aria-label="Example"><div class="ls-sidenav__group">Workplace</div>')
for lab, ic, cur in [("Dashboard", "dashboard", True), ("Locations", "building", False), ("Members", "users", False), ("Reservations", "calendar", False), ("Reports", "chart", False)]:
    a(f'<a href="#screens"{CUR if cur else ""}>{icon(ic)}{lab}</a>')
a('<div class="ls-sidenav__group">Deals</div>')
for lab, ic in [("Requirements", "file"), ("Agents", "bot")]:
    a(f'<a href="#screens">{icon(ic)}{lab}</a>')
a(f'''</nav><div class="g-app__main"><div class="ls-header"><div class="ls-header__text"><p class="ls-eyebrow">Workplace Manager</p><h1 class="ls-title">Dashboard</h1><p>Northwind Labs · Nov 2026</p></div><div class="ls-header__actions"><div class="ls-segmented"><button aria-pressed="false">30 days</button><button aria-pressed="true">90 days</button></div><button class="ls-btn ls-btn--secondary">{icon("download")}Export</button></div></div>
<div class="g-app__body"><div class="g-stats">''')
for lab, val, det, tr in [("Spend", "$184,200", "vs last quarter", ("up", "+12%")), ("Bookings", "1,284", "across 31 venues", None), ("Active members", "612", "of 740 invited", None), ("Utilisation", "68%", "of booked hours", ("down", "−4 pts"))]:
    t = f'<span class="ls-trend--{tr[0]}">{tr[1]}</span>' if tr else ""
    a(f'<div class="ls-card"><div class="ls-stat"><span class="ls-stat__label">{lab}</span><span class="ls-stat__value">{val}</span><span class="ls-stat__detail">{t}{det}</span></div></div>')
a('</div><div class="ls-table-wrap"><table class="ls-table"><thead><tr><th>Location</th><th>Market</th><th>Status</th><th class="is-num">Bookings</th><th class="is-num">Spend</th><th>Renews</th></tr></thead><tbody>')
for loc, mk, st, b, s, r in [("Fulton Market Studio", "Chicago", ("success", "Active"), "412", "$58,900", "Mar 3, 2027"),
                             ("Riverside Commons", "Austin", ("warning", "Expiring soon"), "268", "$41,350", "Dec 31"),
                             ("Harbor Point Offices", "Boston", ("success", "Active"), "355", "$49,700", "Jun 15, 2027"),
                             ("Mission Bay Hub", "San Francisco", ("neutral", "Paused"), "249", "$34,250", "Feb 1, 2027")]:
    cls = "" if st[0] == "neutral" else f" ls-badge--{st[0]}"
    a(f'<tr{SEL if loc.startswith("River") else ""}><td><strong>{loc}</strong></td><td>{mk}</td><td><span class="ls-badge ls-badge--dot{cls}">{st[1]}</span></td><td class="is-num">{b}</td><td class="is-num">{s}</td><td>{r}</td></tr>')
a('</tbody></table></div></div></div></div></section>')

# ---------- data ----------
cat = P["chart"]["categorical"]
a('''<section class="g-sec" id="data">
  <p class="ls-eyebrow">Data</p>
  <h2 class="ls-h2">Data and charts</h2>
  <p class="g-lead">Six chart colours, led by Ocean, in a fixed order. They are kept apart from the status colours and checked for colour-blind separation.</p>
  <div class="g-grid" style="grid-template-columns:repeat(auto-fill,minmax(140px,1fr))">''')
for i, hx in enumerate(cat, 1):
    c = cr(hx, "#FFFFFF")
    note = "needs labels" if c < 3 else f"{c:.1f}:1"
    a(f'<div class="g-sw"><div class="g-sw__chip" style="background:{hx};color:{ink(hx)};height:64px">{i}</div><div class="g-sw__body"><span class="g-sw__name">Series {i}</span><span class="g-sw__hex">{hx}</span><span class="g-sw__use">{note}</span></div></div>')
a('</div>')
a('<h3 class="g-sub">Sequential and diverging</h3><p class="g-note">One hue, light to dark, for amounts. Two hues around a grey midpoint for above and below a target.</p>')
a('<div class="g-ramp" style="grid-template-columns:repeat(6,minmax(0,1fr))">' + "".join(f'<div style="background:{h};color:{ink(h)}"><span>{h}</span></div>' for h in P["chart"]["sequential"]) + '</div>')
dv = P["chart"]["diverging"]
a(f'<div class="g-ramp" style="grid-template-columns:repeat(3,minmax(0,1fr));margin-top:12px">' + "".join(f'<div style="background:{h};color:{ink(h)}">{n}<span>{h}</span></div>' for n, h in [("Below", dv["negative"]), ("Midpoint", dv["midpoint"]), ("Above", dv["positive"])]) + '</div>')
a('<h3 class="g-sub">Chart types</h3><p class="g-note">New in v5.1. Thin marks with 4px rounded ends, hover values from <code>data-tip</code>, the peak labelled rather than recoloured, and a legend or direct labels. Summary figures sit under a trend; deltas under columns.</p>')
week = [("Mon", 68, "−3.1%", "down"), ("Tue", 89, "+15.7%", "up"), ("Wed", 80, "+4.2%", "up"), ("Thu", 84, "+11.4%", "up"), ("Fri", 52, "−8.9%", "down")]
col = ['<div class="ls-chart"><svg viewBox="0 0 420 200" role="img" aria-label="Bookings by weekday"><g class="grid">' + "".join(f'<line x1="32" x2="412" y1="{170 - v * 1.5}" y2="{170 - v * 1.5}"/>' for v in (0, 50, 100)) + '</g><g class="axis">' + "".join(f'<text x="26" y="{174 - v * 1.5}" text-anchor="end">{v}</text>' for v in (0, 50, 100)) + '</g>']
for i, (d, v, c, dr) in enumerate(week):
    cx = 70 + i * 74
    col.append(f'<path class="ls-mark" tabindex="0" d="M{cx - 14},170 V{170 - v * 1.5 + 4} q0,-4 4,-4 h20 q4,0 4,4 V170 Z" fill="var(--ls-chart-categorical-1)" data-tip="&lt;b&gt;{v} bookings&lt;/b&gt;{d}"></path><text class="ls-chart__label" x="{cx}" y="190" text-anchor="middle">{d}</text>')
    if v == 89:
        col.append(f'<text class="ls-chart__label" x="{cx}" y="{170 - v * 1.5 - 8}" text-anchor="middle" style="font-weight:600;fill:var(--ls-text-heading)">Peak {v}</text>')
col.append('</svg><div class="ls-chart__tip"></div></div><div class="ls-deltas">' + "".join(f'<span><b>{d}</b><span class="ls-trend--{dr}">{c}</span></span>' for d, v, c, dr in week) + '</div>')
groups = [("Individual work", 58), ("Small group (2–4)", 27), ("Team meeting (5–10)", 14), ("Large event (11+)", 1)]
import math
C = 2 * math.pi * 48
off = 0
ring = []
for i, (n, pc) in enumerate(groups):
    ln = C * pc / 100
    ring.append(f'<circle cx="60" cy="60" r="48" fill="none" stroke="var(--ls-chart-categorical-{i + 1})" stroke-width="16" stroke-dasharray="{max(ln - 2, 1):.2f} {C:.2f}" stroke-dashoffset="{-off:.2f}" transform="rotate(-90 60 60)"><title>{n}: {pc}%</title></circle>')
    off += ln
donut = ('<div class="ls-donut"><svg class="ls-donut__ring" viewBox="0 0 120 120" role="img" aria-label="Reservations by group size">' + "".join(ring) +
         '<text x="60" y="58" text-anchor="middle" class="ls-donut__value">58%</text><text x="60" y="74" text-anchor="middle" class="ls-donut__label">individual</text></svg><ul class="ls-donut__legend">' +
         "".join(f'<li><span class="ls-swatch" style="background:var(--ls-chart-categorical-{i + 1})"></span><span>{n}</span><b class="ls-num">{pc}%</b></li>' for i, (n, pc) in enumerate(groups)) + '</ul></div>')
bars = '<div class="ls-barlist">' + "".join(f'<div><div class="g-row" style="justify-content:space-between"><span class="ls-label" style="font-weight:500">{n}</span><span class="ls-meta ls-num">{b} · <b style="color:var(--ls-text-heading)">{pc}%</b></span></div><div class="ls-meter"><i style="width:{pc / 38 * 100:.0f}%"></i></div></div>' for n, b, pc in [("Meeting room", 407, 38), ("Private office", 300, 28), ("Hot desk", 193, 18)]) + '</div>'
brk = ('<div class="ls-segbar" style="height:10px"><i style="width:94.3%;background:var(--ls-status-success-dot)"></i><i style="width:1.6%;background:var(--ls-ocean-500)"></i><i style="width:2.8%;background:var(--ls-neutral-400)"></i><i style="width:1.3%;background:var(--ls-status-danger-dot)"></i></div><ul class="ls-breakdown">' +
       "".join(f'<li><span class="ls-status {k}">{l}</span><span class="ls-num">{c}</span><span class="ls-num ls-meta">{p}</span><span class="ls-trend--{d} ls-num">{dl}</span></li>' for l, k, c, p, d, dl in [("Completed", "ls-status--success", 349, "94.3%", "up", "+1.8%"), ("Active", "ls-status--info", 6, "1.6%", "up", "+12%"), ("Cancelled", "ls-status--danger", 5, "1.3%", "down", "−8%")]) + '</ul>')
summ = '<div class="ls-summary" style="margin-top:0;border-top:0;padding-top:0"><div><span class="ls-stat__label">Period average</span><b class="ls-num">76.4%</b></div><div><span class="ls-stat__label">Peak</span><b class="ls-num">84.0%</b></div><div><span class="ls-stat__label">Total growth</span><b class="ls-num ls-trend--up">+20.0 pts</b></div></div>'
a('<div class="g-grid g-grid--2 ls-compact">' +
  f'<div class="ls-card"><h4 class="ls-h3">Columns with deltas</h4>{"".join(col)}</div>' +
  f'<div class="ls-card"><h4 class="ls-h3" style="margin-bottom:12px">Donut with legend</h4>{donut}<p class="ls-meta" style="margin:12px 0 0">Four parts at most; otherwise use a bar list.</p></div>' +
  f'<div class="ls-card"><h4 class="ls-h3" style="margin-bottom:12px">Bar list</h4>{bars}</div>' +
  f'<div class="ls-card"><h4 class="ls-h3" style="margin-bottom:12px">Status breakdown</h4>{brk}<p class="ls-meta" style="margin:12px 0 0">States, so status colours are right here. Every row has its word.</p></div>' +
  f'<div class="ls-card" style="grid-column:1/-1"><h4 class="ls-h3" style="margin-bottom:12px">Summary figures</h4>{summ}<p class="ls-meta" style="margin:12px 0 0">Under a trend chart. The map pattern (bubbles in the sequential ramp, others dim on hover, a table view) is on the <a href="../proof/workplace-manager.html">Workplace Manager proof</a>.</p></div>' +
  '</div>')
a('<div class="g-dd" style="margin-top:24px"><div><h4>Do</h4><ul><li>Assign colours in order: series 1 is always Ocean.</li><li>Keep a colour with its item when filters change.</li><li>Label lines and bars directly; add a legend for two or more series.</li><li>Offer a table view for every chart.</li></ul></div><div class="dont"><h4>Don&rsquo;t</h4><ul><li>Use green, amber or red for a series.</li><li>Use two y-axes on one chart.</li><li>Add a 7th colour; group the rest as &ldquo;Other&rdquo;.</li><li>Colour value labels; they stay in text colours.</li></ul></div></div>')
a('</section>')

# ---------- writing ----------
a('''<section class="g-sec" id="writing">
  <p class="ls-eyebrow">Content</p>
  <h2 class="ls-h2">Writing</h2>
  <p class="g-lead">Plain, short and specific. Say what will happen.</p>
  <div class="ls-table-wrap"><table class="ls-table"><thead><tr><th>Topic</th><th>Rule</th><th>Example</th></tr></thead><tbody>''')
for t, r, ex in [("Case", "Sentence case for buttons, titles, tabs and menus", "Add location, not Add Location"),
                 ("Buttons", "Verb first; name the thing", "Book space, Export CSV, Remove member"),
                 ("Dates", "Month day, year; drop the year within the current year", "Nov 8, 2026 · Nov 8"),
                 ("Times", "12-hour with a space and lowercase", "9:30 am – 1 pm"),
                 ("Money", "Currency symbol, no decimals over $100, unit after a slash", "$45 / hour · $1,250 / month"),
                 ("Numbers", "Commas from 1,000; % without a space", "1,284 bookings · 68%"),
                 ("Errors", "Say what happened and what to do", "Enter a full email address"),
                 ("Empty states", "Say why it is empty and offer a next step", "No spaces match. Try a wider area.")]:
    a(f'<tr><td><strong>{t}</strong></td><td>{e(r)}</td><td>{e(ex)}</td></tr>')
a('</tbody></table></div></section>')

# ---------- using v5 ----------
a('''<section class="g-sec" id="use">
  <p class="ls-eyebrow">For engineers</p>
  <h2 class="ls-h2">Using v5</h2>
  <p class="g-lead"><code>tokens/tokens.json</code> is the source of truth. <code>tokens/build.py</code> writes the CSS variables; <code>tokens/components.css</code> holds the component classes.</p>
<pre class="g-pre"><code>&lt;link rel="stylesheet" href="tokens/liquidspace.css"&gt;
&lt;link rel="stylesheet" href="tokens/components.css"&gt;

&lt;body class="ls"&gt;                 &lt;!-- comfortable by default --&gt;
  &lt;div class="app ls-compact"&gt;     &lt;!-- ops and Strategist --&gt;
    &lt;button class="ls-btn ls-btn--primary"&gt;Add location&lt;/button&gt;
  &lt;/div&gt;

/* In your own CSS, use semantic tokens, never hex */
.panel { background: var(--ls-surface-card); color: var(--ls-text-body);
         border: 1px solid var(--ls-border-line); border-radius: var(--ls-radius-lg); }</code></pre>
<h3 class="g-sub">Migrating from the ops guide (v4)</h3><p class="g-note">Find and replace, then check the screen.</p>
<div class="ls-table-wrap"><table class="ls-table"><thead><tr><th>Old value</th><th>v5 token</th></tr></thead><tbody>''')
for old, new in T["migration"]["ops"].items():
    dot = f'<span class="g-dot" style="background:{old}"></span>' if old.startswith("#") else ""
    a(f'<tr><td>{dot}<code>{e(old)}</code></td><td>{e(new)}</td></tr>')
a('</tbody></table></div><h3 class="g-sub">Migrating from the website</h3><div class="ls-table-wrap"><table class="ls-table"><thead><tr><th>Old value</th><th>v5 token</th></tr></thead><tbody>')
for old, new in T["migration"]["website"].items():
    a(f'<tr><td><code>{e(old)}</code></td><td>{e(new)}</td></tr>')
a('</tbody></table></div>')
a('<h3 class="g-sub">What comes next</h3><ol class="g-note" style="padding-left:20px;line-height:1.8"><li>Review of this draft.</li><li>Step 4: one screen per context restyled with v5, at <a href="../proof/">/proof/</a>.</li><li>Step 5: migrate each app, then Search &amp; Browse: a proposed new experience linked from the sales demo, and a restyle of the 13 current pages.</li></ol>')
a('</section>')

a(f'<footer class="g-foot">LiquidSpace Design System v{M["version"]} · {e(M["status"])} · Generated from tokens/tokens.json by guide/build.py. Example names and figures are illustrative.</footer>')
a('''</main></div>
<script>
(function () {
  var nav = document.querySelector('.g-nav'), btn = document.querySelector('.g-menu-btn');
  btn.addEventListener('click', function () { var o = nav.classList.toggle('is-open'); btn.setAttribute('aria-expanded', o); });
  var links = [].slice.call(document.querySelectorAll('#g-links a[href^="#"]'));
  links.forEach(function (l) { l.addEventListener('click', function () { nav.classList.remove('is-open'); btn.setAttribute('aria-expanded', false); }); });
  var secs = links.map(function (l) { return document.getElementById(l.getAttribute('href').slice(1)); });
  function spy() {
    var y = window.scrollY + 120, cur = 0;
    secs.forEach(function (s, i) { if (s && s.offsetTop <= y) cur = i; });
    links.forEach(function (l, i) { if (i === cur) l.setAttribute('aria-current', 'page'); else l.removeAttribute('aria-current'); });
  }
  window.addEventListener('scroll', spy, { passive: true }); spy();
  document.querySelectorAll('.ls-chip, .ls-segmented button, .ls-tile').forEach(function (b) {
    b.addEventListener('click', function () {
      if (b.closest('.ls-segmented') || b.classList.contains('ls-tile')) {
        var grp = b.closest('.ls-segmented') || b.parentElement;
        grp.querySelectorAll(b.closest('.ls-segmented') ? 'button' : '.ls-tile').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); x.classList.remove('is-selected'); });
        b.setAttribute('aria-pressed', 'true'); if (b.classList.contains('ls-tile')) b.classList.add('is-selected');
      } else { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); }
    });
  });
})();
</script>
</body>
</html>''')

out = ROOT / "guide" / "index.html"
out.write_text("\n".join(A) + "\n")
print(f"wrote {out} ({out.stat().st_size // 1024} KB)")
