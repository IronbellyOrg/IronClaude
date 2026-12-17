725b0461c804efe021bd39f49784ffb1fdad86d9
A1 r1-1 F1.1 minor tests/skills/test_closeout_protocol.py:404 ac=scope amiss=n false=n harm=n constraint=n the fake orca maps a cursor to a page by slicing "cur<N>", so a snapshot with custom cursors (key cursors) would raise ValueError in the fake; Task 9 extends the fake for the cursor cases of gate 10
