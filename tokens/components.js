/* LiquidSpace v5 component behaviour. Optional: include after components.css.
   - Chart tooltips: any mark with data-tip inside .ls-chart shows .ls-chart__tip on hover or focus.
   - Carousels: buttons with data-carousel="<id>" and data-dir="1|-1" scroll .ls-carousel by one item.
   - Feature tabs: .ls-feature-tabs__list [role=tab] with aria-controls; arrow keys move between tabs.
   - v5.2 Menus: [data-menu][aria-controls] opens .ls-menu / .ls-megamenu. Click, arrows, Escape, Tab.
   - v5.2 Modals and sheets: <dialog class="ls-modal|ls-sheet">, [data-modal-open="id"], [data-modal-close].
     Focus moves in and returns to the opener; Escape and scrim click close; page scroll is locked;
     data-guard="<confirm id>" asks before discarding edits; data-static stops scrim-click closing.
   - v5.2 Toasts: lsToast(text, {type, detail, action, onAction}) or [data-toast].
   - v5.2 Tooltips [data-tooltip], popovers [data-popover], tabs [role=tablist][data-tabs], .ls-combobox. */
(function () {
  function openMenu(btn, menu) { menu.hidden = false; btn.setAttribute('aria-expanded', 'true'); }
  function closeMenus() {
    document.querySelectorAll('[data-menu][aria-expanded="true"]').forEach(function (b) {
      b.setAttribute('aria-expanded', 'false');
      var m = document.getElementById(b.getAttribute('aria-controls')); if (m) m.hidden = true;
    });
  }
  document.addEventListener('click', function (ev) { if (!ev.target.closest('.ls-menu, .ls-megamenu')) closeMenus(); });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') { var b = document.querySelector('[data-menu][aria-expanded="true"]'); if (b) { ev.preventDefault(); closeMenus(); b.focus(); } } });

  // ---------- Modals and sheets: <dialog class="ls-modal|ls-sheet">, opened by [data-modal-open="id"] ----------
  var ICON_X = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>';
  var ICONS = {
    success: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/></svg>',
    info: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/></svg>',
    warning: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/></svg>'
  };
  ICONS.danger = ICONS.warning;
  function lockScroll() { document.documentElement.classList.toggle('ls-locked', !!document.querySelector('dialog.ls-modal[open], dialog.ls-sheet[open]')); }
  function isDirty(d) { return d.hasAttribute('data-guard') && d._lsDirty; }
  function reallyClose(d) { d._lsDirty = false; d.querySelectorAll('form').forEach(function (f) { f.reset(); }); d.querySelectorAll('.ls-inline-alert, .ls-error').forEach(function (x) { x.hidden = true; }); d.querySelectorAll('[aria-invalid]').forEach(function (x) { x.removeAttribute('aria-invalid'); }); d.close(); }
  function requestClose(d) {
    if (isDirty(d)) {
      var g = document.getElementById(d.getAttribute('data-guard'));
      if (g) { g._lsAfterDiscard = function () { reallyClose(d); }; openModal(g); return; }
    }
    reallyClose(d);
  }
  function openModal(d, opener) {
    if (!d || d.open) return;
    d._lsOpener = opener || document.activeElement;
    d.showModal();
    lockScroll();
    var first = d.querySelector('[autofocus]') || d.querySelector('.ls-modal__body input, .ls-modal__body select, .ls-modal__body textarea') || d.querySelector('.ls-modal__foot .ls-btn:last-child') || d.querySelector('.ls-modal__close');
    if (first) first.focus();
  }
  window.lsModal = { open: function (id) { openModal(document.getElementById(id)); }, close: function (id) { requestClose(document.getElementById(id)); } };
  document.addEventListener('click', function (ev) {
    var o = ev.target.closest('[data-modal-open]');
    if (o) { ev.preventDefault(); openModal(document.getElementById(o.getAttribute('data-modal-open')), o); return; }
    var c = ev.target.closest('[data-modal-close]');
    if (c) { var d = c.closest('dialog'); if (d) requestClose(d); return; }
    var dc = ev.target.closest('[data-discard]');
    if (dc) { var g = dc.closest('dialog'); var after = g._lsAfterDiscard; g._lsAfterDiscard = null; g.close(); if (after) after(); return; }
    // A click on the scrim (the dialog box itself, outside its content) closes it, unless it is static.
    if (ev.target.matches && ev.target.matches('dialog.ls-modal, dialog.ls-sheet') && !ev.target.hasAttribute('data-static')) {
      var r = ev.target.getBoundingClientRect();
      if (ev.clientX < r.left || ev.clientX > r.right || ev.clientY < r.top || ev.clientY > r.bottom) requestClose(ev.target);
    }
  });
  document.addEventListener('cancel', function (ev) {
    var d = ev.target;
    if (d.matches && d.matches('dialog.ls-modal, dialog.ls-sheet')) { ev.preventDefault(); requestClose(d); }
  }, true);
  document.addEventListener('close', function (ev) {
    var d = ev.target;
    if (!d.matches || !d.matches('dialog.ls-modal, dialog.ls-sheet')) return;
    lockScroll();
    if (d._lsOpener && document.contains(d._lsOpener)) d._lsOpener.focus();
  }, true);
  document.addEventListener('input', function (ev) { var d = ev.target.closest && ev.target.closest('dialog[data-guard]'); if (d) d._lsDirty = true; });

  // ---------- Toasts: lsToast('Saved', {type: 'success', detail: '', action: 'Undo', onAction: fn}) ----------
  var TIMES = { success: 4000, info: 6000 };
  window.lsToast = function (msg, o) {
    o = o || {};
    var type = o.type || 'success';
    var box = document.querySelector('.ls-toasts');
    if (!box) { box = document.createElement('div'); box.className = 'ls-toasts'; box.setAttribute('role', 'status'); box.setAttribute('aria-live', 'polite'); document.body.appendChild(box); }
    while (box.children.length >= 3) box.removeChild(box.firstChild);
    var t = document.createElement('div');
    t.className = 'ls-toast ls-toast--' + type;
    if (type === 'danger' || type === 'warning') t.setAttribute('role', 'alert');
    var text = document.createElement('div'); text.className = 'ls-toast__text'; text.textContent = msg;
    if (o.detail) { var sm = document.createElement('small'); sm.textContent = o.detail; text.appendChild(sm); }
    t.innerHTML = ICONS[type] || ICONS.info; t.appendChild(text);
    function done() { if (t.parentNode) t.parentNode.removeChild(t); }
    if (o.action) { var a = document.createElement('button'); a.type = 'button'; a.className = 'ls-toast__action'; a.textContent = o.action; a.addEventListener('click', function () { if (o.onAction) o.onAction(); done(); }); t.appendChild(a); }
    var x = document.createElement('button'); x.type = 'button'; x.className = 'ls-toast__x'; x.setAttribute('aria-label', 'Dismiss'); x.innerHTML = ICON_X; x.addEventListener('click', done); t.appendChild(x);
    box.appendChild(t);
    var ms = o.duration || (o.action ? 8000 : TIMES[type]);
    if (ms) { var timer = setTimeout(done, ms); t.addEventListener('mouseenter', function () { clearTimeout(timer); }); t.addEventListener('mouseleave', function () { timer = setTimeout(done, 2000); }); }
    return t;
  };
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-toast]');
    if (b) lsToast(b.getAttribute('data-toast'), { type: b.getAttribute('data-toast-type') || 'success', detail: b.getAttribute('data-toast-detail') || '', action: b.getAttribute('data-toast-action') || '' });
  });

  // ---------- Tooltips: [data-tooltip="text"]. 400ms on hover, at once on focus, Escape hides. ----------
  var tip, tipTimer, tipFor;
  function showTip(el) {
    if (!tip) { tip = document.createElement('div'); tip.className = 'ls-tooltip ls-tooltip--float'; tip.setAttribute('role', 'tooltip'); tip.id = 'ls-tip'; document.body.appendChild(tip); }
    tip.textContent = el.getAttribute('data-tooltip'); tip.hidden = false; tipFor = el;
    el.setAttribute('aria-describedby', 'ls-tip');
    var r = el.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
    var top = r.top - h - 8; if (top < 8) top = r.bottom + 8;
    tip.style.top = top + 'px'; tip.style.left = Math.max(8, Math.min(window.innerWidth - w - 8, r.left + r.width / 2 - w / 2)) + 'px';
  }
  function hideTip() { clearTimeout(tipTimer); if (tip) tip.hidden = true; if (tipFor) tipFor.removeAttribute('aria-describedby'); tipFor = null; }
  document.addEventListener('mouseover', function (ev) { var el = ev.target.closest && ev.target.closest('[data-tooltip]'); if (!el || el === tipFor) return; clearTimeout(tipTimer); tipTimer = setTimeout(function () { showTip(el); }, tip && !tip.hidden ? 0 : 400); });
  document.addEventListener('mouseout', function (ev) { var el = ev.target.closest && ev.target.closest('[data-tooltip]'); if (el && !el.contains(ev.relatedTarget)) hideTip(); });
  document.addEventListener('focusin', function (ev) { var el = ev.target.closest && ev.target.closest('[data-tooltip]'); if (el && el.matches(':focus-visible')) showTip(el); });
  document.addEventListener('focusout', hideTip);
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') hideTip(); });
  document.addEventListener('scroll', hideTip, true);

  // ---------- Popovers: [data-popover="id"] toggles a .ls-popover; outside click or Escape closes ----------
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-popover]');
    document.querySelectorAll('.ls-popover:not([hidden])').forEach(function (p) { if (!p.contains(ev.target) && (!b || b.getAttribute('data-popover') !== p.id)) { p.hidden = true; var t = document.querySelector('[data-popover="' + p.id + '"]'); if (t) t.setAttribute('aria-expanded', 'false'); } });
    if (b) { var p = document.getElementById(b.getAttribute('data-popover')); p.hidden = !p.hidden; b.setAttribute('aria-expanded', String(!p.hidden)); }
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key !== 'Escape') return;
    var p = document.querySelector('.ls-popover:not([hidden])');
    if (p) { ev.preventDefault(); p.hidden = true; var t = document.querySelector('[data-popover="' + p.id + '"]'); if (t) { t.setAttribute('aria-expanded', 'false'); t.focus(); } }
  });
  function init(root) {
    // Menus: a trigger with data-menu and aria-controls opens a .ls-menu or .ls-megamenu.
    // Click toggles; one open at a time; Escape or Tab closes and returns focus; arrows move through items.
    root.querySelectorAll('[data-menu][aria-controls]').forEach(function (btn) {
      var menu = document.getElementById(btn.getAttribute('aria-controls'));
      if (!menu || btn._lsMenu) return;
      btn._lsMenu = true;
      function items() { return Array.prototype.slice.call(menu.querySelectorAll('[role="menuitem"], [role="menuitemradio"], [role="menuitemcheckbox"]')); }
      btn.addEventListener('click', function (ev) {
        ev.stopPropagation();
        var open = menu.hidden;
        closeMenus();
        if (open) openMenu(btn, menu, false);
      });
      btn.addEventListener('keydown', function (ev) {
        if (ev.key === 'ArrowDown' || ev.key === 'ArrowUp') { ev.preventDefault(); closeMenus(); openMenu(btn, menu, true); var it = items(); (ev.key === 'ArrowUp' ? it[it.length - 1] : it[0]).focus(); }
      });
      menu.addEventListener('keydown', function (ev) {
        var it = items(), i = it.indexOf(document.activeElement);
        if (ev.key === 'ArrowDown') { ev.preventDefault(); it[(i + 1) % it.length].focus(); }
        else if (ev.key === 'ArrowUp') { ev.preventDefault(); it[(i - 1 + it.length) % it.length].focus(); }
        else if (ev.key === 'Home') { ev.preventDefault(); it[0].focus(); }
        else if (ev.key === 'End') { ev.preventDefault(); it[it.length - 1].focus(); }
        else if (ev.key === 'Escape') { ev.preventDefault(); closeMenus(); btn.focus(); }
        else if (ev.key === 'Tab') { closeMenus(); }
      });
      menu.addEventListener('click', function (ev) {
        var cb = ev.target.closest('[role="menuitemcheckbox"]');
        if (cb) { ev.stopPropagation(); cb.setAttribute('aria-checked', String(cb.getAttribute('aria-checked') !== 'true')); if (btn.classList.contains('ls-filter-btn')) { var n = menu.querySelectorAll('[role="menuitemcheckbox"][aria-checked="true"]').length; if (n) btn.setAttribute('data-count', n); else btn.removeAttribute('data-count'); } btn.dispatchEvent(new CustomEvent('ls-menu-change', { bubbles: true })); return; }
        var it = ev.target.closest('[role="menuitemradio"]');
        if (it) { menu.querySelectorAll('[role="menuitemradio"]').forEach(function (x) { x.setAttribute('aria-checked', String(x === it)); }); if (btn.hasAttribute('data-menu-value')) { for (var k = 0; k < btn.childNodes.length; k++) { var nd = btn.childNodes[k]; if (nd.nodeType === 3 && nd.nodeValue.trim()) { nd.nodeValue = btn.getAttribute('data-menu-value') + it.textContent.trim() + ' '; break; } } }
          btn.dispatchEvent(new CustomEvent('ls-menu-change', { bubbles: true, detail: it })); }
        if (ev.target.closest('[role^="menuitem"]')) { closeMenus(); btn.focus(); }
      });
    });

    // Tabs: [role=tablist][data-tabs]; each tab has aria-controls; arrows, Home and End move.
    root.querySelectorAll('[role="tablist"][data-tabs]').forEach(function (list) {
      if (list._lsTabs) return; list._lsTabs = true;
      var tabs = Array.prototype.slice.call(list.querySelectorAll('[role="tab"]'));
      function select(t) { tabs.forEach(function (x) { var on = x === t; x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1; var p = document.getElementById(x.getAttribute('aria-controls')); if (p) p.hidden = !on; }); }
      list.addEventListener('click', function (ev) { var t = ev.target.closest('[role="tab"]'); if (t) select(t); });
      list.addEventListener('keydown', function (ev) {
        var i = tabs.indexOf(document.activeElement); if (i < 0) return;
        var n = ev.key === 'ArrowRight' ? i + 1 : ev.key === 'ArrowLeft' ? i - 1 : ev.key === 'Home' ? 0 : ev.key === 'End' ? tabs.length - 1 : null;
        if (n === null) return; ev.preventDefault(); n = (n + tabs.length) % tabs.length; tabs[n].focus(); select(tabs[n]);
      });
    });
    // Combobox: .ls-combobox with an input[role=combobox] and a [role=listbox] of [role=option].
    root.querySelectorAll('.ls-combobox').forEach(function (cb) {
      if (cb._lsCb) return; cb._lsCb = true;
      var input = cb.querySelector('[role="combobox"]'), list = cb.querySelector('[role="listbox"]');
      var opts = Array.prototype.slice.call(list.querySelectorAll('[role="option"]'));
      var empty = document.createElement('li'); empty.className = 'ls-combobox__empty'; empty.textContent = 'No matches'; empty.hidden = true; list.appendChild(empty);
      var active = -1;
      function visible() { return opts.filter(function (o) { return !o.hidden; }); }
      function setActive(i) { var v = visible(); opts.forEach(function (o) { o.classList.remove('is-active'); }); active = i; if (v[i]) { v[i].classList.add('is-active'); input.setAttribute('aria-activedescendant', v[i].id); v[i].scrollIntoView({ block: 'nearest' }); } else input.removeAttribute('aria-activedescendant'); }
      function open() { list.hidden = false; input.setAttribute('aria-expanded', 'true'); }
      function close() { list.hidden = true; input.setAttribute('aria-expanded', 'false'); setActive(-1); }
      function filter() { var q = input.value.trim().toLowerCase(); opts.forEach(function (o) { o.hidden = q && o.textContent.toLowerCase().indexOf(q) < 0; }); empty.hidden = visible().length > 0; open(); setActive(visible().length ? 0 : -1); }
      function choose(o) { opts.forEach(function (x) { x.setAttribute('aria-selected', String(x === o)); }); input.value = o.getAttribute('data-value') || o.firstChild.textContent.trim(); close(); input.dispatchEvent(new Event('change', { bubbles: true })); }
      input.addEventListener('input', filter);
      input.addEventListener('click', function () { opts.forEach(function (o) { o.hidden = false; }); empty.hidden = true; open(); });
      input.addEventListener('keydown', function (ev) {
        var v = visible();
        if (ev.key === 'ArrowDown') { ev.preventDefault(); open(); setActive(Math.min(active + 1, v.length - 1)); }
        else if (ev.key === 'ArrowUp') { ev.preventDefault(); setActive(Math.max(active - 1, 0)); }
        else if (ev.key === 'Enter' && !list.hidden && v[active]) { ev.preventDefault(); choose(v[active]); }
        else if (ev.key === 'Escape' && !list.hidden) { ev.preventDefault(); ev.stopPropagation(); close(); }
        else if (ev.key === 'Tab') close();
      });
      list.addEventListener('mousedown', function (ev) { ev.preventDefault(); });
      list.addEventListener('click', function (ev) { var o = ev.target.closest('[role="option"]'); if (o) choose(o); });
      input.addEventListener('blur', function () { setTimeout(close, 0); });
    });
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
