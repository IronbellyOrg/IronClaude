<!-- trimmed 2026-12-22 from 1829 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T17/prompt-2-1.md -->
1097f000dd243909f16acf770a6370f6054bd9bc
Review one task for spec compliance.

Task brief: ## Task 17: Calibrate both judges (LR-2)

Depends on: Task 16

Run `uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s1`: 14 probe items times 2 orders times 2 judges (56 calls) on `gpt-6-luna` and `muse-ember-1.1`. Each judge in both orders must pass the three probe sets present (Task 4): at least 5 of 6 on the synthetic pairs including both `insufficient_evidence` examples after both-order folding, at least 4 of 6 correct and at most 1 of 6 `equal` on the subtle probes, and both equal controls called `equal`. On failure the study stops with `E-CALIBRATION-FAILED` and a new study id with fresh probes is needed (the rubric is never edited until it passes). Write `./artifacts/calibration-result.md` with pass counts per set and per judge, the sets present (the real-case set is absent) and no probe text.

Acceptance criteria:
- `./artifacts/calibration-result.md` shows each judge's counts per probe set against the three thresholds, states that no real-case set was present, and states pass or `E-CALIBRATION-FAILED`.
- On pass, `calibration.json` exists in the private study root and `eval run` no longer refuses to start; on fail the plan stops with one `DECISION NEEDED:` line.

AC ids (in the order of the Acceptance criteria list): T17.AC1, T17.AC2

Notes for the reviewer (facts of this run; verify them, do not trust them):
- Task 17's first run ended E-CALIBRATION-FAILED (exit 1): see ./artifacts/calibration-result.md and ./artifacts/retries/T17/blocked.md. The cause was a harness defect, not the judges: the judge prompt asks for "evidence_refs":["<excerpt id>"], calibration units pass no excerpt ids, and judge.parse_reply turned any cited ref into `unjudged` ("unknown excerpt id"). The coordinator's Ruling (last line `T17: Ruling:` of progress.md; read it) ordered: fix parse_reply so that, with no excerpts, any cited reference is dropped and not an error (the verdict, decisive_factor and reason stay required), with tests, the prompt only if needed; re-freeze under a NEW study id with fresh invented probes; keep study owner30-s1 and its calibration files as they are, marked superseded; STOP for the coordinator's local commit before the calibration is rerun. The session holds no commit grant.
- So this review covers the FIX PASS, not a finished calibration. The calibration rerun on the new study `owner30-s2` has NOT happened: mark the clauses of T17.AC2 that need it (`calibration.json` on pass, `eval run` no longer refusing) as `pending-rerun` (a blocked external gate), not as an unmet defect; T17.AC1 (the result file with counts per set, no real-case set, the stated failure) is about the first run and is checked as written; also check the new study's commit request file is ready and correct.
- Check: (a) the judge.py change is exactly the ruled behaviour (empty excerpt_ids: evidence_refs ignored in every form incl. missing; verdict fields still required; with excerpts the old behaviour), that no other reader of the reply breaks (runner_judge.py, score.py, report.py, case_audit.py), and that the tests would fail without the fix (including the end-to-end calibration-unit test); (b) the `probes_dir` study field: default `probes` leaves study 1 unaffected, freeze/verify/calibrate use it, the leak guard scans every probes* folder, `build-probes --folder`, with tests; (c) study 2: study.json (`supersedes` "owner30-s1", E 15, n 15, repeats 3, proxy_slots 3, same judges and effort, `probes_dir` set), arms.json equal to study 1's arms, analysis-plan.md equal to study 1's except study id lines, judge-call bound 152, freeze.json only HMAC and sha256 values, counts and opaque ids (no path or URL), resolved/panel-small3.json three distinct models none of class gpt or muse, resolved/v0-t1b.json claude-sonnet-5-5; (d) nothing under .dev/decide-eval/studies/owner30-s1/ changed (compare with the start snapshot in the diff: it must not appear); (e) the superseded marking (./artifacts/study1-superseded.md) and the note that a marker file was added inside the private root of owner30-s1 with `eval verify` of study 1 still exit 0; (f) the freshness of the probes: 14 invented, ids p01 to p14 (6 synthetic incl. exactly 2 insufficient_evidence, 6 subtle, 2 equal controls), labelled by stated arithmetic or constraints, none reusing the old probes' scenarios (you MAY read both probe folders, they are INVENTED; do not quote probe text in your report); (g) no model call was made in the fix pass (count call rows under the new private root; there must be none), and the leak guard exit 0 (t17-fix-freeze.log).
- Private data root `~/.local/share/superclaude/decide-eval/`: you MAY read inside `probes/`, `probes-owner30-s2/`, `owner30-s2/` EXCEPT its `keys/`, `requests/`, `dropped/` and `cases/` bodies (count-only through public case files' option counts is fine), and `owner30-s1/calibration.json`; never `comments.json`. Quote no case or probe text; numbers, ids and rule ids only (public repository).
- Known disclosures from the implementer: the copied prebuilt request files and leak-audit.json in the new private root still name owner30-s1 (the runner replaces run_id and output_dir per call); `eval verify` on study 1 now reports a changed launcher digest for runner.py (information only, not a gate); panel-small3 seat order differs from study 1 because the resolver seeds on the study id.
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 1097f000dd243909f16acf770a6370f6054bd9bc
Diff against the start snapshot: [trimmed: 55-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s2/analysis-plan.md]
diff --git a/.dev/decide-eval/studies/owner30-s2/arms.json b/.dev/decide-eval/studies/owner30-s2/arms.json
new file mode 100644
index 000000000..dcf518c5c
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s2/arms.json
@@ -0,0 +1,17 @@
+{
+  "schema": "decide-eval-arms/1",
+  "arms": [
+    {"arm_id": "v0-t1b", "kind": "v0", "panel_template": "@decide-eval-solo-t1b",
+     "resolve_args": {"env": "gateway"}, "config": "v0", "effort": "high"},
+    {"arm_id": "v0-t3", "kind": "v0", "panel_template": "@decide-eval-solo-t3",
+     "resolve_args": {"env": "gateway"}, "config": "v0", "effort": "high"},
+    {"arm_id": "panel-wonsol", "kind": "v0-panel", "panel_template": "@wonsol",
+     "resolve_args": {"env": "gateway"}, "config": "v0", "effort": "high", "chair": "first"},
+    {"arm_id": "panel-small3", "kind": "v0-panel", "panel_template": "@decide-eval-small3",
+     "resolve_args": {"env": "gateway", "strict_distinct": true, "hard_exclude_class": ["gpt", "muse"]},
+     "config": "v0", "effort": "high", "chair": "first"},
+    {"arm_id": "panel-small2", "kind": "v0-panel", "panel_template": "@decide-eval-small2",
+     "resolve_args": {"env": "gateway", "strict_distinct": true},
+     "config": "v0", "effort": "high", "chair": "first"}
+  ]
+}
[trimmed: 836-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s2/freeze.json]
[trimmed: 54-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s2/resolved/panel-small2.json]
[trimmed: 82-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s2/resolved/panel-small3.json]
[trimmed: 63-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s2/resolved/panel-wonsol.json]
[trimmed: 36-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s2/resolved/v0-t1b.json]
[trimmed: 35-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s2/resolved/v0-t3.json]
diff --git a/.dev/decide-eval/studies/owner30-s2/study.json b/.dev/decide-eval/studies/owner30-s2/study.json
new file mode 100644
index 000000000..c0deaa0a3
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s2/study.json
@@ -0,0 +1,13 @@
+{
+  "study_id": "owner30-s2",
+  "n": 15,
+  "E": 15,
+  "repeats": 3,
+  "proxy_slots": 3,
+  "supersedes": "owner30-s1",
+  "probes_dir": "probes-owner30-s2",
+  "judges": [
+    {"id": "J1", "model": "gpt-6-luna", "effort": "high"},
+    {"id": "J2", "model": "muse-ember-1.1", "effort": "high"}
+  ]
+}
[trimmed: 71-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/calibration-result.md as of commit b6b196c146d2^]
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-superseded.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-superseded.md
new file mode 100644
index 000000000..cd9f8d389
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-superseded.md
@@ -0,0 +1,12 @@
+# Study owner30-s1 is superseded by owner30-s2
+
+Date: 2026-12-19. Numbers, opaque ids and file names only.
+
+- Superseded study: `owner30-s1` (freeze root prefix `1b8a76f599a4...`, committed in e5ab0cf85).
+- Superseding study: `owner30-s2` (freeze root prefix `45cdf3babd18...`); its `study.json` states `"supersedes": "owner30-s1"`.
+- Why: the judge calibration of `owner30-s1` ended `E-CALIBRATION-FAILED` (both judges, every probe set) through a harness defect, not a judge result. `judge.parse_reply` turned any cited `evidence_refs` entry into `unjudged` ("unknown excerpt id") although a calibration probe has no excerpts (and none of the 15 built cases has one); 42 of 56 calibration calls ended `unjudged` for that cause alone (details in `calibration-result.md`). The coordinator's Ruling (last `T17: Ruling:` line of `progress.md`) ordered the fix, a new study id with fresh probes, and this marking.
+- The fix is in code frozen by `owner30-s2` (`judge.py` and, for the probes folder, `leak.py`), so the study 1 freeze could not be kept.
+- No scored call was made in `owner30-s1`: there is no `runs/` folder and no `scores`; the 56 calls of `calibration-result.md` were calibration calls on invented probes only.
+- What stays as the record, untouched: the committed folder `.dev/decide-eval/studies/owner30-s1/` (9 files, nothing edited), the private `calibration.json` (`passed: false`), the private `calibration/J1` and `calibration/J2` folders (56 `verdict.json` files), the private `frozen/` copy, `preflight/`, `comments.json`, `study.key`, and the old `probes/` folder (14 probes), none moved, edited or deleted.
+- One marker file was added inside the private root of `owner30-s1`: `SUPERSEDED.md` (a short note; it is not read by the freeze). `eval verify --study .dev/decide-eval/studies/owner30-s1` exits 0 before and after it (the only reported environment changes are the repository head and the launcher `runner.py` digest).
+- Do not run `eval run`, `judge` or `score` on `owner30-s1`; it cannot start anyway (`calibration.json` says failed).
[trimmed: 37-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study2-freeze.md]
[trimmed: 60-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-commit-request.md]
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-fix-freeze.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-fix-freeze.log
new file mode 100644
index 000000000..ff4eb219c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-fix-freeze.log
@@ -0,0 +1,19 @@
+# t17 fix freeze log (2026-12-19)
+$ eval freeze --study .dev/decide-eval/studies/owner30-s2
+freeze rc=0
+{"study_id": "owner30-s2", "root": "45cdf3babd188ac857a513d499c1d9498b3cc319de795c8bb91606bfa2c6709a", "group_hashes": {"cases": "74df6c44d70a18bd1483825bafda45f45db9acef72badd29e7b772630e1cea54", "scorers": "91fd440d86f576a257fd7ac06bcd51be5347c8dfa340f2a8303987893672e72b"}, "arm_hashes": {"v0-t1b": "37a8c56b322058e9b6abd4f21d0d5a3c02ef37f2d6d635d10576072aa561e2b8", "v0-t3": "2253664d902a567199f6742fc24ef438bab650729434b1d76d08e218fa84eb68", "panel-wonsol": "8378c7d3d39ba3cc3071e6e8d88141b9c01f34a6a648b2abee6e4acc9a8cac21", "panel-small3": "5fd8173ca7ac661e5bd8f1df07fd279e01dfc7cb160c502aee6766b25c6fdec9", "panel-small2": "e535311858e8f97dbcf216c3e6c9e5eee147a4a9d0d2258df11857289937d2bf"}, "items": 129}
+
+$ pre_guard.py (before staging)
+pre_guard rc=0; private sources: 30; hits: 0
+
+$ git add .dev/tasks .dev/decide-eval/studies/owner30-s2   (staged: 20 files, of which 9 under the study folder)
+$ eval leak-guard --study <private root of owner30-s2>
+leak-guard: 20 staged file(s), 44 private source(s), 0 hit(s)
+leak-guard rc=0
+
+$ eval verify --study .dev/decide-eval/studies/owner30-s2
+verify ok root=45cdf3babd188ac857a513d499c1d9498b3cc319de795c8bb91606bfa2c6709a
+verify rc=0
+
+$ eval verify --study .dev/decide-eval/studies/owner30-s1 (after the SUPERSEDED.md marker in its private root)
+verify ok root=1b8a76f599a4...; verify rc=0 (environment changes reported only: repository head, launcher runner.py digest)
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-fix-test.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-fix-test.log
new file mode 100644
index 000000000..c06e5c292
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-fix-test.log
@@ -0,0 +1,13 @@
+# t17 fix tests (2026-12-19)
+## pytest tests/review -q
+tests/review/test_review_rules_text.py .....                             [ 95%]
+tests/review/test_review_safety_cmd.py ........                          [ 95%]
+tests/review/test_review_safety_route.py ..........................      [ 96%]
+tests/review/test_review_stoprule_roundtrip.py ....................      [ 97%]
+tests/review/test_review_telemetry.py ..............................     [ 99%]
+tests/review/test_review_verify_citations.py .........                   [100%]
+
+================== 1879 passed, 1 skipped in 65.86s (0:01:05) ==================
+## ruff check src/superclaude/cli/review tests/review/decide
+All checks passed!
+rc=pytest:0 ruff:0
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-leak-guard.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-leak-guard.log
new file mode 100644
index 000000000..234ed65ab
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-leak-guard.log
@@ -0,0 +1,2 @@
+leak-guard: 4 staged file(s), 30 private source(s), 0 hit(s)
+rc=0
diff --git a/src/superclaude/cli/review/decide/eval/freeze.py b/src/superclaude/cli/review/decide/eval/freeze.py
index 7e7f5e4e6..ec12240e2 100644
--- a/src/superclaude/cli/review/decide/eval/freeze.py
+++ b/src/superclaude/cli/review/decide/eval/freeze.py
@@ -352,6 +352,15 @@ def _case_root(private: Path, cfg: dict[str, Any]) -> Path:
     return private.parent / name
 
 
+def probes_folder(private: Path, cfg: dict[str, Any]) -> Path:
+    """The calibration probes folder: `<data root>/probes`, or `<data root>/<probes_dir>` when
+    study.json names its own (a study with fresh probes after a failed calibration)."""
+    name = cfg.get("probes_dir", "probes")
+    if not (isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9_-]+", name)):
+        raise FreezeError("study.json: probes_dir must be a plain folder name", "E-FREEZE-INPUT")
+    return private.parent / name
+
+
 def _template_file(pkg: Path, study: Path, ref: str) -> Path:
     if ref.startswith("@"):
         return pkg / "cli" / "review" / "data" / f"review-panel.{ref[1:]}.json"
@@ -867,10 +876,10 @@ def freeze_study(
     pkg = Path(package_root) if package_root else PACKAGE_ROOT
     repo = Path(repo_root) if repo_root else pkg.parents[1]
     homedir = Path(home) if home else Path.home()
-    probes = Path(probes_dir) if probes_dir else private.parent / "probes"
     if (study / MANIFEST).exists() or (private / FROZEN).exists():
         raise FreezeError("the study is already frozen; a change needs a new study id", "E-ALREADY-FROZEN")
     cfg = _study_cfg(study)
+    probes = Path(probes_dir) if probes_dir else probes_folder(private, cfg)
     arms = load_arms(study)
     leak.assert_private_root(_case_root(private, cfg))
     _check_v0_copies(pkg, repo)
@@ -985,12 +994,12 @@ def verify_study(
     pkg = Path(package_root) if package_root else PACKAGE_ROOT
     repo = Path(repo_root) if repo_root else pkg.parents[1]
     homedir = Path(home) if home else Path.home()
-    probes = Path(probes_dir) if probes_dir else private.parent / "probes"
     stored = _read_json(study / MANIFEST, MANIFEST)
     if not (isinstance(stored, dict) and stored.get("schema") == SCHEMA):
         raise FreezeError(f"{MANIFEST} is not a {SCHEMA} manifest", "E-FREEZE-MISMATCH")
     try:
         cfg = _study_cfg(study)
+        probes = Path(probes_dir) if probes_dir else probes_folder(private, cfg)
         arms = load_arms(study)
     except FreezeError as exc:
         raise _differs(exc) from exc
@@ -1042,7 +1051,7 @@ def _parser(name: str) -> argparse.ArgumentParser:
     )
     parser.add_argument("--study", required=True, help="the committed study folder")
     parser.add_argument("--private", help="the private root (default <data root>/<study_id>)")
-    parser.add_argument("--probes-dir", help="default <data root>/probes")
+    parser.add_argument("--probes-dir", help="default <data root>/<study.json probes_dir or probes>")
     return parser
 
 
diff --git a/src/superclaude/cli/review/decide/eval/judge.py b/src/superclaude/cli/review/decide/eval/judge.py
index 3ca6b34bd..3c95af1ba 100644
--- a/src/superclaude/cli/review/decide/eval/judge.py
+++ b/src/superclaude/cli/review/decide/eval/judge.py
@@ -181,6 +181,7 @@ def build_pair_prompts(
 def parse_reply(text: str, excerpt_ids: Collection[str]) -> dict[str, Any]:
     """Parse one judge reply. A reply that is not one JSON object of the frozen shape, or
     that cites an excerpt id outside `excerpt_ids`, gives `{"better": "unjudged", "cause": ...}`.
+    When `excerpt_ids` is empty the cited references are ignored and `evidence_refs` is `[]`.
 
     Nothing is repaired. The word limits of the prompt are not enforced here: a clear
     verdict is not thrown away over a long reason.
@@ -197,6 +198,10 @@ def parse_reply(text: str, excerpt_ids: Collection[str]) -> dict[str, Any]:
     for key in ("decisive_factor", "reason"):
         if not isinstance(obj.get(key), str):
             return {"better": UNJUDGED, "cause": f"{key} is missing or not a string"}
+    if not excerpt_ids:
+        # No excerpts exist to cite (every built case and every calibration probe): whatever
+        # the judge put in evidence_refs is dropped, never an error. The verdict stays required.
+        refs = []
     if not (isinstance(refs, list) and all(isinstance(r, str) for r in refs)):
         return {"better": UNJUDGED, "cause": "evidence_refs is not a list of strings"}
     unknown = [r for r in refs if r not in excerpt_ids]
diff --git a/src/superclaude/cli/review/decide/eval/leak.py b/src/superclaude/cli/review/decide/eval/leak.py
index fb7847631..3ae532eb5 100644
--- a/src/superclaude/cli/review/decide/eval/leak.py
+++ b/src/superclaude/cli/review/decide/eval/leak.py
@@ -501,8 +501,10 @@ def guard_staged(study: Path, repo: Path) -> tuple[list[str], int, int]:
     top = _git(repo, "rev-parse", "--show-toplevel").strip()
     root = os.path.realpath(study)
     base = Path(root).parent
-    dev, probes = base / "dev", base / "probes"
-    roots = [root, os.path.realpath(dev), os.path.realpath(probes)]
+    dev = base / "dev"
+    # `probes/` and any `probes-<study>/` folder a study names with `probes_dir`
+    probe_dirs = [p for p in sorted(base.glob("probes*")) if p.is_dir()]
+    roots = [root, os.path.realpath(dev), *(os.path.realpath(p) for p in probe_dirs)]
     for rel in names:  # where the file IS, never what the diff says
         where = os.path.realpath(os.path.join(top, rel))
         if any(where == r or where.startswith(r + os.sep) for r in roots):
@@ -510,8 +512,9 @@ def guard_staged(study: Path, repo: Path) -> tuple[list[str], int, int]:
     private = _private_sources(study, "")
     if os.path.realpath(dev) != root:
         private.update(_private_sources(dev, "dev/"))
-    for p in sorted(probes.glob("**/*.json")):
-        private[f"probe probes/{p.relative_to(probes)}"] = _file_grams(p)
+    for folder in probe_dirs:
+        for p in sorted(folder.glob("**/*.json")):
+            private[f"probe {folder.name}/{p.relative_to(folder)}"] = _file_grams(p)
     private = {label: g for label, g in private.items() if g}
     if not private:
         raise cases.CaseError(
diff --git a/src/superclaude/cli/review/decide/eval/probes.py b/src/superclaude/cli/review/decide/eval/probes.py
index a4776dc9e..7deb67569 100644
--- a/src/superclaude/cli/review/decide/eval/probes.py
+++ b/src/superclaude/cli/review/decide/eval/probes.py
@@ -236,19 +236,23 @@ def build_probes_main(args: list[str]) -> None:
     )
     parser.add_argument("--spec", required=True)
     parser.add_argument("--data-root")
+    parser.add_argument("--folder", default="probes", help="folder name under the data root")
     ns = parser.parse_args(args)
+    if not re.fullmatch(r"[A-Za-z0-9_-]+", ns.folder):
+        print("E-SPEC: --folder must be a plain folder name", file=sys.stderr)
+        sys.exit(2)
     base = Path(ns.data_root) if ns.data_root else cases.data_root()
     try:
         spec = cases.loads_strict(Path(ns.spec).read_text(encoding="utf-8"))
         if not (isinstance(spec, dict) and isinstance(spec.get("items"), list)):
             print("E-SPEC: spec must be an object with an items list", file=sys.stderr)
             sys.exit(2)
-        written = write_probes(build_probe_set(spec["items"]), base / "probes")
+        written = write_probes(build_probe_set(spec["items"]), base / ns.folder)
     except OSError as exc:
         print(f"E-SPEC: {exc}", file=sys.stderr)
         sys.exit(2)
     except CaseError as exc:
         print(f"{exc.code}: {exc}", file=sys.stderr)
         sys.exit(1)
-    print(json.dumps({"probes": len(written), "folder": str(base / "probes")}))
+    print(json.dumps({"probes": len(written), "folder": str(base / ns.folder)}))
     sys.exit(0)
diff --git a/src/superclaude/cli/review/decide/eval/runner.py b/src/superclaude/cli/review/decide/eval/runner.py
index fb3689b2d..d5615a7b5 100644
--- a/src/superclaude/cli/review/decide/eval/runner.py
+++ b/src/superclaude/cli/review/decide/eval/runner.py
@@ -112,7 +112,9 @@ def _parser(name: str, *, launches: bool = True) -> argparse.ArgumentParser:
     parser.add_argument(
         "--private", help="the private root (default <data root>/<study_id>)"
     )
-    parser.add_argument("--probes-dir", help="default <data root>/probes")
+    parser.add_argument(
+        "--probes-dir", help="default <data root>/<study.json probes_dir or probes>"
+    )
     parser.add_argument("--require-committed", action="store_true")
     if launches:
         parser.add_argument(
@@ -852,7 +854,7 @@ def calibrate_main(args: list[str]) -> None:
     deps = make_deps()
     study = open_study(ns, deps)
     judges = _judges(study)
-    folder = study.probes_dir or study.private.parent / "probes"
+    folder = study.probes_dir or freeze.probes_folder(study.private, study.cfg)
     try:
         probe_list = rj.load_probes(folder)
     except cases.CaseError as exc:
diff --git a/tests/review/decide/eval/test_freeze.py b/tests/review/decide/eval/test_freeze.py
index 7c119be87..019e89a59 100644
--- a/tests/review/decide/eval/test_freeze.py
+++ b/tests/review/decide/eval/test_freeze.py
@@ -1046,6 +1046,31 @@ def test_the_cli_verify_exits_1_with_a_mismatch_for_a_deleted_leak_audit(tmp_pat
     assert "missing leak-audit.json [cases]" in bad.output and "E-NO-LEAK-AUDIT" not in bad.output
 
 
+def test_a_study_can_name_its_own_probes_folder(tmp_path, proc):
+    env = make_env(tmp_path)
+    own = env.probes.parent / "probes-own"
+    env.probes.rename(own)
+    cfg = json.loads((env.study / "study.json").read_text())
+    (env.study / "study.json").write_text(json.dumps({**cfg, "probes_dir": "probes-own"}))
+    kw = dict(package_root=env.pkg, repo_root=env.repo, home=env.home)
+    manifest = freeze.freeze_study(env.study, env.private, now=NOW, **kw)
+    assert "probes/p01.json" in {i["path_or_opaque_id"] for i in manifest["items"]}
+    assert freeze.verify_study(env.study, env.private, **kw)["root"] == manifest["root"]
+    (own / "p01.json").write_text(json.dumps({"probe_id": "p01", "label": "o2"}))
+    with pytest.raises(freeze.FreezeError) as exc:
+        freeze.verify_study(env.study, env.private, **kw)
+    assert code_of(exc) == "E-FREEZE-MISMATCH" and "changed probes/p01.json [scorers]" in str(exc.value)
+
+
+def test_the_default_probes_folder_and_a_bad_probes_dir(tmp_path):
+    private = tmp_path / "data" / "s1"
+    assert freeze.probes_folder(private, {}) == tmp_path / "data" / "probes"
+    assert freeze.probes_folder(private, {"probes_dir": "probes-x"}) == tmp_path / "data" / "probes-x"
+    for bad in ("../x", "a/b", "", 3):
+        with pytest.raises(freeze.FreezeError):
+            freeze.probes_folder(private, {"probes_dir": bad})
+
+
 # ---------------------------------------------------------------- layer and registry
 
 
diff --git a/tests/review/decide/eval/test_judge.py b/tests/review/decide/eval/test_judge.py
index 3cb7791b7..e7718088d 100644
--- a/tests/review/decide/eval/test_judge.py
+++ b/tests/review/decide/eval/test_judge.py
@@ -301,6 +301,41 @@ def test_unknown_excerpt_id_is_unjudged():
     assert "x99" in out["cause"]
 
 
+@pytest.mark.parametrize("refs", [["x01", "x99"], ["a", "b"], "x01", [1], None, {"x01": 1}])
+def test_with_no_excerpts_any_cited_reference_is_dropped_not_an_error(refs):
+    for ids in ([], set(), ()):
+        out = judge.parse_reply(reply(evidence_refs=refs), ids)
+        assert out["better"] == "1" and out["evidence_refs"] == []
+        assert out["decisive_factor"] == "fits the memory limit" and out["reason"] == "ok"
+
+
+def test_with_no_excerpts_a_missing_evidence_refs_field_is_accepted():
+    text = json.dumps({"better": "equal", "decisive_factor": "a", "reason": "b"})
+    out = judge.parse_reply(text, [])
+    assert out == {"better": "equal", "decisive_factor": "a", "reason": "b", "evidence_refs": []}
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "not json",
+        reply(better="3"),
+        reply(better=None),
+        reply(decisive_factor=None),
+        reply(reason=7),
+        json.dumps({"better": "1", "reason": "b", "evidence_refs": ["x01"]}),
+        '{"better":"1","better":"2","decisive_factor":"a","reason":"b","evidence_refs":["x01"]}',
+    ],
+)
+def test_with_no_excerpts_the_verdict_fields_are_still_required(text):
+    assert judge.parse_reply(text, [])["better"] == judge.UNJUDGED
+
+
+def test_with_excerpts_a_reference_outside_them_stays_unjudged():
+    assert judge.parse_reply(reply(evidence_refs=["x99"]), {"x01"})["better"] == judge.UNJUDGED
+    assert judge.parse_reply(reply(evidence_refs=["x01"]), {"x01"})["evidence_refs"] == ["x01"]
+
+
 @pytest.mark.parametrize(
     "text",
     [
diff --git a/tests/review/decide/eval/test_leak.py b/tests/review/decide/eval/test_leak.py
index 9d9fb9834..8c37bb693 100644
--- a/tests/review/decide/eval/test_leak.py
+++ b/tests/review/decide/eval/test_leak.py
@@ -646,6 +646,20 @@ def test_guard_blocks_a_staged_probe_text_sentence(study, repo, capsys):
     assert "rollout" not in out + err
 
 
+def test_guard_also_scans_a_study_own_probes_folder(study, repo, capsys):
+    write_bundle(study)
+    own = study.parent / "probes-own"
+    own.mkdir()
+    (own / "p01.json").write_text(
+        json.dumps({"probe_id": "p01", "question": "Q?", "options": [{"id": "o1", "text": "A"}], "context": PROBE_SENTENCE}),
+        encoding="utf-8",
+    )
+    (repo / "notes.md").write_text(f"Pasted by mistake: {PROBE_SENTENCE}\n", encoding="utf-8")
+    git(repo, "add", "notes.md")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 1 and "E-PRIVATE-STAGED" in err and "probe probes-own/p01.json" in out
+
+
 def test_guard_blocks_a_staged_dev_excerpt_and_dev_key_quote(study, repo, capsys):
     write_bundle(study)
     dev = study.parent / "dev"
diff --git a/tests/review/decide/eval/test_probes.py b/tests/review/decide/eval/test_probes.py
index 2bf45c1e4..0cc0528df 100644
--- a/tests/review/decide/eval/test_probes.py
+++ b/tests/review/decide/eval/test_probes.py
@@ -337,6 +337,21 @@ def test_build_probes_main_writes_14_files_and_exits_0(tmp_path, source, capsys)
     assert json.loads(capsys.readouterr().out)["probes"] == 14
 
 
+def test_build_probes_main_writes_into_a_named_folder(tmp_path, source, capsys):
+    spec = tmp_path / "spec.json"
+    spec.write_text(json.dumps({"items": make_items_no_real(source)}), encoding="utf-8")
+    base = ["--spec", str(spec), "--data-root", str(tmp_path / "data")]
+    with pytest.raises(SystemExit) as exit_info:
+        probes.build_probes_main([*base, "--folder", "probes-s2"])
+    assert exit_info.value.code == 0
+    assert len(list((tmp_path / "data" / "probes-s2").glob("p*.json"))) == 14
+    assert not (tmp_path / "data" / "probes").exists()
+    assert json.loads(capsys.readouterr().out)["probes"] == 14
+    with pytest.raises(SystemExit) as bad:
+        probes.build_probes_main([*base, "--folder", "../x"])
+    assert bad.value.code == 2
+
+
 def test_probe_builder_reads_cases_only_through_the_public_loader():
     import ast
     import inspect
diff --git a/tests/review/decide/eval/test_runner_judge.py b/tests/review/decide/eval/test_runner_judge.py
index 7b7e19715..c15c19b07 100644
--- a/tests/review/decide/eval/test_runner_judge.py
+++ b/tests/review/decide/eval/test_runner_judge.py
@@ -372,6 +372,30 @@ def test_calibration_runs_each_judge_in_both_orders_and_lets_a_scored_run_start(
     assert any(c.kind == "arm" for c in env.fakes.calls)
 
 
+def test_a_calibration_reply_that_cites_a_reference_is_still_judged(env, tmp_path):
+    """Probes have no excerpts: a cited reference is dropped and the verdict counts."""
+    probe_list = calibration_study(env, tmp_path, no_real=True)
+    right = fk.probe_judge(probe_list)
+
+    def cites(call):
+        reply = right(call)
+        obj = json.loads(reply.text)
+        obj["evidence_refs"] = ["x01"]
+        return fk.Reply(json.dumps(obj))
+
+    env.fakes.script = cites
+    assert calibrate(env, tmp_path) == 0
+    result = json.loads((env.root / "calibration.json").read_text())
+    assert result["passed"] is True
+    for judge_id in ("J1", "J2"):
+        for probe in probe_list:
+            for order in (1, 2):
+                path = env.root / "calibration" / judge_id / f"{probe['probe_id']}-{order}" / "verdict.json"
+                done = json.loads(path.read_text())
+                assert done["verdict"] != "unjudged" and done["evidence_refs"] == []
+                assert done["cause"] is None
+
+
 def test_a_judge_that_fails_calibration_stops_the_study(env, tmp_path, capsys):
     calibration_study(env, tmp_path, wrong=True)
     assert calibrate(env, tmp_path) == 1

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
