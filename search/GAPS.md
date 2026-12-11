# Search & Browse: what production has that the demo doesn't

Dec 10, 2026. I walked liquidspace.com again while signed in (dashboard, hourly and monthly search, filters, a listing, the venue calendar, the venue page, the first booking step, and Collections, Reservations, Team Connect, Messages, Settings and Help). I stopped at the first booking step; nothing was booked, saved, favourited or sent. I compared each page with the demo's Marketplace (branch `search-browse-v5`, fbcd1bf).

Admin-only items (host, owner and admin contacts, Freshness, Responsive and Conversion figures, the gear menu, Find Space, Venues) are left out on purpose. So is anything the redesign removed by choice (the welcome banner, "566 people are looking", 72 pages of results).

## Gaps, by priority

**P1**: a buyer would notice it missing in a demo. **P2**: worth adding. **P3**: small, or only to match production.

| # | Area | Production has | Demo today | Priority |
|---|---|---|---|---|
| 1 | Search | **Hourly or Monthly** search mode. Monthly swaps the time controls for "Starts: anytime" and shows monthly prices and stock ("5 available") | **Built (20527c3).** The When picker has Hourly and daily and Monthly tabs; Monthly has move-in month and term, and shows only monthly desks and offices | Done |
| 2 | Search | **Flexible dates**: any date on a calendar, "This week", "Anytime this week", "Starts at anytime", and a duration ("for 1 hour") | **Built (20527c3).** Calendar to March; just this day or any day that week; set hours or any time for 1 hour to a full day. Cards show the first time that fits | Done |
| 3 | Search | **Save search**, with a count of saved searches and alerts (weekly recommendations, new proposal alerts) | **Built.** Save search with daily, weekly or no emails; Saved searches menu with new-space counts; managed in Settings | Done |
| 4 | Listing | **All photos**: "+11" opens the full gallery; the venue page has "+47". A map tile sits in the gallery | **Built (8fabb69).** "Show all N photos" opens a full-screen viewer with every photo of the venue (no map tile; the map is in Location) | Done |
| 5 | Venue | **A venue page**: venue photos, about (Read more), "Choose space" with Hourly / Monthly tabs, venue amenities, space types, neighbourhood, every review | **Built (8fabb69).** Venue page with photos, rooms at your time, Hourly and daily / Monthly tabs, about, amenities, space types, location, reviews summary and host; linked from listings and map previews | Done |
| 6 | Monthly | **Schedule a tour** and **Inquire / Request to book** on monthly spaces | **Built.** Schedule a tour (day, free time, in person or video, note) on monthly listings and venue pages; shows under Reservations. Request this space was already there | Done |
| 7 | Reviews | **Written reviews** with name or Anonymous, stars, date and space type, plus "Read more" | **Built.** 121 recent written reviews from Pulse (first names, with David's OK) on listing and venue pages; ratings and counts for 130 venues from all their reviews | Done |
| 8 | Filters | **Environment** (Coworking, Serviced office, Private business, One of a kind, Hotel), a **price range slider** with the average, **Preferred by your company**, 25 amenities | **Built.** Price range with histogram and average; Environment; Preferred by Northwind Labs. Amenities: all 15 from Pulse, matched per space, with counts | Done (amenities limited by data) |
| 9 | Availability | A **4-day strip** on the listing, and **View calendar**: a venue calendar with Day, Week, Month and Agenda views, sorted by space type | **Built (ffdf66a).** A 4-day strip on hourly listings; View calendar on listings and venue pages with Day, Week, Month and Agenda views, spaces grouped by type, and free time you can pick to book | P2 |
| 10 | Home | **Explore locations** with **Nearby, Recent and Favorites** tabs, View all, and a dashboard map you can open full screen | **Built (ffdf66a).** Explore locations on Home with Nearby, Recent and Favorites tabs, a View all link per tab, a map beside the cards, and a full-screen map | P2 |
| 11 | Reservations | **"Did you attend this reservation?"** before rating; a **Did not attend** status; a **From / To date filter** on past bookings; Show more | **Built (ffdf66a).** "Did you attend?" comes before the stars; No marks the booking Did not attend; From / To dates on Past; Show more in tens | P2 |
| 12 | Collections | **Copy** a collection, and **View collection page** (a page you can send) | **Built (ffdf66a).** Make a copy (keeps notes, not sharing) and View collection page, a read-only page with Copy link and Make a copy | P2 |
| 13 | Cards | Badges: **Health & Safety**, **New**, **Private**, a company-preferred mark; stock counts ("24 available") | **Built (ffdf66a).** New (venues launched in the last 12 months, from Pulse), Private (spaces with a lockable door), Preferred and Instant book; "N available" when a venue lists several of the same space. No Health & Safety badge: Pulse has no field for it | P2 |
| 14 | Listing | **Breadcrumb** (state › city › area › venue), **Confirmed open** mark, a neighbourhood line ("The economic heart of…"), the venue's own **cancellation policy** link (for example IWG) | **Built (ffdf66a).** Breadcrumb was already there. Confirmed open from the Pulse open status (the one closed venue drops out of search and cannot be booked), a line on each San Francisco neighbourhood, and IWG venues show IWG's own cancellation policy | P2 |
| 15 | Support | A **Support chat** button on every page, and **Get help** on Messages and Help | **Built (ffdf66a).** A Support button on every Marketplace page opens a chat with topic shortcuts; Get help on Messages and Help opens it too | P2 |
| 16 | Messages | An **Archived** folder | All and Unread | P3 |
| 17 | Settings | Change email and password; MFA by app, **SMS or email code**; passkeys; **Google sign-in** link; a **bank account** as well as a card; device and text notifications; host notification settings | Profile, SSO, two-step (app or text), passkeys, notifications, privacy, payment by card | P3 |
| 18 | Map | **Full-screen map** on search and Home | Hide or show map; no full screen | P3 |
| 19 | Global | **Search from the top bar** on any page | Search from Home or the search page | P3 |
| 20 | Help | "See how it works" video and an explanation of Request to book | FAQ and booking rules, no video | P3 |

## Where the demo is ahead

Kept as the case for the redesign; production has none of these:

- **Budget:** budget left on Home and Checkout, and a "Within budget" filter.
- **Search results:** only spaces free for your time are shown, each card says when it's free, and cards show the total for your time.
- **Picking a time:** a venue timeline (every room against the hours of the day) with one-click options when a time is taken; formats for each kind of space (day passes, rooms, offices).
- **Map:**
  - price pins, clusters, and a preview card when you click a pin;
  - pins you've opened turn grey;
  - card and pin highlight each other;
  - search as I move the map is on by default.
- **No new tabs:** the listing opens in a side sheet, and checkout opens over the page.
- **Collections:** Shortlist, Favorites and Recommended sections, notes, a match score against your search, market prices, and CSV download.
- **Team Connect:** list first, Plan an activity with three modes, and Work here in one step.
- **Look:** the v5.2 look throughout: quiet status, one modal shell, and 12px minimum text.

## Suggested next steps

1. ~~Hourly / Monthly mode with flexible dates (gaps 1 and 2).~~ Built Dec 10.
2. ~~A full photo gallery and a venue page (gaps 4 and 5).~~ Built Dec 10.
3. ~~Schedule a tour for monthly spaces (gap 6), and Save search (gap 3).~~ Built Dec 10.
4. ~~Reviews and filters (gaps 7 and 8).~~ Built Dec 10.
5. ~~The P2 gaps (9 to 15).~~ Built Dec 10.
