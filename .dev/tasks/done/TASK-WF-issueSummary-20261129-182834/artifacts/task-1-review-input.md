start=3a6f7bdffbef54814bbb86f3721ada46f5f1f3bb
Review one task for spec compliance.

Task brief: Task 1: Refresh the model environment page

Update docs/reference/model-aliases.md from the launcher exports in src/superclaude/skills/ccsession-tag/ccsession, picker helpers in models.py and ccsession-models.json, named_fallback and retry branches in local-gateway-alias-proxy.py, count_model_aliases in src/superclaude/cli/reflect/runner.py, the Model ladder and Launch alias sections of src/superclaude/skills/sc-implement-protocol/refs/retry.md, tests/skills/test_model_alias_policy.py and issue 915 owner comments. Read these live sources before authoring their facts. Keep the existing Agent-call sentence compatible with tests/skills/test_implement_launch_alias.py:test_alias_set_matches_doc. Remove unsupported local defaults-file specifics and obsolete plan-relative claims.

Acceptance criteria:
- T1.AC1: The mapping shows the three actual [1m]-suffixed OPUS/SONNET/HAIKU values observed on 2026-11-29, retaining per-owner access, tier-mode, inherited-value and next-launch refresh qualifications. Tier requests and named picker IDs are distinguished, with current tier contents linked through MODEL-TIERS.md's tier-table heading instead of copied names.
- T1.AC2: The page explains immediate-switch versus counted server failures and default park growth, context eligibility, image/effort rejection without parking, gateway-unreachable behavior, named best-tier failover and no-allowed-tier forwarding. Preserve unknown downstream acceptance and requested-versus-served attribution limits, including the lack of log correlation and no proof from model self-identification.
- T1.AC3: Preserve the shipped ordinary-agent maintained-ID permission, alias-only skill/command boundary, exact worker/owner exceptions and per-call Agent alias limit/agent-definition workaround. Quote the six requested decisions D1, D4, D6, D7, D10 and D12 from issue 915 comments with stable comment links and a 2026-11-27 decision date; distinguish current policy from pending issue 916 migration. Describe the actual T1-to-T2 worker fallback rather than claiming no worker fallback at all.
- T1.AC4: Explain the primary retry ladder's opus launches and family-fallback marker separately from the fallback ladder's rung aliases. Explain that reflect counts distinct environment values, not proved backend diversity, without naming reflect's default. Explain six gateway-tier entries versus three review-seat labels, and date/recheck any agent counts without promising issue 916's future state.
- T1.AC5: No brittle source/test line-number citations or unsupported local defaults-file values remain. Existing tests/skills/test_model_alias_policy.py and tests/skills/test_implement_launch_alias.py pass without policy relaxation; source links resolve. Save task-owned verification evidence under ./artifacts/.
Global constraints: 
- Preserve the policy, agent-file route and attribution caveats shipped in PR 935 for issue 915. Its policy is current; issue 916's agent migration alone remains pending. Record the historical owner decisions without presenting the superseded pending premise as current.
- Documentation only (F1: except the golden test data named below): no agent migration, proxy/launcher changes, model-selection/access/window/retry/reflect-default changes, new dependencies or live model evaluation. Do not modify policy-test behavior or relax its boundaries.
- Do not copy model names from tier contents into the reference page. Link its maintained tier table instead. Use stable headings/symbols rather than source/test line numbers. Date any retained inventory.
- Limit delivery changes to docs/reference/model-aliases.md, documentation text in src/superclaude/skills/ccsession-tag/MODEL-TIERS.md and the gateway note in src/superclaude/cli/review/data/review-tiers.default.json, plus (F1) test-data regeneration of tests/review/fixtures/panel-golden-packaged-tiers.json only; runtime data and frozen fixtures stay unchanged. All JSON keys/values outside that note remain byte-for-byte unchanged in parsed form. The story decision annotation is already recorded separately.
- The merged PR 935 shared-file changes have been read and there were no open PRs on the shared files. Preserve them. Issue 926 owns the shared model-tier check; this work runs its targeted regression checks. Never merge. Stage .dev/tasks including artifacts, not .dev/issues or generated .claude mirrors.

Start sha: 3a6f7bdffbef54814bbb86f3721ada46f5f1f3bb
Diff against the start snapshot: diff --git a/docs/reference/model-aliases.md b/docs/reference/model-aliases.md
index 1f266324f..0ca039942 100644
--- a/docs/reference/model-aliases.md
+++ b/docs/reference/model-aliases.md
@@ -1,74 +1,96 @@
 # Model aliases and ccsession tiers
 
-This page records the issue #915 model-selection policy and agent-file route (2026-11-29), alongside the historical issue #384 alias mapping. The mapping section is dated history, not current export evidence; the broader refresh belongs to issue #922.
+This page describes the model environment checked on 2026-11-29. The selection policy and agent-file route shipped in [PR #935](https://github.com/IronbellyOrg/IronClaude/pull/935) for issue #915 are current. [Issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) still owns the agent-file migration; this page does not claim that migration is complete.
 
-## What a primitive may name
+## The mapping
 
-`tests/skills/test_model_alias_policy.py` enforces these boundaries:
+In a ccsession tier workspace, the [launcher](../../src/superclaude/skills/ccsession-tag/ccsession) replaces an alias variable only when the workspace owner may use its tier. For an owner with access to all three tiers, the exports are:
 
-- Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A missing model field is still skipped; migrating agents is issue #916, not this change.
-- Ordinary agent frontmatter may also use a known `claude-gw-tier...` picker ID or maintained named picker ID, optionally ending in `[1m]`. Unknown names/tiers and raw native IDs fail. The exact pins below take precedence over this general permission.
-- Known tier names come from packaged `ccsession-models.json`. Maintained named IDs come from the gateway-tier rows of packaged `review-tiers.default.json`, in file order, through the launcher's `models.py:assign_aliases`. Review seats, image-picker entries and display metadata do not add agent IDs. Examples include `claude-gw-gpt-6.1-sol`, `claude-gw-gpt-6.1-terra`, `claude-gw-gpt-6-luna`, `claude-gw-muse-wonder-1.0` and `claude-gw-muse-wonder-full-1.0`. This static list does not establish a workspace's access or gateway availability.
-- `MODEL_ID_LOCATIONS` permits tier and named gateway text in `src/superclaude/agents/` and `src/superclaude/cli/review/data/`. The `src/superclaude/cli/eval/slots/` entry is an **UNVERIFIED conditional reserve**, only if slot data later ships there; the folder need not exist. The campaign design instead stores slots under `.dev/evals/<campaign>/slots/` (storage layout in `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`); no shipped eval framework location is inferred from it.
-- The text scanner covers the existing `agents`, `commands`, `skills`, `cli`, `hooks` and `core` subtrees and listed text suffixes. Both `claude-gw-tier` and named `claude-gw-` text outside the approved folders or retained launcher/protocol exceptions fail. Trailing-slash folder boundaries reject neighboring names such as `data.json` and `slots-extra/`.
-- Existing Python native-ID selection, Markdown native-ID model-flag, reflect alias/default, cleanup-audit pin and issue-chain alias guards remain unchanged.
+| Alias | Requested picker ID | Export |
+|---|---|---|
+| `opus` | `claude-gw-tier1a[1m]` | `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a[1m]` |
+| `sonnet` | `claude-gw-tier1b[1m]` | `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b[1m]` |
+| `haiku` | `claude-gw-tier2[1m]` | `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2[1m]` |
 
-### Allow-list
+These exact values were also observed in this workspace on 2026-11-29. They identify requested tiers, not the backend that answered. The `[1m]` suffix is part of the exported request; it does not prove a backend identity or override the configured tier/model windows.
 
-- `issue-worker-t3` pins `claude-gw-tier2b`, `issue-worker-t2` pins `claude-gw-tier2` and `issue-worker-t1` pins `claude-gw-tier1b`, each on line 6 of its file under `src/superclaude/agents/`. The worker name `issue-worker-t3` is a label: since the owner decision of 2026-11-12 (issue 488) it runs on ccsession Tier 2b (GPT-6.1 Terra first), the order it had before Tier 3 was cut to GLM-5.3 and Qwen3.8 Max. `issue-worker-t3` also carries `effort: low` because the tier's first model returns an HTTP 400 for the default `medium` effort (issue 516); it is not known that Tier 2b's first model accepts `medium`, so the line stays.
-- The pins are on purpose: when a spawn fails because the picker id is not served, for example outside a ccsession tier workspace, the issue protocol stops with `E-TIER-UNAVAILABLE`, and there is no alias fallback (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md` lines 34 and 40).
-- `OWNER_MODEL_PINS` separately keeps `auggie-reviewer` and `eval-suite-author` at exactly `opus`; changing either to another alias or an ID fails. Each map entry has an existence check and is removed if its agent is removed. `sc-bare-review` keeps its `sonnet` alias. No production model field changes here.
-- `TIER_TEXT_ALLOWED` retains the `src/superclaude/skills/sc-issue-protocol/` and `src/superclaude/skills/ccsession-tag/` text exceptions. This is not permission for ID-valued skill or command frontmatter.
+The launcher reads the owner's usable tiers through [models.py](../../src/superclaude/skills/ccsession-tag/models.py), using the same `tier_access` rules as the local proxy. A tier absent from that list leaves its variable exactly as inherited; an unreadable list leaves all three unchanged. An owner limited to tier2 and tier3 therefore gets only the haiku replacement above. The list is read before that launch's model-data refresh, so refreshed access/model data affects the next launch. Outside tier mode the launcher does not override these variables either: inherited settings, or Claude Code's own defaults when unset, remain in effect. No current machine-local defaults-file contents are assumed here.
 
-## The mapping
+The existing [launcher tests](../../tests/unit/test_ccsession_tiers.py) cover full access, limited access, inherited values, missing tiers and non-tier launches.
 
-Owner decision of 2026-11-05: inside a ccsession tier workspace the launcher sets each variable only when the workspace owner may use its tier, so for an owner who may use all three tiers the aliases resolve as follows:
+## Tier requests, named IDs and review seats
 
-| Alias | Tier model it resolves to | Set by |
-|---|---|---|
-| `opus` | `claude-gw-tier1a` | `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a` |
-| `sonnet` | `claude-gw-tier1b` | `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b` |
-| `haiku` | `claude-gw-tier2` | `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2` |
+A tier request selects a configured ordered fallback list. See [current tier contents and windows](../../src/superclaude/skills/ccsession-tag/MODEL-TIERS.md#1-tiers-at-a-glance) rather than a second copy of model names here. Tier settings and access can differ by workspace; packaged data alone is not proof of live availability.
+
+Named picker IDs select a model to try first, not a guaranteed backend. In [models.py](../../src/superclaude/skills/ccsession-tag/models.py), `gateway_alias` creates a lowercase `claude-gw-` name from a non-native model ID, sanitizing other punctuation to hyphens. `assign_aliases` adds `-2`, `-3` and so on for collisions in input order. Native Claude/Anthropic IDs retain their native spelling in the picker. Picker visibility is broader than what repository agent frontmatter may name; the policy below is the authority for that boundary.
+
+[review-tiers.default.json](../../src/superclaude/cli/review/data/review-tiers.default.json) has six gateway-tier alias entries, for tier1a, tier1b, tier2, tier2b, tier3 and tier4. Its three legacy keys `tier5a`, `tier5b` and `tier5c` instead hold `review-seat-5a`, `review-seat-5b` and `review-seat-5c`: labels for review-panel seats, **not ccsession tiers**. The 14 entries in its `names` map are display metadata, not a live served-model inventory or an agent-ID allow-list.
+
+## What a primitive may name
+
+The [model-policy test](../../tests/skills/test_model_alias_policy.py) enforces these boundaries:
+
+- Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A missing model field is still skipped; issue #916 owns migration, not this documentation change.
+- Ordinary agent frontmatter may also use a known tier picker ID or maintained named picker ID, optionally ending in `[1m]`. Unknown names/tiers and raw native IDs fail. Exact worker and owner pins below take precedence.
+- Known tier names come from packaged [ccsession-models.json](../../src/superclaude/skills/ccsession-tag/ccsession-models.json). Maintained named IDs come from the gateway-tier rows of packaged review data, in file order, through `assign_aliases`. Review seats, image-picker entries and display metadata do not add agent IDs. This static allowance establishes neither workspace access nor gateway availability.
+- `MODEL_ID_LOCATIONS` permits tier and named gateway text in `src/superclaude/agents/` and `src/superclaude/cli/review/data/`. Its `src/superclaude/cli/eval/slots/` entry is an **UNVERIFIED conditional reserve**, only if slot data later ships there; the folder need not exist. No shipped eval framework is inferred from that reserve.
+- The text scanner covers the existing `agents`, `commands`, `skills`, `cli`, `hooks` and `core` subtrees and listed text suffixes. Gateway-ID text outside approved folders or retained launcher/protocol exceptions fails; trailing-slash folder boundaries reject neighboring names such as `data.json` and `slots-extra/`.
+- Existing Python native-ID selection, Markdown native-ID model-flag, reflect alias/default, cleanup-audit pin and issue-chain alias guards remain unchanged.
+
+### Allow-list
 
-When the owner may use the tier, the launcher exports:
+- `issue-worker-t3` pins `claude-gw-tier2b`, `issue-worker-t2` pins `claude-gw-tier2` and `issue-worker-t1` pins `claude-gw-tier1b` in their [agent definitions](../../src/superclaude/agents/). The worker names are protocol labels, not ccsession tier numbers. The third worker's existing `effort: low` exception remains; no new effort-compatibility proof is claimed.
+- The [issue-worker tier rules](../../src/superclaude/skills/sc-issue-protocol/refs/tiers.md#t1---t2-fallback) allow exactly one retry from unavailable `issue-worker-t1` to sibling `issue-worker-t2`, with the same job/inputs/output paths and no per-call model override. There is no fallback for T2 or T3. If T2/T3 or the T2 fallback cannot be served, the protocol stops with `E-TIER-UNAVAILABLE`. **There is no alias fallback**; switching sibling definitions is different from substituting an alias.
+- `OWNER_MODEL_PINS` keeps `auggie-reviewer` and `eval-suite-author` at exactly `opus`; changing either to another alias or ID fails. Each entry has an existence check. `sc-bare-review` keeps `sonnet`. No production model field changes here.
+- `TIER_TEXT_ALLOWED` retains the issue-protocol and ccsession-tag text exceptions. This is not permission for ID-valued skill or command frontmatter.
 
-```text
-ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a
-ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b
-ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2
-```
+### Owner decisions of 2026-11-27
 
-Outside a ccsession tier workspace the launcher sets none of the three variables, so `opus`, `sonnet` and `haiku` keep Claude Code's meaning.
+These short quotes record the decisions, not new approvals. PR #935 shipped the selection policy; issue #916's remaining migration is separate.
 
-Status on 2026-11-05: the ccsession launcher (`src/superclaude/skills/ccsession-tag/ccsession`) exports each of these variables in tier mode only, in the branch that sets `USE_SHIM=1`, and only when the tier is on the workspace owner's list of usable tiers. That list is the output of the `tiers` command of `src/superclaude/skills/ccsession-tag/models.py` (lines 923-935). The command applies `tier_access`, the rule the shim uses (`CCSESSION_ACCESS`, `CCSESSION_TIER_RULES` and the tier list), so the launcher reads the rule without running the shim and adds no second rule. A variable whose tier is not on the list is left exactly as inherited, and when the list cannot be read no variable is exported.
-So an owner limited to tier2 and tier3 gets only `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2` and keeps the inherited opus and sonnet values, for example the real model ids from the workspace defaults file; a workspace whose model list has no tier1a and tier1b behaves the same. The list is read when the launcher starts, before that launch's model-data refresh, so a list changed by the refresh applies from the next launch. The five tests `test_tier_launch_exports_the_alias_variables`, `test_limited_owner_gets_only_the_haiku_alias_variable`, `test_limited_owner_keeps_inherited_alias_values`, `test_workspace_without_tier1a_and_tier1b_exports_only_its_tiers` and `test_non_tier_launch_leaves_the_alias_variables_unset` in `tests/unit/test_ccsession_tiers.py` pin these cases.
-`/etc/aidev02/aienv.d/defaults.sh` still exports real model ids for the same three variables; inside a tier workspace the launcher export replaces the ones for tiers the owner may use and the others stay, and outside one the inherited values stay. Line 92 sets `ANTHROPIC_DEFAULT_HAIKU_MODEL` from `T2Model02` (`glm-5.3`, line 37), line 93 sets `ANTHROPIC_DEFAULT_OPUS_MODEL` from `T1aModel01` (`claude-opus-5-5`, line 23) and line 94 sets `ANTHROPIC_DEFAULT_SONNET_MODEL` from `T1aModel02` (`claude-sonnet-5-5`, line 25).
+| Decision | Recorded owner answer and current boundary |
+|---|---|
+| [D1: maintained IDs](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7227206185) | "I approve decision D1 to a partial reversal". The historical answer left agent-versus-skill/command scope open. The shipped policy allows maintained IDs for ordinary agents while keeping skill/command frontmatter alias-only. |
+| [D4: failover](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "A: production accepts failover silently." Named requests are not backend pins; evaluation substitution still invalidates scoring. |
+| [D6: owner pins](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "b: keep `opus` as owner-approved exceptions." Applies to `auggie-reviewer` and `eval-suite-author`. |
+| [D7: bare review](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "Follow the caller." `sc-bare-review` retains its `sonnet` alias. |
+| [D10: issue workers](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "Keep the pin map." The three exact worker pins and unavailable-tier stop stay. |
+| [D12: per-call exceptions](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7229502249) | "Accept as exceptions." Existing per-call aliases in `sc-recommend` and `sc-adversarial-protocol` remain exceptions until the Agent model list widens. Whether the adversarial protocol's "opus or sonnet" prose is a real launch value remains **UNVERIFIED**. |
 
 ## Agent-call limit and agent-file route
 
-The exposed Agent-call `model` parameter takes the aliases `sonnet`, `opus`, `haiku` or `fable` in the 2026-11-29 schema probe. A named or tier ID is excluded by the schema; no invalid-schema call was sent. This enum does not expand the repository's alias-only skill/command policy.
+The exposed Agent-call `model` parameter takes the aliases `sonnet`, `opus`, `haiku` or `fable` in the 2026-11-29 schema probe. A named or tier ID is excluded by that schema; no invalid-schema call was sent. This enum does not expand the repository's alias-only skill/command frontmatter policy.
 
-The [subagent documentation](https://code.claude.com/docs/en/sub-agents) permits a full model ID in an agent definition. The selected route uses an authored project file, not generated files or remapped aliases:
+The [subagent documentation](https://code.claude.com/docs/en/sub-agents) permits a full model ID in an agent definition. The route uses an authored project file, not generated files or remapped aliases:
 
-1. Create `.claude/agents/<name>.md` with matching `name:` and a literal maintained picker ID in `model:`, for example `model: claude-gw-gpt-6.1-sol`. Include the normal agent instructions and tool limits.
+1. Create `.claude/agents/<name>.md` with matching `name:` and a literal maintained picker ID in `model:`, for example `model: claude-gw-tier2`. Include the normal instructions and tool limits.
 2. Once the type is discoverable, call `Agent(subagent_type="<name>", prompt="...")` **without** a `model` argument. People author the file; skills and agents select that same type. Existing alias calls are unchanged.
-3. A per-call model overrides frontmatter, so omit it for this route. `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` can also override definitions; the probe checked both model-default and force variables and found them unset. No environment change or headless subprocess is part of this route.
-
-The route is documented, not proved to deliver a named backend in this session. Actual fresh tier/named scratch launches returned type-not-found; earlier legitimate issue-worker calls demonstrate only frontend acceptance of existing tier-pinned definitions. Neither result establishes served identity. Discovery and model availability must be checked in the running session, not assumed from the file or this example. The issue #915 package records the failed attempts and the unscored pilot; no dispatcher or eval framework was built. Decide is the first later consumer, not part of this pilot.
+3. A per-call model overrides frontmatter, so omit it for this route. Environment overrides and installed model-setting spawn hooks also need checking when diagnosing a mismatch. No environment remap or headless subprocess is part of this route.
 
-Historical issue #384 probes on 2026-11-05 covered alias frontmatter and the command-line model option, not Agent-call IDs. Their [alias-remap record](../../.dev/issues/384/analysis/probe-alias-remap.md) and [sonnet record](../../.dev/issues/384/analysis/probe-sonnet-alias.md) remain historical observations, not current backend attribution.
+The route is documented, not proved to deliver a named backend. Issue #915's fresh tier/named scratch launches returned type-not-found; existing issue-worker calls demonstrated only frontend acceptance of known tier-pinned definitions. Neither establishes served identity. Check discovery and availability in the running session, not just file existence. The issue #915 pilot was unscored; no dispatcher or eval framework was built by it. Historical [issue #384](https://github.com/IronbellyOrg/IronClaude/issues/384) alias-frontmatter/command-line probes likewise do not prove current Agent-call backend identity.
 
 ## Named requests, failover and evaluation attribution
 
-A **named ID is not a pin**. In `local-gateway-alias-proxy.py`, `named_fallback` chooses the allowed tier where the requested native model has the best position, breaking ties by tier number and suffix. It tries that model first, then the other unique models in the selected tier. Production accepts this silent failover; this change does not alter retry, access or forwarding behavior.
+A **named ID is not a pin**. In [local-gateway-alias-proxy.py](../../src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py), `named_fallback` chooses the allowed tier where the requested native model has the best position, breaking ties by tier number and suffix. It tries that model first, then the other unique models in that tier. Production accepts silent failover.
+
+A named request outside every allowed tier has no local tier fallback and reaches ordinary forwarding. This is not proof the downstream gateway accepts it. The issue #915 probe could not observe excluded-tier acceptance; it remains **UNVERIFIED**. Configured membership, picker listing and an attributable successful response are separate evidence.
+
+### When the proxy tries another model
+
+`_forward_tier` applies the same list-walking rules to tier requests and allowed named requests:
 
-A named request outside every allowed tier has no local tier fallback and reaches the ordinary forwarding path. That is not proof that the downstream gateway accepts it. The issue #915 agent-file probe could not observe acceptance for an excluded-tier model, so that question remains **UNVERIFIED**. Local membership, gateway catalog listing and an attributable successful response are separate evidence.
+- **Immediate switches:** selected usage, credit/quota, rate-limit, busy/overloaded, unavailable-account, retired/unrouted-model, provider-key and outdated-login errors match `SWITCH_RULES`. These switch immediately and cool down the model, normally for 3600 seconds or the parsed `Retry-After` value.
+- **Counted server failures:** other eligible HTTP 408/429/500/502/503/504 replies and cut-off error replies count toward `FAILS_BEFORE_SWITCH`. By default the first two errors return to Claude Code for retry; the third parks the model and tries the next one. The server-error park starts at 300 seconds, doubles on later parks up to 3600 seconds, and resets after a successful response. These defaults are environment-tunable.
+- **Context eligibility:** models whose configured window is smaller than the request's tier window, or that are cooling down, are skipped. A backup rejecting a request as too large can advance to another backup.
+- **Unsupported request features:** matching HTTP 400 text-only/image rejection or unsupported thinking-effort rejection tries the next model **without parking** the rejecting model. Other request errors are returned rather than treated as model failures.
+- **Gateway unreachable:** a connection failure returns HTTP 502 without switching models. This is distinct from a model's error reply.
+- **No streamed reply starts:** the default first-byte limit is 300 seconds for streamed tier/allowed-named requests. Expiry parks immediately and tries the next model. Non-streamed requests do not use that timer; it is not a duration limit on a reply already underway.
 
-For every evaluation attempt, retain requested picker ID, resolved native request, observed served ID and its evidence source, effort/context, and outcome as separate fields. Stop new scoring and mark the attempt **INVALID** when unserved, substituted, or served identity is unknown. A successful text reply or model self-identification does not prove which backend answered.
+For every evaluation attempt, retain requested picker ID, resolved native request, observed served ID and its evidence source, effort/context, and outcome separately. Stop new scoring and mark the attempt **INVALID** when unserved, substituted or served identity is unknown. A successful text reply or model self-identification does not prove which backend answered.
 
-The proxy logs `REQUEST alias=... -> real=...` when an alias resolves. It separately emits `RESPONSE backend served model=...` if it finds a model field in its bounded initial response sample. These lines have no shared request identifier or guaranteed pairing; do not match concurrent lines merely by proximity. Missing metadata, a response model outside the sample, or absent attribution remains unknown. Frontend resolved-model telemetry is not independent proof of backend delivery. Never expose credentials or unrelated request bodies while collecting evidence.
+The proxy logs `REQUEST alias=... -> real=...` on alias resolution. It separately emits `RESPONSE backend served model=...` only when a model field appears in its bounded initial response sample. There is no shared request identifier or guaranteed pairing: do not match concurrent lines by proximity. Missing metadata, a field outside the sample or absent attribution remains unknown. Frontend resolved-model telemetry is not independent backend proof. Never expose credentials or unrelated request bodies while collecting evidence.
 
 ## Known consequences
 
-- **Reflect reviewer diversity.** When the three variables hold the tier ids, `count_model_aliases` (`src/superclaude/cli/reflect/runner.py` lines 291-310) counts three distinct values. Tier 1a and tier 1b both list Claude Sonnet 5.5 (`src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` lines 38-39), so the reviewers differ less than the count suggests.
-- **Implement retry ladder.** On 2026-11-05 `/etc/aidev02/aienv.d/defaults.sh` exported the four rung variables of that time: the first Tier 3 slot, `T2Model02`, `T1Model02` and `T1Model01` (lines 48, 37, 69 and 67). Since the owner decision of 2026-11-12 (issue 488) rung 0 is `T2bModel01`, the first Tier 2b slot (GPT-6.1 Terra, a GPT-family model, so the family behavior of rung 0 is unchanged); the other three variables are unchanged, and the line of `T2bModel01` in `defaults.sh` is not checked here. The first Tier 3 slot now holds glm-5.3, which is in neither model family, so it is no longer a rung. After Task 5 of this issue's plan, in a workspace that sets the four rung variables the primary ladder of `refs/retry.md` in `sc-implement-protocol` (names at lines 162, 164, 168, 169 and 172) replaces the alias fallback ladder. The Task 5 notes (`artifacts/t5-notes.md` in this issue's plan package) record that with these values rung 1 is a non-Claude model, rungs 0 and 2 are GPT models, and a claude-sonnet executor sits on no primary rung, so its tier is unknown and adviser A takes the top rung.
+- **Reflect reviewer diversity.** [count_model_aliases](../../src/superclaude/cli/reflect/runner.py) counts distinct strings across the three alias environment values, falling back to a built-in alias for a blank/unset value. The three suffixed tier requests above count as three. Overlapping tier contents, silent failover and an alias versus an explicit spelling can still reach the same backend: the count does not prove model/provider independence. This page does not prescribe reflect's default; [issue #927](https://github.com/IronbellyOrg/IronClaude/issues/927) owns that change.
+- **Implement retry ladder.** The [Model ladder and Launch alias rules](../../src/superclaude/skills/sc-implement-protocol/refs/retry.md#model-ladder) use the primary ladder only when all four variables `T2bModel01`, `T2Model02`, `T1Model02` and `T1Model01` are nonempty. Every primary-ladder adviser launches on `opus`; a picked ID not starting `claude-` gets a `family-fallback` note. Otherwise the separate fallback ladder is `haiku`, `sonnet`, `opus`, and advisers launch with their rung's alias (adviser A can therefore launch on `sonnet`). The two ladders are never mixed. Adviser headers distinguish the requested pick from the launch alias and do not establish which backend served it. This documents the existing workaround; it does not change the ladder or assume current machine-local slot values.

Codegraph context
index_state: fresh
checked_at: 2026-11-29T18:33:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-922
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-922
call codegraph only when index_state: fresh, never to widen scope
No production symbol definition, signature or behavior changes. Documentation consumers found on the Grep/Read floor: tests/skills/test_implement_launch_alias.py:test_alias_set_matches_doc and tests/skills/test_model_alias_policy.py; Task2 also reaches tests/review/test_review_panel_reflect_profile.py:test_packaged_tiers_hash_and_resolutions_are_pinned.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
