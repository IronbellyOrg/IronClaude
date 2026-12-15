# Reviewer 1 brief (persona: analyzer, model class: sonnet). Audit only; make no change to any file.

You audit a PROPOSED plan (UC-1, pre-execution) against its driving spec. Output: a list of findings. For each finding give: id (F1, F2, ...), severity label (CRITICAL, MAJOR or MINOR), whether it is blocking, one `file:line` citation read from the files named below, the claim in one or two sentences, and what in the plan would change if the claim were fixed. Also give: a coverage verdict per row of the coverage slice, a best-practice grade 0 to 5 for the plan, and a self-confidence 0.00 to 1.00 for your whole review. Blocking means: correcting it would change a named decision, a required deliverable is missing, or running the plan would lose data, expose a secret or act outside scope. Everything else is Medium or Note. Return your answer as text; do not write files.

Files you may Read: `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/TASK-WF-issueSummary-20261208-160723.md` (the plan), `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/source.md` (the spec), `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md`, and the repository files cited below.

## T1 card excerpt

Persona lens (analyzer): find causes, contradictions and unsound steps. Verbatim from the Tier 1 card (`.dev/reflect/pre-issueSummary-20261208160851/artifacts/reflection-card-t1.yaml`):

- the plan covers the single remaining paid rerun, its records, the U3 gate reading and the 1118 reconciliation (INF-002 to INF-006, INF-008)
- INF-001 is held only by a Constraints bullet; INF-007 (preserve settlement, option order, duplicate, concurrency checks) is only indirectly covered by Task 2's third criterion
- risk: Task 1 mixes the free gate and the paid run in one task; a free-gate failure halts it
- risk: the capture files exist only for C4 (design 3.6), so Task 4 can read only C4's captures

Questions to answer: Does each task's instruction work as written against the real harness? Is any acceptance criterion unpassable or unverifiable? Does any task contradict a Constraint, the design, or another task?

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-08T16:07:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1118 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1118 (do not call codegraph; use Read, Grep, Glob)

### tests/paid/harness.py:52-55
```python
DELIVERY_LIMIT_S = (
    600  # decision 1: 10 minutes from the worker's turn end (15 when degraded)
)
GRACE_S = 120  # extra waiting time so a late relay is measured, not missed
```

### tests/paid/harness.py:726-730
```python
        # an earlier attempt's spend counts against the same caps (set by the person who reruns)
        fresh = Budget(
            usd=float(os.environ.get("IRONCLAUDE_PAID_SPENT_USD") or 0),
            calls=int(os.environ.get("IRONCLAUDE_PAID_SPENT_CALLS") or 0),
        )
```

### tests/paid/test_terminal_asks_real.py:508-510
```python
        suite.capture_titles("at-ask")
        suite.capture_sweep("default")
        suite.capture_sweep("run")
```

### tests/paid/test_terminal_asks_real.py:544
```python
        suite.capture_titles("at-end")
```

### tests/paid/budget.py:45-49
```python
ENV_CAP_USD = "IRONCLAUDE_PAID_CAP_USD"
ENV_CAP_CALLS = "IRONCLAUDE_PAID_CAP_CALLS"
ENV_ADMIT_USD = "IRONCLAUDE_PAID_ADMIT_USD"
ENV_ADMIT_CALLS = "IRONCLAUDE_PAID_ADMIT_CALLS"
ENV_MAX_FAILED_CASES = "IRONCLAUDE_PAID_MAX_FAILED_CASES"
```

### .dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md:462-468
Design section 8.1 steps 1 to 4: U1 lands first with free tests green; then "One paid rerun of C0 to C6. Expected spend about 10 USD ... It also saves the title and sweep captures and reports each first-time gate separately. No rerun to chase a green result; a failure is a finding."; U2 any time; U3 only after the rerun and the gate (design 5.6).

Facts read in this run: PRs 1225 and 1226 are merged (HEAD 199aa3860 equals origin/integration); `tests/skills/test_turn_end_marker.py` exists; `src/superclaude/cli/sweep/testsession.py` does not exist; no `relay-messages.txt` or `titles/` folder exists anywhere under `.dev`.

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-001 do not repeat the four fixes | C-01 | constraint-only | source.md:11 |
| INF-002 reconcile and do the remaining work once through 1142 | C-02 | mapped (Task 1, Task 5) | source.md:11 |
| INF-003 original acceptance not fully satisfied | C-03 | mapped (Task 5) | source.md:11 |
| INF-004 no independent product-code change | C-04 | mapped (Constraints, Task 2 and 4) | source.md:15 |
