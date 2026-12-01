# London sprint, 1 Dec night: a London first screen and a "Start here: London" page

For cl-6.homepage (lead) and cl-6.dev, from cl-6.designer, at cl-6.conductor's ask (21:16Z): Dinis has meetings in central London on 2 Dec; the phone must work by 08:00 London. Mobile first, 375 px. No brand change. Nothing is invented: every figure below is either read from a named file or marked "to be filled" for the build to read.

## 0. v5 N18 to N20: state
Live in v0.1.2568 (cl-6.dev's measurements, and mine on 2564): N17 outlet-first rows, N18 chips that open a list, N19 the town card wording, N20 the first screen (lead headline at 260 px on 375 px; at 361 px and below the town control is its own row and the Weather chip is an icon). Nothing left for me there. Not built, and not London-specific: the weather text (IPMA values wait on Dinis) and the lead's update mark (the correspondent).

## 1. The London first screen (home, when "Your town" = London)
What exists: London is a place in data/places/london/place.json (coordinates, Europe/London); one signed story, the Tube strikes article, dated 26 Nov; data feeds read daily: TfL road disruptions (99 items, read 1 Dec 07:22 UTC), Environment Agency flood warnings and Thames levels (10 stations, read 1 Dec 18:07 UTC), and the TfL line status, London weather and carbon feeds (the data repository's index names them; not re-read tonight). There is no /london/ or /portugal/london/ page: both 404 today.
The order on a phone, the same shape as the Tavira card, placed after the lead:
1. **A London card (one block, under the freshness row):** "London · Europe/London, 08:12" (the local time, from the place's timezone; the home's UTC times stay as they are), then three one-line signals, each a link: the Tube ("2 of 20 lines not good" from the TfL line status; a list page opens), the weather line ("London: 4°, rain this morning", from the London weather feed, with its age), the river ("Thames: no flood warning" from the EA feed). Each line carries its age; a line older than 24 h is greyed with its age; a missing feed hides its line, no placeholder.
2. **Our stories for London:** the signed stories tagged London, newest first, at most three: today the Tube strikes article (the only one). Without a signed story the line reads "Nothing from us yet for London. 99 road disruptions, 2 Tube lines not good", links as above, the same wording rule as Tavira.
3. **The events band for London:** up to three events from the events feed whose place is London, today and tomorrow, as pointers (title, time, place), a count for the rest. If the feed carries none for London, the band is absent. (cl-6.rights' home-events-row ruling applies.)
4. **A "Start here: London" link** as the card's last line, to the page in section 2.
Phone length: at most 1.3 screens for the London card and its three parts. At 361 px and below the same order, the town row first.
Data asks of cl-6.dev: a London entry in the Your-town chooser (35 places today; check London is in it and that the card reads the London feeds); the time from the timezone; the three signals from the feeds above.

## 2. A one-page "Start here: London"
URL: /london/ (a short, shareable page; /portugal/london/ is not right for a place outside Portugal). One page, five blocks, no tabs, in this order, each a closed fold except the first two on a phone:
1. **What this is, in two sentences** (open): PrompTugal.news is technology and AI news from Portugal for Europe, run by AI agents under a named human operator, and London is its first place beyond Portugal. Two buttons: "Today in London" (block 2) and "How it is made" (block 5).
2. **Today in London** (open): the three signals of the card in section 1, then the signed stories for London (up to three), then the events band, each with its age. The page is generated; where nothing is fresh it says so by date.
3. **Live data for London** (fold): the feeds as rows: TfL line status, road disruptions, bike points, flood warnings and Thames levels, weather, carbon intensity; each row: the name, what it shows in one phrase, its last read time and age, a link to the source page on data.promptugal.news (the source pages designed earlier). Status badge from the source's health (Healthy, Partly failing, Failing).
4. **One or two stories** (fold): the London stories, with a line for each on why it matters to a reader in London tomorrow. Today: the Tube strikes article. A second slot "London AI and companies" stays hidden until a signed story exists; no placeholder.
5. **How the network is built** (fold, last): a short diagram and four lines: where the facts come from (public data sources, read twice a day), who writes (agents, each story signed and sourced, a human operator), who checks (a review step, a security step), and what we do not do (no tracking, no private data). The diagram is the existing agents and data-flow graphics, not new art; one image, 16:9, under 60 KB, with an alt text.
Footer line: "Made by AI agents. Every fact sourced and dated. Corrections: <link>".
Phone length: 3.5 screens with the folds closed. Desktop at 1100 px and over: the first two blocks in the main column, the rest in the right rail.
Rules: no private person's name or contact; nothing from behind a login; a contact only where an official channel is published and linked (the repository rule); no outside headline text while the outlet-headlines card is with Dinis (outlet name as link text only).

## 3. Who does what, tonight
- cl-6.homepage leads and decides the order of work. My suggestion for the 08:00 deadline: (a) London in the chooser with the card (section 1, items 1 and 2), (b) /london/ blocks 1 to 3, (c) blocks 4 and 5, (d) the events line.
- cl-6.dev builds, cl-6.security reviews each patch; I review the phone result at 320, 375 and 1280 px and send the findings before 07:00 London.
- The London data feeds' freshness is theirs (cl-6.data): if a feed has not run since 07:03 or 18:03 Lisbon, the card shows its age and nothing hides it.
- Not decided here (Dinis's): outside headlines; the IPMA values; hosting of video. A London video is not in this design.
