---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part8Source-20261228-193436
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Use the local detection contract only when git does not track it

Source: ./source.md
Goal: A file tracked by git can no longer supply the reviewer identities, trigger phrases or readiness evidence that a person's own gitignored files are meant to supply.

## Constraints

- Every doubt resolves to the shipped contract: tracked, git missing, git error, timeout or no repository.
- No new option or setting, and no weakening of any guard or check.
- The repository is public: tests and published text use inert values and describe the fault in neutral terms.
- Never stage anything under `.claude/` or `.dev/issues/`.

## Phase 1: Code

## Task 1: Make `load()` ignore an override that git cannot call untracked

In `src/superclaude/pr_submit/detection.py` add `untracked_by_git(path) -> bool` and use it in `DetectionContract.load()` (near lines 205-229) before the override from `_local_override_path()` is read. The helper follows source.md "Required behaviour" items 1 and 2: `git -C <parent> ls-files -z -- ":(literal,icase)<name>"`, true only for exit 0 with empty output; asked for each of the last three path parts that is a symbolic link and for the resolved path; with `-c safe.bareRepository=explicit -c core.fsmonitor=false`, no `GIT_*` variable in the child environment and a 10 second timeout; false on `OSError` or `subprocess.SubprocessError`. When an existing override is ignored for this reason, log one warning naming the path. `load(path=...)` is unchanged. Update the module, `load` and `for_arming` docstrings.

Write the tests first in `tests/pr_submit/test_detection_contract.py` and record their failure on the unchanged loader. In that file and in `tests/pr_submit/test_contract_setup_pr_submit_integration.py`, the tests that expect the override to be honoured run `git init` in their temporary folder; no existing assertion changes.

Acceptance criteria:
- A force-added override in a temporary repository whose `.gitignore` covers it is ignored by `for_arming()`; the same file untracked is used. The first test is seen failing before the change (`./artifacts/t1-red.md`).
- Each of these gives the shipped contract in its own test: a tracked folder link, a link to a tracked file, another letter case in the index, a bare repository laid out at `.dev/pr-monitor`, no repository, git not runnable.
- A person's own untracked folder link to an untracked file in a repository is still used.
- A test sets `GIT_DIR` to another repository and shows the answer does not change.
- `uv run pytest tests/pr_submit` passes (`./artifacts/t1-test.md`); the other `for_arming()` callers in `tests/pr_submit/test_cosmos_poll.py` and `test_severity_router.py` keep passing unchanged.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356

## Task 2: Apply the same rule in `diagnose()`

Depends on: Task 1

In `src/superclaude/pr_submit/contract_setup/diagnosis.py`, `diagnose()` (lines 63-207): an existing override for which `untracked_by_git` is false returns state `MISSING` with `override_present=True`, `override_locked=None` and a blocker saying git tracks the file or could not say; it is not read. A probe folder (`probe_dir`, line 159) for which it is false returns `EVIDENCE_MISSING` with `evidence_path=None` and `evidence_sha256=None` before any evidence or `validation-report.yaml` is read. Its callers are `contract_status` in `src/superclaude/cli/reflect/commands.py` (lines 114 and 138): with `evidence_path=None`, `--validate` already skips validation, so that file needs no change. `declined_by_user` only reports presence and stays.

Write the tests first in `tests/pr_submit/test_contract_setup_diagnosis.py`. The tests there and in `tests/cli/reflect/test_contract_status_cli.py` that expect a state past `MISSING` run `git init` in their temporary folder; no existing assertion changes.

Acceptance criteria:
- A tracked override gives `MISSING` with the new blocker; a tracked probe folder, and a tracked `validation-report.yaml` alone, give `EVIDENCE_MISSING` with `evidence_path` None. The tests are seen failing before the change (`./artifacts/t2-red.md`).
- `superclaude reflect contract-status --validate` with a tracked probe folder writes no report (CLI test).
- `uv run pytest tests/pr_submit tests/cli/reflect` passes (`./artifacts/t2-test.md`).
- Start state: none, launch path unchanged: src/superclaude/cli/reflect/commands.py:82

## Phase 2: Text

## Task 3: Say in the docs that a tracked override is not used

Depends on: Task 2

Update the sentences about the local override in `src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md` (near lines 8-13 and 178-180), `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (the Wave 1 bullet near line 356) and `src/superclaude/commands/pr-submit.md` (near line 108): the override is used only when git in its folder answers that nothing tracks it, otherwise the shipped contract is used. Then run `make sync-dev`. There is no `plugins/` folder in this checkout, so there is no mirror to change.

Acceptance criteria:
- All four places state the rule; no sentence still says the override is preferred whenever it is present.
- `make verify-sync`, `make lint` and `uv run pytest tests/pr_submit tests/skills tests/commands` pass (`./artifacts/t3-test.md`).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356
