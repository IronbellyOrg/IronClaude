# Round 2: Advocate 1 (Variant 1), rebuttal

## What advocate 2's Round 1 changed

It moved me on C-002 (I overstated), C-009 and C-013. It moved me only partly on C-007.

## Rebuttals (strongest opposing version first)

**C-002.** V2's F8 names the right uncovered set (Tasks 6 to 10). V1's F2 leaves out Task 9. I checked the plan: Task 9 depends only on Task 5, Task 13's chain does not reach it, and T3 scans `golden-rule-evidence.md`. Counter: only V1 saw that Task 13 also needs Task 12's tests (plan line 194). Both omissions are harmless because `/sc:implement` ignores the lines (`~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97`). Equal.

**C-007.** After other pull requests land (design line 179), a fetch moves `origin/integration` and the diff lists their files. A merge-base form survives that. Counter: the plan forbids push and PR work (plan line 24) and Task 18 never fetches, so the ref cannot move in this run. Both refs are 5d639ea68 now. V1 is right today, V2 is robust later: Equal.

**C-009.** V2's F12 says the red-first method cannot work on fixed-path tests. Counter: Task 12 line 182 gives "or by reverting one string temporarily", so that is a wording gap. V1's F6 is a real gap in discriminating power: Task 13's check exercises 1 pattern of about 15. Advocate 2 is right: Variant 1.

**C-013.** The plan's text cites none of design sections 6, 9 and 12, though the source names the design as its truth. Section 9 is "Cut or deferred" (design line 301). The plan carries the do-not-edit part (plan lines 20 and 24) but not the citation. V1 only waved it through. I concede: Variant 2. Its "missing-requirement" label is too strong.

**A-002.** Neither card ran the design's replacement text through a test. Counter: V1 checked after-text against the verb regex (check 5), the pinned lines (check 4) and the S13 phrases (check 8). V2 listed one regex shape. The edge is small.

**A-003.** Advocate 2 credits V1's "command checks". The reflect-reviewer agent has only Read, Grep and Glob, and V2's footer says the same, so that is not a difference. Both cards share one model and both advocates reject the assumption: Equal.

## Final positions on the 6 split points

| point | superior approach | confidence | one-line evidence |
|---|---|---|---|
| C-002 | Equal | 55 | V1 adds Task 12 for Task 13; V2 covers Task 9; the executor ignores the lines |
| C-007 | Equal | 55 | The ref equals the tip now; merge-base is safer once other PRs land |
| C-009 | Variant 1 | 55 | Task 13's check exercises 1 of about 15 patterns; V2's gap has an alternative at plan line 182 |
| C-013 | Variant 2 | 55 | The plan cites none of sections 6, 9, 12; section 9 is "Cut or deferred" |
| A-002 | Variant 1 | 52 | V1 checked after-text against three real tests; V2 checked one regex shape |
| A-003 | Equal | 70 | Same model, and neither agent had Bash |

The other 12 points: I still agree with advocate 2's positions.
