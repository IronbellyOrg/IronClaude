# Reviewer 2 brief (persona: qa, UC-1 pre-execution audit of a tasklist)

You are a read-only reviewer. Audit the tasklist against its spec. Do not edit any file. Do not run shell commands. Return findings as your reply; the orchestrator saves them. Read only the files named below.

Spec: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/source.md` (49 lines).
Tasklist: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/TASK-WF-planTheFixForIss-20261202-174248.md` (15 tasks, 7 phases).

Output format: a short card with these sections in order: `## Verdict` (one line: sound / sound with fixes / unsound), `## Deviations` (a table: id, tasklist location, spec location, class from Authorized expansion / Necessary deviation / Drift / Regression-of-spec, grade Blocking (decision, missing or safety, say which) or Medium: or Note:, evidence), `## Calibrated self-confidence` (0.00 to 1.00). Cite `file:line` for every claim, re-Read the lines before citing; tag a claim without a citation `[INFERRED]`. A finding is Blocking only if correcting it would change a named decision, recommendation, acceptance check or required step the plan rests on (Decision), a required step is absent (Missing), or following the plan would lose or expose data, break a safety boundary or act outside the declared scope (Safety). Wording, labels and line-number slips on true statements are Note. Report at most 8 findings. State plainly if you find none and what you checked.

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

## T1 card excerpt

From `.dev/reflect/pre-planTheFixForIss-20261202-175500/t1-card.md` (qa slice: coverage and acceptance):

- 13 inferred requirements (INF-001 to INF-013), 0 parsed ids; `coverage_degraded: parsed-sparse`; union coverage 12/13, INF-007 ("stop at the tasklist package") has no task (process boundary).
- R5. Task 15 runs `make sync-dev` (writes `.claude/`) but forbids staging `.claude/`.
- R2. Task 11 edits the contract but depends on Task 7 only, not on the owner's-go task.
- Open question: do the acceptance criteria of Tasks 5 to 14 name checks that fail if the behaviour breaks (for example, can a grey suggestion produce a false ask in the proposed tests)?

## Grounding hunks

codegraph run state: index_state=stale-edges checked_at=2026-12-02T17:43Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-980 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-980 (do not call codegraph; use Read, Grep, Glob)

### .dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/source.md:1-49
Read the whole spec (the spec body, for the coverage audit).

### .dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/TASK-WF-planTheFixForIss-20261202-174248.md:1-200
Read the whole tasklist file.

### tests/skills/test_worker_contract.py:25 and :1316
`RULE_PHRASES` and `test_rule_check_fails_when_rule_removed`, the pin style Tasks 4 and 10 reuse.

### tests/sweep/test_classify.py:379 and pyproject.toml:108-135
The `RULES` name-order assertion and the pytest markers list with `--strict-markers` that Tasks 6 and 12 touch.

## Coverage slice

| Requirement | Card ID | Status | Grounding |
|---|---|---|---|
| INF-006 real paid suite as plan tasks | Task 12, 13, 14 | covered | source.md:34 |
| INF-008 grey suggestion never an ask | Task 5, 6, 8 | covered | source.md:13 |
| INF-009 regression gate (pytest, lint, verify-sync) | Task 15 | covered | source.md:34 |
| INF-011 focused regression tests for the mechanism | Task 4, 8, 10 | covered | source.md:34 |
| INF-012 interactive selections reach the coordinator | Task 5, 7, 8 | covered | source.md:13 |
| INF-007 stop at the tasklist package | none | process boundary | source.md:1 |
