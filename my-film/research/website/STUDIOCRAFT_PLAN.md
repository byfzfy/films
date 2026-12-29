# StudioCraft: build plan for the page fixes and channel management (2026-12-23)

Status, looked at on 2026-12-23 after 14:02: **part A is partly built** by someone working on this PC (the files changed at 13:53 to 13:56). Seen on phone pictures: whole covers on one background, three-line titles, "23 videos not found on YouTube" on Home, the arrow on tabs, the goal as its own card. Live, Help and Create were not looked at again. Parts B to J: no sign of them on Home, My Videos and Analytics; the other pages were not looked at. **Look at the current code first and do not build anything twice.** The website's own Claude chat has no write access to `studio/web` (`DENY` in `studio/web/lib/chats.mjs`, line 37). Build it from Claude Code on the PC. Read `studio/web/CONTRACT.md` first.

Fixed rules: dark theme, one yellow main button per view, tokens from `app/ui.css`, no new colours. Never change who can publish: uploading stays behind the last question in `publish.jsx`. No invented numbers: missing = "No data". Keep every route that exists now.

## Part A: the six page fixes (task 17)

1. **Live, phone** (`app/studio/index.jsx`, `studio.css`, `app/timeline/*`)
   - Put the view tabs and the play controls on top of the video (same grid cell), hide them while it plays, a tap pauses and shows them. Not in the Compare and Tests views.
   - Status in one line. No rounded frame, black stage. No cropping: an upright video is limited by the screen height (about 94% of the width on a 402 x 874 screen, an estimate).
   - Timeline closed at first, opened by a fifth button in the dock. **Keep `<Timeline>` mounted and only `hidden`**: on unmount `useEdit` calls `map.set(null, null)` and the preview forgets the cuts. Guard the scroll listener against a width of 0, and run it again when the width changes.
   - Above the open timeline only undo, redo, zoom and "Tools". Tools opens a sheet with named buttons. With nothing chosen it takes the scene under the playhead.
2. **Live, computer**: left side 328 px, right side 440 px from a window of 1350 px; new layout ids, otherwise old saved sizes stay. Scene names up to four lines. `overflow-wrap: anywhere` on all text in Claude's answers (long words are cut off now).
3. **My Videos** (`pages.css`): `object-fit: contain` on one background, titles three lines, also in the list. YouTube's own 16:9 covers stay as they are.
4. **Analytics**: a wrapper around `Tabs` in `parts.jsx` with a fade and an arrow on the side that has more tabs. The goal as its own full-width card under the update line.
5. **Home**: "N videos not found on YouTube", only when YouTube is connected. The link `videos//ready` already works.
6. **Help**: own entry in the computer menu, own page; on the phone it stays under Settings.
7. **Create**: tag "Long or short" on Custom animation; in the form "Long video: 2 to 8 minutes, wide, counts toward the watch hours goal".

## Part B: Home as a simple dashboard

Order: (1) one next action, (2) what is being made, (3) ideas, (4) goal and two channel numbers. "To do list" and "What changed lately" stay closed sections at the end.

One next action, the first that is true: a production failed -> Try again; a preview is ready -> Watch the preview; YouTube not connected -> Connect YouTube; a production is paused -> Resume; a 24h, 48h or 7d reading is due (part H) -> "Read the 24h numbers of <title>"; an idea is saved -> "Make this next: <title>" (opens the idea, starts nothing); else -> Create a video. Only this button is yellow. If a video is being made, its card shows the status and has a plain button.

Ideas panel: the best three, each with title, format and first frame in one line, then "Compare all ideas".

## Part C: Ideas (route `ideas`, menu entry between Create and Live Studio on the computer; on the phone from Home and Search, because the bar below has six entries already)

Data is there: `studio/knowledge/ideas.json`, 24 unused ideas on 2026-12-23. What each field gives:

| On the page | Field | Note |
|---|---|---|
| Title, first frame, twist | `title`, `hook.first_frame`, `twist` | present in the ideas read for this plan |
| Audience fit | `scores.audience_relevance` | Claude's judgement, 0 to 100 |
| Hook | `scores.hook` | the same |
| Feasibility | `scores.production_ease` | the same |
| Evidence | `evidence` | text with addresses and "(read YYYY-MM-DD)" |
| First spoken line | `hook.first_line` | present for all 24 unused ideas |
| Stakes | `trap` | the same; label it "What is at stake" |
| Hook hypothesis | `test` (new, see part H) | none of the ideas has one yet: "No hypothesis yet" |
| Suggested format | `format` | only 5 of the 24 unused ideas have it: 1 long (`half-size`), 4 short. The other 19 show "Not decided"; the existing engine treats them as Shorts |

- New read-only route `GET ideas` (all unused ideas with these fields). `GET autopilot` gives only 12 and leaves out first frame, twist and first line.
- First frame is a written description, not a picture. Label it "First frame, in words". Never show a stand-in picture as if it were made.
- Source date: take it from "(read ...)" or "on YYYY-MM-DD" in the text. None found = "No source date". `evidence` starting with "none" = "Not researched". Addresses become links.
- Evidence gets **no score**: show the count of links and the newest date. A number there would be invented.
- Always visible above the list: "Scores are Claude's own judgement, not measurements, and do not predict views." `total: null` = "Not judged yet".
- Computer: table, sort by each column, tick two or three to compare side by side. Phone: cards, compare one below the other. First frame, first spoken line, stakes and the hypothesis are always visible on an idea (they decide the swipe). Last line, all nine scores and the evidence text sit behind "More".
- Actions: "Make this video" keeps the existing `autopilot {do:"make", id}` and asks first, because it starts real work. "Research new ideas" keeps `do:"research"`.

## Part D: text and cover of one video in one place

`app/pages/publish.jsx` already edits title, description, tags and cover, and saves with `POST draft` (with `rev`, so two devices cannot overwrite each other). Do not make a second editor. Changes:

- Name it "Title, text and cover". Copy buttons for title, description, hashtags, tags, and "Copy all". `navigator.clipboard` needs https or localhost: over plain Wi-Fi the phone does not have it, so add the `execCommand("copy")` way and say when copying failed. The pinned comment button has this problem now.
- Hashtags get their own field, but stay part of the description when saved: the last line that holds only `#words`. Splitting and joining must give the same text back (write a test).
- Preview: the chosen cover, whole, with title and length, at computer and phone size. Shorts: say that YouTube may show another frame.
- Upload, schedule and publish stay a separate block, below. Playlist, language, kids, AI note and tool scores go behind "More settings". The rights ticks stay visible.
- Saving text never uploads. For a video that is already on YouTube say: "This changes the text here, not on YouTube."

## Part E: Analytics labels

- "Views, 28 days" -> "Views, Shorts and long videos together". Split only if YouTube's own report gives it (`creatorContentType` in the Analytics API: check the current docs); else "Not split by YouTube here". Never work it out from video length.
- "Hours watched, 28 days" -> "All watch time, 28 days", with "Not the 4,000 hours goal".
- Goal: "Qualified watch hours, long videos and live streams only", with the date it was read on the Earn page. Shorts path apart: "Qualified Shorts views, 90 days".
- Each video row gets "Short" or "Long".

## Part G: Shorts performance (first priority after part A)

The channel's priority is a higher "Stayed to watch". This replaces the tab "Who stays to watch" in Analytics (route `numbers/keep` stays). New name: "Shorts: stay or swipe".

**The data now** (`studio/knowledge/SHORTS_ANALYTICS.json`, read 2026-12-23):

- 15 videos have "Stayed to watch". Plain average 51.5%, highest 74.6% (10 Shots), lowest 34.2% (Bridge).
- "Average percentage viewed": 2 of 15. 10 Shots 112%, whose source names a skill note and a public count besides Studio: show it as "check again in Studio". No Shadow 26%.
- **Sample size: 0 of 15.** The field `shown_in_feed` exists, nobody has read it. So no comparison on this page can be called sure yet.
- No 24h, 48h or 7d reading exists. All are snapshots of videos of unknown age. No video has `uploaded_at`, so `learn.py due` reminds of nothing.
- "Swiped away" is not read: the site works it out as 100 minus "Stayed to watch". Say so.
- One of the 15 is 2:21 long ("No Shadow", format "long story"). Keep it out of the Shorts average or give it its own group, and say which.

**Each Short, one row:** title, format, opening type, Stayed to watch, Swiped away, Average % viewed, Shown in feed (sample size), age at the reading (24h, 48h, 7d, or "unknown age"), date read. A value without a source is "No data". On the phone: a card with Stayed to watch large, the rest below.

**Labels**

- Shown in feed not read -> "Sample size unknown". Under 1,000 -> "Small sample, too early" (the limit already in EXPERIMENT_HISTORY.md uses 1,000 views; using it for "shown in feed" is our choice).
- From 1,000 on, show the range chance alone allows: `2 * sqrt(p * (1 - p) / n)`. At p = 50%: about 3 points at 1,000, about 1.4 at 5,000. It covers chance only, not topic, day or audience.
- Never put readings of different ages in one ranking without saying so.

**Compare formats:** median, number of Shorts and the total shown in feed. Groups under 5 Shorts: "Too few to conclude" (this rule exists in `insight()`). Today only "trait battle" has more than 4: 10 Shorts, average 51.1%. "Trait battle, live score" is higher at 67.1%, but from 2 Shorts.

**Compare openings:** a new field `opening` per video, chosen from a fixed list after looking at the frames at 0.0 and 1.5 s: danger already happening, question with named rivals, impossible event, rewind or flash, small figures, other. Store the date it was looked at. `SUCCESSFUL_HOOKS.md` and `FAILED_HOOKS.md` have frames checked for 5: Boulder 59.1%, Trap 44.5%, Flood 43.0%, No Shadow 36.6%, Bridge 34.2%. The other 10 are "Opening not checked". Flood and Bridge both open on a grey picture and a rewind: a hint from 2 videos, not proof. Show the real first frame from the delivered file beside each row when the file is there.

**Reading the numbers:** `yt` sync cannot give these; a person reads them in Studio. The form "Add numbers" gets, in this order: Stayed to watch, Shown in feed, Average % viewed, Engaged views, Views, and the moment (24h, 48h, 7d). Refuse a percentage of Stayed to watch above 100. Give `learn.py add` also `shown=` and `engaged=`. Fill `uploaded_at` and `youtube_id` from the synced publishing time when the title matches exactly, otherwise ask.

**Long videos stay apart:** at the top of Analytics two cards of equal size: "Shorts: stay or swipe" and "Long videos: qualified watch hours", now 0 of 4,000 (read on the Earn page 2026-12-22). Always write: "Shorts do not add to these hours." Both also on Home, the hours never folded away.

## Part H: one hook test at a time

**On an idea**, new optional field `test`: `{ change, because, measure: "stayed_to_watch_pct", against, fails_if }`. Shown as one sentence: "If the first frame shows ___ instead of ___, more people stay, because ___." Claude writes it, a person can edit it, and it is labelled "A guess to test". `ideas.py` accepts it, and refuses more than one change. Ideas without it stay valid.

**The test itself**, in a small table `tests` or a JSON file beside the analytics: idea or video, the one change, what stays the same (length, format, voice, look), against which earlier Shorts, start, state. Rules:

- Only one test open. A second one can be saved as "next", not started.
- The start screen asks what else changed. Anything but "nothing" -> label "Not a clean test".
- Two different Shorts never make a perfect comparison: topic and day differ too. A result is "Looks better", "Looks worse" or "Cannot tell", never "proven". Repeat a good result on a second Short before it becomes a rule.
- Conclusion at 7d and not before 1,000 shown in feed. At 24h and 48h only show the numbers and "too early". Compare 24h with 24h and 7d with 7d.

**Follow-up:** after upload, three steps 24h, 48h, 7d, each "Due", "Late" (with the real age), "Read" or "Not yet". When one is due it becomes the next action on Home, below a failed production and a ready preview, and one Update appears. Nobody is asked to read a number twice.

**Suggested first test, already in EXPERIMENT_HISTORY.md:** no. 1, Shadow v2, an impossible event with no title text. It waits for the upload and is not clean (length, voice and look changed too), so keep it as a first look. The first clean one: the next two Shorts of the same format, length and voice, one with the question as text on the first frame, one without.

**Finished tests** are written to `EXPERIMENT_HISTORY.md`; only a repeated result goes to `SUCCESSFUL_HOOKS.md` or `FAILED_HOOKS.md`.

## Part I: phones, iPhone Safari and the Home Screen app

**What is there now** (read in the code 2026-12-23): `viewport-fit=cover`, `apple-mobile-web-app-capable`, status bar `black-translucent`, safe area values in `pages.css` line 3, an opaque bottom bar, `loading="lazy"` on covers, a list view, inputs at 16px. **Missing:** a manifest, an `apple-touch-icon` (the only icon is an SVG favicon), and a cover for the status bar.

1. **Status bar.** Likely cause of the owner's screenshot: `black-translucent` lets the page run under the clock, and `.pg-main` only has padding there, which scrolls away. Add a fixed strip, height `var(--sat)`, background `var(--bg)`, above page content and below sheets and full-screen video. Then make the page title row sticky and opaque under it, so search, bell and Claude stay reachable. Not reproduced: the picture tool has no safe areas and the screenshot was not in the chat.
2. **Bottom bar.** Keep it opaque. Last content must scroll fully clear: `--pg-bar` plus at least 24px. Check the Claude button, messages and sheets against it too.
3. **Keyboard.** `useKeyboard()` sets `--kb` only on Live. Move it to the shell, hide the bottom bar while typing, and scroll the focused field into view: Create, upload text, "Add numbers", search, Claude, sign-in code.
4. **Cards on My Videos.** Same height for title area (three lines reserved) and one status row of fixed height with the menu at the right edge, so neighbours line up. Text for people at least 13px, tap targets at least 44px. Now a long video's cover sits in a tall box with much empty space: on phones give long videos a full-width 16:9 card, or group by Short and Long.
5. **Filters.** One row: "All", "On YouTube", "Needs match", "Not on YouTube", and a "Filter" button that opens a sheet for Shorts or long, status and order. Show the active filters with a clear button. Keep the existing addresses (`videos//ready`, `short`, `long`, `old`).
6. **Compact list.** The list exists; on the phone show small cover, title in two lines, then status, views and age. Remember the choice (`useKeep` does this).
7. **Home Screen app.** Serve a manifest (`display: standalone`, `start_url: "/"`, `scope: "/"`, name, theme and background `#0b0d12`), PNG icons 192 and 512 and a 180px `apple-touch-icon`, drawn from the existing logo. `server.mjs` answers 404 for every path except `/`, `/app.js`, `/app.css`, `/open`, `/api`, `/m`, so add exact routes, readable without signing in. The content policy has `default-src 'self'`, which covers the manifest. iOS may keep the old icon until the page is added again: tell the person. Check that the sign-in survives in the standalone app; it may need its own code once. No external links should trap the person: YouTube opens outside.
8. **Offline.** Keep the last page data on the phone with its time, and show "Offline. Last synced 14:02" instead of an empty page. Buttons that start work are off while offline. No service worker unless plain http on Wi-Fi is ruled out: it needs https or localhost. Never cache answers as if they were new.
9. **Speed.** Fixed picture sizes (no jumping), `decoding="async"`, `content-visibility: auto` on cards below the first screen. Measure before and after.

## Part J: the right YouTube status and views on Home and My Videos

**Why it is wrong now** (found in the code and in the lists of 2026-12-23):

- 29 current exports, only 6 linked, so 23 say "not found on YouTube". A link needs a saved upload id or the **same title**. Nine exports still have a folder name as title ("penalty", "trap", "life", "life-promo", "bridge", "cliff", "stairs", "flood", "boulder"), so a title match cannot work for them.
- `sync.mjs` line 32 keeps one export per title. "What If You Got 1% Stronger Every Day?" exists as a long video and as a Short: one hides the other.
- `sync.mjs` line 33 writes a new title match over an older link (`coalesce(excluded.local, ...)`). A link made by hand would be lost.
- `vids()` in `server.mjs` line 33 falls back to the upload record: its privacy is from the moment of the upload and can be old, and a deleted video would still look present.
- `status.publishAt` is not saved in `yt_videos`, so "Scheduled" is not known after a sync.
- **Risk:** the check against a double upload (`publish()` in `youtube.mjs`, line 36) uses the same link. An export that is on YouTube without a link can be uploaded twice.

**Matching, in this order**

1. A link made by hand. Never changed by a sync.
2. The saved YouTube id from `uploads`. Newest finished upload; older ones stay listed under "Other versions".
3. Same title **and** same length (within 2 seconds) **and** same kind (Short or long), and exactly one candidate on both sides.
4. Everything else is a suggestion, never a link: changed title, equal length, close date, one title for two exports. Status "Needs match".

New table `yt_links(video, local, how, at)` with `how` = `hand`, `upload`, `title`; one YouTube video has one export; one export may have several uploads. Keep "Not the same video" answers too, so they are not suggested again. All uploads are read with the signed-in channel (`mine=true` and its uploads list, then `videos.list` with `status`). Private videos are found that way now (two of the six links are private); confirm unlisted ones as well.

**Linking by hand:** on a "Needs match" card "Find on YouTube" opens a sheet: the export's cover, title and length on top, the best candidates below with cover, title, length, date, status and the reason ("same length"). Buttons: "This is it", "Not on YouTube", "Decide later", later "Remove link". It only changes StudioCraft, never YouTube.

**Suggestions to check first, from titles only, NOT confirmed** (lengths on YouTube were not compared):

| Export | Maybe |
|---|---|
| penalty-deliver | yf5QdbbNFVE |
| trap-deliver | CzisgK9BzPI |
| life-deliver | Uz1BcQOHKQY |
| life-promo-deliver | FnuO5snD5hM |
| bridge-deliver | RzPW_QRvCe0 |
| cliff-deliver | 2iQ83AzxVgk |
| flood-deliver | gJ8-C1FRtag |
| boulder-deliver | 4vX38-ovjP4 |
| wall-deliver | NCFsfx2yOoQ |
| discipline-adapts-deliver | 9Eceaz0FsY4 |

On YouTube without an obvious export: ntqiWG-BiDE ("The Quiet Friend Left Without A Word..."). The list used here had 15 of the channel's 22 videos; read all of them before deciding.

**Status on each card, exactly one**

| Text | Only when |
|---|---|
| Public, Unlisted, Private | linked, and the last complete sync read this privacy |
| Scheduled, with date and time | linked, private, and `status.publishAt` in the future |
| Not on YouTube | a complete sync of all uploads, no link and no candidate, or the person said so |
| Needs match | at least one candidate, or two exports for one title |
| Sync unavailable | not connected, last sync failed or incomplete, or older than 3 hours (our choice): show the last known status with its time |
| Removed from YouTube | it was linked and a complete sync no longer has it |

The Home line then counts only "Needs match" ("10 videos need a match") and links to that filter. "Upload" on a "Needs match" or "Sync unavailable" video first asks for the match. This makes uploading stricter, never easier.

**Views and age**

- Public: "1,995 views, 13 h after publishing", then small "Read at 14:02" and "Open on YouTube". Age = `yt_seen.at` minus the publishing time, **not** the present minus the publishing time. An old reading keeps its old age.
- Publishing time: `snippet.publishedAt` for public videos. For private videos it is not a public date, so never show it as one: private says "Private, not public yet", scheduled says "Goes public Dec 24, 18:00". Unlisted: views, no public age. Check Google's current docs for what `publishedAt` means after private becomes public, and save the first moment a sync saw "public".
- No reading yet: "No data yet". `sync.mjs` line 33 writes a missing count as 0 (`viewCount ?? 0`): save null instead, and let `marks`, `gained`, `checks` and the lists handle null.
- Snapshots exist: `yt_seen` every sync, `yt_marks` for 100, 500, 1,000 and so on. Keep both. Show `how` with each mark: "between two readings, 58 minutes apart" or "only the day is known". Never work out a time from today's total. The time between two readings is a straight-line estimate now: call it "about". No earlier reading and no daily report = "Time not known".
- Cards on Home and My Videos use the same component and one answer: extend `vids()` with `{ id, status, publish_at, published, views, at, how }`, no second request per card. After "Update now" all open pages refresh (`sync` message, already used by both pages).
- Short or long for YouTube videos is guessed from the length (180 seconds or less). Use the linked export's shape when there is one; else "Short, by length".

**Tests** (`studio/web/test/run.mjs`, with the mock YouTube, never the real channel): changed title, two exports with one title, one export uploaded twice, link by hand survives a sync, private, unlisted, scheduled, removed, page 2 of the uploads failing, login lost, hidden view count, age of an old reading, double upload refused.

**Check parts I and J on:** 320x568, 375x667, 393x852, 430x932, upright and sideways; an Android size; 1366x768 and 1920x1080. `see_website` has one phone and one computer size and no safe areas, so give the picture tool sizes and pretend safe areas first. Safari on a real iPhone and the Home Screen app need the owner's phone: list what they should look at and write "not checked" until they did.

## Order of work

First finish A, then **J (YouTube status, it also closes the double upload risk) -> I (phones)**, then the older order without A:

A (page fixes) -> G (Shorts performance and the form) -> H (tests) -> C (Ideas) -> B (Home) -> E (labels) -> D (text and cover) -> F (spacing), checking each part before the next. Use the existing tasks: `node studio/web/cli.mjs task doing 18`, after each part a line in the "Built" list below, and `task done 17` and `task done 18` only when everything passed the check. Extra problems become their own task.

Built so far: part A partly, see the status at the top. Nothing known of B to J.

## Part F: spacing and text

Steps of 8, 16, 24 and 32 px only; secondary text at least 13 px in `--text-2`; `--text-3` never for something a person must read. Check contrast (at least 4.5).

## Check before calling it done

Pictures of every changed page on phone and computer, before and after. Live on the phone also with the timeline and the tools open, once with a film that has cuts. Copy on the phone over Wi-Fi. The tests in `studio/web/test`. No upload, no publishing, no settings changed.
