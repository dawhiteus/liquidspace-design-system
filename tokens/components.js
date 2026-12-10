/* LiquidSpace v5 component behaviour. Optional: include after components.css.
   - Chart tooltips: any mark with data-tip inside .ls-chart shows .ls-chart__tip on hover or focus.
   - Carousels: buttons with data-carousel="<id>" and data-dir="1|-1" scroll .ls-carousel by one item.
   - Feature tabs: .ls-feature-tabs__list [role=tab] with aria-controls; arrow keys move between tabs. */
(function () {
  function init(root) {
    root.querySelectorAll('.ls-chart [data-tip]').forEach(function (mark) {
      var chart = mark.closest('.ls-chart'), tip = chart.querySelector('.ls-chart__tip');
      if (!tip || mark._lsTip) return;
      mark._lsTip = true;
      function on() {
        var c = chart.getBoundingClientRect(), r = mark.getBoundingClientRect();
        tip.innerHTML = mark.getAttribute('data-tip');
        tip.style.left = (r.left + r.width / 2 - c.left) + 'px';
        tip.style.top = (r.top - c.top) + 'px';
        tip.classList.add('is-on');
      }
      function off() { tip.classList.remove('is-on'); }
      mark.addEventListener('mouseenter', on); mark.addEventListener('focus', on);
      mark.addEventListener('mouseleave', off); mark.addEventListener('blur', off);
    });

    root.querySelectorAll('[data-carousel]').forEach(function (b) {
      b.addEventListener('click', function () {
        var car = document.getElementById(b.getAttribute('data-carousel'));
        if (!car) return;
        var items = car.querySelectorAll('.ls-carousel__item');
        if (!items.length) return;
        var base = items[0].offsetLeft, i = 0;
        items.forEach(function (it, k) { if (it.offsetLeft - base <= car.scrollLeft + 4) i = k; });
        var t = Math.max(0, Math.min(items.length - 1, i + +b.getAttribute('data-dir')));
        var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        car.scrollTo({ left: items[t].offsetLeft - base, behavior: reduce ? 'auto' : 'smooth' });
      });
    });

    root.querySelectorAll('.ls-feature-tabs__list').forEach(function (list) {
      var tabs = Array.prototype.slice.call(list.querySelectorAll('[role="tab"]'));
      function select(t) {
        tabs.forEach(function (x) {
          var on = x === t;
          x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1;
          var p = document.getElementById(x.getAttribute('aria-controls')); if (p) p.hidden = !on;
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
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { init(document); });
  else init(document);
  window.lsInit = init;
})();
