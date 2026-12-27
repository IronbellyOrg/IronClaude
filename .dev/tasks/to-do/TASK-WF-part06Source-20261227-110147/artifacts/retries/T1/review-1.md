84596de4c3da8a76f873985c56049c9e796c8e02
# review 1-1 of task 1: three blocking findings (fail)
F1.1 sev=blocking ac=T1.AC4 at=score.py:71: unlinked accepts an absolute path that leaves the tree
F1.2 sev=blocking ac=T1.AC4 at=tests/test_checks.py:223: no test of a host write or delete through a link, or of the write-before-run order
F1.3 sev=blocking ac=T1.AC5 at=tests/test_checks.py:223: no host read of a linked snapshot file is exercised
