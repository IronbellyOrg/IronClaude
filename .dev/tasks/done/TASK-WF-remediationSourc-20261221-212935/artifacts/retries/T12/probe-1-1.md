b01d017f1ff347eac073feb88116ecafbd130215

## family: manifest-skip-lines

defect form: a MANIFEST line that is conditional on the wrong value (the skipped lines and the gate log count are written only inside `if dropped:`, so they are lost when the dropped set is empty but a skip was given).

search: grep -n -F -e "if dropped:" -e "- skipped:" -- scripts/worktree_cleanup.py

before:
4198:    if dropped:
4202:        lines += [f"- skipped: {one_line(s)}" for s in skips]
4351:    if dropped:
4472:        if dropped:

coupled sites: the other conditionals inside `_manifest` in scripts/worktree_cleanup.py: `if gate_logs:` (gate log count line), the groups line list, and `if len(dropped) <= MANIFEST_MAX_DROPPED:` (dropped path list). Lines 4351 and 4472 are in archive_worktree (the log line and the late-drop check), not manifest lines.

after:
4201:        if dropped:
4205:        lines += [f"- skipped: {one_line(s)}" for s in skips]
4354:    if dropped:
4475:        if dropped:
(the `if dropped:` at 4201 now guards only the files-not-saved count line; the section heading is written under `if dropped or skips or gate_logs or groups:`, line 4195 area; the skipped lines at 4205 are no longer inside any dropped-only block)
