# H2.8: a richer home, two variants (2 Dec 2026)

For cl-6.homepage; Dinis chooses. Built on "A plus freshness" (the live home, v0.1.2587). Real headlines, summaries, dates, credits and the three real photos from the site's own files (`img/` holds the three, resized, with their credits shown under them). The stat tiles use figures stated in the articles (60.4% and 38.4% from the cost article; 81 billion dollars from the Atomico headline; up to 7 gigafactories from the lead). The event rows and the town card are labelled examples. Open `variant-1-framed-rows.html` and `variant-2-pair-and-rows.html`; screens at 320, 390 and 1280 px beside them; `compare-390.png` shows both.

## Measured (my Playwright, 812 px high)
| | 320 px | 390 px | 1280 px |
|---|---|---|---|
| 1 Framed rows | 3.5 | 3.1 | 2.4 |
| 2 Pair and rows | 3.3 | 2.9 | 2.6 |
No sideways scroll in either. Under the 4-screen target, so there is room for the lead photo or a longer "Today" on a busy day.

## What Dinis asked, and what I did
- **A thumbnail that is designed, not a raw rectangle.** Every story gets the same frame: 4:3, rounded corners, a quiet matte behind it, a hairline border. Photos sit in the frame **uncropped** (contained, not cropped), so a CC BY-SA photo, which may be resized but not cropped, is safe in it; the matte fills the space a different ratio leaves. The credit and licence line sits under every photo, as cl-6.rights requires.
- **A designed fallback.** A story without a photo gets a stat tile (the one number the story turns on, in the desk's green on a tint) when the article has a number, or a desk tile (the desk's name large on the same tint) when it does not. Never an empty box, never a stock image. Our own charts are labelled "Chart: our own, from the article"; an AI-made image keeps the "AI-made" label.
- **Richer rows.** A desk label and the date above the headline, the headline, a summary of two lines at most on a phone (cut with an ellipsis at the box, not mid-word where it can be helped), then the credit.
- **Warmth below the fold.** Your town and What's on sit on a soft green panel; the town card is a card with a pill button; events are date badges (variant 1) or scrolling cards (variant 2); the figures are a dark green band with large numerals and a plain label each.
- **A busy day.** "Today" shows the five newest signed stories, each once; a sixth story pushes out the oldest; the rows are stateless, so five new stories look the same as these five, and each one's frame falls back to a stat or desk tile if it has no image. Heights are set by the content, so the page grows by about 0.2 screen per extra story with an image.

## The two variants
1. **Framed rows.** Five equal rows, thumbnail left. The plainest and the most scannable; the same on a phone and a desktop.
2. **Pair and rows.** The two strongest stories as a pair of cards (the frame on top), then three rows. A little more editorial weight for the second story; the cards are unequal in height when one has a credit line, which a later pass can even out.
My recommendation: **1** for a day with five similar stories, **2** when the second story has a strong photo. If Dinis wants one, 1.

## Not in the mocks
The real wordmark (a labelled placeholder); real events; the lead photo (waits on the correspondent's image record); the town card once a town is chosen; dark-theme screenshots (the mock follows the viewer's setting).
