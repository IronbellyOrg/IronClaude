ab05727ba1868cb063a23b8b712e8b10597a321e

## module-description
Defect form: a description states what answers or settles an ask differently from the code.
Search: grep -n -e 'Re: Question' -e 'answers' src/superclaude/cli/sweep/asks.py
Before:
21:(a send receipt, a background notice, a timeout). A question that is out is also answered by a
22:``Re: Question`` reply in a later ordinary ``check`` result, once, and only if it was already
405:    """``{tool use id of a Bash ask: uuid of the record that answered it}``.
408:    The ask's own result answers it, unless it reports a failure or only says the question is
Coupled: src/superclaude/cli/sweep/asks.py:18-25 (module description), :405-413 (function description).
