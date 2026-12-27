# Revision 2 log

- old package: TASK-WF-part04Source-20261227-065955
- new package: TASK-WF-part04Source-20261227-071044
- old plan sha256: f89b5fa1e101a389c2c969956a2db7f46700cf99e9c4a297f2cac0c8d7d8d4cc
- review report: .dev/reflect/rereview-part04Source-20261227-3/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 0, "note": 1}
- changed sections: preamble, Constraints, Task 1, Task 2, Task 3

## Fix map

| Status | Result |
|---|---|
| DONE | Put the repaired second check into the plan itself, fixing both blocking findings: the plan relied on a source file that still has the old rule (F21), and the repaired rule let `gh <<<search {auth,token}` through (F22). |
| NEXT | The team lead places the revised plan and has it reviewed again. |

The revised plan is `/tmp/sc-workflow-revise.k4ngshr9/TASK-WF-part04Source-20261227-071044/TASK-WF-part04Source-20261227-071044.md`. I did not edit `source.md`. The launch guard refused my message to the team lead, so this reply is the only report.

| Size | Bytes |
|---|---|
| Before | 7988 |
| After | 9704 |
| Missing replacement (F21) | 1587 added, 33 deleted |
| Brace form let through (F22) | 162 added, 0 deleted |

I ran nothing, so the new shell pattern and its two text replacements are untested. The wording note about the escape-code limit (F23) was not handled as its own fix, but the wording you gave for the added limits is in the plan and covers it.

## Fix map

```fixmap-v1
{"id":"F21","action":"applied","reason":"Added a Constraints bullet saying the plan replaces the source's text; in Task 1 changed the test-list sentence, the script-change sentence, the second-check bullet (now two sub-bullets with the copy C and the pattern), the added refused commands, the added known limit, the comment sentence and one acceptance line; also repointed the Goal line, the design-document sentences in Task 2 and the known-limit item in Task 3."}
{"id":"F22","action":"applied","reason":"Changed the second-check sub-bullet in Task 1 to [[:space:]<>{},]auth, added the two brace commands after the added refused commands, and added braces or a variable after a redirection to the added known limits paragraph."}
```
