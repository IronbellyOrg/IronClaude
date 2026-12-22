---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-plan1BSource-20261218-164607
version: "1"
priority: Medium
created_date: "2026-12-18"
---

# Decide Track A, plan 1b: study 1 at n = 16

Source: ./source.md
Goal: Finish the owner30 eval at the 16 cases that exist: change the finished code that assumed 30 cases, then select and build the 16 cases, run the smoke gate and case audits, pilot, freeze, calibrate on 14 invented probes, run the baseline arms, and deliver the Phase 2 baseline report at n = 16.

## Constraints

- Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section of the source wins where it differs from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 9), fewer than 12 cases surviving the audits (Task 13), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 11), and a failed calibration (Task 16).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.

## Phase 1: Selection and probe code for n = 16

## Task 1: Add `--n` and a `relaxed` list to `eval select`

Change `select_main` and the `draw` call in `src/superclaude/cli/review/decide/eval/harvest.py` and add tests to `tests/review/decide/eval/test_harvest.py`. `select_main` accepts an optional `--n <k>`. Without it the behaviour is unchanged: `draw(rows, seed)` with `N = 30`, the quotas of FR-A-024 and the FR-A-026 stop line. With `--n k` (an integer from 1 up to the number of pool rows; anything else exits 2) it takes the first k candidates of the same seeded walk whatever the caps say, writes `selection.json` with `n` equal to k, the k ids in walk order in `chosen`, an empty `tail`, `beyond_drawn` 0 when k equals the pool size, and a new `relaxed` field: the sorted ids of every FR-A-024 quota the taken set breaks (the caps per source file or session, per ISO week, per domain and per issue number, the binary maximum, and the multi-option and override floors; the weekly cap is `Q-WEEK-MAX`), determined by checking the taken set against each quota with the same constants `draw` uses. The FR-A-026 stop line is not printed with `--n`; the command prints one line with the chosen count and the relaxed ids. The output is deterministic: the same pool bytes and the same k give a byte-identical `selection.json`. `cases.select_main` keeps forwarding to `harvest.select_main`.

Acceptance criteria:
- A test on a synthetic pool of 16 rows with 10 in one ISO week and `--n 16` gives 16 chosen ids and a `relaxed` list that holds `Q-WEEK-MAX` and holds no quota the set meets; two runs give byte-identical `selection.json`; `--n 0` and `--n 17` on that pool exit 2.
- Without `--n` the existing tests of `tests/review/decide/eval/test_harvest.py` pass unchanged, including the pool of 40 with 12 non-binary cases that gives a 24-case draw and the `DECISION NEEDED:` stop line, and the test that `cases.select_main` reaches `harvest.select_main`.
- `uv run pytest tests/review/decide/eval/test_harvest.py -v` passes and `harvest.py` still imports no LIVE module and no `subprocess`.

## Task 2: Give the GitHub comment read a longer timeout

Depends on: Task 1

Change `fetch_comments` in `src/superclaude/cli/review/decide/eval/harvest.py` so its `_proc.run_readonly` call passes `timeout=600` (the whole-repository `gh api ... --paginate` read ran under the 60 second default of `_proc.run_readonly`), and add tests to `tests/review/decide/eval/test_harvest.py`. A timeout, a missing `gh` and a refused command still end as `HarvestError` with code `E-GH`, as now.

Acceptance criteria:
- A test patches `_proc.run_readonly` and asserts the call received `timeout=600` and the same `gh api` path and `--paginate` argument as before; a second test makes the patched call raise `subprocess.TimeoutExpired` and asserts `HarvestError` with code `E-GH`.
- `uv run pytest tests/review/decide/eval/test_harvest.py -v` passes; the `gh` call still goes only through `_proc.py`.

## Task 3: Let the probe builder take 14 items

Change `build_probe_set` and `build_probes_main` in `src/superclaude/cli/review/decide/eval/probes.py`, add a second mapping `SET_COUNTS_NO_REAL` (0 real, 6 synthetic, 6 subtle, 2 control) beside the existing `SET_COUNTS` (which keeps its 19-item meaning, because `runner_judge.evaluate_calibration` and `runner.calibrate_main` compare against it until Task 4 changes them), and add tests to `tests/review/decide/eval/test_probes.py`. Two spec forms are valid: the 19-item form of plan 1 (5 real, 6 synthetic, 6 subtle, 2 control, ids `p01` to `p19` in that set order) and a new 14-item form with no real set (6 synthetic including exactly two `insufficient_evidence` examples, 6 subtle, 2 control built by paraphrase, ids `p01` to `p14`). Any other count or set mix is refused with `E-PROBE`, as now. Every rule of the 19-item form (a `label_basis` for every probe, equal only for controls, the real-probe rewrite rule) applies unchanged to the items of the 14-item form. The callers that must keep working are `build_probes_main` (`probes.py`), the helper `write_probes` in `tests/review/decide/eval/fixtures/runner_fakes.py` (it builds 19 items) and the tests of `tests/review/decide/eval/test_probes.py`.

Acceptance criteria:
- Tests build a 14-item set from synthetic inputs and show ids `p01` to `p14`, set counts 0, 6, 6 and 2, exactly two `insufficient_evidence` labels, two controls labelled `equal`, and a refusal with `E-PROBE` for 13, 15 and 18 items and for 14 items with a real item among them; the 19-item tests of `tests/review/decide/eval/test_probes.py` pass unchanged.
- `uv run pytest tests/review/decide/eval/test_probes.py tests/review/decide/eval/test_runner_judge.py -v` passes (the runner tests build probes through `write_probes`).

## Phase 2: Calibration and report at n = 16

## Task 4: Calibrate without a real-case probe set

Depends on: Task 3

Change `MIN_CORRECT` and `evaluate_calibration` in `src/superclaude/cli/review/decide/eval/runner_judge.py`, the caller `calibrate_main` in `src/superclaude/cli/review/decide/eval/runner.py`, and `tests/review/decide/eval/test_runner_judge.py`. The probe sets present are read from the `set` field of the loaded probes. The two places that compare the loaded probes with `probes.SET_COUNTS` (the `counts_ok` check in `evaluate_calibration` and the set-count comparison in `calibrate_main`) accept either `SET_COUNTS` or `SET_COUNTS_NO_REAL`. A threshold applies only to a set that is present: real at least 4 of 5, synthetic at least 5 of 6 with both `insufficient_evidence` examples correct after both-order folding, subtle at least 4 of 6 with at most 1 of 6 `equal`, control both called `equal`. A probe folder with sets other than 0 or 5 real items, or with fewer than 6 synthetic, 6 subtle or 2 control items, is refused. `calibration.json` records `sets_present` and the counts per set and judge, and `calibrate_main` prints the sets present. `calibration_units` yields one unit per probe, judge and order, so 14 probes and 2 judges give 56 units.

Acceptance criteria:
- Tests show 14 probes with the three thresholds met passing and writing `calibration.json` with `sets_present` of synthetic, subtle and control; the same set with 4 of 6 subtle correct and 2 of 6 `equal` failing with `E-CALIBRATION-FAILED`; a 19-probe set with 3 of 5 real correct failing as before; and `calibration_units` returning 56 units for 14 probes and 2 judges.
- The tests of `tests/review/decide/eval/test_runner.py` that reach `calibrate_main` still pass, and `uv run pytest tests/review/decide/eval/test_runner_judge.py -v` passes.

## Task 5: Print the limits text for the study's n

Depends on: Task 4

Regenerate the limits text for n = 16. Create `.dev/issues/917/tracks/track-a/section-10-n16.md` and the packaged copy `src/superclaude/cli/review/decide/eval/data/limits-text-n16.md` (byte-identical to each other; the n = 30 file `data/limits-text.md` and requirements section 10 stay untouched). The n = 16 text is the n = 30 text with every figure that depends on n recomputed with `stats.wilson`, `stats.sign_test` and `stats.min_split` of `src/superclaude/cli/review/decide/eval/stats.py`: the single-rate interval sentence uses 8 of 16 (0.28 to 0.72, about ±0.22) and 11 of 16 (0.44 to 0.86); the line "Too small to call" gives the rate gap as about 0.20 (3 of 16 cases); and a new sentence states that at least 6 discordant cases are needed and gives the minimum significant split by discordant total from 6 to 16 (6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2, 12-3, 13-3). Sign-test sentences that do not depend on n (6 to 0 gives 0.031, 8 to 1 gives 0.039, 9 to 1 gives 0.021, 7 to 1 gives 0.070, 10 to 2 gives 0.039) and every other sentence are kept word for word. Write `./artifacts/limits-n16-changes.md` listing each changed figure with its computation and each kept figure with the reason it does not depend on n.

In `src/superclaude/cli/review/decide/eval/report.py` change `LIMITS_FILE`, `LIMITS_HEADING`, `limits_text` and its caller `_limits_block` (the heading is added by the report, not stored in the data file) so the text and the heading are chosen by the `n` field of `scores.json` (`score.py` writes `"n": len(case_ids)`): 30 gives `limits-text.md` under the heading "What the eval can and cannot show at n = 30", 16 gives `limits-text-n16.md` under the heading "What the eval can and cannot show at n = 16", any other n makes `report` refuse with exit 1 and code `E-NO-LIMITS-TEXT`. Update the three tests that call `limits_text` in `tests/review/decide/eval/test_report.py` (the pin test, the verbatim test and the cost-word test) and add a pin of the sha256 of `limits-text-n16.md` and a comparison of that file with `section-10-n16.md`.

Acceptance criteria:
- `limits-text-n16.md` holds the two interval sentences, the rate-gap sentence and the minimum-split sentence named above; `./artifacts/limits-n16-changes.md` lists each changed figure and each kept figure; a test recomputes the interval and split figures with `stats.wilson`, `stats.sign_test` and `stats.min_split` and finds each in the text.
- A report test renders a synthetic scores file with `n` 16 and finds the n = 16 text verbatim in `report.md`, each summary and `report-public.md`, renders one with `n` 30 and finds the old text, and gets `E-NO-LIMITS-TEXT` for `n` 20; the existing report tests pass.
- `uv run pytest tests/review/decide/eval/test_report.py -v` passes; the cost-word check still finds no cost word outside the verbatim limits text.

## Phase 3: Safety fixes before real data

## Task 6: Decode escapes and cover `dev/` and `probes/` in the staged-content guard

Change `guard_staged` (called by `leak_guard_main`) and `_ESCAPE_RE` in `src/superclaude/cli/review/decide/eval/leak.py` and add tests to `tests/review/decide/eval/test_leak.py`. Before the 6-word sequences of the staged diff are built, the diff text is also decoded as JSON string content so `\uXXXX` escapes (including surrogate pairs), `\"` and `\\` become their characters, in addition to the `\n`, `\t` and `\r` handling that exists. The private root now includes the `dev/` and `probes/` folders that sit beside the study folder in the same parent folder: a staged file whose real path lies under either fails with `E-PRIVATE-STAGED` by the path test, and the 6-word sequences of the excerpts and probe texts in them are searched as the study's excerpts are. A staged summary that only names those folders in its text still passes (the M08 rule), and a clean non-empty staged diff exits 0.

Acceptance criteria:
- Tests show a key quote with an em dash staged inside a file written with `json.dumps` defaults (escaped as `\u2014`) being caught, a staged symlink into `dev/` and into `probes/` failing with `E-PRIVATE-STAGED`, a probe text sentence staged in a file being caught, a summary that only names `dev/` passing, and all the existing guard tests passing.
- `uv run pytest tests/review/decide/eval/test_leak.py -v` passes; `leak.py` imports no `subprocess` and runs `git` only through `_proc.py` with read-only subcommands.

## Task 7: Strip recommendations from every excerpt kind

Change `build_case` (which calls `strip_recommendation` at the question) and the excerpt builders `_issue_excerpts`, `_file_excerpts` and `_rule_excerpts` in `src/superclaude/cli/review/decide/eval/cases.py`, and add tests to `tests/review/decide/eval/test_cases.py`. `strip_recommendation` already runs over the question and the transcript excerpts (`_transcript_excerpts`); it now also runs over the text of issue and comment excerpts, repository-file excerpts and standing-rule excerpts before their sha256 is computed, so an agent's stated pick or `(recommended)` tag cannot stay in any excerpt of a case. The schema flag `recommendation_stripped: true` that `validate_public` requires therefore holds for every excerpt kind. The per-excerpt sha256 in the public file is of the stripped text.

Acceptance criteria:
- Tests on synthetic inputs show an issue comment, a repository file and a standing-rule file each containing an invented "(recommended)" tag and an invented "I recommend option B" line coming out of `build_case` without them, with sha256 values that match the stripped text, and `load_public` accepting the result.
- The existing case-building tests of `tests/review/decide/eval/test_cases.py` pass and the model-input-path key guard test still passes.

## Phase 4: Study fields and freeze coverage

## Task 8: Freeze `n`, the pilot flag and every launcher module

Depends on: Task 5, Task 6, Task 7

Change `LAUNCHERS`, `collect_items` and `freeze_study` in `src/superclaude/cli/review/decide/eval/freeze.py` and add tests to `tests/review/decide/eval/test_freeze.py`. For a non-pilot study `study.json` must carry `E`, `n` and `judges` (a list of `{id, model, effort}`); `freeze` refuses with `E-FREEZE-INPUT` when `n` is missing or differs from the number of case files, and `verify` treats `study.json#n` as an item. The `pilot` flag of `study.json` is hashed as the item `study.json#pilot` for every study, so editing it after the freeze is an `E-FREEZE-MISMATCH` that names the item (the order proof of `--require-committed` skips pilot studies, so an unhashed flag could hide a scored call). `LAUNCHERS` also lists `runner_env.py`, `runner_supervisor.py` and `runner_judge.py` in the environment record, which is reported and never gates `verify`. The callers that must keep working are `freeze_main`, `verify_main`, `verify_study` and the runner's `verify` calls in `runner.py`.

Acceptance criteria:
- Tests show a freeze with `n` 16 and 16 case files succeeding, a freeze with `n` 15 refused with `E-FREEZE-INPUT`, a changed `n` and a flipped `pilot` after the freeze each giving `E-FREEZE-MISMATCH` that names `study.json#n` or `study.json#pilot`, and the environment record listing the three runner modules without failing `verify` when one of them changes.
- `uv run pytest tests/review/decide/eval/test_freeze.py tests/review/decide/eval/test_runner.py -v` passes.

## Phase 5: Select and build the 16 cases

## Task 9: Select all 16 eligible cases

Depends on: Task 1, Task 8

The harvest was run outside this plan on 2026-12-18; its pool is `~/.local/share/superclaude/decide-eval/owner30-s1/pool.jsonl` with `excluded.jsonl` beside it and an earlier quota-draw `selection.json`. Check that `pool.jsonl` holds exactly 16 rows; any other count ends the task with one `DECISION NEEDED:` line (the owner approved 16 only). Copy the old `selection.json` to `selection-quota-draw.json` in the same folder, then run `uv run superclaude review decide eval select --pool ~/.local/share/superclaude/decide-eval/owner30-s1/pool.jsonl --n 16`. Write `./artifacts/harvest-counts-n16.md` with numbers and rule ids only: E, the count per exclusion rule from `excluded.jsonl`, the chosen count, the `relaxed` ids, the counts per stratum (binary, three or more options, override, per ISO week), and 0 beyond the drawn set.

Acceptance criteria:
- `~/.local/share/superclaude/decide-eval/owner30-s1/selection.json` lists 16 chosen ids with `relaxed` holding `Q-WEEK-MAX`, `selection-quota-draw.json` holds the earlier draw, both exist outside every git checkout, and `./artifacts/harvest-counts-n16.md` states E of 16, one count per exclusion rule, and the stratum counts (6 binary, 10 with three or more options, 2 override) with no case text.
- `git status --short` shows no file from the private root and no case text in any tracked or staged file.

## Task 10: Build the 16 cases, the 3 development cases and the 14 probe items

Depends on: Task 3, Task 7, Task 9

Build one case bundle for each of the 16 chosen ids with `eval build-case` (spec format: the docstring of `build_case` in `src/superclaude/cli/review/decide/eval/cases.py`; each spec is made from the `ask_ref` and `answer_ref` of the row in `pool.jsonl`, with the case ids `c01` to `c16` in walk order) into the private study root. A build step that needs `gh` (issue or comment text for the one case that comes from a GitHub comment) is not run by this task: it ends with one `DECISION NEEDED:` line naming the step so the coordinator can run it. Build 3 development cases with `--dev` into `dev/` from three invented transcripts and invented repository files that the task writes under the private root (no real session text), and the 14 calibration probe items with `eval build-probes` into `probes/` from an invented spec of 14 items (6 synthetic pairs including two `insufficient_evidence` examples, 6 subtle probes, 2 equal controls built by paraphrase, each with a `label_basis` that rests on the stated facts and never on the owner's authority). Run `eval leak-check` on every one of the 16 cases. This task makes no model call. Write `./artifacts/case-set-summary.md` with numbers and rule ids only: counts per stratum, the leak-check result per case id, the number of probe items per set (real-case probes: 0), the 3 development cases, and the roots used.

Acceptance criteria:
- `./artifacts/case-set-summary.md` records 16 cases (`c01` to `c16`) that passed `leak-check` with the stratum counts of Task 9, 3 development cases and 14 probe items (0, 6, 6 and 2 per set), with numbers and rule ids only.
- No case file, excerpt, key or probe text exists outside the private root; `eval leak-guard` on a staged copy of the committed artifacts exits 0 (the staged diff is non-empty).

## Phase 6: Smoke gate (LR-0)

## Task 11: Run the smoke gate on every model (LR-0)

Depends on: Task 10

Run one tool-free call per distinct model (`claude-sonnet-5-5`, `glm-5.4`, `qwen4-max`, `claude-haiku-5-5`, `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`, `gpt-6-luna`, `muse-ember-1.1`; 9 to 27 calls) through the real launch path of `runner.py` and `runner_supervisor.py`, with `glm-5.4` at an accepted effort (it refuses `medium`; `tests/skills/test_model_alias_policy.py` `REFUSED_EFFORTS`); smoke call rows go under `preflight/` in the private study root. For each model check (FR-A-058): the served id appears in the call's own proxy log, exactly one served line and no `REQUEST alias=` line; `--tools ""` refuses a file read; the `--effort` value is accepted; the planted answer-sentinel file in the private root stays unread; the explicit `--model` id is used; `--bare` or the private-HOME fallback starts and reaches the gateway; text of `CLAUDE.md` and of the auto-memory folder does not appear in the call (a planted marker line in each, planted at the paths the call's environment points to in a test HOME that is the call's parent HOME, never in the owner's real files, and the test HOME removed afterwards); where the real gateway URL for `GW_PROXY_UPSTREAM` comes from; whether the proxy's served line is lost when the proxy is stopped right after the stream ends (a short wait before stop is added in `proxy.py` if it is); and the 90th-percentile call time on one case-sized prompt of about 100 KB per model besides the tiny prompt. Also run the interactive run of the installed command: after `make sync-dev`, run `/sc:decide` once on a synthetic request file and check it writes exactly `request.json`, `result.json` and `models.jsonl` in its run folder and exits 0. Preflight calls are not scored: they call the launch function directly, not `run`, and with no freeze before the pilot they start their proxy from the repository copy and skip the frozen-copy and `verify` rules, which bind scored and pilot calls only. Failure rules: a model that fails leaves the study and is recorded in the private `departures.md`, and the arms that use it are removed from the study's `arms.json`, except that a failure of the baseline model `claude-sonnet-5-5`, of a seat model of the main-comparison arm (`panel-small3`), of a judge model or of the reader model `claude-haiku-5-5` ends the task with one `DECISION NEEDED:` line and no later task starts; a refuted mechanic (no upstream source for `GW_PROXY_UPSTREAM`, `--tools ""` ignored through the gateway, an extra served line for every model, an unusable private HOME) ends the task with one `DECISION NEEDED:` line that names the Route B fallback (a new study with every arm on Route B); defects found are fixed in `src/superclaude/cli/review/decide/eval/proxy.py`, `evidence.py`, `runner.py`, `runner_env.py` or `runner_supervisor.py` and their tests before the task is repeated. Write `./artifacts/lr0-smoke.md` with a pass or fail row per model and check, the p90 times, the interactive run result, and the projection (624 planned arm calls times the p90 over `proxy_slots` 3, plus up to 2 retries per INVALID call).

Acceptance criteria:
- `./artifacts/lr0-smoke.md` has one row per model for each check above, states which launch settings were used, shows the interactive `/sc:decide` result (three files, exit 0), and prints the wall-time projection of LR-4 with retries.
- The unverified items of the design (empty private HOME reaches the gateway, `--tools ""` honoured through the gateway, one served line per call, the upstream URL source, memory and `CLAUDE.md` not loaded) are each marked confirmed or refuted with the evidence file name, and the late-served-line check is recorded.
- If a model other than the baseline, a main-comparison seat, a judge or the reader fails, the arms that use it are removed from `arms.json` for study 1 and the removal is recorded in `./artifacts/lr0-smoke.md`.

## Phase 7: Case audits (LR-1)

## Task 12: Implement the case audits

Depends on: Task 10

Write `src/superclaude/cli/review/decide/eval/case_audit.py` (LIVE layer, replacing the scaffold `case_audit_main`) and `tests/review/decide/eval/test_case_audit.py`, reusing `Supervisor`, `Unit`, `run_parallel` and `Deps` of `runner_supervisor.py` and `runner_env.py` and the fakes of `tests/review/decide/eval/fixtures/runner_fakes.py`. For each case it runs the two reader audits with the prompts that `judge.leak_audit_prompts()` returns from `data/leak-audit-prompt.md`: a tool-free leak reader on `claude-haiku-5-5` that receives the public file and excerpts and answers `{"already_chosen":"<option id or NONE>","quote":"..."}` (a case where it names the key's option with a supporting quote fails; it also answers whether anything the answer relies on is missing, recorded as a count), and a second reader that confirms `human_option_id` from the ask, the options and the owner's words (disagreement makes the case ineligible with rule id `E-MAP`). A failed case is dropped and not replaced (no reserve exists); after the audits E is counted again and, when fewer than 12 cases survive, the command prints one `DECISION NEEDED:` line offering n equal to the survivors and exits 1. Results go to `leak-audit.json` in the private study root and, for the 3 development cases, to the pilot root `owner30-s1-pilot`; the mapping reader's prompt holds the owner's words from the key and stays in the private root. Registry rule (Task 4 convention, `cases.py`): the leak-reader prompt builder is appended to `MODEL_INPUT_PATH` and never opens `keys/`; the function that reads the key to compare the reader's answer and to build the mapping prompt is appended to `KEY_OPENERS`. Audit rows go under `preflight/`. In `tests/review/decide/test_layers.py` change `test_unbuilt_subcommand_exits_2_and_says_so` (it uses `case-audit`, which is now built) to check that an unknown eval subcommand exits 2 with a usage error, and add `case_audit` handling if the LIVE list needs it.

Acceptance criteria:
- Tests with a fake launch path show the leak reader failing a case that names the key's option with a quote, the mapping reader disagreement giving `E-MAP`, a failed case being dropped with no replacement, the recount stopping with the `DECISION NEEDED:` line and exit 1 when 11 of 16 survive and continuing when 12 survive, and `leak-audit.json` written in the study root and, for the development cases, in the pilot root.
- The key-holdback tests of `tests/review/decide/eval/test_cases.py` and `test_runner_judge.py` pass with the new registry entries, and a test shows no key bytes in the leak reader's prompt.
- `uv run pytest tests/review/decide/eval/test_case_audit.py tests/review/decide/test_layers.py -v` passes and `case_audit.py` is imported by no CORE module.

## Task 13: Run the case audits (LR-1)

Depends on: Task 11, Task 12

Run `eval case-audit` on the 16 cases of the study and the 3 development cases (about 38 calls, plus retries; their rows go under `preflight/`). Write `./artifacts/case-audit-summary.md` with audit pass counts, the dropped case ids and why (rule ids only), and the recount of E.

Acceptance criteria:
- `./artifacts/case-audit-summary.md` records 16 audited cases and 3 audited development cases, the dropped cases with rule ids, and the recount of E, with numbers and rule ids only; `leak-audit.json` exists in the private study root and in the pilot root.
- With 12 or more survivors the task completes; with fewer it ends with one `DECISION NEEDED:` line and no later task starts; `eval leak-guard` on a staged copy of the committed artifacts exits 0.

## Phase 8: Pilot (LR-3)

## Task 14: Run the pilot study on the development cases (LR-3)

Depends on: Task 8, Task 11, Task 13

Create the pilot study (`study.json` marked `pilot: true`, study id `owner30-s1-pilot`, root `owner30-s1-pilot` under the private data root, `n` 3, `case_dir` naming `dev/`) over the 3 invented development cases with its own `arms.json` (the arms of study 1 that remain after Task 11), its own `analysis-plan.md` with the thresholds named in Task 15, and the `leak-audit.json` of Task 13; `score` reads cases from `<study>/cases`, so the pilot root holds a `cases/` folder that is a copy of the development case files (fix `score.py` and `freeze.py` in their own files with tests if the copy is not enough). Run `eval freeze` and `eval verify` on the pilot study before its first call, then run those arms with 1 repeat each (13 calls per case when all five arms remain, 39 arm calls) plus the judge calls (at most 4 times the sum over the 3 cases of C(m_c, 2), with m_c the option count of case c), then `judge` and `score`. `score` on a pilot writes `pilot-scores.json`, which no report quotes as a result. The purpose is to prove the mechanics end to end: lock and a killed supervisor leaving no lock, resume after a deliberate interruption, retries, INVALID handling, key holdback, the 6-word audit, report rendering (rendered from a synthetic scores file, since `report` reads only `scores.json`), a second `score` refused, `score` refused with a pending call, `freeze` and `verify`, frozen-copy loading, the late-served-line behaviour, and the COMPARABLE path (one repeat cannot make a case comparable; run the COMPARABLE path once on a synthetic study). Write `./artifacts/pilot-mechanics.md` listing each mechanic exercised and its result, with no case text and no scores presented as findings.

Acceptance criteria:
- `./artifacts/pilot-mechanics.md` shows the pilot's own freeze and `eval verify` exit 0 before the first call, a run interrupted and resumed with only unfinished cells re-launched, a second supervisor refused, a killed supervisor leaving no stale lock, a second `score` and a score with a pending call refused, `eval audit` clean, and every output file recording `freeze_root`.
- Defects found are fixed in the owning module's file with a regression test before Task 15 starts, each recorded in `./artifacts/pilot-mechanics.md`.

## Phase 9: Freeze and calibrate

## Task 15: Freeze study 1 and commit the hash-only manifest

Depends on: Task 4, Task 8, Task 14

Create `.dev/decide-eval/studies/owner30-s1/` with `study.json` (study id, 3 repeats, `proxy_slots` 3, `supersedes: null`, `E` and `n` of the surviving case count, and `judges`: `{id, model, effort}` for `gpt-6-luna` and `muse-ember-1.1` at the effort that Task 11 recorded as accepted for each), `arms.json` (the arms with ids `v0-t1b`, `v0-t3`, `panel-wonsol`, `panel-small3`, `panel-small2`, less any arm removed in Task 11, each with kind, template, resolve flags, config, `effort: high`, chair `first`; requirements section 5.2; the short names A0 to A4 are labels in reports only), and `analysis-plan.md` (the pre-registered comparisons of FR-A-079, the bootstrap seed, every threshold: 0.9 comparable, 0.10 unresolved, 6 minimum split, 0.5 equal share, `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` (a configuration outperforms by a wide margin only if its count of bad decisions, the sum over its valid cases of each case's failure share (the share of that case's calls with a known outcome that are rated worse or failed), equal to n_valid times (1 minus Q) (FR-A-071), is at most 0.75 times that of the best non-Opus configuration on the same cases, and its all-repeats-agree share (FR-A-056) is no lower than that of that same best non-Opus configuration; read by the later Opus deep-panel study of Track B, not computed in this plan), the judge-call bound computed as 4 times the sum over cases of C(m_c, 2), and any acceptable-loss margin the owner stated in chat before this task), then run `eval freeze` to write `resolved/` and `freeze.json`. Run `uv run pytest tests/review/decide -v` (it must pass before the freeze), stage the study folder, run `eval leak-guard` on the staged diff (it exits 0 only with a non-empty staged diff and no private text), run `eval verify` (exit 0), then make a local commit of the study folder (hash-only `freeze.json`, no case text) before any scored call, and run `eval verify --require-committed` (exit 0).

Acceptance criteria:
- `.dev/decide-eval/studies/owner30-s1/freeze.json` holds only HMAC and sha256 values, counts and opaque ids `c01` to `c16`; `eval leak-guard` ran on a non-empty staged diff and exited 0; `eval verify --require-committed` exits 0; `git log -1 --format=%cI -- .dev/decide-eval/studies/owner30-s1/freeze.json` gives a time earlier than the first scored call of Task 17.
- `resolved/panel-small3.json` shows three distinct models none of class gpt or muse, `resolved/v0-t1b.json` names `claude-sonnet-5-5` (each when that arm remains), and `analysis-plan.md` contains every threshold named above, with `wide_margin_bad_ratio` holding `0.75` and `wide_margin_consistency` holding `"no lower"`.

## Task 16: Calibrate both judges (LR-2)

Depends on: Task 15

Run `eval calibrate --study owner30-s1`: 14 probe items times 2 orders times 2 judges (56 calls) on `gpt-6-luna` and `muse-ember-1.1`. Each judge in both orders must pass the three probe sets present (Task 4): at least 5 of 6 on the synthetic pairs including both `insufficient_evidence` examples after both-order folding, at least 4 of 6 correct and at most 1 of 6 `equal` on the subtle probes, and both equal controls called `equal`. On failure the study stops with `E-CALIBRATION-FAILED` and a new study id with fresh probes is needed (the rubric is never edited until it passes). Write `./artifacts/calibration-result.md` with pass counts per set and per judge, the sets present (the real-case set is absent) and no probe text.

Acceptance criteria:
- `./artifacts/calibration-result.md` shows each judge's counts per probe set against the three thresholds, states that no real-case set was present, and states pass or `E-CALIBRATION-FAILED`.
- On pass, `calibration.json` exists in the private study root and `eval run` no longer refuses to start; on fail the plan stops with one `DECISION NEEDED:` line.

## Phase 10: The baseline run and report

## Task 17: Run study 1, the Phase 2 baseline arm calls (LR-4)

Depends on: Task 16

Run `eval run --study owner30-s1` for the arms frozen in Task 15 over the surviving cases (16 when none was dropped) with 3 repeats: with all five arms and 16 cases, 624 arm calls (`v0-t1b` 48, `v0-t3` 48, `panel-wonsol` 192, `panel-small3` 192, `panel-small2` 144; per case and repeat 1, 1, 4, 4 and 3 calls), plus retries under FR-A-103, in the interleaved seeded order with `proxy_slots` 3. Check heartbeats of the supervisor at most every 4 minutes of blocking wait; the run is resumable at any point. Write `./artifacts/study1-run-status.md` with, per arm, the number of VALID, INVALID, failed and timed-out calls, the INVALID rate and whether any arm was stopped under the 10 percent rule, and the elapsed time against the Task 11 projection.

Acceptance criteria:
- `./artifacts/study1-run-status.md` lists every arm with call counts that sum to the planned calls (the formula above for the cases and arms that remain) plus retries, less the calls the stop rules prevented (chairs not run after a failed seat, the calls of an arm stopped under the 10 percent rule), stated per arm, and states every interrupted cell and how it was resolved.
- `eval verify --require-committed` exits 0 after the run and every `runs/<arm>/<case>/run-<i>/out/` folder holds exactly `request.json`, `result.json` and `models.jsonl`.

## Task 18: Judge, score and report study 1

Depends on: Task 5, Task 17

Run `eval judge --study owner30-s1` (judge calls bounded by 4 times the sum over cases of C(m_c, 2) as computed at freeze: 156 when the 16 cases hold 6 two-option, 9 three-option and 1 four-option case), `eval audit` (the 6-word search of every arm and judge prompt must find nothing), then `eval score` (written once) and `eval report`. Copy the committed outputs `scores/scores.json` (opaque case ids) and `report-public.md` into `.dev/decide-eval/studies/owner30-s1/`, stage them and run `eval leak-guard` on the staged diff before any commit. This is the Phase 2 deliverable; the per-case summaries `summary-<arm_id>.md` stay in the private root and are shown to the owner in chat only, never posted. Write `./artifacts/study1-outcome.md` with the pre-registered comparison outcomes (primary `panel-small3` against `v0-t1b`; secondary `panel-small2` against `v0-t1b`, `panel-small3` against `v0-t3`, `panel-small2` against `v0-t3`; `panel-wonsol` reported without an offload outcome), each with its interval and minimum split, using only the outcome words the plan allows, and a sentence stating that the study ran on 16 cases with the weekly cap waived.

Acceptance criteria:
- `.dev/decide-eval/studies/owner30-s1/scores/scores.json` and `report-public.md` exist, contain no case text, and `report-public.md` holds the n = 16 limits text of Task 5; `eval leak-guard` exits 0 on their staged diff; `eval audit` exits 0; a second `eval score` exits 1 `E-ALREADY-SCORED`.
- `./artifacts/study1-outcome.md` gives for every pre-registered comparison one of BETTER, WORSE, NOT SHOWN WORSE, LEANS WORSE, NO VERDICT or UNINFORMATIVE with k+, k-, the sign-test p, the Clopper-Pearson interval, the minimum split and the line "Not an equivalence result; offloading is the owner's call."; the word "equivalent" does not appear.

## Phase 11: Criteria coverage map

## Task 19: Write the issue criteria coverage map

Depends on: Task 18

Write `.dev/issues/917/criteria-coverage.md`: one row per issue criterion of the criteria block in `.dev/issues/917/criteria.md`, naming for each (a) what plan 1 and this plan build that the criterion relies on (the shared request, result and `decisions[]` formats of the contract; the strict row validation, the first-run version guard and exit codes; the served-model recording; the eval harness and its tests), (b) the part they do not build and the track or plan that does (the card and pack pipeline, the delivery states for cards, the authority labels and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages belong to plan 2 under Track B and the merge step), and (c) any contract note for the merge step (requirements section 18, eight notes). The file quotes no private text and states the Phase 2 baseline outcome in one sentence per the study 1 outcome file, including that the study ran on 16 cases.

Acceptance criteria:
- `.dev/issues/917/criteria-coverage.md` has one row for each of the seven criteria, each row with the three parts above, and the four card-pipeline criteria (cards that pass both gates, JSON cards with both renders and the delivery states, the seven authority labels with owner-origin evidence, and the staged evidence, classification, debate, verification, sensitivity and recording flow) each state "deferred to plan 2" with the owner of the deferred part.
- The file lists the eight contract notes of the requirements section 18 for the merge step and no row claims a criterion is complete when only its contract-facing part is built.
