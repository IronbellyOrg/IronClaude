# Batch 13 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `tests/sweep/fixtures/captured-tab-map-1.json` — capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:37` names it.
- [ ] `tests/sweep/fixtures/captured-tab-map-2.json` — capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:38` names it.
- [ ] `tests/sweep/fixtures/captured-tab-map-3.json` — capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:39` names it.
- [ ] `tests/sweep/fixtures/captured-tab-map-4.json` — capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:40` names it.
- [ ] `tests/sweep/fixtures/captured-tab-map-5.json` — capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:41` names it.

## Keep (verified legitimate)
- `tests/skills/fixtures/stoprule/ctl-r1/spec-v2.md` — tests/review/test_review_stoprule_roundtrip.py:231
- `tests/skills/fixtures/stoprule/ctl-r1/spec-v3.md` — tests/review/test_review_stoprule_roundtrip.py:232
- `tests/skills/fixtures/stoprule/spec-panel-armb-base.md` — tests/skills/test_spec_panel_stoprule.py:24
- `tests/skills/iteration_clickup/fixtures/config/team-example.json` — tests/skills/iteration_clickup/kit.py:40
- `tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories.json` — tests/skills/iteration_clickup/test_plan.py:52 (reads the folder)
- `tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json` — tests/skills/iteration_clickup/planrun.py:14
- `tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json` — tests/skills/iteration_clickup/test_preview_iteration4.py:32
- `tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json` — tests/skills/iteration_clickup/test_preview_iteration4.py:25
- `tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md` — tests/skills/iteration_clickup/test_preview_iteration4.py:28
- `tests/skills/iteration_plan/fixtures/recorded/issue-web-12.json` — tests/skills/iteration_plan/test_gh.py:123 (loaded by name)
- `tests/skills/iteration_plan/fixtures/recorded/iteration4-shape.json` — tests/skills/iteration_plan/replay_data.py:16
- `tests/skills/iteration_plan/fixtures/recorded/repo-web.json` — tests/skills/iteration_plan/test_gh.py:100 (loaded by name)
- `tests/skills/iteration_plan/fixtures/team-sample.json` — tests/skills/iteration_plan/test_config.py:21
- `tests/swarm/fixtures/bare_review_v1/basic_findings.raw.txt` — tests/swarm/test_recipe_bare_review.py:56
- `tests/swarm/fixtures/bare_review_v1/freeform_fallback.raw.txt` — tests/swarm/test_recipe_bare_review.py:59
- `tests/swarm/fixtures/bare_review_v1/golden/README.md` — tests/swarm/test_bare_review_golden_regen.py:32; documents the golden reference tree.
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-01-m.md` — tests/swarm/test_bare_review_parity.py:297 (glob)
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-02-m.md` — tests/swarm/test_bare_review_parity.py:297 (glob)
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-03-m.md` — tests/swarm/test_bare_review_parity.py:297 (glob)
- `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/bare-review-01-m.md` — tests/swarm/test_bare_review_parity.py:297 (glob); duplicate is an intentional per-scenario copy.
- `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/bare-review-02-m.md` — tests/swarm/test_bare_review_parity.py:297 (glob); duplicate is an intentional per-scenario copy.
- `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/bare-review-01-m.md` — tests/swarm/test_bare_review_parity.py:297 (glob); intentional per-scenario copy.
- `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/bare-review-02-m.md` — tests/swarm/test_bare_review_parity.py:297 (glob); intentional per-scenario copy.
- `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/bare-review-03-m.md` — tests/swarm/test_bare_review_parity.py:297 (glob)
- `tests/swarm/fixtures/bare_review_v1/odd_cites.raw.txt` — tests/swarm/test_recipe_bare_review.py:60
- `tests/swarm/fixtures/bare_review_v1/salvage.raw.txt` — tests/swarm/test_recipe_bare_review.py:57
- `tests/swarm/fixtures/bare_review_v1/verdict_only.raw.txt` — tests/swarm/test_recipe_bare_review.py:58
- `tests/swarm/fixtures/findings_table_v1/doc_completeness.raw.txt` — tests/swarm/test_recipe_findings_table.py:92
- `tests/swarm/fixtures/findings_table_v1/edge_case_hunt.raw.txt` — tests/swarm/test_recipe_findings_table.py:91
- `tests/swarm/fixtures/findings_table_v1/notes_only.raw.txt` — tests/swarm/test_recipe_findings_table.py:161
- `tests/swarm/fixtures/findings_table_v1/refactor_find.raw.txt` — tests/swarm/test_recipe_findings_table.py:90
- `tests/swarm/fixtures/findings_table_v1/salvage.raw.txt` — tests/swarm/test_recipe_findings_table.py:267
- `tests/swarm/fixtures/hypothesis_table_v1/minimal_four_col.raw.txt` — tests/swarm/test_recipe_hypothesis_table.py:123
- `tests/swarm/fixtures/hypothesis_table_v1/notes_only.raw.txt` — tests/swarm/test_recipe_hypothesis_table.py:173
- `tests/swarm/fixtures/hypothesis_table_v1/salvage.raw.txt` — tests/swarm/test_recipe_hypothesis_table.py:282
- `tests/swarm/fixtures/hypothesis_table_v1/troubleshoot_hypothesis.raw.txt` — tests/swarm/test_recipe_hypothesis_table.py:96
- `tests/swarm/fixtures/verdict_only_v1/canonical_yes.raw.txt` — tests/swarm/test_recipe_verdict_only.py:136
- `tests/swarm/fixtures/verdict_only_v1/feasibility_probe.raw.txt` — tests/swarm/test_recipe_verdict_only.py:116
- `tests/swarm/fixtures/verdict_only_v1/notes_only.raw.txt` — tests/swarm/test_recipe_verdict_only.py:184
- `tests/swarm/fixtures/verdict_only_v1/salvage.raw.txt` — tests/swarm/test_recipe_verdict_only.py:306
- `tests/swarm/fixtures/verdict_only_v1/spec_completeness.raw.txt` — tests/swarm/test_recipe_verdict_only.py:94
- `tests/sweep/fixtures/SOURCES.md` — tests/sweep/test_live_fixture.py:4; records fixture provenance and cleanup rules.
- `tests/sweep/fixtures/ask-format-coverage.jsonl` — tests/sweep/test_asks.py:2496
- `tests/sweep/fixtures/captured-run-current.json` — tests/lifecycle/conftest.py:52
- `tests/sweep/fixtures/captured-task-list-ready.json` — tests/lifecycle/conftest.py:589

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 5 | KEEP: 45 | .gitignore: 0
