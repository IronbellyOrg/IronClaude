20816d27dc7b7e8f89a35c889ac78bc21a94b973
family=full-suite-not-green
form: a full-suite record under artifacts/ with a failed count above zero is offered as the passing run
search: grep -n -E -e ' [1-9][0-9]* failed|test exit=[1-9]' .dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/t12-full-test-summary.log
before: lines 19 and 21
coupled: artifacts/t12-full-run.md, artifacts/raw-records.md
