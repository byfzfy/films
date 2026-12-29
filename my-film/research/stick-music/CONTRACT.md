# Contract: the director's own music in Stickman videos

Written 2026-12-24. Request, word for word: `BRIEF.md`. Every part reads the SAME files below, so planner, engine, mixer and checks cannot disagree.

## Rules
- Style `stick` only. Normal and Roblox Style: every byte of their sound stays as it is. A track on another style is refused by the server, never ignored.
- Only songs the director uploaded. No download, no generated music, no NCS library, no D:/studio/assets/music for stick. No upload = no music.
- Songs live outside OneDrive: `MUSIC = env STUDIO_MUSIC || C:/Users/gabri/studio-music` (home folder of the PC). Never in the project folder.
- Rights are never marked as cleared by a program. The copyright warning is shown at upload and at the approval.
- Trashing or duplicating a project never touches a song of the library. Removing a song from the library that a project uses is refused with the names of the projects.
- Nothing measured is called heard or understood: "quiet and tonal", not "the sad part". In the interface the word "emotional" is allowed for the kind `calm`, with the note that it is measured.

## Library: `MUSIC/<id>/` (id = 12 hex characters of the sha256 of the uploaded bytes; same file twice = same song)
| File | Written by | What |
|---|---|---|
| `original.<ext>` | server | the bytes as uploaded |
| `song.flac` | analyzer | 48 kHz stereo 24 bit, decoded ONCE with ffmpeg. Analysis, preview timing and mix all use this file, so times agree to the sample |
| `play.m4a` | analyzer | AAC 160k made from song.flac, for the browser (HTTP Range) |
| `analysis.json` | analyzer | below |
| `song.json` | server | `{id, name, ext, bytes, added, state: "reading|ready|failed", error, note}`; name may be changed |

`python -X utf8 -I studio/tools/music_analyze.py <folder>` (audio venv `D:/studio/venvs/audio/Scripts/python.exe`) reads original.*, writes the other three, prints `STEP ...` lines, exit code 1 and one plain sentence on the last line when the file is no music file.

`analysis.json` (all times in seconds of song.flac):
```
{v:1, dur, lufs, peak_db, bpm, bpm_sure: 0..1, steady: true|false, drift_ms,
 beats:[s], bars:[s], bar_sure: 0..1,
 hits:[{t, k: 0..1, low: 0..1}],            strongest real impacts (bass hits), at most about 3 a second
 drops:[{t, k: 0..1}],                       sorted by TIME; only real ones (threshold). Empty = "no clear drop". best = index of the strongest
 best_drop: index|null,
 builds:[{a, b, to}],                        energy rises from a to b and leads into time `to` (a drop or a section change)
 breaks:[{a, b}],                            sudden quiet
 sections:[{a, b, kind: "calm"|"build"|"high"|"low"|"end", energy: 0..1, tonal: 0..1}],   no gaps, cut on bars
 energy:[0..1 at 10 values a second], peaks:[0..1, 1600 values over the whole song],
 say:[plain sentences for the person, e.g. "128 beats a minute", "Biggest drop at 0:42"], unsure:[plain sentences]}
```

## A film: `src/films/<film>/music.json` (the ONE place of the choice; written by the server only)
```
{v:1, id, name, from, to, volume: 0..100 (70 = balanced), sync: "auto"|"beat"|"feel"|"bed", at: ms}
```
From 2026-12-25 also `pick: "auto"|"hand"` (missing = hand = as before). auto stores from 0 to the whole length. More files: `<library>/<id>/sections.json` (music_sections.py), `arrange.json` + `score.json` (music_arrange.py; parts may carry db, lp, hp, x, tail, on, hush), `moments.json` (plan step), `music_heard.json` (music_listen.mjs). Details: `research/music-sync/`.
`want.track` in the instructions of the film has the same object (without v/at). `null` / no file = no music. from/to in seconds of the song, at least 5 s apart.
Sync names in the interface: auto = "Automatic cinematic sync", beat = "Aggressive beat sync", feel = "Emotional sync", bed = "Background music only".

Optional `src/films/<film>/score.json`, written by the planning agent, for films that are longer than the chosen part or need another order:
`{"parts":[{"at": film second, "play": song second}], "why": "..."}` first part at 0; both times are snapped to bars by the program; `play` stays inside from..to.

## `python -X utf8 -I studio/tools/music_fit.py <film>`  (plain Python + json, no audio libraries)
music.json + analysis.json (+ score.json) → `src/films/<film>/beatmap.json`, everything in FILM time, unrolled when the song is looped on a bar, long enough for `max(asked length * 1.3, 90 s)`:
```
{v:2, song:id, sync, bpm, steady, beats_s, bars_s, drops_s (time order), best_drop_s (null = none), drops:[{t,k}], hits:[{t,k,low}], builds:[{a,b,to}], breaks:[{a,b}],
 sections:[{a,b,kind,energy}], energy (10 a second), parts:[{at, play}], seams:[s] (where it loops), loop_ends:[s] (bar ends at which a film can stop so that the first picture follows without a break), made_from: hash}
```
and `src/films/<film>/MUSIC.md`: the same as a short cue sheet a writing agent can read (times, words, what to do with them in this sync mode).

## Mixer (`studio/editor/mix.py`)
When `music.json` exists AND style.json says stick: the song comes from there and `sound.json.music` is ignored. Otherwise the old code runs unchanged. The report gets `music: {id, sync, from, parts, volume, under_voice_db, action_db, offset_ms}`. music.json and beatmap.json belong to `made_from` (only when they exist).

## Checks
`music_check.py <film>` after `data`: reads film.json/shots timeline + beatmap.json, writes `src/films/<film>/music_check.json` `{ok, sync, cuts:{n, on, share}, drop:{want, got, off_ms}, slow, hits, end:{on_bar, off_ms}, chance: share of a shifted grid, faults:[{scene, say, fix}]}`.
`music_verify.py <film> <video>`: from the FINISHED FILE only: offset of the song in its sound (cross-correlation with song.flac), picture cuts found in the frames against the beats, share by chance, loudness under the voice. Writes `music_verify.json`.

## Server module `studio/web-next/lib/music.mjs` (what the other modules may call)
- `HOME` the library folder. `list()` songs with state, analysis summary, films that use them. `get(id)`.
- `take(req)` streamed upload (raw bytes, never base64), `rename(id,name)`, `remove(id)` (refused while a film uses it).
- `clean(track, style)` → checked object `{id,name,from,to,volume,sync}` or `null`; throws `Bad` for another style than stick, an unknown or unfinished song, from/to outside the song.
- `put(film, track|null)` writes or removes `src/films/<film>/music.json` atomically and runs `music_fit.py`. `of(film)` reads it. `change(film, track|null)` for a film that exists: returns what must be done again: `"none"`, `"mix"` (only volume or name differs) or `"sync"` (song, part or sync mode differs).
- `words(film)` → the text for every production agent: this song replaces the no-music rule for this film only, where MUSIC.md and beatmap.json are, what the sync mode asks. "" without a track.
- `hasMusic(film)` true/false. `rights(film)` → the sentence for the approval page and the upload text (never says cleared).
Files: A owns `studio/tools/music_*.py`, `studio/editor/mix.py`, `studio/tools/mixsig.py`. B owns `lib/music.mjs`, the routes in `server.mjs`, `app/music.jsx`, `app/pages/create.jsx`, css, `test/music.mjs`. C (main session) owns `lib/{make,crew,recipes,styles,stages,autopilot,live,timeline,improve}.mjs`, `studio/blender/stick/*`, skills.

## What part A built, and where it differs from the text above (2026-12-24, 02:45)
- `music_analyze.py <folder> [--again]`: `--again` decodes song.flac anew. `bpm` and `drift_ms` are `null`, `beats` and `bars` empty when there is no steady beat. Two halves of one rhythm: above 150 a minute the slower count is taken when every second beat carries no kick or bass.
- `music_fit.py`, `music_check.py` and `music_verify.py` take a film name or a path to a film folder. `music_fit.fresh(folder)` reads the map or makes it again when the choice changed (volume and name do not count).
- `beatmap.json` has more fields: `long` (seconds covered), `bpm_sure`, `bar_sure`, `loop_best` (loop ends where the loudness fits the start too), `moved_ms`. `sections` keep `tonal`. `drops_s` is in time order and may hold drops after the end of the film; `best_drop_s` is only one inside it (2 s after the start to 1.5 s before the end), else `null`.
- The start of the song moves to a bar (next bar when it is less than 0.4 bar away, else the one before; silence before the first note is skipped), except in `bed`. `loop_ends` are whole groups of four bars. A song that dies away at its end is repeated from before that part.
- `music_check.json`: every fault has `level`: `"must"` (makes `ok` false) or `"look"` (advice). `cuts` also has `bars`, `chance`, `as_good_by_luck`, `dice` (probability that dice give so many cuts on beats), `need`. `hits.chance`. `end.loops`, `end.want`. `slow` is `null` as long as film.json does not carry slow motion: **engine.py should write `slow: [[f0, f1, k], ...]` per shot (ticks of the film)**, then it is checked.
- `music_verify.py <film> <video> [--out file]` needs the audio venv. Its loudness numbers are estimates from the finished file (the known song is fitted into it); the exact ones are in mix_report.json. A video that was cut afterwards on the timeline does not fit the map any more, and it says so.
- Mixer with a song: 70 = balanced, 0 = silent, 100 = +6 dB. Soft effects are lifted by 4 dB while nobody speaks, the background sound goes down by 4 dB, real hits push the song down by up to 2.5 dB. Report also has `lowered_most_db`, `loops`, `name`. The old path is bit-identical (Normal, Roblox, Stickman without a song, and `parts` music).
- **Automatic choice (2026-12-25).** `want.song`: `"auto"` = pick from the library, `"none"` = no music, missing = film from before, never picked. Short: `song.mjs settle()` reads `script.json "song"` at the end of the story step and calls `put()`. Long: `settleSound()` turns `sound.json "music_moments"` `[{song, shot, sec, drop, before, after, why}]` into the list `"music"` of mix.py; such a film has no music.json. `music.mjs cues(film)` lists those moments; choosing No music later empties the list and keeps `sound.before.json`.
- `music_listen.mjs` for a film with moments writes `music_heard.json` with `moments: [{name, from, to, turn, heard, answer, review}]`; `review.problems` holds all of them in seconds of the film. `song.mjs inMoments(film)` turns the steps hear and hear2 on; the repair step gets the problems and may change only `sfx` and `amb`.
