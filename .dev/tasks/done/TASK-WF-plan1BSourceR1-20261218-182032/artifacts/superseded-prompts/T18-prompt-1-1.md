41c527b03c9a56a7f0f5b89cc16a0434f37121ac
Review one task for spec compliance.

Task brief: ## Task 18: Run study 1, the Phase 2 baseline arm calls (LR-4)

Depends on: Task 17

Run `uv run superclaude review decide eval run --study .dev/decide-eval/studies/owner30-s1` for the arms frozen in Task 16 over the surviving cases (16 when none was dropped) with 3 repeats: with all five arms and 16 cases, 624 arm calls (`v0-t1b` 48, `v0-t3` 48, `panel-wonsol` 192, `panel-small3` 192, `panel-small2` 144; per case and repeat 1, 1, 4, 4 and 3 calls), plus retries under FR-A-103, in the interleaved seeded order with `proxy_slots` 3. Check heartbeats of the supervisor at most every 4 minutes of blocking wait; the run is resumable at any point. Write `./artifacts/study1-run-status.md` with, per arm, the number of VALID, INVALID, failed and timed-out calls, the INVALID rate and whether any arm was stopped under the 10 percent rule, and the elapsed time against the Task 12 projection.

Acceptance criteria:
- `./artifacts/study1-run-status.md` lists every arm with call counts that sum to the planned calls (13 per case and repeat for all five arms, over the surviving cases and the arms that remain) plus retries, less the calls the stop rules prevented (chairs not run after a failed seat, the calls of an arm stopped under the 10 percent rule), stated per arm, and states every interrupted cell and how it was resolved.
- `eval verify --require-committed` exits 0 after the run and every `runs/<arm>/<case>/run-<i>/out/` folder holds exactly `request.json`, `result.json` and `models.jsonl`.
Notes for the reviewer (facts of this run; verify them, do not trust them): the run used study owner30-s4 in place of the plan's owner30-s1, under the T17 Ruling line of progress.md (grep it) quoting the owner's words "917 b"; the plan figures 16 cases / 624 calls become 15 cases / 585 calls (the plan text itself allows the surviving count; case c16 was dropped by the case audit in Task 14). Check: (a) ./artifacts/study1-run-status.md per-arm numbers against the private run state <private data root>/owner30-s4/run-state.json (read calls[] fields arm_id, state, attempt, case_id, repeat, unit only) and the folders <private data root>/owner30-s4/runs/<arm>/<case>/run-<i>/ (list file names and read only structural fields of result.json such as state, exit_code and calls; do NOT print decisions, replies, reasons or any text; do NOT open keys/, requests/, dropped/, cases/); (b) that planned = run + not-run per arm and that every not-run call is a chair after a failed seat (result.json state PARTIAL exit_code 20 in a seat); (c) that no call was retried or interrupted; (d) the run exit code and times in ./artifacts/restart-20261220/s4-run.out, s4-run-started.txt, s4-run-ended.txt and s4-run.err (start/end lines only); (e) AC2 clause on the folder contents: the status file discloses 7 cells whose out/ folder lacks models.jsonl; decide from the plan text whether that is a met or unmet AC and why; check by listing which out folders lack it; (f) eval verify --require-committed exit 0 (s4-committed.md shows the pre-run verify; run the verify command yourself, read-only); (g) no frozen file changed since the freeze (verify exit 0 covers the frozen set); no private text in the status file.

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
Diff against the start snapshot: touched files of the end state:
- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-run-status.md
- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-run.out, s4-run.err, s4-run-started.txt, s4-run-ended.txt
- private run output folders under <private data root>/owner30-s4/runs/ (structure only)
----- study1-run-status.md -----
# Task 18 run status: baseline arm calls (LR-4), run on study owner30-s4

Numbers, arm ids and opaque case ids only. The plan text says `owner30-s1`; this run used `owner30-s4` under the `T17: Ruling:` line of `progress.md` that records the substitution (owner words "917 b", 2026-12-20). Study: 15 cases (`c01` to `c15`), 3 repeats, 5 arms, `proxy_slots` 3, freeze root prefix `e7f284a62f28...`.

## Command and result

`uv run superclaude review decide eval run --study .dev/decide-eval/studies/owner30-s4` (one run, never restarted, no second run started).
- Exit code 0; last line `run ok freeze_root=e7f284a62f28...`. Raw output: `restart-20261220/s4-run.out` and `restart-20261220/s4-run.err` (start and end lines with call ids only).
- Started 2026-12-20T20:23:23Z, ended 2026-12-20T21:10:46Z: 47 min 23 s. Task 12 projection: about 3.3 h without retries and 4.3 h with them for 624 calls (`lr0-smoke.md`); the pilot note (`pilot-mechanics.md:91`) plans about 3.5 h for 585 calls. The run took about 23 percent of the 3.5 h plan because the real calls were shorter than the case-sized p90 used for the projection (call time per arm, seconds: `panel-small2` mean 27.0, p90 44, max 387; `panel-small3` 13.3, 29, 88; `panel-wonsol` 5.1, 9, 15; `v0-t1b` 5.0, 6, 7; `v0-t3` 24.4, 35, 108).

## Calls per arm

Planned per case and repeat: `v0-t1b` 1, `v0-t3` 1, `panel-wonsol` 4, `panel-small3` 4, `panel-small2` 3 (13 in all; 15 cases x 3 repeats = 45 cells per arm; 585 planned).

| Arm | Planned | Run | VALID | INVALID | Failed | Timed out | Retries | Not run (stop rule) | INVALID rate |
|---|---|---|---|---|---|---|---|---|---|
| `v0-t1b` | 45 | 45 | 45 | 0 | 0 | 0 | 0 | 0 | 0 percent |
| `v0-t3` | 45 | 45 | 45 | 0 | 0 | 0 | 0 | 0 | 0 percent |
| `panel-wonsol` | 180 | 180 | 180 | 0 | 0 | 0 | 0 | 0 | 0 percent |
| `panel-small3` | 180 | 178 | 178 | 0 | 0 | 0 | 0 | 2 | 0 percent |
| `panel-small2` | 135 | 130 | 130 | 0 | 0 | 0 | 0 | 5 | 0 percent |
| Total | 585 | 578 | 578 | 0 | 0 | 0 | 0 | 7 | 0 percent |

578 plus 7 equals the 585 planned. `run-state.json` lists 578 arm calls, all `complete-valid` on attempt 1. No arm was stopped under the 10 percent rule (the run exited 0, not `E-ARM-INVALID`).

## The 7 calls not run

Seven panel cells had a seat whose reply was not one JSON object with a decisions list, so that seat ended `PARTIAL` (exit 20) and the chair was not run, as the plan allows ("chairs not run after a failed seat"): `panel-small2` `c04` run 2, `c06` run 2, `c10` run 2, `c12` run 2, `c13` run 3 (one failed seat each, chair not run, 5 calls); `panel-small3` `c11` run 1 and `c15` run 1 (one failed seat each, chair not run, 2 calls). The calls themselves were VALID for the harness; the failure is the model's reply form, and scoring treats such a cell as a failed decision.
Cells ending `PARTIAL` besides those: `v0-t1b` 2 of 45 cells (a reply that was not one JSON object with a decisions list; the call was VALID, so the cell counts as a failed decision at scoring). All other cells ended `READY`: `v0-t3` 45 of 45, `panel-wonsol` 45 of 45, `panel-small3` 43 of 45, `panel-small2` 40 of 45, `v0-t1b` 43 of 45.

## Interrupted cells

None. No call was killed, interrupted or resumed; `departures.md` in the private root has no entry after the LR-0 lines of 2026-12-19. No retry attempt exists (every call is attempt 1).

## Checks after the run

- `eval verify --study .dev/decide-eval/studies/owner30-s4 --require-committed`: exit 0, `verify ok root=e7f284a62f28...` (only the repository head changed, reported and never a gate).
- Folder contents: 218 of the 225 `runs/<arm>/<case>/run-<i>/out/` folders hold exactly `request.json`, `result.json` and `models.jsonl`. The 7 panel cells of the section above hold `request.json` and `result.json` only: there is no cell-level `models.jsonl` because the chair did not run; each of their seat folders (`seats/seat-<k>/out/`) holds the three files (360 of 360 seat folders do). This differs from the "exactly three files in every out folder" clause of T18.AC2 for those 7 cells and is disclosed here, not changed.
- Nothing frozen, committed or prompted was edited during the run: no source, test or prompt file, and nothing under `.dev/decide-eval/studies/owner30-s4/`.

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

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (<pkg>/artifacts/retries/) or .dev/troubleshoot/. A citation into either makes the verdict cannot-verify.
