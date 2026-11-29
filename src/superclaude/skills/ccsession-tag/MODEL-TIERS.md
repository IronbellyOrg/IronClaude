# Model Tiers, Scores and Prices

One place to see which model sits in which tier, and the evals and prices that put it there.

- **Scores and prices checked:** 2026-09-30 (Muse Wonder rows: 2026-10-14).
- **Tiers last changed:** 2026-11-11 (owner decisions of 2026-11-10 and 2026-11-11, IronClaude issue 488 and Coder
  issue 494: new Tier 2b, Tier 3 cut to GLM-5.3 and Qwen3.8 Max, Tier 4 adds Claude Haiku 5.5 and Grok 4.7).
  On 2026-11-12 the owner confirmed Claude Haiku 5.5 in Tier 4 as an exception to the placement rules, pinned
  `issue-worker-t3` to Tier 2b and moved retry-ladder rung 0 to `T2bModel01`; no tier contents changed that day.
  Before that 2026-10-28 (Tier 1 split into 1a and 1b, GPT-6.1 Sol added to Tier 2, GPT-6 Luna moved to Tier 4).
- **Where tiers actually take effect:** the Coder workspace env, `IronbellyOrg/Coder` file
  `templates/VSCode-AIDev02/aienv.d/defaults.sh` (`T<N>Model0<M>` slots, for example `T1aModel01`). ccsession profiles live
  in `ccsession-models.json` next to this file. This page is the reasoning behind both; when a tier
  changes, update all three together.

## Contents

1. [Tiers at a glance](#1-tiers-at-a-glance)
2. [Full scoreboard](#2-full-scoreboard)
3. [By provider](#3-by-provider)
4. [Removed and excluded models](#4-removed-and-excluded-models)
5. [How models are placed](#5-how-models-are-placed)
6. [How to update this page](#6-how-to-update-this-page)
7. [Column meanings and footnotes](#7-column-meanings-and-footnotes)

## Agent-file selection and failover attribution

The issue #915 route uses a literal maintained picker ID in a discoverable project agent's
`model:` frontmatter, then `Agent(subagent_type="<name>", prompt="...")` with no per-call
`model` override. The exposed Agent model argument is alias-only; skill and command frontmatter
also stays alias-only by repository policy. No headless process, generator or environment remap
is introduced. Existing issue-worker pins and their `E-TIER-UNAVAILABLE` stop remain exact;
`auggie-reviewer` and `eval-suite-author` retain `opus`, and `sc-bare-review` retains `sonnet`.
The fresh project-agent probes were undiscoverable in the running session, so live named-backend
delivery remains unverified. A file's existence alone does not prove discovery or availability.

A **named ID is not a pin**. `local-gateway-alias-proxy.py:named_fallback` chooses the allowed
tier with the requested model's best position (then tier number/suffix), tries that model first,
then the other unique models in that tier. Production accepts silent failover. A model in no
allowed tier reaches ordinary forwarding with no local tier fallback; that does not establish
downstream acceptance. The agent-file probe could not observe that acceptance, which remains
UNVERIFIED. No tier placement, window or runtime access rule changes here.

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
(Coder issue 445, release `20261104-1`; Tier 1a before that) with every tier and each model listed in the picker; a Member starts on Tier 2 and sees Tiers 2, 3
and 4 only.

Every model also has its own window, used when it is chosen by name (`--model` or the picker's
individual entries): 850K for each model except Grok 4.7 (500K).

| Tier | Role | Models in failover order (gateway id) | Intelligence | Price range | Tier window | ccsession profile |
|---|---|---|---|---|---|---|
| **Tier 0** | Premium. Top-priced reasoning, used on purpose, never by default. | Claude Fable 5.1 (`claude-fable-5-1`), GPT-6 Astra (`gpt-6-astra`) | 52.7-53.4 | $10.00 / $0.25-1.00 / $50.00 | 850K | none |
| **Tier 1a** | Claude frontier. | Claude Opus 5.5 (`claude-opus-5-5`), Claude Sonnet 5.5 (`claude-sonnet-5-5`) | 56.0-57.6 | $2.00-4.00 / $0.20 / $10.00-20.00 | 850K | `claude` (Opus) |
| **Tier 1b** | Frontier mix. Start tier for roles above Member. | Claude Sonnet 5.5 (`claude-sonnet-5-5`), GPT-6.1 Sol (`gpt-6.1-sol`), Muse Wonder Full 1.0 (`muse-wonder-full-1.0`) | 51.8-56.0 | $2.00 / $0.10-0.20 / $10.00; Muse Wonder Full on subscription | 850K | `gpt` (6.1 Sol), `wonderfull` |
| **Tier 2** | Strong and cheap. Start tier for Members. | GPT-6.1 Sol (`gpt-6.1-sol`), GLM-5.3 (`glm-5.3`), Grok 4.7 (`grok-4.7`), Qwen3.8 Max (`Qwen3.8-max`), Muse Wonder 1.0 (`muse-wonder-1.0`), Muse Spark 1.3 (`muse-spark-1.3`) | 44.8-52 | $1.25-2.00 / $0.10-0.50 / $4.25-10.00; Muse Wonder on subscription | 500K | `grok`, `qwen`, `glm`, `muse`, `wonder` |
| **Tier 2b** | Review-panel and fallback tier: the old Tier 3 list without Grok 4.7 and Muse Spark 1.3. After repeated 429s from GPT-6.1 Terra the request moves on to GLM-5.3 (a 429 on the immediate-switch list moves it at once): the first two other 429s go back to Claude Code to retry, the third parks Terra and the request moves to the next eligible model, with no Terra-specific rule (owner, 2026-11-12; see the README tier section). | GPT-6.1 Terra (`gpt-6.1-terra`), GLM-5.3 (`glm-5.3`), Qwen3.8 Max (`Qwen3.8-max`), Muse Wonder 1.0 (`muse-wonder-1.0`) | 44.8-52 (GPT-6.1 Terra not scored yet) | $1.40-4.00 / $0.20-0.26 / $4.40-20.00 (Terra not priced yet); Muse Wonder on subscription | 900K | none |
| **Tier 3** | Strong and cheap, GLM-5.3 first. | GLM-5.3 (`glm-5.3`), Qwen3.8 Max (`Qwen3.8-max`) | 44.8-45.4 | $1.40-1.65 / $0.206-0.26 / $4.40-4.951 | 900K | none |
| **Tier 4** | Budget. Bulk and low-stakes work. | GPT-6 Luna (`gpt-6-luna`), Claude Haiku 5.5 (`claude-haiku-5-5`, unscored, placed by the owner), Grok 4.7 (`grok-4.7`, last because its own window is 500K) | 38.1 (Luna); Haiku 5.5 not scored yet | $0.10 / $0.01 / $0.50 (Luna); Haiku 5.5 not priced here yet | 500K | none |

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

Every model scored, highest intelligence first. Status: **Tier N** (in use), **Candidate** (fits a
tier, waiting on gateway access), **Removed** (superseded by a newer model from the same provider),
**Excluded** (beaten on both score and price). Gateway = served by the company gateway on 2026-10-14.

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
| Qwen3.8 Max (0902) [d] | Alibaba | **Tier 2, 2b, 3** | 45.4 | 43.1 | 38.9 | $1.65 | $0.206 | $4.951 | $5.41 | yes |
| GLM-5.3 | Z AI | **Tier 2, 2b, 3** | 44.8 | 42.3 | 41.9 | $1.40 | $0.26 | $4.40 | $2.01 | yes |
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
| Qwen3.8 Max (0902) [d] | **Tier 2, 2b, 3** | 45.4 | 43.1 | 38.9 | $1.65 | $0.206 | $4.951 | $5.41 |
| GLM-5.3 | **Tier 2, 2b, 3** | 44.8 | 42.3 | 41.9 | $1.40 | $0.26 | $4.40 | $2.01 |
| GLM-5.3-Flash | Candidate | 41.8 | 39.9 | 32.8 | $0.15 | $0.03 | $0.50 | n/a |

## 4. Removed and excluded models

| Model | Decision | Why |
|---|---|---|
| GPT-6 Sol | Removed | GPT-6.1 Sol scores higher on every eval at the same input and output price and half the cached-input price ($0.72 vs $1.05 per AA task). |
| GPT-5.6 Sol | Removed | Beaten by GPT-6.1 Sol on intelligence and terminal score at half the price or less on every token type. |
| GPT-5.6 Terra | Removed | Lower scores than GPT-6.1 Sol and a higher output price. |
| GPT-5.6 Luna | Removed | Same model line as GPT-6 Luna, which matches its intelligence at half the input and under half the output price. |
| Claude Opus 4.8, 4.7 | Removed | Opus 5.5 scores far higher and is cheaper on every token type. |
| Claude Haiku 4.5 | Excluded | Against GPT-6 Luna it costs 10x more on every token type and loses all three evals; GLM-5.3-Flash also beats it on all three and is cheaper. |
| MiniMax M3 | Excluded | GPT-6 Luna scores 38.1 vs 29.2 and is cheaper on every token type. |
| Step 5 Preview, Kimi K3 | Excluded | MiMo-V2.6-Pro beats both on all three evals and is cheaper on every token type. |

A removed model can still be reachable on the gateway; it just never gets a tier slot or a fallback
position, because the newer model wins on both score and price.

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
- **Unscored:** `claude-haiku-5-5` and `gpt-6.1-terra` have no scores or prices on this page yet. Claude Haiku 5.5 sits in
  Tier 4 by the owner's decision of 2026-11-10, confirmed 2026-11-12 (an owner exception to placement rules 1
  and 2, which would hold an unscored model back; see section 5); score it and revisit. Claude Haiku 4.5 stays Excluded in section 4.
