# Spec: a remove-first third attempt, tested on past tasks (issue 1670)

## 1. Summary

The experiment answers one question. After two failed reviews, does a "what can be removed" step give a smaller accepted change at no extra token cost than the third attempt we run today?

Design rule: change one thing between the two sides, and reuse today's steps and existing helpers where possible. Side A is today's third attempt. Side B is the same attempt with remove-first rulings added. Both start from the same saved files.

Do first: keep the past snapshots from being cleaned up. Nothing holds them today, and unheld objects older than two weeks can be removed. The oldest eligible plan folder is dated 2026-12-17, so eligible cases are at risk from about 2026-12-31 (folder date used; object dates not checked).

Words used below. A snapshot is a saved copy of all files (a git tree). The start snapshot is the one on the task's `start sha=` ledger line. The failed snapshot is the one on its `checkpoint=` line, after the second failed review and any repair. The accepted snapshot is the next task's start snapshot. The brief is the instruction file the executor (the model that writes the code) follows. AC means the task's acceptance criteria.

## 2. Decisions on the ten open questions

### 2.1 What the remove-first rulings act on
- Decision: they are extra input. A read-only helper rules on each added part of the failed change (remove, undo, replace with something smaller, keep). The adviser reads the rulings, and they are copied into the brief. The rebuild from the start snapshot happens as today.
- Reason: the rulings are the only difference between the sides, so a difference in the result can be attributed to them.
- Rejected: editing the failed change in place (changes the input and the recovery route at once). Replacing the adviser with the helper (two changes at once, and the issue puts the step before the advisers).

### 2.2 Where a replay begins
- Decision: at the saved failed second attempt. Both sides share attempts 1 and 2.
- Reason: cheaper, and no noise from two extra attempts that neither side changes.
- Rejected: replaying from attempt 1.

### 2.3 How far a replay runs
- Decision: one third attempt, then one scoring review. No repair, no fourth or fifth attempt, on either side.
- Reason: the later attempts need a second brief layout, a repair step and undo logic. None of that is under test. 34 of the 42 usable code cases finished at attempt 3.
- Rejected: running on to attempts 4 and 5; keeping the local repair after attempt 3.
- Limit: the result speaks only about attempt 3. "Attempts to acceptance" is reported as "3" or "not accepted at 3".

### 2.4 Who decides "accepted"
- Decision: both of these must hold. (a) The test files of the accepted snapshot pass on a scoring copy of the final files. (b) One blind reviewer, given the original AC and constraints, marks every criterion met and reports no blocking fault (the four yes/no fault questions in `refs/qa.md`). Neither side sees these checks.
- Each case must prove its checks work: the tests pass on the accepted snapshot and fail on the start snapshot, and the reviewer accepts the accepted snapshot and rejects the failed snapshot.
- Rejected: hand-written hidden checks (new writing for 14 cases, and a new source of bias); tests alone (miss requirements that no test covers); reviewer alone (only model judgement).

### 2.5 Which cases, how many, in what order
- Decision: code cases where source files changed (not only tests), the accepted snapshot has test files for them, all three snapshots exist, the saved review and AC block exist, and no halt or person's ruling is on record. At most 2 cases per plan folder. A seeded draw orders them: positions 1-12 are scored, 13-14 are the pilot, the rest are spares.
- A hand count of `case-census.json` gives 26 eligible before the per-folder cap and 22 after it, before the test and reviewer checks. The case script must recompute both numbers.
- Reason: a fixed rule plus a seed removes hand picking. Pilot cases are never scored, so fixing the runner after the pilot does not touch scored cases.
- Rejected: hand picking; using all cases; scoring the pilot cases.

### 2.6 The pass rule and how "lines added" is counted
- Decision: keep the issue's three lines. B is accepted at least as often as A. B's change is smaller in at least 17 of 24 pairs, with a median of at least 20% fewer added lines. B's median tokens are no higher than A's.
- A pair is one case in one repeat. It counts as "B smaller" only when both sides are accepted and B added strictly fewer lines. The 20% median and the token medians use the pairs where both sides are accepted.
- Lines added: the added-line column of `git diff --no-renames --numstat` from the start snapshot to the final files, blank and comment lines included, over all changed files except `.dev/` files that are not in the case's own file list. Test and non-test lines are also reported separately, for information only.
- Tokens: all input (cached included) plus output of the helper, adviser and executor. The scoring review is left out because it is not part of either side.
- Rejected: counting source lines only (needs a rule for what is source); net lines (rewards deleting old code nobody asked to delete); replacing 17 of 24 with 9 of 12 (the early stop in section 5 already saves the second pass when it cannot matter).
- Warning: in history the accepted change grew a median of about 15% over the failed attempt. To be 20% under an A result of that size, B must typically end smaller than the failed attempt. The rule is hard to pass.

### 2.7 Which models sit where
- Decision: executor `sonnet` on both sides. One adviser, `opus`, on both sides. Helper `sonnet`, side B only. Scoring reviewer `opus`, one seat. Exact model ids are frozen. No GLM 5.4.
- Reason: today runs two `opus` advisers, which the test rule forbids. The seed brief words the rule as "never two large models in one panel"; the owner's recorded words are "never double up large models in tests" (`~/.claude/projects/-home-coder-workspaces-IronClaude/memory/never-double-large-models-in-tests.md`). One adviser satisfies both readings.
- Rejected: two `opus` advisers (breaks the rule); `opus` plus `haiku` (not today's pair either, and needs the pick step and citation counting in the runner); two `haiku` (a much weaker baseline than today).
- Limit: side A is today's third step with one adviser instead of two. Which model ran past executors is not verified.

### 2.8 What "the same place" means for the counter
- Decision: the same file (from the finding's `at=` field) and the same fault family (`family=`). Line numbers are ignored. The counter reports "due" when a third fix to one place is about to be made.
- The counter is built and tested because the issue's test plan asks for it. The replay does not call it, because every case is already at its third attempt.
- Rejected: same file and line (lines move between attempts); same file only (too coarse); family only (the same kind of fault in unrelated files).

### 2.9 Keeping snapshots safe
- Decision: the first deliverable's script creates local refs `refs/superclaude/exp-subtract-first/<case>/{start,failed,accepted}` for every eligible case, not only drawn ones. The worker implementing this issue runs it once.
- This writes only to the local repository: nothing is pushed, no file enters the diff, GitHub is not touched. The retry steps already hold snapshots this way.
- Rejected: exported copies inside the worktree (lost if the worktree is removed, and large); changing the repository's cleanup setting (affects every worktree); doing nothing.

### 2.10 Deliverables
- See section 7: seven pieces. The first runs alone, three run in parallel, three run in order.
## 3. Requirements

All new files live in `.dev/eval-workspaces/exp-subtract-first/` (called "the workspace" below).

### 3.1 Cases
- FR-1: A script applies the rule in 2.5 to the past ledgers and writes each eligible case with its three snapshot ids. It exits non-zero when fewer than 12 cases can be scored.
- FR-2: It creates the refs of 2.9, and each ref resolves to a tree.
- FR-3: The draw uses the existing `seeded` helper in `src/superclaude/cli/review/decide/eval/runner_env.py`. The same seed gives the same order.
- FR-4: Each case has a three-line goal file (Goal, Why it matters, Not a goal). Each line is a verbatim quote from the original plan with its `path:line`, or "none stated". A check fails on any line not found at that place. A person may edit a goal before the freeze; no agent may change one.

### 3.2 Replay
- FR-5: Each run uses a new temporary directory holding the start snapshot as a new git repository with no remote, no GitHub token and a throwaway home directory. A second read-only copy holds the failed snapshot for the helper and adviser. The accepted snapshot is in neither.
- FR-6: Side A: the adviser receives the AC, constraints, saved second review, the regenerated failed diff and the implementer's approach note if saved. The parent script builds the brief in today's layout (`retry.md`, procedure step 6). The executor rebuilds in the start copy.
- FR-7: Side B: the helper first receives the whole failed diff, the goal file and the AC. It is told the AC wins over any ruling. Its rulings are added to the adviser input and copied verbatim into the brief under "Remove-first rulings:".
- FR-8: With the rulings block removed, the side B adviser prompt and brief template are byte-equal to side A's.
- FR-9: Each ruling row names a `path:line` inside the failed diff, one of the four verdicts and a one-line reason. Unreadable output gets one more request; a second failure makes the run "not accepted".
- FR-10: An adviser answer needs an `outcome:` line and numbered steps, with one more request on failure. A `dispute` answer is recorded as "not accepted".
- FR-11: The fix counter of 2.8 is one function that takes an ordered list of fixes, each with its (file, family) places, and returns the places now due.

### 3.3 Scoring and result
- FR-12: After the executor ends, the runner copies the final files to a scoring copy and only then adds the accepted test files. The reviewer sees the AC, constraints and the diff; it never sees a brief, a ruling or a side name.
- FR-13: Lines added are computed as in 2.6 on the final files, before the accepted tests are added.
- FR-14: Each run writes one record: case, side, repeat, status, reason, test result, reviewer result, total, test and non-test lines, attempts, input and output tokens per session, served model ids, wall time, and the freeze hash.
- FR-15: A run is invalid when a wrong model served it, it read outside its copies, or the model service failed. It is rerun once. A second invalid run excludes the pair: it counts as "not smaller" and is left out of both sides' acceptance totals. A model that times out or produces nothing is "not accepted", not invalid.
- FR-16: Within a pair the side order is seeded. The whole first pass finishes before the second starts.
- FR-17: The result file gives every number per case and per side, the spread (minimum, quartiles, maximum), every invalid or left-out run with its reason, each pass rule line as met or not met, and ends with PASS or FAIL. It refuses to give a verdict if the freeze check fails.

### 3.4 Limits
- NFR-1: The diff touches only the workspace and `.dev/tasks/`, and stays under 1,500 changed lines.
- NFR-2: No installed command, skill, agent or hook changes. A PASS adopts nothing; the owner decides.
- NFR-3: Raw logs and transcripts are ignored by a `.gitignore` inside the workspace. `.dev/tasks/` is never ignored. `superclaude evidence check --range origin/integration...HEAD` passes.
- NFR-4: `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes with no model call and no network. `make test` and `make lint` do not cover `.dev/`, so this command is the only check of the runner.
- NFR-5: No new dependency. No copy of the retry steps' undo function: a fresh directory per run replaces it.
- NFR-6: A replay cannot push or write to GitHub.
## 4. Frozen items and freeze checks

Frozen: the analysis plan (`PLAN.md`), pass rule, seed, run order, case list with snapshot ids, goal files, AC blocks, accepted test file ids, all prompt templates for both sides and the reviewer, model ids, runner code and scorer code.

- A manifest (`frozen/manifest.json`) holds the sha256 of each file, and has two commands, `freeze` and `verify`.
- Before the first scored run: `verify` passes and every snapshot ref resolves. The runner refuses to start a scored run otherwise. The manifest's own hash is noted in the task's progress file under `.dev/tasks/`.
- Each run record carries that hash.
- After the last scored run: `verify` passes again, every record carries the same hash, and it equals the noted one. Otherwise there is no verdict.
- Any change to a frozen item after the first scored run means all scored runs are done again. Old results are never rescored.

## 5. Run plan

One "session" is one model doing one role once. A side A run is adviser, executor and scoring review (3). A side B run adds the helper (4). A pair is 7 sessions.

| Stage | Work | Model sessions |
|---|---|---|
| Test check | accepted tests on the start and accepted snapshots | 0 |
| Reviewer check | accepted and failed snapshot, 14 cases | 28 |
| Pilot | 2 cases, one pair each | 14 |
| First scored pass | 12 pairs | 84 |
| Second scored pass, only if needed | 12 pairs | 84 |

The most is 210 sessions, not counting repeat requests, dropped cases and reruns. A run that stops after the first pass uses 126.

Smallest paid answer: 12 pairs can prove FAIL; PASS needs all 24. No result is estimated for pairs that were not run.

Extrapolation: the pilot measures tokens and wall time per role. Before the freeze, `PLAN.md` states the projected totals (measured median per role times the planned sessions). Token use per session is not known today.

Stop rules:
1. Fewer than 12 cases pass the rule and both checks: stop and say so.
2. A case fails a check: drop it before the freeze and take the next spare.
3. Pilot: any runner fault is fixed before the freeze. If no side is accepted on either pilot case, stop and examine the scorer and runner before spending more.
4. After the first pass: if fewer than 5 of the 12 pairs are "B smaller", 17 of 24 is out of reach. Stop and report FAIL, with all three pass lines measured on 12 pairs and a note why the second pass was not run.
5. More than 3 excluded pairs in one pass: stop, fix, freeze again and rerun every scored run.

## 6. Risks and their effect on the result

| Risk | Effect |
|---|---|
| Accepted tests depend on names or layout of the historical solution | Rejects good smaller changes; may hit B harder, giving a false FAIL. The pilot cannot rule this out. |
| Only 12 cases, and the two repeats of a case are alike | 24 pairs are really nearer 12 independent ones; a PASS can rest on few cases. Read the per-case table. |
| Rulings are only advice, and the failed change is thrown away | The executor may ignore them. A FAIL says nothing about removing code in place. |
| `sonnet` helper judges poorly | Side B looks worse than the idea is: false FAIL. |
| One adviser, no repair, no later attempts | The result is about a simplified third attempt, and acceptance may be lower than in live work. |
| The accepted solution leaks into a run | Both sides copy history and look alike: false FAIL. Guarded by FR-5 and FR-15, which scan for reads but cannot prove none happened. |
| Old snapshots need old dependencies | A case cannot run its tests. It is dropped before the freeze, which shrinks the spare pool. |
| Reviewer check keeps only cases where the reviewer agrees with history | Narrows the cases; applies to both sides equally. |
| Goal lines are quoted selectively | A sharp "Not a goal" line steers the helper. Goals are frozen with their source lines, so the choice can be audited. |
| Snapshots removed before the first deliverable runs | Fewer cases, possibly fewer than 12. |
| Past failures are the hard cases | Says nothing about easy tasks (stated in the issue). |
## 7. Deliverables

Each is meant to take 8 hours or less (a judgement, not a measurement). Tests are written first and fail before the code exists.

### D1. Pin and draw the cases
- Delivers: the case script, refs for all eligible cases, the ordered case list (FR-1 to FR-3).
- Acceptance: every ref resolves to a tree; eligible counts are printed; a second run gives the same order.
- Failing tests: fixture rows that are test-only, halted, ruled on or missing a snapshot are excluded; the draw is stable and keeps at most 2 per plan folder.
- Needs: nothing. Runs first and alone, at once, because of the cleanup risk.

### D2. Counter and remove-first helper
- Delivers: the counter (FR-11), the helper prompt, the ruling format and its parser (FR-9).
- Acceptance: the helper prompt asks for all four verdicts and states that the AC wins.
- Failing tests: "due" on the third fix to one place; not on the second; not for fixes to different places; the parser rejects an unknown verdict and a row with no place in the diff.
- Needs: D1. Parallel with D3 and D4.

### D3. Replay runner
- Delivers: the run directories, both sides' prompts and briefs, session start and run records (FR-5 to FR-8, FR-10, FR-14 to FR-16).
- Acceptance: a dry run with a fake model writes one record per side; one real probe call records its served model id and token counts. No source file settles how the runner starts a model call; this piece decides it, and stops if served ids or tokens cannot be recorded.
- Failing tests: prompts differ only by the rulings block; a run directory has no remote and no accepted files; a read outside the directory marks the run invalid.
- Needs: D1, and D2's ruling format agreed. Parallel with D2 and D4.

### D4. Scorer, result and freeze
- Delivers: line counting, test scoring, reviewer prompt and verdict reading, the result file, `freeze` and `verify` (FR-12, FR-13, FR-17, section 4).
- Acceptance: made-up run records produce the expected verdict and early stop.
- Failing tests: one FAIL case for each pass line and one PASS case; no verdict when a frozen file changed; line counts on a small temporary repository.
- Needs: D1. Parallel with D2 and D3.

### D5. Case pack and checks
- Delivers: goal files, AC blocks, test checks and reviewer checks for 12 scored and 2 pilot cases.
- Acceptance: each case has both check results on file; dropped cases are listed with the reason.
- Failing tests: the goal check rejects a line that is not at its cited place; the test check rejects tests that pass on the start snapshot.
- Needs: D1, D3, D4. Not parallel.

### D6. Pilot and freeze
- Delivers: two pilot pairs, runner fixes, the projected totals, `PLAN.md` and the frozen manifest.
- Acceptance: four pilot runs have complete records; `verify` passes; the hash is noted in the task's progress file.
- Failing test: the runner refuses a scored run without a passing `verify`.
- Needs: D2, D3, D4, D5. Not parallel.

### D7. Scored run and result
- Delivers: the first pass, the second if needed, and the result file ending in PASS or FAIL.
- Acceptance: the freeze check passes after the last run; every pass line is reported; the workspace tests pass; `git diff --name-only origin/integration...HEAD` lists only allowed paths.
- Failing test: the result script gives no verdict while a planned run has no record and no stop rule applies.
- Needs: D6. Not parallel.
