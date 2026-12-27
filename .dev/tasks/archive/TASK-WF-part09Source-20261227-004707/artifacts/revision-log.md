# Revision 1 log

- old package: TASK-WF-part09Source-20261227-003246
- new package: TASK-WF-part09Source-20261227-004707
- old plan sha256: 0fdc0120c6d80189e0295503b1bc16ffd05d7b822126fdce1c10a2ea74a6a775
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/reflect/pre-part09Source-20261227003800/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 3, "note": 2}
- changed sections: preamble, Task 1, Task 3

## Fix map

| Status | Result |
|---|---|
| DONE | Fixed finding F1 (the plan said the two scanner copies differ in eight places; they differ in seven) in the candidate plan. |
| NEXT | A separate re-review of the candidate. I have not given it a PASS. |

Edited file: `/tmp/sc-workflow-revise.r_ew233s/TASK-WF-part09Source-20261227-004707/TASK-WF-part09Source-20261227-004707.md`

I checked the count in both hook scripts before editing. The differences are one 13-line block, the `sep` line, the `if (!need[o])` line, the command-word line and three other lines that add `fin(...)`. The old text counted the `sep` line twice.

**Size:** 11132 bytes before, 11172 bytes after (net +40).

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| F1 | 153 | 113 |

The added and deleted figures count the replaced words and phrases, not whole lines.

Additions, all for F1:
- **Goal line:** "seven".
- **Task 1, list of allowed differences:** "seven", "three other", and a note that the source text "says eight, counting the `sep` line twice". The note stops the builder following the wrong number in the source.
- **Task 1, failing-first step:** "six of the seven" and "seventh".
- **Task 1, acceptance criterion:** "seven".
- **Task 3, pull request notes:** they now say the seven places in the 2026-12-25 text of this part still hold.

I did not touch the Medium findings or Notes, and did not edit `source.md`, which still says eight. I ran no tests or commands.

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Changed the count to seven in the goal line, the Task 1 allowed list (now three other fin lines beside the sep line), the Task 1 failing-first step (six of seven), the Task 1 acceptance criterion and the Task 3 pull request notes."}
```
