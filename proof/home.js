// Home proof: nav menus, carousels and the platform tabs.
(function () {
  // Nav menus
  document.querySelectorAll('.p-dd').forEach(function (dd) {
    var b = dd.querySelector('button'), m = dd.querySelector('.p-dd__menu');
    b.addEventListener('click', function (ev) {
      ev.stopPropagation();
      var open = b.getAttribute('aria-expanded') !== 'true';
      document.querySelectorAll('.p-dd button').forEach(function (x) { x.setAttribute('aria-expanded', 'false'); x.nextElementSibling.hidden = true; });
      b.setAttribute('aria-expanded', String(open)); m.hidden = !open;
    });
  });
  document.addEventListener('click', function () {
    document.querySelectorAll('.p-dd button').forEach(function (x) { x.setAttribute('aria-expanded', 'false'); x.nextElementSibling.hidden = true; });
  });

  // Carousels
  document.querySelectorAll('[data-car]').forEach(function (b) {
    b.addEventListener('click', function () {
      var car = document.getElementById(b.getAttribute('data-car'));
      var item = car.querySelector('.p-car__item');
      var step = item ? item.getBoundingClientRect().width + 24 : 300;
      car.scrollBy({ left: step * +b.getAttribute('data-dir'), behavior: 'smooth' });
    });
  });

  // Platform tabs (arrow keys move between tabs)
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.p-plat__tabs [role="tab"]'));
  function select(t) {
    tabs.forEach(function (x) {
      var on = x === t;
      x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
    });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { select(t); });
    t.addEventListener('keydown', function (ev) {
      var d = ev.key === 'ArrowDown' || ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowUp' || ev.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      ev.preventDefault();
      var n = tabs[(i + d + tabs.length) % tabs.length]; select(n); n.focus();
    });
  });
})();
