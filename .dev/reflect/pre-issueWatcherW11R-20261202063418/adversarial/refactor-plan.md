# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (reviewer-1 card, analyzer/sonnet)
- Incorporating strengths from: Variant 2, Variant 3
- Output: /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/reflect/pre-issueWatcherW11R-20261202063418/merged-card.md
- Planned changes: 8
- Risk level: Low (a findings list; no code)
- Merged grading rule: Blocking only for (a) Decision, (b) Missing, (c) Safety; else Medium; else Note. The reviewer label is information only.

## Final merged findings (the target content of merged-card.md; ids, grade, raisers)

| ID | Grade | Basis | Raised by | Claim in one line | Key citations |
|----|-------|-------|-----------|-------------------|---------------|
| M-01 | Blocking (a) | Decision | V1 F1(b), V2 F3 | Task 9 dry-run sets `would_launch`, so `_commit_shadow` saves the shadow file; acceptance "shadow file unchanged" cannot hold | cycle.py:1407-1419; source.md:165, :177; plan:128 |
| M-02 | Blocking (a) | Decision | V1 F1(a) | Acceptance says the dry run prints "would retry"; no source text says so; dry run prints `would_launch: N`; no task changes it | cli.py:147-148; plan:128 |
| M-03 | Blocking (c) and (b) | Safety, Missing | V1 F2, V2 F5 | Tasks 12 and 13 edit the two design docs with no owner-approval-in-chat gate | source.md:379; plan:20, :23, :157-177 |
| M-04 | Blocking (a) | Decision | V3 F1 | Task 4's 2-to-3 migration has no damaged-store rule; KeyError escapes the loader, so exit 6 `store_invalid` becomes a crash and Task 4's acceptance run breaks | record.py:272-274, :399-400; test_cycle.py:1690; test_no_text.py:692, :706 |
| M-05 | Blocking (a) | Decision | V2 F2 (label Blocking, column Medium) | Task 3 acceptance "dispatch.json byte-identical across a cycle" rejects the correct repair; a cycle still updates considered time and last_completed | cycle.py:1391-1400; plan:54; source.md:293 |
| M-06 | Blocking (b) | Missing | V2 F4, V1 F8 | Required test inventory partly absent: reservation-save failure, deadline deferral and post-save rollback, no day-cap charge, lease expiry and late marker, stderr/conflicting-id/wrong-envelope replies, no-fresh-relaunch property, and test_security_invariants.py has no task | source.md:346-354; merged-requirements.md:269-280; plan:87-91, :123-129 |
| M-07 | Medium | | V1 F3, V2 F7 (Note) | Task 7 adds `retry_no_prompt` and `retry_id_unusable` rows the source says are status-only (9 rows in source, 11 in plan); changes pinned lists | source.md:71, :324; plan:99; test_audit.py:88, :157 |
| M-08 | Medium | | V1 F4 | Task 9 stop rule differs from source 4.2 step 3.3 and omits step 3.1 | source.md:143-145; plan Task 9 |
| M-09 | Medium | | V1 F5 | Task 9 "definite no" does not say which `_revalidate` outcomes count; `budget_exhausted` and `implement_source_*` must not spend the retry (V1's cite source.md:57 corrected to :167) | cycle.py:1189-1190, :1247-1250; source.md:167 |
| M-10 | Medium | | V1 F6, V3 F3 | Task 4 test-edit list incomplete | test_record.py:86-106, :420, :453, :477, :509, :2417; test_cycle.py:3473, :5146 |
| M-11 | Medium | | V3 F2 (Blocking) | Task 8 and source name `_approve` as the only `_Cand.issue` reader; `_examine` also reads `c.issue.assignees` | cycle.py:962, :1135; source.md:154 |
| M-12 | Medium | | V1 advisory | A retained undiscovered Implement entry may fail `implement_source_unknown` (seen_status pruned); the plan's named test expects it to pass. Reachability not read | record.py:794-799; predicates.py:349-355; cycle.py:1247-1250 |
| M-13 | Medium | | V2 F1, V1 F10 | Coverage matrix does not inventory the source body (75% union, parsed-sparse) and has mapping errors (R-1 shown UNMAPPED, others). Mapping-error list not re-checked | artifacts/coverage-matrix.json:18-22 |
| M-14 | Medium | | V2 F6 (Blocking) | Operation-id path fix is out of this plan (owner answer, plan:20) but no prerequisite note keeps "only then merge W11"; that wording is only in merged-requirements, not source.md:383-385 | merged-requirements.md:219-222; plan:20 |
| M-15 | Medium | | V1 F7 | Source 7.2 lists "Implement entry skipped", contradicting D-8; plan correctly omits it (source defect) | source.md:362, :24, :285 |
| M-16 | Note | | V1 F9, V3 F4-F6 | Line-cite drifts and form (PendingContext callers 2034/2477/230; test_predicates 766/770 are def lines; predicates cite 389-398; source 4.4 step 7 says OSError but `_save` raises `_Stop`; test_record.py:484 passes unchanged; other loaders gain the migration step) | cycle.py:635-639 and others |

Checked and correct (not findings): task order is acyclic; Task 3 carries R-1 content (SKEW_WARN_S); Task 4 and Task 8 line ranges per V3; `find_orca` returns `str | None`.

## Planned Changes
1. Start from V1's list as the spine.
2. Re-grade V1 F5, F6 by consequence and fix its two source line cites.
3. Insert V2 F2, F4, F6, F1 as M-05, M-06, M-14, M-13.
4. Insert V3 F1 as M-04; V3 F2 as M-11 graded Medium.
5. Merge duplicates: M-01 (V1 F1b + V2 F3), M-03 (V1 F2 + V2 F5), M-06 (V2 F4 + V1 F8), M-07, M-10.
6. Fold notes into M-16.
7. Add a "refuted" column (none refuted) and a "citations checked" line.
8. Add the grade tally.

## Changes NOT Being Made
| Diff Point | Non-Base Approach | Rationale |
|---|---|---|
| X-003 | Keep V3 F2 Blocking | Card itself says the change is safe; nothing rests on it |
| X-001 | V1 F3 / V2 F7 as Blocking or Note | Plan rests on no count; Task 7's acceptance is met (Medium) |
| DP-3 | V2 F6 Blocking | Spec step not named in source; W11 inert while gate False |

## Review Status
- [x] Auto-approved (default)
- Approved by: auto
