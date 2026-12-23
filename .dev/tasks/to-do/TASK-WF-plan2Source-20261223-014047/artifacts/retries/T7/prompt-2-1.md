f04cc53ed6235e0b8d0e984f4ecaa3d9578ad403
Review one task for spec compliance.

Task brief: ## Task 7: Change the `/sc:decide` command to dispatch by configuration

Depends on: Task 1, Task 2, Task 6

Builds from: `./source.md` sections 4.1 (A1, A9), 5 (S1, S5, S6) and 6.1. Edit `src/superclaude/commands/decide.md` and `src/superclaude/skills/sc-decide-protocol/SKILL.md` (both created by plan 1) once: add the flags `--depth`, `--config` and `--request <path>`; free text writes no `config`, so the default is `standard` and `v0` is reached only by `--config v0` or `config: "v0"` in a request; the dispatch table sends `v0` to the plan 1 baseline, a `quick-*` configuration to the quick path (Task 8: the skill makes the seat calls with the Agent tool between `quick-run --prepare` and `quick-run --finish`, M03, F2), a `direct-*` configuration to the direct route of Task 8 (the same two sub-steps) (M01; Task 6 runs the seat-file and environment asserts only), and `standard` and `deep` to the full pipeline (Tasks 15 to 19); in `--request` mode the command also writes `return-contract.yaml` in the run's output folder with `worker_contract_version`, `worker_status`, `command` and `report_path` (the path of `result.json`) so a launched Task maps to the worker contract (the fields `worker_contract_version`, `worker_status`, `command`, `report_path` and `artifacts`, rules in `src/superclaude/core/WORKER-CONTRACT.md`). The first step of the skill runs `superclaude review decide --help` and reports "installed CLI too old: run the install step" when the command `decide` is unknown (an older CLI exits 2 "No such command") or the listed names lack `contract` (M07, N4); the probe reads only the registered names, so it works while a later task's stub still prints "not built". `test_decide_dispatch.py` tests that text. The skill also handles the exit-3 outcome of `quick-run --finish`: on exit 3 it reads `reconcile-needed.json`, makes one reconciliation call with the `quick` seat for each decision whose picks differ (one call per differing decision, never one per seat, and never a call that counts seats), writes the outputs to a folder and runs `quick-run --finish --reconciled <folder>` once. It reads `origin.worktree` of a request, when present, as the checkout root for the sources a question names (the run's output stays in `output_dir`), which `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` already says of a Decide run built by `asks decide build` and the v0 skill does not yet do. Add `tests/skills/test_decide_dispatch.py`, and edit plan 1's `tests/skills/test_decide_v0_primitive.py` in place for the changed free-text default (M04).

Acceptance criteria:
- T7.AC1: A free-text invocation resolves to configuration `standard`; `--config v0` and `config: "v0"` resolve to the baseline; a request whose `config` and `depth` disagree exits 2; a test per row.
- T7.AC2: `SKILL.md` carries the `decide --help` probe and the text "installed CLI too old: run the install step" (a test with a fake help output that lacks `contract`) (M07).
- T7.AC3: A `--request` run writes `return-contract.yaml` with `worker_status` `succeeded` for READY, `partial` for PARTIAL, `failed` for exit 1 or 22, `failed` with reason `empty` for EMPTY (exit 21), `failed` for a usage error (exit 2) and `blocked` for AWAITING_OWNER, the four statuses of the worker contract (M06; the mapping is tested row by row).
- T7.AC4: Plan 1's v0 primitive test (`tests/skills/test_decide_v0_primitive.py`) is edited in place by this task (its exit-2 assertion for a request with no `config` goes) and passes (M04); `tests/unit/test_cli_install.py` command checks keep passing.
- T7.AC5: `SKILL.md` carries the exit-3 loop (a test with a canned `reconcile-needed.json` pins the one-call-per-differing-decision rule) and the `origin.worktree` rule (a test shows a source named inside that folder is read and one outside it and outside `<repo>` is refused).
- Start state: none, reads no runtime id at start: src/superclaude/commands/decide.md:19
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
Start sha: f04cc53ed6235e0b8d0e984f4ecaa3d9578ad403
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T7/diff-2-1.diff (it is `git diff` of the start snapshot tree f04cc53ed6235e0b8d0e984f4ecaa3d9578ad403 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.

Codegraph context
index_state: fresh
checked_at: 2026-12-23T02:42:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
The task edits two primitives (markdown) and adds or edits two tests. Dependents, confirmed by Grep: tests/unit/test_cli_install.py (command checks), tests/review/decide/eval/test_freeze.py and eval/freeze.py (hash SKILL.md and decide.md, no content rule), tests/recommend/test_routing_refresh.py, and src/superclaude/skills/sc-coordinator-protocol/refs/watch.md (its Decide step runs /sc:decide on a request.json in file form; unchanged here, a later task edits it). All ran and pass (566 passed). Task 8 builds the quick-run command that the skill names; until then it prints "not built".
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-decide-protocol/SKILL.md b/src/superclaude/skills/sc-decide-protocol/SKILL.md
index 0ad672cf6..6f527982e 100644
--- a/src/superclaude/skills/sc-decide-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-decide-protocol/SKILL.md
@@ -37,8 +37,8 @@ Arguments: free text takes `--config <name>` and `--depth quick|standard|deep`;
 ## Quick and direct path
 
 - `superclaude review decide preflight --request <path>` (add `--session-group <origin.session>` when the request has `preflight_ref`). A non-zero exit ends the run with that code. When `preflight_calls` is not 0, make each call of `smoke` one at a time: Agent with `subagent_type` = its `agent`, no `model`, prompt "Reply with the word ok.". Its served model is the one `RESPONSE backend served model=` line after the one `REQUEST alias=<picker_id>` line among the lines this call added to `~/.cache/ccsession/proxy.log` (count them with `wc -l` before the call, Read from there after); anything else is `unknown`. Write `{"calls": [{"picker_id", "served_model", "status"}]}` to a temporary file and run preflight again with `--smoke-results <file>`.
-- `superclaude review decide quick-run --prepare --request <path>` writes the call briefs, reserves the calls and prints each one (`agent`, `brief_path`, `output_path`). For each, Agent with `subagent_type` = `agent`, no `model`, the brief file's text as the prompt; write the reply unchanged to `output_path`. A seat reads only sources step 5 allows. The direct route uses the same two sub-steps.
-- `superclaude review decide quick-run --finish <seat outputs folder> --request <path>`. On exit 3 read `<output_dir>/reconcile-needed.json`: its `decisions` list holds one entry (`id`, `agent`, `brief`) per decision whose picks differ. Make exactly one reconciliation call per entry with that `quick` seat (never one call per seat, never a call that counts seats), write each reply unchanged to `<output_dir>/reconciled/<id>.json`, then run `quick-run --finish <seat outputs folder> --reconciled <output_dir>/reconciled --request <path>` once.
+- `superclaude review decide quick-run --prepare --request <path>` writes the call briefs, reserves the calls and prints each one (`agent`, `brief_path`, `output_path`). For each, Agent with `subagent_type` = `agent`, no `model`; the prompt is the seat source rule followed by the brief file's text; write the reply unchanged to `output_path` (stop if `test -L` finds a link there). Seat source rule, with both folders filled in: "Read a named source only when its real path is inside <repo> or <origin.worktree, when step 5 accepts it>, never a credential or key file; name each refused source." The direct route uses the same two sub-steps.
+- `superclaude review decide quick-run --finish <seat outputs folder> --request <path>`. On exit 3 read `<output_dir>/reconcile-needed.json`: its `decisions` list holds one entry (`id`, `agent`, `brief`) per decision whose picks differ. Make exactly one reconciliation call per entry with that `quick` seat (never one call per seat, never a call that counts seats), with the seat source rule before the `brief`. Write each reply unchanged to `<output_dir>/reconciled/<n>.json`, where `<n>` is the entry's position in the list (1, 2, ...), never a name taken from the request; stop if `test -L` finds a link at that folder or file. Then run `quick-run --finish <seat outputs folder> --reconciled <output_dir>/reconciled --request <path>` once.
 
 ## Request mode
 
diff --git a/tests/skills/test_decide_dispatch.py b/tests/skills/test_decide_dispatch.py
index 0f17a38a4..211cd9c74 100644
--- a/tests/skills/test_decide_dispatch.py
+++ b/tests/skills/test_decide_dispatch.py
@@ -236,6 +236,39 @@ def test_one_reconciliation_call_per_differing_decision_never_one_per_seat(tmp_p
     assert "--reconciled <output_dir>/reconciled --request <path>` once" in body
 
 
+def reply_file(output_dir: str, position: int) -> str:
+    """The skill's rule as written: a reply file is named by the entry's position only."""
+    return f"{output_dir}/reconciled/{position}.json"
+
+
+def test_a_reply_file_is_never_named_from_the_request_and_links_are_checked():
+    body = text()
+    assert "`<output_dir>/reconciled/<n>.json`" in body
+    assert (
+        "entry's position in the list (1, 2, ...), never a name taken from the request"
+        in body
+    )
+    assert "stop if `test -L` finds a link at that folder or file" in body
+    assert "(stop if `test -L` finds a link there)" in body  # the seat reply file
+    assert "reconciled/<id>" not in body
+    hostile = {"decisions": [{"id": "../../../escaped", "agent": "a", "brief": "b"}]}
+    paths = [reply_file("/run", i + 1) for i, _ in enumerate(hostile["decisions"])]
+    assert paths == ["/run/reconciled/1.json"]
+
+
+def test_every_seat_prompt_carries_the_source_rule():
+    body = text()
+    assert (
+        "the prompt is the seat source rule followed by the brief file's text" in body
+    )
+    assert "with the seat source rule before the `brief`" in body
+    assert (
+        '"Read a named source only when its real path is inside <repo> or <origin.worktree, '
+        'when step 5 accepts it>, never a credential or key file; name each refused source."'
+    ) in body
+    assert "A seat reads only sources step 5 allows" not in body
+
+
 # ---- origin.worktree as the root for a question's sources (AC5) ----
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B3 ac=T7.AC5 at=src/superclaude/skills/sc-decide-protocol/SKILL.md:41 anchor=src/superclaude/skills/sc-decide-protocol/SKILL.md:41 chk=n,n,y,n family=unsafe-write-path fix=Name each reply file by its position in the list (1.json, 2.json) or refuse any id outside safe characters, and write nothing if test -L finds a link at the reconciled folder or the reply file. Tell the second finishing step how files map to decisions. first=A1 origin=new: The skill writes each tie-breaking reply to <output_dir>/reconciled/<id>.json, where <id> is the decision id copied from the request. The request check accepts any non-empty id, ../../../escaped included, so the session would write the model's reply outside the run folder. The existing link check does not cover the reconciled folder.
F1.2 sev=blocking trigger=B2 ac=T7.AC5 at=src/superclaude/skills/sc-decide-protocol/SKILL.md:40 anchor=src/superclaude/agents/decide-seat-glm-5-4.md:12 chk=n,y,n,n family=seat-source-rule fix=Put the step 5 source rule, with the two allowed root folders filled in, in front of the brief text in each model call's prompt (the tie-breaking call included). first=A1 origin=new: The skill says a seat reads only sources step 5 allows, but the seat never receives step 5. Its whole prompt is the brief file's text, and its own file says it may read what that brief names.
Saved-probe re-check hit locations (may be empty): Saved probes re-run on the tree under review: unsafe-write-path: the writes are on the same lines, lines 40 and 41 now check links and name the tie-break replies by position; seat-source-rule (A seat reads only): no hit.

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
