## Summary

**Part B (commit 1, issue 523).** Muse Ember is added to ccsession Tier 4 as a fourth model slot (T4Model04), with a 1,000,000-token window, in the packaged model data and the packaged review tiers (data version 1.4.0). Tests, the README and the model docs follow. **Update 2026-12-10:** the model is now Muse Ember 1.1 (`muse-ember-1.1`), as requested in a comment on this pull request; commit 1 first named Muse Ember 1.0. Ember 1.1 is cheaper ($0.07 / $0.002 / $0.35 per million tokens, no long-prompt surcharge) and scores 41 against 36 on Artificial Analysis v5.0.2.

**Part A (commit 2).** `MODEL-TIERS.md` is refreshed to Artificial Analysis Intelligence Index v5.0.2: scores and prices were re-read on 2026-12-09 (Muse Ember 1.1: 2026-12-10), and rows were added for Muse Ember 1.1, Muse Ember 1.0, GPT-6.2 Sol and GPT-6.2 Astra. Muse Ember 1.1 is placed in Tier 4; Muse Ember 1.0 stays in the table as a Candidate (not placed). GPT-6.2 Sol and GPT-6.2 Astra are unplaced candidates, and no tier uses them. This edit changes no other tier.

## Tier 4 order

GPT-6 Luna, Muse Ember 1.1, Claude Haiku 5.5, Grok 4.7. Issue 523 puts Ember in second place; an earlier draft suggested third. Issue 523 was followed.

## Merge-order hazard

ccsession downloads the model JSON from master at launch, so merging this to master is the release. The Coder defaults file was re-read on 2026-12-10 and holds `T4Model04=muse-ember-1.0`, `T4Model04_WINDOW=1000000` and `T4_WINDOW=500000`. **The Coder defaults still name Ember 1.0, not 1.1.** The model id comes from that slot, so until a Coder release sets `T4Model04=muse-ember-1.1` and adds `muse-ember-1.1` to `CCSESSION_MODEL_ORDER`, workspaces keep starting Ember 1.0 in Tier 4 (checked 2026-12-10 with the live defaults and this branch's data: Tier 4 resolves, the window is 1,000,000, the picker still shows "Muse Ember 1.0"; `ccsession --model muse-ember-1.1` already launches 1.1 by name with a 1M window). That Coder change is not part of this pull request. The review panel's `review-seat-5c` seat (the default panel's third reviewer) still names `muse-ember-1.0` and is not changed. A workspace whose defaults lack the slot gets an error that names the missing slot (tested). An own-port end-to-end run with a private copy of the defaults set to `muse-ember-1.1` served one call to Ember 1.1: status 200, response model field `muse-ember-1.1`, proxy tier line `tier4: T4Model04 -> muse-ember-1.1` (`artifacts/e2e-proof-ember-1.1.md`); the same run for 1.0 is in `artifacts/e2e-proof.md`. No key appears in any file.

## Sentences left false by v5.0.2 scores

**Corrected after the first review round.** Augment's four findings were verified and fixed in a follow-up commit, changing only the wrong number, label or claim (no model, row or tier changed): the "no tier placement changes" sentence and the "packaged membership last changed" date; the stale "unscored" or "not known yet" text for GLM 5.4, Qwen 4 Max, Claude Haiku 5.5 and GPT-6.1 Terra (header bullet, Tier 4 row, section 2 intro, section 4 note, the Haiku and GLM/Qwen exception notes in section 5, and the footnote that listed them); the Tier 0 versus Tier 1a note; and the Candidate status labels for MiMo-V2.6-Pro, GLM-5.3-Flash and MiMo-V2.6-Flash (the "Candidates not yet placed" paragraph and the status cells in tables 2a and 3). Where a label needs a tier decision, the page now states the fact (for example "v5.0.2 score 30, below the Tier 2 range of 35-55") and leaves the decision as written.

Still left word for word in `MODEL-TIERS.md` on purpose (line numbers of that file now; worksheet: `artifacts/false-sentences.md`, which uses the earlier numbering):

- 6: "Scores and prices checked" note still mentions Muse Wonder rows in a v4.3.2 table; they are v5.0.2 rows now.
- 128-130: Muse Wonder scores 44, below the Tier 1b range of 50-55.
- 138-139: says Candidates wait only on gateway access; both GPT-6.2 models are served by the gateway and stay unplaced by decision (so is Muse Ember 1.0, now not placed).
- 276: per-task dollar figures and the half-price cached-input claim for GPT-6 Sol were v4.3.2 values.
- 279: GPT-6 Luna does not just match GPT-5.6 Luna; it leads. The price half holds.
- 282: the figures 38.1 and 29.2 are v4.3.2 values; the conclusion still holds.
- 283: MiMo-V2.6-Pro does not beat both models on all three evals; its HLE-Diamond is lower.
- 292-294: rule 1 (a newer model that ties or beats an older one at the same or lower price should not be tiered) is not met by GPT-6 Astra and GPT-6.1 Sol, which stay in tiers. It would also apply to Muse Ember 1.0, which Muse Ember 1.1 beats on score and price; the page lists it as a Candidate (not placed), not Removed.
- 295-296: rule 2 (a model beaten on all three evals at lower prices is excluded) is not met by Grok 4.7, which Qwen 4 Max beats on all three at lower prices.
- 299-300: on v5.0.2 Sonnet 5.5 costs less per task than Opus 5.5, so the example no longer shows the lower-rate model costing more.
- 353-354: Gemini 4 Argon rows already show the rates the sentence says Google will raise to.
- 356-357: Qwen3.8 Max rows show the figures given as the international rates; AA prints one rate and does not label it.
- 359: undated sentence on the GPT-6 Luna row; its v5.0.2 score is not 38.1.
- 361-366: Muse Wonder rows were read on 2026-12-09, not checked on 2026-10-14; the Terminal-Bench 4.0 value is the AA 4.0 line.

## Models kept on v4.3.2

Five models were not found on v5.0.2 or have no usable score, so they stay in a separate table with v4.3.2 numbers: GPT-5.6 Sol, Claude Opus 4.8, Claude Opus 4.7, Claude Haiku 4.5 (reasoning) and DeepSeek V4.1 Flash. Evidence: `artifacts/v5-evidence.csv`. Two of them are stops recorded in `artifacts/part-a-stop.md`: Haiku 4.5 (the page prints a score but no index version) and DeepSeek V4.1 Flash (the page prints "N/A" for the index). v4.3.2 and v5.0.2 numbers are not comparable; Artificial Analysis publishes no conversion.

## Files left unchanged on purpose

The frozen review fixtures (`review-tiers.frozen-1.0.0.json`, `panel-golden-default-live7.json`, `review-panel.default.frozen.json`), `docs/testing/v5.0.0/`, `tests/unit/test_ccsession_tag.py`, lines 474 and 484 of `tests/skills/test_model_alias_policy.py`, `models.py` and the proxy. The frozen check against `origin/integration` prints nothing and exits 0.

## Test comparison

**Final run, 2026-12-10, after merging `integration` (20 commits, one `CHANGELOG.md` conflict resolved by keeping both sides) and switching to Muse Ember 1.1.** Baseline: a clean copy of the `integration` tip (`e5f44a46b`) with its own git repository, its own virtual environment and the same `make sync-dev` mirrors. Branch: this branch's head. Each ran folder by folder, one folder at a time, and the two were compared test by test. Baseline: 35,027 passed, 3 failed, 97 skipped (35,127 tests). Branch: 35,039 passed, 1 failed, 97 skipped (35,137 tests). **No regression:** no test that passed or was skipped on the baseline fails on the branch, no baseline test is missing from the branch, and the 10 extra tests are the new Ember tests (6 in `tests/unit/test_ccsession_tiers.py`, 4 in `tests/skills/test_model_alias_policy.py`).

One test fails on both runs, so it is not a regression: `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` (`git add .claude/...` fails in the test's temporary repository). Two tests fail only on the baseline copy, `tests/cli/eval/test_claude_process_adapter.py` (two `ruff` tests), because `ruff` does not run in that copy's virtual environment; they pass on the branch.

Other checks on the final tree: the focused tests (every test file that names `MODEL-TIERS.md` or `CHANGELOG.md`, `tests/review`, `tests/unit/test_ccsession_tiers.py` and `tests/skills/test_model_alias_policy.py`) give 2,158 passed and 1 skipped; the table checker reports zero mismatches (30 rows in table 2a, 28 in section 3, 35 models of evidence, including Muse Ember 1.1); `make lint`, `make sync-dev` and `make verify-sync` exit 0; the frozen-fixture check against `origin/integration` prints nothing and exits 0.

The earlier comparison on 2026-12-09 against the older base (commit 8ba750f63) also found no regression; its files are `artifacts/part-b-compare.txt` and `artifacts/final-compare.txt`. Its failure counts differ from the numbers above because that baseline copy had no `.claude/` mirrors and no git repository.

## End-to-end evidence

Ember 1.1 (2026-12-10): status 200, response model field `muse-ember-1.1`, proxy tier line `tier4: T4Model04 -> muse-ember-1.1`, `tier-resolve tier4` gives GPT-6 Luna, Muse Ember 1.1, Claude Haiku 5.5, Grok 4.7 with the Ember window 1,000,000, own port only, the shared proxy untouched, no key in any file (`artifacts/e2e-proof-ember-1.1.md`, ends with PROOF: PASS). The earlier Ember 1.0 run (2026-12-09) is in `artifacts/e2e-proof.md`.

## Numbers source

Numbers come from the Artificial Analysis pages read on 2026-12-09. The installed copy of `MODEL-TIERS.md` under the user's `.claude` folder changed during the work and was used as a cross-check only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
