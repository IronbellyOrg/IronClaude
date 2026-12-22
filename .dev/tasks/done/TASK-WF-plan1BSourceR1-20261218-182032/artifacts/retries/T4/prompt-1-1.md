01d4b19477530b2928a06dcf348ff1fcea64bdc5
Review one task for spec compliance.

Task brief: ## Task 4: Calibrate without a real-case probe set

Depends on: Task 3

Change `MIN_CORRECT` and `evaluate_calibration` in `src/superclaude/cli/review/decide/eval/runner_judge.py`, the caller `calibrate_main` in `src/superclaude/cli/review/decide/eval/runner.py`, and `tests/review/decide/eval/test_runner_judge.py`. The probe sets present are read from the `set` field of the loaded probes. The two places that compare the loaded probes with `probes.SET_COUNTS` (the `counts_ok` check in `evaluate_calibration` and the set-count comparison in `calibrate_main`) accept either `SET_COUNTS` or `SET_COUNTS_NO_REAL`, and a probe folder whose set counts equal neither is refused. A threshold applies only to a set that is present: real at least 4 of 5, synthetic at least 5 of 6 with both `insufficient_evidence` examples correct after both-order folding, subtle at least 4 of 6 with at most 1 of 6 `equal`, control both called `equal`. `calibration.json` records `sets_present` and the counts per set and judge, and `calibrate_main` prints the sets present. `calibration_units` yields one unit per probe, judge and order, so 14 probes and 2 judges give 56 units.

Acceptance criteria:
- Tests show 14 probes with the three thresholds met passing and writing `calibration.json` with `sets_present` of synthetic, subtle and control; the same set with 4 of 6 subtle correct and 2 of 6 `equal` failing with `E-CALIBRATION-FAILED`; a 19-probe set with 3 of 5 real correct failing as before; a folder of 15 probes (6 synthetic, 6 subtle, 3 control) refused; and `calibration_units` returning 56 units for 14 probes and 2 judges.
- The tests of `tests/review/decide/eval/test_runner.py` that reach `calibrate_main` still pass, and `uv run pytest tests/review/decide/eval/test_runner_judge.py -v` passes.

AC ids (in the order of the Acceptance criteria list): T4.AC1, T4.AC2
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 01d4b19477530b2928a06dcf348ff1fcea64bdc5
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/runner.py b/src/superclaude/cli/review/decide/eval/runner.py
index 99afb133d..8c1cfb7d6 100644
--- a/src/superclaude/cli/review/decide/eval/runner.py
+++ b/src/superclaude/cli/review/decide/eval/runner.py
@@ -62,7 +62,6 @@ from superclaude.cli.review.decide.eval import (
     freeze,
     judge,
     leak,
-    probes,
 )
 from superclaude.cli.review.decide.eval import runner_judge as rj
 from superclaude.cli.review.decide.eval.runner_env import (
@@ -844,8 +843,9 @@ def calibrate_main(args: list[str]) -> None:
     """`calibrate --study <dir> [--private <dir>] [--probes-dir <dir>] [--upstream <url>]`.
 
     LR-2 (FR-A-066): each judge, both orders, over the frozen probes; writes
-    `calibration.json`. Exit 0 when every judge passes all four sets; 1 with
-    `E-CALIBRATION-FAILED` otherwise (also when the probe set is the wrong size)."""
+    `calibration.json` and prints the sets present. Exit 0 when every judge passes every set
+    present (the 19-item form or the 14-item form with no real set); 1 with
+    `E-CALIBRATION-FAILED` otherwise (also when the set counts match neither form)."""
     ns = _parser("calibrate").parse_args(args)
     deps = make_deps()
     study = open_study(ns, deps)
@@ -861,16 +861,14 @@ def calibrate_main(args: list[str]) -> None:
             private=study.private, study_id=study.study_id, freeze_root=study.root,
             probe_list=probe_list, judges=judges,
         )  # fmt: skip
-        counts_ok = {
-            s: sum(p["set"] == s for p in probe_list) for s in probes.SETS
-        } == probes.SET_COUNTS
-        if counts_ok:
+        if rj.probe_counts_ok(probe_list):
             sup.plan(u.key for u in units)
             sup.run_parallel(units)
         result = rj.evaluate_calibration(
             study.private, probe_list, judges, study.study_id, study.root
         )
         write_json_atomic(study.private / rj.CALIBRATION_FILE, result)
+    print(f"calibrate sets_present={','.join(result['sets_present']) or 'none'}")
     if sup.interrupted:
         die("E-CALLS-OPEN", f"{len(sup.interrupted)} call(s) interrupted")
     if not result["passed"]:
diff --git a/src/superclaude/cli/review/decide/eval/runner_judge.py b/src/superclaude/cli/review/decide/eval/runner_judge.py
index 78a48137c..f325db3e3 100644
--- a/src/superclaude/cli/review/decide/eval/runner_judge.py
+++ b/src/superclaude/cli/review/decide/eval/runner_judge.py
@@ -37,7 +37,8 @@ JUDGE_ARM = "judge-calls"  # run-state `arm_id` of judge calls
 CALIBRATION_ARM = "calibration-calls"
 CALIBRATION_SCHEMA = "decide-eval-calibration/1"
 CALIBRATION_FILE = "calibration.json"
-# FR-A-066: the fewest correct probes of each set (after both-order folding).
+# FR-A-066: the fewest correct probes of each set (after both-order folding); a threshold applies
+# only to a set that is present (the 14-item form has no real set).
 MIN_CORRECT = {"real": 4, "synthetic": 5, "subtle": 4, "control": 2}
 MAX_EQUAL = {"subtle": 1}
 
@@ -327,6 +328,21 @@ def _folded(private: Path, who: str, probe_id: str) -> tuple[list[str], str]:
     return verdicts, judge.combine_orders(verdicts[0], verdicts[1])["verdict"]
 
 
+def _set_counts(probe_list: list[dict[str, Any]]) -> dict[str, int]:
+    return {s: sum(p["set"] == s for p in probe_list) for s in probes.SETS}
+
+
+def probe_counts_ok(probe_list: list[dict[str, Any]]) -> bool:
+    """True when the set counts are the 19-item form or the 14-item form with no real set."""
+    counts = _set_counts(probe_list)
+    return counts in (probes.SET_COUNTS, probes.SET_COUNTS_NO_REAL)
+
+
+def sets_present(probe_list: list[dict[str, Any]]) -> list[str]:
+    """The probe sets that hold at least one probe, in `probes.SETS` order."""
+    return [s for s, n in _set_counts(probe_list).items() if n]
+
+
 def evaluate_calibration(
     private: Path,
     probe_list: list[dict[str, Any]],
@@ -334,15 +350,17 @@ def evaluate_calibration(
     study_id: str,
     freeze_root: str,
 ) -> dict[str, Any]:
-    """The FR-A-066 verdict: each judge, both orders folded, must pass all four sets.
-
-    Pass rules: real at least 4 of 5 correct; synthetic at least 5 of 6 and every
-    `insufficient_evidence` probe correct; subtle at least 4 of 6 correct and at most 1 `equal`;
-    control both `equal`. A probe set of the wrong size fails the study."""
-    by_set: dict[str, list[dict[str, Any]]] = {s: [] for s in probes.SETS}
+    """The FR-A-066 verdict: each judge, both orders folded, must pass every set present.
+
+    Pass rules, each applied only to a set that is present: real at least 4 of 5 correct;
+    synthetic at least 5 of 6 and every `insufficient_evidence` probe correct; subtle at least 4
+    of 6 correct and at most 1 `equal`; control both `equal`. A probe folder whose set counts are
+    neither the 19-item nor the 14-item (no real set) form fails the study."""
+    present = sets_present(probe_list)
+    by_set: dict[str, list[dict[str, Any]]] = {s: [] for s in present}
     for probe in probe_list:
         by_set[probe["set"]].append(probe)
-    counts_ok = {s: len(v) for s, v in by_set.items()} == probes.SET_COUNTS
+    counts_ok = probe_counts_ok(probe_list)
     report: dict[str, Any] = {}
     for who in judges:
         sets: dict[str, Any] = {}
@@ -387,5 +405,6 @@ def evaluate_calibration(
         and counts_ok
         and all(r["passed"] for r in report.values()),
         "probe_counts_ok": counts_ok,
+        "sets_present": present,
         "judges": report,
     }
diff --git a/tests/review/decide/eval/test_runner_judge.py b/tests/review/decide/eval/test_runner_judge.py
index 21bf08a3c..c0d5eb520 100644
--- a/tests/review/decide/eval/test_runner_judge.py
+++ b/tests/review/decide/eval/test_runner_judge.py
@@ -31,9 +31,11 @@ import test_runner as base  # noqa: E402
 from superclaude.cli.review.decide.eval import (  # noqa: E402
     calls,
     cases,
+    probes,
     runner,
     score,
 )
+from superclaude.cli.review.decide.eval import runner_judge as rj  # noqa: E402
 
 env = base.env  # the shared fixture
 T1B, T3 = base.T1B, base.T3
@@ -301,8 +303,18 @@ def test_the_registered_runner_functions_pass_the_task_4_guard():
 # ---------------------------------------------------------------- calibration (LR-2, FR-A-066)
 
 
-def calibration_study(env, tmp_path, *, drop: int = 0, **script_kw):
-    probe_list = fk.write_probes(tmp_path / "probes")
+def calibration_study(
+    env, tmp_path, *, drop: int = 0, no_real: bool = False, extra_control: bool = False, **script_kw
+):
+    if no_real:  # the 14-item form: the synthetic items of fk.probe_items() minus the real set
+        items = [i for i in fk.probe_items() if i["set"] != "real"]
+        probe_list = probes.build_probe_set(items)
+        if extra_control:  # a 15th probe the builder would refuse: a third control
+            third = {**probe_list[-1], "probe_id": "p15", "question": "Control probe question 3?"}
+            probe_list = [*probe_list, third]
+        probes.write_probes(probe_list, tmp_path / "probes")
+    else:
+        probe_list = fk.write_probes(tmp_path / "probes")
     for probe in probe_list[:drop]:
         (tmp_path / "probes" / f"{probe['probe_id']}.json").unlink()
     env.fakes.script = fk.probe_judge(probe_list, **script_kw)
@@ -373,6 +385,81 @@ def test_calibration_fails_when_the_probe_set_has_the_wrong_size(env, tmp_path,
     assert json.loads((env.root / "calibration.json").read_text())["passed"] is False
 
 
+def test_fourteen_probes_with_every_threshold_met_pass_and_record_the_sets_present(
+    env, tmp_path, capsys
+):
+    probe_list = calibration_study(env, tmp_path, no_real=True)
+    assert len(probe_list) == 14
+    assert calibrate(env, tmp_path) == 0
+    assert len(env.fakes.calls) == 14 * 2 * 2  # 14 probes, 2 judges, 2 orders
+    result = json.loads((env.root / "calibration.json").read_text())
+    assert result["passed"] is True and result["probe_counts_ok"] is True
+    assert result["sets_present"] == ["synthetic", "subtle", "control"]
+    assert set(result["judges"]["J1"]["sets"]) == {"synthetic", "subtle", "control"}
+    assert result["judges"]["J2"]["sets"]["control"] == {
+        "correct": 2, "of": 2, "equal": 2, "passed": True,
+    }  # fmt: skip
+    assert "sets_present=synthetic,subtle,control" in capsys.readouterr().out
+
+
+def test_fourteen_probes_with_four_of_six_subtle_correct_and_two_equal_fail(
+    env, tmp_path, capsys
+):
+    probe_list = calibration_study(env, tmp_path, no_real=True)
+    right = fk.probe_judge(probe_list)
+    equal = ["Subtle probe question 1?", "Subtle probe question 2?"]
+    env.fakes.script = lambda call: (
+        fk.Reply(fk.judge_reply("equal"))
+        if any(q in call.prompt for q in equal)
+        else right(call)
+    )
+    assert calibrate(env, tmp_path) == 1
+    assert "E-CALIBRATION-FAILED" in capsys.readouterr().err
+    result = json.loads((env.root / "calibration.json").read_text())
+    assert result["passed"] is False
+    assert result["judges"]["J1"]["sets"]["subtle"] == {
+        "correct": 4, "of": 6, "equal": 2, "passed": False,
+    }  # fmt: skip
+    assert result["judges"]["J1"]["sets"]["synthetic"]["passed"] is True
+
+
+def test_a_missed_insufficient_evidence_example_fails_the_fourteen_probe_form(
+    env, tmp_path
+):
+    probe_list = calibration_study(env, tmp_path, no_real=True)
+    right = fk.probe_judge(probe_list)
+    env.fakes.script = lambda call: (
+        fk.Reply(fk.judge_reply("1"))
+        if "Synthetic probe question 1?" in call.prompt
+        else right(call)
+    )
+    assert calibrate(env, tmp_path) == 1  # 5 of 6 synthetic, but a missed one is an example
+
+
+def test_a_folder_of_fifteen_probes_is_refused_and_nothing_is_launched(
+    env, tmp_path, capsys
+):
+    calibration_study(env, tmp_path, no_real=True, extra_control=True)  # 6 + 6 + 3 control
+    assert calibrate(env, tmp_path) == 1
+    assert "E-CALIBRATION-FAILED" in capsys.readouterr().err
+    assert env.fakes.calls == []
+    result = json.loads((env.root / "calibration.json").read_text())
+    assert result["passed"] is False and result["probe_counts_ok"] is False
+
+
+def test_calibration_units_yield_one_unit_per_probe_judge_and_order(env, tmp_path):
+    probe_list = probes.build_probe_set(
+        [i for i in fk.probe_items() if i["set"] != "real"]
+    )
+    judges = [{"id": j, "model": "m", "effort": "low"} for j in ("J1", "J2")]
+    units = rj.calibration_units(
+        private=tmp_path / "private", study_id="s", freeze_root=fk.ROOT,
+        probe_list=probe_list, judges=judges,
+    )  # fmt: skip
+    assert len(units) == 14 * 2 * 2 == 56
+    assert rj.sets_present(probe_list) == ["synthetic", "subtle", "control"]
+
+
 @pytest.mark.parametrize(
     ("wrong", "equal", "passes"),
     [

Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
