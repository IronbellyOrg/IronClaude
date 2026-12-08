# Refactoring Plan

## Overview
- Base variant: Variant 1 (reviewer-1 analyzer card), variant-1-original.md
- Incorporated from: Variant 2 (reviewer-2 qa card), the Round 2 consensus, and the Round 2.5 invariant probe (invariant-probe.md)
- Planned changes: 9; rejected alternatives: 4
- Overall risk: Low-Medium (document merge; every finding keeps its original grade evidence)
- Merged output: ../merged-reviewers.md (merged review verdict card)

## Planned Changes

| # | Change | Source | Target in base | Integration | Rationale (debate evidence) | Risk |
|---|---|---|---|---|---|---|
| 1 | Keep finding 1 (Blocking Missing, second WORKER-CONTRACT.md hunk) as B1; add the clause-level map and the :481 insertion position (inside integration's Never bullet at :476 after "post an issue write without that issue's grant row", before "; start closeout or cleanup") | V1 finding 1; probe INV-003; V2 finding 1 | finding 1 row | replace/extend | Round 2 consensus B1 (V1 95, V2 95); INV-003 is test-enforced at test_worker_contract.py:5888-5902 | Low |
| 2 | Fold the T1.AC1 "except" fix and the Task 2 pins into B1: T1.AC1 must require the two production hunk-2 additions (:478 approval-source and code-follow-up sentences, :481 parenthetical); Task 2 adds assertions pinning the :481 parenthetical and the :478 code-follow-up sentence; add one WC-17 bullet uniqueness assertion | V1 finding 2(a)(c) rewritten; probe INV-002 | finding 1 sub-items | restructure | Both advocates accept one grouped coordinator blocker (X-001 synthesis); :96 guard already catches the :478 core sentence so only the unpinned pieces remain | Low |
| 3 | Rewrite finding 2 as B2 (Blocking Decision): T1.AC3 passes after staging with markers still present; add (i) no-marker check on the three files, (ii) INV-001: `git diff --quiet -- <three files>` exit 0 (index equals worktree) before completion, or re-stage as last step; keep Medium as recorded fallback grade for the marker part only | V1 finding 2(b); V2 concession 1; probe INV-001, INV-004 | finding 2 row | replace | V2 85 and V1 70 hold Blocking (Decision); INV-001 added by orchestrator adjudication (advocates did not see it) | Medium (grade dispute recorded) |
| 4 | Correct the false claim in V1 finding 2(c) (:96 string only at :478) | scorer K1; both advocates; orchestrator Grep | finding 2 evidence | correct | Verified by Grep on the live file | Low |
| 5 | Keep finding 3 (template unnamed, Medium) | V1 finding 3, V2 finding 2 | unchanged | keep | Both Medium; both calibrators note the template-search claim is unverifiable with Read | Low |
| 6 | Re-grade finding 4 (staging) to a conditional Medium and reword "never staged" to "not required to be staged" | V2 weakness 3; V1 concession | finding 4 row | modify | Advocates agree (V2 90) | Low |
| 7 | Add the Augment-grounding coverage Note | V2 finding 3 | new Note | append | U-002 won by V2 (95) | Low |
| 8 | Add MEDIUM INV-007 as a consumer-unknown follow-up (production WC-3 current-conversation rule versus standing orders O3, O5, O9, ":332", ":464"); mark as owner question; not a plan repair | probe INV-007 | new Medium row | append | UNADDRESSED probe item; cannot be resolved by the plan | Low |
| 9 | Add Notes: mirror equality covered only by make test (INV-006 correction of V1 finding 5); dangling `refs/ledger.md, Ruling section` reference inherited from integration, leave unfixed (INV-008); architecture reference line citations 2 off (INV-009); QA resolution must remain a single line (INV-010) | probe INV-006/008/009/010; V1 finding 5 | Note rows | append/modify | PLAN:20 forbids speculative cleanup | Low |

Also update the Coverage section: INF-004 partial, INF-008 partial, INF-005 covered (the plan states the rule; the gap is detail and guards), per the Round 2 agreement; and add V2's scope statement ("pre-execution plan review; no commands or tests run; coverage means represented by the plan, not executed").

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base was kept |
|---|---|---|
| S-001 | Shorter table (3 findings) | The extra base rows are real defects (V2 draw 95) |
| C-004 | V2's non-treatment of the staging gap | Base keeps it as a conditional Medium; dropping it would lose the test-edit handoff risk |
| C-006 | V2's INF-005 and INF-008 "covered" | Base partial for INF-008 retained; INF-005 moved to covered per Round 2; INF-004 partial in both |
| A-001, A-002 | Promoted shared assumptions | Both advocates rejected them as descriptions of the cards; the orchestrator-authored wording in diff-analysis.md was inaccurate; dropped from the consensus |

## Risk Summary
- Change 3 carries the one grade dispute (marker part: Blocking Decision vs Medium). Rollback: re-grade to Medium; the verdict stays FAIL because B1 stands.
- Change 8 imports a probe item the advocates did not debate.

## Review Status
Auto-approved (non-interactive). Approval: auto-approved; timestamp 2026-12-07T23:20:00Z.
