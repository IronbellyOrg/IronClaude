f2d5d4ecc0f035d199fb34e78a28e0d276986577
Review one task for spec compliance.

Task brief: ## Task 3: Let the probe builder take 14 items

Change `build_probe_set` and `build_probes_main` in `src/superclaude/cli/review/decide/eval/probes.py`, add a second mapping `SET_COUNTS_NO_REAL` (0 real, 6 synthetic, 6 subtle, 2 control) beside the existing `SET_COUNTS` (which keeps its 19-item meaning, because `runner_judge.evaluate_calibration` and `runner.calibrate_main` compare against it until Task 4 changes them), and add tests to `tests/review/decide/eval/test_probes.py`. Two spec forms are valid: the 19-item form of plan 1 (5 real, 6 synthetic, 6 subtle, 2 control, ids `p01` to `p19` in that set order) and a new 14-item form with no real set (6 synthetic including exactly two `insufficient_evidence` examples, 6 subtle, 2 control built by paraphrase, ids `p01` to `p14`). Any other count or set mix is refused with `E-PROBE`, as now. Every rule of the 19-item form (a `label_basis` for every probe, equal only for controls, the real-probe rewrite rule) applies unchanged to the items of the 14-item form. The callers that must keep working are `build_probes_main` (`probes.py`), the helper `write_probes` in `tests/review/decide/eval/fixtures/runner_fakes.py` (it builds 19 items) and the tests of `tests/review/decide/eval/test_probes.py`.

Acceptance criteria:
- Tests build a 14-item set from synthetic inputs and show ids `p01` to `p14`, set counts 0, 6, 6 and 2, exactly two `insufficient_evidence` labels, two controls labelled `equal`, and a refusal with `E-PROBE` for 13, 15 and 18 items and for 14 items with a real item among them; the 19-item tests of `tests/review/decide/eval/test_probes.py` pass unchanged.
- `uv run pytest tests/review/decide/eval/test_probes.py tests/review/decide/eval/test_runner_judge.py -v` passes (the runner tests build probes through `write_probes`).

AC ids (in the order of the Acceptance criteria list): T3.AC1, T3.AC2
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: f2d5d4ecc0f035d199fb34e78a28e0d276986577
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/probes.py b/src/superclaude/cli/review/decide/eval/probes.py
index 202ff0751..a4776dc9e 100644
--- a/src/superclaude/cli/review/decide/eval/probes.py
+++ b/src/superclaude/cli/review/decide/eval/probes.py
@@ -3,7 +3,8 @@
 FR-A-066 and RV-11. The 19 probe items are 5 real-case probes (from decisions beyond the
 drawn 30, one option rewritten to break a constraint the context states), 6 synthetic
 pairs (two of them `insufficient_evidence`), 6 subtle probes and 2 equal controls (one
-option and its paraphrase). Every probe carries a `label` and a `label_basis`; a label
+option and its paraphrase). A study with no real-case set uses the 14-item form (the same
+without the 5 real probes). Every probe carries a `label` and a `label_basis`; a label
 never rests on the owner's authority or on hindsight, and a probe with no `label_basis`
 is refused. Probes are written under `<private data root>/probes/`.
 
@@ -27,6 +28,8 @@ PROBE_SCHEMA = "decide-eval-probe/1"
 SETS = ("real", "synthetic", "subtle", "control")
 # FR-A-066: how many items each set holds, 19 in all.
 SET_COUNTS = {"real": 5, "synthetic": 6, "subtle": 6, "control": 2}
+# The 14-item form for a study with no real-case probe set (owner30 at n = 16).
+SET_COUNTS_NO_REAL = {"real": 0, "synthetic": 6, "subtle": 6, "control": 2}
 SYNTHETIC_INSUFFICIENT = 2
 EQUAL = "equal"
 INSUFFICIENT = "insufficient_evidence"
@@ -183,12 +186,21 @@ def make_probe(item: dict[str, Any], probe_id: str) -> dict[str, Any]:
 
 
 def build_probe_set(items: list[Any]) -> list[dict[str, Any]]:
-    """Build the 19 probes (ids p01..p19, in set order real, synthetic, subtle, control)."""
+    """Build the probes (ids p01.., in set order real, synthetic, subtle, control).
+
+    Two forms are valid: 19 items (`SET_COUNTS`) or 14 items with no real set
+    (`SET_COUNTS_NO_REAL`). Any other count or set mix is refused with `E-PROBE`.
+    """
     if not all(isinstance(i, dict) for i in items):
         raise CaseError("every probe item must be an object", "E-PROBE")
     counts = {s: sum(1 for i in items if i.get("set") == s) for s in SETS}
-    if counts != SET_COUNTS or len(items) != sum(SET_COUNTS.values()):
-        raise CaseError(f"probe counts {counts} are not {SET_COUNTS}", "E-PROBE")
+    if not any(
+        counts == form and len(items) == sum(form.values())
+        for form in (SET_COUNTS, SET_COUNTS_NO_REAL)
+    ):
+        raise CaseError(
+            f"probe counts {counts} are not {SET_COUNTS} or {SET_COUNTS_NO_REAL}", "E-PROBE"
+        )
     ordered = [i for s in SETS for i in items if i["set"] == s]
     probes = [make_probe(item, f"p{n:02d}") for n, item in enumerate(ordered, start=1)]
     short = [p for p in probes if p["set"] == "synthetic" and p["label"] == INSUFFICIENT]
@@ -216,7 +228,7 @@ def write_probes(probes: list[dict[str, Any]], folder: str | os.PathLike[str]) -
 def build_probes_main(args: list[str]) -> None:
     """`build-probes --spec <file> [--data-root <dir>]`: writes `<data root>/probes/p01.json`...
 
-    The spec is `{"items": [...19 items...]}`. Exit 0, 1 on a refused probe or folder
+    The spec is `{"items": [...19 items, or 14 items with no real set...]}`. Exit 0, 1 on a refused probe or folder
     (`E-PROBE`, `E-PRIVATE-ROOT`), 2 on a usage error.
     """
     parser = argparse.ArgumentParser(
diff --git a/tests/review/decide/eval/test_probes.py b/tests/review/decide/eval/test_probes.py
index 88ac2ae01..2bf45c1e4 100644
--- a/tests/review/decide/eval/test_probes.py
+++ b/tests/review/decide/eval/test_probes.py
@@ -270,6 +270,73 @@ def test_build_probes_main_refuses_a_bad_item_with_exit_1_and_usage_with_2(tmp_p
     assert shape.value.code == 2
 
 
+def make_items_no_real(source: Path) -> list[dict]:
+    """The 14-item form: the 19-item spec without its 5 real items."""
+    return [i for i in make_items(source) if i["set"] != "real"]
+
+
+def test_builds_the_14_item_form_with_no_real_set(source):
+    built = probes.build_probe_set(make_items_no_real(source))
+    assert [p["probe_id"] for p in built] == [f"p{n:02d}" for n in range(1, 15)]
+    sets = [p["set"] for p in built]
+    assert {s: sets.count(s) for s in probes.SETS} == probes.SET_COUNTS_NO_REAL
+    assert [sets.count(s) for s in probes.SETS] == [0, 6, 6, 2]
+    assert sets == sorted(sets, key=probes.SETS.index)
+    assert [p["label"] for p in built].count("insufficient_evidence") == 2
+    controls = [p for p in built if p["set"] == "control"]
+    assert [p["label"] for p in controls] == ["equal", "equal"]
+    for probe in built:
+        assert probes.validate_probe(probe) == [] and probe["label_basis"].strip()
+    assert sum(probes.SET_COUNTS.values()) == 19  # the 19-item meaning is unchanged
+
+
+@pytest.mark.parametrize("keep", [13, 15, 18])
+def test_14_item_form_refuses_other_counts(source, keep):
+    items = make_items_no_real(source)
+    if keep < 14:
+        items = items[:keep]
+    else:  # pad with extra synthetic and subtle items, no real item among them
+        items = items + make_items_no_real(source)[: keep - 14]
+    assert len(items) == keep
+    with pytest.raises(CaseError, match="probe counts") as err:
+        probes.build_probe_set(items)
+    assert err.value.code == "E-PROBE"
+
+
+def test_14_items_with_a_real_item_among_them_are_refused(source):
+    items = make_items_no_real(source)
+    items[0] = make_items(source)[0]  # a real item takes the place of one synthetic item
+    assert len(items) == 14 and items[0]["set"] == "real"
+    with pytest.raises(CaseError, match="probe counts") as err:
+        probes.build_probe_set(items)
+    assert err.value.code == "E-PROBE"
+
+
+def test_14_item_form_keeps_the_label_rules(source):
+    items = make_items_no_real(source)
+    items[0]["label_basis"] = ""
+    with pytest.raises(CaseError, match="label_basis is missing"):
+        probes.build_probe_set(items)
+    items = make_items_no_real(source)
+    items[3]["label"] = "insufficient_evidence"  # a third one among the synthetic items
+    with pytest.raises(CaseError, match="exactly 2 insufficient_evidence"):
+        probes.build_probe_set(items)
+    items = make_items_no_real(source)
+    items[6]["label"] = "equal"  # a subtle probe cannot be labelled equal
+    with pytest.raises(CaseError, match="only for control"):
+        probes.build_probe_set(items)
+
+
+def test_build_probes_main_writes_14_files_and_exits_0(tmp_path, source, capsys):
+    spec = tmp_path / "spec.json"
+    spec.write_text(json.dumps({"items": make_items_no_real(source)}), encoding="utf-8")
+    with pytest.raises(SystemExit) as exit_info:
+        probes.build_probes_main(["--spec", str(spec), "--data-root", str(tmp_path / "data")])
+    assert exit_info.value.code == 0
+    assert len(list((tmp_path / "data" / "probes").glob("p*.json"))) == 14
+    assert json.loads(capsys.readouterr().out)["probes"] == 14
+
+
 def test_probe_builder_reads_cases_only_through_the_public_loader():
     import ast
     import inspect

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
