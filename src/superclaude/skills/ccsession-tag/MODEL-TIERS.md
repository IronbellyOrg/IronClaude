# Model Tiers, Scores and Prices

One place to see which model sits in which tier, and the evals and prices that put it there.

- **Scores and prices checked:** 2026-09-30 (Muse Wonder rows: 2026-10-14).
- **Packaged membership last changed:** 2026-11-30 (issue 926): `glm-5.4` replaces `glm-5.3` and
  `qwen4-max` replaces `Qwen3.8-max`, in the same positions. New scores and prices are Not known yet.
- **Earlier tier decisions:** 2026-11-11 (owner decisions of 2026-11-10 and 2026-11-11, IronClaude issue 488 and Coder
  issue 494: new Tier 2b, Tier 3 cut to GLM-5.3 and Qwen3.8 Max, Tier 4 adds Claude Haiku 5.5 and Grok 4.7).
  On 2026-11-12 the owner confirmed Claude Haiku 5.5 in Tier 4 as an exception to the placement rules, pinned
  `issue-worker-t3` to Tier 2b and moved retry-ladder rung 0 to `T2bModel01`; no tier contents changed that day.
  Before that 2026-10-28 (Tier 1 split into 1a and 1b, GPT-6.1 Sol added to Tier 2, GPT-6 Luna moved to Tier 4).
- **Where tiers actually take effect:** the Coder workspace env, `IronbellyOrg/Coder` file
  `templates/VSCode-AIDev02/aienv.d/defaults.sh` (`T<N>Model0<M>` slots, for example `T1aModel01`). ccsession profiles live
  in `ccsession-models.json` next to this file. This page is the reasoning behind both; when a tier
  changes, coordinate all three together. The table below describes current packaged review data and desired
  workspace order, not a deployed migration: the defaults inspected on 2026-11-30 still name the old pair.
  No Coder file is changed by issue 926. An owner-filed Coder follow-up must replace existing slots,
  short aliases and `CCSESSION_MODEL_ORDER` together, preserving other order/windows and following
  issue 924 decision 10. Until then, tier aliases use the old external slots; the new named IDs are
  outside those slots and have plain forwarding without local tier fallback.

## Contents

1. [Tiers at a glance](#1-tiers-at-a-glance)
2. [Full scoreboard](#2-full-scoreboard)
3. [By provider](#3-by-provider)
4. [Removed and excluded models](#4-removed-and-excluded-models)
5. [How models are placed](#5-how-models-are-placed)
6. [How to update this page](#6-how-to-update-this-page)
7. [Column meanings and footnotes](#7-column-meanings-and-footnotes)

## Agent-file selection and failover attribution

The issue #915 route uses a literal picker ID (a tier ID, or the ID of any gateway chat model,
in a tier or not; image-generation entries are excluded) in a discoverable project agent's
`model:` frontmatter, then `Agent(subagent_type="<name>", prompt="...")` with no per-call
`model` override. The exposed Agent model argument is alias-only; skill and command frontmatter
also stays alias-only by repository policy. No headless process, generator or environment remap
is introduced. Existing issue-worker pins and their `E-TIER-UNAVAILABLE` stop remain exact;
`auggie-reviewer` and `eval-suite-author` retain `opus`, and `sc-bare-review` retains `sonnet`.
On 2026-11-30 named and tier IDs written in agent files were served as requested when the files
existed before the session started (evidence and limits: `docs/reference/model-aliases.md`).
A file's existence alone does not prove discovery or availability.

A **named ID is not a pin**. `local-gateway-alias-proxy.py:named_fallback` chooses the allowed
tier with the requested model's best position (then tier number/suffix), tries that model first,
then the other unique models in that tier. Production accepts silent failover. A model in no
allowed tier has no tier fallback chain and reaches ordinary forwarding (sent as asked, never
switched to another model); on 2026-11-30 `muse-ember-1.0` was such a model and was served for
one user, which does not establish acceptance for every user; it joined Tier 4 on 2026-12-09
(issue 523), so it now has a tier fallback chain, while a named request for it has none because
its 1,000,000 window is above every other Tier 4 slot. Agent files may name such a model
(owner decision of 2026-11-30). No tier placement, window or runtime access rule changes here.

Evaluation records must separate requested picker ID, resolved native request, observed served ID
and its source, effort/context, and outcome. Stop new scoring and mark **INVALID** when unserved,
substituted, or served identity is unknown; text replies and model self-identification are not
proof. The proxy's alias-resolution REQUEST and sampled backend-model RESPONSE audit lines are
separate, without a shared request ID or guaranteed pairing. The initial response sample may
miss a model field. Do not infer identity from nearby concurrent log lines or frontend telemetry,
and do not expose secrets or unrelated request content when collecting evidence.

The launcher's default aliases request tiers with `[1m]`, only for tiers the workspace owner
may use; other alias variables remain inherited. The suffix identifies a request convention,
not the backend that served it, and does not override the configured windows below.
The review-panel labels `review-seat-5a`, `review-seat-5b` and `review-seat-5c` (legacy review-data
keys `tier5a`, `tier5b`, `tier5c`) are review seats, not ccsession tiers or additions to this table.

## 1. Tiers at a glance

Tier names match the Coder env slots (`T0Model01` is Tier 0, `T1aModel01` is Tier 1a); a tier is a
number with an optional letter. Prices are USD per million tokens (input / cached input / output).
Who starts where and which tiers they see come from `CCSESSION_TIER_RULES` in the same Coder env
file (see the README's "Per-user tiers"): anyone with a Coder role above Member starts on Tier 1b
(Coder issue 445, release `20261104-1`; Tier 1a before that) with every tier and each model listed in the picker; a Member starts on Tier 2 and sees Tiers 2, 2b, 3
and 4 only. That limit applies to the person's own choices (the picker, the start tier, `/model` and
`--tier`). A request made for an agent is served from any tier whatever the person's role, so an agent
file may name a tier the person cannot pick (issue 932). Claude Code marks every agent request with the
header `x-claude-code-agent-id`; the picker and the start tier are unchanged.

Windows are configured policy, not measured backend maxima. The inspected predecessor slots use
850K in Tier 2 and 900K in Tiers 2b/3 (Grok remains 500K). Named launch takes the first matching
slot in tier order; named failover chooses the best list position, so these paths can use different
slots. The replacement profiles and picker large-context settings retain 1,000,000. A model in no
tier gets 1,000,000 only if the picker's `one_million_context` list names it; otherwise
`models.py:model_window` returns the 200,000 default (`not in any tier`), and `ccsession --model`
prints a warning. Neither is proof of backend support (pinned by `tests/unit/test_ccsession_tiers.py`).

On 2026-11-30 the raw gateway catalog listed exact `glm-5.4` and `qwen4-max`; a tiny direct request
to each returned HTTP 200 with the matching response `model`. Catalog/detail responses exposed no
context limits; `/model/info` had no matching models and `/cli/model/info` returned 404. Maximum
supported context is **UNVERIFIED**. These are response-reported IDs, not independently established
provider identities, agent-file discovery or quality scores. One shared check for issues 915/922/926
preserves these observations; the earlier 915 pilot sent neither replacement to the gateway.

| Tier | Role | Models in failover order (gateway id) | Intelligence | Price range | Tier window | ccsession profile |
|---|---|---|---|---|---|---|
| **Tier 0** | Premium. Top-priced reasoning, used on purpose, never by default. | Claude Fable 5.1 (`claude-fable-5-1`), GPT-6 Astra (`gpt-6-astra`) | 52.7-53.4 | $10.00 / $0.25-1.00 / $50.00 | 850K | none |
| **Tier 1a** | Claude frontier. | Claude Opus 5.5 (`claude-opus-5-5`), Claude Sonnet 5.5 (`claude-sonnet-5-5`) | 56.0-57.6 | $2.00-4.00 / $0.20 / $10.00-20.00 | 850K | `claude` (Opus) |
| **Tier 1b** | Frontier mix. Start tier for roles above Member. | Claude Sonnet 5.5 (`claude-sonnet-5-5`), GPT-6.1 Sol (`gpt-6.1-sol`), Muse Wonder Full 1.0 (`muse-wonder-full-1.0`) | 51.8-56.0 | $2.00 / $0.10-0.20 / $10.00; Muse Wonder Full on subscription | 850K | `gpt` (6.1 Sol), `wonderfull` |
| **Tier 2** | Start tier for Members; replacements retain predecessor positions by owner direction. | GPT-6.1 Sol (`gpt-6.1-sol`), GLM 5.4 (`glm-5.4`), Grok 4.7 (`grok-4.7`), Qwen 4 Max (`qwen4-max`), Muse Wonder 1.0 (`muse-wonder-1.0`), Muse Spark 1.3 (`muse-spark-1.3`) | Not known yet for replacements; other models in section 2 | Not known yet for replacements; other models in section 2 | 500K | `grok`, `qwen`, `glm`, `muse`, `wonder` |
| **Tier 2b** | Review-panel and fallback tier. Terra follows the unchanged general 429 count: first two other 429s go back to Claude Code, third parks Terra; immediate-switch errors switch at once. The historical 2026-11-12 next model was GLM-5.3; the desired replacement is GLM 5.4 (see README). | GPT-6.1 Terra (`gpt-6.1-terra`), GLM 5.4 (`glm-5.4`), Qwen 4 Max (`qwen4-max`), Muse Wonder 1.0 (`muse-wonder-1.0`) | Not known yet for replacements/Terra; Muse Wonder 52 | Not known yet for replacements/Terra; Muse Wonder on subscription | 900K | none |
| **Tier 3** | GLM 5.4 first; unchanged relative positions. | GLM 5.4 (`glm-5.4`), Qwen 4 Max (`qwen4-max`) | Not known yet | Not known yet | 900K | none |
| **Tier 4** | Budget. Bulk and low-stakes work. | GPT-6 Luna (`gpt-6-luna`), Muse Ember 1.0 (`muse-ember-1.0`, own window 1M, second place per issue 523), Claude Haiku 5.5 (`claude-haiku-5-5`, unscored, placed by the owner), Grok 4.7 (`grok-4.7`, last because its own window is 500K) | 38.1 (Luna); Haiku 5.5 not scored yet | $0.10 / $0.01 / $0.50 (Luna); Haiku 5.5 not priced here yet | 500K | none |

**Note on Tier 0 versus Tier 1a.** Tier 0 is a price category, not a capability step: Opus 5.5 and
Sonnet 5.5 outscore both Tier 0 models on overall intelligence. Tier 0 is kept for the cases where
its specific strengths (Fable's HLE score, Astra's terminal score) are worth 2.5-5x the price.

**Candidates not yet placed** (scored, would fit, but not served by the company gateway on
2026-10-14): Xiaomi MiMo-V2.6-Pro (Tier 2 fit), Z AI GLM-5.3-Flash and DeepSeek V4.1 Flash (a
budget-strong band between Tier 2 and Tier 3), Xiaomi MiMo-V2.6-Flash (Tier 3 fit), Google Gemini 4
Argon (Tier 1 watchlist, limited access). See section 2.

**Subscription models.** Muse Wonder Full and Muse Wonder are covered by the Muse Code
subscription, so their per-token price does not count against them. Muse Wonder sits in Tiers 2
and 2b rather than Tier 1b even though it scores 52.

**Label history.** The original research labelled these tiers X, 0, 1, 3 (premium, frontier,
strong, budget) plus an empty "2". The deployed names above are what the env and ccsession use.

## 2. Full scoreboard

Historical scored models are ordered by intelligence; unscored replacements follow them. Status:
**Tier N** names packaged membership, not proof of the deployed workspace slots. **Candidate** waits
on gateway access, **Removed** is superseded in the package, **Excluded** lost the score/price comparison.
Gateway is the historical 2026-10-14 observation except replacement rows [i], dated 2026-11-30.

| Model | Provider | Status | Intelligence | HLE % | Terminal-Bench 4.0 % | Input | Cached input | Output | AA $/task | Gateway |
|---|---|---|---|---|---|---|---|---|---|---|
| Claude Opus 5.5 [a] | Anthropic | **Tier 1a** | 57.6 | 61.4 | 59.6 | $4.00 | $0.20 | $20.00 | $5.98 | yes |
| Claude Sonnet 5.5 [a] | Anthropic | **Tier 1a, 1b** | 56.0 | 55.0 | 63.6 | $2.00 | $0.20 | $10.00 | $7.62 | yes |
| Muse Wonder Full (Max) [h] | Meta | **Tier 1b** | 56 | 54 | 57.1 | subscription | subscription | subscription | n/a | yes |
| Claude Fable 5.1 [a] | Anthropic | **Tier 0** | 53.4 | 59.1 | 52.0 | $10.00 | $0.25 | $50.00 | $7.63 | yes |
| GPT-6 Astra | OpenAI | **Tier 0** | 52.7 | 54.7 | 59.1 | $10.00 | $1.00 | $50.00 | $3.26 | yes |
| Gemini 4 Argon (High) [b] | Google | Candidate (Tier 1 watchlist) | 52.6 | 57.1 | 57.1 | $2.00 | $0.10 | $10.00 | n/a | no |
| Muse Wonder (Max) [h] | Meta | **Tier 2, 2b** | 52 | 50 | 52.0 | $4.00 | $0.20 | $20.00 | $4.52 | yes |
| GPT-6.1 Sol | OpenAI | **Tier 1b, 2** | 51.8 | 52.9 | 56.1 | $2.00 | $0.10 | $10.00 | $0.72 | yes |
| Muse Spark 1.3 | Meta | **Tier 2** | 48.1 | 48.7 | 33.3 | $1.25 | $0.15 | $4.25 | $1.60 | yes |
| GPT-6 Sol | OpenAI | Removed | 47.5 | 47.9 | 43.9 | $2.00 | $0.20 | $10.00 | $1.05 | yes |
| GPT-5.6 Sol | OpenAI | Removed | 47.0 | 49.5 | 39.9 | $4.00 | $0.40 | $20.00 | $1.99 | yes |
| Grok 4.7 [c] | xAI | **Tier 2, 4** | 46.4 | 43.1 | 25.8 | $2.00 | $0.50 | $6.00 | $3.74 | yes |
| MiMo-V2.6-Pro | Xiaomi | Candidate (Tier 2) | 46.3 | 49.4 | 34.8 | $0.435 | $0.0036 | $0.87 | n/a | no |
| Qwen3.8 Max (0902) [d] | Alibaba | Removed from package 2026-11-30 | 45.4 | 43.1 | 38.9 | $1.65 | $0.206 | $4.951 | $5.41 | yes |
| GLM-5.3 | Z AI | Removed from package 2026-11-30 | 44.8 | 42.3 | 41.9 | $1.40 | $0.26 | $4.40 | $2.01 | yes |
| Step 5 Preview | StepFun | Excluded | 43.7 | 46.5 | 33.3 | $1.00 | $0.05 | $2.70 | n/a | no |
| Kimi K3 (Max) | Moonshot | Excluded | 43.6 | 46.9 | 12.6 | $3.00 | $0.30 | $15.00 | n/a | no |
| GPT-5.6 Terra | OpenAI | Removed | 42.1 | 42.9 | 35.4 | $2.00 | $0.20 | $12.00 | $1.40 | yes |
| Claude Opus 4.8 | Anthropic | Removed | 41.8 | 48.7 | 21.7 | $5.00 | $0.50 | $25.00 | $4.08 | yes |
| GLM-5.3-Flash | Z AI | Candidate (between Tier 2 and 3) | 41.8 | 39.9 | 32.8 | $0.15 | $0.03 | $0.50 | n/a | no |
| Claude Opus 4.7 | Anthropic | Removed | 40.7 | 42.3 | n/a | $5.00 | $0.50 | $25.00 | n/a | yes |
| DeepSeek V4.1 Flash (Max) [e] | DeepSeek | Candidate (between Tier 2 and 3) | 39.5 | 39.2 | 26.8 | $0.15 | $0.003 | $0.60 | n/a | no |
| GPT-6 Luna [f] | OpenAI | **Tier 4** | 38.1 | 38.5 | 12.6 | $0.10 | $0.01 | $0.50 | $0.07 | yes |
| MiMo-V2.6-Flash | Xiaomi | Candidate (Tier 3) | 37.9 | 35.1 | 22.7 | $0.14 | $0.0028 | $0.28 | n/a | no |
| GPT-5.6 Luna | OpenAI | Removed | 37.3 | 39.5 | 11.6 | $0.20 | $0.02 | $1.20 | $0.18 | yes |
| MiniMax M3 [g] | MiniMax | Excluded | 29.2 | 39.0 | 2.0 | $0.30 | $0.06 | $1.20 | n/a | no |
| Claude Haiku 4.5 (reasoning) | Anthropic | Excluded | 16.9 | 10.4 | 0.0 | $1.00 | $0.10 | $5.00 | n/a | yes |
| GLM 5.4 [i] | Z AI | **Tier 2, 2b, 3** (unscored) | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | direct 200 [i] |
| Qwen 4 Max [i] | Alibaba | **Tier 2, 2b, 3** (unscored) | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | direct 200 [i] |

## 3. By provider

Same numbers as section 2, grouped so newer and older models from one provider sit side by side.
Only providers with a model in a tier are shown; candidates and excluded providers are in section 2.

**OpenAI**

| Model | Status | Intelligence | HLE % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
|---|---|---|---|---|---|---|---|---|
| GPT-6 Astra | **Tier 0** | 52.7 | 54.7 | 59.1 | $10.00 | $1.00 | $50.00 | $3.26 |
| GPT-6.1 Sol | **Tier 1b, 2** | 51.8 | 52.9 | 56.1 | $2.00 | $0.10 | $10.00 | $0.72 |
| GPT-6 Sol | Removed | 47.5 | 47.9 | 43.9 | $2.00 | $0.20 | $10.00 | $1.05 |
| GPT-5.6 Sol | Removed | 47.0 | 49.5 | 39.9 | $4.00 | $0.40 | $20.00 | $1.99 |
| GPT-5.6 Terra | Removed | 42.1 | 42.9 | 35.4 | $2.00 | $0.20 | $12.00 | $1.40 |
| GPT-6 Luna | **Tier 4** | 38.1 | 38.5 | 12.6 | $0.10 | $0.01 | $0.50 | $0.07 |
| GPT-5.6 Luna | Removed | 37.3 | 39.5 | 11.6 | $0.20 | $0.02 | $1.20 | $0.18 |

**Anthropic**

| Model | Status | Intelligence | HLE % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
|---|---|---|---|---|---|---|---|---|
| Claude Opus 5.5 [a] | **Tier 1a** | 57.6 | 61.4 | 59.6 | $4.00 | $0.20 | $20.00 | $5.98 |
| Claude Sonnet 5.5 [a] | **Tier 1a, 1b** | 56.0 | 55.0 | 63.6 | $2.00 | $0.20 | $10.00 | $7.62 |
| Claude Fable 5.1 [a] | **Tier 0** | 53.4 | 59.1 | 52.0 | $10.00 | $0.25 | $50.00 | $7.63 |
| Claude Haiku 5.5 | **Tier 4** (owner placement, unscored) | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| Claude Opus 4.8 | Removed | 41.8 | 48.7 | 21.7 | $5.00 | $0.50 | $25.00 | $4.08 |
| Claude Opus 4.7 | Removed | 40.7 | 42.3 | n/a | $5.00 | $0.50 | $25.00 | n/a |
| Claude Haiku 4.5 (reasoning) | Excluded | 16.9 | 10.4 | 0.0 | $1.00 | $0.10 | $5.00 | n/a |

**Meta**

| Model | Status | Intelligence | HLE % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
|---|---|---|---|---|---|---|---|---|
| Muse Wonder Full (Max) [h] | **Tier 1b** | 56 | 54 | 57.1 | subscription | subscription | subscription | n/a |
| Muse Wonder (Max) [h] | **Tier 2, 2b** | 52 | 50 | 52.0 | $4.00 | $0.20 | $20.00 | $4.52 |
| Muse Spark 1.3 | **Tier 2** | 48.1 | 48.7 | 33.3 | $1.25 | $0.15 | $4.25 | $1.60 |

**xAI, Alibaba, Z AI**

| Model | Status | Intelligence | HLE % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
|---|---|---|---|---|---|---|---|---|
| Grok 4.7 [c] | **Tier 2, 4** | 46.4 | 43.1 | 25.8 | $2.00 | $0.50 | $6.00 | $3.74 |
| Qwen 4 Max [i] | **Tier 2, 2b, 3** (unscored) | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet |
| GLM 5.4 [i] | **Tier 2, 2b, 3** (unscored) | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet |
| Qwen3.8 Max (0902) [d] | Removed from package 2026-11-30 | 45.4 | 43.1 | 38.9 | $1.65 | $0.206 | $4.951 | $5.41 |
| GLM-5.3 | Removed from package 2026-11-30 | 44.8 | 42.3 | 41.9 | $1.40 | $0.26 | $4.40 | $2.01 |
| GLM-5.3-Flash | Candidate | 41.8 | 39.9 | 32.8 | $0.15 | $0.03 | $0.50 | n/a |

## 4. Removed and excluded models

| Model | Decision | Why |
|---|---|---|
| GLM-5.3 (`glm-5.3`) | Removed from package 2026-11-30 | Owner-directed in-place replacement by `glm-5.4` (issue 926), not a measured score/price comparison. Old measurements stay historical. External Coder slots still require coordination. |
| Qwen3.8 Max (`Qwen3.8-max`) | Removed from package 2026-11-30 | Owner-directed in-place replacement by `qwen4-max` (issue 926), not a measured score/price comparison. Old measurements stay historical. External Coder slots still require coordination. |
| GPT-6 Sol | Removed | GPT-6.1 Sol scores higher on every eval at the same input and output price and half the cached-input price ($0.72 vs $1.05 per AA task). |
| GPT-5.6 Sol | Removed | Beaten by GPT-6.1 Sol on intelligence and terminal score at half the price or less on every token type. |
| GPT-5.6 Terra | Removed | Lower scores than GPT-6.1 Sol and a higher output price. |
| GPT-5.6 Luna | Removed | Same model line as GPT-6 Luna, which matches its intelligence at half the input and under half the output price. |
| Claude Opus 4.8, 4.7 | Removed | Opus 5.5 scores far higher and is cheaper on every token type. |
| Claude Haiku 4.5 | Excluded | Against GPT-6 Luna it costs 10x more on every token type and loses all three evals; GLM-5.3-Flash also beats it on all three and is cheaper. |
| MiniMax M3 | Excluded | GPT-6 Luna scores 38.1 vs 29.2 and is cheaper on every token type. |
| Step 5 Preview, Kimi K3 | Excluded | MiMo-V2.6-Pro beats both on all three evals and is cheaper on every token type. |

A model removed from the package can still be reachable on the gateway or remain in deployed
Coder slots until those defaults change. Most earlier removals followed score/price comparisons;
the issue 926 pair is the explicit unscored owner-directed exception below.

## 5. How models are placed

1. **Prune first.** Drop any model that a newer model from the same provider ties or beats on
   score while costing the same or less on input, cached input and output. Never tier a superseded
   model, not even as a fallback.
2. **Drop dominated models.** Exclude a model when another model beats it on all three evals and
   costs less on all three token prices.
3. **Group by intelligence.** Models within a few points of each other share a tier; a cheaper
   model joins a tier when its score is close enough.
4. **Check real spend, not only rates.** AA $/task includes reasoning tokens, so a model with lower
   rates can cost more per task (Sonnet 5.5 at $7.62 vs Opus 5.5 at $5.98).
5. **Tier 0 is a price category.** It holds the $10 / $50 premium models, even where a Tier 1 model
   scores higher overall.
6. **Subscription models.** A model already paid for by a subscription is placed by score alone;
   its token price is ignored.
7. **Gateway first.** A model goes into a tier only when the company gateway serves it; until then
   it stays a Candidate.

**Owner exception: Claude Haiku 5.5.** Claude Haiku 5.5 (`claude-haiku-5-5`) is in Tier 4 by the
owner's instruction (2026-11-10, confirmed 2026-11-12), which overrides rules 1 and 2 above: they would hold
an unscored model back. Its status is "unscored". No score is invented for it; score it and revisit.

**Owner exception: GLM 5.4 and Qwen 4 Max.** The issue 926 decision applied on 2026-11-30 keeps
`glm-5.4` and `qwen4-max` in their predecessors' positions in Tiers 2/2b/3. Placement is unscored,
not inferred from the old models' scores or prices. Tiny direct responses establish only the
reported IDs, not a quality comparison or maximum context. New measurements remain Not known yet.

## 6. How to update this page

1. Re-check the numbers on Artificial Analysis (intelligence, HLE, Terminal-Bench, $/task) and the
   provider's pricing page; update section 2, then the matching rows in section 3.
2. Change the "checked" date at the top, or note a per-row date when only a few rows change.
3. If a tier changes, update section 1 and also:
   - the `T<N>Model0<M>` and `_WINDOW` lines in the Coder repo's `aienv.d/defaults.sh`;
   - `ccsession-models.json` here: `profiles`, the tier's `models_env` slot list under `tiers`,
     and `picker.show`, `picker.one_million_context` and `picker.display_overrides`. Add the env
     slots in Coder first: ccsession stops when a listed slot is not set in the workspace env.
4. Record every removal or exclusion in section 4 with its reason.

## 7. Column meanings and footnotes

- **Intelligence:** Artificial Analysis Intelligence Index v4.3.2, out of 100, at maximum
  reasoning effort where available.
- **HLE %:** Humanity's Last Exam, text only, no tools.
- **Terminal-Bench 4.0 %:** agentic terminal and coding tasks.
- **Input / Cached input / Output:** standard short-context USD per million tokens. Cached input
  means cache reads; cache writes, fast mode and long-context premiums are extra.
- **AA $/task:** what Artificial Analysis spent per attempted benchmark task at the listed
  settings, including cache writes and reasoning tokens. Best single measure of real cost.
- **n/a:** no published result.

Footnotes:

- **[a]** Starred Claude results include Anthropic's default fallback behaviour.
- **[b]** Gemini 4 Argon access is limited; prices are announced introductory rates that Google
  says will rise to $4 input / $20 output.
- **[c]** Grok 4.7 scored at xhigh effort.
- **[d]** Qwen prices are US (Virginia) rates with implicit caching. International (Singapore)
  rates are $2.00 / $0.25 / $6.00.
- **[e]** DeepSeek prices are off-peak; peak rates are double.
- **[f]** GPT-6 Luna's index was updated to 38.1 from an earlier 37.3.
- **[g]** MiniMax prices cover standard requests up to 512K input tokens.
- **[h]** Muse Wonder rows checked 2026-10-14. Intelligence, HLE and Terminal-Bench from
  Artificial Analysis (HLE published as whole numbers; Terminal-Bench decimals from Meta's launch
  table, labelled as AA-run). Muse Wonder Full has no public API or per-token price; both Muse Wonder
  models are covered by the Muse Code subscription. Muse Wonder's listed prices are Meta's public
  API rates, shown for comparison only. Gateway ids: `muse-wonder-full-1.0`, `muse-wonder-1.0` (each also
  has a `-contributor` copy). Both have 1M context.
- **[i]** GLM 5.4 / Qwen 4 Max observations date to 2026-11-30. HTTP 200 and matching response IDs
  are not provider-identity, discovery, quality or backend-window proof; maximum context is UNVERIFIED.
- **Unscored:** `glm-5.4`, `qwen4-max`, `claude-haiku-5-5` and `gpt-6.1-terra` have no scores or prices on this page yet. Claude Haiku 5.5 sits in
  Tier 4 by the owner's decision of 2026-11-10, confirmed 2026-11-12 (an owner exception to placement rules 1
  and 2, which would hold an unscored model back; see section 5); score it and revisit. Claude Haiku 4.5 stays Excluded in section 4.
