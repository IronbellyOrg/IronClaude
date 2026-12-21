# Tier 1 reflection card (UC-1, pre-execution)

Spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md
hypothesis_source: inline-fallback (orchestrator wrote this card; no root-cause-analyst spawned at Tier 1)

## Claim

The tasklist delivers the spec's two labelled acceptance criteria and its twelve file deliverables in substance. Two real traceability and acceptance gaps remain. Neither blocks execution.

## Coverage (Step 1B.0, deterministic; artifacts/coverage-matrix.yaml)

- Pass 1 (regex): 2 parsed IDs, REQ-1153001 (source.md:26) and REQ-1153002 (source.md:27). The tasklist holds no REQ token, so exact matching gives coverage_pct 0.0 (0 of 2).
- Pass 2 (quote-pinned inference): 21 inferred rows INF-001..021 (six acceptance bullets source.md:28-33, twelve Files bullets source.md:11-22, three hardening blockers source.md:54-56).
- Union coverage_pct_union 0.6522 (15 of 23). Unmapped union rows: REQ-1153001, REQ-1153002, INF-002, INF-005, INF-006, INF-019, INF-020, INF-021. S_dev_density 0.3478.
- coverage_degraded: parsed-sparse (21 inferred > 2 parsed).
- INF-002, INF-019, INF-020, INF-021 are covered in substance outside the Task sections (the Constraints list and the Pipeline Hardening block), which the matcher does not read. INF-005 and INF-006 are not covered anywhere (finding 2).

## Findings

1. Medium, traceability. No task cites REQ-1153001 or REQ-1153002 (grep of the plan folder finds the tokens only in source.md:26-27). The semantic coverage is complete (Tasks 3, 4 and 7 deliver REQ-1153001; Tasks 6 and 7 deliver REQ-1153002), but the executor and the later Fixes-or-Refs decision for issue 1153 cannot show per-criterion delivery without the IDs.
2. Medium, missing acceptance. The source requires "No new lint or type errors introduced" (source.md:33) and "The change is limited to the files listed under Files" (source.md:32). A grep of the plan for lint, ruff and type error finds nothing. No task carries a lint check or a changed-files check.
3. Note, wording. Task 3 says the new bullet goes before "the Wave 6 merge guard bullet or the Wave 6b bullet". Placing it directly after SKILL.md:338 satisfies both readings and the Acceptance criteria already say "before the Wave 6b line".

## Grounding done (all re-read this run)

- fsm.py: _SHA40 line 634, _BAD_BRANCH_NAMES line 635, pr_head_ok starts 665 and ends 689; pr_open_ok does not exist yet.
- conflicts.py: HALT_REASONS at line 151 does not contain pr_not_open; REPORT_REASONS at line 121; HALT_REASONS is used by one test only (tests/pr_submit/test_conflicts_core.py:1305).
- SKILL.md: Wave 6 line 338, merge guard bullet 339, Wave 6b line 340, Error Handling heading 384, rows 394-395.
- conflict-mechanical.md: three-deltas wording at line 156; the 10(c) fence closes at line 177; "Every step 10 failure" at line 179.
- tests/skills/test_worker_contract.py:3242-3245 WRITE_VERB_RE: a git -C <path> read verb such as ls-remote is not a write verb; "gh pr view" is verb "gh pr"; keys are whole stripped lines, so the plan's new-key design is right.
- tests/pr_submit/test_static_grep.py:107-147 (repo-scoped gh lines; no gh/git tokens in core-pure files), :670-671 and :879-880 slice SKILL.md from the Wave 6 line to the Wave 6b line and assert fragments that stay present; test_conflict_sync_protocol.py:777-778 does the same.
- tests/pr_submit/test_merge_guard_scenarios.py has the fail_view flag (lines 1139, 1149) and script_calls (line 77), so Task 6's scenario inputs exist.
- tests/pr_submit/test_conflict_scripts.py:161 defines make_repos.

## Self-reported confidence

0.82. The plan is consistent with the repo on every anchor checked. Risk that remains: the plan is long, and the tests that scan SKILL.md and the refs are strict.
