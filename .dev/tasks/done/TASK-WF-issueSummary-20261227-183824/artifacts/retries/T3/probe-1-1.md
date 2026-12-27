d87234b9308b9fdc058dda7ac7cd827da197a488
family allowed-list-claim: a sentence saying a file is outside an allowed list must name the right list
search: grep -n 'allowed' .dev/tasks/to-do/TASK-WF-issueSummary-20261227-183824/artifacts/pr-description.md
64:- `tests/unit/test_execution_engines.py` is outside the issue's allowed list: it holds the regression tests for the two modules that stay.
coupled sites: none
after: 64:- `tests/unit/test_execution_engines.py` is inside the issue's allowed paths (`tests/unit/**`) but not on the per-file list made when the issue was claimed: it holds the regression tests for the two modules that stay. 
