#!/usr/bin/env python3
"""Build the step 4 proof screens: one real screen per context, restyled with v5.

Run:  python3 proof/build.py
Writes proof/index.html (before and after), proof/home.html, proof/workplace-manager.html,
proof/strategist.html. Company names and figures are made up; the layouts follow the real screens.
"""
import json, pathlib, hashlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "tokens" / "tokens.json").read_text())
CAT = T["primitive"]["chart"]["categorical"]
e = html.escape


def ver(rel):
    return hashlib.md5((ROOT / rel).read_bytes()).hexdigest()[:8]


ICONS = {
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "menu": '<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "right": '<path d="m9 18 6-6-6-6"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "up": '<path d="M7 17 17 7"/><path d="M7 7h10v10"/>',
    "home": '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "pin": '<path d="M20 10c0 4.99-5.54 10.19-7.4 11.8a1 1 0 0 1-1.2 0C9.54 20.19 4 14.99 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    "activity": '<path d="M22 12h-2.48a2 2 0 0 0-1.93 1.46l-2.35 8.36a.25.25 0 0 1-.48 0L9.24 2.18a.25.25 0 0 0-.48 0l-2.35 8.36A2 2 0 0 1 4.49 12H2"/>',
    "settings": '<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/>',
    "brush": '<path d="m9.06 11.9 8.07-8.06a2.85 2.85 0 1 1 4.03 4.03l-8.06 8.08"/><path d="M7.07 14.94c-1.66 0-3 1.35-3 3.02 0 1.33-2.5 1.52-2 2.02 1.08 1.1 2.49 2.02 4 2.02 2.2 0 4-1.8 4-4.04a3.01 3.01 0 0 0-3-3.02z"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/>',
    "card": '<rect width="20" height="14" x="2" y="5" rx="2"/><path d="M2 10h20"/>',
    "dollar": '<path d="M12 2v20"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "tasks": '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="m9 12 2 2 4-4"/>',
    "layers": '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
    "sliders": '<path d="M4 21v-7"/><path d="M4 10V3"/><path d="M12 21v-9"/><path d="M12 8V3"/><path d="M20 21v-5"/><path d="M20 12V3"/><path d="M2 14h4"/><path d="M10 8h4"/><path d="M18 16h4"/>',
    "map": '<path d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"/><path d="M15 5.764v15"/><path d="M9 3.236v15"/>',
    "building": '<path d="M6 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18Z"/><path d="M6 12H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2"/><path d="M18 9h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-2"/><path d="M10 6h4"/><path d="M10 10h4"/><path d="M10 14h4"/><path d="M10 18h4"/>',
    "chart": '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
    "store": '<path d="m2 7 4.41-4.41A2 2 0 0 1 7.83 2h8.34a2 2 0 0 1 1.42.59L22 7"/><path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/><path d="M2 7h20"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "trend": '<path d="M22 17 13.5 8.5 8.5 13.5 2 7"/><path d="M16 17h6v-6"/>',
    "calendar": '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>',
    "zap": '<path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
}


def icon(n, size=None):
    s = f' width="{size}" height="{size}"' if size else ""
    return f'<svg viewBox="0 0 24 24"{s} fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n]}</svg>'


LOGO = ('<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><rect width="28" height="28" rx="7" fill="#00293A"/>'
        '<path d="M8 20V8M8 20h12M12.5 15.5c3.5-1 6.5-4 7.5-8" stroke="#A1DED2" stroke-width="2.4" fill="none" stroke-linecap="round"/></svg>')


def head(title, extra=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · v5 proof</title>
<link rel="stylesheet" href="../tokens/liquidspace.css?v={ver("tokens/liquidspace.css")}">
<link rel="stylesheet" href="../tokens/components.css?v={ver("tokens/components.css")}">
<link rel="stylesheet" href="proof.css?v={ver("proof/proof.css")}">
{extra}</head>'''


RIBBON = ('<div class="p-ribbon"><span><b>v5 proof</b> · Draft for review · Example data</span>'
          '<a href="index.html">{icon} All proof screens</a></div>').replace("{icon}", icon("arrow", 14))


# ---------- app sidebar (shared by the two app screens) ----------
NAV = [
    ("Workplace Operations", "building", None, [
        ("Workplace Manager", [("Dashboard", "home"), ("Teams", "users"), ("Locations", "pin"), ("Activity", "activity"), ("Setup", "settings"), ("Branding", "brush")]),
        ("License Administrator", [("License Tracker", "file"), ("Payments", "card"), ("Funding Sources", "dollar"), ("Tasks", "tasks")]),
        ("Transaction Manager", [("Requirements", "file"), ("Tasks", "tasks")]),
    ]),
    ("Workplace Strategist", "chart", None, [(None, [("Portfolio Compiler", "layers"), ("Scenario Modeler", "sliders"), ("Hub Locator", "map")])]),
    ("Marketplace", "store", None, [(None, [("Search & Browse", "search")])]),
]


def sidebar(current):
    out = [f'<nav class="ls-sidenav p-side" aria-label="Products"><a class="p-side__brand" href="index.html">{LOGO}<span>LiquidSpace</span></a>']
    for pillar, ic, _, groups in NAV:
        out.append(f'<div class="p-pillar"><span class="ls-icon-tile ls-icon-tile--deep p-pillar__tile">{icon(ic)}</span>{e(pillar)}</div>')
        for g, items in groups:
            if g:
                out.append(f'<div class="ls-sidenav__group">{e(g)}</div>')
            for lab, iic in items:
                cur = ' aria-current="page"' if lab == current else ""
                out.append(f'<a href="#"{cur}>{icon(iic)}{e(lab)}</a>')
    out.append('</nav>')
    return "".join(out)


# =====================================================================
# 1. Website home
# =====================================================================
def home():
    A = [head("Home"), '<body class="ls ls-comfortable p-site">', RIBBON]
    a = A.append
    a(f'''<header class="p-topnav"><div class="p-wrap p-topnav__in">
  <a class="p-brand" href="#">{LOGO}<span>LiquidSpace</span></a>
  <nav class="p-topnav__links" aria-label="Main">
    <button class="ls-btn ls-btn--ghost">Workspace {icon("chev", 16)}</button>
    <button class="ls-btn ls-btn--ghost">Platform {icon("chev", 16)}</button>
    <a class="ls-btn ls-btn--ghost" href="#">Pricing</a>
    <button class="ls-btn ls-btn--ghost">Resources {icon("chev", 16)}</button>
  </nav>
  <div class="p-topnav__end">
    <a class="ls-btn ls-btn--primary ls-btn--sm p-hide-sm" href="#">Get demo</a>
    <button class="ls-btn ls-btn--secondary ls-btn--icon ls-btn--sm p-round" aria-label="Search">{icon("search")}</button>
    <button class="ls-btn ls-btn--secondary ls-btn--icon ls-btn--sm p-round" aria-label="Menu">{icon("menu")}</button>
  </div>
</div></header>
<main>
<section class="p-hero">
  <div class="p-wrap p-hero__in">
    <h1 class="ls-display p-hero__title">Find flexible workspace. <br>Run your entire portfolio.</h1>
    <p class="p-hero__lead">The marketplace for flexible office space, and the platform for companies to plan, source and manage workspace in every market.</p>
    <form class="p-search" role="search" onsubmit="return false">
      <label class="p-search__field">{icon("search", 20)}<span class="p-sr">Location</span><input placeholder="City, neighbourhood or address" aria-label="Location"></label>
      <button class="ls-btn ls-btn--blue">Find space</button>
    </form>
    <p class="p-hero__alt">Running your company&rsquo;s portfolio? <a href="#">See the Workplace Platform</a></p>
  </div>
</section>
<section class="p-logos"><div class="p-wrap">
  <p class="ls-eyebrow p-logos__label">Trusted by real estate and workplace teams at</p>
  <ul class="p-logos__row">''')
    for n in ["Northwind", "Contoso", "Fabrikam", "Tailspin", "Litware", "Adatum"]:
        a(f'<li>{n}</li>')
    a('</ul></div></section>')
    a('''<section class="p-sec"><div class="p-wrap">
  <p class="ls-eyebrow">One platform</p>
  <h2 class="ls-h2 p-sec__title">Everything between a single desk and a global portfolio</h2>
  <div class="p-cards">''')
    for ic, h, p, cta in [("store", "Marketplace", "Desks, offices and meeting rooms in 2,500 cities, bookable by the hour, day or month.", "Search spaces"),
                          ("building", "Workplace Platform", "Give teams access to flexible space under one account, with your policies and your spend controls.", "See the platform"),
                          ("chart", "Workplace Strategist", "See every lease, seat and dollar together, and model the next move before you sign.", "Explore Strategist")]:
        a(f'<article class="ls-card ls-card--raised p-card"><span class="ls-icon-tile">{icon(ic)}</span><h3 class="ls-h3">{h}</h3><p class="ls-body p-card__p">{p}</p><a class="p-card__link" href="#">{cta} {icon("arrow", 16)}</a></article>')
    a('</div></div></section>')
    a('<section class="p-sec p-sec--wash"><div class="p-wrap p-stats">')
    for v, l in [("2,500+", "cities with bookable space"), ("40,000", "workspaces listed"), ("1,200", "companies on the platform"), ("4.7", "average member rating")]:
        a(f'<div><span class="p-stats__v">{v}</span><span class="p-stats__l">{l}</span></div>')
    a('</div></section>')
    a(f'''<section class="p-sec"><div class="p-wrap">
  <div class="ls-card ls-card--inverse p-cta"><div><p class="ls-eyebrow">For workplace teams</p><h2 class="ls-h2">Plan, source and manage workspace in one place</h2><p class="p-cta__p">See how companies cut committed cost while giving people more places to work.</p></div>
  <div class="p-cta__btns"><a class="ls-btn ls-btn--on-dark ls-btn--hero" href="#">Get demo</a><a class="ls-btn ls-btn--hero p-ghost-dark" href="#">See pricing</a></div></div>
</div></section>
</main>
<footer class="p-foot"><div class="p-wrap p-foot__in"><a class="p-brand p-brand--dark" href="#">{LOGO}<span>LiquidSpace</span></a><nav aria-label="Footer"><a href="#">Workspace</a><a href="#">Platform</a><a href="#">Pricing</a><a href="#">Resources</a><a href="#">Privacy</a></nav><span>&copy; 2026 LiquidSpace</span></div></footer>
</body></html>''')
    return "\n".join(A)


# =====================================================================
# 2. Workplace Manager dashboard
# =====================================================================
TREND = {
    "adoption": {"label": "Adoption", "unit": "%", "fmt": "{:.0f}%", "max": 100, "ticks": [0, 25, 50, 75, 100],
                 "vals": [60, 63, 65, 68, 70, 73, 75, 77, 79, 81, 83, 84]},
    "engagement": {"label": "Engagement", "unit": "%", "fmt": "{:.0f}%", "max": 100, "ticks": [0, 25, 50, 75, 100],
                   "vals": [61, 63, 62, 66, 69, 70, 72, 71, 74, 76, 77, 78]},
    "spend": {"label": "Spend", "unit": "$K", "fmt": "${:.0f}K", "max": 80, "ticks": [0, 20, 40, 60, 80],
              "vals": [38, 41, 44, 43, 47, 49, 52, 50, 54, 56, 58, 61]},
}
MONTHS = ["Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]


def wm():
    A = [head("Workplace Manager dashboard"), '<body class="ls ls-compact p-appbody">', RIBBON, '<div class="p-app">', sidebar("Dashboard"), '<div class="p-app__main">']
    a = A.append
    a(f'''<header class="ls-header"><div class="ls-header__text"><p class="ls-eyebrow">Workplace Manager</p><h1 class="ls-title">Dashboard</h1><p>Adoption, engagement and spend across your flex workplace portfolio.</p></div>
<div class="ls-header__actions"><button class="ls-filter">Region: <b>US</b></button><button class="ls-filter">Team: <b>All</b></button><button class="ls-filter">Period: <b>Last 12 months</b></button></div></header>
<div class="p-app__body">
<section><h2 class="ls-section-label">Portfolio overview</h2><div class="p-grid4">''')
    for lab, val, det in [("Active team members", "1,036", "Joined and booking"), ("Total reservations", "3,512", "All space types"), ("Cost per reservation", "$168", "$590,016 total spend"), ("Active venues", "318", "21 metros")]:
        a(f'<div class="ls-card"><div class="ls-stat"><span class="ls-stat__label">{lab}</span><span class="ls-stat__value">{val}</span><span class="ls-stat__detail">{det}</span></div></div>')
    a('</div></section><section><h2 class="ls-section-label">Performance</h2><div class="p-grid4" role="group" aria-label="Choose a metric for the trend chart">')
    perf = [
        ("adoption", "Adoption", "+12.5%", "1,325", "Joined", "Adoption rate", 84, "1,325 of 1,580 invited", None),
        ("engagement", "Engagement", "+8.3%", "1,036", "Active", "Booked in the last 12 months", 78, "1,036 of 1,325 joined", None),
        ("spend", "Spend", "+23.1%", "$590K", "Total", "New York share of spend", 16, "$168 per reservation", None),
        (None, "Reviews", "+0.2", "4.5", "Rating", "Sentiment", None, "312 reviews", [(78, "success", "Positive"), (15, "warning", "Mixed"), (7, "danger", "Negative")]),
    ]
    for key, lab, d, val, unit, mlab, pct, foot, sent in perf:
        sel = ' is-selected' if key == "adoption" else ""
        tag = "button" if key else "div"
        attrs = f' type="button" data-metric="{key}" aria-pressed="{"true" if key == "adoption" else "false"}"' if key else ""
        a(f'<{tag} class="ls-card p-perf{sel}"{attrs}><div class="p-perf__top"><span class="ls-stat__label">{lab}</span><span class="ls-trend--up p-trend">{icon("up", 13)}{d}</span></div>'
          f'<div class="p-perf__val"><span class="ls-stat__value">{val}</span><span class="ls-small">{unit}</span></div>')
        if pct is not None:
            a(f'<div class="p-perf__m"><span>{mlab}</span><b>{pct}%</b></div><div class="ls-meter"><i style="width:{pct}%"></i></div>')
        else:
            a(f'<div class="p-perf__m"><span>{mlab}</span><b>78% positive</b></div><div class="ls-segbar" role="img" aria-label="78% positive, 15% mixed, 7% negative">' +
              "".join(f'<i style="width:{w}%;background:var(--ls-status-{s}-dot)"></i>' for w, s, _ in sent) + '</div>')
        a(f'<span class="ls-meta">{foot}</span></{tag}>')
    a('</div></section>')
    # team table
    a(f'''<section class="ls-table-wrap"><div class="p-tablehead"><div><h2 class="ls-h3">Team adoption</h2><p class="ls-meta" style="margin:2px 0 0">Invitations accepted, by team</p></div>
<div class="p-row"><label class="p-searchsm">{icon("search", 14)}<input class="ls-input" placeholder="Filter teams" aria-label="Filter teams"></label><button class="ls-filter"><b>5</b> per page</button></div></div>
<table class="ls-table"><thead><tr><th>Team</th><th class="is-num">Invited</th><th class="is-num">Joined</th><th style="width:38%">Adoption</th></tr></thead><tbody>''')
    for t, i, j in [("Northwind Labs (company-wide)", 840, 702), ("Engineering", 405, 358), ("Finance & Risk", 168, 124), ("Legal & Compliance", 51, 47), ("People & Culture", 116, 94)]:
        p = j / i * 100
        a(f'<tr><td><strong>{t}</strong></td><td class="is-num">{i:,}</td><td class="is-num">{j:,}</td><td><div class="p-adopt"><div class="ls-meter"><i style="width:{p:.1f}%"></i></div><span class="ls-num">{p:.1f}%</span></div></td></tr>')
    a('<tr class="p-total"><td><strong>Total</strong></td><td class="is-num"><strong>1,580</strong></td><td class="is-num"><strong>1,325</strong></td><td><div class="p-adopt"><span></span><strong class="ls-num">83.9%</strong></div></td></tr></tbody></table></section>')
    # trend chart
    a('''<section class="ls-card"><div class="ls-card__head p-wrapflex"><div><h2 class="ls-h3" id="trend-title">Adoption over time</h2><p class="ls-meta" style="margin:2px 0 0">Monthly, Dec 2025 to Nov 2026 · <span class="ls-trend--up" id="trend-delta">+1 pt latest month</span></p></div>
<div class="ls-segmented" role="group" aria-label="Range"><button aria-pressed="true" data-range="12">12 months</button><button aria-pressed="false" data-range="6">6 months</button><button aria-pressed="false" data-range="3">3 months</button></div></div>
<div class="ls-chart" id="trend"><svg id="trend-svg" viewBox="0 0 900 240" role="img" aria-labelledby="trend-title"></svg><div class="ls-chart__tip" id="trend-tip"></div></div>
<details class="p-tableview"><summary>Show as table</summary><div id="trend-table"></div></details></section>''')
    a('</div></div></div>')
    a(f'<script>const TREND={json.dumps(TREND)};const MONTHS={json.dumps(MONTHS)};</script>')
    a('<script src="wm.js?v=' + ver("proof/wm.js") + '"></script></body></html>')
    return "\n".join(A)


# =====================================================================
# 3. Workplace Strategist portfolio
# =====================================================================
def ws():
    A = [head("Workplace Strategist portfolio"), '<body class="ls ls-compact p-appbody">', RIBBON, '<div class="p-app p-app--panel">', sidebar("Portfolio Compiler"), '<div class="p-app__main">']
    a = A.append
    a(f'''<header class="ls-header ls-header--bar"><div class="ls-header__text"><nav class="ls-crumbs" aria-label="Breadcrumb"><a href="#">Workplace Strategist</a><span>/</span><strong style="color:var(--ls-text-heading)">Portfolio Compiler</strong></nav></div>
<div class="ls-header__actions" style="align-items:center"><button class="ls-filter">Company: <b>Northwind Labs</b></button><span class="ls-meta p-hide-sm">Pulse data, may lag up to 24h</span></div></header>
<div class="p-app__body">
<section><h2 class="ls-section-label">Portfolio overview</h2><div class="p-grid4">''')
    cap = [("Traditional lease", 1005), ("Dedicated (external licence)", 300), ("Dedicated (LiquidSpace)", 20), ("Managed space", 125), ("On demand", 228)]
    spend = [("Traditional lease", 71), ("Dedicated (external licence)", 16), ("Dedicated (LiquidSpace)", 1), ("Managed space", 10), ("On demand", 2)]

    def seg(parts, total, label):
        bar = "".join(f'<i style="width:{v / total * 100:.2f}%;background:{CAT[i]}"></i>' for i, (_, v) in enumerate(parts))
        return f'<div class="ls-segbar" role="img" aria-label="{e(label)}">{bar}</div>'

    a(f'<div class="ls-card"><div class="ls-stat"><span class="ls-stat__label">Headcount</span><span class="ls-stat__value">3,800</span><span class="ls-stat__detail">2.3 people per seat</span></div></div>')
    a(f'<div class="ls-card"><div class="ls-stat"><span class="ls-stat__label">Portfolio capacity</span><span class="ls-stat__value">1,678 seats</span></div>{seg(cap, 1678, "Capacity by type")}</div>')
    a(f'<div class="ls-card"><div class="ls-stat"><span class="ls-stat__label">Annual spend</span><span class="ls-stat__value">$11.0M</span></div>{seg(spend, 100, "Spend by type")}</div>')
    a(f'<div class="ls-card"><div class="ls-stat"><span class="ls-stat__label">Cost per occupied seat-day</span><span class="ls-stat__value">$111</span><span class="ls-stat__detail">Leased · flex agreements <b class="ls-num" style="color:var(--ls-text-heading)">$38</b></span></div></div>')
    a('</div><div class="ls-card p-legendcard"><span class="ls-meta">Capacity and spend by type</span><ul class="ls-legend">')
    for i, (n, v) in enumerate(cap):
        a(f'<li style="--_c:{CAT[i]}">{n} <b>{v:,} seats · {spend[i][1]}%</b></li>')
    a('</ul></div></section>')
    # insights
    a('<section class="ls-card"><div class="ls-card__head"><h2 class="ls-h3">Portfolio insights</h2><span class="ls-status ls-status--warning">Health 60 / 100 · Room to optimise</span></div><div class="p-scores">')
    for code, n, v, s, w in [("PAI", "Portfolio agility", 36, "danger", "Low"), ("PEI", "Portfolio economics", 69, "warning", "Fair"), ("WFI", "Workforce fit", 79, "success", "Good")]:
        a(f'<div class="p-score"><span class="p-score__code">{code}</span><span class="p-score__name">{n}</span><div class="ls-meter ls-meter--{s}"><i style="width:{v}%"></i></div><span class="p-score__v"><b class="ls-num">{v}</b> <span class="ls-status ls-status--word ls-status--{s}">{w}</span></span></div>')
    a('</div><div class="p-insfoot"><span class="ls-meta">97% of spend verified</span><button class="ls-btn ls-btn--secondary ls-btn--sm">Manage data</button></div></section>')
    # strategy context
    a('<section><div class="p-row p-between"><h2 class="ls-section-label" style="margin:0">Strategy context</h2><div class="ls-segmented" role="group" aria-label="Lens"><button aria-pressed="true">Strategist</button><button aria-pressed="false">CFO</button><button aria-pressed="false">CHRO</button></div></div><div class="p-grid4 p-mt">')
    for l, v, d in [("Leased cost", "$7.9M / yr", "Committed"), ("Variable spend", "$3.2M / yr", "Licensed and on demand"), ("Leased vs flex cost", "2.9×", "Per seat-day"), ("Top opportunity", "$2.0–2.8M", "Three-year headroom, 7 actions")]:
        a(f'<div class="ls-card"><div class="ls-stat"><span class="ls-stat__label">{l}</span><span class="ls-stat__value" style="font-size:22px">{v}</span><span class="ls-stat__detail">{d}</span></div></div>')
    a('</div></section>')
    a(f'''<section><h2 class="ls-section-label">Planning considerations</h2>
<div class="ls-alert p-next">{icon("info")}<div style="flex:1"><strong>Recommended next step</strong><br>No booking history in leased office cities, so workforce fit uses headcount instead of real demand.</div><button class="ls-btn ls-btn--primary ls-btn--sm">Open License Tracker</button></div>
<ol class="ls-actions p-mt">''')
    for i, (t, v) in enumerate([("Right-size Sydney at its lease event in 17 months", "$2.0–2.8M over 3 years"), ("Evaluate flex conversion for Sydney at lease event", "Removes $1.5M / yr committed"),
                                ("Expand platform access: 8% of workforce invited", "3,515 more people reachable"), ("Close the 2.9× cost gap between leased and flex", "$2.0–2.8M a year"),
                                ("Begin planning for the New York lease event in 20 months", "$2.0–2.8M over 3 years")], 1):
        a(f'<li><a href="#"><span class="n">{i:02d}</span><span>{t}</span><span class="ls-figure">{v}</span>{icon("right")}</a></li>')
    a('</ol></section></div></div>')
    # right panel
    a(f'''<aside class="ls-panel p-panel" aria-label="Analysis panel"><div><h2>Analysis panel</h2><p class="ls-meta" style="margin:2px 0 0">Insights and exports for this view</p></div>
<div class="p-health"><span class="p-ring" style="--p:60">60</span><div><strong class="ls-label">Room to optimise</strong><span class="ls-meta" style="display:block">Northwind Labs · Compiled Dec 10</span></div></div>
<div><h3 class="ls-section-label">Portfolio summary</h3><p class="ls-small" style="margin:0">15 locations · $11.0M annual spend</p></div>
<div><h3 class="ls-section-label">Exports</h3><div class="ls-menu" style="box-shadow:none;padding:4px">''')
    for d in ["Portfolio strategy", "Executive brief", "Commercial recommendation", "Workforce module", "Carbon and ESG"]:
        a(f'<button>{icon("file", 16)}<span style="flex:1">{d}</span>{icon("download", 15)}</button>')
    a('''</div></div>
<div><div class="p-row p-between"><h3 class="ls-section-label" style="margin:0">Data confidence</h3><b class="ls-num" style="font-size:13px;color:var(--ls-text-heading)">97%</b></div><div class="ls-meter ls-meter--success p-mt8"><i style="width:97%"></i></div></div>
<div class="ls-alert ls-alert--warning" style="font-size:13px"><div><strong>On-demand data missing for New York, Austin and Sydney.</strong> Workforce fit uses headcount instead of real demand. <a href="#">Enable platform access</a></div></div>
</aside></div>
<script>document.querySelectorAll('.ls-segmented').forEach(g=>g.addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b)return;g.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));}));</script>
</body></html>''')
    return "\n".join(A)


# =====================================================================
# Index: before and after
# =====================================================================
SCREENS = [
    ("home.html", "Website home page", "Comfortable density · website hero", "../audit/img/web-home.jpg", "New home page (Self-Serve prototype)", [
        "Same layout and copy; the hero headline uses the Display role (72px, home page only) with slightly looser letter-spacing, so it reads cleanly.",
        "Find space is the Ocean search action; Get demo stays the Deep Sea main button.",
        "Navigation uses ghost buttons with 6px corners; the round icon buttons stay.",
        "Logo band on Sky, product cards raised with Sky icon tiles, Deep Sea closing call to action and footer.",
        "The AI assistant and its placeholder popover are removed, per the scope decision.",
    ]),
    ("workplace-manager.html", "Workplace Manager dashboard", "Compact density · light header", "../audit/img/tm-wm-dashboard.jpg", "Sales demo, Workplace Manager", [
        "DM Sans replaces Inter; text drops from 13px Tailwind greys to v5 blue-greys, all passing AA.",
        "Active sidebar item is Sky with Deep Sea text, not a solid blue bar, so the page title leads.",
        "Product pillars keep their place, but all tiles are Deep Sea: no teal or blue product colours.",
        "The selected performance card uses the one selection rule and drives the trend chart; trend figures are coloured text, not green pills.",
        "Header filters use the new filter control; the trend chart gets hover values and a table view.",
        "The floating “Ask about this data” button is removed with the AI assistant.",
    ]),
    ("strategist.html", "Workplace Strategist portfolio", "Compact density · context bar · side panel", "../audit/img/ws-portfolio-compiler.jpg", "Sales demo, Portfolio Compiler", [
        "Text moves from 10.5px to the compact scale, with nothing under 12px; monospace figures become DM Sans equal-width figures.",
        "Context bar header: breadcrumb, company filter and data note in one 56px row.",
        "Capacity and spend bars use the six chart colours in order, with a shared legend; purple and teal are gone.",
        "Scores keep red, amber and green because they are states, now as a coloured word (Low, Fair, Good) with no pill.",
        "Opportunity values are plain bold figures, not green badges: money is not a status. Icon tiles are dropped from the compact cards.",
    ]),
]


def index():
    A = [head("Step 4 proof"), '<body class="ls ls-comfortable p-site">']
    a = A.append
    a(f'''<header class="ls-header ls-header--brand p-indexhead"><div class="ls-header__text"><p class="ls-eyebrow">LiquidSpace Design System v5 · Step 4</p><h1 class="ls-title">Proof screens</h1><p>One real screen per context, restyled with v5. Before is the current reference build; after uses only v5 tokens and components. Example data.</p></div>
<div class="ls-header__actions"><a class="ls-btn ls-btn--on-dark" href="../guide/">Open the v5 guide</a></div></header>
<main class="p-wrap p-index">''')
    for href, title, sub, before, src, notes in SCREENS:
        a(f'''<section class="p-pair"><div class="p-pair__head"><div><h2 class="ls-h2">{e(title)}</h2><p class="ls-small" style="margin:4px 0 0">{e(sub)}</p></div><a class="ls-btn ls-btn--primary" href="{href}">Open the v5 screen {icon("arrow", 16)}</a></div>
<div class="p-pair__grid"><figure><figcaption><span class="ls-badge">Before</span> {e(src)}</figcaption><img src="{before}" alt="Before: {e(title)}" loading="lazy"></figure>
<figure><figcaption><span class="ls-badge ls-badge--info">After</span> v5</figcaption><a href="{href}"><img src="img/after-{href[:-5]}.jpg" alt="After: {e(title)} in v5" loading="lazy"></a></figure></div>
<h3 class="ls-label" style="margin:16px 0 6px">What changed</h3><ul class="p-notes">''' + "".join(f"<li>{e(n)}</li>" for n in notes) + '</ul></section>')
    a('''<section class="p-pair"><h2 class="ls-h2">What the proof taught v5</h2><p class="ls-body" style="color:var(--ls-text-secondary);max-width:760px">Real screens, and the first review, needed nine things the guide did not have. They are now in <code>tokens/components.css</code> and the guide.</p><div class="ls-table-wrap" style="margin-top:16px"><table class="ls-table"><thead><tr><th>Added</th><th>Why</th></tr></thead><tbody>''')
    for n, w in [("Meter", "Adoption rates, scores and data confidence: one value against a whole"),
                 ("Segmented bar and legend", "Capacity and spend by type, in chart colours with 2px gaps"),
                 ("Filter control", "Label and value in one compact control for header filters"),
                 ("Section label", "The small caps label above a group of cards"),
                 ("Action list", "Numbered, clickable recommendations"),
                 ("Side panel", "Strategist's right-hand analysis column"),
                 ("Chart frame and tooltip", "Hover values on trend charts, with a table view"),
                 ("Quiet status and figures", "A dot or coloured word instead of tinted pills; money and counts as bold figures (after review)"),
                 ("Heading roles", "Display for the home hero, marketing H1, page titles for apps (after review)")]:
        a(f'<tr><td><strong>{n}</strong></td><td>{w}</td></tr>')
    a('</tbody></table></div><p class="ls-small" style="margin-top:16px">Not proven here: Search &amp; Browse, which follows once v5 is final, as agreed.</p></section></main></body></html>')
    return "\n".join(A)


# proof.css first: pages hash it
for name, fn in [("home.html", home), ("workplace-manager.html", wm), ("strategist.html", ws), ("index.html", index)]:
    (ROOT / "proof" / name).write_text(fn() + "\n")
    print("wrote proof/" + name)
