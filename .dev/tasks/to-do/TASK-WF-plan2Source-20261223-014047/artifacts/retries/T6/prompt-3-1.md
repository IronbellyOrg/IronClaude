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
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T6/diff-3-1.diff (it is `git diff` of the start snapshot tree e303ac1f48ac2dc09a99b2c080f7d718a111b442 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.

Codegraph context
index_state: fresh
checked_at: 2026-12-23T02:42:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
This tree is a third attempt: the first two were reverted to the start state and rebuilt from a written brief. The task reads, and does not change, superclaude.cli.review.panel (resolve, load_tiers) and superclaude.cli.review.decide.contract (validate_request, resolve_config_depth, _write_atomic, _load). The whole tests/review tree passes (2203 passed). One plan constraint to check: picker ids (the text claude-gw followed by a hyphen) may appear only in agent files.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/review/decide/pipeline/preflight.py b/src/superclaude/cli/review/decide/pipeline/preflight.py
index f724bcaa1..680c0d6cb 100644
--- a/src/superclaude/cli/review/decide/pipeline/preflight.py
+++ b/src/superclaude/cli/review/decide/pipeline/preflight.py
@@ -50,7 +50,6 @@ HELP = (
 EFFORT = "high"
 EXIT_OK, EXIT_FAIL, EXIT_USAGE, EXIT_EMPTY, EXIT_MISMATCH = 0, 1, 2, 21, 22
 REMAP_VAR = "CLAUDE_CODE_SUBAGENT_MODEL"
-GW_PREFIX = "claude-gw-"
 _TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
 _FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
 _HOOK_EVENTS = ("PreToolUse", "SubagentStart")
@@ -242,12 +241,12 @@ def smoke_plan(
         picker = picker_of(path) if path else None
         if picker is None:
             continue
-        if (
-            model is None
-            and picker.startswith(GW_PREFIX)
-            and not picker.startswith(GW_PREFIX + "tier")
-        ):
-            model = picker.removeprefix(GW_PREFIX)
+        if model is None:
+            # A seat file called directly names its model as the last part of its picker id;
+            # it is accepted only when the seat naming rule gives that file's own name back
+            # (a tier id or an alias does not, so its model stays unknown).
+            tail = picker.removesuffix("[1m]").split("-", 2)[-1]
+            model = tail if rs.seat_agent(tail) == name else None
         plan.setdefault(
             picker,
             {
@@ -260,26 +259,39 @@ def smoke_plan(
     return list(plan.values())
 
 
-def check_smoke(plan: list[dict[str, Any]], results: dict[str, Any]) -> list[str]:
-    """Exit-1 problems of the session's smoke results: a call that was not made, a served model
-    that is `unknown` or not `served`, or one that differs from the requested model."""
-    by_picker = {c.get("picker_id"): c for c in results.get("calls", [])}
-    problems = []
+def grade_smoke(
+    plan: list[dict[str, Any]], results: Any
+) -> tuple[list[dict[str, Any]], list[str]]:
+    """`(record entries, exit-1 problems)` of the session's smoke results.
+
+    The results file is `{"calls": [{"picker_id", "served_model", "status"?}]}` with exactly one
+    row per picker id. A call that was not made, two rows for one picker id, a served model that
+    is `unknown`, not `served` or not the requested one is a problem. Each record entry is built
+    from the very row that passed, so the record never says something the check did not see."""
+    rows = results.get("calls") if isinstance(results, dict) else None
+    if not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows)):
+        return [], [
+            "the smoke results are not an object with a `calls` list of objects"
+        ]
+    calls: list[dict[str, Any]] = []
+    problems: list[str] = []
     for call in plan:
-        got = by_picker.get(call["picker_id"])
         label = f"{call['agent']} ({call['picker_id']})"
-        if got is None:
-            problems.append(f"no smoke result for {label}")
+        found = [r for r in rows if r.get("picker_id") == call["picker_id"]]
+        if len(found) != 1:
+            problems.append(
+                f"no smoke result for {label}"
+                if not found
+                else f"{label}: {len(found)} smoke results, keep one row per model id"
+            )
             continue
-        served = got.get("served_model")
+        served, status = found[0].get("served_model"), found[0].get("status")
         if (
-            not served
+            not (isinstance(served, str) and served)
             or served == "unknown"
-            or got.get("status") not in (None, "served")
+            or status not in (None, "served")
         ):
-            problems.append(
-                f"{label}: served model is {served!r} (status {got.get('status')!r})"
-            )
+            problems.append(f"{label}: served model is {served!r} (status {status!r})")
         elif (
             call["requested_model"]
             and served.removesuffix("[1m]") != call["requested_model"]
@@ -287,7 +299,9 @@ def check_smoke(plan: list[dict[str, Any]], results: dict[str, Any]) -> list[str
             problems.append(
                 f"{label}: asked for {call['requested_model']}, served {served}"
             )
-    return problems
+        else:
+            calls.append({**call, "served_model": served})
+    return calls, problems
 
 
 def identity_of(
@@ -331,7 +345,6 @@ def ref_is_valid(
 def run_preflight(
     request: Any,
     *,
-    output_dir: Path | None = None,
     resolver: Callable[..., tuple[dict[str, Any], dict[str, Any]]] = rs.resolve_panel,
     frozen: dict[str, Any] | None = None,
     smoke_results: dict[str, Any] | None = None,
@@ -344,7 +357,10 @@ def run_preflight(
     classes: dict[str, str] | None = None,
     expected_reviewers: int | None = None,
 ) -> Outcome:
-    """Run the preflight of one request and return its outcome (writes only into `output_dir`)."""
+    """Run the preflight of one request and return its outcome.
+
+    It writes only into the request's `output_dir` (the folder the command's symlink guard has
+    checked)."""
     problems = contract.validate_request(request)
     if problems:
         wrong = isinstance(request, dict) and request.get("schema") not in (
@@ -359,7 +375,7 @@ def run_preflight(
         return Outcome(
             EXIT_USAGE, "failed", [f"configuration {config!r} has no preflight"]
         )
-    out = Path(output_dir or request["output_dir"])
+    out = Path(request["output_dir"])
     agent_dirs = agent_dirs if agent_dirs is not None else default_agent_dirs()
     settings_files = (
         settings_files if settings_files is not None else default_settings_files()
@@ -436,7 +452,7 @@ def run_preflight(
         outcome.smoke = plan
         outcome.preflight_calls = len(plan)
         return outcome
-    failed = check_smoke(plan, smoke_results)
+    calls, failed = grade_smoke(plan, smoke_results)
     if failed:
         return Outcome(
             EXIT_FAIL, "failed", failed, resolution_path=outcome.resolution_path
@@ -448,25 +464,11 @@ def run_preflight(
         "session_group": session_group,
         "identity": identity,
         "preflight_calls": len(plan),
-        "calls": [
-            {
-                "agent": c["agent"],
-                "picker_id": c["picker_id"],
-                "requested_model": c["requested_model"],
-                "served_model": next(
-                    r["served_model"]
-                    for r in smoke_results["calls"]
-                    if r.get("picker_id") == c["picker_id"]
-                ),
-                "effort": EFFORT,
-            }
-            for c in plan
-        ],
+        "calls": calls,
         "created_at": datetime.now(timezone.utc).strftime(_TIME_FORMAT),
     }
     path = out / "preflight-record.json"
-    path.parent.mkdir(parents=True, exist_ok=True)
-    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
+    contract._write_atomic(path, json.dumps(record, indent=2) + "\n")
     outcome.record_path = str(path)
     outcome.preflight_calls = len(plan)
     outcome.state = "ready"
@@ -483,7 +485,6 @@ def _parser() -> argparse.ArgumentParser:
         description=HELP,
     )
     parser.add_argument("--request", required=True)
-    parser.add_argument("--output-dir")
     parser.add_argument(
         "--smoke-results", help="JSON file: the served model of each smoke call"
     )
@@ -500,19 +501,16 @@ def preflight_main(args: list[str]) -> None:
     """`preflight --request <file> [--smoke-results F] [--frozen F] [--session-group G] ...`."""
     ns = _parser().parse_args(args)
     try:
-        request = json.loads(Path(ns.request).read_text(encoding="utf-8"))
-        frozen = json.loads(Path(ns.frozen).read_text("utf-8")) if ns.frozen else None
-        smoke = (
-            json.loads(Path(ns.smoke_results).read_text("utf-8"))
-            if ns.smoke_results
-            else None
+        # `contract._load` refuses a repeated key, which could hide an `unknown`.
+        request, frozen, smoke = (
+            contract._load(Path(p).read_text(encoding="utf-8")) if p else None
+            for p in (ns.request, ns.frozen, ns.smoke_results)
         )
     except (OSError, ValueError) as exc:
         print(f"cannot read an input file: {exc}", file=sys.stderr)
         sys.exit(EXIT_USAGE)
     outcome = run_preflight(
         request,
-        output_dir=Path(ns.output_dir) if ns.output_dir else None,
         frozen=frozen,
         smoke_results=smoke,
         session_group=ns.session_group,
diff --git a/src/superclaude/cli/review/decide/pipeline/resolve.py b/src/superclaude/cli/review/decide/pipeline/resolve.py
index e36c4589c..0cda99a96 100644
--- a/src/superclaude/cli/review/decide/pipeline/resolve.py
+++ b/src/superclaude/cli/review/decide/pipeline/resolve.py
@@ -17,6 +17,7 @@ from pathlib import Path
 from typing import Any
 
 from superclaude.cli.review import panel as pnl
+from superclaude.cli.review.decide import contract
 
 ENV = "gateway"
 KIND = "first"
@@ -56,7 +57,7 @@ def panel_dirs(extra: str | Path | None = None) -> list[Path]:
     found += [
         Path.cwd() / ".claude" / SKILL,
         Path.home() / ".claude" / SKILL,
-        Path(__file__).resolve().parents[3] / SKILL,
+        Path(__file__).resolve().parents[4] / SKILL,  # the `superclaude` folder
     ]
     return found
 
@@ -133,10 +134,12 @@ def slot_count(config: str, panel_dir: str | Path | None = None) -> int:
 
 
 def write_resolution(output_dir: str | Path, resolution: dict[str, Any]) -> Path:
-    """Write `panel-resolution.json` (sorted keys, like the command line prints it)."""
+    """Write `panel-resolution.json` (sorted keys, like the command line prints it).
+
+    Written under a temporary name and renamed into place, so a symbolic link planted at the
+    name is replaced, never followed."""
     path = Path(output_dir) / "panel-resolution.json"
-    path.parent.mkdir(parents=True, exist_ok=True)
-    path.write_text(
-        json.dumps(resolution, indent=2, sort_keys=True) + "\n", encoding="utf-8"
+    contract._write_atomic(
+        path, json.dumps(resolution, indent=2, sort_keys=True) + "\n"
     )
     return path
diff --git a/tests/review/decide/test_preflight.py b/tests/review/decide/test_preflight.py
index 853400073..4500d1d7c 100644
--- a/tests/review/decide/test_preflight.py
+++ b/tests/review/decide/test_preflight.py
@@ -14,6 +14,7 @@ from pathlib import Path
 import pytest
 from click.testing import CliRunner
 
+import superclaude
 from superclaude.cli.main import main
 from superclaude.cli.review.decide.pipeline import preflight as pf
 from superclaude.cli.review.decide.pipeline import resolve as rs
@@ -506,8 +507,25 @@ def test_a_direct_record_is_refused_for_the_other_direct_configuration(tmp_path)
 # ---- the real resolver and the command ----
 
 
+@pytest.fixture
+def no_installed_copy(tmp_path_factory, monkeypatch):
+    """An empty working folder and an empty HOME, so only the package can supply a panel."""
+    monkeypatch.chdir(tmp_path_factory.mktemp("cwd"))
+    monkeypatch.setenv("HOME", str(tmp_path_factory.mktemp("home")))
+    monkeypatch.delenv("CLAUDE_CODE_SUBAGENT_MODEL", raising=False)
+
+
+@pytest.mark.parametrize("config", sorted(rs.CONFIG_PANEL))
+def test_every_panel_is_found_in_the_package_with_no_installed_copy(
+    config, no_installed_copy
+):
+    packaged = Path(superclaude.__file__).resolve().parent / rs.SKILL
+    name = rs.CONFIG_PANEL[config]
+    assert rs.find_panel_file(name) == packaged / f"{name}.json"
+
+
 def test_the_real_resolver_on_the_packaged_standard_panel_and_the_shipped_seat_files(
-    tmp_path,
+    tmp_path, no_installed_copy
 ):
     out = pf.run_preflight(
         make_request(tmp_path),
@@ -522,7 +540,9 @@ def test_the_real_resolver_on_the_packaged_standard_panel_and_the_shipped_seat_f
     assert {"decide-seat-glm-5-4", "decide-grader"} <= agents  # seats and constants
 
 
-def test_the_command_prints_the_smoke_calls_and_the_stub_text_is_gone(tmp_path):
+def test_the_command_prints_the_smoke_calls_and_the_stub_text_is_gone(
+    tmp_path, no_installed_copy
+):
     request = make_request(tmp_path)
     path = tmp_path / "request.json"
     path.write_text(json.dumps(request), encoding="utf-8")
@@ -554,6 +574,78 @@ def test_the_command_exits_21_for_an_empty_request_and_2_for_an_unreadable_one(
     assert bad.exit_code == 2
 
 
+# ---- one row per model id, files that follow no link, and the run folder only ----
+
+
+@pytest.mark.parametrize(
+    "served",
+    [("unknown", None), (None, "unknown"), (None, None)],
+    ids=["unknown-then-good", "good-then-unknown", "two-good"],
+)
+def test_two_rows_for_one_model_id_fail_and_write_no_record(tmp_path, served):
+    first = run(tmp_path)
+    results = served_for(first.smoke)
+    good = dict(results["calls"][0])
+    pair = [{**good, "served_model": s} if s else dict(good) for s in served]
+    results["calls"][0:1] = pair
+    out = run(tmp_path, smoke_results=results, session_group="g1")
+    assert out.code == 1 and any("2 smoke results" in p for p in out.problems)
+    assert not (tmp_path / "run" / "preflight-record.json").exists()
+
+
+@pytest.mark.parametrize(
+    "results", [[], {"calls": None}, {"calls": ["x"]}, "text"], ids=str
+)
+def test_a_smoke_file_of_the_wrong_shape_fails_with_exit_1(tmp_path, results):
+    out = run(tmp_path, smoke_results=results)
+    assert out.code == 1 and any("calls" in p for p in out.problems)
+
+
+@pytest.mark.parametrize("name", ["panel-resolution.json", "preflight-record.json"])
+def test_a_link_planted_at_an_output_name_is_replaced_and_not_followed(tmp_path, name):
+    outside = tmp_path / "outside.txt"
+    outside.write_text("untouched", encoding="utf-8")
+    run_dir = tmp_path / "run"
+    run_dir.mkdir()
+    (run_dir / name).symlink_to(outside)
+    first = run(tmp_path)
+    out = run(tmp_path, smoke_results=served_for(first.smoke), session_group="g1")
+    assert out.code == 0
+    assert outside.read_text(encoding="utf-8") == "untouched"
+    assert (run_dir / name).is_file() and not (run_dir / name).is_symlink()
+
+
+def command(path, *extra):
+    return CliRunner().invoke(
+        main, ["review", "decide", "preflight", "--request", str(path), *extra]
+    )
+
+
+def test_there_is_no_option_that_moves_the_output(tmp_path):
+    path = tmp_path / "request.json"
+    path.write_text(json.dumps(make_request(tmp_path)), encoding="utf-8")
+    elsewhere = tmp_path / "elsewhere"
+    out = command(path, "--output-dir", str(elsewhere))
+    assert out.exit_code == 2 and not elsewhere.exists()
+
+
+def test_the_command_refuses_a_linked_output_folder(tmp_path):
+    (tmp_path / "real").mkdir()
+    (tmp_path / "run").symlink_to(tmp_path / "real")
+    path = tmp_path / "request.json"
+    path.write_text(json.dumps(make_request(tmp_path)), encoding="utf-8")
+    out = command(path)
+    assert out.exit_code == 2 and list((tmp_path / "real").iterdir()) == []
+
+
+def test_a_repeated_key_in_an_input_file_exits_2(tmp_path):
+    path = tmp_path / "request.json"
+    path.write_text(json.dumps(make_request(tmp_path)), encoding="utf-8")
+    smoke = tmp_path / "smoke.json"
+    smoke.write_text('{"calls": [], "calls": []}', encoding="utf-8")
+    assert command(path, "--smoke-results", str(smoke)).exit_code == 2
+
+
 def test_help_documents_both_modes():
     out = CliRunner().invoke(main, ["review", "decide", "preflight", "--help"])
     assert out.exit_code == 0
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/commands.py:184 anchor="`commands.py` and `contract.py` of the decide package are edited by Tasks 1 and 2 only" chk=n,n,n,y family=single-writer fix=none needed if the owner accepts the edit; otherwise the help text has to come from a Task 1 or 2 change, because click prints the table's help string and the argparse description in preflight.py never shows covers="`commands.py` and `contract.py` of the decide package are edited by Tasks 1 and 2 only" first=A1 origin=new: Task 6 rewrote the one-line help of the preflight entry in commands.py. The task text also asks for --help to document both modes (T6.AC4), and click prints only that string, so the edit looks like the only way to meet T6.AC4. The two instructions conflict. The orchestrator should decide it, not the code.
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/resolve.py:59 anchor=src/superclaude/cli/review/decide/eval/freeze.py:60 chk=n,y,n,n family=packaged-path fix=use parents[4] and add a test that finds the panel file with the working folder and home folder both empty of installed copies first=A1 origin=late: The last place searched for panel files, described as "the packaged skill", points at src/superclaude/cli/skills/..., which does not exist. parents[3] is the cli folder; the superclaude folder is parents[4]. Run from / it raised "panel file decide-standard.json not found", so without an installed copy every panel run exits 22. The two tests that use the real panel pass only because of the git-ignored .claude/skills copy that make sync-dev creates.
F2.2 sev=blocking trigger=B3 ac=scope at=src/superclaude/cli/review/decide/pipeline/preflight.py:469 anchor=path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8") chk=n,n,y,n family=symlink-write fix=write both files with the existing replace-not-follow helper (_write_atomic in contract.py), and apply the symlink check to --output-dir or drop that flag first=A1 origin=late: Both new writes follow symbolic links: the preflight record here and panel-resolution.json at resolve.py:139. The existing guard in commands.py checks only four other file names, and only under the request's output folder. A link planted at either new name, or passed in through --output-dir, makes the command overwrite a file outside the run folder.
F2.3 sev=blocking trigger=B1 ac=T6.AC2 at=src/superclaude/cli/review/decide/pipeline/preflight.py:457 anchor="A smoke result with served model `unknown` or different from the requested one fails the record with exit 1" chk=y,n,n,n family=duplicate-smoke-row fix=fail when a model id appears twice in the results file, or build the record from the same lookup the check uses covers="A smoke result with served model `unknown` or different from the requested one fails the record with exit 1" first=A1 origin=late: If the results file has two rows for one model id, the check reads the last row (line 266) but the record copies the first. With an unknown row followed by a good row (for example after a retry), the command exits 0 and writes a record saying the served model was unknown.
Saved-probe re-check hit locations (may be empty): Saved probes re-run on the tree under review: single-writer (old help text in commands.py): no hit; packaged-path (parents[3]) no hit in the pipeline; symlink-write (write_text) no hit in pipeline/preflight.py and pipeline/resolve.py; duplicate-smoke-row (by_picker, for r in smoke_results): run grep yourself on pipeline/preflight.py, the old names are gone.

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
