---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part3Summary-20261227-195604
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1777, Part 3: the thirteen robustness findings

Source: ./source.md
Goal: C-0802 to C-0805, C-0807 to C-0810, C-0812, C-0814 and C-0816 to C-0818 are fixed, each with a test that fails without the fix.

## Constraints

- One pull request for this part; no follow-up issues. Part 4 is not touched.
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Do not run the formatter on `eval_allowed_files.py`; `pyproject.toml` freezes its formatting.
- Do not edit `refs/estimate.md`: the shipped estimate table holds a hash of its text.
- Change no stop code, output key or command line of a script unless its task says so.
- Scripts named below are under `src/superclaude/skills/sc-issue-protocol/scripts/`.

## Phase 1: Estimate and eval scripts

## Task 1: Replace estimate files safely and tighten the project copy of the estimator

In `estimate_lookup.py`: `_finish` (line 1639), `write_record` (line 1714) and the restore in `apply_estimate` (line 1801) write through one helper that uses `tempfile.mkstemp` in the target folder, the built-in `open` on the file number it returns, and `Path.replace`; `Path.chmod` keeps the mode of an existing target and gives a new file 0644 (C-0802). Add `tempfile`, and no other module, to the allowed imports in `tests/skills/test_issue_estimate_apply.py` and `tests/skills/test_issue_estimate_lookup.py` (F2). In `preflight` (line 1864), accept the in-checkout copy of the agent as a match only when the `origin` address in the `--root` checkout's repository settings file names `IronbellyOrg/IronClaude` on GitHub (letter case ignored); read it with `pathlib` and `re`, not `origin_repo` (a worktree's `.git` file names its folder, and `commondir` there names the shared one) (F2) (C-0803). Leave the split path in `preflight` as it is: tests fail on the joined path (`tests/skills/test_issue_estimate_apply.py:1914`, `tests/skills/test_issue_estimate_lookup.py:958`, `tests/skills/test_issue_protocol.py:1315`), so that part of C-0803 is not changed, and its pull request line says so (F1).

Acceptance criteria:
- A symlink planted at the old scratch names is not written through, no scratch file is left, and a `0640` summary stays `0640`; tests in `tests/skills/test_issue_estimate_apply.py` fail without the fix.
- In a repository with another or no origin, a project copy that equals only the in-checkout file is skipped with the existing cause; in this project's checkout it runs as before. The refusal test in `tests/skills/test_issue_estimate_preflight.py` fails without the fix, and the existing tests there give the temporary repository this project's origin.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1864
- `uv run pytest tests/skills -q -k issue_estimate` passes.

## Task 2: Choose the eval model from current results and check that the proxy is ours

In `eval_allowed_files.py`: `cmd_select` (line 624) builds the report content the same way `cmd_report` (line 596) does and refuses with `EvalRefusal` `results-stale` when `results.json` holds something else (C-0804). `start_call_proxy` (line 867) returns only when, after the connect, the proxy process is still running and its stderr file holds `listening on http://127.0.0.1:<port>` (C-0805). `call_model` decodes with `encoding="utf-8", errors="replace"` (C-0812).

Acceptance criteria:
- A row added to `calls.jsonl` or a hand-edited `results.json` makes `select` refuse; a fresh report is selected from as before.
- Another listener on the port with a proxy that has not printed its line gives `proxy-not-ready`.
- A reply holding a byte that is not UTF-8 is returned, not raised. These tests in `tests/skills/test_allowed_files_eval.py` fail without the fix.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:867
- `uv run pytest tests/skills/test_allowed_files_eval.py -q` passes.

## Phase 2: Criteria, precedent and preparation

## Task 3: Keep the summary readable and the lookups from crashing

In `issue_criteria.py`: `_atomic_write` copies the mode of an existing target (C-0807), and `append` raises `CriteriaError` with `EXIT_INTEGRITY`, writing nothing, when `find_blocks` does not find the block in the result (C-0808). In `precedent_lookup.py`: `_atomic_write` copies the mode too (C-0807); `derive_entry` treats a `repository` that is not an object as no match and reports an entry that fails `validate_entry` as `bad_entry`, listed beside the other words (C-0817); `revert_program` and `revert_search` compare the body start without letter case (C-0818).

Acceptance criteria:
- A `0644` summary stays `0644` after each writer.
- `append` on a document with an unclosed code fence exits 3 with the file unchanged, with and without a handed-off record.
- `"repository": null` gives a word and exit 0; an invalid derived entry gives `bad_entry`; `Reverts owner/repo#3` in another letter case is found and `#34` still does not match `#3`.
- Tests in `tests/skills/test_issue_criteria.py` and the precedent tests fail without the fix.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1075
- `uv run pytest tests/skills -q -k "issue_criteria or precedent"` passes.

## Task 4: Match the repository without letter case and keep a failed read apart

In `issue_prepare.py`: the watcher config and the `projects` entry of the defaults file match `repo` with `casefold()` (C-0809). When `read_org_fields` or `read_field_values` returns None, the field items are reported as `lookup failed`, nothing is posted, and the priority check says the field was not checked, as it does for the Project (C-0810) (F4).

Acceptance criteria:
- A config or defaults entry written in another letter case is found and `project_mismatch` still fires.
- A failed read of the field list or of the issue's values (F4) posts nothing and never prints `field unset` or `mismatch (field)`. Both tests in `tests/skills/test_issue_prepare.py` fail without the fix.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:528
- `uv run pytest tests/skills/test_issue_prepare.py -q` passes.

## Phase 3: Runners, launch report and checks

## Task 5: Decode every runner safely and correct the launch report

Pass `encoding="utf-8", errors="replace"` in the text runners of `find_related_comment.py`, `issue_criteria.py`, `jev_trial.py`, `orca_worktree.py` and `origin_repo.py` (C-0812). In `orca_worktree.py`: build the `L2 pre-push: owned` line from `L2_VERSION_LINE` and the same branch list the self-test uses, and correct the `version-1` docstring (C-0814); `cmd_enforce` runs `issue_branch` for `--level full-submit` and refuses with `W-LAUNCH-FAILED` when it raises, and the module text lists `enforce` and the `prompt` options `--stage`, `--round` and `--prior-pr` (C-0816). The coordinator step H6 in `src/superclaude/core/WORKER-CONTRACT.md` calls `enforce` with the handoff level on the issue worktree and keeps working.

Acceptance criteria:
- A command writing a byte that is not UTF-8 gives a result object, not a traceback.
- The launch report names version 6 and main, master, integration and staging.
- `enforce --level full-submit` on a worktree whose branch is not the issue's fails; on the issue branch it answers as before. These tests fail without the fix.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2163
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_l2_install.py tests/skills/test_issue_handoff_agreement.py -q` passes.

## Task 6: Write the pull request text and run the checks

Depends on: Task 5

Write `./artifacts/pr-body.md`: an `## In plain words` section, one line per finding of this part (with the slot `<commit>`), one line saying part 4 stays open inside this issue, one line saying that editing `eval_allowed_files.py` changes a hash frozen by the finished eval of issue 1616, so `verify --stage inputs` and `select` on that eval's folder now refuse (F3), and the line `Refs IronbellyOrg/IronClaude#1777`.

Acceptance criteria:
- The file has thirteen finding lines, one `Refs` line and no `Fixes`.
- `uv run pytest tests/skills -q -k issue`, `make lint` and `make sync-dev && make verify-sync` pass.
- Only files under `src/superclaude/skills/sc-issue-protocol/`, `tests/skills/`, `tests/hooks/` and `.dev/tasks/` are changed.
