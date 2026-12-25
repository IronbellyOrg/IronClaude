# Batch 12 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete
- (none)

## Need Decision
- [ ] `tests/pr_submit/fixtures/rereview-then-decline.json` — Re-review "declined" scenario data. No test loads it: pattern `rereview-then-decline` in tests/, src/, docs/, scripts/, plugins/, .github/ gives 1 hit, a docstring (tests/pr_submit/test_loop_guard.py:190). Fixture folder has no glob loader.
- [ ] `tests/pr_submit/fixtures/review-clean.json` — Augment review with no findings. No test loads it: only "Phase 10: swap for load_fixture" comments (tests/pr_submit/test_detection_contract.py:51, :59). The planned switch from inline data never happened.
- [ ] `tests/pr_submit/fixtures/review-interleaved.json` — Human plus bot review data. No test loads it: only a planned-swap comment (tests/pr_submit/test_detection_contract.py:321). The test still uses inline data.
- [ ] `tests/pr_submit/fixtures/review-non-augment.json` — Review from a different bot. No test loads it: only a planned-swap comment (tests/pr_submit/test_detection_contract.py:292). The test still uses inline data.
- [ ] `tests/pr_submit/fixtures/review-with-findings.json` — Augment review with one finding. No test loads it: only a planned-swap comment (tests/pr_submit/test_detection_contract.py:71). The test still uses inline data.
- [ ] `tests/review/grader_eval/freeze.json` — Freeze of stopped study grader-eval-1438-1. Code reads this path only when arms.json names study 1 (src/superclaude/cli/review/grader_eval/freeze.py:103); arms.json now names study 2. Kept as a record per analysis-plan.md:20.
- [ ] `tests/review/grader_eval/results.jsonl` — 120 result rows of stopped study 1. No live reader now that the current study is study 2 (freeze.py:103). The frozen analysis-plan.md:20 says it is kept as a record and none of its rows count.
- [ ] `tests/review/grader_eval/record-grader-eval-1438-1/analysis-plan.md` — Copy of the plan as frozen for stopped study 1. No loader (pattern `record-grader` in tests/*.py and src/: 0). Named only by departures.md:21 and comparison.md:21.
- [ ] `tests/review/grader_eval/record-grader-eval-1438-1/arms.json` — Copy of the model setup list as frozen for stopped study 1. No loader (pattern `record-grader` in tests/*.py and src/: 0). Named only by departures.md:20.
- [ ] `tests/review/grader_eval/record-grader-eval-1438-1/arms.py.txt` — Text copy of src/superclaude/cli/review/grader_eval/arms.py as frozen for stopped study 1. No loader, not importable. Named only by departures.md:22.
- [ ] `tests/review/grader_eval/record-grader-eval-1438-1/departures.md` — Note on why study 1 stopped (owner removed glm-5.4). No loader. Linked from tests/review/grader_eval/comparison.md:21. Historical record of a superseded study.
- [ ] `tests/review/grader_eval/record-grader-eval-1438-1/freeze.py.txt` — Text copy of src/superclaude/cli/review/grader_eval/freeze.py as frozen for stopped study 1. No loader, not importable. Named only by departures.md:23.
- [ ] `tests/review/grader_eval/studies/grader-eval-1438-2/raw-records.md` — Lists an uncommitted scores.json with its sha256, said to sit "in the issue-1438 worktree", which may be gone. No loader. Named by comparison.md:19.

## Keep (verified legitimate)
- `tests/pr_submit/fixtures/finding-duplicate.json` — duplicate-finding test data (referenced by: tests/pr_submit/test_reply_resolve.py:151)
- `tests/pr_submit/fixtures/finding-empty.json` — empty findings list (referenced by: tests/pr_submit/test_edge_cases.py:61)
- `tests/pr_submit/fixtures/finding-fresh-comment-id.json` — finding with a new comment id (referenced by: tests/pr_submit/test_reply_resolve.py:150)
- `tests/pr_submit/fixtures/finding-high.json` — single High finding (referenced by: tests/pr_submit/test_severity_router.py:74)
- `tests/pr_submit/fixtures/finding-malformed.json` — finding with no file or line (referenced by: tests/pr_submit/test_edge_cases.py:170)
- `tests/pr_submit/fixtures/finding-max.json` — many-findings stress data (referenced by: tests/pr_submit/test_edge_cases.py:77)
- `tests/pr_submit/fixtures/finding-medium-high.json` — one Medium plus one High finding (referenced by: tests/pr_submit/conftest.py:80; tests/pr_submit/test_autonomy_gates.py:118)
- `tests/pr_submit/fixtures/finding-medium.json` — single Medium finding (referenced by: tests/pr_submit/test_severity_router.py:73)
- `tests/pr_submit/fixtures/finding-needs-human.json` — finding that needs a human decision (referenced by: tests/pr_submit/test_edge_cases.py:124)
- `tests/pr_submit/fixtures/finding-ungroundable.json` — finding with no applicable edit (referenced by: tests/pr_submit/test_autonomy_gates.py:154)
- `tests/pr_submit/fixtures/merge_tree_conflict.z` — binary capture of git merge-tree conflict output, not read (referenced by: tests/pr_submit/test_conflicts_core.py:67)
- `tests/pr_submit/fixtures/opt-in-241.json` — Augment large-PR opt-in comment (referenced by: tests/pr_submit/test_detection_contract.py:427; tests/pr_submit/test_silence.py:61)
- `tests/pr_submit/fixtures/rereview-attributed.json` — re-review "attributed" scenario (referenced by: tests/pr_submit/test_review_retrigger.py:60)
- `tests/pr_submit/fixtures/round-sequence-2.json` — two-round converge sequence (referenced by: tests/pr_submit/test_edge_cases.py:142)
- `tests/pr_submit/fixtures/round-sequence-residual-x3.json` — three residual re-reviews (referenced by: tests/pr_submit/test_loop_guard.py:63)
- `tests/pr_submit/fixtures/silence-empty.json` — PR with no review activity (referenced by: tests/pr_submit/test_silence.py:29)
- `tests/pr_submit/fixtures/stale-decline-pre-watermark.json` — decline comment older than the watermark (referenced by: tests/pr_submit/test_detection_contract.py:539)
- `tests/pr_submit/fixtures/summary-only.json` — summary comment only, review in progress (referenced by: tests/pr_submit/test_silence.py:67)
- `tests/recommend/fixtures/routing_refresh_cases.json` — routing-refresh test case definitions (referenced by: tests/recommend/test_routing_refresh.py:26)
- `tests/review/decide/eval/fixtures/transcript.jsonl` — synthetic session transcript (referenced by: tests/review/decide/eval/test_cases.py:70)
- `tests/review/decide/eval/fixtures/v0-prompt-synthetic.md` — synthetic decide prompt (referenced by: tests/review/decide/eval/test_freeze.py:36; tests/review/decide/eval/test_judge.py:160)
- `tests/review/fixtures/clean.md` — sample spec with no seeded defects (referenced by: tests/review/test_review_cli.py:439; tests/review/test_review_ledger.py:15)
- `tests/review/fixtures/consumer-resolutions.json` — saved panel-resolution hashes (referenced by: tests/review/test_review_cross_caller.py:481)
- `tests/review/fixtures/panel-golden-default-live7.json` — expected panel output on the frozen tier file (referenced by: tests/review/test_review_panel_exclusion.py:56)
- `tests/review/fixtures/panel-golden-packaged-tiers.json` — expected panel output on the packaged tier file (referenced by: tests/review/test_review_panel_reflect_profile.py:82)
- `tests/review/fixtures/reflect_cards/markdown-lines.md` — reviewer card in line form (referenced by: tests/review/test_review_card_convert.py:187, and the folder listing at :35)
- `tests/review/fixtures/reflect_cards/markdown-table.md` — reviewer card in table form (referenced by: tests/review/test_review_card_convert.py:164, and the folder listing at :35)
- `tests/review/fixtures/review-panel.default.frozen.json` — frozen copy of the default panel template (referenced by: tests/review/review_panel_golden.py:16)
- `tests/review/fixtures/review-tiers.frozen-1.0.0.json` — frozen tier file version 1.0.0 (referenced by: tests/review/test_review_panel_exclusion.py:26)
- `tests/review/fixtures/seeded.md` — sample spec with seeded defects (referenced by: tests/review/test_review_cli.py:13; tests/review/test_review_cross_caller.py:200)
- `tests/review/fixtures/stoprule_roundtrip/scaffold-prior-review2-finals.json` — declared test scaffolding for the stop-rule round trip (referenced by: tests/review/test_review_stoprule_roundtrip.py:51)
- `tests/review/grader_eval/analysis-plan.md` — frozen plan of the grader study, hashed by the freeze (referenced by: src/superclaude/cli/review/grader_eval/freeze.py:47; tests/review/test_grader_evaluation.py:90)
- `tests/review/grader_eval/arms.json` — model setups of the current study (referenced by: src/superclaude/cli/review/grader_eval/freeze.py:46, read at :107)
- `tests/review/grader_eval/cases.json` — grading cases of the study (referenced by: src/superclaude/cli/review/grader_eval/freeze.py:45; tests/review/test_grader_evaluation.py:37)
- `tests/review/grader_eval/comparison.md` — report of study 2 (referenced by: docs/reference/review-panel-live7.md:124)
- `tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json` — freeze of current study 2, found by study-folder convention (referenced by: src/superclaude/cli/review/grader_eval/freeze.py:103; src/superclaude/cli/review/grader_eval/arms.py:23)
- `tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl` — 600 result rows of study 2, read on the real repo layout (referenced by: tests/review/test_grader_evaluation.py:1278 via freeze.py:103)

## Add to .gitignore
- (none)

## Remaining / Not Audited
- (none)
- Method note: I read the first lines of all 49 text files. `merge_tree_conflict.z` is binary, so it got a reference check only. Reference searches covered tests/, src/, docs/, scripts/, plugins/ and .github/. I did not search the root files (Makefile, pyproject.toml), and `.dev/` hits were ignored as history. No Python files are in this batch, so the wiring check did not apply. I ran no tests.

## Summary
- DELETE: 0 | REVIEW: 13 | KEEP: 37 | .gitignore: 0
