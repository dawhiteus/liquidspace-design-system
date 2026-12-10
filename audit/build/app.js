document.querySelectorAll('.filters button').forEach(function (b) {
  b.addEventListener('click', function () {
    var area = b.getAttribute('data-area');
    document.querySelectorAll('.filters button').forEach(function (x) { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
    document.querySelectorAll('.conf .c').forEach(function (c) { c.hidden = area !== 'all' && c.getAttribute('data-area') !== area; });
  });
});
