# Reviewer 2 brief (persona: qa, model class: haiku). Audit only; make no change to any file.

You audit a PROPOSED plan (UC-1, pre-execution) against its driving spec. Output: a list of findings. For each finding give: id (F1, F2, ...), severity label (CRITICAL, MAJOR or MINOR), whether it is blocking, one `file:line` citation read from the files named below, the claim in one or two sentences, and what in the plan would change if the claim were fixed. Also give: a coverage verdict per row of the coverage slice, a best-practice grade 0 to 5 for the plan, and a self-confidence 0.00 to 1.00 for your whole review. Blocking means: correcting it would change a named decision, a required deliverable is missing, or running the plan would lose data, expose a secret or act outside scope. Everything else is Medium or Note. Return your answer as text; do not write files.

Files you may Read: `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/TASK-WF-issueSummary-20261208-160723.md` (the plan), `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/source.md` (the spec; read all 44 lines), `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md`, and the repository files cited below.

## T1 card excerpt

Persona lens (qa): coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Verbatim from the Tier 1 card (`.dev/reflect/pre-issueSummary-20261208160851/artifacts/reflection-card-t1.yaml`):

- the plan covers the single remaining paid rerun, its records, the U3 gate reading and the 1118 reconciliation (INF-002 to INF-006, INF-008)
- INF-001 is held only by a Constraints bullet; INF-007 (preserve settlement, option order, duplicate, concurrency checks) is only indirectly covered by Task 2's third criterion
- the plan does not build U3 and does not touch product code, as the source requires

Questions to answer: Is every spec requirement-bearing span in the matrix and mapped to a task whose acceptance criteria can fail? Can each acceptance criterion be checked by reading a file or running a named command? Is anything in the spec missing from the plan?

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-08T16:07:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1118 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1118 (do not call codegraph; use Read, Grep, Glob)

### .dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/source.md:1-44
The whole spec (44 lines). Read it from that path. Requirement-bearing spans the orchestrator found (inferred rows) are quoted in the coverage slice; any other span you find counts as a finding.

### .dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/source.md:11
"Do not repeat the four fixes, the completed evidence run, or the already settled printing-choice brainstorm; reconcile #1118 with #1142 and perform the remaining work once through that follow-up. The original acceptance criteria are not fully satisfied today, so the current evidence alone is not grounds to mark everything done."

### .dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/source.md:17
"The owner comment on #1118 lifts the original 25 USD cap for its planned paid runs. This worker performed no paid run, and the recorded FAIL outcomes must not be relabeled as passes or taken as proof that later assertions in those cases ran."

### tests/paid/test_terminal_asks_real.py:508-510
```python
        suite.capture_titles("at-ask")
        suite.capture_sweep("default")
        suite.capture_sweep("run")
```

### tests/paid/harness.py:52-55
```python
DELIVERY_LIMIT_S = (
    600  # decision 1: 10 minutes from the worker's turn end (15 when degraded)
)
GRACE_S = 120  # extra waiting time so a late relay is measured, not missed
```

### .dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md:470-474
Design section 8.2, blockers before the paid rerun: "3.4 tests (a) to (e) green ... `tests/paid` green and `--collect-only` listing seven cases. The relay-message reader fixtures cut from the attempt-3 transcript (3.1) green."

### .dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md:240-243
Design section 3.6 evidence table: `titles/<label>-worker-list.json` and `worker-show` files with labels `at-ask` and `at-end`; `sweeps/default/` and `sweeps/run/`; "one line per first-time gate | the case notes | INV-020: C1 nudge and answer, C2 still pending, C4 one row, C5 `find_runs`, C6 settlement".

Facts read in this run: PRs 1225 and 1226 are merged; `tests/skills/test_turn_end_marker.py` exists; `src/superclaude/cli/sweep/testsession.py` does not exist.

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-005 recorded FAILs not relabeled as passes | C-05 | mapped (Constraints, Task 3) | source.md:17 |
| INF-006 owner lifts the 25 USD cap | C-06 | mapped (Task 1 body, Constraints) | source.md:17 |
| INF-007 preserve settlement, option order, duplicate and concurrency checks | C-07 | partial (Task 2 criterion 3 only) | source.md:29 |
| INF-008 excludes the skill-marker and paid-session-filtering additions | C-08 | mapped (Constraints, Task 4 criterion 3) | source.md:15 |

Matrix totals: coverage_pct_union 0.75; unmapped union rows: INF-001, INF-007; S_dev_density 0.25.
