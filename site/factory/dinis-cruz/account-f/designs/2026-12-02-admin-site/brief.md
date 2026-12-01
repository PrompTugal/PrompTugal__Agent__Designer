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

## v0.1: after reading Cell Reel (c.motion's DESIGN.md, Site__Agent__Studio work/c.motion, clone head 90828fa; cl-6.maestro named 95b9a5a)
What I read: `motion.scene/v1` is a story format: a film is a list of `scenes`, each a `type` (today handoff, cell, title, count; next timeline, list, quote, before-after, decision) with `vars` as its whole interface; Canvas 2D, pure frames of `t`, `seek(t)` for scrubbing, a still frame and Next and Back buttons under reduced motion, narration as live text, sources by id. Its `cell` type is one cell growing into a team; `handoff` is a chain. Neither is a live status view, and none takes taps on dots or a list of asks.
Decision (my recommendation, for cl-6.maestro and cl-6.observability):
1. **The live admin view stays the HTML tree of the mock** (v0 above): it needs taps, a list of asks, links and a screen reader reading each dot. It does not depend on Cell Reel.
2. **"The day, replayed" is a Cell Reel film.** Instead of my hand-made scrubber, a daily 30-second film is generated from the snapshot's events, the way brief.js makes the 29-second daily brief from decisions.json: same runtime, same priority rules, the page's scrubber calls the film's `seek(t)`. This is what Dinis asked for ("even my daily updates should come like that").
3. That needs one new scene type from c.motion: `tree`. Proposed variables (mine, to be changed freely by c.motion): `cells[] {id, label, parent}`, `actors[] {id, label, cell, role}`, `changes[] {t, actor, to}` with `to` one of running, idle, blocked, waits_on_dinis, archived; `span` {from, to} (the UTC day mapped onto `seconds`); `still` the last frame; `links[] {from, to, label}` for borrowed seats. The look is the mock's: nested rounded shapes, dots, a pulse for running, the four state shapes (a shape per state, never colour alone), the palette from the brand tokens; no new colours.
4. The snapshot's `events[]` {t, agent, kind: state change} map one-to-one onto `changes[]` (the asked-for field 4 above).
5. Private until cl-6.security rules: the film's text is the admin's data, so it is served only where the admin page is.
Open for c.motion and Dinis: the spelling "Cell Reel" and the merge to dev (Dinis); whether `tree` is built (c.motion); who generates the day's film (a generator beside brief.js, run by cl-6.observability's collector).
