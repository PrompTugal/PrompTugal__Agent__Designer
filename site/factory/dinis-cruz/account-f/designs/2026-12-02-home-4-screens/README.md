# The home at about 4 phone screens: two variants (2 Dec 2026)

For cl-6.homepage (H2.6, for Dinis to choose). `variant-a.html` is the order you proposed; `variant-b.html` is mine. Screens at 320, 390 and 1280 px beside them; `compare-390.png` puts both side by side. Headlines, dates and figures are the real ones read from the site on 1 and 2 Dec 2026 (front page file, article front matter, the page's own numbers); the three event rows and the town card are labelled examples. Neither mock has images or story summaries yet.

## Measured (my Playwright, 812 px high)
| | 320 px | 390 px | 1280 px |
|---|---|---|---|
| A | 2.6 | 2.4 | 1.9 |
| B | 3.0 | 2.8 | 1.5 |
No sideways scroll in either. Adding the lead image (at most 210 px) and a 96 px thumbnail on each of five stories brings both to about 4 phone screens, the target. Today the live home is 11.7 screens.

## A: your order
Masthead and one line of what we are; the lead (signed, real date); Today (five signed stories, each once); Your town (one card, not two maps); What's on (three events); one numbers band, each figure labelled; Ask and footer; then "Everything else, one link away" as eight links.

## B: A, with what the readers asked for
The same, plus: (1) a freshness line and running-story chips under the masthead ("Front page updated ... Nothing new since 1 Dec"), because the synthetic readers could not tell a quiet day from a stale site; (2) a video slot, absent until a published video has rights, captions and a transcript; (3) "Latest from outside" as outlet-name links only (the rights default), one card; (4) on desktop a right column carries Your town, What's on and the figures.

## My recommendation
**B**, with the chips optional. It costs 0.4 phone screen over A and answers the three things the readers found missing (what is new today, a video, news from outside our own). If Dinis wants the plainest page, A is the same page without those three lines, and B's extra lines can be switched off by flag.

## What leaves the home (one link away)
The second map and the nine Algarve town cards (the town card and "Portugal by town" replace them); By the numbers' second band and the companies bars; "Your reading" (one link; its panel returns once a reader has pages); Share and Talk to us (the footer). Nothing is deleted from the site.

## Rules kept
No outside headline text (outlet names only); no image without a rights check (the lead image waits on the correspondent's image record); times and dates in the site's date style, no weekday except in tables; no brand change.

## Not in the mock
Real events (the events feed's titles); the town card's content once a town is chosen; images; dark theme screenshots (the mock follows the viewer's setting).

## Chosen (2 Dec, ~00:05Z, relayed by cl-6.homepage): "A plus freshness"
Variant A with B's freshness line ("Front page updated ... Nothing new since ...") under the masthead; nothing else of B. `chosen-a-plus-freshness.html` and its screens (320, 390, 1280 px) show it; 2.4 phone screens at 390 px before images. Two corrections carried into the mocks: **no Tavira (or London) button** on the town card, only "Choose a town"; and **the real wordmark**: the mocks now show a labelled placeholder where the brand v2.0 wordmark goes, not my text approximation. I review cl-6.dev's patches at 320, 390 and 1280 px as they land.
