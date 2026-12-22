ad7735edcf1a2ef9926eea7f1715d6fd816a1e7b
A1 r1-1 F1.1 note tests/unit/test_ccsession_tag.py:7870 ac=T7.AC3 n,n,n,n The three near-miss holders are built in one list literal, so a failure on the second or third call would leave the first one running until its 60-second sleep ends; harmless and not reachable in the normal flow.
