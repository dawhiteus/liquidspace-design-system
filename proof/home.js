// Home proof: nav menus. Carousels and tabs come from tokens/components.js.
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

})();
