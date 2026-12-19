# Refactoring Plan

## Overview

- Base variant: variant-2-original (reviewer 2, qa lens, opus class), selected in `base-selection.md`.
- Incorporated: variant-1-original (reviewer 1, analyzer lens, haiku class), the Round 2.5 invariant probe (`invariant-probe.md`) and the Tier 1 card (`../../reflection-card-t1.md`).
- Output: `merged-reviewer-card.md` in `<reflect-pre>/adversarial/` (findings M1 to M10) and `merge-log.md` in this folder. Final counts: Blocking 2, Medium 4, Note 4.
- Grading rule: Blocking only when correcting the text would change a named decision, outcome or acceptance check the plan rests on, or a required step is absent in substance, or following the plan would lose data or act outside scope (name which). A real defect that nothing named rests on is Medium. Wording, form, or a wrong label or line number on a true statement is a Note.
- Paths: `plan` = .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md, `spec` = .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md.

## Planned Changes

### Change #1: M1, Blocking (Decision), the diff is counted once, after Task 4
- Source: variant-1 F1 and variant-2 F1 (same finding). Integration: restructure into one finding.
- Content: plan:112 counts the diff after Task 4 and keeps Task 5 in the same pull request when the sum is under 400; nothing counts again after Task 5 (plan:132), so the total can pass 400 (spec:41). The plan followed the earlier review's M4 (spec:71, "decides the split before the guard task starts"), which conflicts with spec:41; the corrected plan says spec:41 overrides M4.
- Consequence (single fix, shared with M2): Task 5's closing acceptance recounts the whole diff and writes the count to `./artifacts/diff-count.md` (task-owned evidence belongs under ./artifacts); the stale text at plan:23 ("decides before Task 5 starts") and the split rule in Task 4's acceptance at plan:112 are removed so one rule remains.

### Change #2: M2, Blocking (Missing), no step carries out the split
- Source: variant-2 F2, with probe INV-003, INV-004, INV-005, INV-013 (the debate's single fix and its additions). Integration: restructure.
- Content: the plan says a split happens (plan:112) but no step does it; the executor runs every task in order on a frozen plan and archives only when every task is complete (~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:44-48), so a task cannot be deferred, and a restore step inside Task 5's acceptance would fail the final review of that task (probe INV-003). The executor commits nothing unless asked (refs/commit-step.md:3), so all tasks end in one uncommitted tree (INV-004).
- Consequence: a delivery rule in the Constraints, run by the worker after the executor finishes, not a task: if the count in `./artifacts/diff-count.md` reaches 400, split by file; the first pull request holds every changed file except src/superclaude/cli/asks/decision_ingest.py and tests/asks/test_decision_cursor.py, the second holds those two and is based on the first branch, not on integration (Task 5 imports `_marker_key` of Task 1, INV-013), and each is counted against its own base; the first pull request alone is counted too and, if it reaches 400, the worker stops and reports it to the coordinator instead of opening it (INV-005); the full checks rerun on the first branch without the two files; both descriptions carry the split notice and the phase numbering.

### Change #3: M3, Medium, new tests are run by id only in Task 4
- Source: variant-2 F3 (grade kept). Content: constraint plan:25 says new tests run by id; only Task 4 does (plan:111); plan:52, plan:73, plan:84 and plan:132 run whole folders and "every test that passed before still passes" does not require a new or the rewritten test to pass. Cite plan:84 and plan:132 (the card's "plan line 198" does not exist; the plan has 132 lines). Consequence: each task's run step names its new test ids and requires them to pass, the rewritten repair test included.

### Change #4: M4, Medium, the Task 4 sweep-payload test cannot use the sweep fixtures from tests/asks
- Source: variant-2 F4 with probe INV-012. Content: the fixture at tests/sweep/test_relay_contract.py:46-47 needs `sweep_root`, `patch_orca`, `patch_git` and `fixed_now` (tests/sweep/conftest.py lines 112, 160, 170, 358) and the autouse fixtures at conftest.py:22 and :45; none is visible under tests/asks; the fixture hard-codes a record time 10 minutes before now (test_relay_contract.py:71). Consequence: Task 4 puts test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed in tests/sweep/test_relay_contract.py (already on the file list) with a fixture variant that sets the last activity 73 hours before now, and the "ten tests" count of plan:111 becomes nine in tests/asks/test_asks.py plus this one.

### Change #5: M5, Medium, the count has no unambiguous base or pathspec
- Source: probe INV-006 and INV-007 with the Tier 1 card's F4. Content: "the integration branch" (plan:112) can be read as the local `integration` branch, which is behind `origin/integration` (the orchestrator's check: `git rev-list --count integration..origin/integration` printed 248; the agent had 245); `.dev/issues/1452/` (about 4,425 lines, untracked) lies outside `.dev/tasks`; spec:41 exempts only `.dev/tasks`. Consequence: the count is `git diff --numstat origin/integration` over every file outside `.dev` (added plus deleted), because the plan package and the issue records are never part of the code change; the plan says why.

### Change #6: M6, Medium, the merge changes `record_ts` and `moved_on` of the surviving ask (unverified lead)
- Source: Tier 1 card F5 (calibrator's missing risk). Content: the surviving earliest copy keeps its `record_ts` and `moved_on`; the report ages an ask from `record_ts` (src/superclaude/cli/sweep/report.py:345-350) and `_marker_asks` sets `moved_on` true for every earlier copy (src/superclaude/cli/sweep/asks.py:110). Consequence: Task 1's five-copy test also asserts `record_ts` of the earliest copy and the PR description limit names the aging; unverified, not traced at runtime.

### Change #7: M7 to M10, Notes
- M7: `_marker_key(ask)` takes an ask but Task 5 compares a plain dict view (src/superclaude/cli/asks/decision_ingest.py:818-820; src/superclaude/cli/sweep/asks.py:153-157); define the key over the question text in Task 1 (variant-2 F5, regraded from Medium to Note, plan:121 already tells the implementer to read `_block_text`).
- M8: limits M18 and M21 of the first review are missing from the PR description duties at plan:26 (variant-2 F6, regraded to Note; spec:83-86 lists them as notes to take when cheap).
- M9: two test descriptions omit a needed condition: the repair-link test needs a refusal record between the copies (src/superclaude/cli/sweep/asks.py:656), and the five-copy relay test must turn the evidence objects into payload dictionaries with `project_key` or an `orca:` row id (src/superclaude/cli/asks/relay.py:181-187) (variant-2 F8).
- M10: the 460 to 530 line estimate (plan:23) has no recorded basis and is probably low (about 31 new tests, probe INV-009, an extrapolation) (Tier 1 card F2 with INV-009); the size rule does not depend on it.

### Dropped or withdrawn
- variant-2 F7 (coverage matrix) is not a plan defect. variant-1's self-report `GPT-5.4` and variant-2's `claude-gw-tier1a` are recorded as telemetry only (identity_source requested-pinned).
- Probe items marked ADDRESSED (INV-001, 002, 008, 010, 011, 014, 015, 017, 018) and the reply-observed close of stored duplicate rows (Tier 1 card F6, already a PR description limit at plan:26) need no finding.

## Changes NOT Being Made

| Diff point | Non-base approach | Rationale |
|---|---|---|
| S-002 | recording reviewer self-reports as findings | Self-reports do not establish identity; telemetry only |
| C-007 | variant-2 F7 matrix claim | The matrix is the review's own artifact |

## Risk Summary

All changes edit review text only: Low risk; the original cards stay in `reviewer-cards/`.

## Review Status

Auto-approved (non-interactive run).
