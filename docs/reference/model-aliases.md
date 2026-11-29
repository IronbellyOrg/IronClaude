# Model aliases and ccsession tiers

This page records the issue #915 model-selection policy and agent-file route (2026-11-29), alongside the historical issue #384 alias mapping. The mapping section is dated history, not current export evidence; the broader refresh belongs to issue #922.

## What a primitive may name

`tests/skills/test_model_alias_policy.py` enforces these boundaries:

- Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A missing model field is still skipped; migrating agents is issue #916, not this change.
- Ordinary agent frontmatter may also use a known `claude-gw-tier...` picker ID or maintained named picker ID, optionally ending in `[1m]`. Unknown names/tiers and raw native IDs fail. The exact pins below take precedence over this general permission.
- Known tier names come from packaged `ccsession-models.json`. Maintained named IDs come from the gateway-tier rows of packaged `review-tiers.default.json`, in file order, through the launcher's `models.py:assign_aliases`. Review seats, image-picker entries and display metadata do not add agent IDs. Examples include `claude-gw-gpt-6.1-sol`, `claude-gw-gpt-6.1-terra`, `claude-gw-gpt-6-luna`, `claude-gw-muse-wonder-1.0` and `claude-gw-muse-wonder-full-1.0`. This static list does not establish a workspace's access or gateway availability.
- `MODEL_ID_LOCATIONS` permits tier and named gateway text in `src/superclaude/agents/` and `src/superclaude/cli/review/data/`. The `src/superclaude/cli/eval/slots/` entry is an **UNVERIFIED conditional reserve**, only if slot data later ships there; the folder need not exist. The campaign design instead stores slots under `.dev/evals/<campaign>/slots/` (storage layout in `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`); no shipped eval framework location is inferred from it.
- The text scanner covers the existing `agents`, `commands`, `skills`, `cli`, `hooks` and `core` subtrees and listed text suffixes. Both `claude-gw-tier` and named `claude-gw-` text outside the approved folders or retained launcher/protocol exceptions fail. Trailing-slash folder boundaries reject neighboring names such as `data.json` and `slots-extra/`.
- Existing Python native-ID selection, Markdown native-ID model-flag, reflect alias/default, cleanup-audit pin and issue-chain alias guards remain unchanged.

### Allow-list

- `issue-worker-t3` pins `claude-gw-tier2b`, `issue-worker-t2` pins `claude-gw-tier2` and `issue-worker-t1` pins `claude-gw-tier1b`, each on line 6 of its file under `src/superclaude/agents/`. The worker name `issue-worker-t3` is a label: since the owner decision of 2026-11-12 (issue 488) it runs on ccsession Tier 2b (GPT-6.1 Terra first), the order it had before Tier 3 was cut to GLM-5.3 and Qwen3.8 Max. `issue-worker-t3` also carries `effort: low` because the tier's first model returns an HTTP 400 for the default `medium` effort (issue 516); it is not known that Tier 2b's first model accepts `medium`, so the line stays.
- The pins are on purpose: when a spawn fails because the picker id is not served, for example outside a ccsession tier workspace, the issue protocol stops with `E-TIER-UNAVAILABLE`, and there is no alias fallback (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md` lines 34 and 40).
- `OWNER_MODEL_PINS` separately keeps `auggie-reviewer` and `eval-suite-author` at exactly `opus`; changing either to another alias or an ID fails. Each map entry has an existence check and is removed if its agent is removed. `sc-bare-review` keeps its `sonnet` alias. No production model field changes here.
- `TIER_TEXT_ALLOWED` retains the `src/superclaude/skills/sc-issue-protocol/` and `src/superclaude/skills/ccsession-tag/` text exceptions. This is not permission for ID-valued skill or command frontmatter.

## The mapping

Owner decision of 2026-11-05: inside a ccsession tier workspace the launcher sets each variable only when the workspace owner may use its tier, so for an owner who may use all three tiers the aliases resolve as follows:

| Alias | Tier model it resolves to | Set by |
|---|---|---|
| `opus` | `claude-gw-tier1a` | `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a` |
| `sonnet` | `claude-gw-tier1b` | `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b` |
| `haiku` | `claude-gw-tier2` | `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2` |

When the owner may use the tier, the launcher exports:

```text
ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a
ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b
ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2
```

Outside a ccsession tier workspace the launcher sets none of the three variables, so `opus`, `sonnet` and `haiku` keep Claude Code's meaning.

Status on 2026-11-05: the ccsession launcher (`src/superclaude/skills/ccsession-tag/ccsession`) exports each of these variables in tier mode only, in the branch that sets `USE_SHIM=1`, and only when the tier is on the workspace owner's list of usable tiers. That list is the output of the `tiers` command of `src/superclaude/skills/ccsession-tag/models.py` (lines 923-935). The command applies `tier_access`, the rule the shim uses (`CCSESSION_ACCESS`, `CCSESSION_TIER_RULES` and the tier list), so the launcher reads the rule without running the shim and adds no second rule. A variable whose tier is not on the list is left exactly as inherited, and when the list cannot be read no variable is exported.
So an owner limited to tier2 and tier3 gets only `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2` and keeps the inherited opus and sonnet values, for example the real model ids from the workspace defaults file; a workspace whose model list has no tier1a and tier1b behaves the same. The list is read when the launcher starts, before that launch's model-data refresh, so a list changed by the refresh applies from the next launch. The five tests `test_tier_launch_exports_the_alias_variables`, `test_limited_owner_gets_only_the_haiku_alias_variable`, `test_limited_owner_keeps_inherited_alias_values`, `test_workspace_without_tier1a_and_tier1b_exports_only_its_tiers` and `test_non_tier_launch_leaves_the_alias_variables_unset` in `tests/unit/test_ccsession_tiers.py` pin these cases.
`/etc/aidev02/aienv.d/defaults.sh` still exports real model ids for the same three variables; inside a tier workspace the launcher export replaces the ones for tiers the owner may use and the others stay, and outside one the inherited values stay. Line 92 sets `ANTHROPIC_DEFAULT_HAIKU_MODEL` from `T2Model02` (`glm-5.3`, line 37), line 93 sets `ANTHROPIC_DEFAULT_OPUS_MODEL` from `T1aModel01` (`claude-opus-5-5`, line 23) and line 94 sets `ANTHROPIC_DEFAULT_SONNET_MODEL` from `T1aModel02` (`claude-sonnet-5-5`, line 25).

## Agent-call limit and agent-file route

The exposed Agent-call `model` parameter takes the aliases `sonnet`, `opus`, `haiku` or `fable` in the 2026-11-29 schema probe. A named or tier ID is excluded by the schema; no invalid-schema call was sent. This enum does not expand the repository's alias-only skill/command policy.

The [subagent documentation](https://code.claude.com/docs/en/sub-agents) permits a full model ID in an agent definition. The selected route uses an authored project file, not generated files or remapped aliases:

1. Create `.claude/agents/<name>.md` with matching `name:` and a literal maintained picker ID in `model:`, for example `model: claude-gw-gpt-6.1-sol`. Include the normal agent instructions and tool limits.
2. Once the type is discoverable, call `Agent(subagent_type="<name>", prompt="...")` **without** a `model` argument. People author the file; skills and agents select that same type. Existing alias calls are unchanged.
3. A per-call model overrides frontmatter, so omit it for this route. `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` can also override definitions; the probe checked both model-default and force variables and found them unset. No environment change or headless subprocess is part of this route.

The route is documented, not proved to deliver a named backend in this session. Actual fresh tier/named scratch launches returned type-not-found; earlier legitimate issue-worker calls demonstrate only frontend acceptance of existing tier-pinned definitions. Neither result establishes served identity. Discovery and model availability must be checked in the running session, not assumed from the file or this example. The issue #915 package records the failed attempts and the unscored pilot; no dispatcher or eval framework was built. Decide is the first later consumer, not part of this pilot.

Historical issue #384 probes on 2026-11-05 covered alias frontmatter and the command-line model option, not Agent-call IDs. Their [alias-remap record](../../.dev/issues/384/analysis/probe-alias-remap.md) and [sonnet record](../../.dev/issues/384/analysis/probe-sonnet-alias.md) remain historical observations, not current backend attribution.

## Named requests, failover and evaluation attribution

A **named ID is not a pin**. In `local-gateway-alias-proxy.py`, `named_fallback` chooses the allowed tier where the requested native model has the best position, breaking ties by tier number and suffix. It tries that model first, then the other unique models in the selected tier. Production accepts this silent failover; this change does not alter retry, access or forwarding behavior.

A named request outside every allowed tier has no local tier fallback and reaches the ordinary forwarding path. That is not proof that the downstream gateway accepts it. The issue #915 agent-file probe could not observe acceptance for an excluded-tier model, so that question remains **UNVERIFIED**. Local membership, gateway catalog listing and an attributable successful response are separate evidence.

For every evaluation attempt, retain requested picker ID, resolved native request, observed served ID and its evidence source, effort/context, and outcome as separate fields. Stop new scoring and mark the attempt **INVALID** when unserved, substituted, or served identity is unknown. A successful text reply or model self-identification does not prove which backend answered.

The proxy logs `REQUEST alias=... -> real=...` when an alias resolves. It separately emits `RESPONSE backend served model=...` if it finds a model field in its bounded initial response sample. These lines have no shared request identifier or guaranteed pairing; do not match concurrent lines merely by proximity. Missing metadata, a response model outside the sample, or absent attribution remains unknown. Frontend resolved-model telemetry is not independent proof of backend delivery. Never expose credentials or unrelated request bodies while collecting evidence.

## Known consequences

- **Reflect reviewer diversity.** When the three variables hold the tier ids, `count_model_aliases` (`src/superclaude/cli/reflect/runner.py` lines 291-310) counts three distinct values. Tier 1a and tier 1b both list Claude Sonnet 5.5 (`src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` lines 38-39), so the reviewers differ less than the count suggests.
- **Implement retry ladder.** On 2026-11-05 `/etc/aidev02/aienv.d/defaults.sh` exported the four rung variables of that time: the first Tier 3 slot, `T2Model02`, `T1Model02` and `T1Model01` (lines 48, 37, 69 and 67). Since the owner decision of 2026-11-12 (issue 488) rung 0 is `T2bModel01`, the first Tier 2b slot (GPT-6.1 Terra, a GPT-family model, so the family behavior of rung 0 is unchanged); the other three variables are unchanged, and the line of `T2bModel01` in `defaults.sh` is not checked here. The first Tier 3 slot now holds glm-5.3, which is in neither model family, so it is no longer a rung. After Task 5 of this issue's plan, in a workspace that sets the four rung variables the primary ladder of `refs/retry.md` in `sc-implement-protocol` (names at lines 162, 164, 168, 169 and 172) replaces the alias fallback ladder. The Task 5 notes (`artifacts/t5-notes.md` in this issue's plan package) record that with these values rung 1 is a non-Claude model, rungs 0 and 2 are GPT models, and a claude-sonnet executor sits on no primary rung, so its tier is unknown and adviser A takes the top rung.
