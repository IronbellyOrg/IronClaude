b91b4aec1f88b02b9633dbff736fac15e0416836
Review one task for spec compliance.

Task brief: ## Task 14: Run the case audits (LR-1)

Depends on: Task 12, Task 13

Run `uv run superclaude review decide eval case-audit --study ~/.local/share/superclaude/decide-eval/owner30-s1` on the 16 cases of the study and the 3 development cases (about 38 calls, plus retries; their rows go under `preflight/`). Write `./artifacts/case-audit-summary.md` with audit pass counts, the dropped case ids and why (rule ids only), and the recount of E. When fewer than 16 cases survive (12 to 15, k survivors), make the limits text for k by the method of Task 5 (`data/limits-text-n<k>.md`, its copy `section-10-n<k>.md` in `.dev/issues/917/tracks/track-a/`, and `./artifacts/limits-n<k>-changes.md`) and run `uv run pytest tests/review/decide/eval/test_report.py -v`.

Acceptance criteria:
- `./artifacts/case-audit-summary.md` records 16 audited cases and 3 audited development cases, the dropped cases with rule ids, and the recount of E, with numbers and rule ids only; `leak-audit.json` exists in the private study root and in the pilot root; the case folder of the study holds exactly the surviving cases.
- With 12 or more survivors the task completes (and, for fewer than 16, the limits text of k exists and the report tests pass); with fewer than 12 it ends with one `DECISION NEEDED:` line and no later task starts; `eval leak-guard --study ~/.local/share/superclaude/decide-eval/owner30-s1` [R2-M5] on a staged copy of the committed artifacts exits 0.

AC ids (in the order of the Acceptance criteria list): T14.AC1, T14.AC2

Notes for the reviewer (facts of this run; verify them, do not trust them):
- Task 14 is a live run (LR-1) under the paid-run Ruling line of Task 12 in the ledger (last lines of progress.md). Its evidence is private and sits outside every checkout, in the private data root (the folder `~/.local/share/superclaude/decide-eval/`, written out in full path form in the artifact `case-audit-summary.md`). You MAY read in that private root: the structured files `owner30-s1/leak-audit.json` and `owner30-s1-pilot/leak-audit.json`, the folder listing of `owner30-s1/cases/`, `owner30-s1/dropped/` and `dev/cases/` (names only), and the call folders under `owner30-s1/preflight/` ONLY to count them and read their status/exit fields. You must NOT open any key file, request file, comments.json, raw reply, prompt input or excerpt, and your report must not quote any text from them (the repository is public).
- The first run of the command ended `E-FREEZE-ROOT` with no model call because the LR-0 smoke run-state was still in `preflight/`; the implementer moved `run-state.json`, `run.log` and `departures.md` into `preflight/_lr0-supervisor/` (nothing deleted). Check that this is stated in the artifact and that the LR-0 call folders were left alone.
- After the run, the leak guard first exited 1 on three EARLIER Task 12 artifacts (lr0-smoke.md and the saved prompts retries/T12/prompt-1-1.md and prompt-1-2.md): they contained an absolute path to the private root that happens to share a 6-word sequence with the invented dev keys. I (the parent) replaced those path phrases with `<private work folder>` and `<private study root>` in those three files by sed (they are in the touched files; this is the only change to them). The guard now exits 0 (see t14-leak-guard.log). Judge whether that edit changes any statement those files make, and whether the saved prompts still serve as the record of what the reviewer saw (a redaction of a path phrase is noted in T11 notes as a precedent).
- Survivors are 15 of 16 (c16 dropped by rule E-MAP). The plan text for fewer than 16 survivors asks for limits text for k. Check the n = 15 figures against src/superclaude/cli/review/decide/eval/stats.py, the two new data files being byte-identical, the report tests, and that no other n=16 or n=30 file was touched.
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: b91b4aec1f88b02b9633dbff736fac15e0416836
Diff against the start snapshot: diff --git a/.dev/issues/917/tracks/track-a/section-10-n15.md b/.dev/issues/917/tracks/track-a/section-10-n15.md
new file mode 100644
index 000000000..497dec6c3
--- /dev/null
+++ b/.dev/issues/917/tracks/track-a/section-10-n15.md
@@ -0,0 +1,21 @@
+**It can show:**
+- A large difference between two arms. With the paired sign test, 6 cases going one way and none the other gives p = 0.031; 8 to 1 gives p = 0.039; 9 to 1 gives p = 0.021. Only when most of the cases where two arms differ go the same way does a difference register.
+- Gross failure: an arm whose not-worse rate is far below the baseline's, or whose format failure rate is high.
+- Whether an arm that differs from the owner tends to be judged better or worse, when that happens at least 6 to 9 times one way.
+- Stability: how often an arm's three repeats agree.
+
+**It cannot show:**
+- Equivalence. "NOT SHOWN WORSE" means no difference was detected, not that none exists; with fewer than 6 cases differing in direction it prints as UNINFORMATIVE (FR-A-077). The width of a single rate's interval at n = 15 is about ±0.23 at 8 of 15 (0.30 to 0.75) and the interval for 10 of 15 is 0.42 to 0.85; two arms 2 or 3 cases apart cannot be told apart. A 7 to 1 split gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039.
+- That a judge's "better" is truly better. Two small judges are a signal, checked by probes and by the `later_reversed` cases, not ground truth; Zheng et al. put a strong judge's agreement with humans at about 80 percent (research-deep, finding 2).
+- Truth: the owner may have been wrong; agreement is a parity measure, and "better or worse" is one judge pair's opinion. The two judges' agreement and flip rates are reported so the reader can weigh it.
+- Whether a decision turned out well later: the judge sees only pre-cutoff context, so it judges the decision on what was known (ex ante), by design, to avoid hindsight.
+- Context gathering. Arms receive the context inlined (FR-A-050); in real use v0 and the pipeline must find their own sources. The eval measures deciding from given evidence, not collecting it.
+- Generality beyond this owner and this repository, or beyond decisions that were documented before they were made (outside-information cases are excluded, E7).
+- Small differences in tokens or time as a cost of quality: they are reported, not weighed.
+- Batched use: every eval request holds one decision, while real runs send 5 to 40.
+- Shared judge errors: one cached verdict serves every arm that chose the same options, so arms share judge mistakes by design and results are not independent samples of judge noise.
+- The write-up: the judge compares the picks as option texts, not the rationales.
+- Serving as deployed: substituted calls are INVALID, so an outcome covers models served as requested (each arm's substitution rate is printed).
+- Interactive v0: the eval runs v0 fresh and tool-free on pasted context, while interactive v0 gathers its own (FR-A-019).
+
+**Too small to call:** any per-arm rate difference under about 0.20 (3 cases of 15); any `b`, `w`, `e` rate when the repeat's differing count is below 10 (counts only, FR-A-073); any paired difference whose discordant cases split less lopsidedly than the thresholds above. At n = 15 a paired comparison needs at least 6 discordant cases to reach p below 0.05 at all; the least lopsided split that does, by discordant total from 6 to 15, is 6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2 and 12-3.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-audit-summary.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-audit-summary.md
new file mode 100644
index 000000000..5e07e7075
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-audit-summary.md
@@ -0,0 +1,56 @@
+# Case audit summary (Task 14, LR-1)
+
+Date: 2026-12-19. Numbers, opaque case ids and rule ids only. No case text, option text, key quote or
+reader reply appears here. These are preflight calls, not scored. Model: `claude-haiku-5-5`, tool-free,
+through the shared launch builder.
+
+## Command
+
+`uv run superclaude review decide eval case-audit --study ~/.local/share/superclaude/decide-eval/owner30-s1`
+
+- First attempt: exit 1, `E-FREEZE-ROOT` after 1 second, no call made. Cause: `preflight/run-state.json` in
+  the study root still held the LR-0 smoke run (freeze_root `preflight-lr0`) and the audit supervisor uses
+  freeze_root `case-audit`. Fix: the three LR-0 supervisor files (`run-state.json`, `run.log`,
+  `departures.md`) were MOVED, not deleted, to `preflight/_lr0-supervisor/` in the private study root; the
+  LR-0 call folders were not touched. No process held the lock.
+- Second attempt: exit 0, elapsed 43 seconds. Last stdout line: `case-audit ok: 15 study cases survive`.
+
+## Audit counts
+
+| Set | Audited | Passed | Dropped | Unaudited | Survivors |
+|---|---|---|---|---|---|
+| Study cases (c01 to c16) | 16 | 15 | 1 | 0 | 15 |
+| Development cases (c01 to c03, pilot root) | 3 | 3 | 0 | 0 | 3 |
+
+- Dropped study case: `c16`, rule id `E-MAP` (the mapping reader did not agree with `human_option_id`). Its
+  leak reader result was clean (no key option named, no quote). Its files were moved to `dropped/c16/` in the
+  private study root, in all four groups (`cases`, `excerpts`, `keys`, `requests`). No replacement.
+- Leak reader (`E-LEAK-READER`): 0 cases failed. Mapping reader: 1 disagreement (`c16`), 18 agreements.
+- Reader said something is missing: 16 of 16 study cases and 3 of 3 development cases (a count only).
+- Recount of E (eligible past decisions): before 16, after 15. Development cases: before 3, after 3.
+- The study `cases/` folder holds 15 public files (the survivors); `dev/cases/` holds 3.
+- `leak-audit.json` (`complete` true) exists in the study root `owner30-s1` and in the pilot root
+  `owner30-s1-pilot`.
+
+## Calls
+
+| Root | Valid | Invalid | Retries |
+|---|---|---|---|
+| Study | 32 (16 leak reader, 16 mapping reader) | 0 | 0 |
+| Development | 6 (3 leak reader, 3 mapping reader) | 0 | 0 |
+| Total | 38 | 0 | 0 |
+
+All 38 calls were VALID on attempt 1 (counted from `preflight/run-state.json` in each root). Elapsed time
+of the live run: 43 seconds.
+
+## Consequence for the next tasks
+
+15 study cases survive, so the study `n` becomes 15 (the freeze needs `study.json` `n` = the number of case
+files; that file is built in Task 16). The limits text for n = 15 was made: see
+`limits-n15-changes.md` in this folder.
+
+## Where the private files are
+
+The dropped case files are under `dropped/c16/` in the private study root
+`~/.local/share/superclaude/decide-eval/owner30-s1/`. The audit rows are under `preflight/<case id>/` in that
+root and in the pilot root. Nothing from those folders is copied into a checkout.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/limits-n15-changes.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/limits-n15-changes.md
new file mode 100644
index 000000000..f892d0a69
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/limits-n15-changes.md
@@ -0,0 +1,34 @@
+# Limits text at n = 15: what changed and why (Task 14)
+
+Files: `src/superclaude/cli/review/decide/eval/data/limits-text-n15.md` and
+`.dev/issues/917/tracks/track-a/section-10-n15.md` (byte-identical). Made by the method of
+`limits-n16-changes.md` (Task 5). The n = 30 and n = 16 files are untouched. Numbers and rule ids only.
+Reason for n = 15: the case audits left 15 of 16 study cases (one dropped, rule id `E-MAP`).
+
+The n = 15 file differs from the n = 30 text only in lines 8 and 21 (the same two lines as n = 16).
+
+## Changed figures
+
+| # | Where | n = 16 text | n = 15 text | Computation |
+|---|---|---|---|---|
+| 1 | "Equivalence." bullet, interval width | about ±0.22 at 8 of 16 (0.28 to 0.72) | about ±0.23 at 8 of 15 (0.30 to 0.75) | `stats.wilson(8, 15)` = 0.301 to 0.752; half-width 0.2254, printed 0.23; 8 is round(15 / 2) |
+| 2 | same bullet, second interval | the interval for 11 of 16 is 0.44 to 0.86 | the interval for 10 of 15 is 0.42 to 0.85 | `stats.wilson(10, 15)` = 0.417 to 0.848; 10 of 15 (0.67) is the counterpart of 20 of 30 |
+| 3 | "Too small to call", rate gap | about 0.20 (3 cases of 16) | about 0.20 (3 cases of 15) | round(0.20 x 15) = 3 |
+| 4 | "Too small to call", last sentence | totals 6 to 16, ends 12-3 and 13-3 | "At n = 15 ... by discordant total from 6 to 15, is 6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2 and 12-3." | `stats.min_split(total)` for total 6 to 15; `stats.min_split(5)` is None, so 6 stays the floor |
+
+## Kept figures
+
+Every sign-test p value, the "6 discordant cases" floor, the "at least 6 to 9 times one way" range, the
+FR-A-073 differing-count rule and the sentence "two arms 2 or 3 cases apart cannot be told apart" are
+unchanged: none of them takes n as an input. At n = 15 a gap of 2 or 3 cases is 0.13 to 0.20, inside the
+±0.23 width of figure 1, so the last claim still holds.
+
+## Code and tests
+
+No code changed: `report.limits_file(n)` finds `limits-text-n<n>.md` by name and `limits_heading(15)` gives
+"What the eval can and cannot show at n = 15". Tests added to `tests/review/decide/eval/test_report.py`:
+`test_n15_limits_file_is_pinned_and_served`, `test_n15_text_figures_are_recomputed_with_the_stats_module`,
+`test_n15_text_differs_from_the_n30_text_only_in_the_two_n_dependent_lines`, and a `(15, 3)` case in
+`test_the_range_sentence_gives_the_case_count_of_the_studys_n`. The existing
+`test_every_packaged_n_text_equals_its_section_10_file` covers the copy. sha256 of the n = 15 file:
+`9817936c371ce30b43f6b4595b5551d4a46fd9ae87c145f35ae5d2a394658594`.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md
index 22a5daaa9..3b1dcb6c4 100644
--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md
@@ -21,7 +21,7 @@ Date of the run: 2026-12-19 (first run) and the fix pass of the same day. Number
 - Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
 - Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
 - Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
-- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
 
 ## Where the upstream comes from (unverified item: upstream source)
 
@@ -151,7 +151,7 @@ Formula: 624 x p90 / 3. The arm-by-model mix is not frozen yet, so two bounds ar
 ## Interactive run of `/sc:decide` (installed command)
 
 - `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
-- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
 - `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.
 
 ## Unverified items of the design
@@ -168,7 +168,7 @@ Limits of the isolation evidence: the positive control used a `CLAUDE.md`, one s
 
 ## Evidence file names
 
-All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
 
 ## Departures and removed arms
 
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T12/prompt-1-1.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T12/prompt-1-1.md
index 68c8e884f..f3dc03a5a 100644
--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T12/prompt-1-1.md
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T12/prompt-1-1.md
@@ -51,10 +51,10 @@ index 000000000..e99c4db02
 +- Command shape of every call: `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --tools "" --effort high` (printed from `ClaudeProcess.build_command`).
 +- Effort: `high` for all nine models (the plan's explicit effort; `glm-5.4` is never `medium`).
 +- Isolation mode: the private-HOME fallback (`--isolation home`, the default): private HOME under the call's scratch folder, XDG folders and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id. `--bare` was not tried (the plan allows either; the private HOME works).
-+- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
++- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
 +- Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
 +- Prompts: synthetic invented text only. Per model: one tiny check prompt (405 bytes), two case-sized prompts (100,334 and 100,483 bytes).
-+- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
++- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
 +
 +## Where GW_PROXY_UPSTREAM comes from (unverified item: upstream URL source)
 +
@@ -124,7 +124,7 @@ index 000000000..e99c4db02
 +## Interactive run of `/sc:decide` (installed command)
 +
 +- `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
-+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
++- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
 +- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row has status `ok` and a valid option id.
 +
 +## Unverified items of the design
@@ -141,7 +141,7 @@ index 000000000..e99c4db02
 +
 +## Evidence file names
 +
-+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
++All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
 +
 +## Departures and removed arms
 +
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T12/prompt-1-2.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T12/prompt-1-2.md
index cd6636cc7..50a5bda6e 100644
--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T12/prompt-1-2.md
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T12/prompt-1-2.md
@@ -56,7 +56,7 @@ index 000000000..22a5daaa9
 +- Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
 +- Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
 +- Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
-+- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
++- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
 +
 +## Where the upstream comes from (unverified item: upstream source)
 +
@@ -186,7 +186,7 @@ index 000000000..22a5daaa9
 +## Interactive run of `/sc:decide` (installed command)
 +
 +- `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
-+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
++- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
 +- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.
 +
 +## Unverified items of the design
@@ -203,7 +203,7 @@ index 000000000..22a5daaa9
 +
 +## Evidence file names
 +
-+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
++All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
 +
 +## Departures and removed arms
 +
@@ -448,15 +448,15 @@ index e99c4db02..22a5daaa9 100644
 +- Command shape of every call, new configuration (repeat and all future calls): `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --setting-sources user --tools "" --effort high` (`--bare` first when `--isolation bare` is chosen). Environment of the call: private HOME under the call's scratch folder, the four XDG variables and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id, and `CLAUDE_CODE_PLUGIN_DIRS` set to the empty string (it overrides the inherited value; the launching session exports it for its own inline plugin).
  - Effort: `high` for all nine models (the plan's explicit effort; `glm-5.4` is never `medium`).
 -- Isolation mode: the private-HOME fallback (`--isolation home`, the default): private HOME under the call's scratch folder, XDG folders and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id. `--bare` was not tried (the plan allows either; the private HOME works).
--- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
+-- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
 +- Isolation mode: the private-HOME fallback (`--isolation home`, the default). `--bare` was not tried (the plan allows either; the private HOME with the settings limit works).
 +- Working folder of a call: `<private root>/scratch/<call id>/cwd`, which sits under the owner's home tree. That placement is why the first run leaked (see "Isolation"); the new settings make it safe, so the folder was not moved.
 +- Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
  - Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
 -- Prompts: synthetic invented text only. Per model: one tiny check prompt (405 bytes), two case-sized prompts (100,334 and 100,483 bytes).
--- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
+-- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
 +- Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
-+- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
++- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
  
 -## Where GW_PROXY_UPSTREAM comes from (unverified item: upstream URL source)
 +## Where the upstream comes from (unverified item: upstream source)
@@ -606,7 +606,7 @@ index e99c4db02..22a5daaa9 100644
  ## Interactive run of `/sc:decide` (installed command)
  
  - `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
- - Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+ - Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
 -- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row has status `ok` and a valid option id.
 +- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.
  
@@ -630,8 +630,8 @@ index e99c4db02..22a5daaa9 100644
  
  ## Evidence file names
  
--All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
-+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+-All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
++All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
  
  ## Departures and removed arms
  
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t14-leak-guard.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t14-leak-guard.log
new file mode 100644
index 000000000..495fee82d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t14-leak-guard.log
@@ -0,0 +1 @@
+leak-guard: 279 staged file(s), 30 private source(s), 0 hit(s)
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t14-test.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t14-test.log
new file mode 100644
index 000000000..0510e501d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t14-test.log
@@ -0,0 +1,3 @@
+================== 1855 passed, 1 skipped in 62.25s (0:01:02) ==================
+All checks passed!
+rc=pytest:0 ruff:0
diff --git a/src/superclaude/cli/review/decide/eval/data/limits-text-n15.md b/src/superclaude/cli/review/decide/eval/data/limits-text-n15.md
new file mode 100644
index 000000000..497dec6c3
--- /dev/null
+++ b/src/superclaude/cli/review/decide/eval/data/limits-text-n15.md
@@ -0,0 +1,21 @@
+**It can show:**
+- A large difference between two arms. With the paired sign test, 6 cases going one way and none the other gives p = 0.031; 8 to 1 gives p = 0.039; 9 to 1 gives p = 0.021. Only when most of the cases where two arms differ go the same way does a difference register.
+- Gross failure: an arm whose not-worse rate is far below the baseline's, or whose format failure rate is high.
+- Whether an arm that differs from the owner tends to be judged better or worse, when that happens at least 6 to 9 times one way.
+- Stability: how often an arm's three repeats agree.
+
+**It cannot show:**
+- Equivalence. "NOT SHOWN WORSE" means no difference was detected, not that none exists; with fewer than 6 cases differing in direction it prints as UNINFORMATIVE (FR-A-077). The width of a single rate's interval at n = 15 is about ±0.23 at 8 of 15 (0.30 to 0.75) and the interval for 10 of 15 is 0.42 to 0.85; two arms 2 or 3 cases apart cannot be told apart. A 7 to 1 split gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039.
+- That a judge's "better" is truly better. Two small judges are a signal, checked by probes and by the `later_reversed` cases, not ground truth; Zheng et al. put a strong judge's agreement with humans at about 80 percent (research-deep, finding 2).
+- Truth: the owner may have been wrong; agreement is a parity measure, and "better or worse" is one judge pair's opinion. The two judges' agreement and flip rates are reported so the reader can weigh it.
+- Whether a decision turned out well later: the judge sees only pre-cutoff context, so it judges the decision on what was known (ex ante), by design, to avoid hindsight.
+- Context gathering. Arms receive the context inlined (FR-A-050); in real use v0 and the pipeline must find their own sources. The eval measures deciding from given evidence, not collecting it.
+- Generality beyond this owner and this repository, or beyond decisions that were documented before they were made (outside-information cases are excluded, E7).
+- Small differences in tokens or time as a cost of quality: they are reported, not weighed.
+- Batched use: every eval request holds one decision, while real runs send 5 to 40.
+- Shared judge errors: one cached verdict serves every arm that chose the same options, so arms share judge mistakes by design and results are not independent samples of judge noise.
+- The write-up: the judge compares the picks as option texts, not the rationales.
+- Serving as deployed: substituted calls are INVALID, so an outcome covers models served as requested (each arm's substitution rate is printed).
+- Interactive v0: the eval runs v0 fresh and tool-free on pasted context, while interactive v0 gathers its own (FR-A-019).
+
+**Too small to call:** any per-arm rate difference under about 0.20 (3 cases of 15); any `b`, `w`, `e` rate when the repeat's differing count is below 10 (counts only, FR-A-073); any paired difference whose discordant cases split less lopsidedly than the thresholds above. At n = 15 a paired comparison needs at least 6 discordant cases to reach p below 0.05 at all; the least lopsided split that does, by discordant total from 6 to 15, is 6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2 and 12-3.
diff --git a/tests/review/decide/eval/test_report.py b/tests/review/decide/eval/test_report.py
index bba228aec..1329ac594 100644
--- a/tests/review/decide/eval/test_report.py
+++ b/tests/review/decide/eval/test_report.py
@@ -28,6 +28,7 @@ PLANT_REASON = "PLANTED-REASON the invented queue is full of invented items."
 PLANT_RATIONALE = "PLANTED-RATIONALE the invented arm preferred the invented small queue."
 LIMITS_SHA256 = "b1afad7516d4a6c4e4335d59f44acc936e56b581054bda5aff2a0594d0ef4c7d"
 LIMITS_N16_SHA256 = "2cdc903199a38f952a5b1d8ed8573b73ad95c9a5c7637722d74c135db5dafe46"
+LIMITS_N15_SHA256 = "9817936c371ce30b43f6b4595b5551d4a46fd9ae87c145f35ae5d2a394658594"
 TRACK_A = Path(__file__).resolve().parents[4] / ".dev/issues/917/tracks/track-a"
 REQUIREMENTS = TRACK_A / "merged-requirements.md"
 SIX_CASE_N = 6  # the shared synthetic study has six cases; its text is the n = 30 text
@@ -285,6 +286,35 @@ def test_n16_text_differs_from_the_n30_text_only_in_the_two_n_dependent_lines():
         assert sentence in n16_text()
 
 
+def test_n15_limits_file_is_pinned_and_served():
+    raw = (report.DATA_DIR / "limits-text-n15.md").read_bytes()
+    assert hashlib.sha256(raw).hexdigest() == LIMITS_N15_SHA256
+    assert report.limits_file(15) == "limits-text-n15.md"
+    assert report.limits_heading(15) == "What the eval can and cannot show at n = 15"
+
+
+def test_n15_text_figures_are_recomputed_with_the_stats_module():
+    text = report.limits_text(15)
+    lo, hi = stats.wilson(8, 15)
+    assert f"is about ±{(hi - lo) / 2:.2f} at 8 of 15 ({lo:.2f} to {hi:.2f})" in text
+    lo, hi = stats.wilson(10, 15)
+    assert f"the interval for 10 of 15 is {lo:.2f} to {hi:.2f};" in text
+    assert f"under about 0.20 ({round(0.20 * 15)} cases of 15);" in text
+    assert stats.min_split(5) is None
+    parts = [f"{a}-{b}" for a, b in (stats.min_split(total) for total in range(6, 16))]
+    assert parts == ["6-0", "7-0", "8-0", "8-1", "9-1", "10-1", "10-2", "11-2", "12-2", "12-3"]
+    assert "by discordant total from 6 to 15, is " + ", ".join(parts[:-1]) + " and " + parts[-1] in text
+    assert "needs at least 6 discordant cases" in text
+
+
+def test_n15_text_differs_from_the_n30_text_only_in_the_two_n_dependent_lines():
+    old, new = report.limits_text(30).split("\n"), report.limits_text(15).split("\n")
+    assert len(old) == len(new)
+    assert [i for i, (a, b) in enumerate(zip(old, new, strict=True)) if a != b] == [7, 20]
+    for line in new:
+        assert "n = 30" not in line and "of 30" not in line and "n = 16" not in line
+
+
 def test_n16_study_reports_the_n16_text_under_the_n16_heading(tmp_path):
     study, committed = with_n(tmp_path / "s16", 16)
     text = n16_text()
@@ -324,7 +354,7 @@ def test_a_temporary_data_folder_with_an_n13_text_serves_n13(tmp_path, monkeypat
         assert f"{heading}\n\n{invented.rstrip()}\n" in body, name
 
 
-@pytest.mark.parametrize(("n", "cases"), [(30, 6), (16, 3)])
+@pytest.mark.parametrize(("n", "cases"), [(30, 6), (16, 3), (15, 3)])
 def test_the_range_sentence_gives_the_case_count_of_the_studys_n(tmp_path, n, cases):
     study, committed = with_n(tmp_path / f"r{n}", n, range_flag=True)
     sentence = (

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
