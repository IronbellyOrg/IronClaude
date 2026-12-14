---
title: "SPEC: model ids in agent calls and agent files (architect variant)"
variant: 1-sonnet-architect
lens: architect (maintainability, extension points, one source of truth, reversibility)
parent_issue: 915
sub_issue: 916
date: 2026-11-27
status: draft for adversarial merge
---

# SPEC: model ids in agent calls and agent files

Sections are appended one at a time below.

## 0. Summary and evidence marks

Bottom line, in six sentences:

1. The Agent call itself cannot carry a ccsession id. A real call today was refused by the tool's input check (enum of `sonnet|opus|haiku|fable`). Issue 915's title promise is therefore met through other routes, not through that parameter.
2. The smallest supported route is one `claude -p --model <id>` process per role (code already exists in `src/superclaude/cli/pipeline/process.py`, see codebase-context.md section 3). Fallbacks are generated agent files outside `src` (for roles that must be subagents), then `CLAUDE_CODE_SUBAGENT_MODEL` (for one-model-per-session cells).
3. Failover is finished and cannot be turned off. A named id means "this model first, then the rest of its best tier", so every eval row must record requested versus served, and a served model that differs makes the row INVALID.
4. The policy test needs two small edits (checks 1 and 2) and two unchanged checks (3 and 4), plus new invariants driven by one maintained catalog file.
5. Start with 4 models and 8 configuration cells, 24 runs, about 720 calls. No Opus.
6. Build three small things (catalog, role map, resolver) and one record format. Do not build the generator, the hook, or the run-id join yet.

Evidence marks used in this file:
- PROVEN: observed in the probe today, or read by me from a file in this session (path and line given).
- CITED: taken from an enrichment file or the risk evaluation, not re-read by me. The source file is named.
- UNVERIFIED: not tested or not read. Each one has a test in section 7 or an owner question in section 8.

Assumptions:
- A1. Access to all tier models is granted to the person running the evals (brief constraint).
- A2. The proxy log default path is `~/.cache/ccsession/proxy.log` (CITED, failover-research.md section d).
- A3. The installed Claude Code build in this workspace is the one the probe used. The build number was not recorded in the probe (UNVERIFIED); the re-test in T1 must record `claude --version`.
- A4. The "30 calls per five-card Decide run" figure comes from the risk evaluation (CITED, model-alias-risk-evaluation.md risk 7, which points to spec section 13, not re-read).

## 1. Design stance (architect lens)

Principles that every requirement below follows:

- P1. One source of truth. A model id is written once, in a data file. Agent files, skills, Python code and Markdown prose point at a role or an alias, never repeat an id.
- P2. One entry point for every user. A human, a skill and a Python caller all ask the same resolver the same question ("which model for role X, by which route, with what fallback rule?") and get the same answer.
- P3. Fail closed on unknowns. An id that is not on the catalog is refused by a test, and a model that is not served stops a run. No silent alias fallback.
- P4. Small reversible steps. Each step in section 3 is one pull request that can be reverted alone and leaves the alias-only default working.
- P5. Build only what the first eval needs. Extension points are named (a `route` field, a `schema` version) but not filled in.

The three artifacts (names are proposals; the owner or implementer can rename):

| Artifact | What it holds | Who reads it |
|---|---|---|
| Model catalog (`model-catalog.json`) | Every id that may be named: kind (alias, tier, named, native), family, window, effort note, status, `eval_only`, and the recorded fallback rule | policy test, resolver, humans |
| Role map (`model-roles.json`) | Role name to catalog id plus route, for all 50 agents and the engine roles; default value `inherit` | resolver, install step (later) |
| Resolver (`superclaude models resolve`, `check`, `record`, plus a Python function with the same three verbs) | Resolves a role to a launcher spec, preflights access, writes the run record | humans, skills, agents, eval runner, review engine |

Location: the existing engine data folder `src/superclaude/cli/review/data/` is already on the tier-text allow-list (test lines 38-44) and holds the tier file, so it is the cheapest home. Cost: the tier file has a strict schema (`TIERS_SCHEMA`, panel.py:26 per codebase-context.md section 5), so the catalog must be a sibling file, not new keys in `review-tiers.default.json`. Whether a new `src/superclaude/cli/models/` package name is free is UNVERIFIED (my glob listed files only, not folders).

## 2. Question 1: Failover (what exists, what changes)

### 2.1 Status table (all rows CITED from failover-research.md unless marked)

| Item | Status | Evidence |
|---|---|---|
| Server-error retry; third consecutive failure parks the model, park 5 min doubling to 60 min | FINISHED | Issue 392 closed 2026-11-10, PR 481 |
| Out-of-usage errors switch at once, park for `Retry-After` else 3600 s | FINISHED | Same; proxy `SWITCH_RULES` |
| Named id resolves through `named_fallback`: requested model first, then the rest of its best tier | FINISHED | Issue 392 section C; README lines 654-660 |
| Image-rejecting model skipped per request, not parked | FINISHED | Issue 737, PR 738 |
| Effort-rejecting model skipped per request, not parked | FINISHED | Issue 517, PR 865 |
| Setting that turns failover off | NOT FOUND | Only `CCSESSION_TIERS=0` turns tier mode off for the whole launch; Coder env defaults not read, UNVERIFIED |
| Served model logged (`RESPONSE backend served model=`, `TIER ... answered`) | FINISHED | Proxy lines 1048 and 884-886 |
| Requested versus served joined to a run id | NOT STARTED | `audit()` takes no run id; issue 489 lists it as future work |
| Model-policy hook (546, 551) | NOT STARTED, dropped | Both closed not planned |
| Anything in progress | NONE FOUND | Issue 489 (open) has not run its live probe; 915 and 916 are open and unstarted |
| Fallback table for today's lists | UNVERIFIED | The code reads `ccsession-models.json` at run time; issue 392's table is an example |

### 2.2 How failover changes which model serves a named id

- A named id is not a pin. The same walk as a tier request applies, with shared failure counts and parks across sessions on one proxy process.
- Consequence for Sonnet 5.5: it sits first in tier1b and second in tier1a, so the best tier by list position is tier1b (data CITED from codebase-context.md section 5, review-tiers file, which may differ from `ccsession-models.json`, UNVERIFIED). Its fallbacks would be gpt-6.1-sol then muse-wonder-full-1.0, not Opus. This matters for the never-Opus rule and must be confirmed by the T6 preflight.
- A model in no tier the role may use goes through unchanged with no failover (README line 658, CITED). That case surfaces as an upstream error, which is the only "not served" signal the proxy gives (see section 4).

### 2.3 Requirements

- FR-001. The catalog records, for every `named` entry, a `failover` field with value `on` (today's only behaviour) and an `expected_fallback` list computed from `ccsession-models.json` at the time of the last check, plus the `checked_on` date. The field exists so a future no-failover switch (not found today) has a place to land.
- FR-002. The run record (`model-run-record/1`) holds, per call or per cell: `run_id`, `cell`, `role`, `requested_id`, `route`, `launched_value`, `started_at`, `ended_at`, `served_models` (list, from the proxy log slice), `served_status` (`SERVED`, `SUBSTITUTED`, `UNKNOWN`), `parks_seen`, `catalog_digest`, `tiers_file_version`.
- FR-003. In strict mode (all evals) a row whose `served_status` is not `SERVED` is marked INVALID and is excluded from scoring. In production mode substitution is recorded but does not stop the work, because tier failover is the designed behaviour.
- FR-004. Join rule until the proxy writes a run id: the eval runs one cell at a time, the runner takes the proxy log lines between `started_at` and `ended_at`, and filters to `TIER ... answered` and `RESPONSE ... served model=` lines. The record flags `contaminated: true` if the slice holds a served model that is not in the cell's expected set, since one proxy process serves every session on its port (CITED).
- FR-005. Preferred join (UNVERIFIED that it works): the eval runner starts its own proxy on a separate `GW_PROXY_PORT` with its own `GW_PROXY_LOGFILE`, which removes contamination. T8 tests it. If it fails, FR-004 stands.
- FR-006. The served model name the backend reports may not equal the requested id (the log reports the backend's own name, CITED). The resolver maps requested ids to backend names with the same sanitizer the proxy uses (`gateway_alias`, models.py:336-338, CITED). A name that cannot be mapped gives `UNKNOWN`, never `SERVED`.
- NFR-001. The log parser is a pure function over text lines, covered by a unit test with canned lines (no network, no live proxy), so CI stays deterministic.
- NFR-002. No requirement here changes the proxy. It lives in `ccsession-tag`, which the policy test calls read-only (test lines 38-41).

## 3. Question 2: Alias-policy test impact and migration order

### 3.1 The four checks (PROVEN: re-read test file lines cited)

| Check | Test lines | Fails today for | Change |
|---|---|---|---|
| 1 Frontmatter alias | 83-101 | Any `model:` that is not in `ALIASES` (line 24) and not an exact pin (lines 29-33, 95-98). A named id, a tier id in a non-pin agent, or `claude-sonnet-5-5` | Widen: allowed = `ALIASES` union catalog ids with `status: maintained`. Keep the exact-pin rule for the three issue workers |
| 2 Tier-text allow-list | 104-119 | Text `claude-gw-tier` anywhere under agents, commands, skills, cli, hooks, core outside `TIER_TEXT_ALLOWED` (lines 38-44). A tier id in a non-pin agent fails checks 1 and 2 | Narrow the scan: drop frontmatter `model:` lines before scanning (check 1 governs them now). Add the catalog and role map files to `TIER_TEXT_ALLOWED` if they sit outside `cli/review/data/` |
| 3 Python full-id constant | 139-161 | A non-docstring string constant matching `^claude-(opus|sonnet|haiku|fable)-\d` (line 52) in any src `.py` except ccsession-tag | Unchanged. It now enforces "ids live in data files, not code", which is the point of P1 |
| 4 Markdown `--model` full id | 164-173 | A line with `--model(s) claude-<family>-<digit>` (lines 53-55) in agents, commands, skills Markdown | Unchanged for now. A `claude-gw-*` id never matched it. Add new invariant N6 for the gateway form |

Other tests that move with 916 batches (PROVEN names, CITED behaviour from codebase-context.md section 2): `test_cleanup_audit_docs_match_the_audit_scanner_pin` (audit-scanner must stay `sonnet`), `test_reflect_default_model_is_an_alias` (`_DEFAULT_MODEL` must be in `ALIASES`), `test_issue_worker_allow_list_entries_exist`. None changes in the first steps.

### 3.2 Allow-list change

- `ISSUE_WORKER_PINS` stays as is (three tier pins, exact match). Their ids also become catalog entries of kind `tier`.
- `TIER_TEXT_ALLOWED` gains the catalog and role map paths only if they live outside `cli/review/data/`.
- `RESIDUAL_FULL_IDS` (line 48) stays empty. A new `CATALOG_NATIVE_IDS` is not needed: native ids live in the JSON catalog, which check 3 does not read.

### 3.3 New invariants (new test file, for example `tests/skills/test_model_catalog.py`)

- N1. Every id in an agent, skill or command frontmatter is an alias, `inherit`, or a catalog id.
- N2. Every catalog entry of kind `named` has `failover`, `expected_fallback` and `checked_on`; every id in `expected_fallback` is itself a catalog id.
- N3. No dated Anthropic id anywhere in the catalog, role map, frontmatter or Markdown. Pattern: `claude-(opus|sonnet|haiku|fable)-[0-9-]*[0-9]{8}`. Undated native ids such as `claude-sonnet-5-5` are allowed only as catalog entries of kind `native` (owner decision D4).
- N4. Every role in the role map points at a catalog id or an alias. No dangling reference.
- N5. Never default to Opus: no role maps to an id of family `opus` unless the catalog entry has `eval_only: true`, and no `eval_only` id is the target of a role marked `default`. This turns the standing owner rule into a mechanical check.
- N6. Markdown that passes `--model` passes an alias, a catalog id, or `$(superclaude models resolve ...)` output; any other id fails. (Replaces the narrower check 4 over time.)
- N7. Every one of the 50 agent files has a role-map entry (value may be `inherit`). A new agent without an entry fails, so the map cannot rot.
- N8. Mutation test: a temporary fixture file with a dated id, an unlisted named id, and an Opus default must each fail the matching invariant. This guards the tests themselves.

### 3.4 Safe migration order (each step ships and reverts alone)

1. Add the catalog file (3 pins plus the 4 eval models) and the new test file with N2, N3, N4, N5, N8. No agent edit. Revert: delete two files.
2. Widen check 1 and narrow check 2 as in 3.1. Nothing else changes, all 50 agents still pass. Add N1 and N7 with the role map holding `inherit` for every agent. Revert: restore the edited lines.
3. Add the resolver (verbs `resolve`, `check`, `record`) and the log parser with its unit test (NFR-001). No consumer yet. Revert: delete the module.
4. Run the mechanism tests T1 to T8 (section 7). Output is a short result note, no code change. Gate: do not go on if T2 and T4 both fail.
5. Wire the eval runner to the resolver (route d first, route c second) and run the pilot of section 5. Revert: unwire the runner.
6. After the owner decides D1 to D6 (section 8), start sub-issue 916 batches (section 8.2). Each batch is its own step, many PRs.

FR-007. Steps 1 to 3 do not edit any file under `src/superclaude/agents/`, `commands/` or `skills/`; this is checked by the PR diff of each step.
FR-008. Every step keeps `make verify-sync` green (edit `src/`, run `make sync-dev`, stage only `src/` side; never stage `.claude/` mirrors, per the project CLAUDE.md).
NFR-003. Each step is a single PR with one stated revert command.
NFR-004. No new test depends on network, a live proxy or a Claude Code session.

## 4. Question 3: Access (how a run finds out a model is not served)

### 4.1 The problem the proxy creates

The proxy hides "not served" in most cases. A named id that appears in a tier the role may use is answered by the next model of that tier, so the request succeeds with the wrong model and no error (CITED, failover-research.md section b). Only a model in no accessible tier is passed through unchanged and fails upstream. A run therefore cannot rely on an error alone. It must compare requested with served.

### 4.2 Discovery signals, cheapest first

1. Static list: the launcher's usable tiers (`models.py tiers`, ccsession lines 1113-1117, CITED codebase-context.md section 4) and `ccsession-models.json`. Says what the role may use, not what is up.
2. The proxy's model list (`GET /v1/models`, CITED proxy docstring). UNVERIFIED that a run can call it from its shell with a known port; T6 tests it.
3. One smoke call per model before the run, then the served-model check of section 2 (FR-006). This is the only signal that proves what actually answers.

### 4.3 Requirements

- FR-009. `superclaude models check <role|id>` runs once at the start of a run (never per call) and returns one of: `SERVED`, `SUBSTITUTED` (answered by a different model), `UNSERVED` (upstream error or id unknown to the gateway), `UNKNOWN` (cannot tell, for example no log line).
- FR-010. In strict mode `SUBSTITUTED`, `UNSERVED` and `UNKNOWN` all stop the run with `E-TIER-UNAVAILABLE`, naming the role, the id and the reason. No alias fallback. This keeps the current rule (src/superclaude/skills/sc-issue-protocol/refs/tiers.md:44-49, PROVEN by grep) and extends it to named ids. The message names the id as the issue-worker message does.
- FR-011. In production mode `SUBSTITUTED` is a recorded warning, not a stop (tier failover is designed behaviour). `UNSERVED` still stops.
- FR-012. Outside a ccsession tier workspace (the proxy absent, or `CCSESSION_TIERS=0`), every `claude-gw-*` id is `UNSERVED`. The check reports that reason in plain words ("not in a ccsession tier workspace") instead of an upstream error text.
- FR-013. Where the check lives: one function in the shared resolver module, called by the eval runner, the review engine dispatch and any skill through the CLI verb. It does not live in the proxy (read-only for this policy, NFR-002), not in each skill, and not in a hook (546 and 551 were dropped; a hook also cannot see a nested skill's choice, per the 2026-11-14 comment CITED).
- FR-014. A skill or agent file that needs a model tells the agent to run `superclaude models check <role>` and read the one-line verdict. It does not embed the shell logic.
- NFR-005. The check costs at most one cheap call per model per run and prints one line per model, plain English.

## 5. Question 4: Size (3 or 4 models, very few configurations)

### 5.1 Models (4)

| Id | Why | Kind |
|---|---|---|
| `claude-gw-muse-wonder-1.0` | In the engine's default panel (wonsol seat 5a, CITED) | named |
| `claude-gw-gpt-6.1-sol` | In the default panel (seat 5b) | named |
| `claude-gw-muse-ember-1.0` | In the default panel (seat 5c) | named |
| `claude-sonnet-5-5` | The Claude option, native id; also the baseline (the `sonnet` alias would be tier1b, a ladder, not a pin) | native |

Rejected on purpose: Opus (the standing rule is never to default to it; it would only enter as an explicit named `eval_only` cell, and I do not propose one: the evidence for needing it is nil today), Haiku 5.5 (a cheap-end check can be added later as a fifth model, not now), GLM 5.3 and Qwen3.8 Max (Tier 2 and 3 candidates, deferred until the first four have a result). Access to muse-ember-1.0 is UNVERIFIED (Tier 4 membership: slot variable seen, ccsession data change 523 not read, CITED failover-research.md section f); T6 settles it.

### 5.2 Configurations (3 kinds, 8 cells)

| Kind | Definition | Cells |
|---|---|---|
| H, homogeneous | Every role on one model | 4 (one per model) |
| P, default panel mix | Roles spread across muse-wonder, gpt-sol, muse-ember as the engine's wonsol panel assigns seats | 1 |
| J, judge swap | Baseline is H on Sonnet 5.5; only the judge role (the Decide judge, per the risk evaluation's pilot) moves to each of the other 3 models | 3 |

Total cells = 4 + 1 + 3 = 8. The Sonnet baseline cell is shared between H and J.

### 5.3 Arithmetic

- Repeats per cell: 3 (the risk evaluation's pilot used 3, CITED).
- Runs = 8 cells x 3 repeats = 24 runs.
- Calls = 24 runs x 30 calls per five-card run (A4, CITED) = 720 calls.
- Smoke calls: 4 models x 5 roles = 20 calls (one per model per role, to catch tool-use and effort failures early, risk 5 in the risk evaluation).
- Preflight: 4 calls (FR-009).
- Total about 744 calls. For comparison the risk evaluation's one-role pilot was 39 runs and 1,170 calls, and its full factorial is 371,293 configurations (13^5); this plan is about 2 percent of the first and does not approach the second.
- Dollars are unmeasured (CITED). No budget claim is made.

### 5.4 Requirements

- FR-015. The first eval is limited to these 4 models and 8 cells. Adding a model or a cell needs a written reason in the run header and a recount of the arithmetic.
- FR-016. Stop rule: after the 24 runs, a human reads the per-cell table of valid versus INVALID rows. If more than 1 of the 24 runs is INVALID because of substitution, fix access or parks first and do not expand.
- FR-017. Cells are run one at a time on one proxy (FR-004), spaced so a park from one cell does not leak into the next; a park seen in the log is recorded in `parks_seen` and the cell is rerun.
- FR-018. No Opus id appears in the cell table. If the owner later wants an Opus cell, it is a catalog entry with `eval_only: true`, and N5 allows it only there.
- FR-019. Eval inputs are the public frozen issue 409 inputs only (risk 11, CITED).
- NFR-006. Cell definitions live in a small data file next to the role map so a person can read the plan without reading code.

## 6. Question 5: Mechanism

### 6.1 The routes, what is proven and what is not

| Route | What it is | Status |
|---|---|---|
| (a) id on the Agent call | `Agent(model="claude-gw-glm-5.3")` | CLOSED for this build. PROVEN today: refused by the input check, enum of four aliases. The Claude Code docs say the same (CITED codebase-context.md section 6). Not tested: a tier id (same enum, so refused, UNVERIFIED), and a newer build |
| (b) remap the three aliases per run | `ANTHROPIC_DEFAULT_{OPUS,SONNET,HAIKU}_MODEL=<id>` | CITED: a tier id set this way was served with an `unrecognized_model` notice (risk evaluation fact 4). A named id: UNVERIFIED. Limit: three slots (four with `fable`) |
| (c) generated agent files with a full id in frontmatter | A throwaway project folder with `.claude/agents/<name>.md` and `model: <id>` | Documented: frontmatter takes a full id (CITED). Three issue workers already run with tier ids (PROVEN by grep of pins, run status CITED from model-aliases.md via the probe). A named id: UNVERIFIED |
| (d) one `claude -p --model <id>` process per role | The engine or runner starts a process per role | Code exists: `process.py` adds `--model` when set (codebase-context.md section 3, lines 163-164, CITED). Old eval study ran raw ids this way (CITED). A named id on this gateway: UNVERIFIED |
| (e) `CLAUDE_CODE_SUBAGENT_MODEL` | Env variable set when starting a session; one model for every subagent started without an explicit model | In the docs, with a `_FORCE` form that overrides frontmatter and blocks the call parameter (CITED). No hit in `src/superclaude`. Works with a gateway id: UNVERIFIED |

What the probe proves: the closed list belongs to the installed Claude Code, so no repository change can open route (a). What it leaves open: whether a later build widens the enum, which is why T1 is a one-line recheck to run on every Claude Code upgrade.

### 6.2 Choice

- Smallest supported route (for evals and for the engine's seats): (d), one process per role. Reasons: the code path exists, it needs no frontmatter and no policy-test change, it gives one model per role, and the requested id is exactly the argument, which makes the record trivial. Cost: the role must be a separate process, so it loses subagent orchestration inside one parent session.
- Fallback 1: (c), generated agent files outside `src` (for example in a temp project folder under `.dev/eval-workspaces/` or `/tmp`), for roles that must run as subagents of one parent. The policy test reads `src/superclaude` only (test line 23), so no test conflict. Generation is a three-line template, no new subsystem.
- Fallback 2: (e), for the 4 homogeneous cells only (one model for the whole session's subagents). It cannot express a mixed cell.
- Kept only for production aliases: (b), because three slots cannot hold a five-role eval.
- Not a route: (a).

### 6.3 Requirements

- FR-020. The resolver returns a launcher spec with a `route` field from the closed set `alias`, `proc`, `agentfile`, `env`. Consumers switch on `route`; adding a route later is one new value and one handler (the extension point).
- FR-021. The review engine's `gateway` environment gets its empty `launch` map filled with `proc:<id>` values for the 4 models, not before T4 passes. Today panel.py:153 (CITED) rejects a reflect panel whose launch value is outside `sonnet|opus|haiku`; widening it is a separate small change, scoped in section 9, not done here.
- FR-022. Generated agent files are written only under a path outside `src/superclaude/`, `.claude/skills/`, and any gitignored sync-dev folder, and carry a first comment line saying "generated for run <run_id>, do not edit". They are deleted when the run ends; deletion failure is logged, not fatal.
- FR-023. The runner never sets `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` unless a cell is marked `force: true`, because `_FORCE` also blocks any model chosen per call (CITED).
- FR-024. Whichever route is used, the requested id is written to the run record before the call, and the served id after (FR-002).
- NFR-007. A route can be removed by deleting one handler and one enum value; no other code names routes.

## 7. Minimal tests for the unverified routes

Each test is one throwaway session, no source edit, outside `src`. Each prints a one-line verdict and appends to the run record format. Cost: one cheap call each, except T8.

| Id | Route | Steps | PASS | FAIL means |
|---|---|---|---|---|
| T1 | (a) | Record `claude --version`. Make one Agent call with `model: "claude-gw-glm-5.3"`, no tools, one-line prompt | Accepted and the log shows glm-5.3 serving (would reopen route a) | Refused by the enum: route stays closed (today's result) |
| T2 | (c) | In a temp project folder write `.claude/agents/probe-agent.md` with `model: claude-gw-glm-5.3`. Run `claude -p "Use probe-agent to reply OK"`. Control: second file with `claude-gw-nonexistent-0` | Log shows a `TIER ... glm-5.3 ... answered` and `served model=` glm within the call window; control errors | Frontmatter ignored (served by the parent's model) or control silently served: route (c) unsafe, and 916 static ids are blocked |
| T3 | (e) | `CLAUDE_CODE_SUBAGENT_MODEL=claude-gw-glm-5.3 claude -p "start one subagent without a model and ask it to say OK"` | Two served lines: parent tier1b model, subagent glm-5.3 | Subagent served by the parent's model: (e) unusable with gateway ids |
| T4 | (d) | `claude -p --model claude-gw-glm-5.3 "say OK"` | Served glm-5.3 | Substituted or error: record which; (d) fails, then (c) becomes the primary |
| T5 | (b) | `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-glm-5.3`, call with `model: sonnet` | Served glm-5.3 | Tier id works but named id does not: (b) stays unused |
| T6 | access | Run `check` for each of the 4 eval models. Also read the tier lists in `ccsession-models.json` and compute the Sonnet 5.5 fallback list (a live forced park is optional; skip it if there is no safe way and leave the live fallback UNVERIFIED) | Four `SERVED`; computed Sonnet fallback list excludes Opus | Any other result stops the pilot (FR-010) |
| T7 | log parser | Unit test with canned `TIER`, `RESPONSE ... served model=`, switch and park lines | Correct `SERVED`, `SUBSTITUTED`, `UNKNOWN` for each canned case, including a missing `model` field | Parser bug; fix before any live use |
| T8 | join | Start a second proxy on a free `GW_PROXY_PORT` with its own `GW_PROXY_LOGFILE`; run T4 through it | The separate log holds only that run's lines | Second proxy cannot be launched by a runner: keep FR-004 (timestamp slice) and flag contamination |

Order: T7 (no live cost), T1, T4, T2, T3, T5, T8, T6. T4 and T2 gate section 6.2: if both fail, no route is supported and the work stops with an owner question.

## 8. Question 6: Sub-issue 916 (agent refactor)

### 8.1 Scope with counts (PROVEN by grep of `^model:` over `src/superclaude/agents`, 17 files)

| Group | Count | Files |
|---|---|---|
| Agents in `src/superclaude/agents/` | 50 (51 files; `README.md` is not an agent, CITED) | all |
| `model: sonnet` | 12 | audit-analyzer, audit-comparator, audit-consolidator, audit-scanner, audit-validator, confidence-calibrator, eval-docs-loader, eval-run-reporter, evidence-validator, reflect-reviewer, reuse-auditor, workflow-reviser |
| `model: opus` | 2 | auggie-reviewer (line 6), eval-suite-author (line 6) |
| Tier pins | 3 | issue-worker-t1 (`claude-gw-tier1b`), issue-worker-t2 (`claude-gw-tier2`), issue-worker-t3 (`claude-gw-tier2b`, also `effort: low`) |
| No `model:` line | 33 | all others; they inherit the parent's model |
| Other places that name a model | 2 | `src/superclaude/skills/sc-bare-review/SKILL.md:5` (`sonnet`) and the plugin mirror `plugins/superclaude/agents/workflow-reviser.md:6` (both CITED, codebase-context.md section 1) |
| Effort fields | 2 | implement-retry-adviser `effort: high`; issue-worker-t3 `effort: low`. A model change on either must re-check effort (issues 516 and 517, CITED) |

Honest size: the files that state a model are 17 agents plus 1 skill plus 1 mirror = 19 edit points. The other 33 carry no id today.

### 8.2 Recommended order (each batch is one PR, each reverts alone)

0. Wait for steps 1 to 5 of section 3.4 (policy test, catalog, resolver, mechanism tests, pilot). No agent edit before T2 passes, because a static named id in frontmatter depends on route (c).
1. Batch A: the 2 `opus` agents (owner decision D3 first). One line each. Run `make sync-dev` and `make verify-sync`.
2. Batch B: the 5 `audit-*` agents together. `test_cleanup_audit_docs_match_the_audit_scanner_pin` (audit-scanner must be `sonnet`) must be edited in the same PR.
3. Batch C: the 2 `eval-*` agents (docs-loader, run-reporter) plus `evidence-validator`, `confidence-calibrator`, `reuse-auditor`.
4. Batch D: `reflect-reviewer`, `workflow-reviser`, its plugin mirror, `sc-bare-review`. `test_reflect_default_model_is_an_alias` stays green because the Python default is not touched here.
5. Batch E: the 3 tier pins stay as they are (owner decision D5). Only their catalog entries are added (already done in step 1).
6. Batch F (only if the owner chooses "all 50"): the 33 agents get a role-map entry, not a file edit (Option R below).

### 8.3 Two ways to do the refactor (owner picks, decision D2)

- Option S (static): write the id in each frontmatter. Simple, visible, 19 edit points now, more later. Every future model change is a many-file edit. Needs T2 to pass for named ids.
- Option R (role map plus render at install): source files stay alias or `inherit`; each agent has a `role` entry in the role map; `superclaude install` renders the installed copy under `~/.claude/agents/` with the mapped id in frontmatter. One edit point for a model change, the policy test on `src` keeps passing, and a person can still read the map. Cost: a render step in the installer (UNVERIFIED that Claude Code ignores an extra `role:` key if one is added; avoid it by keeping the role name in the map keyed by file name, not in frontmatter). Not built until D2 and the pilot are done.
- My lens recommends R for maintainability, with the render step scoped as its own later sub-issue, and S as the quick path for the two `opus` agents only if the owner wants them off `opus` at once.

### 8.4 What the owner must decide first

- D1. Confirm the partial reversal of the 2026-11-05 decision (issue 384, primitives use aliases): which ids may primitives name (tier ids, named ids, or only roles resolved through the map)?
- D2. Option S or Option R (8.3).
- D3. The two `opus` agents. Facts: inside a ccsession tier workspace `opus` maps to tier1a, whose first model is Opus 5.5 (CITED), so these two agents can spend Opus today, the kind of use issue 546 was about. Options: (i) keep `opus`; (ii) move to `sonnet` like the 12 (tier1b); (iii) map to a named id after the pilot. Recommendation: (ii) now, because it matches the "never default to Opus" rule and is a one-line revert; revisit after the pilot. No Opus cell is proposed.
- D4. Are undated native ids (`claude-sonnet-5-5`) allowed on the catalog, with only dated ids forbidden (N3)?
- D5. Do the three issue-worker tier pins stay as ladders (recommended, they carry the `E-TIER-UNAVAILABLE` rule) or become named ids?
- D6. Does "all agents" mean all 50, or the 17 that name a model? Recommended: the 17 plus the skill and mirror, with the other 33 mapped to `inherit` in the role map.
- D7 (outside 916, noted only). `src/superclaude/cli/reflect/commands.py:37` sets `_DEFAULT_MODEL = "opus"` (CITED, not re-read), which under tier mode is tier1a. Whether that stays is a separate owner question; it is not part of the 916 scope.

### 8.5 Requirements

- FR-025. 916 does not start a batch until D1 to D6 are answered in chat or on the dashboard, and the answer is recorded in the issue.
- FR-026. Each batch edits `src/` (and the plugin mirror where listed), runs `make sync-dev` and `make verify-sync`, and stages no `.claude/` path.
- FR-027. Each batch states in its PR body the before and after `model:` line of each file and the one-command revert.
- FR-028. The `docs/reference/model-aliases.md` page is updated in the first batch that changes an id and says which route each role uses.
- NFR-008. After every batch, the policy test file and the new catalog tests pass with no allow-list entry added beyond the catalog.

## 9. Parent/sub-issue split

| Issue 915 (parent: allow agent calls to accept ccsession ids) | Issue 916 (sub-issue: refactor agents to ccsession ids) |
|---|---|
| Re-scope the title's promise: the Agent call itself stays closed (probe); "agent calls accept ids" is delivered by routes (d), (c), (e) | Owner decisions D1 to D6 |
| Model catalog, role map, resolver (`resolve`, `check`, `record`) | Edits to the 17 agent files, the skill and the plugin mirror, in batches A to D |
| Policy test changes (checks 1 and 2) and new invariants N1 to N8 | Tests that move with each batch (audit-scanner pin, reflect default if D7 is taken up) |
| Mechanism tests T1 to T8 and the result note | Option R render step (if chosen), as its own later piece |
| Requested versus served record and strict-mode rule (FR-002 to FR-006) | Update of `docs/reference/model-aliases.md` |
| Preflight and `E-TIER-UNAVAILABLE` extension (FR-009 to FR-014) | Role-map entries for the 33 inherit agents |
| Engine `launch` map for the 4 models and the pilot (24 runs) | Widening panel.py:153 launch validation, only if the engine owner agrees |

Dependency: 916 starts after 915 steps 1 to 5 are done. 915 can finish without 916.

## 10. Not built yet (on purpose)

- A model-policy hook (546 and 551 were dropped; the test plus the preflight cover the cases).
- A proxy change to write a run id (issue 489 owns that idea; FR-004 and FR-005 work without it).
- A switch to turn failover off (none exists; ask for one only if strict-mode INVALID rates are high).
- The installer render step (Option R) before the owner decides D2.
- Any model beyond the 4, any matrix beyond the 8 cells, and any Opus cell.
- A dashboard or TUI for the records; the JSON lines file is the interface.

## 11. Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Silent substitution credits a row to the wrong model | Medium | High | Strict-mode INVALID rule (FR-003), served-model parse (FR-006), preflight (FR-009) |
| Frontmatter ignores a named id and the parent's model answers (T2 fails) | Medium | High | T2 control file; route (d) is primary and does not depend on frontmatter; 916 blocked until T2 passes |
| One proxy log shared by every session contaminates a slice | High | Medium | Dedicated proxy port (FR-005, T8); else contamination flag (FR-004) and serial cells |
| Policy test loosened too far, a dated id slips in | Low | Medium | N3 pattern and mutation test N8; catalog is the only place ids may live |
| The `opus` agents keep spending Opus until the owner decides | Medium | Medium | D3 is first on the owner list; recommendation is `sonnet` |
| Catalog goes stale as tiers change (three changes in two months, CITED) | High | Medium | `checked_on` date, `catalog_digest` in every record, preflight at the start of each run, not CI |
| Model quirks (effort rejection, text-only, window size) fail a cell for non-quality reasons | High | Medium | Smoke calls (section 5.3), catalog `effort_note`, tool-use failures scored apart |
| A newer Claude Code build changes the Agent enum or flags | Low | Low | T1 on every upgrade, with the build number recorded |
| Two sources of truth appear (an id repeated in prose or code) | Medium | Medium | P1, check 3 (Python), N6 (Markdown), reviewers reject a repeated id |
| Over-building before the first result | Medium | Medium | Section 10 list, FR-015 expansion rule |
