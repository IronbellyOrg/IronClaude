5d5e0c4444f5e3430634ef3a8cf349f9fb3d41ba

## fence-strip
- defect form: code is removed from a closing text with one regular expression that misreads backtick runs and fences
- search: grep -n -F "```" .dev/eval-workspaces/exp-autonomy-suite/judge.py
- before: judge.py:140, judge.py:141
- coupled: question_plain and question_request both read the text through _tail

## report-readable
- defect form: an empty mapping is treated as no report
- search: grep -n -F "step.report" .dev/eval-workspaces/exp-autonomy-suite/judge.py
- before: judge.py:109, judge.py:110, judge.py:160, judge.py:174
- coupled: _report at judge.py:55-61
