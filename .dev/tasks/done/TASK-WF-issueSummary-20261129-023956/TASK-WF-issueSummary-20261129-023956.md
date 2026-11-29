---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issueSummary-20261129-023956
version: "1"
priority: Medium
created_date: "2026-11-29"
---

# Allow ccsession model IDs through agent definitions

Source: ./source.md
Goal: Establish the supported Agent route, permit maintained gateway IDs only on approved surfaces, and record a small agent-file pilot without headless Claude.

## Constraints

- Skills and commands retain alias-only frontmatter and existing per-call alias exceptions. Record the owner answer in the pull request as 'recommended answer applied, Clay can change it'. Preserve the story's Decided block. Never merge.
- No headless Claude, per-role subprocess runner, environment remapping, direct gateway/proxy HTTP probe, production agent migration, tier reordering, or reflect default change. Keep the three exact issue-worker pins and E-TIER-UNAVAILABLE behavior; keep opus on auggie-reviewer and eval-suite-author, sonnet on sc-bare-review.
- Do not change proxy fallback/access behavior. Production accepts silent failover. Eval scoring stops for unserved, substituted or unknown served identity; self-identification is not proof. Requested and observed served IDs are separate fields.
- Source changes use canonical files. Stage .dev/tasks and its artifacts, never generated .claude mirrors or .dev/issues. Scratch definitions use project .claude/agents only, never global agent folders, and remain outside canonical production agents.
- Use maintained picker IDs, not raw native model IDs, in agent frontmatter. M3 permits one additional gateway-listed routing alias only in a temporary no-tier probe file when no existing permitted smoke ID qualifies. The exception does not widen production policy. New GLM/Qwen placement and windows belong to issue 926; the headless hold remains.

## Phase 1: Establish the smallest supported route

## Task 1: Record the Agent schema and agent-file route probes

Read docs/reference/model-aliases.md, the live Agent model schema and current subagent documentation, src/superclaude/skills/ccsession-tag/models.py assign_aliases and in_my_tiers, and local-gateway-alias-proxy.py named_fallback, forwarding and audit output. Record evidence in ./artifacts/t1-probe.md using an existing evidence template. Exercise existing tier-pinned definitions without a per-call model override. Try temporary project agent definitions for a maintained named ID and tier ID if the running session discovers them. Preserve the exact scratch definitions for Task3's final copy-and-cleanup step (M1). Never bypass a discovery limitation with a headless process. Select authored agent frontmatter plus Agent(subagent_type) without model override if the call schema is alias-only; introduce no dispatcher or generator when that existing route suffices.

M3: Answer whether the gateway accepts a request for a model in no allowed tier, or record an evidence-backed inability to observe it. Use only a temporary project definition through Agent(subagent_type), with one minimal harmless prompt, no scoring. First seek an already permitted maintained or requested smoke ID (Ember, glm-5.4, qwen4-max) whose native name is gateway-listed and whose in-my-tiers result confirms it is outside this owner's tiers; distinguish a false result caused by bad settings/input from confirmed tier exclusion. If none qualifies, use at most one additional gateway-listed routing alias outside tiers in one scratch definition, never a raw native ID or canonical agent. Make any such call during Task1; Task3 consumes its record instead of repeating it. Record the requested ID, tier-membership evidence, resolved native request, observed served ID and its source, response or inability reason. Do not expose secrets or unrelated request content when inspecting available audit lines. Local forwarding alone is not downstream acceptance; missing discovery/log correlation is a limitation, not a successful observation.

Acceptance criteria:
- Distinguish schema exclusion, documentation, actual attempted launches and observed served identity. State whether Agent.model can carry an ID without presenting an unrun invalid-schema call as a live success.
- The route names literal maintained IDs in agent frontmatter and Agent(subagent_type) with no override, usable by people, skills and agents. Alias calls remain unchanged; no headless or remapping workaround.
- M3: t1-probe.md includes the no-tier gateway question and an observed answer with attributable request/served evidence, or precise evidence-backed inability. A successful response alone does not prove the requested model served it. Any reused smoke result is available to Task3, and no unknown/substituted response is scored.
- M1: Record each active scratch path and preserve its content for final staged artifact copies; no global scratch files or production agent edits. Keep issue-worker pins and unavailable-tier behavior exact. Dynamic discovery and served-metadata limits are explicit.

## Phase 2: Encode the approved policy boundary

## Task 2: Allow maintained model IDs on approved agent and data surfaces

Depends on: Task 1

Update tests/skills/test_model_alias_policy.py, reusing _frontmatter_model and existing pin-first checks. Keep existing tests, exact ISSUE_WORKER_PINS and alias/default guards. Add one explicit location rule for IDs naming src/superclaude/agents/, src/superclaude/cli/review/data/, and the conditional reserved src/superclaude/cli/eval/slots/ path. M2: this last entry is UNVERIFIED, not an established shipped destination: .dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md storage layout puts campaign slots under .dev/evals/<campaign>/slots/ outside src; the reserved entry matters only if data later ships under src. Retain its boundary fixtures but require no folder-existence assertion and infer no replacement shipped location. Preserve existing launcher/protocol text exceptions without permitting skill/command frontmatter IDs. Derive maintained named picker IDs from repository model data through models.py assign_aliases, not an unrestricted prefix. Include supported gateway tier IDs and optional context suffix for ordinary agents; unknown/raw native IDs fail agent frontmatter. Both tier and named gateway text outside allowed locations are rejected.

M4: Add a separate exact-value map, keyed by src/superclaude/agents/auggie-reviewer.md and src/superclaude/agents/eval-suite-author.md, each opus, next to ISSUE_WORKER_PINS. Check it immediately after exact issue-worker pins and before generic allowance; add its own parametrized entry-existence tests. Its per-agent line is removed if that agent is removed. Do not put these names in ISSUE_WORKER_PINS or broaden text exceptions for them; no agent model changes.

Acceptance criteria:
- Regression fixtures accept existing aliases/inherit, known tier and maintained named picker IDs in agent files; reject unknown tier/name, raw native ID, and IDs in skill/command frontmatter. Exact pin mismatches still fail.
- M4: Either named opus agent changed to another alias or any ID fails the exact-value check. Deletion fails its existence check until its map entry is removed. The three issue-worker pins and their three entry checks remain unchanged.
- M2: Location fixtures cover agents, review data and the unverified reserved eval slots, reject neighboring paths and misleading file prefixes, and retain existing launcher/protocol text exceptions. The reserved directory need not exist.
- Existing reflect alias/default, Python-native-ID, cleanup audit pin and issue chain alias guards pass. Run uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_issue_worker_agents.py and tests/unit/test_ccsession_tiers.py; record actual output under ./artifacts/.

## Phase 3: Publish routing and bounded pilot guidance

## Task 3: Document failover attribution and the small agent-file pilot

Depends on: Task 2

Update only the route/policy/failover-attribution sections of docs/reference/model-aliases.md and src/superclaude/skills/ccsession-tag/MODEL-TIERS.md. The broader alias-reference refresh stays with issue 922; do not restate stale exports as current evidence. Update only the gateway environment note in src/superclaude/cli/review/data/review-tiers.default.json for the chosen route and availability caveat, preserving schema/model lists. If the note changes the packaged tier hash, update only that hash in tests/review/fixtures/panel-golden-packaged-tiers.json and run tests/review/test_review_panel_reflect_profile.py, tests/review/test_review_panel_exclusion.py, tests/review/test_review_panel.py and tests/review/test_review_cli.py. M2: Explain approved data locations and mark reserved eval slots conditional and unverified, not built; cite the campaign storage design without inventing a shipped framework location.

Choose three maintained pilot models (GPT-6.1 Sol, GPT-6.1 Terra, Muse Wonder 1.0), plus optional Muse Ember 1.0 only after a smoke check, at most two configurations. Decide is the first consumer, not implemented here. Use scratch project agent-file attempts only; Task1's no-tier/smoke evidence is reused (M3). Record requested picker ID, resolved native request, observed served ID/source, effort/context, outcome and INVALID rule for every attempt in ./artifacts/t3-pilot.md. An undiscoverable definition or unavailable served evidence is explicitly unverified and unscored, never credited as a successful run. Note glm-5.4/qwen4-max smoke results or observed limitations honestly; their placement/window data belongs to issue 926.

M1: After the last scratch use, before make sync-dev, make verify-sync, make lint or final pytest, copy every scratch definition from Tasks1 and3 (including M3's optional probe) into ./artifacts/, confirm each copy, inspect references and remove only those active .claude/agents originals. Retain all intermediate evidence. No global agent definition is scratch or removed. Record exact paths and cleanup outcomes.

Acceptance criteria:
- Documentation agrees with tested policy/route, preserves alias-only skills/commands and named owner exceptions, says a named ID is not a pin, and describes request/served audit limits without promising a correlation guarantee missing in code. New scoring stops on unserved/substituted/unknown identity.
- The pilot is three models plus optional Ember and at most two configurations. Every attempted smoke call has requested-versus-served records; unsupported/unavailable cases are explicit and unscored. Full Decide matrix, per-role headless runner and eval framework remain out of scope.
- M1: All scratch definitions from both tasks remain under staged package artifacts; none remains active without a canonical source twin before sync checks. No scratch global definition was created. Run focused tests, make sync-dev, make verify-sync, make lint and uv run pytest; record actual outcomes and unrelated failures without claiming a pass.
- No runtime failover/access behavior, tier lists, production agent model fields or reflect defaults change. Review-tier data remains parseable and its fixture hash matches its consumers. M2's reserved entry remains qualified, without an existence requirement.
