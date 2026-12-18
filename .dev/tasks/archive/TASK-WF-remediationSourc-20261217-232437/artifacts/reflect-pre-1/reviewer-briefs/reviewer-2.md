# Reviewer brief 2 (persona: qa, model class: haiku)

You are an independent, read-only reviewer of a PROPOSED implementation plan (pre-execution). You may only Read, Grep and Glob. Do NOT run commands, tests or git. Audit only what this brief and the files named in it show. Report the card as plain text in your reply (the orchestrator saves it); do not claim a file path.

## Review target

- Spec (what must be delivered): `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/source.md`
- Plan under review (7 tasks, 4 phases): `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/TASK-WF-remediationSourc-20261217-232437.md`
- Repository root for source files: `/home/coder/workspaces/worktrees/IronClaude/issue-1443`
- Pre-computed coverage matrix: `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/artifacts/reflect-pre-1/artifacts/coverage-matrix.md`

## Your lens: coverage and testability

For each acceptance bullet of the spec (lines 24 to 33) decide whether a task in the plan would produce a test or check that fails if the behaviour breaks, and whether each task's `Acceptance criteria:` can be verified by someone who has only the plan. Look for: an acceptance bullet with no task, or a task acceptance that cannot be run; a test the plan says will fail on unfixed code but would not; a helper or fixture the plan relies on that does not exist (check `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py`, `tests/sweep/test_watch_contract.py`, `tests/sweep/test_classify.py`); the `REQ-1443001` to `REQ-1443005` IDs and whether the plan can be traced back to them.

## Grounding hunks (Read these ranges first)

1. Codegraph run state: `index_state: fresh`, `checked_at: 2026-12-17T23:25:04Z`, `worktree_root` and `projectPath` both `/home/coder/workspaces/worktrees/IronClaude/issue-1443`. Call codegraph only if `index_state` is `fresh` (it is); rows are leads, Read before citing.
2. `tests/coord_watch/test_observation.py` lines 1 to 120 (imports, `row()`, `payload()`, `source()`), 170 to 330 (existing unread and `diff_fields` tests).
3. `tests/coord_watch/test_module.py` lines 1 to 80 (helpers, `scan()`) and 300 to 340 (the `not_seeded` and `stuck_partial` tests).
4. `tests/sweep/test_watch_contract.py` lines 28 to 135.
5. `tests/sweep/test_classify.py` lines 130 to 265.
6. `src/superclaude/cli/sweep/report.py` lines 874 to 899 (the producer of `detail.dimensions.lifecycle`).

## Coverage slice

Parsed IDs REQ-1443001 to 005: all five have no exact token in the plan (0 of 5 by ID); each is covered in content by Tasks 1, 2, 4, 6 and the Constraints section. Inferred rows INF-001 to INF-012: see the matrix file above.

## Grading rule (use exactly this)

- Blocking only if one of: Decision (correcting it changes a named decision, behaviour, acceptance check or number the plan rests on), Missing (a required deliverable, behaviour or step of the spec is absent in substance), Safety (data loss, secret exposure, or acting outside the declared scope). Say which, name the affected action, give evidence.
- Medium: a real defect in substance that nothing named rests on. Note: wording, formatting, a wrong tag or line number on a true statement.
- A zero-finding result is valid; if you find nothing, list what you checked. Never invent a finding.
- Every claim needs a `file:line` citation you have Read, or the tag `[INFERRED]`.

## Output (plain text, this shape)

```yaml
reviewer: 2
persona: qa
verdict: PASS | FAIL        # FAIL only with at least one Blocking finding
findings:
  - id: Q1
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
