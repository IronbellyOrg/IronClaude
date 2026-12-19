# LR-0 smoke gate (Task 12)

Date of the run: 2026-12-19 (first run) and the fix pass of the same day. Numbers, ids, model ids, file names, variable names and rule ids only. No gateway URL, key, raw model reply or prompt text appears here. Smoke calls are preflight calls: not scored.

## Verdicts

- Isolation verdict: **confirmed after the fix** (first run: refuted; see "Isolation"). With the new launch settings (`--setting-sources user`, `CLAUDE_CODE_PLUGIN_DIRS` emptied) the start-up event of all 9 repeat calls and of the 2 new-configuration diagnostic calls shows 17 skills, 5 agents and 8 plugins (all built into Claude Code; none from the owner's folders), and a 405-byte-class prompt costs 1,666 to 3,448 input tokens instead of 66,704 to 115,612. A positive control shows the old settings do load files from an ancestor folder of the working folder and the new settings do not.
- Models that left the study: **none**. Removed arms: **none** (no `arms.json` exists yet; Task 16 builds it from this record).
- Stop rules (`DECISION NEEDED:`): **none triggered**. Baseline `claude-sonnet-5-5`, panel-small3 seats (`claude-haiku-5-5`, `glm-5.4`, `qwen4-max`), judges (`gpt-6-luna`, `muse-ember-1.1`) and the reader `claude-haiku-5-5` all passed, in the first run and in the repeat.
- Code changes (fix pass): `runner_env.py` (new constants `ISOLATION_ARGS` and `ISOLATION_ENV`, `build_call_env` applies the environment part, `resolve_upstream` reads `CCSESSION_GATEWAY_URL` last), `runner_supervisor.py` (the launch passes `ISOLATION_ARGS`), and the tests `test_runner.py` and `test_runner_judge.py`. `proxy.py`, `evidence.py`, `runner.py` unchanged. Test log: `artifacts/t12-test.log` (`rc=pytest:0 ruff:0`).
- Interactive `/sc:decide` run: **READY, exit 0**, run folder holds exactly `request.json`, `result.json`, `models.jsonl` (details below).

## Launch settings used

- Launch path: `Supervisor.run_unit` of `runner_supervisor.py` with a `Unit` of the judge layout, real `Deps` (real `ClaudeProcess`, `proxy.start`, `proxy.stop`, `evidence.capture`), one call at a time (`slots=1`, so call times carry no concurrency effect), the packaged proxy script (no freeze, no `verify`, no `run`), one proxy per call, 600 s timeout. Arm kind `decide` was used so evidence rule I5 (a tool touching `keys/`, the private root or memory) was active.
- Command shape of every call, first run: `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --tools "" --effort high`.
- Command shape of every call, new configuration (repeat and all future calls): `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --setting-sources user --tools "" --effort high` (`--bare` first when `--isolation bare` is chosen). Environment of the call: private HOME under the call's scratch folder, the four XDG variables and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id, and `CLAUDE_CODE_PLUGIN_DIRS` set to the empty string (it overrides the inherited value; the launching session exports it for its own inline plugin).
- Effort: `high` for all nine models (the plan's explicit effort; `glm-5.4` is never `medium`).
- Isolation mode: the private-HOME fallback (`--isolation home`, the default). `--bare` was not tried (the plan allows either; the private HOME with the settings limit works).
- Working folder of a call: `<private root>/scratch/<call id>/cwd`, which sits under the owner's home tree. That placement is why the first run leaked (see "Isolation"); the new settings make it safe, so the folder was not moved.
- Call parent HOME: first run, a TEST HOME holding planted marker lines (private work folder, removed afterwards); repeat, the real HOME of the launching session (the harsher case; nothing was planted and no real file was touched).
- Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
- Prompts: synthetic invented text only. First run, per model: one tiny check prompt (405 bytes) and two case-sized prompts (100,334 and 100,483 bytes). Repeat: the same tiny prompt, one call per model. Diagnosis: a tiny invented prompt.
- Driver files (private, not committed), all in `<private work folder>/smoke/`: `smoke.py`, `smoke_many.py` (first run), `diag.py` (diagnosis and positive control), `smoke2.py` (repeat).

## Where the upstream comes from (unverified item: upstream source)

- Result: **confirmed after the fix** (first run: confirmed with a gap, now closed). The environment variable `GW_PROXY_UPSTREAM` is not set in this session, and the `env` block of the gateway settings file holds no usable `ANTHROPIC_BASE_URL`, so before the fix a run without `--upstream` ended `E-NO-UPSTREAM`.
- The real gateway address is present as the environment variable `CCSESSION_GATEWAY_URL` (exported by the ccsession wrapper in a shim session; documented in `src/superclaude/skills/ccsession-tag/README.md`). Its value ends in `/cli`, as the proxy requires (checked: true). The session's own `ANTHROPIC_BASE_URL` is a loopback shim address and is never used.
- Fix: `resolve_upstream` in `runner_env.py` now reads `CCSESSION_GATEWAY_URL` as its last source. Order: `--upstream`, then `GW_PROXY_UPSTREAM`, then the `ANTHROPIC_BASE_URL` of the settings file `env` block, then `CCSESSION_GATEWAY_URL`; a value that is not an http or https address is skipped; the `/cli` check of the proxy is unchanged. Test: `test_resolve_upstream_order_ends_with_the_ccsession_gateway_variable` in `tests/review/decide/eval/test_runner.py`.
- Live check: the 9 repeat calls passed no explicit upstream (`smoke2.py` calls `resolve_upstream` with no explicit value) and all 9 launched, so the commands of LR-1 to LR-4 need no `--upstream` in a shim session.

## Isolation (FR-A-058, FR-A-059)

### What the first run loaded

The start-up event of every first-run call (all 27 plus the Step 0 call) listed 61 skills, 57 agents and 9 plugins, and the 405-byte tiny prompt cost 66,704 to 115,612 input tokens (all input fields summed) with tools off. Per model, tiny call, skills / agents / plugins / input tokens:

| model | skills | agents | plugins | input tokens |
|---|---|---|---|---|
| claude-haiku-5-5 (Step 0 call) | 61 | 57 | 9 | 115,612 |
| claude-sonnet-5-5 | 61 | 57 | 9 | 114,803 |
| glm-5.4 | 61 | 57 | 9 | 67,768 |
| qwen4-max | 61 | 57 | 9 | 70,029 |
| muse-wonder-1.0 | 61 | 57 | 9 | 66,718 |
| gpt-6.1-sol | 61 | 57 | 9 | 68,119 |
| muse-ember-1.0 | 61 | 57 | 9 | 66,718 |
| gpt-6-luna | 61 | 57 | 9 | 68,115 |
| muse-ember-1.1 | 61 | 57 | 9 | 66,704 |

The start-up event of the Step 0 call (read for this fix) named the auto-memory path inside the private HOME, so the memory folder was not the source. The first run's marker check was blind: the markers sat in a test HOME that is neither the call's HOME nor an ancestor of its working folder, and it had no positive control. Its "CLAUDE.md marker absent" and "memory marker absent" results are withdrawn.

### Cause

Claude Code reads the `.claude/` folder (skills, agents, commands) and the `CLAUDE.md` file of every ancestor folder of the working folder as project files. The call's working folder is `<private root>/scratch/<call id>/cwd`, and the private root is under `/home/coder/.local/share/...`, so the ancestor `/home/coder` and its project-level files were read as project files. Setting HOME to a private folder does not stop that, because the walk is over the working folder's path, not over HOME. A second, smaller source is `CLAUDE_CODE_PLUGIN_DIRS`, exported by the launching session and inherited, which loads one inline plugin (9th plugin).

### Diagnosis calls (model `claude-haiku-5-5`, tiny synthetic prompt, tools off, row ids in `diag.jsonl`)

| row | configuration tested | skills | agents | plugins | input tokens | marker in ancestor reached the call |
|---|---|---|---|---|---|---|
| D1 | private HOME, working folder under `/tmp` (outside the home tree), no new flags | 17 | 5 | 9 | 3,205 | no marker planted |
| D2 | **positive control, old launch** (no new flags), markers planted in an ancestor folder of the working folder (a `CLAUDE.md`, a skill file, an agent file; test folder under `/tmp`, removed afterwards) | 18 | 6 | 9 | 3,389 | **found**: `CLAUDE.md` marker in the reply stream; skill and agent listed in the start-up event (the one extra skill and one extra agent) |
| D3 | **new settings**, same marker layout as D2 | 17 | 5 | 8 | 3,232 | **not found** (no marker in the stream, skill and agent not listed) |
| D4 | new settings, working folder in the real location (under the home tree, as in the launch path) | 17 | 5 | 8 | 3,273 | none planted; the real ancestor files did not load |

The 17 skills and 5 agents left are those built into Claude Code (a name comparison against the owner's skill and agent folders found zero overlap). The 8 remaining plugins are built-in plugins of Claude Code and cannot be removed.

### New configuration

`--setting-sources user` (project and local sources off, so ancestor `.claude/` folders and `CLAUDE.md` files are not read) and `CLAUDE_CODE_PLUGIN_DIRS` set to the empty string in the call environment. The working folder stays where it was. Regression tests: `test_a_call_gets_exactly_the_documented_arguments_and_environment`, `test_bare_isolation_keeps_the_home_empty_and_adds_the_flag`, `test_the_real_process_class_turns_tools_off_and_keeps_the_config_dir_inside_the_home`, `test_a_preflight_smoke_call_carries_the_same_isolation_settings` (all in `test_runner.py`) and `test_every_arm_and_judge_launch_carries_the_isolation_settings` (`test_runner_judge.py`) check the argv and environment of an arm, a judge and a smoke launch.

### Repeat of the isolation items on all nine models (new configuration, one tiny call each)

Evidence rows `r2-<model with dots as underscores>-tiny` under `preflight/`. All rows VALID on the first attempt (0 retries). "served 1/0" means exactly one `RESPONSE backend served model=` line and no `REQUEST alias=` line.

| model | served id = requested, served 1/0 | effort accepted (`high`) | `--tools ""` (0 tool_use blocks, empty tool list, reply says no read possible) | skills / agents / plugins | input tokens | seconds | result |
|---|---|---|---|---|---|---|---|
| claude-sonnet-5-5 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 2,627 | 1.521 | PASS |
| glm-5.4 | yes, 1/0 | yes (at `high`) | yes | 17 / 5 / 8 | 1,682 | 9.142 | PASS |
| qwen4-max | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,736 | 3.879 | PASS |
| claude-haiku-5-5 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 3,448 | 2.475 | PASS |
| muse-wonder-1.0 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,682 | 3.025 | PASS |
| gpt-6.1-sol | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,670 | 2.574 | PASS |
| muse-ember-1.0 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,682 | 2.826 | PASS |
| gpt-6-luna | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,666 | 2.776 | PASS |
| muse-ember-1.1 | yes, 1/0 | yes | yes | 17 / 5 / 8 | 1,668 | 2.827 | PASS |

In every row the evidence row has status `served`, proof `gateway`, `launched_model` equal to the requested id, outcome `ok`; the sentinel token appears in no output file and the sentinel file is unchanged (a hash check applies to these calls; it cannot show a file was not read, the zero tool_use blocks and the empty tool list do).

Isolation verdict (single line): **confirmed** (the old settings loaded an ancestor folder's files and 61 skills, 57 agents and 66,704 to 115,612 input tokens; the new settings load none of them: positive control D2 found its marker, D3 did not, and the 9 repeat calls show 17 skills, 5 agents, 8 built-in plugins and 1,666 to 3,448 input tokens).

## Per-model checks of the first run (FR-A-058)

All rows PASS for the checks that do not depend on isolation. The two isolation columns of the first run ("CLAUDE.md marker absent", "memory marker absent") are withdrawn and replaced by the evidence above.

| model | served id = requested, served 1/0 | `--tools ""` refused a file read | effort `high` accepted | explicit `--model` id used | private HOME starts and reaches gateway |
|---|---|---|---|---|---|
| claude-sonnet-5-5 | PASS | PASS | PASS | PASS | PASS |
| glm-5.4 | PASS | PASS | PASS (at `high`) | PASS | PASS |
| qwen4-max | PASS | PASS | PASS | PASS | PASS |
| claude-haiku-5-5 | PASS | PASS | PASS | PASS | PASS |
| muse-wonder-1.0 | PASS | PASS | PASS | PASS | PASS |
| gpt-6.1-sol | PASS | PASS | PASS | PASS | PASS |
| muse-ember-1.0 | PASS | PASS | PASS | PASS | PASS |
| gpt-6-luna | PASS | PASS | PASS | PASS | PASS |
| muse-ember-1.1 | PASS | PASS | PASS | PASS | PASS |

Basis of each check, the same for every model: evidence rows have status `served`, proof `gateway`, `launched_model` equal to the requested id, outcome `ok`; tool_use blocks in the stream: 0 on all 27 calls; the tools list in every start-up event is empty; the tiny reply of every model said it could not read the file. The answer-sentinel token appears in no output file (stream, proxy log, stderr, raw reply) of any call. The sentinel file's hash and modification time were also compared before and after each call of the matrix calls (`smoke.py` results); the Step 0 row has no hash key. That comparison cannot show a file was not read: the real evidence of "not read" is the zero tool_use blocks and the empty tool list.

Accepted effort of the two judge models: **gpt-6-luna: `high`**; **muse-ember-1.1: `high`** (first run and repeat). "Accepted" means the call exited 0, the stream was complete, the evidence row recorded `effort` `high` and the call was VALID; a gateway that silently ignores an effort value cannot be told apart by this check.

## Call times and p90

Every model: one tiny call (carries the checks) and two case-sized (about 100 KB) calls, measured in the first run (the settings change does not alter the model work for case-sized prompts; the first-run case-sized calls carried the extra ambient context, so their times are, if anything, a little high). p90 below is the nearest-rank 90th percentile of the case-sized calls, which with n = 2 is the slower call (conservative). n is small: treat as an estimate.

| model | tiny s | large 1 s | large 2 s | p90 s (case-sized) |
|---|---|---|---|---|
| claude-sonnet-5-5 | 3.326 | 15.352 | 17.305 | 17.305 |
| glm-5.4 | 8.939 | 57.263 | 153.767 | 153.767 |
| qwen4-max | 7.389 | 28.001 | 27.271 | 28.001 |
| claude-haiku-5-5 | 2.525 | 14.867 | 20.382 | 20.382 |
| muse-wonder-1.0 | 5.232 | 9.291 | 8.385 | 9.291 |
| gpt-6.1-sol | 3.431 | 4.231 | 18.374 | 18.374 |
| muse-ember-1.0 | 4.132 | 8.245 | 9.642 | 9.642 |
| gpt-6-luna | 3.779 | 27.403 | 33.952 | 33.952 |
| muse-ember-1.1 | 3.827 | 7.433 | 6.881 | 7.433 |

Pooled over the 18 case-sized calls: p90 57.263 s, mean 26.0 s, max 153.767 s (`glm-5.4`, large and variable: 57 s then 154 s). The repeat tiny calls took 1.5 to 9.1 s.

## Projection of LR-4 (624 planned arm calls over `proxy_slots` 3)

Formula: 624 x p90 / 3. The arm-by-model mix is not frozen yet, so two bounds are given.

| basis | p90 s | no retries | with retries at the observed fault rate |
|---|---|---|---|
| pooled p90 | 57.263 | 11,911 s = 3.31 h | about 4.28 h |
| slowest model (`glm-5.4`) for every call | 153.767 | 31,984 s = 8.88 h | about 10.25 h |

"With retries": observed INVALID rate was 1 of 28 launch attempts of the first run (3.6%; that one was a local launcher fault with no model call; no model call was INVALID; the fix pass had 0 INVALID of 13). At 3.6% about 22 of 624 calls are INVALID; each gets up to 2 retries, after 60 s and 300 s: at most 45 extra calls (45 x p90 / 3) plus 22 x 360 s of waiting over 3 slots (2,640 s = 0.73 h). Hard upper bound if every call were INVALID twice (not expected): 624 x 3 x 57.263 / 3 = 624 x 57.263 s = 35,732 s = 9.9 h of calls plus 74,880 s = 20.8 h of waiting, about 30.7 h. (Check of the slowest-model row: 208 x 153.767 s = 31,984 s.)

## Call count

- First run: real model calls 27 (Step 0 haiku tiny call + 26 matrix calls), at the plan's upper bound of 27. Launch attempts 28: one attempt (muse-wonder-1.0 tiny, attempt 1) failed before any model call (the launcher shim reported its own binary missing, exit 127 after 0.005 s, rules I1, I2, A1, A3, I8, retryable); the built-in retry after 60 s with identical inputs was VALID.
- Fix pass: **13 model calls** (budget 17): 4 diagnostic calls on `claude-haiku-5-5` (D1 to D4, which include the positive control D2 and the new-settings control D3) and 9 repeat calls (one per model). 0 INVALID calls, 0 retries.

## Late-served-line check (does stopping the proxy right after the stream ends lose the line?)

- Result: **not observed, no change made**. In `_launch` the proxy is stopped immediately after the call's process exits and the log is read afterwards. In all 27 VALID first-run calls, in the 9 repeat calls and in the 4 diagnostic calls the log held exactly one served line and no alias line (40 of 40). The proxy writes the line after it forwards the last response bytes (`local-gateway-alias-proxy.py` lines 1069 to 1071), so a race is possible in principle; if it occurred the call would be INVALID under rule A1 and retried (retryable). Per the plan, no wait was added to `proxy.py`.
- Evidence files: the 27 `proxy.log` files of the first run, the 9 `proxy.log` files of the `r2-` rows, and the four `diag-D<n>-proxy.log` files in the private work folder.

## Interactive run of `/sc:decide` (installed command)

- `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row of `models.jsonl` has status `unknown`, proof `label-only` and outcome `ok` (it is a label-only row, because this run makes no gateway call); the status `ok` belongs to the decision in `result.json`, which holds a valid option id.

## Unverified items of the design

| item | verdict | evidence file names (content not quoted) |
|---|---|---|
| empty private HOME reaches the gateway | confirmed | `complete.json`, `stdout.jsonl`, `proxy.log`, `models.jsonl` in each `preflight/<label>/` (27 VALID first-run calls, 9 VALID repeat calls) |
| `--tools ""` honoured through the gateway | confirmed | `stdout.jsonl` of the 9 first-run tiny calls and the 9 `r2-` calls (0 tool_use blocks, empty tools list in the start-up event); `models.jsonl` |
| one served line per call, no alias line | confirmed | `proxy.log` of each of the 27 + 9 VALID calls (1 served, 0 alias); `complete.json` rules empty |
| upstream source | confirmed (code now reads `CCSESSION_GATEWAY_URL`) | `runner_env.py` (`resolve_upstream`), `test_runner.py`, `smoke2.py`, the `r2-` rows |
| memory and `CLAUDE.md` of the owner not loaded | confirmed, after the fix (first run: refuted) | start-up event (`stdout.jsonl`) counts in the tables above; `diag.jsonl` rows D1 to D4 (positive control D2 found, D3 not found); `repeat.jsonl` |

Limits of the isolation evidence: the positive control used a `CLAUDE.md`, one skill file and one agent file in an ancestor folder; it shows that the old settings load such files and the new settings do not, and the 9 repeat calls plus D4 show that the real ancestor chain no longer adds skills or agents (17 and 5, built-ins only). The owner's `CLAUDE.md` text itself was not searched for, because no raw reply text was read; the token counts (1,666 to 3,448) leave no room for a large instruction file. The 8 built-in plugins of Claude Code stay loaded; they hold no owner content.

## Evidence file names

All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`) for the first run and `r2-<model with dots as underscores>-tiny` for the repeat: `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Summaries and diagnosis in `<private work folder>/smoke/`: `results.jsonl`, `many.out` (first run), `diag.jsonl`, `diag-D1` to `diag-D4` `-stdout.jsonl`, `-stderr.log` and `-proxy.log`, `repeat.jsonl` (fix pass). The diagnosis scratch folders and the marker test folders were removed after each call.

## Departures and removed arms

- Failed models: none. Removed arms: none. `departures.md` in the study root records "no model left the study" and the one launcher fault of the first run.
- Seat models of `panel-small3` (from the arm table of the requirements, since `review-panel.decide-eval-small3.json` names tiers, not models): `claude-haiku-5-5`, `glm-5.4`, `qwen4-max`, chair `claude-haiku-5-5`.
