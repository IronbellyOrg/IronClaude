3ffcb3698b69141c7cd2720ab142647a54cc9272
family cite-range: a cited line range cuts off the thing it names
command: grep -n -E -e 'lines [0-9]+-[0-9]+' -- docs/reference/review-panel-callers.md
before:
11: Click group (`review_group`, lines 14-16
11:rts each name in the tuple at lines 19-31
11: and registers its `command` (lines 32-38
14:ISE or ESCALATE (`_decision`, lines 93-96
25:ew-loop prompts (hard gate)" (lines 266-268
28:E)" (line 81). The call is at lines 83-84
28: is no `sc:spec-panel` skill (lines 83-84
54:ISE or ESCALATE (`_decision`, lines 93-96
55:`is_fixed_when` (first entry, lines 4-18
56:dgerv1.py` (module docstring, lines 1-40
57:LL.md`, section "The ledger" (lines 36-46
63:col/refs/runtime-surface.md`, lines 106-108
coupled sites: only the ledgerv1.py range is wrong (docstring ends at line 59)
