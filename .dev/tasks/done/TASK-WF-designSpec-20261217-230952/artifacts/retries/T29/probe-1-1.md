b6873ba9b8ca4f636b4ae334de21c7093f8c0956
Probe for the failing review r1-1 (review-1.md); written before the fix pass.

family gate-test-run-not-green
defect form: a gate output that records `make test` with a non-zero exit, with no evidence that the failures exist on the start commit
command: grep -n -F -e "make test exit" .dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/exit-codes.txt
before: gates/exit-codes.txt:5 (`make test exit=2`, 5 failures); no file shows the three remaining failures on the start commit
coupled sites: gates/test-summary.txt, gates/changed-files.md (the gate table), gates/test-rerun-of-the-five.txt

family paths-outside-allowed-list
defect form: a changed path that is not on the allowed list, with no recorded Ruling
command: grep -n -F -e "Ruling:" .dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/progress.md
before: progress.md:49 (the Ruling of Task 14 for tests/skills/test_issue_protocol.py); no Ruling line names the other four paths
coupled sites: gates/changed-files.md, artifacts/allowed-list-differences.md; the paths are tests/sweep/test_report.py (Task 20), tests/cli/test_install_hooks.py (Task 25), the release-testing catalogue template and docs/testing/release/G16-guard-hooks.md (Task 29)
note: a Ruling is the owner's to give (relayed by the coordinator); the fix pass cannot create one, so this family is expected to stay open at the re-review
