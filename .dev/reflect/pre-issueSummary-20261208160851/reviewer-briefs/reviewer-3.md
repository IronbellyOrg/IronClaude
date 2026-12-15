# Reviewer 3 brief (persona: refactorer, model class: opus). Audit only; make no change to any file.

You audit a PROPOSED plan (UC-1, pre-execution) against its driving spec. Output: a list of findings. For each finding give: id (F1, F2, ...), severity label (CRITICAL, MAJOR or MINOR), whether it is blocking, one `file:line` citation read from the files named below, the claim in one or two sentences, and what in the plan would change if the claim were fixed. Also give: a coverage verdict per row of the coverage slice, a best-practice grade 0 to 5 for the plan, and a self-confidence 0.00 to 1.00 for your whole review. Blocking means: correcting it would change a named decision, a required deliverable is missing, or running the plan would lose data, expose a secret or act outside scope. Everything else is Medium or Note. Return your answer as text; do not write files.

Files you may Read: `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/TASK-WF-issueSummary-20261208-160723.md` (the plan), `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/source.md` (the spec), `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md`, and the repository files cited below.

## T1 card excerpt

Persona lens (refactorer): structure, task sizing, ordering, dependencies and scope creep. Verbatim from the Tier 1 card (`.dev/reflect/pre-issueSummary-20261208160851/artifacts/reflection-card-t1.yaml`):

- the plan does not build U3 and does not touch product code, as the source requires
- risk: Task 1 mixes the free gate and the paid run in one task; a free-gate failure halts it
- risk: the capture files exist only for C4 (design 3.6), so Task 4 can read only C4's captures

Questions to answer: Are the tasks sized and ordered correctly, and does each depend only on a lower task? Does any task invite scope the spec forbids (a rerun to chase green, a second implementation, product-code change, GitHub writes)? Does Task 2 allow a harness fix in a way that conflicts with the design's rule "a failure is a finding"? Is the plan too heavy or too light for an 8-hour estimate?

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-08T16:07:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1118 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1118 (do not call codegraph; use Read, Grep, Glob)

### tests/paid/test_terminal_asks_real.py:458-460
`test_c4_dispatch_worker_ask` starts at line 458; `test_c5_real_automation_with_coordinator_busy` at 548; `test_c6_two_asks_crash_and_concurrency` at 649; `test_c0_pilot` at 261.

### tests/paid/test_terminal_asks_real.py:508-510
```python
        suite.capture_titles("at-ask")
        suite.capture_sweep("default")
        suite.capture_sweep("run")
```

### tests/paid/harness.py:724-729
```python
    def check_budget(self, case: str | None = None) -> None:
        """Re-read every transcript, enforce the caps and the no-Opus rule, update the totals."""
        # an earlier attempt's spend counts against the same caps (set by the person who reruns)
        fresh = Budget(
            usd=float(os.environ.get("IRONCLAUDE_PAID_SPENT_USD") or 0),
            calls=int(os.environ.get("IRONCLAUDE_PAID_SPENT_CALLS") or 0),
```

### .dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md:462-468
Design section 8.1: the one paid rerun "also saves the title and sweep captures and reports each first-time gate separately. No rerun to chase a green result; a failure is a finding." U3 starts only after the rerun and the gate of section 5.6.

### .dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md:366-368
Design section 5.6: "U3 starts only if, read from the U1 rerun's captures (3.6): the prefix survives in `terminal.title` in the `at-ask` and the `at-end` `worker-show` files, AND capture (b) shows a person-visible Run-R row. A failed or incomplete capture means deferred ... The decision, with the capture paths, is written in the issue before U3 code is opened for review."

### Prior record for comparison (read this run)
`.dev/tasks/done/TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/results.md`: the earlier plan for this issue had 8 tasks; its paid attempts needed three runs plus a rerun of C6 alone. This plan has 5 tasks and allows at most one extra attempt (Task 2).

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-002 do the remaining work once through the follow-up | C-02 | mapped (Task 1, Task 5) | source.md:11 |
| INF-004 no independent product-code change | C-04 | mapped (Constraints, Task 2 and 4) | source.md:15 |
| INF-008 excludes the separate 1142 additions | C-08 | mapped (Constraints, Task 4) | source.md:15 |
