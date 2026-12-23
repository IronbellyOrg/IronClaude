review: 1 of 4

```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.60
citations_total: 46
citations_revalidated: 46
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (pre-execution): plan for issue 1443 stage 2

## In plain words

Background: This reviews the plan that fixes how the sweep reads the Git state of a worktree whose Git output is over 8 MiB (plan: `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md`, spec: `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/source.md`). Two reviewers on different model classes audited it, a debate merged their cards, and every citation was re-read.
What each answer does: No answer needed. The verdict is FAIL with two blocking findings (F1, F2); the planner repairs them and the plan is reviewed again.
Risks: The production design holds up for its stated choice. F1 would stop the test suite from loading, F2 is a real-Git test that cannot pass, F3 is a false claim about what one test proves, and F4 is that the 64 MiB bound caps accepted output, not memory held while reading.

## Verdict

FAIL. Merged card: `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/artifacts/reflect-pre-1/adversarial/merged-review-card.yaml` (adversarial merge: convergence 0.882, base variant reviewer-2 card; reviewers: sonnet t5a-1 and haiku t5b-1 through the `@wonsol` panel resolution, 2 of 3 slots resolved, floor of 2 met). Blind calibrated confidence of the single-agent card: 0.60 (self-reported 0.84). Cards calibrated: reviewer 1 C 0.87, reviewer 2 C 0.79.

Tier decision: Tier 2 (coverage_degraded parsed-sparse: 10 inferred rows against 5 parsed; S_dev_density 0.6667; calibrated C 0.60). See `artifacts/tier_decision.yaml`.

## Findings

- F1 (MAJOR, blocking, from reviewer-2:F1): Task 1 gives `GitFake.__call__` the default `limit=probes.OUTPUT_LIMIT` but keeps the `probes` import inside the method, so loading `tests/sweep/conftest.py` raises `NameError` and Task 1's pytest acceptance commands cannot collect (plan lines 34 to 42; `tests/sweep/conftest.py:78-79`). Fix: module-level import of `probes` in the test configuration, or a `None` default mapped to `OUTPUT_LIMIT` before the call record is built.
- F2 (MAJOR, blocking, from reviewer-1:F1): Task 4's second real-Git test needs `assert_plant_works` to run the clean filter on `zz-last.dat`, but no step puts that file on disk, so a plain status runs no filter and the control fails (plan lines 89 to 91; `tests/sweep/test_git_config_hole.py:73-96, 176-183`). Fix: create `zz-last.dat` on disk, add it to the index before the filter config is set, make it stat-dirty before the control and before `sweep_read`.
- F3 (MAJOR, not blocking, from reviewer-1:F2 and reviewer-2:F4): Task 5 says its first case can only pass when production batches, but its stand-in has no size bound, so the old one-call code also passes (plan lines 106 to 109). Tasks 3 and 4 pin batching.
- F4 (MAJOR, not blocking, from reviewer-2:F2): Task 1 keeps buffering all child output and checks 64 MiB only after exit (plan lines 23 to 32; `probes.py:438-448`). The plan states this choice and the spec allows an equivalent.
- F5 (MINOR, from reviewer-1:F3): Task 4 acceptance names the `check-attr` reply as the old failure, but the `ls-files` reply fails first.
- F6 (MINOR, from reviewer-2:F3): sync verification is named only in a spec effort-estimate line; `make verify-sync` covers none of the edited files.
- F7 (MINOR, from reviewer-2:F5): the Tier 1 matrix has no explicit rows for the compatibility items; an accounting gap only.
- Dropped: reviewer-1:F4 (the file's `git()` helper has no stdin parameter; nothing rests on it).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | The implementation must choose a bounded reading method, not a new policy for ignoring missing evidence. | source.md:18 | none by the 0.6 rule; judged covered with the F4 caveat |
| INF-002 | Finish only the large-worktree half: read Git state, or obtain equivalent reliable state another way, when output size alone would currently cause failure. | source.md:35 | none by the rule; judged covered |
| INF-003 | Keep refusal of executable filters, failed or malformed reads and genuinely missing evidence, and preserve ask detection and relay behavior. | source.md:35 | none by the rule; judged covered |
| INF-004 | Do not redo the removed-worktree exemption already delivered by PR #1445 or the later ended-worker handling from PR #1596. | source.md:35 | none by the rule; judged covered |
| INF-005 | the remaining acceptance check must prove successful worktree reading, not just that the watcher can seed. | source.md:35 | none by the rule; judged covered |
| INF-006 | Preserving the existing security checks is required, but changing security policy is not in scope. | source.md:37 | none by the rule; judged covered |
| INF-007 | Handle large Git output with bounded reading or a reliable alternative, preserving filter safety and genuine read failures | source.md:24 | none by the rule; judged covered with the F4 caveat |
| INF-008 | Reproduce output beyond 8 MiB and cover successful large-worktree reads, filter safety, and genuine read failures | source.md:25 | none by the rule; partly covered until F2 is fixed |
| INF-009 | Verify large-worktree observations permit seeding while unreadable sources remain incomplete and existing removed-worker, ask detection, and relay behavior remains intact | source.md:26 | none by the rule; judged covered |
| INF-010 | Run targeted and full regression checks, lint, sync verification, and scope review | source.md:27 | none by the rule; tests, lint and scope covered, sync verification not scheduled (F6, minor) |

All ten quotes were re-read against `source.md` and match. Numbers: parsed 5, inferred 10, coverage_pct 1.0 (parsed only), coverage_pct_union 0.3333 by the deterministic containment rule (it compares prose with prose and under-matches; the reviewers' judgments above are the reading to use), S_dev_density 0.6667.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 1 gives GitFake.__call__ the default limit=probes.OUTPUT_LIMIT but keeps the probes import inside the method; the default is evaluated at class definition, so loading conftest raises NameError and Task 1's pytest acceptance commands cannot collect.","refs":["REQ-1443003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":34,"line_end":42},{"role":"plan","path":"tests/sweep/conftest.py","line_start":78,"line_end":79}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 4's second real-Git test needs assert_plant_works to run the clean filter on zz-last.dat, but no step puts that file on disk (the helper makes index-only entries that status reports as deleted), so a plain status runs no filter and the control fails.","refs":["REQ-1443003","REQ-1443004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":89,"line_end":91,"quote":"so no file exists on disk and status reports them as deleted"},{"role":"plan","path":"tests/sweep/test_git_config_hole.py","line_start":73,"line_end":96,"quote":"assert marker.exists(), \"control failed: the plant did not run on a plain status\""},{"role":"plan","path":"tests/sweep/test_git_config_hole.py","line_start":176,"line_end":183}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 5 says its first case can only pass when production batches, but its stand-in has no size bound and answers any stdin, so the old one-call code also passes. Tasks 3 and 4 pin batching, so the false sentence blocks no check.","refs":["REQ-1443003","REQ-1443004","INF-005","INF-009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":106,"line_end":109,"quote":"so it can only pass when the production code sends the paths in batches"},{"role":"plan","path":"src/superclaude/cli/sweep/probes.py","line_start":1389,"line_end":1399},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":71,"line_end":72}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 1 keeps buffering all child output and checks 64 MiB only after exit, so the bound caps accepted replies, not bytes held while reading. The plan states this choice (line 23) and the spec allows an equivalent, so it is a design risk, not a blocker.","refs":["INF-001","INF-007"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/source.md","line_start":18,"line_end":19},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":23,"line_end":32},{"role":"plan","path":"src/superclaude/cli/sweep/probes.py","line_start":438,"line_end":448}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 acceptance says the old code fails because the check-attr reply is over 8 MiB, but the ls-files reply (about 10 MB) fails first; the outcome worktree not readable is unchanged.","refs":["REQ-1443003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":95,"line_end":95,"quote":"(the reply of `check-attr` is over 8 MiB)"},{"role":"plan","path":"src/superclaude/cli/sweep/probes.py","line_start":1389,"line_end":1389}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task runs sync verification, which a spec effort-estimate line names. The line is an estimate, not an acceptance criterion, and make verify-sync covers none of the five files the plan edits, so adding it is optional.","refs":["INF-010"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/source.md","line_start":27,"line_end":27},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":108,"line_end":111}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The Tier 1 coverage matrix has no explicit rows for the spec's compatibility items (binary paths, safe arguments, time limits, history-cleanup protection, consumer compatibility). This is an accounting gap; no item was shown to be missing from the plan.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/source.md","line_start":43,"line_end":51},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/artifacts/reflect-pre-1/t1-card.md","line_start":11,"line_end":32}]}
```

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 46` = 0.00

zero-drop-flag: true (46 citations re-read in full, 0 dropped; the validator checked that each cited text supports its claim, not only that the lines exist).

## Recommendations

### Recommendation R-001: Make the test-configuration default importable

- **File:** `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md` (Task 1)
- **Change:** Say that `tests/sweep/conftest.py` gets a module-level import of `probes` (or a `None` default mapped to `OUTPUT_LIMIT` before the call record is built).
- **Verifier:** `uv run pytest tests/sweep -q --collect-only` loads without `NameError`; the config-call record holds the default limit.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Put the planted file on disk in Task 4's second test

- **File:** `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md` (Task 4)
- **Change:** Create `zz-last.dat` on disk, track it before the filter config is set, and make it stat-dirty before `assert_plant_works` and again before `sweep_read`.
- **Verifier:** `uv run pytest tests/sweep/test_git_config_hole.py -q -m integration` passes with the control assertion intact.
- **Linked deviation(s):** F2
- **Priority:** P0

### Recommendation R-003: Make Task 5's first case able to fail on the old code

- **File:** `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md` (Task 5)
- **Change:** Have the stand-in raise `GitCallFailed` for a reply over the `limit` keyword (default 8 MiB), or narrow the sentence and name Tasks 3 and 4 as what pins batching.
- **Verifier:** the first case fails against `probes.py` before the batching change.
- **Linked deviation(s):** F3
- **Priority:** P1
