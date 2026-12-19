9ec1b8e490740f80a38c901a07b996251ca4bcd4
Review one task for spec compliance.

Task brief: ## Task 15: Run the pilot study on the development cases (LR-3)

Depends on: Task 9, Task 12, Task 14

Create the pilot study in its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/` (every pilot command takes that folder as `--study`; nothing of the pilot is committed). Its `study.json` is marked `pilot: true`, has study id `owner30-s1-pilot`, `n` equal to the count of development cases that survived Task 14 (3 when none failed) [R2-M1], `case_dir` set to `dev` (the value must match `[A-Za-z0-9_-]+`, so no slash) [R2-N1], and the same two `judges` as study 1 (`gpt-6-luna` and `muse-ember-1.1`, each at the effort Task 12 recorded as accepted), because the `judge` step refuses a study without judges. Its `arms.json` holds the arms of study 1 that remain after Task 12, over the surviving development cases [R2-N2]. Its `analysis-plan.md` holds the thresholds that study 1 will use: 0.9 comparable, 0.10 unresolved, 6 minimum split, 0.5 equal share, `wide_margin_bad_ratio` 0.75, `wide_margin_consistency` "no lower", and the bootstrap seed 917, an integer chosen here [R2-M2]. Its `leak-audit.json` is the one of Task 14. `score` reads cases from `<study>/cases`, so the pilot root holds a `cases/` folder (a copy of the development case files) and a `keys/` folder (a copy of their keys) [R2-F3], because pilot `score` reads `<study>/cases` and `<study>/keys` and pilot `eval audit` reads `<study>/keys` and refuses with `E-NOTHING-AUDITED` without them (fix the owning module among `score.py`, `freeze.py` and `leak.py` in its own file with tests if the copy is not enough). Run `eval freeze` and `eval verify` on the pilot study before its first call, then run those arms with 1 repeat each (13 calls per case when all five arms remain, so 13 times the surviving development case count, 39 when 3 survive [R2-M1]) plus the judge calls (at most 4 times the sum over those cases of C(m_c, 2), with m_c the option count of case c), then `judge` and `score` (with `--isolation-ok` only if `./artifacts/lr0-smoke.md` states the isolation verdict as confirmed). `score` on a pilot writes `pilot-scores.json`, which no report quotes as a result. The purpose is to prove the mechanics end to end: lock and a killed supervisor leaving no lock, resume after a deliberate interruption, retries, INVALID handling, key holdback, the 6-word audit, report rendering (rendered from a synthetic scores file, since `report` reads only `scores.json`), a second `score` refused, `score` refused with a pending call, `freeze` and `verify`, frozen-copy loading, the late-served-line behaviour, and the COMPARABLE path (one repeat cannot make a case comparable; run the COMPARABLE path once on a synthetic study). Write `./artifacts/pilot-mechanics.md` listing the development case count used [R2-M1], each mechanic exercised and its result, with no case text and no scores presented as findings.

Acceptance criteria:
- `./artifacts/pilot-mechanics.md` shows the pilot's own freeze and `eval verify` exit 0 before the first call, the pilot `judge` step finishing with its two judges, a run interrupted and resumed with only unfinished cells re-launched, a second supervisor refused, a killed supervisor leaving no stale lock, a second `score` and a score with a pending call refused, `eval audit` clean, and every output file recording `freeze_root`.
- Defects found are fixed in the owning module's file with a regression test before Task 16 starts, each recorded in `./artifacts/pilot-mechanics.md`.

AC ids (in the order of the Acceptance criteria list): T15.AC1, T15.AC2

Re-review notes (review 2 of Task 15). The fix pass answered F1.1 and F1.2: a second synthetic pilot root (the folder `owner30-s1-pilot-judge/` in the private data root) was built with ONE planted arm pick (arm v0-t1b, case c01, a synthetic pick, not a model result), frozen and verified first, then the real `eval judge` ran (4 calls, 2 judges x 2 orders), then `eval score --isolation-ok`. Same read rules as review 1: you MAY read inside that root and the pilot root (invented data); never `owner30-s1/` except leak-audit.json; no case text in your report. Verify: (a) freeze and verify happened before the judge calls (freeze.json time vs the first call row); (b) the run results that `judge` and `score` read carry the new freeze root, and the artifact says which copied raw files still carry the old one; (c) the planted pick is labelled synthetic in the artifact; (d) rows 19 and 26 no longer claim the substitute exercise records a freeze root, and 32 became 33; (e) both judges' verdicts are VALID and the artifact's numbers match the root. Also: the parent redacted absolute private-path phrases in the saved prompt retries/T15/prompt-1-1.md and the leak guard now exits 0 with 286 staged files (t15-leak-guard.log last line). Findings F2.1 (Medium, saved Task 14 prompt reworded) is recorded by the parent as a note; do not re-raise it unless it changed.
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 9ec1b8e490740f80a38c901a07b996251ca4bcd4
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md
new file mode 100644
index 000000000..5a56c1b81
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md
@@ -0,0 +1,98 @@
+# Pilot mechanics (Task 15, LR-3)
+
+Date: 2026-12-19. Numbers, opaque ids (`c01` to `c03`, `p01` and so on), rule ids and file names only. No case text, option text, key quote, raw model reply or per-case judge reason. No gateway address, key or token appears here (variable names only: `CCSESSION_GATEWAY_URL`, `ANTHROPIC_AUTH_TOKEN`). The pilot's calls are not scored for any result: they prove mechanics. `pilot-scores.json` is not a finding.
+
+`<private pilot root>` is the folder `owner30-s1-pilot/` in the private data root; `<private data root>` holds `dev/`, `probes/` and the study folders. Every output file of the pilot records the freeze root `27d1f1b4c2bf...` (prefix of the sha256 root printed by `eval freeze`). `<private pilot-judge root>` is the second synthetic pilot root (study id `owner30-s1-pilot-judge`, rows 27 to 30), frozen on its own with the freeze root `0fe577cbaead...`; every output file of that root's `judge` and `score` steps records that root, not the first one. Row 19 is history: an earlier substitute exercise whose verdicts carry the stand-in label `pilot-judge-exercise`; it is not counted as the pilot's judge step.
+
+## Set-up
+
+- Development cases used: **3** (`c01` to `c03`, all survived Task 14; option counts 3, 2 and 3, so the judge-call bound is 4 x (3 + 1 + 3) = 28).
+- `study.json`: `pilot: true`, study id `owner30-s1-pilot`, `n` 3, `case_dir` `dev`, `E` 3, `repeats` 1 (the plan runs 1 repeat; with `repeats` 3 the judge pair list would look for repeats 2 and 3), `proxy_slots` 3, judges `J1` = `gpt-6-luna` and `J2` = `muse-ember-1.1`, both at effort `high` (the accepted efforts of `lr0-smoke.md`).
+- `arms.json`: all 5 arms of study 1 remain (no arm was removed in Task 12): `v0-t1b`, `v0-t3`, `panel-wonsol`, `panel-small3`, `panel-small2`, each `effort: high`, config `v0`, chair `first` for the panels. Resolved models: `claude-sonnet-5-5`; `glm-5.4`; `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`; `claude-haiku-5-5`, `glm-5.4`, `qwen4-max`; `glm-5.4`, `qwen4-max`. 13 calls per case, 39 in all.
+- `analysis-plan.md`: bootstrap seed 917, comparable 0.9, unresolved 0.10, equal share 0.5, minimum discordant cases for a split 6, `wide_margin_bad_ratio` 0.75, `wide_margin_consistency` "no lower", judge-call bound 28.
+- `cases/` (3 files) and `keys/` (3 files) in the pilot root are byte-identical copies of the `dev/` files (`cmp`, checked before the run and again after it).
+- `.dev/decide-eval/studies/owner30-s1/` was not created (Task 16).
+- Gateway: no `GW_PROXY_UPSTREAM`; `resolve_upstream` took `CCSESSION_GATEWAY_URL` (no `--upstream` flag was passed). Launch settings as in `lr0-smoke.md`: private HOME fallback (`--isolation home`), `--setting-sources user`, `CLAUDE_CODE_PLUGIN_DIRS` emptied, `--tools ""`, `--effort high`.
+- `score` was run with `--isolation-ok` because `lr0-smoke.md` states the isolation verdict as **confirmed**.
+
+## Mechanics exercised
+
+| # | Mechanic | Result | Evidence |
+|---|---|---|---|
+| 1 | `eval verify` before any freeze | exit 1 `E-FREEZE-INPUT` (no `freeze.json`) | live |
+| 2 | `eval freeze` of the pilot before the first call | **exit 0**, 5 arms resolved, root `27d1f1b4c2bf...` | live |
+| 3 | `eval verify` before the first call | **exit 0** | live |
+| 4 | `eval freeze` a second time | exit 1 `E-ALREADY-FROZEN` | live |
+| 5 | Lock: the lock file is taken by `run` | `supervisor.lock` holds the pid (8 bytes), `run-state.json` created within 2 s | live |
+| 6 | A second supervisor while the first runs | **exit 1 `E-LOCKED`**, no call launched | live (and `test_a_second_supervisor_exits_1`) |
+| 7 | A killed supervisor leaves no stale lock | after `kill -9` of the whole process group at 6 units complete and 3 running, `flock -n` on `supervisor.lock` succeeded (rc 0) and the next `run` took the lock; 0 processes of the group left (one proxy process in its own session survived, see D1); the lock file stays, the lock does not | live (and `test_a_killed_supervisor_leaves_no_stale_lock`) |
+| 8 | `score` with calls still open | **exit 1**, the scorer's `E-CALLS-OPEN` (via `E-SCORE`), 0 score files written | live, right after the kill (26 units pending, 3 running) |
+| 9 | Resume after the deliberate interruption | the final `run` exited 0 in 195 s. It launched **33** units (39 units minus the 6 finished before the kill) and no unit a second time; the 6 completion records of the first run were byte-identical afterwards (`sha256sum -c`); 39 of 39 units complete. See defects D1 to D3 below for the three faults the resume exposed (all fixed) | live |
+| 10 | Retries | 6 attempts ended INVALID (rules `I1,I2,A1,A3,I8`, exit code 127 five times and 126 once, 0.005 s each, retryable): the launcher shim's own binary path was missing for a moment (the same transient as in the first LR-0 run). The supervisor launched a new attempt with identical inputs: **6 of 6 retried attempts were VALID**. For the 2 seats that went INVALID in the final run the wait was exactly 60 s (19:57:30 to 19:58:30) and the panel's chair ran only after both retried seats were VALID (19:58:42). The other 4 INVALID attempts were made by the first run, which was killed during their wait; their retries ran in the resume as attempt 3, with no new wait, because the failed resumes (D2) had already left an empty attempt-2 folder, and an empty folder counts as "stopped before any reply" and is launched at once. The delays 60 s and 300 s and the identical inputs are also pinned by `test_an_infrastructure_fault_is_retried_after_60_and_300_seconds_with_identical_inputs` | live + test |
+| 11 | INVALID handling | 0 units ended INVALID after retries in the live run, so the stop of an arm over 10 percent INVALID cases did not trigger. The paths that did not occur live are pinned by tests: `test_a_call_still_invalid_after_two_retries_is_invalid`, `test_an_invalid_seat_makes_the_repeat_invalid_and_the_chair_never_runs`, `test_resuming_an_invalid_seat_cell_keeps_its_invalid_chair_and_does_not_block`, `test_an_arm_with_too_many_invalid_cases_is_stopped_and_reported`, `test_two_seats_served_by_one_model_make_the_repeat_invalid` (all pass). Live, a panel seat that went INVALID kept its chair from running until the retry gave a VALID seat (row 10) | live + tests |
+| 12 | Key holdback | no key opener among the runner modules except the pair builder (`runner_judge.py`); `test_no_key_byte_reaches_a_child_and_only_the_pair_builder_opens_keys` and `test_only_the_pair_builder_names_the_key_folder_among_the_runner_modules` pass; a search of `runs/`, `scores/` and `_killed-units/` for the first 60 characters of each of the 3 owner-word strings found **0 files**; the same search of the earlier substitute exercise root found 0 files | live + tests |
+| 13 | The 6-word `eval audit` on the pilot, clean | **exit 0**: `39 prompt file(s) searched, 0 hit(s)` (the 39 `request.json` files) | live |
+| 14 | The 6-word audit fires on a deliberate failing synthetic run | a synthetic study whose one prompt file repeats a 6-word sequence of the invented key: **exit 1 `E-AUDIT-HIT`**, 1 hit; the same study with no prompt file: exit 1 `E-NOTHING-AUDITED` | synthetic (scratch folder under `/tmp`, outside every checkout) |
+| 15 | Frozen-copy loading | every command of the pilot (`run`, `judge`, `score`) passed the prelude: installed scorer modules equal their frozen copies, and the frozen entry script's `modules` call loaded **13 modules, all under `frozen/`** (checked directly again at the end). Refusals pinned by `test_the_frozen_entry_must_load_its_modules_from_frozen`, `test_an_installed_module_that_differs_from_its_frozen_copy_is_refused` and 4 `test_one_changed_byte_after_freeze_makes_run_judge_and_score_refuse` cases (all pass) | live + tests |
+| 16 | The environment record is reported and never gates `verify` | after the fixes, `eval verify` exit 0 and printed that `launchers.runner.py` and `launchers.runner_supervisor.py` changed since the freeze | live |
+| 17 | Late-served-line behaviour | all **39 of 39** VALID calls have exactly 1 `RESPONSE backend served model=` line and 0 `REQUEST alias=` lines in the call's own `proxy.log`; no call lost its served line when its proxy was stopped right after the stream ended (so no wait was added; the same result as LR-0, 40 of 40 there). The 6 INVALID attempts have 0 served lines because no model call was made (exit 126 or 127) | live |
+| 18 | `judge` step of the pilot, two judges | **exit 0, `calls=0`** in 1 s: all **15 of 15** (arm, case) results picked the invented key's option, so the pair list holds no pair (no differing pick, no differing pair of arms). The pilot's own data therefore did not exercise a judge call. The real-command proof is on a second root with a differing pair: rows 27 to 30 | live |
+| 19 | Earlier substitute exercise (history, **not counted** as the pilot's judge step) | because of row 18, one extra run of the judge units (`rj.judge_units` through the real `Supervisor`, called directly, not through `eval judge`, so no freeze check and no frozen-copy loading) on one invented pair of case `c01`, in a scratch root outside every checkout: 4 calls (2 judges x 2 orders), 4 of 4 VALID on attempt 1, 12 s. Its 4 `verdict.json` carry the stand-in label `pilot-judge-exercise` in their `freeze_root` field, **not** a freeze root of the pilot. Verdicts are not findings. Replaced as evidence by rows 27 to 30 | live (scratch), substitute |
+| 20 | `score` of the pilot | **exit 0** with `--isolation-ok`, wrote `scores/pilot-scores.json` and `scores/pilot-scores-private.json` (both record `freeze_root`; `pilot` true, `n` 3, `gates.isolation_ok` true, `gates.calibration_passed` false because a pilot has no calibration). Every arm shows 0 valid cases: 1 repeat is below the 2 valid repeats a case needs (expected; one repeat cannot make a case comparable) | live |
+| 21 | A second `score` | **exit 1 `E-ALREADY-SCORED`** | live |
+| 22 | `report` on the pilot root | exit 1 `E-NO-SCORES` (it reads only `scores.json`, which a pilot never writes) | live |
+| 23 | Report rendering from a SYNTHETIC scores file | a synthetic study of 16 cases scored by `score_study`; `eval report` exit 0, wrote 4 files (`report.md`, 2 summaries, `report-public.md`); each file shows the freeze root; `report-public.md` carries the n = 16 limits heading | synthetic |
+| 24 | The COMPARABLE path on a synthetic study | 16 cases, 3 repeats each: `comparable` 16 of 16 (15 needed), 0 non-comparable cases, k+ 12, k- 1, outcome `BETTER`. A second synthetic `score` on it: exit 1 `E-ALREADY-SCORED` | synthetic |
+| 25 | `verify` at the end | exit 0, root unchanged | live |
+| 26 | Every output file records `freeze_root` | unit completion records 39 of 39; unit `timing.json` 39 of 39; attempt `complete.json` 45 of 45; attempt `timing.json` 45 of 45; `run-state.json`; `pilot-scores.json` and `pilot-scores-private.json` of the pilot root; the 4 files of the synthetic report. The 4 `verdict.json` of the earlier substitute exercise (row 19) are **not** in this list: their field holds the stand-in label `pilot-judge-exercise`. The files of the real judge command are in the `<private pilot-judge root>` and record that root's own freeze root (rows 28 to 30). Raw call records (`models.jsonl`, `result.json`, `request.json`, `proxy.log`, `stdout.jsonl`) carry no field of their own: each unit's completion record lists their sha256 and the resume check refuses a mismatch | live |
+| 27 | Second synthetic pilot root with a differing pair, built before any judge call | `<private pilot-judge root>` (outside every checkout, kept): `study.json` (`pilot` true, study id `owner30-s1-pilot-judge`, same judges `gpt-6-luna` and `muse-ember-1.1`, effort `high`), `arms.json`, `analysis-plan.md`, `cases/`, `keys/` and `leak-audit.json` copied from the pilot root (the 3 development cases are invented; `cases/` equal to the pilot's copy by `cmp`). Its own `eval freeze` **exit 0**, 5 arms resolved, freeze root `0fe577cbaead...` (the run results are not in the freeze closure, so they were added after the freeze, as in a real run); `eval verify` **exit 0** right after the freeze, again after the run results were added, again right before the judge command, and again after `score` (4 times, root unchanged). **The 15 (arm, case) results are copies of the pilot's own, with one planted change:** arm `v0-t1b` on case `c01` picks option `o2` instead of `o1` (the invented key's option). This pick is a **planted synthetic one, not a model result**, and nothing it produces is a finding. The copied run-state file and the 78 unit-level `complete.json` and `timing.json` records (39 of each) were re-stamped with the new freeze root and study id (the supervisor and the scorer refuse another root), and the sha256 of the changed `result.json` was updated in its unit's `complete.json`; the raw attempt folders are untouched copies and still hold the first pilot's root | live + synthetic |
+| 28 | Real `eval judge` on that root | `uv run superclaude review decide eval judge --study <private pilot-judge root>`: **exit 0, `calls=4`** (bound 28; 1 distinct pair, case `c01`, options `o1` and `o2`; 2 judges x 2 orders), 15 s wall time, printed `freeze_root=0fe577cbaead...`. It went through the full prelude (verify, frozen-copy comparison, frozen entry check, run-state lock). `gpt-6-luna` and `muse-ember-1.1` each made both order calls; **4 of 4 VALID on attempt 1, 0 retries**; run-state lists the 4 judge units as `complete-valid`. The pair list holds exactly the planted pair (the 14 other results all pick the key's option and the other arms agree with it) | live |
+| 29 | Both judges' verdict records | the 4 `judgments/c01/o1-vs-o2/<judge>-<order>/verdict.json` records: `valid` true, attempt 1, **every one records freeze_root `0fe577cbaead...`**. Verdict words: `gpt-6-luna` gave `o1` in both orders; `muse-ember-1.1` gave `insufficient_evidence` in both orders. The words are about a planted synthetic pick and are not a finding | live |
+| 30 | `score` reading the live verdicts, on that root | `eval score --study <private pilot-judge root> --isolation-ok`: **exit 0**, wrote `pilot-scores.json` and `pilot-scores-private.json`, both recording `freeze_root` `0fe577cbaead...` (`pilot` true, `n` 3). The judge block shows the live verdicts were read: `gpt-6-luna` flip rate 0.0, `muse-ember-1.1` flip rate null (both orders `insufficient_evidence`), equal share 0.0, split rate 0.0. No result is presented; `pilot-scores.json` is not a finding | live |
+
+## Call counts
+
+| Kind | Count |
+|---|---|
+| Arm calls planned | 39 (13 per case x 3 cases, 1 repeat) |
+| Arm launch attempts that completed | 45 (39 VALID, 6 INVALID) |
+| Arm calls killed in flight by the deliberate `kill -9` (3 seats of `panel-small2`; no completion record, moved aside, see D2) | 3 |
+| Arm calls that reached a model | 42 (39 VALID + the 3 killed) |
+| Retries | 6 (each one retry, all VALID) |
+| Units INVALID after retries | 0 |
+| Judge calls of the pilot's own `judge` step | 0 (bound 28) |
+| Judge calls of the earlier substitute exercise (scratch root, row 19, not counted as the pilot's judge step) | 4 (all VALID) |
+| Judge calls of the real `eval judge` on the pilot-judge root (rows 27 to 30; bound 28) | 4 (all VALID, attempt 1, 0 retries) |
+| Total model calls | at most 50 (42 arm calls that reached a model, 4 substitute, 4 real judge) |
+
+The calls in this task did not exceed the plan's run caps (39 arm calls plus at most 28 judge calls, plus the 3 killed calls, the 4 substitute calls and the 4 judge calls of the pilot-judge root).
+
+## Defects found and fixed
+
+All three were found by the interruption and resume mechanic, are in launcher modules (`runner.py`, `runner_supervisor.py`), not in a frozen scorer file, and were fixed with a regression test in `tests/review/decide/eval/test_runner.py`. `eval verify` stays exit 0 (launchers are in the environment record only).
+
+- **D1, a killed supervisor leaves its proxies running.** `kill -9` of the supervisor left one gateway proxy process (it runs in its own session) holding the port of its slot (`41101`). The next supervisor's proxy for that slot would have found the port open (`proxy._ready` treats an open port as ready), so its calls would have gone through the old process and been written to the old call's log, ending INVALID (rule A1, 0 served lines); this consequence is read from `proxy.py`, not run, because the orphan was stopped before any call used its port. Fix: `runner_supervisor.reap_orphan_proxies(private)` is called by `Supervisor.acquire()` after the lock is taken (so never against a live supervisor): it finds processes whose command line names the proxy script and whose `GW_PROXY_LOGFILE` lies under this study's private root, stops them (SIGTERM, then SIGKILL after 5 s) and writes one line to `departures.md`. Tests: `test_a_killed_supervisors_proxy_is_stopped_when_the_next_supervisor_starts` (stops the orphan of this study, leaves another study's proxy alone, writes the departure line) and `test_a_supervisor_refused_by_the_lock_stops_no_proxy`. Live proof: the resume at 19:48:05 stopped the orphan (`departures.md`: "1 proxy process(es) left by an earlier supervisor were stopped at start"; 0 left afterwards). Other processes named like the proxy (the session's own, other studies') were not touched.
+- **D2, a call killed after its inputs were written could never be resumed (`E-INPUT-CHANGED`).** The saved `out/request.json` was written with sorted keys (`runner._request_text`, `sort_keys=True`) while the prompt shows the request in its original key order (also for nested keys), so a new process rebuilt a different prompt and `_write_inputs` refused it (`eval/prompt.sha256 ... differs from its first attempt`). The existing resume test only made an empty attempt folder, so it never compared prompts. Found by the first resume; confirmed by rebuilding the first prompt from the case request (the hash matched). Fix: `_request_text` keeps the key order (`json.dumps(request, indent=2)`). Test: `test_a_resumed_call_rebuilds_the_same_prompt_from_its_saved_request` (written first, failed with the prompts differing; passes after the fix). Effect on this pilot's data (written by the old code): 3 units killed mid-flight (seats `seat-1` and `seat-2` of `panel-small2` on `c01`, and `seat-1` of `panel-small2` on `c03`) were MOVED (not deleted) to `<private pilot root>/_killed-units/` with their run-state entries dropped and a line in `departures.md`, and run again as new first attempts; 4 first-run INVALID seats had their saved request rewritten in the original key order after checking that the rebuilt prompt's sha256 equals the one recorded by their first attempt (4 of 4 matched, one line in `departures.md`); the retries of those 4 then ran as new attempts.
+- **D3, the real error was hidden behind `E-STOPPED`.** When one call of a run failed, every other call stopped with `E-STOPPED`, and `Supervisor.gather` re-raised the first error in submission order, so the command printed only "the run stopped after an error". Fix: `gather` keeps the first error that is neither `E-STOPPED` nor a cancelled call (`_is_secondary`). Test: `test_a_stopped_call_does_not_hide_the_error_that_stopped_the_run`. Found when the first resume printed only `E-STOPPED`.
+
+Failed resumes (no model call in any of them): (1) exit 1 after 61 s with only `E-STOPPED` (the D1 orphan was stopped in this one; D2 was hidden by D3); (2) the same resume rerun with exception logging, which showed `E-INPUT-CHANGED` as the real error (D2); (3) after the D2 fix and the move of the 3 killed units, exit 1 `E-INPUT-CHANGED` after 65 s for the 4 legacy INVALID seats (3 other units ran and finished VALID in this one); (4) after the 4 request files were repaired, exit 0.
+
+## Observations that need no code change
+
+- The 6 INVALID attempts are the launcher shim's binary path missing for a moment (exit 126 or 127, 0.005 s, no model call), twice in bursts (4 within one second, then 2). It is an environment fault, retried by design; it was also seen once in LR-0. LR-4 should expect a few percent of attempts to be retried (6 of 45 here, 13 percent).
+- The 3 development cases are too easy to exercise the judge: every arm picked the invented key's option, so the pair list was empty. Rows 27 to 30 therefore prove the `judge` step on a second root, which holds the same results with one planted differing pick.
+- `freeze` hashes the case files under `dev/` (the pilot's `case_dir`), not the pilot root's own `cases/` and `keys/` copies that `score` and `eval audit` read. The copies were checked byte-identical before and after the run. This applies to the pilot only: study 1 has no `case_dir`, so its private root is the case root.
+- `score` on the pilot gives 0 valid cases per arm (1 repeat); that is the rule (2 valid repeats), not a defect.
+
+## Elapsed time and projection
+
+- Live arm run: first call 19:45:09, last 19:59:24 (14 min 15 s of wall time, including the deliberate kill, the 60 s backoffs, three failed resumes and the repairs); the final clean resume took 195 s for 33 units. Pilot `judge` 1 s (0 calls); substitute exercise 12 s; real `eval judge` on the pilot-judge root 15 s (4 calls); `score` and `verify` a few seconds each.
+- The VALID arm calls took 17.0 s on average (median 7.3 s, p90 40.3 s, max 87.7 s; `glm-5.4` 38.7 s on average over 13 calls, the other models 3.0 to 9.2 s) on small invented prompts.
+- Projection for LR-4 (one line): 585 arm calls (15 cases x 3 repeats x 13) over `proxy_slots` 3 is about 0.9 h at the pilot's mean call time and 2.2 h at its p90; the case-sized p90 of `lr0-smoke.md` (57.3 s) gives 585 x 57.3 / 3 = 3.1 h, plus the wait of about 13 percent retried attempts (60 s each, spread over the 3 slots, about 0.4 h), so plan on about 3.5 h; the figure of `lr0-smoke.md` (624 calls, 3.3 h without and 4.3 h with retries) stays the planning figure at 16 cases.
+
+## Tests and checks run
+
+- `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/review -q`: 1859 passed, 1 skipped; `uv run ruff check src/superclaude/cli/review tests/review/decide`: passed (`artifacts/t15-test.log`, `rc=pytest:0 ruff:0`). The layer test `tests/review/decide/test_layers.py` is in that run.
+- Code changed: `src/superclaude/cli/review/decide/eval/runner.py` (`_request_text`), `src/superclaude/cli/review/decide/eval/runner_supervisor.py` (`reap_orphan_proxies`, `_proxy_log_of`, `_alive`, `_is_secondary`, `Supervisor.acquire`, `Supervisor.gather`), `tests/review/decide/eval/test_runner.py` (4 new tests). Neither module is in the frozen scorer closure.
+- Fix pass for review findings F1.1 and F1.2 (judge step proof and the freeze-root claims): no source or test file changed; only this file, `artifacts/t15-leak-guard.log` and the private pilot-judge root changed, so `artifacts/t15-test.log` stays as written by the first pass.
+- Leak guard: `artifacts/t15-leak-guard.log`.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T15/prompt-1-1.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T15/prompt-1-1.md
new file mode 100644
index 000000000..d4dc3cdc4
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T15/prompt-1-1.md
@@ -0,0 +1,558 @@
+9ec1b8e490740f80a38c901a07b996251ca4bcd4
+Review one task for spec compliance.
+
+Task brief: ## Task 15: Run the pilot study on the development cases (LR-3)
+
+Depends on: Task 9, Task 12, Task 14
+
+Create the pilot study in its own private root `<private data root>/owner30-s1-pilot/` (every pilot command takes that folder as `--study`; nothing of the pilot is committed). Its `study.json` is marked `pilot: true`, has study id `owner30-s1-pilot`, `n` equal to the count of development cases that survived Task 14 (3 when none failed) [R2-M1], `case_dir` set to `dev` (the value must match `[A-Za-z0-9_-]+`, so no slash) [R2-N1], and the same two `judges` as study 1 (`gpt-6-luna` and `muse-ember-1.1`, each at the effort Task 12 recorded as accepted), because the `judge` step refuses a study without judges. Its `arms.json` holds the arms of study 1 that remain after Task 12, over the surviving development cases [R2-N2]. Its `analysis-plan.md` holds the thresholds that study 1 will use: 0.9 comparable, 0.10 unresolved, 6 minimum split, 0.5 equal share, `wide_margin_bad_ratio` 0.75, `wide_margin_consistency` "no lower", and the bootstrap seed 917, an integer chosen here [R2-M2]. Its `leak-audit.json` is the one of Task 14. `score` reads cases from `<study>/cases`, so the pilot root holds a `cases/` folder (a copy of the development case files) and a `keys/` folder (a copy of their keys) [R2-F3], because pilot `score` reads `<study>/cases` and `<study>/keys` and pilot `eval audit` reads `<study>/keys` and refuses with `E-NOTHING-AUDITED` without them (fix the owning module among `score.py`, `freeze.py` and `leak.py` in its own file with tests if the copy is not enough). Run `eval freeze` and `eval verify` on the pilot study before its first call, then run those arms with 1 repeat each (13 calls per case when all five arms remain, so 13 times the surviving development case count, 39 when 3 survive [R2-M1]) plus the judge calls (at most 4 times the sum over those cases of C(m_c, 2), with m_c the option count of case c), then `judge` and `score` (with `--isolation-ok` only if `./artifacts/lr0-smoke.md` states the isolation verdict as confirmed). `score` on a pilot writes `pilot-scores.json`, which no report quotes as a result. The purpose is to prove the mechanics end to end: lock and a killed supervisor leaving no lock, resume after a deliberate interruption, retries, INVALID handling, key holdback, the 6-word audit, report rendering (rendered from a synthetic scores file, since `report` reads only `scores.json`), a second `score` refused, `score` refused with a pending call, `freeze` and `verify`, frozen-copy loading, the late-served-line behaviour, and the COMPARABLE path (one repeat cannot make a case comparable; run the COMPARABLE path once on a synthetic study). Write `./artifacts/pilot-mechanics.md` listing the development case count used [R2-M1], each mechanic exercised and its result, with no case text and no scores presented as findings.
+
+Acceptance criteria:
+- `./artifacts/pilot-mechanics.md` shows the pilot's own freeze and `eval verify` exit 0 before the first call, the pilot `judge` step finishing with its two judges, a run interrupted and resumed with only unfinished cells re-launched, a second supervisor refused, a killed supervisor leaving no stale lock, a second `score` and a score with a pending call refused, `eval audit` clean, and every output file recording `freeze_root`.
+- Defects found are fixed in the owning module's file with a regression test before Task 16 starts, each recorded in `./artifacts/pilot-mechanics.md`.
+
+AC ids (in the order of the Acceptance criteria list): T15.AC1, T15.AC2
+
+Notes for the reviewer (facts of this run; verify them, do not trust them):
+- Task 15 is a live run (LR-3) under the paid-run Ruling line of Task 12 in the ledger (last lines of progress.md). Its evidence is private and sits outside every checkout. The pilot root is the folder `owner30-s1-pilot/` inside the private data root `<private data root>/` (full path in the artifact `pilot-mechanics.md`); the 3 development cases are INVENTED, so you MAY read inside the pilot root and `dev/` (study.json, arms.json, analysis-plan.md, run-state, models rows, freeze.json, pilot-scores.json, the judge folders). You must NOT read anything under `owner30-s1/` (the real study root) except `leak-audit.json`, nor `comments.json`. Do not quote development case or key text in your report (the repository is public); numbers, ids and rule ids only.
+- Check each acceptance criterion against live evidence, especially: (a) the pilot's own freeze and `eval verify` exit 0 BEFORE the first call (compare the freeze time with the first call row); (b) "the pilot judge step finishing with its two judges": the pilot's own judge step made 0 calls because every arm picked the invented key's option, and the implementer ran ONE invented pair through the real judge units in a scratch root, 4 calls. Decide whether that satisfies the criterion or is a Missing item, and say what the consequence is for later tasks; (c) a run interrupted and resumed with only unfinished cells re-launched; (d) second supervisor refused, killed supervisor leaves no stale lock, second `score` refused, score with a pending call refused, `eval audit` clean; (e) every output file records `freeze_root`; (f) defects D1 to D3 fixed in the owning module with a regression test each, and recorded in the artifact. Read the three code diffs and judge whether each fix is correct and whether the regression tests would fail without it.
+- Known notes from the implementer: the freeze hashes the case files under `dev/`, not the pilot root's own `cases/` and `keys/` copies; the pilot's saved request files of 4 units were rewritten in original key order after the rebuilt prompt hash matched; 3 killed units were moved to `_killed-units/` in the pilot root with run-state entries dropped; the Task 14 saved prompt `retries/T14/prompt-1-1.md` was reworded (absolute private path phrases replaced with `<private data root>/` and `<private work folder>/`), a file of another task.
+- Judge whether the fixes change anything study 1 relies on when it is frozen in Task 16 (frozen launchers include runner_env/runner_supervisor/judge per freeze.py `LAUNCHERS`).
+Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
+- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
+- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `<private data root>/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `<private data root>/` beside the study folders, never inside a study root's `cases/` folder.
+- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`<private data root>/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `<private data root>/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
+- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
+- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
+- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
+- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
+- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
+Start sha: 9ec1b8e490740f80a38c901a07b996251ca4bcd4
+Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md
+new file mode 100644
+index 000000000..cd3e47b28
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md
+@@ -0,0 +1,92 @@
++# Pilot mechanics (Task 15, LR-3)
++
++Date: 2026-12-19. Numbers, opaque ids (`c01` to `c03`, `p01` and so on), rule ids and file names only. No case text, option text, key quote, raw model reply or per-case judge reason. No gateway address, key or token appears here (variable names only: `CCSESSION_GATEWAY_URL`, `ANTHROPIC_AUTH_TOKEN`). The pilot's calls are not scored for any result: they prove mechanics. `pilot-scores.json` is not a finding.
++
++`<private pilot root>` is the folder `owner30-s1-pilot/` in the private data root; `<private data root>` holds `dev/`, `probes/` and the study folders. Every output file of the pilot records the freeze root `27d1f1b4c2bf...` (prefix of the sha256 root printed by `eval freeze`).
++
++## Set-up
++
++- Development cases used: **3** (`c01` to `c03`, all survived Task 14; option counts 3, 2 and 3, so the judge-call bound is 4 x (3 + 1 + 3) = 28).
++- `study.json`: `pilot: true`, study id `owner30-s1-pilot`, `n` 3, `case_dir` `dev`, `E` 3, `repeats` 1 (the plan runs 1 repeat; with `repeats` 3 the judge pair list would look for repeats 2 and 3), `proxy_slots` 3, judges `J1` = `gpt-6-luna` and `J2` = `muse-ember-1.1`, both at effort `high` (the accepted efforts of `lr0-smoke.md`).
++- `arms.json`: all 5 arms of study 1 remain (no arm was removed in Task 12): `v0-t1b`, `v0-t3`, `panel-wonsol`, `panel-small3`, `panel-small2`, each `effort: high`, config `v0`, chair `first` for the panels. Resolved models: `claude-sonnet-5-5`; `glm-5.4`; `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`; `claude-haiku-5-5`, `glm-5.4`, `qwen4-max`; `glm-5.4`, `qwen4-max`. 13 calls per case, 39 in all.
++- `analysis-plan.md`: bootstrap seed 917, comparable 0.9, unresolved 0.10, equal share 0.5, minimum discordant cases for a split 6, `wide_margin_bad_ratio` 0.75, `wide_margin_consistency` "no lower", judge-call bound 28.
++- `cases/` (3 files) and `keys/` (3 files) in the pilot root are byte-identical copies of the `dev/` files (`cmp`, checked before the run and again after it).
++- `.dev/decide-eval/studies/owner30-s1/` was not created (Task 16).
++- Gateway: no `GW_PROXY_UPSTREAM`; `resolve_upstream` took `CCSESSION_GATEWAY_URL` (no `--upstream` flag was passed). Launch settings as in `lr0-smoke.md`: private HOME fallback (`--isolation home`), `--setting-sources user`, `CLAUDE_CODE_PLUGIN_DIRS` emptied, `--tools ""`, `--effort high`.
++- `score` was run with `--isolation-ok` because `lr0-smoke.md` states the isolation verdict as **confirmed**.
++
++## Mechanics exercised
++
++| # | Mechanic | Result | Evidence |
++|---|---|---|---|
++| 1 | `eval verify` before any freeze | exit 1 `E-FREEZE-INPUT` (no `freeze.json`) | live |
++| 2 | `eval freeze` of the pilot before the first call | **exit 0**, 5 arms resolved, root `27d1f1b4c2bf...` | live |
++| 3 | `eval verify` before the first call | **exit 0** | live |
++| 4 | `eval freeze` a second time | exit 1 `E-ALREADY-FROZEN` | live |
++| 5 | Lock: the lock file is taken by `run` | `supervisor.lock` holds the pid (8 bytes), `run-state.json` created within 2 s | live |
++| 6 | A second supervisor while the first runs | **exit 1 `E-LOCKED`**, no call launched | live (and `test_a_second_supervisor_exits_1`) |
++| 7 | A killed supervisor leaves no stale lock | after `kill -9` of the whole process group at 6 units complete and 3 running, `flock -n` on `supervisor.lock` succeeded (rc 0) and the next `run` took the lock; 0 processes of the group left (one proxy process in its own session survived, see D1); the lock file stays, the lock does not | live (and `test_a_killed_supervisor_leaves_no_stale_lock`) |
++| 8 | `score` with calls still open | **exit 1**, the scorer's `E-CALLS-OPEN` (via `E-SCORE`), 0 score files written | live, right after the kill (26 units pending, 3 running) |
++| 9 | Resume after the deliberate interruption | the final `run` exited 0 in 195 s. It launched **32** units and no unit a second time; the 6 completion records of the first run were byte-identical afterwards (`sha256sum -c`); 39 of 39 units complete. See defects D1 to D3 below for the three faults the resume exposed (all fixed) | live |
++| 10 | Retries | 6 attempts ended INVALID (rules `I1,I2,A1,A3,I8`, exit code 127 five times and 126 once, 0.005 s each, retryable): the launcher shim's own binary path was missing for a moment (the same transient as in the first LR-0 run). The supervisor launched a new attempt with identical inputs: **6 of 6 retried attempts were VALID**. For the 2 seats that went INVALID in the final run the wait was exactly 60 s (19:57:30 to 19:58:30) and the panel's chair ran only after both retried seats were VALID (19:58:42). The other 4 INVALID attempts were made by the first run, which was killed during their wait; their retries ran in the resume as attempt 3, with no new wait, because the failed resumes (D2) had already left an empty attempt-2 folder, and an empty folder counts as "stopped before any reply" and is launched at once. The delays 60 s and 300 s and the identical inputs are also pinned by `test_an_infrastructure_fault_is_retried_after_60_and_300_seconds_with_identical_inputs` | live + test |
++| 11 | INVALID handling | 0 units ended INVALID after retries in the live run, so the stop of an arm over 10 percent INVALID cases did not trigger. The paths that did not occur live are pinned by tests: `test_a_call_still_invalid_after_two_retries_is_invalid`, `test_an_invalid_seat_makes_the_repeat_invalid_and_the_chair_never_runs`, `test_resuming_an_invalid_seat_cell_keeps_its_invalid_chair_and_does_not_block`, `test_an_arm_with_too_many_invalid_cases_is_stopped_and_reported`, `test_two_seats_served_by_one_model_make_the_repeat_invalid` (all pass). Live, a panel seat that went INVALID kept its chair from running until the retry gave a VALID seat (row 10) | live + tests |
++| 12 | Key holdback | no key opener among the runner modules except the pair builder (`runner_judge.py`); `test_no_key_byte_reaches_a_child_and_only_the_pair_builder_opens_keys` and `test_only_the_pair_builder_names_the_key_folder_among_the_runner_modules` pass; a search of `runs/`, `scores/` and `_killed-units/` for the first 60 characters of each of the 3 owner-word strings found **0 files**; the same search of the judge exercise root found 0 files | live + tests |
++| 13 | The 6-word `eval audit` on the pilot, clean | **exit 0**: `39 prompt file(s) searched, 0 hit(s)` (the 39 `request.json` files) | live |
++| 14 | The 6-word audit fires on a deliberate failing synthetic run | a synthetic study whose one prompt file repeats a 6-word sequence of the invented key: **exit 1 `E-AUDIT-HIT`**, 1 hit; the same study with no prompt file: exit 1 `E-NOTHING-AUDITED` | synthetic (scratch folder under `/tmp`, outside every checkout) |
++| 15 | Frozen-copy loading | every command of the pilot (`run`, `judge`, `score`) passed the prelude: installed scorer modules equal their frozen copies, and the frozen entry script's `modules` call loaded **13 modules, all under `frozen/`** (checked directly again at the end). Refusals pinned by `test_the_frozen_entry_must_load_its_modules_from_frozen`, `test_an_installed_module_that_differs_from_its_frozen_copy_is_refused` and 4 `test_one_changed_byte_after_freeze_makes_run_judge_and_score_refuse` cases (all pass) | live + tests |
++| 16 | The environment record is reported and never gates `verify` | after the fixes, `eval verify` exit 0 and printed that `launchers.runner.py` and `launchers.runner_supervisor.py` changed since the freeze | live |
++| 17 | Late-served-line behaviour | all **39 of 39** VALID calls have exactly 1 `RESPONSE backend served model=` line and 0 `REQUEST alias=` lines in the call's own `proxy.log`; no call lost its served line when its proxy was stopped right after the stream ended (so no wait was added; the same result as LR-0, 40 of 40 there). The 6 INVALID attempts have 0 served lines because no model call was made (exit 126 or 127) | live |
++| 18 | `judge` step of the pilot, two judges | **exit 0, `calls=0`** in 1 s: all **15 of 15** (arm, case) results picked the invented key's option, so the pair list holds no pair (no differing pick, no differing pair of arms). The pilot's own data therefore did not exercise a judge call | live |
++| 19 | Judge machinery, live, both judges | because of row 18, one extra run of the real judge units (`rj.judge_units` through the real `Supervisor`) on one invented pair of case `c01`, in a scratch root outside every checkout: **4 calls (2 judges x 2 orders), 4 of 4 VALID on attempt 1, 4 of 4 `verdict.json` record the freeze root**, 12 s. Verdicts are not findings | live (scratch) |
++| 20 | `score` of the pilot | **exit 0** with `--isolation-ok`, wrote `scores/pilot-scores.json` and `scores/pilot-scores-private.json` (both record `freeze_root`; `pilot` true, `n` 3, `gates.isolation_ok` true, `gates.calibration_passed` false because a pilot has no calibration). Every arm shows 0 valid cases: 1 repeat is below the 2 valid repeats a case needs (expected; one repeat cannot make a case comparable) | live |
++| 21 | A second `score` | **exit 1 `E-ALREADY-SCORED`** | live |
++| 22 | `report` on the pilot root | exit 1 `E-NO-SCORES` (it reads only `scores.json`, which a pilot never writes) | live |
++| 23 | Report rendering from a SYNTHETIC scores file | a synthetic study of 16 cases scored by `score_study`; `eval report` exit 0, wrote 4 files (`report.md`, 2 summaries, `report-public.md`); each file shows the freeze root; `report-public.md` carries the n = 16 limits heading | synthetic |
++| 24 | The COMPARABLE path on a synthetic study | 16 cases, 3 repeats each: `comparable` 16 of 16 (15 needed), 0 non-comparable cases, k+ 12, k- 1, outcome `BETTER`. A second synthetic `score` on it: exit 1 `E-ALREADY-SCORED` | synthetic |
++| 25 | `verify` at the end | exit 0, root unchanged | live |
++| 26 | Every output file records `freeze_root` | unit completion records 39 of 39; unit `timing.json` 39 of 39; attempt `complete.json` 45 of 45; attempt `timing.json` 45 of 45; `run-state.json`; `pilot-scores.json` and `pilot-scores-private.json`; the 4 judge-exercise `verdict.json`; the 4 files of the synthetic report. Raw call records (`models.jsonl`, `result.json`, `request.json`, `proxy.log`, `stdout.jsonl`) carry no field of their own: each unit's completion record lists their sha256 and the resume check refuses a mismatch | live |
++
++## Call counts
++
++| Kind | Count |
++|---|---|
++| Arm calls planned | 39 (13 per case x 3 cases, 1 repeat) |
++| Arm launch attempts that completed | 45 (39 VALID, 6 INVALID) |
++| Arm calls killed in flight by the deliberate `kill -9` (3 seats of `panel-small2`; no completion record, moved aside, see D2) | 3 |
++| Arm calls that reached a model | 42 (39 VALID + the 3 killed) |
++| Retries | 6 (each one retry, all VALID) |
++| Units INVALID after retries | 0 |
++| Judge calls of the pilot's own `judge` step | 0 (bound 28) |
++| Judge calls of the live exercise (scratch root) | 4 (all VALID) |
++| Total model calls | at most 46 |
++
++The calls in this task did not exceed the plan's run caps (39 arm calls plus at most 28 judge calls, plus the 3 killed and 4 exercise calls).
++
++## Defects found and fixed
++
++All three were found by the interruption and resume mechanic, are in launcher modules (`runner.py`, `runner_supervisor.py`), not in a frozen scorer file, and were fixed with a regression test in `tests/review/decide/eval/test_runner.py`. `eval verify` stays exit 0 (launchers are in the environment record only).
++
++- **D1, a killed supervisor leaves its proxies running.** `kill -9` of the supervisor left one gateway proxy process (it runs in its own session) holding the port of its slot (`41101`). The next supervisor's proxy for that slot would have found the port open (`proxy._ready` treats an open port as ready), so its calls would have gone through the old process and been written to the old call's log, ending INVALID (rule A1, 0 served lines); this consequence is read from `proxy.py`, not run, because the orphan was stopped before any call used its port. Fix: `runner_supervisor.reap_orphan_proxies(private)` is called by `Supervisor.acquire()` after the lock is taken (so never against a live supervisor): it finds processes whose command line names the proxy script and whose `GW_PROXY_LOGFILE` lies under this study's private root, stops them (SIGTERM, then SIGKILL after 5 s) and writes one line to `departures.md`. Tests: `test_a_killed_supervisors_proxy_is_stopped_when_the_next_supervisor_starts` (stops the orphan of this study, leaves another study's proxy alone, writes the departure line) and `test_a_supervisor_refused_by_the_lock_stops_no_proxy`. Live proof: the resume at 19:48:05 stopped the orphan (`departures.md`: "1 proxy process(es) left by an earlier supervisor were stopped at start"; 0 left afterwards). Other processes named like the proxy (the session's own, other studies') were not touched.
++- **D2, a call killed after its inputs were written could never be resumed (`E-INPUT-CHANGED`).** The saved `out/request.json` was written with sorted keys (`runner._request_text`, `sort_keys=True`) while the prompt shows the request in its original key order (also for nested keys), so a new process rebuilt a different prompt and `_write_inputs` refused it (`eval/prompt.sha256 ... differs from its first attempt`). The existing resume test only made an empty attempt folder, so it never compared prompts. Found by the first resume; confirmed by rebuilding the first prompt from the case request (the hash matched). Fix: `_request_text` keeps the key order (`json.dumps(request, indent=2)`). Test: `test_a_resumed_call_rebuilds_the_same_prompt_from_its_saved_request` (written first, failed with the prompts differing; passes after the fix). Effect on this pilot's data (written by the old code): 3 units killed mid-flight (seats `seat-1` and `seat-2` of `panel-small2` on `c01`, and `seat-1` of `panel-small2` on `c03`) were MOVED (not deleted) to `<private pilot root>/_killed-units/` with their run-state entries dropped and a line in `departures.md`, and run again as new first attempts; 4 first-run INVALID seats had their saved request rewritten in the original key order after checking that the rebuilt prompt's sha256 equals the one recorded by their first attempt (4 of 4 matched, one line in `departures.md`); the retries of those 4 then ran as new attempts.
++- **D3, the real error was hidden behind `E-STOPPED`.** When one call of a run failed, every other call stopped with `E-STOPPED`, and `Supervisor.gather` re-raised the first error in submission order, so the command printed only "the run stopped after an error". Fix: `gather` keeps the first error that is neither `E-STOPPED` nor a cancelled call (`_is_secondary`). Test: `test_a_stopped_call_does_not_hide_the_error_that_stopped_the_run`. Found when the first resume printed only `E-STOPPED`.
++
++Failed resumes (no model call in any of them): (1) exit 1 after 61 s with only `E-STOPPED` (the D1 orphan was stopped in this one; D2 was hidden by D3); (2) the same resume rerun with exception logging, which showed `E-INPUT-CHANGED` as the real error (D2); (3) after the D2 fix and the move of the 3 killed units, exit 1 `E-INPUT-CHANGED` after 65 s for the 4 legacy INVALID seats (3 other units ran and finished VALID in this one); (4) after the 4 request files were repaired, exit 0.
++
++## Observations that need no code change
++
++- The 6 INVALID attempts are the launcher shim's binary path missing for a moment (exit 126 or 127, 0.005 s, no model call), twice in bursts (4 within one second, then 2). It is an environment fault, retried by design; it was also seen once in LR-0. LR-4 should expect a few percent of attempts to be retried (6 of 45 here, 13 percent).
++- The 3 development cases are too easy to exercise the judge: every arm picked the invented key's option, so the pair list was empty. Row 19 covers the judge units on one invented pair.
++- `freeze` hashes the case files under `dev/` (the pilot's `case_dir`), not the pilot root's own `cases/` and `keys/` copies that `score` and `eval audit` read. The copies were checked byte-identical before and after the run. This applies to the pilot only: study 1 has no `case_dir`, so its private root is the case root.
++- `score` on the pilot gives 0 valid cases per arm (1 repeat); that is the rule (2 valid repeats), not a defect.
++
++## Elapsed time and projection
++
++- Live arm run: first call 19:45:09, last 19:59:24 (14 min 15 s of wall time, including the deliberate kill, the 60 s backoffs, three failed resumes and the repairs); the final clean resume took 195 s for 32 units. Pilot `judge` 1 s; live judge exercise 12 s; `score` and `verify` a few seconds each.
++- The VALID arm calls took 17.0 s on average (median 7.3 s, p90 40.3 s, max 87.7 s; `glm-5.4` 38.7 s on average over 13 calls, the other models 3.0 to 9.2 s) on small invented prompts.
++- Projection for LR-4 (one line): 585 arm calls (15 cases x 3 repeats x 13) over `proxy_slots` 3 is about 0.9 h at the pilot's mean call time and 2.2 h at its p90; the case-sized p90 of `lr0-smoke.md` (57.3 s) gives 585 x 57.3 / 3 = 3.1 h, plus the wait of about 13 percent retried attempts (60 s each, spread over the 3 slots, about 0.4 h), so plan on about 3.5 h; the figure of `lr0-smoke.md` (624 calls, 3.3 h without and 4.3 h with retries) stays the planning figure at 16 cases.
++
++## Tests and checks run
++
++- `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/review -q`: 1859 passed, 1 skipped; `uv run ruff check src/superclaude/cli/review tests/review/decide`: passed (`artifacts/t15-test.log`, `rc=pytest:0 ruff:0`). The layer test `tests/review/decide/test_layers.py` is in that run.
++- Code changed: `src/superclaude/cli/review/decide/eval/runner.py` (`_request_text`), `src/superclaude/cli/review/decide/eval/runner_supervisor.py` (`reap_orphan_proxies`, `_proxy_log_of`, `_alive`, `_is_secondary`, `Supervisor.acquire`, `Supervisor.gather`), `tests/review/decide/eval/test_runner.py` (4 new tests). Neither module is in the frozen scorer closure.
++- Leak guard: `artifacts/t15-leak-guard.log`.
+diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T14/prompt-1-1.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T14/prompt-1-1.md
+index 0bd45ada0..6030d883a 100644
+--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T14/prompt-1-1.md
++++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T14/prompt-1-1.md
+@@ -165,7 +165,7 @@ index 22a5daaa9..3b1dcb6c4 100644
+  - Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
+  - Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
+  - Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
+--- Driver files (private, not committed), all in `<private data root>/work/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
++-- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+ +- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+  
+  ## Where the upstream comes from (unverified item: upstream source)
+@@ -174,7 +174,7 @@ index 22a5daaa9..3b1dcb6c4 100644
+  ## Interactive run of `/sc:decide` (installed command)
+  
+  - `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
+--- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private data root>/work/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
++-- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+ +- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+  - `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.
+  
+@@ -183,7 +183,7 @@ index 22a5daaa9..3b1dcb6c4 100644
+  
+  ## Evidence file names
+  
+--All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private data root>/work/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
++-All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+ +All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+  
+  ## Departures and removed arms
+@@ -196,11 +196,11 @@ index 68c8e884f..f3dc03a5a 100644
+  +- Command shape of every call: `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --tools "" --effort high` (printed from `ClaudeProcess.build_command`).
+  +- Effort: `high` for all nine models (the plan's explicit effort; `glm-5.4` is never `medium`).
+  +- Isolation mode: the private-HOME fallback (`--isolation home`, the default): private HOME under the call's scratch folder, XDG folders and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id. `--bare` was not tried (the plan allows either; the private HOME works).
+--+- Call parent HOME: a TEST HOME (`<private data root>/work/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
++-+- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
+ ++- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
+  +- Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
+  +- Prompts: synthetic invented text only. Per model: one tiny check prompt (405 bytes), two case-sized prompts (100,334 and 100,483 bytes).
+--+- Driver files (private, not committed): `<private data root>/work/smoke/smoke.py`, `smoke_many.py`.
++-+- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
+ ++- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
+  +
+  +## Where GW_PROXY_UPSTREAM comes from (unverified item: upstream URL source)
+@@ -209,7 +209,7 @@ index 68c8e884f..f3dc03a5a 100644
+  +## Interactive run of `/sc:decide` (installed command)
+  +
+  +- `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
+--+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private data root>/work/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
++-+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+ ++- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+  +- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row has status `ok` and a valid option id.
+  +
+@@ -218,7 +218,7 @@ index 68c8e884f..f3dc03a5a 100644
+  +
+  +## Evidence file names
+  +
+--+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Matrix summaries: `<private data root>/work/smoke/results.jsonl`, `many.out`.
++-+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
+ ++All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
+  +
+  +## Departures and removed arms
+@@ -231,7 +231,7 @@ index cd6636cc7..50a5bda6e 100644
+  +- Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
+  +- Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
+  +- Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
+--+- Driver files (private, not committed), all in `<private data root>/work/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
++-+- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+ ++- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+  +
+  +## Where the upstream comes from (unverified item: upstream source)
+@@ -240,7 +240,7 @@ index cd6636cc7..50a5bda6e 100644
+  +## Interactive run of `/sc:decide` (installed command)
+  +
+  +- `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
+--+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private data root>/work/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
++-+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+ ++- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+  +- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.
+  +
+@@ -249,7 +249,7 @@ index cd6636cc7..50a5bda6e 100644
+  +
+  +## Evidence file names
+  +
+--+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private data root>/work/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
++-+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+ ++All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+  +
+  +## Departures and removed arms
+@@ -258,17 +258,17 @@ index cd6636cc7..50a5bda6e 100644
+  +- Command shape of every call, new configuration (repeat and all future calls): `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --setting-sources user --tools "" --effort high` (`--bare` first when `--isolation bare` is chosen). Environment of the call: private HOME under the call's scratch folder, the four XDG variables and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id, and `CLAUDE_CODE_PLUGIN_DIRS` set to the empty string (it overrides the inherited value; the launching session exports it for its own inline plugin).
+   - Effort: `high` for all nine models (the plan's explicit effort; `glm-5.4` is never `medium`).
+  -- Isolation mode: the private-HOME fallback (`--isolation home`, the default): private HOME under the call's scratch folder, XDG folders and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id. `--bare` was not tried (the plan allows either; the private HOME works).
+---- Call parent HOME: a TEST HOME (`<private data root>/work/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
++--- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
+ +-- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
+  +- Isolation mode: the private-HOME fallback (`--isolation home`, the default). `--bare` was not tried (the plan allows either; the private HOME with the settings limit works).
+  +- Working folder of a call: `<private root>/scratch/<call id>/cwd`, which sits under the owner's home tree. That placement is why the first run leaked (see "Isolation"); the new settings make it safe, so the folder was not moved.
+  +- Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
+   - Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
+  -- Prompts: synthetic invented text only. Per model: one tiny check prompt (405 bytes), two case-sized prompts (100,334 and 100,483 bytes).
+---- Driver files (private, not committed): `<private data root>/work/smoke/smoke.py`, `smoke_many.py`.
++--- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
+ +-- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
+  +- Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
+--+- Driver files (private, not committed), all in `<private data root>/work/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
++-+- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+ ++- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+   
+  -## Where GW_PROXY_UPSTREAM comes from (unverified item: upstream URL source)
+@@ -277,7 +277,7 @@ index cd6636cc7..50a5bda6e 100644
+   ## Interactive run of `/sc:decide` (installed command)
+   
+   - `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
+-- - Run on a synthetic request (one invented decision, two options, `config` v0) at `<private data root>/work/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
++- - Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+ + - Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+  -- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row has status `ok` and a valid option id.
+  +- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.
+@@ -286,8 +286,8 @@ index cd6636cc7..50a5bda6e 100644
+   
+   ## Evidence file names
+   
+---All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Matrix summaries: `<private data root>/work/smoke/results.jsonl`, `many.out`.
+--+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private data root>/work/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
++--All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
++-+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+ +-All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
+ ++All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+   
+diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log
+new file mode 100644
+index 000000000..0376a54d4
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log
+@@ -0,0 +1 @@
++leak-guard: 284 staged file(s), 30 private source(s), 0 hit(s)
+diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-test.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-test.log
+new file mode 100644
+index 000000000..4f7c1cbe5
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-test.log
+@@ -0,0 +1,6 @@
++T15 test run, 2026-12-19T20:02:45Z
++command: PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/review -q
++======================= 1859 passed, 1 skipped in 58.93s =======================
++command: uv run ruff check src/superclaude/cli/review tests/review/decide
++All checks passed!
++rc=pytest:0 ruff:0
+diff --git a/src/superclaude/cli/review/decide/eval/runner.py b/src/superclaude/cli/review/decide/eval/runner.py
+index 8c1cfb7d6..fb3689b2d 100644
+--- a/src/superclaude/cli/review/decide/eval/runner.py
++++ b/src/superclaude/cli/review/decide/eval/runner.py
+@@ -387,7 +387,9 @@ def build_call_request(
+ 
+ 
+ def _request_text(request: dict[str, Any]) -> str:
+-    return json.dumps(request, indent=2, sort_keys=True) + "\n"
++    # Key order is kept (not sorted): the prompt shows the request in this order, and a resumed
++    # call rebuilds its prompt from this file, so a reloaded request must dump the same way.
++    return json.dumps(request, indent=2) + "\n"
+ 
+ 
+ def _rows_of(reply: str | None) -> list[Any] | None:
+diff --git a/src/superclaude/cli/review/decide/eval/runner_supervisor.py b/src/superclaude/cli/review/decide/eval/runner_supervisor.py
+index cda382880..fd263e793 100644
+--- a/src/superclaude/cli/review/decide/eval/runner_supervisor.py
++++ b/src/superclaude/cli/review/decide/eval/runner_supervisor.py
+@@ -29,10 +29,12 @@ import os
+ import queue
+ import re
+ import shutil
++import signal
+ import sys
+ import threading
++import time
+ from collections.abc import Callable, Iterable
+-from concurrent.futures import Future, ThreadPoolExecutor
++from concurrent.futures import CancelledError, Future, ThreadPoolExecutor
+ from dataclasses import dataclass, field
+ from pathlib import Path
+ from typing import Any, NamedTuple
+@@ -68,6 +70,67 @@ _ATTEMPT_RE = re.compile(r"attempt-(\d+)$")
+ _SAFE = re.compile(r"[^A-Za-z0-9._-]")
+ 
+ 
++PROXY_SCRIPT_NAME = "local-gateway-alias-proxy.py"
++
++
++def _proxy_log_of(pid_dir: Path) -> str | None:
++    """`GW_PROXY_LOGFILE` of a running proxy process (found by its script name), else None."""
++    try:
++        argv = (pid_dir / "cmdline").read_bytes().split(b"\0")
++        if not any(a.endswith(PROXY_SCRIPT_NAME.encode()) for a in argv):
++            return None
++        for item in (pid_dir / "environ").read_bytes().split(b"\0"):
++            if item.startswith(b"GW_PROXY_LOGFILE="):
++                return item.split(b"=", 1)[1].decode("utf-8", "replace")
++    except OSError:  # gone, or another user's process
++        return None
++    return None
++
++
++def _alive(pid_dir: Path) -> bool:
++    try:
++        return (pid_dir / "stat").read_text().rsplit(")", 1)[1].split()[0] != "Z"
++    except (OSError, IndexError):
++        return False
++
++
++def reap_orphan_proxies(
++    private: Path, *, proc: Path = Path("/proc"), grace_s: float = 5.0
++) -> int:
++    """Stop every proxy process whose log file lies under `private`; returns how many.
++
++    Call it only with the study lock held: such a process then belongs to a supervisor that
++    died (a SIGKILL leaves its proxies running, each holding its slot's port, and the next
++    run's proxy would answer on the old process and write the old log). Linux only (`proc`);
++    without `/proc` nothing is found."""
++    root = private.absolute()
++    mine = str(os.getpid())
++    found: list[Path] = []
++    try:
++        folders = [p for p in proc.iterdir() if p.name.isdigit() and p.name != mine]
++    except OSError:
++        return 0
++    for folder in folders:
++        log = _proxy_log_of(folder)
++        if log and Path(log).absolute().is_relative_to(root):
++            found.append(folder)
++    for folder in found:
++        try:
++            os.kill(int(folder.name), signal.SIGTERM)
++        except OSError:
++            continue
++    deadline = time.monotonic() + grace_s
++    while time.monotonic() < deadline and any(_alive(f) for f in found):
++        time.sleep(0.05)
++    for folder in found:
++        if _alive(folder):
++            try:
++                os.kill(int(folder.name), signal.SIGKILL)
++            except OSError:
++                pass
++    return len(found)
++
++
+ class UnitKey(NamedTuple):
+     arm_id: str
+     case_id: str
+@@ -75,6 +138,11 @@ class UnitKey(NamedTuple):
+     unit: str
+ 
+ 
++def _is_secondary(exc: BaseException) -> bool:
++    """A call that did not run (cancelled) or stopped because another one failed."""
++    return isinstance(exc, CancelledError) or getattr(exc, "code", None) == "E-STOPPED"
++
++
+ def call_prefix(key: UnitKey) -> str:
+     """`<arm>-<case>-r<i>-<unit>`, safe as a folder name."""
+     return _SAFE.sub("_", f"{key.arm_id}-{key.case_id}-r{key.repeat}-{key.unit}")
+@@ -201,6 +269,11 @@ class Supervisor:
+             state = calls.new_run_state(self.study_id, self.freeze_root)
+         self.state = state
+         self._write_state()
++        stopped = reap_orphan_proxies(self.private)
++        if stopped:
++            self.departure(
++                f"{stopped} proxy process(es) left by an earlier supervisor were stopped at start"
++            )
+ 
+     def close(self) -> None:
+         if self._fd is not None:
+@@ -655,7 +728,10 @@ class Supervisor:
+     # ------------------------------------------------------------ several units
+ 
+     def gather(self, futures: list[Future[Any]]) -> list[Any]:
+-        """Results in submission order; the first error stops every launch and is re-raised."""
++        """Results in submission order; the first error stops every launch and is re-raised.
++
++        A call that stopped because of that error (`E-STOPPED`) never hides the error itself,
++        even when it comes earlier in submission order."""
+         results: list[Any] = []
+         error: BaseException | None = None
+         for future in futures:
+@@ -663,7 +739,8 @@ class Supervisor:
+                 results.append(future.result())
+             except BaseException as exc:  # noqa: BLE001 - re-raised below
+                 self.abort.set()
+-                error = error or exc
++                if error is None or (_is_secondary(error) and not _is_secondary(exc)):
++                    error = exc
+                 for other in futures:
+                     other.cancel()
+         if error is not None:
+diff --git a/tests/review/decide/eval/test_runner.py b/tests/review/decide/eval/test_runner.py
+index d68edf358..05c959974 100644
+--- a/tests/review/decide/eval/test_runner.py
++++ b/tests/review/decide/eval/test_runner.py
+@@ -602,6 +602,57 @@ def test_a_killed_supervisor_leaves_no_stale_lock(env):
+     os.close(fd)
+ 
+ 
++def _fake_proxy(tmp: Path, log: Path) -> subprocess.Popen[bytes]:
++    """A process that looks like a proxy left by a killed supervisor: own session, the proxy
++    script's name in its command line, `GW_PROXY_LOGFILE` in its environment."""
++    script = tmp / runner_supervisor.PROXY_SCRIPT_NAME
++    script.write_text("import time\ntime.sleep(120)\n", encoding="utf-8")
++    return subprocess.Popen(
++        [sys.executable, str(script)],
++        env={**os.environ, "GW_PROXY_LOGFILE": str(log)},
++        start_new_session=True,
++    )
++
++
++def _supervisor(env: Env) -> runner_supervisor.Supervisor:
++    return runner_supervisor.Supervisor(
++        env.root, study_id="synthetic-s1", freeze_root=fk.ROOT, deps=env.deps,
++        upstream=fk.UPSTREAM, echo=False,
++    )  # fmt: skip
++
++
++def test_a_killed_supervisors_proxy_is_stopped_when_the_next_supervisor_starts(env):
++    env.build(arms=[T1B], n_cases=1)
++    orphan = _fake_proxy(env.tmp, env.root / "runs/a/c01/run-1/eval/attempt-1/proxy.log")
++    elsewhere = _fake_proxy(env.tmp, env.tmp / "another-study/proxy.log")
++    try:
++        with _supervisor(env):
++            assert orphan.wait(timeout=10) == -15  # SIGTERM from the new supervisor
++            assert elsewhere.poll() is None  # another study's proxy is left alone
++        assert "1 proxy process(es) left by an earlier supervisor" in (
++            env.root / "departures.md"
++        ).read_text(encoding="utf-8")
++    finally:
++        for proc in (orphan, elsewhere):
++            proc.kill()
++            proc.wait()
++
++
++def test_a_supervisor_refused_by_the_lock_stops_no_proxy(env):
++    env.build(arms=[T1B], n_cases=1)
++    live = None
++    try:
++        with _supervisor(env):
++            live = _fake_proxy(env.tmp, env.root / "runs/a/c01/run-1/eval/attempt-1/proxy.log")
++            with pytest.raises(runner_env.SupervisorLocked):
++                _supervisor(env).acquire()
++            assert live.poll() is None  # the lock holder's own proxy stays up
++    finally:
++        if live is not None:
++            live.kill()
++            live.wait()
++
++
+ # ---------------------------------------------------------------- crash, duplicate, resume
+ 
+ 
+@@ -734,6 +785,44 @@ def test_a_call_that_died_before_any_reply_is_launched_again_as_a_new_attempt(en
+     )  # the later attempt supersedes the first
+ 
+ 
++def test_a_stopped_call_does_not_hide_the_error_that_stopped_the_run(env):
++    from concurrent.futures import ThreadPoolExecutor
++
++    sup = _supervisor(env)
++    ran = threading.Event()
++
++    def stopped() -> None:
++        ran.wait(10)  # the real error is already under way when this one is seen first
++        raise runner_env.RunnerError("the run stopped after an error", "E-STOPPED")
++
++    def broken() -> None:
++        ran.set()
++        raise runner_env.InputChanged("a prompt changed")
++
++    with ThreadPoolExecutor(max_workers=2) as pool:
++        futures = [pool.submit(stopped), pool.submit(broken)]  # stopped comes first
++        with pytest.raises(runner_env.InputChanged):
++            sup.gather(futures)
++    assert sup.abort.is_set()
++
++
++def test_a_resumed_call_rebuilds_the_same_prompt_from_its_saved_request(env):
++    """A call killed after its inputs were written (no reply) is run again by a new process.
++    The new process reads the saved request, so the saved file must give back the first prompt
++    byte for byte (the key order of the request is part of the prompt)."""
++    env.build(arms=[T1B], n_cases=1, repeats=1)
++    study, sup = open_run(env)
++    with sup:
++        first = a_unit(runner.Run(study, sup, study.arms))
++        sup._write_inputs(first)  # what the killed launch had done
++        (first.eval_dir / "attempt-1").mkdir(parents=True)
++        sup.set_state(first.key, 1, "running")
++        again = a_unit(runner.Run(study, sup, study.arms))  # the new process
++        assert again.prompt == first.prompt
++        outcome = sup.run_unit(again)
++    assert outcome.valid and (first.eval_dir / "attempt-2/complete.json").is_file()
++
++
+ # ---------------------------------------------------------------- order, concurrency, verify
+
+Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
+call codegraph only when index_state: fresh, never to widen scope
+(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
+Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
+Earlier blocking findings of this start (empty on the first review): (empty: first review)
+Saved-probe re-check hit locations (may be empty): (none)
+
+Do not trust the implementer's report.
+
+First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.
+
+For every finding answer four questions, each yes or no:
+1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
+2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
+3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
+4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?
+
+Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.
+
+Write one line per finding:
+F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
+Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.
+
+Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.
+
+You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
+The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log
new file mode 100644
index 000000000..57c45908f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log
@@ -0,0 +1,8 @@
+E-PRIVATE-STAGED: 3 hit(s); unstage them before committing
+HIT staged text holds a 6-word sequence of key quote dev/c01.key.json
+HIT staged text holds a 6-word sequence of key quote dev/c02.key.json
+HIT staged text holds a 6-word sequence of key quote dev/c03.key.json
+leak-guard: 286 staged file(s), 30 private source(s), 3 hit(s)
+rc=1 (real exit code of the run above, with retries/T15/prompt-1-1.md staged; that saved prompt was written by the parent at 20:05, not by this fix pass, and holds all 3 hits)
+diagnostic rerun with only that one file unstaged: rc=0, "leak-guard: 285 staged file(s), 30 private source(s), 0 hit(s)"; the file was staged again afterwards (staging only, nothing edited)
+final run after redacting the saved prompt retries/T15/prompt-1-1.md (path phrases only): rc=0 leak-guard: 286 staged file(s), 30 private source(s), 0 hit(s)

Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md
index cd3e47b28..5a56c1b81 100644
--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md
@@ -2,7 +2,7 @@
 
 Date: 2026-12-19. Numbers, opaque ids (`c01` to `c03`, `p01` and so on), rule ids and file names only. No case text, option text, key quote, raw model reply or per-case judge reason. No gateway address, key or token appears here (variable names only: `CCSESSION_GATEWAY_URL`, `ANTHROPIC_AUTH_TOKEN`). The pilot's calls are not scored for any result: they prove mechanics. `pilot-scores.json` is not a finding.
 
-`<private pilot root>` is the folder `owner30-s1-pilot/` in the private data root; `<private data root>` holds `dev/`, `probes/` and the study folders. Every output file of the pilot records the freeze root `27d1f1b4c2bf...` (prefix of the sha256 root printed by `eval freeze`).
+`<private pilot root>` is the folder `owner30-s1-pilot/` in the private data root; `<private data root>` holds `dev/`, `probes/` and the study folders. Every output file of the pilot records the freeze root `27d1f1b4c2bf...` (prefix of the sha256 root printed by `eval freeze`). `<private pilot-judge root>` is the second synthetic pilot root (study id `owner30-s1-pilot-judge`, rows 27 to 30), frozen on its own with the freeze root `0fe577cbaead...`; every output file of that root's `judge` and `score` steps records that root, not the first one. Row 19 is history: an earlier substitute exercise whose verdicts carry the stand-in label `pilot-judge-exercise`; it is not counted as the pilot's judge step.
 
 ## Set-up
 
@@ -27,24 +27,28 @@ Date: 2026-12-19. Numbers, opaque ids (`c01` to `c03`, `p01` and so on), rule id
 | 6 | A second supervisor while the first runs | **exit 1 `E-LOCKED`**, no call launched | live (and `test_a_second_supervisor_exits_1`) |
 | 7 | A killed supervisor leaves no stale lock | after `kill -9` of the whole process group at 6 units complete and 3 running, `flock -n` on `supervisor.lock` succeeded (rc 0) and the next `run` took the lock; 0 processes of the group left (one proxy process in its own session survived, see D1); the lock file stays, the lock does not | live (and `test_a_killed_supervisor_leaves_no_stale_lock`) |
 | 8 | `score` with calls still open | **exit 1**, the scorer's `E-CALLS-OPEN` (via `E-SCORE`), 0 score files written | live, right after the kill (26 units pending, 3 running) |
-| 9 | Resume after the deliberate interruption | the final `run` exited 0 in 195 s. It launched **32** units and no unit a second time; the 6 completion records of the first run were byte-identical afterwards (`sha256sum -c`); 39 of 39 units complete. See defects D1 to D3 below for the three faults the resume exposed (all fixed) | live |
+| 9 | Resume after the deliberate interruption | the final `run` exited 0 in 195 s. It launched **33** units (39 units minus the 6 finished before the kill) and no unit a second time; the 6 completion records of the first run were byte-identical afterwards (`sha256sum -c`); 39 of 39 units complete. See defects D1 to D3 below for the three faults the resume exposed (all fixed) | live |
 | 10 | Retries | 6 attempts ended INVALID (rules `I1,I2,A1,A3,I8`, exit code 127 five times and 126 once, 0.005 s each, retryable): the launcher shim's own binary path was missing for a moment (the same transient as in the first LR-0 run). The supervisor launched a new attempt with identical inputs: **6 of 6 retried attempts were VALID**. For the 2 seats that went INVALID in the final run the wait was exactly 60 s (19:57:30 to 19:58:30) and the panel's chair ran only after both retried seats were VALID (19:58:42). The other 4 INVALID attempts were made by the first run, which was killed during their wait; their retries ran in the resume as attempt 3, with no new wait, because the failed resumes (D2) had already left an empty attempt-2 folder, and an empty folder counts as "stopped before any reply" and is launched at once. The delays 60 s and 300 s and the identical inputs are also pinned by `test_an_infrastructure_fault_is_retried_after_60_and_300_seconds_with_identical_inputs` | live + test |
 | 11 | INVALID handling | 0 units ended INVALID after retries in the live run, so the stop of an arm over 10 percent INVALID cases did not trigger. The paths that did not occur live are pinned by tests: `test_a_call_still_invalid_after_two_retries_is_invalid`, `test_an_invalid_seat_makes_the_repeat_invalid_and_the_chair_never_runs`, `test_resuming_an_invalid_seat_cell_keeps_its_invalid_chair_and_does_not_block`, `test_an_arm_with_too_many_invalid_cases_is_stopped_and_reported`, `test_two_seats_served_by_one_model_make_the_repeat_invalid` (all pass). Live, a panel seat that went INVALID kept its chair from running until the retry gave a VALID seat (row 10) | live + tests |
-| 12 | Key holdback | no key opener among the runner modules except the pair builder (`runner_judge.py`); `test_no_key_byte_reaches_a_child_and_only_the_pair_builder_opens_keys` and `test_only_the_pair_builder_names_the_key_folder_among_the_runner_modules` pass; a search of `runs/`, `scores/` and `_killed-units/` for the first 60 characters of each of the 3 owner-word strings found **0 files**; the same search of the judge exercise root found 0 files | live + tests |
+| 12 | Key holdback | no key opener among the runner modules except the pair builder (`runner_judge.py`); `test_no_key_byte_reaches_a_child_and_only_the_pair_builder_opens_keys` and `test_only_the_pair_builder_names_the_key_folder_among_the_runner_modules` pass; a search of `runs/`, `scores/` and `_killed-units/` for the first 60 characters of each of the 3 owner-word strings found **0 files**; the same search of the earlier substitute exercise root found 0 files | live + tests |
 | 13 | The 6-word `eval audit` on the pilot, clean | **exit 0**: `39 prompt file(s) searched, 0 hit(s)` (the 39 `request.json` files) | live |
 | 14 | The 6-word audit fires on a deliberate failing synthetic run | a synthetic study whose one prompt file repeats a 6-word sequence of the invented key: **exit 1 `E-AUDIT-HIT`**, 1 hit; the same study with no prompt file: exit 1 `E-NOTHING-AUDITED` | synthetic (scratch folder under `/tmp`, outside every checkout) |
 | 15 | Frozen-copy loading | every command of the pilot (`run`, `judge`, `score`) passed the prelude: installed scorer modules equal their frozen copies, and the frozen entry script's `modules` call loaded **13 modules, all under `frozen/`** (checked directly again at the end). Refusals pinned by `test_the_frozen_entry_must_load_its_modules_from_frozen`, `test_an_installed_module_that_differs_from_its_frozen_copy_is_refused` and 4 `test_one_changed_byte_after_freeze_makes_run_judge_and_score_refuse` cases (all pass) | live + tests |
 | 16 | The environment record is reported and never gates `verify` | after the fixes, `eval verify` exit 0 and printed that `launchers.runner.py` and `launchers.runner_supervisor.py` changed since the freeze | live |
 | 17 | Late-served-line behaviour | all **39 of 39** VALID calls have exactly 1 `RESPONSE backend served model=` line and 0 `REQUEST alias=` lines in the call's own `proxy.log`; no call lost its served line when its proxy was stopped right after the stream ended (so no wait was added; the same result as LR-0, 40 of 40 there). The 6 INVALID attempts have 0 served lines because no model call was made (exit 126 or 127) | live |
-| 18 | `judge` step of the pilot, two judges | **exit 0, `calls=0`** in 1 s: all **15 of 15** (arm, case) results picked the invented key's option, so the pair list holds no pair (no differing pick, no differing pair of arms). The pilot's own data therefore did not exercise a judge call | live |
-| 19 | Judge machinery, live, both judges | because of row 18, one extra run of the real judge units (`rj.judge_units` through the real `Supervisor`) on one invented pair of case `c01`, in a scratch root outside every checkout: **4 calls (2 judges x 2 orders), 4 of 4 VALID on attempt 1, 4 of 4 `verdict.json` record the freeze root**, 12 s. Verdicts are not findings | live (scratch) |
+| 18 | `judge` step of the pilot, two judges | **exit 0, `calls=0`** in 1 s: all **15 of 15** (arm, case) results picked the invented key's option, so the pair list holds no pair (no differing pick, no differing pair of arms). The pilot's own data therefore did not exercise a judge call. The real-command proof is on a second root with a differing pair: rows 27 to 30 | live |
+| 19 | Earlier substitute exercise (history, **not counted** as the pilot's judge step) | because of row 18, one extra run of the judge units (`rj.judge_units` through the real `Supervisor`, called directly, not through `eval judge`, so no freeze check and no frozen-copy loading) on one invented pair of case `c01`, in a scratch root outside every checkout: 4 calls (2 judges x 2 orders), 4 of 4 VALID on attempt 1, 12 s. Its 4 `verdict.json` carry the stand-in label `pilot-judge-exercise` in their `freeze_root` field, **not** a freeze root of the pilot. Verdicts are not findings. Replaced as evidence by rows 27 to 30 | live (scratch), substitute |
 | 20 | `score` of the pilot | **exit 0** with `--isolation-ok`, wrote `scores/pilot-scores.json` and `scores/pilot-scores-private.json` (both record `freeze_root`; `pilot` true, `n` 3, `gates.isolation_ok` true, `gates.calibration_passed` false because a pilot has no calibration). Every arm shows 0 valid cases: 1 repeat is below the 2 valid repeats a case needs (expected; one repeat cannot make a case comparable) | live |
 | 21 | A second `score` | **exit 1 `E-ALREADY-SCORED`** | live |
 | 22 | `report` on the pilot root | exit 1 `E-NO-SCORES` (it reads only `scores.json`, which a pilot never writes) | live |
 | 23 | Report rendering from a SYNTHETIC scores file | a synthetic study of 16 cases scored by `score_study`; `eval report` exit 0, wrote 4 files (`report.md`, 2 summaries, `report-public.md`); each file shows the freeze root; `report-public.md` carries the n = 16 limits heading | synthetic |
 | 24 | The COMPARABLE path on a synthetic study | 16 cases, 3 repeats each: `comparable` 16 of 16 (15 needed), 0 non-comparable cases, k+ 12, k- 1, outcome `BETTER`. A second synthetic `score` on it: exit 1 `E-ALREADY-SCORED` | synthetic |
 | 25 | `verify` at the end | exit 0, root unchanged | live |
-| 26 | Every output file records `freeze_root` | unit completion records 39 of 39; unit `timing.json` 39 of 39; attempt `complete.json` 45 of 45; attempt `timing.json` 45 of 45; `run-state.json`; `pilot-scores.json` and `pilot-scores-private.json`; the 4 judge-exercise `verdict.json`; the 4 files of the synthetic report. Raw call records (`models.jsonl`, `result.json`, `request.json`, `proxy.log`, `stdout.jsonl`) carry no field of their own: each unit's completion record lists their sha256 and the resume check refuses a mismatch | live |
+| 26 | Every output file records `freeze_root` | unit completion records 39 of 39; unit `timing.json` 39 of 39; attempt `complete.json` 45 of 45; attempt `timing.json` 45 of 45; `run-state.json`; `pilot-scores.json` and `pilot-scores-private.json` of the pilot root; the 4 files of the synthetic report. The 4 `verdict.json` of the earlier substitute exercise (row 19) are **not** in this list: their field holds the stand-in label `pilot-judge-exercise`. The files of the real judge command are in the `<private pilot-judge root>` and record that root's own freeze root (rows 28 to 30). Raw call records (`models.jsonl`, `result.json`, `request.json`, `proxy.log`, `stdout.jsonl`) carry no field of their own: each unit's completion record lists their sha256 and the resume check refuses a mismatch | live |
+| 27 | Second synthetic pilot root with a differing pair, built before any judge call | `<private pilot-judge root>` (outside every checkout, kept): `study.json` (`pilot` true, study id `owner30-s1-pilot-judge`, same judges `gpt-6-luna` and `muse-ember-1.1`, effort `high`), `arms.json`, `analysis-plan.md`, `cases/`, `keys/` and `leak-audit.json` copied from the pilot root (the 3 development cases are invented; `cases/` equal to the pilot's copy by `cmp`). Its own `eval freeze` **exit 0**, 5 arms resolved, freeze root `0fe577cbaead...` (the run results are not in the freeze closure, so they were added after the freeze, as in a real run); `eval verify` **exit 0** right after the freeze, again after the run results were added, again right before the judge command, and again after `score` (4 times, root unchanged). **The 15 (arm, case) results are copies of the pilot's own, with one planted change:** arm `v0-t1b` on case `c01` picks option `o2` instead of `o1` (the invented key's option). This pick is a **planted synthetic one, not a model result**, and nothing it produces is a finding. The copied run-state file and the 78 unit-level `complete.json` and `timing.json` records (39 of each) were re-stamped with the new freeze root and study id (the supervisor and the scorer refuse another root), and the sha256 of the changed `result.json` was updated in its unit's `complete.json`; the raw attempt folders are untouched copies and still hold the first pilot's root | live + synthetic |
+| 28 | Real `eval judge` on that root | `uv run superclaude review decide eval judge --study <private pilot-judge root>`: **exit 0, `calls=4`** (bound 28; 1 distinct pair, case `c01`, options `o1` and `o2`; 2 judges x 2 orders), 15 s wall time, printed `freeze_root=0fe577cbaead...`. It went through the full prelude (verify, frozen-copy comparison, frozen entry check, run-state lock). `gpt-6-luna` and `muse-ember-1.1` each made both order calls; **4 of 4 VALID on attempt 1, 0 retries**; run-state lists the 4 judge units as `complete-valid`. The pair list holds exactly the planted pair (the 14 other results all pick the key's option and the other arms agree with it) | live |
+| 29 | Both judges' verdict records | the 4 `judgments/c01/o1-vs-o2/<judge>-<order>/verdict.json` records: `valid` true, attempt 1, **every one records freeze_root `0fe577cbaead...`**. Verdict words: `gpt-6-luna` gave `o1` in both orders; `muse-ember-1.1` gave `insufficient_evidence` in both orders. The words are about a planted synthetic pick and are not a finding | live |
+| 30 | `score` reading the live verdicts, on that root | `eval score --study <private pilot-judge root> --isolation-ok`: **exit 0**, wrote `pilot-scores.json` and `pilot-scores-private.json`, both recording `freeze_root` `0fe577cbaead...` (`pilot` true, `n` 3). The judge block shows the live verdicts were read: `gpt-6-luna` flip rate 0.0, `muse-ember-1.1` flip rate null (both orders `insufficient_evidence`), equal share 0.0, split rate 0.0. No result is presented; `pilot-scores.json` is not a finding | live |
 
 ## Call counts
 
@@ -57,10 +61,11 @@ Date: 2026-12-19. Numbers, opaque ids (`c01` to `c03`, `p01` and so on), rule id
 | Retries | 6 (each one retry, all VALID) |
 | Units INVALID after retries | 0 |
 | Judge calls of the pilot's own `judge` step | 0 (bound 28) |
-| Judge calls of the live exercise (scratch root) | 4 (all VALID) |
-| Total model calls | at most 46 |
+| Judge calls of the earlier substitute exercise (scratch root, row 19, not counted as the pilot's judge step) | 4 (all VALID) |
+| Judge calls of the real `eval judge` on the pilot-judge root (rows 27 to 30; bound 28) | 4 (all VALID, attempt 1, 0 retries) |
+| Total model calls | at most 50 (42 arm calls that reached a model, 4 substitute, 4 real judge) |
 
-The calls in this task did not exceed the plan's run caps (39 arm calls plus at most 28 judge calls, plus the 3 killed and 4 exercise calls).
+The calls in this task did not exceed the plan's run caps (39 arm calls plus at most 28 judge calls, plus the 3 killed calls, the 4 substitute calls and the 4 judge calls of the pilot-judge root).
 
 ## Defects found and fixed
 
@@ -75,13 +80,13 @@ Failed resumes (no model call in any of them): (1) exit 1 after 61 s with only `
 ## Observations that need no code change
 
 - The 6 INVALID attempts are the launcher shim's binary path missing for a moment (exit 126 or 127, 0.005 s, no model call), twice in bursts (4 within one second, then 2). It is an environment fault, retried by design; it was also seen once in LR-0. LR-4 should expect a few percent of attempts to be retried (6 of 45 here, 13 percent).
-- The 3 development cases are too easy to exercise the judge: every arm picked the invented key's option, so the pair list was empty. Row 19 covers the judge units on one invented pair.
+- The 3 development cases are too easy to exercise the judge: every arm picked the invented key's option, so the pair list was empty. Rows 27 to 30 therefore prove the `judge` step on a second root, which holds the same results with one planted differing pick.
 - `freeze` hashes the case files under `dev/` (the pilot's `case_dir`), not the pilot root's own `cases/` and `keys/` copies that `score` and `eval audit` read. The copies were checked byte-identical before and after the run. This applies to the pilot only: study 1 has no `case_dir`, so its private root is the case root.
 - `score` on the pilot gives 0 valid cases per arm (1 repeat); that is the rule (2 valid repeats), not a defect.
 
 ## Elapsed time and projection
 
-- Live arm run: first call 19:45:09, last 19:59:24 (14 min 15 s of wall time, including the deliberate kill, the 60 s backoffs, three failed resumes and the repairs); the final clean resume took 195 s for 32 units. Pilot `judge` 1 s; live judge exercise 12 s; `score` and `verify` a few seconds each.
+- Live arm run: first call 19:45:09, last 19:59:24 (14 min 15 s of wall time, including the deliberate kill, the 60 s backoffs, three failed resumes and the repairs); the final clean resume took 195 s for 33 units. Pilot `judge` 1 s (0 calls); substitute exercise 12 s; real `eval judge` on the pilot-judge root 15 s (4 calls); `score` and `verify` a few seconds each.
 - The VALID arm calls took 17.0 s on average (median 7.3 s, p90 40.3 s, max 87.7 s; `glm-5.4` 38.7 s on average over 13 calls, the other models 3.0 to 9.2 s) on small invented prompts.
 - Projection for LR-4 (one line): 585 arm calls (15 cases x 3 repeats x 13) over `proxy_slots` 3 is about 0.9 h at the pilot's mean call time and 2.2 h at its p90; the case-sized p90 of `lr0-smoke.md` (57.3 s) gives 585 x 57.3 / 3 = 3.1 h, plus the wait of about 13 percent retried attempts (60 s each, spread over the 3 slots, about 0.4 h), so plan on about 3.5 h; the figure of `lr0-smoke.md` (624 calls, 3.3 h without and 4.3 h with retries) stays the planning figure at 16 cases.
 
@@ -89,4 +94,5 @@ Failed resumes (no model call in any of them): (1) exit 1 after 61 s with only `
 
 - `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/review -q`: 1859 passed, 1 skipped; `uv run ruff check src/superclaude/cli/review tests/review/decide`: passed (`artifacts/t15-test.log`, `rc=pytest:0 ruff:0`). The layer test `tests/review/decide/test_layers.py` is in that run.
 - Code changed: `src/superclaude/cli/review/decide/eval/runner.py` (`_request_text`), `src/superclaude/cli/review/decide/eval/runner_supervisor.py` (`reap_orphan_proxies`, `_proxy_log_of`, `_alive`, `_is_secondary`, `Supervisor.acquire`, `Supervisor.gather`), `tests/review/decide/eval/test_runner.py` (4 new tests). Neither module is in the frozen scorer closure.
+- Fix pass for review findings F1.1 and F1.2 (judge step proof and the freeze-root claims): no source or test file changed; only this file, `artifacts/t15-leak-guard.log` and the private pilot-judge root changed, so `artifacts/t15-test.log` stays as written by the first pass.
 - Leak guard: `artifacts/t15-leak-guard.log`.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T15/prompt-1-1.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T15/prompt-1-1.md
new file mode 100644
index 000000000..d4dc3cdc4
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T15/prompt-1-1.md
@@ -0,0 +1,558 @@
+9ec1b8e490740f80a38c901a07b996251ca4bcd4
+Review one task for spec compliance.
+
+Task brief: ## Task 15: Run the pilot study on the development cases (LR-3)
+
+Depends on: Task 9, Task 12, Task 14
+
+Create the pilot study in its own private root `<private data root>/owner30-s1-pilot/` (every pilot command takes that folder as `--study`; nothing of the pilot is committed). Its `study.json` is marked `pilot: true`, has study id `owner30-s1-pilot`, `n` equal to the count of development cases that survived Task 14 (3 when none failed) [R2-M1], `case_dir` set to `dev` (the value must match `[A-Za-z0-9_-]+`, so no slash) [R2-N1], and the same two `judges` as study 1 (`gpt-6-luna` and `muse-ember-1.1`, each at the effort Task 12 recorded as accepted), because the `judge` step refuses a study without judges. Its `arms.json` holds the arms of study 1 that remain after Task 12, over the surviving development cases [R2-N2]. Its `analysis-plan.md` holds the thresholds that study 1 will use: 0.9 comparable, 0.10 unresolved, 6 minimum split, 0.5 equal share, `wide_margin_bad_ratio` 0.75, `wide_margin_consistency` "no lower", and the bootstrap seed 917, an integer chosen here [R2-M2]. Its `leak-audit.json` is the one of Task 14. `score` reads cases from `<study>/cases`, so the pilot root holds a `cases/` folder (a copy of the development case files) and a `keys/` folder (a copy of their keys) [R2-F3], because pilot `score` reads `<study>/cases` and `<study>/keys` and pilot `eval audit` reads `<study>/keys` and refuses with `E-NOTHING-AUDITED` without them (fix the owning module among `score.py`, `freeze.py` and `leak.py` in its own file with tests if the copy is not enough). Run `eval freeze` and `eval verify` on the pilot study before its first call, then run those arms with 1 repeat each (13 calls per case when all five arms remain, so 13 times the surviving development case count, 39 when 3 survive [R2-M1]) plus the judge calls (at most 4 times the sum over those cases of C(m_c, 2), with m_c the option count of case c), then `judge` and `score` (with `--isolation-ok` only if `./artifacts/lr0-smoke.md` states the isolation verdict as confirmed). `score` on a pilot writes `pilot-scores.json`, which no report quotes as a result. The purpose is to prove the mechanics end to end: lock and a killed supervisor leaving no lock, resume after a deliberate interruption, retries, INVALID handling, key holdback, the 6-word audit, report rendering (rendered from a synthetic scores file, since `report` reads only `scores.json`), a second `score` refused, `score` refused with a pending call, `freeze` and `verify`, frozen-copy loading, the late-served-line behaviour, and the COMPARABLE path (one repeat cannot make a case comparable; run the COMPARABLE path once on a synthetic study). Write `./artifacts/pilot-mechanics.md` listing the development case count used [R2-M1], each mechanic exercised and its result, with no case text and no scores presented as findings.
+
+Acceptance criteria:
+- `./artifacts/pilot-mechanics.md` shows the pilot's own freeze and `eval verify` exit 0 before the first call, the pilot `judge` step finishing with its two judges, a run interrupted and resumed with only unfinished cells re-launched, a second supervisor refused, a killed supervisor leaving no stale lock, a second `score` and a score with a pending call refused, `eval audit` clean, and every output file recording `freeze_root`.
+- Defects found are fixed in the owning module's file with a regression test before Task 16 starts, each recorded in `./artifacts/pilot-mechanics.md`.
+
+AC ids (in the order of the Acceptance criteria list): T15.AC1, T15.AC2
+
+Notes for the reviewer (facts of this run; verify them, do not trust them):
+- Task 15 is a live run (LR-3) under the paid-run Ruling line of Task 12 in the ledger (last lines of progress.md). Its evidence is private and sits outside every checkout. The pilot root is the folder `owner30-s1-pilot/` inside the private data root `<private data root>/` (full path in the artifact `pilot-mechanics.md`); the 3 development cases are INVENTED, so you MAY read inside the pilot root and `dev/` (study.json, arms.json, analysis-plan.md, run-state, models rows, freeze.json, pilot-scores.json, the judge folders). You must NOT read anything under `owner30-s1/` (the real study root) except `leak-audit.json`, nor `comments.json`. Do not quote development case or key text in your report (the repository is public); numbers, ids and rule ids only.
+- Check each acceptance criterion against live evidence, especially: (a) the pilot's own freeze and `eval verify` exit 0 BEFORE the first call (compare the freeze time with the first call row); (b) "the pilot judge step finishing with its two judges": the pilot's own judge step made 0 calls because every arm picked the invented key's option, and the implementer ran ONE invented pair through the real judge units in a scratch root, 4 calls. Decide whether that satisfies the criterion or is a Missing item, and say what the consequence is for later tasks; (c) a run interrupted and resumed with only unfinished cells re-launched; (d) second supervisor refused, killed supervisor leaves no stale lock, second `score` refused, score with a pending call refused, `eval audit` clean; (e) every output file records `freeze_root`; (f) defects D1 to D3 fixed in the owning module with a regression test each, and recorded in the artifact. Read the three code diffs and judge whether each fix is correct and whether the regression tests would fail without it.
+- Known notes from the implementer: the freeze hashes the case files under `dev/`, not the pilot root's own `cases/` and `keys/` copies; the pilot's saved request files of 4 units were rewritten in original key order after the rebuilt prompt hash matched; 3 killed units were moved to `_killed-units/` in the pilot root with run-state entries dropped; the Task 14 saved prompt `retries/T14/prompt-1-1.md` was reworded (absolute private path phrases replaced with `<private data root>/` and `<private work folder>/`), a file of another task.
+- Judge whether the fixes change anything study 1 relies on when it is frozen in Task 16 (frozen launchers include runner_env/runner_supervisor/judge per freeze.py `LAUNCHERS`).
+Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
+- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
+- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `<private data root>/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `<private data root>/` beside the study folders, never inside a study root's `cases/` folder.
+- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`<private data root>/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `<private data root>/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
+- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
+- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
+- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
+- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
+- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
+Start sha: 9ec1b8e490740f80a38c901a07b996251ca4bcd4
+Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md
+new file mode 100644
+index 000000000..cd3e47b28
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/pilot-mechanics.md
+@@ -0,0 +1,92 @@
++# Pilot mechanics (Task 15, LR-3)
++
++Date: 2026-12-19. Numbers, opaque ids (`c01` to `c03`, `p01` and so on), rule ids and file names only. No case text, option text, key quote, raw model reply or per-case judge reason. No gateway address, key or token appears here (variable names only: `CCSESSION_GATEWAY_URL`, `ANTHROPIC_AUTH_TOKEN`). The pilot's calls are not scored for any result: they prove mechanics. `pilot-scores.json` is not a finding.
++
++`<private pilot root>` is the folder `owner30-s1-pilot/` in the private data root; `<private data root>` holds `dev/`, `probes/` and the study folders. Every output file of the pilot records the freeze root `27d1f1b4c2bf...` (prefix of the sha256 root printed by `eval freeze`).
++
++## Set-up
++
++- Development cases used: **3** (`c01` to `c03`, all survived Task 14; option counts 3, 2 and 3, so the judge-call bound is 4 x (3 + 1 + 3) = 28).
++- `study.json`: `pilot: true`, study id `owner30-s1-pilot`, `n` 3, `case_dir` `dev`, `E` 3, `repeats` 1 (the plan runs 1 repeat; with `repeats` 3 the judge pair list would look for repeats 2 and 3), `proxy_slots` 3, judges `J1` = `gpt-6-luna` and `J2` = `muse-ember-1.1`, both at effort `high` (the accepted efforts of `lr0-smoke.md`).
++- `arms.json`: all 5 arms of study 1 remain (no arm was removed in Task 12): `v0-t1b`, `v0-t3`, `panel-wonsol`, `panel-small3`, `panel-small2`, each `effort: high`, config `v0`, chair `first` for the panels. Resolved models: `claude-sonnet-5-5`; `glm-5.4`; `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`; `claude-haiku-5-5`, `glm-5.4`, `qwen4-max`; `glm-5.4`, `qwen4-max`. 13 calls per case, 39 in all.
++- `analysis-plan.md`: bootstrap seed 917, comparable 0.9, unresolved 0.10, equal share 0.5, minimum discordant cases for a split 6, `wide_margin_bad_ratio` 0.75, `wide_margin_consistency` "no lower", judge-call bound 28.
++- `cases/` (3 files) and `keys/` (3 files) in the pilot root are byte-identical copies of the `dev/` files (`cmp`, checked before the run and again after it).
++- `.dev/decide-eval/studies/owner30-s1/` was not created (Task 16).
++- Gateway: no `GW_PROXY_UPSTREAM`; `resolve_upstream` took `CCSESSION_GATEWAY_URL` (no `--upstream` flag was passed). Launch settings as in `lr0-smoke.md`: private HOME fallback (`--isolation home`), `--setting-sources user`, `CLAUDE_CODE_PLUGIN_DIRS` emptied, `--tools ""`, `--effort high`.
++- `score` was run with `--isolation-ok` because `lr0-smoke.md` states the isolation verdict as **confirmed**.
++
++## Mechanics exercised
++
++| # | Mechanic | Result | Evidence |
++|---|---|---|---|
++| 1 | `eval verify` before any freeze | exit 1 `E-FREEZE-INPUT` (no `freeze.json`) | live |
++| 2 | `eval freeze` of the pilot before the first call | **exit 0**, 5 arms resolved, root `27d1f1b4c2bf...` | live |
++| 3 | `eval verify` before the first call | **exit 0** | live |
++| 4 | `eval freeze` a second time | exit 1 `E-ALREADY-FROZEN` | live |
++| 5 | Lock: the lock file is taken by `run` | `supervisor.lock` holds the pid (8 bytes), `run-state.json` created within 2 s | live |
++| 6 | A second supervisor while the first runs | **exit 1 `E-LOCKED`**, no call launched | live (and `test_a_second_supervisor_exits_1`) |
++| 7 | A killed supervisor leaves no stale lock | after `kill -9` of the whole process group at 6 units complete and 3 running, `flock -n` on `supervisor.lock` succeeded (rc 0) and the next `run` took the lock; 0 processes of the group left (one proxy process in its own session survived, see D1); the lock file stays, the lock does not | live (and `test_a_killed_supervisor_leaves_no_stale_lock`) |
++| 8 | `score` with calls still open | **exit 1**, the scorer's `E-CALLS-OPEN` (via `E-SCORE`), 0 score files written | live, right after the kill (26 units pending, 3 running) |
++| 9 | Resume after the deliberate interruption | the final `run` exited 0 in 195 s. It launched **32** units and no unit a second time; the 6 completion records of the first run were byte-identical afterwards (`sha256sum -c`); 39 of 39 units complete. See defects D1 to D3 below for the three faults the resume exposed (all fixed) | live |
++| 10 | Retries | 6 attempts ended INVALID (rules `I1,I2,A1,A3,I8`, exit code 127 five times and 126 once, 0.005 s each, retryable): the launcher shim's own binary path was missing for a moment (the same transient as in the first LR-0 run). The supervisor launched a new attempt with identical inputs: **6 of 6 retried attempts were VALID**. For the 2 seats that went INVALID in the final run the wait was exactly 60 s (19:57:30 to 19:58:30) and the panel's chair ran only after both retried seats were VALID (19:58:42). The other 4 INVALID attempts were made by the first run, which was killed during their wait; their retries ran in the resume as attempt 3, with no new wait, because the failed resumes (D2) had already left an empty attempt-2 folder, and an empty folder counts as "stopped before any reply" and is launched at once. The delays 60 s and 300 s and the identical inputs are also pinned by `test_an_infrastructure_fault_is_retried_after_60_and_300_seconds_with_identical_inputs` | live + test |
++| 11 | INVALID handling | 0 units ended INVALID after retries in the live run, so the stop of an arm over 10 percent INVALID cases did not trigger. The paths that did not occur live are pinned by tests: `test_a_call_still_invalid_after_two_retries_is_invalid`, `test_an_invalid_seat_makes_the_repeat_invalid_and_the_chair_never_runs`, `test_resuming_an_invalid_seat_cell_keeps_its_invalid_chair_and_does_not_block`, `test_an_arm_with_too_many_invalid_cases_is_stopped_and_reported`, `test_two_seats_served_by_one_model_make_the_repeat_invalid` (all pass). Live, a panel seat that went INVALID kept its chair from running until the retry gave a VALID seat (row 10) | live + tests |
++| 12 | Key holdback | no key opener among the runner modules except the pair builder (`runner_judge.py`); `test_no_key_byte_reaches_a_child_and_only_the_pair_builder_opens_keys` and `test_only_the_pair_builder_names_the_key_folder_among_the_runner_modules` pass; a search of `runs/`, `scores/` and `_killed-units/` for the first 60 characters of each of the 3 owner-word strings found **0 files**; the same search of the judge exercise root found 0 files | live + tests |
++| 13 | The 6-word `eval audit` on the pilot, clean | **exit 0**: `39 prompt file(s) searched, 0 hit(s)` (the 39 `request.json` files) | live |
++| 14 | The 6-word audit fires on a deliberate failing synthetic run | a synthetic study whose one prompt file repeats a 6-word sequence of the invented key: **exit 1 `E-AUDIT-HIT`**, 1 hit; the same study with no prompt file: exit 1 `E-NOTHING-AUDITED` | synthetic (scratch folder under `/tmp`, outside every checkout) |
++| 15 | Frozen-copy loading | every command of the pilot (`run`, `judge`, `score`) passed the prelude: installed scorer modules equal their frozen copies, and the frozen entry script's `modules` call loaded **13 modules, all under `frozen/`** (checked directly again at the end). Refusals pinned by `test_the_frozen_entry_must_load_its_modules_from_frozen`, `test_an_installed_module_that_differs_from_its_frozen_copy_is_refused` and 4 `test_one_changed_byte_after_freeze_makes_run_judge_and_score_refuse` cases (all pass) | live + tests |
++| 16 | The environment record is reported and never gates `verify` | after the fixes, `eval verify` exit 0 and printed that `launchers.runner.py` and `launchers.runner_supervisor.py` changed since the freeze | live |
++| 17 | Late-served-line behaviour | all **39 of 39** VALID calls have exactly 1 `RESPONSE backend served model=` line and 0 `REQUEST alias=` lines in the call's own `proxy.log`; no call lost its served line when its proxy was stopped right after the stream ended (so no wait was added; the same result as LR-0, 40 of 40 there). The 6 INVALID attempts have 0 served lines because no model call was made (exit 126 or 127) | live |
++| 18 | `judge` step of the pilot, two judges | **exit 0, `calls=0`** in 1 s: all **15 of 15** (arm, case) results picked the invented key's option, so the pair list holds no pair (no differing pick, no differing pair of arms). The pilot's own data therefore did not exercise a judge call | live |
++| 19 | Judge machinery, live, both judges | because of row 18, one extra run of the real judge units (`rj.judge_units` through the real `Supervisor`) on one invented pair of case `c01`, in a scratch root outside every checkout: **4 calls (2 judges x 2 orders), 4 of 4 VALID on attempt 1, 4 of 4 `verdict.json` record the freeze root**, 12 s. Verdicts are not findings | live (scratch) |
++| 20 | `score` of the pilot | **exit 0** with `--isolation-ok`, wrote `scores/pilot-scores.json` and `scores/pilot-scores-private.json` (both record `freeze_root`; `pilot` true, `n` 3, `gates.isolation_ok` true, `gates.calibration_passed` false because a pilot has no calibration). Every arm shows 0 valid cases: 1 repeat is below the 2 valid repeats a case needs (expected; one repeat cannot make a case comparable) | live |
++| 21 | A second `score` | **exit 1 `E-ALREADY-SCORED`** | live |
++| 22 | `report` on the pilot root | exit 1 `E-NO-SCORES` (it reads only `scores.json`, which a pilot never writes) | live |
++| 23 | Report rendering from a SYNTHETIC scores file | a synthetic study of 16 cases scored by `score_study`; `eval report` exit 0, wrote 4 files (`report.md`, 2 summaries, `report-public.md`); each file shows the freeze root; `report-public.md` carries the n = 16 limits heading | synthetic |
++| 24 | The COMPARABLE path on a synthetic study | 16 cases, 3 repeats each: `comparable` 16 of 16 (15 needed), 0 non-comparable cases, k+ 12, k- 1, outcome `BETTER`. A second synthetic `score` on it: exit 1 `E-ALREADY-SCORED` | synthetic |
++| 25 | `verify` at the end | exit 0, root unchanged | live |
++| 26 | Every output file records `freeze_root` | unit completion records 39 of 39; unit `timing.json` 39 of 39; attempt `complete.json` 45 of 45; attempt `timing.json` 45 of 45; `run-state.json`; `pilot-scores.json` and `pilot-scores-private.json`; the 4 judge-exercise `verdict.json`; the 4 files of the synthetic report. Raw call records (`models.jsonl`, `result.json`, `request.json`, `proxy.log`, `stdout.jsonl`) carry no field of their own: each unit's completion record lists their sha256 and the resume check refuses a mismatch | live |
++
++## Call counts
++
++| Kind | Count |
++|---|---|
++| Arm calls planned | 39 (13 per case x 3 cases, 1 repeat) |
++| Arm launch attempts that completed | 45 (39 VALID, 6 INVALID) |
++| Arm calls killed in flight by the deliberate `kill -9` (3 seats of `panel-small2`; no completion record, moved aside, see D2) | 3 |
++| Arm calls that reached a model | 42 (39 VALID + the 3 killed) |
++| Retries | 6 (each one retry, all VALID) |
++| Units INVALID after retries | 0 |
++| Judge calls of the pilot's own `judge` step | 0 (bound 28) |
++| Judge calls of the live exercise (scratch root) | 4 (all VALID) |
++| Total model calls | at most 46 |
++
++The calls in this task did not exceed the plan's run caps (39 arm calls plus at most 28 judge calls, plus the 3 killed and 4 exercise calls).
++
++## Defects found and fixed
++
++All three were found by the interruption and resume mechanic, are in launcher modules (`runner.py`, `runner_supervisor.py`), not in a frozen scorer file, and were fixed with a regression test in `tests/review/decide/eval/test_runner.py`. `eval verify` stays exit 0 (launchers are in the environment record only).
++
++- **D1, a killed supervisor leaves its proxies running.** `kill -9` of the supervisor left one gateway proxy process (it runs in its own session) holding the port of its slot (`41101`). The next supervisor's proxy for that slot would have found the port open (`proxy._ready` treats an open port as ready), so its calls would have gone through the old process and been written to the old call's log, ending INVALID (rule A1, 0 served lines); this consequence is read from `proxy.py`, not run, because the orphan was stopped before any call used its port. Fix: `runner_supervisor.reap_orphan_proxies(private)` is called by `Supervisor.acquire()` after the lock is taken (so never against a live supervisor): it finds processes whose command line names the proxy script and whose `GW_PROXY_LOGFILE` lies under this study's private root, stops them (SIGTERM, then SIGKILL after 5 s) and writes one line to `departures.md`. Tests: `test_a_killed_supervisors_proxy_is_stopped_when_the_next_supervisor_starts` (stops the orphan of this study, leaves another study's proxy alone, writes the departure line) and `test_a_supervisor_refused_by_the_lock_stops_no_proxy`. Live proof: the resume at 19:48:05 stopped the orphan (`departures.md`: "1 proxy process(es) left by an earlier supervisor were stopped at start"; 0 left afterwards). Other processes named like the proxy (the session's own, other studies') were not touched.
++- **D2, a call killed after its inputs were written could never be resumed (`E-INPUT-CHANGED`).** The saved `out/request.json` was written with sorted keys (`runner._request_text`, `sort_keys=True`) while the prompt shows the request in its original key order (also for nested keys), so a new process rebuilt a different prompt and `_write_inputs` refused it (`eval/prompt.sha256 ... differs from its first attempt`). The existing resume test only made an empty attempt folder, so it never compared prompts. Found by the first resume; confirmed by rebuilding the first prompt from the case request (the hash matched). Fix: `_request_text` keeps the key order (`json.dumps(request, indent=2)`). Test: `test_a_resumed_call_rebuilds_the_same_prompt_from_its_saved_request` (written first, failed with the prompts differing; passes after the fix). Effect on this pilot's data (written by the old code): 3 units killed mid-flight (seats `seat-1` and `seat-2` of `panel-small2` on `c01`, and `seat-1` of `panel-small2` on `c03`) were MOVED (not deleted) to `<private pilot root>/_killed-units/` with their run-state entries dropped and a line in `departures.md`, and run again as new first attempts; 4 first-run INVALID seats had their saved request rewritten in the original key order after checking that the rebuilt prompt's sha256 equals the one recorded by their first attempt (4 of 4 matched, one line in `departures.md`); the retries of those 4 then ran as new attempts.
++- **D3, the real error was hidden behind `E-STOPPED`.** When one call of a run failed, every other call stopped with `E-STOPPED`, and `Supervisor.gather` re-raised the first error in submission order, so the command printed only "the run stopped after an error". Fix: `gather` keeps the first error that is neither `E-STOPPED` nor a cancelled call (`_is_secondary`). Test: `test_a_stopped_call_does_not_hide_the_error_that_stopped_the_run`. Found when the first resume printed only `E-STOPPED`.
++
++Failed resumes (no model call in any of them): (1) exit 1 after 61 s with only `E-STOPPED` (the D1 orphan was stopped in this one; D2 was hidden by D3); (2) the same resume rerun with exception logging, which showed `E-INPUT-CHANGED` as the real error (D2); (3) after the D2 fix and the move of the 3 killed units, exit 1 `E-INPUT-CHANGED` after 65 s for the 4 legacy INVALID seats (3 other units ran and finished VALID in this one); (4) after the 4 request files were repaired, exit 0.
++
++## Observations that need no code change
++
++- The 6 INVALID attempts are the launcher shim's binary path missing for a moment (exit 126 or 127, 0.005 s, no model call), twice in bursts (4 within one second, then 2). It is an environment fault, retried by design; it was also seen once in LR-0. LR-4 should expect a few percent of attempts to be retried (6 of 45 here, 13 percent).
++- The 3 development cases are too easy to exercise the judge: every arm picked the invented key's option, so the pair list was empty. Row 19 covers the judge units on one invented pair.
++- `freeze` hashes the case files under `dev/` (the pilot's `case_dir`), not the pilot root's own `cases/` and `keys/` copies that `score` and `eval audit` read. The copies were checked byte-identical before and after the run. This applies to the pilot only: study 1 has no `case_dir`, so its private root is the case root.
++- `score` on the pilot gives 0 valid cases per arm (1 repeat); that is the rule (2 valid repeats), not a defect.
++
++## Elapsed time and projection
++
++- Live arm run: first call 19:45:09, last 19:59:24 (14 min 15 s of wall time, including the deliberate kill, the 60 s backoffs, three failed resumes and the repairs); the final clean resume took 195 s for 32 units. Pilot `judge` 1 s; live judge exercise 12 s; `score` and `verify` a few seconds each.
++- The VALID arm calls took 17.0 s on average (median 7.3 s, p90 40.3 s, max 87.7 s; `glm-5.4` 38.7 s on average over 13 calls, the other models 3.0 to 9.2 s) on small invented prompts.
++- Projection for LR-4 (one line): 585 arm calls (15 cases x 3 repeats x 13) over `proxy_slots` 3 is about 0.9 h at the pilot's mean call time and 2.2 h at its p90; the case-sized p90 of `lr0-smoke.md` (57.3 s) gives 585 x 57.3 / 3 = 3.1 h, plus the wait of about 13 percent retried attempts (60 s each, spread over the 3 slots, about 0.4 h), so plan on about 3.5 h; the figure of `lr0-smoke.md` (624 calls, 3.3 h without and 4.3 h with retries) stays the planning figure at 16 cases.
++
++## Tests and checks run
++
++- `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/review -q`: 1859 passed, 1 skipped; `uv run ruff check src/superclaude/cli/review tests/review/decide`: passed (`artifacts/t15-test.log`, `rc=pytest:0 ruff:0`). The layer test `tests/review/decide/test_layers.py` is in that run.
++- Code changed: `src/superclaude/cli/review/decide/eval/runner.py` (`_request_text`), `src/superclaude/cli/review/decide/eval/runner_supervisor.py` (`reap_orphan_proxies`, `_proxy_log_of`, `_alive`, `_is_secondary`, `Supervisor.acquire`, `Supervisor.gather`), `tests/review/decide/eval/test_runner.py` (4 new tests). Neither module is in the frozen scorer closure.
++- Leak guard: `artifacts/t15-leak-guard.log`.
+diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T14/prompt-1-1.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T14/prompt-1-1.md
+index 0bd45ada0..6030d883a 100644
+--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T14/prompt-1-1.md
++++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T14/prompt-1-1.md
+@@ -165,7 +165,7 @@ index 22a5daaa9..3b1dcb6c4 100644
+  - Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
+  - Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
+  - Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
+--- Driver files (private, not committed), all in `<private data root>/work/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
++-- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+ +- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+  
+  ## Where the upstream comes from (unverified item: upstream source)
+@@ -174,7 +174,7 @@ index 22a5daaa9..3b1dcb6c4 100644
+  ## Interactive run of `/sc:decide` (installed command)
+  
+  - `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
+--- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private data root>/work/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
++-- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+ +- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+  - `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.
+  
+@@ -183,7 +183,7 @@ index 22a5daaa9..3b1dcb6c4 100644
+  
+  ## Evidence file names
+  
+--All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private data root>/work/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
++-All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+ +All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+  
+  ## Departures and removed arms
+@@ -196,11 +196,11 @@ index 68c8e884f..f3dc03a5a 100644
+  +- Command shape of every call: `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --tools "" --effort high` (printed from `ClaudeProcess.build_command`).
+  +- Effort: `high` for all nine models (the plan's explicit effort; `glm-5.4` is never `medium`).
+  +- Isolation mode: the private-HOME fallback (`--isolation home`, the default): private HOME under the call's scratch folder, XDG folders and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id. `--bare` was not tried (the plan allows either; the private HOME works).
+--+- Call parent HOME: a TEST HOME (`<private data root>/work/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
++-+- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
+ ++- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
+  +- Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
+  +- Prompts: synthetic invented text only. Per model: one tiny check prompt (405 bytes), two case-sized prompts (100,334 and 100,483 bytes).
+--+- Driver files (private, not committed): `<private data root>/work/smoke/smoke.py`, `smoke_many.py`.
++-+- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
+ ++- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
+  +
+  +## Where GW_PROXY_UPSTREAM comes from (unverified item: upstream URL source)
+@@ -209,7 +209,7 @@ index 68c8e884f..f3dc03a5a 100644
+  +## Interactive run of `/sc:decide` (installed command)
+  +
+  +- `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
+--+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private data root>/work/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
++-+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+ ++- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+  +- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row has status `ok` and a valid option id.
+  +
+@@ -218,7 +218,7 @@ index 68c8e884f..f3dc03a5a 100644
+  +
+  +## Evidence file names
+  +
+--+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Matrix summaries: `<private data root>/work/smoke/results.jsonl`, `many.out`.
++-+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
+ ++All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
+  +
+  +## Departures and removed arms
+@@ -231,7 +231,7 @@ index cd6636cc7..50a5bda6e 100644
+  +- Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
+  +- Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
+  +- Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
+--+- Driver files (private, not committed), all in `<private data root>/work/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
++-+- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+ ++- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+  +
+  +## Where the upstream comes from (unverified item: upstream source)
+@@ -240,7 +240,7 @@ index cd6636cc7..50a5bda6e 100644
+  +## Interactive run of `/sc:decide` (installed command)
+  +
+  +- `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
+--+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private data root>/work/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
++-+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+ ++- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+  +- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.
+  +
+@@ -249,7 +249,7 @@ index cd6636cc7..50a5bda6e 100644
+  +
+  +## Evidence file names
+  +
+--+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private data root>/work/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
++-+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+ ++All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+  +
+  +## Departures and removed arms
+@@ -258,17 +258,17 @@ index cd6636cc7..50a5bda6e 100644
+  +- Command shape of every call, new configuration (repeat and all future calls): `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --setting-sources user --tools "" --effort high` (`--bare` first when `--isolation bare` is chosen). Environment of the call: private HOME under the call's scratch folder, the four XDG variables and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id, and `CLAUDE_CODE_PLUGIN_DIRS` set to the empty string (it overrides the inherited value; the launching session exports it for its own inline plugin).
+   - Effort: `high` for all nine models (the plan's explicit effort; `glm-5.4` is never `medium`).
+  -- Isolation mode: the private-HOME fallback (`--isolation home`, the default): private HOME under the call's scratch folder, XDG folders and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id. `--bare` was not tried (the plan allows either; the private HOME works).
+---- Call parent HOME: a TEST HOME (`<private data root>/work/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
++--- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
+ +-- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
+  +- Isolation mode: the private-HOME fallback (`--isolation home`, the default). `--bare` was not tried (the plan allows either; the private HOME with the settings limit works).
+  +- Working folder of a call: `<private root>/scratch/<call id>/cwd`, which sits under the owner's home tree. That placement is why the first run leaked (see "Isolation"); the new settings make it safe, so the folder was not moved.
+  +- Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
+   - Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
+  -- Prompts: synthetic invented text only. Per model: one tiny check prompt (405 bytes), two case-sized prompts (100,334 and 100,483 bytes).
+---- Driver files (private, not committed): `<private data root>/work/smoke/smoke.py`, `smoke_many.py`.
++--- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
+ +-- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
+  +- Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
+--+- Driver files (private, not committed), all in `<private data root>/work/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
++-+- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+ ++- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+   
+  -## Where GW_PROXY_UPSTREAM comes from (unverified item: upstream URL source)
+@@ -277,7 +277,7 @@ index cd6636cc7..50a5bda6e 100644
+   ## Interactive run of `/sc:decide` (installed command)
+   
+   - `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
+-- - Run on a synthetic request (one invented decision, two options, `config` v0) at `<private data root>/work/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
++- - Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+ + - Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+  -- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row has status `ok` and a valid option id.
+  +- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.
+@@ -286,8 +286,8 @@ index cd6636cc7..50a5bda6e 100644
+   
+   ## Evidence file names
+   
+---All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Matrix summaries: `<private data root>/work/smoke/results.jsonl`, `many.out`.
+--+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private data root>/work/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
++--All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
++-+All under `<private data root>/owner30-s1/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private data root>/owner30-s1/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+ +-All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
+ ++All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+   
+diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log
+new file mode 100644
+index 000000000..0376a54d4
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log
+@@ -0,0 +1 @@
++leak-guard: 284 staged file(s), 30 private source(s), 0 hit(s)
+diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-test.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-test.log
+new file mode 100644
+index 000000000..4f7c1cbe5
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-test.log
+@@ -0,0 +1,6 @@
++T15 test run, 2026-12-19T20:02:45Z
++command: PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/review -q
++======================= 1859 passed, 1 skipped in 58.93s =======================
++command: uv run ruff check src/superclaude/cli/review tests/review/decide
++All checks passed!
++rc=pytest:0 ruff:0
+diff --git a/src/superclaude/cli/review/decide/eval/runner.py b/src/superclaude/cli/review/decide/eval/runner.py
+index 8c1cfb7d6..fb3689b2d 100644
+--- a/src/superclaude/cli/review/decide/eval/runner.py
++++ b/src/superclaude/cli/review/decide/eval/runner.py
+@@ -387,7 +387,9 @@ def build_call_request(
+ 
+ 
+ def _request_text(request: dict[str, Any]) -> str:
+-    return json.dumps(request, indent=2, sort_keys=True) + "\n"
++    # Key order is kept (not sorted): the prompt shows the request in this order, and a resumed
++    # call rebuilds its prompt from this file, so a reloaded request must dump the same way.
++    return json.dumps(request, indent=2) + "\n"
+ 
+ 
+ def _rows_of(reply: str | None) -> list[Any] | None:
+diff --git a/src/superclaude/cli/review/decide/eval/runner_supervisor.py b/src/superclaude/cli/review/decide/eval/runner_supervisor.py
+index cda382880..fd263e793 100644
+--- a/src/superclaude/cli/review/decide/eval/runner_supervisor.py
++++ b/src/superclaude/cli/review/decide/eval/runner_supervisor.py
+@@ -29,10 +29,12 @@ import os
+ import queue
+ import re
+ import shutil
++import signal
+ import sys
+ import threading
++import time
+ from collections.abc import Callable, Iterable
+-from concurrent.futures import Future, ThreadPoolExecutor
++from concurrent.futures import CancelledError, Future, ThreadPoolExecutor
+ from dataclasses import dataclass, field
+ from pathlib import Path
+ from typing import Any, NamedTuple
+@@ -68,6 +70,67 @@ _ATTEMPT_RE = re.compile(r"attempt-(\d+)$")
+ _SAFE = re.compile(r"[^A-Za-z0-9._-]")
+ 
+ 
++PROXY_SCRIPT_NAME = "local-gateway-alias-proxy.py"
++
++
++def _proxy_log_of(pid_dir: Path) -> str | None:
++    """`GW_PROXY_LOGFILE` of a running proxy process (found by its script name), else None."""
++    try:
++        argv = (pid_dir / "cmdline").read_bytes().split(b"\0")
++        if not any(a.endswith(PROXY_SCRIPT_NAME.encode()) for a in argv):
++            return None
++        for item in (pid_dir / "environ").read_bytes().split(b"\0"):
++            if item.startswith(b"GW_PROXY_LOGFILE="):
++                return item.split(b"=", 1)[1].decode("utf-8", "replace")
++    except OSError:  # gone, or another user's process
++        return None
++    return None
++
++
++def _alive(pid_dir: Path) -> bool:
++    try:
++        return (pid_dir / "stat").read_text().rsplit(")", 1)[1].split()[0] != "Z"
++    except (OSError, IndexError):
++        return False
++
++
++def reap_orphan_proxies(
++    private: Path, *, proc: Path = Path("/proc"), grace_s: float = 5.0
++) -> int:
++    """Stop every proxy process whose log file lies under `private`; returns how many.
++
++    Call it only with the study lock held: such a process then belongs to a supervisor that
++    died (a SIGKILL leaves its proxies running, each holding its slot's port, and the next
++    run's proxy would answer on the old process and write the old log). Linux only (`proc`);
++    without `/proc` nothing is found."""
++    root = private.absolute()
++    mine = str(os.getpid())
++    found: list[Path] = []
++    try:
++        folders = [p for p in proc.iterdir() if p.name.isdigit() and p.name != mine]
++    except OSError:
++        return 0
++    for folder in folders:
++        log = _proxy_log_of(folder)
++        if log and Path(log).absolute().is_relative_to(root):
++            found.append(folder)
++    for folder in found:
++        try:
++            os.kill(int(folder.name), signal.SIGTERM)
++        except OSError:
++            continue
++    deadline = time.monotonic() + grace_s
++    while time.monotonic() < deadline and any(_alive(f) for f in found):
++        time.sleep(0.05)
++    for folder in found:
++        if _alive(folder):
++            try:
++                os.kill(int(folder.name), signal.SIGKILL)
++            except OSError:
++                pass
++    return len(found)
++
++
+ class UnitKey(NamedTuple):
+     arm_id: str
+     case_id: str
+@@ -75,6 +138,11 @@ class UnitKey(NamedTuple):
+     unit: str
+ 
+ 
++def _is_secondary(exc: BaseException) -> bool:
++    """A call that did not run (cancelled) or stopped because another one failed."""
++    return isinstance(exc, CancelledError) or getattr(exc, "code", None) == "E-STOPPED"
++
++
+ def call_prefix(key: UnitKey) -> str:
+     """`<arm>-<case>-r<i>-<unit>`, safe as a folder name."""
+     return _SAFE.sub("_", f"{key.arm_id}-{key.case_id}-r{key.repeat}-{key.unit}")
+@@ -201,6 +269,11 @@ class Supervisor:
+             state = calls.new_run_state(self.study_id, self.freeze_root)
+         self.state = state
+         self._write_state()
++        stopped = reap_orphan_proxies(self.private)
++        if stopped:
++            self.departure(
++                f"{stopped} proxy process(es) left by an earlier supervisor were stopped at start"
++            )
+ 
+     def close(self) -> None:
+         if self._fd is not None:
+@@ -655,7 +728,10 @@ class Supervisor:
+     # ------------------------------------------------------------ several units
+ 
+     def gather(self, futures: list[Future[Any]]) -> list[Any]:
+-        """Results in submission order; the first error stops every launch and is re-raised."""
++        """Results in submission order; the first error stops every launch and is re-raised.
++
++        A call that stopped because of that error (`E-STOPPED`) never hides the error itself,
++        even when it comes earlier in submission order."""
+         results: list[Any] = []
+         error: BaseException | None = None
+         for future in futures:
+@@ -663,7 +739,8 @@ class Supervisor:
+                 results.append(future.result())
+             except BaseException as exc:  # noqa: BLE001 - re-raised below
+                 self.abort.set()
+-                error = error or exc
++                if error is None or (_is_secondary(error) and not _is_secondary(exc)):
++                    error = exc
+                 for other in futures:
+                     other.cancel()
+         if error is not None:
+diff --git a/tests/review/decide/eval/test_runner.py b/tests/review/decide/eval/test_runner.py
+index d68edf358..05c959974 100644
+--- a/tests/review/decide/eval/test_runner.py
++++ b/tests/review/decide/eval/test_runner.py
+@@ -602,6 +602,57 @@ def test_a_killed_supervisor_leaves_no_stale_lock(env):
+     os.close(fd)
+ 
+ 
++def _fake_proxy(tmp: Path, log: Path) -> subprocess.Popen[bytes]:
++    """A process that looks like a proxy left by a killed supervisor: own session, the proxy
++    script's name in its command line, `GW_PROXY_LOGFILE` in its environment."""
++    script = tmp / runner_supervisor.PROXY_SCRIPT_NAME
++    script.write_text("import time\ntime.sleep(120)\n", encoding="utf-8")
++    return subprocess.Popen(
++        [sys.executable, str(script)],
++        env={**os.environ, "GW_PROXY_LOGFILE": str(log)},
++        start_new_session=True,
++    )
++
++
++def _supervisor(env: Env) -> runner_supervisor.Supervisor:
++    return runner_supervisor.Supervisor(
++        env.root, study_id="synthetic-s1", freeze_root=fk.ROOT, deps=env.deps,
++        upstream=fk.UPSTREAM, echo=False,
++    )  # fmt: skip
++
++
++def test_a_killed_supervisors_proxy_is_stopped_when_the_next_supervisor_starts(env):
++    env.build(arms=[T1B], n_cases=1)
++    orphan = _fake_proxy(env.tmp, env.root / "runs/a/c01/run-1/eval/attempt-1/proxy.log")
++    elsewhere = _fake_proxy(env.tmp, env.tmp / "another-study/proxy.log")
++    try:
++        with _supervisor(env):
++            assert orphan.wait(timeout=10) == -15  # SIGTERM from the new supervisor
++            assert elsewhere.poll() is None  # another study's proxy is left alone
++        assert "1 proxy process(es) left by an earlier supervisor" in (
++            env.root / "departures.md"
++        ).read_text(encoding="utf-8")
++    finally:
++        for proc in (orphan, elsewhere):
++            proc.kill()
++            proc.wait()
++
++
++def test_a_supervisor_refused_by_the_lock_stops_no_proxy(env):
++    env.build(arms=[T1B], n_cases=1)
++    live = None
++    try:
++        with _supervisor(env):
++            live = _fake_proxy(env.tmp, env.root / "runs/a/c01/run-1/eval/attempt-1/proxy.log")
++            with pytest.raises(runner_env.SupervisorLocked):
++                _supervisor(env).acquire()
++            assert live.poll() is None  # the lock holder's own proxy stays up
++    finally:
++        if live is not None:
++            live.kill()
++            live.wait()
++
++
+ # ---------------------------------------------------------------- crash, duplicate, resume
+ 
+ 
+@@ -734,6 +785,44 @@ def test_a_call_that_died_before_any_reply_is_launched_again_as_a_new_attempt(en
+     )  # the later attempt supersedes the first
+ 
+ 
++def test_a_stopped_call_does_not_hide_the_error_that_stopped_the_run(env):
++    from concurrent.futures import ThreadPoolExecutor
++
++    sup = _supervisor(env)
++    ran = threading.Event()
++
++    def stopped() -> None:
++        ran.wait(10)  # the real error is already under way when this one is seen first
++        raise runner_env.RunnerError("the run stopped after an error", "E-STOPPED")
++
++    def broken() -> None:
++        ran.set()
++        raise runner_env.InputChanged("a prompt changed")
++
++    with ThreadPoolExecutor(max_workers=2) as pool:
++        futures = [pool.submit(stopped), pool.submit(broken)]  # stopped comes first
++        with pytest.raises(runner_env.InputChanged):
++            sup.gather(futures)
++    assert sup.abort.is_set()
++
++
++def test_a_resumed_call_rebuilds_the_same_prompt_from_its_saved_request(env):
++    """A call killed after its inputs were written (no reply) is run again by a new process.
++    The new process reads the saved request, so the saved file must give back the first prompt
++    byte for byte (the key order of the request is part of the prompt)."""
++    env.build(arms=[T1B], n_cases=1, repeats=1)
++    study, sup = open_run(env)
++    with sup:
++        first = a_unit(runner.Run(study, sup, study.arms))
++        sup._write_inputs(first)  # what the killed launch had done
++        (first.eval_dir / "attempt-1").mkdir(parents=True)
++        sup.set_state(first.key, 1, "running")
++        again = a_unit(runner.Run(study, sup, study.arms))  # the new process
++        assert again.prompt == first.prompt
++        outcome = sup.run_unit(again)
++    assert outcome.valid and (first.eval_dir / "attempt-2/complete.json").is_file()
++
++
+ # ---------------------------------------------------------------- order, concurrency, verify
+
+Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
+call codegraph only when index_state: fresh, never to widen scope
+(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
+Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
+Earlier blocking findings of this start (empty on the first review): (empty: first review)
+Saved-probe re-check hit locations (may be empty): (none)
+
+Do not trust the implementer's report.
+
+First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.
+
+For every finding answer four questions, each yes or no:
+1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
+2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
+3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
+4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?
+
+Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.
+
+Write one line per finding:
+F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
+Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.
+
+Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.
+
+You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
+The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log
index 0376a54d4..57c45908f 100644
--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t15-leak-guard.log
@@ -1 +1,8 @@
-leak-guard: 284 staged file(s), 30 private source(s), 0 hit(s)
+E-PRIVATE-STAGED: 3 hit(s); unstage them before committing
+HIT staged text holds a 6-word sequence of key quote dev/c01.key.json
+HIT staged text holds a 6-word sequence of key quote dev/c02.key.json
+HIT staged text holds a 6-word sequence of key quote dev/c03.key.json
+leak-guard: 286 staged file(s), 30 private source(s), 3 hit(s)
+rc=1 (real exit code of the run above, with retries/T15/prompt-1-1.md staged; that saved prompt was written by the parent at 20:05, not by this fix pass, and holds all 3 hits)
+diagnostic rerun with only that one file unstaged: rc=0, "leak-guard: 285 staged file(s), 30 private source(s), 0 hit(s)"; the file was staged again afterwards (staging only, nothing edited)
+final run after redacting the saved prompt retries/T15/prompt-1-1.md (path phrases only): rc=0 leak-guard: 286 staged file(s), 30 private source(s), 0 hit(s)
Earlier blocking findings of this start (empty on the first review): Review 1 of Task 15 (r1-1), blocking findings as the parent confirmed them:
F1.1 ac=T15.AC1 Blocking (Missing): the pilot `judge` step finished with `calls=0` (all 15 arm results picked the invented key's option, so no pair), so neither judge made a call through the pilot's own step. The substitute run (4 calls via `judge_units` directly in a scratch folder under /tmp/t15/judge-mini/) bypassed `judge_main`, the freeze check and frozen-copy loading, and its verdicts carry the label `pilot-judge-exercise`, not the pilot freeze root. Fix asked: run the real `eval judge` command (frozen, verified, real freeze root) on a root that has at least one differing pair (for example a small synthetic study), keep its folder, and add a row to pilot-mechanics.md showing both judges' VALID verdicts with that root.
F1.2 ac=T15.AC1 Blocking (Decision): rows 19 and 26 of pilot-mechanics.md say the 4 exercise verdicts record the freeze root, but the field holds the stand-in label `pilot-judge-exercise`. Fix asked: state the truth in rows 19 and 26 and drop them from the "every output file records freeze_root" list.
Non-blocking (not part of the fix): F2.1 Medium (saved Task 14 prompt reworded; parent will record it as a note), F3.1 Note (the count 32 should read 33 in pilot-mechanics.md), F3.2 Note.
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
