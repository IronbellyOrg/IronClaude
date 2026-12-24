Implementer claims (not verified facts).
Built: `_rename` splits at each " -> " and accepts the first split whose two sides match a node-id pattern; `load_expected` raises InputError when rename lines reuse an old or new id; two tests.
Why: a single regex split (attempt 1) read `test_z[[a] -> b.py::c]` as a rename, so attempt 2 added a bracket count on each side.
AC1 believed met by `_rename` and the load test; AC2 by the node-id pattern and bracket count; AC3 by the reuse check and its test; AC4 by not touching `_cmd_check` or the old test.
