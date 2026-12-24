e303ac1f48ac2dc09a99b2c080f7d718a111b442
Review one task for spec compliance.

Task brief: ## Task 6: Build resolve, preflight and the smoke-call record

Depends on: Task 2, Task 3, Task 4, Task 5

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.4 ("Flags", "Run order and preflight"); `./source.md` sections 4.1 (A7, A8) and 5 (S2, S7). Create `src/superclaude/cli/review/decide/pipeline/resolve.py` and `pipeline/preflight.py` and replace the `preflight` stub. The command runs the resolve with `--env gateway --strict-distinct --kind first`, writes `panel-resolution.json`, then asserts: environment `gateway`; `skipped_slots` empty and the reviewer count equal to the slot counts; every resolved model has a class and none is `haiku`; each needed seat file exists; `CLAUDE_CODE_SUBAGENT_MODEL` is unset and no installed spawn hook remaps the model. When the run is an eval arm's, it also compares the resolved panel with the arm's frozen values (template hash, tier-file hash, flags and resolved models) and exits 22 on any difference (M05). For a `direct-*` configuration (M01) it runs no resolve and only the seat-file and environment asserts (the `CLAUDE_CODE_SUBAGENT_MODEL` and spawn-hook checks); `direct-t3` names the seat file `decide-seat-glm-5-4` and `direct-t4` names `decide-seat-gpt-6-luna`, and the preflight record of a direct run holds the configuration name and the seat-file digest in place of panel hashes (N3). It prints the list of smoke calls the session must make (one serial call per distinct picker id, `effort: high`) and, given the session's smoke results file, writes `preflight-record.json` (format `preflight-record/1`, holding the panel hashes (or, for a direct run, the configuration name and seat-file digest) and the served model per picker id). A request with a valid `preflight_ref` (same panel hashes or, for a direct run, same configuration and digest, and the same session group) skips the smoke calls and writes `preflight_calls: 0`. Exit 22 for resolver and frozen-value outcomes, 1 for a missing seat file, a failed smoke call or a remapped model, 2 for disagreeing `config` and `depth`. Add `tests/review/decide/test_preflight.py` using fake resolver output.

Covers: REQ-917006

Acceptance criteria:
- T6.AC1: Each assert has a test that makes it fail with the named exit code: `anthropic-only` environment, a skipped slot, a model with no class, a missing seat file, `CLAUDE_CODE_SUBAGENT_MODEL` set; and a test that a zero-decision request exits 21 before any resolve or smoke call; one test per mismatch (template hash, tier-file hash, flag, resolved model) shows exit 22 against the arm's frozen values (M05).
- T6.AC2: A smoke result with served model `unknown` or different from the requested one fails the record with exit 1; a `preflight_ref` with different panel hashes, or a direct-run record used for the other direct configuration, is refused and the run smoke-calls itself.
- T6.AC3: For `direct-t3` the command writes no `panel-resolution.json` and fails only the seat-file and environment asserts (M01).
- T6.AC4: The `preflight` stub of Task 2 is gone and `uv run superclaude review decide preflight --help` documents both modes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99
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
Start sha: e303ac1f48ac2dc09a99b2c080f7d718a111b442
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T6/diff-2-1.diff (it is `git diff` of the start snapshot tree e303ac1f48ac2dc09a99b2c080f7d718a111b442 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.

Codegraph context
index_state: fresh
checked_at: 2026-12-23T02:42:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
Fix pass after review 1: the help-text edit of commands.py was reverted; the longer help now lives as HELP in pipeline/preflight.py and src/superclaude/cli/review/decide_cmd.py (the registration shim of the group, not a file of the single-writer rule) sets it on the preflight command. The whole tests/review tree passes (2184 passed).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/review/decide/commands.py b/src/superclaude/cli/review/decide/commands.py
index e421f78f1..6f6e31d03 100644
--- a/src/superclaude/cli/review/decide/commands.py
+++ b/src/superclaude/cli/review/decide/commands.py
@@ -181,11 +181,7 @@ _NEW_COMMANDS = (
         "preflight",
         f"{_PIPELINE}.preflight",
         "preflight_main",
-        "Preflight a run in one of two modes. Panel mode (standard, deep, quick-*): "
-        "resolve the panel with --env gateway --strict-distinct --kind first, write "
-        "panel-resolution.json, assert the slots, classes and seat files and print the smoke "
-        "calls. Direct mode (direct-t3, direct-t4): resolve nothing and assert only the seat "
-        "file and the environment. With --smoke-results, write preflight-record.json.",
+        "Resolve the panel and run the preflight asserts.",
     ),
     (
         "shadow-tally",
diff --git a/src/superclaude/cli/review/decide/pipeline/preflight.py b/src/superclaude/cli/review/decide/pipeline/preflight.py
index 52c2d1b2a..f724bcaa1 100644
--- a/src/superclaude/cli/review/decide/pipeline/preflight.py
+++ b/src/superclaude/cli/review/decide/pipeline/preflight.py
@@ -37,6 +37,16 @@ from superclaude.cli.review.decide import contract
 from superclaude.cli.review.decide.pipeline import resolve as rs
 
 RECORD_SCHEMA = "preflight-record/1"
+# What `preflight --help` prints. `commands.py` is edited by Tasks 1 and 2 only and prints its own
+# one-line summary for the entry, so `decide_cmd.py` (the registration shim) sets this text as the
+# command's help when the review group loads.
+HELP = (
+    "Preflight a run in one of two modes. Panel mode (standard, deep, quick-*): resolve the "
+    "panel with --env gateway --strict-distinct --kind first, write panel-resolution.json, "
+    "assert the environment, the slots, the classes and the seat files, and print the smoke "
+    "calls to make. Direct mode (direct-t3, direct-t4): resolve nothing and assert only the "
+    "seat file and the environment. Given --smoke-results, write preflight-record.json."
+)
 EFFORT = "high"
 EXIT_OK, EXIT_FAIL, EXIT_USAGE, EXIT_EMPTY, EXIT_MISMATCH = 0, 1, 2, 21, 22
 REMAP_VAR = "CLAUDE_CODE_SUBAGENT_MODEL"
@@ -470,13 +480,7 @@ def _parser() -> argparse.ArgumentParser:
     parser = argparse.ArgumentParser(
         prog="superclaude review decide preflight",
         allow_abbrev=False,
-        description=(
-            "Two modes. Panel mode (standard, deep, quick-*): resolve the panel with "
-            "--env gateway --strict-distinct --kind first, write panel-resolution.json, assert "
-            "the environment, the slots, the classes and the seat files, and print the smoke "
-            "calls to make. Direct mode (direct-t3, direct-t4): resolve nothing, assert only the "
-            "seat file and the environment. Given --smoke-results, write preflight-record.json."
-        ),
+        description=HELP,
     )
     parser.add_argument("--request", required=True)
     parser.add_argument("--output-dir")
diff --git a/src/superclaude/cli/review/decide_cmd.py b/src/superclaude/cli/review/decide_cmd.py
index ca8481ab1..f51889918 100644
--- a/src/superclaude/cli/review/decide_cmd.py
+++ b/src/superclaude/cli/review/decide_cmd.py
@@ -3,5 +3,11 @@
 from __future__ import annotations
 
 from superclaude.cli.review.decide.commands import decide_group as command
+from superclaude.cli.review.decide.pipeline.preflight import HELP as _PREFLIGHT_HELP
+
+# `commands.py` is edited by Tasks 1 and 2 only (plan 2, M03) and gives each new subcommand a
+# one-line summary. The preflight command has two modes, and click prints only this text for
+# `preflight --help`, so the longer text lives with the code it describes and is set here.
+command.commands["preflight"].help = _PREFLIGHT_HELP
 
 __all__ = ["command"]
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/commands.py:184 anchor="`commands.py` and `contract.py` of the decide package are edited by Tasks 1 and 2 only" chk=n,n,n,y family=single-writer fix=none needed if the owner accepts the edit; otherwise the help text has to come from a Task 1 or 2 change, because click prints the table's help string and the argparse description in preflight.py never shows covers="`commands.py` and `contract.py` of the decide package are edited by Tasks 1 and 2 only" first=A1 origin=new: Task 6 rewrote the one-line help of the preflight entry in commands.py. The task text also asks for --help to document both modes (T6.AC4), and click prints only that string, so the edit looks like the only way to meet T6.AC4. The two instructions conflict. The orchestrator should decide it, not the code.
Saved-probe re-check hit locations (may be empty): git grep of the family probe (single-writer): no hit in src/superclaude/cli/review/decide/commands.py for the old help text; src/superclaude/cli/review/decide_cmd.py now sets the preflight help.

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
