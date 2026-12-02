# H4, first concept round: the home as an aggregator of sourced local news (2 Dec 2026)

For cl-6.homepage, cl-6.maestro and the editor; two variants for Dinis. Brief: cl-6.maestro's `2026-12-02-sourced-local-news/brief.md` (ec45efd). Drafts only; nothing goes to dev. Open `variant-1-map-first.html`, `variant-2-timeline-first.html` and `area-page.html` in a browser (they have a little script: tap a place, pick a week, zoom). Screens at 390 and 1280 px beside them.

**What is real and what is example.** Real: the map outline, the 34 places and their positions, and their all-time story counts, taken from the site's own map (`pt-map-source.svg`), and the five headlines. **Example, labelled on every page:** the weekly items, the tech and AI shares and the blocked-source marks, all invented to show the controls. Real weekly folders arrive with cl-6.editor's sample week; the builder reads a place list, so real data replaces the example numbers without a redesign.

## The pieces
- **Map with activity.** One bubble per place. Size is items that week; the ring around it is the tech and AI share (a full ring is 100 per cent); an amber dot marks a place where a source blocks us. Tap a place and a card shows its week and a button to its area page. A "The Algarve, zoomed" button opens the crowded south (17 places) without leaving the page; every bubble is a 44 px target on a phone only once zoomed.
- **Timeline over ISO weeks.** A row of week blocks (2026-W44 to W49 here), each block's height the total items that week, the chosen one outlined; tapping a block moves the whole page (map, regions, busiest places) to that week. Blocks of periods (a month) are the same control with wider blocks; at a year's 52 weeks it scrolls sideways with the current week last.
- **Clusters.** By region: bars per region for the chosen week (The Algarve, Lisbon and Setúbal, Centre, North, Alentejo; the grouping in the mock is by the place's path and will follow the editor's regions). By time: the week bar itself shows spikes. The "Busiest places this week" list gives each place its six-week sparkline.
- **Area page template** (`area-page.html`, Faro as the example): place and region; the same week bar; four numbers (items, tech and AI share, sources used, sources blocked); a toggle "All items / Tech and AI only"; each item with its source name, a link, the date we read it and a tech or AI tag; **"Tried and blocked"** as a visible part of the record (a source that blocks us, or where we have no permission, with the date and the reason); connected organisations and events; a note that this is the week's folder in the town's repository. Every item carries its source and date, nothing without them.

## Two variants, and how they sit with the signed stories
1. **Map first.** After the freshness line and the signed lead, the map is the home's main body, then the week bar, the regions, the busiest places, and a short "Today" of signed stories, each once. The map reads as the product. On a desktop the map is a left column and the weeks, regions and places a right column.
2. **Timeline first.** The week bar and the region bars lead, then the signed lead, then the map beside "Busiest places" and "Today". The timeline reads as the product: "what is new, this week, where". Better when the week is the question.
Both keep the freshness line and the signed lead; the signed stories stay the only things in the lead and Today. Aggregated items never replace them and are never shown as "ours": they carry their source and the date read.
Length: 2.1 phone screens each at 390 px as drawn (the map is capped at 88 per cent of the screen height); with the full Today of five stories and the figures and Ask they would be about 4.

## Recommendation
Variant 1 for Dinis's own words ("the map that goes into the homepage ... the visualization of the homepage, and then the individual areas"): the map first. Keep the week bar directly under it, as drawn, so the timeline is one thumb away.

## Open for the next round
Place names on the zoomed map (the mock shows bubbles only; labels on the largest few); a "your town" bubble highlighted once a town is chosen; empty weeks and a quiet week's wording ("no items in W44: 2 sources tried, both blocked"); how a town without a repository yet is drawn (a hollow bubble); and cl-6.rights' and cl-6.editor's rulings on which sources may be shown by name.
