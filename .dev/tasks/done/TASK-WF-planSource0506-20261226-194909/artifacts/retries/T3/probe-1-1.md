4a09042ff00733b1c0b0bcec7973939263385fbe
family: joined-stage2-row-as-control
defect form: the control loop of readers.select takes every row of the stage and never looks at its group, so a stage 2 `put off` row with an issue number that drafts.join added to a stage 1 group becomes a `control-recorded` item in stage 2.
command: grep -n -F -e 'group_id' -e 'row["stage"] == stage' -- .dev/eval-workspaces/exp-finding-followups/readers.py
before:
17:    for key in {row["group_id"] for row in rows if row["group_id"] and stage_of.get(row["group_id"]) == stage}:
18:        rated = [row for row in rows if row["group_id"] == key and row["stage"] == stage]
26:        if kind and row["stage"] == stage:
coupled sites: readers.py:17-18 (the group loop already keeps a row of another stage out of the group's sources); test_readers.py, the list MIXED and test_select_kinds_and_groups (the joined stage 2 row there holds no issue number, so the case was not tested).
after:
17:    for key in {row["group_id"] for row in rows if row["group_id"] and stage_of.get(row["group_id"]) == stage}:
18:        rated = [row for row in rows if row["group_id"] == key and row["stage"] == stage]
27:        if kind and row["stage"] == stage and stage_of.get(row["group_id"], stage) == stage:
