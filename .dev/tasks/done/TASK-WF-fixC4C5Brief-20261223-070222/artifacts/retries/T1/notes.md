ab05727ba1868cb063a23b8b712e8b10597a321e
A3 r3-1 F3.2 minor tests/sweep/test_asks.py:557 ac=T1.AC1 n,n,n,n The two-questions test and the ledger test do not first assert that the question is still listed; both fail on the old code.
A1 r1-2 F1.1 minor src/superclaude/cli/sweep/asks.py:459 ac=scope n,n,n,n An ask result flagged as an error that also holds a send receipt is still treated as waiting.
A2 r2-3 F2.1 minor src/superclaude/cli/sweep/asks.py:465 ac=T1.AC1 n,n,n,n A check result marked as an error answers nothing; the description does not say so and no test covers it.
A3 r3-3 F3.1 minor src/superclaude/cli/sweep/asks.py:465 ac=scope n,n,n,n A check result marked as an error never settles a question, even if it holds a reply.
superseded A2 r2-1 F2.1 note src/superclaude/cli/asks/decision_ingest.py:754 ac=T1.AC5 n,y,n,n The settled_by description was stale, corrected in the final tree.
