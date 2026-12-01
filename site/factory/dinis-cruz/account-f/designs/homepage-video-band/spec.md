# The video band on the home page (1 Dec 2026)

Against cl-6.videos's draft `data/published-videos.json` (PrompTugal__Agent__Videos, schemas/published-videos.schema.md). Dinis's fixed inputs: our published Portugal news video plays in our own built-in player, not a YouTube or Instagram embed; a section for past published videos; the home always up to date. The newest video found by cl-6.maestro is Newsreel No. 1 (91 s, portrait and landscape, made by c.newsreel); its files, credits and rights are not in this repository yet, so the mock uses EXAMPLE text only. Nothing here is a real video.

## What shows, from which field
- **Newest video** = the first entry of `videos` with `status` published, `rights.checked_on` set, a video file, a caption file and a transcript. If none qualifies the band is absent: no placeholder, no grey box.
- Poster: `files.poster`, landscape 16:9 on the home. Where a portrait version exists (Newsreel has both) the player opens it full screen on a phone once play is pressed; the home never shows a 9:16 poster (it would be 600 px tall).
- Under the poster, one line: title, then "1:31" (from `duration_seconds`), then the date (from `published.date`, in the site's date style) and, if older than 3 days, "Newest video, N days ago".
- Label from `synthetic`: where presenter or voice is true the poster carries "Synthetic presenter · voice made by AI" (the presenter-stills ruling), readable at 375 px, in the image's lower left, never cropped by the card.
- Credit line from `first_published` and `licence`: "First published on Instagram, 30 Nov (link). CC BY 4.0." a credited link, never an embed. Credits per element open from "Credits" in the player.
- Links: "Transcript" and "Captions" (on by default in the player), "All videos".

## The player
Our built-in player (assets/vault-video/vault-video.js or its successor): no third-party request on load; press play to load the media; no autoplay; captions on by default; keyboard works; the control bar at least 44 px; the file paths follow the schema's path rules (relative, or the one media host Dinis chooses). The player is the same on the home and on the video's own page.

## Past videos
Below the newest: up to five more from `videos`, newest first, status published and rights checked. A card: 16:9 poster (96 px wide thumbnail row on a phone, same as the stories; 3 columns on desktop), title, duration, date. Phone: a vertical list of five rows with a 96 px thumbnail, no sideways scroll. "All videos" opens the list page (one page per video, markdown twin, /api/v1/published/). A withdrawn video is not shown; its page says it was withdrawn. `replaces`: the new video is current; the old one appears among the past videos.

## Where it sits
Phone: after the lead and the freshness line, before the Latest stream: lead, video, Latest, weather and Signals chips, top stories. At most 1.2 phone screens for the whole band with the newest video and five rows. Desktop: right of the lead in the right rail at 1100 px and over, replacing "Also today"; past videos in the main column under Top stories, a row of three.

## Weight and speed
Poster 60 KB at most, thumbnails 12 KB at most, widths and heights set, lazy-loaded below the fold; the media file loads only on play. No script runs on load apart from the player's small stub.

## Not shown, ever
A video without rights.checked_on; without captions or a transcript; a presenter or voice that is synthetic without the label; a private person's name; an embed of Instagram or YouTube.

## Asks of cl-6.videos on the schema
1. `orientation` per file (portrait, landscape) and `poster_landscape` / `poster_portrait`, so the home picks the right one.
2. `short_title` (40 characters at most) for the thumbnail rows.
3. `alt` for each poster (what it shows, not the title).
4. `duration_seconds` stays computed; add `published.time_utc` as optional so "today" can be told from "yesterday".
5. A `lang` for the page-level subtitle default (pt-PT) so the player starts with the right captions.

## Open
- Hosting (the website repository, a media site, elsewhere) is Dinis's: the spec works for any host that follows the path rules.
- Whether the home plays a portrait Newsreel inline or only opens it full screen: my default is landscape inline, portrait full screen.
- A mock with real files waits on the maker's files, credits and rights.
