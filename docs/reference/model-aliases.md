# Model aliases and ccsession tiers

This page describes the model environment checked on 2026-11-29. The selection policy and agent-file route shipped in [PR #935](https://github.com/IronbellyOrg/IronClaude/pull/935) for issue #915 are current. [Issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) gave the 32 agents that had no model line an explicit `model: inherit` and moved the 12 agents that said `model: sonnet` to `claude-gw-tier1b`, the tier the `sonnet` alias resolves to in a tier workspace. [Issue #932](https://github.com/IronbellyOrg/IronClaude/issues/932) is done ([PR #983](https://github.com/IronbellyOrg/IronClaude/pull/983)): the proxy serves a request made for an agent from any tier whatever the person's role, while the person's own `/model` choice keeps the role limit.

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

A tier request selects a configured ordered fallback list. See [current tier contents and windows](../../src/superclaude/skills/ccsession-tag/MODEL-TIERS.md#1-tiers-at-a-glance) rather than a second copy of model names here. Tier settings and access can differ by workspace; packaged data alone is not proof of live availability. An agent file may name a tier outside the owner's role: the shim serves a request made for an agent from any tier (it is marked by the `x-claude-code-agent-id` header), while the picker, the start tier and the person's own `/model` choice keep the role limit.

Named picker IDs select a model to try first, not a guaranteed backend. In [models.py](../../src/superclaude/skills/ccsession-tag/models.py), `gateway_alias` creates a lowercase `claude-gw-` name from a non-native model ID, sanitizing other punctuation to hyphens. `assign_aliases` adds `-2`, `-3` and so on for collisions in input order. Native Claude/Anthropic IDs retain their native spelling in the picker. Picker visibility is broader than what repository agent frontmatter may name; the policy below is the authority for that boundary.

[review-tiers.default.json](../../src/superclaude/cli/review/data/review-tiers.default.json) has six gateway-tier alias entries, for tier1a, tier1b, tier2, tier2b, tier3 and tier4. Its three legacy keys `tier5a`, `tier5b` and `tier5c` instead hold `review-seat-5a`, `review-seat-5b` and `review-seat-5c`: labels for review-panel seats, **not ccsession tiers**. The 14 entries in its `names` map are display metadata, not a live served-model inventory or an agent-ID allow-list.

## What a primitive may name

The [model-policy test](../../tests/skills/test_model_alias_policy.py) enforces these boundaries:

- Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A skill or command with no model field is still skipped. Every agent file except `README.md` states one explicit `model:` value: `inherit` for the 32 agents that had no line before issue #916, enforced by `test_every_agent_has_an_explicit_model_outcome`. The 12 agents that said `model: sonnet` now say `claude-gw-tier1b`, the tier the `sonnet` alias resolves to in a tier workspace; issue #932 (role tier limits must not apply to models named in agent files) is done in PR #983. Each plugin agent copy under `plugins/superclaude/agents/` carries the same `model:` value as its source, enforced by `test_plugin_agent_copies_carry_their_sources_model_line`. Outside a tier workspace `sonnet` follows Claude Code's own default while `claude-gw-tier1b` names a gateway tier; how those 12 agents run there is UNVERIFIED.
- Ordinary agent frontmatter may also use a known tier picker ID or the picker ID of **any gateway model, whether or not it is in a tier** (owner decision of 2026-11-30, below), optionally ending in one `[1m]`. A picker ID is `claude-gw-` plus a lowercase slug of letters, digits, `.` and `-` (the spelling `gateway_alias` produces). Unknown tier-shaped names (`claude-gw-tier99`, `claude-gw-tier5a`), image-generation entries, malformed names, a doubled suffix and raw native IDs fail. Exact worker and owner pins below take precedence and do not gain this allowance.
- Known tier names come from packaged [ccsession-models.json](../../src/superclaude/skills/ccsession-tag/ccsession-models.json). The repository cannot list every model the gateway serves, so for a model name the test checks the spelling, not existence: `claude-gw-made-up-1.0` passes the test and is simply not served. The tier models of the packaged review data (through `assign_aliases`) are the curated set the tests use for examples. Review seats and display metadata add nothing. This static allowance establishes neither workspace access nor gateway availability.
- **A model outside every tier has no tier fallback chain.** `named_fallback` returns nothing for it, so the proxy forwards the request as sent: if the gateway does not serve that model to the user, the request fails with the gateway's own error and no other model answers. A tier ID or a tier model keeps its fallback chain (see "Named requests, failover and evaluation attribution").
- `MODEL_ID_LOCATIONS` permits tier and named gateway text in `src/superclaude/agents/` and `src/superclaude/cli/review/data/`. Its `src/superclaude/cli/eval/slots/` entry is an **UNVERIFIED conditional reserve**, only if slot data later ships there; the folder need not exist. No shipped eval framework is inferred from that reserve.
- The text scanner covers the existing `agents`, `commands`, `skills`, `cli`, `hooks` and `core` subtrees and listed text suffixes. Gateway-ID text outside approved folders or retained launcher/protocol exceptions fails; trailing-slash folder boundaries reject neighboring names such as `data.json` and `slots-extra/`.
- Existing Python native-ID selection, Markdown native-ID model-flag, reflect alias/default and issue-chain alias guards remain unchanged. The cleanup-audit pin guard now expects `audit-scanner` to say `claude-gw-tier1b`.

### Allow-list

- `issue-worker-t3` pins `claude-gw-tier2b`, `issue-worker-t2` pins `claude-gw-tier2` and `issue-worker-t1` pins `claude-gw-tier1b` in their [agent definitions](../../src/superclaude/agents/). The worker names are protocol labels, not ccsession tier numbers. The third worker's existing `effort: low` exception remains; no new effort-compatibility proof is claimed. The one Bash-free screening and judging agent of `/sc:issue --create`, `issue-judge-t2`, pins `claude-gw-tier2` and runs the related-issue check at every depth, with no retry on another tier. The claim-time finder `issue-allowed-files` pins the named model `claude-gw-qwen4-max`, chosen by the frozen rule of the eval of eight candidate models recorded in the issue 1616 plan package under `.dev/tasks/`.
- The [issue-worker tier rules](../../src/superclaude/skills/sc-issue-protocol/refs/tiers.md#t1---t2-fallback) allow exactly one retry from unavailable `issue-worker-t1` to sibling `issue-worker-t2`, with the same job/inputs/output paths and no per-call model override. There is no fallback for T2 or T3. If T2/T3 or the T2 fallback cannot be served, the protocol stops with `E-TIER-UNAVAILABLE`. **There is no alias fallback**; switching sibling definitions is different from substituting an alias.
- `OWNER_MODEL_PINS` keeps `auggie-reviewer` and `eval-suite-author` at exactly `opus`; changing either to another alias or ID fails. Each entry has an existence check. `sc-bare-review` keeps `sonnet`. No production model field changes here.
- `TIER_TEXT_ALLOWED` retains the issue-protocol and ccsession-tag text exceptions. This is not permission for ID-valued skill or command frontmatter.

### Owner decisions (2026-11-27 and 2026-11-30)

These short quotes record the decisions, not new approvals. PR #935 shipped the selection policy; the move of the 12 `sonnet` agents to `claude-gw-tier1b` (issue #916) followed once issue #932 was done (PR #983) and is separate.

| Decision | Recorded owner answer and current boundary |
|---|---|
| [D1: maintained IDs](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7227206185) | "I approve decision D1 to a partial reversal". The historical answer left agent-versus-skill/command scope open. The shipped policy allows maintained IDs for ordinary agents while keeping skill/command frontmatter alias-only. |
| [D4: failover](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "A: production accepts failover silently." Named requests are not backend pins; evaluation substitution still invalidates scoring. |
| [D6: owner pins](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "b: keep `opus` as owner-approved exceptions." Applies to `auggie-reviewer` and `eval-suite-author`. |
| [D7: bare review](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "Follow the caller." `sc-bare-review` retains its `sonnet` alias. |
| [D10: issue workers](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969) | "Keep the pin map." The three exact worker pins and unavailable-tier stop stay. |
| [D12: per-call exceptions](https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7229502249) | "Accept as exceptions." Existing per-call aliases in `sc-recommend` and `sc-adversarial-protocol` remain exceptions until the Agent model list widens. Whether the adversarial protocol's "opus or sonnet" prose is a real launch value remains **UNVERIFIED**. On 2026-12-01 the supervising session relayed in chat that D12 also covers the two per-call sites of `sc-reflect-protocol`, which the D12 comment does not name: section 7.1 starts `reflect-reviewer` with a per-call model class from its rotation table, and section 11.3 picks a model class for `confidence-calibrator` by a rule. They stay as listed exceptions and the reflect protocol is unchanged. In a tier workspace a `sonnet` per-call alias resolves to `claude-gw-tier1b[1m]` (see the mapping above), so the two sites do not bypass tier 1b when they pick `sonnet`. Whether the literal Agent-call argument for `confidence-calibrator` is written anywhere remains **UNVERIFIED**. |
| A model in no tier (2026-11-30, no GitHub comment) | Clay, Mon 30 Nov 2026, 6:17 PM Central, relayed by the supervising session in chat: "YES, an agent file may use a model that is in no tier." Applies to ordinary agent files in `src/superclaude/agents/`; skills, commands, pinned agents and per-call IDs are unchanged. |

## Agent-call limit and agent-file route

The exposed Agent-call `model` parameter takes the aliases `sonnet`, `opus`, `haiku` or `fable`. An agent call can still reach a tier or named model by three other routes (inherit, session override, launch-time alias targets); see "Routes for agent calls" below.

On 2026-11-30 an Agent call with `model: "claude-gw-tier2"` was refused before any agent started, with `InputValidationError: Invalid option: expected one of "sonnet"|"opus"|"haiku"|"fable"`. A tier ID or a named ID therefore cannot ride on a per-call `model`, and per-call IDs stay alias-only. This enum does not expand the repository's alias-only skill/command frontmatter policy.

The [subagent documentation](https://code.claude.com/docs/en/sub-agents) permits a full model ID in an agent definition, and that is the supported route. It uses an authored project file, not generated files or remapped aliases:

1. Create `.claude/agents/<name>.md` with matching `name:` and a literal maintained picker ID in `model:`, for example `model: claude-gw-tier2`. Include the normal instructions and tool limits. Write the file before the session starts. On 2026-11-30 a call in the turn that wrote the file said the type was not found, and the same running session listed it at its next turn (see "What was observed on 2026-11-30").
2. Call `Agent(subagent_type="<name>", prompt="...")` **without** a `model` argument. People author the file; skills and agents select that same type. Existing alias calls are unchanged.
3. A per-call model overrides frontmatter, so omit it for this route. Environment overrides and installed model-setting spawn hooks also need checking when diagnosing a mismatch; `CLAUDE_CODE_SUBAGENT_MODEL` was not set in the parent session on 2026-11-30, and the child sessions inherit that environment (not inspected separately; `artifacts/probe/in-session-sol1m.md`, "Further observations"). No environment remap or headless subprocess is part of this route.

### What was observed on 2026-11-30

These are observations from issue #915 part 2, made through the agent-file route only (no `claude -p`, no direct HTTP, no environment remap). The evidence is in the plan package `TASK-WF-issue915Part2-20261130-212020` (`artifacts/probe/` for the probes, `artifacts/pilot/` for the pilot and its proxy log windows).

- **Discovery.** A call made in the same turn that wrote the file said `Agent type ... not found`. The same running session listed the new type at its next turn, and dropped the deleted types at the turn after their files were deleted (`artifacts/probe/in-session-sol1m.md`). Three fresh terminal sessions (the probe, pilot run 1 and pilot run 2), each started with `orca agent launch --surface terminal` after the files existed (launch replies, handles and a live terminal list in `artifacts/probe/launch-records.md`), found every scratch type they used and answered every call.
- **Served model.** For each named-ID call the proxy log showed `REQUEST alias=<picker id> -> real=<native id>`, then `RESPONSE backend served model=<native id>` with the requested native model, then a `TIER ...: ... -> <native id>; answered status=200` line. Models: `gpt-6.1-sol`, `gpt-6.1-terra`, `muse-wonder-1.0`. A tier ID (`claude-gw-tier2`) was served by the first model of tier 2, `gpt-6.1-sol`. The `sonnet` alias baseline was served by `claude-sonnet-5-5`, but its log lines look the same as the session's own traffic, so it is attributed, not proved.
- **`[1m]` suffix.** `model: claude-gw-gpt-6.1-sol[1m]` in an agent file was accepted and served by `gpt-6.1-sol`. The proxy strips the suffix before it logs, so the log cannot show that the suffix was sent; only the accepted file and the served model are evidenced.
- **A model in no tier.** `claude-gw-muse-ember-1.0` is in no allowed tier of this workspace. It was forwarded and served by `muse-ember-1.0`, with no `TIER` line, for the user who ran the probe on 2026-11-30. This is one observation for one user, not a guarantee for other users or other gateway states.
- **Attribution limit.** The log has no request id and is shared with other sessions. Rows were matched by time order from one call at a time, requiring exactly one `REQUEST` line in the call's window. That is consistent evidence, not proof.

### Effort limits observed on 2026-12-01

Thirty agent-file calls, one per model and effort level, each with `model: <picker id>` and `effort: <level>` in the agent file and no per-call `model`. Models that share a tier were never called at the same time, so a swap to another model of the tier could not be hidden. Evidence in `.dev/research/915-effort-limits-20261201/`: `probe-agents/` (the 30 agent files), `call-order.txt` (start time of each round), `proxy-window.txt` (the proxy log lines of the probes, saved as `.txt` because the repository ignores `*.log`) and `agent-call-results.txt` (the one failed call).

| Picker ID | Tier in this workspace | low | medium | high | xhigh | max |
|---|---|---|---|---|---|---|
| `claude-gw-gpt-6.1-sol` | tier2 | served | served | served | served | served |
| `claude-gw-gpt-6.1-terra` | tier2b | served | served | served | served | served |
| `claude-gw-muse-wonder-1.0` | tier2b | served | served | served | served | served |
| `claude-gw-muse-ember-1.0` | none | served | served | served | served | served |
| `claude-gw-qwen4-max` | none (tier3 not allowed here) | served | served | served | served | served |
| `claude-gw-glm-5.4` | none (tier3 not allowed here) | served | **refused** | served | served | served |

"Served" means the proxy log shows the request for that picker ID followed by `RESPONSE backend served model=<the same native model>`, and for a tier member a `TIER ... answered status=200` line; no call was answered by another model. `glm-5.4` at `medium` returned HTTP 400 to the agent call: "This model always engages in thinking and cannot be disabled; please use low, high, or max". The proxy log shows its `REQUEST` line and no served line. That refusal also shows that the agent file's `effort:` reaches the model. Its message lists low, high and max, yet `xhigh` was served; what the client sent for `xhigh` was not recorded.

Consequences:

- An agent file that names `claude-gw-glm-5.4` must set `effort:` to a level the model accepts. With no `effort:` line the agent inherits the caller's effort, which may be `medium`. `tests/skills/test_model_alias_policy.py` (`REFUSED_EFFORTS`) enforces this.
- Where tier3 is allowed, the proxy treats this 400 as "rejects this thinking effort" and moves the same request to the next model of the tier without parking `glm-5.4` (`local-gateway-alias-proxy.py`, `_forward_tier`). A named `glm-5.4` request at `medium` is then answered by another model, silently. That path is read from the code, not observed here, because tier3 is not allowed in this workspace.
- The first model of tier2b, `gpt-6.1-terra`, accepted `medium`. The `effort: low` line of `issue-worker-t3` (pinned to `claude-gw-tier2b`) is therefore no longer needed for that model; it is left unchanged here.
- Context windows were not tested. They remain the configured windows of [MODEL-TIERS.md](../../src/superclaude/skills/ccsession-tag/MODEL-TIERS.md), and maximum supported context per model remains UNVERIFIED.

### Corrections to the route of pull request 935

Pull request #935 documented the route before any run showed which model served a call. Compared with the observations above:

Evidence files are in the plan package `TASK-WF-issue915Part2-20261130-212020`, under `artifacts/`.

| Old wording (pull request #935) | New wording or result | Evidence file |
|---|---|---|
| "A named or tier ID is excluded by that schema" (the rest of that sentence said no schema-breaking call had been sent) | Changed: "was refused before any agent started, with `InputValidationError`". Per-call IDs stay alias-only (confirmed). | `probe/probe-evidence.md` (Fact 1) |
| Route step 2: "Once the type is discoverable, call `Agent(subagent_type=...)` ..." | Changed: "Write the file before the session starts. On 2026-11-30 a call in the turn that wrote the file said the type was not found, and the same running session listed it at its next turn." | `probe/in-session-sol1m.md`; `probe/smoke-results.md` |
| "The route is documented, not proved to deliver a named backend." | Changed: the route served the requested model for three named IDs, one tier ID and one `[1m]` ID, matched to the proxy log by time order only. | `pilot/run2/results.md`; `probe/smoke-proxy-window.log` |
| "Issue #915's fresh tier/named scratch launches returned type-not-found." | Removed. The cause of part 1's not-found results was not established. On 2026-11-30 a call made in the same turn that wrote the agent file said the type was not found, and the same session listed the type at its next turn. | `probe/in-session-sol1m.md` |
| "existing issue-worker calls demonstrated only frontend acceptance of known tier-pinned definitions. Neither establishes served identity." and "The issue #915 pilot was unscored" | Changed: in part 2 the proxy log showed the served model for each named request (time order only), and the part 2 pilot ran from a fresh session with every row VALID or, for the `sonnet` baseline, VALID-WEAK; no dispatcher or eval framework was built. | `pilot/run2/results.md` |
| "Check discovery and availability in the running session, not just file existence." | Confirmed on 2026-11-30: a call in the turn that wrote the file said the type was not found; the type was listed from the next turn. | `probe/in-session-sol1m.md` |
| "optionally ending in `[1m]`" (agent frontmatter) | Confirmed for a named ID: accepted and served by `gpt-6.1-sol`. The proxy strips the suffix before it logs, so the log cannot show it. | `pilot/run2/results.md` (the `issue915-probe-sol1m` row) |
| "The issue #915 probe could not observe excluded-tier acceptance; it remains **UNVERIFIED**." | Changed: `claude-gw-muse-ember-1.0` (in no tier) was served on 2026-11-30, one observation. | `probe/probe-evidence.md` (Fact 3, the `ember` row); `probe/smoke-proxy-window.log` |
| "Maintained named IDs come from the gateway-tier rows of packaged review data" | Changed: a model outside those rows can be served, and on 2026-11-30 the owner decided that an agent file may name it. The policy test now accepts any well-formed gateway picker ID in an agent file; a model in no tier has no tier fallback chain. | `probe/probe-evidence.md`; `tests/skills/test_model_alias_policy.py` (`test_agent_may_name_a_gateway_model_in_no_tier`) |
| "A **named ID is not a pin**" and "Production accepts silent failover." | Not retested. No failover or substitution appeared in the pilot's named requests. | `pilot/run2/proxy-window.log` |

Dated note (2026-12-10): from the date of ccsession model data version `2026-12-10.1`, Muse Ember 1.1 (`muse-ember-1.1`) is the second model of Tier 4 (issue 523). The statements above are about Muse Ember 1.0 (`claude-gw-muse-ember-1.0`), the model probed on 2026-11-30 and 2026-12-01; it is in no tier, and they stay true of it. A named request for Muse Ember 1.1 has no eligible backup, because its 1,000,000 window is larger than every other Tier 4 slot; this is a known limit, not a design goal.

Historical [issue #384](https://github.com/IronbellyOrg/IronClaude/issues/384) alias-frontmatter and command-line probes still do not prove current Agent-call backend identity.

## Routes for agent calls

The Agent tool's `model` parameter takes only `sonnet`, `opus`, `haiku` or `fable`, yet an agent call can reach any gateway model. There are four routes. The first three were run on 2026-12-01 in a fresh session started in an Orca terminal (no headless `claude -p`, no direct HTTP); the agent-file route was run on 2026-11-30 (pull request 960), and its evidence is in "What was observed on 2026-11-30". Launch commands, the proxy log windows and transcript extracts are in `.dev/research/915-agent-routes-20261201/` (`README.md` lists every file). The gateway's own record is the proxy log `~/.cache/ccsession/proxy.log`: `REQUEST alias=<picker id> -> real=<native id>`, `RESPONSE backend served model=<native id>` and, for a tier member, `TIER ... -> <native id>; answered status=200`.

| Route | How a session sets it | What answered the agent call | Gateway record |
|---|---|---|---|
| Inherit | `ccsession <topic> --model <name>`, then an Agent call with no `model`, to an agent whose `model:` is `inherit` or absent | The session's own model | `RESPONSE ... served model=muse-ember-1.0` |
| Session override | `CLAUDE_CODE_SUBAGENT_MODEL=<picker id> ccsession <topic>` | That picker ID, while the parent stays on its tier | `REQUEST alias=claude-gw-muse-wonder-1.0 -> real=muse-wonder-1.0`, `TIER tier2b: ... -> muse-wonder-1.0` |
| Per-call alias | Agent call with `model: opus`, `sonnet` or `haiku`; the target of each alias is set at launch | The model the alias variable names | By default `TIER tier2: T2Model01 -> gpt-6.1-sol` for `haiku` |
| Agent file | `model: <picker id>` in an agent file (see above, pull request 960) | That picker ID | see "What was observed on 2026-11-30" |

**Inherit.** `ccsession routes-inherit-915 --model muse-ember-1.0` started a session on `muse-ember-1.0`, a model in no tier that no other session used (zero `ember` lines in the current log file before). It made one Agent call to a scratch agent with `model: inherit` and one to a scratch agent with no `model` line; neither call had a `model` argument. The child's own transcript records its request start and its answer (04:17:55.815 to 04:17:57.739, and 04:18:38.360 to 04:18:41.652), and both answers name `muse-ember-1.0`. The log holds a `served model=muse-ember-1.0` line in each of those seconds and no `TIER` line, because the model is in no tier. The parent also runs on `muse-ember-1.0`, so the log alone cannot tell parent lines from child lines; the child's transcript times do.

**Session override.** `CLAUDE_CODE_SUBAGENT_MODEL=claude-gw-muse-wonder-1.0 ccsession routes-override-915` started on the default tier of this owner (tier1b). One Agent call, no `model` argument, to an agent with no `model` line. The child's request started at 04:19:18.145; the log shows `REQUEST alias=claude-gw-muse-wonder-1.0 -> real=muse-wonder-1.0` at 04:19:18 and, at 04:19:20, `served model=muse-wonder-1.0` with `TIER tier2b: T2bModel04 -> muse-wonder-1.0; answered status=200`. The parent's own turns in the same seconds stayed on `claude-sonnet-5-5` (`TIER tier1b: T1bModel01`). Not tested: how `CLAUDE_CODE_SUBAGENT_MODEL` ranks against a per-call `model` argument.

**Per-call alias.** In a tier workspace `ccsession` exports the three alias variables itself (see "The mapping"), so a value set in the shell is thrown away: a session started with `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-muse-ember-1.0` answered a `model: haiku` call with `gpt-6.1-sol` (`TIER tier2: T2Model01 -> gpt-6.1-sol` at 04:25:11), the same as the default. A launch can still point the three aliases at three chosen gateway models, by passing a `--settings` argument after the topic, whose `env` block Claude Code applies after the launcher's exports:

```text
ccsession routes-alias-915 --settings '{"env":{"ANTHROPIC_DEFAULT_OPUS_MODEL":"claude-gw-muse-ember-1.0","ANTHROPIC_DEFAULT_SONNET_MODEL":"claude-gw-muse-wonder-1.0","ANTHROPIC_DEFAULT_HAIKU_MODEL":"claude-gw-gpt-6.1-terra"}}'
```

One session, three calls in a row, each to the same scratch agent with only `model` changed:

| Call `model` | Child request to answer | Gateway record |
|---|---|---|
| `opus` | 04:20:04.308 to 04:20:07.106, `muse-ember-1.0` | `REQUEST alias=claude-gw-muse-ember-1.0 -> real=muse-ember-1.0`, then `served model=muse-ember-1.0` |
| `sonnet` | 04:20:09.505 to 04:20:11.922, `muse-wonder-1.0` | `REQUEST alias=claude-gw-muse-wonder-1.0`, then `served model=muse-wonder-1.0`, `TIER tier2b: T2bModel04` |
| `haiku` | 04:20:14.269 to 04:20:15.745, `gpt-6.1-terra` | `REQUEST alias=claude-gw-gpt-6.1-terra`, then `served model=gpt-6.1-terra`, `TIER tier2b: T2bModel01` |

The parent stayed on `claude-sonnet-5-5`. This changes only that session. It does not change the repository's alias-only rule for skill, command and per-call values, and the `--settings` value replaces the tier requests for the whole session, so the three aliases then carry no tier failover chain unless the chosen model is itself in a tier.

**Limits of this evidence.** The proxy log has no request id and is shared with other sessions, so each call was matched by the child's own transcript times (its request start and answer), not by proximity alone. The child's transcript model field is the front end's record of the reply and is not backend proof; the log lines are. Each of the three routes run on 2026-12-01 was run once. Another log reader or another gateway state may differ. An earlier, supervising-session observation on 2026-12-01 at 04:14:30Z (`model: haiku` served by `gpt-6.1-sol`, `TIER tier2: T2Model01 -> gpt-6.1-sol` at 04:14:31) agrees with the default row.

### Context window of a tier or named request

The context limit of a request is configured policy, not a tested backend maximum (context limits were not tested here):

- A tier request (`claude-gw-tier2`, or the `opus`, `sonnet` and `haiku` defaults) has its tier's window, `T<N>_WINDOW`; for example tier2 is 500,000 and tier1b is 850,000 (`models.py:model_window`, [MODEL-TIERS.md](../../src/superclaude/skills/ccsession-tag/MODEL-TIERS.md#1-tiers-at-a-glance)). The proxy skips a model of the tier whose own window is smaller than the tier's (`_forward_tier`, "Context eligibility" below).
- A named model that is in a tier takes the window of the first tier slot that names it (`model_window`). `ccsession --model` uses that number.
- A model in no tier gets **200,000** (`model_window` returns `not in any tier`, and `ccsession` prints a warning), or 1,000,000 only if the picker's `one_million_context` list names it. It is not an unlimited fallback. For a model in no tier the proxy forwards the request as sent and makes no window check.
- The `[1m]` suffix is part of the request string. For a native Claude name, `ccsession --model` adds it only when the window is above 200,000. It does not raise any window.

`tests/unit/test_ccsession_tiers.py` (`test_named_model_window_comes_from_its_tier_slot`) already pins the tier-slot, 200,000 and 1,000,000 cases, so the policy test in `tests/skills/test_model_alias_policy.py` adds nothing for windows.

## Named requests, failover and evaluation attribution

A **named ID is not a pin**. In [local-gateway-alias-proxy.py](../../src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py), `named_fallback` chooses the allowed tier where the requested native model has the best position, breaking ties by tier number and suffix. It tries that model first, then the other unique models in that tier. Production accepts silent failover.

A named request outside every allowed tier has no tier fallback chain and reaches ordinary forwarding: it is sent as asked and never switched to another model, so an unserved model fails with the gateway's error (`named_fallback` returning nothing, then `_proxy`, in `local-gateway-alias-proxy.py`). One such request, `claude-gw-muse-ember-1.0`, was served on 2026-11-30 (see "What was observed on 2026-11-30"); that is a single observation, not proof the downstream gateway accepts it for every user. Configured membership, picker listing and an attributable successful response are separate evidence.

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

## Role-eval pilot (issue 915, 2026-11-30)

This is a small pilot of the agent-file route, not a model ranking and not a choice of a final model configuration. The Decide module of the review engine (issue #917) is not built, so the pilot used a stand-in for its first role, the grader. The full model matrix and the Decide module remain for [issue #917](https://github.com/IronbellyOrg/IronClaude/issues/917); the move of the 12 `sonnet` production agents to `claude-gw-tier1b` was made under [issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) once issue #932 was done (PR #983).

- **Models (4).** The `sonnet` alias baseline (a tier request that resolves to `claude-sonnet-5-5`), `claude-gw-gpt-6.1-sol` (native `gpt-6.1-sol`), `claude-gw-gpt-6.1-terra` (native `gpt-6.1-terra`) and `claude-gw-muse-wonder-1.0` (native `muse-wonder-1.0`). They are the baseline plus the three models the earlier, unscored pilot tried (Sol, Terra and Wonder), all served through tiers of this workspace. The other stage-one models the owner listed (Ember, GLM, Qwen and the judge panels) are left to the Decide eval.
- **Role.** The grader: given a synthetic decision card and nine fixed questions, answer `PASS` or `FAIL` for each. Two synthetic cards (one well formed with one planted defect, one flawed on purpose), 18 gold answers written before any call. Cards, questions, gold answers and the scorer are in the plan package `TASK-WF-issue915Part2-20261130-212020` (`artifacts/pilot/`).
- **Configuration (1).** Default effort and context, inherited and not set.
- **How it ran.** Scratch agent files in `.claude/agents/`, called with `Agent(subagent_type=...)` and no `model` argument from a fresh terminal session, one call at a time. No headless `claude -p`, no direct HTTP, no environment remap.
- **Validity rule.** A named-ID call counts only if its time window holds exactly one `REQUEST alias=... -> real=...` line for the model, a later `RESPONSE backend served model=<native>` line with the requested native model, and, for a tier member, a `TIER ... -> <native>; answered status=200` line. Anything else is INVALID, and new scoring stops. The `sonnet` baseline has no `REQUEST` line, so its rows can be at best `VALID-WEAK` (attributed, not proved).

Run 1 had one INVALID row (wonder, card B) because the scorer's window ran two seconds past the call's end and also held the next call's `REQUEST` line. The window was shortened to the call's end and the whole pilot was rerun; run 1 is kept in `artifacts/pilot/run1/`.

Run 2, accepted result (`artifacts/pilot/run2/`, all nine rows valid; the baseline rows are `VALID-WEAK`):

| Requested ID | Expected native | Observed served ID | Evidence source | Card | Outcome | Score (of 9) |
|---|---|---|---|---|---|---|
| `sonnet` (baseline) | `claude-sonnet-5-5` | `claude-sonnet-5-5` | served line only | A | VALID-WEAK | 9 |
| `claude-gw-gpt-6.1-sol` | `gpt-6.1-sol` | `gpt-6.1-sol` | REQUEST, served, TIER lines | A | VALID | 9 |
| `claude-gw-gpt-6.1-terra` | `gpt-6.1-terra` | `gpt-6.1-terra` | REQUEST, served, TIER lines | A | VALID | 9 |
| `claude-gw-muse-wonder-1.0` | `muse-wonder-1.0` | `muse-wonder-1.0` | REQUEST, served, TIER lines | A | VALID | 9 |
| `sonnet` (baseline) | `claude-sonnet-5-5` | `claude-sonnet-5-5` | served line only | B | VALID-WEAK | 9 |
| `claude-gw-gpt-6.1-sol` | `gpt-6.1-sol` | `gpt-6.1-sol` | REQUEST, served, TIER lines | B | VALID | 9 |
| `claude-gw-gpt-6.1-terra` | `gpt-6.1-terra` | `gpt-6.1-terra` | REQUEST, served, TIER lines | B | VALID | 8 |
| `claude-gw-muse-wonder-1.0` | `muse-wonder-1.0` | `muse-wonder-1.0` | REQUEST, served, TIER lines | B | VALID | 7 |

Totals of 18: baseline 18, Sol 18, Terra 17, Wonder 16. A ninth call, to an agent file with `model: claude-gw-gpt-6.1-sol[1m]`, was served by `gpt-6.1-sol` (see "What was observed on 2026-11-30"). Effort and context were inherited, not set, for every row. The log lines with timestamps are in `artifacts/pilot/run2/proxy-window.log` and the rows in `artifacts/pilot/results.md`.

Limits: 8 scored calls and one accepted run (run 1 gave 16, 17 and 17 for the baseline, Sol and Terra, and 17 for Wonder when its INVALID row was rescored with the fixed window, so differences of one or two points are noise); no request id in the log, a log shared with other sessions, and matching by time order; the baseline rows cannot be told apart from the session's own traffic; synthetic cards and a stand-in role, not the Decide module. This pilot does not choose a final model.

## Known consequences

- **Reflect reviewer diversity.** [count_model_aliases](../../src/superclaude/cli/reflect/runner.py) counts distinct strings across the three alias environment values, falling back to a built-in alias for a blank/unset value. The three suffixed tier requests above count as three. Overlapping tier contents, silent failover and an alias versus an explicit spelling can still reach the same backend: the count does not prove model/provider independence. This page does not prescribe reflect's default; [issue #927](https://github.com/IronbellyOrg/IronClaude/issues/927) owns that change.
- **Implement retry ladder.** The [Model ladder and Launch alias rules](../../src/superclaude/skills/sc-implement-protocol/refs/retry.md#model-ladder) use the primary ladder only when all four variables `T2bModel01`, `T2Model02`, `T1Model02` and `T1Model01` are nonempty. Every primary-ladder adviser launches on `opus`; a picked ID not starting `claude-` gets a `family-fallback` note. Otherwise the separate fallback ladder is `haiku`, `sonnet`, `opus`, and advisers launch with their rung's alias (adviser A can therefore launch on `sonnet`). The two ladders are never mixed. Adviser headers distinguish the requested pick from the launch alias and do not establish which backend served it. This documents the existing workaround; it does not change the ladder or assume current machine-local slot values.
