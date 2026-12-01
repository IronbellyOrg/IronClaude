---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue932ServeATi-20261201-055659
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Serve agent-file tiers and models whatever the person's role (issue 932)

Source: ./source.md
Goal: A request that Claude Code makes for an agent (it carries the header `x-claude-code-agent-id`) is served by any defined tier or named model, whatever the person's Coder role. The person's own `/model` choice, start tier and picker keep the role limit and still get HTTP 400 `... is not available to ...`.

## Constraints

- Change this repository only (`IronbellyOrg/IronClaude`); no Coder change. Do not touch `models.py` `user_access`/`tier_access` semantics: they still define the role limit for the person's own requests and for the picker.
- Edit `src/superclaude/` only; never stage `.claude/` mirrors (run `make sync-dev` and stage the `src/` side).
- Do not move the 12 agents of issue 916.
- The marker is the request header `x-claude-code-agent-id` with a non-empty value. Evidence: `.dev/research/932-agent-origin-20261201/capture-run1.txt` (Claude Code 2.1.333): every agent request has it, no main-loop request has it. A person can also send this header; that adds no exposure beyond what an agent file already gives (anyone can write an agent file naming any tier). State this plainly in the docs and the pull request.

## Phase 1: Route agent requests outside the role limit

## Task 1: Let the proxy serve every defined tier to an agent request

In `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` make these changes and no others:

- `curation(agent=False)`: initialise `every = {}` next to the existing `tiers, problem, access = {}, "", None` line and build the role-limited `tiers` from it, so `every` is bound when tier mode is off or `tier_access` raises (B1); keep the `every` dict that `model_data.tier_access(data, tenv)` already returns; when `agent` is true return `"tiers": every`, otherwise the role-limited dict as today. Every other key (`list_models`, `access`, `tier_problem`, picker data) is unchanged.
- `named_fallback(model, agent=False)`: read `curation(agent)["tiers"]`.
- `Handler._forward_tier(self, name, obj, tier=None, agent=False)`: use `rules = curation(agent)`. When `agent` is true and the tier `name` is not in `rules["access"]["allowed"]`, write one `audit` line `TIER <name>: agent request (x-claude-code-agent-id); role limit not applied` before routing.
- `Handler._post`: compute `agent = bool((self.headers.get("x-claude-code-agent-id") or "").strip())` once after the body is read, and pass it to both `_forward_tier` calls and to `named_fallback`.

Dependents (codegraph, see `./artifacts/codegraph-grounding.md`): `curation` is also called by `pretty`, `transform_models` and `Handler._handle_health`; they keep calling it without `agent`, so the picker list, the aliases and the health report stay role-limited. `named_fallback` and `_forward_tier` are called only from `_post`.

Acceptance criteria:
- A POST to `/v1/messages` for `claude-gw-tier1a` with header `x-claude-code-agent-id: x` from a shim whose rules exclude tier 1a is forwarded to tier 1a's first model; the same POST without the header, or with an empty or whitespace-only header, still returns HTTP 400 with `tier1a is not available to <user>`.
- An agent request that names a model listed only in a tier outside the role is routed through that tier's failover list (`named_fallback(model, True)`); without the header the same request behaves as today.
- `GET /v1/models` and `/__ccsession_shim` return exactly what they returned before for the same rules.
- A broken rules entry for the owner (`tier_problem`) still makes agent requests fail with the same 400 as other requests.
- `uv run ruff check src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` and `uv run ruff format --check` on it pass.

## Phase 2: Pin the behaviour with tests

## Task 2: Add shim tests for agent and person requests

Depends on: Task 1

In `tests/unit/test_ccsession_tiers.py` extend the `_ask(base, model, extra=None)` helper (l.953) with an optional `headers: dict | None = None` argument merged into the request headers, then add tests next to `test_shim_gives_members_tiers_2_to_4_and_no_models` (l.3551), using the `shim` fixture and `RULES_BLOCK` with `CODER_WORKSPACE_OWNER_NAME="bruno"` (a Member: tiers 2, 3, 4):

- an agent request (`x-claude-code-agent-id` set) for `claude-gw-tier1a` returns 200 and `gateway.models_called()` shows tier 1a's first model; the same request without the header returns 400 with `tier1a is not available to bruno` and adds no gateway call
- an empty header value is not an agent request (400)
- an agent request for a real model that only a tier outside the role lists is served, and the same request without the header goes through the unchanged named-model path; tell the two paths apart (B2): script `gateway.script["claude-opus-5-5"] = [COOLING]` (a 429 whose body contains "are cooling down"; `claude-opus-5-5` is the first model of tier 1a, outside the Member role), then assert the agent request for `claude-opus-5-5` fails over and is answered 200 by `claude-sonnet-5-5` with `gateway.models_called()` showing both models, and that the same request without the header gets the 429 back with only `claude-opus-5-5` called
- after those requests the `/v1/models` ids are still `claude-gw-tier2[1m]`, `claude-gw-tier3[1m]`, `claude-gw-tier4[1m]`
- the audit line `agent request (x-claude-code-agent-id); role limit not applied` is in the shim log for the agent request and absent for an agent request inside the role

Acceptance criteria:
- `uv run pytest tests/unit/test_ccsession_tiers.py tests/skills/test_model_alias_policy.py` passes with the new tests included, and each new test that expects the agent result (B2) fails when Task 1's `agent` handling in `_post` is removed.
- No existing test in `tests/unit/test_ccsession_tiers.py` is changed except the `_ask` signature.
- `uv run ruff check tests/unit/test_ccsession_tiers.py` and `uv run ruff format --check tests/unit/test_ccsession_tiers.py` pass.

## Phase 3: Document the policy

## Task 3: Update the tier docs and the changelog

Depends on: Task 1

- `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` section 1 (the paragraph that ends "sees Tiers 2, 3 and 4 only", l.73-75): add that the role limit applies to the person's own choices only and that a request made for an agent is served whatever the role, marked by the `x-claude-code-agent-id` header; also correct the Member list to Tiers 2, 2b, 3 and 4 (issue 932 notes it omits 2b).
- `src/superclaude/skills/ccsession-tag/README.md`, "Per-user tiers" (l.689 onward): the same two sentences, including that a person can also send the header and that this adds no exposure beyond an agent file naming the tier.
- `docs/reference/model-aliases.md`, section "Tier requests, named IDs and review seats" (l.21 onward): one sentence that an agent file may name a tier outside the owner's role and the shim serves it.
- `CHANGELOG.md` under `## [Unreleased]`: one entry headed `ccsession: agent requests are served outside the role tier limit (#932)`.

Acceptance criteria:
- Each of the four files states the policy in the sentence above and none claims the picker or start tier changed.
- `make verify-sync` and `make lint` pass; no file under `.claude/` other than `settings.json` is staged.

## Phase 4: Prove it live through the gateway

## Task 4: Run an agent through a Member-rule session and save the evidence

Depends on: Task 2

Create a throwaway agent file named `zz-932-tier1b-probe.md` with `model: claude-gw-tier1b` in this worktree's project agents folder (a gitignored folder, deleted afterwards; it is a test fixture, not a delivered file). In an Orca terminal (`orca-ide terminal create`, then type the launch command, never headless) start a fresh `ccsession` with `CC_SHIM_SCRIPT` pointing at the changed proxy in this worktree, a free `CC_SHIM_PORT`, its own `GW_PROXY_LOGFILE`, and the rules `*=tier2:tier2,tier2b,tier3,tier4` applied to that session only (the shim reads the workspace env file first when one exists, so first find how to override it for this shim, for example `AIDEV_AI_DEFAULTS_PATH` pointing at a copy that carries the Member rule; never write a token or key into a file). In that session call the probe agent, then switch to tier 1b with `/model`. Save under `.dev/issues/932/`: `live-proof.md` (steps, commands without secrets, the proxy log lines showing the agent request served by tier 1b with the `role limit not applied` line, and the `/model` refusal) and the log excerpt as `.txt`.

Acceptance criteria:
- `.dev/issues/932/live-proof.md` quotes the proxy log lines that show the probe agent's request was served by a tier 1b model and the person's own request for tier 1b in the same session was refused with HTTP 400 `tier1b is not available to`.
- The probe agent file is deleted and the temporary shim and terminal are stopped; `git status` shows no path of the project's Claude folder and no secret in any saved file.
