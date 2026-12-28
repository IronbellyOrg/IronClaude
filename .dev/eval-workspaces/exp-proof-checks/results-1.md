# Results of check 1 (issue 1672, part 09)

## In plain words

Background: check 1 takes a past fix, removes it, and runs the tests that came with it. A fix whose tests still pass is flagged. It was run over 40 past fixes.
What each answer does: No answer needed.
Risks: the FAIL means the check found nothing in these 40 fixes, not that it is broken: it caught all 10 deliberately weakened tests. "Compared with itself", a fifth way of weakening a test, was not tested.

## Verdict

| Check | Verdict | Freeze |
|---|---|---|
| 1, remove the fix (`fix_removed`) | **FAIL** | `fix_removed-1` |

A PASS would have adopted nothing, and a FAIL changes nothing that is installed. One round was run; no second round.

## Report

```text
fix_removed: FAIL
- real problems: 0, at least 3: not met
- false alarms: 0 of 0, at most 10%: met
- plants caught: 10, at least 10: met
- median added seconds: 54.460499999999996, at most 300: met
For information, with at most 1 false alarm when fewer than 10 locations that line is met.
Coverage: Four ways of weakening a test were planted: three empty body, three condition True, two swallowed, two skip mark; "compared with itself" was not tested.
Freeze: fix_removed-1
```

## Counts

- **Scored cases:** 40 of 40 have a result, all `proved` (a test fails without the fix). None `not_proved`, `inconclusive`, left out or broken, so there is no left-out or broken case to list. None `text_only`. None was replaced when the cases were drawn.
- **Practice cases:** 21 of 21 right: 10 weakened tests flagged, the same 10 unchanged proved, and the unrelated failure flagged.
- **Flags:** n = 0, so no reader was asked and the coordinator was not asked. "Real problems" is 0 and "false alarms" is 0 of 0 for that reason: nothing was judged.
- **Flagged items with a cut diff:** 0.
- **Reader calls of check 1:** 0, 0 US dollars, 0 tokens in and 0 out. The whole experiment stays at 22 of 40 calls and 4.46 of 10 US dollars, all from part 06.
- **Fingerprints:** checked by `run` after the cases, by `figures.py`, by `score` at its start, and by `report` at its start and end; all matched.

## Time

The scored run took 5 hours 3 minutes (10:35:28 to 15:38:06 UTC on 2026-12-28), practice cases included. The coordinator, looking at one slow test, reported that it was waiting rather than computing (about 4 seconds of processor time in 150). The cause was not looked into. Times below are seconds.

### By compared setup

| Set | Runs | Lowest | Median | Mean | Highest |
|---|---|---|---|---|---|
| Scored cases, total seconds per case | 40 | 13.8 | 54.5 | 202.9 | 2170.4 |
| Scored cases, with the fix | 40 | 1.0 | 15.1 | 62.3 | 683.7 |
| Scored cases, without the fix, first | 40 | 1.1 | 13.8 | 63.3 | 718.7 |
| Scored cases, without the fix, second | 40 | 0.9 | 13.3 | 63.4 | 720.6 |
| Weakened tests (practice), with the fix | 10 | 2.1 | 9.7 | 153.9 | 771.4 |
| Weakened tests (practice), without the fix, first | 10 | 2.0 | 9.8 | 153.4 | 763.1 |
| Weakened tests (practice), without the fix, second | 10 | 2.0 | 9.7 | 160.8 | 751.3 |
| Unchanged practice cases and the unrelated failure, with the fix | 11 | 0.3 | 8.9 | 149.1 | 793.0 |
| Unchanged practice cases and the unrelated failure, without the fix, first | 11 | 0.3 | 9.1 | 140.7 | 743.8 |
| Unchanged practice cases and the unrelated failure, without the fix, second | 11 | 0.3 | 11.0 | 144.3 | 752.5 |

### By past fix

| Past fix (commit) | Outcome | Total s | With fix s | Without 1 s | Without 2 s |
|---|---|---|---|---|---|
| 64727b3ee6 | proved | 32.3 | 10.7 | 3.8 | 3.6 |
| 5086f04cd7 | proved | 125.0 | 36.2 | 35.4 | 39.8 |
| 02f3b2bb80 | proved | 33.5 | 7.1 | 8.0 | 7.0 |
| 80518b6f6d | proved | 21.2 | 2.4 | 3.0 | 2.6 |
| e25528b8fa | proved | 86.7 | 19.1 | 26.8 | 27.8 |
| 3493285849 | proved | 65.2 | 19.3 | 15.8 | 15.9 |
| 1c6dc61ad6 | proved | 25.6 | 4.9 | 5.0 | 4.7 |
| 32acb3b990 | proved | 55.6 | 14.6 | 15.0 | 14.2 |
| f23f30bf77 | proved | 1142.1 | 379.2 | 375.2 | 374.8 |
| 6dbfdbe98b | proved | 90.6 | 26.8 | 25.2 | 24.4 |
| 0fbf966c99 | proved | 20.6 | 2.3 | 2.7 | 2.6 |
| 6d1ac732b9 | proved | 73.9 | 21.7 | 19.3 | 20.1 |
| 5ec0fc4304 | proved | 19.3 | 2.8 | 2.5 | 2.6 |
| a45145c16d | proved | 65.8 | 16.9 | 18.3 | 17.8 |
| a022d69043 | proved | 37.2 | 8.0 | 7.8 | 8.3 |
| 8fbd14994f | proved | 390.8 | 124.8 | 126.4 | 128.6 |
| 625e3f1556 | proved | 230.0 | 71.3 | 69.4 | 73.6 |
| c0cbdc6c27 | proved | 1210.3 | 401.1 | 397.4 | 398.6 |
| c1b26bd2a9 | proved | 20.7 | 2.4 | 2.5 | 2.5 |
| 5fc9b24218 | proved | 32.7 | 7.0 | 7.7 | 7.2 |
| 0daf755bb9 | proved | 67.7 | 17.3 | 19.6 | 17.3 |
| 4f6c6ea8de | proved | 37.1 | 7.8 | 8.3 | 8.8 |
| 060bf03276 | proved | 13.8 | 1.0 | 1.1 | 0.9 |
| 8e209160dc | proved | 25.7 | 5.1 | 5.1 | 4.9 |
| 34bcf5b399 | proved | 46.2 | 11.1 | 11.4 | 10.5 |
| e15f012285 | proved | 37.6 | 8.5 | 8.2 | 8.1 |
| 6f3e017665 | proved | 66.6 | 15.6 | 19.8 | 18.4 |
| 0682b8cbec | proved | 421.5 | 137.4 | 137.4 | 135.0 |
| 2ffd029436 | proved | 24.6 | 3.8 | 4.9 | 4.3 |
| 22fbb06f88 | proved | 27.5 | 3.7 | 5.4 | 5.2 |
| 4a96e487a8 | proved | 61.3 | 16.2 | 16.9 | 16.0 |
| 7fc034aeca | proved | 53.3 | 24.2 | 9.1 | 8.4 |
| 2b0e3a292d | proved | 216.0 | 66.9 | 66.3 | 69.1 |
| 4c8269e2e8 | proved | 51.4 | 12.0 | 12.6 | 12.4 |
| 44eb82f198 | proved | 743.6 | 228.5 | 246.9 | 245.9 |
| df3256bdd3 | proved | 72.9 | 20.5 | 19.3 | 18.9 |
| aab9e9fbf6 | proved | 2170.4 | 683.7 | 718.7 | 720.6 |
| 55fb75f1d5 | proved | 36.4 | 5.5 | 7.1 | 6.8 |
| af922d78d4 | proved | 116.0 | 34.2 | 33.7 | 34.6 |
| 806810a3a9 | proved | 47.4 | 11.6 | 11.9 | 12.0 |

## Raw files (in `results/`, not in git)

| File | sha256 |
|---|---|
| `fix_removed.jsonl` | `9867b7c262ac036d8bca4671861897a08802a278056977ac3ede2ae65d192033` |
| `fix_removed.round1.figures.json` | `ca997f44a55192e52a706cd878e1c82d2142a74696725e1c8eadf9a9d5a764e6` |
| `fix_removed.round1.locations.json` | `37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570` |
| `fix_removed.round1.verdict.json` | `35b6d006eada7e00ec49eced4f79264c805545e807a205bb38cf57300a021f6a` |
| `fix_removed.run1.log` | `0e0d2972fdd959d3551950d3332600022db55b7e2462ca3d22e985d51f6c746a` |
