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
