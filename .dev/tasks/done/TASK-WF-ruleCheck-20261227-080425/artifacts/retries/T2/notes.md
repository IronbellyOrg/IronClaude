8a3280b2e81ef221d242a59039cfc2822f5d6f91
A1 r1-1 F1.2 minor .dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py:40 ac=scope n,n,n,n A session with no running total is not-checked even when one of its files would be refused.
A1 r1-1 F1.3 minor .dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py:47 ac=scope n,n,n,n A missing or unreadable session file raises OSError and stops the command; it cannot give a false pass.
A1 r1-1 F1.4 minor .dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py:48 ac=scope n,n,n,n Conflicting copies of one reply are refused with both file names but no line.
A2 r2-1 F2.1 minor .dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py:44 ac=scope n,n,n,n Same as F1.3 (unreadable file stops the command).
A2 r2-1 F2.2 minor .dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:130 ac=scope n,n,n,n Same as F1.4 (no line number for a clash between two files); stated in the rule record.
