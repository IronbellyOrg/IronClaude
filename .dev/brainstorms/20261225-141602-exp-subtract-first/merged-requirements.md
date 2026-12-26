# Spec: does a "remove first" step give smaller accepted changes? (issue 1670)

Merged specification, 2026-12-25. Base: the software architect draft (`variant-1-opus-architect.md`), written against checkout 74166bceb. It was changed by the 21 planned changes of `refactor-plan.md`. Status: proposal, not frozen. Two owner decisions are open (section 3).

The comment under each heading says where the section comes from: "Base" is the architect draft, "Variant 2" and "Variant 3" are the two other drafts in this folder, and "Change N" is a numbered change of `refactor-plan.md`.

## In plain words
<!-- Source: new section, written for the merge from Changes 7, 8, 11 -->

Background: when a task of `/sc:implement` (the command that carries out a written plan) fails review twice, its third attempt asks two advisers and rebuilds. This experiment replays that third attempt on 12 past tasks, twice each, as side A (today's step) and side B (the same step plus a "what can be removed" rulings block). It ends in PASS or FAIL. A PASS adopts nothing.
What each answer does: two decisions are open (section 3). Nothing is frozen and no scored run starts until both are answered.
- D-PASS (the pass rule), answer (a), keep the issue's line: B must be accepted at least as often as A. A truly equal B then fails that line about four times in ten.
- D-PASS, answer (b), allow one pair (recommended): B may be accepted in one pair fewer than A.
- D-PASS, answer (c), a third result: the result may read "inconclusive" when the size lines hold and only the acceptance line fails by at most 2.
- D-PASS, every answer: also says yes or no to counting size only over pairs where both sides are accepted (the issue's "17 of 24" becomes the same share of those pairs).
- D-MODELS (the model seats), yes to the table: the six model ids of section 3 each get one real trial call and are then frozen.
- D-MODELS, other ids: the owner names them, and each gets its own trial call.
- D-MODELS, the fixer question: yes lets the repair fixer run as the executor's seat on the same model. No means another model must be named for the fixer.
Risks: the pass rule is the verdict, so a wrong choice gives a wrong verdict. The model ids are not yet shown to start. Every model call is a paid run.

## 1. Purpose and result
<!-- Source: Base (original, modified), Changes 3, 5; terms from the plan's overview -->

When a task of `/sc:implement` fails review twice, today's third attempt asks two advisers for a new approach, undoes the failed change and rebuilds from the start. This experiment replays that third attempt on past tasks in two versions:

- **Side A:** today's third attempt.
- **Side B:** the same, with one extra step in front. A read-only helper compares the failed change with a three-line goal and rules on each added part: remove, undo, replace with something smaller, or keep.

The result is one word, PASS or FAIL, with every number behind it. A PASS adopts nothing. The owner decides afterwards, and any adoption is separate work.

**Words used.**
- "Start snapshot": the saved files on the task's `T<id>: start sha=` ledger line (`T<id>` is the task's number in its plan).
- "Failed snapshot": the saved files on its `retry n=3 step=open checkpoint=` line, which is attempt 2 after any local repair.
- "Accepted snapshot": the next task's start snapshot.
- "Export": a throwaway copy of a snapshot in its own folder with its own new repository.
- "Plan package": the folder of one past plan, with its ledger and saved reviews.
- "Pair": one case run once on side A and once on side B.
- "Hidden checks": the tests that decide "accepted" and that neither side can see.
- "Hidden judge": the reviewer that neither side sees.
- "In-run reviewer": the review inside the third attempt. It can trigger one repair. It does not decide "accepted".
- "Both-accepted pair": a pair where the hidden checks and the hidden judge accept both sides.
- "Rulings block": the helper's rulings, copied word for word into side B's brief under the label `Do not rebuild:`.
- "Broken run": a run that failed for a technical cause on the closed list in section 10. "Left-out pair": a pair removed from both sides because a run in it broke twice.

## 2. Decisions
<!-- Source: Variant 2, section 2 (layout), merged per Change 1; content per Changes 2 to 21 -->

Each line gives the decision and the option that was rejected. The detail is in the section named.

1. **What the rulings act on.** They are extra input to the advisers and to the brief, and the rebuild happens as today (section 5.1). Rejected: editing the failed change in place, and building the brief from the rulings alone.
2. **Where a replay begins.** At the failed snapshot (section 5.2). Rejected: starting from attempt 1.
3. **How far a replay runs.** One third attempt. When its in-run review fails and today's limit holds, each side gets today's one repair and one fresh re-review (section 5.3). Rejected: no repair on either side (the base draft), and running on to attempts 4 and 5.
4. **Who decides "accepted".** Hidden checks taken from the tests of the historical accepted snapshot, plus the hidden judge, with a validity gate per case (section 5.4). Rejected: 2 to 6 hand-written checks per case as the source (the base draft), the tests alone, and the judge alone.
5. **Which cases.** A fixed rule, at most two cases per plan package, no line limit, then a seeded draw: 12 scored, 2 pilot, 8 reserves (section 5.5). Rejected: a 1,000-line limit on the failed change (the base draft), one case per package, and hand picking.
6. **Run size and stopping.** 12 scored cases, each run twice with different seeds: 24 pairs. No early PASS. The run stops with FAIL as soon as PASS cannot be reached (section 8). Rejected: an early PASS at 10 of 12, and a second round only when the first is close.
7. **What "B smaller" means (open, D-PASS).** Size is compared only over both-accepted pairs (section 8). Rejected: counting a win against a rejected A, because a rejected change is no size baseline.
8. **The acceptance line (open, D-PASS).** Recommended: B may be accepted in one pair fewer than A (section 3). Not recommended, still the owner's to choose: keeping the issue's line unchanged, or a third result "inconclusive".
9. **The token line.** The median of B's tokens against the median of A's tokens, over the both-accepted pairs (section 8). Rejected: the median of a per-pair ratio as the judged line.
10. **Which lines are counted.** Every file the side created or changed, including delivered files under `.dev/` (section 5.6). Rejected: leaving out `.dev/`.
11. **Model seats (open, D-MODELS).** Exact model ids, each model in one seat only (sections 3 and 5.7). Rejected: Opus as both adviser and helper, one adviser only, and aliases.
12. **The "same place" counter.** Same file and same fault family, as a pure function that can answer "unknown" (section 5.8). Rejected: file and line, file only, and family only.
13. **Where the cases are kept.** The coordinator's local refs protect the snapshots now. Archive files with recorded hashes follow, with a second copy outside the worktree (section 5.9). Rejected: archives inside the worktree as the only protection, refs written by a worker, and turning cleanup off.
14. **Pilot.** Two cases, both sides, never scored. It must show one removal that the final files follow (section 10). Rejected: scoring the pilot cases.
15. **Broken runs.** A closed list of four technical causes. One rerun, then the pair is left out. More than 3 left-out pairs gives no verdict (section 10). Rejected: treating any interruption as a FAIL, and counting a broken B run as "not accepted".
16. **Hidden judge trial.** All 14 selected cases, 28 grades, at most 2 misses (section 10). Rejected: a trial on the two pilot cases only (the base draft), and dropping the cases the judge gets wrong.
17. **Freeze.** Every file the runner, the scorer and the checks read is hashed, and an unlisted input stops the runner (section 9). Rejected: a freeze that lists only some of the inputs.
18. **Checks before paid calls.** Old tests are run with no model on every selected case, and one real probe call per model id shows the served id and the token figures (section 10). Rejected: finding these faults during the pilot.
19. **What the result may claim.** Only the frozen configuration, with every difference from today's live step stated (section 10). Rejected: calling side A an exact replay of today's live step.
20. **Paid runs.** Every model call is a paid run. Each paid stage is started by the coordinator or on its word, and is sized first (section 10). Rejected: a paid stage that was not sized first.
21. **Deliverables.** Eight, in section 11. Rejected: the base draft's nine.

## 3. Open decisions for the owner
<!-- Source: refactor-plan.md, Changes 7, 8, 11 (stated as the plan states them) -->

Nothing is frozen until both decisions below are answered. Until then this specification states the recommended value and marks it open.

### D-PASS: the pass rule

D-PASS is the name of the owner's decision on the pass rule. It has two parts.

**Part 1, the size line.** Size is compared only over both-accepted pairs. Let n be the number of both-accepted pairs and w the number of those where B has strictly fewer added lines than A. The size line holds when n >= 10 and w x 24 >= 17 x n. This changes the issue's "17 of 24" to the same share of both-accepted pairs. The issue allows changing its numbers before the freeze (`.dev/issues/1670/issue-body.md:47`), and the owner must see the change first.

**Part 2, the acceptance line.** The issue's line "B accepted at least as often as A" fails a truly equal B about four times in ten. Options:

- (a) Keep the line unchanged.
- (b) Allow one pair: accepted(B) >= accepted(A) minus 1.
- (c) Add a third result "inconclusive" when the size lines hold and only this line fails by at most 2.

**Owner answer (D-PASS).** The owner answered in chat to the coordinator on 2026-12-25 at 21:16 UTC, in these words: "1670 - your recommendation is approved. one fewer pairs". The recommendation put to the owner was the one-pair allowance: option (b) for the acceptance line, and size compared only over both-accepted pairs (part 1). Both parts are therefore decided. Deliverable 3 builds this rule, reads its values from the file the freeze locks, and prints the chance figures before the freeze.

Recommended: (b). Whatever is chosen, deliverable 3 (section 11) computes and prints the chance that the whole rule passes a truly better B and a truly equal B, and that figure is in the frozen plan.

### D-MODELS: the model seats

D-MODELS is the name of the owner's decision on which model sits in which seat. The rules in section 5.7 are settled. The seats below are recommended. Each id must be confirmed by one real probe call before the freeze.

| Seat | Sides | Recommended id | Why |
|---|---|---|---|
| Executor, and repair fixer as the same builder seat | A, B | claude-sonnet-5-6 | Mid-size builder, as two drafts chose |
| Adviser a | A, B | claude-opus-5-6 | Today's first adviser |
| Adviser b | A, B | gpt-6.1-sol | Today's step intends a second family (`retry.md` "Model ladder"); fallback claude-haiku-5-5 if the id cannot be started |
| Removal helper | B | claude-fable-5-2 | Large, holds no other seat |
| In-run reviewer and re-reviewer (one seat, fresh session each) | A, B | gpt-6.1-terra | Different from the hidden judge |
| Hidden judge | outside | grok-4-7 | Gave no advice, reviewed nothing in-run |

Open for the owner: whether the repair fixer counts as the executor's seat, and whether these ids are the ones wanted.

## 4. Facts the design rests on
<!-- Source: Base (original, modified), Changes 6, 13 -->

- Attempts 3, 4 and 5 each rebuild from the start snapshot (`refs/retry.md:11-13`), so code does not pile up across them. It can pile up across attempt 1, the fix pass and the repair.
- `q0-head` is only the checked-out commit, not the start of a task (`refs/retry.md:28`).
- 42 past code cases are usable. In 36 of 39 comparable cases the accepted change has more added lines than the failed one (median growth about 15%).
- Measured with the selection rule of section 5.5, as recorded in `frozen/cases.json`: 28 cases are eligible before the cap. Two of them (`TASK-WF-planInput2-20261225-073144/T1` and `/T2`) are left out because they are not on the protected snapshot list, and 22 remain after the cap of two per plan package. The case script recomputes these numbers.
- Counted for the base draft, over 28 cases chosen by its slightly different rule: `review-2.md` has at least one `family=` field, and `review-1.md` exists. This was not recounted for the cases of section 5.5.
- The alias `opus` resolves here to a gateway pool name (`claude-gw-tier1a`), and `haiku` to another pool (`claude-gw-tier2`). An alias therefore does not say which model answers. The tests must name exact models.
- The guard on the worker session refused `git archive` and `git pack-objects` when typed in the shell, although both only read. A session under that guard cannot save the snapshots with them.
- The coordinator protected the snapshots on 2026-12-25 at 14:42Z: one local ref per snapshot id under `refs/keep/exp-1670/<id>`, 115 refs for the 115 different ids of the 42 listed cases (`.dev/issues/1670/worker-spec/snapshot-list.tsv`). Before that nothing held them. The oldest usable case is from 2026-12-12, so automatic cleanup could have removed it from 2026-12-26.

## 5. The decisions in detail
<!-- Source: Base (original, modified), Changes 3, 4, 5, 6, 10, 11, 12, 13; Variant 2, section 2 and Variant 3 where a change names them -->

The ten subsections follow the ten open questions of the seed brief.

### 5.1 What the rulings act on

Decision: they are extra input to the advisers and to the brief. The rebuild happens as today.

Reason: this is the wording of the issue ("B puts the remove first step before the advisers"), and it changes exactly one thing, so a difference between the sides has one cause. The runner copies the rulings word for word into the rulings block of the brief.

Rejected: editing the failed change in place changes three things at once (no undo, no advisers, new step). Building the brief from the rulings alone would test "no advisers" as much as "remove first". Both can be added later as a new side.

Known consequence: B always pays for one extra call, so it meets the token line only if the rest of its work gets cheaper.

### 5.2 Where a replay begins

Decision: at the failed snapshot.

Reason: both sides share one real history and differ only in the third step. The advisers read an export of the failed snapshot. The executor works in an export of the start snapshot. The live undo code is not needed.

Rejected: starting from attempt 1 adds two attempts of noise and cost before the sides differ.

### 5.3 How far a replay runs

Decision: one third attempt with today's one repair, then scoring.

- After the executor ends, the in-run reviewer reviews the result.
- If that review fails and today's limit holds, the side gets today's one in-place repair. Today's limit: at most 5 fault families and at most 2 files named by findings (`refs/retry.md:159`).
- After the repair, one fresh re-review runs. There is no second repair and no attempt 4 or 5, on either side.
- The fixer is given the side's own brief. On side B it therefore sees the rulings block, and on side A it does not. This is recorded per run.
- If the limit does not hold, no repair runs and the executor's files are the side's final files.
- The in-run review only decides whether the repair runs. "Accepted" is decided by the hidden checks and the hidden judge (section 5.4).

Reason: 34 of the 42 usable code cases ended at attempt 3, and attempts 4 and 5 change the advice steps again. The repair is part of today's third attempt, so leaving it out would move both sides away from today's step and could lower acceptance on both.

Consequence: "attempts to acceptance" can only be reported as "accepted at attempt 3: yes or no", with a note whether the repair ran.

Rejected: no repair on either side (the base draft). Running to attempt 5 multiplies the cost of exactly the hard cases and blurs the cause.

### 5.4 Who decides "accepted"

Decision: a mix. A run is accepted when (i) all hidden checks of the case pass and (ii) the hidden judge finds no confirmed blocking fault against the original acceptance criteria.

- **Source of the hidden checks:** the tests of the historical accepted snapshot.
- **Names rule:** any test that depends on a name that exists only in the historical solution is removed. A check may use only names found in the criteria or in the start snapshot, so the checks do not reward copying the historical solution.
- **Hand-written checks:** a check is written by hand only where a criterion has no check. Each case keeps a map from each criterion to its check.
- **Validity gate:** a case is valid only if (a) the checks and the hidden judge both accept the historical accepted snapshot, and (b) every blocking fault of the historical second review is rejected by a named check or by the hidden judge when run on the failed snapshot.
- An invalid case is replaced by the next reserve before the freeze, with the reason recorded.
- **The hidden judge** gets the criteria, the plan's constraints and the change under a random code. It is never told that there are sides, advice, rulings or a history. A blocking finding counts only if its quoted anchor is found in the cited file.

Rejected: 2 to 6 hand-written checks per case as the source (the base draft), because that is new writing for every case and a new source of bias. The historical tests alone, unfiltered, are tied to one solution's internal names. A judge alone means one model's opinion decides everything.

### 5.5 Which cases, how many, in what order

Decision: 12 scored cases, each run twice with different seeds, after a pilot on 2 other cases.

Selection rule. A case is eligible when:
- source code changed,
- the accepted snapshot exists and has tests,
- there is no halt and no person's ruling in its history,
- the start and failed snapshots exist.

"Source code changed" means that a recorded file ends in `.py`, `.sh`, `.js` or `.ts` and is not under `tests/`; such a script counts as source code wherever it lies, also under `.dev/` (coordinator decision of 2026-12-25 on review finding M1 of pull request 1901: each case that passes only through such a script also changed a file under `tests/`, so a hidden check can run, and the cases stay as drawn).

At most two cases come from one plan package. There is no line limit. The rule reads nothing about how many attempts history needed, because filtering on that would favour side A.

Measured, as recorded in `frozen/cases.json`: 28 eligible before the cap, two of them left out because they are not on the protected snapshot list, 22 after the cap.

Order: `seeded("exp-subtract-first", ids)` from `runner_env.py`, where id = `<package>/T<task>`. The draw orders the 22. Positions 1 to 12 are scored, 13 and 14 are the pilot, 15 to 22 are the reserves. An invalid case is replaced by the next reserve, with the reason recorded. With fewer than 12 valid cases after the reserves, the work stops and reports. No case is ever invented.

Rejected: a 1,000-line limit on the failed change (the base draft), because large changes may benefit most. One case per package, because the pool is too small. Hand picking (bias). Text-only tasks (no hidden check can run). Scoring the pilot cases, because the runner is fixed on them.

### 5.6 The pass rule and how "lines added" is counted

Decision: the issue's three lines stay, with exact definitions. See section 8. Two of them are open under D-PASS.

"Lines added" is the number of lines added between the start snapshot and the side's final files. It is the sum of the first column of `git diff --no-renames --numstat`, over every file the side created or changed. Delivered files under `.dev/` are included. Binary files and the experiment's own run records are excluded. Tests are included. Code lines, test lines and added characters are also reported apart, so that joined lines or dropped tests are visible.

The 20% bar is hard on purpose. In history the accepted change grew a median of about 15% over the failed attempt. To be 20% under an A result of that size, B must typically end smaller than the failed attempt itself.

Rejected: leaving out `.dev/` (the base draft), because a delivered file there is part of the change and leaving it out would reward moving work into uncounted files. Counting only recorded files (a replay may touch others). Counting only non-test code (the historical figures include tests).

### 5.7 Which models sit where

Decision: exact ids, the same on both sides. The recommended seats are in the table of section 3 and are open under D-MODELS. These rules are settled:

- Exact model ids, never aliases.
- The served id is recorded for every call. A wrong served id makes the run broken.
- Two advisers and today's pick step.
- One executor, the same on both sides.
- The hidden judge and the in-run reviewer are different models, and neither gives advice.
- No seat is GLM 5.4.
- No large model sits in two seats.

Consequence, to be printed in the result: today both advisers run on `opus`, because no route to a second model family is verified. This test puts another model in the adviser b seat. Side A is therefore today's procedure and not today's exact models.

Rejected: Opus as both adviser and helper (the base draft), because that is the same large model in two seats. One adviser only, because it moves side A away from today's step. Two `opus` adviser seats (breaks the test rule). Aliases (they do not identify a model).

### 5.8 What "the same place" means

Decision: same file and same fault family (`at=` path plus `family=`).

A "fix" is one blocking finding sent to be fixed. Fix 1 comes from `review-1.md` (the fix pass), the next from a `repair-2-*.md` file if there is one, the next from `review-2.md`.

The counter is a pure function. Given the task's review files and its chain of saved trees, it returns the number of earlier fixes for the same file and fault family. It returns "unknown" when a review or a tree is missing. It says "due" when one place is about to get its third fix. "Unknown" never triggers anything.

The counter does not choose cases, does not gate a run and is not called by the replay. Its figure is reported per case. It is also run on all usable past cases, at no model cost, to report how often it would have said "due". The file-only count is printed beside the main count, for information.

Rejected: file and line (line numbers move after each fix). File only (joins unrelated faults). Family only (joins distant files).

### 5.9 How the snapshots are kept safe

Decision: three layers.

1. **Refs, done.** The coordinator's local refs under `refs/keep/exp-1670/<id>` hold every snapshot of the 42 listed cases (section 4). The refs are local, never pushed, and removed when the experiment ends.
2. **Archives.** Deliverable 1 saves each selected case's three snapshots as archive files in the ignored folder `.dev/eval-workspaces/exp-subtract-first/private/`. "Selected" means the 12 scored and 2 pilot cases, and a reserve once it is taken. The sha256 of each archive is recorded in the committed manifest. Each archive is proven complete: unpacked into a new repository, its tree id must equal the recorded 40-character id.
3. **Second copy.** The coordinator keeps a second copy of the archives outside the worktree.

Who runs the export: the worker's session. If it is refused the read commands needed for the export, the coordinator runs the export script. A worker must not hide a command from the guard.

Rejected: archives inside the worktree as the only protection (the base draft), because `private/` disappears with the worktree. Refs written by a worker, because a worker may not write refs. The coordinator did. Turning cleanup off (a setting for every worktree).

### 5.10 Deliverables

Decision: eight, in section 11. Rejected: the base draft's nine.

## 6. Structure
<!-- Source: Base (original, modified), Changes 3, 17 -->

One folder, small modules with one job each, and one seam where paid calls happen:

```
.dev/eval-workspaces/exp-subtract-first/
  PLAN.md            analysis plan (frozen)
  run.py             commands: save, prepare, freeze, verify, run, score, report
  cases.py           selection rule, seeded draw, exports, inputs of a case
  counter.py         "same place" counter
  sides.py           the two sides as ordered lists of steps; the one call function
  score.py           line count, hidden checks, pass rule, verdict
  prompts/           one file per prompt or template: helper, advisers, pick, brief,
                     executor, in-run review, fixer, hidden judge
  frozen/            cases.json, goals/, checks/, snapshots.json, manifest.json,
                     and the copied passages of retry.md and qa.md
  tests/             the runner's own tests
  results.jsonl, results.md
  private/           archives, exports, transcripts, side codes (never committed)
```

Extension point, and the only one: a side is a list of step names. B is A's list with `remove_first` inserted, so a later side is one new list and one new prompt file. There is no plug-in system, no configuration file and no general framework.

Reused by import, not copied: `sha256_file`, `atomic_write`, `run_order`, `seeded`, `redact`, `build_call_env` and `InputGuard` from `src/superclaude/cli/review/decide/eval/runner_env.py`, and `ClaudeProcess` from `src/superclaude/cli/pipeline/process.py`. The `freeze.py` beside the first one belongs to another study. Only its idea (a list of sha256 values, then verify) is used.

## 7. Requirements
<!-- Source: Base (original, modified), Changes 3, 4, 8, 9, 10, 12, 13, 14, 15, 18, 19, 20, 21; Variant 3 for the network rule -->

"FR" means functional requirement. "NFR" means non-functional requirement. FR-1 to FR-17 and NFR-1 to NFR-6 keep the base draft's numbers. FR-18 to FR-24 and NFR-7 are new.

**Cases and exports**
- **FR-1** `save` writes one archive for the start, failed and accepted snapshot of each selected case (section 5.9), into `private/`. It records id, sha256 and size in the committed manifest. It names each missing snapshot and never invents one.
- **FR-2** `prepare` applies the selection rule and the seeded draw of section 5.5. It recomputes and prints the number of eligible cases before and after the cap. Two runs on the same census give the same list.
- **FR-3** An export is a new repository with one commit of the snapshot, no remote and no link to this repository. Its tree id must equal the recorded id, or the case is refused.
- **FR-4** The inputs of a case are the task's text and constraints from its plan, the `Acceptance criteria:` block of `T<id>_brief-3.md` up to `Steps:`, and the reviews, attempt and test output of attempts 1 and 2. The historical `advice-3-*` files, the steps and the `differs-by:` line of brief 3 never reach a run.
- **FR-5** Each goal file has exactly three lines: `Goal:`, `Why it matters:`, `Not a goal:`. After its label, each line is a quote found word for word in the case's plan or source file. When the plan states no non-goal, the line says `none stated`. No agent may change a goal after the freeze. Only a person may, and that forces a rerun.

**The two sides**
- **FR-6** Side A runs: two advisers in parallel, today's pick, the brief, one executor run, then the in-run review and repair of FR-18. An adviser answer passes only if it has an `outcome:` line, one row per criterion, a non-empty `differs-by:` and citations that exist. The answer citing more distinct blocking findings of `review-2.md` wins. A tie goes to adviser a.
- **FR-7** If neither answer passes, one further adviser runs on adviser a's model. If that fails too, or a passing answer is a valid `dispute`, the run ends as "not accepted" with that reason, because today's procedure halts there.
- **FR-8** Side B runs the helper first. It has only Read, Grep and Glob. It returns one line per changed block: `remove`, `undo`, `replace` or `keep`, the location, and a reason. `keep` must name a criterion id. `replace` must name the smaller thing.
- **FR-9** The runner refuses a helper answer that misses a block, rules twice on one, or uses another word. One repeat is allowed, and its tokens count for B. A second refusal ends the run as "not accepted, reason rulings".
- **FR-10** The rulings go word for word to both advisers and into the rulings block of the brief. The brief says that the criteria win over any ruling.
- **FR-11** Everything else is equal on both sides: prompts, models, turn limit, time limit and inputs. The prompts of A and B are byte-equal apart from the rulings block, and a test proves it.
- **FR-18** In-run review and repair, the same on both sides (section 5.3). The in-run reviewer reviews the executor's result. On a failed review within today's limit (at most 5 fault families and at most 2 files named by findings), one repair runs in place, then one fresh re-review. The fixer gets the side's own brief. The run records whether a repair ran and what the fixer was given. No second repair and no attempt 4 or 5 ever runs.
- **FR-19** Every B run records the number of rulings that are not `keep`, and how many removed parts came back in the final files.

**Counter, scoring and records**
- **FR-12** `counter.py` holds one pure function (section 5.8). It returns, per place, the number of earlier fixes, or "unknown" when a review or a tree is missing or a finding has no `family=`. It prints `due` when the next fix to a place would be its third. It is not due on the second, nor for three fixes in three places. "Unknown" is never due.
- **FR-13** Hidden checks run after the side has reached its final result, in a copy of the final files, never in the executor's folder.
- **FR-14** The hidden judge sees only the random code of a run. The table that links codes to sides stays in `private/` and is read only by `score`, after both runs of a pair are final.
- **FR-15** Every run adds one line to `results.jsonl`: case, side, seed, accepted, reason, hidden check result, hidden judge result, lines added (total, code, tests), characters added, tokens by kind (input, cache write, cache read, output) and by role, wall time, model requested and served per call, whether a repair ran, the counts of FR-19 for a B run, and state (`valid` or `broken`).
- **FR-16** `report` writes `results.md` with:
  - every pair, and the median and the spread (smallest, quartiles, largest) of each measure;
  - every broken run, left-out pair and replaced case with its reason;
  - the pairs where B is accepted and A is not, in their own row;
  - the reported-only figures of section 8;
  - one line that names how many scored cases and how many pilot cases changed no file under `src/`, `scripts/` or `plugins/` (section 5.5);
  - every pass line with its number, met or not;
  - the differences from today's live step (FR-24);
  - one last word: PASS or FAIL. While more than 3 pairs are left out it says "incomplete" and gives no verdict (FR-21).
- **FR-17** `run` can be started again after a crash. It repeats no finished run and never overwrites a result line.
- **FR-20** Each case has a hidden check pack built as section 5.4 says: historical tests, names rule, hand-written checks only for uncovered criteria, a criterion-to-check map, and the recorded result of the validity gate.
- **FR-21** Broken runs follow the closed list and the steps of section 10 ("Broken runs"). Anything not on the list is "not accepted".
- **FR-22** `score` holds the pass rule in integer form, the stop test for "PASS cannot be reached" (section 8), and a simulation. The simulation prints the chance that the whole rule passes a truly better B and a truly equal B. Both figures go into `PLAN.md` before the freeze.
- **FR-23** The call function records the served model id and every token kind of every call. One real probe call per model id proves this before the runner is built further.
- **FR-24** The result file states every difference from today's live step: scripted instead of a live session, fixed models, no attempts 4 and 5, and the adviser b substitution if any. The claim is limited to the frozen configuration. A PASS adopts nothing.

**Non-functional**
- **NFR-1 Scope.** Only `.dev/eval-workspaces/exp-subtract-first/` and `.dev/tasks/` change. The experiment folder stays under 1,300 lines, hidden checks included, to leave room below the limit of 1,500. If task packages push the total above it, the worker stops and asks.
- **NFR-2 No leak.** A run gets a private home folder, no code-hosting credentials and no mention of this checkout's path. Afterwards its transcript is searched for paths outside its export. Any read of this checkout, the hidden checks or `private/` makes the run broken.
- **NFR-3 Old code only.** Tests in an export must import the export's own package. The runner checks the import location first, because an installed copy on this machine may already contain the accepted solution. Old tests run with no network. Before any paid call that uses a case, each selected case's tests are run with no model on its accepted, failed and start exports. A case that cannot run is replaced by a reserve.
- **NFR-4 Models.** Requested and served model ids are both recorded. A run in which another model served any call is broken.
- **NFR-5 Small code.** No new dependency. Paid calls pass through one function that tests replace with a fake, so the whole runner can be tried at no cost.
- **NFR-6 Evidence.** Transcripts and archives stay out of the commit. `superclaude evidence check --range origin/integration...HEAD` passes.
- **NFR-7 Paid runs.** Every call to a model is a paid run. The probe calls, the judge trial, the pilot and the scored run are started by the coordinator or on its word. Each is sized first from the smallest earlier run.

## 8. Measures and pass rule
<!-- Source: Base (original, modified), Changes 5, 7, 8, 9; formulas from the fault probe as carried by the plan -->

The issue's three lines stay. The second has two parts. Lines 1 and 2 were open under D-PASS and are decided by the owner answer of 2026-12-25 quoted in section 3: the values written below as recommended are the chosen ones. All must hold for a PASS.

Counting. accepted(A) and accepted(B) are the numbers of pairs in which that side's final result is accepted. n is the number of both-accepted pairs. w is the number of both-accepted pairs where B has strictly fewer added lines than A. No pair is dropped for a bad result. A pair leaves the count only as a left-out pair (section 10), and then it leaves both sides.

1. **Acceptance line (open).** Recommended, option (b): accepted(B) >= accepted(A) minus 1.
2. **Size (open).**
   - **Size line:** n >= 10 and w x 24 >= 17 x n.
   - **Line-cut line:** the median, over the n pairs, of (A minus B) divided by A is at least 0.20. A and B are the lines added by each side. A pair with A at zero counts as 0.
3. **Token line:** the median of B's tokens is no higher than the median of A's tokens, both over the both-accepted pairs.

Pairs where B is accepted and A is not are reported in their own row. They are not wins.

**Tokens of a side for one pair** are all tokens, of all four kinds, of every call of that side up to its final result: helper (B only), advisers, pick, executor, in-run review, repair fixer, re-review. The pick is a comparison in code today, so it normally adds none. The hidden checks and the hidden judge are outside both sides.

**Reported, not judged:** the all-run token totals per side including failed runs, the median per-pair token ratio, tokens per accepted result (all tokens of a side divided by its accepted runs), and wall time.

**What the size line asks for** (calculated from the rule):

| Both-accepted pairs (n) | Wins needed (w) |
|---|---|
| 9 or fewer | Cannot hold |
| 10 | 8 |
| 12 | 9 |
| 16 | 12 |
| 20 | 15 |
| 24 | 17 |

**Stopping.** There is no early PASS. PASS is unreachable, and the run stops with FAIL, when the size line cannot hold even if every pair not yet run is counted as a both-accepted win. After such a stop every line is still reported over the pairs that ran, and the pairs not run are listed as not run. Nobody may add pairs beyond the 24.

**Chance figures.** Deliverable 3 computes the chance that the whole rule passes a truly better B and a truly equal B, and both figures are in the frozen plan. The fault probe's own simulation (`invariant-probe.md`) found that the unchanged acceptance line alone holds only 56 to 58% of the time when both sides are equally likely to be accepted. That simulation ignored the line-cut line, the token line and any link between the two pairs of one case. The two pairs of one case are not independent, so 24 pairs are less evidence than 24 separate cases. The result must say so.

**Change against the issue.** The issue allows the plan to change its numbers before the freeze, never after. `PLAN.md` must name each change: "17 of 24 pairs" becomes the same share of the both-accepted pairs with at least 10 such pairs, and the acceptance line follows the owner's answer to D-PASS.

## 9. Freeze
<!-- Source: Base (original, modified), Change 17; Variant 3 for the input inventory -->

**Frozen items.** The manifest lists, with sha256, every file the runner, the scorer and the checks read:

- `PLAN.md` (pass rule, chance figures, limits, model ids, line counting, stop rules);
- the prompts and templates: advisers, pick, brief, helper, in-run review, fixer, hidden judge;
- the copied passages of `retry.md` and `qa.md` (the two files that describe today's steps and today's review);
- the runner and scorer code (`run.py`, `cases.py`, `sides.py`, `score.py`), and the hashes of the reused `runner_env.py` and `process.py`;
- the case archives and `snapshots.json`;
- the hidden check packs and all goals;
- `cases.json` with the case list, the draw order, the replacement order and the seeds.

Rules:

- `freeze` writes `frozen/manifest.json` with the sha256 of each item and one overall hash. It is committed before the first scored run.
- `prepare` is rerun on the then-current tree right before `cases.json` is hashed, because every later merge adds ledgers; the drawn lists must come out unchanged, or the work stops and reports.
- The runner refuses to start a scored call when any input is unlisted or a hash differs. `run` calls `verify` before every run. `score` and `report` do the same.
- After the last call the same check runs once more, and `results.md` prints the overall hash from before and after.
- If a frozen item must change after the first scored call, all scored runs are done again under a new freeze. The old lines are kept, marked `superseded`, and never scored again.
- The pilot runs before the freeze and is never scored. It may lead to fixes in the runner, the prompts and the limits. It may not change the pass rule, the selection rule or the draw, which are written down before it. Only the owner's answers to D-PASS and D-MODELS set the open values.

## 10. Run plan
<!-- Source: Base (original, modified), Changes 5, 14, 15, 16, 18, 19, 20, 21 -->

Call counts below are counted from the step list, not measured. One pair needs at least 11 calls when nothing is repeated and no repair runs: 4 for A (two advisers, executor, in-run review), 5 for B (the helper too), and 2 for the hidden judge. A repair on both sides adds 4. Repeats and the repair step's own probe calls come on top.

| Stage | Runs | Model calls | Purpose |
|---|---|---|---|
| Dry run with fake calls | 4 | 0 | The whole path works, from export to verdict. |
| Old-environment check | 14 cases, three exports each | 0 | Old tests run and import the export's own package. |
| Probe calls | none | 6, one per model id of section 3 | Each id serves, and reports its served id and every token kind. |
| Hidden judge trial | none | 28 | The judge tells the accepted snapshot from the failed one. |
| Pilot: 2 cases, both sides | 4 | 22 to 30 | Finds faults and measures size. Not scored. |
| Scored run: 12 cases twice, both sides | up to 48 | 264 to 360 | Up to 24 pairs. Gives the verdict. |

**Probe calls.** One real call per model id shows the served id and every token kind. This happens in deliverable 4, before the runner is built further. If the id for adviser b cannot be started, the fallback of section 3 is used and the result says so. Any other id that fails goes back to the owner under D-MODELS. No model is replaced silently.

**Hidden judge trial.** Before the freeze the judge grades the accepted and the failed snapshot of all 14 selected cases: 28 calls. It must accept every accepted snapshot and reject every failed one, with at most 2 misses in 28. One prompt fix is allowed, using the two pilot cases only. After it the trial is repeated in full. Still more than 2 misses: stop and report.

**Pilot.** Two pilot cases (draw positions 13 and 14), both sides, never scored. The pilot must show:
- every model id serves and reports tokens;
- old tests run and import the export's own package;
- at least one B run with a ruling that is not `keep` and that the final files follow.

If no pilot run shows a followed removal, the helper prompt is fixed once and the pilot is repeated on the same two cases. A second miss stops the work with a report.

**Sizing.** Every paid stage is sized first from the smallest earlier run. The pilot's token and time figures are the basis for the cost estimate of the scored run: the median pilot pair times 24, plus a quarter as margin. No figure is given here, because none has been measured.

**Order.** The two sides of one pair run directly after each other, in the seeded order of `run_order`, so both meet the same service conditions. The two pairs of a case use different seeds. All seeds are frozen.

**Broken runs.** A run is broken only for one of these four causes:
1. a wrong served model,
2. a read outside the allowed folders,
3. a service error,
4. missing token figures.

Everything else is "not accepted". That includes an adviser dispute and an unreadable helper answer. A broken run is rerun once. If it breaks again, the whole pair is left out of both sides and the run pauses for the coordinator. With more than 3 left-out pairs no verdict is given, the result says "incomplete", and the run resumes under the same freeze. An outage is never a FAIL.

**What the result may claim.** The result covers code tasks with tests that failed review twice, under the frozen configuration only. It states every difference from today's live step (FR-24). It reports the share of both-accepted pairs where B is smaller with a 95% range, and the median cut with its spread. For later attempts and easy tasks it says "not tested".

**Stop rules**
1. Fewer than 12 valid cases after the reserves: stop and report.
2. A pilot run cannot finish because of the runner: fix and repeat the pilot, at most twice, then stop and report.
3. No followed removal after the one helper prompt fix: stop and report.
4. The hidden judge still misses more than 2 of 28 grades after its one prompt fix: stop and report.
5. A broken run follows "Broken runs" above. A fault in a frozen item means a new freeze and a full rerun.
6. PASS cannot be reached (section 8): stop with FAIL.
7. A run that reaches its turn or time limit is "not accepted, reason limit", and is not repeated.

## 11. Deliverables
<!-- Source: refactor-plan.md, "Deliverables" table, merged per Change 2; acceptance and tests from Base section 9, Variant 2 section 7 and Variant 3, regrouped -->

Each is about 8 hours or less and has its own tests. "Free" means no model call. Tests are seen to fail before the code exists. All run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`, because `make test` does not reach `.dev/`.

| No | Name | Delivers | Needs first | May run beside |
|---|---|---|---|---|
| 1 | Cases: pin, draw and save | Selection rule over the past ledgers, the pinned list of 22 with snapshot ids, seeded draw, archive files with hashes, restore proof. Free | The protecting refs (done) | 2, 3, 4 |
| 2 | Size and same-place counters | Added-lines counter between two snapshots; the same-place counter. Free | Nothing | 1, 3, 4 |
| 3 | Pass rule and scorer | The integer pass rule, reachability stop, medians, broken-run list, result file writer, pass-chance simulation. Free | Nothing (D-PASS answered before it is frozen) | 1, 2, 4 |
| 4 | Runner core, sides A and B | Prompts, rulings block, byte-equality test, call wrapper with served id and token record, input isolation, fake-model dry run; then one paid probe call per model id | Nothing for the build; D-MODELS for the probe | 1, 2, 3 |
| 5 | In-run review and repair | In-run review, locality limit, one repair, re-review, on both sides, with fake-model tests | 4 | 6 |
| 6 | Hidden checks and judge | Per-case check packs from historical tests, names rule, import check, criterion map, validity gate; judge prompt; then the paid judge trial | 1 (and 4 for the paid trial) | 5 |
| 7 | Pilot and freeze | Paid pilot on two cases, followed-removal check, cost estimate, the manifest and its verify command | 1 to 6 | None |
| 8 | Scored run and result | Paid scored run of up to 24 pairs, result file with every number, verdict, post-run hash check | 7 | None |

**Deliverable 1. Cases: pin, draw and save** (FR-1, FR-2, FR-3).
- Acceptance: the list of 22 is written with its snapshot ids and both eligible counts are printed. A second run gives the same order. Every archive restores to its recorded tree id. Each sha256 is in the manifest. No archive shows as a file to commit. The coordinator confirms the second copy.
- Failing-first tests: fixture rows that are test-only, halted, ruled on or missing a snapshot are excluded. A third case from one package is left out. The draw is the same twice. A small snapshot survives the round trip with the same tree id, including an executable file and a file its ignore rules would skip. A missing snapshot is named. A damaged archive is refused.

**Deliverable 2. Size and same-place counters** (FR-12, section 5.6).
- Acceptance: FR-12 holds. A table over the usable past cases shows the file-only count beside the main count. The line counter follows section 5.6.
- Failing-first tests: due on the third fix to one place. Not due on the second. Not due for three places. A finding without `family=`, a missing review or a missing tree gives "unknown" and is never due. On a small temporary repository: a new file and a delivered `.dev/` file are counted, a binary file and a run record are not.

**Deliverable 3. Pass rule and scorer** (FR-16, FR-21, FR-22, section 8).
- Acceptance: invented results give the stated outcome for each pass line and for the stop. The simulation prints both chance figures. The writer produces `results.md`.
- Failing-first tests: with n = 10, 8 wins hold the size line and 7 do not. With n = 24, 17 hold and 16 do not. With n = 9 the line never holds. A pair where B is accepted and A is not is never a win. A median cut of 0.20 passes and a lower one fails. A pair with A at zero counts as 0. Equal token medians pass and a higher B median fails. A left-out pair counts on neither side. More than 3 left-out pairs give "incomplete" and no verdict. No input ever gives an early PASS. For the recommended acceptance line: B one pair behind A passes, two behind fails.

**Deliverable 4. Runner core, sides A and B** (FR-4, FR-6 to FR-11, FR-17, FR-19, FR-23, NFR-2, NFR-4, NFR-5).
- Acceptance: a dry run of both sides finishes at no cost. A restart repeats nothing. Then one probe call per model id records its served id and every token kind.
- Failing-first tests: B's step list is A's plus `remove_first`. The two sides' prompts are byte-equal apart from the rulings block. A ruling list with a missing block is refused. A tie picks adviser a. A wrong served model, missing token figures, or a transcript that reads this checkout makes the run broken. An export has no remote. Text after `Steps:` never appears in the inputs.

**Deliverable 5. In-run review and repair** (FR-18).
- Acceptance: with a fake model, on both sides, a failed review within the limit gives exactly one repair and one fresh re-review. Outside the limit no repair runs. The fixer's input is recorded.
- Failing-first tests: 6 fault families give no repair. 3 files named by findings give no repair. 5 families and 2 files give one. A failed re-review starts no second repair and no attempt 4. The fixer's input holds the rulings block on side B and not on side A. The tokens of the in-run review, the fixer and the re-review count for the side.

**Deliverable 6. Hidden checks and judge** (FR-5, FR-13, FR-14, FR-20, NFR-3).
- Acceptance: every selected case has a check pack with its criterion-to-check map and its three-line goal file. The import check passes on its accepted, failed and start exports. The result of the validity gate is on file per case. Each replaced case is listed with its reason. Then the paid judge trial ends with at most 2 misses in 28.
- Failing-first tests: a test that uses a name found only in the historical solution is removed. A case whose checks fail on the accepted snapshot is invalid. A case with a blocking fault of the second review that no check and no judge finding rejects is invalid. A test that imports an installed copy instead of the export's own package is refused. A goal with a changed word is refused. A judge finding whose anchor is not in the cited file does not count.

**Deliverable 7. Pilot and freeze** (sections 9 and 10).
- Acceptance: all four pilot runs end in a recorded state. Served models match. Tokens by kind are present for every call. At least one B run shows a followed removal. The cost estimate for the scored run is printed. The manifest lists every input and `verify` passes.
- Failing-first tests: the runner refuses a scored call when an input is unlisted or one byte of a frozen item has changed. Each fault found in the pilot gets a test that fails before its fix.

**Deliverable 8. Scored run and result** (FR-15, FR-16, FR-24). Machine waiting time is outside the 8-hour cut.
- Acceptance: the overall hash is the same before and after. Every planned run has a line, or is listed as left out or as not run after a stop. Every pass line has a number. The last word is PASS or FAIL. Only the allowed folders changed. `make test`, `make lint` and `make verify-sync` still pass.
- Failing-first tests: `report` gives no verdict while a planned run is missing and no stop rule applies, or while `verify` fails.

## 12. Risks
<!-- Source: Base (original, modified), Changes 3, 4, 8, 11, 13, 14, 15, 16, 17; rows added from the plan's risk summary -->

| Risk | What it would do to the result | Guard |
|---|---|---|
| Snapshots are removed before they are saved | Fewer cases, or none; the work stops | The coordinator's refs (done), archives with hashes, a second copy outside the worktree |
| A run reads the accepted code in this checkout or an installed copy | Both sides look too good and too alike; a real effect is hidden | NFR-2, NFR-3, broken runs |
| Hidden checks copy the historical solution | Good but different changes are rejected, perhaps unevenly | Names rule, criterion map, validity gate, all before any scored run |
| B drops something the checks do not test | False PASS | Hidden judge; test and code lines reported apart |
| The hidden judge is erratic | Random rejections hide a real effect | Judge trial on all 14 cases before the freeze |
| The builder ignores the rulings block | A FAIL that says nothing about the idea | Pilot must show a followed removal; counts of FR-19 per B run |
| The acceptance line fails an equal B by chance | False FAIL | D-PASS; chance figures in the frozen plan |
| The helper call costs more than it saves | FAIL on tokens although changes are smaller | Each line is reported; helper tokens shown alone |
| Adviser b is not the model today's step uses | A is not exactly today's step | Same on both sides; stated in the result |
| A model id cannot be started | Runs cannot start, or the seat rule breaks | Probe calls before the freeze; D-MODELS |
| The repair adds calls and runner code | More cost per pair; more places for a runner fault | Deliverable 5 is separate and tested with a fake model |
| An outage during the scored run | A verdict that reflects the service, not the idea | Broken-run rule; "incomplete" instead of FAIL |
| A file the sides depend on changes when the branch takes in new work | The sides drift from what was frozen | Copied passages are hashed; the runner refuses a changed or unlisted input |
| Two rebuilds of one case differ widely by chance | A true effect is missed | 12 different cases, each run twice |
| Two cases can share a plan package | Slightly less evidence than 12 separate cases | Cap of two; package shown per pair |

## 13. Out of scope
<!-- Source: Base (original) -->

Any change to an installed command, skill, agent or hook; a change to the number of attempts; document-only tasks; plan reviews in `/sc:workflow`; a third side; a general experiment framework; adoption after a PASS.

## 14. How the issue's requirements are met
<!-- Source: .dev/issues/1670/criteria.md (requirement ids and wording); the base draft carries no requirement ids, so this section is new -->

The issue's acceptance criteria carry the ids REQ-1670001 to REQ-1670005 (`.dev/issues/1670/criteria.md`). The issue says "arm" where this specification says "side".

| Id | The issue's wording | How it is met |
|---|---|---|
| REQ-1670001 | "The analysis plan, the cases, the arms, the scorer and the pass rule are written and hashed before the first scored run, and the saved hash still matches after the last one." | Section 9: the manifest, the refusal to start on any difference, and the check after the last call. Deliverables 7 and 8. |
| REQ-1670002 | "A result file gives every number per case and per arm, the spread, tokens in and out, wall time, and every run that failed or was left out, with the reason." | FR-15 and FR-16. Deliverables 3 and 8. |
| REQ-1670003 | "The result ends in one word, PASS or FAIL, taken from the pass rule above, and nothing in the live workflow has changed." | FR-16 and section 8 for the word. NFR-1 and section 13 for the live workflow. Under option (c) of D-PASS a third word, "inconclusive", becomes possible. The criterion does not list it, and that is part of what the owner decides. |
| REQ-1670004 | "Every line of the pass rule above is measured and reported, whether it was met or not." | Section 8 and FR-16: every line is reported with its number, also after a FAIL stop. |
| REQ-1670005 | "The runner's own tests pass: `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`." | Every deliverable of section 11 has its own tests under that command. NFR-5 lets them run with no model call. |

## 15. Not verified
<!-- Source: Base (original, modified), Changes 4, 6, 8, 11, 13 -->

- That the exact model ids can be started through the gateway, and that the served id and all token kinds appear in the output (the probe calls of deliverable 4 settle this).
- That old exports can build their test environment (deliverable 6), and that every archive restores to the same tree id (deliverable 1). No archive was made for this specification.
- That 12 of the 22 cases pass the validity gate (deliverable 6). A case whose attempt 2 failed only on wording now depends on the hidden judge rejecting that fault.
- The counts of section 5.5 were not verified when this specification was written (it then gave 26 and 22); deliverable 1 has since recomputed them, and `frozen/cases.json` records 28 before the cap, two left out and 22 after it. The 115 refs were reported by the coordinator and were not rechecked for this specification.
- The chance that the whole pass rule passes a truly better or a truly equal B. Deliverable 3 computes it.
- Whether the hidden check packs fit inside the line budget of NFR-1.
- What the second seed of a case changes beyond the run order. The plan does not say, and `PLAN.md` must say before the freeze.
- Which model carried out each past task: the ledgers mostly record `tier=unknown`.
