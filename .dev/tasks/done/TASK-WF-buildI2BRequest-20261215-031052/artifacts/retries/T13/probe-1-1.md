51349a130a157fcf224071514238fa93ba981573
family neg-count
defect form: a new check has fewer than two paired negatives
command: grep -n -F -- 'check_assign_rules(copy)' tests/skills/test_iteration_plan_protocol.py
before:
1140:        check_assign_rules(copy)
coupled sites: the negatives of check_select_rules, check_map_table and check_split_rules already have two or more
after:
1140:        check_assign_rules(copy)
1146:        check_assign_rules(copy)
