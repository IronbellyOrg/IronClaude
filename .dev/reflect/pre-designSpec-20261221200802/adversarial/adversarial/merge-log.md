<!-- Provenance: merge log for merged-output.md, written by merge-executor on 2026-12-21 -->
<!-- Plan executed: refactor-plan.md (22 planned changes, 6 rejected); base variant-2-original.md -->

# Merge log: merged-output.md

## Planned changes (1-22)

Each entry gives the plan's change number, where it landed in `merged-output.md`, the status, and a before/after summary. "Base" means `variant-2-original.md`. Finding ids F1-F14 and N1-N4 are the merged ids.

| # | Lands in | Status | Before (base) and after (merged) |
|---|---|---|---|
| 1 | F1 | APPLIED | Before: Q1 (Blocking (Decision)) with a fix that also extended the `tests/coord_watch/test_changes.py:650` constants pin to `GRACE_S`. After: Q1 kept; the `:650` sentence and its cite `test_changes.py:650-652` are dropped (a fifth constant fails nothing); A1's tie to Task 1's protected test (`test_quiet_tick.py:342-348`) added to the claim and evidence; exact class names from `CLASSES` (`models.py:117-126`) added to the fix; the fix is stated for Task 5 only, with the reason (INV-011). |
| 2 | F2 | APPLIED | Before: not in the base. After: new block from variant 1's A2 (Medium there), graded Blocking (Decision) as both advocates ended Round 2. Fix is the consensus M-B2 text (single template `--limit 300`, one call, no paging, exact-limit result is "unscanned, unknown coverage", never `pr_gone`) with the edit list `plan:94`, `:181`, `:195`, `:198` and `source.md:119-121`, `:183`, `:187`. Added the original `design-spec.md` sync note (INV-013), the recorded read-only check owned by Task 10 (INV-009) and the single named constant (INV-010). "UNVERIFIED" label kept for gh behaviour above 100 rows. |
| 3 | F3 | APPLIED | Before: Q3. After: Q3 kept (claim, evidence, fix) plus INV-008: where the read runs (`sweep/probes.py`, the module that already starts the sweep's git processes), which path's config is read (`ctx.root`), and extending the static call-site check to `sweep/pr_source.py`. The calibrator caveat (the plan does not name `_origin_repo`) is kept. |
| 4 | F4 | APPLIED | Before: Q4 covered Tasks 2, 8 and 12. After: Q4 kept for Tasks 2 and 8 as Blocking (Missing); Task 12 moved to F12. INV-004 added: `source.md` has no Launch contexts block, so Task 2's bullet cannot copy a row and the fix must say which launch-context evidence it cites. INV-005 used as the confirmation for Task 8's `none` text. The two cards' scope note (Tasks 3-7, 10, 11, 14 need no bullet) is kept and points to F14. |
| 5 | F5 | APPLIED | Before: not in the base. After: new block from INV-001 with the plan's own status line: not debated, verified by the orchestrator against `plan:109`, `:195`, `:210`, `changes.py:286-295`, `observation.py:154-170`. Fix: exempt `pr:` and `inbox:` prefixes from the class rule, add a `pr_new` test with the default fixture class. |
| 6 | F6 | APPLIED | Before: Q2, Blocking (Decision), "postponed forever". After: Medium with the narrowed mechanism (loss only when the hold is first written in the same tick as an accepted wake, or while a send slot retries; delay is one hold period per hit). The acceptance test is replaced by those two cases. INV-002 added (late-source silent joins). Labelled "read, not run"; the variant 2 advocate's "not reopened now" label is kept. |
| 7 | F7 | APPLIED | Before: Q5 with a Task 10 "passes before" sub-point. After: sub-point dropped (no `check_gh` exists, so those tests fail today); task list is 2-12 and 15, plus 13 and 14 (INV-012); the plan-wide rule at `plan:24` kept as the reason for Medium. |
| 8 | F8 | APPLIED | Before: Q6. After: kept as written (claim, evidence, fix). |
| 9 | F9 | APPLIED | Before: Q7. After: Q7 kept, labelled "read, not run"; INV-006 added (Task 9's `none, reads no runtime id at start` opt-out at `plan:173` must be re-checked once Task 9 starts a process). The probe's severity (LOW) is shown beside the plan's grade (Medium). |
| 10 | F10 | APPLIED | Before: Q9 with four items and two cites off by a line. After: only the Q-D1 runbook row and the second half of I5 stay here (Medium). Cites corrected: the Q-D1 default is `source.md:239` (not `:217`, which holds the section 8 sentence "each has a test"); the start-up rule is `source.md:134` and is cited in N1. |
| 11 | F11 | APPLIED | Before: Q10. After: kept; added the advocate's reason for Medium (one `/sc:implement` run ends in one pull request) and the extra cites `source.md:213`, `plan:222-241`, `plan:258-268`. |

| # | Lands in | Status | Before (base) and after (merged) |
|---|---|---|---|
| 12 | F12 | APPLIED | Before: Q4's Task 12 part (Medium by the advocates' final grades), no collisions listed. After: Task 12 Start state bullet plus INV-007's three collisions (`test_cli.py:471` pins three module rows; Task 9 "byte-identical" has no defined "before"; Task 12 does not depend on Tasks 8 and 9). The probe states the collisions but gives no fix wording, so the fix text restates each collision as an item to settle in the plan (see "Adjustments" below). |
| 13 | F13 | APPLIED | Before: not in the base as a finding (Q11 only touched the load rule, as a Note). After: new block from INV-003: `_from_json` requires every key, so `sources` needs a default; an empty mapping would silence a genuinely new row in the first tick after the upgrade. The fix wording is a direct restatement of those two facts (see "Adjustments"). N2 (Q11) keeps its own text and points to F13. |
| 14 | F14 | APPLIED | Before: not in the base. After: new block from INV-014: the reading of gate clause (a) is a reviewer judgment (Tasks 5-7 wake and fault notice text; Task 13's session-start read with a `none` opt-out), to be stated once in the plan. "Not verified (static probe)" label kept. |
| 15 | N1 | APPLIED | Before: Q9 items 3 and 4 inside a Medium. After: two Notes in one block: the start-up sentence naming `asks` (`source.md:134`, `plan:233`) and the read-only D-1 run (`source.md:166`; the two advocates cite the plan line as `plan:17` and `plan:19` respectively, both kept). |
| 16 | N2 | APPLIED | Before: Q11. After: kept; one cross-reference to F13 added. |
| 17 | N3 | APPLIED | Before: Q12. After: kept; the `events/` point marked speculative per the calibrator. One wording adjustment (see "Adjustments"). |
| 18 | N4 | APPLIED | Before: not in the base. After: one block with four Notes (INV-010, INV-011, INV-012, INV-013); each says which finding already applies its fix. |
| 19 | Report coverage notes | APPLIED | Before: Q8 as a Medium plan finding. After: moved out of the findings into `## Report coverage notes`, Medium there, not counted. Both advocates conceded the spans are delivered by tasks; the defect is in the review run's own `coverage-matrix.json`. Cites to the matrix file (lines 5, 28, 38) taken from advocate 1's D4. |
| 20 | Header and Verdict | APPLIED | Provenance header (HTML comments: base variant 2, merge date 2026-12-21, sources) and `## Verdict`: FAIL, merge method adversarial, convergence 0.95 (20 of 21 diff points; the unresolved point is A-006, one ACCEPT and one QUALIFY), calibrated confidences 0.74 (reviewer 1) and 0.89 (reviewer 2), base score 0.870417 against 0.763333. A cite key and the "plan lines will move" caveat from A-006 added so the reader can follow the shorthand. |
| 21 | Evidence | APPLIED | Q9 cites corrected (see change 10); Q2 and Q7 labelled "read, not run" (A-004). Other source labels kept: F2 "UNVERIFIED" and "no network call"; F6 "not reopened"; F9 "unverified, left open"; F14 and the invariants section "not verified (static probe)". No cite was added that is not in a source file (see validation V10, V11). |
| 22 | Counts | APPLIED | `finding_counts: {blocking: 5, medium: 9, note: 8}`: F1-F5; F6-F14; N1 two, N2 one, N3 one, N4 four. The Q8 coverage note is not counted. |

### Rejected changes (the plan's "Changes NOT Being Made"): confirmed absent

| Diff point | Check | Result |
|---|---|---|
| S-001 (table-converted card form) | Output is markdown blocks, not a converted table card | absent |
| S-002 (two-grade vocabulary) | Only the four labels are used | absent |
| C-012 (count breadth as a finding) | No such finding | absent |
| A2 as Medium | F2 is Blocking (Decision) | absent |
| Q2 as Blocking | F6 is Medium | absent |
| Reviewer 1 "12 of 15 fully adherent" | Named once in the Verdict only as "not carried" | not carried as a claim |

### Adjustments and items for the orchestrator

1. **Plan header count.** The plan's Overview says "Finding ids F1-F17", but its table has 14 finding rows (F1-F14) and four note rows (N1-N4). The merge follows the table and the instruction (F1..F14, N1..N4).
2. **N3 wording.** The card said "the gh pages run inside the sweep's 100 s timeout". F2 replaces paging with one call, so N3 now says "the gh call" and records the card's word in parentheses. This avoids a contradiction with F2 and adds no new claim.
3. **F12 and F13 fix text.** The probe gives the collisions (INV-007) and the two persistence facts (INV-003) but no fix sentence. The fix text restates each as the thing to settle in the plan; it adds no cite and no new fact.
4. **Card blocks not carried.** The base card's `checked`, `inferred` and `reviewer_model_self_report` blocks, reviewer 1's `adherence_summary`, and the calibration blocks are not copied as blocks, because the plan defines the output as findings, notes, coverage notes, counts and invariants. Only calibrator numbers and corrections were used. The base card's three `[INFERRED]` items (the "33 tests" count in Task 4, whether `_slot_ok` accepts new payload keys, whether `orca orchestration check --help` settles peek scoping for Task 12) are therefore not in the merged output. If the caller wants them kept as "not verified" lines, that needs a plan change.
5. **F5 not debated.** As the plan's Risk Summary says, F5 comes from the probe and was verified by the orchestrator only; the merged block says so.

## Post-merge validation

Run on 2026-12-21 after the last section was written. The checks were read-only (`grep`, `awk`) in one batch script under a private `/tmp` directory, removed on exit. Result: **PASS**.

| Check | Result |
|---|---|
| V1 heading structure | PASS. One `#` title, then exactly `## Verdict`, `## Findings`, `## Report coverage notes`, `## Counts`, `## Invariants`, in that order. All findings and notes are `###` blocks under `## Findings`; the coverage note is one `###` under `## Report coverage notes`. No orphaned or skipped levels. |
| V2 ids present once | PASS. `### F1` to `### F14` and `### N1` to `### N4` each appear once (18 blocks). |
| V3 placeholders | PASS. No stub placeholder marker is left in `merged-output.md` or in this log. |
| V4 grades | PASS. Blocking 5 (Decision 4: F1, F2, F3, F5; Missing 1: F4), Medium 9 (F6-F14), Note blocks 4 (N1-N4). Only the four allowed labels are used. The one extra "Medium" line belongs to the Q8 coverage note and sits under `## Report coverage notes`. |
| V5 counts equal | PASS. The `## Counts` line reads `finding_counts: {blocking: 5, medium: 9, note: 8}`. Blocking 5 = F1-F5. Medium 9 = F6-F14. Note 8 = N1 two + N2 one + N3 one + N4 four (the sub-items are listed in N1 and N4). The Verdict says "five", "nine", "eight". |
| V6 provenance | PASS. 22 `<!-- Source: ... -->` tags: 18 finding and note blocks, the Verdict, the coverage note, the Counts and the Invariants. The top header carries the base variant, merge date and sources. |
| V7 style | PASS. No em dash or en dash in `merged-output.md`. |
| V8 rejected content | PASS. No `test_changes.py:650` cite, no `adherence_summary`; the "12 of 15 fully adherent" text appears once, in the Verdict's "Not carried" line. |
| V9 evidence cites | PASS. 87 path-style cites and 53 `plan:` / `gate:` shorthand cites were extracted and searched in the source files (both variant cards, the probe, the consensus, both Round 2 advocate files, base-selection and the plan). 73 and 44 matched the source text verbatim. The other 14 and 9 appear in the sources in list shorthand (for example `source:166`, `Tasks ... 6 (131), 7 (145)`, `plan:43, :100-102, :117`) and were each confirmed by a second search. Nothing was found that no source contains. |
| V10 labels | PASS. "UNVERIFIED" (F2), "read, not run" (F6, F9), "not reopened" (F6), "unverified, left open" (F9), "not verified (static probe)" (F14, Invariants) and "speculative" (N3) are present. |
| V11 contradiction re-scan | PASS. Checked by search and by reading: F2 removes paging, so the only other "pages" mentions are N3's explained card wording and F2's own text; "forever" appears only as "not forever" (F6) and as the 300-PR case (N4); F4 says Tasks 3-7, 10, 11 and 14 need no bullet and F14 flags that as a reading to be stated, which is consistent; F1 keeps the fixture fix in Task 5 only and N4 repeats that; F6 is Medium everywhere it is mentioned; the Verdict, Counts and block grades agree. No new contradiction was found. |

Manual notes: the two checks V9 and V11 are not mechanical proofs. V9 shows each cite exists in a source; it does not re-open the repository files. That matches the rule to copy cites from the sources only.

## Summary

- Planned changes: 22 of 22 APPLIED, 0 SKIPPED. The 6 rejected changes were confirmed absent.
- Output: `merged-output.md` has the Verdict (FAIL, adversarial, convergence 0.95, confidences 0.74 and 0.89, scores 0.870417 against 0.763333), 14 findings (5 blocking, 9 Medium), 4 note blocks (8 Notes), one report coverage note, the counts and the invariants table (INV-001 resolved by F5; INV-002 to 004, 006 to 009 and 014 recorded as findings; INV-005 a confirmation; INV-010 to 013 Notes).
- Evidence: every cite comes from a source file; "not opened", "unverified" and "read, not run" labels were kept.
- Open items for the orchestrator: the plan header says F1-F17 against 14 findings; the base card's three `[INFERRED]` lines are not carried; F5 was not debated; A-006 stays unresolved, so cited plan lines will move once the plan is repaired. Details are under "Adjustments and items for the orchestrator".
- Files edited: only `merged-output.md` and `merge-log.md` in the folder F.
