# Refactoring Plan: Merge into Base (Variant B)

## Overview
- Base: Variant B (variant-2-original: reviewer 2, opus class, qa lens)
- Incorporating strengths from: Variant A (variant-1-original), the Round 1 and Round 2 debate (`debate-transcript.md`), and the Round 2.5 invariant probe (`invariant-probe.md`; the four HIGH UNADDRESSED items are carried in as findings so they are not lost)
- Planned changes: 12 (changes 1 to 12 below)
- Risk level: Medium overall (the merge rewrites grades and merges duplicate findings; every factual claim keeps a re-Read citation)

Merged card shape: the base card's keys (`reviewer_id: merged`, `persona: merged (analyzer + qa + invariant probe)`, `verdict`, `scope_checked`, `findings`, `matrix_gaps`, `unverified_items`, `unaddressed_invariants`, `self_reported_confidence` is dropped and replaced by `calibrated_confidence` from the two calibration blocks), with grades Blocking, Medium or Note decided by the rule: Blocking only when correcting the finding would change a named task, acceptance check, requirement coverage or safety behaviour the plan rests on, or a required deliverable is missing, or following the plan would break a safety boundary; wording slips are Note. Verdict FAIL (Blocking findings stand). The merged finding ids are M-1 to M-n; each lists its source ids.

## Planned Changes

### Change 1: M-1, nesting pins (Blocking), from Variant B R2-F1 merged with Variant A R1-2
- **Source**: Variant B R2-F1; Variant A R1-2 (adds the cite test_worker_contract.py:2570 and the generated nested-call checks)
- **Target**: Base finding R2-F1 (replace by merged)
- **Rationale**: C-001, both Blocking, 95%
- **Integration point**: keep B's claim and consequence; add A's extra citation; source ids `R2-F1, R1-2`
- **Risk**: Low

### Change 2: M-2, `write` has no plan input (Blocking), from Variant A R1-1 merged with Variant B R2-F3, strengthened by INV-008, INV-002, INV-009
- **Source**: Variant A R1-1 (grade), Variant B R2-F3 (fix text), INV-008 (the ledger lists only tasks that have records, so a halt at T3 of 14 counts 3 and a header-only ledger counts 0; `tasks_total` and `halted_task` are derived from the ledger on every exit, plan lines 66 and 81), INV-002 (`plan_sha256` of file bytes versus the stoprule `spec=` hash of re-encoded text; legacy ledgers have no PLAN: line), INV-009 (`_TASK_HEADING` matches only `## Task N` or `T..` headings, while SKILL.md:73, 87-97 enumerates checkboxes, numbered items and one task for an informal file)
- **Target**: new finding M-2, grade Blocking (raised from Medium; Round 1 and 2 both advocates agree)
- **Rationale**: C-002, X-001, A 95% / B conceded; INV-008 HIGH
- **Integration point**: consequence names a plan input to `write` (for example `--plan <f>` plus `--tasks-total <n>` counted by the protocol's own enumeration) and says which hash `plan_sha256` reports
- **Risk**: Medium

### Change 3: M-3, no input for the blocked explanation text (Blocking), from Variant B R2-F2, with INV-006 and R2-F4's path-and-age part
- **Source**: Variant B R2-F2 (kept Blocking; Variant A conceded), INV-006 (free text into stdlib-written YAML needs a quoting and size rule)
- **Target**: base R2-F2, extended with the YAML-safety part
- **Rationale**: C-003, B 90%
- **Integration point**: keep B's text; add that the question text is data, never parsed for status (A-003), written with a safe scalar form, and that the three ineligible halt reasons need a fix-or-resume test
- **Risk**: Low

### Change 4: M-4, per-task checks run before the plugin mirror (Blocking), from Variant A R1-3 widened
- **Source**: Variant A R1-3; Variant B round 2 response 2 (Tasks 7, 8, 9 and 10 fail: test_implement_commit_option.py:136-138; test_implement_saved_prompt_rule.py:91-93; test_confirmation_channels.py:314-318; test_workflow_archive.py:1262-1265 per INV-023); INV-010 (Constraints say Task 13, the copy step is Task 14, plan:20 and :229); INV-014 and INV-018 (the mirror task's `diff -r` and the file lists omit a new ref; `__pycache__`)
- **Target**: new finding M-4, Blocking, classified as execution order (not an owner decision)
- **Rationale**: C-004, X-002, A 99% in Round 1; both agree
- **Integration point**: consequence: each editing task copies its own changed files (and the new ref and script) to `plugins/superclaude/` in the same task; fix the Task 13 versus Task 14 wording; the last task keeps only the parity pin, `make sync-dev` and the full run
- **Risk**: Medium

### Change 5: M-5, resume route versus the brief guard (Blocking), from Variant A R1-4 with the Round 2 settlement and INV-015, INV-016, INV-017
- **Source**: Variant A R1-4; Round 2 B settled points (resume `Command:` carries `--unattended`, a new `--report-dir` and the same `--plan-review`; the worker session records the Ruling before the command, WORKER-CONTRACT.md:64, 349-351; "Ruling written" resume Tasks need the same flagged line, line 355; the `--commit-tasks` clause of line 351 becomes unreachable, line 43; keep the pins at test_confirmation_channels.py:84-97 and the negator rule at :391-399); INV-015 (a resume that completes a task under a Ruling is `partial`, so it never reports `succeeded`); INV-016 (the repaired brief also needs `--plan-review`)
- **Target**: new finding M-5, Blocking; plan fix, no new owner decision on the repair itself (both advocates, after Round 2); the coordinator should state the `--commit-tasks` consequence in the pull request text
- **Rationale**: C-005, X-003, A 98% (Round 1), settled in Round 2
- **Integration point**: consequence lists the five edits
- **Risk**: Medium

### Change 6: M-6, `argument-hint` must end with `[--commit-tasks]` (Blocking), from INV-021
- **Source**: Invariant probe INV-021; orchestrator re-Read tests/skills/test_implement_commit_rules.py:119-120 and src/superclaude/commands/implement.md:7
- **Target**: new finding M-6, Blocking (Task 6's own acceptance check and Task 7's `-k implement` check fail if the new text is appended after `[--commit-tasks]`)
- **Integration point**: consequence: Task 6 inserts the new hint text before `[--commit-tasks]`, or updates the test with a stated reason
- **Risk**: Low

### Change 7: M-7, new halt and Ruling lines have no classification entries (Blocking), from INV-022
- **Source**: Invariant probe INV-022; orchestrator re-Read tests/skills/test_implement_severity_static.py:21-27 and :439-453
- **Target**: new finding M-7, Blocking (`test_ac11_every_halt_stop_ruling_site_is_classified` fails for every added line in SKILL.md, ledger.md, managed-workspace.md, qa.md or retry.md that matches the site pattern; no plan task edits `_ALLOW`)
- **Integration point**: consequence: the tasks that add such lines add matching `_ALLOW` entries in the same task, or the text moves to the new ref (the scan covers five named files only)
- **Risk**: Medium

### Change 8: M-8, the gate's `check --spec` result changes after the build edits files (Blocking), from INV-001
- **Source**: Invariant probe INV-001; orchestrator re-Read stoprule.py:1644-1660, :260-285, :1941-1945 (with a matching spec hash, `check` re-reads each cited evidence file against `--root`, default the current directory; an edited file gives exit 6, the helper maps it to `tampered`)
- **Target**: new finding M-8, Blocking: it contradicts UI-27 (a finished plan re-run gives `succeeded`) and the repaired resume route; the corrected design is a choice (for example run `check` without `--spec` and rely on the helper's own spec-hash test (d), or pass a pinned root); the choice changes the gate that replaces a person's approval, so it is flagged for the owner's confirmation
- **Integration point**: consequence names both options and marks `needs_human_decision`
- **Risk**: High

### Change 9: Medium findings (M-9 to M-14), from Variants B and A, the debate and the probe
- **Source**: R2-F4 (index.lock input: a helper-only stop token plus the lock path and age through the text input; no new STOP-table code); R2-F5 (ledger grammar-example test); line budget (SKILL_LINE_CAP 230 against 221 lines, test_implement_commit_option.py:18-19, :129-131; allocation: new on-demand ref `refs/unattended.md`, SKILL.md gets four pointer lines; the ref must avoid `/sc:git` mentions and git write verbs, INV-014); INV-013 (a `--plan-only` `ready` omits resume rows P and H, `E-PLAN-CHANGED`, a corrupt ledger and an already-archived plan); INV-004 and INV-005 (where the helper's input files live and the helper's behaviour with an absent, empty or truncated ledger); the T1 card's disclosed unconfirmed plan choices (Task 2 output keys and check order, `tampered` for a PASS with `confirmed` above 0, `--exclude-json`, `E-COMMIT-*` mapped to `failed`)
- **Target**: new findings M-9 to M-14, grade Medium
- **Integration point**: one finding each, with the debate's corrections (round 2 table)
- **Risk**: Low

### Change 10: Note findings (M-15 to M-18)
- **Source**: R2-F6 (model-run acceptance proved only at text-pin level); R2-F7 (banned `=` prefix forms in `parse`); the asking-the-coordinator rule versus one contract per report directory (WORKER-CONTRACT.md:57); INV-025 (the `origin/master` pin in Task 13, unverified)
- **Target**: new findings, grade Note
- **Risk**: Low

### Change 11: `matrix_gaps`, `unverified_items`, `scope_checked`
- **Source**: Variant B (base keys); Variant A's unverified items; the orchestrator's own limits (no test was run; INV claims about `-k` selection rest on standard pytest matching)
- **Target**: base keys extended; `matrix_gaps` keeps B's 14 entries
- **Risk**: Low

### Change 12: `unaddressed_invariants` and low-severity probe items
- **Source**: INV-001, INV-008, INV-021, INV-022 (HIGH, UNADDRESSED in the debate); the LOW and remaining MEDIUM items INV-003, INV-007, INV-011, INV-019, INV-024 listed under `invariant_probe_residual` with their ids, not as findings
- **Target**: new top-level key `unaddressed_invariants` and `invariant_probe_residual`
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-003 | Variant A's path form | Both advocates preferred repository-relative paths (forced round) |
| S-004 | Variant A's category-only scope paragraph | Both preferred explicit ranges |
| C-002 grade (R2-F3 Medium) | Base grade Medium | Not kept: Both advocates agree on Blocking, so the merged finding is Blocking (change 2) |
| A's "Decision" label on R1-3 | Variant A | Dropped: both agree it is an execution-order defect, not an owner decision |
| B's claim that overflow of the SKILL.md cap is inevitable | Variant B round 1 | Not kept: not proved; recorded as Medium (change 9) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 2 | Medium | A finding is mis-graded or loses an INV citation | Revert to B's R2-F3 and A's R1-1 as written |
| 4 | Medium | The widened scope drops a task from the finding | Revert to A's R1-3 text |
| 5 | Medium | The five edits misstate the contract text | Revert to A's R1-4 text and the round-2 table |
| 7 | Medium | An `_ALLOW` consequence is overstated | Mark INV-022 PLAUSIBLE only |
| 8 | High | The gate-design finding misstates stoprule behaviour | Keep INV-001 text verbatim from the probe |
| others | Low | Additive | Remove the added finding |

## Review Status
- Approved by: auto (non-interactive)
- Approval timestamp: 2026-12-14T03:40:00Z
