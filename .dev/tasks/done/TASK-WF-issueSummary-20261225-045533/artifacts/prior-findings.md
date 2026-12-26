review: 2 of 4

Reviewer: reflect-reviewer agent (sonnet class), read-only. Candidate `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-044251/TASK-WF-issueSummary-20261225-044251.md` (sha256 cb73b3e1a3b8379d4f51f1d9ca4678db8fcac8667bf30d14d0cfbe40d8394086), baseline `.dev/tasks/archive/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md`, prior report `.dev/reflect/pre-issue-1740-20261225041456/REPORT.md`. The coordinator supplied the `diff -w` output; the full diff is `artifacts/plan.diff` in the candidate's package.

## Evidence block

`BEFORE (baseline)`
```text
< slug: TASK-WF-issueSummary-20261225-040331
<   - Speed: one `git grep` per 1000 checksums with all of them joined into one pattern ... A save that leaves no non-empty regular file out reads nothing and starts no search.
<   - Change after the check: the check records size, modification time (ns) and inode ... and any difference keeps the worktree. Known limit: a rewrite that restores all three is not seen.
< In `scripts/worktree_cleanup.py`, extend `Runner._check_git_save` ... exactly this command is accepted ... `git grep -I -z -o -E -f - HEAD [refs/remotes/origin/<branch>] -- .dev/tasks`. ... next to `_WORKTREE_READ_TAILS` (`:385-399`).
< - Read the development role with `_development_branch(worktree)` ... parsed from the `<ref>:<path>` NUL `<checksum>` lines; anything else, an `OutputTooLarge` or a `RefusedCommand` gives a `problem` text.
< In the re-check (step 3, `:5005-5074`), add to `changed` (`:5026-5033`) a comparison ... a difference, or a path that can no longer be read, makes the existing `RemovalResult("kept", "changed since the terminals were closed", ...)` return. ...
< - A left-out file rewritten after the check (a test hook changes it between the save and the re-check) ends in `kept` with nothing cleared.
```

`AFTER (candidate)`
```text
> slug: TASK-WF-issueSummary-20261225-044251
>   - Speed: one `git grep` per 1000 checksums ... more than 300 s for one fixed pattern per checksum (times taken before `-a -i` were added to the command, M4). A save that leaves no non-empty regular file out reads nothing and starts no search.
>   - Change after the check: ... the removal compares them again before it clears anything, and a path that differs is hashed and searched again (M1): the worktree is kept only when its new contents are named by a record, it cannot be read, the search fails or it changes again during hashing. Known limit: a rewrite that restores all three is not seen.
> In `scripts/worktree_cleanup.py`, extend `Runner._check_git_save` ... (`-a` searches every record as text and `-i` also finds upper-case checksums, M4): `git grep -a -i -z -o -E --no-line-number --no-column --no-color -f - HEAD [refs/remotes/origin/<branch>] -- .dev/tasks` (the three `--no-` flags keep a user's git settings out of the output, M2). ... next to `_WORKTREE_READ_TAILS` (`:385-399`).
> - Read the development role ... parsed from the `<ref>:<path>` NUL `<checksum>` lines, each checksum lower-cased before it is looked up (M4); anything else, an `OutputTooLarge` or a `RefusedCommand` gives a `problem` text.
> - A record that writes the checksum in upper case, and a record that a repository-local attribute (`.git/info/attributes`) marks as binary, each still name their file (M4).
> - With `grep.lineNumber=true` set in the test repository's own config, a left-out file that a record names is still in `named` (M2).
> In the re-check (step 3, `:5005-5074`), next to `changed` (`:5026-5033`) compare the current `lstat` signature of every dropped path with `seen` and run the Task 2 function again on the paths that differ or can no longer be read (M1). If it returns `named`, `unread` or `problem`, ... make the existing `RemovalResult("kept", "changed since the terminals were closed", ...)` return; otherwise go on as today (M1). ...
> - A left-out file rewritten while the terminals close, to contents a committed record names, ends in `kept` with nothing cleared; the existing `test_retire_clears_saved_and_dropped_files_and_only_a_saved_edit_keeps_it` (`tests/worktree_cleanup/test_save_limit.py:769-815`), where the new contents are named by no record, passes unchanged (M1).
```

## Prior blocking findings

**M1 (the plan's guard against files changing mid-removal would break an existing test): resolved.** A changed left-out file is now hashed and searched again. The worktree is kept only if a record names the new contents or the check cannot finish. The summary rule, the step text and the acceptance line agree.

I checked the existing test at `tests/worktree_cleanup/test_save_limit.py:769-815`. It rewrites `f2.bin` to `edited`, which no record names. Its test repository appears to have no branch-roles file. In that case `_development_branch` returns an empty string, not a failure, so only the current commit is searched (`scripts/worktree_cleanup.py:2548-2565`). The removal should therefore go ahead as the test expects.

**M2 (a user's git settings could defeat the record search): resolved.** The one permitted command now turns off line numbers, column numbers and colour. A new acceptance line tests with line numbers switched on in the test repository's own settings. The rule that refuses any other command shape still matches.

**M4 (some records were never searched): resolved.** `-a` replaces `-I`, so records git would treat as binary are searched. `-i` finds upper-case checksums, and matches are lower-cased before lookup. A new acceptance line tests both cases, which will also settle the unproven binary-attribute behaviour.

## New findings

No blocking findings.

**F1, Medium, origin=changed: the speed figures no longer describe the planned command.** The plan says its times were measured before `-a -i` were added. Ignoring case across up to 1000 alternative checksums, and searching binary files as text, could be much slower. Not measured. The unchanged docstring instruction still says to state "the measured times". The unchanged user-guide instruction still says "a few seconds in this repository". Both depend on the changed speed line. Fix: time the final command once, read-only, and quote that result.

**F2, Note, origin=changed: a failed second check reports "kept", not "failed".** The first check reports an unreadable file or a failed search as `failed`. The second check reports the same problems as `kept` with "changed since the terminals were closed". The code's own comment at `scripts/worktree_cleanup.py:5003-5004` treats unreadable facts as `failed`. The worktree survives either way. The plan also does not say to log the search problem or the unread file names there.

## Follow-up candidates

- F1 (Medium): re-time the final search command and correct the quoted cost.
- F2 (Note): use `failed` for unread files and search problems in the second check, and log the reason.

## What I covered

The changed lines against the three prior blockers, using the supplied diff. Read: the requirements, the prior report, the revision log, the permitted-command checker, the removal function, the development-branch reader, the command runner and the existing limit test. No commands were run, so file checksums, git's behaviour with the new options, timings and tests are not verified. The prior Medium findings and Notes were not re-checked.

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "(times taken before `-a -i` were added to the command, M4)", "refs": ["REQ-1740004"], "claim": "Medium, origin=changed: the docstring and user guide would quote a search cost that was never measured for the command now planned."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "If it returns `named`, `unread` or `problem`, log any named pairs through `say` and make the existing `RemovalResult(\"kept\"", "refs": ["REQ-1740005"], "claim": "Note, origin=changed: an unread file or failed search in the second check is reported as kept rather than failed, and its reason is not logged."}
```
