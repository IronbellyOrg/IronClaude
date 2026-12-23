ab05727ba1868cb063a23b8b712e8b10597a321e

## module-description
Defect form: a description states what answers or settles an ask differently from the code.
Search: grep -n -e 'still out' -e 'settled_by``' src/superclaude/cli/sweep/asks.py src/superclaude/cli/asks/decision_ingest.py
Before:
src/superclaude/cli/sweep/asks.py:408:    The ask's own result answers it, unless that only says the question is still out. A reply in
src/superclaude/cli/asks/decision_ingest.py:754:    ``settled_by`` is the ``uuid`` of the person-looking reply that ended a marker ask, or of the
Coupled: src/superclaude/cli/asks/decision_ingest.py:754-755 states the same rule for a Dispatch ask.
