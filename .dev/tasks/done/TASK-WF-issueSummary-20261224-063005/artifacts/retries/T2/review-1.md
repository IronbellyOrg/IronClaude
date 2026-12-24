a173542d983b76213095620fad1a5418346dc08a 41ac4ff287e9b3e4b97cfedc7adfc69924627453

- T2.AC1: met, `scripts/ci_selection.py:1212`, `tests/ci_support/test_selection_check.py:1307`
- T2.AC2: met, `scripts/ci_selection.py:1227`, `tests/ci_support/test_selection_check.py:1319`, `:1344`
- T2.AC3: met, `scripts/ci_selection.py:1196`, `tests/ci_support/test_selection_check.py:1319`
- T2.AC4: met, `scripts/ci_selection.py:1304`, `tests/ci_support/test_selection_check.py:1375`, `:1382`
- T2.AC5: met, `tests/ci_support/test_selection_check.py:1265`, `:1367`
- T2.AC6: met, `tests/ci_support/test_selection_check.py:1260`
- T2.AC7: met, `.github/workflows/test.yml:421`

F1.1 sev=blocking trigger=B4 ac=scope at=scripts/ci_selection.py:1333 anchor="It never adds to the list of problems of a check and never changes an exit code." chk=n,y,n,y family=undecodable-test-path fix=make `_escape` turn undecodable characters into printable text first, `text = text.encode("utf-8", "backslashreplace").decode("utf-8")`, and add a test with a `\udcff` path covers="never changes an exit code" first=A1 origin=new: A test file whose name is not valid UTF-8 can make a passing summary check crash. The report lines are printed outside the report's `try`; with such a path `print(note)` raised `UnicodeEncodeError` under `en_US.UTF-8`, and writing the summary file would replace the whole report by the skipped note.
