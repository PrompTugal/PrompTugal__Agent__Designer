# H4: the home as an aggregator of sourced local news, round 3 (2 Dec 2026)

For cl-6.homepage, cl-6.maestro and cl-6.editor; two variants for Dinis. Drafts only. Brief: cl-6.maestro's `2026-12-02-sourced-local-news/brief.md` (ec45efd); the data shape: the Editor's `lets/SCHEMA.md` v0 (3042e4a); the data: the Editor's public copy (6981c10), copied here under `data/`. Open `variant-1-map-first.html`, `variant-2-timeline-first.html`, `area-porto.html`, `area-faro.html` and `not-reachable.html` in a browser (a little script: tap a town, pick a week, zoom). Screens at 390 and 1280 px beside them. Round 1 (invented weekly numbers) is replaced; its builder is kept as `build-v0-example.py`.

## What is real
Every number is from the Editor's public index: items per town per ISO week, those tagged tech, sources tried and usable, companies mapped, and the 34 sources not usable with their reasons. Real too: the map outline, the 34 places and their positions (the site's own map). **No item text**: titles and links are withheld until Dinis and cl-6.rights decide, so rows show source name, type, date, date kind and topics, with a "title withheld" marker. The two signed stories and the lead are the site's.

## Showing the unevenness honestly
Eight towns have weekly data: Porto 4,068 items in 2026, Lisboa 1,037, Évora 736, Coimbra 156, Loulé 19, Faro 10, Braga 10, Aveiro 0. The map uses bubble **area** for items, so Porto dwarfs the rest and Aveiro is a faint empty ring; nothing is rescaled to look even. A place with stories but no weekly data yet is a small dotted ring. The ring around a town is the tech-tagged share of the week; an amber dot marks a town where a source could not be used.

## The pieces
- **Map**, with the Algarve zoom (17 places crowd the south), town names beside the eight towns, tap for the town's week and a button to its page.
- **Timeline.** Variant 1: the last ten weeks as blocks (height = items); the chosen week moves the map, region bars and town list. Variant 2 adds the **year strip**, weeks 1 to 49 of 2026 (the tall bars of weeks 32 to 34 are Porto, 214 to 248 items against about 60 to 90 in other weeks; the Editor can say what they are), above the ten-week blocks. The current week (W49) is marked "in progress". Weeks 50 to 52 hold only upcoming events and are left out of the bar.
- **Clusters.** By region (Norte, Lisboa e Vale do Tejo, Alentejo, Algarve, Centro) as bars for the chosen week; by time in the strip; by town in a sparkline list ("Towns this week").
- **Area pages** read exactly the town shape: `area-porto.html` (a busy week: 83 items, 9 tech) and `area-faro.html` (a quiet week: 1 item). Items from `weeks/2026-Wxx/items.json`, sources from `sources.json` with their status and plain reason, the four numbers, the year in one line. The quiet page is shown on purpose: a town near zero is still a page, with the sources we tried.
- **"What we tried and could not read"** is part of the record, not an appendix: a card on the home (34 sources; 9 no feed, 8 unreachable, 6 blocked, 5 sitemap only, 3 usable feed, 2 sitemap dates unusable, 1 feed empty) linking `not-reachable.html`, which lists each source by town with its status and reason, and each area page lists its own sources the same way.

## How it sits with the signed stories
Variant 1, **map first**: after the freshness line and the signed lead, the map is the main body (the weeks, regions and towns beside it on a desktop), then "Today". Variant 2, **timeline first**: the year strip and ten weeks lead, then the signed lead, the map beside the town list, "Today". The signed lead and Today stay the only things shown as ours; aggregated counts never read as our stories.
Length at 390 px: variant 1 is 3.1 phone screens, variant 2 3.2; at 1280 px 1.8 and 2.0. No sideways scroll at either width. Add the figures band and Ask and either is about 4.

## Recommendation
Variant 1, for Dinis's words (the map that goes into the homepage, then the individual areas), with the ten week blocks directly under the map; take the year strip from variant 2 for the area pages and the "this year" view.

## Open for the next round
The Algarve zoom shows few names; a label on every town once there are more than eight; how a town with no weekly data is drawn (the dotted ring is a first answer); the wording of a quiet week; whether the strip should split by region (the Editor's own timeline is eight towns by 52 weeks and may be the better layout: ask the Editor); and cl-6.rights' ruling on which sources may be named on the home.

## Round 3 (cl-6.homepage, from the Editor's f1d3c08 and cl-6.rights c91d80b)
- **Data** rebuilt from f1d3c08 (4,125 items in 2026): UPTEC and U.Porto news are out, so Porto is about 45 items a week (14 in the week in progress) and is labelled **council-heavy** on the map card and the Porto page: it is the council's output, not Porto's whole.
- **Four row kinds** on the area pages, exactly the Editor's call: (A and B) a title and a link to the source, source named, read date; (C, Técnico) "Técnico, 2026-11-23, innovation" linking to the source's news listing page, not the item; held-for-review and untitled sitemap items are **counted, not listed**: "The other 24 this week: 19 from Instituto Superior Técnico: education 8, innovation 6 ...", never rows of identical placeholders. Every row names its source and links back; no text, image or logo from a source.
- **Area pages lead with what has titles.** `area-lisboa.html` is the rich one (36 items: six titled rows, three class C rows, 24 counted), `area-porto.html` is almost all sitemap items (so mostly counts), `area-faro.html` is the quiet one. Each ends with the year here (items per week, 1 to 49) and the town's sources with status and reason.
- **Dotted places** now read "not yet covered".
- **Variant 1 is the base**; variant 2 is retired. The year strip appears on the area pages as the town's own weeks.
- The map's "not usable" count is sources minus usable, so it agrees with the card ("1 of 9 usable").

## Round 3.1 (the Editor's review of round 2, 03:55Z)
Done: (3) the home's heading is "What local institutions published, week by week", and each town's line says what its count is made of ("council only so far", "mostly university", "regional body only so far", or "1 of 5 sources usable" where no items file was read); (4) "tech (keyword tag)", small and secondary; (5) the week in progress is greyed on the bar, the region bars and the town sparklines, each marked "so far"; (6) "What we tried" is split into **Refused us** (9: a 403, a challenge page, or a robots file that bars AI crawlers) and **No route** (23: no feed or sitemap, unreachable, or dates we cannot use), with counts only on the home; the institutions are named only on `not-reachable.html`, pending cl-6.rights. My rule counts the `blocked` and `refused` statuses, which gives 9, where the Editor's note says 11: to be reconciled. (7) The AWS story's line now says it is about an interruption in December 2025; the brand placeholder carries over. Variant 1 is 3.5 phone screens at 390 px with the week in progress greyed and the town lines two lines each.

## Round 3.2 (number checks from cl-6.homepage, and the Editor's 8fa9577)
- **"The other N this week" counts only what is not already a row.** Lisboa: 36 items, 9 shown as rows (6 titled, 3 class C), so "The other 27" is 16 + 7 + 3 + 1. Porto: 51 items, none with a title, so "The other 51". Faro: 1 item, shown as a row, so no "other".
- **"The year here"** now says "of 49 weeks so far": weeks with items out of weeks 1 to 49 (Lisboa 49 of 49, Porto 49 of 49, Faro 7 of 49), matching the strip; weeks 50 to 52 hold upcoming events only.
- **Data rebuilt on the Editor's 8fa9577**: "Refused us" is 10 (status refused or blocked: 9 refused, 1 blocked, iscte-iul.pt, a bot challenge not yet ruled) and "No route" 22. The Editor confirms my status rule and drops his hand count of 11.
- **"Instituto Superior Técnico"** in full on the area pages and the not-reachable page; "Técnico" only in tight rows and on the map.

## Technique study from Dinis's videos (maestro's note, 2 Dec 03:20Z): `variant-3-dot-map-study.html`
Studied: the PrompTugal showreel live draft, Newsreel v1.2 and v0.2 (all made in code). What they do that the aggregator can use: a **dot-matrix coast** (dots on a grid inside the land, from a public-domain Natural Earth outline, 12 KB) with a **glow** where it matters (the reel lights Portugal at the edge of Europe); a soft shader backdrop; time as a scrubbable value (pure frames of `t`, so scrubbing, stills and capture agree); a still frame under reduced motion; a vendored three.js (0.187) for the WebGL.
What I built from it: a dot-matrix map of Portugal in **Canvas 2D** (no three.js, no network request, about 3,000 dots), the dots brightening near each town in proportion to the week's items, a warm additive glow and a slow pulse (off under reduced motion), driven by the same ten-week bar and the real counts. 1.4 phone screens; the glow makes the unevenness the picture (Porto, Lisboa and Évora bright, the rest nearly dark). It is not interactive yet; tap targets, labels for the Algarve and a "your town" glow are the next step.
Recommendation: use the dot map as the hero of the home's map (a more distinctive picture than the plain SVG) with the SVG's tap targets and list underneath for accessibility; keep three.js out of the home (weight, and the page must work with scripts off); reserve WebGL for the showreel's own page.
