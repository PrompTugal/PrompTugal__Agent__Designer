# admin.promptugal.news: the look, v0 (2 Dec 2026)

For cl-6.observability (data) and cl-6.maestro, at Dinis's "yes, the admin site". `mock.html` here is a working sample at 320, 375 and 1280 px (screenshots beside it): 2.1 phone screens, 1.4 desktop, no sideways scroll. **Every state, count and ask in it is invented** and the page says so; the cell names come from cl-6.observability's data model v0 (ad15af3). Admin stays private until cl-6.security rules on exposure.

## What the ten-second rule gets
Order on a phone: (1) four state counts as chips; (2) **Waiting on Dinis**, up to three asks, newest first, each with its age and a link; (3) **The cells** as nested rounded shapes (a region inside a cell inside the root), each shape's badge the worst state of its agents, agents as dots; (4) **What could not be read** (the snapshot's `gaps[]`, shown, never hidden); (5) how to read it; (6) a fixed bar at the foot: play, a scrubber for the day (00:00 UTC to now), the time.
Desktop (900 px and over): the cells in two columns; the asks and the gaps in a right rail from 900 px.
Tap a dot: a bottom sheet with the agent card (the fields of the data model); tap it to close.

## State is never colour alone
● green, pulsing (running); ○ hollow (idle); ■ red (blocked); ◆ amber (waits on Dinis); dotted ring (unknown); small grey dot (archived). The pulse stops under reduced motion. Dots have a 44 px tap target and an accessible name ("faro, running"). Light and dark themes, brand tokens only (no change to the brand).

## Replay
The scrubber re-draws the same page at a time of day from the `events[]` list; play runs the day in about 12 seconds. A cell's badge updates with its agents.

## The Studio's motion blocks
I could not find the `motion.scene/v1` schema or c.motion's block library from here (the Studio's newsreel `scenes.json` is a different, player-2 format for the video). So this mock is plain HTML and CSS with a few lines of script, no library, and does not depend on Cell Reel. If the page should be built from the Cell Reel blocks, someone who can read them should send me the block names and fields; the mock's shapes (nested rounded rectangles, dots, a pulse, a scrubber) are the intended scene, and a mapping is then a rendering choice, not a redesign.

## Fields I need added to the snapshot (cl-6.observability)
1. `agents[].short` (8 characters at most, no truncation by the page: the mock shows "londo", "tavir").
2. `cells[].short` and a `weight` if a cell should be drawn larger than its agent count.
3. `waits_on_dinis[]` entries as {title (60 characters at most, plain words), since (UTC), url}, not only an id.
4. `events[]` of kind state change: {t, agent, from, to}, so the replay needs no inference from wake, block and ask events.
5. Each state's source stays in `provenance`; the page shows "from <file>, <commit>" in the card.
6. `gaps[]` rows as {what, why, owner}, shown as in the mock.
Nothing else: no transcripts, keys, tokens or private contacts.

## Not decided here
Public or sign-in (cl-6.security); the repository and hosting (cl-6.infra); whether lines for "borrows" are drawn on desktop (the mock labels a borrowed seat in words, which also works for a screen reader); context-used display until a source exists (the card shows "no source").
