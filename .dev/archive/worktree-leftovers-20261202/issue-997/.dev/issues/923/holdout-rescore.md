# Holdout re-score by a scorer from another model family (issue 923)

Date: 2026-12-01. Local only: nothing here was committed or pushed. The framework document, the script, the tests and pull request 986 are unchanged. This follows [blind-rescore.md](./blind-rescore.md), which re-scored 5 fit items with a scorer of the same model family as the first scorer and left two gaps: no holdout item was tested, and the scorer was not independent. This file covers **all 12 holdout items**, scored in two batches by `gpt-6.1-sol`: batch 1 (5 items) and batch 2 (the other 7). Totals for all 12 are in "Totals for all 12 holdout items".

## How it was run

- **Items, chosen by a fixed rule:** the 12 holdout items of the labelled set in `docs/reference/complexity-framework.md` are 290, 320, 324, 375, 387, 438, 551, 571, 573, 607, 610 and 926. Batch 1 is the 5 lowest-numbered: **290** (decision), **320** (question), **324** (task), **375** (feature), **387** (bug). Batch 2 is the other 7: **438** (feature), **551** (decision), **571** (decision), **573** (question), **607** (bug), **610** (task), **926** (feature). Nothing was chosen by label.
- **Scorer:** a scratch agent file `.claude/agents/scratch-holdout-scorer.md` (frontmatter `model: claude-gw-gpt-6.1-sol`, `tools: Read`), called with `Agent(subagent_type="scratch-holdout-scorer")` and no `model` argument, in a turn after the file existed (a call in the same turn that wrote the file fails with "Agent type not found": this session reads its agent list at the start of a turn). The file was deleted after batch 1, written again for batch 2 and deleted again afterwards; it was gitignored and never staged. Two separate agent runs, no shared memory between them.
- **Same blindness rule in both batches:** the scorer read two files. Batch 1: `/tmp/impl923/holdout/framework.md` (sha256 fda51f68bf71fdb5e3206bd1d481bcffa9068147a36fd8634c65daf4693b236d, the framework document cut off before "Bands", the same file the first re-score used) and `/tmp/impl923/holdout/items.json` (sha256 d6c07592ae09bdcddb48241065f2a10d484d3ea1ec10fa8da8ecc72bc79ddf27). Batch 2: the same `framework.md` and `/tmp/impl923/holdout/items-b.json` (sha256 1158f89392f84ca6812b5f11409215bb971f7255a6196762aa7892c24d588b88). Item fields: number, title, type, labels, body size, referenced issues, areas named, body. No cutoffs, labels, reference bands or earlier scores. Seven factors only; I computed bands afterwards with `band()` from `scripts/complexity_facts.py`. Both runs reported reading only those two files and "I kept to the rules". The tool was Read only, which can open any file, so blindness is still an instruction and not enforced.
- **One added request:** in each Breadth note, say which areas it counted and whether they were areas the body names or areas the work edits.

## Which model served it (proxy log)

The local gateway proxy (`~/.claude/skills/ccsession-tag/local-gateway-alias-proxy.py`, port 4078) logs to `/home/coder/.cache/ccsession/proxy.log`.

### Batch 1

The log had 18625 lines when I called the agent (2026-12-01T07:28:05). Log lines 18626 to 18685 (07:28:09 to 07:29:30) are 60 lines: the 20 below, and 40 for this session's own Claude models (`claude-sonnet-5-5`, `claude-opus-5-5`), which are left out. No line named any other model.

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

### Batch 2

The log had 19079 lines when I called the agent (2026-12-01T07:37:05). Log lines 19080 to 19172 (07:37:11 to 07:38:35) are 93 lines: the 25 below, and 68 for this session's own Claude models, left out. No line named any other model. The window end (07:38:35) is when the scorer's result came back, so the last lines may include a few after it finished.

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

### Reading

In both windows the proxy swapped the alias `claude-gw-gpt-6.1-sol` for the real id `gpt-6.1-sol` on 5 requests, and every response from the aliased path says `backend served model=gpt-6.1-sol`. There is no fallback, failure, cooldown or other-model line in either window (the proxy's named-model path can fall back to other models of the same tier; none did). So both scorer runs were served by `gpt-6.1-sol`, a different model family from the Claude scorers. Counts: batch 1 has 5 `REQUEST`, 7 `RESPONSE` and 8 `TIER tier2` gpt lines; batch 2 has 5 `REQUEST`, 9 `RESPONSE` and 11 `TIER tier2` gpt lines.

Limits of this evidence: the log has no session or agent id, so I attribute the `REQUEST alias=` lines to these runs because they are the only aliased requests near the window (the previous ones in the log are from 04:19 to 04:20); the `RESPONSE` and `TIER` counts are higher than the `REQUEST` counts, so some `gpt-6.1-sol` answers in a window may belong to other sessions using tier 2 (or to retries of the same run), and I cannot separate them. Each scorer run made 2 tool calls.

## Batch 1 (290, 320, 324, 375, 387)

Order of factors: Size, Breadth, Unknowns, Consequence, Coupling, Authority, Options. "orig" is the first scorer's row in the framework table.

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

Breadth notes of the scorer in batch 1: it counted areas the work must examine for 290 and 320 (decision and question), only the one named area `.serena` for 324 (it said the text gives no paths for the work), and no area for 375 ("rather than guessing edit targets"). The last departs from the framework's gap rule ("score the higher of the two nearest anchors", which would be 1); the first scorer gave 375 a 2.

## Batch 2 (438, 551, 571, 573, 607, 610, 926)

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

Breadth notes of the scorer in batch 2: for the first six items it counted areas the work must examine, the way the framework's current text reads ("touches or must look at"): 438 commands and `skills/sc-issue-protocol`; 551 hooks and cli; 571 twelve areas; 573 thirteen named inspection areas with no edits; 607 `skills/ccsession-tag` and cli (the helper-packaging check); 926 four areas "including historical references that must be inspected but preserved". For 610 it counted only the one body-named work area, `skills/sc-troubleshoot-protocol`.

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

Adding the same-family re-score of 5 fit items ([blind-rescore.md](./blind-rescore.md)), over all 17 items re-scored in the three runs: Unknowns differed on 8, Breadth on 7 (by 2 on three: 545, 324, 375), Authority on 6, Options on 5, Consequence on 3, Coupling on 3 (by 2 on one: 610), Size on 2.

## What it means

1. **The holdout check the document asked for is met on all 12.** Every new band is within one band of both the script band and the label. The new band equals the script band on 11 of 12; the exception, 610, is the item where the two scorers read the text very differently (sum 9 against 4). 58 of 84 factor values are equal and 80 of 84 are within 1.
2. **The Simple end is not reproduced; the Complex end half is.** All 3 holdout items labelled Simple (324, 387, 573) came out Medium from both scorers (0 of 3). Of the 4 labelled Complex, 551 and 571 came out Complex and 438 and 926 came out Medium (2 of 4). All 5 labelled Medium came out Medium from the new scorer (5 of 5). The new scorer gave no item Simple, and its lowest sum is 9, so with the current cutoffs the Simple band is almost never reached from the text: in the whole table 26 of 36 computed bands are Medium, and 10 of the 12 here. The earlier statement that Simple labels come out Medium (7 of the 9 Simple-labelled items in the table) is confirmed on holdout items by a scorer from another family.
3. **The misses are label-against-band, not scoring noise.** Two families give the same band on 11 of 12 items, so a re-score does not fix the 5 misses against the label. Reading the evidence column of the table for them: the Simple labels of 324 and 387 rest on "none reached" (no outcome criterion fired, so Simple is the default), and 573's on "answered-no count 3 or fewer"; the Complex labels of 438 and 926 rest on "4+ counted areas" in the pull request, while the text said two or three areas when it was filed (first-scorer sums 12 and 12, new sums 13 and 12). The framework scores what the text says at filing; the labels are built from how the work ended. That gap is in the design, and a different scorer cannot close it. It also does not show whether a label or a band is closer to right on these five items.
4. **One item shows how thin text moves the band.** For 610 the first scorer's sum is 4 (Simple) and the new scorer's is 9 (Medium), which matches the label. It is one item, and its first-scorer sum of 4 is next to the Trivial edge (3). With text this short, a one-reading difference on Coupling and Unknowns moves the band by a step.
5. **Breadth is not the only unstable factor.** The proposal in [breadth-fix.md](./breadth-fix.md) rests on Breadth, which differs on 7 of the 17 re-scored items and by 2 on three of them. Unknowns differs on 8 of 17 (by 2 once, on 610) and the new scorer is higher on Unknowns on 5 of its 6 differences and lower on Options on 4 of 5, so this scorer has a direction on those two. The Breadth wording fix would not touch Unknowns or Options. In batch 2 the scorer counted areas it must look at on six of seven items, which is what the current wording says; the wording fix is a decision about what Breadth should mean, not only a correction of a scorer error.
6. **No change to the bands or cutoffs is indicated by this run alone.** Twelve holdout items scored once, with two families agreeing on the band for 11, do not show the cutoffs are wrong; they show the Simple band is hard to reach and that the labels and the text-based bands disagree where the outcome was larger or smaller than the text said. Whether to move the Simple cutoff or the labels is Clay's decision. The status line in the framework document (a computed band is a first estimate) still stands.

## Not checked

- Each item was scored once by one model (`gpt-6.1-sol`) from another family, in one run per batch; no repeat run measures the scorer's own run-to-run variation. Each holdout item therefore has two readings (the first scorer's and this one's), and each of the 5 fit items of the blind re-score has two (the first scorer's and the same-family re-scorer's).
- The 12 holdout items are only a third of the labelled set; the 24 fit items were not scored by this scorer, and the cutoffs were fitted on them.
- Blindness is an instruction: the scorer had a Read tool that can open any file. It reports it read only the two files and made 2 tool calls in each batch; I did not see its tool log beyond the proxy lines.
- Attribution of the proxy lines to the runs is by timing and by the alias request lines; the log has no run id, and other sessions using tier 2 may account for part of the `gpt-6.1-sol` lines.
- The scorer saw the stripped framework document, not the table; the item bodies are present-day text and can already hold how the item ended.
- The labels are still one agent's reading (see the framework's "Agreement"); this run does not check them.
