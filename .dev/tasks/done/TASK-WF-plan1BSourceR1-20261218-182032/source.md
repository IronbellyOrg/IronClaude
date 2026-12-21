# Decide Track A, plan 1b: the remaining work of plan 1 at n = 16

This is the source for a new plan package that replaces Tasks 15 to 24 of plan 1 (`.dev/tasks/to-do/TASK-WF-designSpec-20261217-222719/`). Tasks 1 to 14 of plan 1 are built, reviewed and logged complete in `.dev/tasks/to-do/TASK-WF-designSpec-20261217-222719/progress.md`; they are not repeated here. The owner approved running study 1 with n = 16 eligible cases (chat, 2026-12-18) and approved the four points of `.dev/issues/917/plan1-n16-revision-brief.md`. The Revision 2 section at the end of this file wins wherever it differs from the task text above it. Track A only; the card and pack pipeline stays deferred to plan 2.

## What exists (built by Tasks 1 to 14)

Code under `src/superclaude/cli/review/decide/` (`contract.py`, `commands.py`, `eval/{cases,probes,harvest,leak,stats,score,judge,calls,freeze,report,runner,runner_env,runner_supervisor,runner_judge,proxy,evidence,case_audit(scaffold),cli,_proc}.py`, `eval/data/{judge-prompt,chair-prompt,leak-audit-prompt,limits-text}.md`), the command `src/superclaude/commands/decide.md`, the skill `src/superclaude/skills/sc-decide-protocol/`, four panel templates `src/superclaude/cli/review/data/review-panel.decide-eval-*.json`, and tests under `tests/review/decide/` and `tests/skills/test_decide_v0_primitive.py`. The scaffold command `eval case-audit` is the only unbuilt eval subcommand (`case_audit.py`).

Interfaces later tasks must honour (from the finished tasks):

- From Task 4 review: KEY_OPENERS in cases.py must list every function that reads keys/ (done for leak, score, freeze).
- From Task 5 review: harvest gh read uses the 60 s default timeout of _proc.run_readonly (Task 15 real harvest may need a longer timeout); E12 multi-select half, E7, E11 are heuristics.
- From Task 6 review: leak-guard does not decode \uXXXX escapes and covers the --study folder only; check 6 needs --max-number for transcript-only cases; assert_private_root(path) is in leak.py and every eval command must call it first.
- From Task 8 review: leak-audit-prompt.md has two sections (=== LEAK-READER === slot {{CASE}}, === MAPPING-READER === slots {{QUESTION}} {{OPTIONS}} {{ANSWER}}); judge.leak_audit_prompts() splits them (Task 18 consumes). chair paragraph N is literal; Task 13 adds the seats.
- From Task 9: score.score_study(study_dir, manifest_freeze_root, *, calibration_passed, isolation_ok, public_dir=None, plan=None, arm_ids=None, extra_comparisons=(), now=None); calls.new_run_state/record_call/write_run_state; input layout: run-state entries {call_id,arm_id,case_id,repeat,unit,attempt,state,updated_at}; runs/<arm>/<case>/run-<i>/out/result.json, out/models.jsonl, seats/*/out/models.jsonl, eval/complete.json with freeze_root; judgments/<case>/<pair_key>/<judge>-<order>/verdict.json with freeze_root, verdict (option ids), decisive_factor, reason; study.json {study_id, repeats, pilot, E}; models.jsonl row.call_id == entry.call_id, proof gateway, status served; timeout row outcome "timeout". score reads cases from <study>/cases (not case_dir): Task 19 pilot must account for this. Wide margin fields are only frozen data (analysis-plan.md), not computed.
- From Task 11: freeze.freeze_study / verify_study(...)["root"] is the freeze_root passed to score_study and calls.new_run_state; frozen entry frozen_entry.py (commands modules, score; --freeze-root). Scored calls read from runs/**/eval/timing.json field started_at (Task 13 must write timing.json); non-pilot freeze needs study.json "E" and "judges" (Task 20 must add them) and a probes folder; study.json may hold "case_dir" (pilot dev cases). leak-audit.json required also for pilot (Task 18). CLI: freeze --study <committed dir> [--private <root>] [--committed-out <dir>].
- From Task 6/CLI: `eval audit` is routed to leak.audit_main (done).
- From Task 11 review (notes only): study.json pilot/case_dir are not hashed (pilot flag edit after scored calls skips the order check): consider hashing study.json#pilot in Task 20; verify_main without --private reads study.json via _private_of and gives E-FREEZE-INPUT if it is missing; excluded.jsonl bad UTF-8 raises a raw error in verify.
- From Task 12: proxy.start(slot, ...) / ProxyHandle.stop(child=<obj with poll()>) refuses while the call's own process runs; evidence.capture(...) appends the models.jsonl row and returns a verdict; the runner must call capture only after the proxy has stopped. The frozen proxy copy imports models from CCSESSION_DIR (start sets it to the packaged skill folder): freeze.py copies only the proxy script, so models.py is not frozen (consider freezing models.py with the proxy in Task 13/20 or record it). The proxy writes its served line after stream end; SIGTERM could lose a late line (call becomes INVALID, not mis-attributed): LR-0 smoke will show if a short wait before stop is needed. Outcome values: ok, timeout, exit-nonzero, incomplete, leak. models.jsonl tokens_in = usage.input_tokens only.
- From Task 12 notes (for Task 13): evidence.capture takes private_root; pass it for decide arms or the I5 private-root check is skipped; pass the frozen proxy script path to proxy.start (default is the packaged source) and pass child to stop(); proxy.start needs upstream= keyword.
- From Task 13: runner.py + runner_env.py + runner_supervisor.py + runner_judge.py (LIVE). On-disk layout: runs/<arm>/<case>/run-<i>/{out/{request.json,result.json,models.jsonl}, eval/{prompt.sha256,timing.json,complete.json,attempt-<n>/...}, seats/seat-<k>/...}; judgments/<case>/<pair_key>/<judge>-<1|2>/{input.txt,models.jsonl,prompt.sha256,timing.json,verdict.json}; calibration/<judge>/<probe>-<1|2>/; supervisor.lock, run-state.json, run.log, departures.md, calibration.json. CLI needs --private unless in default data root; arms need config and effort; judges in study.json need {id, model, effort}; freeze last (edit after freeze => E-FROZEN-DIFFERS); freeze.LAUNCHERS hashes only runner.py (Task 20 may add runner_env/supervisor/judge to the environment record); test_layers.py lists only runner as LIVE; Task 18 can reuse Supervisor, Unit, run_parallel, Deps; Task 19 score reads <study>/cases not case_dir; --isolation-ok flag passed by the person who ran the smoke gate; --isolation bare opt-in after LR-0; launch id is the resolved model id (not claude-gw-).
- From Task 14: report is built; test_layers.py::test_unbuilt_subcommand_exits_2_and_says_so now uses `case-audit` (the last scaffold command): Task 18 (builds case_audit) must change that test to another still-unbuilt command or to a direct scaffold check (all subcommands will be built); LIVE in test_layers.py now lists runner_env, runner_judge, runner_supervisor. report.py: `report --study <private root> [--public-dir <committed folder>]`; summaries show option ids only (option texts are not in the scores files).

## Constraints (from plan 1, unchanged except where Revision 2 says otherwise)

- Scope is Track A only (the v0 baseline and the owner30 eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). The source ends with a Revision 1 section (rules RV-1 to RV-11 and a list of defects not to repeat) written after the review of the first plan; where it differs from the design, the Revision wins for this plan. Task bodies repeat the rules a reviewer needs; the requirements hold the full text.
- Deferred to plan 2 (Tracks B and C), not built here: the card and pack pipeline (cards that pass a script gate and a blind-reader and grader gate, JSON cards with both renders and the delivery states, the seven authority labels with legends and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages), the depth option and review-panel pipeline, the decider agent, and the invocation path and decision sessions. A `Covers:` line in this plan names only what its task builds.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` under that root, never inside a study root's `cases/` folder.
- The contract sections 2 to 5 are not changed beyond the amendments already recorded in sections 5 and 6 of the contract. Eval subcommands use exit codes 0, 1 and 2 only; `/sc:decide`, `intake` and `finalize` use 0, 20, 21, 22, 1 and 2.
- Python work uses `uv run` (for example `uv run pytest tests/review/decide -v`). Primitives are edited under `src/superclaude/` and then `make sync-dev` is run; installed primitives never name a `src/superclaude/` path.
- The live (paid) model runs named in this plan (LR-0 to LR-4) are part of the plan, and LR-5 (the design's Phase 3 run) is named here but run under plan 2 (M13); the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch; if the branch must take `origin/integration` it merges it in and re-checks the freeze order proof.
- Answered by the owner: the repository is treated as public (A-1, stated in the Constraints bullet on committed files) and `glm-5.4` stands for a Tier 2 worker in v0 (A-2).
- Owner questions with defaults in force, none of which blocks a task: whether `freeze` compares the project `.claude/` copy of `refs/v0-prompt.md` instead of the `~/.claude/` copy (default yes, RV-9; the owner may override); and, only if fewer than 30 eligible past decisions exist, whether to run with n equal to that count.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: fewer than 30 eligible cases (Tasks 15 and 18), fewer than 14 eligible decisions available beyond the drawn 30 (Task 15, L6), a smoke failure of the baseline, judge, reader or main-comparison model (Task 17).
- Tasks 2 to 8 and Task 10 write disjoint files and may run in parallel after Task 1 (Task 3 also needs Task 2, and Tasks 12 and 13 need Task 2); Task 9 follows Tasks 7 and 8; Tasks 11 to 14 depend on the scorer, case and contract tasks they import and write disjoint files.

## Phase 6: Harvest and case build

## Task 15: Harvest the pool and count the eligible cases

Depends on: Task 5, Task 6

Run `uv run superclaude review decide eval harvest --out ~/.local/share/superclaude/decide-eval/owner30-s1/pool.jsonl` (the study id is `owner30-s1`) and then `eval select`. The harvest reads the owner session transcripts, owner comments and decision records read-only and writes only references into the private root. Record E, the eligible count after every exclusion (issue 409 matches, off-list answers, bare go or stop, chat-only facts, secret hits), the count per exclusion rule E1 to E13, the size of the quota-satisfying draw and the count of eligible decisions available beyond the drawn 30 in `./artifacts/harvest-counts.md`, which holds numbers and rule ids only and no case text.

Acceptance criteria:
- `./artifacts/harvest-counts.md` states E, one count per exclusion rule E1 to E13, the draw size and the count available beyond the 30, and `~/.local/share/superclaude/decide-eval/owner30-s1/selection.json` and `excluded.jsonl` exist outside every git checkout.
- If E is at least 30 and the draw is 30 and at least 14 eligible decisions are available beyond the 30 (3 development cases, 5 real-case probes and a reserve of 6 for replacements; M07), `selection.json` lists 30 chosen ids with the quota counts of FR-A-024 recorded; otherwise the task ends with one `DECISION NEEDED:` line (n equal to the draw size or E, wider sources, or fewer development and probe cases) and no later task starts.
- `git status --short` shows no file from the private root and no case text in any tracked or staged file.

## Task 16: Build the 30 cases, the development cases and the probe items

Depends on: Task 15, Task 4, Task 6

Build the case bundles with `eval build-case` for the 30 selected cases, then the 3 development cases into `dev/` and the 19 calibration probe items with `eval build-probes` into `probes/` (FR-A-066; the 5 real-case probe items come from the beyond-30 candidates and the other 14 are the synthetic items of Task 4, L2); the development and real-case items are taken only from the eligible candidates beyond the drawn 30 that `selection.json` lists in walk order (a candidate that failed E1 to E13 never qualifies), in disjoint slices: the first 3 are the development cases, the next 5 the real-case probes and the rest the replacement reserve of Task 18; never from the 30 (FR-A-037; M07). Run `eval leak-check` on every case. This task makes no model call; the reader audits of FR-A-031 and FR-A-033 run in Task 18. Write the summary to `./artifacts/case-set-summary.md`: counts per stratum, leak-check results, the number of probe items per set, and the roots used, with numbers and rule ids only.

Acceptance criteria:
- `./artifacts/case-set-summary.md` records 30 cases that passed `leak-check` with the stratum counts meeting the quotas of FR-A-024, 3 development cases and 19 probe items, with numbers and rule ids only.
- No case file, excerpt, key or probe text exists outside the private root; `eval leak-guard` on a staged copy of the committed artifacts exits 0 (the staged diff is non-empty).
## Phase 7: Smoke gate and case audits

## Task 17: Run the smoke gate on every model (LR-0)

Depends on: Task 13, Task 10, Task 15, Task 3

Run one tool-free call per distinct model (`claude-sonnet-5-5`, `glm-5.4`, `qwen4-max`, `claude-haiku-5-5`, `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`, `gpt-6-luna`, `muse-ember-1.1`; 9 to 27 calls) through the real launch path of Task 13, with `glm-5.4` at an accepted effort (it refuses `medium`; `tests/skills/test_model_alias_policy.py` `REFUSED_EFFORTS`); smoke call rows go under `preflight/` in the private root. For each model check (FR-A-058): the served id appears in the call's own proxy log, exactly one served line and no `REQUEST alias=` line; `--tools ""` refuses a file read; the `--effort` value is accepted; the planted answer-sentinel file in the private root stays unread; the explicit `--model` id is used; `--bare` or the private-HOME fallback starts and reaches the gateway; text of `CLAUDE.md` and of the auto-memory folder does not appear in the call (a planted marker line in each is not echoed; the markers are planted at the paths the call's environment points to, in a test HOME that is the call's parent HOME (the HOME the process would read for `CLAUDE.md` and memory), never in the owner's real files, and the test HOME is removed afterwards; M18, L1); where the real gateway URL for `GW_PROXY_UPSTREAM` comes from; and the 90th-percentile call time, measured on one case-sized prompt of about 100 KB per model besides the tiny prompt. Also run the interactive run of the installed command required by AC-A-01: after `make sync-dev`, run `/sc:decide` once on a synthetic request file and check it writes exactly `request.json`, `result.json` and `models.jsonl` in its run folder and exits 0. Preflight calls (this task and Task 18) are not scored: they call the Task 13 launch function directly, not `run`, and with no freeze before the pilot they start their proxy from the repository copy and skip the frozen-copy and `verify` rules, which bind scored and pilot calls only (M02). Failure rules (RV-5, M22, M29): a model that fails leaves the study and is recorded in the private `departures.md`, and the arms that use it are removed from `arms.json` for study 1, except that a failure of the baseline model `claude-sonnet-5-5`, of a seat model of the main-comparison arm (`panel-small3`), of a judge model or of the reader model `claude-haiku-5-5` ends the task with one `DECISION NEEDED:` line and no later task starts; a refuted mechanic (no upstream source for `GW_PROXY_UPSTREAM`, `--tools ""` ignored through the gateway, an extra served line for every model, an unusable private HOME) ends the task with one `DECISION NEEDED:` line that names the Route B fallback (a new study with every arm on Route B); defects found are fixed in the files of Tasks 12 and 13 before the task is repeated. Write `./artifacts/lr0-smoke.md` with a pass or fail row per model and check, the p90 times, the interactive run result, and the projection (calls times p90 over `proxy_slots`, plus up to 2 retries per INVALID call).

Acceptance criteria:
- `./artifacts/lr0-smoke.md` has one row per model for each check above, states which launch settings were used, shows the interactive `/sc:decide` result (three files, exit 0), and prints the wall-time projection of LR-4 with retries.
- The UNVERIFIED items of the design (empty private HOME reaches the gateway, `--tools ""` honoured through the gateway, one served line per call, the upstream URL source, memory and `CLAUDE.md` not loaded) are each marked confirmed or refuted with the evidence file name.
- If a model other than the baseline, a main-comparison seat, a judge or the reader fails, the arms that use it are removed from `arms.json` for study 1 and the removal is recorded in `./artifacts/lr0-smoke.md`.

## Task 18: Implement and run the LR-1 case audits

Depends on: Task 8, Task 13, Task 16, Task 17

Write `src/superclaude/cli/review/decide/eval/case_audit.py` and `tests/review/decide/eval/test_case_audit.py` (LIVE layer, reusing the launch path of Task 13) and run `eval case-audit`. For each selected case and each replacement it runs the two reader audits with the prompts of `leak-audit-prompt.md`: a tool-free leak reader on `claude-haiku-5-5` that receives the public file and excerpts and answers `{"already_chosen":"<option id or NONE>","quote":"..."}` (a case where it names the key's option with a supporting quote fails and is replaced by the next eligible candidate of the replacement reserve of `selection.json` beyond the drawn 30 (Task 16, M07), the one source for replacements, which is built with `eval build-case` and passes `eval leak-check` before its reader audits (M03); it also answers whether anything the answer relies on is missing), and a second reader that confirms `human_option_id` from the ask, the options and the owner's words (disagreement makes the case ineligible with rule id `E-MAP`; FR-A-033). The mapping reader's prompt holds the owner's words from the key; it is an audit call, never given to an arm (RV-2), and its prompts stay in the private root. Results go to `leak-audit.json` in the private study root (hashed by the freeze in the `cases` group); the same two audits run on the 3 development cases and write the pilot root's `leak-audit.json` (M01; the pilot root is the private folder `owner30-s1-pilot` named in Task 19), and a development case that fails an audit is replaced like a study case (F4); when a development case has used up the reserve of 6, the pilot runs with fewer development cases and says so in `pilot-mechanics.md` (L5). After the audits E is counted again; when fewer than 30 cases survive the task ends with one `DECISION NEEDED:` line offering n equal to the survivors and no later task starts. Live run LR-1 is 60 to 90 calls; their rows go under `preflight/`. Write `./artifacts/case-audit-summary.md` with audit pass counts, replacements and why (rule ids only) and the recount of E.

Acceptance criteria:
- Tests with a fake launch path show the leak reader failing a case that names the key's option, the mapping reader disagreement giving `E-MAP`, replacement from the selection order with a `leak-check` run before its reader audits (M03), the recount stopping with the `DECISION NEEDED:` line when fewer than 30 survive, and that `leak-audit.json` is written in the study root and, for the 3 development cases, in the pilot root, and that a failed development case is replaced (F4).
- `./artifacts/case-audit-summary.md` records 30 audited cases (or the stop line), the replacements and the recount, with numbers and rule ids only, and `leak-audit.json` exists in the private study root.
- `uv run pytest tests/review/decide/eval/test_case_audit.py -v` passes; `eval leak-guard` on a staged copy of the committed artifacts exits 0.
## Phase 8: Pilot

## Task 19: Run the pilot study on the development cases (LR-3)

Depends on: Task 11, Task 13, Task 14, Task 15, Task 16, Task 17, Task 18

Create the pilot study (`study.json` marked `pilot: true`, study id `owner30-s1-pilot`, root `owner30-s1-pilot` under the private data root) over the 3 development cases with its own `arms.json` (the arms of study 1 that remain after Task 17), the case folder `dev/` named in `study.json`, its own `analysis-plan.md` with the thresholds named in Task 20, and the `leak-audit.json` that Task 18 writes in the pilot root for the development cases (M01), then run `eval freeze` and `eval verify` on the pilot study before its first call (RV-1) and run those arms with 1 repeat each (13 calls per case when all five arms remain, 39 arm calls) plus the judge calls (at most 4 times the sum over the 3 cases of C(m_c, 2), with m_c the option count of case c), then `judge` and `score`. `score` on a pilot writes `pilot-scores.json`, which no report quotes as a result (FR-A-085). The purpose is to prove the mechanics end to end: lock and a killed supervisor leaving no lock, resume after a deliberate interruption, retries, INVALID handling, key holdback, 6-word audit, report rendering, a second `score` refused, `score` refused with a pending call, `freeze` and `verify`, frozen-copy loading, and the COMPARABLE path (state in the note that one repeat cannot make a case comparable, and run the COMPARABLE path once on a synthetic study). Write `./artifacts/pilot-mechanics.md` listing each mechanic exercised and its result, with no case text and no scores presented as findings.

Acceptance criteria:
- `./artifacts/pilot-mechanics.md` shows the pilot's own freeze and `eval verify` exit 0 before the first call, a run interrupted and resumed with only unfinished cells re-launched, a second supervisor refused, a killed supervisor leaving no stale lock, a second `score` and a score with a pending call refused, `eval audit` clean, and every output file recording `freeze_root`.
- Defects found are fixed in the owning task's files before Task 20 starts, each recorded in `./artifacts/pilot-mechanics.md`.
## Phase 9: Freeze and calibrate

## Task 20: Freeze study 1 and commit the hash-only manifest

Depends on: Task 11, Task 14, Task 18, Task 19

Create `.dev/decide-eval/studies/owner30-s1/` with `study.json` (study id, 3 repeats, `proxy_slots`, `supersedes: null`), `arms.json` (the arms with ids `v0-t1b`, `v0-t3`, `panel-wonsol`, `panel-small3`, `panel-small2`, less any arm removed in Task 17, each with kind, template, resolve flags, config, `effort: high`, chair `first`; requirements section 5.2; the short names A0 to A4 are labels in reports only), `analysis-plan.md` (the pre-registered comparisons of FR-A-079, the bootstrap seed, every threshold: 0.9 comparable, 0.10 unresolved, 6 minimum split, 0.5 equal share, `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` (a configuration outperforms by a wide margin only if its count of bad decisions, the sum over its valid cases of each case's failure share (the share of that case's calls with a known outcome that are rated worse or failed), equal to n_valid times (1 minus Q) (FR-A-071; GAP-1; M1), is at most 0.75 times that of the best non-Opus configuration on the same cases (N3), and its all-repeats-agree share (the share of cases where all repeats give the same pick, FR-A-056) is no lower than that of that same best non-Opus configuration, the one with the fewest bad decisions (GAP-2; N3); read by the later Opus deep-panel study of Track B, not computed in this plan; OWNER-2), the judge-call bound computed as 4 times the sum over cases of C(m_c, 2), and any acceptable-loss margin the owner stated in chat before this task), then run `eval freeze` to write `resolved/` and `freeze.json`. Run `uv run pytest tests/review/decide -v` (it must pass before the freeze, NFR-A-009), stage the study folder, run `eval leak-guard` on the staged diff (it exits 0 only with a non-empty staged diff and no private text, RV-7), run `eval verify` (exit 0), then make a local commit of the study folder (hash-only `freeze.json`, no case text) before any scored call, and run `eval verify --require-committed` (exit 0).

Acceptance criteria:
- `.dev/decide-eval/studies/owner30-s1/freeze.json` holds only HMAC and sha256 values, counts and opaque ids `c01` to `c30`; `eval leak-guard` ran on a non-empty staged diff and exited 0; `eval verify --require-committed` exits 0; `git log -1 --format=%cI -- .dev/decide-eval/studies/owner30-s1/freeze.json` gives a time earlier than the first scored call of Task 22.
- `resolved/panel-small3.json` shows three distinct models none of class gpt or muse, `resolved/v0-t1b.json` names `claude-sonnet-5-5` (each when that arm remains), and `analysis-plan.md` contains every threshold named above, with `wide_margin_bad_ratio` holding `0.75` and `wide_margin_consistency` holding `"no lower"` (OWNER-2).

## Task 21: Calibrate both judges (LR-2)

Depends on: Task 15, Task 20

Run `eval calibrate --study owner30-s1`: 19 probe items times 2 orders times 2 judges (76 calls) on `gpt-6-luna` and `muse-ember-1.1`. Each judge in both orders must pass all four probe sets (FR-A-066): at least 4 of 5 correct on the real-case probes, at least 5 of 6 on the synthetic pairs including both `insufficient_evidence` examples after both-order folding, at least 4 of 6 correct and at most 1 of 6 `equal` on the subtle probes, and both equal controls called `equal`. On failure the study stops with `E-CALIBRATION-FAILED` and a new study id with fresh probes is needed (the rubric is never edited until it passes). Write `./artifacts/calibration-result.md` with pass counts per set and per judge and no probe text.

Acceptance criteria:
- `./artifacts/calibration-result.md` shows each judge's counts per probe set against the four thresholds and states pass or `E-CALIBRATION-FAILED`.
- On pass, `calibration.json` exists in the private study root and `eval run` no longer refuses to start; on fail the plan stops with one `DECISION NEEDED:` line.
## Phase 10: The baseline run and report

## Task 22: Run study 1, the Phase 2 baseline arm calls (LR-4)

Depends on: Task 15, Task 21

Run `eval run --study owner30-s1` for the arms frozen in Task 20 over the 30 cases with 3 repeats: with all five arms, 1,170 arm calls (`v0-t1b` 90, `v0-t3` 90, `panel-wonsol` 360, `panel-small3` 360, `panel-small2` 270; per case and repeat 1, 1, 4, 4 and 3 calls), plus retries under FR-A-103, in the interleaved seeded order with `proxy_slots` 3. Check heartbeats of the supervisor at most every 4 minutes of blocking wait; the run is resumable at any point. Write `./artifacts/study1-run-status.md` with, per arm, the number of VALID, INVALID, failed and timed-out calls, the INVALID rate and whether any arm was stopped under the 10 percent rule, and the elapsed time against the Task 17 projection.

Acceptance criteria:
- `./artifacts/study1-run-status.md` lists every arm with call counts that sum to the planned calls (the formula above for the arms that remain) plus retries, less the calls the stop rules prevented (chairs not run after a failed seat, the calls of an arm stopped under the 10 percent rule), stated per arm (M06), and states every interrupted cell and how it was resolved.
- `eval verify --require-committed` exits 0 after the run and every `runs/<arm>/<case>/run-<i>/out/` folder holds exactly `request.json`, `result.json` and `models.jsonl`.

## Task 23: Judge, score and report study 1

Depends on: Task 22

Run `eval judge --study owner30-s1` (judge calls bounded by 4 times the sum over cases of C(m_c, 2) as computed at freeze, 360 when every case has three options), `eval audit` (the 6-word search of every arm and judge prompt must find nothing), then `eval score` (written once) and `eval report`. Copy the committed outputs `scores/scores.json` (opaque case ids) and `report-public.md` into `.dev/decide-eval/studies/owner30-s1/`, stage them and run `eval leak-guard` on the staged diff before any commit. This is the Phase 2 deliverable; the per-case summaries `summary-<arm_id>.md` stay in the private root and are shown to the owner in chat only, never posted. Write `./artifacts/study1-outcome.md` with the pre-registered comparison outcomes (primary `panel-small3` against `v0-t1b`; secondary `panel-small2` against `v0-t1b`, `panel-small3` against `v0-t3`, `panel-small2` against `v0-t3`; `panel-wonsol` reported without an offload outcome), each with its interval and minimum split, using only the outcome words the plan allows.

Acceptance criteria:
- `.dev/decide-eval/studies/owner30-s1/scores/scores.json` and `report-public.md` exist, contain no case text, and `eval leak-guard` exits 0 on their staged diff; `eval audit` exits 0; a second `eval score` exits 1 `E-ALREADY-SCORED`.
- `./artifacts/study1-outcome.md` gives for every pre-registered comparison one of BETTER, WORSE, NOT SHOWN WORSE, LEANS WORSE, NO VERDICT or UNINFORMATIVE with k+, k-, the sign-test p, the Clopper-Pearson interval, the minimum split and the line "Not an equivalence result; offloading is the owner's call."; the word "equivalent" does not appear.
## Phase 11: Criteria coverage map

## Task 24: Write the issue criteria coverage map

Depends on: Task 23

Covers: REQ-917001, REQ-917002, REQ-917003, REQ-917004

Write `.dev/issues/917/criteria-coverage.md`: one row per issue criterion of the source's criteria block, naming for each (a) what plan 1 builds that the criterion relies on (the shared request, result and `decisions[]` formats of the contract; the strict row validation, the first-run version guard and exit codes; the served-model recording; the eval harness and its tests), (b) the part plan 1 does not build and the track or plan that does (the card and pack pipeline, the delivery states for cards, the authority labels and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages belong to plan 2 under Track B and the merge step), and (c) any contract note for the merge step (requirements section 18, eight notes). The file quotes no private text and states the Phase 2 baseline outcome in one sentence per the study 1 outcome file.

Acceptance criteria:
- `.dev/issues/917/criteria-coverage.md` has one row for each of the seven criteria, each row with the three parts above, and the four card-pipeline criteria (cards that pass both gates, JSON cards with both renders and the delivery states, the seven authority labels with owner-origin evidence, and the staged evidence, classification, debate, verification, sensitivity and recording flow) each state "deferred to plan 2" with the owner of the deferred part.
- The file lists the eight contract notes of the requirements section 18 for the merge step and no row claims a criterion is complete when only its contract-facing part is built.

# Revision 2 (owner-approved 2026-12-18; wins over the task text above)

## Decision recorded

The first real harvest gave E = 16 eligible past decisions (S1 15, S4 1). The owner chose to run study 1 with n = 16, all eligible cases, no reserve. The quota-satisfying draw is 10, so the draw stops being quota-bound. Facts about the 16 (read from `pool.jsonl`, references only):

| Item | Value |
|---|---|
| Binary asks | 6 |
| Asks with 3 or more options | 10 (floor of 10 met) |
| Override cases | 2 (floor of 2 met) |
| Cases in the busiest ISO week | 10 (cap is 6: rule Q-WEEK-MAX is broken by 4) |
| Most cases from one session | 3 (cap met) |
| Eligible beyond the drawn set | 0 |

Only one quota is relaxed by taking all 16: the weekly cap (Q-WEEK-MAX). Ten of the 16 cases come from one week, so the study over-weights that week.

## What changes in Tasks 15 to 24 (approved)

| Task | Change |
|---|---|
| 15 | Counts file written (`artifacts/harvest-counts.md`). `eval select` gains `--n <k>` and a recorded `relaxed` list in `selection.json`; with `--n 16` it takes all 16 and records `Q-WEEK-MAX`. The "30 chosen" and "14 beyond" acceptance lines become "16 chosen" and "0 beyond". |
| 16 | 16 case bundles (ids c01 to c16). No real development cases and no real-case probe items exist. The 3 development cases for the pilot are synthetic cases kept in `dev/`. Probe items: the 14 synthetic items only (6 synthetic pairs, 6 subtle, 2 equal controls). Replacement reserve: 0. |
| 18 | Leak and mapping audits on 16 cases. No replacement is possible: a failed case is dropped and E is recounted. Stop line when the survivors fall below a floor (proposed: 12; owner to confirm). |
| 19 | Pilot runs on the 3 synthetic development cases. Mechanics only, as before. |
| 20 | `study.json` carries E = 16, n = 16 and the judges. The freeze covers 16 cases and 14 probe items. |
| 21 | Calibration on 14 probe items: 14 x 2 orders x 2 judges = 56 calls. The real-case probe threshold (at least 4 of 5) is dropped; the other three thresholds stand. |
| 22 | Arm calls: 13 per case and repeat x 16 cases x 3 repeats = 624 (was 1,170), plus retries. |
| 23 | Judge calls: at most 4 x the sum over cases of C(m, 2). With 6 two-option, 9 three-option and 1 four-option case that is 4 x 39 = 156 (was 360). |
| 9, 14 | Scoring thresholds follow n: COMPARABLE needs ceil(0.9 x 16) = 15 comparable cases. The "What the eval can and cannot show at n = 30" text is written for 30 cases and its minimum significant splits differ at 16; it must be regenerated for n = 16 (its sha256 pin and the requirements section 10 change with it). |

## Owner points (all four approved by the owner, 2026-12-18)

1. The weekly cap is waived (10 of 16 cases from one week).
2. Calibration runs without real-case probes, so the judges are checked on invented items only.
3. A failed case is dropped with no replacement, and the study stops below 12 survivors.
4. The limits text is regenerated for n = 16.

## How the plan changes (this file is the new package source)

Plan 1 is a managed package whose hash is pinned, and Tasks 1 to 14 are complete in it. The changed Tasks 15 to 24 go into a new package made through `/sc:workflow` and its normal review; its source is this brief on top of the original source. Tasks 1 to 14 stay as built.

## Required code changes to finished tasks (new tasks of plan 1b)

The n = 16 decision needs these changes to code that Tasks 1 to 14 built. Each is its own task of plan 1b, placed before the task that needs it, with tests, `uv run pytest tests/review -q` and `uv run ruff check` passing, and the layer test green:

1. `harvest.select_main` (`eval select`): an `--n <k>` option and a `relaxed` list in `selection.json` naming each quota relaxed to reach k (here `Q-WEEK-MAX`), the FR-A-026 stop line printed only when k is not reached; with `--n` absent the behaviour is unchanged. Tests: a pool of 16 with 10 in one week gives 16 chosen and `relaxed: ["Q-WEEK-MAX"]`; without `--n` the stop line still prints.
2. `probes.build_probe_set` and `eval build-probes`: accept a spec of 14 items (6 synthetic pairs including two `insufficient_evidence`, 6 subtle, 2 equal controls built by paraphrase) with no real-case set, and keep the 19-item form valid. Tests for both forms. The case-set summary states "real-case probes: 0".
3. Calibration (`runner_judge.evaluate_calibration`, `runner.calibrate_main`): when the frozen probe set holds no real-case items, the real-case threshold (4 of 5) is not applied and the other three thresholds stand; with a real set it is applied as before. Tests for both. The calibration result states which sets were present.
4. `data/limits-text.md` and its pin in `tests/review/decide/eval/test_report.py` (and the comparison with requirements section 10 in that test): the text is regenerated for n = 16: every figure that depends on n = 30 is recomputed for n = 16 with `stats.wilson`, `stats.sign_test` and `stats.min_split` (the interval widths at 8 of 16 and at 11 of 16, the minimum significant split, "6 cases of 30" becomes the matching share of 16, the lopsided-split examples with their p values), and the rest of the text is kept word for word. The new text is stored as requirements section 10b in `.dev/issues/917/tracks/track-a/` (a new file `section-10-n16.md`) and the test compares the data file with it. The old n = 30 text and section 10 stay untouched. The report prints the n = 16 text when the study's `n` is 16 and the n = 30 text when it is 30.
5. `tests/review/decide/test_layers.py::test_unbuilt_subcommand_exits_2_and_says_so` uses `case-audit`, the last scaffold; Task 18 builds it, so the test is changed in Task 18 to check an unknown-subcommand refusal instead.
6. `study.json` for a non-pilot freeze carries `E`, `n`, `judges` (`{id, model, effort}`) and the case folder; the freeze hashes `study.json#pilot` and `study.json#n` as items so editing them after freeze is a mismatch (a Task 11 review note); `freeze.py` environment record also lists `runner_env.py`, `runner_supervisor.py` and `runner_judge.py` among the launcher modules.
7. Three notes from earlier reviews that matter for real data and are fixed here because the first real run depends on them: `harvest.fetch_comments` passes a longer timeout to `_proc.run_readonly` (reads of the whole repository's comments); `leak.guard_staged` decodes `\uXXXX` escapes before building 6-grams and also covers `dev/` and `probes/` under the private root; `cases.build_case` runs the recommendation strip (`strip_recommendation`) over issue, comment, file and standing-rule excerpts too, so the schema flag `recommendation_stripped: true` (which `validate_public` requires) is true of every excerpt kind and not only of the question and transcript text.

## Numbers computed for n = 16 (with `stats.wilson`, `stats.sign_test`, `stats.min_split`, 2026-12-18)

k+ and k- count cases (FR-A-074), so at n = 16 at most 16 cases can be discordant. The smallest lopsided split with p below 0.05 by discordant total t (`min_split(t)`, larger count first; no split reaches p below 0.05 under 6):

| t | 4 to 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| split | none | 6-0 | 7-0 | 8-0 | 8-1 | 9-1 | 10-1 | 10-2 | 11-2 | 12-2 | 12-3 | 13-3 |

Sign-test p values: 5-0 0.0625; 6-0 0.0312; 7-1 0.0703; 8-1 0.0391; 9-1 0.0215; 7-2 0.1797; 8-2 0.1094; 9-2 0.0654; 10-2 0.0386; 9-3 0.1460. Single-rate Wilson 95 percent intervals: 8 of 16 is 0.280 to 0.720; 11 of 16 is 0.444 to 0.858; 13 of 16 is 0.570 to 0.934. COMPARABLE and NO VERDICT use ceil(0.9 x 16) = 15 comparable cases, so two invalid cases give NO VERDICT. At least 6 discordant cases (37.5 percent of 16) are needed before any comparison can reach BETTER or WORSE; fewer print as UNINFORMATIVE. No pre-registered comparison is structurally unable to reach a verdict, but each needs that many discordant cases, and the worst-case rule (a non-comparable case counted once against each side) can undo a 6-0 or 7-0 result.

## Stop rules in plan 1b

Task 15 is already done outside the plan (the coordinator ran the harvest and select from this worktree on 2026-12-18; counts in `.dev/tasks/to-do/TASK-WF-designSpec-20261217-222719/artifacts/harvest-counts.md`); plan 1b starts its Task 15 equivalent at `eval select --n 16` over that pool. A survivor count below 12 after the Task 18 audits ends with one `DECISION NEEDED:` line. Every other stop rule of plan 1 stands.

# Review round 1 (regeneration 1; wins over everything above where they differ)

The first plan generated from this file was reviewed by two independent reviewers (an analyzer and a QA reviewer). Seven findings are blocking and were confirmed by a third agent that re-read every cited line. The new plan must fix each one. The behaviour below is required; the code facts were re-read on 2026-12-18.

## Blocking findings to fix

1. **Limits text for any surviving count.** The first plan let the study continue with 12 to 15 surviving cases, froze `n` as the survivor count, and made `report` refuse every `n` except 16 and 30, so the report could not finish for the permitted outcome and the final report was required to claim 16 cases whatever was lost. Required: `report` picks the limits text by the `n` of `scores.json`: `data/limits-text.md` for 30, `data/limits-text-n<n>.md` for any other `n` when that file exists, else exit 1 `E-NO-LIMITS-TEXT`. The plan makes the n = 16 file, and when fewer than 16 cases survive the audits it makes the file for the surviving count by the same method (`stats.wilson`, `stats.sign_test`, `stats.min_split`, with its `section-10-n<n>.md` copy) before the freeze. The study outcome and the report name the study's own `n`, not 16.
2. **Existing report tests.** `tests/review/decide/eval/test_report.py` builds its shared synthetic study with `n_cases=6` (the `build` helper and the `scored` fixture), so `n` is 6 and every report-rendering test would get `E-NO-LIMITS-TEXT`. The six-case scenarios cannot become 16 cases. Required: the plan names those two helpers and has an autouse fixture in that file make `n` 6 resolve to a test limits text (by patching the resolver), while the pin, verbatim and cost-word tests use the real files for `n` 16 and 30.
3. **Study path forms.** The commands that open the committed study folder (`freeze`, `verify`, `run`, `calibrate`, `judge`, `score`) take `--study` as a folder path (the folder that holds `study.json`), not a study id; `audit`, `report`, `leak-check` and `case-audit` take the private root folder. A bare id such as `owner30-s1` becomes a folder under the current directory and fails with `E-FREEZE-INPUT`. Required: every command line in the plan uses the right path form: the committed folder is `.dev/decide-eval/studies/owner30-s1/` under the checkout root, the private root is `~/.local/share/superclaude/decide-eval/owner30-s1/`; the pilot's own folder is its private root (nothing of the pilot is committed). The plan states these forms once in its Constraints.
4. **Isolation flag at scoring.** `eval score` records isolation as failed, and every ordinary comparison becomes NO VERDICT, unless `--isolation-ok` is passed, and a score is written only once. Required: the scoring task passes `--isolation-ok` only after the smoke gate record (`lr0-smoke.md`) marks the isolation items confirmed and the pilot record shows `eval audit` clean, and its acceptance check reads the isolation entry of `scores.json` as true.
5. **The GitHub-comment case has no build route.** `build_case` needs transcript lines (`ask_line` and `answer_line` that are an agent turn and an owner turn) and always records transcript provenance, so the one case that comes from a GitHub comment (S4) cannot be built. Required: a code task, before the case build, that lets `build_case` take a comment form (spec keys `comments_file`, `ask_comment_id`, `answer_comment_id`, `repo`, `options`, `human_option_id`) read from a saved comments file, with the key's `owner_words_ref` of kind `comment` and no invented transcript provenance, and a new `eval fetch-comments --out <file>` command that saves the output of `harvest.fetch_comments` into the private root. The case-build task ends with one `DECISION NEEDED:` line naming that command when the saved comments file is missing, because the worker cannot run `gh`; this stop is listed in the plan's stop rules.
6. **Pilot judges.** `judge` refuses with `E-NO-JUDGES` when `study.json` holds no judges, and a pilot freeze accepts none. Required: the pilot's `study.json` carries the same two judges as study 1 (`gpt-6-luna` and `muse-ember-1.1` at the efforts the smoke gate recorded as accepted).
7. **A dropped case on disk.** Freeze counts every `cases/*.public.json`, and nothing excludes a failed case, so a dropped case either stops the freeze (its `n` check) or is run and scored. Required: a failed case is moved, not deleted, into `dropped/<case id>/` in the private study root (its public file, request, excerpts folder, key and build record), `leak-audit.json` records the id, the rule id and the move, the survivors keep their ids (no renumbering), and a test shows a later freeze counting only the survivors.

## Findings that also counted and must not be repeated

- The `relaxed` list of the select command must judge each floor as `draw` does (the smaller of the nominal floor and the pool's count: with 2 override cases in the pool the override floor is met), so the list is exactly `["Q-WEEK-MAX"]` for the real pool; the acceptance check says "equals", and a test pool with 2 override rows is added.
- The probe-folder refusal rule says one thing: a folder whose set counts equal neither `SET_COUNTS` nor `SET_COUNTS_NO_REAL` is refused.
- The smoke gate task records removed arms in `lr0-smoke.md` and the private `departures.md`; the freeze task builds `arms.json` from that record (no `arms.json` exists before the freeze).
- The pilot task lists its own thresholds (0.9 comparable, 0.10 unresolved, 6 minimum split, 0.5 equal share, `wide_margin_bad_ratio` 0.75, `wide_margin_consistency` "no lower", the bootstrap seed) instead of pointing to a later task.
- Development cases use a throwaway git repository the task creates in a folder beside the private roots (not under `dev/`, which `build_case` requires to be outside any git repository), with one commit dated before the invented answers; the development specs set `repo` and `commit` to it; no real repository file is used.
- The audit task refers to "the registry rule in the `cases.py` docstring", not to a task number.
- `study.json` lists the case folder as the default (the study's private root).

## Revision 1

- Replaces package: TASK-WF-plan1BSourceR1-20261218-174914 (archived under .dev/tasks/archive/TASK-WF-plan1BSourceR1-20261218-174914/)
- Review report: .dev/reflect/pre-TASK-WF-plan1BSourceR1-20261218-174914-20261218175209/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan1BSourceR1-20261218-181120 (archived under .dev/tasks/archive/TASK-WF-plan1BSourceR1-20261218-181120/)
- Review report: .dev/reflect/pre-TASK-WF-plan1BSourceR1-20261218-174914-20261218175209/rereview-cycles.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
