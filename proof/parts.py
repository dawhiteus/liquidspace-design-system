"""Full-page sections for the step 4 proof screens.

Each source page was inventoried top to bottom (Dec 10, 2026) and every section and feature
is rebuilt here with v5 tokens and components. Company data on the app screens is made up.
"""
import html, math

e = html.escape


# =====================================================================
# Workplace Manager: sections after the trend chart
# =====================================================================
METROS = [  # name, region, lat, lon, spend, reservations, avg, utilisation %
    ("New York, NY", "Northeast", 40.71, -74.0, 96420, 494, 195, 92), ("Austin, TX", "South", 30.27, -97.74, 71310, 446, 160, 88),
    ("San Francisco, CA", "West", 37.77, -122.42, 66140, 313, 211, 81), ("Seattle, WA", "West", 47.6, -122.33, 52820, 285, 185, 74),
    ("Boston, MA", "Northeast", 42.36, -71.06, 46750, 247, 189, 77), ("Chicago, IL", "Midwest", 41.88, -87.63, 38900, 221, 176, 69),
    ("Los Angeles, CA", "West", 34.05, -118.24, 33450, 180, 186, 63), ("Washington, DC", "Northeast", 38.9, -77.04, 29800, 162, 184, 71),
    ("Denver, CO", "West", 39.74, -104.99, 27200, 171, 159, 58), ("Atlanta, GA", "South", 33.75, -84.39, 21300, 133, 160, 55),
    ("Miami, FL", "South", 25.76, -80.19, 18750, 104, 180, 47), ("Dallas, TX", "South", 32.78, -96.8, 17900, 112, 160, 52),
    ("Houston, TX", "South", 29.76, -95.37, 9800, 64, 153, 38), ("Phoenix, AZ", "West", 33.45, -112.07, 8400, 57, 147, 34),
    ("Minneapolis, MN", "Midwest", 44.98, -93.27, 7900, 49, 161, 41), ("Portland, OR", "West", 45.52, -122.68, 6900, 44, 157, 29),
    ("San Diego, CA", "West", 32.72, -117.16, 6100, 37, 165, 36), ("Philadelphia, PA", "Northeast", 39.95, -75.17, 5800, 33, 176, 44),
    ("Nashville, TN", "South", 36.16, -86.78, 4300, 29, 148, 26), ("Salt Lake City, UT", "West", 40.76, -111.89, 3600, 24, 150, 22),
    ("Charlotte, NC", "South", 35.23, -80.84, 2600, 18, 144, 31),
]
US = [(48.4, -124.7), (46.2, -124.0), (42.0, -124.2), (40.4, -124.4), (37.8, -122.5), (34.5, -120.6), (34.0, -118.5), (32.5, -117.1),
      (32.7, -114.7), (31.3, -111.0), (31.3, -108.2), (31.8, -106.5), (29.8, -104.5), (29.0, -103.1), (29.8, -101.4), (27.5, -99.5),
      (25.9, -97.2), (27.8, -97.4), (29.5, -94.8), (29.7, -93.8), (29.3, -91.2), (29.0, -89.4), (30.2, -88.0), (30.4, -86.5),
      (29.9, -85.0), (29.1, -83.0), (27.0, -82.3), (25.2, -81.1), (25.3, -80.4), (26.8, -80.0), (28.5, -80.6), (30.7, -81.4),
      (32.0, -80.9), (33.8, -78.0), (35.2, -75.5), (36.9, -76.0), (38.3, -75.1), (39.5, -74.3), (40.5, -74.0), (40.9, -72.5),
      (41.3, -71.0), (41.7, -70.0), (42.7, -70.8), (43.6, -70.2), (44.8, -67.0), (47.4, -68.3), (47.3, -69.2), (45.0, -71.5),
      (45.0, -74.7), (43.6, -76.3), (43.2, -79.0), (42.3, -80.0), (41.7, -82.8), (42.3, -83.1), (43.6, -82.5), (46.0, -84.2),
      (46.5, -84.5), (46.7, -88.0), (47.4, -87.8), (46.8, -90.5), (48.0, -89.5), (48.6, -93.0), (49.0, -95.2), (49.0, -123.0)]
BANDS = [(90, "90%+", "#003652"), (70, "70–89%", "#00609C"), (50, "50–69%", "#4088B5"), (30, "30–49%", "#80B0CE"), (0, "Below 30%", "#B8D2E3")]


def proj(lat, lon):
    # Simple conic-ish projection for the lower 48, into a 640 x 380 box
    x = (lon + 125) / 58 * 600 + 20
    y = (49.6 - lat) / 25 * 340 + 20 + (abs(lon + 97) / 30) ** 2 * 6
    return x, y


def band(u):
    for lo, lab, c in BANDS:
        if u >= lo:
            return lab, c


def wm_rest(icon):
    A = []
    a = A.append
    # footprint: map + top markets
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (proj(*p) for p in US))
    a('<section><h2 class="ls-section-label">Footprint</h2><div class="p-split">')
    a('<div class="ls-card"><div class="ls-card__head p-wrapflex"><div><h3 class="ls-h3" id="map-title">United States activity</h3><p class="ls-meta" style="margin:2px 0 0">Workspace utilisation and spend by metro · bubble size is spend</p></div></div>')
    a('<ul class="ls-legend" style="margin-bottom:12px">' + "".join(f'<li style="--_c:{c}">{lab}</li>' for _, lab, c in BANDS) + '</ul>')
    a(f'<div class="ls-chart ls-chart--map"><svg viewBox="0 0 660 420" role="img" aria-labelledby="map-title"><polygon points="{pts}" fill="var(--ls-neutral-100)" stroke="var(--ls-neutral-300)" stroke-width="1"/>')
    for name, reg, lat, lon, sp, res, avg, u in sorted(METROS, key=lambda m: -m[4]):
        x, y = proj(lat, lon)
        r = 5 + math.sqrt(sp) / 22
        lab, c = band(u)
        a(f'<circle class="ls-mark" cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" stroke="#fff" stroke-width="2" tabindex="0" '
          f'data-tip="&lt;b&gt;{e(name)}&lt;/b&gt;${sp:,} · {res} reservations&lt;br&gt;{u}% utilised"><title>{e(name)}: ${sp:,}, {u}% utilised</title></circle>')
    a('</svg><div class="ls-chart__tip" id="map-tip"></div></div>')
    a('<details class="p-tableview"><summary>Show as table</summary><div class="ls-table-wrap"><table class="ls-table"><thead><tr><th>Metro</th><th>Region</th><th class="is-num">Spend</th><th class="is-num">Reservations</th><th class="is-num">Utilisation</th></tr></thead><tbody>')
    for name, reg, lat, lon, sp, res, avg, u in METROS:
        a(f'<tr><td>{e(name)}</td><td>{reg}</td><td class="is-num">${sp:,}</td><td class="is-num">{res}</td><td class="is-num">{u}%</td></tr>')
    a('</tbody></table></div></details></div>')
    top = METROS[:5]
    total5 = sum(m[4] for m in top)
    a('<div class="ls-card p-top"><div><h3 class="ls-h3">Top markets</h3><p class="ls-meta" style="margin:2px 0 0">Top 5 of 21 metros by spend</p></div><ol class="ls-ranked">')
    for i, (name, reg, lat, lon, sp, res, avg, u) in enumerate(top, 1):
        a(f'<li><span class="ls-ranked__n">{i}</span><div class="ls-ranked__body"><div class="p-row p-between"><strong class="ls-label">{e(name)}</strong><span class="ls-figure">${sp:,}</span></div>'
          f'<span class="ls-meta">{reg} · {res} reservations · ${avg} avg</span><div class="ls-meter"><i style="width:{sp / top[0][4] * 100:.0f}%"></i></div></div></li>')
    a(f'</ol><div class="p-row p-between p-topfoot"><a class="p-link" href="#">See all markets {icon("arrow", 14)}</a><span class="ls-meta">${total5:,} top 5</span></div></div>')
    a('</div></section>')

    # people
    a('<section class="ls-table-wrap"><div class="ls-table-head"><div><h2 class="ls-h3">Most engaged employees</h2><p class="ls-meta" style="margin:2px 0 0">Ranked by bookings and spend</p></div><div class="ls-stat" style="text-align:right"><span class="ls-stat__value" style="font-size:22px">1,036</span><span class="ls-meta">Total users</span></div></div>')
    a('<table class="ls-table"><thead><tr><th style="width:40px">#</th><th>Employee</th><th>Team</th><th class="is-num">Bookings</th><th class="is-num">Spend</th></tr></thead><tbody>')
    for i, (n, t, b, s) in enumerate([("Alex Morgan", "Engineering", 34, 6920), ("Priya Sharma", "Engineering", 31, 5870), ("James Walker", "Sales", 28, 5410),
                                      ("Casey Nguyen", "Finance & Risk", 24, 4630), ("Taylor Brooks", "Legal & Compliance", 21, 3980)], 1):
        ini = "".join(w[0] for w in n.split())
        a(f'<tr><td class="ls-num" style="color:var(--ls-text-muted)">{i}</td><td><span class="ls-person"><span class="ls-avatar">{ini}</span><strong>{n}</strong></span></td><td>{e(t)}</td><td class="is-num">{b}</td><td class="is-num">${s:,}</td></tr>')
    a(f'</tbody></table><div class="ls-table-foot"><a class="p-link" href="#">View all employees {icon("arrow", 14)}</a></div></section>')

    # usage patterns
    a('<section><h2 class="ls-section-label">Usage patterns</h2><div class="p-grid2">')
    status = [("Completed", "success", 349, "+1.8%", "up"), ("Active", "info", 6, "+12%", "up"), ("Scheduled", "neutral", 10, "−3%", "down"), ("Cancelled", "danger", 5, "−8%", "down")]
    tot = sum(s[2] for s in status)
    seg_cols = {"success": "var(--ls-status-success-dot)", "info": "var(--ls-ocean-500)", "neutral": "var(--ls-neutral-400)", "danger": "var(--ls-status-danger-dot)"}
    a(f'<div class="ls-card"><div class="ls-card__head"><div><h3 class="ls-h3">Bookings by status</h3><p class="ls-meta" style="margin:2px 0 0">{tot} bookings · Last 30 days</p></div><button class="ls-filter"><b>Last 30 days</b></button></div>')
    a('<div class="ls-segbar" style="height:10px" role="img" aria-label="Bookings by status">' + "".join(f'<i style="width:{c / tot * 100:.2f}%;background:{seg_cols[k]}"></i>' for _, k, c, _, _ in status) + '</div><ul class="ls-breakdown">')
    for lab, k, c, d, dirn in status:
        a(f'<li><span class="ls-status ls-status--{k if k != "neutral" else ""}">{lab}</span><span class="ls-num">{c}</span><span class="ls-num ls-meta">{c / tot * 100:.1f}%</span><span class="ls-trend--{dirn} ls-num">{d}</span></li>')
    a('</ul></div>')
    groups = [("Individual work", 58), ("Small group (2–4)", 27), ("Team meeting (5–10)", 14), ("Large event (11+)", 1)]
    a('<div class="ls-card"><div class="ls-card__head"><div><h3 class="ls-h3" id="gather-title">Gathering type</h3><p class="ls-meta" style="margin:2px 0 0">Share of reservations by group size · Past 90 days</p></div><span class="ls-meta">Avg <b style="color:var(--ls-text-heading)">2.8</b> people</span></div><div class="ls-donut">')
    cols = ["var(--ls-chart-categorical-1)", "var(--ls-chart-categorical-2)", "var(--ls-chart-categorical-3)", "var(--ls-chart-categorical-4)"]
    a('<svg class="ls-donut__ring" viewBox="0 0 120 120" role="img" aria-labelledby="gather-title">')
    off = 0
    C = 2 * math.pi * 48
    for (n, p), c in zip(groups, cols):
        ln = C * p / 100
        a(f'<circle cx="60" cy="60" r="48" fill="none" stroke="{c}" stroke-width="16" stroke-dasharray="{max(ln - 2, 1):.2f} {C:.2f}" stroke-dashoffset="{-off:.2f}" transform="rotate(-90 60 60)"><title>{n}: {p}%</title></circle>')
        off += ln
    a('<text x="60" y="58" text-anchor="middle" class="ls-donut__value">58%</text><text x="60" y="74" text-anchor="middle" class="ls-donut__label">individual</text></svg><ul class="ls-donut__legend">')
    for (n, p), c in zip(groups, cols):
        a(f'<li><span class="ls-swatch" style="background:{c}"></span><span>{n}</span><b class="ls-num">{p}%</b></li>')
    a('</ul></div></div>')
    week = [("Mon", 68, "−3.1%", "down"), ("Tue", 89, "+15.7%", "up"), ("Wed", 80, "+4.2%", "up"), ("Thu", 84, "+11.4%", "up"), ("Fri", 52, "−8.9%", "down")]
    a('<div class="ls-card"><div class="ls-card__head"><div><h3 class="ls-h3" id="week-title">Weekly usage</h3><p class="ls-meta" style="margin:2px 0 0">Bookings by weekday · peak Tuesday (89) · Last 30 days</p></div><button class="ls-filter"><b>Last 30 days</b></button></div>')
    a('<div class="ls-chart"><svg viewBox="0 0 560 190" role="img" aria-labelledby="week-title"><g class="grid">' +
      "".join(f'<line x1="32" x2="552" y1="{165 - v * 1.4}" y2="{165 - v * 1.4}"/>' for v in (0, 25, 50, 75, 100)) + '</g><g class="axis">' +
      "".join(f'<text x="26" y="{169 - v * 1.4}" text-anchor="end">{v}</text>' for v in (0, 25, 50, 75, 100)) + '</g>')
    for i, (d, v, c, dirn) in enumerate(week):
        cx = 84 + i * 104
        x = cx - 14
        a(f'<path class="ls-mark" d="M{x},165 V{165 - v * 1.4 + 4} q0,-4 4,-4 h20 q4,0 4,4 V165 Z" fill="var(--ls-chart-categorical-1)" tabindex="0" data-tip="&lt;b&gt;{v} bookings&lt;/b&gt;{d} · {c} vs prior period"><title>{d}: {v} bookings</title></path>'
          f'<text class="ls-chart__label" x="{cx}" y="184" text-anchor="middle">{d}</text>')
        if v == 89:
            a(f'<text class="ls-chart__label" x="{cx}" y="{165 - v * 1.4 - 8}" text-anchor="middle" style="font-weight:600;fill:var(--ls-text-heading)">Peak {v}</text>')
    a('</svg><div class="ls-chart__tip"></div></div><div class="ls-deltas">' + "".join(f'<span><b>{d}</b><span class="ls-trend--{dirn}">{c}</span></span>' for d, v, c, dirn in week) + '</div></div>')
    spaces = [("Meeting room", 407, 38), ("Private office", 300, 28), ("Hot desk", 193, 18), ("Focus room", 129, 12), ("Conference room", 43, 4)]
    a('<div class="ls-card"><div class="ls-card__head"><div><h3 class="ls-h3">Space type usage</h3><p class="ls-meta" style="margin:2px 0 0">Reservations by space type · Past 90 days</p></div></div><div class="ls-barlist">')
    for n, b, p in spaces:
        a(f'<div><div class="p-row p-between"><span class="ls-label" style="font-weight:500">{n}</span><span class="ls-meta ls-num">{b} bookings · <b style="color:var(--ls-text-heading)">{p}%</b></span></div><div class="ls-meter"><i style="width:{p / spaces[0][2] * 100:.0f}%"></i></div></div>')
    a('</div></div>')
    a('</div></section>')

    # related tools
    a('<section><h2 class="ls-section-label">Related tools</h2><div class="p-grid3">')
    for t, d, ic in [("Scenario Modeler", "Model future portfolio configurations by business unit.", "sliders"), ("License Tracker", "Every lease and licence, and every decision date, in one place.", "file"), ("Data API", "Export workplace usage and spend data into your own systems.", "download")]:
        a(f'<a class="ls-card ls-linkcard" href="#"><span class="ls-icon-plain">{icon(ic)}</span><span><strong class="ls-label">{t}</strong><span class="ls-small" style="display:block">{d}</span></span>{icon("right", 16)}</a>')
    a('</div></section>')
    return "".join(A)


# =====================================================================
# Workplace Strategist: lenses, full action list, location table, drill-in
# =====================================================================
ACTIONS = [("Right-size Sydney at its lease event in 17 months", "$2.0–2.8M", "over 3 years"),
           ("Evaluate flex conversion for Sydney at lease event", "$1.5M / yr", "committed cost removed"),
           ("Expand platform access: 8% of workforce invited", "3,515", "more people reachable"),
           ("Close the 2.9× cost gap between leased and flex", "$2.0–2.8M", "a year from right-sizing"),
           ("Begin planning for the New York lease event in 20 months", "$2.0–2.8M", "over 3 years"),
           ("Consider a dedicated hub in Denver: 631 bookings a year", "~$19K / yr", "vs on-demand rates"),
           ("Centralise portfolio governance", "$9–18K", "a year")]
LT, DX, DL, MS, VO, OD = "Traditional lease", "Dedicated, external", "Dedicated, LiquidSpace", "Managed", "Virtual office", "On demand"
ROWS = [  # location, address, type, operator, annual $K, monthly $K or None, end text, months remaining or None
    ("New York, NY", "One World Trade Center, 285 Fulton St", LT, "—", 3800, 320, "Aug 31, 2028", 20),
    ("Austin, TX", "Indeed Tower, 200 W 6th St", LT, "—", 2500, 210, "Jun 30, 2030", 43),
    ("Sydney, NSW", "Level 22, 1 Bligh Street", LT, "—", 1500, 125, "May 31, 2028", 18),
    ("San Francisco, CA", "101 California St, Floor 12", MS, "LiquidSpace", 768, 64, "Oct 31, 2029", 35),
    ("London, UK", "1 Fore Street Avenue", DX, "IWG", 475.2, 39.6, "Feb 28, 2027", 3),
    ("Dallas, TX", "2200 Ross Ave, Suite 3800", MS, "LiquidSpace", 324, 27, "Jun 30, 2029", 31),
    ("Seattle, WA", "1201 3rd Ave", DX, "Industrious", 264, 22, "Apr 30, 2027", 5),
    ("Boston, MA", "One Lincoln St", DX, "Industrious", 238.8, 19.9, "Dec 31, 2026", 1),
    ("Chicago, IL", "20 W Kinzie St", DX, "WeWork", 210, 17.5, "Jan 31, 2027", 2),
    ("Los Angeles, CA", "10250 Constellation Blvd", DX, "WeWork", 201.6, 16.8, "Rolling", None),
    ("Washington, DC", "1440 G St NW", DX, "WeWork", 159.6, 13.3, "Rolling", None),
    ("Toronto, ON", "100 King St W", DX, "Spaces", 132, 11, "Feb 29, 2028", 15),
    ("Miami, FL", "1450 Brickell Ave", DL, "Novel Coworking", 108, 9, "Mar 31, 2027", 4),
    ("Denver, CO", "Market-wide bookings · 8 venues", OD, "—", 95.5, None, "—", None),
    ("Atlanta, GA", "1180 Peachtree St NE", DX, "Industrious", 93.6, 7.8, "May 31, 2027", 6),
    ("Boston, MA", "Market-wide bookings · 11 venues", OD, "—", 19.2, None, "—", None),
    ("Los Angeles, CA", "Market-wide bookings · 16 venues", OD, "—", 16.4, None, "—", None),
    ("Chicago, IL", "Market-wide bookings · 13 venues", OD, "—", 14.8, None, "—", None),
    ("Washington, DC", "Market-wide bookings · 9 venues", OD, "—", 14.2, None, "—", None),
    ("Seattle, WA", "Market-wide bookings · 6 venues", OD, "—", 11.3, None, "—", None),
    ("London, UK", "Market-wide bookings · 7 venues", OD, "—", 9.1, None, "—", None),
    ("Boston, MA", "One Lincoln St", VO, "Industrious", 2.4, 0.2, "Dec 31, 2027", 13),
    ("New York, NY", "One World Trade Center", VO, "Regus", 1.2, 0.1, "Rolling", None),
    ("Austin, TX", "100 Congress Ave, Suite 2000", VO, "Davinci Virtual", 0.36, 0.03, "Rolling", None),
]
TYPES = [LT, DX, DL, MS, VO, OD]


def money(k):
    if k is None:
        return "—"
    if k >= 1000:
        return f"${k / 1000:.1f}M"
    if k >= 1:
        return f"${k:,.1f}K"
    return f"${k * 1000:,.0f}"


def ws_lenses(icon, seg):
    """Strategist / CFO / CHRO lens panels."""
    A = []
    a = A.append
    a('<div data-lens-panel="Strategist"><div class="p-grid4 p-mt">')
    for l, v, d in [("Leased cost", "$7.9M / yr", "Committed"), ("Variable spend", "$3.2M / yr", "Licensed and on demand"), ("Leased vs flex cost", "2.9×", "Per seat-day"), ("Top opportunity", "$2.0–2.8M", "Three-year headroom, 7 actions")]:
        a(f'<div class="ls-card"><div class="ls-stat"><span class="ls-stat__label">{l}</span><span class="ls-stat__value" style="font-size:22px">{v}</span><span class="ls-stat__detail">{d}</span></div></div>')
    a('</div></div>')
    # CFO
    a('<div data-lens-panel="CFO" hidden><div class="p-lenshead"><p class="ls-eyebrow">Cost and economics</p><h3 class="ls-h3">71% of annual spend is committed leased cost</h3><p class="ls-small" style="margin:4px 0 0">Leased space costs 2.9× more per occupied day than flex bookings at current attendance.</p></div><div class="p-grid4 p-mt">')
    for l, v, d in [("Total annual spend", "$11.0M", "Leased, flex and on demand"), ("Leased obligation", "$7.9M / yr", "Committed, multi-year"), ("Variable spend", "$3.2M / yr", "Flex and on demand"), ("Leased vs flex cost", "2.9×", "Per day")]:
        a(f'<div class="ls-card"><div class="ls-stat"><span class="ls-stat__label">{l}</span><span class="ls-stat__value" style="font-size:22px">{v}</span><span class="ls-stat__detail">{d}</span></div></div>')
    a('</div><div class="p-grid2 p-mt"><div class="ls-card"><div class="ls-card__head"><h4 class="ls-h3">Annual spend breakdown</h4><span class="ls-figure">$11.0M</span></div>')
    sp = [(LT, 71), (DX, 16), (DL, 1), (MS, 10), (VO, 0.2), (OD, 2)]
    a(seg(sp, sum(p for _, p in sp), "Annual spend by type"))
    a('<ul class="ls-legend p-mt">' + "".join(f'<li style="--_c:var(--ls-chart-categorical-{i + 1})">{t} <b>{p:g}%</b></li>' for i, (t, p) in enumerate(sp)) + '</ul>'
      '<dl class="ls-kv"><dt>Committed (leased)</dt><dd>$7.9M · 71%</dd><dt>Variable (flex and on demand)</dt><dd>$3.2M · 29%</dd><dt>Spend verified</dt><dd>97%</dd></dl></div>')
    a('<div class="ls-card"><h4 class="ls-h3">Effective cost per work day</h4><div class="p-ecwd"><div><span class="ls-stat__label">Leased</span><span class="ls-stat__value">$111<small class="ls-meta"> / day</small></span><span class="ls-meta">Per occupied seat</span><div class="ls-meter p-mt8"><i style="width:100%;background:var(--ls-ocean-900)"></i></div></div>'
      '<div><span class="ls-stat__label">Flex benchmark</span><span class="ls-stat__value">$38<small class="ls-meta"> / day</small></span><span class="ls-meta">Per seat actually used</span><div class="ls-meter p-mt8"><i style="width:34%"></i></div></div></div>'
      '<dl class="ls-kv"><dt>Gap</dt><dd>2.9×</dd><dt>Average attendance</dt><dd>32% of work days</dd><dt>Committed seats</dt><dd>1,450</dd></dl></div></div></div>')
    # CHRO
    a('<div data-lens-panel="CHRO" hidden><div class="p-lenshead"><p class="ls-eyebrow">Workforce and adoption</p><h3 class="ls-h3">8% of the workforce is on the platform</h3><p class="ls-small" style="margin:4px 0 0">80% activation: solid adoption with room to close the gap.</p></div><div class="p-grid4 p-mt">')
    for l, v, d in [("Headcount", "3,800", "Total employees"), ("Platform coverage", "8%", "285 invited"), ("Activation rate", "80%", "228 active bookers"), ("Sharing ratio", "2.6×", "1,450 committed seats")]:
        a(f'<div class="ls-card"><div class="ls-stat"><span class="ls-stat__label">{l}</span><span class="ls-stat__value" style="font-size:22px">{v}</span><span class="ls-stat__detail">{d}</span></div></div>')
    a('</div><div class="p-grid2 p-mt"><div class="ls-card"><h4 class="ls-h3">Platform adoption funnel</h4><div class="ls-barlist p-mt">')
    for n, s, p in [("Workforce", "3,800 employees", 100), ("Invited", "285 members", 8), ("Active bookers", "228 members", 6)]:
        a(f'<div><div class="p-row p-between"><span class="ls-label" style="font-weight:500">{n} <span class="ls-meta">· {s}</span></span><b class="ls-num">{p}%</b></div><div class="ls-meter"><i style="width:{max(p, 1)}%"></i></div></div>')
    a('</div><p class="ls-meta p-mt">Attendance: people are in the office 32% of work days on average.</p></div>')
    a('<div class="ls-card"><h4 class="ls-h3">Capacity vs peak demand</h4><div class="ls-stat p-mt"><span class="ls-stat__value">119%</span><span class="ls-stat__detail"><span class="ls-status ls-status--success">Balanced</span> Committed seats roughly match typical attendance</span></div><div class="ls-meter p-mt"><i style="width:84%"></i></div><dl class="ls-kv"><dt>Peak-day demand</dt><dd>1,390 seats</dd><dt>Typical-day demand</dt><dd>1,216 seats</dd><dt>Committed seats</dt><dd>1,450</dd></dl></div></div></div>')
    return "".join(A)


def ws_actions(icon):
    A = ['<ol class="ls-actions p-mt">']
    for i, (t, v, sub) in enumerate(ACTIONS, 1):
        A.append(f'<li><a href="#"><span class="n">{i:02d}</span><span>{e(t)}</span><span class="ls-figure">{v}<small>{sub}</small></span>{icon("right")}</a></li>')
    A.append('</ol>')
    return "".join(A)


def ws_table(icon):
    A = []
    a = A.append
    n_agree = sum(1 for r in ROWS if r[2] != OD)
    n_od = sum(1 for r in ROWS if r[2] == OD)
    a(f'<section class="ls-table-wrap" id="locations"><div class="ls-table-head"><div><h2 class="ls-h3">Location details</h2><p class="ls-meta" style="margin:2px 0 0">{n_agree} agreements · {n_od} on-demand markets</p></div>'
      '<div class="p-row"><span class="ls-meta">Sort</span><div class="ls-segmented" role="group" aria-label="Sort"><button aria-pressed="true" data-sort="spend">Spend</button><button aria-pressed="false" data-sort="type">Type</button><button aria-pressed="false" data-sort="end">End date</button><button aria-pressed="false" data-sort="loc">Location</button></div></div></div>')
    a('<div class="p-chips" role="group" aria-label="Filter by type">' + f'<button class="ls-chip" aria-pressed="true" data-type="all">All types <span class="ls-num">{len(ROWS)}</span></button>' +
      "".join(f'<button class="ls-chip" aria-pressed="false" data-type="{e(t)}">{e(t)} <span class="ls-num">{sum(1 for r in ROWS if r[2] == t)}</span></button>' for t in TYPES) + '</div>')
    a('<table class="ls-table p-loc"><thead><tr><th>Location</th><th>Type</th><th>Operator</th><th class="is-num">Spend / yr</th><th>Ends</th><th class="is-num">Left</th><th><span class="p-sr">Details</span></th></tr></thead><tbody>')
    for i, (loc, addr, t, op, ann, mon, end, rem) in enumerate(ROWS):
        odnote = ' <span class="ls-meta">· ' + addr.split('· ')[-1] + '</span>' if t == OD else ''
        if rem is None:
            remtxt = ""
        else:
            k = "danger" if rem <= 3 else "warning" if rem <= 6 else ""
            remtxt = f'<span class="ls-status ls-status--word {"ls-status--" + k if k else ""}" style="{"" if k else "color:var(--ls-text-body);font-weight:400"}">{rem} mo</span>'
        a(f'<tr data-i="{i}" data-type="{e(t)}" data-spend="{ann}" data-end="{rem if rem is not None else 999}" data-loc="{e(loc)}" data-tindex="{TYPES.index(t)}">'
          f'<td><strong>{e(loc)}</strong>{odnote}</td><td>{e(t)}</td><td>{e(op)}</td>'
          f'<td class="is-num">{money(ann)}</td><td>{e(end)}</td><td class="is-num">{remtxt or "—"}</td>'
          f'<td class="is-num"><button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm" data-detail="{i}" aria-label="View details for {e(loc)}">{icon("right", 16)}</button></td></tr>')
    a('</tbody></table></section>')
    return "".join(A)


# =====================================================================
# Home page: every section of the new home page
# =====================================================================
CUSTOMERS = ["Northwind", "Contoso", "Fabrikam", "Tailspin", "Litware", "Adatum", "Woodgrove", "Proseware", "Lucerne", "Wingtip", "Alpine Ski House", "Coho"]
LISTINGS = [("Coworking", "The Malin", "Savannah", "$80", "the-malin-savannah"), ("Coworking", "Industrious", "Chicago", "$83", "industrious-chicago"),
            ("Event space", "Versa", "Columbus", "$195+", "versa-columbus"), ("Office suite", "25N Coworking", "Schaumburg", "$8,500", "25n-coworking-schaumburg"),
            ("Team office", "WeWork", "Detroit", "$6,750+", "wework-detroit")]
QUOTES = [("Our overall real estate spend is down by more than half. Teams in markets where we have no office can still get together when they need to.", "Corporate real estate lead", "Northwind Labs · 40,000+ employees", "N"),
          ("The dashboard shows what each team spends a month, so budgeting for next year takes an afternoon. We can also show leadership how use is changing by market.", "Workplace experience manager", "Contoso · 6,000+ employees", "C"),
          ("It's not lease or flex. It's lease plus flex. We adjust as we go, and we decide from what people actually do.", "Director of workplace", "Fabrikam · 10,000+ employees", "F"),
          ("Pay as you go gave us the room we needed. If people used it, great. If they didn't, we weren't paying for empty desks.", "HR leader", "Tailspin · 201–500 employees", "T"),
          ("I set up five tours for the next day on a Sunday evening, one every hour. It took ten minutes.", "Chief operating officer", "Litware · 51–200 employees", "L"),
          ("Month-to-month terms mean our space grows with the team, not ahead of it.", "Chief executive", "Adatum · 201–500 employees", "A")]
OPERATORS_A = ["Harbor Works", "Elm & Oak", "The Foundry", "Commons", "Latitude", "Northgate", "Studio Nine"]
OPERATORS_B = ["Kestrel", "Bramble", "Union Hall", "Meridian", "Copperline", "Parkside"]
ARTICLES = [("4 min read", "Lease plus flex: how portfolio teams plan around real demand", "Why the best plans start from where people actually book, not from headcount.", "Read more", "img/home/art-1.webp"),
            ("2 min read", "What a hybrid policy reveals about your footprint", "Core offices hold up. Smaller regional locations often don't. Here is how to tell which is which.", "Read more", "img/home/art-2.webp"),
            ("4 min read", "Exit, test, invest: a data-led approach to the next renewal", "A simple framework for deciding what to keep, what to trial and where to commit.", "Read more", "img/home/art-3.webp"),
            ("Video", "Workspace, by the hour or by the year", "A short tour of the marketplace and the Workplace Platform.", "Watch the video", "img/home/art-4.webp")]
FOOTER = [("Get started", ["Get demo", "Book space", "Team accounts", "Become a host"]),
          ("Workspace", ["Coworking and desks", "Meeting rooms", "Day offices", "Private offices", "Office suites", "Managed offices"]),
          ("Platform", ["Overview", "Marketplace", "Workplace Strategist", "Transaction Manager", "License Administrator", "Workplace Manager", "Integrations"]),
          ("Resources", ["Pricing", "How it works", "Case studies", "Blog", "MarketTide Value Index"]),
          ("Company", ["Data security", "Privacy protection", "Compliance"])]
MEGA = {
    "Workspace": {"cols": [("Space types", [("users", "Coworking and desks", "A desk in a shared workspace"), ("calendar", "Meeting rooms", "For meetings, interviews and workshops"), ("building", "Day offices", "A private office for the day"),
                                             ("building", "Private offices", "Your own lockable office for your team"), ("layers", "Office suites", "Several offices together for a growing team"), ("shield", "Managed offices", "Fully serviced, custom designed")])],
                  "foot": ("Need something else?", "Tell us what you need")},
    "Platform": {"cols": [("Products", [("chart", "Workplace Strategist", "Plan your portfolio"), ("file", "Transaction Manager", "Source and secure space"), ("tasks", "License Administrator", "Track every agreement"),
                                         ("users", "Workplace Manager", "Give employees access"), ("store", "LiquidSpace Marketplace", "Secure space, then plan from how it’s used")]),
                          ("Integrations and security", [(None, "HRIS", ""), (None, "IWMS", ""), (None, "SSO and SCIM", ""), (None, "Messaging", ""), (None, "BI and reporting", ""), (None, "Data security", "")])],
                 "feature": ("Overview", "One platform to plan, source and manage your portfolio.", "Explore platform"),
                 "foot": ("Not sure which tools you need?", "Find your fit")},
    "Resources": {"cols": [("Start where you are", [(None, "For individuals", "Find and book space"), (None, "For teams", "Set up a team account"), (None, "For companies", "Explore the Workplace Platform"), (None, "For hosts", "List your space and get booked")]),
                           ("Learn", [(None, "How it works", "For individuals, teams and companies"), (None, "Case studies", "How companies use LiquidSpace"), (None, "Blog", "Workplace strategy and news")]),
                           ("Data and insights", [(None, "MarketTide Value Index", "Flex workspace rates by market"), (None, "Workplace Index", "How work is changing · coming soon")])],
                  "foot": ("Have a question we didn’t cover?", "Ask an expert")},
}


def megamenu(pid, panel, icon):
    cols = []
    for h, items in panel["cols"]:
        li = ""
        for ic, t, d in items:
            ico = '<span class="ls-icon-plain">' + icon(ic) + '</span>' if ic else ''
            sub = '<small>' + e(d) + '</small>' if d else ''
            li += '<a role="menuitem" href="#" class="ls-megamenu__item">' + ico + '<span><b>' + e(t) + '</b>' + sub + '</span></a>'
        cols.append(f'<div class="ls-megamenu__col"><p class="ls-section-label">{e(h)}</p><div class="ls-megamenu__list{" ls-megamenu__list--2" if len(items) > 4 and any(x[2] for x in items) else ""}">{li}</div></div>')
    feat = ""
    if "feature" in panel:
        k, d, cta = panel["feature"]
        feat = f'<div class="ls-megamenu__feature"><img src="img/home/art-1.webp" alt=""><p class="ls-section-label">{k}</p><p class="ls-label">{d}</p><a class="p-link" href="#">{cta} {icon("arrow", 14)}</a></div>'
    q, cta = panel["foot"]
    return (f'<div class="ls-megamenu" id="{pid}" role="menu" aria-label="{pid[5:].title()}" hidden><div class="p-wrap"><div class="ls-megamenu__grid">{"".join(cols)}{feat}</div>'
            f'<p class="ls-megamenu__foot">{e(q)} <a href="#">{e(cta)} {icon("arrow", 14)}</a></p></div></div>')


def carousel_btns(icon, target):
    return (f'<div class="ls-carousel__nav"><button class="ls-btn ls-btn--secondary ls-btn--icon ls-btn--sm p-round" data-carousel="{target}" data-dir="-1" aria-label="Previous">{icon("left")}</button>'
            f'<button class="ls-btn ls-btn--secondary ls-btn--icon ls-btn--sm p-round" data-carousel="{target}" data-dir="1" aria-label="Next">{icon("right")}</button></div>')


def platform_tabs(icon):
    tabs = [
        ("strategist", "Plan your portfolio", "Workplace Strategist", "See where to focus, commit and flex, so you get the size and mix of your portfolio right.",
         ["View your leased, flex and on-demand footprint as one portfolio", "Know when demand has earned a hub", "Know when more flexibility makes sense", "Give leadership costed options, fast"], "Explore Workplace Strategist"),
        ("tm", "Source and secure space", "Transaction Manager", "Act on what the business decides. Take every requirement from brief to signed agreement, run by your team, your advisors or our Space Experts.",
         ["Every open transaction, its value and what needs attention, in one view", "Every step on one record, whoever runs it", "Agents handle the routine work, so your team makes the calls"], "Explore Transaction Manager"),
        ("la", "Track every agreement", "License Administrator", "Stay ahead of every commitment and renewal across your whole portfolio.",
         ["Every agreement, payment and key term in one record", "Alerts before notice, renewal and payment dates", "See how your rates compare with the market", "Nearby alternatives lined up before each renewal"], "Explore License Administrator"),
        ("wm", "Control access and spend", "Workplace Manager", "Give your people workspace wherever they work, within your budgets and policies.",
         ["Your own offices and marketplace space, bookable in one place", "Budgets and booking rules by team, with one invoice", "See where people book and spend, and where demand is building next", "Access connected to your HR and identity systems"], "Explore Workplace Manager"),
    ]
    mock = {
        "strategist": '''<div class="p-mock"><p class="ls-eyebrow">Workplace Strategist</p><strong class="ls-label">Chicago · 120 desks</strong>
<div class="p-opt is-best"><span><b>Smaller hub + overflow</b><span class="ls-meta p-block">WeWork · lowest cost</span></span><span class="ls-figure">$86<small>/ day</small></span></div>
<div class="p-opt"><span><b>Renew as is</b><span class="ls-meta p-block">Demand met 100%</span></span><span class="ls-figure">$120<small>/ day</small></span></div>
<div class="p-opt"><span><b>Go fully flexible</b><span class="ls-meta p-block">Demand met 100%</span></span><span class="ls-figure">$95<small>/ day</small></span></div></div>''',
        "tm": '''<div class="p-mock"><p class="ls-eyebrow">Transaction Manager</p><strong class="ls-label">Chicago hub · 25 desks</strong><span class="ls-meta">From your Workplace Strategist plan</span>
<ol class="ls-stepper p-mt8"><li class="is-done">Intake</li><li class="is-current">Evaluation</li><li>Proposal</li><li>Negotiation</li><li>Contracting</li><li>Execution</li></ol>
<ul class="p-checks p-mt8"><li><span class="ls-status ls-status--success">Shortlist approved</span><span class="ls-meta">4 options</span></li><li><span class="ls-status ls-status--info">Tours booked for 3 options</span><span class="ls-meta">This week</span></li><li><span class="ls-status">Proposals due</span><span class="ls-meta">Next week</span></li></ul>
<div class="p-survey"><img src="img/home/thumb-2.webp" alt=""><span><b>Industrious</b><span class="ls-meta p-block">Team suite · Chicago</span></span><span class="ls-status ls-status--success">Shortlisted</span></div>
<div class="p-survey"><img src="img/home/thumb-3.webp" alt=""><span><b>Spaces</b><span class="ls-meta p-block">Team office · Chicago</span></span><span class="ls-status ls-status--success">Shortlisted</span></div></div>''',
        "la": '''<div class="p-mock"><p class="ls-eyebrow">License Administrator</p><strong class="ls-label">Your licences</strong><span class="ls-meta">Illustrative licence tracker</span>
<table class="ls-table p-mt8" style="font-size:13px"><thead><tr><th>Location</th><th class="is-num">Desks</th><th>Notice</th><th>Vs market</th></tr></thead><tbody>
<tr><td><strong>Denver</strong></td><td class="is-num">18</td><td>In 90 days</td><td><span class="ls-status ls-status--word ls-status--danger">8% above</span></td></tr>
<tr><td><strong>Atlanta</strong></td><td class="is-num">12</td><td>In 7 months</td><td>At market</td></tr>
<tr><td><strong>London</strong></td><td class="is-num">6</td><td>In 11 months</td><td><span class="ls-status ls-status--word ls-status--success">5% below</span></td></tr></tbody></table>
<div class="p-row p-between p-mt8"><span class="ls-meta">Potential savings if Denver renews at market rate</span><span class="ls-figure">$14,000<small>/ year</small></span></div></div>''',
        "wm": '''<div class="p-mock"><p class="ls-eyebrow">Workplace Manager</p><strong class="ls-label">Team budgets and access</strong><span class="ls-meta">Illustrative booking policies by team</span>
<table class="ls-table p-mt8" style="font-size:13px"><thead><tr><th>Team</th><th class="is-num">People</th><th class="is-num">Budget</th><th>Where</th></tr></thead><tbody>
<tr><td><strong>Sales</strong></td><td class="is-num">64</td><td class="is-num">$1,200</td><td>All markets</td></tr>
<tr><td><strong>Product</strong></td><td class="is-num">120</td><td class="is-num">$800</td><td>US only</td></tr>
<tr><td><strong>Contractors</strong></td><td class="is-num">18</td><td class="is-num">$300</td><td>Day passes</td></tr></tbody></table>
<div class="p-row p-mt8" style="gap:16px"><span class="ls-meta">Bookings this quarter</span><span class="ls-figure">Chicago 412 <span class="ls-trend--up">↑</span></span><span class="ls-figure">New York 318</span><span class="ls-figure">London 140</span></div></div>''',
    }
    A = ['<div class="ls-feature-tabs"><div class="ls-feature-tabs__list" role="tablist" aria-label="Workplace Platform products">']
    for i, (k, h, prod, *_r) in enumerate(tabs):
        A.append(f'<button role="tab" id="tab-{k}" aria-controls="panel-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}"><b>{h}</b><span>{prod}</span></button>')
    A.append('</div>')
    for i, (k, h, prod, lead, items, cta) in enumerate(tabs):
        A.append(f'<div class="ls-feature-tabs__panel" role="tabpanel" id="panel-{k}" aria-labelledby="tab-{k}"{"" if i == 0 else " hidden"}><div class="ls-feature-tabs__copy"><p>{e(lead)}</p><ul class="ls-ticks">' +
                 "".join(f'<li>{icon("check", 16)}{e(t)}</li>' for t in items) + f'</ul><a class="ls-btn p-ghost-dark" href="#">{e(cta)} {icon("arrow", 16)}</a></div>{mock[k]}</div>')
    A.append('</div>')
    return "".join(A)


def home_body(icon, LOGO):
    A = []
    a = A.append
    # nav with menus
    a(f'<header class="p-topnav"><div class="p-wrap p-topnav__in"><a class="p-brand" href="#">{LOGO}<span>LiquidSpace</span></a><nav class="p-topnav__links" aria-label="Main">')
    for m, panel in MEGA.items():
        pid = "mega-" + m.lower()
        a(f'<button class="ls-btn ls-btn--ghost" aria-expanded="false" aria-haspopup="true" aria-controls="{pid}" data-menu>{m} {icon("chev", 16)}</button>')
        if m == "Platform":
            a('<a class="ls-btn ls-btn--ghost" href="#">Pricing</a>')
    a(f'''</nav><div class="p-topnav__end"><a class="ls-btn ls-btn--primary ls-btn--sm p-hide-sm" href="#">Get demo</a>
<button class="ls-btn ls-btn--secondary ls-btn--icon ls-btn--sm p-round" aria-label="Search">{icon("search")}</button>
<span class="ls-menu-anchor"><button class="ls-btn ls-btn--secondary ls-btn--icon ls-btn--sm p-round" aria-label="Account and help" aria-expanded="false" aria-haspopup="true" aria-controls="acct-menu" data-menu>{icon("menu")}</button>
<div class="ls-menu ls-menu--end" id="acct-menu" role="menu" hidden><a role="menuitem" href="#">{icon("login", 16)}Log in</a><a role="menuitem" href="#">{icon("user-plus", 16)}Sign up</a><hr><a role="menuitem" href="#">{icon("store", 16)}Become a host</a><a role="menuitem" href="#">{icon("help", 16)}Help</a></div></span></div></div>''')
    for m, panel in MEGA.items():
        a(megamenu("mega-" + m.lower(), panel, icon))
    a('</header><main>')
    # hero
    a(f'''<section class="p-hero"><div class="p-wrap p-hero__in">
<h1 class="ls-display p-hero__title">Find flexible workspace. <br>Run your entire portfolio.</h1>
<p class="p-hero__lead">The marketplace for flexible office space, and the platform for companies to plan, source and manage workspace in every market.</p>
<form class="p-search" role="search" onsubmit="return false"><label class="p-search__field">{icon("search", 20)}<span class="p-sr">Location</span><input placeholder="City, neighbourhood or address" aria-label="Location"></label><button class="ls-btn ls-btn--blue">Find space</button></form>
<p class="p-hero__alt">Running your company&rsquo;s portfolio? <a href="#">See the Workplace Platform</a></p></div></section>''')
    # trust marquee
    logos = "".join(f'<span class="p-wordmark">{c}</span>' for c in CUSTOMERS)
    a(f'<section class="p-logos"><p class="ls-eyebrow p-logos__label">Trusted by real estate and workplace teams at</p><div class="ls-marquee" aria-label="Customer logos"><div class="ls-marquee__track">{logos}<span aria-hidden="true" class="ls-marquee__dup">{logos}</span></div></div></section>')
    # marketplace
    a(f'''<section class="p-sec"><div class="p-wrap"><div class="p-sechead"><div><p class="ls-eyebrow">The marketplace</p><h2 class="ls-h2 p-sec__title">Space for yourself, your team, or your whole company.</h2>
<p class="ls-body p-sec__lead">A desk for an afternoon. A meeting room for a week. A private office for the next three years. <b>115,000 spaces in 120+ countries.</b></p></div>{carousel_btns(icon, "listings")}</div>
<div class="ls-carousel" id="listings">''')
    for t, n, c, p, img in LISTINGS:
        a(f'<a class="ls-listing ls-carousel__item" href="#"><div class="ls-listing__img" style="background-image:url(img/home/list-{img}.webp)"></div><div class="ls-listing__body"><p class="ls-eyebrow" style="font-size:11px">{t}</p><p class="ls-listing__title">{n}</p><p class="ls-listing__price" style="margin:0">{c} · {p}</p></div></a>')
    a(f'</div><p class="p-note">Managing workspace for a team? Get everyone on one account, with your budgets and rules. <a href="#">Learn about team accounts</a></p></div></section>')
    # real estate leaders
    a('<section class="p-sec p-sec--wash"><div class="p-wrap p-center"><p class="ls-eyebrow">For real estate leaders</p><h2 class="ls-h2 p-sec__title" style="margin-inline:auto">Should you have a lease here, or something more flexible?</h2><p class="ls-body" style="color:var(--ls-text-secondary)">It comes down to three things:</p><div class="p-cards p-mt">')
    for ic, h, q in [("trend", "Business objectives", "What’s changing: headcount, budget or markets?"), ("layers", "Portfolio data", "What do you hold, and where do people book?"), ("chart", "Market data", "What’s the going rate in each market?")]:
        a(f'<div class="ls-card ls-card--raised p-card" style="text-align:left"><span class="ls-icon-tile">{icon(ic)}</span><p class="ls-eyebrow" style="margin-top:8px">{h}</p><h3 class="ls-h3">{q}</h3></div>')
    a(f'</div><a class="p-card__link" href="#" style="margin-top:32px">See how the Workplace Platform helps you decide and act {icon("arrow", 16)}</a></div></section>')
    # platform
    a(f'''<section class="p-sec p-sec--deep"><div class="p-wrap"><p class="ls-eyebrow">The Workplace Platform</p><h2 class="ls-h2 p-sec__title">From the first plan to the next renewal, in one place.</h2>
<p class="p-sec__lead p-ondark">It&rsquo;s built on the LiquidSpace Marketplace, so every booking and agreement makes the next decision smarter. Every decision starts from real portfolio and market data.</p>
<button class="p-watch" type="button"><span>{icon("play", 14)}</span>Watch the overview</button>{platform_tabs(icon)}</div></section>''')
    # testimonials
    a(f'<section class="p-sec"><div class="p-wrap"><div class="p-sechead"><div><p class="ls-eyebrow">From customers</p><h2 class="ls-h2 p-sec__title" style="margin-bottom:0">In their words.</h2></div>{carousel_btns(icon, "quotes")}</div><div class="ls-carousel ls-carousel--3" id="quotes">')
    for q, who, org, logo in QUOTES:
        mark = f'<span class="ls-avatar ls-testimonial__mark">{logo}</span>'
        a(f'<figure class="ls-card ls-testimonial ls-carousel__item"><blockquote>&ldquo;{e(q)}&rdquo;</blockquote><figcaption>{mark}<span><b>{e(who)}</b><span class="ls-meta p-block">{e(org)}</span></span></figcaption></figure>')
    a('</div></div></section>')
    # network
    colA = "".join(f'<div class="p-oplogo">{o}</div>' for o in OPERATORS_A)
    colB = "".join(f'<div class="p-oplogo">{o}</div>' for o in OPERATORS_B)
    a(f'''<section class="p-sec p-sec--tint p-network"><div class="p-wrap p-network__in"><div><p class="ls-eyebrow">Our network</p><h2 class="ls-h2 p-sec__title">From global brands to local favourites.</h2>
<p class="ls-body" style="color:var(--ls-text-secondary)">Book space from 6,000 operators worldwide. Have space of your own? List it by the hour, day, month or longer.</p><a class="ls-btn ls-btn--primary" href="#">Become a host</a></div>
<div class="p-opcols" aria-label="Operator logos"><div class="p-opcol"><div class="p-opcol__track">{colA}<span aria-hidden="true" class="ls-marquee__dup">{colA}</span></div></div><div class="p-opcol p-opcol--rev"><div class="p-opcol__track">{colB}<span aria-hidden="true" class="ls-marquee__dup">{colB}</span></div></div></div></div></section>''')
    # start where you are
    a('<section class="p-sec"><div class="p-wrap"><div class="ls-card p-start"><h2 class="ls-h2 p-center">Start where you are.</h2><div class="p-cards p-mt">')
    for ic, k, h, d, cta in [("users", "Individual", "Looking for a place to work right now?", "Book a desk, meeting room or office in minutes.", "Find space"),
                             ("users", "Team", "Managing workspace for a team?", "One account, your budgets, one invoice.", "Learn about team accounts"),
                             ("building", "Company", "Running your company’s portfolio?", "Plan, secure and run workspace in every market.", "Explore the platform")]:
        a(f'<div class="ls-card p-card"><p class="ls-eyebrow p-row" style="gap:6px">{icon(ic, 14)}{k}</p><h3 class="ls-h3">{e(h)}</h3><p class="ls-body p-card__p">{e(d)}</p><a class="ls-btn ls-btn--secondary" href="#" style="justify-content:space-between">{e(cta)} {icon("arrow", 16)}</a></div>')
    a(f'</div><p class="p-center" style="margin:24px 0 0"><a class="p-card__link" href="#">See plans and pricing {icon("arrow", 16)}</a></p></div></div></section>')
    # resources
    a(f'<section class="p-sec p-sec--wash"><div class="p-wrap"><div class="p-sechead"><div><p class="ls-eyebrow">Resource center</p><h2 class="ls-h2 p-sec__title" style="margin-bottom:0">Research, data and a few good ideas.</h2></div><div class="p-row" style="gap:16px"><a class="p-card__link" href="#" style="margin:0">View all content {icon("arrow", 16)}</a>{carousel_btns(icon, "articles")}</div></div><div class="ls-carousel ls-carousel--3" id="articles">')
    for meta, t, d, cta, img in ARTICLES:
        a(f'<a class="ls-card p-article ls-carousel__item" href="#"><div class="p-article__img" style="background-image:url({img})"></div><div class="p-article__body"><span class="ls-meta">{meta}</span><h3 class="ls-h3">{e(t)}</h3><p class="ls-small" style="margin:0">{e(d)}</p><span class="p-card__link">{cta} {icon("arrow", 16)}</span></div></a>')
    a('</div></div></section></main>')
    # footer
    a(f'<footer class="p-foot"><div class="p-wrap"><div class="p-foot__top"><a class="p-brand p-brand--dark" href="#">{LOGO}<span>LiquidSpace</span></a><div class="p-row"><a class="p-foot__in-icon" href="#" aria-label="LinkedIn">in</a><a class="ls-btn ls-btn--sm p-ghost-dark" href="#">Contact us</a></div></div><nav class="p-foot__cols" aria-label="Footer">')
    for h, items in FOOTER:
        a(f'<div><p class="p-foot__h">{h}</p>' + "".join(f'<a href="#">{e(x)}</a>' for x in items) + '</div>')
    a('</nav><div class="p-foot__base"><span>&copy; LiquidSpace, 2026</span><span class="p-row" style="gap:20px"><a href="#">Help center</a><a href="#">Terms of use</a><a href="#">Privacy policy</a></span></div></div></footer>')
    return "".join(A)


def ws_detail(i, row, icon):
    """Drill-in view for one location row. Hidden until its Details button is pressed."""
    loc, addr, t, op, ann, mon, end, rem = row
    A = []
    a = A.append
    lease = t == LT
    od = t == OD
    a(f'<div class="p-detail" id="detail-{i}" hidden><nav class="ls-crumbs" aria-label="Breadcrumb"><a href="#" data-back>{icon("left", 14)} Portfolio</a><span>/</span><span>Northwind Labs</span></nav>')
    a(f'<div class="p-row p-between p-mt"><div><h2 class="ls-app-title" style="margin:0">{e(loc)}</h2><p class="ls-meta" style="margin:2px 0 0">{e(t)} · {e(addr)}</p></div><button class="ls-btn ls-btn--secondary ls-btn--sm">Correct data</button></div>')
    if rem is not None:
        k = "danger" if rem <= 3 else "warning" if rem <= 24 else "info"
        verb = "Lease event" if lease else "Agreement ends"
        a(f'<div class="ls-alert ls-alert--{k} p-mt">{icon("calendar")}<div><strong>{verb} in {rem} months.</strong> {"Monitor and plan." if rem > 6 else "Decide whether to renew, move or exit."}</div></div>')
    a('<div class="p-detailgrid p-mt"><div class="ls-card"><h3 class="ls-h3">Market snapshot</h3><dl class="ls-kv">')
    occ = 0.32
    if od:
        kv = [("Annual spend", money(ann), True), ("Bookings in the last 12 months", f"{int(ann * 6.6):,}", True), ("Average cost per booking", "$151", True), ("Venues used", addr.split("· ")[-1], True)]
    else:
        seats = max(2, round((mon or 0.1) * 1000 / 840)) if not lease else round(mon * 1000 / 842)
        ecwd = (mon * 1000 * 12) / (seats * 250 * occ) if mon else 0
        kv = [("Monthly cost", money(mon), True), ("Annual cost", money(ann), True), ("Cost per occupied seat-day", f"${ecwd:,.0f} / day at {occ:.0%} attendance", False),
              ("Committed seats", f"{seats:,}", True), ("Contract type", t, True), ("End date", end, True), ("Renewal option", "Yes, 5 years at market" if lease else "Rolling" if end == "Month to month" else "By agreement", lease)]
    tick = '<span class="ls-verified" title="Verified">' + icon("check", 13) + '</span>'
    for k_, v, ok in kv:
        a(f'<dt>{k_}</dt><dd>{e(v)}{tick if ok else ""}</dd>')
    a('</dl></div>')
    if lease:
        target = round(seats * 0.4)
        save = ann * 0.6 / 1000
        a(f'''<div class="ls-card"><h3 class="ls-h3">Right-sizing analysis</h3><p class="ls-small">At {occ:.0%} attendance, about <b>{round(seats * occ * 0.95):,}</b> seats are used on a typical peak day.</p>
<div class="ls-stat p-mt"><span class="ls-stat__label">Suggested footprint</span><span class="ls-stat__value" style="font-size:22px">{round(target * 0.94):,}–{target:,} seats</span><span class="ls-stat__detail">From {seats:,} today</span></div>
<div class="ls-meter p-mt"><i style="width:{target / seats * 100:.0f}%"></i></div></div></div>''')
        a(f'''<div class="ls-table-wrap p-mt"><div class="ls-table-head"><h3 class="ls-h3">Lease event scenarios</h3></div><table class="ls-table"><thead><tr><th>Scenario</th><th class="is-num">Seats</th><th class="is-num">Monthly</th><th class="is-num">Annual change</th><th>Status</th></tr></thead><tbody>
<tr><td><strong>Renew as is</strong></td><td class="is-num">{seats:,}</td><td class="is-num">{money(mon)}</td><td class="is-num">—</td><td><span class="ls-status">Baseline</span></td></tr>
<tr><td><strong>Right-size, with on-demand overflow</strong></td><td class="is-num">{target:,}</td><td class="is-num">{money(mon * 0.4)}</td><td class="is-num"><span class="ls-trend--down">−${save:.1f}M / yr</span></td><td><span class="ls-status ls-status--success">Recommended</span></td></tr>
<tr><td><strong>Convert to flex hub</strong></td><td class="is-num">—</td><td class="is-num">—</td><td class="is-num">—</td><td><span class="ls-status ls-status--word" style="color:var(--ls-text-muted)">No supply at this size</span></td></tr></tbody></table></div>''')
        a(f'''<div class="ls-card p-mt"><h3 class="ls-h3">Decision timeline</h3><ol class="ls-timeline"><li class="is-now"><b>Today</b><span class="ls-meta">Dec 10, 2026</span></li><li><b>Notice deadline</b><span class="ls-meta">In {rem - 3} months</span></li><li><b>Term ends</b><span class="ls-meta">{e(end)} · in {rem} months</span></li></ol></div>''')
        a(f'''<div class="ls-card p-mt"><h3 class="ls-h3">Strategic brief</h3><p class="ls-body">{e(loc)} is Northwind's {"largest" if ann >= 3000 else "second-largest"} committed location, but attendance has held near {occ:.0%} for a year. Most of the week, more than half the floor is empty.</p>
<blockquote class="ls-pullquote">Right-sizing at the lease event keeps a home base for the teams who use it, and moves the rest of demand to on-demand space at a third of the cost.</blockquote>
<p class="ls-body">Start the conversation with the landlord before the notice deadline, and test on-demand capacity in the market now so the numbers are proven before you commit.</p></div>''')
        a(f'<div class="ls-card p-mt p-row p-between"><div><h3 class="ls-h3">Alternatives</h3><p class="ls-small" style="margin:2px 0 0">See flexible hubs and on-demand options near {e(loc)}.</p></div><a class="ls-btn ls-btn--secondary ls-btn--sm" href="#">Open Hub Locator {icon("arrow", 14)}</a></div>')
    else:
        a(f'<div class="ls-card"><h3 class="ls-h3">Recommendation</h3><p class="ls-small">{"Demand here has grown steadily. A dedicated hub would cost less than paying on-demand rates at this volume." if od else "Utilisation is in line with what you pay for. Keep the agreement and review it at renewal."}</p>'
          f'<a class="ls-btn ls-btn--secondary ls-btn--sm p-mt" href="#">Open Hub Locator {icon("arrow", 14)}</a></div></div>')
    a('</div>')
    return "".join(A)


def ws_panel_market(icon):
    return (f'<div class="p-panelview" data-panel="market" hidden><div><h2>Market facts</h2><p class="ls-meta" style="margin:2px 0 0" data-market-name>Selected location</p></div>'
            '<dl class="ls-kv ls-kv--tight"><dt>Average flex desk</dt><dd>$38 / day</dd><dt>Average private office</dt><dd>$842 / seat / month</dd><dt>Flex supply</dt><dd>212 venues</dd><dt>Vacancy (office)</dt><dd>18.4%</dd></dl>'
            f'<div><h3 class="ls-section-label">Exports</h3><div class="ls-menu" style="box-shadow:none;padding:4px"><button>{icon("file", 16)}<span style="flex:1">Market brief (PDF)</span>{icon("download", 15)}</button></div></div>'
            '<p class="ls-meta">Select a market from the strategy table to see its portfolio role and recommended action.</p></div>')
