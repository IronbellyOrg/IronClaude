# Allowed-files eval: probe notes (Task 6)

Status: probe 1 (shared log) was read and the runner corrected; probe 2 (one proxy and one log per call) ran and both rows are `served`. Nothing is open.

## Probe 1 (coordinator, 2026-12-22, shared proxy log)

Evidence is kept in `probe-1-shared-log/` (`probe/` is the script's own copy, which the second call overwrote; `probe-candidate/` and `probe-gold/` are the coordinator's copies). The coordinator's own note is `.dev/issues/1616/probe-results-coordinator.md`.

Observed headless JSON fields of `claude -p ... --output-format json` (both calls, exit 0):

- reply text: `result`; call status: `is_error`, `subtype`, `terminal_reason`, `num_turns` (11 and 9).
- tokens: `usage.input_tokens`, `usage.cache_creation_input_tokens`, `usage.cache_read_input_tokens`, `usage.output_tokens`. The gold call had `input_tokens` 14 and `cache_creation_input_tokens` 114218, so the runner counts cache creation as input (it is priced as input).
- cost reported by the client: `total_cost_usd` (0.31 and 1.38 USD); time reported by the client: `duration_ms` (23670 and 35594 ms; the runner's own clock read 27.2 and 39.4 s around the process).
- `modelUsage` is keyed by the requested picker id (`claude-gw-gpt-6.1-terra`, `claude-gw-tier1a`), so it never shows the served model.

Tool-limiting flag: `--tools Read,Grep,Glob` was accepted, the calls used tools (9 and 11 turns), `permission_denials` was empty. The output does not prove that the tool set was limited; no other flag was tried.

Route: a headless `claude -p` call reaches the proxy that `ANTHROPIC_BASE_URL` names (the candidate window holds 4 `REQUEST alias=claude-gw-gpt-6.1-terra` lines and 4 `RESPONSE ... served model=gpt-6.1-terra` lines). A tier id writes no `REQUEST` line (gold: 0 `REQUEST`, `TIER` lines instead).

Attribution finding (the reason both rows said `substituted`): `~/.cache/ccsession/proxy.log` is one log shared by every session of the workspace (about 20 workers). The candidate window held, besides its own 4 + 4 lines, 39 answered `TIER` lines and `RESPONSE` lines for claude-opus-5-5, claude-opus-5-6, claude-sonnet-5-5 and gpt-6.1-sol of other sessions. The gold window held 18 claude-opus-5-5, 4 claude-opus-5-6, 51 claude-sonnet-5-5 and 5 gpt-6.1-sol answers, none tied to the call. So probe 1 proves neither that the gold route is Opus nor that it is not.

Foreign or background `RESPONSE` lines appeared in both probe windows: yes.

## Correction made before the freeze (tests in `tests/skills/test_allowed_files_eval.py`)

1. Each call runs through its own proxy (`start_call_proxy`: the packaged `local-gateway-alias-proxy.py` on a free port, a new log file, an explicit gateway upstream, stopped after the call returns), and the client is pointed at it with `ANTHROPIC_BASE_URL` for that call only. Its log holds that call only. Logs go to `proxy-logs/<role>-<model>-<case>-<attempt>.log` (probe: `probe-<role>/proxy.log`).
2. Attribution rule as corrected: `served` needs the request line (`REQUEST alias=<picker id>`, or for a tier id a `TIER <tier>: <slot> -> <native>; answered` line naming the expected native model), at least one `RESPONSE ... served model=` line and every `RESPONSE` line naming the expected native model, all in the call's own isolated log. Any other model in the isolated log is `substituted`: a gold row is accepted only when its isolated log shows no non-Opus answer, so a tier that fell back to another model is rejected and rerun as a new attempt. On the shared log (`--shared-log`, for rehearsal only) a foreign line that names another model makes the row `unknown` and never `substituted`; the shared log still cannot prove attribution, because a foreign request line for the same picker id with foreign answers that name the expected model can make a row `served` (a test pins this limit), so it is never used for a frozen eval.
3. Each probe role writes its own folder (`probe-candidate/`, `probe-gold/`) so the second never overwrites the first.
4. The gateway is the one behind this session's own proxy (`CCSESSION_GATEWAY_URL`, or `--upstream`, or `GW_PROXY_UPSTREAM`); the session's own `ANTHROPIC_BASE_URL` is never used, and the script prints no gateway address. The proxy itself prints the address once in its start line, so `stop_call_proxy` replaces it by `<gateway>` in the call's `proxy.log` and `proxy.log.stderr` when the call ends (tested); the two probe 2 folders had that line, so the same redaction was applied to their `proxy.log.stderr` files by hand-run script after the review found it (nothing else in them changed). That gateway is a cleartext `http` address on another host, which the script refuses unless the person running it passes `--allow-cleartext-upstream` (the workspace's own proxy already forwards to it).

## Probe 2 (coordinator, 2026-12-22, one proxy and one log per call)

The coordinator ran both corrected commands once, with `--allow-cleartext-upstream`, on the owner's word "1616 run both with flag" (2026-12-22 chat). Both exit 0. Files: `probe-candidate/` and `probe-gold/` (`row.json`, `raw.json`, `reply.md`, `proxy.log`, a copy `proxy-window.log`, and the proxy's own `proxy.log.lock` and `proxy.log.stderr`).

| Probe | Row status | Served native model | `REQUEST` lines | `TIER ... answered` lines | `RESPONSE` lines | Seconds (own clock / client) | Client cost (USD) | Tool turns |
|---|---|---|---|---|---|---|---|---|
| candidate, `claude-gw-gpt-6.1-terra` | served | gpt-6.1-terra | 3 | 3 (tier2b, slot T2bModel01 -> gpt-6.1-terra) | 3 | 22.6 / 18.6 | 0.27 | 9 |
| gold, `claude-gw-tier1a` | served | claude-opus-5-5 | 0 | 5 (tier1a, slot T1aModel01 -> claude-opus-5-5) | 5 | 29.7 / 26.0 | 1.29 | 7 |

- The native model that answered the gold probe is `claude-opus-5-5`: all 5 of its `RESPONSE` lines and all 5 `TIER` lines name it. The gold route is usable.
- Foreign or background `RESPONSE` lines in an isolated log: none. The candidate log holds 9 lines (3 + 3 + 3) and the gold log 10 lines (5 + 5), all the call's own.
- The line counts are proxied requests, not turns (9 and 7 turns, 3 and 5 requests): a turn can be served without a new proxied request.
- Both probe replies parse (`check` ok) and name the same files for the rename of `SCOPE_NOTE`; the gold reply gives search hits with line numbers, the candidate a shorter reason. Nothing is scored here.
- No further adapter correction is needed: the fields, the flag and the route are settled as listed above.

## Probe 3: the served model names of five candidates (Task 7, before the freeze)

The coordinator ran five more isolated probes (`--probe-tag <model>`, folders `probe-candidate-<model>/`) on the owner's word "1616 - yes" (2026-12-23 chat) to learn the name that the proxy log gives for each candidate. All exit 0, no gateway address in any file (checked).

| Candidate | Row status | Served native model | Answered lines | Tool turns | Seconds |
|---|---|---|---|---|---|
| claude-gw-qwen4-max | served | qwen4-max | 7 | 15 | 79.8 |
| claude-gw-muse-wonder-1.0 | served | muse-wonder-1.0 | 8 | 25 | 36.3 |
| claude-gw-gpt-6-luna | served | gpt-6-luna | 3 | 5 | 21.9 |
| claude-gw-muse-ember-1.1 | served | muse-ember-1.1 | 5 | 17 | 21.8 |
| claude-gw-grok-4.7 | substituted | grok-4.7-build | 16 | 54 | 118.4 |

`grok-4.7` is served under the name `grok-4.7-build`, so `models.json` names `grok-4.7-build` as its expected native id (the guessed name `grok-4.7` would have made all seven rows INVALID). The other four names matched. `claude-gw-gpt-6.1-sol` and `claude-gw-glm-5.4` were not probed: both native names (`gpt-6.1-sol`, `glm-5.4`) appear as served models in the shared proxy log; a mismatch would show as INVALID rows in Task 9.

Cost by the frozen price table for these probe calls (tokens from `row.json`): qwen4-max 0.12 USD, muse-wonder-1.0 0.00 (subscription), gpt-6-luna 0.005, muse-ember-1.1 0.005, grok-4.7 0.60, terra 0.05, gold (Opus) 0.53. The client's own cost estimate (`total_cost_usd`) is much higher (0.26 to 1.38 USD per probe) and is not used for the comparison.

## Hooks could not run (Task 7)

`uv run pre-commit --version` fails in this checkout ("Failed to spawn: `pre-commit`: No such file or directory"), so the double run of the repository hooks on `refs/allowed-files.md`, the two scripts and `pyproject.toml` was not done. What was done instead, by hand: the pinned ruff of the `ruff-format` hook (`scripts/ruff.sh format --check --force-exclude`, ruff 0.17.7 from `.ruff-version`) reports the finder reference, both scripts and the three test files already formatted; `uv run ruff check src tests/skills` passes; the four JSON inputs parse, end with exactly one newline and have no trailing whitespace; the `detect-secrets` hook excludes `.dev/` by its baseline filter; `markdownlint` and the other hooks were not run.

## Known limit

The eval runs each model as a headless main session (a `claude -p` call with the tools Read, Grep and Glob), while in production the finder runs as an agent-file subagent with a different system prompt and hooks, so cost, time and accuracy may differ in production.
