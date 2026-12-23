22b99aaebc3100cfa06e1525e4ea336116114349
A1 r1-1 F2.2 minor tests/test_progress.py:328-342 ac=T2.AC5 n,n,n,n The pin test uses set membership, so swapping two patterns in LEDGER_PATTERN_TEXTS passes although the unpack names would be wrong; it matches the AC wording.
A1 r1-1 F2.3 minor tests/test_progress.py:345-355 ac=T2.AC6 n,n,n,n The AST test checks only node.module, so from superclaude import cli and relative imports would pass; the current module is clean.
