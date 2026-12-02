Implement issue 997 (RP-1, baseline gate suite and evidence accounting) as scoped in @.dev/issues/997/issue-summary.md and the issue's Done when list

---
Context snapshot added by the run (the prompt names these two sources; read on 2026-12-02 UTC).

## Issue summary (.dev/issues/997/issue-summary.md)

Issue 997 [Review Panel RP-1] Baseline gate suite and evidence accounting. Type feature, complex, 12 hours. Step 1 of 14 under parent 992.

It asks for three things. First, define the G-A baseline gate (`make sync-dev`, `make verify-sync`, `make lint`, a pytest run over five test paths, and the count of tests in `test_verdict_mapping.py`) and run it once on clean `origin/integration`, recording the counts and commit. Second, add a contract-version test for the reflect `panel_lint` check over the recorded 1.8.0 fixtures and one 1.9.0 contract. Third, give each of the 13 `origin/ironbelly/shadow-runs` commits a fate (landed under another hash, needs a PR, or drop with the owner's typed go) and mark each file issue 890 reports lost as found or lost. Nothing may be deleted, and the record goes in `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`.

Accuracy check: the contract-version test already exists in `tests/cli/reflect/test_panel_contract_lint.py` (since PR 519), so the code part is mostly done and the remaining work is the gate run, the record, and the commit fate table. For 11 of the 13 commits most or all file content is already in integration under other commits (581, 582); about 34 paths from `f33c467b8`, `6a148a1ec` and `58f8b9857` are missing from integration and several more differ.

Relevant files:
- src/superclaude/cli/reflect/panel_lint.py: `CONTRACT_VERSIONS = ("1.8.0", "1.9.0")` at line 187; check at line 317.
- tests/cli/reflect/test_panel_contract_lint.py: existing contract-lint tests (1.8.0 fixture, 1.9.0 contract, bad versions); extend instead of a new file.
- tests/cli/reflect/test_verdict_mapping.py: 38 test functions; expectations must not change.
- tests/cli/reflect/fixtures/panel_lint_legacy: the recorded 1.8.0 fixture.
- G-A suites: tests/review, tests/cli/reflect, tests/skills/test_spec_panel_review_loop.py, tests/commands/test_workflow_command.py, tests/skills/test_model_alias_policy.py.
- Makefile (sync-dev line 109, verify-sync line 166, lint line 48), .github/workflows/test.yml; .gitignore line 127 makes `make sync-dev` the first step.
- origin/ironbelly/shadow-runs: 13 commits not in integration.
- .dev/eval-workspaces/tasklist-review-panel/20261116-stronger-panel/EXPERIMENT-REPORT.md and .dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json: the two files issue 890 reports lost; both absent on integration. `scoring-stronger*` and `runs-stronger*` folders absent (0 tracked paths).
- PR 953 and PR 951 (open): 953 moves other reflect fixtures and tests but not `panel_lint_legacy`; re-check before the gate run.
- Issue 890 (open), PRs 1014 and 1033: plan and local-only marks exist; RP-1 only marks files found or lost.

## Issue body, Done when list (issue 997)

- The contract test exists and passes: `uv run pytest tests/cli/reflect/test_panel_lint_contract_versions.py -q` (or the extended file).
- The record posted on 997 and 992 lists G-A counts and the integration commit hash; each of the 13 commits has a fate; each 890 lost file is marked found or lost: `test -s .dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`.
- No deletion happened: `git worktree list` and `git branch -a` are unchanged by this step.
- G-A baseline gate passes (run in this order): `make sync-dev`; `make verify-sync`; `make lint`; `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`; `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`. Expected: no drift from sync-dev or verify-sync; lint clean; pytest zero failures and zero errors; the grep -c line prints at least 38; plus RP-1's contract test once it exists. This is the first run: post the counts and the integration commit on 997; if it fails on clean integration, record the failing test ids and tell the owner.
- Tests, lint and sync pass (the G-A run, output posted on 997). Only the allowed files changed: `git diff --cached --name-only`.
- The last comment on 997 states what changed (PR link), the gate output with the integration commit, which old items it closed and anything that changes a later step.
- The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go.

Goals and non-goals from the issue: G1 define G-A and record its first run (counts and integration commit); G2 contract test over recorded 1.8.0 fixtures and one 1.9.0 contract; G3 fate for each of the 13 commits and found or lost for each 890 file; G4 coordinate with open PR 953. N1 delete no worktree or branch, cherry-pick or merge none of the 13 commits. N2 change no reflect contract and no verdict test expectation.

Allowed files: tests/cli/reflect/test_panel_lint_contract_versions.py (new) or the extended tests/cli/reflect/test_panel_contract_lint.py; .dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md (new). Diff under 250 changed lines. Do not edit the tier file or panel templates, reflect contract 1.9.0 stable fields, test_verdict_mapping.py expectations, Wave 4R code, or evidence folders from PRs 873, 886, 940.

Bans: no GitHub write (comment, label, edit, close), push or merge without the owner's typed go; no comment or dependency edge on 550, 877, 733, 734, 890; no deletion of a worktree or branch; edit `src/superclaude/`, never `.claude/`; no Orca `--issue` or `--pr` flags; every `gh` call passes `--repo IronbellyOrg/IronClaude`.
