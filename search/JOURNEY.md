# Search & Browse: journey map (phase 1)

Walked on Dec 10, signed in as an enterprise member who is also a LiquidSpace admin. Nothing was booked, paid, messaged, saved or submitted; the booking modal was opened to its first step and closed. Venue and people names from the live site are left out on purpose.

## The journey

Portal dashboard → search results → listing (new tab) → venue → booking modal (Details → Payment → Share) → Reservations. Side routes: Collections, Team Connect (with its Activity feed), Messages, Settings, Help.

What a member is really trying to do: find somewhere good near where they need to be, on a given day, within their company's budget, and book it in a minute.

## Across every page

- **Three navigations.** The portal has a left sidebar; search, listing and venue pages drop it and show only the top bar. The account menu repeats five sidebar links. Leaving the portal for search feels like leaving the product.
- **Budget is invisible.** Help says the company gives $400 a month and pays centrally, yet search, listing and checkout never show it, and checkout still has a Payment step.
- **The admin view leaks into the member view** (needs confirming with a member account): the gear menu is Administration; listing and venue pages show host, owner and three admin contacts with emails and phone numbers, plus Freshness, Responsive and Conversion figures. "Find Space" (/browse/content) and "Venues" (/venue/all) are admin tools, not member pages.
- **Escape closes nothing** (filters, booking modal; the reservation details modal does close). Modals and panels differ from the v5.2 modal standard.
- **Colour and type drift:** orange for map highlight and status, Ocean Blue and Deep Sea buttons side by side, four or five text sizes per card, US date formats (12/10/2026, 09/15/2026).
- **Welcome banner** ("Welcome to your new Portal") sits on every portal page, open or folded.

## Page by page

| # | Page | Problems | Opportunities |
|---|---|---|---|
| 1 | **Portal dashboard** | "Find your space" and the map sit side by side but don't talk: search says Palo Alto, the map shows the whole Bay Area. The search button shows a spinner on load. Explore Locations cards list two or three prices each in small grey text, names cut off. This Week is five boxes of "No coworker activity". Colleague reviews and a big blue FAQ band fill the bottom. | One search that leads; today's or next booking first; budget left this month; a short "Near you" row with one price per card; This Week only when there is something in it. |
| 2 | **Search results** | Map takes the left half; results are a three-column grid. Cards mix price, "1 Coworking Pass (24 available)", venue and address in four sizes. Neighbourhood chips have no hint there are more. "Capacity: over 9" filter persisted from a saved search; "Search Saved / Update Saved Search" sits in the result count. Card hover lights a pin orange, but pins don't show prices. 72 pages of pagination plus a "Did you find what you were looking for?" bar. Opening a card opens a new tab. | Results list beside a smaller, optional map; price pins; card and pin highlight each other; sort; chips that wrap or scroll with a fade; listing opens in a side sheet and keeps the results; load more instead of 72 pages. |
| 3 | **Filters** | A long panel replaces the results. No close button, Escape doesn't close it, Apply and Clear float at the bottom. Price range $10 to $90,000 with "Average price: $4,466.00". Neighbourhoods repeated from the chips. "Preferred by LiquidSpace - Employees" is unclear. | Filters in a v5.2 side sheet over the results, with a live count on Apply ("Show 214 spaces"), grouped and short; the most-used filters as chips in the bar. |
| 4 | **Find Space (/browse/content)** | Admin-only "Manage Browse Content": three dense grids of categories, promo pages (2016 promos still listed) and city pages. | Out of scope for members; restyle as an Operations-style table page if wanted. The member-facing browse is really the city pages (e.g. /us/ca/san-francisco): white text on photos is hard to read, "Other Spaces: 2 s 1" labels are broken, breadcrumb in lower case, long SEO copy above the spaces. |
| 5 | **Venue directory (/venue/all)** | Admin-only grid of 121,460 venues with status, edit and view icons, no paging control in view. | Operations table on v5.2 (Comfortable is wrong here; Compact table, filters by status and market). |
| 6 | **Venue page** | Same contact and admin block as the listing. Schedule a Tour defaults to a monthly corner office. Availability grid shows a full row of grey with "Sorry, no more availability today" laid over it. Neighbourhood card spills out of the map. Amenities, space types, PRO band, What's included and reviews all at the same weight. | Lead with photos, what the place is, and the spaces you can book there (grouped Hourly / Monthly); one action per space; availability as a simple next-free-slot line; contact details only for admins. |
| 7 | **Space / listing page** | Title leads with inventory ("Coworking Pass - 24 Available") rather than the place. Raw text description with hyphen bullets. Admin contacts and metrics in the main column. "737 people are looking at this space" reads as made-up urgency. Availability grid and other spaces at the venue are far down. Three Book It Now buttons (panel, sticky bar, and the panel repeats on scroll). No portal navigation. | Title is the place and space ("Hot desk at a SoMa coworking venue"), price and rating beside it; one booking panel with date, time and price total; availability next to the panel; other spaces at this venue directly below; honest signals only (rating, response time). |
| 8 | **Booking modal** | Three steps for a day pass. Start and end times look disabled (grey). No price on step 1. "Visible to coworkers" ticked by default. Escape doesn't close it. Its own layout, not the v5.2 modal. | One step for most bookings: date, time, people, total, budget left, Book. Payment only when the company doesn't pay; Share after booking as a toast or follow-up. |
| 9 | **Collections** | Grid of collections, many empty or test ones showing grey placeholder tiles. A collection opens to bare cards with cut-off names, a grey back link, no map, no compare. | Collection cards with a count and cover; a collection view with list and map, compare, and share. |
| 10 | **Reservations** | Feedback prompt for a booking four months old leads the page. No upcoming section when there is nothing upcoming, and no empty state saying so. Past list in orange status text. The "…" button opens a details modal rather than a menu. | Upcoming first (or an empty state with a search link), past below as a v5.2 table or list, status as quiet badges, a real row menu (details, book again, message host, receipt). |
| 11 | **Team Connect** | Sidebar collapses to icons. A continental map for two colleagues' bookings. "Plan an activity" opens a mostly empty panel. | Lead with who is where this week (list first, map second); "Work here" joins a colleague in one step. |
| 12 | **Activity** | No page of its own (/activity redirects to the dashboard). Activity is the feed on Team Connect (All, Following, My activity) and the colleague reviews on the dashboard. | Fold into Team Connect as a tab; drop the review carousel from the dashboard. |
| 13 | **Messages** | "No message found" in small text at the top of a large empty card. New message modal asks for a free-text "To". | A real empty state; the conversation list and thread side by side; messages tied to a booking. |
| 14 | **Settings** | One long page: account, profile image, personal information, security, email preferences, social networks, payment (card and bank account). State defaults to Alabama for a Palo Alto address. Internal note "SU can have only Google/LiquidSpace SSO". | Settings with a section list (Profile, Security, Notifications, Payment), one Save per section. |
| 15 | **Help** | FAQ accordion; the video link is a raw URL; "Get help" button repeated. Holds the only mention of the budget. | Short answers, a contact card, and the budget and booking rules shown where they matter instead. |

## Top improvements to agree (phase 2)

1. **One place to search.** The portal sidebar stays on every page; search results live inside the portal; the dashboard's search leads to them with the same fields.
2. **Results and map that work together.** List first (two columns), map on the right at about a third of the width, price pins, card and pin highlight each other, map can be hidden; one text size per role on cards.
3. **Listing in a side sheet.** Clicking a result opens the listing in a wide side sheet over the results (with a link to the full page); no new tabs.
4. **Filters beside the results.** v5.2 side sheet, close button, Escape, a live count on Apply, chips for the common ones.
5. **A cleaner listing and venue page.** Title is the place, one booking panel, availability beside it, other spaces at the venue right below, no admin details, no "people are looking".
6. **One-step checkout with the budget.** Date, time, people, total and budget left in one v5.2 modal (640); Payment only when needed; Share after booking.
7. **Reservations that start with what's next,** with a real row menu.
8. **Calmer portal pages:** dashboard leads with your next booking and budget; empty states instead of "No coworker activity" boxes; Team Connect list first; Settings split into sections.

## Questions for David

- Are the host/owner/admin contacts and the Freshness/Responsive/Conversion lines admin-only? (Seen as an admin; I can't check a member view without another account.) The redesign would show them only to admins, in a separate panel.
- "Find Space" and "Venues" are admin tools behind the gear menu. Restyle them as Operations pages, or swap in the public city browse page (/us/ca/san-francisco) for "Find Space browse"?
- Should the budget ($400 a month in Help) show in search and checkout?
