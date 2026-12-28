# Coordinator review of TASK-WF-part8Source-20261228-194508: neutral summary

Verdict: FAIL. finding_counts: blocking 1, label_high 0, medium 3, note 6. Full report:
Coordinator checkout, `.dev/reflect/o1-1774-p8-20261228T194842Z/REPORT.md`.

## B1 Blocking (Safety)

A folder holding an incomplete `.git` entry is not treated by git as a plain folder of the parent checkout: git may
read settings from the folder itself. Correction in Task 1: run git as
`git -c safe.bareRepository=explicit -c core.fsmonitor=false -C <root> ls-files -z`, and add tests for an empty and
a half-made `.git` folder that use a harmless marker (the marker must not be written and the answer is false).
git older than 2.38 ignores the first setting.

## M1 Medium

Five existing tests would pass without testing their subject. Task 1 and Task 2 must name them as also running
`git init`, with no assertion change: `tests/pr_submit/test_detection_contract.py` near lines 123, 138 and 179;
`tests/pr_submit/test_contract_setup_pr_submit_integration.py` near line 140;
`tests/pr_submit/test_contract_setup_diagnosis.py` near line 378.

## M2 Medium

`src/superclaude/pr_submit/__init__.py` near line 15 says the package's modules contain no version-control calls.
Task 1 states the one exception there.

## M3 Medium

The lock writer does not check the probe folder, and no command calls it. A line in the plan's Constraints records
this as a known note for the pull request text.
