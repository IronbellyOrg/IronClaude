07771d21496cdfb1ec9c9fbec086ba1329543795
family: ruling-early-return
defect form: a rule returns after its first kind of fault, so a second fault of the same record is not reported in the same run
command: grep -n -e '^        return ' -e '^    if empty' -- .dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py
before (the same search over the file of the reviewed tree r1-1):
78:        return [(code, f"change.diff cannot be read: {error}")], None
80:        return [("no-hunk", "change.diff holds no hunk")], files
82:        return [("empty-diff", "change.diff adds no line and deletes no line")], files
110:    if empty:
111:        return [("ruling-missing", f"the ruling has no {key}") for key in empty]
113:        return [("ruling-not-confirmed", "the ruling's verdict is not confirmed")]
coupled sites: .dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py diff_rule (its early returns are kept: a diff that cannot be read has no lines to test, and no-hunk and empty-diff exclude each other); .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py (the table of one-change rows gets a row with two ruling faults)
after:
78:        return [(code, f"change.diff cannot be read: {error}")], None
80:        return [("no-hunk", "change.diff holds no hunk")], files
82:        return [("empty-diff", "change.diff adds no line and deletes no line")], files
