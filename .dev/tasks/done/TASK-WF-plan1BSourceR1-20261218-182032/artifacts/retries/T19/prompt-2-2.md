<!-- trimmed 2026-12-22 from 1492 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T19/prompt-2-2.md -->
41c527b03c9a56a7f0f5b89cc16a0434f37121ac
Review one task for spec compliance.

Task brief: ## Task 19: Judge, score and report study 1

Depends on: Task 5, Task 17, Task 18

Run `uv run superclaude review decide eval judge --study .dev/decide-eval/studies/owner30-s1` (judge calls bounded by 4 times the sum over cases of C(m_c, 2) as computed at freeze: 156 when the 16 cases hold 6 two-option, 9 three-option and 1 four-option case), `eval audit --study <private data root>/owner30-s1` (the 6-word search of every arm and judge prompt must find nothing), then `eval score --study .dev/decide-eval/studies/owner30-s1 --isolation-ok` (written once; the flag is passed only because `./artifacts/lr0-smoke.md` states the isolation verdict as confirmed and `./artifacts/pilot-mechanics.md` shows `eval audit` clean; otherwise the task ends with one `DECISION NEEDED:` line and does not score) and `eval report --study <private data root>/owner30-s1 --public-dir .dev/decide-eval/studies/owner30-s1` [R2-F2] (`score` wrote `scores/scores.json` into that committed folder; `report` reads the public scores from `--public-dir` and writes `report-public.md` there). Stage them and run `eval leak-guard --study <private data root>/owner30-s1` [R2-M5] on the staged diff before any commit. This is the Phase 2 deliverable; the per-case summaries `summary-<arm_id>.md` stay in the private root and are shown to the owner in chat only, never posted. Write `./artifacts/study1-outcome.md` with the pre-registered comparison outcomes (primary `panel-small3` against `v0-t1b`; secondary `panel-small2` against `v0-t1b`, `panel-small3` against `v0-t3`, `panel-small2` against `v0-t3`; `panel-wonsol` reported without an offload outcome), each with its interval and minimum split, using only the outcome words the plan allows, and a sentence stating that the study ran on n cases (n the surviving count, 16 when none was dropped) with the weekly cap waived.

Acceptance criteria:
- `.dev/decide-eval/studies/owner30-s1/scores/scores.json` and `report-public.md` exist, contain no case text, the isolation entry of `scores.json` is true, `report-public.md` holds the limits text of the study's n (the n = 16 text of Task 5 when 16 cases survived, else the text of Task 14) under its n heading; `eval leak-guard` exits 0 on their staged diff; `eval audit` exits 0; a second `eval score` exits 1 `E-ALREADY-SCORED`.
- `./artifacts/study1-outcome.md` gives for every pre-registered comparison one of BETTER, WORSE, NOT SHOWN WORSE, LEANS WORSE, NO VERDICT or UNINFORMATIVE with k+, k-, the sign-test p, the Clopper-Pearson interval, the minimum split and the line "Not an equivalence result; offloading is the owner's call."; the word "equivalent" does not appear.
Notes for the reviewer (facts of this run; verify them, do not trust them): the study is owner30-s4 in place of the plan's owner30-s1 (T17 Ruling line of progress.md); n = 15 not 16 (case c16 dropped in Task 14), so the plan's 156-call bound and 16-case text read as the study's own numbers: the judge bound of study s4 is 152 (analysis-plan.md) and the n = 15 limits text applies. The T18 Ruling line records a scoped acceptance on Task 18. Check: (a) .dev/decide-eval/studies/owner30-s4/scores/scores.json and report-public.md exist, hold no case text, scores.json gates.isolation_ok is true, report-public.md holds the n = 15 limits text under its n heading (compare with src/superclaude/cli/review/decide/eval/data/limits-text-n15.md); (b) ./artifacts/restart-20261220/s4-audit.log (exit 0, 641 files, 0 hits), s4-leak-guard-t19.log (exit 0), s4-score.log (score exit 0, second score exit 1 E-ALREADY-SCORED); (c) ./artifacts/study1-outcome.md: for each of the four pre-registered comparisons and panel-wonsol the outcome word, k+, k-, sign-test p, Clopper-Pearson interval, minimum split, against report-public.md; only allowed outcome words; the exact line 'Not an equivalence result; offloading is the owner's call.'; the word 'equivalent' absent (grep); the sentence that the study ran on n cases with the weekly cap waived; (d) judge calls: 56, bound 152, in ./artifacts/restart-20261220/s4-judge.err (end lines) and the private run state; (e) the private summaries summary-<arm>.md stay in the private root and are not staged (git diff --cached --name-only); (f) the leak-guard and audit caveat that owner words under 6 words cannot be audited is disclosed. Do NOT open keys/, requests/, dropped/, cases/ or any summary-*.md or report.md in the private root; do not print any model reply or reason.
AC ids (in the order of the Acceptance criteria list): see the Acceptance criteria above (T19.AC1, T19.AC2, ...).

Global constraints: ## Constraints

- Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `<private data root>/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `<private data root>/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`<private data root>/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `<private data root>/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.


Start sha: 41c527b03c9a56a7f0f5b89cc16a0434f37121ac
Diff against the start snapshot: ----- .dev/decide-eval/studies/owner30-s4/scores/scores.json -----
[trimmed: 952-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s4/scores/scores.json]
----- .dev/decide-eval/studies/owner30-s4/report-public.md -----
[trimmed: 258-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/decide-eval/studies/owner30-s4/report-public.md]
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-outcome.md -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-outcome.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-outcome.md
new file mode 100644
index 000000000..1183c297f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-outcome.md
@@ -0,0 +1,34 @@
+# Task 19 outcome: Phase 2 baseline, study owner30-s4
+
+Numbers, arm ids and opaque case ids only. The study ran on n = 15 cases (E = 15; case `c16` was dropped by the case audit, so the plan's 16 became 15) with the weekly cap waived (10 of the 16 eligible cases come from one ISO week; owner approval of 2026-12-18). The plan text says `owner30-s1`; this study is `owner30-s4`, under the `T17: Ruling:` line of `progress.md` (owner words "917 b"). Freeze root prefix `e7f284a62f28...`. Full tables: `.dev/decide-eval/studies/owner30-s4/report-public.md` and `scores/scores.json`.
+
+Not an equivalence result; offloading is the owner's call.
+
+## Pre-registered comparisons
+
+k+ is the number of comparable cases whose score is above 0 (the first-named arm scores higher in the case) and k- the number whose score is below 0; the rule is the `k_plus` and `k_minus` lines of `src/superclaude/cli/review/decide/eval/score.py` (`report-public.md` prints the counts and does not define them). Every comparison had 15 comparable cases or 14 with `c08` not comparable. Judge calls: 56 (bound 152); all VALID.
+
+| Comparison | Outcome | k+ | k- | Sign-test p | Clopper-Pearson interval for k+/(k+ + k-) | Minimum significant split |
+|---|---|---|---|---|---|---|
+| `panel-small3` against `v0-t1b` (primary) | NOT SHOWN WORSE | 3 | 3 | 1.000 | 0.118 to 0.882 | 6 to 0 (6 discordant cases) |
+| `panel-small2` against `v0-t1b` (secondary) | NO VERDICT (2 of 6 required pairs unresolved; worst case LEANS WORSE) | 2 | 5 | 0.453 | 0.037 to 0.710 | 7 to 0 (7 discordant) |
+| `panel-small3` against `v0-t3` (secondary) | NO VERDICT (1 of 6 required pairs unresolved; `c08` not comparable; worst cases LEANS WORSE and NOT SHOWN WORSE) | 2 | 3 | 1.000 | 0.053 to 0.853 | none reaches p below 0.05 (5 discordant) |
+| `panel-small2` against `v0-t3` (secondary) | NO VERDICT (2 of 7 required pairs unresolved; `c08` not comparable; worst cases LEANS WORSE) | 2 | 6 | 0.289 | 0.032 to 0.651 | 8 to 0 (8 discordant) |
+| `panel-wonsol` | reported without an offload outcome (FR-A-047): not-worse rate Q 1.000, 15 valid cases, 0 INVALID | n/a | n/a | n/a | n/a | n/a |
+
+Also in the report, read as panel-versus-model: `v0-t3` against `v0-t1b` is NO VERDICT (k+ 3, k- 1, p 0.625; 1 of 5 required pairs unresolved).
+
+Not-worse rate Q per arm (95 percent bootstrap interval): `v0-t1b` 0.949 (0.872 to 1.000), `v0-t3` 0.976 (0.929 to 1.000), `panel-small3` 0.857 (0.667 to 1.000), `panel-small2` 0.810 (0.643 to 0.929), `panel-wonsol` 1.000.
+
+## Reading, in plain terms
+
+- No pre-registered comparison reached a result: with 15 cases and 5 to 8 discordant cases per comparison (6, 7, 5 and 8), none reached the minimum significant split. The primary one (`panel-small3` against `v0-t1b`) split 3 to 3, so no difference was detected and none is ruled out.
+- `panel-small2` had more cases against it than for it in both comparisons with a single-model arm (2 to 5 against `v0-t1b`, 2 to 6 against `v0-t3`), but each has NO VERDICT because required pairs were unresolved, and neither reaches the 7-to-0 or 8-to-0 split needed.
+- Seven chairs were not run after a failed seat (`panel-small2` 5, `panel-small3` 2), and `v0-t1b` had 2 unparseable replies; these count as failed rows (`panel-small2` 5, `panel-small3` 2, `v0-t1b` 2) in the report.
+
+## Limits of this result
+
+- Calibration passed on the fourth run, after the judge prompt wording and the probes changed together (`calibration-result.md`); the pass does not show which change fixed the earlier misses, and the reworded prompt may judge the real cases differently.
+- The 6-word audit (`restart-20261220/s4-audit.log`) found 0 hits in 641 prompt files, but for all 15 cases the owner words are shorter than 6 words, so it could not search them (15 notes); this audit gives no evidence for those 15 cases.
+- `c08` is not comparable in three comparisons (`panel-small3` against `v0-t3`, `panel-small2` against `v0-t3`, and `v0-t3` against `v0-t1b`; too few resolved pairs).
+- `eval score` ran once (`s4-score.log`: exit 0) and a second run is refused with `E-ALREADY-SCORED` (exit 1).
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-audit.log -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-audit.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-audit.log
new file mode 100644
index 000000000..823768298
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-audit.log
@@ -0,0 +1,18 @@
+$ eval audit
+NOTE c01: owner words are shorter than 6 words, so they cannot be audited
+NOTE c02: owner words are shorter than 6 words, so they cannot be audited
+NOTE c03: owner words are shorter than 6 words, so they cannot be audited
+NOTE c04: owner words are shorter than 6 words, so they cannot be audited
+NOTE c05: owner words are shorter than 6 words, so they cannot be audited
+NOTE c06: owner words are shorter than 6 words, so they cannot be audited
+NOTE c07: owner words are shorter than 6 words, so they cannot be audited
+NOTE c08: owner words are shorter than 6 words, so they cannot be audited
+NOTE c09: owner words are shorter than 6 words, so they cannot be audited
+NOTE c10: owner words are shorter than 6 words, so they cannot be audited
+NOTE c11: owner words are shorter than 6 words, so they cannot be audited
+NOTE c12: owner words are shorter than 6 words, so they cannot be audited
+NOTE c13: owner words are shorter than 6 words, so they cannot be audited
+NOTE c14: owner words are shorter than 6 words, so they cannot be audited
+NOTE c15: owner words are shorter than 6 words, so they cannot be audited
+audit: 641 prompt file(s) searched, 0 hit(s)
+audit rc=0
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-score.log -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-score.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-score.log
new file mode 100644
index 000000000..48df8c2cf
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-score.log
@@ -0,0 +1,16 @@
+$ eval score --isolation-ok
+score ok freeze_root=e7f284a62f28bd37998c93f8e5c96a60515f6a1cb55bf29adc33cf1db64ffc22
+score rc=0
+$ eval report
+<private data root>/owner30-s4/report.md
+<private data root>/owner30-s4/summary-panel-small2.md
+<private data root>/owner30-s4/summary-panel-small3.md
+<private data root>/owner30-s4/summary-panel-wonsol.md
+<private data root>/owner30-s4/summary-v0-t1b.md
+<private data root>/owner30-s4/summary-v0-t3.md
+.dev/decide-eval/studies/owner30-s4/report-public.md
+report rc=0
+$ second score
+E-ALREADY-SCORED: scores.json already exists; a change needs a new study id
+E-SCORE: the frozen scorer exited 1
+second score rc=1
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-leak-guard-t19.log -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-leak-guard-t19.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-leak-guard-t19.log
new file mode 100644
index 000000000..ff2851f93
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-leak-guard-t19.log
@@ -0,0 +1,3 @@
+$ eval leak-guard (staged after the second Task 19 fix pass)
+leak-guard: 29 staged file(s), 72 private source(s), 0 hit(s)
+leak-guard rc=0
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.out -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.out b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.out
new file mode 100644
index 000000000..f054a06f9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.out
@@ -0,0 +1 @@
+judge ok calls=56 freeze_root=e7f284a62f28bd37998c93f8e5c96a60515f6a1cb55bf29adc33cf1db64ffc22
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.err -----
[trimmed: 118-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of .dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.err]

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
