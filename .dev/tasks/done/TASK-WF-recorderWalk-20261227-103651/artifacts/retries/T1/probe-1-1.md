813adeb6040609a2f340d73becd1f7f36ea11f27

## unreadable-candidate-crash, stale-check-crash
Defect form: a damaged file raises an error nothing catches.
Command: grep -nE 'read_bytes|def _stale|sessions.replies|OSError' .dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py .dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py
Before: realcheck.py read_bytes without a catch; _stale reads records before replies.
Coupled sites: _writes_record handler in eligibility._judge.
after: hit lines eligibility.py:34 eligibility.py:42 eligibility.py:44 eligibility.py:55 eligibility.py:85 realcheck.py:44 realcheck.py:45 realcheck.py:139 
after: hit lines eligibility.py:85 eligibility.py:95 realcheck.py:45 
