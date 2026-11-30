# Model aliases and ccsession tiers

This page describes the model environment checked on 2026-11-29. The selection policy and agent-file route shipped in [PR #935](https://github.com/IronbellyOrg/IronClaude/pull/935) for issue #915 are current. [Issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) still owns the agent-file migration; this page does not claim that migration is complete.

## The mapping

In a ccsession tier workspace, the [launcher](../../src/superclaude/skills/ccsession-tag/ccsession) replaces an alias variable only when the workspace owner may use its tier. For an owner with access to all three tiers, the exports are:

| Alias | Requested picker ID | Export |
|---|---|---|
| `opus` | `claude-gw-tier1a[1m]` | `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a[1m]` |
| `sonnet` | `claude-gw-tier1b[1m]` | `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b[1m]` |
| `haiku` | `claude-gw-tier2[1m]` | `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2[1m]` |

These exact values were also observed in this workspace on 2026-11-29. They identify requested tiers, not the backend that answered. The `[1m]` suffix is part of the exported request; it does not prove a backend identity or override the configured tier/model windows.

The launcher reads the owner's usable tiers through [models.py](../../src/superclaude/skills/ccsession-tag/models.py), using the same `tier_access` rules as the local proxy. A tier absent from that list leaves its variable exactly as inherited; an unreadable list leaves all three unchanged. An owner limited to tier2 and tier3 therefore gets only the haiku replacement above. The list is read before that launch's model-data refresh, so refreshed access/model data affects the next launch. Outside tier mode the launcher does not override these variables either: inherited settings, or Claude Code's own defaults when unset, remain in effect. No current machine-local defaults-file contents are assumed here.

The existing [launcher tests](../../tests/unit/test_ccsession_tiers.py) cover full access, limited access, inherited values, missing tiers and non-tier launches.

## Tier requests, named IDs and review seats

A tier request selects a configured ordered fallback list. See [current tier contents and windows](../../src/superclaude/skills/ccsession-tag/MODEL-TIERS.md#1-tiers-at-a-glance) rather than a second copy of model names here. Tier settings and access can differ by workspace; packaged data alone is not proof of live availability.

Named picker IDs select a model to try first, not a guaranteed backend. In [models.py](../../src/superclaude/skills/ccsession-tag/models.py), `gateway_alias` creates a lowercase `claude-gw-` name from a non-native model ID, sanitizing other punctuation to hyphens. `assign_aliases` adds `-2`, `-3` and so on for collisions in input order. Native Claude/Anthropic IDs retain their native spelling in the picker. Picker visibility is broader than what repository agent frontmatter may name; the policy below is the authority for that boundary.

[review-tiers.default.json](../../src/superclaude/cli/review/data/review-tiers.default.json) has six gateway-tier alias entries, for tier1a, tier1b, tier2, tier2b, tier3 and tier4. Its three legacy keys `tier5a`, `tier5b` and `tier5c` instead hold `review-seat-5a`, `review-seat-5b` and `review-seat-5c`: labels for review-panel seats, **not ccsession tiers**. The 14 entries in its `names` map are display metadata, not a live served-model inventory or an agent-ID allow-list.

## What a primitive may name

The [model-policy test](../../tests/skills/test_model_alias_policy.py) enforces these boundaries:

- Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A missing model field is still skipped; issue #916 owns migration, not this documentation change.
- Ordinary agent frontmatter may also use a known tier picker ID or maintained named picker ID, optionally ending in `[1m]`. Unknown names/tiers and raw native IDs fail. Exact worker and owner pins below take precedence.
- Known tier names come from packaged [ccsession-models.json](../../src/superclaude/skills/ccsession-tag/ccsession-models.json). Maintained named IDs come from the gateway-tier rows of packaged review data, in file order, through `assign_aliases`. Review seats, image-picker entries and display metadata do not add agent IDs. This static allowance establishes neither workspace access nor gateway availability.
- `MODEL_ID_LOCATIONS` permits tier and named gateway text in `src/superclaude/agents/` and `src/superclaude/cli/review/data/`. Its `src/superclaude/cli/eval/slots/` entry is an **UNVERIFIED conditional reserve**, only if slot data later ships there; the folder need not exist. No shipped eval framework is inferred from that reserve.
- The text scanner covers the existing `agents`, `commands`, `skills`, `cli`, `hooks` and `core` subtrees and listed text suffixes. Gateway-ID text outside approved folders or retained launcher/protocol exceptions fails; trailing-slash folder boundaries reject neighboring names such as `data.json` and `slots-extra/`.
- Existing Python native-ID selection, Markdown native-ID model-flag, reflect alias/default, cleanup-audit pin and issue-chain alias guards remain unchanged.

### Allow-list

- `issue-worker-t3` pins `claude-gw-tier2b`, `issue-worker-t2` pins `claude-gw-tier2` and `issue-worker-t1` pins `claude-gw-tier1b` in their [agent definitions](../../src/superclaude/agents/). The worker names are protocol labels, not ccsession tier numbers. The third worker's existing `effort: low` exception remains; no new effort-compatibility proof is claimed.
- The [issue-worker tier rules](../../src/superclaude/skills/sc-issue-protocol/refs/tiers.md#t1---t2-fallback) allow exactly one retry from unavailable `issue-worker-t1` to sibling `issue-worker-t2`, with the same job/inputs/output paths and no per-call model override. There is no fallback for T2 or T3. If T2/T3 or the T2 fallback cannot be served, the protocol stops with `E-TIER-UNAVAILABLE`. **There is no alias fallback**; switching sibling definitions is different from substituting an alias.
- `OWNER_MODEL_PINS` keeps `auggie-reviewer` and `eval-suite-author` at exactly `opus`; changing either to another alias or ID fails. Each entry has an existence check. `sc-bare-review` keeps `sonnet`. No production model field changes here.
- `TIER_TEXT_ALLOWED` retains the issue-protocol and ccsession-tag text exceptions. This is not permission for ID-valued skill or command frontmatter.

### Owner decisions of 2026-11-27

These short quotes record the decisions, not new approvals. PR #935 shipped the selection policy; issue #916's remaining migration is separate.

| Decision | Recorded owner answer and current boundary |
|---|---|
| [D1: maintained IDs](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7227206185) | "I approve decision D1 to a partial reversal". The historical answer left agent-versus-skill/command scope open. The shipped policy allows maintained IDs for ordinary agents while keeping skill/command frontmatter alias-only. |
| [D4: failover](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "A: production accepts failover silently." Named requests are not backend pins; evaluation substitution still invalidates scoring. |
| [D6: owner pins](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "b: keep `opus` as owner-approved exceptions." Applies to `auggie-reviewer` and `eval-suite-author`. |
| [D7: bare review](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "Follow the caller." `sc-bare-review` retains its `sonnet` alias. |
| [D10: issue workers](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "Keep the pin map." The three exact worker pins and unavailable-tier stop stay. |
| [D12: per-call exceptions](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7229502249) | "Accept as exceptions." Existing per-call aliases in `sc-recommend` and `sc-adversarial-protocol` remain exceptions until the Agent model list widens. Whether the adversarial protocol's "opus or sonnet" prose is a real launch value remains **UNVERIFIED**. |

## Agent-call limit and agent-file route

The exposed Agent-call `model` parameter takes the aliases `sonnet`, `opus`, `haiku` or `fable` in the 2026-11-29 schema probe. A named or tier ID is excluded by that schema; no invalid-schema call was sent. This enum does not expand the repository's alias-only skill/command frontmatter policy.

The [subagent documentation](https://code.claude.com/docs/en/sub-agents) permits a full model ID in an agent definition. The route uses an authored project file, not generated files or remapped aliases:

1. Create `.claude/agents/<name>.md` with matching `name:` and a literal maintained picker ID in `model:`, for example `model: claude-gw-tier2`. Include the normal instructions and tool limits.
2. Once the type is discoverable, call `Agent(subagent_type="<name>", prompt="...")` **without** a `model` argument. People author the file; skills and agents select that same type. Existing alias calls are unchanged.
3. A per-call model overrides frontmatter, so omit it for this route. Environment overrides and installed model-setting spawn hooks also need checking when diagnosing a mismatch. No environment remap or headless subprocess is part of this route.

The route is documented, not proved to deliver a named backend. Issue #915's fresh tier/named scratch launches returned type-not-found; existing issue-worker calls demonstrated only frontend acceptance of known tier-pinned definitions. Neither establishes served identity. Check discovery and availability in the running session, not just file existence. The issue #915 pilot was unscored; no dispatcher or eval framework was built by it. Historical [issue #384](https://github.com/IronbellyOrg/IronClaude/issues/384) alias-frontmatter/command-line probes likewise do not prove current Agent-call backend identity.

## Named requests, failover and evaluation attribution

A **named ID is not a pin**. In [local-gateway-alias-proxy.py](../../src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py), `named_fallback` chooses the allowed tier where the requested native model has the best position, breaking ties by tier number and suffix. It tries that model first, then the other unique models in that tier. Production accepts silent failover.

A named request outside every allowed tier has no local tier fallback and reaches ordinary forwarding. This is not proof the downstream gateway accepts it. The issue #915 probe could not observe excluded-tier acceptance; it remains **UNVERIFIED**. Configured membership, picker listing and an attributable successful response are separate evidence.

### When the proxy tries another model

`_forward_tier` applies the same list-walking rules to tier requests and allowed named requests:

- **Immediate switches:** selected usage, credit/quota, rate-limit, busy/overloaded, unavailable-account, retired/unrouted-model, provider-key and outdated-login errors match `SWITCH_RULES`. These switch immediately and cool down the model, normally for 3600 seconds or the parsed `Retry-After` value.
- **Counted server failures:** other eligible HTTP 408/429/500/502/503/504 replies and cut-off error replies count toward `FAILS_BEFORE_SWITCH`. By default the first two errors return to Claude Code for retry; the third parks the model and tries the next one. The server-error park starts at 300 seconds, doubles on later parks up to 3600 seconds, and resets after a successful response. These defaults are environment-tunable.
- **Context eligibility:** models whose configured window is smaller than the request's tier window, or that are cooling down, are skipped. A backup rejecting a request as too large can advance to another backup.
- **Unsupported request features:** matching HTTP 400 text-only/image rejection or unsupported thinking-effort rejection tries the next model **without parking** the rejecting model. Other request errors are returned rather than treated as model failures.
- **Gateway unreachable:** a connection failure returns HTTP 502 without switching models. This is distinct from a model's error reply.
- **No streamed reply starts:** the default first-byte limit is 300 seconds for streamed tier/allowed-named requests. Expiry parks immediately and tries the next model. Non-streamed requests do not use that timer; it is not a duration limit on a reply already underway.

For every evaluation attempt, retain requested picker ID, resolved native request, observed served ID and its evidence source, effort/context, and outcome separately. Stop new scoring and mark the attempt **INVALID** when unserved, substituted or served identity is unknown. A successful text reply or model self-identification does not prove which backend answered.

The proxy logs `REQUEST alias=... -> real=...` on alias resolution. It separately emits `RESPONSE backend served model=...` only when a model field appears in its bounded initial response sample. There is no shared request identifier or guaranteed pairing: do not match concurrent lines by proximity. Missing metadata, a field outside the sample or absent attribution remains unknown. Frontend resolved-model telemetry is not independent backend proof. Never expose credentials or unrelated request bodies while collecting evidence.

## Known consequences

- **Reflect reviewer diversity.** [count_model_aliases](../../src/superclaude/cli/reflect/runner.py) counts distinct strings across the three alias environment values, falling back to a built-in alias for a blank/unset value. The three suffixed tier requests above count as three. Overlapping tier contents, silent failover and an alias versus an explicit spelling can still reach the same backend: the count does not prove model/provider independence. This page does not prescribe reflect's default; [issue #927](https://github.com/IronbellyOrg/IronClaude/issues/927) owns that change.
- **Implement retry ladder.** The [Model ladder and Launch alias rules](../../src/superclaude/skills/sc-implement-protocol/refs/retry.md#model-ladder) use the primary ladder only when all four variables `T2bModel01`, `T2Model02`, `T1Model02` and `T1Model01` are nonempty. Every primary-ladder adviser launches on `opus`; a picked ID not starting `claude-` gets a `family-fallback` note. Otherwise the separate fallback ladder is `haiku`, `sonnet`, `opus`, and advisers launch with their rung's alias (adviser A can therefore launch on `sonnet`). The two ladders are never mixed. Adviser headers distinguish the requested pick from the launch alias and do not establish which backend served it. This documents the existing workaround; it does not change the ladder or assume current machine-local slot values.
