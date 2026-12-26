# Revision 1 log

- old package: TASK-WF-part12Source-20261226-173858
- new package: TASK-WF-part12Source-20261226-180016
- old plan sha256: 0672d5c366fdbef81d57021335ef42ab479e4a4cadbc917bfca8cb4a82c7a4be
- review report: .dev/tasks/archive/TASK-WF-part12Source-20261226-173858/artifacts/reflect-1/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 0, "note": 3}
- changed sections: Task 1

## Fix map

models: {'claude-sonnet-5-6': 50}
chars: 2200
| Status | Result |
|---|---|
| DONE | Repaired the one blocking finding (a key typed as a plain argument would still be printed, B1) in the candidate plan. |
| NEXT | Re-review of the repaired plan. I have not graded it. |

I tried to send this to `team-lead` as a message, and a hook (the launch-level guard) blocked it because this session may not message other agents. I did not try another route, so this reply is the only copy.

The candidate is `/tmp/sc-workflow-revise.d6vvk4p2/TASK-WF-part12Source-20261226-180016/TASK-WF-part12Source-20261226-180016.md`. No other file was edited.

**Changed places**
1. Line 33: added that a part of the older registration is shown only when a rule says it stays. Everything else prints as `***`.
2. Lines 35 to 40: replaced the six masking rules.
3. Line 47: the test now also uses a made-up key with no name in front of it, against an older package version.

**One departure from the review report's wording:** its rule for `${NAME}` references would have hidden `--api-key=${NAME}`. Line 20 of the plan's source file (`source.md`) says such a reference must stay readable. The fourth new rule therefore also allows letters, digits, `_` and `-` before the `=`.

**Size:** 8312 bytes before, 9420 after (net +1108). All of it is for B1.

| Changed place | Bytes added | Bytes deleted |
|---|---|---|
| Line 33 | 273 | 0 |
| Masking rules | 1328 | 666 |
| Line 47 passage | 262 | 89 |
| Total | 1863 | 755 |

**Not changed, and worth knowing**
- The plan's goal (line 15) and the first changelog bullet for this part (line 82) still say no value that could be a key is printed. That is too wide: the new rules still show a key of at most 20 characters typed in place of the program name or a package version.
- A `${NAME}` reference inside an address that differs from the new one is now hidden.
- No code or test was run.

## Fix map

```fixmap-v1
{"id": "B1", "action": "applied", "reason": "Changed line 33 (only what a rule keeps is shown, everything else is ***), replaced the rule list at lines 35 to 40 with six rules based on the new registration, and extended the first acceptance check at line 47 with a key that has no name in front of it."}
```
