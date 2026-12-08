---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implementIssue99-20261202-040829
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# RP-1 baseline gate suite and evidence accounting (issue 997)

Source: ./source.md
Goal: A single record at `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` holds the first G-A gate run (counts and integration commit), the contract-version test status, one fate per each of the 13 `origin/ironbelly/shadow-runs` commits, and found or lost for each file issue 890 reports lost, with nothing deleted.

## Constraints

- Allowed changed files: `tests/cli/reflect/test_panel_contract_lint.py` (extend; no new test file, because that file already covers the contract versions), `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`, and this package under `.dev/tasks/`. Total diff under 250 changed lines.
- Edit `src/superclaude/` only, never `.claude/` (not needed here: no source change is planned).
- Read-only on git history: no deletion, move, rebase, cherry-pick or merge of any worktree, branch or of the 13 commits. A "drop" fate is only proposed in the record and waits for the owner's typed go.
- No GitHub write (comment, label, edit, close), no push, no `/sc:pr-submit`: posting the record on issues 997 and 992 and opening the pull request need the owner's typed go in chat and are not part of this plan. Every `gh` read passes `--repo IronbellyOrg/IronClaude`.
- Do not change `tests/cli/reflect/test_verdict_mapping.py`, the reflect contract fields, the tier file or panel templates, and do not comment on or link issue 890 or 550.
- If the G-A gate fails on clean integration, record the failing test ids in the record and stop fixing: fixing is out of scope.

## Phase 1: Baseline gate

## Task 1: Run the G-A gate once on clean integration and capture the before-state

Do this before any file is edited, so the run is on clean `origin/integration`. Run `git fetch origin`, then read `git rev-parse --short origin/integration` and `git rev-parse --short HEAD` (HEAD must equal origin/integration or differ only by `.dev/` files; at plan time both were `0a1a8f8de`). Read `gh pr view 953 --repo IronbellyOrg/IronClaude --json state` and the same for 951 and record both states (a merge of either changes the gate counts; if one merged, rebase onto fresh `origin/integration` first). Save `git worktree list` and `git branch -a` to `./artifacts/deletion-before.txt`. Then run the G-A gate from the repo root in this order, each with its output appended to `./artifacts/ga-run.log`: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, and `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`. Use `uv run` for every Python call (never bare `python` or `pip`).

Acceptance criteria:
- `./artifacts/ga-run.log` holds the output of all five gate steps with each step's exit status, the integration commit hash, and the pytest summary line (passed, failed, error counts).
- `make verify-sync` shows no drift after `make sync-dev`; `make lint` is clean; the `grep -c` line prints at least 38; pytest shows zero failures and zero errors. If any step fails, the log names the failing test ids or lines and the record (Task 5) reports it as a failure of the baseline, not as a pass.
- `./artifacts/deletion-before.txt` exists and states the states of PR 953 and PR 951 on its first lines.

## Task 2: Extend the contract-version test so every accepted version has a recorded passing example

Depends on: Task 1

In `tests/cli/reflect/test_panel_contract_lint.py` add one test, named `test_every_accepted_contract_version_has_a_passing_recorded_example`, that imports `CONTRACT_VERSIONS` from `superclaude.cli.reflect.panel_lint` (the same import that `test_constant_sizes_and_load_bearing_import` at line 107 already uses), runs the lint over a copy of `tests/cli/reflect/fixtures/panel_lint_legacy` for 1.8.0 (the way `test_p1_legacy_fixture_passes` at line 123 does) and over the 1.9.0 contract built the way `test_a_1_9_0_contract_with_finding_counts_passes` at line 165 builds it, and asserts the set of versions exercised equals `set(CONTRACT_VERSIONS)`. Reuse the helpers already in that file; add no fixture. Dependents that must keep working: the other tests of the same file (`test_f3_f4_contract_version` at line 226 and the 1.8.0 test at line 173) and `tests/cli/reflect/test_verdict_mapping.py`, whose expectations stay unchanged.

Acceptance criteria:
- `uv run pytest tests/cli/reflect/test_panel_contract_lint.py -q` passes, including the new test, and its output is appended to `./artifacts/ga-run.log`.
- The new test's final assertion compares the exercised versions with `set(CONTRACT_VERSIONS)`, so it would fail if a version were added without an example; `git diff --name-only` shows `src/superclaude/` untouched.
- `git diff --stat` for the test file is under 60 changed lines and `tests/cli/reflect/test_verdict_mapping.py` is unchanged.

## Phase 2: Evidence accounting

## Task 3: Give each of the 13 shadow-runs commits a fate

Depends on: Task 1

Run read-only git commands only (`git log --oneline origin/integration..origin/ironbelly/shadow-runs`, `git cherry`, `git show --stat`, `git ls-tree`, `git diff` between each commit's blob and `origin/integration`). The 13 commits are `9874d63fb`, `c2e3347d3`, `792cf8c52`, `50d4d2b9d`, `ad8f57560`, `f33c467b8`, `6a148a1ec`, `80f8f73fa`, `7f87ad9f7`, `9a8149af3`, `bccc449dc`, `58f8b9857`, `8994079e8` (re-derive the list; the count and the hashes are volatile, and a different count is reported, not forced to 13). Write `./artifacts/shadow-runs-fates.md` with one row per commit: hash, subject, files added or modified, count identical in integration, count differing, count missing, fate (`landed under another hash`, `needs a PR`, or `proposed drop, awaiting owner's typed go`), and the evidence (the integration commit such as the PR 581 or 582 squash that carries it). For each differing file say whether integration is newer or the shadow-runs copy is older, from a per-file diff. List every missing path (about 34 across `f33c467b8`, `6a148a1ec` and `58f8b9857`, among them the `TASK-WF-blockerStage3-20261116-030158` package) under its commit.

Acceptance criteria:
- `./artifacts/shadow-runs-fates.md` has exactly one row for each commit that `git log origin/integration..origin/ironbelly/shadow-runs` prints, each with a fate drawn from the three allowed values and a named evidence commit or path list.
- Every path counted as missing is listed by name under its commit, and every differing file has an integration-newer or shadow-runs-older note.
- No branch, ref or file in the repo was changed by this task: `git branch -a` and `git worktree list` match `./artifacts/deletion-before.txt`.

## Task 4: Mark each file issue 890 reports lost as found or lost

Depends on: Task 1

Search for the two reported files `.dev/eval-workspaces/tasklist-review-panel/20261116-stronger-panel/EXPERIMENT-REPORT.md` and `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json`, and for the folders `scoring-stronger*` and `runs-stronger*`. Search in all of these, read-only: the current checkout and the Coordinator worktree on disk (`/home/coder/workspaces/worktrees/IronClaude/`), every branch and tag (`git log --all --oneline -- <path>` and `git ls-tree -r` on `origin/ironbelly/eval-tasklist-review-panel` and `origin/ironbelly/shadow-runs`), and the `.dev/eval-workspaces/` folders of other worktrees. Read the merged remediation plan (PR 1014) and the local-only marks (PR 1033) through `gh pr view` with `--repo IronbellyOrg/IronClaude` and link them; do not comment on 890. Write `./artifacts/890-lost-files.md` with one row per file or folder: path, found or lost, where it was found (path and ref) or the list of places searched when lost.

Acceptance criteria:
- `./artifacts/890-lost-files.md` marks each of the two files and each of the two folder patterns `found` or `lost`; every `lost` row lists the locations and git commands that were searched (negative evidence), and every `found` row names the ref or path.
- The file links PR 1014 and PR 1033 and states that no comment was made on issue 890.
- Nothing was copied, restored or deleted: `git status --short` shows no changes outside `.dev/tasks/` and the files this plan allows.

## Phase 3: Record

## Task 5: Write the RP-1 record and check scope and non-deletion

Depends on: Task 2, Task 3, Task 4

Create `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` (create the folder). Sections: the G-A definition (the five steps in order and why `make sync-dev` is first: `.gitignore` line 127 is `.claude/*`); the first run (integration commit hash marked volatile, each step's result and the pytest counts from `./artifacts/ga-run.log`, the `test_verdict_mapping.py` test count, and the states of PR 953 and PR 951); the contract-version test (the new test name, the existing tests it builds on, and that only `panel_lint_legacy` is a recorded 1.8.0 fixture); the fate table of the 13 commits copied from `./artifacts/shadow-runs-fates.md`; the 890 found or lost table copied from `./artifacts/890-lost-files.md`; the deletion check (the before and after `git worktree list` and `git branch -a`, identical); and a "ready to post" summary for issues 997 and 992 written as text only (it is posted only after the owner's typed go). If the gate failed in Task 1, the record states that and lists the failing test ids and says RP-2 onward must use "no new failures against this record".

Acceptance criteria:
- `test -s .dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` succeeds and the file has the sections named above, with 13 fate rows (or the real count if it differs, reported as such) and a found or lost mark for every 890 item.
- `git worktree list` and `git branch -a` output equals `./artifacts/deletion-before.txt` content (deletion check recorded in the file).
- `git diff --name-only` plus `git ls-files --others --exclude-standard` lists only `tests/cli/reflect/test_panel_contract_lint.py`, the record file, and paths under `.dev/` (this package and `.dev/issues/997/`); the total diff is under 250 changed lines; nothing under `.claude/` is staged.
