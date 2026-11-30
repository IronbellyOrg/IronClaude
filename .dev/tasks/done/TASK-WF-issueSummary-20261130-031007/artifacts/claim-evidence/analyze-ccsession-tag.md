# Summary: #926 Analysis of the ccsession-tag model replacement

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/926
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`)
- Effort estimate: 3 hours
- spec-route: design — Bounded model-data replacement with stated acceptance criteria.

## What the issue asks for

Replace live `glm-5.3` with `glm-5.4` and live `Qwen3.8-max` with `qwen4-max`, preserving tier positions, unrelated models and historical evidence. This is one model-configuration area with several consumers and tests, not a routing redesign or an evaluation framework. A small written plan is appropriate because the complete change spans multiple source/data files.

## Relevant files and systems (cheatsheet)

Paths below are repository-relative. Classification, not a blind text replacement, determines scope.

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/ccsession-tag/ccsession-models.json` | LIVE: `qwen`/`glm` profiles, labels, picker show list, large-context list and display overrides. Update exact old IDs in place and advance data version. Keep tier slot names and unrelated Qwen display entries. |
| `src/superclaude/cli/review/data/review-tiers.default.json` | LIVE: replace IDs in tiers 2/2b/3, names and classes, preserving list positions and the #935/#941 gateway note. |
| `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` | MIXED: update current tier lists and current labels; retain dated old tier decisions, old measurements/prices and GLM-5.3-Flash candidate/exclusion evidence. Do not label old scores/prices as new-model results. New-model values not verified by this pass are “Not known yet.” Preserve attribution and review-seat sections. |
| `src/superclaude/skills/ccsession-tag/README.md` | LIVE descriptions: current Tier 2b members, next model after Terra, model-order example and profile rows. Dated owner decisions remain historical. |
| `docs/reference/review-panel-live7.md` | MIXED: current Tier 2b and Tier 3 lists need the swap; historical owner attribution and experiment results stay unchanged. |
| `src/superclaude/skills/sc-implement-protocol/refs/retry.md` and `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md` | MIXED: the ladder's “now holds glm-5.3” explanation names current Tier 3. Update that current label, or explicitly date the old observation; do not change any rung, variable or family rule. Keep mirrored text consistent if edited. |
| `tests/unit/test_ccsession_tag.py` | LIVE package assertions: profile IDs/windows, picker curation and aliases. Some fake catalogs also deliberately contain older/unrelated IDs; preserve negative coverage instead of bulk replacing all strings. |
| `tests/unit/test_ccsession_tiers.py` | MIXED: tier/picker/failover fixtures and named-window checks are the behavioral regression floor. Update fixture/expectation pairs coherently if advancing them to the new layout. Dated failure payloads/observations may remain old. |
| `tests/skills/test_model_alias_policy.py` | LIVE authority comes from packaged gateway-tier IDs. The two new IDs currently appear as rejected examples; remove them from unknown cases once maintained and verify positive cases, while retaining genuine unknown/native/malformed/review-seat rejection coverage and exact pins. |
| `tests/review/test_review_panel.py` and `tests/review/test_review_panel_live7.py` | LIVE packaged-tier expectations and candidate lists need corresponding updates. |
| `tests/review/test_review_panel_reflect_profile.py` and `tests/review/fixtures/panel-golden-packaged-tiers.json` | LIVE packaged-data hash and resolution golden. Refresh this golden from actual deterministic resolution, including nested hashes, not by renaming IDs in hash text. |
| `tests/review/fixtures/review-tiers.frozen-1.0.0.json`, `tests/review/fixtures/panel-golden-default-live7.json`, `tests/review/fixtures/reflect_cards/yaml-priority.yaml`, `tests/cli/reflect/fixtures/panel_lint_legacy/` | FROZEN/HISTORICAL: retain old IDs. The exclusion suite intentionally loads frozen tiers and compares their separate golden. Legacy cards describe returned model classes, not a current configuration source. |
| `tests/swarm/test_coder_tier_env_2026_10.py` | DATED synthetic environment and vendor/pool tests. It may retain its old layout; it is not the authority for this repository's packaged tiers. Add a focused new-ID vendor check only if needed, without rewriting the old event as current. |
| `tests/swarm/test_e2e_real_proxy.py` | OPT-IN real-network tests with explicitly dated observed models. Do not silently rewrite reliability/latency evidence into claims about new IDs. Not required for this data-only change; new live support is recorded separately. |
| `tests/skills/test_implement_launch_alias.py` | SYNTHETIC/OBSERVED environments, not packaged-model authority. Retain unless an actual dependency requires an update; run as adjacent regression coverage. |
| `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, `src/superclaude/agents/issue-worker-t3.md`, `docs/designs/sc-issue-command.md` | HISTORICAL decisions and exact worker pins. Preserve prior GLM/Qwen history; do not migrate pinned agents in this story. |
| `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` | Existing data-driven curation, aliasing and named failover support the swap. Old GLM comments record dates of observed image/effort errors and should stay factual. No new proxy logic is indicated. |
| `src/superclaude/skills/ccsession-tag/models.py` | Existing validation, cache/version selection and env slot/window resolution; no code redesign indicated. |
| `src/superclaude/cli/eval/suites/model_capability_matrix.yaml` | Unrelated Qwen example; not a swap target. |
| `CHANGELOG.md`, `.dev/tasks/`, `.dev/research/`, `.dev/reflect/`, prior iteration/story artifacts | HISTORICAL: preserve past model names, observations and plan snapshots. Current #926 decision/check artifacts are new evidence, not reasons to rewrite earlier records. |
| Separate Coder `templates/VSCode-AIDev02/aienv.d/defaults.sh` | COORDINATION ONLY: workspace tier native IDs/windows come from outside this repository. No external mutation or new issue is authorized by this worker. Record the needed coordinated change without claiming it happened. |
| `.claude/` development copies | GENERATED: later implementation syncs from source and verifies; never hand-edit or stage mirrors. |

## Analysis

Following the installed `/sc:analyze` command without a depth override. Worktree root: `/home/coder/workspaces/worktrees/IronClaude/issue-926`; inspected HEAD equals `origin/integration` at `d42e1b24198ed74cadaa6ac132fb687a96e62fd0`.

Codegraph: index_state=fresh, checked_at=2026-11-30T02:57:04Z; access=cli; degraded: graph:unlisted. The CLI version is 1.6.2 and reported an up-to-date local index (with an older-engine advisory). No codegraph MCP lookup tools or Auggie tools are exposed to this worker. As the command requires for CLI-only access, discovery, scanning and dependency checks used Glob, Grep and Read. No indexing or source modification occurred.

### Prioritized findings

1. **Medium — New maintained IDs conflict with policy test examples.** The old issue inventory predates #935. That change introduced negative agent-model cases for precisely the two now-requested models. The maintained-ID set is computed from packaged gateway tiers, so updating data without correcting those examples will make the negative tests fail. Existing dynamically parameterized positive tests should then cover their maintained aliases; add explicit swap assertions if needed for clarity. Keep native request IDs distinct from `claude-gw-` picker IDs, preserve alias-only command/skill frontmatter and exact owner pins.
2. **Medium — Supported context maxima remain unknown.** The orchestrator reports raw catalog membership and successful tiny direct native requests with exact response model IDs for both replacements. Catalog/detail metadata does not include limits; the checked model-info endpoints do not supply matching metadata. These prove neither 1M support nor delivery through a discoverable Agent. Bounded planning default supplied by the orchestrator: preserve the existing configured profile/per-model/tier windows, explicitly label maxima UNVERIFIED, and do not run a giant-context experiment or block the data swap on one. Record any configured value as policy, not measured support.
3. **Medium — Packaged review hash must be refreshed, frozen history must not.** `tests/review/test_review_panel_reflect_profile.py:75-91` hashes the whole packaged tier object and compares resolutions with the packaged golden. Even a note-only data change affects its hashes, as #941 demonstrated. The exclusion suite instead loads frozen tier data with its own frozen golden. Refresh only the live packaged golden and verify the frozen pair remains unchanged.
4. **Medium — Old metrics cannot be transferred to new names.** The tier document mixes current membership with dated score, price and gateway observations. In-place replacement in current membership is appropriate; silently renaming measured scoreboard rows would invent measurements for the replacement models. Preserve old evidence with dated/historical status, and mark new-model scores/prices unknown unless independently verified. Preserve `GLM-5.3-Flash`, which is not `glm-5.3`, and unrelated Qwen IDs.
5. **Low — Cache version can conceal a same-version data edit.** `models.py:233-244` considers downloaded data before bundled data and chooses the maximum version. Equal versions retain the earlier cached candidate. Advance the bundled data version when changing model content; reuse existing version/cache behavior and its tests rather than adding migration logic.
6. **Low — Repo data is not deployed workspace tier data.** Ccsession's tier object contains env slot names. Runtime native IDs/windows come from workspace defaults. A repository change does not mutate those defaults, so old workspace tiers can still show old members until coordinated. Preserve slot names, access rules, alias suffix conventions, production silent fallback and review-seat distinctions. No new resolver or cross-repository write is needed here.

### Verification evidence and limits

The orchestrator, not this worker, observed 89 raw catalog entries and exact `glm-5.4`/`qwen4-max` spellings. Old `Qwen3.8-max` and unrelated Qwen entries remain available, which is consistent with choosing a specific configured predecessor rather than retiring all Qwen IDs. Its tiny direct requests each returned HTTP 200, a message ending with `end_turn`, and response `model` equal to the requested ID; usage was GLM 17 input/3 output and Qwen 27 input/17 output. These are response-reported identities for those requests, not independently proven backend implementation identities or quality evaluations. The orchestrator will preserve the raw/redacted check as the single #915/#922/#926 record.

Catalog `include_metadata=true` and individual `/cli/v1/models/<id>` details reported only `created`, `id`, `object`, `owned_by`; root `/model/info` returned unrelated Claude entries and `/cli/model/info` returned 404. Backend context maxima remain UNVERIFIED. Local curated `/v1/models` still lists the old configured IDs; it is not a raw catalog and does not contradict new upstream availability.

The inspected #915 pilot states no GLM/Qwen gateway smoke was sent and availability was not checked there. Do not rewrite that earlier record as a successful or failed availability test. Its failed project-Agent discovery also remains unverified; a direct native response now does not repair the old Agent-discovery result. A named ID remains **not a pin**: production silent fallback and evaluation INVALID rules remain in force.

### Smallest complete implementation and testing scope

Keep the change data/text/fixture-only unless a concrete regression proves otherwise. Replace exact native IDs and their current labels in place, update current docs, advance model-data version, correct package-dependent expectations and policy examples, and regenerate the live packaged golden. No new framework, automatic upgrade tool, provider research project, routing abstraction or external Coder edit is required.

The smallest complete local regression gate covers both package launch surfaces and review consumers, not just the tier fixture file:

```text
uv run pytest tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py tests/review tests/skills/test_model_alias_policy.py tests/skills/test_implement_launch_alias.py
```

Add or adapt focused assertions in existing tests for exact profiles/picker aliases, display labels, preserved ordering in tiers 2/2b/3, matching names/classes, unchanged unrelated IDs, retained configured windows and new maintained agent aliases. Fake gateway catalogs should contain both replacements and the old IDs to demonstrate curation selects the requested new pair rather than merely hiding missing models. Keep genuine unknown/malformed/native/review-seat rejection checks. Existing stubbed tier tests exercise windows, named fallback and 429 behavior without changing routing rules. Existing cache/version tests plus a focused higher-bundle-versus-old-cache case can establish that the new data wins.

Run the historical frozen-golden suite unchanged as part of `tests/review`. Check a targeted diff/search to show old IDs remain only in explicitly historical or synthetic contexts, except separately coordinated runtime env. Run `make sync-dev` and `make verify-sync` for generated copies, and `make lint` as the issue already asks. The live direct checks have already been supplied by the orchestrator; do not spend tokens repeating them or claim a backend maximum-context test. The issue body additionally requests full `uv run pytest`; retain that later regression gate or explicitly record any narrowed gate and its reason rather than silently dropping the requirement.

### Domain assessment and effort

Quality/architecture: existing data-driven loaders, curation and resolution are sufficient; dependency risk lies in tests, cached version precedence and documentation accuracy. Security/performance: no new executable path, credential handling or algorithm is proposed, so this pass found no issue-specific security or performance finding; this is not a security audit of the entire proxy. Metrics are limited to the inspected scope and evidence above; no runtime benchmark or coverage percentage was measured.

Estimate: 3 hours in one model-configuration area (about 0.5 hour inventory/evidence/decisions, 1 hour data/docs/fixtures, 1 hour targeted tests/sync and 0.5 hour review). Under the installed claim rubric this is simple (up to 4 hours). Use the story's quick written workflow and its printed implement plan; main-session decisions can resolve the remaining wording without expanding the work into context-limit research. This pass did not edit source, run tests, call the gateway or write GitHub.
