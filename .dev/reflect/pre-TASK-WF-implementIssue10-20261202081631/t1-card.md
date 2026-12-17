# Tier 1 reflection card (UC-1, mode pre)

spec: .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/source.md
tasklist: .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/TASK-WF-implementIssue10-20261202-081159.md
hypothesis_source: inline

## Coverage (deterministic containment, threshold 0.6; see artifacts/coverage-matrix.json)

parsed requirement ids: 0. inferred rows (Pass 2): 5. coverage_pct (parsed-only): null. coverage_pct_union: 0.20 (1 of 5 rows reach containment 0.6 by string arithmetic: INF-003 to Task 3 at 1.0). Rows INF-001 (0.278), INF-002 (0.5), INF-004 (0.571), INF-005 (0.556) fall below the threshold because the tasklist paraphrases the source. The source is one paragraph of prose; Pass 1 found no id.
coverage_degraded: parsed-sparse (inferred_count 5 > parsed_count 0). Step 1B.2b forbids a Tier-1 stop.

## Findings (UC-1 gap registry)

- F1 [Medium]: Task 4 builds its own coordinator inside the test, so the "no fourth review" proof shows that the script exit-code contract (verdict exits 10, 10, 11) is obeyed by that driver, not that a real model coordinator obeys escalation. The plan states the boundary but does not say so in the acceptance criteria.
- F2 [Medium]: Task 1 acceptance names a test (`test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it`) that is "expected to fail" until Task 3. A per-task reviewer that sees only Task 1 and the Constraints sees an acceptance criterion that passes only with a red test; Tasks 1 and 2 are not independently green.
- F3 [Medium]: Task 5 asserts workflow's documented path as "Wave 4 call, defaults, no --t2-engine", but workflow SKILL.md line 91 (repo copy) also documents a Depth clause (`--depth quick` keeps the call in Tier 1; standard and deep pass no `--depth`). The RP-4 plan section 5.1 and docs/reference/review-panel-callers.md row "workflow" cite that clause; Task 5 does not pin it.
- F4 [Note]: Task 6 uses `Depends on: Task 3, Task 5` (two ids on one line); the gate accepts it, `/sc:implement` parsing of a multi-id line is UNVERIFIED.
- F5 [Note]: Task 3 asks the implementer to remove the held-count line by hand from a tracked file and restore it; low risk, no committed trace.

## Risks

- The plugin prompt copy is outside the issue's allowed-files list (declared in Constraints and Task 6).
- Task 6 runs `make sync-dev`, which writes to `.claude/` (ignored, never staged).
- Brief edits are pinned by regex tests (no double quote in a brief line); the plan states this.

## Recommendations

- R-1: make the "script contract, not model behaviour" boundary explicit in Task 4 acceptance (file: the plan, Task 4).
- R-2: drop the "expected to fail" clause from Task 1 acceptance and move the byte-equality check to Task 3 only.
- R-3: extend Task 5 to pin the quick-depth clause of workflow SKILL.md line 91.
