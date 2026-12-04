19e88f37f8e346cb74e0c0181b9902b12a4b78f6 tree=b01f23926992c28bb2988cd52f5940697d37b00a
T10.AC1 met T10.AC1@tests/observe/test_sweepfile.py:119
T10.AC2 met T10.AC2@src/superclaude/cli/observe/sweepfile.py:285
T10.AC3 met T10.AC3@src/superclaude/cli/observe/sweepfile.py:192
T10.AC4 met T10.AC4@src/superclaude/cli/observe/sweepfile.py:240
T10.AC5 unmet (F1.1) T10.AC5@src/superclaude/cli/observe/sweepfile.py:200
T10.AC6 met T10.AC6@tests/observe/test_sweepfile.py:452
T10.AC7 met T10.AC7@tests/observe/test_sweepfile.py:480
T10.AC8 met T10.AC8@tests/observe/test_sweepfile.py:492
T10.AC9 met T10.AC9@tests/observe/test_sweepfile.py:640
F1.1 sev=blocking trigger=B1 ac=T10.AC5 at=src/superclaude/cli/observe/sweepfile.py:200 anchor=collected_end equals the epoch of the ISO text chk=y,n,n,n family=iso-z-py310 fix=turn a trailing Z into +00:00 before fromisoformat first=A1 origin=new: on Python 3.10 (pyproject requires-python >=3.10) datetime.fromisoformat rejects a Z suffix, so collected_end is None for every real sweep file, which writes Z.
