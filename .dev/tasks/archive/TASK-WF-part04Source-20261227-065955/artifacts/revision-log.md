# Revision 1 log

- old package: TASK-WF-part04Source-20261227-065408
- new package: TASK-WF-part04Source-20261227-065955
- old plan sha256: f90b5d2ccd2bc488c49b216b820a07ca97bc7808f149992cc1044203421cc3c2
- review report: .dev/reflect/rereview-part04Source-20261227-2/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 2, "note": 1}
- changed sections: preamble, Task 1, Task 2

## Fix map

The three blocking findings, all ways `gh auth token` (prints the GitHub login token) got past the planned check, are repaired in the candidate plan and its source. I ran nothing, and the candidate still needs a fresh review.

The launch guard refused my `SendMessage` to you ("Blocked: starting or messaging another agent or session"), so this reply is the return. I did not retry.

| Status | Result |
|---|---|
| DONE | The second check now reads your cleaned copy of the command and also catches `{`. All 8 commands are in the refused test list. |
| DONE | Narrowed the known limit about `$'..'` quoting, and the plan's goal line, which claimed every hiding form is refused. |
| NEXT | A fresh review of the candidate. |

**Changed files**
- `/tmp/sc-workflow-revise.4dofcd2e/TASK-WF-part04Source-20261227-065955/TASK-WF-part04Source-20261227-065955.md`
- `/tmp/sc-workflow-revise.4dofcd2e/TASK-WF-part04Source-20261227-065955/source.md`

| File | Bytes before | Bytes after |
|---|---|---|
| `source.md` | 8322 | 9070 |
| Plan | 7757 | 7988 |

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| F15 (quoted `auth`) | 225 | 34 |
| F16 (quoted or escaped `gh`) | 703 | 2 |
| F17 (braces after `gh`) | 89 | 2 |
| Total | 1017 | 38 |

Text that serves more than one finding is counted once. The plan's goal line is under F15, and its second-check sentence is mostly under F16.

**One conflict with your design.** Your two bash replacements (`${cmd//...}` and `${C//...}`) are a kind the guard forbids today:
- Lines 534-535 of `/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh` say no such replacement runs over the command text.
- Line 136 of `/home/coder/workspaces/worktrees/IronClaude/issue-1775/docs/designs/sc-issue-launch-level-hook.md` says the same.

I kept your design, wrote it in as a named exception, and had the plan update both sentences.

I found no text giving the reason for that rule. My inference is speed on long commands, since line 253 of the script warns about a similar operation. The new replacements have not been timed, and the plan does not run `tests/hooks/test_launch_level_guard_speed.py` (part of Medium finding F19, which I left alone). I also did not try the pattern in a shell and am relying on your trial.

## Fix map

```fixmap-v1
{"id": "F15", "action": "applied", "reason": "source.md: the intro of 'The rule' (second check reads a cleaned copy), three quoted-auth commands at the end of the refused list, and the ANSI-C known limit narrowed to escape codes; plan: Goal line now excepts the known limits."}
{"id": "F16", "action": "applied", "reason": "source.md: check 2 of 'The rule' (cleaned copy, pattern ending [[:space:]<>]auth, named exception to the no-replacement rule) and three quoted or escaped gh commands in the refused list; plan: the Task 1 second-check and comment sentences, and the Task 2 design edit for line 136."}
{"id": "F17", "action": "applied", "reason": "source.md: the check 2 heading and pattern (the backslash alternative replaced by [{]) and two brace commands in the refused list; plan: the word 'brace' in the Task 1 second-check sentence."}
```
