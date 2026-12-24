# Issue 1104: cheaper ways to find related issues

## In plain words

Background: three other ways of finding related issues were to be compared with the check `/sc:issue --create` runs today.

What each answer does: No answer needed.

Risks: the sample is small, so this shows no broad accuracy. Nothing is deployed.

Result: No arm is shown to replace the current check. The comparison is not complete (see Blockers).

## Read this first

This section is written by hand from the saved records; everything after it is generated. Its figures are in `figures.json` or the generated tables. "First step" means picking which issues are worth reading; "second step" means reading each picked issue and naming the relationship. The hold-out is the 29 new pairs.

### "Today's check" here ran on a stand-in model

The check in production asks for `claude-gw-tier2`, a shared name that several models can answer, including GLM, which was banned from testing. This study asked for `gpt-6.1-sol` only: for both steps of today's check and of word ranking, and for Jev's second step. The name `claude-gw-tier2` had answered as `gpt-6.1-sol` in an earlier probe. **Where the generated text calls `gpt-6.1-sol` "its model", that is wrong.** The other models behind the shared name were not measured, so every figure for "today's check" below is for `gpt-6.1-sol`.

### Recommendation

- **Keep the current check.** By the rule fixed before the run, no arm passes.
- **Jev came closest.** The independent result is 28 of 29 labelled targets on the hold-out. It also kept 14 of 14 at 382 and at 1,000 issues, but its limit was set from those same 14 pairs, so that was close to certain.
- **Next experiment:** change the Jev step (its questions or limit) and score the change, with today's second step, on newly labelled pairs under a new freeze. This hold-out has now been looked at, so it can no longer test a change.
- **Deploy nothing on this result.**

### Tokens: keep Jev and the large model apart

The fixed rule adds Jev tokens to large-model tokens, so the generated text shows Jev at 122% of today's check. Over the three deciding sets:

| Arm | Large-model input | Jev input |
|---|---|---|
| Current check | 106.7 million | none |
| Jev first step | 82.5 million (77%) | 48.0 million |
| Word ranking | 35.7 million (33%) | none |

Jev's list price is 0.042 USD per million input tokens, so its 48.0 million cost about 2.02 USD. No price is applied to the large model.

Jev replaces only the first step: a median of 1 to 2 seconds against 28 to 33. Its second step usually reads more issues than today's (medians 71, 107 and 74 against 54, 99 and 52; fewer on 18 of 57 pair runs), so large-model input falls by only about 23%.

### Jev's list against today's rulings

Today's check ruled 189 issues Overlap or Duplicate over the three sets, counted once per pair run.

- **On the list:** Jev's list holds 187 of them; word ranking's holds 156.
- **The two left out:** one is a filler issue from the other repository, so likely a wrong flag by today's check. The other (issue 675) was ruled Overlap among 382 issues and only Related in today's own run among 1,000.
- **Final ruling:** being on the list is not the same. With Jev as first step, the second step called 155 of the 189 Overlap or Duplicate again (90 of 117 on the hold-out), and 18 others that today's check did not.
- **Why they differ is unknown.** Today's check, word ranking and Jev use the same model in the second step. No arm was repeated on purpose, so its own variation is unknown. A rough hint only: today's check saw the same 14 new issues twice (among 382 and among 1,000 issues) and, filler issues aside, agreed on 33 such rulings and differed on 5.

### Jev's one miss: #1628 and #468

#1628 is a bug: the command that records the owner's answers refuses plain chat answers. #468 is filed as noise from repeated orchestration notices. The shared work is another request inside #468, for a ledger of open questions.

Jev reads only the one-line index entry of an issue, and that entry of #468 is about the notices and does not mention the ledger. Jev scored it 0.09 (limit 0.23), rank 253 of 657. Today's first step reads the same line, flagged it, and then ruled it Related, not Overlap. Both word lists lost it too. So it is a real miss, on a thin link.

### A stricter Jev limit (exploratory: chosen after seeing the data)

At 0.35 instead of 0.23 the hold-out list shrinks from a median of 107 issues to 58, but labelled targets are lost on every set:

| Set | Kept at 0.23 | Kept at 0.35 |
|---|---|---|
| 382 issues | 14 of 14 | 12 of 14 |
| Hold-out | 28 of 29 | 26 of 29 |
| 1,000 issues | 14 of 14 | 13 of 14 |
| 10,000 issues (10 measured) | 10 of 10 | 8 of 10 |

On the hold-out the shorter list holds 109 of today's 117 Overlap or Duplicate rulings, against 117.

### Review Panel: not measured in full, ruled out on tokens

- **What finished:** 4 of 14 pairs among 382 issues, none on the hold-out or at 1,000 issues. Its accuracy is unknown; all 4 finished pairs were found.
- **Cost:** on those 4 pairs it used 4.17 million input tokens a pair against 1.31 million for today's check, about 3 times as much.
- **Unfinished attempts:** 64 (55 and 9), using about 37.5 million tokens (37.1 million input). In 63, another model than the seat's answered, or more than one did; 1 call failed. There were 6 passes among 382 issues and 1 on the hold-out. The generated table counts fresh input only, so its figures are smaller.
- **Cause, as seen by the person running it:** the `muse-wonder-1.0` service refused requests as too fast (HTTP 429) and later on its subscription quota, and the local proxy switched to another model. The runner refused those answers. A panel that sends bursts to one model can hit this limit in real use too.

### Jev at 10,000 issues (first step only)

- **10 of 14 measured, 4 not run by decision.** Before that decision, those 4 were tried in five passes and refused with HTTP 402 (payment required).
- **Result on the 10:** every labelled target stayed on the list; the list held a median of 219.5 issues. The second step was not run, so there is no final ruling.
- **Cost:** a check used 1.15 million Jev tokens at 1,000 issues (measured), which projects to about 11.5 million at 10,000 (about 0.48 USD). The 10 measured checks at 10,000 averaged 10.5 million.
- **Jev over the whole study:** 153.3 million input tokens, 6.44 USD, of which 105.3 million on the ten 10,000-issue checks (probe and calibration requests not counted).

### Gaps in the 1,000 and 10,000 picture, filled by projection (not measured)

| Figure | Projected value | How |
|---|---|---|
| Review Panel, large-model input a check at 1,000 issues | 5.9 to 9.3 million | three seats times the generated projection for today's check |
| Jev arm, second-step large-model input at 10,000 | about 3.3 million, plus 11.5 million Jev | median 219.5 listed issues, same fit as the generated table |
| Word ranking, large-model input at 10,000 | about 0.6 million | its measured 1,000 figure; its lists are capped at 80 issues |

The generated table projects today's check at 13.3 to 31.1 million at 10,000. The fit is rough: at 1,000 issues the Jev arm measured 1.45 million, more than the fit would give.

### Leaner Jev requests (projected, not measured)

Today each issue gets four questions, and each question carries the issue's line again. None of these shapes was run.

| Shape | Jev tokens against now | Effect on labelled targets (382, hold-out, 1,000) |
|---|---|---|
| Each line once, the four questions pointing to it | about half (estimated from request size) | unknown: Jev would be asked differently |
| Only the "shared work" question, limit 0.23 | about a quarter | 12 of 14, 27 of 29, 12 of 14: fails the rule |
| "Shared work" first, the other three only when it reaches 0.05 | about 59% | same as now: 14, 28 and 14 |
| Word filter first, then Jev on at most 80 issues | a small fraction | 13 of 14, 19 of 29, 13 of 14: fails the rule |

The gate of 0.05 and the choice of first question were picked after seeing these data.

### Files and how to check them

- **Measurements:** `measurements.jsonl` holds one row for every arm, set and pair that was run (Review Panel pairs never started have none). The full `results.json` (4,710 lines, generated) is over the 1,000-line limit for committed generated files, so it is not committed; its sha256 is `3d1052b5c850d1926bc0e60c38e9b2ce6933a0739d1412c96abc562f68d9b3a3`. The raw records stay under `data/`, which is never committed, so only the machine that ran the study can rebuild this file.
- **Freeze:** `run.py`, `score.py` and `manifest.json` match the hashes in `freeze.json`. The commit it names is the one they were edited on top of; they were uncommitted when frozen.
- **Check:** `finish.py` runs the frozen `verify` and checks that the generated files hold what the records give. It does not check the hand-written figures in this section. `verify` alone now fails, because the panel and four Jev checks are unfinished and because of this section.

## Blockers

Blocker: the Review Panel arm has missing or unfinished records on s0, holdout, s1k, so the four-arm comparison is not complete.

## Measured results

Freeze 20261223T190601Z-1c0c58ea, commit 4b96cc382c099fe47756eb57a2416df38ddcc340, 8 parallel calls.

Found means the screen flagged the target and the judge gave it a kind other than None. It is retrieval, not a count of correct relationship classifications; the kinds given are listed apart. A pair is answered when its record is ok; an invalid reply is finished but neither found nor missed.

### s0: the 14 labelled pairs on the original snapshot

| Arm | Found, of answered pairs | Finished records | Missed (new to target) | Verdict |
|---|---|---|---|---|
| Current check | 14 of 14 | 14 of 14 | none recorded | reference |
| Word ranking | 13 of 14 | 14 of 14 | #992 to #487 | fail |
| Review Panel | 4 of 4 | 4 of 14 | none recorded | cannot pass, records not finished |
| Jev screen | 14 of 14 | 14 of 14 | none recorded | pass |

Ruling kind given to the target:

| Arm | Target flagged | Duplicate | Overlap | Related | Blocked by | Blocks | None |
|---|---|---|---|---|---|---|---|
| Current check | 14 | 0 | 4 | 8 | 2 | 0 | 0 |
| Word ranking | 13 | 0 | 4 | 8 | 1 | 0 | 0 |
| Review Panel | 4 | 0 | 1 | 3 | 0 | 0 | 0 |
| Jev screen | 14 | 0 | 4 | 10 | 0 | 0 | 0 |

Tokens (finished records):

| Arm | Input total | Fresh input | Cache write | Cache read | Output | Jev input | Jev output |
|---|---|---|---|---|---|---|---|
| Current check | 18,239,096 | 8,289,457 | 0 | 9,949,639 | 210,522 | not used | not used |
| Word ranking | 8,136,728 | 3,555,590 | 0 | 4,581,138 | 92,681 | not used | not used |
| Review Panel | 16,675,388 | 8,300,845 | 0 | 8,374,543 | 555,421 | not used | not used |
| Jev screen | 22,914,646 | 6,724,394 | 0 | 9,205,940 | 186,340 | 6,984,312 | 460,120 |

Time, summed over finished records:

| Arm | Screen | Judge | Total |
|---|---|---|---|
| Current check | 394.3 s (median 28.0 s) | 843.8 s (median 56.5 s) | 1246.5 s (median 85.3 s) |
| Word ranking | 356.1 s (median 23.9 s) | 557.8 s (median 39.4 s) | 916.9 s (median 62.8 s) |
| Review Panel | 335.0 s (median 83.3 s) | 729.0 s (median 173.0 s) | 1067.1 s (median 255.1 s) |
| Jev screen | 17.3 s (median 1.2 s) | 839.8 s (median 60.9 s) | 866.0 s (median 62.7 s) |

Failures, retries and served models:

| Arm | Records by status | Retries | Infrastructure-failure attempts (fresh input tokens) | Unavailable attempts (fresh input tokens) | Served models |
|---|---|---|---|---|---|
| Current check | ok 14 | 0 | none | none | gpt-6.1-sol |
| Word ranking | ok 14 | 0 | none | none | gpt-6.1-sol |
| Review Panel | ok 4, unavailable 10 | 3 | 1 (227,712) | 54 (16,623,223) | gpt-6.1-sol, gpt-6.1-terra, muse-ember-1.1, muse-wonder-1.0 |
| Jev screen | ok 14 | 0 | none | none | gpt-6.1-sol, jev-1.14.0 |

Per pair:

| Pair (new to target) | Current check | Word ranking | Review Panel | Jev screen |
|---|---|---|---|---|
| #444 to #339 | found (Overlap) | found (Overlap) | found (Overlap) | found (Overlap) |
| #600 to #263 | found (Related) | found (Related) | found (Related) | found (Related) |
| #601 to #263 | found (Related) | found (Related) | found (Related) | found (Related) |
| #687 to #668 | found (Related) | found (Related) | found (Related) | found (Related) |
| #771 to #716 | found (Overlap) | found (Overlap) | unavailable | found (Overlap) |
| #891 to #772 | found (Overlap) | found (Overlap) | unavailable | found (Overlap) |
| #918 to #816 | found (Related) | found (Related) | unavailable | found (Related) |
| #921 to #923 | found (Blocked by) | found (Related) | unavailable | found (Related) |
| #923 to #520 | found (Related) | found (Related) | unavailable | found (Related) |
| #975 to #923 | found (Blocked by) | found (Blocked by) | unavailable | found (Related) |
| #991 to #975 | found (Related) | found (Related) | unavailable | found (Related) |
| #992 to #487 | found (Related) | missed (not flagged) | unavailable | found (Related) |
| #1030 to #771 | found (Related) | found (Related) | unavailable | found (Related) |
| #723 to #702 | found (Overlap) | found (Overlap) | unavailable | found (Overlap) |

### holdout: new labelled pairs on today's issues

| Arm | Found, of answered pairs | Finished records | Missed (new to target) | Verdict |
|---|---|---|---|---|
| Current check | 29 of 29 | 29 of 29 | none recorded | reference |
| Word ranking | 19 of 29 | 29 of 29 | #1675 to #1140, #1633 to #721, #1628 to #468, #1623 to #919, #1623 to #793, #1479 to #429, #1478 to #429, #1468 to #429, #1263 to #716, #1104 to #963 | fail |
| Review Panel | not measured | 0 of 29 | not measured | cannot pass, records not finished |
| Jev screen | 28 of 29 | 29 of 29 | #1628 to #468 | fail |

Ruling kind given to the target:

| Arm | Target flagged | Duplicate | Overlap | Related | Blocked by | Blocks | None |
|---|---|---|---|---|---|---|---|
| Current check | 29 | 0 | 20 | 9 | 0 | 0 | 0 |
| Word ranking | 19 | 0 | 12 | 7 | 0 | 0 | 0 |
| Review Panel | not measured | not measured | not measured | not measured | not measured | not measured | not measured |
| Jev screen | 28 | 0 | 17 | 11 | 0 | 0 | 0 |

Tokens (finished records):

| Arm | Input total | Fresh input | Cache write | Cache read | Output | Jev input | Jev output |
|---|---|---|---|---|---|---|---|
| Current check | 62,219,325 | 27,033,197 | 0 | 35,186,128 | 692,494 | not used | not used |
| Word ranking | 18,993,267 | 8,237,765 | 0 | 10,755,502 | 229,337 | not used | not used |
| Review Panel | not measured | not measured | not measured | not measured | not measured | not used | not used |
| Jev screen | 71,224,222 | 18,884,631 | 0 | 27,479,504 | 548,553 | 24,860,087 | 1,674,402 |

Time, summed over finished records:

| Arm | Screen | Judge | Total |
|---|---|---|---|
| Current check | 875.4 s (median 29.9 s) | 2814.0 s (median 92.1 s) | 3719.2 s (median 117.8 s) |
| Word ranking | 720.3 s (median 24.5 s) | 1219.9 s (median 39.8 s) | 1946.4 s (median 64.6 s) |
| Review Panel | not measured | not measured | not measured |
| Jev screen | 57.1 s (median 1.9 s) | 2826.3 s (median 89.9 s) | 2914.7 s (median 92.9 s) |

Failures, retries and served models:

| Arm | Records by status | Retries | Infrastructure-failure attempts (fresh input tokens) | Unavailable attempts (fresh input tokens) | Served models |
|---|---|---|---|---|---|
| Current check | ok 29 | 6 | none | none | gpt-6.1-sol |
| Word ranking | ok 29 | 2 | none | none | gpt-6.1-sol |
| Review Panel | missing 20, unavailable 9 | 0 | none | 9 (2,876,141) | gpt-6.1-terra, muse-wonder-1.0 |
| Jev screen | ok 29 | 3 | none | none | gpt-6.1-sol, jev-1.14.0 |

Per pair:

| Pair (new to target) | Current check | Word ranking | Review Panel | Jev screen |
|---|---|---|---|---|
| #1675 to #1140 | found (Overlap) | missed (not flagged) | unavailable | found (Overlap) |
| #1634 to #721 | found (Overlap) | found (Overlap) | unavailable | found (Related) |
| #1633 to #923 | found (Overlap) | found (Overlap) | unavailable | found (Overlap) |
| #1633 to #721 | found (Overlap) | missed (not flagged) | unavailable | found (Overlap) |
| #1628 to #989 | found (Overlap) | found (Overlap) | unavailable | found (Overlap) |
| #1628 to #468 | found (Related) | missed (not flagged) | unavailable | missed (not flagged) |
| #1623 to #1140 | found (Overlap) | found (Overlap) | unavailable | found (Overlap) |
| #1623 to #919 | found (Overlap) | missed (not flagged) | unavailable | found (Overlap) |
| #1623 to #793 | found (Overlap) | missed (not flagged) | unavailable | found (Overlap) |
| #1623 to #716 | found (Overlap) | found (Overlap) | missing | found (Overlap) |
| #1620 to #980 | found (Related) | found (Related) | missing | found (Related) |
| #1593 to #1347 | found (Overlap) | found (Overlap) | missing | found (Overlap) |
| #1593 to #771 | found (Overlap) | found (Overlap) | missing | found (Overlap) |
| #1560 to #773 | found (Overlap) | found (Overlap) | missing | found (Overlap) |
| #1479 to #1384 | found (Related) | found (Related) | missing | found (Related) |
| #1479 to #429 | found (Overlap) | missed (not flagged) | missing | found (Overlap) |
| #1478 to #1384 | found (Related) | found (Overlap) | missing | found (Related) |
| #1478 to #429 | found (Overlap) | missed (not flagged) | missing | found (Overlap) |
| #1476 to #1384 | found (Overlap) | found (Overlap) | missing | found (Overlap) |
| #1474 to #1387 | found (Related) | found (Related) | missing | found (Related) |
| #1470 to #1387 | found (Overlap) | found (Overlap) | missing | found (Overlap) |
| #1470 to #1321 | found (Overlap) | found (Related) | missing | found (Overlap) |
| #1469 to #1269 | found (Related) | found (Overlap) | missing | found (Related) |
| #1468 to #1387 | found (Related) | found (Related) | missing | found (Related) |
| #1468 to #1384 | found (Related) | found (Related) | missing | found (Related) |
| #1468 to #429 | found (Overlap) | missed (not flagged) | missing | found (Related) |
| #1263 to #716 | found (Overlap) | missed (not flagged) | missing | found (Overlap) |
| #1104 to #971 | found (Overlap) | found (Related) | missing | found (Related) |
| #1104 to #963 | found (Related) | missed (not flagged) | missing | found (Related) |

### s1k: the 14 pairs among 1,000 issues

| Arm | Found, of answered pairs | Finished records | Missed (new to target) | Verdict |
|---|---|---|---|---|
| Current check | 14 of 14 | 14 of 14 | none recorded | reference |
| Word ranking | 13 of 14 | 14 of 14 | #992 to #487 | fail |
| Review Panel | not measured | 0 of 14 | not measured | cannot pass, records not finished |
| Jev screen | 14 of 14 | 14 of 14 | none recorded | pass |

Ruling kind given to the target:

| Arm | Target flagged | Duplicate | Overlap | Related | Blocked by | Blocks | None |
|---|---|---|---|---|---|---|---|
| Current check | 14 | 0 | 5 | 9 | 0 | 0 | 0 |
| Word ranking | 13 | 0 | 5 | 8 | 0 | 0 | 0 |
| Review Panel | not measured | not measured | not measured | not measured | not measured | not measured | not measured |
| Jev screen | 14 | 0 | 4 | 9 | 1 | 0 | 0 |

Tokens (finished records):

| Arm | Input total | Fresh input | Cache write | Cache read | Output | Jev input | Jev output |
|---|---|---|---|---|---|---|---|
| Current check | 26,237,150 | 11,560,168 | 0 | 14,676,982 | 254,265 | not used | not used |
| Word ranking | 8,524,773 | 3,846,652 | 0 | 4,678,121 | 101,706 | not used | not used |
| Review Panel | not measured | not measured | not measured | not measured | not measured | not used | not used |
| Jev screen | 36,391,564 | 8,181,820 | 0 | 12,064,768 | 213,421 | 16,144,976 | 1,343,744 |

Time, summed over finished records:

| Arm | Screen | Judge | Total |
|---|---|---|---|
| Current check | 486.4 s (median 32.5 s) | 889.1 s (median 54.2 s) | 1387.6 s (median 90.0 s) |
| Word ranking | 344.1 s (median 24.7 s) | 670.1 s (median 41.0 s) | 1016.8 s (median 65.8 s) |
| Review Panel | not measured | not measured | not measured |
| Jev screen | 30.1 s (median 2.1 s) | 1278.7 s (median 66.2 s) | 1321.6 s (median 69.1 s) |

Failures, retries and served models:

| Arm | Records by status | Retries | Infrastructure-failure attempts (fresh input tokens) | Unavailable attempts (fresh input tokens) | Served models |
|---|---|---|---|---|---|
| Current check | ok 14 | 1 | none | none | gpt-6.1-sol |
| Word ranking | ok 14 | 5 | none | none | gpt-6.1-sol |
| Review Panel | missing 14 | not measured | not measured | not measured | none recorded |
| Jev screen | ok 14 | 1 | none | none | gpt-6.1-sol, jev-1.14.0 |

Per pair:

| Pair (new to target) | Current check | Word ranking | Review Panel | Jev screen |
|---|---|---|---|---|
| #444 to #339 | found (Overlap) | found (Overlap) | missing | found (Overlap) |
| #600 to #263 | found (Related) | found (Related) | missing | found (Related) |
| #601 to #263 | found (Related) | found (Related) | missing | found (Related) |
| #687 to #668 | found (Related) | found (Related) | missing | found (Related) |
| #771 to #716 | found (Overlap) | found (Overlap) | missing | found (Overlap) |
| #891 to #772 | found (Overlap) | found (Overlap) | missing | found (Overlap) |
| #918 to #816 | found (Related) | found (Related) | missing | found (Related) |
| #921 to #923 | found (Overlap) | found (Overlap) | missing | found (Blocked by) |
| #923 to #520 | found (Related) | found (Related) | missing | found (Related) |
| #975 to #923 | found (Related) | found (Related) | missing | found (Related) |
| #991 to #975 | found (Related) | found (Related) | missing | found (Related) |
| #992 to #487 | found (Related) | missed (not flagged) | missing | found (Related) |
| #1030 to #771 | found (Related) | found (Related) | missing | found (Related) |
| #723 to #702 | found (Overlap) | found (Overlap) | missing | found (Overlap) |

### s10k: the 14 pairs among 10,000 issues (never decides)

| Arm | Found, of answered pairs | Finished records | Missed (new to target) | Verdict |
|---|---|---|---|---|
| Word ranking | not measured | 14 of 14 | not measured | not used |
| Jev screen | not measured | 10 of 14 | not measured | not used |

Ruling kind given to the target:

| Arm | Target flagged | Duplicate | Overlap | Related | Blocked by | Blocks | None |
|---|---|---|---|---|---|---|---|
| Word ranking | not measured | not measured | not measured | not measured | not measured | not measured | not measured |
| Jev screen | 10 | not measured | not measured | not measured | not measured | not measured | not measured |

Tokens (finished records):

| Arm | Input total | Fresh input | Cache write | Cache read | Output | Jev input | Jev output |
|---|---|---|---|---|---|---|---|
| Word ranking | no model call | no model call | no model call | no model call | no model call | no model call | no model call |
| Jev screen | 105,254,760 | 0 | 0 | 0 | 0 | 105,254,760 | 10,151,060 |

Time, summed over finished records:

| Arm | Screen | Judge | Total |
|---|---|---|---|
| Word ranking | no model call | no model call | no model call |
| Jev screen | 158.8 s (median 15.8 s) | not run | 158.9 s (median 15.8 s) |

Failures, retries and served models:

| Arm | Records by status | Retries | Infrastructure-failure attempts (fresh input tokens) | Unavailable attempts (fresh input tokens) | Served models |
|---|---|---|---|---|---|
| Word ranking | ok 14 | 0 | none | none | none recorded |
| Jev screen | infra 4, ok 10 | 0 | 20 (not measured) | none | jev-1.14.0 |

Per pair:

| Pair (new to target) | Word ranking | Jev screen |
|---|---|---|
| #444 to #339 | kept by the lists | flagged (screen only) |
| #600 to #263 | kept by the lists | flagged (screen only) |
| #601 to #263 | kept by the lists | flagged (screen only) |
| #687 to #668 | kept by the lists | flagged (screen only) |
| #771 to #716 | kept by the lists | flagged (screen only) |
| #891 to #772 | kept by the lists | flagged (screen only) |
| #918 to #816 | kept by the lists | flagged (screen only) |
| #921 to #923 | kept by the lists | flagged (screen only) |
| #923 to #520 | lost by both lists | flagged (screen only) |
| #975 to #923 | kept by the lists | flagged (screen only) |
| #991 to #975 | kept by the lists | infra |
| #992 to #487 | lost by both lists | infra |
| #1030 to #771 | kept by the lists | infra |
| #723 to #702 | kept by the lists | infra |

## Word-ranking retention, before any model call

| Set | List | Targets kept | Targets lost |
|---|---|---|---|
| s0 | full text | 12 of 14 | #923 to #520, #992 to #487 |
| s0 | index line | 11 of 14 | #771 to #716, #918 to #816, #992 to #487 |
| s0 | union | 13 of 14 | #992 to #487 |
| holdout | full text | 16 of 29 | #1675 to #1140, #1634 to #721, #1633 to #721, #1628 to #468, #1623 to #919, #1623 to #793, #1479 to #429, #1478 to #429, #1468 to #1384, #1468 to #429, #1263 to #716, #1104 to #971, #1104 to #963 |
| holdout | index line | 10 of 29 | #1675 to #1140, #1633 to #721, #1628 to #468, #1623 to #919, #1623 to #793, #1623 to #716, #1593 to #1347, #1593 to #771, #1560 to #773, #1479 to #1384, #1479 to #429, #1478 to #1384, #1478 to #429, #1476 to #1384, #1474 to #1387, #1470 to #1387, #1468 to #429, #1263 to #716, #1104 to #963 |
| holdout | union | 19 of 29 | #1675 to #1140, #1633 to #721, #1628 to #468, #1623 to #919, #1623 to #793, #1479 to #429, #1478 to #429, #1468 to #429, #1263 to #716, #1104 to #963 |
| s1k | full text | 12 of 14 | #923 to #520, #992 to #487 |
| s1k | index line | 11 of 14 | #771 to #716, #918 to #816, #992 to #487 |
| s1k | union | 13 of 14 | #992 to #487 |
| s10k | full text | 12 of 14 | #923 to #520, #992 to #487 |
| s10k | index line | 11 of 14 | #771 to #716, #923 to #520, #992 to #487 |
| s10k | union | 12 of 14 | #923 to #520, #992 to #487 |

## Review Panel seats, each on its own screen and rulings

| Set | Seat | Finished records | Found by this seat |
|---|---|---|---|
| s0 | muse-wonder-1.0 | 4 | 4 |
| s0 | gpt-6.1-sol | 4 | 4 |
| s0 | muse-ember-1.1 | 4 | 4 |

## Jev probabilities

| Set | Targets measured | Lowest target score | Median target score | Worst target rank | Median issues kept | Issues asked about |
|---|---|---|---|---|---|---|
| s0 | 14 | 0.260 | 0.760 | 52 | 70.5 | 381 |
| holdout | 29 | 0.090 | 0.720 | 253 | 107 | 657 |
| s1k | 14 | 0.280 | 0.770 | 62 | 74 | 999 |
| s10k | 10 | 0.270 | 0.805 | 176 | 219.5 | 9,999 |

## Projected, not measured

The current check at larger sizes, from the fit of the research report (125,600 input tokens per screen of 100 issues, 82,900 per judge, 5.5 flagged issues per judge). The low case keeps 47 flagged issues, the high case 12.3 percent. The panel rows are the current check times the number of seats; their flagged and judge counts are per seat.

| Arm | Issues | Case | Flagged | Judges | Screen input | Judge input | Input total | Kind |
|---|---|---|---|---|---|---|---|---|
| Current check | 1,000 | low | 47 | 8.5 | 1,256,000 | 708,418 | 1,964,418 | projected |
| Current check | 1,000 | high | 123 | 22.4 | 1,256,000 | 1,853,945 | 3,109,945 | projected |
| Current check | 10,000 | low | 47 | 8.5 | 12,560,000 | 708,418 | 13,268,418 | projected |
| Current check | 10,000 | high | 1,230 | 223.6 | 12,560,000 | 18,539,455 | 31,099,455 | projected |
| Review Panel | 10,000 | low | 47 | 8.5 | 37,680,000 | 2,125,254 | 39,805,254 | projected |
| Review Panel | 10,000 | high | 1,230 | 223.6 | 37,680,000 | 55,618,365 | 93,298,365 | projected |

## How the sets were built

- s0: the 14 labelled pairs of issue 963 on its 382-issue snapshot (archive sha256 0270d8ffa7fb1f2b28b0b04de45eb92fbd89d5ee96d1234be6ac7049dce6ca72).
- Description of the new issue: title, a full stop, then the first 600 characters of the body as fetch_candidates.clean returns it; issue and pull request numbers removed; under the template heading (prepare.py of the issue 963 measurement).
- holdout: 29 pairs from today's IronbellyOrg/IronClaude issues, proposed from explicit markers in issue bodies and kept only when two independent readers both said yes; none of the 14 and no dropped pair.
- s1k and s10k: the s0 snapshot plus issues of anthropics/claude-code created before 2026-12-01, numbers offset by 1,000,000 (1,000 and 10,000 issues).

## Model and panel selection

- Current check: the `issue-judge-t2` agent text and its model claude-gw-gpt-6.1-sol. Word ranking and Jev use the same judge.
- Panel: 3 seats, as `superclaude review panel resolve --run-id issue-1104-research --env gateway` named them at probe time.
- Jev: jev-1.14.0, 4 yes/no questions per existing issue; an issue is kept when any of them reaches 0.23. The threshold was set from the development pairs alone, before the freeze.
- Hold-out readers: claude-gw-tier1b.

## Cache treatment

Input total is fresh input plus cache write plus cache read plus Jev input. Cache reads are counted in full, caches were not controlled, each count is shown apart and no price is applied.

## Limitations

- There are 14 labelled positive pairs (plus 29 hold-out pairs) and no negative pairs.
- Hold-out labels lean towards what the current check finds, because many overlap lines in issue bodies were written by it.
- The word-ranking union was chosen after seeing the 14 answers, so only the hold-out is independent evidence for it.
- Headless calls differ from the production subagent.
- Distractors from another project are easier than same-project issues.
- There is no 10,000-issue run of the full check; those figures are projected.
- The served-model check reads only Claude's own output.
- For the current check and the panel, a target in a full part of 100 is read in the same part in s1k as in s0 (one in the last part gains about 19 filler issues), so s1k mostly measures added cost, added flags and ranking competition, not a harder screen.
- The runner asks panel seats one after another, so the panel's time is the sum over its seats. A panel pair left unfinished keeps only summed counts.
- Word-ranking time does not include building the two rankings.
- Jev's threshold was chosen on the same pairs that s0, s1k and s10k use, so only the hold-out is independent evidence for it.
- Each Jev question carries the existing issue's line, so a line is counted once per question in Jev's input tokens, which the ranking adds up.
- Only the labelled target has a known answer, so Jev's probabilities cannot be checked for how often they are right.
- Time is indicative only and is not projected to larger repositories.

## Recommendation

No arm passed the winner rule. Keep the current check.

A pair run is one pair on one of s0, holdout and s1k. s1k repeats the s0 pairs, so these counts are larger than the number of different pairs.

- Current check: found 57 of 57 answered pair runs, 106,695,571 input tokens.
- Word ranking: found 45 of 57 answered pair runs, 35,654,768 input tokens (33% of the current check).
- Review Panel: found 4 of 4 answered pair runs, 53 of 57 records not finished, 16,675,388 input tokens over the 4 finished records.
- Jev screen: found 56 of 57 answered pair runs, 130,530,432 input tokens (122% of the current check).

Next experiment: Jev screen came closest of the arms with every record finished (most targets found, then fewest input tokens). Look at the pairs it missed or answered invalidly, change it, and score the change on newly labelled pairs under a new freeze.

Deploy nothing on this result: these few positive pairs cannot show broad accuracy, and false flags are not measured.
