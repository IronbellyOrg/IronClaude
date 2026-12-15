41b9226491a84207d935d5858a8822edc11d4897
family: map-phrase-coverage (covers review r1-1, finding F1.1)
defect form: a condition that Task 8 recorded for a map row has no key phrase in MAP_CONDITIONS, so deleting it from refs/map.md leaves check_map_table green.
command: grep -n -E '"MAP-(2|12|13|22|23|25|26)": \[' tests/skills/test_iteration_plan_protocol.py
before-output:
398:    "MAP-13": [
404:    "MAP-23": [
411:    "MAP-25": [
425:    "MAP-26": [
coupled sites: tests/skills/test_iteration_plan_protocol.py MAP_CONDITIONS and its negatives; .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t17-negatives.md rows of check_map_table
after-output: written after the fix
after: MAP_CONDITIONS keys now:
398:    "MAP-2": [
403:    "MAP-12": [
408:    "MAP-13": [
414:    "MAP-22": [
421:    "MAP-23": [
428:    "MAP-25": [
442:    "MAP-26": [
