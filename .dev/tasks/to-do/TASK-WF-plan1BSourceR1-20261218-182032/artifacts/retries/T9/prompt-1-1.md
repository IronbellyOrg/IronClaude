66ee51bda4f8dba8418d3dd2f5c0e67b3579367c
Review one task for spec compliance.

Task brief: ## Task 9: Freeze `n`, the pilot flag and every launcher module

Depends on: Task 5, Task 6, Task 7

Change `LAUNCHERS`, `collect_items` and `freeze_study` in `src/superclaude/cli/review/decide/eval/freeze.py` and add tests to `tests/review/decide/eval/test_freeze.py`. For a non-pilot study `study.json` must carry `E`, `n` and `judges` (a list of `{id, model, effort}`); `freeze` refuses with `E-FREEZE-INPUT` when `n` is missing or differs from the number of case files, and `verify` treats `study.json#n` as an item. The shared fixtures whose `study.json` lacks `n` are `STUDY` in `tests/review/decide/eval/test_freeze.py` and the study builder in `tests/review/decide/eval/fixtures/runner_fakes.py`; add `"n"` to both, equal to the number of case files each builds [R2-M3]. A pilot study may carry `judges` too and must carry them when its `judge` step is run (Task 15). The `pilot` flag of `study.json` is hashed as the item `study.json#pilot` for every study, so editing it after the freeze is an `E-FREEZE-MISMATCH` that names the item (the order proof of `--require-committed` skips pilot studies, so an unhashed flag could hide a scored call). `LAUNCHERS` also lists `runner_env.py`, `runner_supervisor.py` and `runner_judge.py` in the environment record, which is reported and never gates `verify`. The callers that must keep working are `freeze_main`, `verify_main`, `verify_study` and the runner's `verify` calls in `runner.py`.

Acceptance criteria:
- Tests show a freeze with `n` 16 and 16 case files succeeding, a freeze with `n` 15 refused with `E-FREEZE-INPUT`, a changed `n` and a flipped `pilot` after the freeze each giving `E-FREEZE-MISMATCH` that names `study.json#n` or `study.json#pilot`, and the environment record listing the three runner modules without failing `verify` when one of them changes.
- `uv run pytest tests/review/decide/eval/test_freeze.py tests/review/decide/eval/test_runner.py -v` passes.

AC ids (in the order of the Acceptance criteria list): T9.AC1, T9.AC2
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 66ee51bda4f8dba8418d3dd2f5c0e67b3579367c
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/freeze.py b/src/superclaude/cli/review/decide/eval/freeze.py
index 56d46177f..7e7f5e4e6 100644
--- a/src/superclaude/cli/review/decide/eval/freeze.py
+++ b/src/superclaude/cli/review/decide/eval/freeze.py
@@ -70,6 +70,9 @@ LAUNCHERS = (
     ("runner.py", Path("cli/review/decide/eval/runner.py")),
     ("evidence.py", Path("cli/review/decide/eval/evidence.py")),
     ("process.py", Path("cli/pipeline/process.py")),
+    ("runner_env.py", Path("cli/review/decide/eval/runner_env.py")),
+    ("runner_supervisor.py", Path("cli/review/decide/eval/runner_supervisor.py")),
+    ("runner_judge.py", Path("cli/review/decide/eval/runner_judge.py")),
 )
 _ARM_ID_RE = re.compile(r"[a-z0-9][a-z0-9-]{0,40}")
 _HEX64_RE = re.compile(r"[0-9a-f]{64}")
@@ -587,7 +590,15 @@ def collect_case_items(
     ids = [p.name[: -len(".public.json")] for p in publics]
     if not ids:
         _lose(lost, g, "cases/*.public.json", FreezeError("the study has no case files", "E-NO-CASES"))
-    items: list[dict[str, str]] = []
+    n = cfg.get("n")
+    if lost is None and (n is not None or not cfg.get("pilot")):
+        # Freeze time only: `verify` sees a changed `n` as a changed item, not as a refusal.
+        if not (isinstance(n, int) and not isinstance(n, bool) and n == len(ids)):
+            raise FreezeError(
+                f"study.json n must be an integer equal to the number of case files ({len(ids)})",
+                "E-FREEZE-INPUT",
+            )
+    items: list[dict[str, str]] = [_value_item("study.json#n", g, n)]
     for sub, pattern in (
         ("cases", "*.public.json"),
         ("requests", "*.json"),
@@ -674,7 +685,17 @@ def collect_scorer_items(
         items += _build(lost, g, "study/analysis-plan.md", _plain_file, plan, "study/analysis-plan.md", g)
     else:
         _lose(lost, g, "study/analysis-plan.md", FreezeError("analysis-plan.md is missing", "E-NO-PLAN"))
+    items.append(_value_item("study.json#pilot", g, bool(cfg.get("pilot"))))
     judges = cfg.get("judges")
+    if lost is None and judges is not None and not (
+        isinstance(judges, list)
+        and judges
+        and all(
+            isinstance(j, dict) and all(isinstance(j.get(k), str) and j[k] for k in ("id", "model", "effort"))
+            for j in judges
+        )
+    ):
+        raise FreezeError("study.json judges must be a list of {id, model, effort}", "E-FREEZE-INPUT")
     if judges is None and not cfg.get("pilot"):
         _lose(
             lost, g, "study.json#judges",
diff --git a/tests/review/decide/eval/fixtures/runner_fakes.py b/tests/review/decide/eval/fixtures/runner_fakes.py
index 86db703f8..8c4c152d5 100644
--- a/tests/review/decide/eval/fixtures/runner_fakes.py
+++ b/tests/review/decide/eval/fixtures/runner_fakes.py
@@ -340,6 +340,7 @@ def write_study(
         "proxy_slots": proxy_slots,
         "pilot": pilot,
         "E": n_cases,
+        "n": n_cases,
         "judges": JUDGES,
     }
     syn.write_json(root / "study.json", cfg)
diff --git a/tests/review/decide/eval/test_freeze.py b/tests/review/decide/eval/test_freeze.py
index 5dbb9092f..7c119be87 100644
--- a/tests/review/decide/eval/test_freeze.py
+++ b/tests/review/decide/eval/test_freeze.py
@@ -75,6 +75,7 @@ STUDY = {
     "proxy_slots": 3,
     "pilot": False,
     "E": 3,
+    "n": 3,  # the three case files make_env builds
     "supersedes": None,
     "judges": [
         {"id": "J1", "model": "synthetic-judge-1", "effort": "high"},
@@ -638,7 +639,93 @@ def test_the_environment_record_lists_what_fr_a_086_names(frozen):
     assert env["superclaude_version"] == "9.9.9" and env["proxy_slots"] == 3
     assert env["uv_lock"] and env["proxy_copy"]
     assert env["primitives"]["v0_prompt_home"] == env["primitives"]["v0_prompt_package"]
-    assert set(env["launchers"]) == {"runner.py", "evidence.py", "process.py"}
+    assert set(env["launchers"]) == {
+        "runner.py", "evidence.py", "process.py",
+        "runner_env.py", "runner_supervisor.py", "runner_judge.py",
+    }  # fmt: skip
+    assert all(env["launchers"].values())
+
+
+@pytest.mark.parametrize("name", ["runner_env.py", "runner_supervisor.py", "runner_judge.py"])
+def test_a_changed_runner_module_is_reported_and_never_gates_verify(frozen, name):
+    env, _ = frozen
+    f = env.pkg / EVAL / name
+    f.write_text(f.read_text() + "\n# changed runner module\n")
+    result = do_verify(env)
+    assert any(line.startswith(f"launchers.{name}:") for line in result["environment_changes"])
+
+
+def test_freeze_takes_n_equal_to_the_case_files_and_hashes_it(frozen):
+    _, manifest = frozen
+    by = {(i["group"], i["path_or_opaque_id"]) for i in manifest["items"]}
+    assert ("cases", "study.json#n") in by and ("scorers", "study.json#pilot") in by
+    assert manifest["counts"]["n"] == 3
+
+
+def test_freeze_with_n_16_and_16_case_files_succeeds(tmp_path, proc):
+    env = make_env(tmp_path)
+    for n in range(4, 17):
+        cid = f"c{n:02d}"
+        syn.write_case(env.private, cid)
+        public = cases.load_public(env.private / "cases" / f"{cid}.public.json")
+        request = cases.build_request(public, config="v0", output_dir=env.private / "out" / cid)
+        cases.write_json(env.private / "requests" / f"{cid}.json", request)
+    edit_json(env.study / "study.json", lambda c: c.update(n=16, E=16))
+    manifest = do_freeze(env)
+    assert manifest["counts"]["n"] == 16
+    assert do_verify(env)["root"] == manifest["root"]
+
+
+@pytest.mark.parametrize("bad", [15, None, True, "3"], ids=["fewer", "missing", "bool", "string"])
+def test_freeze_refuses_an_n_that_is_not_the_number_of_case_files(tmp_path, proc, bad):
+    env = make_env(tmp_path)
+    if bad is None:
+        edit_json(env.study / "study.json", lambda c: c.pop("n"))
+    else:
+        edit_json(env.study / "study.json", lambda c: c.update(n=bad))
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_freeze(env)
+    assert code_of(exc) == "E-FREEZE-INPUT" and "study.json n" in str(exc.value)
+    assert not (env.study / "freeze.json").exists() and not (env.private / "frozen").exists()
+
+
+def test_freeze_refuses_an_n_that_differs_from_the_case_files_for_a_pilot_too(tmp_path, proc):
+    env = make_env(tmp_path, pilot=True)
+    edit_json(env.study / "study.json", lambda c: c.update(n=2))
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_freeze(env)
+    assert code_of(exc) == "E-FREEZE-INPUT"
+
+
+def test_a_pilot_may_leave_n_out_and_may_carry_judges(tmp_path, proc):
+    env = make_env(tmp_path, pilot=True)
+    edit_json(env.study / "study.json", lambda c: (c.pop("n"), c.update(judges=STUDY["judges"])))
+    manifest = do_freeze(env)
+    assert any(i["path_or_opaque_id"] == "study.json#judges" for i in manifest["items"])
+    assert do_verify(env)["root"] == manifest["root"]
+
+
+@pytest.mark.parametrize("bad", [[], {"id": "J1"}, [{"id": "J1", "model": "m"}], ["J1"]])
+def test_freeze_refuses_judges_that_are_not_id_model_effort_rows(tmp_path, proc, bad):
+    env = make_env(tmp_path)
+    edit_json(env.study / "study.json", lambda c: c.update(judges=bad))
+    with pytest.raises(freeze.FreezeError) as exc:
+        do_freeze(env)
+    assert code_of(exc) == "E-FREEZE-INPUT"
+
+
+def test_a_changed_n_after_the_freeze_is_a_mismatch_naming_the_item(frozen):
+    env, _ = frozen
+    edit_json(env.study / "study.json", lambda c: c.update(n=4))
+    assert "changed study.json#n [cases]" in mismatch(env)
+
+
+@pytest.mark.parametrize("study_pilot", [False, True])
+def test_a_flipped_pilot_flag_after_the_freeze_is_a_mismatch_naming_the_item(tmp_path, proc, study_pilot):
+    env = make_env(tmp_path, pilot=study_pilot)
+    do_freeze(env)
+    edit_json(env.study / "study.json", lambda c: c.update(pilot=not study_pilot))
+    assert "changed study.json#pilot [scorers]" in mismatch(env)
 
 
 def test_a_fact_that_is_not_a_version_is_kept_only_as_a_hash(tmp_path, proc):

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
