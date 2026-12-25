# Batch 14 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete
- (none)

## Need Decision
- [ ] `tests/sweep/fixtures/captured-tab-map-1.json` — sanitized capture of a ccsession tab-map file (2026-11-11); no test or module opens it. grep "captured-tab-map" in src, tests, docs, scripts, plugins, .github: only `tests/sweep/fixtures/SOURCES.md:37`. Reference evidence or dead data.
- [ ] `tests/sweep/fixtures/captured-tab-map-2.json` — same kind of tab-map capture; no loader found. grep "captured-tab-map" in the live tree: only `tests/sweep/fixtures/SOURCES.md:38`. `SOURCES.md:9` says it was used once to check joins by hand.
- [ ] `tests/sweep/fixtures/captured-tab-map-3.json` — same kind of tab-map capture; no loader found. grep "captured-tab-map" in the live tree: only `tests/sweep/fixtures/SOURCES.md:39`.
- [ ] `tests/sweep/fixtures/captured-tab-map-4.json` — same kind of tab-map capture; no loader found. grep "captured-tab-map" in the live tree: only `tests/sweep/fixtures/SOURCES.md:40`.
- [ ] `tests/sweep/fixtures/captured-tab-map-5.json` — same kind of tab-map capture; no loader found. grep "captured-tab-map" in the live tree: only `tests/sweep/fixtures/SOURCES.md:41`.
- [ ] `tests/sweep/fixtures/captured-worktree-current.json` — sanitized reply of `orca-ide worktree current --json`; no test reads it. grep "captured-worktree-current" in the live tree: only `tests/sweep/fixtures/SOURCES.md:34`. Its `projectId` is the old upstream id, so it may be stale.
- [ ] `tests/sweep/fixtures/captured-worktree-list.json` — sanitized reply of `orca-ide worktree list --json`, cut to 2 rows; no test reads it. grep "captured-worktree-list" in the live tree: only `tests/sweep/fixtures/SOURCES.md:12` and `:33`.

## Keep (verified legitimate)
- `tests/swarm/fixtures/bare_review_v1/golden/README.md` — explains the frozen reference output and how to regenerate it (referenced by: `tests/swarm/test_bare_review_golden_regen.py:32`, `tests/swarm/fixtures/bare_review_v1/golden/_review_target.py:5`)
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-01-m.md` — frozen reference body, scenario all-success (loaded by folder glob `bare-review-*.md`: `tests/swarm/test_bare_review_parity.py:297`)
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-02-m.md` — frozen reference body, scenario all-success (loaded by folder glob: `tests/swarm/test_bare_review_parity.py:297`)
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-03-m.md` — frozen reference body, scenario all-success (loaded by folder glob: `tests/swarm/test_bare_review_parity.py:297`)
- `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/bare-review-01-m.md` — frozen reference body, timeout scenario (loaded by folder glob: `tests/swarm/test_bare_review_parity.py:297`)
- `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/bare-review-02-m.md` — frozen reference body, timeout scenario (loaded by folder glob: `tests/swarm/test_bare_review_parity.py:297`)
- `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/bare-review-01-m.md` — frozen reference body, salvage scenario (loaded by folder glob: `tests/swarm/test_bare_review_parity.py:297`)
- `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/bare-review-02-m.md` — frozen reference body, salvage scenario (loaded by folder glob: `tests/swarm/test_bare_review_parity.py:297`)
- `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/bare-review-03-m.md` — frozen reference body, salvage scenario (loaded by folder glob: `tests/swarm/test_bare_review_parity.py:297`)
- `tests/swarm/fixtures/bare_review_v1/odd_cites.raw.txt` — raw reviewer output with edge-case citations (referenced by: `tests/swarm/test_recipe_bare_review.py:60`, `tests/swarm/test_bare_review_parity.py:166`)
- `tests/swarm/fixtures/bare_review_v1/salvage.raw.txt` — raw output for the recover-after-parse-error path (referenced by: `tests/swarm/test_recipe_bare_review.py:57`, `tests/swarm/test_bare_review_parity.py:176`)
- `tests/swarm/fixtures/bare_review_v1/verdict_only.raw.txt` — raw output with a verdict and no findings (referenced by: `tests/swarm/test_recipe_bare_review.py:58`, `tests/swarm/test_bare_review_parity.py:164`)
- `tests/swarm/fixtures/findings_table_v1/doc_completeness.raw.txt` — raw output for the doc-completeness lens (referenced by: `tests/swarm/test_recipe_findings_table.py:92`, `tests/swarm/test_per_lens_templates.py:68`)
- `tests/swarm/fixtures/findings_table_v1/edge_case_hunt.raw.txt` — raw output for the edge-case-hunt lens (referenced by: `tests/swarm/test_recipe_findings_table.py:91`, `tests/swarm/test_per_lens_templates.py:61`)
- `tests/swarm/fixtures/findings_table_v1/notes_only.raw.txt` — raw output with notes and no table (referenced by: `tests/swarm/test_recipe_findings_table.py:161`)
- `tests/swarm/fixtures/findings_table_v1/refactor_find.raw.txt` — raw output for the refactor-find lens (referenced by: `tests/swarm/test_recipe_findings_table.py:90`, `tests/swarm/test_per_lens_templates.py:54`)
- `tests/swarm/fixtures/findings_table_v1/salvage.raw.txt` — truncated output for the salvage path (referenced by: `tests/swarm/test_recipe_findings_table.py:267`)
- `tests/swarm/fixtures/hypothesis_table_v1/minimal_four_col.raw.txt` — four-column hypothesis table sample (referenced by: `tests/swarm/test_recipe_hypothesis_table.py:123`)
- `tests/swarm/fixtures/hypothesis_table_v1/notes_only.raw.txt` — hypothesis output with notes only (referenced by: `tests/swarm/test_recipe_hypothesis_table.py:173`)
- `tests/swarm/fixtures/hypothesis_table_v1/salvage.raw.txt` — truncated hypothesis output for the salvage path (referenced by: `tests/swarm/test_recipe_hypothesis_table.py:282`)
- `tests/swarm/fixtures/hypothesis_table_v1/troubleshoot_hypothesis.raw.txt` — full troubleshoot-hypothesis sample (referenced by: `tests/swarm/test_recipe_hypothesis_table.py:96`, `tests/swarm/test_per_lens_templates.py:75`)
- `tests/swarm/fixtures/verdict_only_v1/canonical_yes.raw.txt` — minimal "yes" verdict sample (referenced by: `tests/swarm/test_recipe_verdict_only.py:136`)
- `tests/swarm/fixtures/verdict_only_v1/feasibility_probe.raw.txt` — feasibility-probe lens sample (referenced by: `tests/swarm/test_recipe_verdict_only.py:116`, `tests/swarm/test_per_lens_templates.py:89`)
- `tests/swarm/fixtures/verdict_only_v1/notes_only.raw.txt` — verdict output with notes only (referenced by: `tests/swarm/test_recipe_verdict_only.py:184`)
- `tests/swarm/fixtures/verdict_only_v1/salvage.raw.txt` — truncated verdict output for the salvage path (referenced by: `tests/swarm/test_recipe_verdict_only.py:306`)
- `tests/swarm/fixtures/verdict_only_v1/spec_completeness.raw.txt` — spec-completeness lens sample (referenced by: `tests/swarm/test_recipe_verdict_only.py:94`, `tests/swarm/test_per_lens_templates.py:82`)
- `tests/sweep/fixtures/SOURCES.md` — record of where each sweep fixture came from and how it was sanitized (referenced by: `tests/sweep/test_live_fixture.py:4`, `tests/sweep/test_terminal_ask.py:8`)
- `tests/sweep/fixtures/ask-format-coverage.jsonl` — example transcripts for the decision-question formats (referenced by: `tests/sweep/test_asks.py:2496`)
- `tests/sweep/fixtures/captured-run-current.json` — captured "no Run bound" reply (referenced by: `tests/sweep/test_cli_contract.py:491`, `tests/lifecycle/conftest.py:52`)
- `tests/sweep/fixtures/captured-task-list-ready.json` — captured empty ready-task list (referenced by: `tests/sweep/test_cli_contract.py:865`, `tests/lifecycle/conftest.py:589`)
- `tests/sweep/fixtures/captured-task-list-unknown-run.json` — captured `run_not_found` error reply (referenced by: `tests/sweep/test_cli_contract.py:350`)
- `tests/sweep/fixtures/captured-task-list.json` — captured task list of 5 tasks (referenced by: `tests/sweep/test_cli_contract.py:868`, `tests/lifecycle/conftest.py:592`)
- `tests/sweep/fixtures/captured-worker-list-concise.json` — hand-shaped short worker list (referenced by: `tests/sweep/test_cli_contract.py:2268`, `tests/sweep/test_probes_allowlist.py:5021`)
- `tests/sweep/fixtures/captured-worker-list-unknown-run.json` — captured empty worker list for an unknown Run (referenced by: `tests/sweep/test_cli_contract.py:349`)
- `tests/sweep/fixtures/captured-worker-list.json` — captured worker list of 5 rows (referenced by: `tests/sweep/test_cli_contract.py:844`, `tests/lifecycle/conftest.py:579`)
- `tests/sweep/fixtures/captured-worker-show-1.json` — captured worker detail reply 1 (referenced by: `tests/sweep/test_cli_contract.py:1317`, `tests/lifecycle/conftest.py:534`)
- `tests/sweep/fixtures/captured-worker-show-2.json` — captured worker detail reply 2 (loaded by name pattern `captured-worker-show-{n}.json` over 1 to 5: `tests/sweep/test_cli_contract.py:859`)
- `tests/sweep/fixtures/captured-worker-show-3.json` — captured worker detail reply 3 (loaded by name pattern over 1 to 5: `tests/sweep/test_cli_contract.py:859`, `tests/sweep/test_probes_allowlist.py:407`)
- `tests/sweep/fixtures/captured-worker-show-4.json` — captured worker detail reply 4 (loaded by name pattern over 1 to 5: `tests/sweep/test_cli_contract.py:859`, `tests/sweep/test_probes_allowlist.py:407`)
- `tests/sweep/fixtures/captured-worker-show-5.json` — captured worker detail reply 5 (loaded by name pattern over 1 to 5: `tests/sweep/test_cli_contract.py:859`, `tests/sweep/test_probes_allowlist.py:407`)
- `tests/sweep/fixtures/captured-worker-show-running.json` — captured detail reply of a still-running worker (referenced by: `tests/sweep/test_cli_contract.py:1287`, `tests/sweep/test_probes_allowlist.py:2445`)
- `tests/sweep/fixtures/captured-worktree-ps.json` — captured worktree process list (referenced by: `tests/sweep/test_probes_allowlist.py:409`, `tests/lifecycle/conftest.py:568`)
- `tests/sweep/fixtures/live-20261223/record-times.json` — record times from the live sweep of 2026-12-23 (referenced by: `tests/sweep/test_live_fixture.py:53`)

## Add to .gitignore
- (none)

## Remaining / Not Audited
- (none) Method note: I read the opening lines of all 50 files. No file in this batch is Python, so the wiring check did not apply. `.dev/` was not searched.

## Summary
- DELETE: 0 | REVIEW: 7 | KEEP: 43 | .gitignore: 0
