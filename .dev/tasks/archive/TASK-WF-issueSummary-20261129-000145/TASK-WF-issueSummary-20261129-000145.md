---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issueSummary-20261129-000145
version: "1"
priority: Medium
created_date: "2026-11-29"
---

# Allow ccsession model IDs through agent definitions

Source: ./source.md
Goal: Establish the supported Agent route, permit maintained gateway IDs only on the approved surfaces, and record a small agent-file pilot without launching headless Claude.

## Constraints

- Skills and commands keep alias-only frontmatter. Record the scope answer as 'recommended answer applied, Clay can change it'. Existing per-call alias exceptions remain.
- No headless Claude, subprocess-per-role eval route, production agent migration, tier reordering, or reflect default change. Existing issue-worker pins and their unavailable-tier behavior stay exact. Keep opus on auggie-reviewer and eval-suite-author and sonnet on sc-bare-review.
- Do not change proxy fallback or access behavior: production accepts silent substitution; a model in no allowed tier is forwarded as sent. Eval scoring stops on an unserved, substituted, or unknown served model. No model self-identification is proof.
- Preserve the story's Decided block for the pull request. Never merge. Source changes use canonical files; generated development mirrors are not staged. Stage .dev/tasks including artifacts; do not stage .dev/issues.
- Use only maintained picker IDs in agent definitions, not raw native model IDs. New GLM and Qwen data are owned by issue 926; record a smoke check if possible without inventing availability. The hold on headless work is not lifted by the pilot approval.

## Phase 1: Establish the smallest supported route

## Task 1: Record the Agent model probe and supported frontmatter route

Read docs/reference/model-aliases.md, the live Agent tool model schema and current subagent documentation, src/superclaude/skills/ccsession-tag/models.py alias generation and local-gateway-alias-proxy.py named_fallback and forwarding. Record evidence in ./artifacts/t1-probe.md using an existing evidence template. Exercise existing tier-pinned agent definitions without the per-call model override; try scratch project agent definitions for a maintained named ID and tier ID if the running session can discover them. Keep scratch definitions outside canonical production agents, preserve them as evidence, and never use a headless launch to bypass a discovery limitation. Select the existing agent-file route if the tool's alias-only schema remains in force; no new dispatcher or generator if authored frontmatter already works.

Acceptance criteria:
- The evidence distinguishes schema rejection, documentation, successful launches and observed served-model evidence. It states precisely whether a named ID can be supplied directly to Agent.model and does not describe an unrun invalid-schema call as a successful live probe.
- The route specifies model frontmatter with literal maintained IDs and Agent(subagent_type) without a model override, for humans and skills/agents alike. Alias calls remain unchanged; no environment remapping or headless workaround is introduced.
- Record launch limitations honestly, including dynamic agent discovery or missing served-model metadata. No pilot scoring is credited to unknown or substituted models. Preserve the three issue-worker pin values and unavailable-tier stop behavior.

## Phase 2: Encode the approved policy boundary

## Task 2: Permit maintained model IDs in agent definitions and approved data paths

Depends on: Task 1

Update tests/skills/test_model_alias_policy.py. Keep its existing tests and exact ISSUE_WORKER_PINS, add fable to standard aliases, and implement one explicit location rule for model IDs: src/superclaude/agents/, src/superclaude/cli/review/data/, and src/superclaude/cli/eval/slots/ (the reserved shipped location for eval slot-map data, since no slot map ships today). Preserve existing launcher/protocol text exceptions without permitting skill/command frontmatter IDs. Derive maintained named picker IDs from repository model data and the existing models.py alias builder, not an unrestricted claude-gw prefix. Include supported tier IDs, optional context suffix, and reject unknown/raw native IDs in agent frontmatter. Keep the Python-native-ID and reflect alias guards. Check both tier and named gateway text outside allowed paths, with regression cases demonstrating the boundary and exceptions.

Acceptance criteria:
- Fixture cases accept aliases/inherit, known tier and maintained named picker IDs in agent definitions; reject unknown tier/name, raw native ID and a model ID in skill/command frontmatter. Exact pin mismatches still fail, and fable works as a documented standard alias.
- Location-rule tests cover agents, review data and reserved eval slots, reject neighboring paths and misleading file prefixes, and retain existing issue-protocol/launcher text exceptions without widening frontmatter permissions.
- The existing test_reflect_default_model_is_an_alias, cleanup audit pin test, issue chain alias test, and three pin-entry checks still pass. Run uv run pytest tests/skills/test_model_alias_policy.py and related ccsession model/proxy tests; record output under ./artifacts/.

## Phase 3: Publish route and bounded pilot guidance

## Task 3: Document routing, failover attribution and the small pilot

Depends on: Task 2

Update the policy/route sections of docs/reference/model-aliases.md and src/superclaude/skills/ccsession-tag/MODEL-TIERS.md. Keep the wider alias-reference refresh assigned to issue 922; do not restate stale exports as current evidence. Update the existing gateway environment note in src/superclaude/cli/review/data/review-tiers.default.json only to describe the chosen dispatch route and availability caveat, preserving its schema and model lists. If the note changes the packaged tier hash, update only that hash in tests/review/fixtures/panel-golden-packaged-tiers.json and run tests/review/test_review_panel_reflect_profile.py, test_review_panel_exclusion.py, test_review_panel.py and test_review_cli.py. Explain the allowed data locations and that eval slots are reserved, not built. Choose three maintained pilot models (GPT-6.1 Sol, GPT-6.1 Terra, Muse Wonder 1.0) and optional Muse Ember 1.0 only after its smoke check; use at most two configurations. Decide is the first consumer, not implemented here. Record requested picker ID, resolved native request, observed served ID/source, effort/context, outcome and INVALID rule in ./artifacts/t3-pilot.md. Scratch agent-file smoke attempts only; no score on missing evidence, no headless pilot runner. Note the separately requested glm-5.4/qwen4-max smoke checks honestly and leave placement/window data to issue 926.

Acceptance criteria:
- Documentation matches the tested policy and route, preserves alias-only skills/commands and named owner exceptions, and states that a named ID is not a pin. It explains current request/served audit limitations and how eval results stop new scoring on unknown/substituted/unserved answers, without promising a correlation guarantee absent in code.
- The pilot is limited to three models plus optional Ember and two configurations, with exact requested-versus-served records for every attempted smoke call. Unsupported or unavailable runs are explicit, not scored; the full Decide matrix and eval framework remain out of scope.
- No runtime failover, access, tier lists, production agent model fields or reflect defaults change. Data remains parseable by current review-tier consumers. Run focused tests, make sync-dev, make verify-sync, make lint and uv run pytest; record actual outcomes and unrelated failures without claiming a pass.
