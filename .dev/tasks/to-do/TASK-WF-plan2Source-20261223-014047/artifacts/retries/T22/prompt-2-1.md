517c1b9cd455f0ebb7aaa3297976b88ec7ec0242
Review one task for spec compliance.

Task brief: ## Task 22: Run Decide at the depth of the ask's category in `asks decide build` and `route`

Depends on: Task 1, Task 7, Task 8, Task 19

Builds from: `./source.md` head sections R1, R2 and R4 and section 4.3; `src/superclaude/cli/asks/decision_decide.py` (`build_refusal` line 148, `build_request` line 202, `_rule` line 353 with the `unknown_config` check at line 382, `route` line 401), `src/superclaude/cli/asks/decide_commands.py` (`build_command` line 242, `route_command` line 339) and `docs/reference/decision-ledger.md` (sections "`superclaude asks decide`" and "Routing a Decide result"). This task changes that code in place and builds nothing beside it. Add the option `--depth quick|standard|deep` to `build`; without it the depth follows the ask's category as source section 4.3 says: `open-decision` and `prior-answer` give `standard`, `high-stakes` gives `deep`, and a `fact` ask with two or more options gives `standard`; the request's `config` is the depth word, or `quick-t3` for `quick`, so the depth rule of Task 1 applies and the request carries no model id. The refusal `already_decided` fires only when a `decided` line of the same pipeline already exists for the ask id, so a shadow pair (Task 25) and the single `deep` rerun after a READY `standard` result of low confidence do not collide; `build_refusal` takes the depth for that. The run id built by `make_run_id` in `src/superclaude/cli/asks/decision_decide.py` (line 179) gains the depth: `<UTC stamp>-<code>-<depth>`; the run folder name, the `request.json` `run_id` and the `decided` attempt all come from that string, so nothing else changes (MF-08). `route` replaces the check `result.config != "v0"` with a check that the result's `config` equals the `config` of the request it was built for (token `unknown_config` stays for a mismatch, so a result of another configuration is never read as this one), and gains the token `not_verified`, placed right after `unknown_config`, for a result whose `verified` is false (a quick result); a result with no `verified` field (a `v0` result) is unchanged. `route` also writes the picked option id as `pick_option_id` on the `decided` line (a key the ledger accepts without a version bump) beside `pick`. `route` also writes the result's own `state` (READY, PARTIAL, EMPTY, BLOCKED) as an optional key `state` on the `decided` line, and takes an optional flag `--timed-out` for a run folder that has no `result.json` when the coordinator gives up: it records status `timed_out` and no pick (MF-05). When `result.json` is missing or carries no depth (a `--timed-out` call or a crashed run), `route` takes the pipeline and the config from the run folder's `request.json`, not from the fallback `standard` and `v0` (N1): its `config` `standard`, `deep` or a `quick-*` name give the pipelines `standard`, `deep` and `quick`, and a `v0` config keeps `standard`. `route` records a draft (never `answer`) for an ask that is no longer open (answered or withdrawn) when the run folder holds a result, using the new reason token `ask_closed`, which is added to `ROUTE_TOKENS` and to the ledger document tables so the existing equality test passes; `build` keeps refusing `not_open` (MF-04). `route --timed-out` also works for a run folder with no `result.json` when the ask is already answered or withdrawn: it records a draft with the reason `ask_closed` and the status `timed_out`, never a route `answer` (N2). `_models_totals` in `src/superclaude/cli/asks/decide_commands.py` (line 159 onward) is changed so that for a `decide-models/1` row it adds the four token counters (`tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out`) and reads `wall_s` as the seconds, and for a `v0` row it keeps summing `tokens_in` and `tokens_out` and reading `seconds` (MF-01). `--live` is not touched: its name, its default (off) and its meaning stay as they are, `route` without it still gives `escalate` with `shadow_phase`, and no code path sets it. `docs/reference/decision-ledger.md` changes with the code (the `build` row, the `already_decided` row, the new token in the route table and the `decided` event row) and `tests/asks/test_decision_decide_docs.py` keeps the document and `ROUTE_TOKENS` and `BUILD_REFUSALS` equal. Edit the existing tests `tests/asks/test_decision_decide_build.py`, `tests/asks/test_decision_decide_route.py` and `tests/asks/test_decision_decide_commands.py` in place where their expectations change (the `v0` default config, `already_decided` for any line, `unknown_config` for a non-`v0` config).

Acceptance criteria:
- T22.AC1: A test per category shows the default depth (`open-decision` to `standard`, `prior-answer` to `standard`, `high-stakes` to `deep`, a two-option `fact` to `standard`) and that `--depth quick` writes `config: "quick-t3"`; the request passes `superclaude review decide intake` and carries no key of `FORBIDDEN_FIELDS` of `src/superclaude/cli/review/decide/contract.py`.
- T22.AC2: A second `build` for an ask with a `decided` line of another pipeline is accepted; a second `build` of the same pipeline exits 2 `already_decided` (a test each).
- T22.AC3: A READY, high-confidence `standard` result routes to `shadow_phase` without `--live` and to `answer` only with `--live`; a result whose `config` differs from the request's gives `unknown_config`; a quick result with `verified: false` gives `not_verified` and is still recorded with pipeline `quick`; a `v0` result with no `verified` field routes as before; the `decided` line carries `pick_option_id` (a test each).
- T22.AC4: A test pins `--live` as a flag with default off on `route` and shows that no module under `src/superclaude/cli/asks/` passes it.
- T22.AC5: A real new-format row (counters 10, 20, 30 and 40 and `wall_s` 2.5) gives tokens 100 and seconds 2.5 through `route` into the `decided` line, and a `v0` row gives what it gave before (MF-01).
- T22.AC6: A test where the ask is answered first and both completed runs are routed afterwards records two drafts with the reason `ask_closed` and no `answer`, while `build` for the answered ask still exits 2 `not_open` (MF-04).
- T22.AC7: `route --timed-out` on a run folder with no `result.json` for an ask that is already answered or withdrawn records a draft with the reason `ask_closed` and the status `timed_out`, never `answer` (a test) (N2).
- T22.AC8: A `route` of a result in each of the states PARTIAL, EMPTY and BLOCKED writes that `state` on the `decided` line, and `route --timed-out` on a run folder with no `result.json` writes status `timed_out` and no pick (a test each) (MF-05).
- T22.AC9: A timed-out `quick` run and a timed-out `deep` run with no `result.json` are each recorded under their own pipeline and config, and the `already_decided` check of `build` then sees the right pipeline (a test) (N1).
- T22.AC10: A fixed-clock test builds both depths of one ask within one second and finds two run folders, each named `<UTC stamp>-<code>-<depth>` (MF-08).
- T22.AC11: `uv run pytest tests/asks -v` passes, including `tests/asks/test_decision_decide_docs.py` and `tests/asks/test_spec_examples.py`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/asks/decide_commands.py:242

Notes for this task: (1) The diff may hold records under .dev/ that are not part of the task. (2) The writer of a `decided` line accepts unknown keys, so `pick_option_id` and `state` need no schema change; an earlier test pins the list of checked keys and was left unedited. (3) `uv run pytest tests/asks tests/review tests/skills` passed with 14341 tests after the fix pass.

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
Start sha: 517c1b9cd455f0ebb7aaa3297976b88ec7ec0242
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T22/full-2-1.diff (it is `git diff` of the start snapshot tree 517c1b9cd455f0ebb7aaa3297976b88ec7ec0242 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/reference/decision-ledger.md b/docs/reference/decision-ledger.md
index f4fa93831..3b4fcd6ab 100644
--- a/docs/reference/decision-ledger.md
+++ b/docs/reference/decision-ledger.md
@@ -152,7 +152,7 @@ The coordinator runs these five subcommands on each newly relayed Dispatch quest
 | Subcommand | What it does | Refusals (exit 2) |
 |---|---|---|
 | `build <ask id> [--out-root DIR] [--depth quick\|standard\|deep]` | Writes `request.json` in a new run folder `<out-root>/<UTC stamp>-<code>-<depth>/` (default `.dev/decide` of the Coordinator checkout). Without `--depth` the depth follows the category: `high-stakes` gives `deep`, any other category `standard`. The request's `config` is the depth word, or `quick-t3` for `quick`, and it names no model. The folder must not exist yet, so a planted link is never followed. The request names the worker's checkout as `origin.worktree` (the path of the one registered checkout whose folder name is the row's `worktree`) and the output prints it as `worktree`: Decide reads the files of the question there, and the absolute `output_dir` stays in the Coordinator checkout | the nine build refusals below, and `run_dir_exists` |
-| `route <ask id> --run-dir DIR [--live] [--dry-run] [--timed-out]` | Reads `request.json` and `result.json`, applies the rule, records one `decided` line before it prints (its `pipeline` is the `depth` of the result and its `config` the result's `config`; with no result, or no depth in it, both come from `request.json`, a `v0` config as `standard`; its `attempt` is the folder name). `--timed-out` records a run that left no `result.json` as `timed_out` with no pick. An ask that is no longer open gets a draft with the reason `ask_closed`, never `answer`, when the folder holds a result or `--timed-out` is given, and prints `route`, `reason`, `would_route`, the matched reserved entry and, only for the route `answer`, the `reply_text`. `--dry-run` records nothing | `unmatched`, `not_open` (a closed ask with no result and no `--timed-out`), `no_request`, `request_mismatch` (the folder was built for another ask) |
+| `route <ask id> --run-dir DIR [--live] [--dry-run] [--timed-out]` | Reads `request.json` and `result.json`, applies the rule, records one `decided` line before it prints (its `pipeline` is the `depth` of the result and its `config` the result's `config`; with no result, or no depth in it, both come from `request.json`, a `v0` config as `standard`; its `attempt` is the folder name), and prints `route`, `reason`, `would_route`, the matched reserved entry and, only for the route `answer`, the `reply_text`. `--timed-out` records a run that left no `result.json` as `timed_out` with no pick. An ask that is no longer open gets a draft with the reason `ask_closed`, never `answer`, when the folder holds a result or `--timed-out` is given. `--dry-run` records nothing | `unmatched`, `not_open` (a closed ask with no result and no `--timed-out`), `no_request`, `request_mismatch` (the folder was built for another ask) |
 | `reply-text <ask id> --kind decide\|fact\|owner [--run-dir DIR] [--fact TEXT] [--source CITATION ...]` | Prints the text a coordinator sends a worker: a labelled Decide recommendation (only for a run whose recorded route is `answer`), a cited fact labelled "Not an owner decision" (needs a source), or the owner's recorded words quoted with channel and date | `unmatched`, `no_request`, `request_mismatch`, `record_changed` (the folder no longer gives the pick and rationale `route` recorded), `not_routed_answer`, `no_fact`, `no_source`, `not_answered`, `no_pick`, `confidence_not_high` |
 | `delivered <ask id> --run-dir DIR --message-id ID` | Run only after the send succeeded. Writes `delivered.json` (schema `decide-delivered/1`: ask id, attempt, the id of the worker message the reply answered, time) in the run folder, written to a temporary file and renamed into place so an interrupted write leaves no half note (a missing, empty or cut note is written again on the retry); the same call again adds nothing. It needs a recorded route `answer` for that run folder | `unmatched`, `no_request`, `request_mismatch`, `not_routed_answer`, `bad_message_id`, `delivered_conflict` (a note of another ask or attempt is in the way) |
 | `sent [--since UTC_TIME]` | Prints one plain line for every open ask whose latest `decided` route is `answer` and whose send `delivered` recorded, and for every ask with such a route `answer` line recorded at or after `--since` (inclusive; the time of the Decide line counts, never the owner's answer time). Open asks whose latest route is `answer` with no recorded send follow under the heading "Routed but not sent (the worker has not received these):" so they are not lost. Prints "No Decide answers are waiting for the owner." when there are none of either | `bad_since` |
diff --git a/src/superclaude/cli/asks/decide_commands.py b/src/superclaude/cli/asks/decide_commands.py
index 8db664b12..4bb8b7e69 100644
--- a/src/superclaude/cli/asks/decide_commands.py
+++ b/src/superclaude/cli/asks/decide_commands.py
@@ -387,10 +387,9 @@ def route_command(
         built = request.get("config")
         built = built if isinstance(built, str) and built else dd.CONFIG
         depth = result.get("depth") if result else None
-        pipeline = (
-            depth if depth in decision_record.PIPELINES else dd.pipeline_of(built)
-        )
-        config = result.get("config") if result else None
+        known = depth in decision_record.PIPELINES
+        pipeline = depth if known else dd.pipeline_of(built)
+        config = result.get("config") if known else None
         config = config if isinstance(config, str) and config else built
         attempt = Path(run_dir).name
         repeat = dd.is_repeat(
diff --git a/tests/asks/test_decision_decide_commands.py b/tests/asks/test_decision_decide_commands.py
index f3733417e..1b0aa3be4 100644
--- a/tests/asks/test_decision_decide_commands.py
+++ b/tests/asks/test_decision_decide_commands.py
@@ -873,7 +873,7 @@ def result_at(depth: str, config: str | None = None, **over) -> dict:
         ("open-decision", (), "standard", "standard"),
         ("prior-answer", (), "standard", "standard"),
         ("high-stakes", (), "deep", "deep"),
-        ("fact", (), "standard", "standard"),
+        ("two-option fact", (), "standard", "standard"),
         ("open-decision", ("--depth", "quick"), "quick", "quick-t3"),
     ],
 )
@@ -883,7 +883,11 @@ def test_each_category_has_a_depth_and_the_request_passes_intake(
     from superclaude.cli.main import main
     from superclaude.cli.review.decide import contract
 
-    seeded(world, dispatch_ask(1), classified(1, category=category))
+    over: dict = {"category": category}
+    if category == "two-option fact":
+        two = [{"label": o["label"], "effect": o["description"]} for o in OPTIONS[:2]]
+        over = {"category": "fact", "options": two}
+    seeded(world, dispatch_ask(1), classified(1, **over))
     code, built = build_at(tmp_path, *flags)
     assert (code, built["request"]["config"]) == (0, config)
     assert Path(built["run_dir"]).name == f"20261218T100000Z-q-000001-{depth}"
@@ -1076,6 +1080,17 @@ def test_the_results_state_is_recorded(world, tmp_path, state):
     )
 
 
+def test_a_result_with_no_depth_is_recorded_as_the_request_asked(world, tmp_path):
+    seeded(world, dispatch_ask(1), classified(1))
+    _, built = build_at(tmp_path)
+    result = {**result_json(), "config": "deep"}
+    del result["depth"]
+    write_result(built["run_dir"], result)
+    route_at(built["run_dir"])
+    (line,) = decided_of(world)
+    assert (line["pipeline"], line["config"]) == ("standard", "standard")
+
+
 @pytest.mark.parametrize("depth,config", [("quick", "quick-t3"), ("deep", "deep")])
 def test_a_timed_out_run_is_recorded_under_its_own_pipeline(
     world, tmp_path, depth, config
diff --git a/tests/review/decide/test_contract_amendments.py b/tests/review/decide/test_contract_amendments.py
index 0a7fdcb14..1c1d5ffc8 100644
--- a/tests/review/decide/test_contract_amendments.py
+++ b/tests/review/decide/test_contract_amendments.py
@@ -428,6 +428,10 @@ def test_intake_accepts_the_request_that_asks_decide_build_writes(tmp_path):
     )
     assert request["origin"]["kind"] == "ask-ledger"
     assert request["origin"]["worktree"] == "/work/issue-989"
-    assert request["config"] == "v0"
-    assert contract.validate_request(request) == []
-    assert intake(tmp_path, request).exit_code == 0
+    assert request["config"] == "standard"
+    for number, config in enumerate(("standard", "v0")):  # an older folder says v0
+        folder = tmp_path / f"run{number}"
+        sent = {**request, "config": config, "output_dir": str(folder / "run")}
+        folder.mkdir()
+        assert contract.validate_request(sent) == []
+        assert intake(folder, sent).exit_code == 0
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=tests/review/decide/test_contract_amendments.py:431 anchor=src/superclaude/cli/asks/decision_decide.py:264 chk=n,y,n,n family=stale-test fix=expect the new config, and run the review tests too first=A1 origin=new: an existing test still expects v0 and fails.
F1.2 sev=blocking trigger=B2 ac=scope at=docs/reference/decision-ledger.md:155 anchor=src/superclaude/cli/asks/decide_commands.py:393 chk=n,y,n,n family=config-fallback fix=take the result's config only with a valid depth first=A1 origin=new: the config comes from the result when it has no depth.
F1.3 sev=blocking trigger=B1 ac=T22.AC1 at=tests/asks/test_decision_decide_commands.py:876 anchor="a two-option `fact` to `standard`" chk=y,n,n,n family=missing-test-case fix=give the fact case two options first=A1 origin=new: the fact case had three options.
Saved-probe re-check hit locations (may be empty): python: build_request in src/superclaude/cli/asks/decision_decide.py; route_command in src/superclaude/cli/asks/decide_commands.py; tests/review/decide/test_contract_amendments.py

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
