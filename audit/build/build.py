#!/usr/bin/env python3
"""Builds audit/README.md and audit/index.html from data.py. Run: python3 audit/build/build.py"""
import html, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from data import *  # noqa

OUT = HERE.parent
SRC = {s["key"]: s for s in SOURCES}

SUMMARY = [
    "Five reference sources, two families. The website (marketing guide, new home page and site, Assistant) is DM Sans, Deep Sea and Ocean Blue #00609C, blue-grey neutrals, 16px body, 6/10/16 radii and Deep Sea-tinted shadows. Operations and Strategist (ops guide v4, TM and WS builds) are Inter, #005b94, Tailwind greys, 13px body, 8/12/16 radii and black shadows.",
    f"{len(CONFLICTS)} conflicts. The ones that matter most: two primary blues, Deep Sea vs blue for the main button, DM Sans vs Inter, two grey families, three app header styles, and four AI entry points. Most of the rest follows from those.",
    "Neither family is internally clean. The marketing guide contradicts itself in five places; ops v4 no longer matches what TM ships (v4.1 header) and both app builds drift from it in tables, badges, stat cards and dates.",
    f"{len(GAPS)} gaps. The largest are Search & Browse (no source at all), a single token architecture, density between 16px and 13px, app responsiveness and a shared data-visualisation palette.",
    "Not references: the current liquidspace.com home page, the current Workplace Manager and the current Search & Browse. They are the old style that v5 refreshes and supersedes. Current Search & Browse is inventoried as legacy so the migration is clear, but it is not weighed in the conflicts.",
    "Step 2 is done: every decision is settled (David's answers, plus design calls Claude made at his request, all open to review).",
    "Step 3 result: the v5.0 guide is at /guide/ (draft for review); tokens are in tokens/.",
]

# ---------------------------------------------------------------- Markdown
def md_cell(v):
    return (v or "—").replace("|", "\\|").replace("\n", " ")

def build_md():
    L = []
    L.append("# Design system audit")
    L.append("")
    L.append(f"Step 1 of the LiquidSpace v5 design system: what each source says and does today, where they disagree, what none of them covers, and the decisions needed. No v5 choices are made here. Read on {AUDIT_DATE}. Open `index.html` for the visual version with swatches and screenshots.")
    L.append("")
    L.append("## Summary")
    L.append("")
    for s in SUMMARY:
        L.append(f"- {s}")
    L.append("")
    L.append("## Sources")
    L.append("")
    L.append("| Key | Source | Kind | Date | Covers | Where |")
    L.append("|---|---|---|---|---|---|")
    for s in SOURCES:
        L.append(f"| {s['key']} | {md_cell(s['name'])} | {s['kind']} | {md_cell(s['date'])} | {md_cell(s['scope'])} | {md_cell(s['where'])} |")
    L.append("")
    L.append("Not references: the current liquidspace.com home page, the current Workplace Manager and the current Search & Browse. They will be updated with v5; their screenshots are kept in `img/` only to show what changes.")
    L.append("")
    L.append("Guides were read in full. Built pages were rendered in a browser and measured with computed styles. Screenshots are in `img/`.")
    L.append("")
    L.append("## 1. Inventory")
    L.append("")
    hdr = "| | " + " | ".join(SRC[c]["short"] for c in COLS) + " |"
    for cat, rows in INVENTORY:
        L.append(f"### {cat}")
        L.append("")
        L.append(hdr)
        L.append("|" + "---|" * (len(COLS) + 1))
        for label, vals in rows:
            L.append(f"| **{label}** | " + " | ".join(md_cell(vals.get(c, "")) for c in COLS) + " |")
        L.append("")
    L.append("## 2. Conflicts")
    L.append("")
    L.append("Each row: what each source says, and which is newer. Sources not listed agree with a listed one or do not cover the topic.")
    L.append("")
    L.append("| # | Area | Topic | Values by source | Newer / note |")
    L.append("|---|---|---|---|---|")
    for i, (area, topic, vals, note) in enumerate(CONFLICTS, 1):
        v = "<br>".join(f"**{SRC[k]['short']}:** {md_cell(x)}" for k, x in vals.items())
        L.append(f"| C{i} | {area} | {topic} | {v} | {md_cell(note)} |")
    L.append("")
    L.append("### Contradictions inside a single source")
    L.append("")
    for who, what in INTERNAL:
        L.append(f"- **{who}.** {what}")
    L.append("")
    L.append(f"### Legacy: {LEGACY_NAME}")
    L.append("")
    L.append("Current state to be replaced, not a source for v5. Inventoried so the migration is clear; it is not weighed in the conflicts above.")
    L.append("")
    L.append("| Aspect | Today (legacy) | What the references say |")
    L.append("|---|---|---|")
    for asp, old, ref in LEGACY:
        L.append(f"| **{asp}** | {md_cell(old)} | {md_cell(ref)} |")
    L.append("")
    L.append("**Pages to update with v5** (all current Search & Browse pages, reached from liquidspace.com/workfromwhereitworks/main; booking checkout to be mapped when the work starts):")
    L.append("")
    L.append("| Page | Path | What is on it |")
    L.append("|---|---|---|")
    for n, path, what in LEGACY_SCOPE:
        L.append(f"| {n} | `{path}` | {md_cell(what)} |")
    L.append("")
    L.append("## 3. Gaps")
    L.append("")
    for i, (t, d) in enumerate(GAPS, 1):
        L.append(f"{i}. **{t}.** {d}")
    L.append("")
    L.append("## 4. Decisions for David")
    L.append("")
    for did, q, opts, note in DECISIONS:
        L.append(f"**{did}. {q}**")
        L.append("")
        if did in RESOLUTIONS:
            st, txt = RESOLUTIONS[did]
            L.append(f"> **{st}:** {txt}")
            L.append("")
        for j, o in enumerate(opts):
            L.append(f"- {chr(97+j)}) {o}")
        if note:
            L.append(f"- Note: {note}")
        L.append("")
    L.append("### Further v5 calls (Claude, Dec 10, for review)")
    L.append("")
    L.append("| Topic | Decision |")
    L.append("|---|---|")
    for t, d in V5_CALLS:
        L.append(f"| **{t}** | {md_cell(d)} |")
    L.append("")
    L.append("## How this was built")
    L.append("")
    L.append("`audit/build/data.py` holds every finding; `python3 audit/build/build.py` writes this file and `index.html`. Edit the data, not the outputs.")
    L.append("")
    (OUT / "README.md").write_text("\n".join(L))

# ---------------------------------------------------------------- HTML
HEX = re.compile(r"#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b(?![0-9A-Za-z])")

def rich(v):
    if not v:
        return '<span class="none">—</span>'
    t = html.escape(v)
    return HEX.sub(lambda m: f'<span class="hex"><i style="background:{m.group(0)}"></i>{m.group(0)}</span>', t)

def build_html():
    css = (HERE / "style.css").read_text()
    js = (HERE / "app.js").read_text()
    P = []
    a = P.append
    a("<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">")
    a("<title>Design System Audit</title>")
    a(f"<style>{css}</style></head><body>")
    a('<header class="top"><div class="wrap"><p class="eyebrow">LiquidSpace design system v5 · Step 1</p><h1>Audit of the current style guides and builds</h1>')
    a(f'<p class="lede">References: the ops guide (v3 link, v4 latest) and the marketing website guide, the sales demo (Workplace Manager, License Administrator, Transaction Manager), Workplace Strategist, and the new home page. This audit lists what each says and does, where they disagree, what none covers, and the decisions needed. No v5 choices are made here. Read on {AUDIT_DATE}.</p>')
    a('<nav class="toc"><a href="#summary">Summary</a><a href="#sources">Sources</a><a href="#side">Side by side</a><a href="#inventory">Inventory</a><a href="#conflicts">Conflicts</a><a href="#legacy">Legacy</a><a href="#gaps">Gaps</a><a href="#decisions">Decisions</a><a href="#shots">Screenshots</a></nav></div></header><main class="wrap">')

    # summary
    a('<section id="summary"><h2>Summary</h2><div class="stats">')
    for n, l in [(len(SOURCES), "sources"), (len(CONFLICTS), "conflicts"), (len(INTERNAL), "self-contradictions"), (len(GAPS), "gaps"), (len(DECISIONS), "decisions")]:
        a(f'<div class="stat"><b>{n}</b><span>{l}</span></div>')
    a("</div><ul class=\"summary\">")
    for s in SUMMARY:
        a(f"<li>{html.escape(s)}</li>")
    a("</ul></section>")

    # sources
    a('<section id="sources"><h2>Sources</h2><div class="cards">')
    for s in SOURCES:
        img = f'<img src="img/{s["img"]}" alt="" loading="lazy">' if s["img"] else '<div class="noimg">Guide in a claude.ai artifact (markdown and tokens)</div>'
        a(f'<article class="card src">{img}<div class="body"><p class="tag {s["kind"].lower()}">{s["kind"]} · {s["key"]}</p><h3>{html.escape(s["name"])}</h3>'
          f'<p><b>Date</b> {html.escape(s["date"])}</p><p><b>Covers</b> {html.escape(s["scope"])}</p><p class="where">{html.escape(s["where"])}</p></div></article>')
    a("</div></section>")

    # side-by-side specimen
    a('<section id="side"><h2>The two families, side by side</h2><p class="note">Rendered here from each source\'s own values. Left: website (marketing guide, as built). Right: operations (ops guide v4 and v4.1, as TM builds it). Fonts load from Google Fonts.</p><div class="duo">')
    a('''<div class="fam web"><p class="famlabel">Website · DM Sans</p>
<div class="w-hero"><p class="w-eyebrow">Workplace Strategist</p><p class="w-h1">Get the size and mix of your portfolio right.</p><p class="w-body">Every paragraph is 16px at every width, in neutral-body #4E5D68.</p>
<div class="w-row"><button class="w-btn">Get demo</button><button class="w-btn2">See pricing</button></div>
<div class="w-search"><span>City, neighborhood, or address</span><button>Find space</button></div>
<div class="w-row"><span class="w-chip on">Coworking</span><span class="w-chip">Meeting rooms</span><span class="w-chip">Private offices</span></div>
<div class="w-seg"><span class="on">Individual</span><span>Team</span><span>Company</span></div>
<div class="w-card"><span class="w-tile">◇</span><p class="w-h3">Card title</p><p class="w-small">Card copy in neutral-body. Radius 16, 1px line, tinted shadow.</p></div>
</div>
<div class="sw">''' + "".join(f'<span><i style="background:{c}"></i>{n}<em>{c}</em></span>' for n, c in [("Deep Sea", "#00293A"), ("Ocean Blue", "#00609C"), ("Arctic Blue", "#A1DED2"), ("Sky", "#E7EFF4"), ("Ink", "#1F2D36"), ("Body", "#4E5D68"), ("Muted", "#7A8A95"), ("Line", "#DCE4E9"), ("Wash", "#F7F9FA")]) + '''</div></div>''')
    a('''<div class="fam ops"><p class="famlabel">Operations · Inter</p>
<div class="o-shell"><div class="o-side"><p class="o-pill">Transaction Manager</p><p class="o-item">Requirements</p><p class="o-item on">License Tracker</p><p class="o-item">Tasks</p></div>
<div class="o-main"><div class="o-head"><div><p class="o-eyebrow">License Administrator</p><p class="o-h1">License Tracker</p><p class="o-sub">v4.1 white header, 26px title in #002238.</p></div><button class="o-btn">Add License</button></div>
<div class="o-grad">v4 gradient header (still in the guide)</div>
<div class="o-stats"><div class="o-stat"><p class="o-lab">Total monthly cost</p><p class="o-val">$903,930</p></div><div class="o-stat"><p class="o-lab">Decisions due</p><p class="o-val red">6</p></div></div>
<table class="o-tbl"><thead><tr><th>Requirement</th><th>Stage</th><th>Status</th></tr></thead><tbody><tr><td>Austin</td><td><span class="o-b blue">Intake</span></td><td><span class="o-b green">Active</span></td></tr><tr><td>Lisbon</td><td><span class="o-b amber">Evaluation</span></td><td><span class="o-b green">Active</span></td></tr></tbody></table>
<div class="w-row"><button class="o-btn">Primary</button><button class="o-btn2">Secondary</button><span class="o-chip on">Status: Open</span><span class="o-chip">All Types</span></div>
</div></div>
<div class="sw">''' + "".join(f'<span><i style="background:{c}"></i>{n}<em>{c}</em></span>' for n, c in [("ls-500", "#005b94"), ("ls-900", "#002238"), ("ls-50", "#e6f1f8"), ("Teal", "#00b8c4"), ("Purple", "#7c3aed"), ("Text", "#374151"), ("Muted", "#6b7280"), ("Border", "#e5e7eb"), ("Page", "#f8f9fa")]) + '''</div></div>''')
    a("</div></section>")

    # inventory
    a('<section id="inventory"><h2>1. Inventory</h2><p class="note">Guide values are as written; built values were measured in a browser. A dash means the source does not cover it.</p>')
    a('<div class="legend">' + "".join(f'<span class="tag {SRC[c]["kind"].lower()}">{SRC[c]["short"]}</span>' for c in COLS) + "</div>")
    for cat, rows in INVENTORY:
        a(f'<h3>{html.escape(cat)}</h3><div class="scroll"><table class="inv"><thead><tr><th></th>' + "".join(f'<th class="{SRC[c]["kind"].lower()}">{SRC[c]["short"]}</th>' for c in COLS) + "</tr></thead><tbody>")
        for label, vals in rows:
            a(f"<tr><th>{html.escape(label)}</th>" + "".join(f"<td>{rich(vals.get(c, ''))}</td>" for c in COLS) + "</tr>")
        a("</tbody></table></div>")
    a("</section>")

    # conflicts
    areas = sorted({c[0] for c in CONFLICTS}, key=[c[0] for c in CONFLICTS].index)
    a(f'<section id="conflicts"><h2>2. Conflicts <small>{len(CONFLICTS)}</small></h2><p class="note">What each source says and which is newer. Sources not shown agree with one that is, or do not cover the topic.</p>')
    a('<div class="filters" role="group" aria-label="Filter conflicts by area"><button class="on" data-area="all">All</button>' + "".join(f'<button data-area="{html.escape(x)}">{html.escape(x)}</button>' for x in areas) + "</div>")
    a('<div class="conf">')
    for i, (area, topic, vals, note) in enumerate(CONFLICTS, 1):
        a(f'<article class="card c" data-area="{html.escape(area)}"><p class="cid">C{i} · {html.escape(area)}</p><h3>{html.escape(topic)}</h3><dl>')
        for k, v in vals.items():
            a(f'<dt><span class="tag {SRC[k]["kind"].lower()}">{SRC[k]["short"]}</span></dt><dd>{rich(v)}</dd>')
        a(f'</dl><p class="cnote">{html.escape(note)}</p></article>')
    a("</div>")
    a('<h3>Contradictions inside a single source</h3><ul class="plain">')
    for who, what in INTERNAL:
        a(f"<li><b>{html.escape(who)}.</b> {rich(what)}</li>")
    a("</ul></section>")

    a(f'<section id="legacy"><h2>Legacy: {html.escape(LEGACY_NAME)}</h2><p class="note"><span class="tag old">Current state to be replaced</span> Not a source for v5 and not weighed in the conflicts. Inventoried so the migration is clear.</p><div class="scroll"><table class="inv legacy"><thead><tr><th>Aspect</th><th>Today (legacy)</th><th>What the references say</th></tr></thead><tbody>')
    for asp, old, ref in LEGACY:
        a(f"<tr><th>{html.escape(asp)}</th><td>{rich(old)}</td><td>{rich(ref)}</td></tr>")
    a('</tbody></table></div><figure class="card legacyshot"><img src="img/live-search-chicago.jpg" alt="Current liquidspace.com search, Chicago" loading="lazy"><figcaption><span class="tag old">Legacy</span> Current Search & Browse, Chicago hourly, Dec 10</figcaption></figure>')
    a('<h3>Pages to update with v5</h3><p class="note">Every current Search & Browse page, reached from liquidspace.com/workfromwhereitworks/main. Booking checkout gets mapped when the work starts.</p><div class="scroll"><table class="inv legacy"><thead><tr><th>Page</th><th>Path</th><th>What is on it</th></tr></thead><tbody>')
    for n, path, what in LEGACY_SCOPE:
        a(f"<tr><th>{html.escape(n)}</th><td><code>{html.escape(path)}</code></td><td>{html.escape(what)}</td></tr>")
    a('</tbody></table></div><figure class="card legacyshot"><img src="img/legacy-member-portal.jpg" alt="Current member portal dashboard" loading="lazy"><figcaption><span class="tag old">Legacy</span> Current member portal dashboard (workfromwhereitworks)</figcaption></figure></section>')

    # gaps
    a(f'<section id="gaps"><h2>3. Gaps <small>{len(GAPS)}</small></h2><p class="note">What a unified system needs that no source covers.</p><ol class="gaps">')
    for t, d in GAPS:
        a(f"<li><b>{html.escape(t)}</b><span>{html.escape(d)}</span></li>")
    a("</ol></section>")

    # decisions
    a(f'<section id="decisions"><h2>4. Decisions for David <small>{len(DECISIONS)}</small></h2><p class="note">Decided items are David&rsquo;s answers of Dec 10, or calls Claude made on Dec 10 at David&rsquo;s request (marked &ldquo;Claude&rsquo;s call, for review&rdquo;). All are open to review.</p><div class="cards dec">')
    for did, q, opts, note in DECISIONS:
        res = RESOLUTIONS.get(did)
        badge = f' <span class="tag {res[0].lower()}">{res[0]}</span>' if res else ' <span class="tag">Open</span>'
        a(f'<article class="card d"><p class="cid">{did}{badge}</p><h3>{html.escape(q)}</h3>')
        if res:
            a(f'<p class="res">{rich(res[1])}</p>')
        a('<ol type="a">' + "".join(f"<li>{html.escape(o)}</li>" for o in opts) + "</ol>")
        if note:
            a(f'<p class="cnote">{html.escape(note)}</p>')
        a("</article>")
    a("</div>")
    a('<h3>Further v5 calls <span class="tag decided">For review</span></h3><p class="note">Made with design judgement on Dec 10 to settle the remaining conflicts. They go into v5.0 and stay open to review.</p><div class="scroll"><table class="inv legacy"><thead><tr><th>Topic</th><th>Decision</th></tr></thead><tbody>')
    for t, d in V5_CALLS:
        a(f"<tr><th>{html.escape(t)}</th><td>{rich(d)}</td></tr>")
    a("</tbody></table></div></section>")

    # screenshots
    a('<section id="shots"><h2>Screenshots</h2><div class="cards shots">')
    for f, cap, k in SCREENSHOTS:
        a(f'<figure class="card"><a href="img/{f}"><img src="img/{f}" alt="{html.escape(cap)}" loading="lazy"></a><figcaption><span class="tag {SRC[k]["kind"].lower()}">{SRC[k]["short"]}</span> {html.escape(cap)}</figcaption></figure>')
    a("</div>")
    a('<h3>Not references: current screens that v5 will update</h3><div class="cards shots">')
    for f, cap in NOT_REFERENCES:
        a(f'<figure class="card"><a href="img/{f}"><img src="img/{f}" alt="{html.escape(cap)}" loading="lazy"></a><figcaption><span class="tag old">Not a reference</span> {html.escape(cap)}</figcaption></figure>')
    a("</div></section>")
    a('<footer><p>Generated from <code>audit/build/data.py</code> by <code>build.py</code>. Edit the data, not this page.</p></footer></main>')
    a(f"<script>{js}</script></body></html>")
    (OUT / "index.html").write_text("".join(P))

build_md()
build_html()
print("wrote", OUT / "README.md", OUT / "index.html")
