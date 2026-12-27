review: 2 of 4

## Step 1: evidence block

Roles: the candidate is `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-part09Source-20261227-004707/TASK-WF-part09Source-20261227-004707.md`. The baseline is `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/archive/TASK-WF-part09Source-20261227-003246/TASK-WF-part09Source-20261227-003246.md`. The changed lines come from the coordinator's `diff -w` output (lines 6, 15, 37, 42, 48 and 82).

BEFORE (baseline)

```
< slug: TASK-WF-part09Source-20261227-003246
< Goal: A new test fails when the scanner copy in `block-bare-python.sh` and the one in `require-orca-worktree-agent.sh` differ anywhere outside a written list of eight places, and the push-hook test file no longer skips any test because the hook lacks its `L2_GIT=` line: those tests always run, and the one expected failure is strict. Only two test files change.
< - A module constant `ALLOWED` is the written list of the eight places that differ today (source fact 1): the block of 13 lines that only the worktree hook has (from `isorca[d] = 0` to the end of the function `fin`), the line of the function `sep`, the line `if (!need[o]) ...`, the command-word line (the python and pip names in one script, the `orca` and `orca-ide` test in the other), and the four lines where the worktree hook adds `fin(...)` after `endword(...)`. Each entry holds the exact lines of both scripts, and a comment above the list says in one line why each kind of difference exists.
< Write the file first with `ALLOWED` holding only seven of the eight places (leave out the `sep` line), run it, and save that failing run; then add the eighth place.
< - `ALLOWED` holds exactly eight entries, and `git status --short` shows no change to any file under `src/` or `plugins/`.
< Write `./artifacts/t3-pr-notes.md` in plain words. It holds: what changed in each of the two files; one outcome line for each finding number C-1402, C-0868, C-1053, C-1054 and C-1096, taken from what Tasks 1 and 2 delivered (the scanner drift test, the removed skip mark with its two copies and the removed condition, the strict expected failure); the tests with the result before (`./artifacts/t1-baseline.md`, `./artifacts/t1-red.md`, `./artifacts/t2-seam-before.md`) and after (`./artifacts/t1-green.md`, `./artifacts/t2-green.md`, `./artifacts/t2-seam-after.md`), with counts; that the part text of 2026-12-25 says seven differing places and today's code has eight; that no script changed and no refusal verdict changed; the line `Refs IronbellyOrg/IronClaude#1775 (part 09)` and that no closing word is used with the issue number; and the follow-up list of the source section "Not changed, listed as follow-up".
```

AFTER (candidate)

```
> slug: TASK-WF-part09Source-20261227-004707
> Goal: A new test fails when the scanner copy in `block-bare-python.sh` and the one in `require-orca-worktree-agent.sh` differ anywhere outside a written list of seven places, and the push-hook test file no longer skips any test because the hook lacks its `L2_GIT=` line: those tests always run, and the one expected failure is strict. Only two test files change.
> - A module constant `ALLOWED` is the written list of the seven places that differ today (source fact 1 says eight, counting the `sep` line twice): the block of 13 lines that only the worktree hook has (from `isorca[d] = 0` to the end of the function `fin`), the line of the function `sep`, the line `if (!need[o]) ...`, the command-word line (the python and pip names in one script, the `orca` and `orca-ide` test in the other), and the three other lines where the worktree hook adds `fin(...)` after `endword(...)`. Each entry holds the exact lines of both scripts, and a comment above the list says in one line why each kind of difference exists.
> Write the file first with `ALLOWED` holding only six of the seven places (leave out the `sep` line), run it, and save that failing run; then add the seventh place.
> - `ALLOWED` holds exactly seven entries, and `git status --short` shows no change to any file under `src/` or `plugins/`.
> Write `./artifacts/t3-pr-notes.md` in plain words. It holds: what changed in each of the two files; one outcome line for each finding number C-1402, C-0868, C-1053, C-1054 and C-1096, taken from what Tasks 1 and 2 delivered (the scanner drift test, the removed skip mark with its two copies and the removed condition, the strict expected failure); the tests with the result before (`./artifacts/t1-baseline.md`, `./artifacts/t1-red.md`, `./artifacts/t2-seam-before.md`) and after (`./artifacts/t1-green.md`, `./artifacts/t2-green.md`, `./artifacts/t2-seam-after.md`), with counts; that the seven differing places of the part text of 2026-12-25 still hold today; that no script changed and no refusal verdict changed; the line `Refs IronbellyOrg/IronClaude#1775 (part 09)` and that no closing word is used with the issue number; and the follow-up list of the source section "Not changed, listed as follow-up".
```

## Prior blocking finding

**F1 (the plan said the two scanner copies differ in eight places; they differ in seven): resolved.**

I counted by reading the text between the `AWK` markers in both scripts under `/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/`. There are seven places:

| Place | `block-bare-python.sh` line | `require-orca-worktree-agent.sh` line |
|---|---|---|
| The 13-line block | none | 92-104 |
| The `sep` function | 97 | 110 |
| The `if (!need[o])` line | 106 | 119 |
| The command-word line | 134 | 147 |
| Three other lines that add `fin(...)` | 166, 230, 327 | 179, 243, 340 |

The candidate now says seven at lines 15, 37, 48 and 82, and six of seven at line 42. Its remark that the source text counted the `sep` line twice is correct.

## New finding

**F7. Medium: the evidence commands still name the old, archived plan package.** origin=unchanged

- **Where:** candidate line 24 says `--owner TASK-WF-part09Source-20261227-003246`. The changed line it depends on is line 6, `slug: TASK-WF-part09Source-20261227-004707`.
- **Cause:** the revision tool rewrites only the `slug:` line (`/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:580`).
- **Consequence:** a builder who follows line 24 files the full test output under `.dev/evidence/TASK-WF-part09Source-20261227-003246/`, the folder of the replaced package. The implement rules say the owner is the current package id (`/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/skills/sc-implement-protocol/refs/evidence.md:5`).
- **Why it does not block:** the commands still run, the summaries still point at their full copies, and no acceptance check depends on the folder name.
- **Correction:** change `003246` to `004707` on line 24.

verdict: PASS

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Follow-up candidates

- F7 (Medium), above.

The coordinator told me not to re-check the earlier Medium findings and Notes, so I did not.

## What I covered

- **Files read:** the candidate, the baseline, the prior report, the prompt file, the package's `source.md`, revision log and return contract, both hook scripts, and the parts of the evidence tool that use the owner name.
- **Changed lines:** I checked all six, and what depends on them: the failing-first step, the seven-entry check, the pull request notes and the package id.
- **Part text:** `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/issues/1775/sub-issues/09-test-drift.md:20` does say "Seven places differ today."
- **Source text:** `source.md` still says eight. The candidate says so and gives the right number, so I raise no finding.
- **Self-check:** each quoted BEFORE line is in the baseline and each AFTER line is in the candidate, at the same line numbers. I checked this by reading both files and searching for a distinctive part of each line, not the whole line.
- **Not done:** I ran no commands or tests, so the Python comparison itself was not run.

| Status | Result |
|---|---|
| DONE | Re-reviewed the revised plan: the wrong count is fixed, with one new Medium finding. |
| NEXT | None for this review. |

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "F7", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "`--owner TASK-WF-part09Source-20261227-003246`", "anchor2": "slug: TASK-WF-part09Source-20261227-004707", "refs": ["Constraints"], "claim": "Medium: the evidence commands still name the replaced package as owner, so this package's full test output is filed under the old package's folder."}
```
