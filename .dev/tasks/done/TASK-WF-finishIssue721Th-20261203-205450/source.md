Finish issue 721 (the claim estimator) by following .dev/issues/721/owner-wrapup-1.md exactly: rebuild the estimate dataset from every session log on this machine, set the owner constants in src/superclaude/skills/sc-issue-protocol/refs/estimate.md (floor 3, primary_idle_s 900, clock_end merge, band_simple_medium_h recomputed from the rebuilt data (4 unless data moves it), range_quantiles p25/p75, allowance none), rebuild data/estimate-table.json with superclaude estimate build-table, update .dev/estimation/evidence/estimator-status.md and policy.json (O-9 not applicable, no backtest), then do the phase 2 switch and adoption per refs/estimate.md Phases, with a before-and-after table of launch levels and chains for the PR description. Run make sync-dev and make verify-sync after skill text changes. Branch clayphi/issue-721-wrapup from origin/integration; never merge, never force-push, never commit to integration.

## Revision 1: findings of the review of the first plan (regenerate route)

The first plan, `.dev/tasks/archive/TASK-WF-finishIssue721Th-20261203-174553/TASK-WF-finishIssue721Th-20261203-174553.md`, was reviewed by `/sc:reflect --mode pre` (report `.dev/reflect/pre-TASK-WF-finishIssue721Th-20261203-174553-20261203174826/REPORT.md`, findings in `adversarial/merged-findings.md` of the same folder; every citation was re-read, 87 of 87 held). It has 7 blocking findings, so this plan is generated again. The new plan must fix each blocking finding below and must not repeat any Medium finding.

Blocking findings to fix:

- M1. The rebuild must start from snapshot `4af79006e845`, not `4ee616f7a807`. `rebuild()` needs `survey.json` in `.dev/estimation/dataset/<id>/` and `survey-local.json` and `transcript-intervals.jsonl` in `.dev/estimation/local/<id>/`; only `4af79006e845` has them (`src/superclaude/cli/estimate/rebuild.py:94-100`). The new manifest names `4af79006e845` as `input_snapshot`. The snapshot `4ee616f7a807` stays the old dataset that Task 4 and the old counts refer to.
- M2. Editing `policy.json` changes the policy hash, and `estimate_table.build` and `table.run` refuse a manifest with another `policy_sha256` (`estimate_table.py:86-92`, `table.py:679-685`). Tests pinned to `4ee616f7a807` fail after the edit until they are re-pointed at the new snapshot: `tests/estimate/test_estimate_table.py` (`SNAPSHOT` at line 19 and the `built` fixture), `tests/estimate/test_table.py` (`STORED_SNAPSHOT`, `test_the_promoted_table_rebuilds_the_stored_snapshot_files_byte_for_byte`), `tests/cli/test_estimate_registered.py` (`test_estimate_table_is_repeatable_and_matches_stored`). Setting `floor` to 3 also breaks `test_constants_block_changes_leave_the_definitions_hash_unchanged` (it replaces the text `"floor": null`). The acceptance checks of the first tasks must name these expected failures, and the later test task must re-point them and carry `tests/cli/test_estimate_registered.py` in its pytest list.
- M3. The basis line of the lookup shows `snapshot <snapshot_date> <first 7 characters of source_commit>`, never a snapshot id (`estimate_lookup.py:1264,1272,1277`), and the snapshot date stays 2026-11-30 because the rebuild reuses the first snapshot's survey. The check must test the date and the 7-character commit, and the new snapshot is identified by `header.dataset_sha256` of the table. The pull request text must not say the basis names the new dataset.
- M4. The before-and-after table must reproduce what the lookup produces: the exact class first, then the pooled class (`evaluate_class`, `estimate_lookup.py:1042-1076`); the word `simple` or `medium` for a not-complex change by comparing the hours with `band_simple_medium_h` (`estimate_lookup.py:1484-1488`), not the "simple or medium" row that `per_claim.chain_row` returns; n means the n of the figure at 900 seconds (`estimate_lookup.py:1011-1031`), not `n_records`. Past claims have no worker breakdown, so the plan says where recorded hours stand in.
- M5. The check `grep -i "until Clay"` on `refs/estimate.md` can never come back empty: the Shadow records section says "ignored by git until Clay decides whether shadow records are tracked", it is not edited and a test requires it (`tests/skills/test_issue_estimate_constants.py:343-350`). The check must be narrowed to the obsolete constant and phase sentences.
- M6. The owner's brief requires a final report `.dev/issues/721/result.md` once the pull request is open (`owner-wrapup-1.md:25-27`); the plan must hand it to the coordinator and give the tasks the evidence it needs.
- M7. The check "git status is clean apart from untracked `.dev/issues/` files" fails while `.dev/reflect/` (the review folder) is untracked; it must allow `.dev/reflect/` too.

Medium findings the new plan must not repeat:

- M8. Task 4 must name the hours field: `union_hours` of the entry with `idle_seconds` 900 in `active_hours_by_threshold` (`active_time.py:149-152`), never `summed_hours` (working time is never the sum of agent hours, `refs/estimate.md:21`).
- M9. The status-document test: `TABLE_REPORT` is fixed to `4ee616f7a807` (`tests/estimate/test_estimator_status.py:36-38`); the growth paragraph pins "Bug" and "0.669" (lines 150-153); section 3 must keep "issue 772", "route table", "Clay's approval" and "prospective shadow records" or the test is changed (lines 156-162); the owner values are stated as `` - `key`: `json value` `` with backticks (regex at line 92, `json.dumps` at line 119).
- M10. The old counts 7, 16 and 32 are the 55 public records of `4ee616f7a807`; the manifest holds 62 (55 public, 7 non-public). Counts are given per side and the sums are checked against the matching `included` counts.
- M11. A byte-identical table check must pass the same `--source-commit` as the earlier build (`header.source_commit`), not the new HEAD.
- M12. New text in `refs/estimate.md` must not contain the words "tier", "tiers" or "routing" (`tests/skills/test_issue_estimate_constants.py:367-370`); the tests that pin phase 1 and must be updated include `test_every_class_of_the_shipped_table_is_thin_under_the_shipped_constants` (`tests/skills/test_issue_estimate_apply.py:739`) and `test_cli_apply_against_the_shipped_files_when_the_real_registry_exists` (`:1645`).

Notes the plan may also fix: M13 (the phase 3 text is edited by the adoption task, not the before-and-after task), M14 (the rebuild is refused with `RebuildError` when an issue summary it hashes changed since 30 Nov; the plan says what to do), M15 (the header keeps `policies.primary_idle_s` and `policies.clock_end` null; the lookup does not read them; no change).

## Revision 2

- Replaces package: TASK-WF-finishIssue721Th-20261203-192733 (archived under .dev/tasks/archive/TASK-WF-finishIssue721Th-20261203-192733/)
- Review report: .dev/reflect/pre-TASK-WF-finishIssue721Th-20261203-192733-20261203193303/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-finishIssue721Th-20261203-202429 (archived under .dev/tasks/archive/TASK-WF-finishIssue721Th-20261203-202429/)
- Review report: .dev/reflect/revise-TASK-WF-finishIssue721Th-20261203-202429-20261203/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
