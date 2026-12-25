# Pass 1 spot-check result (orchestrator tally of the 7 validator reports in this folder)

- Sample: 345 findings (5 per 50-file batch, 69 batches = 10.0% of 3448 files): 3 DELETE (all of them), 90 REVIEW, 252 KEEP. Sample files: `pass1-sample-1.tsv` to `pass1-sample-7.tsv`.
- Confirmed: 341. Discrepancies: 4 (1.2%). Critical (a DELETE on a referenced file): 0. All 3 DELETE findings confirmed.
- Discrepancies (none changes a classification):
  - `tests/cli/eval/test_exit_codes.py` (group 4, LAZY): the note said all skip guards are stale; only the first is. KEEP stands.
  - `plugins/superclaude/hooks/scripts/freshness-file-changed.sh` (group 1): "no test pins this copy" is wrong; `docs/testing/release/plugin-drift.md:48` with `tests/skills/test_release_testing_baselines.py:34` pin it. REVIEW stands; corrected in Pass 2.
  - `docs/testing/v5.0.0/user/D15-eval-harness.md` (group 1): "cited only by one manifest" is wrong; four more files cite it. REVIEW stands; corrected in Pass 2.
  - `src/superclaude/skills/sc-bare-review/refs/templates/bare-review-output.md` (group 7, LAZY): called a second copy of the lens template, but its content differs. REVIEW stands; corrected in Pass 2.
- Status: PASS (threshold: under 20% discrepancies and no critical).
