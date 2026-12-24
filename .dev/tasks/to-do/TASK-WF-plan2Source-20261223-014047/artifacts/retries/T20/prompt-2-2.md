e537d98106c9a86cb115eddba01d9986de90a7ac
Review one task for spec compliance.

Task brief: ## Task 20: Write the pipeline test suite of spec section 12

Depends on: Task 19

Builds from: `.dev/issues/917/spec/decide-spec.md` section 12 (items 1 to 13, 15 and 16) and section 11 ("Long runs"). Create `tests/skills/test_decide_pipeline_suite.py` and its fixtures in `tests/skills/decide/fixtures/` with the hash manifest: the converted exemplar replay and the counterexample as invented equivalents, field deletion, forged-authority mutations, reader and render mutations, owner-answer re-entry, the 40-card partial pack, served-model collision, boundaries (0, 1 and 40 decisions), recording and resume, contract and version guard, the exit-code collision test (20, 21 and 22 against the codes other tools use), owner answer through the CLI, the engine-edit guard, and the tools-free reader. The 40-card live dry run is not written here; the stage-timeout and call-cap stop are tested with a fake clock.

Covers: REQ-917007

Acceptance criteria:
- T20.AC1: `uv run pytest tests/skills/test_decide_pipeline_suite.py -v` passes and each of the listed groups has at least one test that fails when its mutation is removed from the code under test (shown by a mutation case in the file).
- T20.AC2: The fixture manifest hashes every fixture; no fixture holds text copied from a private session file.
- T20.AC3: The exit-code collision test lists the codes it checks and fails when a new tool uses 20, 21 or 22 for a different meaning.

Notes for this task: (1) The diff may hold records under .dev/ that are not part of the task. (2) Spec section 12 item 14 (the 40-card live dry run) is excluded by the task text. The two writer bullets of item 10 belong to a writer this plan does not build. (3) The diff also holds two fixes of an earlier task, ordered by the coordinator and already reviewed on their own: only the answered card gets the extra repair, and record-plan accepts only the newest answer of a card (record.py and its tests). They are in scope and not part of this task. (4) After the second review the coordinator ordered on 2026-12-23, and these are requirements under review: "list, and stop on a set limit. Timeout: (1) the stop sits where every model call is reserved, next to the call cap, so it cannot be skipped. (2) The 120 seconds stay only the mark for moving to the background; with no limit in the request the run state and the result say 'stage limit: none set', never 120. (3) Cards not passed when the limit is reached become BLOCKED with the reason 'stage timed out' and the result is PARTIAL; calls already running are not killed, and the text says so. (4) Marking a stage as running again, or resuming, does not restart its clock. (5) Write down as open: the default limit comes from the 40-card trial run (owner, chat, 2026-11-27, question 13: 'yes'). Exit codes: each of the 19 entries has its meaning and is found by file and use, not by line number; an entry whose use is gone fails the test too. You may edit the finished tasks' files for this stop only, and run those tasks' tests again." Edits to models.py, run.py, contract.py, the stage notes and the two spec files for the stop are therefore authorized. The list holds 20 entries because the final scan found one use more than the 19 counted earlier. The known limit (a number returned by a file that never exits and used as an exit code elsewhere) is recorded in departures.md. (5) The clock adds up the time a stage is marked running; with a limit set, a call for a stage not marked running is refused; preflight test calls (kind smoke) are exempt from that.

Global constraints: the plan's `## Constraints` section, quoted in full:
- Authority: the head section of `./source.md` (the refresh of 2026-12-23) binds over every later section of it and over the track files; `./source.md` sections 4 and 5 bind where they differ from the track files named in section 2 of the source; `.dev/issues/917/spec/contract.md` binds as amended by section 4.1 of the source. Task 1 applies those amendments to `contract.md`. Each task names the source section and the track file section it builds from; the track files are `.dev/issues/917/tracks/track-b/merged-requirements.md` (section 18) and `.dev/issues/917/tracks/track-c/merged-requirements.md` (section 19). The owner's answers are in `.dev/issues/917/owner-direction-20261217-addendum-1.md`, `.dev/issues/917/owner-direction-20261217-addendum-2.md` and `.dev/issues/917/owner-direction-20261217-addendum-3.md` (G-769, SH-1, SH-4, A-1, A-2) (the owner's words are quoted verbatim in their appendices); where an addendum disagrees with a track file or an earlier text, the addendum wins.
- Preconditions from plan 1 (merged by pull requests 1577 and 1621 and test fix 1655): the package `src/superclaude/cli/review/decide/` with `commands.py`, `contract.py`, `eval/runner.py`, `eval/freeze.py` and `eval/cli.py`; `src/superclaude/commands/decide.md`; `src/superclaude/skills/sc-decide-protocol/SKILL.md` with `refs/v0-prompt.md`; the `v0` command; the study 1 baseline results and its frozen `analysis-plan.md`. A task that needs one of them and finds it missing ends with one `DECISION NEEDED:` line naming the missing file and makes no edit.
- Built by issue 1623 (pull request 1644) and not rebuilt by this plan: `superclaude asks decide build`, `route`, `reply-text`, `delivered` and `sent` (`src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/cli/asks/decision_decide.py`, reference `docs/reference/decision-ledger.md`); the coordinator's Decide step in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`; the worker contract paragraph "Decide on a relayed Dispatch question (issue 1623)" in `src/superclaude/core/WORKER-CONTRACT.md`; the `[coordinator` prefix, the `re_relay` reopen and the `multi_select` flag of the ask store. The five ask categories `fact`, `prior-answer`, `open-decision`, `high-stakes` and `owner-only` of the ledger are the classes F, P, D, H and N of the design; there is no second class table. Where this plan changes that code it changes it in place.
- Single writer: each file has one owner among the tasks below. `commands.py` and `contract.py` of the decide package are edited by Tasks 1 and 2 only; `runner.py` and `calls.py` of the eval package are edited by Task 9 only (`runner.py` in `Run.__init__`, `keys_of` and the dispatch entry, `calls.py` in `read_calls`) (MF-02, MF-03); `SKILL.md` and `commands/decide.md` by Task 7 only; `WORKER-CONTRACT.md` by Task 24 only; `src/superclaude/cli/asks/decision_decide.py`, `src/superclaude/cli/asks/decide_commands.py` and `docs/reference/decision-ledger.md` by Tasks 22 and 25 in that order; `refs/watch.md` of the coordinator protocol by Tasks 23 and 28 in that order; the existing tests `tests/skills/test_decide_v0_primitive.py` by Task 7 only, and the existing tests `tests/asks/test_decision_decide_build.py`, `tests/asks/test_decision_decide_route.py`, `tests/asks/test_decision_decide_commands.py` and `tests/asks/test_decision_decide_docs.py` by Tasks 22 and 25 in that order, each edited in place. Other tasks create their own new files.
- Parallel work: Tasks 1, 3 and 21 depend on no other task and may run at the same time; Task 5 may start once Task 2 is done; every other ordering is in the `Depends on:` lines.
- Owner answers: the owner has answered Q3 (loose), OD-1 to OD-5, B1 (option a), B6 (eval-only unless the 25 percent margin is met), B7 (kept with the 40 percent reversal test) and SH-1 to SH-4. Each task that builds one of them quotes the addendum row that authorizes it and is not gated. Every owner answer (G-769, A-1, A-2 and SH-1 to SH-4 of source section 7 included) is built and cited by its addendum file, and SH-3 stands as written; no gated edit remains. A-1 answered: the repository is treated as public, so real cases and the owner's answers (keys) stay out of every checkout and scores are committed.
- Drafts only, never live (owner, 2026-12-23, chat: "no for now, with a timeline to proceed to straight to workers after a trial period"): no task turns live answering on, and none removes, renames or changes the default of the `--live` switch of `asks decide route`. Every Decide result stays a draft that the coordinator shows to the person. The timeline the owner mentions has not been given and no task invents one.
- Model names are read, not written in: pull request 1654 (open, another person) replaces Claude Opus 5.5 and Claude Sonnet 5.5 with 5.6 in `src/superclaude/cli/review/data/review-tiers.default.json`. A task or a freeze reads that file as it is on the day it runs and records its hash; no task hard-codes a model version as an expected value.
- Live (paid) runs are three and each is named: LR-6 (Task 11, a launch-profile and holdback probe, outside scoring), LR-5 (Task 13, the study 2 run, the run plan 1 named "LR-5 Phase 3"), and LR-7 (Task 30, the study 3 run). They are the owner's to start (owner, 2026-12-23): a task that names one prepares everything, makes no live model call, ends with one `DECISION NEEDED:` line that names the run and its ready command, and finishes when the run notes record the owner's start. The ready command of LR-5 and LR-7 includes `eval judge` and the owner's start covers it (LR-6 is outside scoring and has nothing to judge); calibration (`eval calibrate`) is a fourth owner-started step when a study needs it (MF-07). No other task makes a live model call. The 40-card live dry run of spec section 12 item 14 needs the owner's approval and is not one of them. The one-week shadow run of source section 4.5 is a host step run by the coordinator, not a task of this plan.
- Frozen numbers: the owner's numbers are named fields of the frozen analysis plans and are hashed with the scorers group: `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` (the owner's rule "count 25% fewer bad decisions"; a bad decision is an arm's call that the Track A judges rate worse than the owner's answer, a failed call counting as bad, so bad is 1 minus the not-worse rate Q; `deep-opus` enters the production deep panel only if its bad count is at most 0.75 times that of the best non-Opus configuration on the same cases and its consistency, the share of cases where all repeats agree, is no lower; both fields are defined in the analysis plans of studies 2 and 3 and copied from plan 1's analysis plan), `reversal_time_ratio: 1.40` and `reversal_tokens_ratio: 1.40` (study 2). A change means a rerun, never a rescore. The launcher (the code that builds a `decide` arm's launch profile) is outside the freeze "for now" (owner, 2026-12-22); each analysis plan says so in one line.
- Private material: real case text, keys, runs and judgments stay in the private data root of a study (the folder `eval freeze` prints) and never in a tracked file; a tracked file names no path under the user's home as a value. Fixtures in `tests/` hold invented or already public text only, with a hash manifest. The shadow results files (SH-4) hold hashes and option ids only, never question or option text.
- Distributable files are edited under `src/superclaude/` and mirrored by `make sync-dev`; the project `.claude/` copy is never staged. Picker ids (`claude-gw-...`) appear only in the agent files of `src/superclaude/agents/`.
- Stop rules (each ends the task with one `DECISION NEEDED:` line and starts no later live call): a plan 1 precondition is missing; the canary or a launch-profile check of Task 11 fails; `eval verify` finds a hash mismatch; the baseline `v0` arm or every quick arm of a study loses its smoke call; the judge calibration of a study fails.
- A call count in an acceptance check is the planned count less the calls a stop rule prevented, stated in the run notes. For an arm whose number of calls depends on the data the planned count is a range from the fewest possible calls to its call cap, and the check is that the count lies inside it.
Start sha: e537d98106c9a86cb115eddba01d9986de90a7ac
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T20/full-2-2.diff (it is `git diff` of the start snapshot tree e537d98106c9a86cb115eddba01d9986de90a7ac against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/decisions/issue-917.jsonl b/.dev/decisions/issue-917.jsonl
index 01f90a874..4823ec0f7 100644
--- a/.dev/decisions/issue-917.jsonl
+++ b/.dev/decisions/issue-917.jsonl
@@ -135,3 +135,6 @@
 {"v":1,"event":"asked","event_id":"asked:ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0","ask_id":"ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0","at":"2026-12-23T12:50:43Z","by":"engine:asks","code":"q-5df07b","worktree":"issue-917","session":"b291f45d-39f4-4aa0-952e-1a9e2f398bea","run":"run_194a4f5c4a71","dispatch":null,"kind":"marker","question":"May I fix these three faults and have Task 19 reviewed again, under the same leave you gave for later tasks? Category: open-decision Context: Your leave covers later tasks, and for this fix you said \"One review\", so I have stopped. The fixes are about 20 lines: an instruction to run preflight before the first model call; a check that a card for an open question keeps every option the caller gave, under the caller's id; and a corrected sentence in the record. The check would also refuse a card that drops one of the caller's options. Options: - Fix, with the same leave for Task 19: I fix all three with tests and review again, up to three rounds, and ask you only in the cases your leave lists. - Fix, one review only: I fix all three, review once, and ask you again if anything blocks. - Leave it stopped: Task 19 stays incomplete with these faults in place, and I go on to Task 20.  Recommend: Fix, with the same leave. The first two would break a real run, and all three are small. Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T19/review-2.md`","options":[],"payload_hash":"0a4498c51753e8eecd9889d448c68f3ff071575cfd232db404590197bfe860fe","asked_at":"2026-12-23T12:49:45Z"}
 {"v":1,"event":"classified","event_id":"classified:ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0:ask-format/1","ask_id":"ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0","at":"2026-12-23T12:50:43Z","by":"engine:asks","category":"open-decision","complexity":"unspecified","taxonomy_version":"ask-format/1","fields":{"question":"May I fix these three faults and have Task 19 reviewed again, under the same leave you gave for later tasks?","options":[{"label":"Fix, with the same leave for Task 19","effect":"I fix all three with tests and review again, up to three rounds, and ask you only in the cases your leave lists."},{"label":"Fix, one review only","effect":"I fix all three, review once, and ask you again if anything blocks."},{"label":"Leave it stopped","effect":"Task 19 stays incomplete with these faults in place, and I go on to Task 20."}],"recommend":{"label":"Fix, with the same leave. The first two would break a real run, and all three are small.","authority":null,"reason":""},"context":"Your leave covers later tasks, and for this fix you said \"One review\", so I have stopped. The fixes are about 20 lines: an instruction to run preflight before the first model call; a check that a card for an open question keeps every option the caller gave, under the caller's id; and a corrected sentence in the record. The check would also refuse a card that drops one of the caller's options.","risk":null,"evidence":["`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T19/review-2.md`"],"prior_answer":null,"multi_select":false,"quality":["T5"]}}
 {"v":1,"event":"flagged","event_id":"flagged:unverified_source:ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0:12f5d9f8-ad43-4b79-b8e0-eb66f99dfd92","ask_id":"ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0","at":"2026-12-23T12:55:57Z","by":"engine:asks","reason":"unverified_source","candidates":["ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0"],"words":"Coordinator, answer to q-5df07b (issue 917, Task 19): fix, with the same leave for Task 19, and that leave holds for every later task too. One point on the second fault: a card for an open question keeps every option the caller gave under the caller's id; when the pipeline finds an option impossible, the card says so on that option and never drops it. In future asks please write 'Recommend: <option label> (Agent triage): <reason>', because without the authority word our Decide command cannot read the question.","evidence":{"record_uuid":"12f5d9f8-ad43-4b79-b8e0-eb66f99dfd92","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-917/b291f45d-39f4-4aa0-952e-1a9e2f398bea.jsonl"}}
+{"v":1,"event":"asked","event_id":"asked:ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:5fec1350-0c32-479e-ba4b-aea1fe9211b2#0","ask_id":"ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:5fec1350-0c32-479e-ba4b-aea1fe9211b2#0","at":"2026-12-23T13:30:53Z","by":"engine:asks","code":"q-52408a","worktree":"issue-917","session":"b291f45d-39f4-4aa0-952e-1a9e2f398bea","run":"run_194a4f5c4a71","dispatch":null,"kind":"marker","question":"How should I finish Task 20's two remaining faults, the exit-code test and the missing timeout stop? Category: open-decision Context: For the exit codes, following variables one by one would keep missing forms. A list avoids that: today 19 places in scripts that exit use a plain 20, 21 or 22 for other things, and the test would fail on any new one until someone adds it to the list. For the timeout, the only default today is 120 seconds, which marks when a stage moves to the background. Stopping there would cut normal runs. Options: - List and stop on a set limit: the test keeps the reviewed list of those places. No new model call is allowed once a stage runs past a limit the request itself sets; with no limit set, nothing stops. About 35 lines, partly in code from finished tasks. - List and record the timeout: the same list. The missing stop is written down as open until the 40-card trial run gives a real limit. - Leave it stopped: Task 20 stays incomplete, and I go on to Task 22.  Recommend: List and stop on a set limit (Agent triage): it meets the task's wording without cutting normal runs. Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T20/review-2.md`","options":[],"payload_hash":"d1554e5e3218c2dcc3b8a5b275bef8b17d71140e5f57bcbbd4add092b9684ffd","asked_at":"2026-12-23T13:29:25Z"}
+{"v":1,"event":"classified","event_id":"classified:ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:5fec1350-0c32-479e-ba4b-aea1fe9211b2#0:ask-format/1","ask_id":"ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:5fec1350-0c32-479e-ba4b-aea1fe9211b2#0","at":"2026-12-23T13:30:53Z","by":"engine:asks","category":"open-decision","complexity":"unspecified","taxonomy_version":"ask-format/1","fields":{"question":"How should I finish Task 20's two remaining faults, the exit-code test and the missing timeout stop?","options":[{"label":"List and stop on a set limit","effect":"the test keeps the reviewed list of those places. No new model call is allowed once a stage runs past a limit the request itself sets; with no limit set, nothing stops. About 35 lines, partly in code from finished tasks."},{"label":"List and record the timeout","effect":"the same list. The missing stop is written down as open until the 40-card trial run gives a real limit."},{"label":"Leave it stopped","effect":"Task 20 stays incomplete, and I go on to Task 22."}],"recommend":{"label":"List and stop on a set limit","authority":"Agent triage","reason":"it meets the task's wording without cutting normal runs."},"context":"For the exit codes, following variables one by one would keep missing forms. A list avoids that: today 19 places in scripts that exit use a plain 20, 21 or 22 for other things, and the test would fail on any new one until someone adds it to the list. For the timeout, the only default today is 120 seconds, which marks when a stage moves to the background. Stopping there would cut normal runs.","risk":null,"evidence":["`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T20/review-2.md`"],"prior_answer":null,"multi_select":false,"quality":[]}}
+{"v":1,"event":"flagged","event_id":"flagged:machine_record:ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:5fec1350-0c32-479e-ba4b-aea1fe9211b2#0:1ae17b3f-c035-4286-a2c5-b5e983c1825e","ask_id":"ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:5fec1350-0c32-479e-ba4b-aea1fe9211b2#0","at":"2026-12-23T13:35:46Z","by":"engine:asks","reason":"machine_record","candidates":["ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:5fec1350-0c32-479e-ba4b-aea1fe9211b2#0"],"words":"<task-notification>\n<task-id>a729fd5831234d053</task-id>\n<tool-use-id>toolu_01HBhwph6gJhJC9eDRDiVeeK</tool-use-id>\n<output-file>/tmp/claude-1000/-home-coder-workspaces-worktrees-IronClaude-issue-917/da2e4738-6756-413e-a1f6-c716e021c8fe/tasks/a729fd5831234d053.output</output-file>\n<status>completed</status>\n<summary>Agent \"Review the two Task 19 fixes\" finished</summary>\n<note>A task-notification fires each time this agent stops with no live background children of its own. The user can send it another message and resume it, so the same task-id may notify more than once.</note>\n<result>**Earlier blocking findings:** none. This is the first review of the reopened task.\n\n**Acceptance criteria** (all paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-917`)\n\n- **T19.AC1, met** (resume refuses changed files, schema mismatch, version output and old-command message). Citations:\n  - `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_run.py:139` (changed files refuse resume)\n  - `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_run.py:154` (schema mismatch exits 22)\n  - `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_run.py:167` (version output)\n  - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/skills/sc-decide-protocol/SKILL.md:11` (message for an older command)\n- **T19.AC2, met** (the report on two roles sharing one model). Citations:\n  - `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_run.py:226`, `:240` and `:256`\n  - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/collision.py:50`\n- **T19.AC3, met** (owner answers, the recording plan and the one extra repair). Citations:\n  - `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_run.py:309`, `:338` and `:397`\n- **T19.AC4, met** (a stubbed run writes only inside its own folder). Citation:\n  - `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_run.py:429`\n\n**The two reopened fixes** both work as ordered, going by the code:\n\n- **Replaced answers:** the recording plan now refuses an older answer and names both the old one and the newest one (`/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/record.py:165`). The test is at `test_run.py:358`.\n- **Extra repair:** only the card the answer names now gets it (`record.py:114`). The test is at `test_run.py:373`.\n\n**Findings**\n\nF3.1 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/record.py:5 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/record.py:114 chk=n,y,n,n family=stale-module-note fix=Reword the note at the top of the file: the answered cards and their dependents go back through the checks, and only the answered cards get one more repair. In the same edit, say at lines 8-9 that an edit must cite the card's newest answer.: The note at the top of the file still says the answered cards and every card that depends on one go back \"with one more repair each\". That is now false, because dependent cards get no extra repair. Lines 8-9 of the same note also say an edit may cite \"an answer of that card\", but an older answer is now refused.\n\nF3.2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/record.py:84 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/record.py:85 chk=n,n,n,n family=same-reference-correction fix=Log as a follow-up: refuse, by name, a known card and reference that arrives with different words or a different option.: This does not block and the behavior predates this change. A corrected answer under the same message reference (for example an edited GitHub comment) is silently dropped: the command succeeds, reports that no card was re-entered, and the recording plan still accepts the old words.\n\n**Not checked:** I did not run any tests, because this review is read-only and a test run writes files. I checked the two new tests and the one changed test line by reading them against the code.\n\n### Critical Files for Implementation\n- `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/record.py`\n- `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/claims.py`\n- `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_run.py`</result>\n<usage><subagent_tokens>111645</subagent_tokens><tool_uses>18</tool_uses><duration_ms>109092</duration_ms></usage>\n</task-notification>","evidence":{"record_uuid":"1ae17b3f-c035-4286-a2c5-b5e983c1825e","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-917/b291f45d-39f4-4aa0-952e-1a9e2f398bea.jsonl"}}
diff --git a/.dev/issues/917/spec/contract.md b/.dev/issues/917/spec/contract.md
index 5edb30052..2806518b8 100644
--- a/.dev/issues/917/spec/contract.md
+++ b/.dev/issues/917/spec/contract.md
@@ -30,7 +30,7 @@ Written 2026-12-17 by the step 0 worker of issue 917. Status: **proposal, the co
 | `preflight_ref` | no | (eval only, amendment A8) Absolute path of a preflight record: the smoke-call results of one arm and repeat. When it is valid (same panel hashes, or for a `direct-*` configuration the same configuration and seat-file digest, and the same session group) the run skips its own smoke calls and writes `preflight_calls: 0`. Without it every run smoke-calls |
 | `call_cap` | no | Maximum agent calls in the run. Default: 1.5 times the batched total of spec section 13 (about 45 for five open cards, 350 for 40) |
 | `max_parallel` | no | Maximum calls at the same time, per stage. A number (default 3, owner decision 14) or an object keyed by stage name |
-| `stage_timeout_s` | no | Per-stage time limit in seconds. Provisional until the 40-card dry run (spec section 13) |
+| `stage_timeout_s` | no | Per-stage time limit in seconds. Provisional until the 40-card dry run (spec section 13). **[rev 2026-12-23]** No default: without it nothing is stopped, and the result's `stage_limit` says `none set`; past it no new call is reserved and the cards that have not passed are BLOCKED, "stage timed out" |
 | `origin` | no | Who asked: `kind` (`cli`, `worker`, `coordinator`, `decision-session`, `eval` or, since issue 1623, `ask-ledger`) and, where known, `ask_id`, `worktree`, `session`, `requested_by`, `labels` and `reply_route` (amendment A6: `dispatch-reply`, `person-only` or `none`; any other value is refused). Track C fills in the kinds and the reply route; Decide only records it in the result |
 
 **Fields the request must never carry** (checked by `intake`, spec section 4): `recommendation`, `pick`, `classification`, `prior_verdict`, and, for the eval's sake, `answer`, `owner_answer` and `human_answer`. The owner's actual answer to a case is kept by the eval runner and never reaches a pipeline under test. The words "owner", "accepted" and "decided" inside `question` or `context` are recorded as Unverified authority claims (spec section 3).
diff --git a/.dev/issues/917/spec/decide-spec.md b/.dev/issues/917/spec/decide-spec.md
index d4b86d273..deae1eb1f 100644
--- a/.dev/issues/917/spec/decide-spec.md
+++ b/.dev/issues/917/spec/decide-spec.md
@@ -315,6 +315,8 @@ A script catches an illegal state-and-label pair; the semantic check catches a f
 
 **Repairs.** Per card: the initial read plus at most two repairs, counted by script in `checks.json`. Each owner-answer regeneration of a card adds one repair to that card's allowed count (owner decision 2, section 15); the count is not reset, only cards the answer names get the extra repair, and the per-run call cap still bounds the run. Any repair that edits a field containing a claim re-extracts and re-verifies that card's claims before the next blind read (probe INV-010). Correcting a label after the debate requires reconsidering every conclusion that depended on it. A card still failing after two repairs is BLOCKED (section 2). **[rev 2026-12-17]** This per-card cap is a different rule from the review engine's per-loop cap, which rose from 2 fix cycles (3 reviews) to 3 fix cycles (4 reviews) (`src/superclaude/cli/review/ledger.py` line 63; `merge_round` refuses a round past it, line 149). They count different things (one card's repairs against a whole document's review rounds) and neither replaces the other; section 17 states how they relate.
 
+**[rev 2026-12-23]** `record-plan` accepts an edit only when it cites the newest recorded answer of its card, and refuses a replaced one by name.
+
 **Invalidation and resume.** If a cited line, merge status or owner quotation changes after verification, the digest check invalidates the affected claims and cards. An interrupted run keeps its partial files marked incomplete; a resume may reuse only outputs whose input digests still match. A stopped, refused or timed-out agent is a failed stage, never an empty success.
 
 ## 8. Sensitivity stage (brief question 8)
@@ -402,6 +404,8 @@ Controls address propagation, not just wording: correcting a label after the deb
 
 **Long runs.** Any stage over 120 seconds runs in the background and writes a state file the skill polls. The contract states a per-stage timeout and the per-run call cap. The thresholds stay provisional until a 40-card dry run is measured before the first release (run time is UNVERIFIED).
 
+**[rev 2026-12-23]** The 120 seconds only move a stage to the background. A stage limit applies only when the request sets one; a default limit is open until the 40-card dry run measures it (owner, chat, 2026-11-27, question 13: "yes").
+
 **Model teams and evals (added 2026-11-27 at the owner's request).** Decide shall let any stage whose calls do not depend on each other run those calls in parallel on different models, and shall let a team of models be changed and scored without editing an agent file. Nothing here is built. The production layer works with aliases today. The eval layer needs issues 915 and 916 (see "Blocked by" in section 0).
 
 1. **Two layers.** **[rev 2026-12-17] The reason for this item has changed; the design choice stays open for Track B.** Since issues 915 and 916 closed, an ordinary agent file may name a tier picker id or any gateway picker id (the 12 sonnet agents already say `claude-gw-tier1b`), so "alias-only to pass the test" no longer forces the split. What still argues for a role map is that an eval must change a role's model without editing an agent file; what argues for picker ids in the five agent files is that production then names the tier it really means. Track B settles it (section 18). As written on 2026-11-27: *Production layer:* the five `decide-*` agent files stay alias-only (`sonnet`, `haiku`, never `opus`), so the alias-policy test passes unchanged. *Eval layer:* a role map names the model for each role, and the engine resolves it at dispatch. A model id is never written into an agent file. This is the two-layer design of `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md`, section 4.
diff --git a/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md b/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
index 03c0cd296..0fc933aea 100644
--- a/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
+++ b/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
@@ -340,3 +340,25 @@ Coordinator's answer to q-5df07b, 2026-12-23, quoted:
   sent back", plan Task 7) is also used by another tool; the test says so and does not fail on it.
 - Review finding F2.11 (a dependent card gets an extra repair too) is open: the suite asserts only
   that a card with no link to the answer gets none.
+
+Coordinator, 2026-12-23, after the Task 19 review, quoted:
+
+> Coordinator, issue 917: fix the two gaps you recorded from the Task 19 review, after Task 20's review and under the same leave; they are small but not optional. (1) A replaced answer must not count: the recording plan accepts an edit only when it cites the owner's newest answer for that card, and refuses an older one by name. This is an owner-approval rule. (2) Only the card the answer names gets the extra repair, as the specification says; cards that depend on it are regenerated within their normal count. A test for each, one review for both. The two points about overlapping edits while recording are fine as recorded for the later GitHub-writing tool.
+
+- Task 19 reopened with a new start line for these two fixes (findings F2.11 and F2.12, the latter an
+  owner-approval rule, changed on the coordinator's order). This closes the Task 20 note about F2.11.
+
+Coordinator's answer to q-52408a, 2026-12-23, quoted:
+
+> Coordinator, answer to q-52408a (issue 917, Task 20): list, and stop on a set limit. Timeout: (1) the stop sits where every model call is reserved, next to the call cap, so it cannot be skipped. (2) The 120 seconds stay only the mark for moving to the background; with no limit in the request the run state and the result say 'stage limit: none set', never 120. (3) Cards not passed when the limit is reached become BLOCKED with the reason 'stage timed out' and the result is PARTIAL; calls already running are not killed, and the text says so. (4) Marking a stage as running again, or resuming, does not restart its clock. (5) Write down as open: the default limit comes from the 40-card trial run (owner, chat, 2026-11-27, question 13: 'yes'). Exit codes: each of the 19 entries has its meaning and is found by file and use, not by line number; an entry whose use is gone fails the test too. You may edit the finished tasks' files for this stop only, and run those tasks' tests again. One review, same leave for small faults.
+
+- Open: the default stage limit. It comes from the 40-card trial run (owner, chat, 2026-11-27,
+  question 13: "yes"). Until then a run has no limit unless its request sets `stage_timeout_s`.
+- The stop edits files of finished tasks (`models.py`, `run.py`, `contract.py`, stage notes, both
+  spec files), for this stop only.
+- The clock adds up the time a stage is marked running, so waiting for the owner between two
+  markings does not count. With a limit set, a call for a stage that is not marked running is
+  refused; preflight test calls are not a stage and are exempt from that.
+- The list holds 20 entries, not 19: the final scan also reads `exit()` calls and found one more
+  (`10**20` in `cli/issue_watch/cycle.py`). A number returned by a file that never exits itself and
+  used as an exit code by another file is still not seen.
diff --git a/src/superclaude/cli/review/decide/contract.py b/src/superclaude/cli/review/decide/contract.py
index e1f8bff48..b55679806 100644
--- a/src/superclaude/cli/review/decide/contract.py
+++ b/src/superclaude/cli/review/decide/contract.py
@@ -75,6 +75,7 @@ RESULT_EXTRA_KEYS = (
     "min_cli_version",
     "digests",
     "independence",
+    "stage_limit",
 )
 CLASSES = ("DECIDED", "LOCKED", "MOVED", "OPEN")
 STATUSES = ("ok", "BLOCKED", "failed")
@@ -430,6 +431,9 @@ def validate_result_extras(extra: Any, config: str) -> list[str]:
             problems.append("panel.seats must be a list of objects")
     if "timings" in extra:
         problems += _timings_problems(extra["timings"])
+    limit = extra.get("stage_limit", "none set")
+    if limit != "none set" and not (isinstance(limit, (int, float)) and limit > 0):
+        problems.append('stage_limit must be a number above 0 or "none set"')
     for key in ("module_version", "min_cli_version"):
         if key in extra and not (isinstance(extra[key], str) and extra[key]):
             problems.append(f"{key} must be a non-empty string")
diff --git a/src/superclaude/cli/review/decide/pipeline/models.py b/src/superclaude/cli/review/decide/pipeline/models.py
index 656299552..c9eab66af 100644
--- a/src/superclaude/cli/review/decide/pipeline/models.py
+++ b/src/superclaude/cli/review/decide/pipeline/models.py
@@ -49,6 +49,8 @@ RESERVATIONS = "reservations.jsonl"
 MODELS = "models.jsonl"
 OUTPUTS = "outputs"
 SLICES = "proxy-slices"
+STATE_FILE = "run-state.json"  # written by `contract --run`: the stage limit and clocks
+TIMED_OUT = "stage timed out"
 KINDS = ("call", "smoke")
 OUTCOMES = ("ok", "failed", "unknown")
 INVALID_STATUSES = ("substituted", "unserved", "unknown")
@@ -73,6 +75,40 @@ class CapReached(LedgerError):
         super().__init__("cap_reached", f"the call cap of {cap} is reached")
 
 
+class StageTimedOut(LedgerError):
+    def __init__(self, stages: list[str], limit: float) -> None:
+        super().__init__(
+            "stage_timed_out",
+            f"{TIMED_OUT}: {', '.join(stages)} ran past the stage limit of {limit} s; no "
+            "new call is reserved, and calls already running are not stopped",
+        )
+
+
+def elapsed(held: dict[str, Any], now: datetime | None = None) -> float:
+    """Seconds a stage has been marked running, over all the times it was."""
+    total = held.get("spent_s", 0)
+    if "since" in held:
+        since, read = (
+            datetime.strptime(t, _TIME_FORMAT).replace(tzinfo=timezone.utc)
+            for t in (held["since"], _now())
+        )
+        total += ((now or read) - since).total_seconds()
+    return total
+
+
+def past_limit(state: dict[str, Any]) -> list[str]:
+    """The stages that ran past the limit the request set; none when it set none."""
+    limit = state.get("stage_limit")
+    if not isinstance(limit, (int, float)):
+        return []
+    return [n for n, held in state.get("stages", {}).items() if elapsed(held) > limit]
+
+
+def _run_state(run: Path) -> dict[str, Any]:
+    path = run / STATE_FILE
+    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
+
+
 def _now() -> str:
     return datetime.now(timezone.utc).strftime(_TIME_FORMAT)
 
@@ -232,6 +268,17 @@ def reserve(
         done = {r["attempt_id"]: r for r in rows(run)}
         if kind == "call" and sum(1 for r in held if r["kind"] == "call") >= call_cap:
             raise CapReached(call_cap)
+        state = _run_state(run)
+        if late := past_limit(state):
+            raise StageTimedOut(late, state["stage_limit"])
+        marked = state.get("stages", {}).get(stage, {}).get("status")
+        if kind == "call" and "stage_limit" in state and marked != "running":
+            if isinstance(state["stage_limit"], (int, float)):
+                raise LedgerError(  # else a call could be made that no clock counts
+                    "stage_not_running",
+                    f"mark the stage {stage} running before its call: the stage limit "
+                    "counts from the mark",
+                )
         key = call_key(stage, panel_role, card_ids, input_digest)
         earlier = [r for r in held if r["kind"] == kind and _key_of(r) == key]
         for old in earlier:
diff --git a/src/superclaude/cli/review/decide/pipeline/record.py b/src/superclaude/cli/review/decide/pipeline/record.py
index 57df40953..ab1f6b31e 100644
--- a/src/superclaude/cli/review/decide/pipeline/record.py
+++ b/src/superclaude/cli/review/decide/pipeline/record.py
@@ -3,10 +3,11 @@
 `answer --dir <run> --answer <file>` takes `{"answers": [{"card", "words", "reference",
 "revision", "option_id", "scope", "authorizes"}]}`: the owner's exact words, where they were
 said and what they allow. The answered cards, and every card that depends on one through
-`edges.json`, go back through the checks with one more repair each; other cards are untouched.
+`edges.json`, go back through the checks; only the answered cards get one more repair. Other
+cards are untouched.
 
 `record-plan --dir <run> --edits <file>` takes `{"edits": [{"card", "answer", "target",
-"change"}]}`, `answer` being the reference of an answer of that card, and writes
+"change"}]}`, `answer` being the reference of the newest answer of that card, and writes
 `recording-plan.md`. It is a plan only: nothing is ever written to GitHub.
 
 Exit 0: recorded. Exit 1: refused, with a named error. Exit 2: bad input.
@@ -111,9 +112,9 @@ def answer(run_dir: Path, data: Any) -> dict[str, list[str]]:
     again = sorted(named | dependents(edges, named))
     for card_id in again:
         held = checks.setdefault(card_id, {"repairs": 0})
-        # one more repair for a regenerated card, and every check runs again
-        held["owner_regenerations"] = held.get("owner_regenerations", 0) + 1
-        held.update(state="repair", sha256=None)
+        if card_id in named:  # the answered card alone gets one more repair
+            held["owner_regenerations"] = held.get("owner_regenerations", 0) + 1
+        held.update(state="repair", sha256=None)  # every check runs again
         for key in ("blind", "blocked_by", "defects", "defects_sha256"):
             held.pop(key, None)
     claims._write(run_dir / ANSWERS_FILE, {"answers": recorded + new})
@@ -153,6 +154,7 @@ def record_plan(run_dir: Path, data: Any) -> int:
     loaded, checks, _ = cards.load(run_dir)
     held_cards = {card["id"]: (card, digest) for _, card, digest in loaded}
     said = {(a["card"], a["reference"]): a for a in answers(run_dir)}
+    newest = {a["card"]: a["reference"] for a in answers(run_dir)}  # the last one wins
     edits = claims._load(run_dir, PLAN_FILE, "edits", [])
     for row in rows:
         card_id = row["card"]
@@ -161,6 +163,11 @@ def record_plan(run_dir: Path, data: Any) -> int:
             raise RecordError(
                 f"E-PLAN-NO-ANSWER: card {card_id} has no owner answer {row['answer']}"
             )
+        if row["answer"] != newest[card_id]:
+            raise RecordError(
+                f"E-PLAN-OLD-ANSWER: card {card_id}: the answer {row['answer']} was "
+                f"replaced; cite the newest one, {newest[card_id]}"
+            )
         card, digest = held_cards[card_id]
         if cards.card_state(checks.get(card_id, {}), digest) != "passed":
             raise RecordError(
diff --git a/src/superclaude/cli/review/decide/pipeline/run.py b/src/superclaude/cli/review/decide/pipeline/run.py
index 5283464b9..acb69c943 100644
--- a/src/superclaude/cli/review/decide/pipeline/run.py
+++ b/src/superclaude/cli/review/decide/pipeline/run.py
@@ -37,7 +37,7 @@ from superclaude.cli.review.decide.pipeline import legend as lg
 from superclaude.cli.review.decide.pipeline import preflight as pf
 from superclaude.cli.review.decide.pipeline.quick import Refused, _ref_text
 
-STATE_FILE = "run-state.json"
+STATE_FILE = models.STATE_FILE
 STATE_SCHEMA = "decide-run-state/1"
 MIN_CLI_VERSION = "6.5.0"  # the module version this contract was added in
 # the stage order of `refs/stages.md`
@@ -62,6 +62,7 @@ STATES = ("READY", "PARTIAL", "EMPTY", "AWAITING_OWNER")
 MAX_PARALLEL = 3
 LONG_STAGE_S = 120
 CAP = "cap reached"
+NO_LIMIT = "none set"  # no `stage_timeout_s` in the request: nothing is stopped
 _TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
 
 
@@ -156,7 +157,7 @@ def open_run(run_dir: Path) -> dict[str, Any]:
         "call_cap": request.get("call_cap")
         or default_call_cap(len(request["decisions"])),
         "max_parallel": request.get("max_parallel", MAX_PARALLEL),
-        "stage_timeout_s": request.get("stage_timeout_s", LONG_STAGE_S),
+        "stage_limit": request.get("stage_timeout_s", NO_LIMIT),
         "stages": {},
         "started_at": _now(),
     }
@@ -182,7 +183,12 @@ def mark(
         raise RunError(1, f"E-STAGE-ORDER: {stage} waits for {', '.join(open_stages)}")
     held = state["stages"].setdefault(stage, {})
     held["status"] = status
-    held["started_at" if status == "running" else "finished_at"] = _now()
+    if status == "running":  # marking it again restarts nothing
+        held.setdefault("started_at", _now())
+        held.setdefault("since", _now())
+    else:
+        held.update(spent_s=models.elapsed(held), finished_at=_now())
+        held.pop("since", None)
     claims._write(run_dir / STATE_FILE, state)
     if context:  # the claim check needs a context for every earlier stage
         path = run_dir / "run-record.jsonl"
@@ -192,16 +198,13 @@ def mark(
 
 
 def over_timeout(state: dict[str, Any], now: datetime | None = None) -> list[str]:
-    """The running stages that have taken longer than the stage timeout."""
-    now = now or datetime.now(timezone.utc)
-    out = []
-    for name, held in state["stages"].items():
-        if held["status"] == "running":
-            started = datetime.strptime(held["started_at"], _TIME_FORMAT)
-            age = (now - started.replace(tzinfo=timezone.utc)).total_seconds()
-            if age > state["stage_timeout_s"]:
-                out.append(name)
-    return out
+    """The running stages past the mark for moving to the background. Nothing stops them here:
+    the limit of the request is `stage_limit`, applied where a call is reserved."""
+    return [
+        name
+        for name, held in state["stages"].items()
+        if held["status"] == "running" and models.elapsed(held, now) > LONG_STAGE_S
+    ]
 
 
 def _card_row(
@@ -231,7 +234,8 @@ def _card_row(
 
 def finish(run_dir: Path, state: dict[str, Any]) -> int:
     """Writes `result.json` from the cards as they stand. No card changes. When the call cap is
-    reached, the cards that have not passed are recorded as BLOCKED, "cap reached"."""
+    reached, or a stage ran past its limit, the cards that have not passed are recorded as
+    BLOCKED, "cap reached" or "stage timed out"."""
     request = _request(run_dir)
     out, models_path = run_dir / "result.json", run_dir / models.MODELS
     claims._refuse_links(out, models_path)
@@ -248,18 +252,22 @@ def finish(run_dir: Path, state: dict[str, Any]) -> int:
     ids = {card["id"] for _, card, _ in loaded}
     extra = {k: state[k] for k in ("module_version", "min_cli_version", "digests")}
     extra["invalid_calls"] = models.invalid_calls(models.rows(run_dir))
-    if len(held_calls) >= cap:  # spec section 13: deliver PARTIAL, the rest BLOCKED
+    stop = CAP if len(held_calls) >= cap else None
+    if stop is None and models.past_limit(state):
+        stop = models.TIMED_OUT
+    extra["stage_limit"] = state.get("stage_limit", NO_LIMIT)
+    if stop:  # spec section 13: deliver PARTIAL, the rest BLOCKED
         for _, card, digest in loaded:
             held = checks.get(card["id"], {})
             if cards.card_state(held, digest) not in ("passed", "BLOCKED"):
                 checks[card["id"]] = {
                     **held,
                     "state": "blocked",
-                    "defects": [CAP],
+                    "defects": [stop],
                     "defects_sha256": digest,
                 }
         for rid in cards.uncovered(run_dir, loaded):
-            checks[rid] = {"state": "blocked", "defects": [CAP]}
+            checks[rid] = {"state": "blocked", "defects": [stop]}
         claims._block_dependents(run_dir, checks)
         claims._write(run_dir / claims.CHECKS_FILE, {"cards": checks})
     if not request["decisions"]:
@@ -294,8 +302,8 @@ def finish(run_dir: Path, state: dict[str, Any]) -> int:
         if card_state == "BLOCKED":
             if held.get("blocked_by"):
                 cause = f"it depends on the blocked card {held['blocked_by']}"
-            elif held.get("defects") == [CAP]:
-                cause = CAP
+            elif held.get("defects") in ([CAP], [models.TIMED_OUT]):
+                cause = held["defects"][0]
             else:
                 cause = "the card failed its checks after its repairs"
             graded.append(contract._blocked_row(rid, cause))
@@ -307,8 +315,8 @@ def finish(run_dir: Path, state: dict[str, Any]) -> int:
             asked = {o["id"] for o in decision.get("options") or []}
             added[rid] = {o["id"] for o in cards._rows(found[1], "options")} - asked
             waiting |= found[1]["class"] == "OPEN" and found[1]["id"] not in answered
-        elif len(held_calls) >= cap:
-            graded.append(contract._blocked_row(rid, CAP))
+        elif stop:
+            graded.append(contract._blocked_row(rid, stop))
         else:
             unfinished.append(rid)
     if unfinished:
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/stages.md b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
index be9953ee9..68fc40ed1 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/stages.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
@@ -40,7 +40,12 @@ stage's files before the next stage starts. All files sit in the request's `outp
   Keep at most `max_parallel` calls running. When the cap is reached, launch nothing more and finish:
   the cards that have not passed are BLOCKED, "cap reached".
 - A stage that may take over 120 seconds runs in the background; poll `contract --run <dir>`, whose
-  `over_timeout` names the stages that are late.
+  `over_timeout` names the running stages past that mark. The mark stops nothing.
+- The stage limit is the request's `stage_timeout_s`; without it the run state and the result say
+  `none set` and no stage is stopped. A stage's clock counts while it is marked running; marking it
+  again or resuming does not restart it. Reserve each call with `--stage` set to the running stage.
+  Past the limit `models-ledger` refuses every new call ("stage timed out"): finish then, and the
+  cards that have not passed are BLOCKED. Calls already running are not stopped.
 - Card writing: the writer gets `request.json` (its options and their ids), `classification.json`,
   `edges.json`, `evidence.json`, the judge replies, the part of `refs/roles/judge.md` above "## Comparison", and
   `templates/card.json`. An open card keeps every option the request gave, under the request's id;
@@ -54,7 +59,8 @@ stage's files before the next stage starts. All files sit in the request's `outp
   then `classify`'s dependency list, `sensitivity` when it changes a premise or its label, and in
   every case `cards`, where the writer gets `answers.json` and rewrites the card, then `verify`
   through `finish`. `finish` keeps an older result, whatever its
-  state, under a dated name (`result.<time>-<n>.json`) and writes a new one. `record-plan --dir <dir> --edits <file>` writes the plan; nothing
+  state, under a dated name (`result.<time>-<n>.json`) and writes a new one. `record-plan --dir <dir> --edits <file>` writes the plan, and each edit cites the owner's newest
+  answer for its card; nothing
   is written to GitHub.
 
 ## Classification brief
diff --git a/tests/review/decide/test_run.py b/tests/review/decide/test_run.py
index a0b3bdd08..867237801 100644
--- a/tests/review/decide/test_run.py
+++ b/tests/review/decide/test_run.py
@@ -355,6 +355,35 @@ def test_record_plan_needs_an_answer_and_a_card_that_passed_again(delivered, cap
     assert "## Card d3" not in (delivered / "recording-plan.md").read_text()
 
 
+def test_record_plan_refuses_an_answer_the_owner_replaced(delivered):
+    answer(delivered, said("d3"))
+    passed(delivered)
+    answer(delivered, said("d3", reference="chat message 9", option_id="o1"))
+    passed(delivered)
+    with pytest.raises(record.RecordError) as refused:
+        record.record_plan(delivered, {"edits": [edit("d3")]})
+    text = str(refused.value)
+    assert text.startswith("E-PLAN-OLD-ANSWER: card d3: the answer chat message 4")
+    assert text.endswith("chat message 9")
+    assert "## Card d3" not in (delivered / "recording-plan.md").read_text()
+    newest = {**edit("d3"), "answer": "chat message 9"}
+    assert record.record_plan(delivered, {"edits": [newest]}) == 1
+
+
+def test_only_the_answered_card_gets_the_extra_repair(delivered):
+    answer(delivered, said("d1"))
+    held = read(delivered, "checks.json")["cards"]
+    assert held["d1"]["owner_regenerations"] == 1
+    assert "owner_regenerations" not in held["d2"] and held["d2"]["state"] == "repair"
+    for revision in (2, 3, 4):  # both fail three times
+        for card_id in ("d1", "d2"):
+            write(delivered, card(card_id, aliases=[card_id], revision=revision))
+        check_claims(delivered, "contradicted")
+    held = read(delivered, "checks.json")["cards"]
+    assert held["d2"]["state"] == "blocked" and "blocked_by" not in held["d2"]
+    assert held["d1"]["state"] == "repair"  # the answered card has one more
+
+
 def test_record_plan_refuses_an_edit_once_the_answered_option_changed(delivered):
     answer(delivered, said("d3"))
     data = card("d3", aliases=["d3"], revision=2)
diff --git a/tests/skills/test_decide_pipeline_suite.py b/tests/skills/test_decide_pipeline_suite.py
index bb0424fca..2f681420c 100644
--- a/tests/skills/test_decide_pipeline_suite.py
+++ b/tests/skills/test_decide_pipeline_suite.py
@@ -403,7 +403,7 @@ def reentry(out: Path, patch: pytest.MonkeyPatch) -> None:
     state, states, _ = cards.pack(out)
     assert state == "NOT_READY" and set(states.values()) == {"repair"}
     with pytest.raises(record.RecordError, match="E-PLAN-NOT-PASSED"):
-        record.record_plan(out, {"edits": [edit]})
+        record.record_plan(out, {"edits": [{**edit, "answer": "chat 2"}]})
 
 
 # ---- 7. forty cards, one of them blocked ----
@@ -565,49 +565,148 @@ def version_guard(out: Path, patch: pytest.MonkeyPatch) -> None:
 # uses 3, "a card was sent back" (plan task 7).
 OTHER_TOOLS = {3, 4, 5, 6, 7, 10, 11, 12, 75, 128, 130}
 DECIDE_ONLY = {20: "PARTIAL", 21: "EMPTY", 22: "mismatch"}
-SHELL_EXIT = re.compile(r"\bexit (20|21|22)\b")
-
-
-def _exit_values(tree: ast.Module):
-    """What can leave a process: the arguments of exit calls, the values of names that say
-    exit or rc, and in a script that exits, what its functions return."""
-    exits = False
-    for node in ast.walk(tree):
-        if isinstance(node, ast.Call):
-            called = ast.unparse(node.func).rsplit(".", 1)[-1]
-            if called in ("exit", "_exit", "Exit", "SystemExit"):
-                exits = True
-                yield from [*node.args, *(k.value for k in node.keywords)]
-        elif isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value:
+NUMBER = re.compile(r"(?<![\w.-])(20|21|22)(?![\w.-])")  # in a shell script
+SAYS_EXIT = re.compile(r"(?i)exit|(?:^|[_.\s])rc\b")
+
+# Every place outside Decide that writes 20, 21 or 22 in a script that exits, and what the number
+# means there. A place is found by its file and a piece of its line, never by line number.
+LISTED_USES = (
+    ("cli/issue_watch/cycle.py", "10**20", "a power of ten: the largest account id"),
+    ("hooks/scripts/launch-job-identity.sh", "read((1 << 20) + 1)", "1 MiB read"),
+    ("hooks/scripts/launch-job-identity.sh", "len(raw) > 1 << 20", "1 MiB limit"),
+    ("hooks/scripts/worker-stop-guard.sh", "--limit 20", "rows asked for"),
+    ("skills/ccsession-tag/hooks/session-name.sh", "8 << 20", "bytes of a tail"),
+    ("skills/ccsession-tag/models.py", "len(tiers) > 20", "the most tiers in a file"),
+    (
+        "skills/sc-closeout-protocol/scripts/settle.sh",
+        "generic_api_key",
+        "the shortest key a pattern matches",
+    ),
+    (
+        "skills/sc-closeout-protocol/scripts/settle.sh",
+        "generic_token",
+        "the shortest token a pattern matches",
+    ),
+    (
+        "skills/sc-implement-protocol/scripts/archive_workspace.py",
+        "f.read(1 << 20)",
+        "read chunk size",
+    ),
+    (
+        "skills/sc-implement-protocol/scripts/unattended_report.py",
+        "INPUT_CAP = 1 << 20",
+        "largest input file",
+    ),
+    (
+        "skills/sc-issue-protocol/scripts/clickup_claim.py",
+        "DEFAULT_MAX_PAGES = 20",
+        "pages read",
+    ),
+    (
+        "skills/sc-issue-protocol/scripts/precedent_lookup.py",
+        "numbers[:20]",
+        "precedents looked at",
+    ),
+    (
+        "skills/sc-issue-protocol/scripts/validate_related_issues.py",
+        "found[:20]",
+        "related issues shown",
+    ),
+    (
+        "skills/sc-release-protocol/scripts/release.sh",
+        '--head "$head" --json number --limit 20',
+        "pull requests listed",
+    ),
+    (
+        "skills/sc-release-protocol/scripts/release.sh",
+        '--head "$REL" --limit 20',
+        "pull requests listed",
+    ),
+    (
+        "skills/sc-release-testing-protocol/scripts/build-template.sh",
+        "LIST_SIZE=20",
+        "rows in a list",
+    ),
+    (
+        "skills/sc-release-testing-protocol/scripts/live-session.sh",
+        "--wait-submit 20",
+        "seconds waited",
+    ),
+    (
+        "skills/sc-release-testing-protocol/scripts/record.sh",
+        "owner_decision]:0:20",
+        "characters shown",
+    ),
+    (
+        "skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py",
+        "< 20",
+        "shortest quotation",
+    ),
+    (
+        "skills/sc-workflow-protocol/scripts/remediate.py",
+        "f.read(1 << 20)",
+        "read chunk size",
+    ),
+)
+EXTRA_ROOTS: tuple[Path, ...] = ()  # the mutation case adds a new tool here
+
+
+def _numbers(tree: ast.Module):
+    """The constants 20, 21 and 22 that could leave a process: in a script that exits, all of
+    them; else the ones given to a name that says exit or rc."""
+    exits = any(
+        isinstance(n, ast.Call)
+        and ast.unparse(n.func).rsplit(".", 1)[-1]
+        in ("exit", "_exit", "Exit", "SystemExit")
+        for n in ast.walk(tree)
+    )
+    roots = [tree] if exits else []
+    for node in [] if exits else ast.walk(tree):
+        if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value:
             targets = getattr(node, "targets", None) or [node.target]
-            if re.search(r"(?i)exit|_rc\b", " ".join(map(ast.unparse, targets))):
-                yield node.value
-    if exits:
-        for node in ast.walk(tree):
-            if isinstance(node, ast.Return) and node.value:
-                yield node.value
+            if SAYS_EXIT.search(" ".join(map(ast.unparse, targets))):
+                roots.append(node.value)
+    for root in roots:
+        for node in ast.walk(root):
+            if isinstance(node, ast.Constant) and type(node.value) is int:
+                if node.value in DECIDE_ONLY:
+                    yield node
 
 
-def exit_code_users(root: Path) -> list[str]:
-    """`file:line code` of every use of 20, 21 or 22 as an exit code outside Decide."""
+def exit_code_uses(root: Path) -> list[tuple[str, str]]:
+    """`(file, line)` of every such number outside Decide."""
     found = []
     for path in sorted(root.rglob("*")):
         if "cli/review/decide" in path.as_posix() or path.suffix not in (".py", ".sh"):
             continue
         text = path.read_text(encoding="utf-8")
-        if path.suffix == ".sh":
-            for number, line in enumerate(text.splitlines(), 1):
-                if hit := SHELL_EXIT.search(line.split("#")[0]):
-                    found.append(f"{path.name}:{number} {hit.group(1)}")
-            continue
-        for value in _exit_values(ast.parse(text)):
-            for part in ast.walk(value):
-                if isinstance(part, ast.Constant) and type(part.value) is int:
-                    if part.value in DECIDE_ONLY:
-                        found.append(f"{path.name}:{part.lineno} {part.value}")
+        lines, name = text.splitlines(), path.relative_to(root).as_posix()
+        if path.suffix == ".py":
+            found += [(name, lines[n.lineno - 1]) for n in _numbers(ast.parse(text))]
+        elif re.search(r"\bexit\b", text):
+            found += [(name, x) for x in lines if NUMBER.search(x.split("#")[0])]
     return found
 
 
+def unlisted(uses: list[tuple[str, str]]) -> tuple[list, list]:
+    """`(uses the list does not hold, entries whose use is gone)`."""
+    gone, new = list(LISTED_USES), []
+    for name, line in uses:
+        entry = next((e for e in gone if e[0] == name and e[1] in line), None)
+        if entry:
+            gone.remove(entry)
+        else:
+            new.append((name, line.strip()))
+    return new, gone
+
+
+def test_an_entry_of_the_exit_code_list_whose_use_is_gone_fails():
+    uses = exit_code_uses(SOURCE_ROOT)
+    name, line = uses[0]
+    assert unlisted(uses[1:]) == ([], [e for e in LISTED_USES if e[0] == name][:1])
+    assert unlisted([*uses, (name, line)])[0] == [(name, line.strip())]  # a second use
+
+
 @pytest.mark.parametrize(
     "name,text",
     [
@@ -624,11 +723,18 @@ def exit_code_users(root: Path) -> list[str]:
         ("a.sh", "x || { exit 21; }\n"),
         ("a.sh", "else exit 22\n"),
         ("a.sh", "  *) exit 20 ;;\n"),
+        ("a.sh", 'exit "21"\n'),
+        ("a.sh", 'code=21; exit "$code"\n'),
+        ("a.py", "import sys\ncode = 21\nsys.exit(code)\n"),
+        ("a.py", "rc = 21\n"),
+        ("a.py", "import sys\nBUSY = 21\nsys.exit(BUSY)\n"),
+        ("a.py", "import sys\nsys.exit({'busy': 21}.get(x))\n"),
+        ("a.py", "import sys\nclass C:\n    BUSY = 21\nsys.exit(C.BUSY)\n"),
     ],
 )
 def test_the_exit_code_scan_sees_each_form(tmp_path, name, text):
     (tmp_path / name).write_text(text)
-    assert exit_code_users(tmp_path)
+    assert exit_code_uses(tmp_path)
 
 
 def add_a_tool(patch: pytest.MonkeyPatch, tmp_path: Path) -> None:
@@ -636,7 +742,7 @@ def add_a_tool(patch: pytest.MonkeyPatch, tmp_path: Path) -> None:
     (tmp_path / "newtool").mkdir()
     (tmp_path / "newtool/tool.py").write_text("import sys\nsys.exit(21)\n")
     (tmp_path / "newtool/tool.sh").write_text("#!/bin/sh\ntrue || exit 20\n")
-    patch.setitem(globals(), "SOURCE_ROOT", tmp_path / "newtool")
+    patch.setitem(globals(), "EXTRA_ROOTS", (tmp_path / "newtool",))
 
 
 @group("exit-code collision", add_a_tool)
@@ -646,7 +752,8 @@ def exit_codes(out: Path, patch: pytest.MonkeyPatch) -> None:
     assert contract.EXIT_PARTIAL == 20 and contract.EXIT_EMPTY == 21
     assert contract.EXIT_MISMATCH == 22
     assert not (ours | {contract.EXIT_READY}) & OTHER_TOOLS
-    assert exit_code_users(SOURCE_ROOT) == []
+    uses = [u for root in (SOURCE_ROOT, *EXTRA_ROOTS) for u in exit_code_uses(root)]
+    assert unlisted(uses) == ([], [])
 
 
 # ---- 13. the owner's answer through the command line ----
@@ -721,22 +828,72 @@ def tools_free_reader(out: Path, patch: pytest.MonkeyPatch) -> None:
 # ---- section 11: long stages and the call cap, with a fake clock ----
 
 
+def clock(patch: pytest.MonkeyPatch) -> Callable[[int], None]:
+    """Stops the time of the run state and the call ledger; returns what moves it on."""
+    now = [datetime(2026, 1, 1, tzinfo=timezone.utc)]
+
+    def read_it() -> str:
+        return now[0].strftime("%Y-%m-%dT%H:%M:%SZ")
+
+    patch.setattr(run, "_now", read_it)
+    patch.setattr(models, "_now", read_it)
+    return lambda seconds: now.__setitem__(0, now[0] + timedelta(seconds=seconds))
+
+
+def judging(folder: Path) -> dict[str, Any]:
+    """An open run whose earlier stages are skipped and whose judge stage runs."""
+    state = run.open_run(folder)
+    for stage in run.STAGES[: run.STAGES.index("judge")]:
+        run.mark(folder, state, stage, "skipped")
+    run.mark(folder, state, "judge", "running")
+    return state
+
+
 @group(
     "stage timeout and call cap",
-    without(run, "over_timeout", lambda state, now=None: []),
+    without(models, "past_limit", lambda state: []),
 )
 def timeout_and_cap(out: Path, patch: pytest.MonkeyPatch) -> None:
-    build(out, cards_of("d1"))
-    state = run.open_run(out)
-    run.mark(out, state, "intake", "running")
-    started = datetime.strptime(
-        state["stages"]["intake"]["started_at"], "%Y-%m-%dT%H:%M:%SZ"
-    ).replace(tzinfo=timezone.utc)
-    assert run.over_timeout(state, started + timedelta(seconds=119)) == []
-    assert run.over_timeout(state, started + timedelta(seconds=121)) == ["intake"]
-    reserve(out, 1)
+    later = clock(patch)
+    # no limit in the request: 120 seconds only marks a stage for the background
+    free = build(out / "free", cards_of("d1"))
+    state = judging(free)
+    assert state["stage_limit"] == "none set" and 120 not in state.values()
+    later(121)
+    assert run.over_timeout(state) == ["judge"]
+    reserve(free, 5)  # nothing is stopped
+    passed(free)
+    assert finish(free) == 0
+    assert read(free, "result.json")["stage_limit"] == "none set"
+    # the call cap
     with pytest.raises(models.CapReached):
-        reserve(out, 1, "b")
+        reserve(free, 1, "b")
+    # a limit of the request
+    held = build(out / "held", cards_of("d1"), stage_timeout_s=60)
+    state = judging(held)
+    reserve(held, 9)
+    later(59)
+    reserve(held, 9, "b")
+    run.mark(held, state, "judge", "running")  # marking again restarts nothing
+    later(2)
+    with pytest.raises(models.StageTimedOut, match="already running are not stopped"):
+        reserve(held, 9, "c")
+    models.finish(held, "a0001", outcome="ok")  # the call that was running still ends
+    run.mark(held, state, "judge", "done")
+    state = run.open_run(held)  # nor does resuming
+    run.mark(held, state, "judge", "running")
+    with pytest.raises(models.StageTimedOut):
+        reserve(held, 9, "d")
+    assert finish(held) == contract.EXIT_PARTIAL
+    result = read(held, "result.json")
+    assert result["state"] == "PARTIAL" and result["stage_limit"] == 60
+    assert result["decisions"][0]["status"] == "BLOCKED"
+    assert result["decisions"][0]["rationale"] == "stage timed out"
+    # a call for a stage that is not marked running would escape the clock
+    unmarked = build(out / "unmarked", cards_of("d1"), stage_timeout_s=60)
+    run.open_run(unmarked)
+    with pytest.raises(models.LedgerError, match="mark the stage judge running"):
+        reserve(unmarked, 9)
 
 
 # ---- the groups ----
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B1 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:583 anchor="fails when a new tool uses 20, 21 or 22 for a different meaning" chk=y,n,n,n family=exit-scan-gaps fix=follow names used in exit calls back to their values first=A2 origin=late: F1.1 stays open; codes held in variables, constants or tables are missed.
F2.2 sev=blocking trigger=B2 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:573 anchor=tests/skills/test_decide_pipeline_suite.py:583 chk=n,y,n,n family=exit-scan-gaps fix=match a bare rc name first=A2 origin=fix-induced: the description says exit or rc; a bare rc is skipped.
F2.3 sev=blocking trigger=B4 ac=scope at=tests/skills/test_decide_pipeline_suite.py:736 anchor="the stage-timeout and call-cap stop are tested with a fake clock" chk=n,n,n,y family=timeout-stop-untested fix=add the stop, or record that a timeout only reports first=A2 origin=late: a late stage is only named; nothing stops further calls.
Saved-probe re-check hit locations (may be empty): python: past_limit, elapsed, StageTimedOut, reserve in models.py; finish and mark in run.py; exit_code_uses, unlisted, LISTED_USES in tests/skills/test_decide_pipeline_suite.py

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
