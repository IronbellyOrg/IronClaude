f677f30cd984b77790d58d2dada5e115cb6dd3bb
Review one task for spec compliance.

Task brief: ## Task 16: Freeze study 1 and commit the hash-only manifest

Depends on: Task 4, Task 9, Task 15

Create `.dev/decide-eval/studies/owner30-s1/` (the committed study folder) with `study.json` (study id, 3 repeats, `proxy_slots` 3, `supersedes: null`, `E` and `n` of the surviving case count, `judges`: `{id, model, effort}` for `gpt-6-luna` and `muse-ember-1.1` at the effort that Task 12 recorded as accepted for each, and the case folder left at its default, the study's private root), `arms.json` (the arms with ids `v0-t1b`, `v0-t3`, `panel-wonsol`, `panel-small3`, `panel-small2`, less any arm that the removed-arms record of Task 12 lists, each with kind, template, resolve flags, config, `effort: high`, chair `first`; requirements section 5.2; the short names A0 to A4 are labels in reports only), and `analysis-plan.md` (the pre-registered comparisons of FR-A-079, the bootstrap seed 917 of Task 15 [R2-M2], every threshold: 0.9 comparable, 0.10 unresolved, 6 minimum split, 0.5 equal share, `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` (a configuration outperforms by a wide margin only if its count of bad decisions, the sum over its valid cases of each case's failure share (the share of that case's calls with a known outcome that are rated worse or failed), equal to n_valid times (1 minus Q) (FR-A-071), is at most 0.75 times that of the best non-Opus configuration on the same cases, and its all-repeats-agree share (FR-A-056) is no lower than that of that same best non-Opus configuration; read by the later Opus deep-panel study of Track B, not computed in this plan), the judge-call bound computed as 4 times the sum over cases of C(m_c, 2), and any acceptable-loss margin the owner stated in chat before this task). Then run `uv run superclaude review decide eval freeze --study .dev/decide-eval/studies/owner30-s1` to write `resolved/` and `freeze.json`. Run `uv run pytest tests/review/decide -v` (it must pass before the freeze), stage the study folder, run `eval leak-guard --study ~/.local/share/superclaude/decide-eval/owner30-s1` [R2-M5] on the staged diff (it exits 0 only with a non-empty staged diff and no private text), run `eval verify --study .dev/decide-eval/studies/owner30-s1` (exit 0), then make a local commit of the study folder (hash-only `freeze.json`, no case text) before any scored call, and run `eval verify --study .dev/decide-eval/studies/owner30-s1 --require-committed` (exit 0).

Acceptance criteria:
- `.dev/decide-eval/studies/owner30-s1/freeze.json` holds only HMAC and sha256 values, counts and opaque ids that are the surviving ones among `c01` to `c16`; `study.json` states `n` equal to the number of those ids; `eval leak-guard` ran on a non-empty staged diff and exited 0; `eval verify --require-committed` exits 0; `git log -1 --format=%cI -- .dev/decide-eval/studies/owner30-s1/freeze.json` gives a time earlier than the first scored call of Task 18.
- `resolved/panel-small3.json` shows three distinct models none of class gpt or muse, `resolved/v0-t1b.json` names `claude-sonnet-5-5` (each when that arm remains), and `analysis-plan.md` contains every threshold named above, with `wide_margin_bad_ratio` holding `0.75` and `wide_margin_consistency` holding `"no lower"`.

AC ids (in the order of the Acceptance criteria list): T16.AC1, T16.AC2

Notes for the reviewer (facts of this run; verify them, do not trust them):
- This session holds NO commit grant ("Local commit: not authorized"; the coordinator commits). So the implementer froze, staged and verified the study folder, wrote `artifacts/t16-commit-request.md`, and stopped before the commit. The parts of the acceptance criteria that need the commit (`eval verify --require-committed` exit 0, and `git log -1 --format=%cI -- .dev/decide-eval/studies/owner30-s1/freeze.json` earlier than the first scored call of Task 18) CANNOT be checked yet: mark them `pending-commit` (a blocked external gate), not as an unmet defect, and check instead that everything the commit needs is ready and correct (the request file, the list of files, that the staged study folder matches what `eval verify` accepted, that nothing outside the study folder and the package would be swept into the commit by the request's commands).
- Everything else in Task 16 is checkable now: study.json (id, 3 repeats, proxy_slots 3, supersedes null, E and n = 15, the two judges and the effort recorded as accepted in lr0-smoke.md, no `pilot` flag), arms.json (5 arms with kind, template, resolve flags, config, effort high, chair first, against requirements section 5.2 in .dev/issues/917/tracks/track-a/ and the removed-arms record in lr0-smoke.md), analysis-plan.md (every threshold, seed 917, `wide_margin_bad_ratio` 0.75, `wide_margin_consistency` "no lower", the judge-call bound, the acceptable-loss line), freeze.json (only HMAC and sha256 values, counts and opaque ids; no free text, no absolute private path), resolved/panel-small3.json (three distinct models none of class gpt or muse), resolved/v0-t1b.json (claude-sonnet-5-5), the pytest-before-freeze order, the leak-guard on a non-empty staged diff (t16-freeze.log).
- The judge-call bound is 152 here (5 two-option, 9 three-option, 1 four-option case = 20 + 108 + 24), 156 at n = 16: recompute it from the public case files in the private study root (`owner30-s1/cases/*.public.json`; you MAY read those only to count options per case; never open keys, requests, comments.json, dropped/ or any other case body, and quote no case text).
- The implementer replaced a private study path in its own `t16-freeze.log` with a placeholder after the leak guard flagged it; that is a record edit of the task's own log. The working tree also holds three modified files that are NOT part of this task (docs/testing/release/G03-review-reflect.md, src/superclaude/cli/review/__init__.py, src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md): they must not be in the commit request.
- Check also that nothing in the frozen scorer closure changed after the freeze (compare the freeze's recorded hashes with the files on disk by running nothing: read freeze.json and compare file names/hashes you can compute by Read-only means only if possible; otherwise say not checked).
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: f677f30cd984b77790d58d2dada5e115cb6dd3bb
Diff against the start snapshot: diff --git a/.dev/decide-eval/studies/owner30-s1/analysis-plan.md b/.dev/decide-eval/studies/owner30-s1/analysis-plan.md
new file mode 100644
index 000000000..9a9b7c695
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s1/analysis-plan.md
@@ -0,0 +1,46 @@
+# Analysis plan of study owner30-s1 (pre-registered, frozen before any scored call)
+
+Study owner30-s1: 15 cases (`c01` to `c15`; `c16` was dropped by the case audit), 5 arms, 3 repeats, 2 judges.
+Opaque ids and numbers only.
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
diff --git a/.dev/decide-eval/studies/owner30-s1/arms.json b/.dev/decide-eval/studies/owner30-s1/arms.json
new file mode 100644
index 000000000..dcf518c5c
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s1/arms.json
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
diff --git a/.dev/decide-eval/studies/owner30-s1/freeze.json b/.dev/decide-eval/studies/owner30-s1/freeze.json
new file mode 100644
index 000000000..8e2b28a40
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s1/freeze.json
@@ -0,0 +1,830 @@
+{
+  "schema": "decide-eval-freeze/2",
+  "study_id": "owner30-s1",
+  "frozen_at": "2026-12-19T20:20:33Z",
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
+      "digest": "0506998cd7460c7c9517d6c46c821cd145b0cd99dfb9a8b1036d63db8b132eb9",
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
+      "digest": "3a51e1dc26e383d1b7f588a598f5cc79f7b20025618ecb352cf89ff67961823d",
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
+      "digest": "6e11be5062b975ae972d02dc459c073fb55de47feb6ddd422282e37c57ad2521",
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
+      "digest": "7feaab9142ca25cd2e96ccf37d6b1b884209ec6a5e0e769349d168bfce3c587c",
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
+      "digest": "cfa0edb093008e91d5828effdeb99e70bb49d3f26a2d46a1ce5dff5bf30cf4ac",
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
+      "digest": "3bfaae8c07426c304fffa3a40039255b3a3f5c32a6e94190a66c7e567f1c0cb7",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c01.public.json",
+      "group": "cases",
+      "digest": "d917b83ac2df046c5ede5308582f09242e5c24ddca95e95250deebf949e95525",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c02.public.json",
+      "group": "cases",
+      "digest": "33e06332fcb88cb442af53b29568197190a69b6beac3345fc80edbf35e1751b5",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c03.public.json",
+      "group": "cases",
+      "digest": "81a1a9d11127a2b38e95eaf938f25e35507f55aaae99f6e4807f2ce27a157a3e",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c04.public.json",
+      "group": "cases",
+      "digest": "6a848232685ac19d1117b6e30c911e8a36f9bb4b49ade6259fde500ca70469dc",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c05.public.json",
+      "group": "cases",
+      "digest": "c6d00aeae2f94654fc0456c09a3f6a5882b904ccde8c41642be9e0ed24a4d721",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c06.public.json",
+      "group": "cases",
+      "digest": "08a1881dc31b27333e68aed13ae23102dbd9ecc308cfdbab3ad34e0d9c4ebef2",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c07.public.json",
+      "group": "cases",
+      "digest": "0a82624647ea5e893ae51e63e07e864ddbbd980e3ffb82644378a85dd588e607",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c08.public.json",
+      "group": "cases",
+      "digest": "ddccfa9a16c22c67e7b89808307c6010948aa0026d4b801689d5084d127e4dd1",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c09.public.json",
+      "group": "cases",
+      "digest": "4ced654aeca3c58f816708dacc126061656f96d57f11b93ef5f50aecd4b5cad7",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c10.public.json",
+      "group": "cases",
+      "digest": "516f379b427f59c22e1255b214b5554a3f0aa26282d92b0a0eb61b2b3d90aa5a",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c11.public.json",
+      "group": "cases",
+      "digest": "86c30eb9b6846c8a4ec9565e710b39a3e42ea2ca90293f58af728f53d84a7ed1",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c12.public.json",
+      "group": "cases",
+      "digest": "eec2d303bd9cbff35c5e71d98965b396ab21d4e5e4a9ace7e4cc08b3ae4eb492",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c13.public.json",
+      "group": "cases",
+      "digest": "ded2eb858b7b938ea155eeadf43c63b6a2a65f9dac1f8b12ddfcd5185928b7b5",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c14.public.json",
+      "group": "cases",
+      "digest": "b2b8e61e6c501bd5036cbf6a030350491d36fa2ce3cb4248fb4e2185b79bf1e4",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c15.public.json",
+      "group": "cases",
+      "digest": "e3e844c07794ed8bb5940e1154f2e1d5d11ed3623e42b4f704f0fe735bbb344a",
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
+      "digest": "4a597b00aad7f1aa8463ca0680aef0f0c55c503797e6016ff096eec6b04c9c1a",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c01.key.json",
+      "group": "cases",
+      "digest": "923f5aecd7771bfe9f103855cb95d9afce4834737f413ce5a0cb6515ac035248",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c02.build.json",
+      "group": "cases",
+      "digest": "0092ab2309a7a0eccbd7e72a3ab8f626517e7fddfebbcaebdf00e050c6a70858",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c02.key.json",
+      "group": "cases",
+      "digest": "fe1636de79cfed18d845ad4120f1a216adb167d35bebf9eb4f65d5f81130969a",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c03.build.json",
+      "group": "cases",
+      "digest": "cd9c1579d753ec39468fdf5e1c9f7ac799c439bf4b1da10370bd791731c131ea",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c03.key.json",
+      "group": "cases",
+      "digest": "d3e50c6a32872fd813991ae536cf0463943500712b1c666d953bc1546a89b8c0",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c04.build.json",
+      "group": "cases",
+      "digest": "699e8d2684d190c491615a307eefb5bd73f72f1e577a093e8cc1301e81fc30f1",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c04.key.json",
+      "group": "cases",
+      "digest": "7982a5921db3baa90259038241fb28b6dc5c3ad89d6a0e5845099339543f675f",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c05.build.json",
+      "group": "cases",
+      "digest": "c0f1ff8f33cacf739e618f9dcb733b3edd6f4dad281cb4bc3933430c0be87c58",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c05.key.json",
+      "group": "cases",
+      "digest": "93153bbf21eb55fa09923d735d432ca375644afff23211257d43a81710859c85",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c06.build.json",
+      "group": "cases",
+      "digest": "992d4f49e7054911ddbdd25601c79bef4783381e03bf9976d65ab5533c9bcc4c",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c06.key.json",
+      "group": "cases",
+      "digest": "f5b9875a51f07081f05ab50360da478ffdbf90994c02791c826ff7434255a816",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c07.build.json",
+      "group": "cases",
+      "digest": "c68d43b0db65b8769f1672b835626191f55f03d94fc0829b51364123dcf9c99c",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c07.key.json",
+      "group": "cases",
+      "digest": "4a4124d3076209ec804034f076c43d7123980aea526c6fddb02577f2acdbc134",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c08.build.json",
+      "group": "cases",
+      "digest": "c400164daaac111c584c49d39a94e80d9bc1236df921fac370d39d8052d488d3",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c08.key.json",
+      "group": "cases",
+      "digest": "8ca762fa2b62a92abff9753efd36ce2f065ed696940910107ee5e76e1cc0a4d5",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c09.build.json",
+      "group": "cases",
+      "digest": "9410e95a81b920e050f6fd6e7653e8727c9c0639d173398bcf2f585322a6e4c4",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c09.key.json",
+      "group": "cases",
+      "digest": "1ee73dd140c1cc2d02bbefee2bb566634662822c9bdbe10777a3c8070a480f00",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c10.build.json",
+      "group": "cases",
+      "digest": "216f9d0ebad08a2f36377a0da785c15dffcc3b34a63cc6ba0e5299fad3c38e84",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c10.key.json",
+      "group": "cases",
+      "digest": "cc713f93fe434a2c571fa23a4d59f5e1d7c8443cc9f22cc09d4caf9396e01dc3",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c11.build.json",
+      "group": "cases",
+      "digest": "8c6cbf433c686bc65a30031032be384e38fb2003c7e1a32670d993aae4f5f3b1",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c11.key.json",
+      "group": "cases",
+      "digest": "55fc5de3498a5bda6e2888737a1990abffe5e4c56a9ea841053970ad075eed31",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c12.build.json",
+      "group": "cases",
+      "digest": "656d7d39a08dda7f1d2074dbeb33830c4d9915eaacbab500808282c8714b12e4",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c12.key.json",
+      "group": "cases",
+      "digest": "b5d6120755ab9fc022d436136d5d64e9f2596f12326d5883100d246d8a644bab",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c13.build.json",
+      "group": "cases",
+      "digest": "7a09698e54eae1ab20a35ba7dd821c2bbc2dd9e78f1005d117052570d521935b",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c13.key.json",
+      "group": "cases",
+      "digest": "ae1837dadc018b63c6adfa900e40eb188731ac4dc6d57e2c4e672151665b7455",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c14.build.json",
+      "group": "cases",
+      "digest": "f9762da98218394323253e6a86e7071487face443b90efe89bd9633bac3374f5",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c14.key.json",
+      "group": "cases",
+      "digest": "c1d0d86345cd8926d03a0b1e3d43a7370ea8a6566aa214b315270c138b2564d8",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c15.build.json",
+      "group": "cases",
+      "digest": "fad29ef1ea53ffdc73a9ca88e2f66bf683b8e4991ce6516c107b089be2c67565",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c15.key.json",
+      "group": "cases",
+      "digest": "84bf4367ecc47e3906c62e214bbd936c1f29c26bdd474eb797fc359d2706dd33",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "leak-audit.json",
+      "group": "cases",
+      "digest": "b4439e4df60956b68a62f73b82b62e316730ca55ec664b26eaf6ef9702e06e4a",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c01.json",
+      "group": "cases",
+      "digest": "744ccc8b965f5a08f4c293d55cb24f7db8d95e4de9f23679c701946d4ace4d44",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c02.json",
+      "group": "cases",
+      "digest": "39f74ead16c97253bda6d39a44857f21744965a8c51fc12eefe182cf2980b72d",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c03.json",
+      "group": "cases",
+      "digest": "642d41a9952424c7c29754ebad367042824729046c1e80d899fc6fc4e52b5582",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c04.json",
+      "group": "cases",
+      "digest": "37b3d0d6903a67e51c74b1d9f83efa383cb8e43cb2dbcb3134f9f33578f3e95d",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c05.json",
+      "group": "cases",
+      "digest": "999fb326b2b5b841d6d93ca12452c507bc5f0e09ddfae76e8daa20e0769a6ed0",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c06.json",
+      "group": "cases",
+      "digest": "a898ffd5c5289a48584f96abe2559942b8df52edb4d1b914ef45a270c0e55ce5",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c07.json",
+      "group": "cases",
+      "digest": "f4ef25c789643243b3ae203b9bc0b78b50385899a71bfc28ab9757c1003c3dd9",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c08.json",
+      "group": "cases",
+      "digest": "0ad731c18735c34acdacf8d81351aa7fb90a08569e16c801a11cb8e8a61b737b",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c09.json",
+      "group": "cases",
+      "digest": "f8aaaca6f529a51e4d350c795aa9f6852a1db48c22ef047e454126d56de6b7dc",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c10.json",
+      "group": "cases",
+      "digest": "dcc730ca9f384dfedf6cbe52c96d8d76f8ce999684fbea7e2b208738e0bdb070",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c11.json",
+      "group": "cases",
+      "digest": "3dd08faaaed7284a93bdbce7a5805d1468e6f9dbb6f9ec0536bb995833f55804",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c12.json",
+      "group": "cases",
+      "digest": "617c7a00bb251e1b8bd4acd5e88a36c9275e68c3e62d5c71d80eecfdd185c4e7",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c13.json",
+      "group": "cases",
+      "digest": "749b40242569364c4a84046d69060f3b36ae8ae27205532d2ebdde6b613f199f",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c14.json",
+      "group": "cases",
+      "digest": "825cf6cfdab683768783dc54a31cf03254eedfde561300d59a3e6f2776ec7eca",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c15.json",
+      "group": "cases",
+      "digest": "524390c4e11aa2be47822979989ce1f277ae1b7a85a0f738547996f21fdab8cc",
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
+      "digest": "9384a1f76e7d58e914ceb1cbb5e5fb63ed306d88ca63437691cacc8024d7c06d",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/leak.py",
+      "group": "scorers",
+      "digest": "b52d68648d082eb79c227fa09fcf790b8fa0b9ddb07d62a0b538591a99f54b1f",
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
+      "digest": "e98366249255716aea2f27788cd40aa6a340206ca55eae0a5f8ea4c02b7a9a3f",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p02.json",
+      "group": "scorers",
+      "digest": "4ce4b517a8bb42b9a0675625cff3c23feae48942232bf2d7a30294da934ecbd6",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p03.json",
+      "group": "scorers",
+      "digest": "2ffde4c432c372aa0c27df97eee76c168551fed37c78a89248866176821540df",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p04.json",
+      "group": "scorers",
+      "digest": "0f4d241e52736e7e5c573507366615ca0dc7d70af43339c677da178f607ba667",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p05.json",
+      "group": "scorers",
+      "digest": "5a70df640bfff8062af987f714353a030081d6e92e28b1ab401f00a8709e1a12",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p06.json",
+      "group": "scorers",
+      "digest": "080c102ecc14adeca92af9046db685b5e9de409822a6d838c3b28220c80ffb26",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p07.json",
+      "group": "scorers",
+      "digest": "f58f1b1d0a07bd409f1270e82b2cca260cd25cf874c968dac101f0a75e216059",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p08.json",
+      "group": "scorers",
+      "digest": "2390e4666f694de761dc0ff1f210279414185befb45ec3087233f6d61e0cedcb",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p09.json",
+      "group": "scorers",
+      "digest": "da61697bd40229c77e2d2a8664d8fcb999bbb710c17bca26023f05c3dc82dcb2",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p10.json",
+      "group": "scorers",
+      "digest": "cea36e0d45119d98ced46bf8a008092ddf34a274b66026acb6c62cf7bbdc7e16",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p11.json",
+      "group": "scorers",
+      "digest": "db08658de380c3631ae7d83404eadd2feead7a0ca3a5f1e1bfc74a9239e83fae",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p12.json",
+      "group": "scorers",
+      "digest": "b1f48d86301d4e93cb05f87e92a97528cad2009fff842f5ad5aeaeaa02024c7d",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p13.json",
+      "group": "scorers",
+      "digest": "f52f4f628d1dacdc7a34b05d87a5185e4cf0963e696cb303106d2ddbeb31cc59",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p14.json",
+      "group": "scorers",
+      "digest": "90ea3f4cb8cff50c64b36675b7739efea67bc84c37b806447651db6c09115641",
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
+      "digest": "b3ac45e190a076b90723163292f3f2c1765f75733ed88f14ac95a8d6b123c113",
+      "digest_kind": "sha256"
+    }
+  ],
+  "group_hashes": {
+    "cases": "1053464222f358bdf8939d7a1b31318610e9e3ab32bba7c59fa43381dcab9f81",
+    "scorers": "31d912c0f0f013145819382357947ea09f3e0dd106a884188d6033d93b5a3bb3"
+  },
+  "arm_hashes": {
+    "v0-t1b": "cd58bd4e94c8f41da36c13f48af5f75bf73f8b486921bdb795af3ff1f100aa26",
+    "v0-t3": "90ed050ffd3f4da65aad7b6da3e9a18e97ab8e5372f06c59bf80b6ce4dbf09e9",
+    "panel-wonsol": "ce918d6c0e4111c941e00da5fe9211b573db7e2989fbc2661db8c969fead6ffc",
+    "panel-small3": "440072fa898e54886de0e486c68c90a2c9bc3c34351490a4a5c63c00def46fc5",
+    "panel-small2": "d57aa41c12c2d5596d22c548b76b9948ee40af9ad6bec0bafccf8c11c3c829bb"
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
+    "git_head": "fb5cf075a1aefcda86a0679f71544e0a51fb66e8",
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
+      "runner.py": "ec8b71e7604ee08bf653fdcd27a4dceda70ef5ef64f60f25fac11bdbc4c1f3ab",
+      "evidence.py": "6fefc2cddc780c321761a9a09f5e4d4955e0083a383d9ef145d1fc2694d8d689",
+      "process.py": "3abd40b8909cd3b6a06b7f4fd75b38b0af5dddf70b77663b25dd97ed4b0f5b84",
+      "runner_env.py": "7cbc91cd21d5ed2260ca0da818842e345b84260f1dd06e536513a98e1c51fc01",
+      "runner_supervisor.py": "8642fca387b0b45eb7fdfc93d283ef84fb8dfaafabd2d1af88d119f4dbb56142",
+      "runner_judge.py": "2791a7717b7f482ab3c18f3a1184630fd31716ebb7b499a145a9d7652b59727f"
+    }
+  },
+  "root": "1b8a76f599a42fb950d95745e0cde013c792b6ed709ebba40b7da0ed986809a4"
+}
diff --git a/.dev/decide-eval/studies/owner30-s1/resolved/panel-small2.json b/.dev/decide-eval/studies/owner30-s1/resolved/panel-small2.json
new file mode 100644
index 000000000..98f41d64f
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s1/resolved/panel-small2.json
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
+      "seed": "82405229|t3b|1",
+      "slot_id": "t3b",
+      "stand_in": false,
+      "strategy": "random",
+      "tier": "tier3"
+    }
+  ],
+  "run_id": "owner30-s1",
+  "schema": "review-panel-resolution/1",
+  "skipped_slots": [],
+  "template_id": "decide-eval-small2",
+  "template_sha256": "a287199932b18189a1c8879c8cf3aa90cb3ccba61fa01310d14a364ca3ebcb2e",
+  "template_version": "1.0.0",
+  "tiers_sha256": "4d82a99ccb04a176c7baa288f6ea7e09a1aa2241277d2d3efa89b7c8db58c8c0",
+  "tiers_version": "1.4.0"
+}
diff --git a/.dev/decide-eval/studies/owner30-s1/resolved/panel-small3.json b/.dev/decide-eval/studies/owner30-s1/resolved/panel-small3.json
new file mode 100644
index 000000000..1a1051cb5
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s1/resolved/panel-small3.json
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
+      "fallback_depth": 0,
+      "fallbacks": [
+        "qwen4-max"
+      ],
+      "launch": null,
+      "model": "glm-5.4",
+      "model_name": "GLM 5.4",
+      "reviewer_id": "t3-1",
+      "seed": "82405229|t3|1",
+      "slot_id": "t3",
+      "stand_in": false,
+      "strategy": "random",
+      "tier": "tier3"
+    },
+    {
+      "alias": "claude-gw-tier3[1m]",
+      "fallback_depth": 1,
+      "fallbacks": [],
+      "launch": null,
+      "model": "qwen4-max",
+      "model_name": "Qwen 4 Max",
+      "reviewer_id": "t3-2",
+      "seed": "82405229|t3|2",
+      "slot_id": "t3",
+      "stand_in": false,
+      "strategy": "random",
+      "tier": "tier3"
+    }
+  ],
+  "run_id": "owner30-s1",
+  "schema": "review-panel-resolution/1",
+  "skipped_slots": [],
+  "template_id": "decide-eval-small3",
+  "template_sha256": "326b07e57ea71db3016e84165187d226267c7414f2815fba2a661bb96412b5f5",
+  "template_version": "1.0.0",
+  "tiers_sha256": "4d82a99ccb04a176c7baa288f6ea7e09a1aa2241277d2d3efa89b7c8db58c8c0",
+  "tiers_version": "1.4.0"
+}
diff --git a/.dev/decide-eval/studies/owner30-s1/resolved/panel-wonsol.json b/.dev/decide-eval/studies/owner30-s1/resolved/panel-wonsol.json
new file mode 100644
index 000000000..fa1cc736d
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s1/resolved/panel-wonsol.json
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
+      "seed": "82405229|t5b|1",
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
+      "seed": "82405229|t5c|1",
+      "slot_id": "t5c",
+      "stand_in": false,
+      "strategy": "random",
+      "tier": "tier5c"
+    }
+  ],
+  "run_id": "owner30-s1",
+  "schema": "review-panel-resolution/1",
+  "template_id": "wonsol",
+  "template_sha256": "6f55bb2e7ce0fcb7f83f8c07e8120b7d624b76d5ddd971cd4656a097f6c1fed8",
+  "template_version": "1.0.0",
+  "tiers_sha256": "4d82a99ccb04a176c7baa288f6ea7e09a1aa2241277d2d3efa89b7c8db58c8c0",
+  "tiers_version": "1.4.0"
+}
diff --git a/.dev/decide-eval/studies/owner30-s1/resolved/v0-t1b.json b/.dev/decide-eval/studies/owner30-s1/resolved/v0-t1b.json
new file mode 100644
index 000000000..3cffcf028
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s1/resolved/v0-t1b.json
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
+  "run_id": "owner30-s1",
+  "schema": "review-panel-resolution/1",
+  "template_id": "decide-eval-solo-t1b",
+  "template_sha256": "84c29d352606d36b069c759e7e92761bf35f3a1f08de5bdfba46c1a3efcd2037",
+  "template_version": "1.0.0",
+  "tiers_sha256": "4d82a99ccb04a176c7baa288f6ea7e09a1aa2241277d2d3efa89b7c8db58c8c0",
+  "tiers_version": "1.4.0"
+}
diff --git a/.dev/decide-eval/studies/owner30-s1/resolved/v0-t3.json b/.dev/decide-eval/studies/owner30-s1/resolved/v0-t3.json
new file mode 100644
index 000000000..000ca32a0
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s1/resolved/v0-t3.json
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
+  "run_id": "owner30-s1",
+  "schema": "review-panel-resolution/1",
+  "template_id": "decide-eval-solo-t3",
+  "template_sha256": "82eb7d989daefb7e3eff4805f0ab2d20e696517bfdfce9bebdb718f90f93c812",
+  "template_version": "1.0.0",
+  "tiers_sha256": "4d82a99ccb04a176c7baa288f6ea7e09a1aa2241277d2d3efa89b7c8db58c8c0",
+  "tiers_version": "1.4.0"
+}
diff --git a/.dev/decide-eval/studies/owner30-s1/study.json b/.dev/decide-eval/studies/owner30-s1/study.json
new file mode 100644
index 000000000..fa2040d60
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s1/study.json
@@ -0,0 +1,12 @@
+{
+  "study_id": "owner30-s1",
+  "n": 15,
+  "E": 15,
+  "repeats": 3,
+  "proxy_slots": 3,
+  "supersedes": null,
+  "judges": [
+    {"id": "J1", "model": "gpt-6-luna", "effort": "high"},
+    {"id": "J2", "model": "muse-ember-1.1", "effort": "high"}
+  ]
+}
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-freeze.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-freeze.md
new file mode 100644
index 000000000..c9a3af2f5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-freeze.md
@@ -0,0 +1,18 @@
+# Study 1 freeze (Task 16)
+
+Date: 2026-12-19. Numbers, opaque ids and model names only.
+
+- Study id: `owner30-s1`. Freeze root prefix: `1b8a76f599a4...` (group hashes: cases `10534642...`, scorers `31d912c0...`).
+- Counts: n 15 (`c01` to `c15`; `c16` dropped in Task 14), E 15, arms 5, judges 2 (`gpt-6-luna`, `muse-ember-1.1`, both effort `high`), repeats 3, proxy slots 3. Exclusion counts in `freeze.json` come from the private `excluded.jsonl` (rule ids only).
+- Arms (none removed; `lr0-smoke.md` lists no removed arm), resolved models:
+  - `v0-t1b`: `claude-sonnet-5-5`
+  - `v0-t3`: `glm-5.4`
+  - `panel-wonsol`: `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`
+  - `panel-small3` (chair = first seat): `claude-haiku-5-5`, `glm-5.4`, `qwen4-max` (none of class gpt or muse)
+  - `panel-small2`: `glm-5.4`, `qwen4-max`
+- Judge-call bound: 152 = 4 x 38, where 38 is the sum of C(m_c, 2) over the 15 cases: 5 two-option cases (5), 9 three-option cases (27), 1 four-option case `c12` (6). The n = 16 figure was 156; the dropped `c16` was a two-option case (4 fewer calls).
+- Acceptable-loss margin: none stated.
+- `analysis-plan.md` holds bootstrap seed 917, 0.9 comparable, 0.10 unresolved, 0.5 equal share, minimum split 6, `wide_margin_bad_ratio: 0.75`, `wide_margin_consistency: "no lower"` with the plan's sentence, and the FR-A-079 comparisons.
+- Checks: `tests/review/decide` 1058 passed before the freeze; ruff passed; freeze exit 0; pre_guard hits 0; leak-guard exit 0 (298 staged files, 30 private sources, 0 hits); verify exit 0. `freeze.json` has no absolute path, no URL and no free text: its strings are hashes, opaque ids and file ids, the schema, study id, timestamps and version strings.
+- Not yet done: the commit and `verify --require-committed` (the coordinator runs them; see `t16-commit-request.md`).
+- Code changed: none.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t16-commit-request.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t16-commit-request.md
new file mode 100644
index 000000000..ad259d764
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t16-commit-request.md
@@ -0,0 +1,40 @@
+# Task 16 commit request (for the coordinator; the implementer holds no commit grant)
+
+Freeze root prefix: `1b8a76f599a4...` (study `owner30-s1`, frozen 2026-12-19T20:20:33Z).
+The study folder is already staged (`git add .dev/tasks .dev/decide-eval/studies/owner30-s1` was run; leak-guard exit 0 and verify exit 0 on that staged state).
+
+Run from `/home/coder/workspaces/worktrees/IronClaude/issue-917`, on the feature branch:
+
+```bash
+git add .dev/tasks .dev/decide-eval/studies/owner30-s1
+git commit -m "chore(decide-eval): freeze study owner30-s1 hash-only manifest (Refs #917)
+
+Co-Authored-By: Claude Code <noreply@anthropic.com>"
+```
+
+Then, after the commit:
+
+```bash
+uv run superclaude review decide eval verify --study .dev/decide-eval/studies/owner30-s1 --require-committed
+git log -1 --format=%cI -- .dev/decide-eval/studies/owner30-s1/freeze.json
+```
+
+Expected: verify exits 0; the log time is earlier than the first scored call of Task 18.
+
+Do not edit anything under `.dev/decide-eval/studies/owner30-s1/` or any frozen scorer module before Task 18: an edit means a new freeze.
+
+Files of the study folder to be committed (repo-relative, 9 files):
+
+- `.dev/decide-eval/studies/owner30-s1/study.json`
+- `.dev/decide-eval/studies/owner30-s1/arms.json`
+- `.dev/decide-eval/studies/owner30-s1/analysis-plan.md`
+- `.dev/decide-eval/studies/owner30-s1/freeze.json`
+- `.dev/decide-eval/studies/owner30-s1/resolved/v0-t1b.json`
+- `.dev/decide-eval/studies/owner30-s1/resolved/v0-t3.json`
+- `.dev/decide-eval/studies/owner30-s1/resolved/panel-wonsol.json`
+- `.dev/decide-eval/studies/owner30-s1/resolved/panel-small3.json`
+- `.dev/decide-eval/studies/owner30-s1/resolved/panel-small2.json`
+
+Also staged under `.dev/tasks` (the plan package and its artifacts, as always).
+
+Note: the working tree also shows ` M docs/testing/release/G03-review-reflect.md` (unstaged). Task 16 did not touch it; do not include it in this commit.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t16-freeze.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t16-freeze.log
new file mode 100644
index 000000000..4345de9b6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t16-freeze.log
@@ -0,0 +1,29 @@
+Task 16 freeze log (2026-12-19). Hashes, counts and exit codes only.
+
+$ uv run superclaude review decide eval freeze --study .dev/decide-eval/studies/owner30-s1
+exit=0
+stdout (one JSON line; hash values only, cut after the root and the study id):
+  study_id=owner30-s1 root=1b8a76f599a42fb950d95745e0cde013c792b6ed709ebba40b7da0ed986809a4
+  keys: study_id, root, group_hashes (cases, scorers), arm_hashes (5 arms), items (count)
+
+$ uv run python /tmp/reflect-917/ir2/pre_guard.py
+exit=0   private sources: 30   hits: 0
+
+$ git check-ignore -v .dev/decide-eval/studies/owner30-s1/freeze.json
+exit=1 (not ignored)
+
+$ git add .dev/tasks .dev/decide-eval/studies/owner30-s1
+exit=0 (staged only; nothing committed)
+
+$ uv run superclaude review decide eval leak-guard --study <private study root of owner30-s1>
+exit=0
+leak-guard: 298 staged file(s), 30 private source(s), 0 hit(s)
+(re-run after the four task artifacts were staged: first with the private path written in this log, 3 hit(s) exit 1 on
+ that path text only; after replacing it with a placeholder, final: 302 staged file(s), 30 private source(s), 0 hit(s), exit 0;
+ verify exit 0 again, same root; pre_guard hits 0)
+
+$ uv run superclaude review decide eval verify --study .dev/decide-eval/studies/owner30-s1
+exit=0
+verify ok root=1b8a76f599a42fb950d95745e0cde013c792b6ed709ebba40b7da0ed986809a4
+
+`--require-committed` has NOT been run: the coordinator commits first (see t16-commit-request.md).
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t16-test.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t16-test.log
new file mode 100644
index 000000000..ff7620994
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t16-test.log
@@ -0,0 +1,6 @@
+rc=pytest:0 ruff:0
+$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/review/decide -v -q   (run before the freeze)
+1058 passed in 61.50s
+$ uv run ruff check src/superclaude/cli/review tests/review/decide
+All checks passed!
+No source or test file was changed in Task 16.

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
