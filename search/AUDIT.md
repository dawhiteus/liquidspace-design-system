# Search & Browse: design review and v5.2 audit

Dec 10, 2026. Covers the sales demo (Transaction Manager repo, branch `search-browse-v5`), every Marketplace page at 1440 and 375: Home, Search, listing sheet and page, checkout, Collections, a collection, Reservations, Team Connect, Messages, Settings, Help. Fixed in commit fbcd1bf unless marked open.

## Compliance with v5.2

| Rule in the guide | What was wrong | Now |
|---|---|---|
| Page title 32px on comfortable screens | Pages used the compact app title (26px) | `ls-page-title` on every Marketplace page |
| Quiet status by default; tinted pills only where status is the point | Confirmed, Requested, Active and On were tinted pills | A dot and a word (`ls-status`) |
| Don't put every value in a pill | Every card carried Instant book or Request to book | Only Instant book shows; request is the default |
| Filters and sorts are menus, not native selects | Sort was a native select | Menu with a tick |
| Money: unit after a slash, `$45 / hour` | `$45/hour` | `$45 / hour` everywhere |
| Nothing under 12px | Avatar initials, map credit and timeline hours at 10px | 12px |
| Semantic tokens, never raw hex | 14 raw colours and an undefined `--ls-deep-sea` | Tokens only (white excepted) |
| Corners: 4, 6, 10, 16, pill | 14px, 8px and 999px literals | Token radii |
| Selection: Sky ground, Ocean border, Ocean text | The selected day and the current room used other fills | One rule |
| Green, amber, red mean state | Amber dot for "free for part of your time" | Neutral dot; green stays for free |

Checked and already compliant: DM Sans throughout, Deep Sea headings, Ocean search action, Deep Sea booking button, one main button per view, sentence case, dates like "Fri, Dec 11", no exclamation marks, modal shells and toasts from the shared components, focus rings.

## Design changes

- Listing photos were loading at camera size (up to 6000px), so cards sat blank for seconds. Photos now ask the image server for the size shown (`?maxWidth=`), fade in, and result cards load at once.
- Collection covers fit the photos they have (1, 2 or 3) instead of leaving empty quarters.
- Card headers on Home use one link pattern: a short label and an arrow.
- The message box said "Message The"; it now names the whole team.
- Team is now Team Connect in the side nav.

## Open

- The demo sits inside the ops shell, so its side nav is the compact Operations nav. The guide gives Search & Browse a light header at comfortable density; a stand-alone member portal would use that.
- Map tiles are Esri's free street map, fine for a demo. A live product needs a paid key (Mapbox, MapTiler or Esri).
- Search dates are a fixed list (Dec 11 to 18). A real date picker would replace the select.
- Some listing names from Pulse use capitals and exclamation marks ("Solo (Unlimited) Membership!"). They are the hosts' own names, left as they are.
