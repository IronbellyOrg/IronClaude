<!-- trimmed 2026-12-22 from 1375 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T16/prompt-1-1.md -->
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
Diff against the start snapshot: [trimmed: 52-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s1/analysis-plan.md]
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
[trimmed: 836-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s1/freeze.json]
[trimmed: 54-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s1/resolved/panel-small2.json]
[trimmed: 82-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s1/resolved/panel-small3.json]
[trimmed: 63-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s1/resolved/panel-wonsol.json]
[trimmed: 36-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s1/resolved/v0-t1b.json]
[trimmed: 35-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s1/resolved/v0-t3.json]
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
[trimmed: 46-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t16-commit-request.md]
[trimmed: 35-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t16-freeze.log]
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
