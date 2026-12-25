# Spec: does a "remove first" step give smaller accepted changes? (issue 1670)

Lens: software architect. Written 2026-12-25 against checkout 74166bceb. Status: proposal, not frozen.

## 1. Purpose and result

When a task of `/sc:implement` (the command that carries out a written plan) fails review twice, today's third attempt asks two advisers for a new approach, undoes the failed change and rebuilds from the start. This experiment replays that third attempt on past tasks in two versions:

- **Side A:** today's third attempt.
- **Side B:** the same, with one extra step in front. A read-only helper compares the failed change with a three-line goal and rules on each added part: remove, undo, replace with something smaller, or keep.

The result is one word, PASS or FAIL, with every number behind it. A PASS adopts nothing. The owner decides afterwards, and any adoption is separate work.

**Words used.** "Start snapshot": the saved files on the task's `T<id>: start sha=` ledger line. "Failed snapshot": the saved files on its `retry n=3 step=open checkpoint=` line, which is attempt 2 after any local repair. "Accepted snapshot": the next task's start snapshot. "Pair": one case run once on each side. "Export": a throwaway copy of a snapshot in its own folder with its own new repository.

## 2. Facts the design rests on

- Attempts 3, 4 and 5 each rebuild from the start snapshot (`refs/retry.md:11-13`), so code does not pile up across them. It can pile up across attempt 1, the fix pass and the repair.
- `q0-head` is only the checked-out commit, not the start of a task (`refs/retry.md:28`).
- 42 past code cases are usable. In 36 of 39 comparable cases the accepted change has more added lines than the failed one (median growth about 15%).
- Counted from `case-census.json` for this spec: 21 cases, in 14 plan packages, meet the selection rule in decision 5. At most two per package leaves 20. In those 21 the median growth is about 13%.
- In all 28 cases that meet the rule without its size limit, `review-2.md` has at least one `family=` field, and `review-1.md` exists.
- The alias `opus` resolves here to a gateway pool name (`claude-gw-tier1a`), and `haiku` to another pool (`claude-gw-tier2`). An alias therefore does not say which model answers. The tests must name exact models.
- The guard on this session refused `git archive` and `git pack-objects` when typed in the shell, although both only read. A session under that guard cannot save the snapshots with them.

## 3. Decisions on the ten open questions

**1. What do the rulings act on? Decision: they are extra input to the advisers and to the brief (option a). The rebuild happens as today.**
Reason: this is the wording of the issue ("B puts the remove first step before the advisers"), and it changes exactly one thing, so a difference between the sides has one cause. The runner copies the rulings word for word into a `Do not rebuild:` block of the brief.
Rejected: editing the failed change in place (option b) changes three things at once (no undo, no advisers, new step). Building the brief from the rulings alone (option c) would test "no advisers" as much as "remove first". Both can be added later as a new side.
Known consequence: B always pays for one extra call, so it meets the token line only if the rest of its work gets cheaper.

**2. Where does a replay begin? Decision: at the failed snapshot.**
Reason: both sides share one real history and differ only in the third step. The advisers read an export of the failed snapshot; the executor works in an export of the start snapshot. The live undo code is not needed.
Rejected: starting from attempt 1 adds two attempts of noise and cost before the sides differ.

**3. How far does a replay run? Decision: one third attempt, then scoring. No attempt 4 or 5, and no local repair after attempt 3, on either side.**
Reason: 34 of the 42 usable code cases ended at attempt 3, and attempts 4 and 5 change the advice steps again. Consequence: "attempts to acceptance" can only be reported as "accepted at attempt 3: yes or no". The missing repair can lower acceptance on both sides alike.
Rejected: running to attempt 5 multiplies the cost of exactly the hard cases and blurs the cause.

**4. Who decides "accepted"? Decision: a mix. A run is accepted when (i) all hidden checks of the case pass and (ii) one blind reviewer finds no confirmed blocking fault against the original acceptance criteria.**
- Hidden checks are 2 to 6 pytest checks per case, written before the freeze from the criteria, the blocking findings of `review-2.md` and the accepted snapshot's tests. They may use only names found in the criteria or in the start snapshot, so they do not reward copying the historical solution.
- A case is valid only if its checks all pass on the accepted snapshot and at least one fails on the failed snapshot.
- The reviewer gets the criteria, the plan's constraints and the change under a random code. It is never told that there are sides, advice, rulings or a history. A blocking finding counts only if its quoted anchor is found in the cited file.
Rejected: the historical tests alone (tied to one solution's internal names); a reviewer alone (one model's opinion decides everything); hand-written checks alone (they miss criteria about text and scope).

**5. Which cases, how many, in what order? Decision: 2 pilot cases, then 12 other cases once each, then a second round of the same 12 only if the first is close.**
Selection rule: usable; changed a code file outside `tests/` and also a file under `tests/`; accepted snapshot present; not a batch task; no person's ruling on record; failed change of at most 1,000 added lines. The rule reads nothing about how many attempts history needed, because filtering on that would favour side A.
Order: `seeded("exp-subtract-first", ids)` from `runner_env.py`, id = `<package>/T<task>`, at most two per package. Positions 1 to 12 are the main cases, 13 and 14 the pilot, 15 to 20 the reserves. An invalid case is replaced by the next reserve, with the reason recorded. If the reserves run out, the seven larger cases follow in the same seeded order. With fewer than 12 valid main cases the work stops and says so.
Rejected: hand picking (bias); text-only tasks (no hidden check can run); 12 cases twice from the outset (twice the cost, and a second run of a case says less than a new case).

**6. Does the pass rule survive? Decision: its three lines stay, with exact definitions and a two-round count. See section 6.**
"Lines added" is the sum of the first column of `git diff --no-renames --numstat` from the start snapshot to the final files, over every file the run changed, without `.dev/`. Tests are included. Code lines, test lines and added characters are also reported apart, so that joined lines or dropped tests are visible.
The 20% bar is hard on purpose: with historical growth of about 13%, a B change 20% below A would be about 10% smaller than the failed attempt itself. In history the accepted change was no larger than the failed one in 2 of 21 pool cases.
Rejected: counting only recorded files (a replay may touch others); counting only non-test code (the historical figures include tests).

**7. Which models sit where? Decision: exact ids, the same on both sides.**

| Role | Model id | Seats | Why |
|---|---|---|---|
| Executor | `claude-sonnet-5-6` | 1 | Single seat, not a panel. The executors of the past runs are mostly recorded as `tier=unknown`. |
| Adviser A | `claude-opus-5-6` | 1 of 2 | First model of the pool that today's `opus` alias names. |
| Adviser B | `claude-haiku-5-5` | 1 of 2 | Small model, so the panel holds one large model. |
| Remove-first helper (B only) | `claude-opus-5-6` | 1 | Works alone before the advisers; adds no model that A lacks. |
| Blind reviewer | `gpt-6.1-sol` | 1 | Single seat, another family than the executor. |

Consequence, to be printed in the result: today's step uses two large advisers and this test uses one large and one small, so side A is today's procedure and not today's exact models. No seat is GLM 5.4, and a run served by any model other than the named one is void.
Rejected: two `opus` seats (breaks the test rule); aliases (they do not identify a model); two small advisers (too far from today's step).

**8. What is "the same place"? Decision: same file and same fault family (`at=` path plus `family=`).**
A "fix" is one blocking finding sent to be fixed. Fix 1 comes from `review-1.md` (the fix pass), the next from a `repair-2-*.md` file if there is one, the next from `review-2.md`. The counter says "due" when one place gets its third fix.
Rejected: file and line (line numbers move after each fix); file only (joins unrelated faults); family only (joins distant files). The file-only count is printed beside the main count, for information.
The counter does not choose cases and does not gate a run. It is run on all usable past cases, at no model cost, to report how often it would have said "due".

**9. How are the snapshots kept safe? Decision: one compressed archive per snapshot, saved in the experiment's `private/` folder, which `.gitignore:171` already keeps out of commits. No refs are written.**
Each archive is proven complete: unpacked into a new repository, its tree id must equal the recorded 40-character id. A small list of ids and sha256 values is committed.
Who: the owner or the coordinator's session, because a worker under the launch guard is refused the command. A worker must not hide the command from the guard.
When: first, before any other deliverable. The oldest usable case is from 2026-12-12, so automatic cleanup could remove it from 2026-12-26. The packages of the 20-case pool date from 2026-12-22 or later.
Rejected: refs (a write to a store shared by all worktrees, and the live protocol deletes refs of its own); turning cleanup off (a setting for every worktree).
Limit: `private/` disappears with the worktree. The worktree must stay until the result is accepted.

**10. Deliverables? Decision: nine, in section 9.**

## 4. Structure

One folder, small modules with one job each, and one seam where paid calls happen:

```
.dev/eval-workspaces/exp-subtract-first/
  PLAN.md            analysis plan (frozen)
  run.py             commands: save, prepare, freeze, verify, run, score, report
  cases.py           selection rule, seeded draw, exports, inputs of a case
  counter.py         "same place" counter
  sides.py           the two sides as ordered lists of steps; the one call function
  score.py           line count, hidden checks, pass rule, verdict
  prompts/           remove-first.md, adviser.md, executor.md, reviewer.md
  frozen/            cases.json, goals/, checks/, snapshots.json, manifest.json
  tests/             the runner's own tests
  results.jsonl, results.md
  private/           archives, exports, transcripts, side codes (never committed)
```

Extension point, and the only one: a side is a list of step names. B is A's list with `remove_first` inserted, so a later side is one new list and one new prompt file. There is no plug-in system, no configuration file and no general framework.

Reused by import, not copied: `sha256_file`, `atomic_write`, `run_order`, `seeded`, `redact`, `build_call_env` and `InputGuard` from `src/superclaude/cli/review/decide/eval/runner_env.py`, and `ClaudeProcess` from `src/superclaude/cli/pipeline/process.py`. The `freeze.py` beside the first one belongs to another study; only its idea (a list of sha256 values, then verify) is used.

## 5. Requirements

**Cases and exports**
- **FR-1** `save` writes one archive for each start, failed and accepted snapshot of the 42 usable code cases that still exists, and records id, sha256 and size. It names each missing snapshot and never invents one.
- **FR-2** `prepare` applies the selection rule and the seeded draw of decision 5. Two runs on the same census give the same list.
- **FR-3** An export is a new repository with one commit of the snapshot, no remote and no link to this repository. Its tree id must equal the recorded id, or the case is refused.
- **FR-4** The inputs of a case are the task's text and constraints from its plan, the `Acceptance criteria:` block of `T<id>_brief-3.md` up to `Steps:`, and the reviews, attempt and test output of attempts 1 and 2. The historical `advice-3-*` files, the steps and the `differs-by:` line of brief 3 never reach a run.
- **FR-5** Each goal file has exactly three lines: `Goal:`, `Why it matters:`, `Not a goal:`. After its label, each line is a quote found word for word in the case's plan or source file. When the plan states no non-goal, the line says `none stated`. No agent may change a goal after the freeze; only a person may, and that forces a rerun.

**The two sides**
- **FR-6** Side A runs: two advisers in parallel, the mechanical pick, the brief, one executor run. An answer passes only if it has an `outcome:` line, one row per criterion, a non-empty `differs-by:` and citations that exist. The answer citing more distinct blocking findings of `review-2.md` wins; a tie goes to adviser A.
- **FR-7** If neither answer passes, one further adviser runs on adviser A's model. If that fails too, or a passing answer is a valid `dispute`, the run ends as "not accepted" with that reason, because today's procedure halts there.
- **FR-8** Side B runs the helper first. It has only Read, Grep and Glob. It returns one line per changed block: `remove`, `undo`, `replace` or `keep`, the location, and a reason. `keep` must name a criterion id. `replace` must name the smaller thing.
- **FR-9** The runner refuses a helper answer that misses a block, rules twice on one, or uses another word. One repeat is allowed; its tokens count for B. A second refusal ends the run as "not accepted, reason rulings".
- **FR-10** The rulings go word for word to both advisers and into the brief's `Do not rebuild:` block. The brief says that the criteria win over any ruling.
- **FR-11** Everything else is equal on both sides: prompts, models, turn limit, time limit and inputs. With the same advice, the two assembled briefs differ only in the `Do not rebuild:` block.

**Counter, scoring and records**
- **FR-12** `counter.py` reads the review and repair files of a task and prints, per place, the number of fixes, and `due` on the third. It is not due on the second, nor for three fixes in three places.
- **FR-13** Hidden checks run after the executor has ended, in a copy of the final files, never in the executor's folder.
- **FR-14** The reviewer sees only the random code of a run. The table that links codes to sides stays in `private/` and is read only by `score`, after all runs of a round are finished.
- **FR-15** Every run adds one line to `results.jsonl`: case, side, round, accepted, reason, lines added (total, code, tests), characters added, tokens by kind (input, cache write, cache read, output) and by role, wall time, model served per call, and state (`valid`, `void` or `failed`).
- **FR-16** `report` writes `results.md` with every pair, the median and the spread (smallest, quartiles, largest) of each measure, every failed, void or replaced run with its reason, every pass line with its number, and one last word: PASS or FAIL.
- **FR-17** `run` can be started again after a crash. It repeats no finished run and never overwrites a result line.

**Non-functional**
- **NFR-1 Scope.** Only `.dev/eval-workspaces/exp-subtract-first/` and `.dev/tasks/` change. The experiment folder stays under 1,300 lines, hidden checks included, to leave room below the limit of 1,500. If task packages push the total above it, the worker stops and asks.
- **NFR-2 No leak.** A run gets a private home folder, no code-hosting credentials and no mention of this checkout's path. Afterwards its transcript is searched for paths outside its export. Any read of this checkout, the hidden checks or `private/` makes the run void.
- **NFR-3 Old code only.** Tests in an export must import the export's own package. The runner checks the import location first, because an installed copy on this machine may already contain the accepted solution.
- **NFR-4 Models.** Requested and served model ids are both recorded. A run in which another model served any call is void.
- **NFR-5 Small code.** No new dependency. Paid calls pass through one function that tests replace with a fake, so the whole runner can be tried at no cost.
- **NFR-6 Evidence.** Transcripts and archives stay out of the commit. `superclaude evidence check --range origin/integration...HEAD` passes.

## 6. Measures and pass rule

A pair counts as **smaller** only if B was accepted and B's lines added are below A's. A's size is used whether or not A was accepted. Every planned pair counts; none is dropped for a bad result. All three lines must hold:

1. **Accepted:** B is accepted in at least as many runs as A.
2. **Smaller:** the count below is reached, and the median cut in lines added is at least 20% over the pairs where both were accepted. With fewer than 6 such pairs per 12, this line is not met.
3. **Tokens:** the median of (tokens of B divided by tokens of A) is at most 1.00 over the same pairs. Tokens are the sum of all four kinds over all calls of the third attempt, helper included, scoring excluded. Tokens per accepted result (all tokens of a side divided by its accepted runs) is reported beside it.

| After round | Pairs smaller | What happens |
|---|---|---|
| 1 (12 pairs) | 10 or more | PASS if all other lines hold, else FAIL. Stop. |
| 1 (12 pairs) | 8 or 9 | If any other line fails: FAIL, stop. Else run round 2. |
| 1 (12 pairs) | 7 or fewer | FAIL. Stop. |
| 2 (24 pairs) | 17 or more | PASS if all other lines hold over the 24 pairs, else FAIL. |
| 2 (24 pairs) | 16 or fewer | FAIL. |

Why these numbers (calculated, treating pairs as independent): if each pair were a coin toss, the size count would be reached by luck in 3.9% of experiments, against 3.2% for the issue's 17 of 24. If B were truly smaller and accepted in 75% of pairs, it would be reached in 73%, against 77%. So the strength is nearly the same, and more than half of such experiments stop after 12 pairs. Two rounds of one case are not fully independent, so the true chance of luck is somewhat higher; the report must say so.
The issue allows the plan to change its numbers before the freeze, never after. `PLAN.md` must name the change from "24 pairs" to "12, then 24 if close".

## 7. Freeze

**Frozen items:** `PLAN.md` (pass rule, limits, models, line counting, stop rules), `cases.json` with the draw and the replacement order, all goals, hidden checks and prompts, `snapshots.json`, and the code that decides anything (`run.py`, `cases.py`, `sides.py`, `score.py`). The hashes of the reused `runner_env.py` and `process.py` are recorded too.

- `freeze` writes `frozen/manifest.json` with the sha256 of each item and one overall hash. It is committed before the first scored run.
- `run` calls `verify` before every run and refuses to start on any difference. `score` and `report` do the same.
- After the last run, `verify` runs once more, and `results.md` prints the overall hash from before and after.
- If a frozen item must change after the first scored run, all scored runs are done again under a new freeze. The old lines are kept, marked `superseded`, and never scored again.
- The pilot runs before the freeze and is never scored. It may lead to fixes in the runner, the prompts and the limits. It may not change the pass rule, the selection rule or the draw, which are written down before it.

## 8. Run plan

One pair needs 9 calls when nothing is repeated: 4 for A (two advisers, executor, reviewer) and 5 for B.

| Stage | Runs | Calls | Purpose |
|---|---|---|---|
| Dry run with fake calls | 4 | 0 | The whole path works, from export to verdict. |
| Pilot: 2 cases, both sides | 4 | 18, plus 4 reviewer trials | Finds faults and measures size. Not scored. |
| Round 1: 12 cases, both sides | 24 | 108 | The smallest run that can answer the question. |
| Round 2: the same 12, only if close | 24 | 108 | Settles 8 or 9 of 12. |

**Reviewer trial.** In the pilot, the blind reviewer also grades the accepted and the failed snapshot of both cases. All four grades must be right. If not, the reviewer is reported but no longer decides, "accepted" rests on the hidden checks alone, and `PLAN.md` says so before the freeze.
**Sizing.** Before round 1, print the expected tokens and wall time: the median pilot pair times 12, plus a quarter as margin. No figure is given here, because none has been measured.
**Order.** The sides of one case run directly after each other, in the seeded order of `run_order`, so both meet the same service conditions.
**Extrapolation.** The result covers code tasks with tests that failed review twice and whose failed change is within the size limit used. For these, report the share of smaller pairs with a 95% range and the median cut with its spread. For later attempts and easy tasks, say "not tested".

**Stop rules**
1. Fewer than 12 valid main cases: stop and report.
2. A pilot run cannot finish because of the runner: fix and repeat the pilot, at most twice, then stop and report.
3. A void or service-failed run is repeated once. If the repeat also fails that way, a B run counts as not accepted, and an A run makes the pair "not smaller". Both are listed.
4. More than 4 void or service-failed runs in a round: pause. A fault in a frozen item means a new freeze and a full rerun.
5. The table of section 6 decides whether round 2 runs. Nobody may add a round 3.
6. A run that reaches its turn or time limit is "not accepted, reason limit", and is not repeated.

## 9. Deliverables

Each is cut to fit the limit of about 8 hours; the sizes are judgments, not measurements. Tests are seen to fail before the code exists. All run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`, because `make test` does not reach `.dev/`.

**D1. Save the snapshots:** `save`, the archives and `snapshots.json`. Needs: a person or the coordinator's session to run `save`. Parallel with D3 and D5.
- Acceptance: every snapshot of the 42 cases that still exists has an archive; each restored tree id equals the recorded id; no archive shows as a file to commit.
- Failing-first tests: a small snapshot survives the round trip with the same tree id, including an executable file and a file its ignore rules would skip; a missing snapshot is named; a damaged archive is refused.

**D2. Cases and exports:** `cases.py`. Needs: D1. Parallel with D3 and D5.
- Acceptance: 12 main, 2 pilot and 6 reserve cases from the census; each export passes the import check of NFR-3; no historical advice in any input.
- Failing-first tests: the draw is the same twice; a third case from one package is left out; text after `Steps:` never appears in the inputs; an export has no remote.

**D3. Counter:** `counter.py` and a table over the usable past cases. Needs: nothing. Parallel with all others.
- Acceptance: FR-12 holds; the table shows the file-only count beside the main count.
- Failing-first tests: due on the third fix to one place; not due on the second; not due for three places; a finding without `family=` is listed as "unknown place" and matches nothing.

**D4. The two sides:** `sides.py`, the four prompts, the call function and `run`. Needs: D2. Parallel with D3, D5, D6a and D6b.
- Acceptance: a dry run of both sides finishes at no cost; FR-6 to FR-11 hold; a restart repeats nothing.
- Failing-first tests: B's step list is A's plus `remove_first`; only the `Do not rebuild:` block differs; a ruling list with a missing block is refused; a tie picks adviser A; a wrong served model, or a transcript that reads this checkout, makes the run void.

**D5. Freeze, score and report:** `score.py`, `freeze`, `verify` and `report`. Needs: nothing, since it works on invented results. Parallel with D1 to D4.
- Acceptance: invented results for each row of the table in section 6 give the stated outcome; a one-byte change to any frozen item blocks `run` and `report`.
- Failing-first tests: 10, 9, 8 and 7 smaller pairs of 12; 17 and 16 of 24; B not accepted is never "smaller"; five both-accepted pairs fail line 2; a ratio of 1.00 passes and 1.01 fails; `.dev/` files are not counted and new files are.

**D6a and D6b. Goals and hidden checks:** seven cases each. Need: D2. Parallel with each other, D3, D4 and D5.
- Acceptance: every goal line passes the word-for-word test; every check passes on the accepted snapshot and at least one per case fails on the failed snapshot; a second person or agent confirms that the checks use only names from the criteria or the start snapshot.
- Failing-first tests: the failure on the failed snapshot is itself the proof; a goal with a changed word is refused.

**D7. Pilot:** 4 unscored runs, the reviewer trial and the sizing figures. Needs: D4, D5, D6a, D6b. Not parallel.
- Acceptance: all four runs end in a recorded state; served models match; tokens by kind are present for every call; the reviewer's role is decided; the forecast for round 1 is printed.
- Failing-first tests: each fault found gets a test that fails before its fix.

**D8. Freeze, run and result:** the committed manifest, round 1, round 2 if the table says so, `results.jsonl` and `results.md`. Needs: D7. Not parallel. Machine waiting time is outside the 8-hour cut.
- Acceptance: the hash is the same before and after; every planned run has a line; every pass line has a number; the last word is PASS or FAIL; only the allowed folders changed; `make test`, `make lint` and `make verify-sync` still pass.
- Failing-first tests: `report` gives no verdict while a planned run is missing or `verify` fails.

## 10. Risks

| Risk | What it would do to the result | Guard |
|---|---|---|
| Snapshots are removed before D1 | Fewer cases, or none; the work stops | D1 first; missing ones named |
| A run reads the accepted code in this checkout or an installed copy | Both sides look too good and too alike; a real effect is hidden | NFR-2, NFR-3, void runs |
| Hidden checks copy the historical solution | Good but different changes are rejected, perhaps unevenly | Names rule, second check, written before any run |
| B drops something the checks do not test | False PASS | Blind reviewer; test and code lines reported apart |
| The reviewer is erratic | Random rejections hide a real effect | Reviewer trial before the freeze |
| The helper call costs more than it saves | FAIL on tokens although changes are smaller | Each line is reported; helper tokens shown alone |
| One small adviser is weaker than today's second one | Fewer accepted runs on both sides; A is not exactly today's step | Same on both sides; stated in the result |
| Two rebuilds of one case differ widely by chance | A true effect is missed | 12 different cases; round 2 when close |
| Two cases can share a plan package | Slightly less evidence than 12 separate cases | Cap of two; package shown per pair |

## 11. Out of scope

Any change to an installed command, skill, agent or hook; a change to the number of attempts; document-only tasks; plan reviews in `/sc:workflow`; a third side; a general experiment framework; adoption after a PASS.

## 12. Not verified

- That the exact model ids can be started through the gateway, and that the served id and all token kinds appear in the output (D7 settles this).
- That old exports can build their test environment (D2), and that every archive restores to the same tree id (D1). No archive was made for this spec.
- That 12 of the 20 pool cases can get valid hidden checks (D6a, D6b). A case whose attempt 2 failed only on wording cannot.
- Which model carried out each past task: the ledgers mostly record `tier=unknown`.
