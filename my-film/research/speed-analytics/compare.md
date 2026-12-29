# StudioCraft next to YouTube Studio

Both sides were read on December 24, 2026. YouTube Studio: about 12:54 (New York time), read only, in the director's Chrome. Google's reports: the numbers StudioCraft had stored at 9:10 that morning, newest reported day December 21. Public counters: 12:38 and 12:44.
StudioCraft's side was worked out with the new code (`lib/figures.mjs`) on a copy of the real database. The Studio pages were read once by hand and put into that copy. The automatic visit in Chrome has only been tried with a stand-in for Claude that hands out these saved pages.

## 1. The same days on both sides

This is the fair test: Google's reports against Studio for one and the same day.

| Day | Views Studio / reports | Engaged views | Watch time, minutes | Average view, seconds | Average watched |
|---|---|---|---|---|---|
| Dec 14 | 1,321 / 1,321 | 771 / 771 | 522 / 521 | 36 / 36 | 59.6% / 59.61% |
| Dec 16 | 974 / 974 | 311 / 311 | 156 / 155 | 25 / 25 | 82.5% / 82.5% |
| Dec 17 | 1,534 / 1,534 | 774 / 774 | 324 / 323 | 23 / 23 | 111.8% / 111.75% |
| Dec 18 | 2,477 / 2,477 | 1,202 / 1,202 | 588 / 587 | 25 / 25 | 63.9% / 63.87% |
| Dec 19 | 4,026 / 4,026 | 1,992 / 1,992 | 1,098 / 1,097 | 28 / 28 | 78.5% / 78.46% |
| Dec 20 | 2,568 / 2,568 | 1,419 / 1,419 | 780 / 780 | 29 / 29 | 64.1% / 64.08% |
| Dec 21 | 6,307 / 6,307 | 3,006 / 3,006 | 1,542 / 1,541 | 26 / 26 | 66.5% / 66.46% |
| Dec 22 | 5,062 / not reported yet | 2,404 / - | 1,950 / - | 37 / - | 60.3% / - |
| Dec 23 | 4,547 / not reported yet | 2,248 / - | 1,314 / - | 31 / - | 72.3% / - |

Sum check: Studio's 28 days (28,938 views) without December 22 and 23 are 19,329 views. Google's reports for November 26 to December 21: 19,329. The same.
Watch time differs by up to one minute a day, because Studio shows hours with one digit behind the point.

## 2. What the pages show

| Metric | YouTube Studio | StudioCraft shows | Its source | Difference | Why |
|---|---|---|---|---|---|
| Subscribers | 1,422 | 1,422 | YouTube Studio | none | YouTube's counter for programs only says 1,420 (rounded down). It is shown as the second number |
| Views, 28 days | 28,938 | 28,938 | YouTube Studio | none | The reports alone would say 19,334 for the 28 days until December 21 |
| Engaged views, 28 days | 14,191 | 14,191 | YouTube Studio | none | Reports until December 21: 9,543 |
| Watch time, 28 days | 138.6 h | 138.6 h | YouTube Studio | none | The old page said 84.1 h: that was right for the days until December 21 (5,048 minutes), but the page did not say so |
| Average view, 28 days | 0:30 | 0:30 | YouTube Studio | none | Reports until December 21: 0:27. It is not watch time divided by views, that gives a wrong 0:17 |
| Average watched, 28 days | 67.6% | 67.6% | YouTube Studio | none | |
| Stayed to watch, 28 days | 53.4% | 53.4% | YouTube Studio | none | Google's reports do not have it |
| New subscribers, 28 days | +45 | +45 | YouTube Studio | none | |
| Monthly audience | 11.1K | 11.1K, marked as rounded | YouTube Studio | none | Google's reports do not have it |
| Unique viewers, 28 days | 13,105 | 13,105 | YouTube Studio | none | Google's reports do not have it |
| Impressions, 28 days | 5,422 | 5,422 | YouTube Studio | none | Google's reports do not have it |
| Click rate, 28 days | 2.3% | 2.3% | YouTube Studio | none | Google's reports do not have it |
| Views, 7 days | 26.5K | 26,521 | YouTube Studio, sum of its days | none (rounded) | |
| Average view, 7 days | not read | 0:29, marked as estimate | our own average of Studio's days | - | Can be a few percent off |
| Views, 48 hours | 12,930 | 12,930 | YouTube Studio | none | Falls back to our own reads when Studio was not read |
| Likes, 28 days | 287 | 167 | Google's reports until December 21 | 120 | Other days. Studio's number is not on the pages that are read by themselves |
| Comments, 28 days | 16 | 11 | Google's reports until December 21 | 5 | Other days |
| Shares, 28 days | 2 | 2 | Google's reports until December 21 | none | |
| United States | 56.6% of views, until Dec 23 | 63.2% of views, until Dec 21 (*) | Google's reports | 6.6 points | Other days. For about 14% of the views Google names no country |
| Mobile phones | 46.0% of watch time | 62.0% of views (*) | Google's reports | cannot be compared | Studio's page counts watch time, StudioCraft counts views |

(*) These two rows come from the test questions of December 24 (`api-probe.json`), put into the copy by hand. The new daily reading of countries, devices, ages and so on (`groups()` in `lib/sync.mjs`) has only been tried with a pretend Google.

"Only One Jumps the Cliff" (Short), since it was published: views 2.1K in Studio, 2,102 in StudioCraft (public counter). Average view 0:22 and 0:22. Average watched 83% (Studio cuts it to a whole number), reports say 84.1%. Stayed to watch 58.9% and 58.9%.
"Uz1BcQOHKQY" (long video, 15:49), since it was published: views 70 and 70. Watch time 1.8 h and 1.8 h (108 minutes). Average view 1:39 on both. Impressions 1.3K and 1.3K, click rate 1.5% and 1.5%. Unique viewers 56 and 56.

"none" in the rows with the source YouTube Studio means: the page was read correctly. It is not a second, independent proof. The independent proof is part 1.

## 3. What was not compared

- The new groups of Google's reports have never been asked from the real Google by the new code: neither for the channel nor for single videos. For the channel the test questions of December 24 gave answers. For single videos the probe asked about a video without views and got empty lists.
- Income: the channel is not in the YouTube Partner Program. The page says that and shows no number.
- Qualified watch hours: only the Earn page has them (0 of 4,000, as of December 19). General watch time is never mixed with them.
