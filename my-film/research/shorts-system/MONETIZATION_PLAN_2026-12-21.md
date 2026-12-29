# Brickmind monetization plan (from 2026-12-21)

Inputs:
- YouTube Studio Earn tab, 2026-12-15: 1,389 subs, 3 uploads in 90 days, 0 watch hours, 812 Shorts views in 90 days.
- vidIQ, 2026-12-21: 12 Shorts at 900–1,600 views each (median about 1,100), engaged/views about 50%, 0 shares.
- YPP rules: YouTube blog plus press, 2026-08, for the changes on 2027-02-01. The early tier is from the study video and is not verified on YouTube's help pages.
- Growth rules: the study video (3,098 Shorts) and vidIQ outliers.

## 1. The targets (the math)
| Goal | Need | Per day | Where we are |
|---|---|---|---|
| **A. Early YPP tier** (fan funding, Shopping; per the study video) | 500 subs ✅ + 3 uploads/90 d ✅ + **3M Shorts views in 90 d** *or* 3,000 watch hours | **about 33,000 Shorts views a day** | about 1–2K a day |
| **B. Full YPP, apply BEFORE 2027-02-01** | 1,000 subs ✅ + **10M Shorts views in 90 d** *or* **4,000 watch hours** in 12 months | about 111,000 views a day, or about 11 h of watch time a day | 0 h |
| **B after 2027-02-01** | 1,000 subs + 20M Shorts views in 90 d *or* 8,000 watch hours | doubled | |
| **C. Keep Shorts ad money after 2027-02-01** | 10M Shorts views every 90 days | | |

What this means:
- At about 1,100 views per Short, even 3 Shorts a day only reaches about 300K views in 90 days. **Goal A needs breakout Shorts, not just more Shorts.**
  - For example: 3 Shorts at 1M each, or 30 at 100K.
  - Breakouts happen when the first second keeps people (engaged views 65% or more) and the idea is a proven format.
- **Watch hours are the safer second path.**
  - 4,000 h ≈ 60,000 views of a 10-minute video watched 4 minutes on average.
  - Shorts views do NOT count as watch hours, so we need long-form too.

## 2. Upload schedule
### Shorts: **2 a day**, every day, for 30 days (60 Shorts)
- Why 2: the study found 3 a day doesn't hurt each Short, and that half of the channels that broke 100K did it within their first 7 Shorts.
  - More tries means more chances at a hit.
  - We also need 20–30 Shorts to judge an idea fairly.
- Why not 3+: quality first. The first second and the idea decide 77% of views. Rushed Shorts would fail the mute test.
- Times: posting time made no difference in the data. Keep it simple: **12:00 and 19:00 (your local time)**, scheduled ahead in Studio by ChatGPT.
- Length: **25–35 s**, ending that loops into the opening.

### Long-form: **1 a week** (watch hours)
- Week 1–2: SMP story episode 1 (you record, I package: title, thumbnail, description) **or** a compilation.
- From about 15 battles: **"Every Trait Battle: Season 1"** (8–12 min). It reuses finished animation plus a narrator intro per battle and a running scoreboard.
- Every 2 weeks: a longer animated story (3–5 min, "What If You Trained for 10 Years?").

### Cross-posting (free extra reach)
- The same Short files go to **TikTok** and **Instagram Reels** the same day (ChatGPT uploads them).
- Their views don't count for YouTube, but the reach brings subscribers, and the comments tell us which traits people love.

## 3. Content mix (per week = 14 Shorts)
| Type | Per week | Why |
|---|---|---|
| Trait battles, escape/survival series (flood, cage, grave, pit, sinking ship) | 6 | strongest outlier pattern (prison 30.9M, chains 8.8M) and searched "who escapes" (+102%) |
| Trait battles, endurance/physical (hold on, lift, plank, climb) | 4 | "Don't let go" 5.8M, "Who holds on" 834K |
| Story-hook Shorts ("MOTIVATION Always Quits… Until THIS Happened", "What if you trained 10 years") | 2 | 3.8M / 2.1M outliers, "what if you trained" +203% |
| Test slot: a new idea or new trait (Ego, Talent, Luck, Anger) | 2 | keeps finding the next hit |
| **After any hit** (3x normal, about 3,300 views now) | replace the test slots with **5 more of the same type** | hits come in streaks (study) |

## 4. Rules for every Short (the hit checklist)
1. **Frame 1 passes the mute test:** the most extreme moment plus a 2–4 word stamp ("ONLY 1 GETS OUT"), then "20 SECONDS EARLIER".
2. 25–35 s; the ending loops into the opening.
3. Title from the searched patterns: "Obsession vs Discipline vs Motivation vs Ego: Who Escapes the X?" or a story hook. Score about 3 with vidIQ and keep the best.
4. A failure on a beat every 4–6 s, each with shake, flash and particles.
5. End card "WHICH ONE ARE YOU?" plus "Tag a friend who's MOTIVATION 💛". The pinned comment asks for tags. This targets the 0 shares.
6. Add it to the **"Trait Battles" playlist**.
7. Pack = FINAL_SHORT.mp4 + THUMBNAIL.png + UPLOAD_INFO.txt (ChatGPT adds phonk and uploads).

## 5. Weekly review (every Monday)
- vidIQ (about 10 credits a week): own videos and analytics. Track the **median views of the last 20 Shorts**, **engaged/views %**, and any 3x hits.
- Keep a simple table in PRODUCTION_STATE.md: Short, views at 48 h, engaged %, avg view %, shares.
- Decide: double down on the hit type, or swap the losing type. After 30 Shorts with no hit, change the idea, not the schedule.

## 6. Making 2 a day possible (production)
- Build a reusable **battle kit**: the 4-lane engine, cast with Ego, Talent, Luck and Anger added, camera, failure FX, end card, a template for the "earlier" cold open, and automatic pack export.
  - Then each new battle is a challenge file plus 10 voice lines, not a full rebuild.
- Batch: script 7 battles at once (vidIQ script guidance, free), make voices in one Kokoro run, render overnight one at a time (`--concurrency=2`).
- vidIQ credits (about 112 left, renewing on 2027-01-15): about 15 a week on title scores, 10 on the weekly review, the rest on outliers when a new series starts.

## 7. Milestones
| Date | Check |
|---|---|
| 2026-12-28 | 14 Shorts out; engaged/views at 60% or more on the new opening style |
| 2027-01-04 | first hit (3x normal); Season-1 compilation planned |
| 2027-01-20 | 60 Shorts; median views 3x what it is now; 2 long-form out |
| **before 2027-02-01** | if close to 10M Shorts views or 4,000 h, **apply under the old rules** |
| 2027-03-21 | 90-day window: target 3M Shorts views (early tier) |

## 8. First 14 days (2 a day)
| Day | 12:00 | 19:00 |
|---|---|---|
| 1 | Who Escapes the Flood? (script ready) | Discipline vs Talent: Who Actually Wins? |
| 2 | Who Escapes the Cage? | What If You Trained for 10 Years? |
| 3 | Who Holds On the Longest? Cliff | Anger vs Discipline: Who Breaks First? |
| 4 | Who Escapes the Sinking Ship? | MOTIVATION Always Quits… Until This Happened |
| 5 | Who Lifts 1,000 lb? (time-lapse) | Who Escapes the Grave? |
| 6 | Talent vs Luck vs Discipline vs Obsession | Who Escapes the Pit? |
| 7 | Who Survives the Storm Night? | test: Ego solo story |
| 8–14 | repeat the strongest 2 types from days 1–7 (by 48 h engaged %) | plus Season-1 long-form on day 14 |
