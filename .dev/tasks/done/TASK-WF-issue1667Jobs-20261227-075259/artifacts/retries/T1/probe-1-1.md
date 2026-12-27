d95f7e04e8feca30c8063ba3b91d121f9865276a

## lend-exit-ignored, missing-pass-evidence
- defect form: a failed command inside a check is not noticed; a test file named by a criterion has no saved passing run
- search: grep -n -F "self.run(" .dev/eval-workspaces/exp-autonomy-suite/jobs/common.py
- before: common.py:34
- coupled: every hidden check that lends a book
