---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part8Source-20261228-201005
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
- Known note for the pull request text (M3): the lock writer does not check the probe folder, and no command calls it.

## Phase 1: Code

## Task 1: Make `load()` ignore an override that git cannot call untracked

In `src/superclaude/pr_submit/detection.py` add `untracked_by_git(path) -> bool` and use it in `DetectionContract.load()` (near lines 205-229) before the override from `_local_override_path()` is read. The helper follows source.md "Required behaviour" items 1 and 2 (where this text differs from item 2, this plan governs: F1, F2, B1): the candidates are the path as written, the resolved path and each parent or grandparent folder that is a symbolic link; for each candidate every folder among it (not itself when it is a symbolic link, F2) and its parents that holds a `.git` entry is asked `git -c safe.bareRepository=explicit -c core.fsmonitor=false -C <root> ls-files -z` with no name filter (B1; git older than 2.38 ignores the first setting); the output is decoded with `os.fsdecode` and both sides are compared after `unicodedata.normalize("NFD", name).casefold()`; true only when every candidate has a root, every call exits 0 and no tracked entry equals the candidate's path under the root or starts with that path plus `/` (any entry, when the candidate is the root) (F1); no `GIT_*` variable in the child environment, a 10 second timeout, false on `OSError` or `subprocess.SubprocessError`. git is never run from a folder without a `.git` entry. When an existing override is ignored for this reason, log one warning naming the path. `load(path=...)` is unchanged. Update the module, `load` and `for_arming` docstrings. In `src/superclaude/pr_submit/__init__.py` (near line 15), state this helper as the one exception to the sentence that the package's modules contain no version-control calls (M2).

Write the tests first in `tests/pr_submit/test_detection_contract.py` and record their failure on the unchanged loader. In that file and in `tests/pr_submit/test_contract_setup_pr_submit_integration.py`, the tests that expect the override to be honoured run `git init` in their temporary folder, as do the tests near lines 123, 138 and 179 of the first file and line 140 of the second, which would otherwise pass without testing their subject (M1); no existing assertion changes.

Acceptance criteria:
- A force-added override in a temporary repository whose `.gitignore` covers it is ignored by `for_arming()`; the same file untracked is used. The first test is seen failing before the change (`./artifacts/t1-red.md`).
- Each of these gives the shipped contract in its own test: a tracked folder link; a link to a tracked file; another letter case of the file name in the index; another letter case of a folder name in the index; a file tracked by the outer repository while `.dev` is its own repository; a file tracked by a `.dev` repository; `.dev` as a real submodule that tracks it; tracked files laid out like a bare repository at `.dev/pr-monitor`; no repository; git not runnable; a git call that times out; a `.git` entry git cannot read.
- A test tracks a file whose name holds U+212A, and the helper returns false for the same name spelled with `k` (F1).
- A folder laid out like a bare repository with an empty `.git` folder, and one with a half-made `.git` folder, each have their own test: the helper returns false and a harmless marker, which would appear only if git acted on that folder's settings, is not written (B1).
- A test shows the warning is logged when an existing override is ignored and not when there is none.
- A person's own untracked folder link to an untracked file in a repository is still used. The settings file is also still used when `.dev` links to a repository top folder that tracks another file (F2).
- A test sets `GIT_DIR` to another repository and shows the answer does not change.
- `uv run pytest tests/pr_submit/test_detection_contract.py tests/pr_submit/test_contract_setup_pr_submit_integration.py tests/pr_submit/test_cosmos_poll.py tests/pr_submit/test_severity_router.py` passes (`./artifacts/t1-test.md`).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356

## Task 2: Apply the same rule in `diagnose()`

Depends on: Task 1

In `src/superclaude/pr_submit/contract_setup/diagnosis.py`, `diagnose()` (lines 63-207): an existing override for which `untracked_by_git` is false returns state `MISSING` with `override_present=True`, `override_locked=None` and a blocker saying git tracks the file or could not say; it is not read. A probe folder (`probe_dir`, line 159) for which it is false returns `EVIDENCE_MISSING` with `evidence_path=None`, `evidence_sha256=None` and a blocker saying git tracks the folder or could not say, before any evidence or `validation-report.yaml` is read. Its callers are `contract_status` in `src/superclaude/cli/reflect/commands.py` (lines 114 and 138): with `evidence_path=None`, `--validate` already skips validation, so that file needs no change. `declined_by_user` only reports presence and stays.

Write the tests first in `tests/pr_submit/test_contract_setup_diagnosis.py`. The tests there, in `tests/cli/reflect/test_contract_status_cli.py` and in `tests/pr_submit/test_gate_helper_differentials.py` (near lines 439-447 and 549-570) that expect a state past `MISSING` run `git init` in their temporary folder, as does the test near line 378 of the first file, which would otherwise pass without testing its subject (M1); no existing assertion changes.

Acceptance criteria:
- A tracked override gives `MISSING` with the new blocker; a tracked probe folder, and a tracked `validation-report.yaml` alone, give `EVIDENCE_MISSING` with `evidence_path` None, each with its blocker saying git tracks it or could not say. The tests are seen failing before the change (`./artifacts/t2-red.md`).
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
