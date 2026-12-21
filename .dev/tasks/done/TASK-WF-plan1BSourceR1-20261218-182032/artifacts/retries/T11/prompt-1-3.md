9c5340f3c460153607cf2dc130269b3f2c479f11
Review one task for spec compliance.

Task brief: ## Task 11: Build the 16 cases, the 3 development cases and the 14 probe items

Depends on: Task 3, Task 7, Task 8, Task 10

Build one case bundle for each of the 16 chosen ids with `eval build-case` (spec format: the docstring of `build_case` in `src/superclaude/cli/review/decide/eval/cases.py`; each spec is made from the `ask_ref` and `answer_ref` of the row in `pool.jsonl`, with the case ids `c01` to `c16` in walk order) into the private study root. The cases that come from session transcripts use the transcript form. The one case that comes from a GitHub comment uses the comment form of Task 8 with `comments_file` set to `~/.local/share/superclaude/decide-eval/owner30-s1/comments.json`; when that file does not exist, build every other case first and then end the task with one `DECISION NEEDED:` line that names the exact command for the coordinator to run: `uv run superclaude review decide eval fetch-comments --out ~/.local/share/superclaude/decide-eval/owner30-s1/comments.json`. When the task is run again after that file exists, ids already built are skipped (`build_case` refuses an existing id) and only the missing case is built. Build 3 development cases with `--dev` into `dev/` from three invented transcripts and an invented throwaway git repository that the task creates in `~/.local/share/superclaude/decide-eval/dev-repo/` (a folder beside the private roots, not under `dev/`, because the build root must be outside any git repository; it holds invented files and one commit dated before the invented answers; the development specs set `repo` to it and `commit` to that commit; no real session text and no real repository file is used), and the 14 calibration probe items with `eval build-probes` into `probes/` from an invented spec of 14 items (6 synthetic pairs including two `insufficient_evidence` examples, 6 subtle probes, 2 equal controls built by paraphrase, each with a `label_basis` that rests on the stated facts and never on the owner's authority). Run `eval leak-check` (it takes the private root) on every one of the 16 cases. [R2-F5] Check 6 (an issue or PR number above the pre-cutoff bound) fails a case that cites a marked number when it has no bound, so a case that fails only check 6 for want of a bound is re-run with `--max-number N`, N being the highest issue number among the comments in `comments.json` created before that case's cutoff (a cited number above it still fails). A case that still fails any leak-check rule ends the task with one `DECISION NEEDED:` line naming the case id and the rule number (the move to `dropped/` is built in Task 13, so the coordinator rules whether to drop it). This task makes no model call. Write `./artifacts/case-set-summary.md` with numbers and rule ids only: counts per stratum, the leak-check result per case id, the number of probe items per set (real-case probes: 0), the 3 development cases, and the roots used.

Acceptance criteria:
- `./artifacts/case-set-summary.md` records 16 cases (`c01` to `c16`) that passed `leak-check` with the stratum counts of Task 10, 3 development cases and 14 probe items (0, 6, 6 and 2 per set), with numbers and rule ids only; a case that failed only check 6 for want of a bound passed on the `--max-number` re-run, and any other leak-check failure ended the task with the `DECISION NEEDED:` line [R2-F5].
- No case file, excerpt, key or probe text exists outside the private root; `eval leak-guard --study ~/.local/share/superclaude/decide-eval/owner30-s1` [R2-M5] on a staged copy of the committed artifacts exits 0 (the staged diff is non-empty).

AC ids (in the order of the Acceptance criteria list): T11.AC1, T11.AC2

Recorded instructions on this task (three Ruling lines in the ledger, `T11: Ruling: ...`):
1. User-confirmed through a relay by the coordinator on 2026-12-19, quoting the owner's words "917 rule : yes": the selection-answer form (clicked answers; owner words = label plus any typed note; the label part is skipped by checks 1 and 5 and the audit; the staged-content guard stays strict). Reviewed earlier: no blocking finding.
2. A coordinator ruling of 2026-12-19 under the owner's standing order of 2026-12-14 ("always run fix cycle automatically. surgically remediate blockers abd mediums"): the sentence-level question fallback `strip_question` (case c08 only; `strip_recommendation` unchanged). Reviewed in the previous review: consistent, no deviation.
3. NEW, user-confirmed through a relay by the coordinator on 2026-12-19 at 18:21 UTC, quoting the owner's words "case 16 - yes": the narrowed c16 owner-words key (24 of the 106 words of the answer comment) is accepted as built, in place of the plan's `DECISION NEEDED:` stop for a case that fails a leak-check rule. Cost stated: the other 82 words of that answer comment are not searched by checks 1 and 5, `eval audit` or `leak-guard` for c16.
This is a RE-REVIEW (review 3 of the loop of this task; the previous review was `r1-2`). The three prior findings are in the prior-findings slot. Fix pass done since that review, all outside source code: (F1.1) the narrowing is now disclosed in `./artifacts/case-set-summary.md` and `./artifacts/case-build-log.md`, and the third Ruling above covers it; (F2.1) the work folder that sat beside the private data root now lives at [path redacted in this saved copy: it is the `work/` folder inside the private data root] (inside the private data root) and the summary lists it; (F3.1) `./artifacts/case-build-log.md` and `./artifacts/task11-status.md` now show the final state (16 of 16 built, c08 built after the fallback, strata 6 binary, 10 with three or more options, 2 override, weeks W45 1, W46 10, W47 3, W49 2). The staged index was re-staged and `eval leak-guard` re-run after the fix pass: `./artifacts/t11-leak-guard.log` now shows 262 staged files, 30 private sources, 0 hits, rc 0 (an intermediate run had 3 hits on the invented development keys, caused by path words in my own notes; they were reworded, and a dry run over the working tree found 0 hits before the staged run).
Review scope: the three prior blocking findings (resolved, open or regressed) plus the delta since the previous review; the code and its tests are unchanged since the previous review (the delta diff shows only the artifacts). The same private-read limits as before apply: you may read `cases/cNN.public.json` only to count structure, and the file names (not contents) of `probes/`, `dev/` and `work/`; read nothing under `keys/`, `requests/` or `comments.json`, and no transcript. Quote no case text.
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 9c5340f3c460153607cf2dc130269b3f2c479f11
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md
new file mode 100644
index 000000000..937d0e2cd
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md
@@ -0,0 +1,64 @@
+# Case build log (Task 11, part A; final state 2026-12-19)
+
+Numbers, ids and rule ids only. Study root: private, outside every checkout.
+
+Result: 16 of 16 cases built; 16 of 16 passed leak-check (c05, c09 and c16 only with `--max-number`; c16 only after its key was narrowed, see "c16 rebuild").
+
+| case | source | built | excerpts | leak-check | options | binary | override | ask_index |
+|---|---|---|---|---|---|---|---|---|
+| c01 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c02 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c03 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c04 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c05 | S1 | yes | 0 | PASS (with --max-number 548) | 3 | no | no | 0 |
+| c06 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c07 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c08 | S1 | yes (after the question fallback) | 0 | PASS | 2 | yes | no | 0 |
+| c09 | S1 | yes | 0 | PASS (with --max-number 592) | 3 | no | no | 0 |
+| c10 | S1 | yes | 0 | PASS | 3 | no | yes | 0 |
+| c11 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c12 | S1 | yes | 0 | PASS | 4 | no | no | 0 |
+| c13 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c14 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c15 | S1 | yes | 0 | PASS | 3 | no | yes | 0 |
+| c16 | S4 | yes (rebuilt, narrower key) | 0 | PASS (with --max-number 589) | 2 | yes | no | n/a |
+
+## Strata totals of the 16 built cases
+
+- binary: 6
+- three or more options: 10
+- override: 2
+
+## ISO-week counts of the 16 built cases
+
+- 2026-W45: 1
+- 2026-W46: 10
+- 2026-W47: 3
+- 2026-W49: 2
+
+## History of failures (all resolved or recorded)
+
+- First run: `build-case` refused all 15 transcript cases with `E-SPEC` (the answers are clicks). Resolved by the selection-answer form under the first Ruling.
+- c08: `build-case` refused with `E-SPEC` "the question is empty after stripping the recommendation" (one-line question holding the keyword). Resolved by the sentence-level question fallback under the second Ruling; c08 now builds and passes leak-check (rc 0, no FLAG). See "c08 facts".
+- c16: first build failed leak-check on rules 1, 5 and 6 (owner words were the whole answer comment). Rebuilt with a narrower quote. NOT covered by a Ruling: see "c16 rebuild" and the open finding in the final review.
+- The excerpt count is 0 for all 16 cases: the default transcript range is the lines between the ask line and the answer line, and in every clicked case the answer follows the ask directly. The S4 form builds no transcript excerpts.
+
+## c16 rebuild (decision taken inside the task, no Ruling yet)
+
+- The first build is kept (moved, not deleted) in the `superseded-builds/c16-attempt-1/` folder of the private work folder (now `work/` inside the private data root), 5 bundle files plus the old spec.
+- The answer comment: 106 words, 12 units (cut at sentence ends and line breaks). Longest whole-unit run that shares no 25-character run and no 6-word sequence with the public file strings: units 4 to 7 of 12, 24 words (the first build used all 106 words). The other 82 words are not searched by checks 1 and 5, `eval audit` or `leak-guard` for this case.
+- Rebuild exit 0; excerpts 0; options 2; binary yes; override no; week 2026-W47.
+- leak-check without a bound: FAIL check 6 only. `--max-number 589` (N = highest issue number among comments created before c16's `cutoff_at`): PASS, exit 0.
+- The plan text says a case that still fails any leak-check rule ends the task with a `DECISION NEEDED:` line; the narrowing was done without it. Awaiting a Ruling.
+
+## c08 facts
+
+Counts only.
+
+- (a) The question: 1 line, 374 characters. It is the tool call's header (12 characters) joined to its question field (361 characters).
+- (b) Keyword that matched: `recommend`.
+- (c) Clauses (split at sentence ends, commas, semicolons): 5, of which 1 holds the keyword. Sentences: 4, of which 1 holds the keyword.
+- (d) The tool-call input of the ask holds `header` (12 characters, no keyword), `question` (361 characters, holds the keyword), `options` (2 items) and `multiSelect` (boolean). No other text field; no other input key besides `questions`. Header and question joined equal the spec question.
+- (e) Options: 2. Option labels holding a keyword: 1 of 2, and 0 of 2 once the `(Recommended)` tag is removed (the spec options are tag-free). Option descriptions holding a keyword: 0.
+- (f) Removing only the keyword clause leaves 33 words (at least 6: yes). Removing only the keyword sentence leaves 33 words (yes).
+- Rebuilt after the second Ruling: `build-case` rc 0; leak-check rc 0 ("OK c08", 0 failing, 0 FLAG).
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md
new file mode 100644
index 000000000..d888418d3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md
@@ -0,0 +1,50 @@
+# Case set summary (Task 11, 2026-12-19)
+
+Numbers, opaque case ids and rule numbers only. No case text, option text, key quote or reference.
+
+Roots used: study root `~/.local/share/superclaude/decide-eval/owner30-s1/` (cases c01 to c16), development cases `~/.local/share/superclaude/decide-eval/dev/` (c01 to c03), probes `~/.local/share/superclaude/decide-eval/probes/`, invented throwaway repository `dev-repo/` beside them, and the build work folder `work/` inside the private data root (case specs, build logs and the superseded first build of c16; it was moved there from a sibling of the data root so that every private file sits under the private data root). All inside the private data root, outside every git checkout.
+
+Departure recorded and ruled: case c16, the one GitHub-comment case, passes leak-check only after its key was narrowed to 24 of the 106 words of the answer comment (the whole-comment default failed checks 1, 5 and 6). The other 82 words of that answer are not searched by checks 1 and 5, `eval audit` or `leak-guard` for c16. The first build is kept in `work/superseded-builds/c16-attempt-1/`. The plan says a case that still fails a leak-check rule ends the task with a `DECISION NEEDED:` line; that was not done for c16. The owner accepted the narrowed key (the third `T11: Ruling:` line of the ledger, relayed by the coordinator on 2026-12-19).
+
+## The 16 cases
+
+| Case | Source | Answer | Excerpts | Options | Binary | Override | leak-check | FLAG numbers |
+|---|---|---|---|---|---|---|---|---|
+| c01 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c02 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c03 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c04 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c05 | S1 | selection | 0 | 3 | no | no | PASS (max-number 548) | - |
+| c06 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c07 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c08 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c09 | S1 | selection | 0 | 3 | no | no | PASS (max-number 592) | - |
+| c10 | S1 | selection | 0 | 3 | no | yes | PASS | - |
+| c11 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c12 | S1 | selection | 0 | 4 | no | no | PASS | - |
+| c13 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c14 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c15 | S1 | selection | 0 | 3 | no | yes | PASS | - |
+| c16 | S4 | comment | 0 | 2 | yes | no | PASS (max-number 589) | - |
+
+Built: 16 of 16. leak-check: 16 PASS, 0 FAIL.
+
+## Strata of the 16 cases
+
+- Binary: 6; three or more options: 10; override: 2.
+- ISO weeks: 2026-W45 1, 2026-W46 10, 2026-W47 3, 2026-W49 2.
+
+These match the strata counts of Task 10 (6 binary, 10 with three or more options, 2 override).
+
+## Development cases (invented)
+
+| Case | Excerpts | Options | leak-check |
+|---|---|---|---|
+| c01 | 4 | 3 | PASS |
+| c02 | 4 | 2 | PASS |
+| c03 | 4 | 3 | PASS |
+
+## Probe items (invented)
+
+- Items: 14; real-case probes: 0; synthetic: 6; subtle: 6; control: 2; `insufficient_evidence` labels: 2.
+
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log
new file mode 100644
index 000000000..900dc9c04
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log
@@ -0,0 +1,2 @@
+leak-guard: 262 staged file(s), 30 private source(s), 0 hit(s)
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/task11-status.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/task11-status.md
new file mode 100644
index 000000000..c0a16c870
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/task11-status.md
@@ -0,0 +1,39 @@
+# Task 11 status at the stop (2026-12-18)
+
+Numbers, ids and rule ids only. The ledger holds `T11: start` and no completion line; a rerun resumes at Task 11.
+
+## Built
+
+- Probes: 14 items `p01` to `p14` in `~/.local/share/superclaude/decide-eval/probes/` (set counts real 0, synthetic 6, subtle 6, control 2; `insufficient_evidence` labels 2; `equal` labels 2). Details in `case-build-log-partb.md`.
+- 3 invented development transcripts and 4 invented repository files are written. The throwaway repository has no commit (the launch guard refuses `git init` and `git commit`).
+- Study cases: 0 of 16 built. Details in `case-build-log.md`.
+
+## Stops (three; each needs the coordinator)
+
+1. **Selection answers (code gap, needs a ruling).** `build_case` refused all 15 session-transcript cases (c01 to c15) with `E-SPEC` ("ask_line must be an agent turn and answer_line an owner turn"). In all 15 the answer line is a user entry that holds only a `tool_result` (the owner's click on a multiple-choice question), which `harvest.s1_candidates` classifies as answer kind `selection` and the pool accepted. `cases._is_owner_turn` needs text of the turn's own. A fix needs a selection-answer form in `build_case` (answer taken from the `tool_result`, as `harvest.s1_candidates` does with `_PAIR_RE`) and a decision on `owner_words` for a click: `leak.check_case` checks 1 and 5 (a 25-character run or a 6-word sequence of the key's `owner_words` in the public file or excerpts) would always fail if `owner_words` is the option label, because the label is an option text. The plan Constraints bar edits to files a task does not name, and Task 11 names no source file, so this is a scope question.
+2. **Comments file missing** (planned stop of Task 11): the S4 case, number c16, needs `~/.local/share/superclaude/decide-eval/owner30-s1/comments.json`.
+3. **Throwaway repository commit** (the launch guard blocks `git init` and `git commit`): two scripts written and read-checked; the coordinator ran `make-dev-repo-commit.sh` then `build-dev-cases.sh` from the private work folder (outside the data root). The development cases are `c01` to `c03` under `dev/` (the builder accepts only `c01` to `c30`).
+
+## Resume
+
+After the coordinator's actions: rerun `/sc:implement` on this package; Task 11 resumes at its start line. Part A helper: the `build_s1.py` of the private work folder (skips cases that exist). Then `eval leak-check` per case, `./artifacts/case-set-summary.md`, review.
+
+## Update 2026-12-18 (coordinator relay, after the stop)
+
+- Item 2 done by the coordinator: `eval fetch-comments` wrote `comments.json` in the private study root (5797 comments, mode 600).
+- Item 3 done by the coordinator: dev-repo commit `72b3ad9578091b219ee8f6fe6df5ab640711d94f`; `build-case --dev` wrote development cases c01 to c03 (4 excerpts each, none dropped); `leak-check` on the 3 development cases: 0 failing.
+- Item 1 (selection-answer form; what the key's `owner_words` hold for a click) is with the owner. The coordinator said not to build it yet and to wait for its next message, which will quote the owner's words. Nothing was built for item 1.
+
+## Update 2026-12-19 06:35 UTC (after the Ruling "917 rule : yes")
+
+- Ruling line recorded in the ledger (`T11: Ruling: ...`). Selection-answer form built and reviewed (review r1-1: no blocking finding; 1 minor and 5 notes in `artifacts/retries/T11/notes.md`); log `artifacts/t11-selection-test.log` (1799 passed, 1 skipped; ruff clean; 801 passed under tests/review/decide; rc 0 and 0).
+- Real clicked answers: all 15 are the form `Your questions have been answered: "Q"="A". ...` with no other text block (no typed note in any).
+- Study cases: 15 of 16 built. c01 to c07, c09 to c16 built; c05 and c09 pass leak-check only with `--max-number` (548 and 592); c16 (comment case) rebuilt with a narrower owner-words quote (24 of 106 words; the whole-comment default repeated the question and options and failed checks 1 and 5; N = 589 for check 6); the first c16 build is in the work folder `superseded-builds/c16-attempt-1/`. No FLAG on any case. Dev cases c01 to c03 under `dev/`: built by the coordinator, 0 failing.
+- c08 is NOT built: `E-SPEC` "the question is empty after stripping the recommendation". Facts (counts): the question is 1 line of 374 characters (a 12-character header joined to a 361-character question); the matched keyword is `recommend`; 5 clauses and 4 sentences, 1 of each holds the keyword; removing only that clause or sentence leaves 33 words; c08 has 2 options and the keyword appears in their labels only through the `(Recommended)` tag.
+- Pending decisions / actions: (1) c08 (ruling needed); (2) `eval leak-guard` on a non-empty staged diff of the committed artifacts needs `.dev/tasks` staged by the coordinator (I cannot stage); (3) `case-set-summary.md` and the final review wait for (1).
+
+## Update 2026-12-19 (final state before the review result)
+
+- Second Ruling (sentence-level question fallback, `strip_question`) recorded; c08 now builds (rc 0) and passes leak-check. 16 of 16 cases are built and pass leak-check (c05, c09 and c16 with `--max-number` 548, 592, 589; c16 with its narrowed key). Log `artifacts/t11-strip-test.log` (1812 passed, 1 skipped; ruff clean; 814 passed under tests/review/decide/eval; rc 0 and 0).
+- `case-set-summary.md` written (16 of 16; strata 6 binary, 10 three or more options, 2 override; weeks W45 1, W46 10, W47 3, W49 2; 3 development cases pass; 14 probes: 0 real, 6 synthetic, 6 subtle, 2 control). The `eval leak-guard` run on the staged diff: 259 staged files, 30 private sources, 0 hits, rc 0 (`artifacts/t11-leak-guard.log`).
+- The earlier "pending" list above is closed except: the c16 key narrowing needs a Ruling (see the final review result).

Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md
index 4406f26a7..937d0e2cd 100644
--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md
@@ -1,8 +1,8 @@
-# Case build log (Task 11, part A, rerun)
+# Case build log (Task 11, part A; final state 2026-12-19)
 
 Numbers, ids and rule ids only. Study root: private, outside every checkout.
 
-Result: 15 of 16 cases built; 15 of the built cases passed leak-check.
+Result: 16 of 16 cases built; 16 of 16 passed leak-check (c05, c09 and c16 only with `--max-number`; c16 only after its key was narrowed, see "c16 rebuild").
 
 | case | source | built | excerpts | leak-check | options | binary | override | ask_index |
 |---|---|---|---|---|---|---|---|---|
@@ -13,7 +13,7 @@ Result: 15 of 16 cases built; 15 of the built cases passed leak-check.
 | c05 | S1 | yes | 0 | PASS (with --max-number 548) | 3 | no | no | 0 |
 | c06 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
 | c07 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
-| c08 | S1 | no (E-SPEC) | 0 | not run | 2 | yes | no | 0 |
+| c08 | S1 | yes (after the question fallback) | 0 | PASS | 2 | yes | no | 0 |
 | c09 | S1 | yes | 0 | PASS (with --max-number 592) | 3 | no | no | 0 |
 | c10 | S1 | yes | 0 | PASS | 3 | no | yes | 0 |
 | c11 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
@@ -21,39 +21,39 @@ Result: 15 of 16 cases built; 15 of the built cases passed leak-check.
 | c13 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
 | c14 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
 | c15 | S1 | yes | 0 | PASS | 3 | no | yes | 0 |
-| c16 | S4 | yes | 0 | PASS (with --max-number 589) | 2 | yes | no | n/a |
+| c16 | S4 | yes (rebuilt, narrower key) | 0 | PASS (with --max-number 589) | 2 | yes | no | n/a |
 
-For a case that was not built, the option, binary and override columns are the pool row strata.
+## Strata totals of the 16 built cases
 
-## Strata totals of the built cases (15)
-
-- binary: 5
+- binary: 6
 - three or more options: 10
 - override: 2
 
-## ISO-week counts of the built cases
+## ISO-week counts of the 16 built cases
 
 - 2026-W45: 1
-- 2026-W46: 9
+- 2026-W46: 10
 - 2026-W47: 3
 - 2026-W49: 2
 
-## Failures
+## History of failures (all resolved or recorded)
 
-- c08: `build-case` refused with exit 2, code `E-SPEC`, first line "spec: the question is empty after stripping the recommendation". The question is one line and that line matches the recommendation-line pattern, so stripping leaves nothing; the ask entry has no text of its own. Not built; nothing dropped or edited. Counts are in "c08 facts".
-- c16: first build failed leak-check on rules 1, 5 and 6 (owner words were the whole answer comment); rebuilt with a narrower quote, now PASS with `--max-number 589`. See "c16 rebuild".
-- The excerpt count is 0 for all 15 built cases: the default transcript range is the lines between the ask line and the answer line, and in every clicked case the answer follows the ask directly. The S4 form builds no transcript excerpts.
+- First run: `build-case` refused all 15 transcript cases with `E-SPEC` (the answers are clicks). Resolved by the selection-answer form under the first Ruling.
+- c08: `build-case` refused with `E-SPEC` "the question is empty after stripping the recommendation" (one-line question holding the keyword). Resolved by the sentence-level question fallback under the second Ruling; c08 now builds and passes leak-check (rc 0, no FLAG). See "c08 facts".
+- c16: first build failed leak-check on rules 1, 5 and 6 (owner words were the whole answer comment). Rebuilt with a narrower quote. NOT covered by a Ruling: see "c16 rebuild" and the open finding in the final review.
+- The excerpt count is 0 for all 16 cases: the default transcript range is the lines between the ask line and the answer line, and in every clicked case the answer follows the ask directly. The S4 form builds no transcript excerpts.
 
-## c16 rebuild
+## c16 rebuild (decision taken inside the task, no Ruling yet)
 
-- First build moved (not deleted) to the `superseded-builds/c16-attempt-1/` folder of the private work folder (5 bundle files plus the old spec).
-- The answer comment: 106 words, 12 units (cut at sentence ends and line breaks). Longest whole-unit run that shares no 25-character run and no 6-word sequence with the public file strings: units 4 to 7 of 12, 24 words (first build used all 106 words).
+- The first build is kept (moved, not deleted) in the `superseded-builds/c16-attempt-1/` folder of the private work folder (now `work/` inside the private data root), 5 bundle files plus the old spec.
+- The answer comment: 106 words, 12 units (cut at sentence ends and line breaks). Longest whole-unit run that shares no 25-character run and no 6-word sequence with the public file strings: units 4 to 7 of 12, 24 words (the first build used all 106 words). The other 82 words are not searched by checks 1 and 5, `eval audit` or `leak-guard` for this case.
 - Rebuild exit 0; excerpts 0; options 2; binary yes; override no; week 2026-W47.
 - leak-check without a bound: FAIL check 6 only. `--max-number 589` (N = highest issue number among comments created before c16's `cutoff_at`): PASS, exit 0.
+- The plan text says a case that still fails any leak-check rule ends the task with a `DECISION NEEDED:` line; the narrowing was done without it. Awaiting a Ruling.
 
 ## c08 facts
 
-Counts only; c08 was not built or altered, and `src` was not edited.
+Counts only.
 
 - (a) The question: 1 line, 374 characters. It is the tool call's header (12 characters) joined to its question field (361 characters).
 - (b) Keyword that matched: `recommend`.
@@ -61,3 +61,4 @@ Counts only; c08 was not built or altered, and `src` was not edited.
 - (d) The tool-call input of the ask holds `header` (12 characters, no keyword), `question` (361 characters, holds the keyword), `options` (2 items) and `multiSelect` (boolean). No other text field; no other input key besides `questions`. Header and question joined equal the spec question.
 - (e) Options: 2. Option labels holding a keyword: 1 of 2, and 0 of 2 once the `(Recommended)` tag is removed (the spec options are tag-free). Option descriptions holding a keyword: 0.
 - (f) Removing only the keyword clause leaves 33 words (at least 6: yes). Removing only the keyword sentence leaves 33 words (yes).
+- Rebuilt after the second Ruling: `build-case` rc 0; leak-check rc 0 ("OK c08", 0 failing, 0 FLAG).
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md
index 60b70af90..d888418d3 100644
--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md
@@ -2,7 +2,9 @@
 
 Numbers, opaque case ids and rule numbers only. No case text, option text, key quote or reference.
 
-Roots used: study root `~/.local/share/superclaude/decide-eval/owner30-s1/` (cases c01 to c16), development cases `~/.local/share/superclaude/decide-eval/dev/` (c01 to c03), probes `~/.local/share/superclaude/decide-eval/probes/`, invented throwaway repository beside them. All outside every git checkout.
+Roots used: study root `~/.local/share/superclaude/decide-eval/owner30-s1/` (cases c01 to c16), development cases `~/.local/share/superclaude/decide-eval/dev/` (c01 to c03), probes `~/.local/share/superclaude/decide-eval/probes/`, invented throwaway repository `dev-repo/` beside them, and the build work folder `work/` inside the private data root (case specs, build logs and the superseded first build of c16; it was moved there from a sibling of the data root so that every private file sits under the private data root). All inside the private data root, outside every git checkout.
+
+Departure recorded and ruled: case c16, the one GitHub-comment case, passes leak-check only after its key was narrowed to 24 of the 106 words of the answer comment (the whole-comment default failed checks 1, 5 and 6). The other 82 words of that answer are not searched by checks 1 and 5, `eval audit` or `leak-guard` for c16. The first build is kept in `work/superseded-builds/c16-attempt-1/`. The plan says a case that still fails a leak-check rule ends the task with a `DECISION NEEDED:` line; that was not done for c16. The owner accepted the narrowed key (the third `T11: Ruling:` line of the ledger, relayed by the coordinator on 2026-12-19).
 
 ## The 16 cases
 
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log
index d92d4a164..900dc9c04 100644
--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log
@@ -1,2 +1,2 @@
-leak-guard: 259 staged file(s), 30 private source(s), 0 hit(s)
+leak-guard: 262 staged file(s), 30 private source(s), 0 hit(s)
 rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/task11-status.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/task11-status.md
index b98977258..c0a16c870 100644
--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/task11-status.md
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/task11-status.md
@@ -31,3 +31,9 @@ After the coordinator's actions: rerun `/sc:implement` on this package; Task 11
 - Study cases: 15 of 16 built. c01 to c07, c09 to c16 built; c05 and c09 pass leak-check only with `--max-number` (548 and 592); c16 (comment case) rebuilt with a narrower owner-words quote (24 of 106 words; the whole-comment default repeated the question and options and failed checks 1 and 5; N = 589 for check 6); the first c16 build is in the work folder `superseded-builds/c16-attempt-1/`. No FLAG on any case. Dev cases c01 to c03 under `dev/`: built by the coordinator, 0 failing.
 - c08 is NOT built: `E-SPEC` "the question is empty after stripping the recommendation". Facts (counts): the question is 1 line of 374 characters (a 12-character header joined to a 361-character question); the matched keyword is `recommend`; 5 clauses and 4 sentences, 1 of each holds the keyword; removing only that clause or sentence leaves 33 words; c08 has 2 options and the keyword appears in their labels only through the `(Recommended)` tag.
 - Pending decisions / actions: (1) c08 (ruling needed); (2) `eval leak-guard` on a non-empty staged diff of the committed artifacts needs `.dev/tasks` staged by the coordinator (I cannot stage); (3) `case-set-summary.md` and the final review wait for (1).
+
+## Update 2026-12-19 (final state before the review result)
+
+- Second Ruling (sentence-level question fallback, `strip_question`) recorded; c08 now builds (rc 0) and passes leak-check. 16 of 16 cases are built and pass leak-check (c05, c09 and c16 with `--max-number` 548, 592, 589; c16 with its narrowed key). Log `artifacts/t11-strip-test.log` (1812 passed, 1 skipped; ruff clean; 814 passed under tests/review/decide/eval; rc 0 and 0).
+- `case-set-summary.md` written (16 of 16; strata 6 binary, 10 three or more options, 2 override; weeks W45 1, W46 10, W47 3, W49 2; 3 development cases pass; 14 probes: 0 real, 6 synthetic, 6 subtle, 2 control). The `eval leak-guard` run on the staged diff: 259 staged files, 30 private sources, 0 hits, rc 0 (`artifacts/t11-leak-guard.log`).
+- The earlier "pending" list above is closed except: the c16 key narrowing needs a Ruling (see the final review result).
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T11.AC1 at=.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md:44 anchor="A case that still fails any leak-check rule ends the task with one `DECISION NEEDED:` line" chk=n,n,n,y family=c16-key-narrowing fix=a Ruling accepts the narrowed c16 quote (or drops c16), and the summary states the narrowing: Blocking (Decision): c16 failed leak-check rules 1, 5 and 6 and was rebuilt with `owner_words` cut to 24 of 106 words instead of ending the task with a `DECISION NEEDED:` line; no Ruling line covered it; the AC1 summary did not disclose it.
F2.1 ac=T11.AC2 at=work folder next to the private data root anchor="No case file, excerpt, key or probe text exists outside the private root" chk=y,n,n,n family=private-root-scope fix=move the work folder inside the private data root and list it in the summary: Blocking (Decision): a sibling folder of the private data root held the superseded c16 build (a public case file, a key, a request and a spec) and the spec files of every case.
F3.1 ac=scope at=.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md:5 anchor="Result: 15 of 16 cases built" chk=n,y,n,n family=stale-evidence fix=update the build log and the status file to the final state: Medium (stale evidence): the build log and the status file still said c08 was not built.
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
