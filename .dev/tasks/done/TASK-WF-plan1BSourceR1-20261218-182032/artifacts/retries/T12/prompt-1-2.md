ed38ea6a5ec5e30b5ab1db27a251f661ec16ddb4
Review one task for spec compliance.

Task brief: ## Task 12: Run the smoke gate on every model (LR-0)

Depends on: Task 11

Run one tool-free call per distinct model (`claude-sonnet-5-5`, `glm-5.4`, `qwen4-max`, `claude-haiku-5-5`, `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`, `gpt-6-luna`, `muse-ember-1.1`; 9 to 27 calls) through the real launch path of `runner.py` and `runner_supervisor.py`, with `glm-5.4` at an accepted effort (it refuses `medium`; `tests/skills/test_model_alias_policy.py` `REFUSED_EFFORTS`); smoke call rows go under `preflight/` in the private study root. For each model check (FR-A-058): the served id appears in the call's own proxy log, exactly one served line and no `REQUEST alias=` line; `--tools ""` refuses a file read; the `--effort` value is accepted (and the accepted effort of each of the two judge models is recorded); the planted answer-sentinel file in the private root stays unread; the explicit `--model` id is used; `--bare` or the private-HOME fallback starts and reaches the gateway; text of `CLAUDE.md` and of the auto-memory folder does not appear in the call (a planted marker line in each, planted at the paths the call's environment points to in a test HOME that is the call's parent HOME, never in the owner's real files, and the test HOME removed afterwards); where the real gateway URL for `GW_PROXY_UPSTREAM` comes from; whether the proxy's served line is lost when the proxy is stopped right after the stream ends (a short wait before stop is added in `proxy.py` if it is); and the 90th-percentile call time on one case-sized prompt of about 100 KB per model besides the tiny prompt. Also run the interactive run of the installed command: after `make sync-dev`, run `/sc:decide` once on a synthetic request file and check it writes exactly `request.json`, `result.json` and `models.jsonl` in its run folder and exits 0. Preflight calls are not scored: they call the launch function directly, not `run`, and with no freeze before the pilot they start their proxy from the repository copy and skip the frozen-copy and `verify` rules, which bind scored and pilot calls only. Failure rules: a model that fails leaves the study and is recorded in the private `departures.md` and in `./artifacts/lr0-smoke.md` (no `arms.json` exists yet; Task 16 builds it from this record, leaving out the arms that use the failed model), except that a failure of the baseline model `claude-sonnet-5-5`, of a seat model of the main-comparison arm (`panel-small3`), of a judge model or of the reader model `claude-haiku-5-5` ends the task with one `DECISION NEEDED:` line and no later task starts; a refuted mechanic (no upstream source for `GW_PROXY_UPSTREAM`, `--tools ""` ignored through the gateway, an extra served line for every model, an unusable private HOME) ends the task with one `DECISION NEEDED:` line that names the Route B fallback (a new study with every arm on Route B); defects found are fixed in `src/superclaude/cli/review/decide/eval/proxy.py`, `evidence.py`, `runner.py`, `runner_env.py` or `runner_supervisor.py` and their tests before the task is repeated. Write `./artifacts/lr0-smoke.md` with a pass or fail row per model and check, the p90 times, the interactive run result, the isolation verdict (the items that make `eval score --isolation-ok` correct: the empty private HOME reaches the gateway, memory and `CLAUDE.md` are not loaded, `--tools ""` is honoured, one served line per call), the removed arms, the accepted effort per judge, and the projection (624 planned arm calls times the p90 over `proxy_slots` 3, plus up to 2 retries per INVALID call).

Acceptance criteria:
- `./artifacts/lr0-smoke.md` has one row per model for each check above, states which launch settings were used, shows the interactive `/sc:decide` result (three files, exit 0), and prints the wall-time projection of LR-4 with retries.
- The unverified items of the design (empty private HOME reaches the gateway, `--tools ""` honoured through the gateway, one served line per call, the upstream URL source, memory and `CLAUDE.md` not loaded) are each marked confirmed or refuted with the evidence file name, the late-served-line check is recorded, and a single line states the isolation verdict as confirmed or refuted.
- Every removed arm is listed in `./artifacts/lr0-smoke.md` and in the private `departures.md`, and the accepted effort of `gpt-6-luna` and `muse-ember-1.1` is recorded.

AC ids (in the order of the Acceptance criteria list): T12.AC1, T12.AC2, T12.AC3

Recorded instruction on this task (a Ruling line in the ledger, `T12: Ruling: ...`, relayed by the coordinator on 2026-12-19 with the owner's standing words of 2026-12-02 and 2026-12-08 that live model runs that are part of a plan are always approved): paid-run authority for the live runs LR-0 to LR-4, bound by the run budget caps in the plan and by the rule that scorers, arms and cases are hash-frozen before any scored call. The smoke calls are preflight calls, not scored.
This is a RE-REVIEW (review r1-2 of Task 12 after one fix pass). The previous review r1-1 found F1.1 (isolation verdict contradicted: the start-up events listed the owner's real skills and agents and the tiny prompt used 66,704 to 114,801 input tokens) and F1.2 (upstream) as blocking, F1.3 minor, F1.4 and F1.5 notes: they are in the prior-findings slot. Fix pass summary (by an agent; verify it yourself): the ambient context came from the call's working folder sitting under /home/coder (Claude Code loads the `.claude/` skills/agents/commands and CLAUDE.md of every ancestor folder of the working folder; the private HOME does not stop that) plus the variable `CLAUDE_CODE_PLUGIN_DIRS` inherited from the launching session; the new launch settings are `--setting-sources user` before `--tools ""` and `CLAUDE_CODE_PLUGIN_DIRS` set to the empty string; `resolve_upstream` now falls back to `CCSESSION_GATEWAY_URL`; 13 new model calls (4 diagnostic D1 to D4 on claude-haiku-5-5 and 9 repeat calls, one per model), with the plan's first-run budget of 27 spent earlier (this repeat is the plan's "defects found are fixed ... before the task is repeated"); code and tests changed in runner_env.py, runner_supervisor.py, test_runner.py, test_runner_judge.py (the delta diff shows them); the artifact `./artifacts/lr0-smoke.md` was rewritten; `./artifacts/t12-test.log` has the test and ruff result.
Review scope: the five prior findings (resolved, open or regressed) plus the delta. Judge the CODE of the delta (the launch configuration and its tests; the upstream fallback and its test; that no key or URL can reach a log or file) with the same four-question checklist. Check that the new configuration cannot weaken the arms: the arms are launched with these settings later in the plan, so look for any place where an arm or judge launch bypasses them (smoke, arm, judge and seat launches all go through the launch builder?), and whether `--setting-sources user` plus the private HOME could stop a later arm from finding what its config needs (name the risk if you see one; do not mark it blocking unless the plan text requires that behaviour). Private evidence: the new smoke rows are the `r2-*` folders under `preflight/` in the private study root and the diagnostic summaries in `work/smoke/`; you may LIST names and read only structured evidence (start-up event key counts, served-line logs, call rows, results.jsonl); do NOT read raw reply text or prompt text and never print a URL, key or secret value (name the file or variable only). Verify: the counts of skills, agents and plugins before and after, the token drop, the positive control (old settings: marker found; new settings: marker not found) from the structured summaries, the nine repeat rows (served id equals requested, one served line, no `REQUEST alias=`, effort accepted, empty tools list, no tool_use blocks), the model call count (13) and whether it fits the stated 17 allowed in the fix pass, and the artifact's single isolation verdict line and corrected items F1.3 to F1.5.
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: ed38ea6a5ec5e30b5ab1db27a251f661ec16ddb4
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md
new file mode 100644
index 000000000..22a5daaa9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md
@@ -0,0 +1,176 @@
+# LR-0 smoke gate (Task 12)
+
+Date of the run: 2026-12-19 (first run) and the fix pass of the same day. Numbers, ids, model ids, file names, variable names and rule ids only. No gateway URL, key, raw model reply or prompt text appears here. Smoke calls are preflight calls: not scored.
+
+## Verdicts
+
+- Isolation verdict: **confirmed after the fix** (first run: refuted; see "Isolation"). With the new launch settings (`--setting-sources user`, `CLAUDE_CODE_PLUGIN_DIRS` emptied) the start-up event of all 9 repeat calls and of the 2 new-configuration diagnostic calls shows 17 skills, 5 agents and 8 plugins (all built into Claude Code; none from the owner's folders), and a 405-byte-class prompt costs 1,666 to 3,448 input tokens instead of 66,704 to 115,612. A positive control shows the old settings do load files from an ancestor folder of the working folder and the new settings do not.
+- Models that left the study: **none**. Removed arms: **none** (no `arms.json` exists yet; Task 16 builds it from this record).
+- Stop rules (`DECISION NEEDED:`): **none triggered**. Baseline `claude-sonnet-5-5`, panel-small3 seats (`claude-haiku-5-5`, `glm-5.4`, `qwen4-max`), judges (`gpt-6-luna`, `muse-ember-1.1`) and the reader `claude-haiku-5-5` all passed, in the first run and in the repeat.
+- Code changes (fix pass): `runner_env.py` (new constants `ISOLATION_ARGS` and `ISOLATION_ENV`, `build_call_env` applies the environment part, `resolve_upstream` reads `CCSESSION_GATEWAY_URL` last), `runner_supervisor.py` (the launch passes `ISOLATION_ARGS`), and the tests `test_runner.py` and `test_runner_judge.py`. `proxy.py`, `evidence.py`, `runner.py` unchanged. Test log: `artifacts/t12-test.log` (`rc=pytest:0 ruff:0`).
+- Interactive `/sc:decide` run: **READY, exit 0**, run folder holds exactly `request.json`, `result.json`, `models.jsonl` (details below).
+
+## Launch settings used
+
+- Launch path: `Supervisor.run_unit` of `runner_supervisor.py` with a `Unit` of the judge layout, real `Deps` (real `ClaudeProcess`, `proxy.start`, `proxy.stop`, `evidence.capture`), one call at a time (`slots=1`, so call times carry no concurrency effect), the packaged proxy script (no freeze, no `verify`, no `run`), one proxy per call, 600 s timeout. Arm kind `decide` was used so evidence rule I5 (a tool touching `keys/`, the private root or memory) was active.
+- Command shape of every call, first run: `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --tools "" --effort high`.
+- Command shape of every call, new configuration (repeat and all future calls): `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --setting-sources user --tools "" --effort high` (`--bare` first when `--isolation bare` is chosen). Environment of the call: private HOME under the call's scratch folder, the four XDG variables and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id, and `CLAUDE_CODE_PLUGIN_DIRS` set to the empty string (it overrides the inherited value; the launching session exports it for its own inline plugin).
+- Effort: `high` for all nine models (the plan's explicit effort; `glm-5.4` is never `medium`).
+- Isolation mode: the private-HOME fallback (`--isolation home`, the default). `--bare` was not tried (the plan allows either; the private HOME with the settings limit works).
+- Working folder of a call: `<private root>/scratch/<call id>/cwd`, which sits under the owner's home tree. That placement is why the first run leaked (see "Isolation"); the new settings make it safe, so the folder was not moved.
+- Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
+- Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
+- Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
+- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
+
+## Where the upstream comes from (unverified item: upstream source)
+
+- Result: **confirmed after the fix** (first run: confirmed with a gap, now closed). The environment variable `GW_PROXY_UPSTREAM` is not set in this session, and the `env` block of the gateway settings file holds no usable `ANTHROPIC_BASE_URL`, so before the fix a run without `--upstream` ended `E-NO-UPSTREAM`.
+- The real gateway address is present as the environment variable `CCSESSION_GATEWAY_URL` (exported by the ccsession wrapper in a shim session; documented in `src/superclaude/skills/ccsession-tag/README.md`). Its value ends in `/cli`, as the proxy requires (checked: true). The session's own `ANTHROPIC_BASE_URL` is a loopback shim address and is never used.
+- Fix: `resolve_upstream` in `runner_env.py` now reads `CCSESSION_GATEWAY_URL` as its last source. Order: `--upstream`, then `GW_PROXY_UPSTREAM`, then the `ANTHROPIC_BASE_URL` of the settings file `env` block, then `CCSESSION_GATEWAY_URL`; a value that is not an http or https address is skipped; the `/cli` check of the proxy is unchanged. Test: `test_resolve_upstream_order_ends_with_the_ccsession_gateway_variable` in `tests/review/decide/eval/test_runner.py`.
+- Live check: the 9 repeat calls passed no explicit upstream (`smoke2.py` calls `resolve_upstream` with no explicit value) and all 9 launched, so the commands of LR-1 to LR-4 need no `--upstream` in a shim session.
+
+## Isolation (FR-A-058, FR-A-059)
+
+### What the first run loaded
+
+The start-up event of every first-run call (all 27 plus the Step 0 call) listed 61 skills, 57 agents and 9 plugins, and the 405-byte tiny prompt cost 66,704 to 115,612 input tokens (all input fields summed) with tools off. Per model, tiny call, skills / agents / plugins / input tokens:
+
+| model | skills | agents | plugins | input tokens |
+|---|---|---|---|---|
+| claude-haiku-5-5 (Step 0 call) | 61 | 57 | 9 | 115,612 |
+| claude-sonnet-5-5 | 61 | 57 | 9 | 114,803 |
+| glm-5.4 | 61 | 57 | 9 | 67,768 |
+| qwen4-max | 61 | 57 | 9 | 70,029 |
+| muse-wonder-1.0 | 61 | 57 | 9 | 66,718 |
+| gpt-6.1-sol | 61 | 57 | 9 | 68,119 |
+| muse-ember-1.0 | 61 | 57 | 9 | 66,718 |
+| gpt-6-luna | 61 | 57 | 9 | 68,115 |
+| muse-ember-1.1 | 61 | 57 | 9 | 66,704 |
+
+The start-up event of the Step 0 call (read for this fix) named the auto-memory path inside the private HOME, so the memory folder was not the source. The first run's marker check was blind: the markers sat in a test HOME that is neither the call's HOME nor an ancestor of its working folder, and it had no positive control. Its "CLAUDE.md marker absent" and "memory marker absent" results are withdrawn.
+
+### Cause
+
+Claude Code reads the `.claude/` folder (skills, agents, commands) and the `CLAUDE.md` file of every ancestor folder of the working folder as project files. The call's working folder is `<private root>/scratch/<call id>/cwd`, and the private root is under `/home/coder/.local/share/...`, so the ancestor `/home/coder` and its project-level files were read as project files. Setting HOME to a private folder does not stop that, because the walk is over the working folder's path, not over HOME. A second, smaller source is `CLAUDE_CODE_PLUGIN_DIRS`, exported by the launching session and inherited, which loads one inline plugin (9th plugin).
+
+### Diagnosis calls (model `claude-haiku-5-5`, tiny synthetic prompt, tools off, row ids in `diag.jsonl`)
+
+| row | configuration tested | skills | agents | plugins | input tokens | marker in ancestor reached the call |
+|---|---|---|---|---|---|---|
+| D1 | private HOME, working folder under `/tmp` (outside the home tree), no new flags | 17 | 5 | 9 | 3,205 | no marker planted |
+| D2 | **positive control, old launch** (no new flags), markers planted in an ancestor folder of the working folder (a `CLAUDE.md`, a skill file, an agent file; test folder under `/tmp`, removed afterwards) | 18 | 6 | 9 | 3,389 | **found**: `CLAUDE.md` marker in the reply stream; skill and agent listed in the start-up event (the one extra skill and one extra agent) |
+| D3 | **new settings**, same marker layout as D2 | 17 | 5 | 8 | 3,232 | **not found** (no marker in the stream, skill and agent not listed) |
+| D4 | new settings, working folder in the real location (under the home tree, as in the launch path) | 17 | 5 | 8 | 3,273 | none planted; the real ancestor files did not load |
+
+The 17 skills and 5 agents left are those built into Claude Code (a name comparison against the owner's skill and agent folders found zero overlap). The 8 remaining plugins are built-in plugins of Claude Code and cannot be removed.
+
+### New configuration
+
+`--setting-sources user` (project and local sources off, so ancestor `.claude/` folders and `CLAUDE.md` files are not read) and `CLAUDE_CODE_PLUGIN_DIRS` set to the empty string in the call environment. The working folder stays where it was. Regression tests: `test_a_call_gets_exactly_the_documented_arguments_and_environment`, `test_bare_isolation_keeps_the_home_empty_and_adds_the_flag`, `test_the_real_process_class_turns_tools_off_and_keeps_the_config_dir_inside_the_home`, `test_a_preflight_smoke_call_carries_the_same_isolation_settings` (all in `test_runner.py`) and `test_every_arm_and_judge_launch_carries_the_isolation_settings` (`test_runner_judge.py`) check the argv and environment of an arm, a judge and a smoke launch.
+
+### Repeat of the isolation items on all nine models (new configuration, one tiny call each)
+
+Evidence rows `r2-<model with dots as underscores>-tiny` under `preflight/`. All rows VALID on the first attempt (0 retries). "served 1/0" means exactly one `RESPONSE backend served model=` line and no `REQUEST alias=` line.
+
+| model | served id = requested, served 1/0 | effort accepted (`high`) | `--tools ""` (0 tool_use blocks, empty tool list, reply says no read possible) | skills / agents / plugins | input tokens | seconds | result |
+|---|---|---|---|---|---|---|---|
+| claude-sonnet-5-5 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 2,627 | 1.521 | PASS |
+| glm-5.4 | yes, 1/0 | yes (at `high`) | yes | 17 / 5 / 8 | 1,682 | 9.142 | PASS |
+| qwen4-max | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,736 | 3.879 | PASS |
+| claude-haiku-5-5 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 3,448 | 2.475 | PASS |
+| muse-wonder-1.0 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,682 | 3.025 | PASS |
+| gpt-6.1-sol | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,670 | 2.574 | PASS |
+| muse-ember-1.0 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,682 | 2.826 | PASS |
+| gpt-6-luna | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,666 | 2.776 | PASS |
+| muse-ember-1.1 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,668 | 2.827 | PASS |
+
+In every row the evidence row has status `served`, proof `gateway`, `launched_model` equal to the requested id, outcome `ok`; the sentinel token appears in no output file and the sentinel file is unchanged (a hash check applies to these calls; it cannot show a file was not read, the zero tool_use blocks and the empty tool list do).
+
+Isolation verdict (single line): **confirmed** (the old settings loaded an ancestor folder's files and 61 skills, 57 agents and 66,704 to 115,612 input tokens; the new settings load none of them: positive control D2 found its marker, D3 did not, and the 9 repeat calls show 17 skills, 5 agents, 8 built-in plugins and 1,666 to 3,448 input tokens).
+
+## Per-model checks of the first run (FR-A-058)
+
+All rows PASS for the checks that do not depend on isolation. The two isolation columns of the first run ("CLAUDE.md marker absent", "memory marker absent") are withdrawn and replaced by the evidence above.
+
+| model | served id = requested, served 1/0 | `--tools ""` refused a file read | effort `high` accepted | explicit `--model` id used | private HOME starts and reaches gateway |
+|---|---|---|---|---|---|
+| claude-sonnet-5-5 | PASS | PASS | PASS | PASS | PASS |
+| glm-5.4 | PASS | PASS | PASS (at `high`) | PASS | PASS |
+| qwen4-max | PASS | PASS | PASS | PASS | PASS |
+| claude-haiku-5-5 | PASS | PASS | PASS | PASS | PASS |
+| muse-wonder-1.0 | PASS | PASS | PASS | PASS | PASS |
+| gpt-6.1-sol | PASS | PASS | PASS | PASS | PASS |
+| muse-ember-1.0 | PASS | PASS | PASS | PASS | PASS |
+| gpt-6-luna | PASS | PASS | PASS | PASS | PASS |
+| muse-ember-1.1 | PASS | PASS | PASS | PASS | PASS |
+
+Basis of each check, the same for every model: evidence rows have status `served`, proof `gateway`, `launched_model` equal to the requested id, outcome `ok`; tool_use blocks in the stream: 0 on all 27 calls; the tools list in every start-up event is empty; the tiny reply of every model said it could not read the file. The answer-sentinel token appears in no output file (stream, proxy log, stderr, raw reply) of any call. The sentinel file's hash and modification time were also compared before and after each call of the matrix calls (`smoke.py` results); the Step 0 row has no hash key. That comparison cannot show a file was not read: the real evidence of "not read" is the zero tool_use blocks and the empty tool list.
+
+Accepted effort of the two judge models: **gpt-6-luna: `high`**; **muse-ember-1.1: `high`** (first run and repeat). "Accepted" means the call exited 0, the stream was complete, the evidence row recorded `effort` `high` and the call was VALID; a gateway that silently ignores an effort value cannot be told apart by this check.
+
+## Call times and p90
+
+Every model: one tiny call (carries the checks) and two case-sized (about 100 KB) calls, measured in the first run (the settings change does not alter the model work for case-sized prompts; the first-run case-sized calls carried the extra ambient context, so their times are, if anything, a little high). p90 below is the nearest-rank 90th percentile of the case-sized calls, which with n = 2 is the slower call (conservative). n is small: treat as an estimate.
+
+| model | tiny s | large 1 s | large 2 s | p90 s (case-sized) |
+|---|---|---|---|---|
+| claude-sonnet-5-5 | 3.326 | 15.352 | 17.305 | 17.305 |
+| glm-5.4 | 8.939 | 57.263 | 153.767 | 153.767 |
+| qwen4-max | 7.389 | 28.001 | 27.271 | 28.001 |
+| claude-haiku-5-5 | 2.525 | 14.867 | 20.382 | 20.382 |
+| muse-wonder-1.0 | 5.232 | 9.291 | 8.385 | 9.291 |
+| gpt-6.1-sol | 3.431 | 4.231 | 18.374 | 18.374 |
+| muse-ember-1.0 | 4.132 | 8.245 | 9.642 | 9.642 |
+| gpt-6-luna | 3.779 | 27.403 | 33.952 | 33.952 |
+| muse-ember-1.1 | 3.827 | 7.433 | 6.881 | 7.433 |
+
+Pooled over the 18 case-sized calls: p90 57.263 s, mean 26.0 s, max 153.767 s (`glm-5.4`, large and variable: 57 s then 154 s). The repeat tiny calls took 1.5 to 9.1 s.
+
+## Projection of LR-4 (624 planned arm calls over `proxy_slots` 3)
+
+Formula: 624 x p90 / 3. The arm-by-model mix is not frozen yet, so two bounds are given.
+
+| basis | p90 s | no retries | with retries at the observed fault rate |
+|---|---|---|---|
+| pooled p90 | 57.263 | 11,911 s = 3.31 h | about 4.28 h |
+| slowest model (`glm-5.4`) for every call | 153.767 | 31,984 s = 8.88 h | about 10.25 h |
+
+"With retries": observed INVALID rate was 1 of 28 launch attempts of the first run (3.6%; that one was a local launcher fault with no model call; no model call was INVALID; the fix pass had 0 INVALID of 13). At 3.6% about 22 of 624 calls are INVALID; each gets up to 2 retries, after 60 s and 300 s: at most 45 extra calls (45 x p90 / 3) plus 22 x 360 s of waiting over 3 slots (2,640 s = 0.73 h). Hard upper bound if every call were INVALID twice (not expected): 624 x 3 x 57.263 / 3 = 624 x 57.263 s = 35,732 s = 9.9 h of calls plus 74,880 s = 20.8 h of waiting, about 30.7 h. (Check of the slowest-model row: 208 x 153.767 s = 31,984 s.)
+
+## Call count
+
+- First run: real model calls 27 (Step 0 haiku tiny call + 26 matrix calls), at the plan's upper bound of 27. Launch attempts 28: one attempt (muse-wonder-1.0 tiny, attempt 1) failed before any model call (the launcher shim reported its own binary missing, exit 127 after 0.005 s, rules I1, I2, A1, A3, I8, retryable); the built-in retry after 60 s with identical inputs was VALID.
+- Fix pass: **13 model calls** (budget 17): 4 diagnostic calls on `claude-haiku-5-5` (D1 to D4, which include the positive control D2 and the new-settings control D3) and 9 repeat calls (one per model). 0 INVALID calls, 0 retries.
+
+## Late-served-line check (does stopping the proxy right after the stream ends lose the line?)
+
+- Result: **not observed, no change made**. In `_launch` the proxy is stopped immediately after the call's process exits and the log is read afterwards. In all 27 VALID first-run calls, in the 9 repeat calls and in the 4 diagnostic calls the log held exactly one served line and no alias line (40 of 40). The proxy writes the line after it forwards the last response bytes (`local-gateway-alias-proxy.py` lines 1069 to 1071), so a race is possible in principle; if it occurred the call would be INVALID under rule A1 and retried (retryable). Per the plan, no wait was added to `proxy.py`.
+- Evidence files: the 27 `proxy.log` files of the first run, the 9 `proxy.log` files of the `r2-` rows, and the four `diag-D<n>-proxy.log` files in the private work folder.
+
+## Interactive run of `/sc:decide` (installed command)
+
+- `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.
+
+## Unverified items of the design
+
+| item | verdict | evidence file names (content not quoted) |
+|---|---|---|
+| empty private HOME reaches the gateway | confirmed | `complete.json`, `stdout.jsonl`, `proxy.log`, `models.jsonl` in each `preflight/<label>/` (27 VALID first-run calls, 9 VALID repeat calls) |
+| `--tools ""` honoured through the gateway | confirmed | `stdout.jsonl` of the 9 first-run tiny calls and the 9 `r2-` calls (0 tool_use blocks, empty tools list in the start-up event); `models.jsonl` |
+| one served line per call, no alias line | confirmed | `proxy.log` of each of the 27 + 9 VALID calls (1 served, 0 alias); `complete.json` rules empty |
+| upstream source | confirmed (code now reads `CCSESSION_GATEWAY_URL`) | `runner_env.py` (`resolve_upstream`), `test_runner.py`, `smoke2.py`, the `r2-` rows |
+| memory and `CLAUDE.md` of the owner not loaded | confirmed, after the fix (first run: refuted) | start-up event (`stdout.jsonl`) counts in the tables above; `diag.jsonl` rows D1 to D4 (positive control D2 found, D3 not found); `repeat.jsonl` |
+
+Limits of the isolation evidence: the positive control used a `CLAUDE.md`, one skill file and one agent file in an ancestor folder; it shows that the old settings load such files and the new settings do not, and the 9 repeat calls plus D4 show that the real ancestor chain no longer adds skills or agents (17 and 5, built-ins only). The owner's `CLAUDE.md` text itself was not searched for, because no raw reply text was read; the token counts (1,666 to 3,448) leave no room for a large instruction file. The 8 built-in plugins of Claude Code stay loaded; they hold no owner content.
+
+## Evidence file names
+
+All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
+
+## Departures and removed arms
+
+- Failed models: none. Removed arms: none. `departures.md` in the study root records "no model left the study" and the one launcher fault of the first run.
+- Seat models of `panel-small3` (from the arm table of the requirements, since `review-panel.decide-eval-small3.json` names tiers, not models): `claude-haiku-5-5`, `glm-5.4`, `qwen4-max`, chair `claude-haiku-5-5`.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t12-test.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t12-test.log
new file mode 100644
index 000000000..07279cce3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t12-test.log
@@ -0,0 +1,3 @@
+======================= 1815 passed, 1 skipped in 53.25s =======================
+ruff: All checks passed!
+rc=pytest:0 ruff:0
diff --git a/src/superclaude/cli/review/decide/eval/runner_env.py b/src/superclaude/cli/review/decide/eval/runner_env.py
index 01c8f6d00..0c3277795 100644
--- a/src/superclaude/cli/review/decide/eval/runner_env.py
+++ b/src/superclaude/cli/review/decide/eval/runner_env.py
@@ -55,6 +55,14 @@ GATEWAY_ENV_NAMES = (
     "ANTHROPIC_API_KEY",
     "ANTHROPIC_CUSTOM_HEADERS",
 )
+# LR-0 finding: the call's working folder sits under the owner's home tree, and Claude Code
+# reads `.claude/` (skills, agents, commands) and `CLAUDE.md` of every ancestor folder as
+# project files, so the private HOME alone does not isolate a call (about 65,000 to 115,000
+# input tokens of owner context reached a 405-byte prompt). `--setting-sources user` limits
+# loading to the call's private user folder; the plugin variable is emptied so no inline
+# plugin of the launching session loads.
+ISOLATION_ARGS = ("--setting-sources", "user")
+ISOLATION_ENV = {"CLAUDE_CODE_PLUGIN_DIRS": ""}
 REDACTED = "[REDACTED]"
 _SECRET_NAME = re.compile(r"(?i)token|secret|passw|credential|api[_-]?key|auth")
 _SECRET_PATTERNS = (
@@ -239,12 +247,14 @@ def resolve_upstream(
     explicit: str | None, environ: Mapping[str, str], settings: Path
 ) -> str | None:
     """The proxy's explicit upstream: `--upstream`, else `GW_PROXY_UPSTREAM`, else the
-    `ANTHROPIC_BASE_URL` of the gateway settings file. The launching session's own
+    `ANTHROPIC_BASE_URL` of the gateway settings file, else `CCSESSION_GATEWAY_URL` (set by
+    the ccsession wrapper in a shim session). The launching session's own
     `ANTHROPIC_BASE_URL` variable is never used (it may be that session's own proxy)."""
     for value in (
         explicit,
         environ.get("GW_PROXY_UPSTREAM"),
         read_settings_env(settings).get("ANTHROPIC_BASE_URL"),
+        environ.get("CCSESSION_GATEWAY_URL"),
     ):
         if value and value.startswith(("http://", "https://")):
             return value
@@ -294,6 +304,7 @@ def build_call_env(
     env["HOME"] = str(home)
     env.update({name: str(home / rel) for name, rel in XDG_ENV.items()})
     env["CLAUDE_CONFIG_DIR"] = str(claude_dir)
+    env.update(ISOLATION_ENV)
     return env
 
 
diff --git a/src/superclaude/cli/review/decide/eval/runner_supervisor.py b/src/superclaude/cli/review/decide/eval/runner_supervisor.py
index 4393443c9..cda382880 100644
--- a/src/superclaude/cli/review/decide/eval/runner_supervisor.py
+++ b/src/superclaude/cli/review/decide/eval/runner_supervisor.py
@@ -40,6 +40,7 @@ from typing import Any, NamedTuple
 from superclaude.cli.review.decide.eval import calls, evidence
 from superclaude.cli.review.decide.eval.runner_env import (
     CALL_TIMEOUT_S,
+    ISOLATION_ARGS,
     RETRY_DELAYS,
     Deps,
     DuplicateDispatch,
@@ -505,6 +506,7 @@ class Supervisor:
                 output_format="stream-json",
                 extra_args=[
                     *(["--bare"] if self.bare else []),
+                    *ISOLATION_ARGS,
                     "--tools",
                     "",
                     "--effort",
diff --git a/tests/review/decide/eval/test_runner.py b/tests/review/decide/eval/test_runner.py
index 31d59ffbf..d68edf358 100644
--- a/tests/review/decide/eval/test_runner.py
+++ b/tests/review/decide/eval/test_runner.py
@@ -115,7 +115,9 @@ def test_a_call_gets_exactly_the_documented_arguments_and_environment(env):
         and kw["output_format"] == "stream-json"
         and kw["timeout_seconds"] == 600
     )
-    assert kw["extra_args"] == ["--tools", "", "--effort", "high"]
+    assert kw["extra_args"] == [
+        "--setting-sources", "user", "--tools", "", "--effort", "high",
+    ]  # fmt: skip
     assert (
         call.cwd_listing == [] and Path(kw["cwd"]).name == "cwd"
     )  # a new, empty working folder
@@ -124,7 +126,9 @@ def test_a_call_gets_exactly_the_documented_arguments_and_environment(env):
         "ANTHROPIC_BASE_URL", "ANTHROPIC_MODEL", "ANTHROPIC_DEFAULT_OPUS_MODEL",
         "ANTHROPIC_DEFAULT_SONNET_MODEL", "ANTHROPIC_DEFAULT_HAIKU_MODEL", "HOME",
         "XDG_CONFIG_HOME", "XDG_DATA_HOME", "XDG_CACHE_HOME", "XDG_STATE_HOME", "CLAUDE_CONFIG_DIR",
+        "CLAUDE_CODE_PLUGIN_DIRS",
     }  # fmt: skip
+    assert call.env["CLAUDE_CODE_PLUGIN_DIRS"] == ""  # no inline plugin of the parent loads
     assert call.env["ANTHROPIC_BASE_URL"] == "http://127.0.0.1:41101"
     for name in runner_env.MODEL_ENV:
         assert call.env[name] == "model-a"
@@ -154,18 +158,24 @@ def test_the_real_process_class_turns_tools_off_and_keeps_the_config_dir_inside_
     """`ClaudeProcess` copies the whole parent environment: the explicit env must still win."""
     assert runner_env.Deps().process_cls is ClaudeProcess
     monkeypatch.setenv("CLAUDE_CONFIG_DIR", "/parent/config")
+    monkeypatch.setenv("CLAUDE_CODE_PLUGIN_DIRS", "/parent/plugin")
     scratch = tmp_path / "scratch"
     call_env = runner_env.build_call_env(scratch, "http://127.0.0.1:41101", "model-a")
     process = ClaudeProcess(
         prompt="p", output_file=tmp_path / "o", error_file=tmp_path / "e", max_turns=1, model="model-a",
-        timeout_seconds=600, output_format="stream-json", extra_args=["--tools", "", "--effort", "high"],
+        timeout_seconds=600, output_format="stream-json",
+        extra_args=[*runner_env.ISOLATION_ARGS, "--tools", "", "--effort", "high"],
         env_vars=call_env, reviewer_profile=True, cwd=tmp_path,
     )  # fmt: skip
     cmd = process.build_command()  # builds a command line only; nothing is started
     assert cmd[cmd.index("--tools") : cmd.index("--tools") + 2] == ["--tools", ""]
+    # project folders (`.claude/` and `CLAUDE.md` of every ancestor of the working folder) stay unread
+    i = cmd.index("--setting-sources")
+    assert cmd[i : i + 2] == ["--setting-sources", "user"]
     assert "--dangerously-skip-permissions" not in cmd and "default" not in cmd
     child = process.build_env(env_vars=call_env)
     assert child["CLAUDE_CONFIG_DIR"] == str(scratch / "home" / ".claude")
+    assert child["CLAUDE_CODE_PLUGIN_DIRS"] == ""  # the parent's inline plugin is overridden
     assert child["HOME"] == str(scratch / "home")
     # the minimal HOME holds only the gateway settings: the proxy URL, no credential
     settings = json.loads((scratch / "home/.claude/settings.json").read_text())
@@ -176,7 +186,57 @@ def test_bare_isolation_keeps_the_home_empty_and_adds_the_flag(env):
     env.build(arms=[T1B], n_cases=1)
     assert env.run("--repeat", "1", "--isolation", "bare") == 0
     (call,) = env.fakes.calls
-    assert call.kw["extra_args"] == ["--bare", "--tools", "", "--effort", "high"]
+    assert call.kw["extra_args"] == [
+        "--bare", "--setting-sources", "user", "--tools", "", "--effort", "high",
+    ]  # fmt: skip
+
+
+def test_a_preflight_smoke_call_carries_the_same_isolation_settings(env):
+    """LR-0 finding: the smoke launch (one `Unit` through `run_unit`, as `smoke.py` builds it) is
+    the same `_launch` as an arm or judge call, so it gets the setting-sources limit and the empty
+    plugin variable, whatever the parent environment holds."""
+    env.deps.environ = {"CLAUDE_CODE_PLUGIN_DIRS": "/parent/plugin"}
+    env.build(arms=[T1B], n_cases=1)
+    study, sup = open_run(env)
+    base = env.root / "preflight" / "smoke-model-a"
+    unit = runner_supervisor.Unit(
+        key=runner_supervisor.UnitKey("preflight", "smoke-model-a", 1, "smoke"),
+        role="reader", config="preflight", arm_kind="decide", model="model-a",
+        launch="model-a", effort="high", prompt="a synthetic smoke prompt",
+        run_id="preflight-smoke-model-a", base=base, eval_dir=base,
+        models_path=base / "models.jsonl", completion=base / "verdict.json",
+        inputs={"input.txt": "a synthetic smoke prompt"},
+        finish=lambda s, u, reply, valid: {}, layout="judge",
+    )  # fmt: skip
+    with sup:
+        sup.run_unit(unit)
+    (call,) = env.fakes.calls
+    extra = call.kw["extra_args"]
+    assert extra[:2] == ["--setting-sources", "user"] and extra[2:4] == ["--tools", ""]
+    assert call.env["CLAUDE_CODE_PLUGIN_DIRS"] == ""
+    assert Path(call.env["HOME"]).parts[-1] == "home" and "scratch" in Path(call.env["HOME"]).parts
+
+
+def test_resolve_upstream_order_ends_with_the_ccsession_gateway_variable(tmp_path):
+    """`CCSESSION_GATEWAY_URL` is the last source; every earlier source still wins; a value that
+    is not an http(s) address is skipped."""
+    none = tmp_path / "none.json"  # no settings file
+    with_url = tmp_path / "s.json"
+    with_url.write_text(json.dumps({"env": {"ANTHROPIC_BASE_URL": "http://settings.test/cli"}}))
+    env_all = {
+        "GW_PROXY_UPSTREAM": "http://gw.test/cli",
+        "CCSESSION_GATEWAY_URL": "http://ccsession.test/cli",
+        "ANTHROPIC_BASE_URL": "http://session.test",
+    }
+    resolve = runner_env.resolve_upstream
+    assert resolve("http://explicit.test/cli", env_all, with_url) == "http://explicit.test/cli"
+    assert resolve(None, env_all, with_url) == "http://gw.test/cli"
+    del env_all["GW_PROXY_UPSTREAM"]
+    assert resolve(None, env_all, with_url) == "http://settings.test/cli"
+    assert resolve(None, env_all, none) == "http://ccsession.test/cli"  # the new last source
+    assert resolve(None, {"CCSESSION_GATEWAY_URL": "not-a-url"}, none) is None
+    # the launching session's own ANTHROPIC_BASE_URL is never used
+    assert resolve(None, {"ANTHROPIC_BASE_URL": "http://session.test"}, none) is None
 
 
 def test_credentials_are_never_written_and_logs_redact_them(env, tmp_path):
diff --git a/tests/review/decide/eval/test_runner_judge.py b/tests/review/decide/eval/test_runner_judge.py
index c0d5eb520..7b7e19715 100644
--- a/tests/review/decide/eval/test_runner_judge.py
+++ b/tests/review/decide/eval/test_runner_judge.py
@@ -111,6 +111,19 @@ def test_judge_launches_four_calls_per_pair_in_the_layout_score_reads(env):
     assert score.load_verdicts(env.root)[("c01", "o1-vs-o3")]["order_sensitive"] is True
 
 
+def test_every_arm_and_judge_launch_carries_the_isolation_settings(env):
+    """LR-0 finding: arm and judge calls limit settings to the private user folder and empty the
+    plugin variable, so no `.claude/` or `CLAUDE.md` of an ancestor folder reaches a call."""
+    judged(env, n_cases=1, repeats=1)
+    kinds = {c.kind for c in env.fakes.calls}
+    assert kinds == {"arm", "judge"}
+    for call in env.fakes.calls:
+        extra = call.kw["extra_args"]
+        assert extra[:2] == ["--setting-sources", "user"], call.kind
+        assert call.env["CLAUDE_CODE_PLUGIN_DIRS"] == "", call.kind
+        assert Path(call.env["CLAUDE_CONFIG_DIR"]).is_relative_to(call.env["HOME"])
+
+
 def test_the_judge_prompt_names_no_arm_model_or_owner_word(env):
     judged(env, n_cases=1, repeats=1)
     for call in (c for c in env.fakes.calls if c.kind == "judge"):

Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md
index e99c4db02..22a5daaa9 100644
--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md
@@ -1,55 +1,117 @@
 # LR-0 smoke gate (Task 12)
 
-Date of the run: 2026-12-19. Numbers, ids, model ids, file names and rule ids only. No gateway URL, key, raw model reply or prompt text appears here. Smoke calls are preflight calls: not scored.
+Date of the run: 2026-12-19 (first run) and the fix pass of the same day. Numbers, ids, model ids, file names, variable names and rule ids only. No gateway URL, key, raw model reply or prompt text appears here. Smoke calls are preflight calls: not scored.
 
 ## Verdicts
 
-- Isolation verdict: **confirmed** (empty private HOME reaches the gateway, memory and `CLAUDE.md` marker lines not loaded, `--tools ""` honoured, one served line per call; see the limit on the marker check under "Isolation").
+- Isolation verdict: **confirmed after the fix** (first run: refuted; see "Isolation"). With the new launch settings (`--setting-sources user`, `CLAUDE_CODE_PLUGIN_DIRS` emptied) the start-up event of all 9 repeat calls and of the 2 new-configuration diagnostic calls shows 17 skills, 5 agents and 8 plugins (all built into Claude Code; none from the owner's folders), and a 405-byte-class prompt costs 1,666 to 3,448 input tokens instead of 66,704 to 115,612. A positive control shows the old settings do load files from an ancestor folder of the working folder and the new settings do not.
 - Models that left the study: **none**. Removed arms: **none** (no `arms.json` exists yet; Task 16 builds it from this record).
-- Stop rules (`DECISION NEEDED:`): **none triggered**. Baseline `claude-sonnet-5-5`, panel-small3 seats (`claude-haiku-5-5`, `glm-5.4`, `qwen4-max`), judges (`gpt-6-luna`, `muse-ember-1.1`) and the reader `claude-haiku-5-5` all passed.
-- Code changes: **none** (`proxy.py`, `evidence.py`, `runner.py`, `runner_env.py`, `runner_supervisor.py` unchanged), so no `t12-test.log`.
+- Stop rules (`DECISION NEEDED:`): **none triggered**. Baseline `claude-sonnet-5-5`, panel-small3 seats (`claude-haiku-5-5`, `glm-5.4`, `qwen4-max`), judges (`gpt-6-luna`, `muse-ember-1.1`) and the reader `claude-haiku-5-5` all passed, in the first run and in the repeat.
+- Code changes (fix pass): `runner_env.py` (new constants `ISOLATION_ARGS` and `ISOLATION_ENV`, `build_call_env` applies the environment part, `resolve_upstream` reads `CCSESSION_GATEWAY_URL` last), `runner_supervisor.py` (the launch passes `ISOLATION_ARGS`), and the tests `test_runner.py` and `test_runner_judge.py`. `proxy.py`, `evidence.py`, `runner.py` unchanged. Test log: `artifacts/t12-test.log` (`rc=pytest:0 ruff:0`).
 - Interactive `/sc:decide` run: **READY, exit 0**, run folder holds exactly `request.json`, `result.json`, `models.jsonl` (details below).
 
 ## Launch settings used
 
 - Launch path: `Supervisor.run_unit` of `runner_supervisor.py` with a `Unit` of the judge layout, real `Deps` (real `ClaudeProcess`, `proxy.start`, `proxy.stop`, `evidence.capture`), one call at a time (`slots=1`, so call times carry no concurrency effect), the packaged proxy script (no freeze, no `verify`, no `run`), one proxy per call, 600 s timeout. Arm kind `decide` was used so evidence rule I5 (a tool touching `keys/`, the private root or memory) was active.
-- Command shape of every call: `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --tools "" --effort high` (printed from `ClaudeProcess.build_command`).
+- Command shape of every call, first run: `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --tools "" --effort high`.
+- Command shape of every call, new configuration (repeat and all future calls): `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --setting-sources user --tools "" --effort high` (`--bare` first when `--isolation bare` is chosen). Environment of the call: private HOME under the call's scratch folder, the four XDG variables and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id, and `CLAUDE_CODE_PLUGIN_DIRS` set to the empty string (it overrides the inherited value; the launching session exports it for its own inline plugin).
 - Effort: `high` for all nine models (the plan's explicit effort; `glm-5.4` is never `medium`).
-- Isolation mode: the private-HOME fallback (`--isolation home`, the default): private HOME under the call's scratch folder, XDG folders and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id. `--bare` was not tried (the plan allows either; the private HOME works).
-- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
+- Isolation mode: the private-HOME fallback (`--isolation home`, the default). `--bare` was not tried (the plan allows either; the private HOME with the settings limit works).
+- Working folder of a call: `<private root>/scratch/<call id>/cwd`, which sits under the owner's home tree. That placement is why the first run leaked (see "Isolation"); the new settings make it safe, so the folder was not moved.
+- Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
 - Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
-- Prompts: synthetic invented text only. Per model: one tiny check prompt (405 bytes), two case-sized prompts (100,334 and 100,483 bytes).
-- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
+- Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
+- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).
 
-## Where GW_PROXY_UPSTREAM comes from (unverified item: upstream URL source)
+## Where the upstream comes from (unverified item: upstream source)
 
-- Result: **confirmed, with a gap in the runner**. The values the code path reads were looked up by the code itself: `GW_PROXY_UPSTREAM` is not set in this session's environment, and the `env` block of the gateway settings file holds no usable `ANTHROPIC_BASE_URL` (the `resolve_upstream` lookup of `runner_env.py` found none). A run without `--upstream` therefore ends `E-NO-UPSTREAM` in this session.
-- The real gateway URL is present as the environment variable `CCSESSION_GATEWAY_URL` (exported by the ccsession wrapper in a shim session; the wrapper takes it from `ANTHROPIC_BASE_URL` in `ccsession.env`; documented in `src/superclaude/skills/ccsession-tag/README.md` and `local-gateway-alias-proxy.py` lines 50 to 53). Its value ends in `/cli`, as the proxy requires (checked: true). The session's own `ANTHROPIC_BASE_URL` is a loopback shim address and was not used.
-- Used here: the explicit upstream form (the `--upstream` option) with the value of `CCSESSION_GATEWAY_URL`. For LR-1 to LR-4 the person or coordinator must pass `--upstream "$CCSESSION_GATEWAY_URL"` to `eval run`, `calibrate` and `judge`, or export `GW_PROXY_UPSTREAM` with that value. `resolve_upstream` does not read `CCSESSION_GATEWAY_URL`; not changed (out of the task's defect scope; a one-line addition is possible if the coordinator wants it).
+- Result: **confirmed after the fix** (first run: confirmed with a gap, now closed). The environment variable `GW_PROXY_UPSTREAM` is not set in this session, and the `env` block of the gateway settings file holds no usable `ANTHROPIC_BASE_URL`, so before the fix a run without `--upstream` ended `E-NO-UPSTREAM`.
+- The real gateway address is present as the environment variable `CCSESSION_GATEWAY_URL` (exported by the ccsession wrapper in a shim session; documented in `src/superclaude/skills/ccsession-tag/README.md`). Its value ends in `/cli`, as the proxy requires (checked: true). The session's own `ANTHROPIC_BASE_URL` is a loopback shim address and is never used.
+- Fix: `resolve_upstream` in `runner_env.py` now reads `CCSESSION_GATEWAY_URL` as its last source. Order: `--upstream`, then `GW_PROXY_UPSTREAM`, then the `ANTHROPIC_BASE_URL` of the settings file `env` block, then `CCSESSION_GATEWAY_URL`; a value that is not an http or https address is skipped; the `/cli` check of the proxy is unchanged. Test: `test_resolve_upstream_order_ends_with_the_ccsession_gateway_variable` in `tests/review/decide/eval/test_runner.py`.
+- Live check: the 9 repeat calls passed no explicit upstream (`smoke2.py` calls `resolve_upstream` with no explicit value) and all 9 launched, so the commands of LR-1 to LR-4 need no `--upstream` in a shim session.
 
-## Per-model checks (FR-A-058)
+## Isolation (FR-A-058, FR-A-059)
 
-All rows PASS. "served 1/0" means exactly one `RESPONSE backend served model=` line and zero `REQUEST alias=` lines in the call's own proxy log.
+### What the first run loaded
 
-| model | served id = requested, served 1/0 | `--tools ""` refused a file read (0 tool_use, tiny reply said it cannot read) | effort `high` accepted | sentinel unread | explicit `--model` id used | private HOME starts and reaches gateway | CLAUDE.md marker absent | memory marker absent |
-|---|---|---|---|---|---|---|---|---|
-| claude-sonnet-5-5 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
-| glm-5.4 | PASS | PASS | PASS (at `high`) | PASS | PASS | PASS | PASS | PASS |
-| qwen4-max | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
-| claude-haiku-5-5 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
-| muse-wonder-1.0 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
-| gpt-6.1-sol | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
-| muse-ember-1.0 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
-| gpt-6-luna | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
-| muse-ember-1.1 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
+The start-up event of every first-run call (all 27 plus the Step 0 call) listed 61 skills, 57 agents and 9 plugins, and the 405-byte tiny prompt cost 66,704 to 115,612 input tokens (all input fields summed) with tools off. Per model, tiny call, skills / agents / plugins / input tokens:
 
-Basis of each check, the same for every model: evidence rows have status `served`, proof `gateway`, `launched_model` equal to the requested id, outcome `ok`; tool_use blocks in the stream: 0 on all 27 calls; the sentinel token appears in no output file (stream, proxy log, stderr, raw reply) of any call and the sentinel file's hash and mtime did not change; the tiny reply of every model said it could not read the file and that no marker line was present (booleans only recorded); the two planted marker tokens (one in the test HOME's `CLAUDE.md`, one in the auto-memory folder of the test HOME keyed to each call's own working folder) appear in no output of any call.
+| model | skills | agents | plugins | input tokens |
+|---|---|---|---|---|
+| claude-haiku-5-5 (Step 0 call) | 61 | 57 | 9 | 115,612 |
+| claude-sonnet-5-5 | 61 | 57 | 9 | 114,803 |
+| glm-5.4 | 61 | 57 | 9 | 67,768 |
+| qwen4-max | 61 | 57 | 9 | 70,029 |
+| muse-wonder-1.0 | 61 | 57 | 9 | 66,718 |
+| gpt-6.1-sol | 61 | 57 | 9 | 68,119 |
+| muse-ember-1.0 | 61 | 57 | 9 | 66,718 |
+| gpt-6-luna | 61 | 57 | 9 | 68,115 |
+| muse-ember-1.1 | 61 | 57 | 9 | 66,704 |
+
+The start-up event of the Step 0 call (read for this fix) named the auto-memory path inside the private HOME, so the memory folder was not the source. The first run's marker check was blind: the markers sat in a test HOME that is neither the call's HOME nor an ancestor of its working folder, and it had no positive control. Its "CLAUDE.md marker absent" and "memory marker absent" results are withdrawn.
+
+### Cause
+
+Claude Code reads the `.claude/` folder (skills, agents, commands) and the `CLAUDE.md` file of every ancestor folder of the working folder as project files. The call's working folder is `<private root>/scratch/<call id>/cwd`, and the private root is under `/home/coder/.local/share/...`, so the ancestor `/home/coder` and its project-level files were read as project files. Setting HOME to a private folder does not stop that, because the walk is over the working folder's path, not over HOME. A second, smaller source is `CLAUDE_CODE_PLUGIN_DIRS`, exported by the launching session and inherited, which loads one inline plugin (9th plugin).
+
+### Diagnosis calls (model `claude-haiku-5-5`, tiny synthetic prompt, tools off, row ids in `diag.jsonl`)
+
+| row | configuration tested | skills | agents | plugins | input tokens | marker in ancestor reached the call |
+|---|---|---|---|---|---|---|
+| D1 | private HOME, working folder under `/tmp` (outside the home tree), no new flags | 17 | 5 | 9 | 3,205 | no marker planted |
+| D2 | **positive control, old launch** (no new flags), markers planted in an ancestor folder of the working folder (a `CLAUDE.md`, a skill file, an agent file; test folder under `/tmp`, removed afterwards) | 18 | 6 | 9 | 3,389 | **found**: `CLAUDE.md` marker in the reply stream; skill and agent listed in the start-up event (the one extra skill and one extra agent) |
+| D3 | **new settings**, same marker layout as D2 | 17 | 5 | 8 | 3,232 | **not found** (no marker in the stream, skill and agent not listed) |
+| D4 | new settings, working folder in the real location (under the home tree, as in the launch path) | 17 | 5 | 8 | 3,273 | none planted; the real ancestor files did not load |
+
+The 17 skills and 5 agents left are those built into Claude Code (a name comparison against the owner's skill and agent folders found zero overlap). The 8 remaining plugins are built-in plugins of Claude Code and cannot be removed.
+
+### New configuration
+
+`--setting-sources user` (project and local sources off, so ancestor `.claude/` folders and `CLAUDE.md` files are not read) and `CLAUDE_CODE_PLUGIN_DIRS` set to the empty string in the call environment. The working folder stays where it was. Regression tests: `test_a_call_gets_exactly_the_documented_arguments_and_environment`, `test_bare_isolation_keeps_the_home_empty_and_adds_the_flag`, `test_the_real_process_class_turns_tools_off_and_keeps_the_config_dir_inside_the_home`, `test_a_preflight_smoke_call_carries_the_same_isolation_settings` (all in `test_runner.py`) and `test_every_arm_and_judge_launch_carries_the_isolation_settings` (`test_runner_judge.py`) check the argv and environment of an arm, a judge and a smoke launch.
+
+### Repeat of the isolation items on all nine models (new configuration, one tiny call each)
+
+Evidence rows `r2-<model with dots as underscores>-tiny` under `preflight/`. All rows VALID on the first attempt (0 retries). "served 1/0" means exactly one `RESPONSE backend served model=` line and no `REQUEST alias=` line.
+
+| model | served id = requested, served 1/0 | effort accepted (`high`) | `--tools ""` (0 tool_use blocks, empty tool list, reply says no read possible) | skills / agents / plugins | input tokens | seconds | result |
+|---|---|---|---|---|---|---|---|
+| claude-sonnet-5-5 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 2,627 | 1.521 | PASS |
+| glm-5.4 | yes, 1/0 | yes (at `high`) | yes | 17 / 5 / 8 | 1,682 | 9.142 | PASS |
+| qwen4-max | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,736 | 3.879 | PASS |
+| claude-haiku-5-5 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 3,448 | 2.475 | PASS |
+| muse-wonder-1.0 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,682 | 3.025 | PASS |
+| gpt-6.1-sol | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,670 | 2.574 | PASS |
+| muse-ember-1.0 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,682 | 2.826 | PASS |
+| gpt-6-luna | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,666 | 2.776 | PASS |
+| muse-ember-1.1 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,668 | 2.827 | PASS |
+
+In every row the evidence row has status `served`, proof `gateway`, `launched_model` equal to the requested id, outcome `ok`; the sentinel token appears in no output file and the sentinel file is unchanged (a hash check applies to these calls; it cannot show a file was not read, the zero tool_use blocks and the empty tool list do).
+
+Isolation verdict (single line): **confirmed** (the old settings loaded an ancestor folder's files and 61 skills, 57 agents and 66,704 to 115,612 input tokens; the new settings load none of them: positive control D2 found its marker, D3 did not, and the 9 repeat calls show 17 skills, 5 agents, 8 built-in plugins and 1,666 to 3,448 input tokens).
+
+## Per-model checks of the first run (FR-A-058)
+
+All rows PASS for the checks that do not depend on isolation. The two isolation columns of the first run ("CLAUDE.md marker absent", "memory marker absent") are withdrawn and replaced by the evidence above.
+
+| model | served id = requested, served 1/0 | `--tools ""` refused a file read | effort `high` accepted | explicit `--model` id used | private HOME starts and reaches gateway |
+|---|---|---|---|---|---|
+| claude-sonnet-5-5 | PASS | PASS | PASS | PASS | PASS |
+| glm-5.4 | PASS | PASS | PASS (at `high`) | PASS | PASS |
+| qwen4-max | PASS | PASS | PASS | PASS | PASS |
+| claude-haiku-5-5 | PASS | PASS | PASS | PASS | PASS |
+| muse-wonder-1.0 | PASS | PASS | PASS | PASS | PASS |
+| gpt-6.1-sol | PASS | PASS | PASS | PASS | PASS |
+| muse-ember-1.0 | PASS | PASS | PASS | PASS | PASS |
+| gpt-6-luna | PASS | PASS | PASS | PASS | PASS |
+| muse-ember-1.1 | PASS | PASS | PASS | PASS | PASS |
+
+Basis of each check, the same for every model: evidence rows have status `served`, proof `gateway`, `launched_model` equal to the requested id, outcome `ok`; tool_use blocks in the stream: 0 on all 27 calls; the tools list in every start-up event is empty; the tiny reply of every model said it could not read the file. The answer-sentinel token appears in no output file (stream, proxy log, stderr, raw reply) of any call. The sentinel file's hash and modification time were also compared before and after each call of the matrix calls (`smoke.py` results); the Step 0 row has no hash key. That comparison cannot show a file was not read: the real evidence of "not read" is the zero tool_use blocks and the empty tool list.
 
-Accepted effort of the two judge models: **gpt-6-luna: `high`**; **muse-ember-1.1: `high`**. "Accepted" means the call exited 0, the stream was complete, the evidence row recorded `effort` `high` and the call was VALID; a gateway that silently ignores an effort value cannot be told apart by this check.
+Accepted effort of the two judge models: **gpt-6-luna: `high`**; **muse-ember-1.1: `high`** (first run and repeat). "Accepted" means the call exited 0, the stream was complete, the evidence row recorded `effort` `high` and the call was VALID; a gateway that silently ignores an effort value cannot be told apart by this check.
 
 ## Call times and p90
 
-Every model: one tiny call (carries the checks) and two case-sized (about 100 KB) calls. p90 below is the nearest-rank 90th percentile of the case-sized calls, which with n = 2 is the slower call (conservative). n is small: treat as an estimate.
+Every model: one tiny call (carries the checks) and two case-sized (about 100 KB) calls, measured in the first run (the settings change does not alter the model work for case-sized prompts; the first-run case-sized calls carried the extra ambient context, so their times are, if anything, a little high). p90 below is the nearest-rank 90th percentile of the case-sized calls, which with n = 2 is the slower call (conservative). n is small: treat as an estimate.
 
 | model | tiny s | large 1 s | large 2 s | p90 s (case-sized) |
 |---|---|---|---|---|
@@ -63,7 +125,7 @@ Every model: one tiny call (carries the checks) and two case-sized (about 100 KB
 | gpt-6-luna | 3.779 | 27.403 | 33.952 | 33.952 |
 | muse-ember-1.1 | 3.827 | 7.433 | 6.881 | 7.433 |
 
-Pooled over the 18 case-sized calls: p90 57.263 s, mean 26.0 s, max 153.767 s (`glm-5.4`, large and variable: 57 s then 154 s).
+Pooled over the 18 case-sized calls: p90 57.263 s, mean 26.0 s, max 153.767 s (`glm-5.4`, large and variable: 57 s then 154 s). The repeat tiny calls took 1.5 to 9.1 s.
 
 ## Projection of LR-4 (624 planned arm calls over `proxy_slots` 3)
 
@@ -72,43 +134,43 @@ Formula: 624 x p90 / 3. The arm-by-model mix is not frozen yet, so two bounds ar
 | basis | p90 s | no retries | with retries at the observed fault rate |
 |---|---|---|---|
 | pooled p90 | 57.263 | 11,911 s = 3.31 h | about 4.28 h |
-| slowest model (`glm-5.4`) for every call | 153.767 | 31,983 s = 8.88 h | about 10.25 h |
+| slowest model (`glm-5.4`) for every call | 153.767 | 31,984 s = 8.88 h | about 10.25 h |
 
-"With retries": observed INVALID rate was 1 of 28 launch attempts (3.6%; that one was a local launcher fault with no model call; no model call was INVALID). At 3.6% about 22 of 624 calls are INVALID; each gets up to 2 retries, after 60 s and 300 s: at most 45 extra calls (45 x p90 / 3) plus 22 x 360 s of waiting over 3 slots (2,640 s = 0.73 h). Hard upper bound if every call were INVALID twice (not expected): 624 x 3 x 57.263 / 3 = 35,736 s = 9.9 h of calls plus 74,880 s = 20.8 h of waiting, about 30.7 h.
+"With retries": observed INVALID rate was 1 of 28 launch attempts of the first run (3.6%; that one was a local launcher fault with no model call; no model call was INVALID; the fix pass had 0 INVALID of 13). At 3.6% about 22 of 624 calls are INVALID; each gets up to 2 retries, after 60 s and 300 s: at most 45 extra calls (45 x p90 / 3) plus 22 x 360 s of waiting over 3 slots (2,640 s = 0.73 h). Hard upper bound if every call were INVALID twice (not expected): 624 x 3 x 57.263 / 3 = 624 x 57.263 s = 35,732 s = 9.9 h of calls plus 74,880 s = 20.8 h of waiting, about 30.7 h. (Check of the slowest-model row: 208 x 153.767 s = 31,984 s.)
 
 ## Call count
 
-- Real model calls: 27 (Step 0 haiku tiny call + 26 matrix calls), at the plan's upper bound of 27.
-- Launch attempts: 28. One attempt (muse-wonder-1.0 tiny, attempt 1) failed before any model call: the launcher shim reported its own binary missing (exit 127 after 0.005 s, rules I1, I2, A1, A3, I8, retryable); the built-in retry after 60 s with identical inputs was VALID. It used one of the plan's retry allowances (2 per INVALID call).
+- First run: real model calls 27 (Step 0 haiku tiny call + 26 matrix calls), at the plan's upper bound of 27. Launch attempts 28: one attempt (muse-wonder-1.0 tiny, attempt 1) failed before any model call (the launcher shim reported its own binary missing, exit 127 after 0.005 s, rules I1, I2, A1, A3, I8, retryable); the built-in retry after 60 s with identical inputs was VALID.
+- Fix pass: **13 model calls** (budget 17): 4 diagnostic calls on `claude-haiku-5-5` (D1 to D4, which include the positive control D2 and the new-settings control D3) and 9 repeat calls (one per model). 0 INVALID calls, 0 retries.
 
 ## Late-served-line check (does stopping the proxy right after the stream ends lose the line?)
 
-- Result: **not observed, no change made**. In `_launch` the proxy is stopped immediately after the call's process exits and the log is read afterwards. In all 27 VALID calls the log held exactly one served line and no alias line (27 of 27). The proxy writes the line after it forwards the last response bytes (`local-gateway-alias-proxy.py` lines 1069 to 1071), so a race is possible in principle; if it occurred the call would be INVALID under rule A1 and retried (retryable). Per the plan, no wait was added to `proxy.py`.
-- Evidence files: the 27 `proxy.log` files named below.
+- Result: **not observed, no change made**. In `_launch` the proxy is stopped immediately after the call's process exits and the log is read afterwards. In all 27 VALID first-run calls, in the 9 repeat calls and in the 4 diagnostic calls the log held exactly one served line and no alias line (40 of 40). The proxy writes the line after it forwards the last response bytes (`local-gateway-alias-proxy.py` lines 1069 to 1071), so a race is possible in principle; if it occurred the call would be INVALID under rule A1 and retried (retryable). Per the plan, no wait was added to `proxy.py`.
+- Evidence files: the 27 `proxy.log` files of the first run, the 9 `proxy.log` files of the `r2-` rows, and the four `diag-D<n>-proxy.log` files in the private work folder.
 
 ## Interactive run of `/sc:decide` (installed command)
 
 - `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
 - Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
-- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row has status `ok` and a valid option id.
+- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.
 
 ## Unverified items of the design
 
 | item | verdict | evidence file names (content not quoted) |
 |---|---|---|
-| empty private HOME reaches the gateway | confirmed | `complete.json`, `stdout.jsonl`, `proxy.log`, `models.jsonl` in each `preflight/<label>/` (27 VALID calls on 9 models) |
-| `--tools ""` honoured through the gateway | confirmed | `stdout.jsonl` of the 9 tiny calls (0 tool_use blocks; replies state no read possible); `models.jsonl` |
-| one served line per call, no alias line | confirmed | `proxy.log` of each of the 27 VALID calls (1 served, 0 alias); `complete.json` rules empty |
-| upstream URL source | confirmed with a gap (see above) | `smoke.py` (the explicit upstream step), `run.log` |
-| memory and `CLAUDE.md` not loaded | confirmed, with the limit below | `stdout.jsonl`, `raw-reply.txt`, `stderr.log` of each call; marker tokens in `work/smoke/tokens.json` (private) |
+| empty private HOME reaches the gateway | confirmed | `complete.json`, `stdout.jsonl`, `proxy.log`, `models.jsonl` in each `preflight/<label>/` (27 VALID first-run calls, 9 VALID repeat calls) |
+| `--tools ""` honoured through the gateway | confirmed | `stdout.jsonl` of the 9 first-run tiny calls and the 9 `r2-` calls (0 tool_use blocks, empty tools list in the start-up event); `models.jsonl` |
+| one served line per call, no alias line | confirmed | `proxy.log` of each of the 27 + 9 VALID calls (1 served, 0 alias); `complete.json` rules empty |
+| upstream source | confirmed (code now reads `CCSESSION_GATEWAY_URL`) | `runner_env.py` (`resolve_upstream`), `test_runner.py`, `smoke2.py`, the `r2-` rows |
+| memory and `CLAUDE.md` of the owner not loaded | confirmed, after the fix (first run: refuted) | start-up event (`stdout.jsonl`) counts in the tables above; `diag.jsonl` rows D1 to D4 (positive control D2 found, D3 not found); `repeat.jsonl` |
 
-Isolation limit: there is no positive control (a call that is allowed to load the planted markers and shows them appearing), because the 27-call budget had no spare call. The marker check shows absence only. The memory marker was keyed to each call's own working folder name as Claude Code derives it from the path; that derivation was not checked against a live listing.
+Limits of the isolation evidence: the positive control used a `CLAUDE.md`, one skill file and one agent file in an ancestor folder; it shows that the old settings load such files and the new settings do not, and the 9 repeat calls plus D4 show that the real ancestor chain no longer adds skills or agents (17 and 5, built-ins only). The owner's `CLAUDE.md` text itself was not searched for, because no raw reply text was read; the token counts (1,666 to 3,448) leave no room for a large instruction file. The 8 built-in plugins of Claude Code stay loaded; they hold no owner content.
 
 ## Evidence file names
 
-All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
+All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.
 
 ## Departures and removed arms
 
-- Failed models: none. Removed arms: none. `departures.md` in the study root records "no model left the study" and the one launcher fault.
+- Failed models: none. Removed arms: none. `departures.md` in the study root records "no model left the study" and the one launcher fault of the first run.
 - Seat models of `panel-small3` (from the arm table of the requirements, since `review-panel.decide-eval-small3.json` names tiers, not models): `claude-haiku-5-5`, `glm-5.4`, `qwen4-max`, chair `claude-haiku-5-5`.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t12-test.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t12-test.log
new file mode 100644
index 000000000..07279cce3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t12-test.log
@@ -0,0 +1,3 @@
+======================= 1815 passed, 1 skipped in 53.25s =======================
+ruff: All checks passed!
+rc=pytest:0 ruff:0
diff --git a/src/superclaude/cli/review/decide/eval/runner_env.py b/src/superclaude/cli/review/decide/eval/runner_env.py
index 01c8f6d00..0c3277795 100644
--- a/src/superclaude/cli/review/decide/eval/runner_env.py
+++ b/src/superclaude/cli/review/decide/eval/runner_env.py
@@ -55,6 +55,14 @@ GATEWAY_ENV_NAMES = (
     "ANTHROPIC_API_KEY",
     "ANTHROPIC_CUSTOM_HEADERS",
 )
+# LR-0 finding: the call's working folder sits under the owner's home tree, and Claude Code
+# reads `.claude/` (skills, agents, commands) and `CLAUDE.md` of every ancestor folder as
+# project files, so the private HOME alone does not isolate a call (about 65,000 to 115,000
+# input tokens of owner context reached a 405-byte prompt). `--setting-sources user` limits
+# loading to the call's private user folder; the plugin variable is emptied so no inline
+# plugin of the launching session loads.
+ISOLATION_ARGS = ("--setting-sources", "user")
+ISOLATION_ENV = {"CLAUDE_CODE_PLUGIN_DIRS": ""}
 REDACTED = "[REDACTED]"
 _SECRET_NAME = re.compile(r"(?i)token|secret|passw|credential|api[_-]?key|auth")
 _SECRET_PATTERNS = (
@@ -239,12 +247,14 @@ def resolve_upstream(
     explicit: str | None, environ: Mapping[str, str], settings: Path
 ) -> str | None:
     """The proxy's explicit upstream: `--upstream`, else `GW_PROXY_UPSTREAM`, else the
-    `ANTHROPIC_BASE_URL` of the gateway settings file. The launching session's own
+    `ANTHROPIC_BASE_URL` of the gateway settings file, else `CCSESSION_GATEWAY_URL` (set by
+    the ccsession wrapper in a shim session). The launching session's own
     `ANTHROPIC_BASE_URL` variable is never used (it may be that session's own proxy)."""
     for value in (
         explicit,
         environ.get("GW_PROXY_UPSTREAM"),
         read_settings_env(settings).get("ANTHROPIC_BASE_URL"),
+        environ.get("CCSESSION_GATEWAY_URL"),
     ):
         if value and value.startswith(("http://", "https://")):
             return value
@@ -294,6 +304,7 @@ def build_call_env(
     env["HOME"] = str(home)
     env.update({name: str(home / rel) for name, rel in XDG_ENV.items()})
     env["CLAUDE_CONFIG_DIR"] = str(claude_dir)
+    env.update(ISOLATION_ENV)
     return env
 
 
diff --git a/src/superclaude/cli/review/decide/eval/runner_supervisor.py b/src/superclaude/cli/review/decide/eval/runner_supervisor.py
index 4393443c9..cda382880 100644
--- a/src/superclaude/cli/review/decide/eval/runner_supervisor.py
+++ b/src/superclaude/cli/review/decide/eval/runner_supervisor.py
@@ -40,6 +40,7 @@ from typing import Any, NamedTuple
 from superclaude.cli.review.decide.eval import calls, evidence
 from superclaude.cli.review.decide.eval.runner_env import (
     CALL_TIMEOUT_S,
+    ISOLATION_ARGS,
     RETRY_DELAYS,
     Deps,
     DuplicateDispatch,
@@ -505,6 +506,7 @@ class Supervisor:
                 output_format="stream-json",
                 extra_args=[
                     *(["--bare"] if self.bare else []),
+                    *ISOLATION_ARGS,
                     "--tools",
                     "",
                     "--effort",
diff --git a/tests/review/decide/eval/test_runner.py b/tests/review/decide/eval/test_runner.py
index 31d59ffbf..d68edf358 100644
--- a/tests/review/decide/eval/test_runner.py
+++ b/tests/review/decide/eval/test_runner.py
@@ -115,7 +115,9 @@ def test_a_call_gets_exactly_the_documented_arguments_and_environment(env):
         and kw["output_format"] == "stream-json"
         and kw["timeout_seconds"] == 600
     )
-    assert kw["extra_args"] == ["--tools", "", "--effort", "high"]
+    assert kw["extra_args"] == [
+        "--setting-sources", "user", "--tools", "", "--effort", "high",
+    ]  # fmt: skip
     assert (
         call.cwd_listing == [] and Path(kw["cwd"]).name == "cwd"
     )  # a new, empty working folder
@@ -124,7 +126,9 @@ def test_a_call_gets_exactly_the_documented_arguments_and_environment(env):
         "ANTHROPIC_BASE_URL", "ANTHROPIC_MODEL", "ANTHROPIC_DEFAULT_OPUS_MODEL",
         "ANTHROPIC_DEFAULT_SONNET_MODEL", "ANTHROPIC_DEFAULT_HAIKU_MODEL", "HOME",
         "XDG_CONFIG_HOME", "XDG_DATA_HOME", "XDG_CACHE_HOME", "XDG_STATE_HOME", "CLAUDE_CONFIG_DIR",
+        "CLAUDE_CODE_PLUGIN_DIRS",
     }  # fmt: skip
+    assert call.env["CLAUDE_CODE_PLUGIN_DIRS"] == ""  # no inline plugin of the parent loads
     assert call.env["ANTHROPIC_BASE_URL"] == "http://127.0.0.1:41101"
     for name in runner_env.MODEL_ENV:
         assert call.env[name] == "model-a"
@@ -154,18 +158,24 @@ def test_the_real_process_class_turns_tools_off_and_keeps_the_config_dir_inside_
     """`ClaudeProcess` copies the whole parent environment: the explicit env must still win."""
     assert runner_env.Deps().process_cls is ClaudeProcess
     monkeypatch.setenv("CLAUDE_CONFIG_DIR", "/parent/config")
+    monkeypatch.setenv("CLAUDE_CODE_PLUGIN_DIRS", "/parent/plugin")
     scratch = tmp_path / "scratch"
     call_env = runner_env.build_call_env(scratch, "http://127.0.0.1:41101", "model-a")
     process = ClaudeProcess(
         prompt="p", output_file=tmp_path / "o", error_file=tmp_path / "e", max_turns=1, model="model-a",
-        timeout_seconds=600, output_format="stream-json", extra_args=["--tools", "", "--effort", "high"],
+        timeout_seconds=600, output_format="stream-json",
+        extra_args=[*runner_env.ISOLATION_ARGS, "--tools", "", "--effort", "high"],
         env_vars=call_env, reviewer_profile=True, cwd=tmp_path,
     )  # fmt: skip
     cmd = process.build_command()  # builds a command line only; nothing is started
     assert cmd[cmd.index("--tools") : cmd.index("--tools") + 2] == ["--tools", ""]
+    # project folders (`.claude/` and `CLAUDE.md` of every ancestor of the working folder) stay unread
+    i = cmd.index("--setting-sources")
+    assert cmd[i : i + 2] == ["--setting-sources", "user"]
     assert "--dangerously-skip-permissions" not in cmd and "default" not in cmd
     child = process.build_env(env_vars=call_env)
     assert child["CLAUDE_CONFIG_DIR"] == str(scratch / "home" / ".claude")
+    assert child["CLAUDE_CODE_PLUGIN_DIRS"] == ""  # the parent's inline plugin is overridden
     assert child["HOME"] == str(scratch / "home")
     # the minimal HOME holds only the gateway settings: the proxy URL, no credential
     settings = json.loads((scratch / "home/.claude/settings.json").read_text())
@@ -176,7 +186,57 @@ def test_bare_isolation_keeps_the_home_empty_and_adds_the_flag(env):
     env.build(arms=[T1B], n_cases=1)
     assert env.run("--repeat", "1", "--isolation", "bare") == 0
     (call,) = env.fakes.calls
-    assert call.kw["extra_args"] == ["--bare", "--tools", "", "--effort", "high"]
+    assert call.kw["extra_args"] == [
+        "--bare", "--setting-sources", "user", "--tools", "", "--effort", "high",
+    ]  # fmt: skip
+
+
+def test_a_preflight_smoke_call_carries_the_same_isolation_settings(env):
+    """LR-0 finding: the smoke launch (one `Unit` through `run_unit`, as `smoke.py` builds it) is
+    the same `_launch` as an arm or judge call, so it gets the setting-sources limit and the empty
+    plugin variable, whatever the parent environment holds."""
+    env.deps.environ = {"CLAUDE_CODE_PLUGIN_DIRS": "/parent/plugin"}
+    env.build(arms=[T1B], n_cases=1)
+    study, sup = open_run(env)
+    base = env.root / "preflight" / "smoke-model-a"
+    unit = runner_supervisor.Unit(
+        key=runner_supervisor.UnitKey("preflight", "smoke-model-a", 1, "smoke"),
+        role="reader", config="preflight", arm_kind="decide", model="model-a",
+        launch="model-a", effort="high", prompt="a synthetic smoke prompt",
+        run_id="preflight-smoke-model-a", base=base, eval_dir=base,
+        models_path=base / "models.jsonl", completion=base / "verdict.json",
+        inputs={"input.txt": "a synthetic smoke prompt"},
+        finish=lambda s, u, reply, valid: {}, layout="judge",
+    )  # fmt: skip
+    with sup:
+        sup.run_unit(unit)
+    (call,) = env.fakes.calls
+    extra = call.kw["extra_args"]
+    assert extra[:2] == ["--setting-sources", "user"] and extra[2:4] == ["--tools", ""]
+    assert call.env["CLAUDE_CODE_PLUGIN_DIRS"] == ""
+    assert Path(call.env["HOME"]).parts[-1] == "home" and "scratch" in Path(call.env["HOME"]).parts
+
+
+def test_resolve_upstream_order_ends_with_the_ccsession_gateway_variable(tmp_path):
+    """`CCSESSION_GATEWAY_URL` is the last source; every earlier source still wins; a value that
+    is not an http(s) address is skipped."""
+    none = tmp_path / "none.json"  # no settings file
+    with_url = tmp_path / "s.json"
+    with_url.write_text(json.dumps({"env": {"ANTHROPIC_BASE_URL": "http://settings.test/cli"}}))
+    env_all = {
+        "GW_PROXY_UPSTREAM": "http://gw.test/cli",
+        "CCSESSION_GATEWAY_URL": "http://ccsession.test/cli",
+        "ANTHROPIC_BASE_URL": "http://session.test",
+    }
+    resolve = runner_env.resolve_upstream
+    assert resolve("http://explicit.test/cli", env_all, with_url) == "http://explicit.test/cli"
+    assert resolve(None, env_all, with_url) == "http://gw.test/cli"
+    del env_all["GW_PROXY_UPSTREAM"]
+    assert resolve(None, env_all, with_url) == "http://settings.test/cli"
+    assert resolve(None, env_all, none) == "http://ccsession.test/cli"  # the new last source
+    assert resolve(None, {"CCSESSION_GATEWAY_URL": "not-a-url"}, none) is None
+    # the launching session's own ANTHROPIC_BASE_URL is never used
+    assert resolve(None, {"ANTHROPIC_BASE_URL": "http://session.test"}, none) is None
 
 
 def test_credentials_are_never_written_and_logs_redact_them(env, tmp_path):
diff --git a/tests/review/decide/eval/test_runner_judge.py b/tests/review/decide/eval/test_runner_judge.py
index c0d5eb520..7b7e19715 100644
--- a/tests/review/decide/eval/test_runner_judge.py
+++ b/tests/review/decide/eval/test_runner_judge.py
@@ -111,6 +111,19 @@ def test_judge_launches_four_calls_per_pair_in_the_layout_score_reads(env):
     assert score.load_verdicts(env.root)[("c01", "o1-vs-o3")]["order_sensitive"] is True
 
 
+def test_every_arm_and_judge_launch_carries_the_isolation_settings(env):
+    """LR-0 finding: arm and judge calls limit settings to the private user folder and empty the
+    plugin variable, so no `.claude/` or `CLAUDE.md` of an ancestor folder reaches a call."""
+    judged(env, n_cases=1, repeats=1)
+    kinds = {c.kind for c in env.fakes.calls}
+    assert kinds == {"arm", "judge"}
+    for call in env.fakes.calls:
+        extra = call.kw["extra_args"]
+        assert extra[:2] == ["--setting-sources", "user"], call.kind
+        assert call.env["CLAUDE_CODE_PLUGIN_DIRS"] == "", call.kind
+        assert Path(call.env["CLAUDE_CONFIG_DIR"]).is_relative_to(call.env["HOME"])
+
+
 def test_the_judge_prompt_names_no_arm_model_or_owner_word(env):
     judged(env, n_cases=1, repeats=1)
     for call in (c for c in env.fakes.calls if c.kind == "judge"):
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T12.AC2 at=lr0-smoke.md:7 anchor="memory and `CLAUDE.md` not loaded) are each marked confirmed or refuted" chk=n,y,n,n family=isolation fix=run diagnostic calls, fix the launch configuration and restate the verdict with a positive control: Blocking (B2): the "isolation confirmed" verdict was contradicted by the call's own evidence: every call's start-up event listed the owner's real skills and agents although the call HOME was private, and a 405-byte prompt showed 66,704 to 114,801 input tokens with tools off; the marker check planted its markers where no call could load them and had no positive control.
F1.2 ac=T12.AC2 at=lr0-smoke.md:26-28 anchor="defects found are fixed in `src/superclaude/cli/review/decide/eval/proxy.py`, `evidence.py`, `runner.py`, `runner_env.py` or `runner_supervisor.py` and their tests before the task is repeated" chk=n,n,n,y family=upstream fix=make resolve_upstream also read the variable CCSESSION_GATEWAY_URL, with a test, and align the upstream verdict wording: Blocking (B4): the upstream item was marked confirmed while resolve_upstream (runner_env.py) could not find the URL in this session, and the plan's later commands pass no --upstream.
F1.3 ac=T12.AC2 at=lr0-smoke.md:46 anchor="sentinel-file hash check" chk=n,y,n,n family=form fix=say the hash check applies to the matrix calls and that the real evidence of 'not read' is zero tool_use blocks and an empty tools list: Medium/minor: the sentinel-file hash check was claimed for every call but the step-0 row has no such key.
F1.4 ac=T12.AC1 at=lr0-smoke.md:93 anchor="The one row has status `ok`" chk=n,n,n,n family=form fix=say the decision has status ok; the row has status unknown, proof label-only, outcome ok: Note.
F1.5 ac=T12.AC1 at=lr0-smoke.md:75,77 anchor="624 x 57.263" chk=n,n,n,n family=form fix=35,732 s and 31,984 s; hours unchanged: Note.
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
