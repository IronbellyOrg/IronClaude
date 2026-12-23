# Refactoring Plan (merge of two reviewer cards, issue 821 stage 2 plan review)

## Overview

- Base variant: variant-2 (reviewer 2, qa lens). Selected by tiebreaker level 1 (debate performance) after a 1.7% score margin (`base-selection.md`).
- Incorporated: variant-1 findings (reviewer 1, analyzer lens), the Tier 1 card findings both cards ruled on, and the two HIGH invariants of Round 2.5 (`invariant-probe.md`, `invariant-resolution.md`).
- Output: `merged-output.md`, one merged reviewer card in the card format below, with provenance comments.
- Change count: 19 merged findings; risk overall: Low (document merge only).

## Merged card format (the target)

Header lines `merge_method: adversarial`, `verdict: FAIL`, `base: variant-2`, `source_cards`, then `## Findings` (one bullet per finding: `ID; grade; summary; Citations: ...`), `## Checked and sound`, `## Disagreements resolved in debate`, `## Finding counts` (`blocking 3, label_high 0, medium 10, note 6`).

Finding text comes from the Tier 1 card (`.dev/reflect/pre-issue821Stage2Bo-20261222182800/t1-card.md`, rows F-01 to F-15 with their citations and recommendations), the two reviewer cards, the probe rows INV-002, INV-003, INV-004, INV-012 and INV-013 (`invariant-probe.md`) and the Round 2 notes. Every citation is copied as written in its source (repo-relative `path:line`); never add a citation that no source gave. Grades are exactly those below.

## Planned Changes (merged findings, with final grade)

| ID | Grade | Sources | Content to carry |
|----|-------|---------|------------------|
| B-1 | Blocking (Decision) | F-01, R1-F1, R2-F1 | Task 6's acceptance line "with the pull request 1611 tests unchanged" cannot hold: `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13` (`tests/issue_watch/test_cycle.py:10656-10669`) seeds a tombstone and gets compacted. Fix: say the old test is rewritten (protected entry only, no tombstone) and the tombstone case moves to the new `__w13s2` test. |
| B-2 | Blocking (Missing) | F-05, R1-F4, INV-003 | A compacted `claimed` entry leaves the coordinator's pending list and also its `result.md` and `stage.md` file scan (`discover.py:216-228`, `:402-403`); `source.md:25` and `:36` require that the coordinator can still find claimed work; the plan discloses only the list (Constraints line 22), says the reader needs no code change (Constraints line 19) and Task 10 checks only the neighbour's files. Also `status` counts fall (`cycle.py:2548-2549`). Fix: keep claimed entries out of compaction, or make the reader read `completed` rows of kind `claimed` for the listing and the file scan. Debate: both advocates graded this Medium because the loss is disclosed; the probe showed the file-scan part is undisclosed. |
| B-3 | Blocking (Safety) | INV-004, F-04, R1-F3 | Task 4 removes the row that still refuses a second launch, and only to get the file under the limit (plan line 85), against `source.md:21` ("Do not drop a protected record just to hit a byte target"), `source.md:49` ("without losing any entry that blocks a second launch") and the plan's Goal (line 15). Also the year is counted from the old entry's `updated_at` (`since=entry.updated_at`, plan line 68), so a 400-day-old entry can be compacted and evicted in one commit. Fix: remove eviction (Task 4, the `evicted_rows` key) or ship it disabled; never drop a row. |
| M-1 | Medium | F-02, INV-013 | Task 1 names three test pins of the old schema; about ten more break (`TOP_KEYS`, `:185`, `:424`, `V0_STEPS` `:459` with `:467` and `:566`, the "higher" case `:516`, `:2464`, `:2469`, `:2475`, `:2499`). |
| M-2 | Medium | F-03, R1-F2, X-001 | Task 6 (compaction wired in) comes before Task 7 (rows turned back); `Depends on` of Task 7 names Task 6 though it needs only Task 2. Both advocates conceded Medium: nothing ships between tasks. Fix: swap the order. |
| M-3 | Medium | R1-F5 | Task 2 acceptance line 54 names `mark_retry_closed` on an issue that has a row; the verb needs an entry in state `unknown` (`record.py:787`). |
| M-4 | Medium | F-06 | Task 8's claimed tests age the claim 10 minutes (`test_cycle.py:6336-6343`), so nothing is compacted and the tests cannot fail. |
| M-5 | Medium | F-07 | Task 12 cites `./artifacts/` gate logs and the scratch-copy run that no task produces. |
| M-6 | Medium | F-08 | Task 10's "listed as a report row" holds only with no kept prompt line (`discover.py:131-183`, `cycle.py:1906`). Variant 1 rejected it, then conceded. |
| M-7 | Medium | F-14, R1 regrade | Task 3's threshold test reuses `sized_store`, which holds nothing compactable, so it cannot tell `>` from `>=`. |
| M-8 | Medium | F-15, X-003 | Where the completion record lives is an owner decision (`source.md:20`) made by Task 1 without being named among the owner-reviewable defaults (Constraints line 20; Task 12). |
| M-9 | Medium | INV-002 | Compaction loses the approval event id the closing step reads from the entry (`src/superclaude/core/WORKER-CONTRACT.md:478`); not disclosed in Constraints line 22 or Task 12. |
| M-10 | Medium | INV-012 | Task 1's acceptance run includes `tests/issue_pipeline`, whose `test_the_watcher_record_module_is_not_edited` (`tests/issue_pipeline/test_approval_record.py:299-315`) fails in an uncommitted tree; the scratch-copy remedy of Constraints line 25 covers only "the gate". |
| N-1 | Note | F-09 | Task 12 carries `Covers: REQ-821002, REQ-821003` although they are not built. |
| N-2 | Note | F-10 | Tasks 2, 6 and 7 end with a "Start state:" bullet that states no check. |
| N-3 | Note | F-11, R2-F2 | Design lines `docs/designs/issue-watcher.md:125` and `:487` ("claimed: terminal", reset removes `abandoned`) stay while Task 11 says no other line changes. The label "D-14" is not in the docs. |
| N-4 | Note | F-12 | Task 3's size test "prints" two byte counts that Task 11 quotes; pytest captures output and Task 11 does not depend on Task 3. |
| N-5 | Note | F-13 | The issue's in-flight-cap watch-out is answered only by "out of scope"; no deliverable says no such cap exists. |
| N-6 | Note | R2-F3 | Task 1's pytest list names `dispatch.py` but not `tests/issue_watch/test_dispatch.py`. |

## Changes NOT Being Made

- R1's Blocking grades for the Task 6/7 order (M-2) and for the eviction clock alone: conceded to Medium by their own advocate; the eviction part is carried instead by B-3 through the probe.
- R2-F2's Medium for D-14: the label is absent from the docs; folded into N-3 as a Note.
- Variant 1's rejection of F-08: dropped after the concession.

## Risk Summary

Document merge only; rollback is deleting `merged-output.md`.

## Review Status

auto-approved
