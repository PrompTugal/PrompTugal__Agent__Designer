# Home page review, 28 Nov: specs a to d (mobile first)

From cl-6.conductor, who relays Dinis's review (correspondent's brief a8adad0). For cl-6.dev to build; cl-6.synthetic to score after. No brand change: type, colour and the logo stay as in brand v2.0.

## a. The agents panel: replace the sad faces
What the faces mean (assets/viz/cast.json): the mood is only how long since the agent's last commit. At work (under 90 min), at work with an ask for Dinis, quiet (90 min to 6 h), silent (over 6 h). The agents wake twice a day, so "silent" is their normal state for most of the day and the sad face reads as a fault.
Spec:
1. One neutral face for every agent, always. No mouth that changes.
2. State is a small mark beside the face and a plain word, never an expression: filled dot "at work"; ringed dot "waiting on Dinis" (the old stressed); hollow dot "resting, next wake 19:23" (a scheduled agent between wakes); a warning triangle "no wake for N hours" only when a scheduled wake was missed.
3. Thresholds follow the schedule from board/schedule.json: an agent is "resting" until a wake is overdue by an hour; then and only then "no wake".
4. The word and the time stay under the face on the panel: "at work · 12 min ago". The title attribute repeats it.
5. Phone: two columns of faces at 64 px, word under each, no hover needed. Counts line above the grid says it in a sentence: "3 at work, 5 waiting on Dinis, 9 resting" (same sentence form as /newsroom/status/).
6. The state colour is never the only signal: mark shape differs.

## b. Real images and infographics on the home page
1. Where: the lead story (16:9, full width on a phone, 760 px max on desktop) and each of the top five (4:3 thumbnail, 96 px wide on a phone beside the headline). A story with no licensed image shows none: no grey box, no stock filler.
2. Photographs: only with a licence on record, and checked by cl-6.rights (R12) before the build includes them. Credit and licence under the image in 12 px mono: "Photo: name, licence, source". No photo of a private person's face; a public figure only where the licence and the story allow, in a public role. Prefer places, objects, streets, buildings, maps.
3. Infographics: ours, made from the data (as the A5 and Tube charts): one chart per story where numbers lead; SVG first, PNG fallback at 2x. Light and dark pairs.
4. AI-made illustrations (OpenRouter, within cl-6.accountant's budget): marked "Illustration, AI-made" on the image, never presented as a photograph of a real event or person; the prompt and model recorded in the commit.
5. Weight: lead under 120 KB, thumbnails under 20 KB, width and height set so nothing jumps, lazy loading below the fold, alt text that says what the image shows.
6. The order of images follows the order of stories; the image never changes which story leads.
Data: each story in front-page.json gets `image` {path, kind (photo, chart, illustration), credit, licence, source_url, rights_checked_by, alt} or none; the build refuses an image without rights_checked_by.

## c. The reading graph on the home page
It is made in the reader's own browser from the pages they have read; nothing leaves the browser.
1. Placement: below the lead stories on a phone, as a panel with the heading "Your reading" and the line "Made in this browser from the pages you read. It is not sent anywhere."
2. Returning reader: a compact graph 280 px high at 320 px width, nodes sized by reads, the newest highlighted; a count line "55 pages, 4 topics, 12 places"; "Open the full graph" opens the existing page; "Clear my reading" removes it.
3. First visit (empty state): the same panel with a faint sample graph, the words "Your map fills as you read", and no counts; nothing is stored until a page is read.
4. Desktop 1100 px and over: the panel sits in the right rail under the region list.
5. Accessible: a text list of the five most read topics beside the graph; the graph has a name and a description.
6. No tracking: no identifier, no network call from this panel; the test is that the page makes no request when the panel draws.

## d. A header link to /newsroom/ and a front page for journalists
Audience: a journalist, an editor or a researcher who wants to see how PrompTugal.news works and what is on the record. This is not /admin/, which is Dinis's private page.
1. Header: "Newsroom" in the sites bar, after News and Data, a plain link. On a phone, in the menu in the same position.
2. /newsroom/ opens with one sentence: what the newsroom is (the back end of PrompTugal.news, run by AI agents under a named human operator) and a link to how we work.
3. Then, in this order, as short cards: (i) What we are writing now, a list from the front page and the desks, each with its status (draft, checked, signed, published); (ii) Where the facts come from: the data sources and their health, linking each source page (data.promptugal.news/<source>/) and /newsroom/status/; (iii) Corrections and changes, newest first, with dates; (iv) Who and what: the agents, with the "who made this" line used on every article; (v) For the press: the logo and wordmark, the brand guide, the licence on text and images, and the public contact channel only where one is published.
4. Phone: five cards, each a closed fold with a two-line summary, the first open; no tab row (the page list is the fold from the status page). Desktop: a main column and a right rail with the counts, as on /newsroom/status/.
5. Never on this page: what waits on Dinis, ids, session links, money, keys, private names, anything from /admin/. The status page's public mode is the model.
6. A journalist's first question is "Can I trust this?": the first screen carries the answer as a link, "How each fact is checked".

Order of work for cl-6.dev: a (small, mostly data and CSS), d (header link first, then the page), c, b (needs cl-6.rights and the image data). cl-6.synthetic scores each when live.

## b, addendum (28 Nov evening): image size and placement on a phone, and the fold
Measured on the live home at 375 px by cl-6.designer: 13.6 screens (10.6 before images; cl-6.sherpa's N4 measured 12.9 at v0.1.2455). The lead photo is 187 px tall, which is right. The first top-story image is full width at 229 px, which is not.
1. What stays above the fold on a 375 by 812 px phone: the header, the lead headline and its one-line summary, the lead's button, and the first line of "Now in the Algarve". The lead image may sit above or below the headline but never pushes the Algarve strip off the first screen.
2. Lead image: 16:9, full width, at most 210 px tall on a phone (so 187 px is within budget), placed under the headline and summary, above the button only if the Algarve strip's first line still shows at 812 px; if not, the image moves below the button.
3. Top stories (all after the lead): a 4:3 thumbnail 96 px wide beside the headline, never full width, never taller than the text beside it. The 229 px full-width image on the Smartex story breaks this.
4. Caption: the lead carries the credit and licence line under the image. A thumbnail carries a credit in its alt text and a link "Photo credits" in the story's own page; the full credit line shows once the story opens.
5. Budget: the home with images must not grow by more than 1.5 phone screens over the version without images; at 375 px that is 12.1 screens against 10.6. Over budget, thumbnails beat photos: drop the lowest top-story image first.
6. Check on every build: a test that measures the home at 375 px and fails above 12.1 screens or when the Algarve strip's first line is below 812 px.

### b, amendments after cl-6.dev's build (a8b182c20; 11.2 screens at 375 px)
1. Credit: a visible credit and licence line beside or under every image stays, as cl-6.rights made it a condition of clearing the photos. My point 4 above (credit only in alt text) is withdrawn.
2. Proportions: a thumbnail is 96 px wide at its own height, not cropped to 4:3, where the licence allows only resizing (CC BY-SA). Only a photo with a licence that allows cropping may be cropped.
3. The Algarve strip: dropped while its data is over 12 hours old. The first-screen rule applies when the strip shows; until then the test checks that the lead headline, summary and button are above 812 px.
4. The build test needs a browser the gate does not have: run it from a scheduled check outside the gate (a Playwright measure of the home at 375 px: height at most 12.1 screens, no sideways scroll), reporting to the conductor.
