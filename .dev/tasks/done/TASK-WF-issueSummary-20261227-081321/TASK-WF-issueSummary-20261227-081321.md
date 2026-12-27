---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-081321
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Tidy the scripts folder (issue 1789)

Source: ./source.md
Goal: The `scripts/` folder holds no unused script, its three real defects are fixed, its README lists what is there, and all 21 audit findings have a stated outcome.

## Constraints

- Metrics decision (D1): option 1, remove both analysis scripts and `scipy`, and correct the documents that name them. This is the coordinator's answer of 2026-12-27 (message msg_6a995a05c74d); the pull request says so.
- File no follow-up issue. What is left open is written as a known note in the pull request body.
- One part, one pull request, no sub-issues. Under 1,500 changed lines, deleted files not counted.
- Do not touch `scripts/build_superclaude_plugin.py`, `scripts/reflect_*.py`, `scripts/run_swarm_real_e2e.sh`, `scripts/swarm_env_readiness.sh`, `scripts/precommit_verify_bare_review_sync.sh`; do not refactor `scripts/worktree_cleanup.py`.
- Documents outside the issue's allowed files are edited only to correct a statement this change makes false.
- Ask the coordinator before running `make test`.

## Phase 1: Record the starting state and remove the two unused shell scripts

## Task 1: Run the checks before any change, then delete githubhttps.sh and cleanup.sh

Covers: REQ-1789003

First run `uv run pytest tests/skills tests/merged_pr_log tests/org_rulesets tests/worktree_cleanup tests/complexity_facts tests/release_prep tests/cli/test_install_retired_files.py -q` on the unchanged tree. Then, after `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for each name, delete `scripts/githubhttps.sh` (it rewrites the global git settings) and `scripts/cleanup.sh` (`make clean` covers it).

Acceptance criteria:
- `./artifacts/t1-baseline.md` records the result of the run made before any change.
- Both files are gone.
- `./artifacts/t1-refs.md` shows each reference search made before the removal and its result; any hit found is updated in the same change.
- This resolves findings C-0003, C-1143, C-1149, C-1026, C-1144, C-1162, C-1024, C-1025 and C-0204.

## Phase 2: Remove the metrics tools

## Task 2: Delete the two analysis scripts and the scipy dependency

Depends on: Task 1

Covers: REQ-1789003

Delete `scripts/ab_test_workflows.py` and `scripts/analyze_workflow_metrics.py`. Remove the two `scripts/ab_test_workflows.py` entries in `tests/skills/test_decide_pipeline_suite.py` (near lines 712 and 717), both `scipy` lines in `pyproject.toml`, and regenerate `uv.lock` with `uv lock`. In `scripts/dependency_baseline.txt` remove the `scipy` line and the line of every other package that the new lock file no longer holds (`numpy` is expected).

Acceptance criteria:
- Both scripts are gone and no Python file imports `scipy`.
- `./artifacts/t2-refs.md` shows the reference searches for both file names and `scipy`, made before the removal; the `tests/swarm/test_no_scoring_engine.py` hits are a ban list and stay.
- The `uv.lock` diff drops `scipy` and only packages that nothing else needs, and the allow-list names none of the dropped packages.
- `uv run pytest tests/skills/test_decide_pipeline_suite.py -q` passes and `uv lock --check` succeeds.
- This resolves findings C-1006, C-1147, C-0202, C-1146, C-1022 and C-0203.

## Task 3: Correct the documents that name the removed scripts

Depends on: Task 2

Update `docs/memory/README.md` (the sentence that the two analysis scripts read the file), `docs/memory/WORKFLOW_METRICS_SCHEMA.md` (the Analysis Scripts section and the weekly review step), `docs/memory/last_session.md` and `docs/memory/next_actions.md` (dated session notes: take out the run commands and `scipy` install steps, mark remaining mentions as removed in issue 1789), and `docs/reference/complexity-consumer-inventory.md` (a research page tied to an older commit: keep row E5 and say the script was later removed).

Acceptance criteria:
- No document tells a reader to run either removed script or to install `scipy` for them.
- Every remaining mention of either file name in those five files says the script was removed.
- The inventory page keeps its row count and row ids.

## Phase 3: Fix the script defects

## Task 4: Make the retire-data generator ignore untracked leftovers

Covers: REQ-1789002

In `scripts/gen_retired_install_data.py`, when no `--ref` is given, `_skill_folders` (near line 107) and `_shipped_files` count only files that git tracks (`git ls-files`) and that still exist on disk. A new command or skill that is not yet staged therefore counts as not shipped: say so in the module docstring and in `docs/developer-guide/release-procedure.md` (near line 68). `scripts/release_prep.py` calls both functions with a ref and must behave as before.

In `tests/cli/test_install_retired_files.py`, the test `test_generator_ref_reads_the_names_and_the_committed_data_from_that_commit` writes a removed command back without staging it (near line 300): stage it there and keep every assertion. The `mini_repo` fixture deletes files without staging, so the new test first stages the removal (`git add -A`) and only then writes the untracked leftovers.

Acceptance criteria:
- A new test stages the removal, then puts an untracked leftover skill folder and an untracked command file back; both names are still listed as retired. It fails on the old code.
- The existing committed-reference test keeps its assertions and passes.
- `uv run pytest tests/cli/test_install_retired_files.py tests/release_prep -q` passes, including the byte comparison with `src/superclaude/cli/install_retired_data.py`.
- This resolves finding C-1007.

## Task 5: Make release_prep_write edit refuse before it writes

In `scripts/release_prep_write.py`, `edit` refuses when `rp._origin()` is None, before any write and before `rp._tags()` reads the remote. It checks that both version lines exist and that the changelog can be cut before it rewrites a version file.

Acceptance criteria:
- A new test in `tests/release_prep/test_check.py` makes `rp._tags` raise if called, refuses the origin, and shows that all files are unchanged. It fails on the old code.
- New tests show that an empty Unreleased section, and a missing `__version__` line, each leave both version files unchanged.
- A rerun after a finished edit still succeeds.
- `uv run pytest tests/release_prep tests/skills/test_release_prep_runs_post_release.py tests/docs/test_release_procedure.py -q` passes.
- This resolves findings C-1027 and C-1028.

## Task 6: Print the issue number in the complexity_facts error message

In `scripts/complexity_facts.py`, `_gh` (near line 226) puts `args[1]`, which is the word view, where the number belongs; use the number.

Acceptance criteria:
- A test in `tests/complexity_facts/test_complexity_facts.py` checks that a failed call's message names the command and the number.
- `uv run pytest tests/complexity_facts -q` passes.
- This resolves finding C-1031.

## Phase 4: Index the folder and record outcomes

## Task 7: Rewrite scripts/README.md as an index and record every finding

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5, Task 6

Covers: REQ-1789001, REQ-1789004, REQ-1789005

Rewrite `scripts/README.md` as a short index with one line for every other file in `scripts/` (including `archive_format_bench.py`), keeping the statement that the project is installed from git and not published to PyPI. Update the two line-range citations of that file in `docs/developer-guide/release-procedure.md` (near lines 22 and 279). Add `tests/skills/test_scripts_folder_index.py`. Write `./artifacts/findings-outcomes.md`, the text for the pull request description.

Acceptance criteria:
- The new test fails if a tracked file in `scripts/` other than the README is not named in the README, or if any of the four removed scripts exists; it fails on the old tree.
- `./artifacts/findings-outcomes.md` has one line for each of C-0003, C-0202, C-0203, C-0204, C-1006, C-1007, C-1022, C-1024, C-1025, C-1026, C-1027, C-1028, C-1031, C-1143, C-1144, C-1146, C-1147, C-1149, C-1155, C-1158 and C-1162: fixed, or not a defect with the line that shows it, or a known note. C-1155 is fixed here; C-1158 is judged against the index.
- The same file holds the reference searches made before each removal, with their results, copied from `./artifacts/t1-refs.md` and `./artifacts/t2-refs.md`.
- The submit step after this plan puts that file into the pull request description with the commit ids and runs `/sc:pr-submit --monitor 3`, giving a URL that starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.
- Tests, lint and sync pass: `uv run pytest tests/skills tests/merged_pr_log tests/org_rulesets tests/worktree_cleanup tests/complexity_facts tests/release_prep tests/cli/test_install_retired_files.py tests/docs/test_release_procedure.py -q`, `make lint`, `make sync-dev && make verify-sync`.
- With the changes staged, the output of `git diff --cached --name-only` is recorded in `./artifacts/t7-checks.md` with one line of reason for each path outside the allowed-files table of `./source.md` (the new index test is one).
