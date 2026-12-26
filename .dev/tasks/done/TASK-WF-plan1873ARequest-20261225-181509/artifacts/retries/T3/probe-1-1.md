627f10720dce3c922ada1025270b260264529bf7
family: test-label-overstates (review r1-1, finding F1.2)
defect form: an accepted-case label in tests/test_formats_rows.py says more than its one edit does (the label says the two-step fields are absent, the edit removes one of three)
search command: grep -n -E 'without|as built' .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py
before:
90:def row_without_reply_ids():
99:    "finding as built": (finding, None, None),
104:    "finding: without the two-step fields": (finding, ("safety_tag",), DROP),
105:    "row as built, arm B": (row, None, None),
106:    "row as built, arm A": (arm_a_row, None, None),
110:    "row: two calls without a reply id": (row_without_reply_ids, None, None),
143:    "row: arm B without b_today": (row, ("b_today",), DROP),
145:    "row: failed status without class": (failed_row, ("status", "class"), DROP),
coupled sites: lines 23-25 of the same file (the builder finding() holds safety_tag, signals, disprove_outcome); no other label of the listed hits claims more than its edit does (each names the one key it removes, or edits nothing)
after:
87:def row_without_reply_ids():
96:    "finding: without the three two-step fields": (finding, None, None),
104:    "row as built, arm B": (row, None, None),
105:    "row as built, arm A": (arm_a_row, None, None),
109:    "row: two calls without a reply id": (row_without_reply_ids, None, None),
142:    "row: arm B without b_today": (row, ("b_today",), DROP),
144:    "row: failed status without class": (failed_row, ("status", "class"), DROP),
