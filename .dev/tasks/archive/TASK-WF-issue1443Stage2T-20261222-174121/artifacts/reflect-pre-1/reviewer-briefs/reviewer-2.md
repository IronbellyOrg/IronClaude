# Reviewer 2 brief (persona: qa, class: haiku, seat t5b-1)

You audit a PLAN before it is executed. Spec: `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md`. You are read-only: use Read, Grep and Glob only (the codegraph index is stale, do not call codegraph). Return your whole card as your final message; write no file. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Judge each inferred row (INF-001 to INF-010, marked none by a crude word-overlap rule) against the tasks yourself: is it really covered, partly covered or missing? Check that every acceptance bullet of every task is observable and could fail, and that the tests the plan names exist. Grade each finding by what changes if the text is corrected: blocking only when a named decision, required behaviour or acceptance check rests on it, a required deliverable is missing, or following the plan would lose data or weaken a safety boundary; wording problems are MINOR. A review that finds no defect must say what it checked.

## T1 card excerpt

(QA slice of `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/artifacts/reflect-pre-1/t1-card.md`.)

Numbers: parsed_count 5, inferred_count 10, coverage_pct 1.0 (parsed only), coverage_pct_union 0.3333, S_dev_density 0.6667 (union), coverage_degraded parsed-sparse, S_scope 5 tasks, S_domains 2 (code, tests). All five parsed requirements match exactly through the `Covers:` lines of the plan (tasklist:30, 50, 68, 87, 104). The containment rule compares prose with prose and under-matches: INF-003 and INF-005 restate the acceptance bullets of Task 2 and Task 4. O7: no blocker found by the single-agent pass; residual risk is the strictness change in Task 2 (count equality of attribute triples) against fakes in existing tests.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-22T17:38:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1443 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1443

### .dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/source.md:1-74

The whole spec body (74 lines, under the 400-line whole-file limit). It is not pasted here to keep the brief small: Read this range yourself before you audit the matrix.

### tests/coord_watch/test_observation.py:579-586

```python
def test_an_unscanned_git_status_source_alone_leaves_the_scan_complete(tmp_path):
    sources = [source("git status /p", "worktree not readable")]

    obs = observe(payload(tmp_path, sources=sources), tmp_path)

    assert not any(r.unread for r in obs.rows.values())
    assert obs.complete is True
```

### tests/sweep/test_probes_allowlist.py:3159-3275

Read this range directly: the existing filter tests the plan must keep passing (`SELECTED`, `LFS_CONFIG`, the refusal cases, `test_tracked_paths_reach_check_attr_byte_for_byte`).

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| REQ-1443001, REQ-1443002 to Task 5 | parsed | covered (exact) | tasklist:104 |
| REQ-1443003 to Task 1, 2, 3, 4 | parsed | covered (exact) | tasklist:30, 50, 68, 87 |
| REQ-1443004 to Task 2, 3, 4, 5 | parsed | covered (exact) | tasklist:50, 68, 87, 104 |
| REQ-1443005 to Task 2 | parsed | covered (exact) | tasklist:50 |
| INF-001 to INF-010 | inferred | none by the containment rule (judge them yourself) | source.md:18, 24-27, 35, 37 |
