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
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T20/full-2-3.diff (it is `git diff` of the start snapshot tree e537d98106c9a86cb115eddba01d9986de90a7ac against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/issues/917/spec/contract.md b/.dev/issues/917/spec/contract.md
index 2806518b8..4070c7ca4 100644
--- a/.dev/issues/917/spec/contract.md
+++ b/.dev/issues/917/spec/contract.md
@@ -30,7 +30,7 @@ Written 2026-12-17 by the step 0 worker of issue 917. Status: **proposal, the co
 | `preflight_ref` | no | (eval only, amendment A8) Absolute path of a preflight record: the smoke-call results of one arm and repeat. When it is valid (same panel hashes, or for a `direct-*` configuration the same configuration and seat-file digest, and the same session group) the run skips its own smoke calls and writes `preflight_calls: 0`. Without it every run smoke-calls |
 | `call_cap` | no | Maximum agent calls in the run. Default: 1.5 times the batched total of spec section 13 (about 45 for five open cards, 350 for 40) |
 | `max_parallel` | no | Maximum calls at the same time, per stage. A number (default 3, owner decision 14) or an object keyed by stage name |
-| `stage_timeout_s` | no | Per-stage time limit in seconds. Provisional until the 40-card dry run (spec section 13). **[rev 2026-12-23]** No default: without it nothing is stopped, and the result's `stage_limit` says `none set`; past it no new call is reserved and the cards that have not passed are BLOCKED, "stage timed out" |
+| `stage_timeout_s` | no | Per-stage time limit in seconds. Provisional until the 40-card dry run (spec section 13). **[rev 2026-12-23]** No default: without it nothing is stopped, and the result's `stage_limit` says `none set`; past it no new call is reserved and the cards that have not passed are BLOCKED, "stage timed out". The limit applies to the full pipeline only: a quick or direct run has no stages, so its result carries no `stage_limit` and a limit in its request does nothing |
 | `origin` | no | Who asked: `kind` (`cli`, `worker`, `coordinator`, `decision-session`, `eval` or, since issue 1623, `ask-ledger`) and, where known, `ask_id`, `worktree`, `session`, `requested_by`, `labels` and `reply_route` (amendment A6: `dispatch-reply`, `person-only` or `none`; any other value is refused). Track C fills in the kinds and the reply route; Decide only records it in the result |
 
 **Fields the request must never carry** (checked by `intake`, spec section 4): `recommendation`, `pick`, `classification`, `prior_verdict`, and, for the eval's sake, `answer`, `owner_answer` and `human_answer`. The owner's actual answer to a case is kept by the eval runner and never reaches a pipeline under test. The words "owner", "accepted" and "decided" inside `question` or `context` are recorded as Unverified authority claims (spec section 3).
diff --git a/.dev/issues/917/spec/decide-spec.md b/.dev/issues/917/spec/decide-spec.md
index deae1eb1f..0c85503d0 100644
--- a/.dev/issues/917/spec/decide-spec.md
+++ b/.dev/issues/917/spec/decide-spec.md
@@ -404,7 +404,7 @@ Controls address propagation, not just wording: correcting a label after the deb
 
 **Long runs.** Any stage over 120 seconds runs in the background and writes a state file the skill polls. The contract states a per-stage timeout and the per-run call cap. The thresholds stay provisional until a 40-card dry run is measured before the first release (run time is UNVERIFIED).
 
-**[rev 2026-12-23]** The 120 seconds only move a stage to the background. A stage limit applies only when the request sets one; a default limit is open until the 40-card dry run measures it (owner, chat, 2026-11-27, question 13: "yes").
+**[rev 2026-12-23]** The 120 seconds only move a stage to the background. A stage limit applies only when the request sets one, and only to the full pipeline (quick and direct runs have no stages); a default limit is open until the 40-card dry run measures it (owner, chat, 2026-11-27, question 13: "yes").
 
 **Model teams and evals (added 2026-11-27 at the owner's request).** Decide shall let any stage whose calls do not depend on each other run those calls in parallel on different models, and shall let a team of models be changed and scored without editing an agent file. Nothing here is built. The production layer works with aliases today. The eval layer needs issues 915 and 916 (see "Blocked by" in section 0).
 
diff --git a/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md b/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
index 0fc933aea..0467a6fde 100644
--- a/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
+++ b/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
@@ -362,3 +362,8 @@ Coordinator's answer to q-52408a, 2026-12-23, quoted:
 - The list holds 20 entries, not 19: the final scan also reads `exit()` calls and found one more
   (`10**20` in `cli/issue_watch/cycle.py`). A number returned by a file that never exits itself and
   used as an exit code by another file is still not seen.
+- Use of the leave (Task 20, round 1 of 3), findings F3.1 to F3.3, new defects in the same exit-code
+  check for the third time: the shell scan now strips only real comments and reads `:-21`; scripts
+  with no extension and `.js`/`.ts` files are scanned (one more list entry, 21 in all); the stage
+  limit is documented as applying to the full pipeline only (quick and direct results carry no
+  `stage_limit`).
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/stages.md b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
index 68fc40ed1..35708cb76 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/stages.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
@@ -41,7 +41,7 @@ stage's files before the next stage starts. All files sit in the request's `outp
   the cards that have not passed are BLOCKED, "cap reached".
 - A stage that may take over 120 seconds runs in the background; poll `contract --run <dir>`, whose
   `over_timeout` names the running stages past that mark. The mark stops nothing.
-- The stage limit is the request's `stage_timeout_s`; without it the run state and the result say
+- The stage limit is the request's `stage_timeout_s` (this pipeline only: quick and direct runs have no stages); without it the run state and the result say
   `none set` and no stage is stopped. A stage's clock counts while it is marked running; marking it
   again or resuming does not restart it. Reserve each call with `--stage` set to the running stage.
   Past the limit `models-ledger` refuses every new call ("stage timed out"): finish then, and the
diff --git a/tests/skills/test_decide_pipeline_suite.py b/tests/skills/test_decide_pipeline_suite.py
index 2f681420c..864390d39 100644
--- a/tests/skills/test_decide_pipeline_suite.py
+++ b/tests/skills/test_decide_pipeline_suite.py
@@ -565,7 +565,9 @@ def version_guard(out: Path, patch: pytest.MonkeyPatch) -> None:
 # uses 3, "a card was sent back" (plan task 7).
 OTHER_TOOLS = {3, 4, 5, 6, 7, 10, 11, 12, 75, 128, 130}
 DECIDE_ONLY = {20: "PARTIAL", 21: "EMPTY", 22: "mismatch"}
-NUMBER = re.compile(r"(?<![\w.-])(20|21|22)(?![\w.-])")  # in a shell script
+# in a script that is not Python; `${1:-21}` counts too
+NUMBER = re.compile(r"(?:(?<![\w.-])|(?<=:-))(20|21|22)(?![\w.-])")
+COMMENT = re.compile(r"(?:^|\s)(?:#|//).*")  # not the `#` of `$#`
 SAYS_EXIT = re.compile(r"(?i)exit|(?:^|[_.\s])rc\b")
 
 # Every place outside Decide that writes 20, 21 or 22 in a script that exits, and what the number
@@ -577,6 +579,7 @@ LISTED_USES = (
     ("hooks/scripts/worker-stop-guard.sh", "--limit 20", "rows asked for"),
     ("skills/ccsession-tag/hooks/session-name.sh", "8 << 20", "bytes of a tail"),
     ("skills/ccsession-tag/models.py", "len(tiers) > 20", "the most tiers in a file"),
+    ("skills/ccsession-tag/ccsession", "folder:0:20", "characters of a folder shown"),
     (
         "skills/sc-closeout-protocol/scripts/settle.sh",
         "generic_api_key",
@@ -677,14 +680,19 @@ def exit_code_uses(root: Path) -> list[tuple[str, str]]:
     """`(file, line)` of every such number outside Decide."""
     found = []
     for path in sorted(root.rglob("*")):
-        if "cli/review/decide" in path.as_posix() or path.suffix not in (".py", ".sh"):
+        if "cli/review/decide" in path.as_posix() or not path.is_file():
             continue
-        text = path.read_text(encoding="utf-8")
+        if path.suffix not in (".py", ".sh", ".js", ".ts", ""):
+            continue
+        raw = path.read_bytes()
+        if not path.suffix and not raw.startswith(b"#!"):
+            continue  # no extension and no `#!` line: not a script
+        text = raw.decode("utf-8")
         lines, name = text.splitlines(), path.relative_to(root).as_posix()
-        if path.suffix == ".py":
+        if path.suffix == ".py" or (not path.suffix and "python" in lines[0]):
             found += [(name, lines[n.lineno - 1]) for n in _numbers(ast.parse(text))]
         elif re.search(r"\bexit\b", text):
-            found += [(name, x) for x in lines if NUMBER.search(x.split("#")[0])]
+            found += [(name, x) for x in lines if NUMBER.search(COMMENT.sub("", x))]
     return found
 
 
@@ -724,6 +732,11 @@ def test_an_entry_of_the_exit_code_list_whose_use_is_gone_fails():
         ("a.sh", "else exit 22\n"),
         ("a.sh", "  *) exit 20 ;;\n"),
         ("a.sh", 'exit "21"\n'),
+        ("a.sh", '[ "$#" -eq 1 ] || exit 21\n'),
+        ("a.sh", 'exit "${1:-21}"\n'),
+        ("tool", "#!/usr/bin/env bash\nexit 21\n"),
+        ("tool", "#!/usr/bin/env python3\nimport sys\nsys.exit(21)\n"),
+        ("a.js", "process.exit(21)\n"),
         ("a.sh", 'code=21; exit "$code"\n'),
         ("a.py", "import sys\ncode = 21\nsys.exit(code)\n"),
         ("a.py", "rc = 21\n"),
Earlier blocking findings of this start (empty on the first review): F3.1 sev=blocking trigger=B1 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:687 anchor="fails when a new tool uses 20, 21 or 22 for a different meaning" chk=y,n,n,n family=exit-scan-gaps fix=strip only real comments and read :-21 first=A2 origin=late: the shell scan missed two forms.
F3.2 sev=blocking trigger=B1 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:680 anchor="fails when a new tool uses 20, 21 or 22 for a different meaning" chk=y,n,n,n family=exit-scan-gaps fix=scan scripts with no extension, js and ts first=A2 origin=late: such scripts were never read.
F3.3 sev=blocking trigger=B2 ac=scope at=.dev/issues/917/spec/contract.md:33 anchor=src/superclaude/cli/review/decide/pipeline/quick.py:478 chk=n,y,n,n family=stage-limit-quick-path fix=say the limit is for the full pipeline only first=A2 origin=late: quick and direct runs have no stages and no stage_limit.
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
