a173542d983b76213095620fad1a5418346dc08a

## family undecodable-test-path
defect form: text from the pull request's test ids reaches stdout or the summary file with a lone surrogate, which strict UTF-8 cannot encode
command: grep -n -E -e '_escape' scripts/ci_selection.py
before:
1188:def _escape(text: str, in_property: bool = False) -> str:
1221:        notes += [f"  {took:.1f} s  {_escape(path)}" for path, took in missing]
1223:            f"::warning file={_escape(path, True)},title=Slow test file is not in the timing record"
1224:            f"::{_escape(path)} took {took:.1f} s and has no entry in tests/ci_support/timings.json; "
1232:                f"| {took:.1f} | {_cell(_escape(path))} | "
1245:        return [f"timing report skipped: {_escape(str(exc))}"]
coupled sites: every printed or written report string goes through _escape, so the fix is one line there
after: same seven sites; line 1190 area of _escape now encodes with backslashreplace before escaping
