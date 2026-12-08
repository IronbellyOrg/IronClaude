## Summary

Part 2 of #915. It settles by live test whether an Agent call can carry a ccsession id, records the supported route, re-checks what pull request #935 documented about that route, and runs a small role-eval pilot of four models with the proxy log's served-model line as proof.

- **Per-call Agent `model`: no.** `Agent(model: "claude-gw-tier2")` is refused at run time with `InputValidationError ... expected one of "sonnet"|"opus"|"haiku"|"fable"` (2026-11-30). Per-call IDs stay alias-only.
- **Agent files: yes.** `model: <tier id or named id>` in `.claude/agents/<name>.md`, then `Agent(subagent_type=...)` with no `model`. The type is listed from the turn after the file is written, and always in a session started after it exists (a same-turn call said "not found"). The earlier pilot's "not found" results may have been this timing; what caused them was not established.
- **Served model proved by the gateway's own record.** For each named request the proxy log shows `REQUEST alias=<id> -> real=<native>` and then `RESPONSE backend served model=<native>`; for a model that belongs to a tier it also shows a `TIER ...` line. This includes a `[1m]` id and a model in no tier (`muse-ember-1.0`, which has the `REQUEST` and served lines and no `TIER` line, as expected for a model outside every tier).
- **Pilot:** 4 models, one role (the Decide grader as a stand-in), one configuration, scored, every row valid in run 2. One run-1 row was INVALID because of my scorer's window; I fixed the window and reran the whole pilot.

## Proxy log evidence (run 2, `artifacts/pilot/run2/proxy-window.log`, local time = proxy clock)

```
2026-11-30T21:45:06 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-11-30T21:45:10 RESPONSE backend served model=gpt-6.1-sol
2026-11-30T21:45:10 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-11-30T21:45:23 REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra
2026-11-30T21:45:25 RESPONSE backend served model=gpt-6.1-terra
2026-11-30T21:45:25 TIER tier2b: T2bModel01 -> gpt-6.1-terra; answered status=200 count=0
2026-11-30T21:45:38 REQUEST alias=claude-gw-muse-wonder-1.0 -> real=muse-wonder-1.0
2026-11-30T21:45:45 RESPONSE backend served model=muse-wonder-1.0
2026-11-30T21:45:45 TIER tier2b: T2bModel04 -> muse-wonder-1.0; answered status=200 count=0
2026-11-30T21:46:13 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-11-30T21:46:21 RESPONSE backend served model=gpt-6.1-sol
2026-11-30T21:46:21 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-11-30T21:46:34 REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra
2026-11-30T21:46:38 RESPONSE backend served model=gpt-6.1-terra
2026-11-30T21:46:38 TIER tier2b: T2bModel01 -> gpt-6.1-terra; answered status=200 count=0
2026-11-30T21:46:49 REQUEST alias=claude-gw-muse-wonder-1.0 -> real=muse-wonder-1.0
2026-11-30T21:46:56 RESPONSE backend served model=muse-wonder-1.0
2026-11-30T21:46:56 TIER tier2b: T2bModel04 -> muse-wonder-1.0; answered status=200 count=0
2026-11-30T21:47:05 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
2026-11-30T21:47:07 RESPONSE backend served model=gpt-6.1-sol
2026-11-30T21:47:07 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
```

Each `REQUEST` is followed within seconds by `RESPONSE backend served model=<same native id>` (lines not shown here are in the file). The log has no request id and is shared with other sessions, so rows are matched by time order from one call at a time, requiring exactly one `REQUEST` line in each call's window. That is consistent evidence, not proof. The `sonnet` baseline has no `REQUEST` line and is attributed only.

## Pilot result (run 2)

| Model (requested ID) | Served in the log | Card A | Card B | Total of 18 |
|---|---|---|---|---|
| baseline `sonnet` | `claude-sonnet-5-5` (attributed) | 9 | 9 | 18 |
| `claude-gw-gpt-6.1-sol` | `gpt-6.1-sol` | 9 | 9 | 18 |
| `claude-gw-gpt-6.1-terra` | `gpt-6.1-terra` | 9 | 8 | 17 |
| `claude-gw-muse-wonder-1.0` | `muse-wonder-1.0` | 9 | 7 | 16 |

This is not a ranking: 8 scored calls, run 1 differed by one or two points, synthetic cards, and the Decide module (#917) is not built. A ninth call to `claude-gw-gpt-6.1-sol[1m]` was served by `gpt-6.1-sol`.

## Corrections to the route of pull request #935

The page `docs/reference/model-aliases.md` now carries a table of what changed, with the old wording, the new wording and the evidence file for each row (schema-only inference replaced by a real refusal; discovery condition added; "not proved" replaced by observed delivery; `[1m]` confirmed; excluded-tier acceptance observed once; policy and fact differ for a model in no tier; failover not retested).

## What changed

- `docs/reference/model-aliases.md` and the `ccsession-tag/MODEL-TIERS.md` paragraph that described the same route (no skill or command frontmatter, no agent files, no `review-tiers.default.json`, no proxy or launcher code).
- Owner decision of 2026-11-30 (Clay, relayed by the supervising session): an agent file may name a model that is in no tier. `tests/skills/test_model_alias_policy.py` now accepts the picker id of any gateway model in `src/superclaude/agents/` (a lowercase `claude-gw-` slug, with or without one `[1m]`); unknown tier-shaped names, image entries, malformed names, a doubled suffix, raw native ids and aliases outside the set still fail, skills, commands and the pinned agents are unchanged, and the docs say a model in no tier has no tier fallback chain.
- Evidence and pilot assets in the plan package `.dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/` (`artifacts/probe/`, `artifacts/pilot/`, ledger `progress.md`).

## Checks

`make lint`, `make verify-sync` (after `make sync-dev`; the ignored `.claude/` copies were stale) and `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_implement_launch_alias.py` (171 passed after the owner decision; 146 before it). The pilot scorer's self-check has 22 cases (`artifacts/t-pr960-selftest.log`; `artifacts/t1-selftest.log` is the earlier 18-case run kept as history).

## What is left of #915 (this is `Refs`, not `Fixes`)

- The Decide module as first consumer and the full model matrix: #917.
- Migrating production agents to ids: #916.
- (Decided 2026-11-30, done in this pull request: an agent file may name a model in no tier. The test cannot check that the gateway serves a given model, only the spelling of its picker id.)
- A per-call route does not exist on the current Agent tool; agent files are the route.

## Decided for this work (iteration 3)


Append this block, word for word, to `.dev/issues/915/issue-summary.md` in step 4 below.

- **Question:** (1) The route: can an Agent call carry a ccsession id; if not, the smallest route (env remap of the three aliases, generated agent files, or one `claude -p --model` process per eval role). Step 1 is a probe. (2) The policy-test change: which ids agent files and calls may name, and where the text `claude-gw-tier` may appear (`TIER_TEXT_ALLOWED`, test lines 38-44). (3) How failover and the served model are recorded: D4 says production accepts silent failover; D9 says an eval run stops when the served model differs. (4) The pilot: the first 3 or 4 models and few configurations (separate from Decide's own stage one). (5) Open residue: D1 does not say whether skills and commands may carry ids as well as agent files. Already answered by the owner on 2026-11-27: D1 (partial reversal of the alias-only rule), D3, D6, D7, D10, D11, D12, D13. **Decided:** The owner of this story does the probe first and records the route in the pull request. In the same pull request the policy test gets an allow-list rule that names the folders where tier ids and named ids may appear (agent files, `src/superclaude/cli/review/data/`, and the eval slot-map data), so 916, 917 and 487/489 follow one rule. The probe and the policy test are not headless work and can start now. The eval route that launches `claude -p` per role is built only if the owner confirms the headless hold does not cover it; until then the pilot uses the agent-file route only. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
- **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
- **Between people:** #915, #922 and #926 all edit MODEL-TIERS.md and review-tiers.default.json (same owner, Clay): one pull request or run in sequence; #926 records the check once.

Applied answer (2026-11-29, relayed from Clay): skills and commands stay alias-only; only agent files and the named data folders accept model IDs. Recommended answer applied, Clay can change it. Headless execution was not used. Owner direction of 2026-11-30: every model runs through the gateway, the proof is the proxy log's served-model line, "INVALID, unscored" is a failure, and the evidence goes in this pull request.

Refs #915

🤖 Generated with [Claude Code](https://claude.com/claude-code)
