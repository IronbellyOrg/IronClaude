ab05727ba1868cb063a23b8b712e8b10597a321e

## settled-by-file-kind
Defect form: a branch of `_settled_by` written for one kind also catches the `file` kind.
Search: grep -n 'ask.kind' src/superclaude/cli/asks/decision_ingest.py
Before:
884:    if ask.kind == "selection":
905:    if ask.kind != "marker":
926:    if ask.kind == "dispatch":
932:        if ask.kind == "marker":
Coupled: src/superclaude/cli/asks/decision_ingest.py:934-941 (the tool result loop).

## module-description
Defect form: the module description names a case the code treats differently.
Search: grep -n 'an error' src/superclaude/cli/sweep/asks.py
Before:
21:background notice, a timeout, an error), and then a ``Re: Question`` reply in a later ``check``
Coupled: src/superclaude/cli/sweep/asks.py:442-448.
