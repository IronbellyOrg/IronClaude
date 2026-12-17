# Deep analysis for #997: reflect contract lint, G-A gate inputs and shadow-runs accounting

Depth: deep, read-only, against `origin/integration` at 0a1a8f8de on 2026-12-02. Method: `git show`, `git ls-tree`, `git log`, `git cherry`, per-commit blob comparison and `gh` read calls. codegraph and auggie were not used; Grep, git and Read stood in. No tests were run (a test run writes caches), so "G-A passes today" stays unknown.

## 1. Reflect contract lint

- `src/superclaude/cli/reflect/panel_lint.py:187-190`: `CONTRACT_VERSIONS = ("1.8.0", "1.9.0")`, with the comment that 1.8.0 is a recorded contract where `finding_counts` is optional. The L1 check at line 317 rejects any other version with the message listing both.
- `tests/cli/reflect/test_panel_contract_lint.py` already holds the test the issue asks for:
  - `test_constant_sizes_and_load_bearing_import` (line 107) pins `CONTRACT_VERSIONS == ("1.8.0", "1.9.0")`, 111 stable fields and 27 telemetry fields.
  - `test_p1_legacy_fixture_passes` (line 123) runs the lint over the recorded fixture `tests/cli/reflect/fixtures/panel_lint_legacy` (contract_version 1.8.0).
  - `test_a_1_9_0_contract_with_finding_counts_passes` (line 165) is the one 1.9.0 contract.
  - `test_a_recorded_1_8_0_contract_passes_with_or_without_finding_counts` (line 173) and `test_f3_f4_contract_version` (line 226) cover the version boundaries (1.10.0, None, 1.7.0 fail).
- History: only #519 and #696 touched these files; no PR since the issue was written changed them.
- Consequence: a new `test_panel_lint_contract_versions.py` would duplicate coverage. The only gap worth checking is a second recorded 1.8.0 fixture besides `panel_lint_legacy` (the issue says "fixtures", plural); none other was found under `tests/cli/reflect/fixtures` with a 1.8.0 or 1.9.0 name (the name search printed nothing, content search not done: Not known yet).
- `tests/cli/reflect/test_verdict_mapping.py` still has 38 test functions; the issue's N2 (no expectation change) holds.

## 2. G-A gate inputs

- `Makefile`: `sync-dev` (line 109), `verify-sync` (line 166), `lint` (line 48: `lint-architecture` then `uv run ruff check .`). CI (`.github/workflows/test.yml`) runs `make sync-dev`, `make verify-sync`, `make lint-architecture` but not the ruff step in that job, so a local `make lint` is stricter than CI.
- `.gitignore:127` is `.claude/*`, confirming the ordering rule (`make sync-dev` first).
- All five pytest targets exist. Changed since the issue was created and relevant to counts: #1048 (spec-panel command text and a new `tests/skills/test_spec_panel_diffgate_fold.py`), #1035 (spec-panel stoprule skill), #1024 (touches `tests/skills/test_model_alias_policy.py`), #1020 (100 paths, truncated; the saved result has `test_model_alias_policy` and `test_workflow_command` hits). The first G-A run must therefore be on the newest `origin/integration`; the draft's reference commit `a84c7af6f` is stale.
- Open PR #953 moves other reflect fixtures (`tests/cli/reflect/fixtures/sc_reflect/...`) and adds or edits reflect tests (`test_grader_yaml_root.py`, `test_reviewer_finding_parity.py`, `test_shadow_exit_script.py`, `test_verdict_replay_script.py`, `tests/review/test_reflect_cluster_pairs.py`, `tests/conftest.py`). It does not touch `panel_lint_legacy`, so the contract test is safe, but G-A counts will change if it merges. PR #951 also OPEN.

## 3. The 13 shadow-runs commits

`git log origin/integration..origin/ironbelly/shadow-runs` prints 13; `git cherry` marks all 13 `+` (none landed by patch id). Content comparison of the added or modified files of each commit against integration:

| Commit | Subject (short) | Files (A or M) | Identical in integration | Differ | Missing |
|---|---|---|---|---|---|
| 9874d63fb | shadow steps pin the card model | 4 | 1 | 3 | 0 |
| c2e3347d3 | reviewer brief names exact heading | 2 | 0 | 2 | 0 |
| 792cf8c52 | shadow-run evidence, 5x3 experiment | 1289 | 1289 | 0 | 0 |
| 50d4d2b9d | tech-research run 1 | 186 | 186 | 0 | 0 |
| ad8f57560 | tech-research run 2 | 534 | 534 | 0 | 0 |
| f33c467b8 | per-stage plan packages | 408 | 375 | 11 | 22 |
| 6a148a1ec | cuts debate | 307 | 282 | 4 | 10 |
| 80f8f73fa | owner approval, plugin twin copy | 1 | 0 | 1 | 0 |
| 7f87ad9f7 | owner approval, open questions | 1 | 0 | 1 | 0 |
| 9a8149af3 | stage 0 done, stage 1 plan | 38 | 37 | 1 | 0 |
| bccc449dc | safety-scan command (issue 552 stage 1) | 28 | 18 | 5 | 0 |
| 58f8b9857 | archive stage 1 package | 7 | 4 | 1 | 2 |
| 8994079e8 | handover note for stage 3 | 1 | 1 | 0 | 0 |

(File counts exclude pure deletions. "Differ" means integration has a later or different version, which is expected where later PRs edited the file.) Integration squash commits fc4b22402 (#581, issue 552 stage 0 and 1) and 64e8eacf2 (#582, stage 3) carry these subjects in their messages. Likely fate: "landed under another hash" for the bulk, with a short residue list to review (the 34 missing paths in f33c467b8, 6a148a1ec and 58f8b9857, for example the `TASK-WF-blockerStage3-20261116-030158` package, and the "differ" files). Whether the differing files are newer-on-integration or older-on-shadow-runs is Not known yet and needs a per-file diff in RP-1.

## 4. Issue #890 files

- Absent on integration: `.dev/eval-workspaces/tasklist-review-panel/20261116-stronger-panel/EXPERIMENT-REPORT.md` and `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json`. No tracked `scoring-stronger*` or `runs-stronger*` paths (0).
- Present: `20261116-levers-report/run-joint.sh`, `20261116-severity-test/analyze_s.py`.
- Whether they exist on the local disk, in other branches (`origin/ironbelly/eval-tasklist-review-panel` exists) or in old session logs was not searched: Not known yet. RP-1 must search before marking "lost".
- #890's own remediation plan (PR #1014) and local-only marks (PR #1033) are merged; RP-1 should link to them and only mark found or lost.

## 5. Existence of RP-1 work

None. `.dev/research/review-panel-unify/` does not exist on integration or in this checkout; there is no RP-1 branch or PR (`gh pr list --search "RP-1 OR 997"` returns only #851, unrelated). Sibling issues #998 to #1011 are all open.

## 6. Risks and recommendations

- Re-cut scope: drop "add a new contract test" or reduce it to a gap check (a second recorded 1.8.0 fixture, if one exists); keep the gate run, the record, and the fate table.
- Pin the first G-A run to the newest `origin/integration` and re-run if #953 or #951 merge.
- Do not fold the diff-compare of 13 commits into one big step; produce one fate row per commit, with the residue paths listed.
- Record "volatile" for the integration hash and the commit count, as the issue already does.
- Plan files stay under `.dev/tasks/` (always staged); the RP-1 record path `.dev/research/review-panel-unify/` is new and must be created.
