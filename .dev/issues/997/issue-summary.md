# Summary: #997 [Review Panel RP-1] Baseline gate suite and evidence accounting

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/997
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`; complex because it spans more than one subsystem: the reflect and review test suites, skills and command suites, and a git history and evidence accounting; the hours alone sit in the medium band)
- Effort estimate: 12 hours
- spec-route: brainstorm — Complex issue, so it always goes to brainstorm and then `/sc:design`; the acceptance criteria are stated but the contract-test part is already built, so the scope needs re-cutting first

## What the issue asks for

Step 1 of 14 under parent #992 (the one Review Panel issue that unifies #549 and #520). It asks for three things. First, define the G-A baseline gate (`make sync-dev`, `make verify-sync`, `make lint`, a pytest run over five test paths, and the count of tests in `test_verdict_mapping.py`) and run it once on clean `origin/integration`, recording the counts and commit. Second, add a contract-version test for the reflect `panel_lint` check over the recorded 1.8.0 fixtures and one 1.9.0 contract. Third, give each of the 13 `origin/ironbelly/shadow-runs` commits a fate (landed under another hash, needs a PR, or drop with the owner's typed go) and mark each file issue #890 reports lost as found or lost. Nothing may be deleted, and the record goes in `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`.

What the accuracy check changed (see `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/997/accuracy-check.md`): the contract-version test already exists in `tests/cli/reflect/test_panel_contract_lint.py` (since PR #519), so the code part of the issue is mostly done and the remaining work is the gate run, the record, and the commit fate table. For 11 of the 13 commits most or all file content is already in integration under other commits (#581, #582); about 34 paths from `f33c467b8`, `6a148a1ec` and `58f8b9857` are missing from integration and several more differ.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/reflect/panel_lint.py` | `CONTRACT_VERSIONS = ("1.8.0", "1.9.0")` at line 187; check at line 317. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/reflect/test_panel_contract_lint.py` | Existing contract-lint tests covering 1.8.0 fixture, 1.9.0 contract, and bad versions; candidate to extend instead of a new file. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/reflect/test_verdict_mapping.py` | Has 38 test functions; its expectations must not change. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/reflect/fixtures/panel_lint_legacy` | The recorded 1.8.0 fixture the lint test copies. |
| G-A suites: `tests/review`, `tests/cli/reflect`, `tests/skills/test_spec_panel_review_loop.py`, `tests/commands/test_workflow_command.py`, `tests/skills/test_model_alias_policy.py` | The pytest run in the gate; counts must come from a run after #1048, #1035, #1024 and #1020. |
| `Makefile` (`sync-dev` line 109, `verify-sync` line 166, `lint` line 48) and `.github/workflows/test.yml` | Gate commands; `.gitignore:127` makes `make sync-dev` the first step. |
| `origin/ironbelly/shadow-runs` (13 commits not in integration) | Needs a fate for each; content mostly already landed via #581 and #582. |
| `.dev/eval-workspaces/tasklist-review-panel/20261116-stronger-panel/EXPERIMENT-REPORT.md` and `.../20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json` | The two files #890 reports lost; both absent on integration. |
| `scoring-stronger*`, `runs-stronger*` folders | Absent on integration (0 tracked paths). |
| PR #953 (open) and PR #951 (open) | #953 moves other reflect fixtures and tests but not `panel_lint_legacy`; re-check before the gate run. |
| Issue #890 (open), PRs #1014 and #1033 | Plan and local-only marks exist; RP-1 only marks files found or lost. |
| `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` | Does not exist; no RP-1 branch or PR exists. |
| Parent #992 and siblings #998 to #1011 | RP-2 onward depend on RP-1's baseline record. |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/997/analysis/analyze-reflect.md`
