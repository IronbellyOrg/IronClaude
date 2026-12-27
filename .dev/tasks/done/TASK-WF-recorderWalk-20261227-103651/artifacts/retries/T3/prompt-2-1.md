b12cd6582b66944524df26e163c48e46d4b53730
Review one task for spec compliance.

Task brief: 
## Task 3: Write the six pass rules in one file

Write `./artifacts/pass-rules.md`: rule 1 is the recorder rule, by reference to the frozen `pass-rule.md` of `.dev/tasks/done/TASK-WF-ruleCheck-20261227-080425/artifacts/` with its hash; rules 2 to 6 are the rules of the five savings, copied word for word from parts 05 to 09 (`.dev/issues/1666/parts/`) and the issue text they cite (`.dev/issues/1666/issue-body.md`), each sentence with its source file and line. Rules 2 to 4, the three token savings, also carry the pass and bad-run rules of `.dev/issues/1666/parts/03-paired-runner.md` lines 14-15 (R1). Copy the pass rule section and also every condition elsewhere in the part that decides a result (when a pair counts as not cheaper, what counts as "not run", what side A is, raw or price-weighted tokens). Two owner answers on record settle points of rules 3 and 6 and are quoted with them, word for word: "A8 - part 06 -list price decides" and "Part 09 - baseline is too parallel test runs without a limit". Where a part, the issue text and these answers still differ, all are quoted and the work stops for the coordinator.

Acceptance criteria:
- `./artifacts/pass-rules.md` holds six rules, each sentence with its source, and every quoted sentence is found in that source.
- Every line of each of the parts 05 to 09 that decides a result appears in its rule, and lines 14-15 of part 03 appear in rules 2 to 4 (R1).
Global constraints: 
## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- The files frozen by pull request 1985 are not changed: `expcost/sessions.py`, `expcost/record.py`, `expcost/recorderrule.py`, `expcost/savedsum.py`, their two tests and the pass rule. A fault found in one of them stops the work before the freeze and is reported.
- Saved session files are read where they are and copied only under `~/.local/share/exp-cost-recording/recorder-12/` (folder mode 700). Keep no message text and no command text; no session file or copy of one enters the repository.
- No paid model call.
- The walk and its output never compare a session's token sums with its running total. Nothing is scored before the freeze.
- After scoring has started there is no second freeze, no second score, no swap of a package and no change to the rule or the code; a FAIL or a crash is reported as it is.
Start sha: b12cd6582b66944524df26e163c48e46d4b53730
Diff against the start snapshot: 

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/pass-rules.md
# The six pass rules of issue 1666, fixed before the first scored row

## In plain words

Background: the freeze covers the rule of the recorder and of each of the five savings. Every quoted line below is copied whole from its source.
What each answer does: No answer needed.
Risks: a rule missing here cannot be added after scoring starts.

## Rule 1: the recorder

The frozen rule in `.dev/tasks/done/TASK-WF-ruleCheck-20261227-080425/artifacts/pass-rule.md`, sha256 236597a60266e7c02c9065165a8d52c623de72464734980ef0dad9b8a0fcfb03. It replaces the issue's 1% line for the recorder (Decide run 20261227T074224Z-jev-guard-1790-1666, approved by the coordinator).

## Rules 2 to 4: shared by the three token savings

> - Cases: Stage 1: 12 finished packages from `.dev/tasks/done/`. Stage 2, cuts 1 to 3: 8 small tasks with hidden checks, 3 repeats each, so 24 pairs per cut. Stage 2, cuts 4 and 5: 3 repeats of two worktrees running tests at the same time.
> (`.dev/issues/1666/issue-body.md:41`)

> - What is compared: A is today's setup, run in the same period. B is the same setup with exactly one cut. Cuts are never combined in this experiment.
> (`.dev/issues/1666/issue-body.md:42`)

> - What is measured: Tokens in and out, wall time, hidden checks passed, questions asked to a person, and the difference between the recorder's sum and the session's own total.
> (`.dev/issues/1666/issue-body.md:43`)

> - Freeze first: the analysis plan, cases, arms, scorer and pass rule are saved with a hash before the first scored run. If any of them must change afterwards, the scored runs are done again; old results are never rescored.
> (`.dev/issues/1666/issue-body.md:44`)

> - Cuts 1 to 3, each on its own: the median saving in tokens is at least 15%, B is cheaper in at least 17 of 24 pairs (a result this good comes up by luck about 3 times in 100), and B passes no fewer hidden checks and asks no extra question.
> (`.dev/issues/1666/issue-body.md:49`)

> **If it fails.** A cut that misses its rule is not adopted. If the recorder misses its rule, the cuts are not tested. The findings are kept.
> (`.dev/issues/1666/issue-body.md:52`)

> 2. The token pass rule in the scorer: median saving of at least 15%, side B cheaper in at least 17 of 24 pairs, no fewer hidden checks passed in total, no extra question. Paid runs stop early only when a PASS has become impossible (8 pairs not cheaper, or 13 pairs saving under 15%), so stopping can never change a verdict.
> (`.dev/issues/1666/parts/03-paired-runner.md:14`)

> 3. The rules for bad runs: only a model-service error or a missing total voids a run, with at most two reruns. A pair where the saving did not take effect, a pair left unfinished, or a pair where side B passes fewer hidden checks or asks a question side A did not, counts as not cheaper. A setup failure gives "not run" with the reason.
> (`.dev/issues/1666/parts/03-paired-runner.md:15`)

> 4. A frozen list of which answering models are allowed for each requested model. A reply from any other model voids the run. Sonnet 5.6 runs main sessions; no Opus 5.6, no GLM 5.4.
> (`.dev/issues/1666/parts/03-paired-runner.md:16`)

> The cost of a paid run is the client's own total for that run, so calls that leave no reply line are still counted.
> (`.dev/issues/1666/parts/03-paired-runner.md:18`)

## Rule 2: saving 1, the short state file

> Background: when a conversation gets long, the client summarises it ("compaction") and detail is lost, so the model may redo work. The idea under test: keep a very short state file (goal, phase, next step, last three attempts) and print it back right after the summary. This part tests whether that saves tokens. "Side A" is today's setup; "side B" adds only the state file.
> (`.dev/issues/1666/parts/05-cut1-state-file.md:5`)

> What each answer does: Go: one trial pair, then the scored runs, then a PASS or FAIL for this saving. No go: this saving is reported as "not run".
> (`.dev/issues/1666/parts/05-cut1-state-file.md:7`)

> 2. One trial pair on the pilot task. It shows a summary is really forced on both sides, that side B's file is printed after it, and it sizes the scored set (tokens and minutes per run) for the coordinator. The trial also states which total is read for a run made of stage 1, the summarise command and stage 2, and proves it equals the sum of the three steps.
> (`.dev/issues/1666/parts/05-cut1-state-file.md:14`)

> 3. The freeze of this saving's files, then the scored runs: 8 tasks, up to 3 repeats, side A and side B interleaved, each saving with its own side A.
> (`.dev/issues/1666/parts/05-cut1-state-file.md:15`)

> Both sides are summarised at the same fixed step, exactly once per run.
> (`.dev/issues/1666/parts/05-cut1-state-file.md:18`)

> Median token saving of at least 15%, side B cheaper in at least 17 of 24 pairs, no fewer hidden checks passed in total, no extra question. Raw tokens decide (the four kinds added). Runs stop early only when a PASS is impossible.
> (`.dev/issues/1666/parts/05-cut1-state-file.md:22`)

> - Exactly one summary mark in every scored run; a pair where either side has none counts as not cheaper.
> (`.dev/issues/1666/parts/05-cut1-state-file.md:26`)

> - Side B's state file is printed after the summary in every side B run.
> (`.dev/issues/1666/parts/05-cut1-state-file.md:27`)

> - If the trial cannot force a summary, the saving is "not run" with the reason, never FAIL.
> (`.dev/issues/1666/parts/05-cut1-state-file.md:28`)

> - Every line of the pass rule is measured and reported; hashes still match after the runs.
> (`.dev/issues/1666/parts/05-cut1-state-file.md:29`)

> - A total that misses one of the three steps is rejected.
> (`.dev/issues/1666/parts/05-cut1-state-file.md:35`)

## Rule 3: saving 2, a cheaper model for simple helper steps

> Background: today helper steps mostly run on the same large model as the main session. The idea under test: send simple lookups to a small model (Haiku) and keep writing and review on Sonnet 5.6, and note which model really answered each step. "Side A" is today's routing; "side B" adds only the routing map.
> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:5`)

> What each answer does: Go: one trial pair, then the scored runs, then a PASS or FAIL for this saving. No go: this saving is reported as "not run".
> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:7`)

> 1. A frozen map of which kind of helper step goes to which model, a frozen price table, and a frozen list of allowed answering models per requested model.
> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:13`)

> 3. The freeze, then the scored runs: 8 tasks, up to 3 repeats, interleaved, with this saving's own side A.
> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:15`)

> No Opus 5.6 and no GLM 5.4 anywhere; never two large models in one test.
> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:18`)

> "The issue's rule is a median saving in tokens. For this saving, may the deciding figure be tokens weighted by each model's list price, with raw tokens reported beside it?" Yes: the weighted figure decides. No or no answer: raw tokens decide, as for the other two token savings.
> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:22`)

> Median saving of at least 15%, side B cheaper in at least 17 of 24 pairs, no fewer hidden checks passed in total, no extra question. Runs stop early only when a PASS is impossible.
> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:26`)

> - Every side B run is checked for a small-model helper reply; a run without one counts its pair as not cheaper.
> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:30`)

> - A reply from a model outside the allowed list voids the run (at most two reruns).
> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:31`)

> - A call with no reply line is priced by the model that was asked for, and is listed.
> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:32`)

> - Every line of the pass rule is measured and reported; hashes still match after the runs.
> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:33`)

Owner answer to that question, word for word: "A8 - part 06 -list price decides". So tokens weighted by each model's list price decide "cheaper", with raw tokens reported beside them.

## Rule 4: saving 3, the short read-first page

> Background: every session starts by loading the instruction files (the `CLAUDE.md` files and everything they pull in) and the memory index. That text is paid for again and again. The idea under test: replace it with one short page of at most 8,000 bytes that may point to the long text. "Side A" loads today's text; "side B" loads only the short page.
> (`.dev/issues/1666/parts/07-cut3-short-page.md:5`)

> What each answer does: Go: one trial pair, then the scored runs, then a PASS or FAIL for this saving. No go: this saving is reported as "not run".
> (`.dev/issues/1666/parts/07-cut3-short-page.md:7`)

> Risks: a short page can drop a rule that matters. Each task therefore has a hidden check for a rule found only in the long text, and dropped rules are listed. A PASS adopts nothing: the live instruction files do not change.
> (`.dev/issues/1666/parts/07-cut3-short-page.md:9`)

> 1. The short page, written by a separate session that has seen neither the tasks nor the hidden checks.
> (`.dev/issues/1666/parts/07-cut3-short-page.md:13`)

> 3. The freeze, then the scored runs: 8 tasks, up to 3 repeats, interleaved, with this saving's own side A.
> (`.dev/issues/1666/parts/07-cut3-short-page.md:15`)

> Only the instruction files, what they pull in, and the memory index are replaced. The output style, skills, tools and hooks stay the same on both sides.
> (`.dev/issues/1666/parts/07-cut3-short-page.md:18`)

> Median token saving of at least 15%, side B cheaper in at least 17 of 24 pairs, no fewer hidden checks passed in total, no extra question. Raw tokens decide. Runs stop early only when a PASS is impossible.
> (`.dev/issues/1666/parts/07-cut3-short-page.md:22`)

> - The page is at most 8,000 bytes.
> (`.dev/issues/1666/parts/07-cut3-short-page.md:26`)

> - The trial's list of loaded files shows the two sides differ only in the instruction files and the memory index.
> (`.dev/issues/1666/parts/07-cut3-short-page.md:27`)

> - A side B run that loads both the page and the replaced text is flagged and its pair counts as not cheaper.
> (`.dev/issues/1666/parts/07-cut3-short-page.md:28`)

> - Every line of the pass rule is measured and reported; hashes still match after the runs.
> (`.dev/issues/1666/parts/07-cut3-short-page.md:29`)

## Rules 5 and 6: shared by the two time savings

> - Cases: Stage 1: 12 finished packages from `.dev/tasks/done/`. Stage 2, cuts 1 to 3: 8 small tasks with hidden checks, 3 repeats each, so 24 pairs per cut. Stage 2, cuts 4 and 5: 3 repeats of two worktrees running tests at the same time.
> (`.dev/issues/1666/issue-body.md:41`)

> - What is compared: A is today's setup, run in the same period. B is the same setup with exactly one cut. Cuts are never combined in this experiment.
> (`.dev/issues/1666/issue-body.md:42`)

> - Cuts 4 and 5, each on its own: at least 20% less time to a finished result, with the same test outcomes in every repeat.
> (`.dev/issues/1666/issue-body.md:50`)

> **If it fails.** A cut that misses its rule is not adopted. If the recorder misses its rule, the cuts are not tested. The findings are kept.
> (`.dev/issues/1666/issue-body.md:52`)

## Rule 5: saving 4, cheap checks before the full tests

> Background: the full test run takes many minutes and often fails on something a quick check would have caught (a style fault, files out of step, a test that cannot even be collected). The idea under test: run a cheap job of at most 60 seconds first and start the full tests only if it passes. This saving is about time, not tokens, and needs no model call. "Side A" is the full run straight away; "side B" runs the cheap job first.
> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:5`)

> What each answer does: Go: the cheap job is built, the measurements are taken and the saving gets a PASS or FAIL. No go: this saving is reported as "not run".
> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:7`)

> 1. The cheap job: the style check, the check that source and local copies agree, and test collection, at most 60 seconds in total.
> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:13`)

> 2. Four measured numbers: the share of complete full test runs that failed in saved sessions (leaving out tests written to fail first, unrelated and flaky failures, and naming what was left out); the share of really broken changes the cheap job catches, on 10 to 20 changes that failed the hosted test job on `IronbellyOrg/IronClaude`, newest first; the time of the cheap job; the time of the full run.
> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:14`)

> 3. Three timed repeats with two worktrees at once, each on three changes: one clean, one broken, and one with both a fault the cheap job catches and a fault only the tests catch. Both sides run to a finished result.
> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:15`)

> With fewer than 10 real failures, a fixed balanced set is used instead (three clean and three broken changes), and the result says this is not the normal failure rate.
> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:18`)

> At least 20% less time to a finished result, taken as the median of the three repeats, with the same test outcomes in every repeat.
> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:22`)

> - The local copies are built in each worktree before any timing.
> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:26`)

> - The cheap job never takes more than 60 seconds; a longer one is flagged.
> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:27`)

> - When the measured shares already make 20% impossible, the result says FAIL follows before timing more.
> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:28`)

> - No other full test run is on the machine during a timed run; each timed run starts only on the coordinator's word.
> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:29`)

## Rule 6: saving 5, one shared limit on test processes

> Background: the issue reports that two worktrees that each used every processor core finished zero tests in 21 minutes. The idea under test: one limit shared by all worktrees, so test runs together never use more than the machine has (28 cores). This saving is about time and needs no model call. "Side A" is two test runs at once without the limit; "side B" is the same two runs under the limit.
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:5`)

> What each answer does: Go: the limit is built, the timed runs are taken and the saving gets a PASS or FAIL. No go: this saving is reported as "not run".
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:7`)

> 1. A small wrapper that takes one of two lock files before a test run starts (each stands for 14 test processes) and frees it when the run ends or is killed. The parallel test plugin is added for the run only; the project's dependency list does not change.
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:13`)

> 2. Three timed repeats per side with two worktrees at once.
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:14`)

> 3. Two reference timings that do not decide: today's one-process command in both worktrees at once, and one lone run with and without the limit.
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:15`)

> "For the shared test limit, may side A be two parallel test runs at once without a limit, instead of today's one-process command?" Yes: the comparison above is used, and a PASS claims only "a limit helps when test runs are parallel". No or no answer: side A stays today's command in both worktrees, side B is that command under the limit, and the likely FAIL is accepted.
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:20`)

> At least 20% less time until both runs finish, taken as the median of the three repeats, with the same outcome for every test in every repeat.
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:24`)

> - Under the limit there are never more than 28 test processes.
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:28`)

> - A killed run frees its share.
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:29`)

> - The local copies are built in each worktree before timing; the one test that rewrites files runs alone, outside the parallel runs.
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:30`)

> - The result says that with two runs and two shares no scored run had to wait.
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:31`)

> - No other full test run is on the machine during a timed run; each timed run starts only on the coordinator's word.
> (`.dev/issues/1666/parts/09-cut5-test-limit.md:32`)

Owner answer to that question, word for word: "Part 09 - baseline is too parallel test runs without a limit". So side A is two parallel test runs without a limit, and a PASS claims only that a limit helps when runs are parallel.

## Where the two owner answers are recorded

`.dev/decisions/issue-1666.jsonl`, line 38 (a local record, not in git). That row is a record the decision tool flagged as `unverified_source`; its text is a session summary that restates the coordinator's message msg_8ce7e7a1869e and quotes both answers. It is not the message itself.

## Differences between the sources

The issue's 1% recorder line is replaced by rule 1. The two owner answers settle the questions of rules 3 and 6.

Line 15 of part 03 says only a model-service error or a missing total voids a run; line 16 of part 03, and line 31 of part 06, say a reply from a model outside the allowed list voids the run too. The coordinator's order of 2026-12-27 (message msg_855489dc1f00) settles it: "add line 16 (a wrong-model reply voids the run)". So a wrong-model reply voids the run, as well as the two causes of line 15.

Codegraph context
index_state: fresh
checked_at: 2026-12-27T02:44:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope

Context from the implementer (facts to check, not conclusions):
- The coordinator approved the plan with four changes to apply before the freeze (orchestration message msg_855489dc1f00): add lines 16 and 18 of parts/03-paired-runner.md to the copied rules; name the full ids of the three left-out exploration sessions and check they matched; state the project-folder name filter used to find sessions; name the file that records the two quoted owner answers. The plan file is not edited.
- Session files under ~/.claude are private: do not read them.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/pass-rules.md b/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/pass-rules.md
index 569ac6d594..e8c3bbf67a 100644
--- a/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/pass-rules.md
+++ b/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/pass-rules.md
@@ -12,6 +12,9 @@ The frozen rule in `.dev/tasks/done/TASK-WF-ruleCheck-20261227-080425/artifacts/
 
 ## Rules 2 to 4: shared by the three token savings
 
+> - Cases: Stage 1: 12 finished packages from `.dev/tasks/done/`. Stage 2, cuts 1 to 3: 8 small tasks with hidden checks, 3 repeats each, so 24 pairs per cut. Stage 2, cuts 4 and 5: 3 repeats of two worktrees running tests at the same time.
+> (`.dev/issues/1666/issue-body.md:41`)
+
 > - What is compared: A is today's setup, run in the same period. B is the same setup with exactly one cut. Cuts are never combined in this experiment.
 > (`.dev/issues/1666/issue-body.md:42`)
 
@@ -44,6 +47,15 @@ The frozen rule in `.dev/tasks/done/TASK-WF-ruleCheck-20261227-080425/artifacts/
 > Background: when a conversation gets long, the client summarises it ("compaction") and detail is lost, so the model may redo work. The idea under test: keep a very short state file (goal, phase, next step, last three attempts) and print it back right after the summary. This part tests whether that saves tokens. "Side A" is today's setup; "side B" adds only the state file.
 > (`.dev/issues/1666/parts/05-cut1-state-file.md:5`)
 
+> What each answer does: Go: one trial pair, then the scored runs, then a PASS or FAIL for this saving. No go: this saving is reported as "not run".
+> (`.dev/issues/1666/parts/05-cut1-state-file.md:7`)
+
+> 2. One trial pair on the pilot task. It shows a summary is really forced on both sides, that side B's file is printed after it, and it sizes the scored set (tokens and minutes per run) for the coordinator. The trial also states which total is read for a run made of stage 1, the summarise command and stage 2, and proves it equals the sum of the three steps.
+> (`.dev/issues/1666/parts/05-cut1-state-file.md:14`)
+
+> 3. The freeze of this saving's files, then the scored runs: 8 tasks, up to 3 repeats, side A and side B interleaved, each saving with its own side A.
+> (`.dev/issues/1666/parts/05-cut1-state-file.md:15`)
+
 > Both sides are summarised at the same fixed step, exactly once per run.
 > (`.dev/issues/1666/parts/05-cut1-state-file.md:18`)
 
@@ -62,14 +74,23 @@ The frozen rule in `.dev/tasks/done/TASK-WF-ruleCheck-20261227-080425/artifacts/
 > - Every line of the pass rule is measured and reported; hashes still match after the runs.
 > (`.dev/issues/1666/parts/05-cut1-state-file.md:29`)
 
+> - A total that misses one of the three steps is rejected.
+> (`.dev/issues/1666/parts/05-cut1-state-file.md:35`)
+
 ## Rule 3: saving 2, a cheaper model for simple helper steps
 
 > Background: today helper steps mostly run on the same large model as the main session. The idea under test: send simple lookups to a small model (Haiku) and keep writing and review on Sonnet 5.6, and note which model really answered each step. "Side A" is today's routing; "side B" adds only the routing map.
 > (`.dev/issues/1666/parts/06-cut2-model-by-step.md:5`)
 
+> What each answer does: Go: one trial pair, then the scored runs, then a PASS or FAIL for this saving. No go: this saving is reported as "not run".
+> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:7`)
+
 > 1. A frozen map of which kind of helper step goes to which model, a frozen price table, and a frozen list of allowed answering models per requested model.
 > (`.dev/issues/1666/parts/06-cut2-model-by-step.md:13`)
 
+> 3. The freeze, then the scored runs: 8 tasks, up to 3 repeats, interleaved, with this saving's own side A.
+> (`.dev/issues/1666/parts/06-cut2-model-by-step.md:15`)
+
 > No Opus 5.6 and no GLM 5.4 anywhere; never two large models in one test.
 > (`.dev/issues/1666/parts/06-cut2-model-by-step.md:18`)
 
@@ -98,6 +119,18 @@ Owner answer to that question, word for word: "A8 - part 06 -list price decides"
 > Background: every session starts by loading the instruction files (the `CLAUDE.md` files and everything they pull in) and the memory index. That text is paid for again and again. The idea under test: replace it with one short page of at most 8,000 bytes that may point to the long text. "Side A" loads today's text; "side B" loads only the short page.
 > (`.dev/issues/1666/parts/07-cut3-short-page.md:5`)
 
+> What each answer does: Go: one trial pair, then the scored runs, then a PASS or FAIL for this saving. No go: this saving is reported as "not run".
+> (`.dev/issues/1666/parts/07-cut3-short-page.md:7`)
+
+> Risks: a short page can drop a rule that matters. Each task therefore has a hidden check for a rule found only in the long text, and dropped rules are listed. A PASS adopts nothing: the live instruction files do not change.
+> (`.dev/issues/1666/parts/07-cut3-short-page.md:9`)
+
+> 1. The short page, written by a separate session that has seen neither the tasks nor the hidden checks.
+> (`.dev/issues/1666/parts/07-cut3-short-page.md:13`)
+
+> 3. The freeze, then the scored runs: 8 tasks, up to 3 repeats, interleaved, with this saving's own side A.
+> (`.dev/issues/1666/parts/07-cut3-short-page.md:15`)
+
 > Only the instruction files, what they pull in, and the memory index are replaced. The output style, skills, tools and hooks stay the same on both sides.
 > (`.dev/issues/1666/parts/07-cut3-short-page.md:18`)
 
@@ -118,6 +151,9 @@ Owner answer to that question, word for word: "A8 - part 06 -list price decides"
 
 ## Rules 5 and 6: shared by the two time savings
 
+> - Cases: Stage 1: 12 finished packages from `.dev/tasks/done/`. Stage 2, cuts 1 to 3: 8 small tasks with hidden checks, 3 repeats each, so 24 pairs per cut. Stage 2, cuts 4 and 5: 3 repeats of two worktrees running tests at the same time.
+> (`.dev/issues/1666/issue-body.md:41`)
+
 > - What is compared: A is today's setup, run in the same period. B is the same setup with exactly one cut. Cuts are never combined in this experiment.
 > (`.dev/issues/1666/issue-body.md:42`)
 
@@ -132,6 +168,9 @@ Owner answer to that question, word for word: "A8 - part 06 -list price decides"
 > Background: the full test run takes many minutes and often fails on something a quick check would have caught (a style fault, files out of step, a test that cannot even be collected). The idea under test: run a cheap job of at most 60 seconds first and start the full tests only if it passes. This saving is about time, not tokens, and needs no model call. "Side A" is the full run straight away; "side B" runs the cheap job first.
 > (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:5`)
 
+> What each answer does: Go: the cheap job is built, the measurements are taken and the saving gets a PASS or FAIL. No go: this saving is reported as "not run".
+> (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:7`)
+
 > 1. The cheap job: the style check, the check that source and local copies agree, and test collection, at most 60 seconds in total.
 > (`.dev/issues/1666/parts/08-cut4-cheap-checks.md:13`)
 
@@ -164,6 +203,9 @@ Owner answer to that question, word for word: "A8 - part 06 -list price decides"
 > Background: the issue reports that two worktrees that each used every processor core finished zero tests in 21 minutes. The idea under test: one limit shared by all worktrees, so test runs together never use more than the machine has (28 cores). This saving is about time and needs no model call. "Side A" is two test runs at once without the limit; "side B" is the same two runs under the limit.
 > (`.dev/issues/1666/parts/09-cut5-test-limit.md:5`)
 
+> What each answer does: Go: the limit is built, the timed runs are taken and the saving gets a PASS or FAIL. No go: this saving is reported as "not run".
+> (`.dev/issues/1666/parts/09-cut5-test-limit.md:7`)
+
 > 1. A small wrapper that takes one of two lock files before a test run starts (each stands for 14 test processes) and frees it when the run ends or is killed. The parallel test plugin is added for the run only; the project's dependency list does not change.
 > (`.dev/issues/1666/parts/09-cut5-test-limit.md:13`)
 
@@ -198,8 +240,10 @@ Owner answer to that question, word for word: "Part 09 - baseline is too paralle
 
 ## Where the two owner answers are recorded
 
-`.dev/decisions/issue-1666.jsonl`, line 38 (a local record, not in git), which holds the coordinator's message msg_8ce7e7a1869e quoting both answers.
+`.dev/decisions/issue-1666.jsonl`, line 38 (a local record, not in git). That row is a record the decision tool flagged as `unverified_source`; its text is a session summary that restates the coordinator's message msg_8ce7e7a1869e and quotes both answers. It is not the message itself.
 
 ## Differences between the sources
 
-The issue's 1% recorder line is replaced by rule 1. The two owner answers settle the questions of rules 3 and 6. No other difference between the parts, the issue text and these answers was found.
+The issue's 1% recorder line is replaced by rule 1. The two owner answers settle the questions of rules 3 and 6.
+
+Line 15 of part 03 says only a model-service error or a missing total voids a run; line 16 of part 03, and line 31 of part 06, say a reply from a model outside the allowed list voids the run too. The coordinator's order of 2026-12-27 (message msg_855489dc1f00) settles it: "add line 16 (a wrong-model reply voids the run)". So a wrong-model reply voids the run, as well as the two causes of line 15.

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T3.AC2 at=.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/pass-rules.md:42 anchor="Every line of each of the parts 05 to 09 that decides a result appears in its rule" chk=y,n,n,n family=missing-condition fix=Add line 7 of parts 05 to 09. first=A1 origin=new: The "not run" lines are missing.
F1.2 sev=blocking trigger=B1 ac=T3.AC2 at=.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/pass-rules.md:42 anchor="Every line of each of the parts 05 to 09 that decides a result appears in its rule" chk=y,n,n,n family=missing-condition fix=Add 05:14 and 05:35. first=A1 origin=new: Which token total is read is missing.
F1.3 sev=blocking trigger=B1 ac=T3.AC2 at=.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/pass-rules.md:13 anchor="Every line of each of the parts 05 to 09 that decides a result appears in its rule" chk=y,n,n,n family=missing-condition fix=Add line 15 of parts 05 to 07 and issue line 41. first=A1 origin=new: The size of the scored set is missing.
F1.4 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/pass-rules.md:205 anchor=.dev/issues/1666/parts/03-paired-runner.md:15 chk=n,y,n,y family=source-difference fix=State the difference between 03:15 and 03:16 and 06:31 and how the coordinator's order settles it. first=A1 origin=new: The file says no other difference was found, which is false.
Saved-probe re-check hit locations (may be empty): 
after: hit lines 16 51 54 57 78 86 92 123 126 129 132 155 172 207 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
