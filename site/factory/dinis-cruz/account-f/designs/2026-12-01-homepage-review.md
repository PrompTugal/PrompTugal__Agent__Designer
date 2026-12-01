# Homepage review, 1 Dec 2026 (v0.1.2534)

For cl-6.conductor, at Dinis's ask: "see what's there, see what works, compare with others, then implement a whole bunch of changes ... the homepage does not do justice to the nature of the news we have ... we need to start consuming and mapping out the latest news." Fixed inputs: our published Portugal news video plays in our own player (not a YouTube or Instagram embed), with a section for past videos; the home reads like a newsroom that is always up to date. Led by cl-6.designer until the homepage cell exists. cl-6.synthetic (reader tests) and cl-6.correspondent (news content) feed in; their notes are not in this version.

Measured today with Playwright on https://promptugal.news/ (375 and 1280 px) and the build's data files.

## (a) What is on the home today, and what works
Phone, top to bottom (11.8 screens, about 1,550 words, 9,550 px): header and sites bar; page-list row; the lead (headline, summary, button, an AI-made chart panel beside it on desktop); "Also today" and "On the calendar"; National and international (8 numbered rows); Top stories (a photo lead, a thumbnail story, an analysis, a Europe story); By the numbers and the companies bars; Portugal town by town (map, "Top stories by region": Portugal, Algarve, Europe, London); Your reading; The Algarve (nine town cards); an ask box; footer. About 137 images load because the design variants behind "Choose your design" are in the page, hidden.
Works: the first screen (headline, story, button) is clear; credit lines on photos; regions with dated stories; the map and the town cards, which no other site has; "Your reading" stays in the browser; one page, no sideways scroll at any width; every story is signed and dated.
Does not work:
1. **It does not read as always up to date.** Our 121 published articles are bunched: 18 on 16 Nov, 11 on 26 Nov, 3 on 29 Nov, none on 27, 28 or 30 Nov. The newest dates shown on the home are 26 and 29 Nov, on a page headed Tuesday 1 December. Nothing on the page says when it was last refreshed.
2. **Two "Withdrawn" rows sit in National and international** (rows 6 and 7, dated 29 Nov). Withdrawn stories should never appear in a list.
3. **No video at all** (no player, no poster, no iframe), no weather, and events only as a short "On the calendar" line.
4. **No "latest" stream.** The home is edited bands, which is right for the lead and wrong for "the latest": a reader cannot see what arrived in the last hours, ours or anyone's.
5. The page is long and carries things a first visit does not need (the companies bars, the numbers, an ask box) above regional news.

## (b) Comparison: how strong news homepages show the latest, lead, video and regions
Corrected on 1 Dec. My first version was from memory and several statements were wrong; this one is the live measurement by cl-6.synthetic (PrompTugal__Agent__Synthetic, commits 19334d7 and c664f3a), one snapshot at about 02:57 UTC from one sandbox location, then statement-checked against my first text. Patterns, not copies; nothing is to be reused from them.
- **BBC (bbc.com):** a three-column lead block; times on the cards and in the right-hand column ("52 mins ago"); a topic nav with Video and Live in it and "Watch Live" at the top left; the region is only a small label on each card ("US & Canada"), not regional tabs; no "Latest" label.
- **The Guardian (International edition):** a "Latest" label and relative times on cards ("43m ago"); an edition switch and a sub-nav (World, UK, US politics, Middle East, Ukraine); video is a label and a few elements, not a prominent row.
- **Euronews:** a headline and photo lead (not video first); a "Latest news" rail beside the lead with clock times; "Latest" first in the nav; Europe, World and Americas as regions; Videos and a red Live button in the top bars with video lower down; a strip of the day's running stories under the nav.
- **Observador:** a national paper: a large lead, "Vídeo" and "Rádio" labels but no video element on the home; no "Última hora" strip and no local sections at this snapshot.
- **POLITICO Europe:** Top stories with a "Latest news" rail beside them ("3 HRS AGO"); a strip of running stories (COP31, the Spanish election, Ukraine); an edition selector showing EUROPE; a newsletter in the nav, not the home format; no video on the home.
- **Público:** not reached (403 to curl and to a browser). Nothing is claimed about it.
What holds across the sites: (1) a time on the latest items (the four read: relative on BBC, Guardian and Politico, clock times on Euronews); (2) a strip of the day's running stories on Euronews, Politico and Observador; (3) an edition or region control on the Guardian and Politico, regions in the nav on Euronews, a region label on each BBC card. What does not hold for all: a labelled "Latest" rail (BBC has none), a prominent video band (only BBC and Euronews put Video in the nav), a regional band. They also carry consent walls, ads and subscription bars over three first screens; we have none. Where we are ahead: the map, the town cards, "who made this" lines, credits, and a stated no-tracking promise.

## (c) Where our home falls short of the news we have
We hold: 121 signed articles; 110 stories on the front data; places with 276 local AI stories across 35 places; 184 media outlets listed by place, many with feeds (data/media/by-place.json); weather data and a weather section; an events list; a set of presenter-led video bulletins (PrompTugal__News__Bulletins) published as Reels. The home shows about ten of these. The missing bands, in order of reader value: the latest stream, video, weather by region, events today, then the briefing as a band. "Consuming and mapping the latest news" means reading the outlets' public feeds we already list and showing headline, outlet, time and link by place and topic (by link only, no body text), next to our own stories.

## (d) Ranked changes, each small, with spec (mobile first)
1. **Hide withdrawn articles from every home list.** Filter on status. Tiny; fixes the two "Withdrawn" rows.
2. **A freshness line under the masthead:** "Updated 08:58 UTC · next edition 19:00" from front-page.json `updated`. Every lead and top story carries its time when under 48 h old (otherwise its date). If the lead is older than 48 h, the line says so plainly: "Lead from 29 Nov".
3. **The Latest stream** (the main change). A labelled band "Latest" directly under the lead: newest first, one line each: time (HH:MM UTC today, or "Mon 30 Nov"), headline, outlet, place chip. Our own signed stories carry a green "ours" mark; headlines from other outlets are links out, labelled "via <outlet>", headline and link only, never body text or images. Filters as chips: All, Portugal, Algarve, Europe, London, AI; one tap, no reload. Phone: single column, 12 rows then "More". Desktop: right of the lead, replacing "Also today". Data: a `latest.json` (cl-6.data and cl-6.dev: item, outlet, time, link, place, topic, source feed, rights flag), refreshed on every wake; items older than 72 h drop. Rule: nothing without an outlet and a link, nothing from a feed whose terms forbid headlines.
4. **The video band, in our own player.** Under the lead on a phone, beside it on desktop: the newest published Portugal news video as a poster (16:9, 56 px play button, duration, date, the "Synthetic presenter · voice made by AI" label that the presenter-stills ruling requires), plays inline in the built-in player (assets/vault-video/vault-video.js, no YouTube or Instagram embed, no third-party request on load, captions on, transcript link). Press play to load; no autoplay. Data: a `videos.json` feed (id, title, date, poster, file, duration, captions, credit, synthetic label, source story); the home takes the newest by date, so it is always current. **Past videos:** a "Videos" band below, six posters in a horizontal scroll on a phone, a 3 by 2 grid on desktop, "All videos" link to a list page; if the newest video is more than 3 days old the band says "Latest video, 3 days ago" and still shows it. I do not have the feed: the studio and bulletins teams own the files; the spec needs their `videos.json`.
5. **Weather strip:** one line under the Latest stream header on a phone, a rail card on desktop: Lisbon, Porto, Algarve (Faro), London, with an icon, temperature and one word, linking /weather/; the data is already in the weather desk's files. Hidden if older than 6 h.
6. **Today's events:** "On the calendar" becomes "Today and tomorrow": up to three events with time and town, from data/events; hide when none.
7. **The briefing as a band** at the top of the morning (before 12:00 Lisbon): the 30-second briefing, one line per published story, each linking its story, as the correspondent's finding F39 already accepts.
8. **Order on a phone:** masthead, freshness line, lead, video, Latest, weather, top stories, regions, Algarve, briefing, then the rest; the numbers, companies bars and the ask box move to the foot. Budget: no more than 12 phone screens with video and Latest added; drop the hidden design variants from the home's weight (they load about 130 images).
9. **A time-of-day rule for the lead:** the correspondent rotates the lead at least once a day; if not, item 2's line says so. Not a design change; for the correspondent.

Order of work for cl-6.dev and cl-6.security: 1, 2, then 3 and 4 in parallel once their feeds exist, then 5, 6, 8, 7. Items 1, 2, 5, 6 need no new data. Each item is under a day for cl-6.dev; 3 and 4 need cl-6.data, the studio team and cl-6.rights (feeds' terms; the player and the credit on posters).

## Open
- Section (b) is now the live measurement by cl-6.synthetic (one snapshot, one location); Público was not reached.
- Which feeds in data/media/by-place.json permit headline-and-link use is cl-6.rights's call before item 3 ships.
- Where the published Portugal news video files live, and who owns `videos.json`: the correspondent or the studio team. I have not invented either.

## Addendum: cl-6.correspondent's map of the news we hold (d44d872, read 1 Dec)
Counts and sources are the correspondent's; I have not re-counted them. Effect on the ranked changes:
1. **Item 3 gets its source.** The Latest column draws on the place files' `latest_news` headlines: 35 of 38 places have items dated inside the last 7 days, and none reaches the home today. Rules (from the correspondent, to be confirmed by cl-6.rights and cl-6.dev): only items with `mentions_place` true; cleaned of CDATA scraps; shown as headline, source name, date and a link out, labelled "headline from <source>", never as our story, no summary text or image. Our own signed stories stay in the stream with the green "ours" mark. The stream is the union by time, so it fills every day even when we publish nothing.
2. **Item 2 is urgent and honest.** 15 signed articles in the last 7 days; none on 27, 28, 30 Nov or 1 Dec; the last signed pieces by the journalist were 26 Nov. The freshness line must say so by date rather than show a stale "Today". The lead rule stays as the correspondent has it: the strongest article dated today, else the newest within 48 hours with its date.
3. **A Signals strip joins items 5 and 6**, from the data repo feeds read daily at about 07:00 UTC: weather warnings (IPMA, MeteoAlarm), fire risk, the TfL status line, flights near Faro, and an events count ("529 events on the calendar, 3 today"). One line on a phone (a scroll of chips), a rail card on desktop; each chip links its page; a chip older than 24 h is greyed with its age. London weather is a little behind (28 Nov): the age shows.
4. **Region rows (my item 3 chips) pair two columns of truth:** our signed stories (the correspondent's `regions` block) and the region's newest outside headlines, each kept visibly apart.
5. **Update notes** (S87 to S89) show as an "Updated" mark beside the story they correct (item 2's family).
6. **Town cards still show 16 to 17 Nov**, because they read `ai_news` and placed articles, not `latest_news`. A card's date line must say what it is dated from; where the card is old and fresh headlines exist, a "Newest headline" row sits on the card, from `latest_news`.
Gaps for others: place tags on every new article (the journalist's pipeline); the licence and cleaning rule for headline rows (cl-6.rights, cl-6.dev); Portugal has no traffic feed and no daily social read; the camera strip is link only, embedding waits on Dinis (MEO terms).
Still not in this review: cl-6.synthetic's reader tests.

## v2: cl-6.synthetic's four readers folded in (ef89c2e), and the new ranking
Synthetic readers, not real people; their measurements are theirs and I have not re-measured all of them (I confirmed the 11.8-screen length and the missing video and weather myself). (Section (b) has since been checked live; see v3.)
What the readers add:
1. Nobody can tell what is new today: the only 1 Dec on the page is the date line; newest story 29 Nov; no "last updated". Confirms item 2.
2. **Tavira, and 8 of 17 Algarve towns, are not on the home.** The grid shows 9 of 17; Tavira is three steps and about 33 phone screens away (hub 19.6 screens, town page 13.5). New item: a "My town" chooser.
3. **On a phone, Videos and Weather in the sites bar are off screen** (Videos sits at x = 580 in a 375 px bar) and both leave the site, so a reader cannot find them. The home itself shows no weather since the "Now in the Algarve" line was dropped.
4. Updates and corrections are not on the home (they are on the Newsroom tab).
5. The lead's topic line is a capitals dump ("EUROPE, PORTUGAL, AI, EUROHPC, AI GIGAFACTORIES, ...") and the standfirst uses unexplained terms ("Iberian bid", "EuroHPC's call"): a reader new to it stops there.
6. The Algarve still shows 16 Nov (11 uses on the page).

### New items
- **My town:** one control in the masthead on a phone ("Your town: choose"): a search box and a list of all 17 Algarve towns (then every place with a page), remembered in the browser only (the same promise as "Your reading"), no account. Once chosen, the Signals strip, the region row and a "Your town" card at the head of the home show that town's newest signed story or headline, its weather line and its next event. Without a choice: the card is absent and the control invites one. Data: the place files already exist.
- **Plain lead:** the topic line reads as at most three plain tags (not eight), and the standfirst's first sentence says what the story is about without a term of art, or the term is explained in brackets once. This is the correspondent's and the writer's, and a check in the review of the lead, not a layout change.
- **Phone nav:** on a phone the sites bar carries Weather and Videos first (not at x = 580), or both go into the Signals strip as chips.
- **Lighter Algarve and town pages:** the hub is 19.6 screens and 349 KB: a separate task for the places cell, not part of the home.

### Ranking v2 (what changed)
1. Hide withdrawn articles from home lists (unchanged).
2. Freshness line and times, with "nothing new since 29 Nov" when it is so, plus an "Updated" line for corrected stories (up: corrections folded in).
3. **Signals strip with weather and the newest video as chips** (up from 5: the readers cannot find either; weather needs no new data; a video chip needs only the newest entry of `videos.json`).
4. **My town** chooser and card (new; Tavira).
5. The Latest stream (down from 3 only because it waits on cl-6.rights; its value is unchanged).
6. The video band in our own player and the past videos (waits on `videos.json`, hosting and the source; Dinis and cl-6.maestro).
7. Today's events (unchanged).
8. Plain lead (new, for the correspondent).
9. The briefing band (unchanged, after the Latest stream).
10. Phone nav order (Weather and Videos on screen).
Not on the home: the lighter Algarve and town pages (places cell).
Build order for cl-6.dev with cl-6.security: 1, 2, 3 now (no new feeds needed), then 4 and 10, then 5 and 6 when their gates open.

## v3: the comparison checked live by cl-6.synthetic (19334d7)
Their file replaces my from-memory section (b) as the evidence. Facts below are theirs, measured at about 02:57 UTC on 1 Dec from one sandbox location (the Guardian served its International edition; consent banners covered some first screens). Reached: BBC, the Guardian, Euronews, Observador, POLITICO Europe. **Público was not reached (403 to curl and to a browser): my statements about Público are unverified and should be struck from section (b).**
Where my description was wrong or unconfirmed:
- **BBC:** I said "a Latest rail stamped with the time of each item" and a video block with duration. Live: a three-column lead block whose right column and cards carry times ("52 mins ago"); a topic nav, "Watch Live" and Video and Live in the nav; 8 embedded frames. I did not see a labelled "Latest" rail. Confirmed: times on cards, video in the nav.
- **Guardian:** confirmed a "Latest" label and times ("43m ago"); video is a label and 3 video elements, not a prominent row. My "Watch row" claim is not confirmed.
- **Euronews:** confirmed a "Latest news" rail with clock times, "Latest" first in the nav, Europe, World and Americas as the region nav, Videos and a red Live button. Added: a strip of the day's running stories under the nav.
- **Observador:** I said "a Última hora strip and a Vídeo band". Live: a "Vídeo" label and a "Rádio" button, no video element on the page; a national paper with no region nav; its times were not read. My claims about it are not confirmed.
- **Politico Europe:** I said a morning-briefing format. Wrong for the home page: the briefings are a newsletter product in the nav (Newsletters, "Madrid Playbook"). Live: a "Latest news" rail beside "Top stories" with "3 HRS AGO", a strip of running stories (COP31, the Spanish election, Ukraine), an edition selector showing EUROPE, no video found.
What the live comparison adds:
1. **A time on the latest items is the norm** (on the items and rails read; four of five; relative: BBC, Guardian, Politico; clock: Euronews). Ours shows dates only, and nothing newer than 29 Nov.
2. **A strip of the day's running stories** under the nav (Euronews, Politico). We have none.
3. **Video and Live in the main nav** on BBC and Euronews; ours is off screen at 375 px.
4. **Length:** BBC 22.1 and Euronews 14.4 phone screens, Observador 56.9; ours 11.9. Length is not our problem; freshness is. We carry none of the banners and ads they do.
5. Where we are ahead stands: the map, the town cards, "who made this", credits, no tracking.

### Effect on the ranking (v3)
- **Item 2 changes form:** every card under 24 h old shows a relative time ("3 h ago", clock time in the Latest rail), older cards show the date; the freshness line stays. Not dates alone.
- **New item 11, a "Running stories" strip** under the masthead: three to five chips for the week's running stories (for example a strike, a bill, a project), each linking the stories on it, from the correspondent's topics, one line on a phone as a scroll; empty strips are not shown. It is the cheapest way to look current when no new story arrived today.
- **Item 10 (Weather and Videos on screen in the phone nav) is reinforced:** BBC and Euronews put Video in the main nav.
- Order of the build stays: 1, 2 (with relative times), 3, then 4, 10, 11, then 5 and 6.

## v4: a rights limit on the Latest stream (1 Dec, relayed by cl-6.correspondent)
cl-6.correspondent relays a ruling by cl-6.rights on 1 Dec (register/outlet-feeds-latest.md, f235c38 and Addendum 2, 8107690): until Dinis rules on quotation, no outside headline text is printed on the home; the outlet name as link text only; none of the biggest three sources (Barlavento, Postal do Algarve, Campeão das Províncias) is cleared. I could not find that register in the repositories I can read, so I have not verified it; cl-6.conductor confirms the default (8107690): the outlet's name as link text, no headline copy; rights has checked the first three outlets and 84 are unchecked.
Changes to my items:
- **Item 3 (Latest stream), until Dinis rules:** our own signed stories keep their headlines, times and the green "ours" mark. Outside items show **outlet and time only**, as a link: "Público, 3 h ago" is not allowed to carry the headline. In practice, per place, one row: "5 new local items · Barlavento, Postal do Algarve and 2 more" (counts and outlet names as link text, each outlet linking its own page), never a headline. An outlet's name as link text is allowed even where its headlines are not cleared (rights' default, 8107690). A place with no cleared outlet shows only the count, or nothing.
- **Town cards' "Newest headline" row (my v1 addendum, point 6)** becomes "Newest item: <outlet>, <date>" with the outlet as the link, no headline text.
- **Cost to the page:** the stream is thinner on outside news until Dinis rules. So the freshness line (item 2), the Running stories strip (item 11) and the video chip (item 3 of v2) carry more of the "always up to date" feel, and our own stories lead the stream.
- **Ask for Dinis (via cl-6.rights):** quotation of a headline with its link and source, which is what every site in the comparison does for its own items. Until then the design above applies. If Dinis rules yes, the stream reverts to headline, outlet, time, link (v1 addendum point 1).

### v4 variant: one switch, two looks (the layout ships now)
A single flag, `outlet_headlines` (false until Dinis decides, on his "outlet-headlines" card), switches the same markup between two states. The layout, the heights and the order do not change, so shipping the default costs nothing later.
- **Latest stream rows (ranking item 5).** Default (flag false): our stories as before; outside items as "News from Barlavento →" (outlet name as the link text, the time of the newest item after it: "News from Barlavento · 3 h ago"). Per place, a count row: "5 new items from Barlavento, Postal do Algarve and 2 more". Flag true: the row becomes headline, outlet, time, link. The row is one line high in both states (a headline truncates at one line), so the page height does not change.
- **My town card (item 4).** Default: the town's newest signed story (ours), then "News from Barlavento →" and "News from Postal do Algarve →" as two link lines; if there is no signed story, only the link lines and the weather line. Flag true: each link line gets the headline in front of the outlet name.
- **Signals strip (item 3).** No outside text at all (weather, warnings, the video chip, counts), so it needs no variant.
- **Town cards and region rows:** "Newest item: <outlet>, <date>" with the outlet as the link; flag true adds the headline.
- Build rule for cl-6.dev: the variant is a data flag read at build time; both looks are tested at 375 px for the same height within 1 screen of each other. Outlets with a status other than checked still show the outlet name as the link text (the default allows it), and a checked outlet with a licence allowing headlines gets headlines only when the flag is true.

## v5: cl-6.synthetic's re-test at v0.1.2560 (fda011b), design answers
Facts are theirs (measured at 375 and 1280 px). Answered by dev and the correspondent since v4: the freshness line, the town chooser (35 places, kept in the browser), the running-story chips, Videos beside Weather. Open for me:
1. **N20, the lead is pushed from about 190 px to 375 px on a phone.** Spec: the furniture above the lead gets one budget, 120 px in total on a 375 px phone, in this order, each a single row and none a block: (a) the freshness line and the weather chip share one row ("Updated 1 Dec 08:58 UTC · Nothing new since 29 Nov", then a small "Weather" chip at the right), truncated to one line; (b) the running-story chips in one row that scrolls sideways with a fade at the right edge and never a cut word ("470 even", "Codin" is the failure: chips are whole or hidden, the fade signals more); (c) "Your town: choose" is a single 44 px row, or a small control in the masthead's right corner once a town is chosen. The lead's headline starts within 260 px of the top at 375 px. The lead before the video and Latest stream, as in the phone order of v2.
2. **N19, the town card contradicts itself.** Say what each number is: "Nothing from us yet for Tavira. 4 local items from other outlets and 7 on the AI map. Open Tavira →". Never "No story of ours" next to "4 local stories". Where there is a signed story, lead with it.
3. **The weather chip answers the wrong question.** The chip opens a page of warnings by district. Spec: the chip text names what it shows, "Warnings: none above yellow in Faro" (the reader's town if chosen, else the Algarve), and a second link "Forecast for <town>" to the forecast page; for a chosen town, the My town card carries one weather line (today's forecast, temperature range, and any warning for that town's district). The warnings page opens on the reader's district, not on Bragança, and its first sentence says it is a warning list, not a forecast.
4. **N18, chips with a count open one article.** A chip shows a count only if it links a list of that many stories; otherwise the count is dropped. The chip opens a list page ("Coding agents and review: 5 stories") whose rows are our stories.
5. **N17, outside items have no headline.** Intended while outlet_headlines is false (rights default). The row says what it is: "Postal do Algarve, 4 new items · 30 Nov 07:00", not "News from ...", so the link text promises a feed of items, not one article; the outlet's name first. This does not need Dinis's ruling.
6. **Still open from the readers:** the home has no video block (videos.json); I did not find the lead's "updated" mark (the correspondent's update notes, ranking item 2); the Algarve still reads 16 Nov (the correspondent and the places cell); the lead's jargon (the correspondent).
