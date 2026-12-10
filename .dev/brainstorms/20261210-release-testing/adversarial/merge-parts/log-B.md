# Merge Log, Part B (sections 4 to 6)

Executor: merge-executor for part B. Plan: `refactor-plan.md` Changes 15 to 25. Base: Variant 1 sections 4 to 6.

## Derived counts and worked cases

### Counts derived from the final table (read row by row, also cross-checked with a read-only awk count)

| Quantity | Value | Rows |
|---|---|---|
| Rows | 30 | U1 to U4, Q1 to Q6, S1 to S9, M1, M2, A1 to A8, H1 |
| `when = every` | 17 (matches the plan's expected 17) | U1 to U4, Q1 to Q6, S1, S9, A1 to A4, A7 |
| `when = paths:` | 13 | S2 to S8, M1, M2, A5, A6, A8, H1 |
| `blocks = hard` | 12 (matches the plan's expected 12) | U1, U2, U3, U4, Q5, Q6, A1, A2, A3, A4, A6, A7 |
| `blocks = yes` | 12 | Q1 to Q4, S1, S2, S5, S6, S7, S9, M1, A5 |
| `blocks = no` | 6 | S3, S4, S8, M2, A8, H1 |
| `who = agent` / `human` | 28 / 2 | human: S4, H1 |
| Total weight, full tier | 12 x 3 + 12 x 2 + 6 x 1 = 36 + 24 + 6 = 66 | |
| Total weight, light tier | 11 hard x 3 + 6 yes x 2 = 33 + 12 = 45 (17 rows) | `every` rows less none; A6 is `hard` but `paths:` |
| With S9 `n/a` | light 16 rows weight 43; full 29 rows weight 64 | |

No difference from the plan's expected 17 and 12.

### Worked case 1, near the pass mark (full tier, 30 rows selected, total 66)

S6 and M1 (`yes`) waived: 2 x 2 = 4 lost. S3 and S8 (`no`) FAIL: 2 x 1 = 2 lost. All other rows PASS.
- Passed weight, by group: hard 12 x 3 = 36; yes (12 - 2) x 2 = 10 x 2 = 20; no (6 - 2) x 1 = 4. Sum 36 + 20 + 4 = 60.
- Passed weight, other side: 66 - 4 - 2 = 60. Both agree.
- Score = 100 x 60 / 66 = 6000 / 66 = 90.909 (check: 66 x 90.909 = 5999.99), printed 90.9.
- Whole-number test: 100 x 60 = 6000 against 90 x 66 = 5940: 6000 is at least 5940, so at or above 90. Verdict PASS.
- Neighbour: one more `no` failure (A8): passed 59, 5900 against 5940, 5900 is below: 89.39, printed 89.4, FAIL by score. Check: 66 x 89 = 5874, 5900 - 5874 = 26, 26 / 66 = 0.394.
- Light tier limits: loss 4 gives 41 / 45 = 4100 / 45 = 91.11 (4100 is at least 4050, PASS); loss 5 gives 40 / 45 = 88.89 (4000 is below 4050, FAIL).

### Worked case 2, high score, verdict FAIL (full tier, total 66)

All rows PASS except A1 (`hard`, weight 3).
- Passed weight 66 - 3 = 63 (other side: hard 11 x 3 = 33, yes 12 x 2 = 24, no 6 x 1 = 6, 33 + 24 + 6 = 63). Both agree.
- Score = 100 x 63 / 66 = 6300 / 66 = 95.4545, printed 95.5 (check: 66 x 95 = 6270, 6300 - 6270 = 30, 30 / 66 = 0.4545).
- Verdict FAIL: rule 1 of D5.3 (a selected `hard` row has FAIL) fires before the score is read, and a `hard` row cannot be waived.

### Notes for the orchestrator

1. **Size.** Part B is about 25.1 KB against about 16.0 KB for the base sections 4 to 6 (lines 95 to 177 of variant 1), which is +56 percent, over the +25 percent target (about 20 KB). Causes: the table grew by 3 rows and 1 column (8.5 KB against 6.7 KB), the one formula with two worked cases, the verdict words, the rerun rule with its no-effect list, the round definition, and 17 provenance tags (about 1.6 KB). Superseded base text (criteria table, 93.3 example, the immediate flow-back exception) is gone. Cutting further would remove required content; I did one trimming pass (from 27.3 KB) and stopped. If the whole document must stay near 60 KB, parts A and C have to give back the difference.
2. **Verdict order (interpretation).** Shared decision 6 reads "FAIL: a hard or yes row has FAIL with no valid waiver, or the score is below 90. INCOMPLETE: no such FAIL, but some row has no current result." I applied the order: hard/yes FAIL, then missing result (INCOMPLETE), then the score. A half-run candidate therefore prints INCOMPLETE, not FAIL by score (missing rows count 0 and would otherwise always push a half-run below 90). Both outcomes make `check` refuse, so no gate changes. Please confirm or reverse.
3. **Forward references to section 12** (part C): D5.3 says the owner question "whether 429 wants a failed `no` row to block" goes with the pass-mark question; D6.4 points to the flow-back review question. Both are in the plan's list of 12 questions, but the first rides on "pass mark 90 and the waiver cap" and part C should include it there.
4. **S6 trigger** now says "over 50 commits since the release tip (D4.3)" where the base said "50 PRs", to match the one count rule of D4.3 (first-parent commits of the daily history, each a merged PR).
5. **S7 `who`** was "human or agent-worker" in the base; the two-valued column makes it `agent`.
6. **Dangling-id check** against base ids used: D2.5, D2.6, D2.7, D2.8 P6, D2.2, D3.5, D5.1 to D5.5, D6.2, D7.2, D8.3, D8.4, section 11, section 12. D3.5 is used for the blocked-by link and the closing of the bug (Change 14, part A); part A must carry both.
7. **Tokens named in part B** (for the validator that checks tokens against part A's table and part C's list): `never_waived` (D5.4). No other refusal token is named here; `staging_has_unmerged_fixes` is not named in text (D6.4 says "refused until the flow-back PR has merged").

## Per-change entries

### Change 15: Catalogue table, 30 rows (base D4.1)
- Status: Applied
- Source: Variant 1 D4.1 (base); Variant 2 R01, R02 (Q5), R13 (Q6), R26 (H1), R16 (A8); Variant 3 T20 (H1), T23, T27 (A8), T21 to T26 mapped to A rows
- Target: Base D4.1 table and the criteria table
- Before: 27 rows, `who` with three values, 8 columns, second table with six weighted criteria
- After: 30 rows (Q5, Q6, H1 new; A5 narrowed to an interrupted install; A8 widened; S9 `n/a` note; U1 to U4 hazard notes; S7 `who` agent), `who` is agent or human, 9 columns with `group`, criteria table deleted, counts derived below the table
- Provenance tag: Base (original, modified): 30 rows, criteria table cut (Change #15); second tag names Variant 2 R01, R02, R13, R26 and Variant 3 T20
- Self-check: counts re-derived row by row (30, 17, 13, 12, 12, 6) and by awk; match the plan's 17 and 12. V3 T21 to T26 were mapped to A1, A3, A5, A8, A4, A7, A6 and no row was added (total stays 30)

### Change 16: Evidence line and form checks (base D4.2)
- Status: Applied
- Source: Variant 1 D4.2; Variant 3 Section 5 (`criteria: n/N`, `exit`)
- Target: Base D4.2
- Before: one `RESULT` line, who, where, commands with exit codes, link; wrong commit is stale
- After: same line plus `runner`, `where` (`where=stand-in`), `criteria: n/N`; `record.sh result` refuses when N differs from the `- [ ]` count, a command row has no exit code, the commit is not the live head, or the Q6 scan finds a secret; no `RESULT` line is MISSING
- Provenance tag: Variant 3 (backend), Section 5: form checks, merged per Change #16
- Self-check: `RESULT` line format unchanged; Q6 scan named inside `record.sh result` as the plan says

### Change 17: How the tier is chosen (base D4.3)
- Status: Applied
- Source: Variant 1 D4.3; Variant 3 Section 4 (version step signal); Shared decision 12
- Target: Base D4.3
- Before: diff and count read from `<M>` (the promotion merge commit); light tier 15 rows
- After: diff and count read from `<release-tip>..<X>`, with the reason stated; light tier 17 rows; full tier above 50 commits or a major or minor version step (both UNVERIFIED); extras `X1`, `X2` noted as not the commit `X`
- Provenance tag: Base (original, modified): count and diff taken from X, version signal added (Change #17)
- Self-check: the two commands show `<release-tip>..<X>`; "17 rows" equals the derived `every` count

### Change 18: Carried, changed, dropped (base D4.4)
- Status: Applied
- Source: Variant 1 D4.4; plan C-020, C-021
- Target: Base D4.4
- Before: RB and G carry map; the A rows listed as the only new rows
- After: RB map unchanged (RB10 dropped, RB16 carried as S8); G map gains "Q5 reads CI on the staging head before the merge"; new list now A rows, Q5, Q6, H1; A5 and A8 changes stated; one bullet maps the abuse rows of the other drafts to existing rows
- Provenance tag: Base (original, modified): new rows listed, abuse rows mapped (Change #18)
- Self-check: every id named exists in the table; the Q5 and G2 link rests on Variant 2 R02's note "G2 cannot run on a merge commit that does not exist yet" (my reading, small)

### Change 19: The score, one formula (base D5.1, D5.2)
- Status: Applied
- Source: Variant 3 Section 5 (row weight from the gate); Variant 1 D5.2 (denominator rule); Shared decision 5
- Target: Base D5.1 (criteria table deleted) and D5.2 (replaced)
- Before: six criteria with weights 3, 3, 3, 2, 2, 1 and a mean of fractions; example 93.3
- After: weights hard 3, yes 2, no 1 from `blocks`; one formula with non-PASS states counting 0 in the division; `n/a` with a recorded reason leaves the selection; whole-number test against 90; two worked cases recomputed (90.9 PASS, 95.5 FAIL) with arithmetic checked from two sides; effect of the 90 for the full and light tier
- Provenance tag: Variant 3 (backend), Section 5: weights from the gate column (Change #19); Base (original, modified): one formula, worked cases recomputed (Change #19)
- Self-check: no 93.3, 94.4 or V2 number appears; every number traces to the log's worked cases above

### Change 20: The decision rule and verdict words (base D5.3)
- Status: Applied
- Source: Variant 1 D5.3; Variant 3 Section 5; Shared decision 6
- Target: Base D5.3
- Before: three required parts (blocking rows, hard rows unwaived, score at least 90), no verdict words
- After: PASS, FAIL, INCOMPLETE; rule order hard/yes FAIL, then missing result, then score; hard set listed by id (12 rows, grouped by kind); failed `no` row never blocks; `owner_decision` GO only on PASS, NO-GO always, `release` checks both (D8.3, D8.4)
- Provenance tag: Variant 3 (backend), Section 5: verdict words, merged per Change #20
- Self-check: the 12 ids listed equal the derived hard set; order of rules is an interpretation, flagged in note 2 above

### Change 21: Waivers (base D5.4)
- Status: Applied
- Source: Variant 1 D5.4; Variant 2 Section 5 rule 3 (cap of 2); Variant 3 `never_waived`; Shared decision 7
- Target: Base D5.4
- Before: `yes` row only, owner words, `WAIVE <id> <commit> <reason>`, bound to one commit, counts 0
- After: same, bound to one staging head with the same row counted once, cap of 2 distinct rows (a third gives FAIL), `never_waived` token for a `hard` row, no waiver for "template not built yet"
- Provenance tag: Variant 2 (analyzer), Section 5 rule 3 (cap of 2); Variant 3 (backend) `never_waived`: merged per Change #21
- Self-check: D5.3 rule 1 and D5.4 agree on "more than 2 distinct rows" and "a third gives FAIL"

### Change 22: Honest limit and versioning (base D5.5, D5.6)
- Status: Applied
- Source: Variant 1 D5.5, D5.6
- Target: Base D5.5, D5.6
- Before: form checks listed (line, commit, row id, exit-code line); parse test: unique ids, `blocks` values, criterion mapping, `hard` only in C1 to C3
- After: form checks add criteria count and the Q6 scan (with the A4 split); parse test checks `blocks`, `who`, `when`, weights from `blocks` only, and every row id named in the skill text exists
- Provenance tag: Base (original, modified): Q6 sentence and form checks (Change #22); parse test follows the new table (Change #22)
- Self-check: no reference to criteria C1 to C6 remains (grep for "C1" in part B finds none)

### Change 23: Failure triage (base D6.1)
- Status: Applied
- Source: Variant 1 D6.1
- Target: Base D6.1
- Before: file bug, comment on row, reopen row, fix PR with `--monitor 3 --base <staging>`
- After: same, plus the row set blocked by the bug (link rule and bug closing by cross-reference to D3.5) and the CI read as the reason a red head cannot be recorded (Q5)
- Provenance tag: Base (original, modified): blocked-by and CI read (Change #23)
- Self-check: cross-reference only, no second statement of the D3.5 rule

### Change 24: Rerun rule and round cap (base D6.2, D6.3)
- Status: Applied
- Source: Variant 3 Section 6 (globs); Variant 2 Section 6 (head-bound rows); Variant 1 D6.3 (cap of 3); Shared decision 13
- Target: Base D6.2 and D6.3
- Before: reuse only if `when` is not `every` and no changed path matches; cap of 3 fix rounds
- After: default is rerun; Q5, Q6 and failed rows always rerun; `paths:` rows reuse only with ancestor evidence and no matching path; the other 15 `every` rows rerun unless every changed path is on the short no-effect list (`.dev/**`; `docs/**` except the two test-pinned release and branch-protection docs); `record.sh` prints `CURRENT`, `STALE`, `RERUN`; a round is one rerun cycle after fix PRs merged and the head moved, counted as distinct heads tested less one; cap 3 then owner decides
- Provenance tag: Variant 3 (backend), Section 6 globs and Variant 2 (analyzer), Section 6 head-bound rows: merged per Change #24; Base (original, modified): a round is defined (Change #24)
- Self-check: 15 = 17 `every` rows less Q5 and Q6; the two named docs match Shared decision 13. The meaning of `RERUN` (a row that failed on the older head) is my wording of the base's three words, since the plan names the three states without defining them

### Change 25: Flow-back to daily (base D6.4)
- Status: Applied
- Source: Variant 3 Section 6; Shared decision 15; INV-005, INV-011
- Target: Base D6.4
- Before: go path nothing extra; no-go path `promote.sh flowback`; exception: flow-back as soon as a `hard` row's fix merges
- After: only at the end; go path unchanged; no-go or `--supersede` path opens the PR as a merge commit pinned with `--match-head-commit`, stops on a conflict, old parent closes only after it merged; zero-fix candidate still needs the PR (empty content diff); next promotion refused until it merged; review risk stated; `hard` exception deleted
- Provenance tag: Variant 3 (backend), Section 6: flow-back at the end only; base exception for a fixed `hard` row deleted (Change #25)
- Self-check: no sentence keeps the immediate flow-back exception; D2.2 and D2.7 are named as they exist in the base

## Final checks

- A search for em dashes and en dashes in part-B.md and log-B.md finds none; part-B.md has no leftover placeholder markers.
- Changes applied: 11 of 11 (Changes 15 to 25). Failed: 0. Skipped: 0.

