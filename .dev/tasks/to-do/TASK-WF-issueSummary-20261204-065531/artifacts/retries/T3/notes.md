0e985408a78e15f457ce93181ea38cd2c262608b
A1 r1-1 F1.1 minor src/superclaude/cli/contract.py:150 ac=scope n,n,n,n a receipt whose source_path holds a NUL byte makes open() raise ValueError, so --check exits non-zero with a traceback instead of a fixed-word reason; only a hand-edited receipt triggers it
A1 r1-1 F1.2 note src/superclaude/cli/contract.py:143 ac=scope n,n,n,n the copy-is-missing reason at line 143 repeats the one at line 99; it can only fire if the copy vanishes between two reads
