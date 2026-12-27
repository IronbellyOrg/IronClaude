---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part05Request-20261227-145819
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Freeze, verify and the launch marker (issue 1671, part 05)

Source: ./source.md
Goal: commands fix every input of a study with one sha256 per file and one root hash, name the first file that differs, refuse a second freeze or an unmarked start, and list all markers.

## Constraints

- F is `.dev/eval-workspaces/exp-find-then-disprove/`. Only files under F and `.dev/tasks/` change. Nothing under `.claude/` or `.dev/issues/` is staged.
- Fewer than 1,500 counted changed lines, without `.dev/tasks/`. If the count reaches 1,500, stop and tell the coordinator before anything is published.
- Each task writes its tests first and saves the failing run under `./artifacts/` before it writes the code.
- No model call, no network, no model name in code, tests or documents. No change under `src/`.
- `F/SPEC.md` wins over `F/DESIGN.md`. Of the existing modules under `F/ftd/`, only `ftd/score.py` changes, to use the shared marker reading. No count is computed in two places.
- Nothing this work writes replaces a marker file: a marker is created once and never edited or deleted.
- Tests use made-up folders and a made-up git repository under the temporary folder. They never freeze the real experiment folder.
- No follow-up issue is created. No full test run on this machine: the hosted checks are the full gate (coordinator message msg_ecaebc9d578e). The plan makes no commit, push or pull request.

Plan decisions, each for the coordinator to approve. SPEC.md, DESIGN.md and the part's text leave these open.

- P1, frozen files of F: `plan/analysis-plan.md`, `plan/pass-rule.json`, `plan/arms.json`, `cases/case-list.jsonl`, every file under `cases/scored/` and `prompts/`, `wordlist.txt`, every `ftd/**/*.py` and every `*.py` file directly in F. Pilot cases are left out, as FR-22 names the scored cases. The first five named files and at least one file under `cases/scored/` and `prompts/` must exist, else the freeze is refused.
- P2, frozen files outside F: the file of every `superclaude` module that a frozen Python file of F imports by name (with the `__init__.py` of its packages), plus a fixed list: `runner_supervisor.py`, `runner_env.py`, `evidence.py` and `proxy.py` of `src/superclaude/cli/review/decide/eval/`, `src/superclaude/cli/pipeline/process.py`, and the packaged proxy script with its `models.py` and `ccsession-models.json` in `src/superclaude/skills/ccsession-tag/`. Imports of those imports are not followed, as FR-22 says "imports directly". An import that resolves to no file is refused. The runner of part 10 adds its own imports without a change here.
- P3, root hash: sha256 over one line per file, `<repository-relative path> NUL <sha256> newline`, sorted by path. The study name is not part of it, so the same files give the same root hash.
- P4, freeze file: `plan/freeze.json`, a JSON object with `format`, `study`, `root_hash` and `files` (path to sha256), sorted keys, replaced in one step. A study name is letters, digits, dot, dash and underscore, starting with a letter or digit.
- P5, verify: every byte is read again at each call. The first difference in path order is named: a changed or missing file, or a new file inside the frozen set. A freeze file whose `root_hash` does not follow from its `files` is refused.
- P6, freeze refusals (FR-23): a marker `markers/<study>.json` exists; any file or link exists under `private/<study>/`; `results/<study>/rows.jsonl` exists and holds a row marked scored or cannot be read; a frozen path is a symbolic link or leaves the repository.
- P7, marker: the freeze command writes `plan/freeze.json` first, then creates `markers/<study>.json` with `study` and `root_hash`, and refuses to replace one.
- P8, start check (FR-37, FR-24): refused unless the freeze file is for the named study, the marker exists with the same study and root hash, both the marker and the freeze file are tracked with the same bytes in the last commit (`HEAD`), and verify passes.
- P9, marker listing: every `markers/*.json`, sorted by file name; the outcome is the last line of `results/<study>/result.md` when it is `PASS` or `FAIL`, else `no result` (part 04, decision P2). The scorer and the listing use one function.
- P10, commands: `freeze_study.py` with `freeze --study`, `verify`, `check-start --study` and `markers`. Exit 0: done or passed. 1: refused or a file differs. 2: wrong usage, unreadable input or any other error.
- P11: check records are not written here. The runner (part 10) calls verify and writes them.

## Phase 1: Fingerprints

## Task 1: Hash the frozen set and verify it

Create `F/ftd/freeze.py` with the frozen set (P1, P2), the root hash (P3), writing and reading the freeze file (P4) and verify (P5). Every function takes the repository folder and the experiment folder, so a test runs on made-up folders. Create `F/tests/test_freeze.py` with a made-up repository tree.

Acceptance criteria:
- Freeze and then verify pass on a made-up file set; computing twice gives the same root hash, also for another study name.
- One changed byte in a case, a prompt, the plan, a scorer file and an imported `src/superclaude/` file is each named by verify; a missing and a new file are named too.
- A file changed and restored before verify passes; a file that differs from its frozen hash is refused although the loaded module did not change.
- The set holds the direct imports and the fixed list of P2 and not an import of an import; an unresolved `superclaude` import and a missing required file of P1 are refused.
- An edited `root_hash` in the freeze file is refused.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing and passing runs.

## Phase 2: Marker and start

## Task 2: Refuse a second freeze and an unmarked start

Depends on: Task 1

In `F/ftd/freeze.py` add the freeze refusals (P6), the marker (P7) and the start check (P8), with tests in `F/tests/test_freeze.py` that use a made-up git repository.

Acceptance criteria:
- A freeze is refused when only a marker exists for the study, when only a file under `private/<study>/` exists, and when only a scored row exists; unscored rows do not refuse it; a second study name is accepted.
- A refused freeze changes no file; an existing marker is never replaced.
- A start is refused with no marker, with a marker whose root hash or study differs, with a marker or freeze file that is not committed or differs from `HEAD`, and when verify fails; it passes after both files are committed.
- A frozen path that is a symbolic link is refused.
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md` hold the failing and passing runs.

## Task 3: Share the marker listing with the scorer

Depends on: Task 2

Move the marker reading of `F/ftd/score.py` (`_object`, `_name`, `_marker`, used only in that file) into `F/ftd/freeze.py` under public names, add the listing (P9), and have `ftd/score.py` use them. Update the allowed imports of the command in `F/tests/test_score_purity.py`.

Acceptance criteria:
- The listing shows two made-up earlier studies with their outcomes, one `PASS` or `FAIL` and one `no result`, in file-name order.
- Every existing test of `F/tests/test_score.py` passes unchanged: the same inputs give exit 2 and the same result text.
- `ftd/score.py` holds no second reading of a marker.
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` hold the failing and passing runs.

## Phase 3: Command and records

## Task 4: Add the command, describe it and record the checks

Depends on: Task 3

Create `F/freeze_study.py` in the form of `F/score_study.py`, with its arguments and exit codes (P10) handled by a `main` in `F/ftd/freeze.py`. Add to `F/README.md` one line per new file and the command lines, and to `F/LEFT-OUT-RULES.md` a section with P1 to P11 and the known limits (Python and third-party packages, imports of imports, dynamic imports and the served model are not frozen). Add the new files to the model-name test. Save, each with `superclaude evidence capture --kind command`: `uv run pytest F -q`, `make lint`, `make verify-sync`, `uv run ruff check F`. A failure is recorded and reported. `make test` is not run: quote the coordinator's message.

Acceptance criteria:
- Each command of P10 is run by a test through `main`, with exit 0, 1 and 2 each seen, and a refused or failed command writes no file.
- Each statement about the code in the new `LEFT-OUT-RULES.md` section is checked by running the code on made-up folders, clause by clause; the check script is saved under `./artifacts/` and `./artifacts/t4-doc-checks.md` holds its run.
- `./artifacts/t4-all-tests.md`, `./artifacts/t4-lint.md`, `./artifacts/t4-verify-sync.md`, `./artifacts/t4-ruff.md` and `./artifacts/t4-make-test.md` hold the runs or the quoted message.
- `./artifacts/t4-counts.md` holds added, deleted and total counted lines (below 1,500) and the scope check.
- `./artifacts/t4-red.md` is the saved failing run of the changed test files.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-find-then-disprove/DESIGN.md:89
