65a51465bacd5dca29a6aff0f2b2017e57ac58ad tree=4750daf4779eb6682af37df1db1c9eae606cd6fa
T4.AC1 met tests/evidence/test_spool.py:74-216
T4.AC2 met tests/evidence/test_redaction.py:40-161
T4.AC3 met tests/evidence/test_spool.py:219-252
T4.AC4 met tests/evidence/test_spool.py:270-299
T4.AC5 met tests/evidence/test_spool.py:302-332
F1.1 resolved
F1.2 resolved
F1.3 resolved
F2.1 sev=blocking trigger=B3 ac=scope at=src/superclaude/cli/evidence/secrets.py:133 anchor=src/superclaude/cli/evidence/secrets.py:137 chk=n,n,y,y family=key-body-same-line fix=when an end marker follows the header on the same line, redact everything from the header through that marker whatever lies between, and add a test with a one-line JSON array of key lines covers="No secret value appears in any summary, spool file" first=A1 origin=late: A private key written on one line as a list keeps its whole body in the spool copy.
F2.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/evidence/secrets.py:94 anchor=src/superclaude/cli/evidence/secrets.py:94 chk=n,y,n,y family=marker-split fix=never cut a long line inside an existing [redacted: marker and add a small-chunk test covers="records `redactions=unknown` when prior sanitation is not known" first=A2 origin=new: A read-block edge inside an earlier [redacted: marker splits it, so the count is a number instead of unknown.
F2.1 resolved
F2.2 resolved
