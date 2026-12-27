# Issue 1775, part 13: the launch-level guard must finish inside its 5 second limit on long commands

Refs IronbellyOrg/IronClaude#1775 (part 13). The approved extra part: "The slowness that exists today is approved as one more part of issue 1775 right after part 04".

## Problem

The hook `src/superclaude/hooks/scripts/launch-level-guard.sh` is stopped at 5 seconds, and a stopped hook lets the command run. A long command (the cap is 65536 bytes) can take longer than that, so any refused action written in another part of the same command would run.

## Measured causes (2026-12-27, machine load about 22 to 25, one run each, made-up input, temporary home)

1. `${w##*/}` is quadratic on a long word. It stands at three places (lines 593, 778 and 798). A 64,000 letter word takes 2.1 to 4.5 s today and 0.10 to 0.16 s with a split on `/` instead.
2. `ll_quoted_sep` (lines 282 to 307) reads the command with `${s:i:1}` over the whole string, which is quadratic. A `git add` with one long quoted or escaped argument takes 6.8 to 14.6 s today. Reading it in pieces of 512 characters takes 1.1 to 2.4 s.
3. Found by the plan review, read in the code and not timed: line 875 calls `ll_forceadd_scan` once for every `git add`, `apply` or `stash` word, and line 328 then scans the whole command again each time; line 314 `rest=${tseg#*"$LL_S"}` is a quadratic cut when a long word stands before `add`.

## Required change

Two layers. The second one is what makes the statement "the guard never runs past its limit" true, because slow paths not found yet exist by assumption.

A. Faster common reads (so long legitimate commands still pass):
- Replace the three `${w##*/}` uses for long words with a split that gives the same value.
- Make `ll_quoted_sep` linear with exactly the same return value: a backslash escapes the next character only outside quotes or inside double quotes, and only when it was not itself escaped; inside single quotes it is an ordinary character.
- Compute the answer of `ll_quoted_sep "$cmd"` once per command and reuse it.

B. A deadline that fails closed:
- For a governed Bash or Monitor command longer than 8192 bytes, the guard classifies it in a child run of itself under `timeout -s KILL 4`. The child's allow or refusal is passed through. When the child is killed or ends any other way, the command gets the class `BIG`, which every governed level already refuses (`LL-BIG`).
- Where `timeout` is not installed, the guard classifies inline as today.
- Commands of at most 8192 bytes and ungoverned sessions run as today.

No command that is refused today becomes allowed. The only new refusals are commands the guard could not finish classifying in time, which today run unchecked.

- Guard version 9 becomes 10. The plugin script is a byte copy. `orca_worktree.py` requires version 10. Version pins in the two test files follow. The design and the documents that state 9 as current follow. `docs/testing/release/a6-baseline.md` follows moved lines.

## Out of scope and known

- On a system without `timeout` the deadline is absent.
- The edit-tool and Skill-tool branches have no deadline.
- `rest=${tseg#*"$LL_S"}` and the word loops stay as they are; the deadline covers them.
- Never edit, disable or reinstall an installed hook. Never weaken a guard or a test.

## Revision 1

- Replaces package: TASK-WF-part13Source-20261227-113357 (archived under .dev/tasks/archive/TASK-WF-part13Source-20261227-113357/)
- Review report: .dev/reflect/rereview-part13Source-20261227-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part13Source-20261227-114026 (archived under .dev/tasks/archive/TASK-WF-part13Source-20261227-114026/)
- Review report: .dev/reflect/rereview-part13Source-20261227-3/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-part13Source-20261227-114912 (archived under .dev/tasks/archive/TASK-WF-part13Source-20261227-114912/)
- Review report: .dev/reflect/external-part13Source-20261227-coordinator/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
