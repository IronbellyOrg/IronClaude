## Summary

**Part B (commit 1, issue 523).** Muse Ember 1.0 is added to ccsession Tier 4 as a fourth model slot (T4Model04), with a 1,000,000-token window, in the packaged model data and the packaged review tiers (data version 1.4.0). Tests, the README and the model docs follow.

**Part A (commit 2).** `MODEL-TIERS.md` is refreshed to Artificial Analysis Intelligence Index v5.0.2: scores and prices were re-read on 2026-12-09, and rows were added for Muse Ember 1.0, GPT-6.2 Sol and GPT-6.2 Astra. Muse Ember is placed in Tier 4. GPT-6.2 Sol and GPT-6.2 Astra are unplaced candidates, and no tier uses them. This edit changes no tier.

## Tier 4 order

GPT-6 Luna, Muse Ember 1.0, Claude Haiku 5.5, Grok 4.7. Issue 523 puts Ember in second place; an earlier draft suggested third. Issue 523 was followed.

## Merge-order hazard

ccsession downloads the model JSON from master at launch, so merging this to master is the release. The Coder defaults file was re-read on 2026-12-09 (evidence: `artifacts/e2e-proof.md`) and already holds `T4Model04=muse-ember-1.0`, `T4Model04_WINDOW=1000000` and `T4_WINDOW=500000`. A workspace whose defaults lack the new slot gets an error that names the missing slot (tested). An own-port end-to-end run served one call to Ember: status 200, response model field `muse-ember-1.0`, proxy tier line `tier4: T4Model04 -> muse-ember-1.0`. No key appears in any file.

## Sentences left false by v5.0.2 scores

Left word for word in `MODEL-TIERS.md` on purpose (line numbers of that file; worksheet: `artifacts/false-sentences.md`):

- 6: "Scores and prices checked" note still mentions Muse Wonder rows in a v4.3.2 table; they are v5.0.2 rows now.
- 9: header bullet on the Qwen 4 Max swap says its scores and prices are not known yet; they are known now.
- 107: Tier 4 Models cell says unscored; Ember now has a score.
- 109-111: says both Claude models outscore both Tier 0 models; Sonnet 5.5 (55) is below GPT-6 Astra (57). The HLE and Terminal-Bench comparisons in the same text also change.
- 113-116: fit judgements were made on v4.3.2 scores; on v5.0.2 those candidates score below the Tier 2 and Tier 3 ranges.
- 120: Muse Wonder scores 44, below the Tier 1b range of 50-55.
- 127: says table 2a has unscored replacements; GLM 5.4 and Qwen 4 Max are scored.
- 128-129: says Candidates wait only on gateway access; both GPT-6.2 models are served by the gateway and stay unplaced by decision.
- 161, 164, 165: Status cells for MiMo-V2.6-Pro, GLM-5.3-Flash and MiMo-V2.6-Flash name a fit that their v5.0.2 scores no longer support.
- 263: per-task dollar figures and the half-price cached-input claim for GPT-6 Sol were v4.3.2 values.
- 266: GPT-6 Luna does not just match GPT-5.6 Luna; it leads. The price half holds.
- 269: the figures 38.1 and 29.2 are v4.3.2 values; the conclusion still holds.
- 270: MiMo-V2.6-Pro does not beat both models on all three evals; its HLE-Diamond is lower.
- 274: GLM 5.4 and Qwen 4 Max are no longer unscored.
- 278-280: rule 1 (a newer model that ties or beats an older one at the same or lower price should not be tiered) is not met by GPT-6 Astra and GPT-6.1 Sol, which stay in tiers.
- 281-282: rule 2 (a model beaten on all three evals at lower prices is excluded) is not met by Grok 4.7, which Qwen 4 Max beats on all three at lower prices.
- 286: on v5.0.2 Sonnet 5.5 costs less per task than Opus 5.5, so the example no longer shows the lower-rate model costing more.
- 294-296: Claude Haiku 5.5 has a v5.0.2 score, so it is no longer unscored.
- 299-301: GLM 5.4 and Qwen 4 Max are measured now, not "not known yet".
- 337-338: Gemini 4 Argon rows already show the rates the sentence says Google will raise to.
- 340-341: Qwen3.8 Max rows show the figures given as the international rates; AA prints one rate and does not label it.
- 343: undated sentence on the GPT-6 Luna row; its v5.0.2 score is not 38.1.
- 345-350: Muse Wonder rows were read on 2026-12-09, not checked on 2026-10-14; the Terminal-Bench 4.0 value is the AA 4.0 line.
- 371-373: all four models named have v5.0.2 scores and prices.

Two more sentences were made false by Part B and are also left as written: line 56 ("no tier placement changes") and line 8 (the date the packaged Tier 4 list last changed).

## Models kept on v4.3.2

Five models were not found on v5.0.2 or have no usable score, so they stay in a separate table with v4.3.2 numbers: GPT-5.6 Sol, Claude Opus 4.8, Claude Opus 4.7, Claude Haiku 4.5 (reasoning) and DeepSeek V4.1 Flash. Evidence: `artifacts/v5-evidence.csv`. Two of them are stops recorded in `artifacts/part-a-stop.md`: Haiku 4.5 (the page prints a score but no index version) and DeepSeek V4.1 Flash (the page prints "N/A" for the index). v4.3.2 and v5.0.2 numbers are not comparable; Artificial Analysis publishes no conversion.

## Files left unchanged on purpose

The frozen review fixtures (`review-tiers.frozen-1.0.0.json`, `panel-golden-default-live7.json`, `review-panel.default.frozen.json`), `docs/testing/v5.0.0/`, `tests/unit/test_ccsession_tag.py`, lines 474 and 484 of `tests/skills/test_model_alias_policy.py`, `models.py` and the proxy. The frozen check against `origin/integration` prints nothing and exits 0.

## Test comparison

Final run: baseline (commit 8ba750f63) and this branch, run folder by folder, one chunk at a time, compared test by test. Baseline: 34684 passed, 21 failed, 15 errors, 101 skipped. Branch: 34732 passed, 2 failed, 0 errors, 97 skipped. **No regression.** Part B alone (earlier full run): 34693 passed, 19 failed, 11 errors before; 34704 passed, 18 failed, 11 errors after; no regression (`artifacts/part-b-compare.txt`, `artifacts/final-compare.txt`).

Pre-existing failures on the baseline (36, so not regressions; ids in `artifacts/final-compare.txt`): tests/audit (23 across 8 files), tests/cli/test_install_retired_files.py (5), tests/cli/test_verify_sync_hooks.py (3), tests/skills/test_review_severity_rule.py (4), tests/skills/test_issue_orca_worktree.py (1). Two of them also fail on the branch (listed here, not regressions): `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`. The earlier full baseline run counted 30; I did not find out why the chunked run counts 6 more.

Environment difference: the baseline copy has no `.claude/` copies and no git repository, the branch run has both, so 34 tests that fail on the baseline pass on the branch. A `ruff` module missing from one virtual environment briefly looked like 2 regressions and was fixed in the environment, not in code. `make lint`, `make sync-dev` and `make verify-sync` exit 0.

## End-to-end evidence

Status 200, response model field `muse-ember-1.0`, proxy tier line `tier4: T4Model04 -> muse-ember-1.0`, own port only, no key in any file (`artifacts/e2e-proof.md`, ends with PROOF: PASS).

## Numbers source

Numbers come from the Artificial Analysis pages read on 2026-12-09. The installed copy of `MODEL-TIERS.md` under the user's `.claude` folder changed during the work and was used as a cross-check only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
