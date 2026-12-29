# Every complaint from the independent reviews, and what happened to it

Reviewer: Gemini, watching and hearing the real video file, always with the same frozen question (`studio/knowledge/REVIEW_PROMPT.txt`), three rounds per version.
Scale check with the same question: a Short with 19.7 million views got 6, another reference channel got 4.

| Version | Overall, three rounds | Middle |
|---|---|---|
| v6 | - | 6 |
| v7 | 5, 5, 6 | 5 |
| v8 | 6, 5, 5 | 5 |

The total moves by one point on its own from round to round, so single scenes were also tested blind, old against new (`studio/tools/pair_review.mjs`, order shuffled, 4 rounds each).

| Scene | New wins | Old wins | Named fault in the old one | In the new one |
|---|---|---|---|---|
| Hug at the end | 4 | 0 | 4 of 4 | 0 of 4 |
| Giant's punch | 4 | 0 | 4 of 4 | 0 of 4 |
| Left, right dodges | 4 | 0 | 4 of 4 | 0 of 4 |
| Small shadow holding on | 4 | 0 | 4 of 4 | 0 of 4 |
| The night of the fire | 4 | 0 | 4 of 4 | 0 of 4 |

**v9 against v8**, the six scenes changed after the v8 review, same test:

| Scene | New wins | Old wins | Named fault in the old one | In the new one |
|---|---|---|---|---|
| Shadow runs, fire falls between them (0:02 to 0:06) | 4 | 0 | 4 of 4 | 0 of 4 |
| Countdown and dodges (0:12 to 0:20) | 4 | 0 | 4 of 4 | 0 of 4 |
| Noon (0:22) | 4 | 0 | 4 of 4 | 0 of 4 |
| Bracing for the hit (0:31) | 4 | 0 | 4 of 4 | 0 of 4 |
| Same hair (0:37) | 4 | 0 | 4 of 4 | 0 of 4 |
| Final blow (0:49) | 4 | 0 | 4 of 4 | 0 of 4 |

How much this proves: every question named the fault we had just fixed, so the test shows that the fault is gone. It does not show that the whole film is good. That is what the full review is for.

| Time | Complaint | Answer |
|---|---|---|
| 0:03 | sister vanishes, or gives the twist away | fixed: she is first seen running to the gate, after the shadow has gone |
| 0:05 | nobody can tell why she runs; fire covers her | fixed: a burning beam falls between them, she stands in front of the flames |
| 0:06 | face snaps from one expression to the next | fixed: an extra step between open and closed eyes |
| 0:07 | "Years later" starts on a still villain | improved: people flee and the shadow is already rising |
| 0:14 | clock says 11:55 | fixed: 11:59 |
| 0:15 | timer disappears while the villain poses | fixed: timer stays, his shadow attacks |
| 0:18 | star jumps without weight | fixed: slide and dive |
| 0:18 | girl vanishes during the dodges | fixed: she hides behind you in all three |
| 0:22 | hard shadows at noon | fixed: the sun casts none at noon |
| 0:22 | boy stands like a post | fixed: covers himself, stumbles back, sags in relief |
| 0:31 | frozen face with one hand on the cheek | fixed: arm up, head turns away, trembling |
| 0:37 | small shadow lets go and waves | fixed: it holds on, you kneel behind it, same hair side by side |
| 0:42 | shadow jumps to the ground and back | fixed: it never lets go; its band runs to her feet |
| 0:49 | punch without contact, giant thin as paper | fixed: wind-up, fist on the face, monster flies |
| 0:49 | girl vanishes | fixed: she stays beside you |
| 0:52 | last line too loud for the moment | fixed: recorded again, soft; won both blind listening tests |
| 0:56 | sister floats in the hug | fixed |
| all | "stiff puppets" | improved, not solved: our people are drawn joint figures. Movement still gets 4 |
| 0:09, 0:26 | girl shows only one shadow before the reveal | kept: showing two earlier would give the ending away |
| 0:26 | satchel changes side when he turns | kept: the drawing is mirrored |
| 0:49 | "red mesh glitch" (v6) | not real: checked frame by frame |
