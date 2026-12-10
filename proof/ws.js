// Workplace Strategist proof: lenses, type filter, sort, and the location drill-in with its panel.
(function () {
  function pressOnly(group, btn) { group.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', String(x === btn)); }); }

  // Lenses
  var lens = document.querySelector('[data-lens]');
  lens.addEventListener('click', function (ev) {
    var b = ev.target.closest('button'); if (!b) return;
    pressOnly(lens, b);
    document.querySelectorAll('[data-lens-panel]').forEach(function (p) { p.hidden = p.getAttribute('data-lens-panel') !== b.textContent.trim(); });
  });

  // Type filter
  var chips = document.querySelectorAll('#locations [data-type]');
  var rows = Array.prototype.slice.call(document.querySelectorAll('#locations tbody tr'));
  chips.forEach(function (c) {
    if (c.tagName !== 'BUTTON') return;
    c.addEventListener('click', function () {
      chips.forEach(function (x) { if (x.tagName === 'BUTTON') x.setAttribute('aria-pressed', String(x === c)); });
      var t = c.getAttribute('data-type');
      rows.forEach(function (r) { r.hidden = !(t === 'all' || r.getAttribute('data-type') === t); });
    });
  });

  // Sort
  var sortGroup = document.querySelector('#locations .ls-segmented');
  var tbody = document.querySelector('#locations tbody');
  sortGroup.addEventListener('click', function (ev) {
    var b = ev.target.closest('button'); if (!b) return;
    pressOnly(sortGroup, b);
    var k = b.getAttribute('data-sort');
    var key = {
      spend: function (r) { return -parseFloat(r.dataset.spend); },
      type: function (r) { return +r.dataset.tindex * 1e6 - parseFloat(r.dataset.spend); },
      end: function (r) { return +r.dataset.end; },
      loc: function (r) { return r.dataset.loc; }
    }[k];
    rows.slice().sort(function (a, c) { var x = key(a), y = key(c); return x < y ? -1 : x > y ? 1 : 0; }).forEach(function (r) { tbody.appendChild(r); });
  });

  // Drill-in
  var main = document.querySelector('.p-app__main > .p-app__body');
  var host = document.getElementById('detail-host');
  var views = document.querySelectorAll('.p-panelview');
  function panel(name) { views.forEach(function (v) { v.hidden = v.getAttribute('data-panel') !== name; }); }
  document.querySelectorAll('[data-detail]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var i = btn.getAttribute('data-detail');
      host.querySelectorAll('.p-detail').forEach(function (d) { d.hidden = d.id !== 'detail-' + i; });
      main.hidden = true; host.hidden = false;
      document.querySelector('[data-market-name]').textContent = btn.closest('tr').dataset.loc;
      panel('market');
      window.scrollTo(0, 0);
    });
  });
  tbody.addEventListener('click', function (ev) {
    var tr = ev.target.closest('tr'); if (!tr || ev.target.closest('button')) return;
    tr.querySelector('[data-detail]').click();
  });
  host.addEventListener('click', function (ev) {
    if (!ev.target.closest('[data-back]')) return;
    ev.preventDefault();
    host.hidden = true; main.hidden = false; panel('portfolio');
    document.getElementById('locations').scrollIntoView();
  });
})();
