# Complexity framework: the re-score evidence

[complexity-framework.md](./complexity-framework.md) scores a piece of work on seven factors and turns the sum into a band. Its Labelled set (36 closed issues, 24 to fit the cutoffs and 12 held out) was scored by one agent, and the labels are also one agent's reading. This page keeps the evidence of three re-scores that test that: 5 fit items scored again blind by a scorer of the same model family, and all 12 holdout items scored by a scorer of another model family. It is the evidence behind the Agreement section of the framework and behind gates 3 and 5 of [complexity-evaluator-evaluation.md](./complexity-evaluator-evaluation.md).

**Status: a record of three re-scores run on 2026-12-01 for issue 923. It changes no score, no band and no cutoff.** The figures are copied from the two working records of the run; no figure was re-derived for this page.

## What was run

Three runs, each by a fresh scorer that read two files only: the framework text and the item fields.

- **Run 1, blind re-score of 5 fit items** (545, 463, 703, 826 and 323), by a fresh subagent of the same model family as the first scorer. The items were picked by hand to spread the kinds and the three reference bands, knowing their labels. All five are fit items.
- **Run 2, holdout batch 1** (290, 320, 324, 375 and 387), the 5 lowest-numbered of the 12 holdout items, by `gpt-6.1-sol`, a different model family.
- **Run 3, holdout batch 2** (438, 551, 571, 573, 607, 610 and 926), the other 7 holdout items, by `gpt-6.1-sol` in a separate run with no shared memory with run 2.

The holdout items were taken by a fixed rule (the lowest numbers first, then the rest), not by label.

What the scorers saw: the framework text cut off before "Bands" (lines 1 to 203 of the framework document), so no cutoffs, no labelled-set table, no reference bands and no earlier scores; and, for each item, the same fields the first scorer had (number, title, type, labels, body size, referenced issues, areas named in the body, and the body). They scored the seven factors only. The bands were computed afterwards with `band()` from `scripts/complexity_facts.py`, the same function that gave the table's computed bands. Blindness is an instruction and is not enforced: the scorers had a file tool that can open any file, and each reported that it read only the two files.

Hashes (sha256) of the inputs:

| File | sha256 |
|---|---|
| `framework.md` (the framework text the scorers read) | `fda51f68bf71fdb5e3206bd1d481bcffa9068147a36fd8634c65daf4693b236d` |
| `items-blind.json` (run 1) | `2e7a227046a441cd4b939b32d645095461ddd09b1a1c42d806a371b0594c97f4` |
| `items-holdout-a.json` (run 2) | `d6c07592ae09bdcddb48241065f2a10d484d3ea1ec10fa8da8ecc72bc79ddf27` |
| `items-holdout-b.json` (run 3) | `1158f89392f84ca6812b5f11409215bb971f7255a6196762aa7892c24d588b88` |

The raw inputs, the three score files, the two comparison scripts and the two blocks of proxy-log lines are kept in `.dev/issues/923/rescore/`, with a `hashes.txt` that `sha256sum -c` checks. From the repository root, two commands reproduce the figures the scripts print:

```
uv run python .dev/issues/923/rescore/compare.py
uv run python .dev/issues/923/rescore/compare-all12.py
```

`compare.py` prints the blind run: the per-item rows and the closing lines `blind=script 4 / 5`, `blind=reference 2 / 5`, `script=reference 3 / 5`, `blind within1 of reference 5 / 5`, `blind within1 of script 5 / 5` and `factors exact 27 / 35  within1 34 / 35`. `compare-all12.py` prints the totals for the 12 holdout items: the `all 12` block, the per-factor differences, the by-reference-band counts and the sorted sums. The figures that treat a computed Trivial as Simple in the blind run, the per-item rows of holdout batch 1, and the 17-item per-factor counts are not printed by these scripts; they are taken from the two working records.

## Blind re-score of 5 fit items (545, 463, 703, 826, 323)

The five items cover all five kinds (bug, question, task, decision, feature) and all three reference bands (Simple 545 and 463, Medium 703, Complex 826 and 323). They were picked by hand, with their labels in view, only to spread the bands.

Order of factors: Size, Breadth, Unknowns, Consequence, Coupling, Authority, Options. "orig" is the first scorer's row in the framework table; "blind" is this re-score.

| item | kind | blind scores | sum | orig scores | sum | factors equal | factors within 1 |
|---|---|---|---|---|---|---|---|
| 323 | feature | 3 2 2 2 1 2 3 | 15 | 3 3 3 2 0 2 3 | 16 | 4 of 7 | 7 of 7 |
| 545 | bug | 1 1 0 0 1 0 0 | 3 | 1 3 0 0 1 0 0 | 5 | 6 of 7 | 6 of 7 |
| 826 | decision | 1 2 1 2 3 2 2 | 13 | 1 2 1 2 3 2 2 | 13 | 7 of 7 | 7 of 7 |
| 463 | question | 2 1 3 1 0 0 2 | 9 | 2 1 3 1 0 0 2 | 9 | 7 of 7 | 7 of 7 |
| 703 | task | 2 2 0 1 2 0 1 | 8 | 2 3 1 1 3 1 1 | 12 | 3 of 7 | 7 of 7 |
| all | | | | | | 27 of 35 | 34 of 35 |

Where the two scorers differ (8 factor values of 35):

- 323: Breadth 2 against 3, Unknowns 2 against 3, Coupling 1 against 0.
- 545: Breadth 1 against 3, the one difference of 2. The body names four areas (`cli`, `cli/recommend`, `docs`, `skills/sc-recommend`); the first scorer counted them, the blind scorer counted the one area where the edit happens (`cli/recommend`).
- 703: Breadth 2 against 3, Unknowns 0 against 1, Coupling 2 against 3, Authority 0 against 1.
- 826 and 463: all seven factors identical to the first scorer's.

Trivial is a floor below Simple. The framework counts a computed Trivial as agreeing with a reference Simple, and in the GitHub Complexity field it is Simple. Both readings are shown.

| item | kind | blind band | script band (orig scores) | reference band (label) | blind = script | blind = label |
|---|---|---|---|---|---|---|
| 323 | feature | Complex (15) | Complex (16) | Complex | yes | yes |
| 545 | bug | Trivial (3) | Simple (5) | Simple | no; yes if Trivial counts as Simple | no; yes if Trivial counts as Simple |
| 826 | decision | Medium (13) | Medium (13) | Complex | yes | no (one band low) |
| 463 | question | Medium (9) | Medium (9) | Simple | yes | no (one band high) |
| 703 | task | Medium (8) | Medium (12) | Medium | yes | yes |

| Comparison | Strict | With Trivial counted as Simple | Within one band |
|---|---|---|---|
| blind band against script band | 4 of 5 | 5 of 5 | 5 of 5 |
| blind band against label | 2 of 5 | 3 of 5 | 5 of 5 |
| script band against label (same 5 items) | 3 of 5 | 3 of 5 | 5 of 5 |

What it means:

1. All 5 blind bands are within one band of the table, both the script band and the label. The scores differ by at most 1 on 34 of 35 factor values and by 2 on one (545 Breadth).
2. Scoring from the text is fairly repeatable on this sample: the blind scorer reproduced the first scorer's band on 4 of 5 items strictly and 5 of 5 counting Trivial as Simple. Both scorers are the same kind of model reading the same prepared fields, so this shows consistency of one instrument, not independence.
3. The weak point is the labels against the bands, not the scoring. The two misses against the label are 826 (label Complex, both scorers Medium) and 463 (label Simple, both scorers Medium), and the scores were identical, so a re-score would not have fixed them.
4. Two sums sit on a cutoff: 323 sums to 15, exactly the Complex cutoff, and 545 sums to 3, exactly the Trivial limit. A one-point disagreement between scorers moves an item across a band there.
5. Breadth differed on 3 of 5 items (323, 545, 703). On 545 the cause is a reading question the framework did not settle: whether Breadth counts the areas the body names or only the area where the edit happens. The later holdout run showed that "Breadth is the least stable factor" is too strong: Unknowns also differs, on more items.
6. No change to the bands or cutoffs is indicated. Five fit items do not test the cutoffs.

## Holdout re-score by another model family

### Which model served it

The scorer was run through the local gateway proxy with the alias `claude-gw-gpt-6.1-sol`, which the proxy maps to the real id `gpt-6.1-sol`. The proxy logs to `/home/coder/.cache/ccsession/proxy.log`. The lines of each run are below, with the lines for the session's own Claude models left out; in both windows no line named any other model.

Batch 1 (log lines 18626 to 18685, 2026-12-01T07:28:09 to 07:29:30; 20 of its 60 lines are for `gpt-6.1-sol`):

```
2026-12-01T07:28:09 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-12-01T07:28:12 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:28:12 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:28:12 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-12-01T07:28:12 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:28:12 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-12-01T07:28:39 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-12-01T07:28:44 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:28:44 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:29:11 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:29:11 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:29:14 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-12-01T07:29:18 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:29:18 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:29:20 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:29:20 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:29:28 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:29:28 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:29:30 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:29:30 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
```

Batch 2 (log lines 19080 to 19172, 07:37:11 to 07:38:35; 25 of its 93 lines are for `gpt-6.1-sol`; the window ends when the scorer's result came back, so the last lines may include a few after it finished):

```
2026-12-01T07:37:11 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-12-01T07:37:13 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:37:13 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:37:17 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:37:17 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:37:18 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-12-01T07:37:18 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:37:18 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-12-01T07:37:26 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:37:26 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:37:26 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:37:30 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:37:30 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:37:33 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:37:33 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:37:41 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-12-01T07:37:49 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:37:49 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:38:09 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:38:09 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:38:19 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-12-01T07:38:27 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:38:27 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T07:38:35 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T07:38:35 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
```

Reading: in both windows the proxy swapped the alias for the real id on 5 requests, and every response from the aliased path says `backend served model=gpt-6.1-sol`. There is no fallback, failure, cooldown or other-model line in either window, although the proxy's named-model path can fall back to other models of the same tier. Counts: batch 1 has 5 `REQUEST`, 7 `RESPONSE` and 8 `TIER tier2` lines for `gpt-6.1-sol`; batch 2 has 5 `REQUEST`, 9 `RESPONSE` and 11 `TIER tier2` lines.

Limits of this evidence: the scorer is recorded as served by `gpt-6.1-sol` per the proxy log, with no fallback line and no run id in the log. The log has no session or agent id, so the `REQUEST alias=` lines are attributed to these runs because they are the only aliased requests near the window. The `RESPONSE` and `TIER` counts are higher than the `REQUEST` counts, so some `gpt-6.1-sol` answers in a window may belong to other sessions using tier 2, or to retries of the same run, and they cannot be separated. Each scorer run made 2 tool calls.

### Batch 1 (290, 320, 324, 375, 387)

| item | kind | new scores | sum | orig scores | sum | factors equal | within 1 |
|---|---|---|---|---|---|---|---|
| 290 | decision | 2 2 2 2 0 3 2 | 13 | 1 2 2 2 0 3 2 | 12 | 6 of 7 | 7 of 7 |
| 320 | question | 3 3 3 2 2 0 0 | 13 | 3 3 3 1 2 0 1 | 13 | 5 of 7 | 7 of 7 |
| 324 | task | 2 1 3 2 0 1 2 | 11 | 2 3 2 2 0 2 3 | 14 | 3 of 7 | 6 of 7 |
| 375 | feature | 2 0 3 2 0 1 2 | 10 | 2 2 2 2 0 0 2 | 10 | 4 of 7 | 6 of 7 |
| 387 | bug | 2 1 2 2 2 0 1 | 10 | 2 1 1 2 2 0 1 | 9 | 6 of 7 | 7 of 7 |
| all | | | | | | 24 of 35 | 33 of 35 |

The 11 differing values (new minus orig): 290 Size +1; 320 Consequence +1, Options -1; 324 Breadth -2, Unknowns +1, Authority -1, Options -1; 375 Breadth -2, Unknowns +1, Authority +1; 387 Unknowns +1. Two differences are of 2 (324 and 375, both Breadth).

| item | kind | new band | script band (orig scores) | reference band (label) | new = script | new = label |
|---|---|---|---|---|---|---|
| 290 | decision | Medium (13) | Medium (12) | Medium | yes | yes |
| 320 | question | Medium (13) | Medium (13) | Medium | yes | yes |
| 324 | task | Medium (11) | Medium (14) | Simple | yes | no (one band high) |
| 375 | feature | Medium (10) | Medium (10) | Medium | yes | yes |
| 387 | bug | Medium (10) | Medium (9) | Simple | yes | no (one band high) |

Batch 1 alone: new = script 5 of 5, new = label 3 of 5, script = label 3 of 5, all within one band.

Breadth notes of the scorer: it counted areas the work must examine for 290 and 320 (decision and question), only the one named area `.serena` for 324 (it said the text gives no paths for the work), and no area for 375 ("rather than guessing edit targets"). The last departs from the framework's gap rule ("score the higher of the two nearest anchors", which would be 1); the first scorer gave 375 a 2.

### Batch 2 (438, 551, 571, 573, 607, 610, 926)

| item | kind | new scores | sum | orig scores | sum | factors equal | within 1 |
|---|---|---|---|---|---|---|---|
| 438 | feature | 2 2 2 2 2 1 2 | 13 | 2 2 2 2 2 0 2 | 12 | 6 of 7 | 7 of 7 |
| 551 | decision | 2 2 2 2 1 3 3 | 15 | 2 2 2 2 1 3 3 | 15 | 7 of 7 | 7 of 7 |
| 571 | decision | 3 3 2 2 3 3 2 | 18 | 2 3 2 3 3 3 3 | 19 | 4 of 7 | 7 of 7 |
| 573 | question | 2 3 1 1 2 0 1 | 10 | 2 3 2 1 2 1 1 | 12 | 5 of 7 | 7 of 7 |
| 607 | bug | 3 2 2 2 0 1 1 | 11 | 3 3 1 2 0 0 2 | 11 | 3 of 7 | 7 of 7 |
| 610 | task | 0 1 2 1 3 0 2 | 9 | 0 2 0 0 1 0 1 | 4 | 2 of 7 | 5 of 7 |
| 926 | feature | 2 3 2 2 1 1 1 | 12 | 2 3 2 2 1 1 1 | 12 | 7 of 7 | 7 of 7 |
| all | | | | | | 34 of 49 | 47 of 49 |

The 15 differing values (new minus orig): 438 Authority +1; 571 Size +1, Consequence -1, Options -1; 573 Unknowns -1, Authority -1; 607 Breadth -1, Unknowns +1, Authority +1, Options -1; 610 Breadth -1, Unknowns +2, Consequence +1, Coupling +2, Options +1. Two differences are of 2, both on item 610 (Unknowns and Coupling). 610 is the one item where the two scorers read the text very differently (sum 4 against 9): the new scorer read "required baseline order" as work that must be done in a fixed order with other work (Coupling 3) and the keyword-table treatment as unverified (Unknowns 2).

| item | kind | new band | script band (orig scores) | reference band (label) | new = script | new = label |
|---|---|---|---|---|---|---|
| 438 | feature | Medium (13) | Medium (12) | Complex | yes | no (one band low) |
| 551 | decision | Complex (15) | Complex (15) | Complex | yes | yes |
| 571 | decision | Complex (18) | Complex (19) | Complex | yes | yes |
| 573 | question | Medium (10) | Medium (12) | Simple | yes | no (one band high) |
| 607 | bug | Medium (11) | Medium (11) | Medium | yes | yes |
| 610 | task | Medium (9) | Simple (4) | Medium | no (Medium against Simple) | yes |
| 926 | feature | Medium (12) | Medium (12) | Complex | yes | no (one band low) |

Batch 2 alone: new = script 6 of 7, new = label 4 of 7, script = label 3 of 7, all within one band.

Breadth notes of the scorer: for the first six items it counted areas the work must examine, the way the framework's text reads ("touches or must look at"): 438 commands and `skills/sc-issue-protocol`; 551 hooks and cli; 571 twelve areas; 573 thirteen named inspection areas with no edits; 607 `skills/ccsession-tag` and cli (the helper-packaging check); 926 four areas "including historical references that must be inspected but preserved". For 610 it counted only the one body-named work area, `skills/sc-troubleshoot-protocol`.

## Totals for all 12 holdout items

Scorer `gpt-6.1-sol`, one run per item. "script band" is the band from the first scorer's table row. Trivial would count as Simple; no item in either column was Trivial.

| Comparison | Agree | Within one band |
|---|---|---|
| new band against script band | 11 of 12 (all but 610) | 12 of 12 |
| new band against label | 7 of 12 | 12 of 12 |
| script band against label (the table's holdout agreement) | 6 of 12 | 12 of 12 |
| factor values equal to the first scorer's | 58 of 84 | 80 of 84 within 1 |

By reference band, with the band each scorer gave:

| label | items | new band: Simple / Medium / Complex | script band: Simple / Medium / Complex |
|---|---|---|---|
| Simple | 3 (324, 387, 573) | 0 / 3 / 0 | 0 / 3 / 0 |
| Medium | 5 (290, 320, 375, 607, 610) | 0 / 5 / 0 | 1 / 4 / 0 |
| Complex | 4 (438, 551, 571, 926) | 0 / 2 / 2 | 0 / 2 / 2 |
| all | 12 | 0 / 10 / 2 | 1 / 9 / 2 |

New sums for all 12, sorted: 9, 10, 10, 10, 11, 11, 12, 13, 13, 13, 15, 18.

Per factor, over the 12 holdout items (items where the new score differs from the first scorer's; "by 2" counts differences of 2 or more):

| Factor | differs | by 2 | new higher / lower |
|---|---|---|---|
| Size | 2 | 0 | 2 / 0 |
| Breadth | 4 (324, 375, 607, 610) | 2 (324, 375) | 0 / 4 |
| Unknowns | 6 (324, 375, 387, 573, 607, 610) | 1 (610) | 5 / 1 |
| Consequence | 3 | 0 | 2 / 1 |
| Coupling | 1 (610) | 1 (610) | 1 / 0 |
| Authority | 5 | 0 | 3 / 2 |
| Options | 5 | 0 | 1 / 4 |

Adding the same-family re-score of 5 fit items, over all 17 items re-scored in the three runs: Unknowns differed on 8, Breadth on 7 (by 2 on three: 545, 324, 375), Authority on 6, Options on 5, Consequence on 3, Coupling on 3 (by 2 on one: 610), Size on 2.

## What it means

1. **The holdout check the framework asked for is met on all 12.** Every new band is within one band of both the script band and the label. The new band equals the script band on 11 of 12; the exception, 610, is the item where the two scorers read the text very differently (sum 9 against 4). 58 of 84 factor values are equal and 80 of 84 are within 1.
2. **The Simple end is not reproduced; the Complex end half is.** All 3 holdout items labelled Simple (324, 387, 573) came out Medium from both scorers (0 of 3). Of the 4 labelled Complex, 551 and 571 came out Complex and 438 and 926 came out Medium (2 of 4). All 5 labelled Medium came out Medium from the new scorer (5 of 5). The new scorer gave no item Simple, and its lowest sum is 9, so with the current cutoffs the Simple band is almost never reached from the text: in the whole table 26 of 36 computed bands are Medium, and 10 of the 12 here. The earlier statement that Simple labels come out Medium (7 of the 9 Simple-labelled items in the table) is confirmed on holdout items by a scorer from another family.
3. **The misses are label against band, not scoring noise.** Two families give the same band on 11 of 12 items, so a re-score does not fix the 5 misses against the label. Reading the evidence column of the table for them: the Simple labels of 324 and 387 rest on "none reached" (no outcome criterion fired, so Simple is the default), and 573's on "answered-no count 3 or fewer"; the Complex labels of 438 and 926 rest on "4+ counted areas" in the pull request, while the text said two or three areas when it was filed (first-scorer sums 12 and 12, new sums 13 and 12). The framework scores what the text says at filing; the labels are built from how the work ended. That gap is in the design, and a different scorer cannot close it. It also does not show whether a label or a band is closer to right on these five items.
4. **One item shows how thin text moves the band.** For 610 the first scorer's sum is 4 (Simple) and the new scorer's is 9 (Medium), which matches the label. It is one item, and its first-scorer sum of 4 is next to the Trivial edge (3). With text this short, a one-reading difference on Coupling and Unknowns moves the band by a step.
5. **Breadth is not the only unstable factor.** Breadth differs on 7 of the 17 re-scored items and by 2 on three of them. Unknowns differs on 8 of 17 (by 2 once, on 610), and the new scorer is higher on Unknowns on 5 of its 6 differences and lower on Options on 4 of 5, so this scorer has a direction on those two. A Breadth wording fix would not touch Unknowns or Options. In batch 2 the scorer counted areas it must look at on six of seven items, which is what the earlier wording says; the wording fix is a decision about what Breadth should mean, not only a correction of a scorer error.
6. **No change to the bands or cutoffs is indicated by this run alone.** Twelve holdout items scored once, with two families agreeing on the band for 11, do not show the cutoffs are wrong; they show the Simple band is hard to reach and that the labels and the text-based bands disagree where the outcome was larger or smaller than the text said. Whether to move the Simple cutoff or the labels is Clay's decision. The status line in the framework document (a computed band is a first estimate) still stands.

## The Breadth wording

The reading difference behind the Breadth misses (areas named in the text against areas the work edits) is why the framework now carries the Breadth wording proposed in `.dev/issues/923/breadth-fix.md`. That wording has not been applied to the Labelled set table: the table's Breadth values were scored under the earlier wording and have not been re-scored (see the Labelled set section of [complexity-framework.md](./complexity-framework.md)).

## What was not checked

Both records list their own limits; merged here without dropping any:

- Each item was scored once by one model per run. No repeat run measures a scorer's own run-to-run variation. Each holdout item has two readings (the first scorer's and `gpt-6.1-sol`'s), and each of the 5 fit items has two (the first scorer's and the same-family re-scorer's).
- The 12 holdout items are a third of the labelled set. The 24 fit items were not scored by `gpt-6.1-sol`, and the cutoffs were fitted on them.
- The 5 fit items of the blind run were chosen by hand with their labels in view, not drawn at random. No holdout item was part of that run.
- Blindness is an instruction. The scorers had a file tool that can open any file; the blind scorer reported 2 tool calls and the holdout scorers 2 in each batch, and the tool logs were not checked beyond that.
- Attribution of the proxy lines to the runs is by timing and by the alias request lines; the log has no run id, and other sessions using tier 2 may account for part of the `gpt-6.1-sol` lines.
- The scorers saw the stripped framework text, not the table and not the separate `factor-definitions.md` the first scorer used; the factor text is the same, but the intro and the cost-of-waiting note were part of their input.
- The item bodies are present-day text and can already hold how the item ended (8 of the 36 bodies were edited after filing; 323 is one of them).
- No second human scorer was used in any run: every scorer was a model. The blind run's wish for a scorer of a different model family was met afterwards for the 12 holdout items only; the 5 fit items were re-read only by the same-family re-scorer.
- The labels are still one agent's reading (see "Agreement" in the framework); these runs do not check them.
- Two sums sit on a cutoff in the blind run (323 and 545), so one point of scorer disagreement moves them across a band.
