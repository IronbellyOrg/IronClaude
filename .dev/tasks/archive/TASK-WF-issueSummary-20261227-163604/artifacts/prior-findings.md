# Reflect report (pre-execution): issue 1777 Part 1 plan

## In plain words

Background: A review of the plan that fixes the four medium defects, before any code is written.
What each answer does: No answer needed.
Risks: Built as written, one output line would be misread and one test could not fail.

## Verdict

FAIL. Tier 2, two reviewers, merged by debate. 3 blocking, 4 medium, 7 notes.

## Findings

### M1: Blocking (Decision)

Task 2 prints the write-failure note after the final 'prepare: <state>' line, which the procedure reads as the run result. The acceptance check asks for the broken order.

- Evidence: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:338-347,1524-1527; src/superclaude/skills/sc-issue-protocol/refs/prepare.md:29,60; plan line 52
- Fix: Run write_out before the print loop, catch OSError, add the text through report.note (without a 'note:' prefix), then print. Reword the criterion: the note is among the result lines and 'prepare: <state>' stays last.

### M2: Blocking (Missing)

The dispositions carry no fixing commit, including for the already-fixed C-0811, though the spec requires 'fixed (with the commit)'. No plan task makes a commit, so the id does not exist when Task 5 runs.

- Evidence: source.md:81; plan lines 23, 91
- Fix: Task 5 writes a marked commit slot on each fixed line and 19739c3ac8 for C-0811. Name the step that commits, fills the slots and checks none is left before /sc:pr-submit; update the pull request body if review rounds add fix commits.

### M3: Blocking (Decision)

The Task 3 test for the id 'Total:' cannot fail without the fix: such a line is already read as a bad Total line and refused.

- Evidence: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:306,401-418,713; plan line 67; parser run by both advocates and the fault-finder
- Fix: Replace 'Total:' with 'Type:', which is accepted today and forges a Type headline.

### M4: Medium

The new no-colon rule on piece ids is not stated to whoever writes the ids; the script's grammar text becomes incomplete, and a refused id drops the whole estimate with no retry.

- Evidence: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:36-37; src/superclaude/agents/issue-estimator.md:40; src/superclaude/skills/sc-issue-protocol/refs/claim.md:97
- Fix: Update the grammar text and the agent line; add src/superclaude/agents/ to the changeable folders in plan line 99.

### M5: Medium

After the Task 2 fix, the priority-only run of issue creation drops the note and exits 0, so a failed write is silent (today it warns 'priority unchecked').

- Evidence: src/superclaude/skills/sc-issue-protocol/refs/create.md:147,150; src/superclaude/skills/sc-issue-protocol/refs/prepare.md:37
- Fix: Keep and print that run's 'note:' lines in both create.md sentences and name them in Task 2.

### M6: Medium

Task 4 reports the installer's 'unavailable' answer with text saying the pre-push hook is not in effect and only the first guard layer applies. The hook is still linked and refuses the session's pushes when the baseline is missing or stale. The criteria would still pass.

- Evidence: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:996-999,1783-1784; src/superclaude/hooks/scripts/launch-level-pre-push.sh:697-708,856-865; plan lines 75-81
- Fix: For this case say that the hook is installed but will refuse pushes because the exclude baseline could not be written, and check that wording in the test.

### M7: Medium

The coordinator's start step requires only 'ok' from enforce and never mentions the missing-hook warning, so Task 4's warning need not reach a person.

- Evidence: src/superclaude/core/WORKER-CONTRACT.md:500 (no W-L2-ABSENT in the file); src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2163-2172
- Fix: Have the step report W-L2-ABSENT (and allow that file in plan line 99), or record in the pull request that it is left open.

### N1: Note

The second reader of piece ids has no colon rule; no normal run can carry a bad id to it.

- Evidence: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1220-1251; src/superclaude/skills/sc-issue-protocol/refs/claim.md:92,97
- Fix: Optional second guard.

### N2: Note

Task 5 lists REQ-1777005 as covered but no criterion checks it; the pull request does not exist yet.

- Evidence: plan lines 91-99; source.md:85
- Fix: Add 'checked when the pull request is opened'.

### N3: Note

Task 5 says it depends on Task 4 only, and the changed-files criterion names no command.

- Evidence: plan lines 89-99; source.md:84
- Fix: Depend on Tasks 1 to 4; name git diff --cached --name-only.

### N4: Note

Deviation, necessary: 'open in Part N' replaces the spec's 'moved to a named follow-up issue', following the split into parts and the no-follow-up-issue order.

- Evidence: source.md:53,81; plan lines 19, 91
- Fix: Say in the plan and pull request that this departs from the quoted wording.

### N5: Note

Task 1 does not say whether the three count lines are still printed on a failed read; the existing test asserts 'issues read: 0'.

- Evidence: src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:181-193; tests/skills/test_issue_fetch_candidates.py:193-200; plan line 31
- Fix: State the exact output of a failed read.

### N6: Note

A write that fails partway leaves a cut-off output file; no code reads it back.

- Evidence: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1479-1485
- Fix: Word the note as 'not written completely'.

### N7: Note

Line anchors in the complexity consumer inventory will shift with the estimate_lookup.py edit.

- Evidence: docs/reference/complexity-consumer-inventory.md rows A2, A3; plan line 99
- Fix: Update the anchors or leave as a known note.

## Findings block

```findings-v1
{"id": "M4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Refuse a piece id that contains a colon", "claim": "The no-colon id rule is not stated to whoever writes the ids."}
{"id": "M5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "check its `--out` wording and the reader of `prepare.json`", "claim": "The priority-only create run drops the note and exits 0, so a failed write is silent."}
{"id": "M6", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "report the answer of `install_l2`", "claim": "The warning text would say the hook is not in effect although it is linked and refuses pushes."}
{"id": "M7", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "so the `W-L2-ABSENT` note carries the reason", "claim": "The coordinator start step never mentions this warning."}
```
