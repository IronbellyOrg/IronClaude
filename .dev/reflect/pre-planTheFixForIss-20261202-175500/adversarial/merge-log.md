# Merge Log

## Metadata
- Base: Variant 2 (reviewer-2-card, qa), `variant-2-original.md`
- Incorporated: Variant 1 (reviewer-1-card, analyzer), `variant-1-original.md`
- Plan: `refactor-plan.md` (Changes 1 to 12, applied in order)
- Executor: merge-executor agent
- Output: `merged-verdict.md`
- Changes applied: 12 of 12
- Status: complete; one citation dropped, no finding dropped
- Timestamp: 2026-12-02T18:06:21Z

## Changes Applied

| Change | Status | What was done | Provenance tag |
|---|---|---|---|
| 1 | applied | Replaced the base's five-column card table (grade and evidence in one cell) with one findings table: id, final grade, class, plan tasks affected, finding, evidence, source. Used the four grade values the caller named; the plan's fifth value, Blocking (Safety), has no finding, so it does not appear. Dropped the base's "Calibrated self-confidence" section, replaced by "Calibration used" as the caller asked. | Variant 1 S-001, S-002 |
| 2 | applied | Row M1, Blocking (Decision), Tasks 5, 6, 8; all five plan and spec citations kept; added the debate's transcript record-type fact and the correction direction. | Variant 2 D3 (C-010) |
| 3 | applied | Row M2, Blocking (Missing), Task 11 and 15; base D4 merged with Variant 1 D2 reasoning (lapse line prints only on a later sweep; dashboard non-goal); WORKER-CONTRACT.md:324 added. | Variant 2 D4 + Variant 1 D2 (C-001) |
| 4 | applied | Row M3, Blocking (Missing), Tasks 13, 14, 15; dependency chain, sync order, scratch-worktree delivery gap and repair loop; correction direction added. One citation dropped (source.md:1, see below). | Variant 1 D1 (C-002) + debate |
| 5 | applied | Row M4, Medium (override), Task 1; grade note moved to "Grades set against the debate". | Variant 2 D1 (C-008) |
| 6 | applied | Row M5, Medium, Task 1; class "Necessary deviation in part; Drift"; handoff correction. | Variant 2 D2 (C-009) |
| 7 | applied | Row M6, Medium (override), Tasks 12, 13; grade note moved to "Grades set against the debate". | Variant 2 D5 (C-011) |
| 8 | applied | Row M7, Medium (override), Task 14; grade note moved to "Grades set against the debate". | Variant 2 D6 (C-012) |
| 9 | applied | Row M8, Medium, Tasks 5, 6, 7, 8, 11; re-plan gate correction. | Variant 1 D3 (C-003) |
| 10 | applied | Row M9, Medium, Tasks 2, 6, 9. | Variant 1 D4 (C-004) |
| 11 | applied | Rows M10, M11, M12 as Note, class none (M11 class corrected from Authorized expansion; M10 not drift per source.md:40). | Variant 1 D5, D6, D7 (C-005, C-006, C-007) |
| 12 | applied | Verdict line "Sound with fixes: 3 Blocking, 6 Medium, 3 Note", stating decision 4 is not implemented (M2) and the paid proof is not ordered after decisions 1 to 3 (M3); Variant 1's "four decisions carried through" (X-002) not repeated. "Checked and cleared" with the two cleared checks; "Grades set against the debate" naming M4, M6, M7. | Variant 2 verdict and Notes; Variant 1 D8 |

## Citation re-check

All plan and spec lines were re-Read in full in this run, plus classify.py:340-359 and WORKER-CONTRACT.md:320-327.

| Citation | Used in | Result | Reason |
|---|---|---|---|
| plan:78 | M1, M8 | kept | "and no later user record exists"; names `TranscriptTail` and `probes._tail_from_bytes` |
| plan:82 | M1 | kept | "or whose last record is a user record, yields none" |
| plan:89 | M1, M8, M9, M12 | kept | settle clause, `_rule_terminal_ask`, one entry per ask id, "after `fenced` and before `working`" |
| source.md:9 | M1 | kept | "wrongly treated as already answered rather than relayed" |
| source.md:13 | M1 | kept | "every real ask reaches the coordinator" |
| source.md:20 | M2 | kept | decision 4: sweep re-arms itself or the dashboard shows the asks |
| plan:143 | M2 | kept | contract wording plus `_footer`/`_header` lapse line only |
| plan:146 | M2 | kept | acceptance checks the re-arm wording and lapse line only |
| plan:24 | M2 | kept | non-goal "building the dashboard itself (issues 409 and 716)" |
| WORKER-CONTRACT.md:324 | M2 | kept | "Phase 1 adds this duty, not a scheduler." |
| plan:175 | M3 | kept | Task 14 "Depends on: Task 13" |
| plan:187 | M3 | kept | Task 15 "Depends on: Task 11, Task 14" |
| plan:164, :153, :107, :97, :87, :76 | M3 | kept | dependency lines 13 on 12, 12 on 8, 8 on 7, 7 on 6, 6 on 5, 5 on 1 |
| plan:43, :54, :64, :119, :129 | M3 | kept | Tasks 2, 3, 4, 9, 10 depend on 1, 2, 3, 2, 9; none is on the path to Task 14 or 15 |
| plan:189 | M3, cleared | kept | `make sync-dev` only in Task 15; stage nothing under `.claude/` |
| plan:166 | M3, M10, M11 | kept | "one scratch worktree at Orca's default location"; `[ASK-RELAY]` brief; cases C1 to C6 |
| plan:177 | M3, M7 | kept | "fix the mechanism in the file the failure names ... and rerun"; run once and copy evidence |
| source.md:1 | M3 | dropped | the plan claims this line says the paid suite proves the four decisions; the line lists the decisions and asks to include the paid suite as plan tasks, but does not say the suite proves them |
| source.md:18 | M3 | kept | "The marker goes into the worker contract and the launch prompt" |
| source.md:28 | M4, M5, M8 | kept | "create a Dispatch for each typed task"; "Inspect the #950 worker design ... when available"; "Post the completed brainstorm output to the issue."; "Compare without choosing in advance" |
| plan:31 | M4, M5, M8, M9, grades | kept | five options without "Dispatch for each typed task"; 950 route only via S13 row; conditional post; id format settled by Task 1 |
| source.md:22 | grades (M4) | kept | "compares only how to build them": supports that the four decisions are not open, which is what the reason uses |
| plan:155 | M6 | kept | module skip on both switches; `paid_real` deselected by default |
| plan:158 | M6 | kept | "collects and skips every paid test with a message naming the two switches" |
| plan:159 | M6 | kept | `tests/paid/test_budget.py` |
| plan:171 | M6 | kept | collect-only "lists six tests" |
| source.md:34 | M7, M11 | kept | reviewer run and inspection; three required cases |
| plan:180 | M7, grades | kept | `summary.md` with all six cases |
| plan:177-181 | M7 | kept | no reviewer step in Task 14 |
| plan:34-37 | M8 | kept | Task 1 acceptance names a chosen mechanism without requiring the transcript route |
| source.md:38 | M8 | kept | "Recommended: read the transcript, not the screen." |
| source.md:17 | M9 | kept | "Each ask carries an id so a question seen through both channels is one question." |
| plan:121 | M9 | kept | `ask` "carries the ask id", no origin stated |
| plan:92 | M9 | kept | "the same ask seen on a Dispatch row and by polling is one row" |
| source.md:40 | M10 | kept | "Coordinator brief requires each relayed ask to print a line starting `[ASK-RELAY]`" |
| source.md:19 | M11 | kept | decision 3, claimed sessions bind to the Run |
| plan:131 | M11 | kept | phrase pin for the claimed-session rule |
| classify.py:349-351 | M12 | kept | `fenced`, `waiting_signal`, `working` |
| plan:141, :36 | cleared | kept | Task 11 depends on Task 7; owner's go gates later tasks |
| plan:193 | cleared | kept | no `.claude/` path staged |

Findings dropped: none. M3 keeps eleven valid citations after the drop.

## Post-Merge Validation

| Check | Result | Detail |
|---|---|---|
| Structural integrity | pass | One H1, then five H2 sections (Verdict, Findings, Grades set against the debate, Checked and cleared, Calibration used); no skipped heading level |
| Internal references | pass | Every M-id referenced outside the table (M1, M2, M3 in Verdict; M4, M6, M7 in two later sections) resolves to a table row; M1 to M12 each appear once as a row |
| Contradiction re-scan | pass | Verdict counts (3 Blocking, 6 Medium, 3 Note) match the table grades; the verdict's decision 4 statement agrees with M2; no row repeats X-002 or the dropped C-005 Drift grade or C-006 class |

## Summary
- Planned: 12
- Applied: 12
- Failed: 0
- Skipped: 0
- Citations dropped: 1 (source.md:1 in M3)
- Findings dropped: 0
