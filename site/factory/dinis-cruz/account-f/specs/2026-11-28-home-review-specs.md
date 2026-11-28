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
