review: 2 of 3

# Re-review of the surgical repair (fix cycle 1) of the issue 989 plan

Saved by the coordinator from the `reflect-reviewer` agent's reply (read-only agent; the text below keeps its findings, evidence and verdict; the long per-hunk BEFORE/AFTER table is not repeated, it is the diff in `.dev/reflect/pre-designSpecRev1-20261217220005/artifacts/fixcycle1-diff.txt`).

- Baseline: `.dev/tasks/archive/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md` (sha256 8af8711d619bf3145bc99ddc1956a27d34d632ad20c7205e2beedf64887fd19f)
- Candidate: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/TASK-WF-designSpecRev1-20261217-230307.md` (sha256 832f89d5163681d02555f1468e01d50acdb7ed00ebe2adb41cd4f155b671bf50)
- Prior report: `.dev/reflect/pre-designSpecRev1-20261217220005/REPORT.md` (review 1 of 3)
- Scope: changed lines plus prior blockers (10 diff hunks: slug, Task 2 acceptance, Task 3 reader, Task 15 copy, Task 17 command text, hook text and two acceptance bullets, Task 20 command text, acceptance command and acceptance bullet).

## Prior blocking findings

- M-1 (retire compare position and equality): resolved. The final compare is called inside `remove_worktree` right after `steps.append("checked again")` (`scripts/worktree_cleanup.py:4278`), before the clear (4352-4368) and the removal (4370-4379); the lock uses the same `decisions.lock` file as `append` (`src/superclaude/cli/engine/state.py:33-62`); every `.dev/decisions/*.jsonl` is in the save digests (3772-3806); equality is committed bytes through the last LF. A new Medium (F1) sits in the writer-exclusion part.
- M-2 (repair exit acceptance): resolved. Three isolated cases: exit 0 for a raw-bytes damaged source, exit 2 from a refusal by `repair()` (not a Click usage error), exit 3 for an unwritable evidence directory and for a held lock.
- M-3 (Task 20 "no Orca call, no git call"): resolved. The three allowed read-only git shapes match `relay.py:215-221`, `policy.py:27-30` and the new Task 3 Policy; the test patches the runner and `subprocess.run`; `tests/engine/test_callsite_static.py` is in the acceptance command.
- M-4 (Task 2 torn_tail acceptance): resolved. A final fragment without LF gets LF, a `flagged torn_tail` line and the event; a malformed terminated first or interior line gets no flag and stays a reader problem (requirements 6.3, 6.5, 6.6).

## Findings

- F1 (Medium, origin=changed): the held lock does not survive the clear. `decisions.lock` is a saved `.dev` path, so the step 4 clear (`worktree_cleanup.py:4355-4363`) deletes it; a writer that opens the path after the clear creates a new lock file and takes a free lock, so "no line reaches the source between the lock check and the removal" is false after the clear. Not blocking: it needs a writer in the gap between the clear and the removal after terminals were closed and checked (4172-4277), and a non-forced `git worktree remove` refuses a worktree holding a new untracked file. `test_writer_locked_out_until_removal` uses a canned `xargs` reply that never deletes the lock file, so it cannot show it. Fix: say the lock covers the time up to the clear, or add a deleted-lock case to the test. Not verified: whether `orca worktree rm` forces removal over untracked files.
- F2 (Note): the callable "refuses unless ... a save digest that its current sha equals"; the save digests are `digest_of` values with a type prefix (`worktree_cleanup.py:2383-2394`), so the text should name `digest_of` or `_safe_sha`.
- F3 (Note): the Task 2 acceptance names `asks outstanding` exit 3 `damaged_source`, which Tasks 3 and 19 build; Task 2's own tests can only check that `append` writes no flag and still succeeds.
- F4 (Note): Task 20 compares `Path.cwd().resolve()` with the path from `git worktree list`; resolve both sides, or a symlinked checkout makes a real coordinator fail with `not_coordinator_transcript` (fails closed).

## Coverage

Read all ten diff hunks, the prior report, the candidate's Tasks 2, 3, 15, 16, 17 and 20, `scripts/worktree_cleanup.py` (1120-1150, 2005-2029, 2340-2399, 3742-3851, 4143-4278, 4340-4410, 4835-4871), `src/superclaude/cli/engine/state.py` 25-70, `src/superclaude/cli/asks/relay.py` 200-230, `src/superclaude/cli/asks/policy.py` 15-35 and requirements lines 388-433. Not reviewed: the unchanged Mediums and Notes (M-5 to M-13, N-1 to N-11).

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "so no line reaches the source between the lock check and the removal", "claim": "The step 4 clear deletes the saved decisions.lock, so a writer arriving after the clear gets a fresh lock and is not locked out, and the canned-xargs test cannot show it.", "origin": "changed"}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "refuses unless every `.dev/decisions/*.jsonl` file has a save digest that its current sha equals", "claim": "The text says 'sha' but the save digests are digest_of values with a type prefix, so a plain sha256 reading would refuse every retire.", "origin": "changed"}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`asks outstanding` fails with exit 3 `damaged_source` until operator repair", "claim": "Task 2's acceptance names reader and command behaviour that only Tasks 3 and 19 can build and test.", "origin": "changed"}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "found by comparing `Path.cwd().resolve()` with that path", "claim": "Only the working directory is resolved, so a symlinked checkout path from git worktree list makes a real coordinator fail with not_coordinator_transcript.", "origin": "changed"}
{"prior": "M-1", "status": "resolved"}
{"prior": "M-2", "status": "resolved"}
{"prior": "M-3", "status": "resolved"}
{"prior": "M-4", "status": "resolved"}
```

finding_counts: blocking 0, label_high 0, medium 1, note 3

verdict: PASS

scoped PASS: changed lines + prior blockers
