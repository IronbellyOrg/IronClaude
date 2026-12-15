8ca8cac1d1cafbd7059af9a32fd56fd35c7f8627
family: T22-rule-coverage
defect form: a rule of the Task 22 text is narrowed or missing in check_tables.py.
command: grep -nE "isdigit|no_head_ok|has_v5|not found" .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py
before (from the reviewer mutations M8, M8b, M9 against the first version): intelligence n/a with value rows passed, decimal intelligence passed, wrong Status in a no-head-row 2b row passed.
coupled sites: part-a-stop.md (DeepSeek V4.1 Flash must be named), check-tables-output.txt and check-tables-negative.txt (re-run).
after:
96:    def has_v5(k):
103:    def has_not_found(k):
123:            problems.append(f"{k}: appears more than once in {label}")
142:        if not has_v5(k) or k in stop_models:
152:    no_head_status = {  # Task 19 wording of a 2b row that has no head-page row
162:            if has_v5(k):
164:            elif not has_not_found(k):
173:            if k in ev and has_v5(k) and k not in stop_models:
175:            if r[2] != no_head_status.get(k):
176:                problems.append(f"2b {k}: Status '{r[2]}' is not the Task 19 wording '{no_head_status.get(k)}'")
