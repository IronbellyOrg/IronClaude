f5f936b3c3246aa627f8ce1bfb36cbbc1fa0d55b
Review one task for spec compliance.

Task brief: ## Task 19: Build recording, run assembly, the version guard and the collision report

Depends on: Task 5, Task 6, Task 15, Task 16, Task 17, Task 18

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 9 and 11 ("Contract", "Version guard", "Long runs"); `./source.md` sections 5 (S9) and 7 (B1 answered, option a); `.dev/issues/917/spec/contract.md` sections 4 and 5; `.dev/issues/917/owner-direction-20261217-addendum-2.md` row 6. Create `src/superclaude/cli/review/decide/pipeline/record.py`, `run.py` and `collision.py`, finish `src/superclaude/skills/sc-decide-protocol/refs/stages.md` (one row per stage with inputs, outputs, gate id and agent), and replace the `contract`, `answer` and `record-plan` stubs. `run.py` holds the stage order, the call cap, `max_parallel`, the stage timeout with a background state file for a stage over 120 seconds, the digests of the rubric, the stage table, the card template, the legend parser and the agent files, resume that refuses a run whose digests differ, and the states READY, PARTIAL, EMPTY and AWAITING_OWNER. `contract` prints the schema strings, the module version and the minimum CLI version. `collision.py` reports "independence unknown" when `models.jsonl` shows two roles served by one model or an unknown served model, and records every overlap in `models.jsonl`; as the owner answered B1 option (a) "for now", the grader, the reader and the collector (the gate instruments) are exempt from the collision warning while their overlap is still written to `models.jsonl`, and every other overlap is reported. Edit the section 6 note of `.dev/issues/917/spec/decide-spec.md` with a revision line that records the exemption and names issue 1438 as the follow-up that may replace it.

Covers: REQ-917004, REQ-917005, REQ-917006

Acceptance criteria:
- T19.AC1: A changed rubric file, stage table or agent file makes resume refuse the run; a schema mismatch exits 22 with a named error; the `contract` output carries the schema strings and the minimum CLI version (a test), and the version-guard text of Task 7 is the one the skill prints for an older CLI.
- T19.AC2: A `models.jsonl` with one served model for two seats gives "independence unknown" and no independence pass; a deep run whose grader and judge are on the same model is exempt from the warning but the overlap is present in `models.jsonl` (a test for each); a seat that collides with another seat is reported.
- T19.AC3: `answer` re-enters only the cards the answer names in `edges.json`, `record-plan` rejects an edit for an unanswered card, and a card that used its two repairs gets exactly one more after an owner answer; each has a test.
- T19.AC4: The write-set test of Task 8 is extended in this task's own test file to a stubbed standard run.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

Notes for this task: (1) The diff also holds a small change the coordinator ordered for the earlier card task after this task's start: the refusal message about an unlabelled percentage and the matching sentence in refs/roles/judge.md, spec and test. It is in scope and not part of this task's criteria. (2) Requirements carried from earlier tasks: the run writes a {"stage", "context"} line per stage for the claim check; refs/stages.md has rows for the pack, render and blind-read stages; the blind reader gets reader/<id>.md and a person sees views/<id>.md; the card writer is given the shared part of refs/roles/judge.md. (3) Choices made where the plan and spec are silent are listed in the diff's docstrings: a pick the request did not offer gives a failed row; AWAITING_OWNER needs a reply route; default call cap 9 per decision with a floor of 45; overlaps are a field on the call rows of models.jsonl.
(4) The coordinator approved, on 2026-12-23, Task 19 editing `contract.py` despite the plan's single-writer line ("keep the change in contract.py; one shared result writer is better than two. The approval covers Task 19 only"), with conditions: the writer applies its checks to rows of the full pipeline too (an ok row without a pick is allowed only when its class is not OPEN or the request gave no options, and an unknown option is refused unless the pipeline added that option itself); the existing tests of v0 and the quick routes pass without being edited; all other blocking faults of the first review are fixed; contract.py is final before the lock of study 2. That approval is in force: the edit of contract.py is not a finding.
(5) After the second review the task halted on the attempt budget. The coordinator then ordered this fix on 2026-12-23: "after the check that all cards are finished, finish moves an older result aside when a newer owner answer exists, for a waiting, partial and blocked result alike; the older file is kept under a dated name and never deleted; tests for each of the three, and for no new answer (still refused). One review." The test `test_an_answered_run_is_finished_again` was replaced by three tests that assert the same things and more.
(6) The coordinator then ordered on 2026-12-23, for the findings F2.6 to F2.8: "fix, with the same leave for Task 19 ... a card for an open question keeps every option the caller gave under the caller's id; when the pipeline finds an option impossible, the card says so on that option and never drops it." Refusing a card that drops such an option is therefore required behaviour, not an addition.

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
Start sha: f5f936b3c3246aa627f8ce1bfb36cbbc1fa0d55b
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T19/full-2-4.diff (it is `git diff` of the start snapshot tree f5f936b3c3246aa627f8ce1bfb36cbbc1fa0d55b against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/decisions/issue-917.jsonl b/.dev/decisions/issue-917.jsonl
index 10486da09..01f90a874 100644
--- a/.dev/decisions/issue-917.jsonl
+++ b/.dev/decisions/issue-917.jsonl
@@ -134,3 +134,4 @@
 {"v":1,"event":"flagged","event_id":"flagged:unverified_source:ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:7e30b827-a994-40b3-a3f9-4daa9905422b#0:3532270c-60d2-469d-8335-94882fbe42f0","ask_id":"ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:7e30b827-a994-40b3-a3f9-4daa9905422b#0","at":"2026-12-23T12:45:41Z","by":"engine:asks","reason":"unverified_source","candidates":["ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:7e30b827-a994-40b3-a3f9-4daa9905422b#0"],"words":"\n\n<pasted_content id=\"6d6c\">\nCoordinator, answer to q-c72c25 (issue 917, Task 19): fix it, with leave for later tasks. The fix: after the check that all cards are finished, finish moves an older result aside when a newer owner answer exists, for a waiting, partial and blocked result alike; the older file is kept under a dated name and never deleted; tests for each of the three, and for no new answer (still refused). One review. The leave: when a later task stops only because the attempt limit is used up, go on under the same conditions: about 20 lines, no behaviour beyond the task's requirements, no weaker test, at most three rounds per task. Ask me when the same fault comes back, when a fix touches a permission, a secret, an owner-approval rule or a file locked for the eval, or after the third round. Record each use in departures.md.\n</pasted_content id=\"6d6c\">\n","evidence":{"record_uuid":"3532270c-60d2-469d-8335-94882fbe42f0","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-917/b291f45d-39f4-4aa0-952e-1a9e2f398bea.jsonl"}}
 {"v":1,"event":"asked","event_id":"asked:ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0","ask_id":"ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0","at":"2026-12-23T12:50:43Z","by":"engine:asks","code":"q-5df07b","worktree":"issue-917","session":"b291f45d-39f4-4aa0-952e-1a9e2f398bea","run":"run_194a4f5c4a71","dispatch":null,"kind":"marker","question":"May I fix these three faults and have Task 19 reviewed again, under the same leave you gave for later tasks? Category: open-decision Context: Your leave covers later tasks, and for this fix you said \"One review\", so I have stopped. The fixes are about 20 lines: an instruction to run preflight before the first model call; a check that a card for an open question keeps every option the caller gave, under the caller's id; and a corrected sentence in the record. The check would also refuse a card that drops one of the caller's options. Options: - Fix, with the same leave for Task 19: I fix all three with tests and review again, up to three rounds, and ask you only in the cases your leave lists. - Fix, one review only: I fix all three, review once, and ask you again if anything blocks. - Leave it stopped: Task 19 stays incomplete with these faults in place, and I go on to Task 20.  Recommend: Fix, with the same leave. The first two would break a real run, and all three are small. Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T19/review-2.md`","options":[],"payload_hash":"0a4498c51753e8eecd9889d448c68f3ff071575cfd232db404590197bfe860fe","asked_at":"2026-12-23T12:49:45Z"}
 {"v":1,"event":"classified","event_id":"classified:ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0:ask-format/1","ask_id":"ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0","at":"2026-12-23T12:50:43Z","by":"engine:asks","category":"open-decision","complexity":"unspecified","taxonomy_version":"ask-format/1","fields":{"question":"May I fix these three faults and have Task 19 reviewed again, under the same leave you gave for later tasks?","options":[{"label":"Fix, with the same leave for Task 19","effect":"I fix all three with tests and review again, up to three rounds, and ask you only in the cases your leave lists."},{"label":"Fix, one review only","effect":"I fix all three, review once, and ask you again if anything blocks."},{"label":"Leave it stopped","effect":"Task 19 stays incomplete with these faults in place, and I go on to Task 20."}],"recommend":{"label":"Fix, with the same leave. The first two would break a real run, and all three are small.","authority":null,"reason":""},"context":"Your leave covers later tasks, and for this fix you said \"One review\", so I have stopped. The fixes are about 20 lines: an instruction to run preflight before the first model call; a check that a card for an open question keeps every option the caller gave, under the caller's id; and a corrected sentence in the record. The check would also refuse a card that drops one of the caller's options.","risk":null,"evidence":["`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T19/review-2.md`"],"prior_answer":null,"multi_select":false,"quality":["T5"]}}
+{"v":1,"event":"flagged","event_id":"flagged:unverified_source:ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0:12f5d9f8-ad43-4b79-b8e0-eb66f99dfd92","ask_id":"ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0","at":"2026-12-23T12:55:57Z","by":"engine:asks","reason":"unverified_source","candidates":["ask1:b291f45d-39f4-4aa0-952e-1a9e2f398bea:rec:ff157c58-3161-48cd-86c6-31bde4d84ada#0"],"words":"Coordinator, answer to q-5df07b (issue 917, Task 19): fix, with the same leave for Task 19, and that leave holds for every later task too. One point on the second fault: a card for an open question keeps every option the caller gave under the caller's id; when the pipeline finds an option impossible, the card says so on that option and never drops it. In future asks please write 'Recommend: <option label> (Agent triage): <reason>', because without the authority word our Decide command cannot read the question.","evidence":{"record_uuid":"12f5d9f8-ad43-4b79-b8e0-eb66f99dfd92","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-917/b291f45d-39f4-4aa0-952e-1a9e2f398bea.jsonl"}}
diff --git a/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md b/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
index c4a0e9395..9ced6afb7 100644
--- a/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
+++ b/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
@@ -327,3 +327,6 @@ Coordinator's answer to q-5df07b, 2026-12-23, quoted:
 - Use 1 of the leave (Task 19, round 1 of 3): findings F2.6 to F2.8. `pack` and `finish` refuse an
   open card that lacks an option the request gave; the judge brief and stage notes say so; the stage
   notes now run preflight before the first model call.
+- Use 2 of the leave (Task 19, round 2 of 3): findings F2.9 and F2.10. The stage notes now close
+  every reserved call (`models-ledger finish`) and give the card writer the request, the classes, the
+  dependencies and the evidence.
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/stages.md b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
index e1fbd10eb..be9953ee9 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/stages.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
@@ -12,7 +12,7 @@ stage's files before the next stage starts. All files sit in the request's `outp
 | debate | the open questions, `evidence.json` | the advocate replies and rebuttals | the reply formats of `refs/roles/advocate.md` | the panel's advocate seats |
 | judge | the replies, the evidence | the comparison and picks | the reply format of `refs/roles/judge.md` | the panel's `judge` seat |
 | sensitivity | the draft picks and premises | the flip rows | the reply format of `refs/roles/judge.md` | the panel's `judge` seat |
-| cards | the judge replies, `templates/card.json`, `answers.json` after an owner answer | `cards/<id>.json` | none (`pack` checks them) | the panel's `judge` seat |
+| cards | `request.json`, `classification.json`, `edges.json`, `evidence.json`, the judge replies, `templates/card.json`, `answers.json` after an owner answer | `cards/<id>.json` | none (`pack` checks them) | the panel's `judge` seat |
 | verify | the cards, `evidence.json` with `snapshots/`, `edges.json`, `run-record.jsonl` | `claims.json`, `checks.json` | `claims` | the panel's `verify` seat, in a context that ran no earlier stage; `run-record.jsonl` names each stage's context in a `{"stage", "context"}` line |
 | pack | the cards, `checks.json` | `checks.json` | `pack` | the session |
 | render | the cards, `checks.json` | `reader/<id>.md`, `views/<id>.md`, `pack.md` | `render` | the session |
@@ -33,11 +33,16 @@ stage's files before the next stage starts. All files sit in the request's `outp
   or `failed`. With `done`, pass `--context <agent id>` for the agent that ran it: the claim check
   refuses a verifier without these lines.
 - Before each model call, reserve it with `models-ledger`, with the `call_cap` of the run state.
+  After it, close it with `models-ledger finish --dir <dir> --attempt-id <id> --outcome
+  <ok|failed|unknown>`, with `--proxy-log <file of the proxy log lines that call added>` and
+  `--output <reply file>`: only a closed call writes its row in `models.jsonl`, which says what
+  model answered. In an eval run keep one call at a time per picker id.
   Keep at most `max_parallel` calls running. When the cap is reached, launch nothing more and finish:
   the cards that have not passed are BLOCKED, "cap reached".
 - A stage that may take over 120 seconds runs in the background; poll `contract --run <dir>`, whose
   `over_timeout` names the stages that are late.
-- Card writing: the writer gets the part of `refs/roles/judge.md` above "## Comparison", and
+- Card writing: the writer gets `request.json` (its options and their ids), `classification.json`,
+  `edges.json`, `evidence.json`, the judge replies, the part of `refs/roles/judge.md` above "## Comparison", and
   `templates/card.json`. An open card keeps every option the request gave, under the request's id;
   one found impossible says so in its `feasibility` and is never dropped (`pack` and `finish` refuse
   a card without it).
diff --git a/tests/review/decide/test_run.py b/tests/review/decide/test_run.py
index 207d5c8bb..a0b3bdd08 100644
--- a/tests/review/decide/test_run.py
+++ b/tests/review/decide/test_run.py
@@ -190,6 +190,15 @@ def test_the_full_pipeline_is_told_to_pick_its_panel_before_any_model_call():
     assert rs.seat_agent("glm-5.4") == "decide-seat-glm-5-4"  # the rule it states
 
 
+def test_the_stage_notes_close_every_call_and_give_the_writer_the_request():
+    text = (SKILL / "refs/stages.md").read_text(encoding="utf-8")
+    running = text.split("## Running the pipeline")[1].split("\n## ")[0]
+    assert "models-ledger finish" in running and "--proxy-log" in running
+    row = next(x for x in text.splitlines() if x.startswith("| cards |"))
+    for name in ("request.json", "classification.json", "edges.json", "evidence.json"):
+        assert name in row.split("|")[2] and name in running
+
+
 def test_stages_run_in_order_record_their_context_and_time_out(tmp_path, capsys):
     out = folder(tmp_path, "d1")
     (out / "run-record.jsonl").unlink()
Earlier blocking findings of this start (empty on the first review): F2.9 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/stages.md:35 anchor=src/superclaude/cli/review/decide/pipeline/models.py:17 chk=n,y,n,n family=missing-ledger-finish fix=tell the session to close every reserved call, test the line first=A2 origin=late: a run that follows the notes leaves models.jsonl empty.
F2.10 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/stages.md:15 anchor=src/superclaude/skills/sc-decide-protocol/refs/stages.md:15 chk=n,y,n,n family=writer-inputs fix=list the request and evidence files as inputs of the card writer, test the line first=A2 origin=late: a writer given only the listed inputs cannot keep the caller's option ids.
Saved-probe re-check hit locations (may be empty): !=
"""Problems
"independence")
"independence",
("digests",
(graded,
+=
.dev/issues/917/spec/contract.md:52
.dev/issues/917/spec/contract.md:53
.dev/issues/917/spec/contract.md:82
.dev/issues/917/spec/contract.md:83
.dev/issues/917/spec/contract.md:84
.dev/issues/917/spec/contract.md:95
436:
453:def
454:
456:
458:
460:
462:
489:
491:
523:
524:
532:
550:
609:
611:
637:
639:
77:
=
None
[])
[d["id"]
[p
[r.get("id")
_grade(request,
_graded_problems(
_graded_problems(request,
a
added
as
awaiting
awaiting=awaiting,
built
d
decision,
decisions]
else
extras
for
full
graded
graded)
graded,
graded=graded,
graded]
if
in
is
itself,
key
not
or
p
pick
pipeline
problems
r
request
results,
row
rows
rows)
rules
same
src/superclaude/cli/review/decide/pipeline/cards.py:468
src/superclaude/cli/review/decide/pipeline/cards.py:497
src/superclaude/cli/review/decide/pipeline/cards.py:516
src/superclaude/cli/review/decide/pipeline/render.py:179
src/superclaude/cli/review/decide/pipeline/render.py:235
src/superclaude/cli/review/decide/pipeline/run.py:216
src/superclaude/cli/review/decide/pipeline/run.py:224
src/superclaude/cli/review/decide/pipeline/run.py:238
src/superclaude/cli/review/decide/pipeline/run.py:239
src/superclaude/cli/review/decide/pipeline/run.py:240
src/superclaude/cli/review/decide/pipeline/run.py:263
src/superclaude/cli/review/decide/pipeline/run.py:264
src/superclaude/cli/review/decide/pipeline/run.py:266
src/superclaude/cli/review/decide/pipeline/run.py:267
src/superclaude/cli/review/decide/pipeline/run.py:286
src/superclaude/cli/review/decide/pipeline/run.py:302
src/superclaude/cli/review/decide/pipeline/run.py:303
src/superclaude/cli/review/decide/pipeline/run.py:305
src/superclaude/cli/review/decide/pipeline/run.py:311
src/superclaude/cli/review/decide/pipeline/run.py:313
src/superclaude/cli/review/decide/pipeline/run.py:321
src/superclaude/cli/review/decide/pipeline/run.py:343
src/superclaude/cli/review/decide/pipeline/run.py:60
src/superclaude/cli/review/decide/pipeline/run.py:61
src/superclaude/cli/review/decide/pipeline/run.py:64
src/superclaude/skills/sc-decide-protocol/refs/stages.md:15
src/superclaude/skills/sc-decide-protocol/refs/stages.md:40
src/superclaude/skills/sc-decide-protocol/refs/stages.md:41
src/superclaude/skills/sc-decide-protocol/refs/stages.md:43
src/superclaude/skills/sc-decide-protocol/refs/stages.md:55
src/superclaude/skills/sc-decide-protocol/refs/stages.md:58
the
under
validate_row(row)]
with
zip(decisions,
{})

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
