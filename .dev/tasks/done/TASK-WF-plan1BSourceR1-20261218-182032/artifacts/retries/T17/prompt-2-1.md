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
Diff against the start snapshot: diff --git a/.dev/decide-eval/studies/owner30-s2/analysis-plan.md b/.dev/decide-eval/studies/owner30-s2/analysis-plan.md
new file mode 100644
index 000000000..25e34325a
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s2/analysis-plan.md
@@ -0,0 +1,49 @@
+# Analysis plan of study owner30-s2 (pre-registered, frozen before any scored call)
+
+Study owner30-s2: 15 cases (`c01` to `c15`; `c16` was dropped by the case audit), 5 arms, 3 repeats, 2 judges.
+Opaque ids and numbers only.
+It supersedes `owner30-s1`, whose judge calibration ended `E-CALIBRATION-FAILED` through a harness defect (a cited
+excerpt reference was refused although a case has no excerpts); no scored call was made in `owner30-s1`. Cases, arms,
+judges, repeats, thresholds and the judge-call bound are the same; the calibration probes are fresh.
+
+## Pre-registered comparisons (FR-A-079)
+
+Arm labels in reports: A0 `v0-t1b`, A1 `v0-t3`, A2 `panel-wonsol`, A3 `panel-small3`, A4 `panel-small2`.
+
+- Primary: A3 against A0.
+- Secondary: A4 against A0.
+- Secondary (Tier 2 stand-in, FR-A-045): A3 against A1 and A4 against A1.
+- Panel-versus-model reading: A1 against A0, read beside A3 against A0.
+- A2 is reported without an offload outcome (FR-A-047).
+- Every other comparison is exploratory, unadjusted for multiple comparisons, and labelled so.
+
+## Thresholds
+
+- bootstrap_seed: 917
+- bootstrap_n: 10000
+- comparable_fraction: 0.9
+- unresolved_max: 0.10
+- equal_share_max: 0.5
+- min_valid_repeats: 2
+- min_comparable_pairs: 2
+- per_repeat_min_differing: 10
+- stability_range_flag: 0.20
+- minimum discordant cases for a split (k+ plus k-): 6
+- wide_margin_bad_ratio: 0.75
+- wide_margin_consistency: "no lower"
+
+A configuration outperforms by a wide margin only if its count of bad decisions (the sum over its valid
+cases of each case's failure share, that is the share of that case's calls with a known outcome that are
+rated worse or failed, equal to n_valid times (1 minus Q), FR-A-071) is at most 0.75 times that of the best
+non-Opus configuration on the same cases, and its all-repeats-agree share (FR-A-056) is no lower than that
+of that same best non-Opus configuration. Read by the later Opus deep-panel study of Track B; not computed
+in study 1.
+
+## Judge-call bound
+
+- judge_call_bound: 152 (4 times the sum over the 15 cases of C(m_c, 2); m_c is the option count of case
+  c: 5 cases with 2 options, 9 cases with 3 options and 1 case with 4 options, so the sum is 5 + 27 + 6 = 38)
+
+## Acceptable-loss margin
+
+None stated. The owner stated no acceptable-loss margin in chat before this freeze (FR-A-075).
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
diff --git a/.dev/decide-eval/studies/owner30-s2/freeze.json b/.dev/decide-eval/studies/owner30-s2/freeze.json
new file mode 100644
index 000000000..7460ff91f
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s2/freeze.json
@@ -0,0 +1,830 @@
+{
+  "schema": "decide-eval-freeze/2",
+  "study_id": "owner30-s2",
+  "frozen_at": "2026-12-19T20:41:58Z",
+  "items": [
+    {
+      "path_or_opaque_id": "arms.json#panel-small2",
+      "group": "arm:panel-small2",
+      "digest": "ed84736263cf7ef8c00a7288513cb0ccb2fe70e84657bfc3de85855714dfcb75",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/chair-prompt.md",
+      "group": "arm:panel-small2",
+      "digest": "b9bc49cd01626be587b669d49676d4af9bc4a943b71e397fdabf17b28982ea32",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/templates/panel-small2.json",
+      "group": "arm:panel-small2",
+      "digest": "a36f0032e9ea0ff531c00968dbd7eee15703e8fd928e3ca891721d85eefe7d00",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/v0-prompt.md",
+      "group": "arm:panel-small2",
+      "digest": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "resolved/panel-small2.json",
+      "group": "arm:panel-small2",
+      "digest": "04cb40ad2c75427151384aa52856003d6c32ed84e00cb35f711f4f5495da3101",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#repeats",
+      "group": "arm:panel-small2",
+      "digest": "4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "arms.json#panel-small3",
+      "group": "arm:panel-small3",
+      "digest": "cd978de078bb32311b0d633ecb5294b54c3a8dc002a159c7e608decffbd07ab1",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/chair-prompt.md",
+      "group": "arm:panel-small3",
+      "digest": "b9bc49cd01626be587b669d49676d4af9bc4a943b71e397fdabf17b28982ea32",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/templates/panel-small3.json",
+      "group": "arm:panel-small3",
+      "digest": "27649d36c4844690585c0307a90dd85c97818c6b40ed056fcd02b2364efe3e69",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/v0-prompt.md",
+      "group": "arm:panel-small3",
+      "digest": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "resolved/panel-small3.json",
+      "group": "arm:panel-small3",
+      "digest": "707c2f09588daf757dd9048de3914ee2d25ae8f3b1d60eaf248a50dfa19a0509",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#repeats",
+      "group": "arm:panel-small3",
+      "digest": "4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "arms.json#panel-wonsol",
+      "group": "arm:panel-wonsol",
+      "digest": "9be7191a4a23a9b43c496882c2134a11681f12d9785f1801e429eacc93ff1ad6",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/chair-prompt.md",
+      "group": "arm:panel-wonsol",
+      "digest": "b9bc49cd01626be587b669d49676d4af9bc4a943b71e397fdabf17b28982ea32",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/templates/panel-wonsol.json",
+      "group": "arm:panel-wonsol",
+      "digest": "aec72708c99bd788eb09a63efa22b5e785213b90da9c216756fd0c349c2f029c",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/v0-prompt.md",
+      "group": "arm:panel-wonsol",
+      "digest": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "resolved/panel-wonsol.json",
+      "group": "arm:panel-wonsol",
+      "digest": "cd3f8ced125edbe49f3abab26561591cc51f6ddf45ecc8f663cd25a92cce9aa1",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#repeats",
+      "group": "arm:panel-wonsol",
+      "digest": "4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "arms.json#v0-t1b",
+      "group": "arm:v0-t1b",
+      "digest": "b0e56bd12269ba820f1673c1104b11f7682a9294b9f00f5287cadc0aca039200",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/templates/v0-t1b.json",
+      "group": "arm:v0-t1b",
+      "digest": "7caeed20e982075f6055680aebe696c7c6f0a37e69035fc9362d2917ee9e821f",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/v0-prompt.md",
+      "group": "arm:v0-t1b",
+      "digest": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "resolved/v0-t1b.json",
+      "group": "arm:v0-t1b",
+      "digest": "b6aa269db4113d22c13a342d32a5dcc5f6fe841a9dc68b73659e8d1b6666f7fe",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#repeats",
+      "group": "arm:v0-t1b",
+      "digest": "4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "arms.json#v0-t3",
+      "group": "arm:v0-t3",
+      "digest": "419f10a3ac0f0778d7824bba4e4b7af45cf58991e6a1488f3f4e27ee5c347484",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/templates/v0-t3.json",
+      "group": "arm:v0-t3",
+      "digest": "7f3d80aacc2d122de9f16837875dcafe6977b6a81b13bb9a9b5cb8d3822bf450",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/v0-prompt.md",
+      "group": "arm:v0-t3",
+      "digest": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "resolved/v0-t3.json",
+      "group": "arm:v0-t3",
+      "digest": "27e0a4dbcd865aec91e701808dba19cf71990efcb76a7a4fcc0d33cce72b6221",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#repeats",
+      "group": "arm:v0-t3",
+      "digest": "4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "case_order",
+      "group": "cases",
+      "digest": "224ba93207ce8968748695a824390b768e001e417a0933604885b1554e8652af",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c01.public.json",
+      "group": "cases",
+      "digest": "b86b4f37078f0a4e898adc928e18d703c8a8361f23ddabc4d909bed42b1ba72a",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c02.public.json",
+      "group": "cases",
+      "digest": "b60b9c4eab051da4a7f550b1b2eed23d40ad0c9a7cac3d2eac60bce02e08e718",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c03.public.json",
+      "group": "cases",
+      "digest": "86916f4b171fbfc2824e2a12bd4a4e2858d6d7b93723f59e349fda6976b4579d",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c04.public.json",
+      "group": "cases",
+      "digest": "ce41e8882f6326f056d8c6a0e5d98ad8836ec6001dfa7d408ba60d3cd7ecbf74",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c05.public.json",
+      "group": "cases",
+      "digest": "a03294e8adf0dbab66be90a211d5da4f1322078656f4d3655e74a467a97e118f",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c06.public.json",
+      "group": "cases",
+      "digest": "9a86a0f31a2c54673cc7bf0a22fec55c35d978dfbc327f7f7b8d78a5e46f87c3",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c07.public.json",
+      "group": "cases",
+      "digest": "e33340eb54a0a5fbba1c4133b9a0fb762333a670f9fc1c8c776e6179db0df703",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c08.public.json",
+      "group": "cases",
+      "digest": "ae5e1a4af84a4919e434b97787464f50c832afcd0867a8408f72673a24033da8",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c09.public.json",
+      "group": "cases",
+      "digest": "1b93671b2802e5c2d7cfc1a2014be71955b74d881196214731190bf20729c0fa",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c10.public.json",
+      "group": "cases",
+      "digest": "e556d3c9745a0d6206d6853d1a3b2b20aaa203874f62b373392c1dcf52d5df7e",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c11.public.json",
+      "group": "cases",
+      "digest": "36c9155793a59c96a07755ff080d38d73d23d4b34879c237cbde2e8b0cb5bfef",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c12.public.json",
+      "group": "cases",
+      "digest": "f419a1c99ebdaca1a1c571a1648ef370de1e082486c5270821a5d9c755f3844e",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c13.public.json",
+      "group": "cases",
+      "digest": "42b4e01f78262ef53e15bae33a614e937fedffa11f3702e2fb67d5bdc0b36743",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c14.public.json",
+      "group": "cases",
+      "digest": "a47ca6802856a103ec4b76aef3514a080f884be135aa8e5a61ab672e3e66d4eb",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c15.public.json",
+      "group": "cases",
+      "digest": "3700f712c66d501987b5a8391f0fd79a9c7e18294f97034710b6c3517f7a8aea",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "counts",
+      "group": "cases",
+      "digest": "df58a313ab6b908ad878541d37addbc087eb420afff2a36f3ae70eb40901bb92",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c01.build.json",
+      "group": "cases",
+      "digest": "3947b7d0bc066d3431c1fe85364d7ba3801494847348d911ace517d301a3a725",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c01.key.json",
+      "group": "cases",
+      "digest": "5d7e098ff0b71f2736b152609d52b4b5d7bcc41c3924e4e3f816061ee2173ffc",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c02.build.json",
+      "group": "cases",
+      "digest": "f599eb045086d6a6dbc3f1055b77c127a51135b94efd938052a74f50993f5c8c",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c02.key.json",
+      "group": "cases",
+      "digest": "f6e280a68bed961d1c19a3447dfaa21f70bc9a8912dbdd8b5c76abc8b47dfd84",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c03.build.json",
+      "group": "cases",
+      "digest": "dcd06bdad6bf0b1e5cf2d3b6c1d5f2a6112315e4ab0ec7458b7744848f268ca4",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c03.key.json",
+      "group": "cases",
+      "digest": "06fb2274569f787b300d7afe92fd7ea0afa8165811571e2f328ce81e374f3e04",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c04.build.json",
+      "group": "cases",
+      "digest": "804776e878dbd2227a78a006c9164a357d385f3edcecbe17014d4e9d00c9010e",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c04.key.json",
+      "group": "cases",
+      "digest": "934ba1ed77ee59d23fd7a880d4e4c5f23d1399a2404781c18fe1c9e7dabc1726",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c05.build.json",
+      "group": "cases",
+      "digest": "f15e9585e7ad89f7a0a355bcf48068303aa9ddea2d7fd13445c7c54e28c3f664",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c05.key.json",
+      "group": "cases",
+      "digest": "bf448c0110117e6a2db17e90476c879a7f56c651466d1ae901f719741eb36edb",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c06.build.json",
+      "group": "cases",
+      "digest": "d718abeee137141edd88166420907c36e4bd1063aafc24b7a901e07c446bc827",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c06.key.json",
+      "group": "cases",
+      "digest": "3d172ce8f9b5abecbbb35b2917588ecb4d0b8af2ac06e7b1aea046a79bc23617",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c07.build.json",
+      "group": "cases",
+      "digest": "649da441b118a4ee5b41d0ff04a2d4e5dc13c7c31c379abcf3461dffd699fc0d",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c07.key.json",
+      "group": "cases",
+      "digest": "87295a8df5770329ab1a5a10e906dcff5910db94c6388923cd3f309156a18f0a",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c08.build.json",
+      "group": "cases",
+      "digest": "4a573c1db4923e380f6025780c127fcf6e53cc2d9fb79866138e75cbe1c5ad9e",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c08.key.json",
+      "group": "cases",
+      "digest": "7a610119114e35f5f4ad8a1d499dfc3b5c1f306da59d757548c5cf0a730863f5",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c09.build.json",
+      "group": "cases",
+      "digest": "7470d95bd212f58815b178c067aecbcbbddc70d8967ac354990954a97cebfa06",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c09.key.json",
+      "group": "cases",
+      "digest": "e810470fd246e50db0ded2d023acf34c411e89cae2345afef8b6d3d565323150",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c10.build.json",
+      "group": "cases",
+      "digest": "0b29a395d7a0c8e4e55bdb34b6ef08ff9f4a3cd3a5b30dddff2b8d03da6dc7a6",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c10.key.json",
+      "group": "cases",
+      "digest": "d864b7298983ec1a5b2d47746e0a6806dc0e83325b92416f070d85ac3d0020a9",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c11.build.json",
+      "group": "cases",
+      "digest": "77d0b5aedd4e2c1ad49a90a48feb6b5a1fcdd40dc347f9ed6769135fcb3e3ac4",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c11.key.json",
+      "group": "cases",
+      "digest": "35ac8100c6fbce27e0df18dbb5ec3d59036f588db39c5b4c706c53bc82b03c14",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c12.build.json",
+      "group": "cases",
+      "digest": "c67f22568e0b1a6c5f99feb68fb16e80e008577c7dcc3376e381b16f35d09b8c",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c12.key.json",
+      "group": "cases",
+      "digest": "cb13db03432ab318c127bf8d05ac0dfec4868e71153953aac8a6e87a0a84a2ab",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c13.build.json",
+      "group": "cases",
+      "digest": "29c979b1c2e43d870b348f4c748b283024ae276eb57c31671b506c77a77f0fb7",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c13.key.json",
+      "group": "cases",
+      "digest": "f0262e1086e0af549967ce044bcb083911b15001999352e36d08f87053d48d0e",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c14.build.json",
+      "group": "cases",
+      "digest": "7aa350a740fd510e8ba6bcf21138cd75ffa3391ebadd8370eb8abad759c0a67b",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c14.key.json",
+      "group": "cases",
+      "digest": "90f3780f944823fad209084af5af68b657cd59ec952ae03b74a9755cb046e4ea",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c15.build.json",
+      "group": "cases",
+      "digest": "cd0ec922e85a9c497baf2c17ad2f8e2a0564e151735e82da929bd79ea20af8db",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c15.key.json",
+      "group": "cases",
+      "digest": "21f3f2cfe95a3f931630d088ea97946fc3c0bfc6b5fe58175c0f6a5bae77b6b8",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "leak-audit.json",
+      "group": "cases",
+      "digest": "555c50156f05cb2b7e304534224b6d2c0583498c102f31b36bafbf2e4557545a",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c01.json",
+      "group": "cases",
+      "digest": "d25359943e28db0088e931069ca6b7809e267619cb7d63c4f1e8570636b15b7f",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c02.json",
+      "group": "cases",
+      "digest": "728d6b2a5d93db0e1fdb9734c5ea0ebe5d829f29a7723046a18ba8388027162b",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c03.json",
+      "group": "cases",
+      "digest": "67c0113ee312ef6cc05c300d55c2e0e52d2c03a398c5c0d46aac536ac64f0efc",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c04.json",
+      "group": "cases",
+      "digest": "56dd611513623c170b669265b5b4c014e669ea8b8555bd9614a3186ddf7fdf97",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c05.json",
+      "group": "cases",
+      "digest": "a8d7426ed4f2ffb39aa9f5d338f7e5881066338b273654a2e4b2a2c3101fab31",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c06.json",
+      "group": "cases",
+      "digest": "152e7a4aaf3937545ae49a18865bc42faaa4f870d690241d9868f4d30bc918a2",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c07.json",
+      "group": "cases",
+      "digest": "445fab873e07989d43c0b21e7a495066a64306b56e179a865b315a564f44c111",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c08.json",
+      "group": "cases",
+      "digest": "65308d9fb5862a90900c5b409420e903a292bc122fa688b1291f1cfdf600bbaf",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c09.json",
+      "group": "cases",
+      "digest": "8042e7204de33e3b65b45a01367eba31f2e9e239919241b2aa419945bf701acb",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c10.json",
+      "group": "cases",
+      "digest": "3a71ca2af8353e301b2d0c183ee77f96794ab83ffd2571b9f277239a15b6b4e9",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c11.json",
+      "group": "cases",
+      "digest": "43b0f74cd33e375b8f58f079c50e45d4b336a90d98d87384cc894ada2bfe4070",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c12.json",
+      "group": "cases",
+      "digest": "111e11a6641f3a2b950b04f01c3a2d946ca033ee1c3f05c41bdf086c0f91f4d2",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c13.json",
+      "group": "cases",
+      "digest": "99680069b86bff96fa47527c2e4089cd46cc7a9fae3f4a4c5d2ba0b12fbfdf2c",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c14.json",
+      "group": "cases",
+      "digest": "b420a0265f319fa6291299e5d5cf13f0f265518872e541ecc7f8a93c0f3726d7",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c15.json",
+      "group": "cases",
+      "digest": "c7176ce065508f2c5b99b41f48292cb00ab1ee57fdcc2627f3f625aa20ed71ac",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#n",
+      "group": "cases",
+      "digest": "e629fa6598d732768f7c726b4b621285f9c3b85303900aa912017db7617d8bdb",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/frozen_entry.py",
+      "group": "scorers",
+      "digest": "6dfedecaf85a3046c108fffac6c726a2ae93e11ec1d8393d805d11606317f6db",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/__init__.py",
+      "group": "scorers",
+      "digest": "f59da74775a4606157e149f611cf494bd12208ff17e6fee8180da172e6f1d072",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/__init__.py",
+      "group": "scorers",
+      "digest": "f59da74775a4606157e149f611cf494bd12208ff17e6fee8180da172e6f1d072",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/__init__.py",
+      "group": "scorers",
+      "digest": "f59da74775a4606157e149f611cf494bd12208ff17e6fee8180da172e6f1d072",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/__init__.py",
+      "group": "scorers",
+      "digest": "f59da74775a4606157e149f611cf494bd12208ff17e6fee8180da172e6f1d072",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/contract.py",
+      "group": "scorers",
+      "digest": "76bb45982401b71d5cb37e4205389b746e3686fc451307bd8b5344c01ddd682a",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/__init__.py",
+      "group": "scorers",
+      "digest": "f59da74775a4606157e149f611cf494bd12208ff17e6fee8180da172e6f1d072",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/_proc.py",
+      "group": "scorers",
+      "digest": "bb602c25bb534777d6f7dc477c4b1e017059be3680a52b39f90545373235e0b3",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/calls.py",
+      "group": "scorers",
+      "digest": "9d0f21ba07ec04677a81b8e90cc60bb84c0d3fd74a19d641a160e52aac62af4f",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/cases.py",
+      "group": "scorers",
+      "digest": "0055842994d97b2647715b39e1448156194a59e848247e7bf1663b4e82f4d5fc",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/judge-prompt.md",
+      "group": "scorers",
+      "digest": "34dfb839851e94db05cabcdc68cea30a48ecdd0b33aff8f3641fc040efd0b5ec",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/leak-audit-prompt.md",
+      "group": "scorers",
+      "digest": "cdda885a0507bd7a266506e99f43087a860f5ed2596653dd4f51f60035078ece",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/limits-text-n15.md",
+      "group": "scorers",
+      "digest": "9817936c371ce30b43f6b4595b5551d4a46fd9ae87c145f35ae5d2a394658594",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/limits-text-n16.md",
+      "group": "scorers",
+      "digest": "2cdc903199a38f952a5b1d8ed8573b73ad95c9a5c7637722d74c135db5dafe46",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/limits-text.md",
+      "group": "scorers",
+      "digest": "b1afad7516d4a6c4e4335d59f44acc936e56b581054bda5aff2a0594d0ef4c7d",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/harvest.py",
+      "group": "scorers",
+      "digest": "f0c7cf9645e0a1d36fe3a76af9e9336762cee18dd3fe18040571f8534f04b359",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/judge.py",
+      "group": "scorers",
+      "digest": "5e0c10b292d2e14726b95d0e4ff64fc5df7d1701b1d86825b8ec2efe901bb541",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/leak.py",
+      "group": "scorers",
+      "digest": "64e47de35ef6c33b21a68c0c1badfce678bdf006d0791eeaa4c5467739862d05",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/score.py",
+      "group": "scorers",
+      "digest": "c498c7c24447830d01caa8f519878ffe81c96ff2a60916263863b525cd374ece",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/stats.py",
+      "group": "scorers",
+      "digest": "169ac0fd47dee251c34a4bf9be974d132923016208c4e83e13d19e476a0ceb8b",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "probes/p01.json",
+      "group": "scorers",
+      "digest": "aaefef31f7499e2b4d055a301a7a7d24b76c02f37bbe1bc0b3816ce2663b8053",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p02.json",
+      "group": "scorers",
+      "digest": "cc1df8fbb8fbca548ee1ea9bc48492adfc0a0b897b88abeafceba25d3f9b8da1",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p03.json",
+      "group": "scorers",
+      "digest": "1b2184ba8fdc8a4a21dc50e4e5b42ab03f1692e03ddffd413f2620c2f85c7e58",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p04.json",
+      "group": "scorers",
+      "digest": "a56a953a0ebdbfe54638a155f099f41fd65b31f9c3345573a27a88d108b94946",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p05.json",
+      "group": "scorers",
+      "digest": "67b1fa6c47d8a8c644d5ab7a65634fe8c2e8843d7156859617971c7ad274db62",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p06.json",
+      "group": "scorers",
+      "digest": "6d4aa2a34451dc6a7fb0d5b056b77ad5e7835fa8896ef49a6b256ac004308e8d",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p07.json",
+      "group": "scorers",
+      "digest": "5db2722ab61fad14e440e01ae9347661b68e956ddf0e50b48bde0b01bd1d6e3e",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p08.json",
+      "group": "scorers",
+      "digest": "edf8d564132a938c4a00a0fa62c651aba0ee8bc77f62a1a2141470bad6986da7",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p09.json",
+      "group": "scorers",
+      "digest": "7e7afebe1511dcecf5833f340a9a436329b2695db4139bf57b7db4ce99ef045e",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p10.json",
+      "group": "scorers",
+      "digest": "c38f6ab118d52d45846ebadf793c19f85a007aea43f30cc21201fc09d0522f3a",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p11.json",
+      "group": "scorers",
+      "digest": "1e0aa67841e4bb9161769ddd58efa7a3281dc29631fe31cda3e6b8f5a39bd7d7",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p12.json",
+      "group": "scorers",
+      "digest": "d7f71604b456a9c15835a0049c713708e0a6158a8e40770acbf4c21a4b36c57c",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p13.json",
+      "group": "scorers",
+      "digest": "9895d076d323fec86b3ac357eefc21821f3b4de7f5bc6384a773f49164c00178",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p14.json",
+      "group": "scorers",
+      "digest": "652e40e0206efd149152739b63a583c44eba07035a3650878a96ec4c5b3f7939",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#judges",
+      "group": "scorers",
+      "digest": "aca125c436826e1689de56236209dd72371195c77c51fb34d616e213566e6c26",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#pilot",
+      "group": "scorers",
+      "digest": "fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study/analysis-plan.md",
+      "group": "scorers",
+      "digest": "dcf58c95c9491b1c97696b236a649bbb28959b420680d54979477144bc64c7db",
+      "digest_kind": "sha256"
+    }
+  ],
+  "group_hashes": {
+    "cases": "74df6c44d70a18bd1483825bafda45f45db9acef72badd29e7b772630e1cea54",
+    "scorers": "91fd440d86f576a257fd7ac06bcd51be5347c8dfa340f2a8303987893672e72b"
+  },
+  "arm_hashes": {
+    "v0-t1b": "37a8c56b322058e9b6abd4f21d0d5a3c02ef37f2d6d635d10576072aa561e2b8",
+    "v0-t3": "2253664d902a567199f6742fc24ef438bab650729434b1d76d08e218fa84eb68",
+    "panel-wonsol": "8378c7d3d39ba3cc3071e6e8d88141b9c01f34a6a648b2abee6e4acc9a8cac21",
+    "panel-small3": "5fd8173ca7ac661e5bd8f1df07fd279e01dfc7cb160c502aee6766b25c6fdec9",
+    "panel-small2": "e535311858e8f97dbcf216c3e6c9e5eee147a4a9d0d2258df11857289937d2bf"
+  },
+  "counts": {
+    "E": 15,
+    "n": 15,
+    "exclusions": {
+      "DUP": 145,
+      "E1": 134,
+      "E10": 6,
+      "E13": 85,
+      "E2": 85,
+      "E3": 157,
+      "E5": 5,
+      "E9": 13
+    }
+  },
+  "environment": {
+    "uv_lock": "fe547f9b275e0cf0b663c8d92b3739f79a642968affc7d686f855b31574e0a6b",
+    "claude_code_version": "2.1.353 (Claude Code)",
+    "superclaude_version": "6.4.1",
+    "git_head": "e5ab0cf852c37b22a08b7bc395bf4564a71bea45",
+    "primitives": {
+      "v0_prompt_package": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "v0_prompt_project": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "v0_prompt_home": null,
+      "skill_home": null,
+      "command_home": null
+    },
+    "proxy_copy": "ae68a9226009bdb5d586dd459b1a313d44bdd6e5d0f358062679a2f77b2996f4",
+    "proxy_slots": 3,
+    "launchers": {
+      "runner.py": "95597e2ba8bb4cc36f4ad986fef741e0b7dfb12bc39b5255a57256dd6307a4d7",
+      "evidence.py": "6fefc2cddc780c321761a9a09f5e4d4955e0083a383d9ef145d1fc2694d8d689",
+      "process.py": "3abd40b8909cd3b6a06b7f4fd75b38b0af5dddf70b77663b25dd97ed4b0f5b84",
+      "runner_env.py": "7cbc91cd21d5ed2260ca0da818842e345b84260f1dd06e536513a98e1c51fc01",
+      "runner_supervisor.py": "8642fca387b0b45eb7fdfc93d283ef84fb8dfaafabd2d1af88d119f4dbb56142",
+      "runner_judge.py": "2791a7717b7f482ab3c18f3a1184630fd31716ebb7b499a145a9d7652b59727f"
+    }
+  },
+  "root": "45cdf3babd188ac857a513d499c1d9498b3cc319de795c8bb91606bfa2c6709a"
+}
diff --git a/.dev/decide-eval/studies/owner30-s2/resolved/panel-small2.json b/.dev/decide-eval/studies/owner30-s2/resolved/panel-small2.json
new file mode 100644
index 000000000..e6f1e6791
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s2/resolved/panel-small2.json
@@ -0,0 +1,48 @@
+{
+  "environment": "gateway",
+  "excluded": {
+    "classes": [],
+    "models": []
+  },
+  "review_kind": "first",
+  "reviewers": [
+    {
+      "alias": "claude-gw-tier3[1m]",
+      "fallback_depth": 0,
+      "fallbacks": [
+        "qwen4-max"
+      ],
+      "launch": null,
+      "model": "glm-5.4",
+      "model_name": "GLM 5.4",
+      "reviewer_id": "t3a-1",
+      "seed": null,
+      "slot_id": "t3a",
+      "stand_in": false,
+      "strategy": "fixed",
+      "tier": "tier3"
+    },
+    {
+      "alias": "claude-gw-tier3[1m]",
+      "fallback_depth": 1,
+      "fallbacks": [],
+      "launch": null,
+      "model": "qwen4-max",
+      "model_name": "Qwen 4 Max",
+      "reviewer_id": "t3b-1",
+      "seed": "951482537|t3b|1",
+      "slot_id": "t3b",
+      "stand_in": false,
+      "strategy": "random",
+      "tier": "tier3"
+    }
+  ],
+  "run_id": "owner30-s2",
+  "schema": "review-panel-resolution/1",
+  "skipped_slots": [],
+  "template_id": "decide-eval-small2",
+  "template_sha256": "a287199932b18189a1c8879c8cf3aa90cb3ccba61fa01310d14a364ca3ebcb2e",
+  "template_version": "1.0.0",
+  "tiers_sha256": "4d82a99ccb04a176c7baa288f6ea7e09a1aa2241277d2d3efa89b7c8db58c8c0",
+  "tiers_version": "1.4.0"
+}
diff --git a/.dev/decide-eval/studies/owner30-s2/resolved/panel-small3.json b/.dev/decide-eval/studies/owner30-s2/resolved/panel-small3.json
new file mode 100644
index 000000000..db9727edd
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s2/resolved/panel-small3.json
@@ -0,0 +1,76 @@
+{
+  "environment": "gateway",
+  "excluded": {
+    "classes": [
+      "gpt",
+      "muse"
+    ],
+    "models": [
+      "gpt-6-luna",
+      "gpt-6.1-sol",
+      "gpt-6.1-terra",
+      "muse-ember-1.0",
+      "muse-ember-1.1",
+      "muse-spark-1.3",
+      "muse-wonder-1.0",
+      "muse-wonder-full-1.0"
+    ]
+  },
+  "review_kind": "first",
+  "reviewers": [
+    {
+      "alias": "claude-gw-tier4[1m]",
+      "fallback_depth": 2,
+      "fallbacks": [
+        "grok-4.7"
+      ],
+      "launch": null,
+      "model": "claude-haiku-5-5",
+      "model_name": "Claude Haiku 5.5",
+      "reviewer_id": "t4-1",
+      "seed": null,
+      "slot_id": "t4",
+      "stand_in": false,
+      "strategy": "fixed",
+      "tier": "tier4"
+    },
+    {
+      "alias": "claude-gw-tier3[1m]",
+      "fallback_depth": 1,
+      "fallbacks": [
+        "glm-5.4"
+      ],
+      "launch": null,
+      "model": "qwen4-max",
+      "model_name": "Qwen 4 Max",
+      "reviewer_id": "t3-1",
+      "seed": "951482537|t3|1",
+      "slot_id": "t3",
+      "stand_in": false,
+      "strategy": "random",
+      "tier": "tier3"
+    },
+    {
+      "alias": "claude-gw-tier3[1m]",
+      "fallback_depth": 0,
+      "fallbacks": [],
+      "launch": null,
+      "model": "glm-5.4",
+      "model_name": "GLM 5.4",
+      "reviewer_id": "t3-2",
+      "seed": "951482537|t3|2",
+      "slot_id": "t3",
+      "stand_in": false,
+      "strategy": "random",
+      "tier": "tier3"
+    }
+  ],
+  "run_id": "owner30-s2",
+  "schema": "review-panel-resolution/1",
+  "skipped_slots": [],
+  "template_id": "decide-eval-small3",
+  "template_sha256": "326b07e57ea71db3016e84165187d226267c7414f2815fba2a661bb96412b5f5",
+  "template_version": "1.0.0",
+  "tiers_sha256": "4d82a99ccb04a176c7baa288f6ea7e09a1aa2241277d2d3efa89b7c8db58c8c0",
+  "tiers_version": "1.4.0"
+}
diff --git a/.dev/decide-eval/studies/owner30-s2/resolved/panel-wonsol.json b/.dev/decide-eval/studies/owner30-s2/resolved/panel-wonsol.json
new file mode 100644
index 000000000..8822551ad
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s2/resolved/panel-wonsol.json
@@ -0,0 +1,57 @@
+{
+  "environment": "gateway",
+  "review_kind": "first",
+  "reviewers": [
+    {
+      "alias": "review-seat-5a",
+      "fallback_depth": 0,
+      "fallbacks": [
+        "claude-sonnet-5-5"
+      ],
+      "launch": null,
+      "model": "muse-wonder-1.0",
+      "model_name": "Muse Wonder 1.0",
+      "reviewer_id": "t5a-1",
+      "seed": null,
+      "slot_id": "t5a",
+      "stand_in": false,
+      "strategy": "fixed",
+      "tier": "tier5a"
+    },
+    {
+      "alias": "review-seat-5b",
+      "fallback_depth": 0,
+      "fallbacks": [],
+      "launch": null,
+      "model": "gpt-6.1-sol",
+      "model_name": "GPT 6.1 Sol",
+      "reviewer_id": "t5b-1",
+      "seed": "951482537|t5b|1",
+      "slot_id": "t5b",
+      "stand_in": false,
+      "strategy": "random",
+      "tier": "tier5b"
+    },
+    {
+      "alias": "review-seat-5c",
+      "fallback_depth": 0,
+      "fallbacks": [],
+      "launch": null,
+      "model": "muse-ember-1.0",
+      "model_name": "Muse Ember 1.0",
+      "reviewer_id": "t5c-1",
+      "seed": "951482537|t5c|1",
+      "slot_id": "t5c",
+      "stand_in": false,
+      "strategy": "random",
+      "tier": "tier5c"
+    }
+  ],
+  "run_id": "owner30-s2",
+  "schema": "review-panel-resolution/1",
+  "template_id": "wonsol",
+  "template_sha256": "6f55bb2e7ce0fcb7f83f8c07e8120b7d624b76d5ddd971cd4656a097f6c1fed8",
+  "template_version": "1.0.0",
+  "tiers_sha256": "4d82a99ccb04a176c7baa288f6ea7e09a1aa2241277d2d3efa89b7c8db58c8c0",
+  "tiers_version": "1.4.0"
+}
diff --git a/.dev/decide-eval/studies/owner30-s2/resolved/v0-t1b.json b/.dev/decide-eval/studies/owner30-s2/resolved/v0-t1b.json
new file mode 100644
index 000000000..2de46e3d9
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s2/resolved/v0-t1b.json
@@ -0,0 +1,30 @@
+{
+  "environment": "gateway",
+  "review_kind": "first",
+  "reviewers": [
+    {
+      "alias": "claude-gw-tier1b[1m]",
+      "fallback_depth": 0,
+      "fallbacks": [
+        "gpt-6.1-sol",
+        "muse-wonder-full-1.0"
+      ],
+      "launch": null,
+      "model": "claude-sonnet-5-5",
+      "model_name": "Claude Sonnet 5.5",
+      "reviewer_id": "t1b-1",
+      "seed": null,
+      "slot_id": "t1b",
+      "stand_in": false,
+      "strategy": "fixed",
+      "tier": "tier1b"
+    }
+  ],
+  "run_id": "owner30-s2",
+  "schema": "review-panel-resolution/1",
+  "template_id": "decide-eval-solo-t1b",
+  "template_sha256": "84c29d352606d36b069c759e7e92761bf35f3a1f08de5bdfba46c1a3efcd2037",
+  "template_version": "1.0.0",
+  "tiers_sha256": "4d82a99ccb04a176c7baa288f6ea7e09a1aa2241277d2d3efa89b7c8db58c8c0",
+  "tiers_version": "1.4.0"
+}
diff --git a/.dev/decide-eval/studies/owner30-s2/resolved/v0-t3.json b/.dev/decide-eval/studies/owner30-s2/resolved/v0-t3.json
new file mode 100644
index 000000000..9e29a3ba4
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s2/resolved/v0-t3.json
@@ -0,0 +1,29 @@
+{
+  "environment": "gateway",
+  "review_kind": "first",
+  "reviewers": [
+    {
+      "alias": "claude-gw-tier3[1m]",
+      "fallback_depth": 0,
+      "fallbacks": [
+        "qwen4-max"
+      ],
+      "launch": null,
+      "model": "glm-5.4",
+      "model_name": "GLM 5.4",
+      "reviewer_id": "t3-1",
+      "seed": null,
+      "slot_id": "t3",
+      "stand_in": false,
+      "strategy": "fixed",
+      "tier": "tier3"
+    }
+  ],
+  "run_id": "owner30-s2",
+  "schema": "review-panel-resolution/1",
+  "template_id": "decide-eval-solo-t3",
+  "template_sha256": "82eb7d989daefb7e3eff4805f0ab2d20e696517bfdfce9bebdb718f90f93c812",
+  "template_version": "1.0.0",
+  "tiers_sha256": "4d82a99ccb04a176c7baa288f6ea7e09a1aa2241277d2d3efa89b7c8db58c8c0",
+  "tiers_version": "1.4.0"
+}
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
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/calibration-result.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/calibration-result.md
new file mode 100644
index 000000000..89fc068ed
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/calibration-result.md
@@ -0,0 +1,65 @@
+# Task 17 result: calibration of both judges (LR-2)
+
+Result: `E-CALIBRATION-FAILED` (exit code 1). Numbers, probe ids and rule ids only; no probe text, no raw replies.
+
+## Command
+
+`uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s1`
+
+- Exit code: 1. Last stdout line: `calibrate sets_present=synthetic,subtle,control`. Stderr last line: `E-CALIBRATION-FAILED: judge(s) failed calibration: J1, J2`.
+- Study freeze root: `1b8a76f599a4...` (the committed root). `calibration.json` was written to `<private study root>` with `passed: false`, `probe_counts_ok: true`.
+- Judges (from `study.json`): J1 = `gpt-6-luna` (effort high), J2 = `muse-ember-1.1` (effort high).
+- Upstream: taken from the environment (`CCSESSION_GATEWAY_URL`; `GW_PROXY_UPSTREAM` was unset). No URL, token or key was printed or written.
+- Leftovers: no supervisor lock or process was in the way. `<private study root>/preflight/_lr0-supervisor` holds only pilot files and was not touched. Nothing was moved or deleted.
+
+## Sets present
+
+Synthetic (6), subtle (6), control (2) = 14 probes (`p01` to `p14`). **No real-case probe set was present** (14-item form), so no real-set threshold applied.
+
+## Counts per judge and set, against the three thresholds (both orders folded)
+
+| Judge | Set | Correct | Equal | Threshold | Met |
+|---|---|---|---|---|---|
+| J1 gpt-6-luna | synthetic | 2 of 6 | 1 | at least 5 of 6, both `insufficient_evidence` examples correct | no |
+| J1 gpt-6-luna | subtle | 0 of 6 | 0 | at least 4 of 6 correct, at most 1 `equal` | no |
+| J1 gpt-6-luna | control | 0 of 2 | 0 | both called `equal` | no |
+| J2 muse-ember-1.1 | synthetic | 0 of 6 | 0 | at least 5 of 6, both `insufficient_evidence` examples correct | no |
+| J2 muse-ember-1.1 | subtle | 0 of 6 | 0 | at least 4 of 6 correct, at most 1 `equal` | no |
+| J2 muse-ember-1.1 | control | 0 of 2 | 0 | both called `equal` | no |
+
+Both judges fail every set present.
+
+## Calls
+
+- Calls: 56 planned, 56 run, 56 ended `valid` at the call level, 0 invalid, 0 retries (no attempt beyond `a1`).
+- Elapsed: 73 s (started 2026-12-19T20:30:52Z). Per-call time from the run log (1 s resolution): p50 4 s, p90 5 s, max 9 s. Three calls at once.
+
+## Why the counts are low: 42 of 56 verdicts are `unjudged` (a harness cause, not a judge-quality result)
+
+Verdict outcome by judge (calls, not folded probes):
+
+| Judge | Judged calls | `unjudged` calls | Cause of every `unjudged` call |
+|---|---|---|---|
+| J1 | 11 of 28 | 17 | `unknown excerpt id` |
+| J2 | 3 of 28 | 25 | `unknown excerpt id` |
+
+`unjudged` calls by set: J1 synthetic 5 of 12, subtle 8 of 12, control 4 of 4; J2 synthetic 11 of 12, subtle 12 of 12, control 2 of 4.
+
+Mechanism, from the code (not from any reply text):
+- `src/superclaude/cli/review/decide/eval/data/judge-prompt.md` line 10 tells the judge to answer with `"evidence_refs":["<excerpt id>"]`.
+- `calibration_units` in `src/superclaude/cli/review/decide/eval/runner_judge.py` builds every calibration unit with `excerpt_ids=[]` (probes have no excerpts).
+- `judge.parse_reply` (`judge.py` lines 202 to 204) returns `unjudged` with cause `unknown excerpt id` for any cited ref that is not in `excerpt_ids`. With an empty list, every non-empty `evidence_refs` is refused, even when `better`, `decisive_factor` and `reason` are valid.
+- Any `unjudged` order folds a probe to `unjudged` (`judge.combine_orders`), so the probe counts as not correct.
+
+The supervisor does not retry this (the call itself was valid), so no retry rule applied.
+
+## Actions taken and not taken
+
+- No edit to any rubric, probe, frozen scorer module or anything under `.dev/decide-eval/studies/owner30-s1/`. No `eval run` was started.
+- No code change was made. The suspected defect is in `runner_judge.py` / `judge.py` (calibration passes no excerpt ids while the prompt asks for refs); fixing it is a code change the task forbids, and changing the code or prompt may void the study freeze, so it is left for the parent to decide.
+- Private root state after the run: `calibration.json` (`passed: false`, matching the study's freeze root) and `calibration/J1`, `calibration/J2` with 56 completed `verdict.json` records. A new calibration would need these moved aside first (never deleted); not done here.
+- `eval run` reads `calibration.json`: `calibration_status` is `failed`, so `run_main` refuses with `E-CALIBRATION-FAILED` (code path read, `eval run` not started).
+
+## Plan consequence
+
+Task 17 ends with `E-CALIBRATION-FAILED`; the plan stops with one `DECISION NEEDED:` line (written by the parent). Information for that line: the failure is caused by the excerpt-id check described above, not by the judges' pair verdicts; only 14 of 56 calls produced a verdict at all.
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
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study2-freeze.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study2-freeze.md
new file mode 100644
index 000000000..2b632d774
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study2-freeze.md
@@ -0,0 +1,31 @@
+# Study 2 freeze (fix pass of Task 17)
+
+Date: 2026-12-19. Numbers, opaque ids and model names only. No model call was made in this pass.
+
+- Study id: `owner30-s2`, `supersedes: "owner30-s1"`. Freeze root prefix: `45cdf3babd18...` (group hashes: cases `74df6c44...`, scorers `91fd440d...`). Full values: `t17-fix-freeze.log` and the study's `freeze.json`.
+- Counts: n 15 (`c01` to `c15`), E 15, arms 5, judges 2 (`gpt-6-luna`, `muse-ember-1.1`, both effort `high`), repeats 3, proxy slots 3, 129 manifest items (cases 64, scorers 37, arms 28). The exclusion counts equal those of study 1 (same private `excluded.jsonl`, rule ids only). Judge-call bound 152 (same `analysis-plan.md` numbers).
+- Resolved models: `v0-t1b` `claude-sonnet-5-5`; `v0-t3` `glm-5.4`; `panel-wonsol` `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`; `panel-small3` (chair = first seat) `claude-haiku-5-5`, `qwen4-max`, `glm-5.4` (three distinct, none of class gpt or muse); `panel-small2` `glm-5.4`, `qwen4-max`. The `panel-small3` seat order differs from study 1 (the resolver seeds on the study id); the chair is still `claude-haiku-5-5`.
+- Hash-only check: `freeze.json` holds 129 items with digest kinds `hmac-sha256-json`, `sha256` and `sha256-json` only; the private items are the opaque ids `cases/cNN.public.json`, `keys/cNN.build.json`, `keys/cNN.key.json`, `requests/cNN.json` (15 each), `probes/pNN.json` (14), `leak-audit.json` and `case_order`; no absolute path and no URL in the file.
+
+## What changed in code (all unstaged; the whole `src/superclaude/cli/review/decide/` tree is untracked)
+
+- `src/superclaude/cli/review/decide/eval/judge.py`: `parse_reply` ignores `evidence_refs` entirely when `excerpt_ids` is empty (any value, a missing field, a non-list, a list of strings) and returns `evidence_refs: []`; with excerpt ids it behaves as before (an unknown id is `unjudged`); `better`, `decisive_factor` and `reason` stay required. `data/judge-prompt.md` is NOT edited (the judge's instructions are unchanged). Other readers checked: `runner_judge._judge_finish` (`parsed.get("evidence_refs", [])`), `judge.verdict_of`, `score.py`, `report.py` and `case_audit.py` read no `evidence_refs`; the empty list breaks nothing.
+- `src/superclaude/cli/review/decide/eval/freeze.py`: new `probes_folder(private, cfg)` (default `<data root>/probes`, or `<data root>/<probes_dir>` when `study.json` has a plain-name `probes_dir`), used by `freeze_study` and `verify_study` when `--probes-dir` is not given. Without a `probes_dir` field nothing changes (study 1 still verifies).
+- `src/superclaude/cli/review/decide/eval/runner.py`: `calibrate_main` takes its folder from `freeze.probes_folder` (run, judge and verify reach it through `freeze.verify_study`); help text only otherwise.
+- `src/superclaude/cli/review/decide/eval/leak.py`: `guard_staged` scans every `probes*` folder beside the study (so the old `probes/` and the new `probes-owner30-s2/` are both guarded), labels unchanged for `probes/`.
+- `src/superclaude/cli/review/decide/eval/probes.py`: `build-probes --folder <name>` (default `probes`).
+- Tests: `tests/review/decide/eval/test_judge.py` (refs dropped with no excerpts for six value shapes and three empty containers; missing field accepted; verdict fields still required; unknown ref still `unjudged` with excerpts), `test_runner_judge.py` (a calibration run whose every reply cites a ref ends all 56 calls judged, `evidence_refs` empty, calibration passes), `test_freeze.py` (a study with its own probes folder freezes and verifies and detects a change in it; default and bad `probes_dir`), `test_leak.py` (a staged probe sentence from the study's own folder is a hit), `test_probes.py` (`--folder`).
+- Results: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/review -q` 1879 passed, 1 skipped; `ruff check src/superclaude/cli/review tests/review/decide` passed (`t17-fix-test.log`, `rc=pytest:0 ruff:0`). Run before the freeze.
+- Frozen by this freeze: the scorer closure copies (`judge.py`, `leak.py`, `cases.py`, `calls.py`, `stats.py`, `score.py`, `contract.py`, `_proc.py`, ...) and the prompts. Any further edit of one of them, of `judge-prompt.md`, of the study folder or of the probes means a new freeze.
+
+## Probes and private root
+
+- Probes: 14 fresh invented probes `p01` to `p14` (6 synthetic including exactly 2 `insufficient_evidence`, 6 subtle, 2 equal controls), built with `eval build-probes --folder probes-owner30-s2` from an invented spec kept in the private `work/` folder (not committed). New scenarios and wording; each has a `label` and a `label_basis` resting on stated facts (arithmetic or an explicit constraint in the context), never on authority or hindsight; labels are mixed over `o1` and `o2`. They were written before any judge saw them and not tuned: no model call was made in this pass.
+- Study 2 reads its probes through `"probes_dir": "probes-owner30-s2"` in `study.json`; the old `probes/` folder (study 1) is untouched.
+- Private root `owner30-s2/` (mode 0700, beside `owner30-s1/`): created by `cp -a` (nothing moved, nothing deleted) of `cases/` (15), `requests/` (15), `keys/` (30), `dropped/`, `leak-audit.json`, `excluded.jsonl`, `selection.json`, `selection-quota-draw.json`, `pool.jsonl`, `departures.md`. Copies compared equal to the source (`diff -rq`). Not copied: `calibration.json`, `calibration/`, `preflight/`, `run-state.json`, `run.log`, `supervisor.lock`, `comments.json`, `frozen/` and `study.key` (the freeze made a new random study key and its own `frozen/` copy). No key, request, case body, comment or dropped file was opened.
+- Two facts about the copied files, from counting matches only: the 15 prebuilt `requests/` files carry an `output_dir` and the copied `leak-audit.json` a `study_id` that name `owner30-s1`; the runner replaces `run_id` and `output_dir` for every call (`build_call_request`), so no call of study 2 writes into the `owner30-s1` folder, and the audit record is only hashed by the freeze.
+
+## Checks and not done
+
+- Freeze exit 0; `eval verify` of study 2 exit 0 and of study 1 exit 0 (see `t17-fix-freeze.log`).
+- Not done (by order): no commit, no calibration rerun. The coordinator's save and the commit-time check are in `t17-commit-request.md`; the calibration command afterwards needs no `--probes-dir`: `uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s2`.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-commit-request.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-commit-request.md
new file mode 100644
index 000000000..e7160b174
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t17-commit-request.md
@@ -0,0 +1,54 @@
+# Task 17 fix pass: commit request (for the coordinator; the implementer holds no commit grant)
+
+Freeze root prefix: `45cdf3babd18...` (study `owner30-s2`, supersedes `owner30-s1`). Details: `study2-freeze.md`; guards and exit codes: `t17-fix-freeze.log`.
+The study folder and `.dev/tasks` are already staged (`git add .dev/tasks .dev/decide-eval/studies/owner30-s2` was run; leak-guard exit 0 and verify exit 0 on that staged state). Nothing is committed.
+
+Run from `/home/coder/workspaces/worktrees/IronClaude/issue-917`, on the feature branch:
+
+```bash
+git add .dev/tasks .dev/decide-eval/studies/owner30-s2
+git commit -m "chore(decide-eval): freeze study owner30-s2 hash-only manifest, supersedes owner30-s1 (Refs #917)
+
+Co-Authored-By: Claude Code <noreply@anthropic.com>"
+```
+
+Then, after the commit:
+
+```bash
+uv run superclaude review decide eval verify --study .dev/decide-eval/studies/owner30-s2 --require-committed
+git log -1 --format=%cI -- .dev/decide-eval/studies/owner30-s2/freeze.json
+```
+
+Expected: verify exits 0 (`verify ok root=45cdf3babd18...`); the log time is earlier than the first scored call (none exists; the calibration calls are not scored calls). Append both outputs and exit codes to a commit-time log (for example `artifacts/t17-committed.md`) and stage `.dev/tasks` again.
+
+Files of the study folder to be committed (repo-relative, 9 files):
+
+- `.dev/decide-eval/studies/owner30-s2/study.json`
+- `.dev/decide-eval/studies/owner30-s2/arms.json`
+- `.dev/decide-eval/studies/owner30-s2/analysis-plan.md`
+- `.dev/decide-eval/studies/owner30-s2/freeze.json`
+- `.dev/decide-eval/studies/owner30-s2/resolved/v0-t1b.json`
+- `.dev/decide-eval/studies/owner30-s2/resolved/v0-t3.json`
+- `.dev/decide-eval/studies/owner30-s2/resolved/panel-wonsol.json`
+- `.dev/decide-eval/studies/owner30-s2/resolved/panel-small3.json`
+- `.dev/decide-eval/studies/owner30-s2/resolved/panel-small2.json`
+
+Also staged under `.dev/tasks` (the plan package and its artifacts, as always).
+
+## What the new freeze hashes (code and tests are NOT in this commit, all unstaged)
+
+The freeze hashes the private `frozen/` copies made from the working tree at freeze time, so these changes are part of the study 2 freeze and must stay as they are until Task 18 ends:
+
+- `src/superclaude/cli/review/decide/eval/judge.py` (the `parse_reply` fix; the judge prompt `data/judge-prompt.md` is not edited) and `src/superclaude/cli/review/decide/eval/leak.py` (guard scans every `probes*` folder) are in the frozen scorer closure.
+- `src/superclaude/cli/review/decide/eval/freeze.py` (`probes_folder`, the `probes_dir` study field), `runner.py` (`calibrate_main` folder), `probes.py` (`--folder`) are launchers or tools: not frozen, but `eval verify` reports a changed launcher digest of `runner.py` as an environment change (never a gate).
+- Tests changed: `tests/review/decide/eval/test_judge.py`, `test_runner_judge.py`, `test_freeze.py`, `test_leak.py`, `test_probes.py`.
+- The untracked tree `src/superclaude/cli/review/decide/` (and `tests/review/decide/`) is where the code lives; the three unrelated modified files (`docs/testing/release/G03-review-reflect.md`, `src/superclaude/cli/review/__init__.py`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`) were not touched by this pass and must not go into this commit.
+- Edit nothing under `.dev/decide-eval/studies/owner30-s2/`, in a frozen scorer module or in a prompt before the rerun of the calibration (an edit means a new freeze).
+
+## After the commit: rerun the calibration (coordinator's order, not done here)
+
+```bash
+uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s2
+```
+
+No `--probes-dir` is needed (`study.json` names `probes-owner30-s2`). The private root of study 2 has no `calibration.json` and no `calibration/` folder, so nothing has to be moved aside. Study 1 (`owner30-s1`) stays as the superseded record (`study1-superseded.md`).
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
