# Part 07 of issue 1672: remove the fix and rerun its tests (check 1, the core)

Source: `.dev/issues/1672/parts/07-remove-fix-core.md`; design: `.dev/brainstorms/20261227-031354-issue-1672-proof-checks/merged-requirements.md` section 3.3 (FR-10 to FR-18), design-spec.md sections 2 and 4.

## Deliverable

New module `.dev/eval-workspaces/exp-proof-checks/fix_removed/check.py` with `run(case, box) -> dict` (one result row, same shape as the other checks' `run`), its rule file `rules/fix_removed.json` (the design's values), and `tests/test_fix_removed.py`. A case id is a merge commit; "before" is its first parent.

## Requirements

1. The copy is a local `git clone` of the source repository into the box, checked out at the case commit, with every remote removed. The source repository is only read.
2. Every file the change modified, deleted or added outside `tests/`, `.dev/` and `*.md` is put back to its first-parent state (added files are deleted). Renames count as one delete and one add.
3. Tests that run: the test functions the change added or edited in `tests/**/test_*.py`, found with the existing `testdiff.changed_tests`. If anything else in that file changed, the whole file runs. No changed test function: left out.
4. Tests run with the current Python environment, `PYTHONPATH` set to the copy's `src`, `UV_OFFLINE=1`, a temporary `HOME`, and an environment built from a short allow list so no token or credential variable reaches the old code. A probe first prints where `superclaude` is imported from; outside the copy means state `broken`.
5. One run with the fix, then two without it. Results are read from pytest's JUnit XML report.
6. Outcomes, over the tests that passed with the fix:
   - `proved`: one of them fails in its own body in both runs without the fix, not for a missing name.
   - `inconclusive`: none is proved, and some show only missing-name failures (`ImportError`, `ModuleNotFoundError`, `AttributeError`, `NameError`, `TypeError` with "unexpected keyword argument"), setup or import errors, do not appear, or differ between the two runs.
   - `not_proved`: none fails without the fix in either run. It carries one flag.
7. Left out (state `left_out`, with a reason): no changed test function, no selected test passes with the fix (all fail or all skipped), or a test run exceeds the rule's limit.

## Tests written first (must fail before the code exists)

A made-up repository: a real test gives `proved`; an always-passing test on the same fix gives `not_proved`; a missing name gives `inconclusive`; an import from outside the copy gives `broken`; all skipped is left out; the clone has no remote; every changed file outside `tests/`, `.dev/` and `.md` is restored. Plus: no token variable reaches the test run.

## Narrowed readings for the coordinator

- "The tests fail with the fix" (FR-16) is read per test: a test that fails or skips with the fix is ignored; the case is left out only when none passes.
- A probe that fails gives state `broken` (the part's test list), not `left_out`.
- A `TypeError` counts as a missing name only for "unexpected keyword argument".
- The temporary `HOME` and environment allow list are not a sandbox: old test code still runs on this machine as this user.

## Not in this part

Case list, screening, plants, the unrelated-failure control, the `text_only` label and the pilot (part 08); freeze, readers and the run (part 09). No change to any file under a freeze (`proof.py`, `common.py`, `testdiff.py`, `readers.py`, `score.py`, `items.py`, `live.py`, `prompts/`, `rules/shared.json`, the two check folders and their rule files). No paid model call.

## Constraints

- Change only under `.dev/eval-workspaces/exp-proof-checks/` and the task folder.
- Line budget: at most 500 hand-written lines.
- Run this folder's tests and lint locally; the full suite runs on the pull request.

## Found by the review of the first plan (required)

- Run pytest once per selected test file, passing the file path only, and filter the results to the selected tests afterwards. A file that cannot load without the fix, or a name pytest does not collect, must not hide the results of other files.
- Match a selected test to the JUnit XML by dotted module path plus class names, with the parameter part of the name removed; each parameter variant counts as its own test. Merge duplicate entries so that a body failure is kept. A missing-name failure is one whose message starts with the error's name and a colon.
- The runs without the fix use a second, fresh clone in which the fix is removed before any code runs, with `PYTHONDONTWRITEBYTECODE=1`. Restore with `git checkout` and delete with `git rm`. Each run writes its own result file.
- A flag's `where` is a git path that covers the change (`src`), so that a diff of it is not empty.
- Also: the rule file holds `case_seconds_below` (required by `proof.py run`), high enough that no case is timed twice; a run that writes no result file is `broken`; a test file is selected when a test changed or anything else in it changed, and then the changed tests or the whole file count; read the changed-file list with `-z`; send pytest output to a file.
- Stated limits, written in the module's opening comment: the temporary `HOME` and environment list are not a sandbox, and a test that starts Python with its own environment can import today's installed code.

Not in this part either: the reader question for `fix_removed` that `items.py` needs (part 09 adds it from the check module, which is not under a freeze until then).

## Revision 1

- Replaces package: TASK-WF-removeFixCore-20261227-192709 (archived under .dev/tasks/archive/TASK-WF-removeFixCore-20261227-192709/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/reflect/pre-removeFixCore-r2/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-removeFixCore-20261227-193057 (archived under .dev/tasks/archive/TASK-WF-removeFixCore-20261227-193057/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/reflect/pre-removeFixCore-r4/coordinator.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
