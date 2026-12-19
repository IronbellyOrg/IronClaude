# Refactoring Plan: Merge into Base (reviewer-1-card)

## Overview

- Base: reviewer-1-card (`/home/coder/workspaces/worktrees/IronClaude/issue-1252/.dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/artifacts/reflect-pre-1/reviewer-cards/reviewer-1-card.yaml`, persona analyzer)
- Incorporating from: reviewer-2-card (`/home/coder/workspaces/worktrees/IronClaude/issue-1252/.dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/artifacts/reflect-pre-1/reviewer-cards/reviewer-2-card.yaml`, persona qa)
- Output: `merged-verdict.yaml` in this folder, the merged verdict file the caller asked for (keys: merge_method, verdict, convergence_score, base_variant, source_cards, merged_findings).
- Planned changes: 6
- Risk level: Low overall. The merge copies findings; it never rewrites a finding's id, severity, blocking, claim or citations.

Merge rules for every change:
- Each merged_findings entry copies `id`, `severity`, `blocking`, `claim` and `citations` exactly as written in its card's findings-v2 JSON line, plus `source_card` (the card path).
- Each entry adds one field, `disposition`, a mapping with: `status` (kept, downgraded or dropped), `reason` (one line from the debate), `blocking_flag_correct` (true or false) and, where the debate changed it, `blocking_after_debate` and `severity_after_debate`. The original `blocking` and `severity` values stay untouched.
- No finding may be added that is in neither card. Invariant-probe items are not findings and do not enter merged_findings.
- verdict = FAIL when any entry's effective blocking value (`blocking_after_debate` if present, else `blocking`) is true; otherwise PASS.

### Change 1: Carry every base finding with its disposition (from base)
- **Source**: reviewer-1-card findings block, F1-F5
- **Target**: merged_findings, entries 1-5 (append, input order)
- **Rationale**: scoring matrix U-001, U-002, U-003, X-002, X-003; both Round 2 disposition tables.
- **Integration point**: dispositions:
  - F1: status kept; reason "Confirmed at the pinned commit (activate exits on off at lines 33-36 before the statusline step at line 73); guide lines 517-524 are in neither Task 4's sections nor Task 5's change list; non-blocking because plan line 100 bars unsupported session claims, but the fix is still needed."; blocking_flag_correct true.
  - F2: status kept; reason "Same gap as reviewer-2-card F2; the invariant gate (INV-001, INV-002, INV-003) and both rebuttals' 'required before execution' edits show the plan as written can report REQ-1252004/005 covered with zero evidence, so blocking=false is wrong."; blocking_flag_correct false; blocking_after_debate true.
  - F3: status kept; reason "Task 4 section 3 (plan line 74) records only /ponytail lite while Task 5 (plan line 91) asserts full, ultra and bare /ponytail; both advocates kept it as MINOR."; blocking_flag_correct true.
  - F4: status kept; reason "Source line 16 is a worker-estimate line, no numbered requirement names a full suite, sync has nothing to check, and sc-implement extras run lint and tests advisory; MINOR non-blocking holds (merged with reviewer-2-card F1)."; blocking_flag_correct true.
  - F5: status dropped; reason "Plan line 46 is a Task 2 check and Task 3 runs after Task 2 (plan line 54); both advocates dropped it in Round 2."; blocking_flag_correct true.
- **Risk**: Low (copy plus annotation).

### Change 2: Incorporate reviewer-2-card F1 as downgraded (from reviewer-2-card)
- **Source**: reviewer-2-card findings block, F1
- **Target**: merged_findings entry 6 (append)
- **Rationale**: X-002 (95%, both advocates; reviewer-2-card advocate conceded in Round 1 and Round 2 (a)).
- **Integration point**: status downgraded; reason "Source line 16 sits in the 'worker estimate, not measured' block and no numbered requirement names a full suite, lint or sync; the reviewer-2-card advocate conceded the MAJOR blocking rating (merged with reviewer-1-card F4)."; blocking_flag_correct false; blocking_after_debate false; severity_after_debate MINOR.
- **Risk**: Low.

### Change 3: Incorporate reviewer-2-card F2 with its blocking flag upheld (from reviewer-2-card)
- **Source**: reviewer-2-card findings block, F2
- **Target**: merged_findings entry 7 (append)
- **Rationale**: X-001 and X-003 (judge ruling 70% after the invariant gate); C-001 (remedy narrowed).
- **Integration point**: status kept; reason "Blocking upheld: plan line 75 lets every Task 4 section end not checked while plan line 67 still claims REQ-1252004/005, and the rule used to clear it cannot fail (INV-001); the fix is a per-requirement stop and evidence label in Task 4, not a live session, which plan line 71 rules out as written."; blocking_flag_correct true.
- **Risk**: Low.

### Change 4: Incorporate reviewer-2-card F3 (from reviewer-2-card)
- **Source**: reviewer-2-card findings block, F3
- **Target**: merged_findings entry 8 (append)
- **Rationale**: C-003, U-004 (95%, both advocates).
- **Integration point**: status kept; reason "The coverage matrix (reviewer-2 brief lines 16-36) omits source line 14's backed-up migration; plan line 92 already covers it, so it is a record defect needing no plan edit."; blocking_flag_correct true.
- **Risk**: Low.

### Change 5: Add an explicit verdict (structure from reviewer-2-card, value from the judge)
- **Source**: reviewer-2-card line 8 ("**Verdict**: FAIL, two blocking findings"); value from scoring matrix X-001
- **Target**: top-level key `verdict`
- **Rationale**: S-002 and COMP-4/CLR-5 (base has no verdict line); X-001 final FAIL because reviewer-1-card F2 and reviewer-2-card F2 carry an effective blocking value of true.
- **Integration point**: `verdict: FAIL`.
- **Risk**: Low.

### Change 6: Fill the header keys
- **Source**: debate-transcript.md Convergence Assessment; base-selection.md
- **Target**: top-level keys
- **Integration point**: `merge_method: adversarial`; `convergence_score: 0.857` (12 of 14 points); `base_variant: reviewer-1-card`; `source_cards:` the two card paths, reviewer-1-card first.
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-001, S-003 | reviewer-2-card's second representation (Deviations table) | The table conflicts with its own findings block (MEDIUM/LOW versus MAJOR/MINOR); conceded by the reviewer-2-card advocate. The findings-v2 lines are the authoritative copy. |
| C-004 | Deviation labels "Drift" | Post-execution taxonomy applied before execution; conceded. Dispositions use kept, downgraded, dropped as the caller asked. |
| C-005 | Card identity metadata | Unresolved split and changes no finding; not part of the merged verdict keys. |
| INV-004 to INV-013 | Fault-finder MEDIUM and LOW items | Not findings in either card, so they cannot enter merged_findings; they are listed in invariant-probe.md and the return contract for whoever revises the plan. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A copied field drifts from the card | Re-copy from the card JSON line; the validation step compares every copied field |
| 2 | Low | Same | Same |
| 3 | Low | Same | Same |
| 4 | Low | Same | Same |
| 5 | Low | Wrong verdict | Recompute from effective blocking values |
| 6 | Low | Wrong header value | Re-read the transcript and base selection |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-17T15:20:00Z
