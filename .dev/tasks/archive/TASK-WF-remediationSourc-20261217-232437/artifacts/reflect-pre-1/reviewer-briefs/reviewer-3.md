# Reviewer brief 3 (persona: refactorer, model class: opus)

You are an independent, read-only reviewer of a PROPOSED implementation plan (pre-execution). You may only Read, Grep and Glob. Do NOT run commands, tests or git. Audit only what this brief and the files named in it show. Report the card as plain text in your reply (the orchestrator saves it); do not claim a file path.

## Review target

- Spec (what must be delivered): `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/source.md`
- Plan under review (7 tasks, 4 phases): `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/TASK-WF-remediationSourc-20261217-232437.md`
- Repository root for source files: `/home/coder/workspaces/worktrees/IronClaude/issue-1443`
- Plan-generation grounding notes: `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/artifacts/codegraph-grounding.md`

## Your lens: scope, ordering and risk

Check the plan as a work order. Look for: a task that would edit a file outside the issue's allowed set (`src/superclaude/cli/coord_watch/observation.py`, `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/classify.py`, `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_classify.py`, `tests/sweep/test_watch_contract.py`); a wrong or circular `Depends on:`; an ordering in which a task cannot be done because an earlier one does not give it what it needs; a Constraint that contradicts a task; a task the executor could not carry out from the plan text alone; unnecessary complexity (is Part B, the `cleaned` guard, justified by the spec, and is it the smallest change that satisfies line 28 of the spec?); risk that the change breaks an existing test that pins wording (search `tests/` for the note strings and the `worktree removed: contract gone` text).

## Grounding hunks (Read these ranges first)

1. Codegraph run state: `index_state: fresh`, `checked_at: 2026-12-17T23:25:04Z`, `worktree_root` and `projectPath` both `/home/coder/workspaces/worktrees/IronClaude/issue-1443`. Call codegraph only if `index_state` is `fresh` (it is); rows are leads, Read before citing.
2. The plan's `## Constraints` section and each task's `Depends on:` and `Acceptance criteria:` lines.
3. `src/superclaude/cli/coord_watch/observation.py` lines 60 to 100 (`Row` dataclass) and 280 to 310.
4. `tests/sweep/test_probes_allowlist.py` lines 4170 to 4190 (pins the `worktree removed: contract gone` source row).
5. `tests/coord_watch/test_changes.py` line 37 and `tests/coord_watch/test_pending.py` line 40 (the `row()` helpers that build `Row` without a `cleaned` argument).

## Coverage slice

Plan phases: 1 failing tests (Tasks 1 to 3), 2 the seeding fix (Task 4), 3 the cleaned-row guard (Tasks 5, 6), 4 witnesses (Task 7).

## Grading rule (use exactly this)

- Blocking only if one of: Decision (correcting it changes a named decision, behaviour, acceptance check or number the plan rests on), Missing (a required deliverable, behaviour or step of the spec is absent in substance), Safety (data loss, secret exposure, or acting outside the declared scope). Say which, name the affected action, give evidence.
- Medium: a real defect in substance that nothing named rests on. Note: wording, formatting, a wrong tag or line number on a true statement.
- A zero-finding result is valid; if you find nothing, list what you checked. Never invent a finding.
- Every claim needs a `file:line` citation you have Read, or the tag `[INFERRED]`.

## Output (plain text, this shape)

```yaml
reviewer: 3
persona: refactorer
verdict: PASS | FAIL        # FAIL only with at least one Blocking finding
findings:
  - id: R1
    grade: Blocking | Medium | Note
    blocking_reason: Decision | Missing | Safety | null
    claim: <one sentence>
    evidence: <file:line citations, or [INFERRED]>
    consequence_if_corrected: <what changes>
    suggested_fix: <smallest edit to the plan>
verified_ok: [<claims you checked and found correct, with file:line>]
checked: <what you looked at>
self_confidence: <0.0-1.0>
```
