# Revision 2 log

- old package: TASK-WF-designSpec-20261222-071237
- new package: TASK-WF-designSpec-20261222-072126
- old plan sha256: 757e0c54385a1dd7773e36d4feba360995fd5cfbd59f7c9262f23722152edb52
- review report: .dev/reflect/rereview-1-designSpec-20261222071800/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 5, "note": 3}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R2:D-004", "action": "applied", "reason": "Task 5 body now says six existing tests with the five other than test_merge_base_fallback byte-unchanged, and the acceptance bullet matches."}
{"id": "R2:D-005", "action": "applied", "reason": "Task 4's exception now names tests/core/test_default_branch_agreement.py, whose import and uses Task 6 removes."}
{"id": "R2:D-006", "action": "applied", "reason": "OD-3 no longer starts any task; the Constraints bullet and Task 3 keep CLAUDE.md lines 67, 73 and 158 to 159 unchanged whatever OD-3 says and name it as an open owner decision in the notes."}
{"id": "R2:D-007", "action": "applied", "reason": "Task 5's real-repository case now requires the three -c identity and gpgsign options on every git call and GIT_CONFIG_GLOBAL=/dev/null with GIT_CONFIG_NOSYSTEM=1 in its environment."}
{"id": "R2:D-008", "action": "applied", "reason": "Task 3 now names the words '(pull requests are opened against it)' on line 132 as dropped and says the line 128 roles-file reference replaces the typed names on lines 132 and 135, so net bytes stay at most 0."}
```
