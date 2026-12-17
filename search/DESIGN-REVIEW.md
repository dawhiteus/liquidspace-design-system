# Search & Browse: design review

Dec 17, 2026. A designer's pass over every Marketplace page in the sales demo (Transaction Manager `main`, 2e439a3) at 1440 and 375: Home, Search, the listing sheet and page, the venue page, checkout, Collections, Reservations, Team Connect, Messages, Settings and Help.

The pages follow v5.2: tokens, type, buttons and colours are right. They still look dated because of how the pages are put together, not because of the parts. The same eight habits show up on almost every page, so fixing them once lifts the whole experience. The page notes below list what is specific to each page.

## Why it looks dated

1. **It lives inside the Operations app.** Every page sits beside a sidebar with 21 admin links (Teams, Payments, License Tracker, Portfolio Compiler and so on). A member booking a desk sees back-office software. The guide gives Search & Browse a light header.
   *Change:* a light top bar for the Marketplace: logo, Search, Collections, Reservations, Messages, and an avatar menu with Settings, Help and a switch back to Operations. Content gets the full width.

2. **Boxes inside boxes.** Home stacks five bordered white cards on a grey page; Settings, Help and Messages do the same. Current consumer products put content straight on a white page and separate sections with space and headings. Cards are kept for things you pick, like spaces.
   *Change:* white page; sections without frames; cards only for spaces, collections and bookings.

3. **Search is a form, not a search bar.** Labels above three boxed fields and a square button. On a phone the form fills the first 420px before a single result.
   *Change:* one rounded search bar with three parts (Where, When, Who) and a round search button. On a phone it collapses to a one-line summary ("San Francisco · Fri, Dec 11 · 1") that opens a full-screen sheet.

4. **The photos do too little.** Photos are the product, but they're kept small: the card images are short, the listing gallery is modest, and slow photos show as blank white boxes for several seconds.
   *Change:* larger, image-led cards (3:2, 12px radius, no border); a taller listing gallery; a soft tinted placeholder that fades to the photo.

5. **Too many controls for one choice.** The listing has three date pickers for the same thing (day cards, day chips and the booking panel), then duration chips, then a grid. Search has 10 filter pills in two groups. Cards carry up to three badges over the photo.
   *Change:* one date and time control, in the booking panel. Keep the room grid as the visual. On search, show space type plus Filters, with the rest inside Filters. At most one badge on a photo ("Instant book"); the rest go in the text line.

6. **The map looks old.** The beige Esri street tiles are busy and compete with the price pins.
   *Change:* Esri's light grey canvas (also free, same attribution), white price pins with a soft shadow, and the selected pin in Deep Sea.

7. **Small grey text everywhere.** Most supporting text is 12–13px grey. The guide's comfortable density is 16px body for Search & Browse.
   *Change:* 16px body, 14px meta, and fewer meta lines. If a line doesn't help someone choose, drop it.

8. **The Support pill covers content.** It sits over Join buttons, cards and the map.
   *Change:* Help moves into the top bar's avatar menu. On phones a small icon button stays, clear of content.

## Page by page

**Home**
- A greeting band with the new search bar as the hero, on white.
- Next booking as one line with a photo, not a framed card.
- The budget becomes a slim meter in the header area, not a full card.
- Explore locations: wider image-led cards in a row of four, map behind a "Show map" toggle rather than a fixed third column.
- Your team this week: avatars and places in a horizontal row of cards, not a table with outlined Join buttons on every line.

**Search**
- The new search bar in the top bar; space-type tabs and one Filters button below it.
- Results: three columns of image-led cards beside the map (today two), less text per card: name, area, price, rating, one availability line.
- "Save search", "Saved searches" and Sort share one quiet row above the results, right-aligned.
- Phone: summary bar, results first, a floating "Map" button (already there).

**Listing sheet and page**
- Gallery: one large photo and four small ones, full width, about 480px tall.
- Title block: name, venue as a link, one line with rating, capacity and type. Badges as text, not pills.
- Booking panel: the only place to pick date, time and people; it stays in view as you scroll.
- Rooms at this venue: keep the room grid, drop the day cards and chips above it (the booking panel drives it).
- Amenities with icons in two columns; reviews as cards with a larger star figure; host as a small profile row.

**Venue page**
- The main photo is empty until it loads; give it the tinted placeholder.
- Same gallery as the listing; the price card becomes a sticky "From $45 / day · See 8 spaces" panel.
- Spaces as image cards first, then the room grid behind a "Compare times" link.

**Checkout**
- The strongest screen. Keep the two-panel layout.
- Small fixes: lighter field borders, and the "$369 over your December budget" line needs the warning treatment (today it reads as a normal line under a yellow bar).

**Collections and a collection**
- Collection tiles: one photo mosaic that fills the tile with rounded corners, the name in larger type, the sharing avatars under it.
- A collection: big image cards with notes underneath, not a table.

**Reservations**
- The next booking as a wide card with its photo; past bookings as a quiet list grouped by month.
- The date block ("TUE 15 DEC") reads like a calendar app from 2012; use the photo plus a date line instead.

**Team Connect**
- Already the most modern layout. Change the basemap with the others, and give the activity list more space between people.

**Messages**
- Drop the outer frame; full-height two-pane layout with the conversation list on white.
- Message bubbles: Ocean for yours, light grey for theirs; the date under each pair, not each message.

**Settings and Help**
- Settings: left section list, form on white without the card; save bar fixed at the bottom when something changes.
- Help: search as a large field at the top, topics as a grid of tiles, "Talk to a person" as a single row at the end.

## Order of work

1. The shell (top bar, white page, Support into the menu) and the search bar. These change every page at once.
2. Cards and photos (card design, placeholder and fade, badges) and the map.
3. Home, Search, listing and venue.
4. Reservations, Collections, Messages, Settings, Help.

Each step lands on a branch for review before it goes to `main`.
