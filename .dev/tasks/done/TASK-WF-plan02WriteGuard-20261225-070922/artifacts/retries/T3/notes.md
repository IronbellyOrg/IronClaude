597be371d1dbaa34b5d9f4d628a1460d5c5fe73d
A1 r1-1 F1.1 note src/superclaude/cli/eval/artifact_layout.py:101 ac=scope n,n,n,n The old pattern accepted a dot name followed by one newline (".\n", "..\n") because `$` matches before a final newline; the new lookahead refuses those two as well. Only stricter; the match-with-`$` behaviour is outside this plan.
