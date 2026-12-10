"""Guide section: modals, menus and other overlays, plus tables and density (v5.2).

Built from the v3 and v4 Operations guides and a read of Transaction Manager (Dec 2026).
Every example here is live: it uses tokens/components.css and tokens/components.js only.
"""


def section(icon, e):
    A = []
    a = A.append

    # ---------------------------------------------------------------- overlays
    a('''<section class="g-sec ls-compact" id="overlays">
  <p class="ls-eyebrow">Interaction</p>
  <h2 class="ls-h2">Modals, menus and overlays</h2>
  <p class="g-lead">Most work in the products happens in a modal or starts from a menu. One shell for every modal, one panel for every menu, and the same keyboard and close rules everywhere. Try each example: they are live.</p>''')

    a('<h3 class="g-sub">Which overlay</h3><p class="g-note">Pick by what the person is doing. If the content needs a URL, sharing or more than one task at once, it is a page, not an overlay.</p>')
    rows = [
        ("Menu", "Choose one action or option from a short list", "Row actions (···), status change, sort, filter, account", "Click"),
        ("Popover", "See a little more detail, or change one setting, without leaving", "Market rates, a definition, a quick date change", "Click"),
        ("Tooltip", "Name an icon button or explain a term", "“Export”, “Verified against the lease”", "Hover 400ms, or focus"),
        ("Modal", "Create, edit or review one thing, then come back", "New requirement, edit task, license details", "A button or a row"),
        ("Confirm", "Stop before something that is hard to undo", "Remove member, terminate license, discard changes", "A destructive action"),
        ("Side sheet", "Look at detail while keeping the list in view", "Reservation detail, the Assistant, filters on phones", "A row or a button"),
        ("Toast", "Hear that something finished", "Saved, sent, removed (with Undo)", "After an action"),
    ]
    a('<div class="ls-table-wrap"><table class="ls-table"><thead><tr><th>Overlay</th><th>Use it to</th><th>Examples</th><th>Opens on</th></tr></thead><tbody>')
    for r in rows:
        a('<tr><td><strong>' + e(r[0]) + '</strong></td>' + ''.join('<td>' + e(x) + '</td>' for x in r[1:]) + '</tr>')
    a('</tbody></table></div>')

    # ---- modal anatomy
    a('<h3 class="g-sub">Modal anatomy</h3><p class="g-note">Header, optional tabs, a body that scrolls, and a footer that stays. The header and footer never scroll away.</p>')
    a(f'''<div class="g-stage g-stage--wash"><div class="g-anat">
<div class="ls-modal" style="box-shadow:var(--ls-shadow-float)">
  <div class="ls-modal__head"><div class="ls-modal__titles"><h4 class="ls-modal__title">Edit task</h4><p class="ls-modal__sub">Chicago, IL · Requirement REQ-2041</p></div><button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm ls-modal__close" aria-label="Close" type="button">{icon("x")}</button></div>
  <div class="ls-modal__body"><div class="ls-form-grid"><div class="ls-field is-wide"><label for="an1">Task</label><input class="ls-input" id="an1" value="Tour shortlisted spaces"></div><div class="ls-field"><label for="an2">Owner</label><input class="ls-input" id="an2" value="Alex Morgan"></div><div class="ls-field"><label for="an3">Due</label><input class="ls-input" id="an3" value="Dec 18"></div></div></div>
  <div class="ls-modal__foot"><button class="ls-btn ls-btn--ghost" type="button" style="color:var(--ls-status-danger-text)">{icon("trash")}Delete task</button><span style="flex:1"></span><button class="ls-btn ls-btn--secondary" type="button">Cancel</button><button class="ls-btn ls-btn--primary" type="button">Save task</button></div>
</div>
<ol class="g-anat__notes">
<li><b>Header.</b> Title 18/600 (20 for large and record modals), one line of context under it in 13px. Close button top right: a 32px ghost icon button with a 20px X. A hairline divides it from the body.</li>
<li><b>Body.</b> 24px padding, scrolls on its own. Forms in sections with a 15/600 heading; two columns from 640px. Errors appear in place, under the field.</li>
<li><b>Footer.</b> Right aligned. Cancel (secondary) then the main action last, named for what it does: “Save task”, not “OK”. A destructive extra goes on the left as a red ghost button. Step counts (“Step 2 of 3”) and Back also go on the left.</li>
<li><b>Shape.</b> 16px corners, the modal shadow, Deep Sea scrim at 55%. No border. White header and footer, never coloured.</li>
</ol></div></div>''')

    a('''<div class="ls-table-wrap" style="margin-top:16px"><table class="ls-table"><thead><tr><th>Size</th><th class="is-num">Width</th><th>Use for</th><th>Class</th></tr></thead><tbody>
<tr><td><strong>Small</strong></td><td class="is-num">480px</td><td>Confirms and one-field prompts</td><td><code>ls-modal--sm</code></td></tr>
<tr><td><strong>Medium</strong></td><td class="is-num">640px</td><td>Most create and edit forms. The default</td><td><code>ls-modal</code></td></tr>
<tr><td><strong>Large</strong></td><td class="is-num">960px</td><td>Forms with a table or side-by-side comparison</td><td><code>ls-modal--lg</code></td></tr>
<tr><td><strong>Record</strong></td><td class="is-num">up to 1,200px</td><td>One record with tabs: requirement, license, collection. 90% of the screen height</td><td><code>ls-modal--record</code></td></tr>
</tbody></table></div>
<p class="g-note" style="margin-top:12px">Height grows with the content up to 88% of the screen, then the body scrolls. On phones every modal becomes a bottom sheet: full width, rounded top, footer buttons side by side.</p>''')

    # ---- live modal demos
    a('<h3 class="g-sub">Try them</h3><p class="g-note">Each opens the real component. Type in the form, then press Escape or Cancel to see the discard check.</p>')
    a(f'''<div class="g-stage"><div class="g-row">
<button class="ls-btn ls-btn--primary" type="button" data-modal-open="dm-form">{icon("plus")}New requirement</button>
<button class="ls-btn ls-btn--secondary" type="button" data-modal-open="dm-record">Open record</button>
<button class="ls-btn ls-btn--secondary" type="button" data-modal-open="dm-confirm">Remove member</button>
<button class="ls-btn ls-btn--secondary" type="button" data-modal-open="dm-confirm2">Advance stage</button>
<button class="ls-btn ls-btn--secondary" type="button" data-modal-open="dm-sheet">Reservation detail</button>
</div></div>''')

    # form modal with guard
    a(f'''<dialog class="ls-modal ls-compact" id="dm-form" aria-labelledby="dm-form-t" data-guard="dm-discard">
<form method="dialog" onsubmit="event.preventDefault()" novalidate style="display:contents">
<div class="ls-modal__head"><div class="ls-modal__titles"><h2 class="ls-modal__title" id="dm-form-t">New requirement</h2><p class="ls-modal__sub">Northwind Labs · Workplace team</p></div><button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm ls-modal__close" type="button" aria-label="Close" data-modal-close>{icon("x")}</button></div>
<div class="ls-modal__body">
<div class="ls-form-section"><h4>Where and when</h4><div class="ls-form-grid">
<div class="ls-field"><label for="dmf-m">Market</label><div class="ls-combobox">{combobox_input("dmf-m", "Search markets")}{icon("search")}{market_list("dmf-ml")}</div></div>
<div class="ls-field"><label for="dmf-d">Move-in</label><input class="ls-input" id="dmf-d" placeholder="Mar 1, 2027"></div>
</div></div>
<div class="ls-form-section"><h4>Space</h4><div class="ls-form-grid">
<div class="ls-field"><label for="dmf-t">Type</label><select class="ls-select" id="dmf-t"><option>Dedicated, external</option><option>Managed</option><option>On demand</option></select></div>
<div class="ls-field"><label for="dmf-s">Seats</label><input class="ls-input" id="dmf-s" inputmode="numeric" placeholder="40"><span class="ls-error" id="dmf-se" hidden>{icon("alert", 14)}Enter the number of seats</span></div>
<div class="ls-field is-wide"><label for="dmf-n">Notes for the broker</label><textarea class="ls-input" id="dmf-n" rows="3" placeholder="Near transit, room for 2 team rooms"></textarea></div>
</div></div>
</div>
<div class="ls-modal__foot"><span class="ls-modal__aside">Saved as a draft until you create it</span><button class="ls-btn ls-btn--secondary" type="button" data-modal-close>Cancel</button><button class="ls-btn ls-btn--primary" type="button" id="dmf-go">Create requirement</button></div>
</form></dialog>''')
    a(f'''<dialog class="ls-modal ls-modal--sm ls-compact" id="dm-discard" aria-labelledby="dm-discard-t" data-static>
<div class="ls-modal__head" style="gap:14px;justify-content:flex-start"><span class="ls-modal__icon ls-modal__icon--info">{icon("info")}</span><h2 class="ls-modal__title" id="dm-discard-t">Discard your changes?</h2></div>
<div class="ls-modal__body" style="padding-top:12px">The new requirement has not been created. What you typed will be lost.</div>
<div class="ls-modal__foot"><button class="ls-btn ls-btn--secondary" type="button" data-modal-close autofocus>Keep editing</button><button class="ls-btn ls-btn--danger" type="button" data-discard>Discard</button></div></dialog>''')

    # record modal
    tabs = [("Overview", True), ("Workflow", False), ("Team", False), ("Documents", False), ("Timeline", False)]
    a(f'''<dialog class="ls-modal ls-modal--record ls-compact" id="dm-record" aria-labelledby="dm-record-t">
<div class="ls-modal__head"><div class="ls-modal__titles"><div class="ls-row"><h2 class="ls-modal__title" id="dm-record-t">Chicago, IL · 40 seats</h2><span class="ls-badge ls-badge--dot ls-badge--success">Active</span></div><p class="ls-modal__sub">REQ-2041 · Dedicated, external · Updated Dec 8 by Alex Morgan</p></div>
<div class="g-row" style="margin-left:auto;gap:4px"><span class="ls-menu-anchor"><button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm" type="button" aria-label="More actions" data-tooltip="More actions" data-menu aria-haspopup="true" aria-expanded="false" aria-controls="dm-rec-menu">{icon("more")}</button>
<div class="ls-menu ls-menu--end" id="dm-rec-menu" role="menu" hidden><button role="menuitem" type="button">{icon("copy")}Duplicate</button><button role="menuitem" type="button">{icon("download")}Export PDF</button><hr><button role="menuitem" type="button" class="is-danger" data-modal-open="dm-confirm">{icon("trash")}Remove requirement</button></div></span>
<button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm ls-modal__close" style="margin:0 -8px 0 0" type="button" aria-label="Close" data-modal-close>{icon("x")}</button></div></div>
<div class="ls-modal__tabs"><div class="ls-tabs" role="tablist" data-tabs aria-label="Requirement sections">''' +
      "".join(f'<button role="tab" type="button" id="dmr-t{i}" aria-controls="dmr-p{i}" aria-selected="{str(on).lower()}" tabindex="{0 if on else -1}">{n}</button>' for i, (n, on) in enumerate(tabs)) +
      '</div></div><div class="ls-modal__body">')
    a(f'''<div role="tabpanel" id="dmr-p0" aria-labelledby="dmr-t0"><div class="g-grid g-grid--2" style="gap:24px">
<div class="ls-form-section" style="margin:0"><h4>Requirement</h4><dl class="ls-kv"><dt>Market</dt><dd>Chicago, IL</dd><dt>Seats</dt><dd>40</dd><dt>Type</dt><dd>Dedicated, external</dd><dt>Move-in</dt><dd>Mar 1, 2027</dd><dt>Budget</dt><dd>$28,000 / mo</dd></dl></div>
<div class="ls-form-section" style="margin:0;padding:0;border:0"><h4>Progress</h4><ol class="ls-timeline"><li><b>Requirement approved</b><span class="ls-meta">Nov 20</span></li><li class="is-now"><b>Touring 4 spaces</b><span class="ls-meta">This week</span></li><li><b>Proposal due</b><span class="ls-meta">Dec 19</span></li></ol></div></div></div>''')
    for i, (n, _) in enumerate(tabs[1:], 1):
        a(f'<div role="tabpanel" id="dmr-p{i}" aria-labelledby="dmr-t{i}" hidden><p class="ls-small" style="margin:0">{n} for this requirement appears here, in the same body. The header, tabs and footer stay put while it scrolls.</p></div>')
    a('''</div><div class="ls-modal__foot"><span class="ls-modal__aside">No unsaved changes</span><button class="ls-btn ls-btn--secondary" type="button" data-modal-close>Close</button><button class="ls-btn ls-btn--primary" type="button" data-modal-close data-toast="Requirement saved">Save changes</button></div></dialog>''')

    # confirms
    a(f'''<dialog class="ls-modal ls-modal--sm ls-compact" id="dm-confirm" aria-labelledby="dm-confirm-t" aria-describedby="dm-confirm-d">
<div class="ls-modal__head" style="gap:14px;justify-content:flex-start"><span class="ls-modal__icon">{icon("trash")}</span><h2 class="ls-modal__title" id="dm-confirm-t">Remove Jordan Lee?</h2></div>
<div class="ls-modal__body" id="dm-confirm-d" style="padding-top:12px">They lose access to company spaces straight away. Their past reservations stay in reports.</div>
<div class="ls-modal__foot"><button class="ls-btn ls-btn--secondary" type="button" data-modal-close autofocus>Cancel</button><button class="ls-btn ls-btn--danger" type="button" data-modal-close data-toast="Jordan Lee removed" data-toast-action="Undo">Remove</button></div></dialog>''')
    a(f'''<dialog class="ls-modal ls-modal--sm ls-compact" id="dm-confirm2" aria-labelledby="dm-confirm2-t">
<div class="ls-modal__head" style="gap:14px;justify-content:flex-start"><span class="ls-modal__icon ls-modal__icon--info">{icon("info")}</span><h2 class="ls-modal__title" id="dm-confirm2-t">Move to Proposal?</h2></div>
<div class="ls-modal__body" style="padding-top:12px">The broker and 3 operators are told the requirement is ready for proposals. You can move it back later.</div>
<div class="ls-modal__foot"><button class="ls-btn ls-btn--secondary" type="button" data-modal-close>Cancel</button><button class="ls-btn ls-btn--primary" type="button" data-modal-close data-toast="Moved to Proposal" data-toast-type="success">Move to Proposal</button></div></dialog>''')

    # side sheet
    a(f'''<dialog class="ls-sheet ls-compact" id="dm-sheet" aria-labelledby="dm-sheet-t">
<div class="ls-modal__head"><div class="ls-modal__titles"><h2 class="ls-modal__title" id="dm-sheet-t">Reservation · Dec 12</h2><p class="ls-modal__sub">Priya Sharma · The Hub, Austin</p></div><button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm ls-modal__close" type="button" aria-label="Close" data-modal-close>{icon("x")}</button></div>
<div class="ls-modal__body"><dl class="ls-kv"><dt>Space</dt><dd>Day office, 4 seats</dd><dt>Time</dt><dd>9:00 to 17:00</dd><dt>Price</dt><dd>$180.00</dd><dt>Team</dt><dd>Product design</dd><dt>Status</dt><dd><span class="ls-badge ls-badge--dot ls-badge--success">Confirmed</span></dd></dl>
<p class="ls-small" style="margin-top:20px">A side sheet keeps the list behind it in view. Use it for detail you read, not long forms.</p></div>
<div class="ls-modal__foot"><button class="ls-btn ls-btn--secondary" type="button" data-modal-close>Close</button><button class="ls-btn ls-btn--danger" type="button" data-modal-open="dm-confirm">Cancel reservation</button></div></dialog>''')
    a('''<script>document.addEventListener('DOMContentLoaded',function(){var go=document.getElementById('dmf-go');if(!go)return;go.addEventListener('click',function(){var s=document.getElementById('dmf-s'),er=document.getElementById('dmf-se');if(!s.value.trim()){s.setAttribute('aria-invalid','true');er.hidden=false;s.focus();return;}s.removeAttribute('aria-invalid');er.hidden=true;var d=document.getElementById('dm-form');d._lsDirty=false;d.querySelector('form').reset();d.close();lsToast('Requirement created',{detail:'Chicago, IL · '+s.value+' seats'});});});</script>''')

    a('''<h3 class="g-sub">Modal behaviour</h3><div class="g-grid g-grid--2">
<div class="ls-card"><h4 class="ls-h3">Open and close</h4><ul class="g-list">
<li>Use the native <code>&lt;dialog&gt;</code> with <code>showModal()</code>. It keeps focus inside and puts the modal above everything.</li>
<li>Focus goes to the first field, or to the safe button in a confirm. On close it goes back to whatever opened the modal.</li>
<li>Escape, the X, Cancel and a click on the scrim all close. A confirm that guards against data loss ignores the scrim (<code>data-static</code>).</li>
<li>If the form has changes, closing asks “Discard your changes?” first (<code>data-guard</code>).</li>
<li>The page behind does not scroll while a modal is open.</li>
</ul></div>
<div class="ls-card"><h4 class="ls-h3">Rules</h4><ul class="g-list">
<li>One modal at a time. The only thing that may open on top is a confirm.</li>
<li>Never open a modal from page load. Only a person’s action opens one.</li>
<li>Saving closes the modal and shows a toast. A failed save keeps it open with the error in place.</li>
<li>Every destructive action gets a confirm, unless it has an Undo toast. Never the browser’s own confirm box.</li>
<li>Motion: 200ms fade and lift for modals, 350ms slide for sheets, none for reduced motion.</li>
</ul></div>
<div class="ls-card"><h4 class="ls-h3">Writing</h4><ul class="g-list">
<li>Title the modal with the thing or the question: “New requirement”, “Remove Jordan Lee?”. Never “Are you sure?”.</li>
<li>The main button repeats the verb: “Remove”, “Create requirement”. Never “OK” or “Yes”.</li>
<li>Confirms say what happens and what doesn’t: “Their past reservations stay in reports.”</li>
</ul></div>
<div class="ls-card"><h4 class="ls-h3">Record modals</h4><ul class="g-list">
<li>Header: the record’s name, its status badge, and an ID and “Updated” line. More actions (···) sit beside the X.</li>
<li>Tabs are the underline style, under the header. Arrow keys move between them.</li>
<li>Save and Cancel live in the footer, never inside a tab. The footer says when there are unsaved changes.</li>
</ul></div></div>''')

    # ---------------------------------------------------------------- menus
    a('<h3 class="g-sub">Menus</h3><p class="g-note">One panel for every menu: white, 12px corners, 1px line, the float shadow, 6px inside. Items are 36px (32px in compact screens), with a 16px muted icon when it helps scanning. Open on click, never on hover.</p>')
    a(f'''<div class="g-stage" style="min-height:300px"><div class="g-row" style="align-items:flex-start;gap:24px">
<div><p class="g-tag">Row actions</p><div class="ls-table-wrap" style="width:340px"><table class="ls-table"><tbody>
<tr><td><span class="ls-person"><span class="ls-avatar">JL</span><strong>Jordan Lee</strong></span></td><td class="is-num">Design</td><td style="width:48px"><span class="ls-menu-anchor"><button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm" type="button" aria-label="Actions for Jordan Lee" data-menu aria-haspopup="true" aria-expanded="false" aria-controls="gm-row">{icon("more")}</button>
<div class="ls-menu ls-menu--end" id="gm-row" role="menu" hidden style="min-width:200px"><button role="menuitem" type="button" data-modal-open="dm-sheet">{icon("eye")}View details</button><button role="menuitem" type="button">{icon("edit")}Edit member</button><button role="menuitem" type="button">{icon("users")}Change team</button><hr><button role="menuitem" type="button" class="is-danger" data-modal-open="dm-confirm">{icon("trash")}Remove member</button></div></span></td></tr>
<tr><td><span class="ls-person"><span class="ls-avatar">PS</span><strong>Priya Sharma</strong></span></td><td class="is-num">Product</td><td><button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm" type="button" aria-label="Actions for Priya Sharma">{icon("more")}</button></td></tr>
</tbody></table></div></div>
<div><p class="g-tag">Status change</p><span class="ls-menu-anchor"><button class="ls-badge ls-badge--dot ls-badge--warning" type="button" data-menu-value="" data-menu aria-haspopup="true" aria-expanded="false" aria-controls="gm-status" aria-label="Status: Touring. Change status">Touring {icon("down")}</button>
<div class="ls-menu" id="gm-status" role="menu" hidden style="min-width:200px"><div class="ls-menu__label">Move to</div><button role="menuitemradio" aria-checked="false" type="button">Sourcing</button><button role="menuitemradio" aria-checked="true" type="button">Touring</button><button role="menuitemradio" aria-checked="false" type="button">Proposal</button><button role="menuitemradio" aria-checked="false" type="button">Signed</button></div></span></div>
<div><p class="g-tag">Filter</p><span class="ls-menu-anchor"><button class="ls-btn ls-btn--secondary ls-btn--sm ls-filter-btn" type="button" data-count="2" data-menu aria-haspopup="true" aria-expanded="false" aria-controls="gm-filter">{icon("filter")}Type</button>
<div class="ls-menu" id="gm-filter" role="menu" hidden style="min-width:220px"><button role="menuitemcheckbox" aria-checked="true" type="button">Traditional lease</button><button role="menuitemcheckbox" aria-checked="true" type="button">Dedicated, external</button><button role="menuitemcheckbox" aria-checked="false" type="button">Managed</button><button role="menuitemcheckbox" aria-checked="false" type="button">On demand</button></div></span></div>
<div><p class="g-tag">Sort</p><span class="ls-menu-anchor"><button class="ls-btn ls-btn--ghost ls-btn--sm" type="button" data-menu aria-haspopup="true" aria-expanded="false" aria-controls="gm-sort" data-menu-value="Sort: ">{icon("sort")}Sort: End date</button>
<div class="ls-menu" id="gm-sort" role="menu" hidden><button role="menuitemradio" aria-checked="false" type="button">Annual spend</button><button role="menuitemradio" aria-checked="true" type="button">End date</button><button role="menuitemradio" aria-checked="false" type="button">Location</button></div></span></div>
<div><p class="g-tag">Account</p><span class="ls-menu-anchor"><button class="ls-btn ls-btn--ghost ls-btn--sm" type="button" data-menu aria-haspopup="true" aria-expanded="false" aria-controls="gm-acct"><span class="ls-avatar" style="width:24px;height:24px;font-size:10px">AM</span>Alex Morgan {icon("down", 14)}</button>
<div class="ls-menu ls-menu--end" id="gm-acct" role="menu" hidden style="min-width:240px"><div class="ls-menu__label">Northwind Labs</div><button role="menuitem" type="button">{icon("user")}Profile</button><button role="menuitem" type="button">{icon("settings")}Company settings</button><hr><button role="menuitem" type="button">{icon("logout")}Log out</button></div></span></div>
</div></div>''')
    a('''<div class="g-grid g-grid--2" style="margin-top:16px">
<div class="ls-card"><h4 class="ls-h3">Menu rules</h4><ul class="g-list">
<li>Opens below its trigger, lined up with the trigger’s edge: the left edge for buttons, the right edge for ··· and anything at the right of a row or page. Flips up near the bottom of the screen.</li>
<li>Row actions: a 32px ghost ··· button in the last column. View first, edit next, destructive last after a divider, in red, and it opens a confirm.</li>
<li>Status change: the badge itself is the trigger, with a small chevron. The current status is ticked.</li>
<li>Filters and sorts are menus, not native selects, so they can show a count and a tick. A filter menu stays open while you tick; anything else closes on choice.</li>
<li>Up to about 8 items. Group with an 11px uppercase label and dividers. Over 10 options, use a combobox.</li>
<li>Items are one line. Sentence case, a verb first for actions: “Remove member”.</li>
</ul></div>
<div class="ls-card"><h4 class="ls-h3">Keyboard</h4><dl class="g-keys"><dt><kbd>Enter</kbd> <kbd>Space</kbd></dt><dd>Open the menu, or choose the item</dd><dt><kbd>↓</kbd> <kbd>↑</kbd></dt><dd>Open from the trigger; move between items</dd><dt><kbd>Home</kbd> <kbd>End</kbd></dt><dd>First or last item</dd><dt><kbd>Escape</kbd></dt><dd>Close and return to the trigger. In a modal, closes the menu only</dd><dt><kbd>Tab</kbd></dt><dd>Close and move on</dd></dl></div></div>''')

    a(f'''<h3 class="g-sub">Select, combobox and the website mega menu</h3><p class="g-note">A form field with up to about 10 fixed options is a styled native select: it works with every keyboard, screen reader and phone. Longer lists (markets, people, operators) are a combobox you can type into. The website’s top navigation uses a full-width mega menu; it is shown working on the <a href="../proof/home.html">home proof</a>.</p>
<div class="g-stage"><div class="g-grid g-grid--3">
<div class="ls-field"><label for="gs-1">Agreement type</label><select class="ls-select" id="gs-1"><option>Dedicated, external</option><option>Traditional lease</option><option>Managed</option></select><span class="ls-hint">Native select, styled</span></div>
<div class="ls-field"><label for="gs-2">Market</label><div class="ls-combobox">{combobox_input("gs-2", "Search markets")}{icon("search")}{market_list("gs-2l")}</div><span class="ls-hint">Type to filter; arrows and Enter choose</span></div>
<div class="ls-field"><label>Mega menu</label><a class="ls-btn ls-btn--secondary" href="../proof/home.html">Open the home proof {icon("chevron", 16)}</a><span class="ls-hint">Website only. Click to open, columns with a description line</span></div>
</div></div>''')

    # ---------------------------------------------------------------- toasts, popovers, tooltips
    a(f'''<h3 class="g-sub">Toasts, popovers and tooltips</h3><p class="g-note">Small overlays with fixed timings, so the products feel the same.</p>
<div class="g-stage"><div class="g-row" style="align-items:flex-start">
<button class="ls-btn ls-btn--secondary" type="button" data-toast="Changes saved">Success toast</button>
<button class="ls-btn ls-btn--secondary" type="button" data-toast="Jordan Lee removed" data-toast-action="Undo">With Undo</button>
<button class="ls-btn ls-btn--secondary" type="button" data-toast="Invoice could not be sent" data-toast-type="danger" data-toast-detail="The operator’s email bounced. Check the address and try again.">Error toast</button>
<span class="ls-menu-anchor"><button class="ls-btn ls-btn--secondary" type="button" data-popover="gp-1" aria-expanded="false">{icon("info")}Market rate</button>
<div class="ls-popover" id="gp-1" hidden><h4>Chicago, IL market rate</h4><p class="ls-small" style="margin:0 0 10px">Median dedicated desk, last 90 days, from 214 LiquidSpace listings.</p><dl class="ls-kv ls-kv--tight"><dt>Median</dt><dd>$612 / seat</dd><dt>This license</dt><dd>$700 / seat</dd><dt>Difference</dt><dd>+14%</dd></dl></div></span>
<button class="ls-btn ls-btn--ghost ls-btn--icon" type="button" aria-label="Export" data-tooltip="Export">{icon("download")}</button>
<button class="ls-btn ls-btn--ghost ls-btn--icon" type="button" aria-label="Duplicate" data-tooltip="Duplicate">{icon("copy")}</button>
</div></div>
<div class="ls-table-wrap" style="margin-top:16px"><table class="ls-table"><thead><tr><th>Overlay</th><th>Where</th><th>Timing</th><th>Rules</th></tr></thead><tbody>
<tr><td><strong>Toast</strong></td><td>Bottom right, 24px in. Full width on phones</td><td>Success 4s, info 6s, with Undo 8s. Errors and warnings stay until dismissed. Pauses on hover</td><td>Up to 3 at once. One short sentence, past tense: “Changes saved”. Errors say what to do next</td></tr>
<tr><td><strong>Popover</strong></td><td>Below its trigger, 8px gap, 320px wide</td><td>Opens on click. Closes on outside click or Escape</td><td>Detail or one small setting. Nothing that needs a Save</td></tr>
<tr><td><strong>Tooltip</strong></td><td>Above, or below near the top</td><td>400ms on hover, at once on focus; the next one shows at once</td><td>Text only, up to 240px. Every icon-only button has one. Never the only place for key information</td></tr>
<tr><td><strong>Inline message</strong></td><td>In the modal or page, where it applies</td><td>Stays until fixed</td><td>Use for errors in forms, not toasts</td></tr>
</tbody></table></div>''')

    # ---------------------------------------------------------------- what changes
    a('''<h3 class="g-sub">What changes from today</h3><p class="g-note">From a read of Transaction Manager and the v3 and v4 guides. Transaction Manager’s Requirement Details modal is the closest to this standard.</p>
<div class="ls-table-wrap"><table class="ls-table"><thead><tr><th>Today</th><th>v5.2</th></tr></thead><tbody>
<tr><td>Modal corners 12, 16 and 24px</td><td>16px everywhere</td></tr>
<tr><td>Modal titles from 18 to 28px, 600 and 700</td><td>18/600; 20/600 for large and record modals</td></tr>
<tr><td>Footer order varies: some put the main button first or on the left</td><td>Right aligned, Cancel then the main action last</td></tr>
<tr><td>Five different close buttons, some modals ignore Escape</td><td>One 32px ghost X; Escape always closes</td></tr>
<tr><td>Hand-built overlays without focus handling</td><td>Native dialog for every modal and side sheet</td></tr>
<tr><td>Destructive items in four reds, or not red; sometimes second in the list</td><td>Status danger red, last, after a divider, then a confirm</td></tr>
<tr><td>Browser confirm box, or no confirm at all, before removing</td><td>A small confirm modal, or an Undo toast</td></tr>
<tr><td>Validation shown in toasts</td><td>Errors under the field; toasts only for results</td></tr>
<tr><td>Menu items 13 or 14px, widths 120 to 296px, no keyboard support</td><td>One menu panel, full keyboard support</td></tr>
<tr><td>Segmented tabs in some modals, underline tabs in others</td><td>Underline tabs in modals; segmented controls only for switching a view</td></tr>
<tr><td>Modal widths set per screen, some capped at 512px by mistake</td><td>Four sizes: 480, 640, 960 and record</td></tr>
</tbody></table></div>''')
    a('</section>')

    # ---------------------------------------------------------------- tables and density
    a('''<section class="g-sec ls-compact" id="tables">
  <p class="ls-eyebrow">Patterns</p>
  <h2 class="ls-h2">Tables and density</h2>
  <p class="g-lead">Tables are scanned, not read. Keep every cell to one line and every module the height of its content.</p>
  <div class="g-grid g-grid--2">
<div class="ls-card"><h4 class="ls-h3">Tables</h4><ul class="g-list">
<li>One line per cell. Nothing wraps: not names, markets or addresses.</li>
<li>If a detail matters, give it its own column. If it doesn’t fit, it goes in Details (a side sheet or record modal), not under the name.</li>
<li>Shorten labels before adding width: “Dedicated, external”, not “Dedicated (External License)”; “Rolling”, not “Month to month”.</li>
<li>Text left; numbers, money and dates-as-durations right, with the header aligned the same way.</li>
<li>Long free text truncates with an ellipsis (<code>is-truncate</code>) and shows in full in Details.</li>
<li>The whole row opens Details. A chevron or ··· in the last column says so.</li>
<li>Compact tables: 12px between columns, 16px at the edges, 44px rows.</li>
</ul></div>
<div class="ls-card"><h4 class="ls-h3">Density</h4><ul class="g-list">
<li>A card is as tall as its content. Never stretch a short card to match a tall neighbour; pair cards with similar amounts of content instead.</li>
<li>No gap over 24px at the bottom of a card. If there is one, add the figures that explain the headline (the split, the comparison, the trend) or make the card smaller.</li>
<li>A headline number always has a second line: what it is compared with, or what changed.</li>
<li>Charts fill the width of their card. Make them shorter rather than narrower.</li>
<li>Side-by-side cards share a row only when both are about the same height; otherwise stack them or give one the full width.</li>
</ul></div></div>
<h3 class="g-sub">Example</h3>
<div class="ls-table-wrap"><table class="ls-table"><thead><tr><th>Location</th><th>Type</th><th>Operator</th><th class="is-num">Spend / yr</th><th>Ends</th><th class="is-num">Left</th><th><span class="g-sr">Details</span></th></tr></thead><tbody>
<tr><td><strong>Seattle, WA</strong></td><td>Dedicated, external</td><td>Industrious</td><td class="is-num">$264.0K</td><td>Apr 30, 2027</td><td class="is-num" style="color:var(--ls-status-warning-text)">5 mo</td><td><button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm" type="button" aria-label="Details for Seattle" data-modal-open="dm-sheet">''' + icon("chevron", 16) + '''</button></td></tr>
<tr><td><strong>Boston, MA</strong></td><td>Dedicated, external</td><td>Industrious</td><td class="is-num">$238.8K</td><td>Dec 31, 2026</td><td class="is-num" style="color:var(--ls-status-danger-text)">1 mo</td><td><button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm" type="button" aria-label="Details for Boston" data-modal-open="dm-sheet">''' + icon("chevron", 16) + '''</button></td></tr>
<tr><td><strong>Denver, CO</strong> <span class="ls-meta">· 6 venues</span></td><td>On demand</td><td>—</td><td class="is-num">$96.8K</td><td>—</td><td class="is-num">—</td><td><button class="ls-btn ls-btn--ghost ls-btn--icon ls-btn--sm" type="button" aria-label="Details for Denver" data-modal-open="dm-sheet">''' + icon("chevron", 16) + '''</button></td></tr>
</tbody></table></div>
</section>''')
    return A


MARKETS = [("Atlanta, GA", "214 spaces"), ("Austin, TX", "188 spaces"), ("Boston, MA", "240 spaces"), ("Chicago, IL", "312 spaces"), ("Dallas, TX", "201 spaces"),
           ("Denver, CO", "156 spaces"), ("London, UK", "402 spaces"), ("Los Angeles, CA", "355 spaces"), ("Miami, FL", "139 spaces"), ("New York, NY", "611 spaces"),
           ("San Francisco, CA", "290 spaces"), ("Seattle, WA", "174 spaces"), ("Sydney, NSW", "128 spaces"), ("Toronto, ON", "166 spaces")]


def combobox_input(fid, ph):
    return (f'<input class="ls-input" id="{fid}" role="combobox" aria-autocomplete="list" aria-expanded="false" '
            f'aria-controls="{fid}l" autocomplete="off" placeholder="{ph}">')


def market_list(lid):
    return (f'<ul role="listbox" id="{lid}" hidden>' +
            "".join(f'<li role="option" id="{lid}-{i}" aria-selected="false" data-value="{m}">{m}<small>{n}</small></li>' for i, (m, n) in enumerate(MARKETS)) +
            '</ul>')
