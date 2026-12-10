// Workplace Manager proof: performance cards choose the metric; range control trims months.
// One series, Ocean, recessive grid, hover crosshair and tooltip, and a table view.
(function () {
  var svg = document.getElementById('trend-svg');
  var tip = document.getElementById('trend-tip');
  var title = document.getElementById('trend-title');
  var delta = document.getElementById('trend-delta');
  var tableBox = document.getElementById('trend-table');
  var NS = 'http://www.w3.org/2000/svg';
  var state = { metric: 'adoption', range: 12 };
  var W = 900, H = 240, L = 44, R = 12, Tp = 12, B = 28;

  function el(name, attrs, parent) {
    var n = document.createElementNS(NS, name);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    (parent || svg).appendChild(n);
    return n;
  }
  function fmt(m, v) { return m.fmt.replace('{:.0f}', Math.round(v)); }

  function draw() {
    var m = TREND[state.metric];
    var vals = m.vals.slice(-state.range), months = MONTHS.slice(-state.range);
    var n = vals.length;
    var x = function (i) { return L + (n === 1 ? 0 : i * (W - L - R) / (n - 1)); };
    var y = function (v) { return Tp + (1 - v / m.max) * (H - Tp - B); };
    svg.innerHTML = '';
    var grid = el('g', { 'class': 'grid' }), axis = el('g', { 'class': 'axis' });
    m.ticks.forEach(function (t) {
      el('line', { x1: L, x2: W - R, y1: y(t), y2: y(t) }, grid);
      var tx = el('text', { x: L - 8, y: y(t) + 4, 'text-anchor': 'end' }, axis); tx.textContent = fmt(m, t);
    });
    months.forEach(function (mo, i) {
      var tx = el('text', { x: x(i), y: H - 8, 'text-anchor': 'middle' }, axis); tx.textContent = mo;
    });
    var pts = vals.map(function (v, i) { return x(i) + ',' + y(v); });
    el('path', { 'class': 'area', d: 'M' + x(0) + ',' + y(0) + ' L' + pts.join(' L') + ' L' + x(n - 1) + ',' + y(0) + ' Z' });
    el('path', { 'class': 'line', d: 'M' + pts.join(' L') });
    var cross = el('line', { 'class': 'cross', y1: Tp, y2: H - B, x1: -10, x2: -10 });
    var dot = el('circle', { 'class': 'dot', r: 5, cx: x(n - 1), cy: y(vals[n - 1]) });
    var hit = el('rect', { x: L, y: 0, width: W - L - R, height: H, fill: 'transparent' });
    function show(i) {
      var box = svg.getBoundingClientRect(), k = box.width / W;
      cross.setAttribute('x1', x(i)); cross.setAttribute('x2', x(i));
      dot.setAttribute('cx', x(i)); dot.setAttribute('cy', y(vals[i]));
      tip.innerHTML = '<b>' + fmt(m, vals[i]) + '</b>' + months[i] + (months[i] === 'Dec' ? ' 2025' : ' 2026');
      tip.style.left = (x(i) * k) + 'px'; tip.style.top = (y(vals[i]) * k) + 'px';
      tip.classList.add('is-on');
    }
    hit.addEventListener('mousemove', function (ev) {
      var box = svg.getBoundingClientRect(), px = (ev.clientX - box.left) * W / box.width;
      var i = Math.round((px - L) / ((W - L - R) / Math.max(1, n - 1)));
      show(Math.max(0, Math.min(n - 1, i)));
    });
    hit.addEventListener('mouseleave', function () {
      tip.classList.remove('is-on'); cross.setAttribute('x1', -10); cross.setAttribute('x2', -10);
      dot.setAttribute('cx', x(n - 1)); dot.setAttribute('cy', y(vals[n - 1]));
    });
    title.textContent = m.label + ' over time';
    var d = vals[n - 1] - vals[n - 2];
    delta.textContent = (d >= 0 ? '+' : '−') + Math.abs(d) + (m.unit === '%' ? ' pts' : 'K') + ' latest month';
    delta.className = d >= 0 ? 'ls-trend--up' : 'ls-trend--down';
    var avg = vals.reduce(function (a, b) { return a + b; }, 0) / n, peak = Math.max.apply(null, vals);
    document.getElementById('sum-avg').textContent = m.unit === '%' ? avg.toFixed(1) + '%' : '$' + avg.toFixed(1) + 'K';
    document.getElementById('sum-peak').textContent = m.unit === '%' ? peak.toFixed(1) + '%' : '$' + peak.toFixed(0) + 'K';
    var g = vals[n - 1] - vals[0];
    var gEl = document.getElementById('sum-growth');
    gEl.textContent = (g >= 0 ? '+' : '−') + (m.unit === '%' ? Math.abs(g).toFixed(1) + ' pts' : '$' + Math.abs(g).toFixed(0) + 'K');
    gEl.className = 'ls-num ' + (g >= 0 ? 'ls-trend--up' : 'ls-trend--down');
    tableBox.innerHTML = '<div class="ls-table-wrap"><table class="ls-table"><thead><tr><th>Month</th><th class="is-num">' + m.label + '</th></tr></thead><tbody>' +
      vals.map(function (v, i) { return '<tr><td>' + months[i] + '</td><td class="is-num">' + fmt(m, v) + '</td></tr>'; }).join('') + '</tbody></table></div>';
  }

  document.querySelectorAll('.p-perf[data-metric]').forEach(function (card) {
    card.addEventListener('click', function () {
      document.querySelectorAll('.p-perf[data-metric]').forEach(function (c) { c.classList.remove('is-selected'); c.setAttribute('aria-pressed', 'false'); });
      card.classList.add('is-selected'); card.setAttribute('aria-pressed', 'true');
      state.metric = card.getAttribute('data-metric'); draw();
    });
  });
  document.querySelectorAll('[data-range]').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('[data-range]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      state.range = +b.getAttribute('data-range'); draw();
    });
  });
  draw();

  // Hover tooltips for the map, bars and other marks that carry data-tip
  document.querySelectorAll('[data-tip]').forEach(function (mark) {
    var chart = mark.closest('.ls-chart'), t = chart && chart.querySelector('.ls-chart__tip');
    if (!t) return;
    function on() {
      var c = chart.getBoundingClientRect(), r = mark.getBoundingClientRect();
      t.innerHTML = mark.getAttribute('data-tip');
      t.style.left = (r.left + r.width / 2 - c.left) + 'px'; t.style.top = (r.top - c.top) + 'px';
      t.classList.add('is-on');
    }
    function off() { t.classList.remove('is-on'); }
    mark.addEventListener('mouseenter', on); mark.addEventListener('focus', on);
    mark.addEventListener('mouseleave', off); mark.addEventListener('blur', off);
  });
})();
