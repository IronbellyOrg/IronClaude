---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part4Summary-20261227-214435
version: "1"
priority: Low
created_date: "2026-12-27"
---

# Issue 1777, Part 4: the five cross-script findings

Source: ./source.md
Goal: C-0857, C-0858 and C-0859 are fixed and the in-place writers of C-0856 replace files atomically, each with a test that fails without the change; C-0860 is recorded, not changed.

## Constraints

- One pull request for this part; no follow-up issues.
- Not a task (F7): after `/sc:implement` and the checks, commit the change, fill the `<commit>` slots, and open the pull request with `/sc:pr-submit --monitor 3` against `integration` with `--repo IronbellyOrg/IronClaude`.
- Do not weaken any guard or check. Do not edit an existing test to make a change pass, except to add cases, and to raise the frozen-file count in `test_allowed_files_eval.py` from 7 to 8 (F2).
- `issue_criteria.py`, `precedent_lookup.py` and `origin_repo.py` stay on the standard library only: they import no sibling script.
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Do not run the formatter on `eval_allowed_files.py`. Do not edit `refs/estimate.md`.
- Change no stop code, output key or command line of a script unless its task says so.
- Scripts named below are under `src/superclaude/skills/sc-issue-protocol/scripts/`.

## Phase 1: Writers and the constants block

## Task 1: Replace state files atomically

Add `atomic_file.py` with `write_text(path, text)`: the bytes are written to a new file inside a private temporary folder beside the target, an existing regular target's mode is kept, a new file or a symlinked target gets the mode the umask allows (the link's target is never read for its mode, F4), and `Path.replace` puts it in place. Three exceptions (F5, N1): a read-only regular file is not replaced but raises `PermissionError`, as a plain write does today; a target that, after following links, is not a regular file is written in place and never replaced; a path under `/dev` or `/proc` is written in place, whatever it links to (N1). Use it for the in-place writers: the input file and active-run pointer in `estimate_filter.py`, the output of `merge_related_issues.py`, the outputs of `build_shortlist.py` and `fetch_candidates.py`, `write_out` in `issue_prepare.py` and `write_json` in `eval_allowed_files.py`, whose `SKILL_FILES` gains `scripts/atomic_file.py` (F2). Add the script's row to the files table of `SKILL.md` (R1:N1). Each of these scripts finds its sibling as `jev_trial.py` does, by putting its own folder on `sys.path`. `build_shortlist.py` looks every flagged number up before it deletes the old group files. On a write error, `estimate_filter.py` deletes `input.md` only when this run wrote it (R2:F5). The atomic writers that already have their own mode rules (`issue_criteria.py`, `precedent_lookup.py`, `issue_allowed_files.py`, `estimate_lookup.py`, `orca_worktree.py`, `jev_trial.py`) are not changed (C-0856).

Acceptance criteria:
- A failed replace leaves the old file whole and no temporary file; an existing file keeps its mode and a new one follows the umask; a symlink to a regular file at the target is replaced, not written through, and the new file follows the umask (F4).
- Tested (F5): a read-only regular file is left as it was and raises `PermissionError`; a target that, after following links, is not a regular file is written in place and not replaced; so is `/proc/self/fd/<n>` of an open temporary file (N1).
- A flagged number with no record leaves the old group files in place. A failed input write on a second run with the same run id leaves the old `input.md` (R2:F5). These tests fail without the change.
- Every writer this task changes has a test that records the helper call, or fails it, and so fails without the change: the estimate input and active-run pointer, the merge output, the shortlist and group files, the index files and `candidates.json`, `write_out` and `write_json` (F2).
- Each changed script still runs as a file and loads from a test by path: `uv run pytest tests/skills -q -k "shortlist or fetch_candidates or merge_related or estimate_filter or issue_prepare or allowed_files or jev"` passes.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py:520

## Task 2: Find the constants block in one place

In `estimate_lookup.py` add one function that pairs fence lines as `_fenced_blocks` does (indented fences included) and returns the positions of the blocks whose body parses as a JSON object holding the key `estimate_constants`. `read_registry_path`, `_constants_span` (and through it `definitions_hash` and `load_constants`) and `estimate_filter.registry_from_constants` use it; each still requires exactly one block. Only `read_registry_path`, `registry_from_constants` and `load_constants` require an object value; the hash does not (F1, C-0859). The package table builder keeps its own rule for the hash; say so in the docstring of `definitions_hash`.

Acceptance criteria:
- With a second fenced example that only mentions the word, `apply`, `classify` and the filter all find the same block; the test fails without the change.
- With two real blocks, or none, each caller answers as before.
- The definitions hash of the shipped `refs/estimate.md` is unchanged, and `uv run pytest tests/skills -q -k issue_estimate` passes.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:810

## Phase 2: Arguments, timeouts and the pull request

## Task 3: Check the repository argument with one pattern

Use the pattern `_REPO` of `issue_prepare.py`, matched with `fullmatch`, in `issue_criteria.py` (`extract --repo`), `estimate_lookup.py` (`classify` and `apply`), `fetch_candidates.py`, `find_related_comment.py`, `precedent_lookup.py`, `clickup_claim.py` and `repo_name` in `orca_worktree.py`. Each refuses a bad value the way that script already refuses a bad argument, before any process is started. `origin_repo.py` is not changed (C-0857). The pattern is stricter than GitHub: it refuses a repository name that starts with `.`, `_` or `-` or is over 100 characters, and an owner that starts with `-`, holds `_` or `.`, or is over 39 characters, as `issue_prepare.py` already does in the claim (R2:F4).

Acceptance criteria:
- `HOST/owner/repo`, `../..` and `owner/..` are refused by each of the eight scripts and start no process; `IronbellyOrg/IronClaude` passes. A test fails without the change.
- A test reads the eight scripts and fails when one holds a different pattern.
- `uv run pytest tests/skills tests/estimate -q -k "clickup or orca or precedent or find_comment or estimate or issue_criteria or fetch_candidates"` passes (R2:F7, F8).
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:119

## Task 4: Give every git and gh start a timeout

Add a timeout to `issue_criteria._fetch_body`, `origin_repo.read_origin`, `jev_trial.store_dir` and both processes of `eval_allowed_files.extract_checkout`. An expiry is the same failure as a non-zero exit: `CriteriaError`, `ClaimError` `E-NO-ORIGIN`, `EvalRefusal` `extract-failed`. `store_dir` only gets the timeout: an expiry or a missing `git` is raised, not turned into no folder, so `_start` prints `skipped`, `_report` prints `report failed` and exits 1, and `_arm` prints `refused` and exits 1; a non-zero `git` exit still gives no folder (F1). `extract_checkout` leaves no process running and no partial folder (C-0858).

Acceptance criteria:
- Each of the three besides `store_dir` answers a hanging or expired call with its own failure and no traceback; `report` exits 1 with a hanging fake `git` and with no `git` (F1). The hanging-call tests fail without the change.
- `uv run pytest tests/skills -q -k "issue_criteria or repo_resolution or jev or allowed_files"` passes.
- `extract_checkout` with a hanging fake `git` ends with `extract-failed`, the fake process is killed and no partial folder is left (F6).
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py:159

## Task 5: Write the pull request text and run the checks

Depends on: Task 4

Write `./artifacts/pr-body.md`: an `## In plain words` section; one line for each of C-0856 to C-0860; C-0856 says which writers changed and that the already atomic ones keep their own rules; C-0857 names the refused cases listed in Task 3, with a `.github` repository as the realistic one (R2:F4); C-0860 says it is not a defect (F3): `jev_trial.py:1013-1014` prints `jev trial: off` where the trial is not set up; `eval_allowed_files.py` must stay beside `issue_allowed_files.py`, which it imports (`eval_allowed_files.py:96`) and is frozen with, and its tests depend on it; the eval's recorded freeze hashes already did not match and this change adds more differences (F3, R1:N2); a measure by `.dev/issues/1104/research/run.py` already refused after part 2 changed `build_shortlist.py`, and this change adds differences (F8): it records hashes of three changed scripts, and its file list lacks `atomic_file.py` (R2:F6); and the line `Refs IronbellyOrg/IronClaude#1777`. Each of the C-0856 to C-0859 lines carries a `<commit>` slot, replaced with the commit id before the pull request is opened (F3).

Acceptance criteria:
- The file has five finding lines, one `Refs` line and no `Fixes`.
- `uv run pytest tests/skills -q -k issue`, `make lint` and `make sync-dev && make verify-sync` pass.
- Only files under `src/superclaude/skills/sc-issue-protocol/`, `tests/skills/` and `.dev/tasks/` are changed.
