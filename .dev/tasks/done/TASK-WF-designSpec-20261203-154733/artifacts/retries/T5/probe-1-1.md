b0b94f296a40dd9820c6758ee3f4993719c551b8
family: t5-ac1-case-coverage and t5-ac7-rendered-pane
defect form: an acceptance case the task lists has no test (empty or unknown dispatch id with an out-of-scope Run, unknown or empty Run with a recorded scope, duplicate row id; rendered desk compared with show_sweep off; pinned heights).
command: grep -n -E "def test_|DESK_MIN_HEIGHT" tests/observe/test_sweep_join.py
before: no test named for the empty-id or unknown-Run or duplicate case; the desk off test checks only len(session_fields)==9
coupled sites: tests/observe/test_sweep_join.py only
after: tests added for the empty or missing id with an out-of-scope Run, the empty or foreign Run with a recorded scope, the duplicate row id, the rendered desk compared with the sweep off at the pinned heights (a separate pinned height for the last-good case).
