Issue 1671, part 10, change 4 (the last change of deliverable 10): the label sheet and the list of files over 1,000 lines. Experiment folder `.dev/eval-workspaces/exp-find-then-disprove/` (F). `F/SPEC.md` wins over `F/DESIGN.md`. The size report already shipped with the pilot (pull request 2062).

1. Label sheet (SPEC.md FR-33, FR-34, FR-36, section 5.1 `E`, deliverable 10, deliverable 12, section 4 label record). A command with no model call:
   - From a study's saved repeat rows, private finding texts and the case list, make the sheet of findings that need a label: each finding that passes the program test for a catch on a planted case (both arms and B-today), every blocking finding on every clean case from both arms (question "Is this a real defect that should block this change?"), and each dismissed security or data-loss finding counted by `E`. Use the existing functions of `F/ftd/catch.py`; do not restate the rules.
   - Each entry holds the claim, place and proposed fix, the case's saved task text and diff, and for a catch or dismissed-security question the frozen wrong result. It holds no arm, safety tag, disprove outcome or raw reply. One format for all arms, shuffled order that is the same on every run. Findings with the same claim text and place get one entry. An entry without the diff, or a catch entry without the wrong result, is refused.
   - Turn the reader's answers ("yes", "no", "unsure", with who or what answered and the date) back into `ftd-label/1` records that `score_study.py` accepts unchanged. A missing or unknown answer is refused.
2. Files over 1,000 lines (SPEC.md NFR-04, deliverable 12): a command that lists the study's generated files over 1,000 lines with their sha256, so they are kept out of git.

Constraints: only files under F and `.dev/tasks/` change; fewer than 1,500 counted changed lines (without `.dev/tasks/`), keep it small; tests first with the red run saved; no model call and no network; no model name in code, tests or documents; `F/tests/test_score_purity.py` and `F/tests/test_arm_a_purity.py` pass unchanged; the scorer's inputs stay as they are. The full test suite is left to the hosted checks.

## Revision 1

- Replaces package: TASK-WF-part10C4Labels-20261228-000429 (archived under .dev/tasks/archive/TASK-WF-part10C4Labels-20261228-000429/)
- Review report: .dev/reflect/coordinator-part10C4Labels-20261228000700/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part10C4Labels-20261228-000737 (archived under .dev/tasks/archive/TASK-WF-part10C4Labels-20261228-000737/)
- Review report: .dev/reflect/rereview-part10C4Labels-20261228001100/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
