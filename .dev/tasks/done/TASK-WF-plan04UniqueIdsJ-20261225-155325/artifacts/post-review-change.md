# Changes made after this plan was archived

## In plain words

Background: This plan covers the first commit of pull request 1896 (sub-issue 1831) only. Its line 19 lists the files that may be edited and its line 20 says `src/superclaude/cli/eval/commands.py` is not edited. Three later commits on the same pull request fixed what its reviewers found and touched files outside that list. The plan and its ledger were left unchanged; this note is the record.
What each answer does: No answer needed.
Risks: A reader who trusts the plan alone would think `commands.py` and two test files were not touched by the pull request.

## Commits made after the plan

| Commit | Why | Files outside the plan's allowed list |
|---|---|---|
| `ab3cbc308` | The Augment review of the pull request found that a suite asked for by its name and refused for a repeated eval id was reported as not found. | `src/superclaude/cli/eval/commands.py`, `tests/cli/eval/test_describe.py` |
| `0b9838ec4` | The second review (a GLM 5.4 session) found that a suite file that is not UTF-8 ended in a traceback, that no test ran `eval run` on a repeated id, and that a test module text was stale. | `tests/cli/eval/test_describe.py`, `tests/cli/eval/test_eval_run.py` (`loader.py` and `test_suite_loader.py` are in the allowed list) |
| the commit that adds this note | The coordinator asked for this note and for a test of a not-UTF-8 file loaded by path. | `tests/cli/eval/test_describe.py` |

## Who allowed it

The first of these was made on the authority of the pull request review procedure, without a written plan. For the second review the coordinator lifted the plan's file limit for `loader.py` or `commands.py`, `tests/cli/eval/test_eval_run.py` and `tests/cli/eval/test_suite_loader.py` (a coordinator decision, not the owner's). `tests/cli/eval/test_describe.py` was not named in that message; it holds the tests of the lookup by name, which is where the not-UTF-8 case is checked.
