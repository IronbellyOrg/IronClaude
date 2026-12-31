# Model Tiers, Scores and Prices

One place to see which model sits in which tier, and the evals and prices that put it there.

- **Scores and prices checked:** scores of every current row on 2026-12-26, Artificial Analysis Intelligence Index
  v5.1.1 (marked in each cell; see the v5.1.1 note in section 7). Prices and AA $/task are from the earlier reads:
  2026-12-09 (Muse Ember 1.1: 2026-12-10; GPT-6.3 Astra: 2026-12-18; Claude Opus 5.6 and Sonnet 5.6: 2026-12-22).
  v4.3.2 tables: 2026-09-30 (Muse Wonder rows: 2026-10-14).
- **Claude Opus 5.6 and Sonnet 5.6 replaced 5.5:** 2026-12-22, in the same positions (Opus first and Sonnet second in
  Tier 1a, Sonnet first in Tier 1b), by owner direction (issue 1643). The 5.5 models are recorded in section 4. The
  Coder env half is Coder issue 752.
- **GPT-6.3 Astra joined Tier 0:** 2026-12-18, in first place, ahead of Claude Fable 5.1 (issue 1444, owner direction).
  It replaces GPT-6 Astra (`gpt-6-astra`), which is recorded in section 4. The Coder env half is Coder issue 691.
- **Muse Ember 1.1 joined Tier 4:** 2026-12-10, in second place (issue 523). This change first named Muse Ember 1.0;
  Meta released 1.1 in the week of 2026-12-07 and its use instead was requested on the pull request.
- **Packaged membership last changed:** 2026-12-22 (issue 1643: Claude Opus 5.6 and Sonnet 5.6 replaced 5.5, see the
  bullet above). Before that 2026-12-18 (issue 1444: GPT-6.3 Astra replaced GPT-6 Astra and took first place in
  Tier 0). Before that 2026-12-10 (issue 523: Muse Ember 1.1 joined Tier 4).
  The change before that was on 2026-11-30 (issue 926): `glm-5.4` replaces `glm-5.3` and
  `qwen4-max` replaces `Qwen3.8-max`, in the same positions. Their scores and prices are in table 2a
  (first read 2026-12-09; the scores shown are v5.1.1); on 2026-11-30 they were not known.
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
then the other unique models in that tier, leaving out GLM unless the requested model is a GLM
model. A tier request and a bare slot name try GLM last, whatever its position in the tier's list.
Both GLM rules are engineering choices that keep GLM as the last resort. Production accepts silent
failover. A model in no
allowed tier has no tier fallback chain and reaches ordinary forwarding (sent as asked, never
switched to another model); on 2026-11-30 `muse-ember-1.0` was such a model and was served for
one user, which does not establish acceptance for every user, and it is still in no tier. Its
successor `muse-ember-1.1` joined Tier 4 on 2026-12-10 (issue 523), so it has a tier fallback chain,
while a named request for it has none because its 1,000,000 window is above every other Tier 4 slot.
Agent files may name such a model (owner decision of 2026-11-30). Apart from the Tier 4 placement of
Muse Ember 1.1 described above, no tier placement, window or runtime access rule changes here.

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

GLM is tried last on tier and slot requests, whatever its position in the order below.

| Tier | Role | Models in failover order (gateway id) | Intelligence (v5.1.1) | Price range | Tier window | ccsession profile |
|---|---|---|---|---|---|---|
| **Tier 0** | Premium. Top-priced reasoning, used on purpose, never by default. | GPT-6.3 Astra (`gpt-6.3-astra`, first since 2026-12-18, issue 1444), Claude Fable 5.1 (`claude-fable-5-1`) | 61 (Fable 5.1 n/a) | $8.00-10.00 / $0.25-0.40 / $40.00-50.00 | 850K | none |
| **Tier 1a** | Claude frontier. | Claude Opus 5.6 (`claude-opus-5-6`), Claude Sonnet 5.6 (`claude-sonnet-5-6`) | 59-65 | $2.00-4.00 / $0.10-0.20 / $10.00-20.00 | 850K | `claude` (Opus) |
| **Tier 1b** | Frontier mix. Start tier for roles above Member. | Claude Sonnet 5.6 (`claude-sonnet-5-6`), GPT-6.1 Sol (`gpt-6.1-sol`), Muse Wonder Full 1.0 (`muse-wonder-full-1.0`) | 46-59 (GPT-6.1 Sol n/a) | $2.00 / $0.10 / $10.00; Muse Wonder Full on subscription | 850K | `gpt` (6.1 Sol), `wonderfull` |
| **Tier 2** | Start tier for Members; replacements retain predecessor positions by owner direction. | GPT-6.1 Sol (`gpt-6.1-sol`), GLM 5.4 (`glm-5.4`), Grok 4.7 (`grok-4.7`), Qwen 4 Max (`qwen4-max`), Muse Wonder 1.0 (`muse-wonder-1.0`), Muse Spark 1.3 (`muse-spark-1.3`) | 34-40 (GPT-6.1 Sol and Muse Spark 1.3 n/a) | $1.25-4.00 / $0.075-0.50 / $4.25-20.00; Muse Wonder on subscription | 500K | `grok`, `qwen`, `glm`, `muse`, `wonder` |
| **Tier 2b** | Review-panel and fallback tier. Terra follows the unchanged general 429 count: first two other 429s go back to Claude Code, third parks Terra; immediate-switch errors switch at once. The historical 2026-11-12 next model was GLM-5.3; the desired replacement is GLM 5.4 (see README). | GPT-6.1 Terra (`gpt-6.1-terra`), GLM 5.4 (`glm-5.4`), Qwen 4 Max (`qwen4-max`), Muse Wonder 1.0 (`muse-wonder-1.0`) | 37-47 | $1.00-4.00 / $0.05-0.26 / $4.40-20.00; Muse Wonder on subscription | 900K | none |
| **Tier 3** | GLM 5.4 first; unchanged relative positions. | GLM 5.4 (`glm-5.4`), Qwen 4 Max (`qwen4-max`) | 37-39 | $1.40-1.50 / $0.075-0.26 / $4.40-4.50 | 900K | none |
| **Tier 4** | Budget. Bulk and low-stakes work. | GPT-6 Luna (`gpt-6-luna`), Muse Ember 1.1 (`muse-ember-1.1`, own window 1M, second place per issue 523), Claude Haiku 5.5 (`claude-haiku-5-5`, v5.0.2 score 37, placed by the owner), Grok 4.7 (`grok-4.7`, last because its own window is 500K) | 24-37 | $0.07-2.00 / $0.002-0.50 / $0.35-6.00 | 500K | none |

**Note on Tier 0 versus Tier 1a.** Tier 0 is a price category, not a capability step. On v5.1.1 Opus 5.6 scores 65,
GPT-6.3 Astra 61 and Sonnet 5.6 59; Claude Fable 5.1 shows no Intelligence score (n/a). The original reason for
keeping Tier 0, given on earlier index editions, was that its specific strengths (Fable's HLE score, Astra's HLE score) are worth 2-5x the price (Tier 0 input
$8.00-10.00 and output $40.00-50.00 against Opus 5.6 at $4.00 / $20.00 and Sonnet 5.6 at $2.00 / $10.00; the 5.6
list prices equal the 5.5 prices). The HLE-Diamond of Opus 5.6 (75.9) is above GPT-6.3 Astra (73.9), Sonnet 5.6
(65.7) and Fable 5.1 (60.1). GPT-6.3 Astra, Opus 5.6 and Sonnet 5.6 show no Terminal-Bench 4.0 value (n/a), so
Fable's (52.0) is not compared with them. The tier decision is the owner's and is left as written.

**Tier 1a and 1b on 2026-12-22 (issue 1643).** By owner direction Claude Opus 5.6 (`claude-opus-5-6`) replaced Claude
Opus 5.5 and Claude Sonnet 5.6 (`claude-sonnet-5-6`) replaced Claude Sonnet 5.5, each in its predecessor's position;
this is the packaged picker, the Claude profile, the packaged review tiers and the Coder env slots (`T1aModel01`,
`T1aModel02`, `T1bModel01` and the old Tier 1 slots, Coder issue 752). The two 5.6 rows of table 2a were read on
2026-12-22 (footnote [o]); the 5.5 rows stay in the tables as removed rows with their old v5.0.2 numbers. Gateway
check, 2026-12-22: the company gateway list (`GET /v1/models` on `CCSESSION_GATEWAY_URL`) holds the bare ids
`claude-opus-5-6` and `claude-sonnet-5-6` (and the bare 5.5 ids), with no `[1m]` entries. The `[1m]` suffix is a
Claude Code client marker: the installed client (Claude Code 2.1.356), run against a local receiver with dummy auth,
sent `model=claude-opus-5-6` for `claude-opus-5-6[1m]` and `model=claude-sonnet-5-6` for `claude-sonnet-5-6[1m]`, so
the Claude profile (`claude`) needs no gateway entry for the `[1m]` spelling. An earlier version of this note said a
request naming the `[1m]` id was refused with "unknown provider"; the client never sends that id, so it does not
describe the launch path. A small answered request does not prove the 850K tier window or the 1M
picker setting, which stay configured policy (the model pages print a 1M context window).

**Tier 0 on 2026-12-18 (issue 1444).** By owner direction GPT-6.3 Astra (`gpt-6.3-astra`) replaced GPT-6 Astra
(`gpt-6-astra`) and now comes first in Tier 0, ahead of Claude Fable 5.1 (second); this is the packaged picker and
the Coder env slots (`T0Model01`, `T0Model02`, Coder issue 691). The GPT-6.3 Astra row of table 2a was read on
2026-12-18 (footnote [n]); GPT-6 Astra stays in the tables as a removed row with its old v5.0.2 numbers. The
gateway model list read on 2026-12-17 held `gpt-6.3-astra`, `gpt-6.2-astra` and `gpt-6-astra`; a listing shows
presence only. No request was sent to 6.3 and its maximum context is **UNVERIFIED** (the 850K tier window and the
1M picker setting are configured policy; the model page prints a 1M context window).

**Candidates not yet placed** (scored, would fit, but not served by the company gateway on
2026-10-14): Xiaomi MiMo-V2.6-Pro (Tier 2 fit on v4.3.2 scores; v5.1.1 score 27, below the Tier 2 range of
34-40), Z AI GLM-5.3-Flash and DeepSeek V4.1 Flash (a budget-strong band between Tier 2 and Tier 3 on v4.3.2
scores; GLM-5.3-Flash is 26 on v5.1.1 and DeepSeek V4.1 Flash has no v5.0.2 score), Xiaomi MiMo-V2.6-Flash
(Tier 3 fit on v4.3.2 scores; no v5.1.1 Intelligence score), Google Gemini 4
Argon (Tier 1 watchlist, limited access). See section 2.

**Subscription models.** Muse Wonder Full and Muse Wonder are covered by the Muse Code
subscription, so their per-token price does not count against them. Muse Wonder sits in Tiers 2
and 2b rather than Tier 1b; it scores 40 on v5.1.1.

**Label history.** The original research labelled these tiers X, 0, 1, 3 (premium, frontier,
strong, budget) plus an empty "2". The deployed names above are what the env and ccsession use.

## 2. Full scoreboard

Table 2a keeps the order of its v5.0.2 read and was not re-sorted; table 2b keeps its earlier order. Status:
**Tier N** names packaged membership, not proof of the deployed workspace slots. **Candidate** waits
on gateway access, **Removed** is superseded in the package, **Excluded** lost the score/price comparison.
Gateway is the historical 2026-10-14 observation except replacement rows [i], dated 2026-11-30.

### 2a. Scoreboard (removed rows: Intelligence Index v5.0.2; current rows: v5.1.1, marked)

Scores of current rows were read from the Artificial Analysis model pages on 2026-12-26 on index v5.1.1, and each score
cell carries that mark. Removed rows keep their v5.0.2 numbers, the edition in the column header, read at maximum effort
where the page showed one. The effort is the one named in the Model cell; the v5.1.1 note in section 7 lists the published effort of current rows that name none. Prices and
AA $/task are from the earlier reads (2026-12-09 to 2026-12-22). In this
table Gateway is checked against the gateway model list read on 2026-12-09 (`GET /v1/models`; Muse Ember 1.1:
read again on 2026-12-10; GPT-6.3 Astra: the list read on 2026-12-17; the 5.6 rows: by request on 2026-12-22, footnote [o]).

| Model | Provider | Status | Intelligence (v5.0.2) | HLE-Diamond % | Terminal-Bench 4.0 % | Input | Cached input | Output | AA $/task | Gateway |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT-6.3 Astra (Max) [n] | OpenAI | **Tier 0** (first) | 61 (v5.1.1) | 73.9 (v5.1.1) | n/a (v5.1.1) | $8.00 | $0.40 | $40.00 | $6.13 | yes |
| GPT-6.2 Astra (Max) [l] | OpenAI | Candidate (not placed) | n/a (v5.1.1) | 72.2 (v5.1.1) | 64.1 (v5.1.1) | $8.00 | $0.40 | $40.00 | $4.00 | yes |
| Claude Opus 5.6 (Max) [o] | Anthropic | **Tier 1a** | 65 (v5.1.1) | 75.9 (v5.1.1) | n/a (v5.1.1) | $4.00 | $0.20 | $20.00 | $11.56 | yes, by request [o] |
| Claude Opus 5.5 [a] | Anthropic | Removed 2026-12-22 (replaced by Claude Opus 5.6) | 59 | 67.9 | 59.6 | $4.00 | $0.20 | $20.00 | $10.04 | yes |
| Claude Sonnet 5.6 (Max) [o] | Anthropic | **Tier 1a, 1b** | 59 (v5.1.1) | 65.7 (v5.1.1) | n/a (v5.1.1) | $2.00 | $0.10 | $10.00 | $7.89 (effort not named, [o]) | yes, by request [o] |
| GPT-6.2 Sol (Max) [k] | OpenAI | Candidate (not placed) | 54 (v5.1.1) | 64.0 (v5.1.1) | 60.1 (v5.1.1) | $2.00 | $0.10 | $10.00 | $1.01 | yes |
| GPT-6 Astra | OpenAI | Removed 2026-12-18 (replaced by GPT-6.3 Astra) | 57 | 63.8 | 59.1 | $10.00 | $1.00 | $50.00 | $6.24 | yes |
| GPT-6.1 Sol | OpenAI | **Tier 1b, 2** | n/a (v5.1.1) | 58.8 (v5.1.1) | 56.1 (v5.1.1) | $2.00 | $0.10 | $10.00 | $1.27 | yes |
| Claude Sonnet 5.5 [a] | Anthropic | Removed 2026-12-22 (replaced by Claude Sonnet 5.6) | 55 | 53.3 | 63.6 | $2.00 | $0.10 | $10.00 | $10.02 | yes |
| GPT-6.1 Terra | OpenAI | **Tier 2b** | 47 (v5.1.1) | 47.3 (v5.1.1) | 55.6 (v5.1.1) | $1.00 | $0.05 | $5.00 | $0.96 | yes |
| Gemini 4 Argon (High) [b] | Google | Candidate (Tier 1 watchlist) | n/a (v5.1.1) | 56.7 (v5.1.1) | 57.1 (v5.1.1) | $4.00 | n/a | $20.00 | $7.06 | no |
| Muse Wonder Full (Max) [h] | Meta | **Tier 1b** | 46 (v5.1.1) | 48.5 (v5.1.1) | 57.1 (v5.1.1) | subscription | subscription | subscription | n/a | yes |
| Claude Fable 5.1 [a] | Anthropic | **Tier 0** | n/a (v5.1.1) | 60.1 (v5.1.1) | 52.0 (v5.1.1) | $10.00 | $0.25 | $50.00 | $12.99 | yes |
| GPT-6 Sol | OpenAI | Removed | 44 | 45.2 | 43.9 | $2.00 | n/a | $10.00 | $2.47 | yes |
| Muse Wonder (Max) [h] | Meta | **Tier 2, 2b** | 40 (v5.1.1) | 39.0 (v5.1.1) | 52.0 (v5.1.1) | $4.00 | $0.20 | $20.00 | $6.95 | yes |
| Qwen 4 Max [i] | Alibaba | **Tier 2, 2b, 3** | 39 (v5.1.1) | 44.9 (v5.1.1) | 48.5 (v5.1.1) | $1.50 | $0.075 | $4.50 | $3.27 | yes [i] |
| GLM 5.4 [i] | Z AI | **Tier 2, 2b, 3** | 37 (v5.1.1) | 36.9 (v5.1.1) | n/a (v5.1.1) | $1.40 | $0.26 | $4.40 | $5.08 | yes [i] |
| Muse Ember 1.1 (Max) [m] | Meta | **Tier 4** | 37 (v5.1.1) | 29.0 (v5.1.1) | n/a (v5.1.1) | $0.07 | $0.002 | $0.35 | $0.0773 | yes |
| Claude Haiku 5.5 | Anthropic | **Tier 4** (owner placement) | 34 (v5.1.1) | 29.6 (v5.1.1) | 32.8 (v5.1.1) | $0.10 | $0.01 | $0.50 | $0.41 | yes |
| Muse Spark 1.3 | Meta | **Tier 2** | n/a (v5.1.1) | 33.7 (v5.1.1) | 33.3 (v5.1.1) | $1.25 | $0.15 | $4.25 | $2.39 | yes |
| Muse Ember 1.0 (Max) [j] | Meta | Candidate (not placed; Muse Ember 1.1 holds the Tier 4 place) | n/a (v5.1.1) | 25.1 (v5.1.1) | 40.9 (v5.1.1) | $0.10 | $0.004 | $0.50 | $0.14 | yes |
| Grok 4.7 [c] | xAI | **Tier 2, 4** | 34 (v5.1.1) | 23.2 (v5.1.1) | 25.8 (v5.1.1) | $2.00 | $0.50 | $6.00 | $7.77 | yes |
| Qwen3.8 Max (0902) [d] | Alibaba | Removed from package 2026-11-30 | 34 | 24.0 | 38.9 | $2.00 | $0.25 | $6.00 | $10.03 | yes |
| GPT-5.6 Terra | OpenAI | Removed | 32 | 28.8 | 35.4 | $2.00 | $0.20 | $12.00 | $3.73 | yes |
| GLM-5.3 | Z AI | Removed from package 2026-11-30 | 32 | 17.9 | 41.9 | $1.40 | $0.26 | $4.40 | $5.01 | yes |
| MiMo-V2.6-Pro | Xiaomi | Candidate (Tier 2 on v4.3.2; v5.1.1 score 27, below the Tier 2 range of 34-40) | 27 (v5.1.1) | 15.2 (v5.1.1) | 34.8 (v5.1.1) | $0.43 | n/a | $0.87 | $0.26 | no |
| Step 5 Preview | StepFun | Excluded | n/a (v5.1.1) | 24.3 (v5.1.1) | 33.3 (v5.1.1) | $1.00 | $0.10 | $2.70 | $3.94 | no |
| GPT-6 Luna [f] | OpenAI | **Tier 4** | 24 (v5.1.1) | 22.2 (v5.1.1) | 12.6 (v5.1.1) | $0.10 | $0.01 | $0.50 | $0.15 | yes |
| GLM-5.3-Flash | Z AI | Candidate (between Tier 2 and 3 on v4.3.2; v5.1.1 score 26, below the Tier 2 range of 34-40 and the Tier 3 range of 37-39) | 26 (v5.1.1) | 18.2 (v5.1.1) | 32.8 (v5.1.1) | $0.15 | $0.03 | $0.50 | $0.58 | no |
| MiMo-V2.6-Flash | Xiaomi | Candidate (Tier 3 on v4.3.2; no v5.1.1 Intelligence score) | n/a (v5.1.1) | 13.7 (v5.1.1) | 22.7 (v5.1.1) | $0.14 | n/a | $0.28 | $0.13 | no |
| GPT-5.6 Luna | OpenAI | Removed | 24 | 20.9 | 11.6 | $0.20 | $0.02 | $1.20 | $0.33 | yes |
| MiniMax M3 [g] | MiniMax | Excluded | n/a (v5.1.1) | 16.0 (v5.1.1) | 2.0 (v5.1.1) | $0.30 | n/a | $1.20 | $1.29 | no |
| Kimi K3 (Low) | Moonshot | Excluded | n/a (v5.1.1) | 14.0 (v5.1.1) | 12.6 (v5.1.1) | $3.00 | n/a | $15.00 | n/a | no |

### 2b. Older scores, Intelligence Index v4.3.2 (not found on v5)

These models have no Intelligence Index score that their Artificial Analysis pages show for v5.0.2 (Claude Haiku 4.5
(reasoning) shows a score of 7 without naming the index version, and DeepSeek V4.1 Flash shows no score but other
values; both are recorded in `part-a-stop.md` of the work package), so their numbers stay as read earlier on v4.3.2. They
are not comparable with table 2a: Artificial Analysis publishes no conversion between the two versions.

| Model | Provider | Status | Intelligence | HLE % | Terminal-Bench 4.0 % | Input | Cached input | Output | AA $/task | Gateway |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT-5.6 Sol | OpenAI | Removed | 47.0 | 49.5 | 39.9 | $4.00 | $0.40 | $20.00 | $1.99 | yes |
| Claude Opus 4.8 | Anthropic | Removed | 41.8 | 48.7 | 21.7 | $5.00 | $0.50 | $25.00 | $4.08 | yes |
| Claude Opus 4.7 | Anthropic | Removed | 40.7 | 42.3 | n/a | $5.00 | $0.50 | $25.00 | n/a | yes |
| Claude Haiku 4.5 (reasoning) | Anthropic | Excluded | 16.9 | 10.4 | 0.0 | $1.00 | $0.10 | $5.00 | n/a | yes |
| DeepSeek V4.1 Flash (Max) [e] | DeepSeek | Candidate (between Tier 2 and 3) | 39.5 | 39.2 | 26.8 | $0.15 | $0.003 | $0.60 | n/a | no |

## 3. By provider

Same numbers as section 2, grouped so newer and older models from one provider sit side by side.
Only providers with a model in a tier are shown; candidates and excluded providers are in section 2.

**OpenAI**

Current rows on Intelligence Index v5.1.1, removed rows on v5.0.2 (same numbers as table 2a):

| Model | Status | Intelligence (v5.0.2) | HLE-Diamond % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
|---|---|---|---|---|---|---|---|---|
| GPT-6.3 Astra (Max) [n] | **Tier 0** (first) | 61 (v5.1.1) | 73.9 (v5.1.1) | n/a (v5.1.1) | $8.00 | $0.40 | $40.00 | $6.13 |
| GPT-6.2 Astra (Max) [l] | Candidate (not placed) | n/a (v5.1.1) | 72.2 (v5.1.1) | 64.1 (v5.1.1) | $8.00 | $0.40 | $40.00 | $4.00 |
| GPT-6.2 Sol (Max) [k] | Candidate (not placed) | 54 (v5.1.1) | 64.0 (v5.1.1) | 60.1 (v5.1.1) | $2.00 | $0.10 | $10.00 | $1.01 |
| GPT-6 Astra | Removed 2026-12-18 (replaced by GPT-6.3 Astra, **Tier 0**) | 57 | 63.8 | 59.1 | $10.00 | $1.00 | $50.00 | $6.24 |
| GPT-6.1 Sol | **Tier 1b, 2** | n/a (v5.1.1) | 58.8 (v5.1.1) | 56.1 (v5.1.1) | $2.00 | $0.10 | $10.00 | $1.27 |
| GPT-6.1 Terra | **Tier 2b** | 47 (v5.1.1) | 47.3 (v5.1.1) | 55.6 (v5.1.1) | $1.00 | $0.05 | $5.00 | $0.96 |
| GPT-6 Sol | Removed | 44 | 45.2 | 43.9 | $2.00 | n/a | $10.00 | $2.47 |
| GPT-5.6 Terra | Removed | 32 | 28.8 | 35.4 | $2.00 | $0.20 | $12.00 | $3.73 |
| GPT-6 Luna [f] | **Tier 4** | 24 (v5.1.1) | 22.2 (v5.1.1) | 12.6 (v5.1.1) | $0.10 | $0.01 | $0.50 | $0.15 |
| GPT-5.6 Luna | Removed | 24 | 20.9 | 11.6 | $0.20 | $0.02 | $1.20 | $0.33 |

Intelligence Index v4.3.2 (not found on v5; same rows as table 2b):

| Model | Status | Intelligence | HLE % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
|---|---|---|---|---|---|---|---|---|
| GPT-5.6 Sol | Removed | 47.0 | 49.5 | 39.9 | $4.00 | $0.40 | $20.00 | $1.99 |

**Anthropic**

Current rows on Intelligence Index v5.1.1, removed rows on v5.0.2 (same numbers as table 2a):

| Model | Status | Intelligence (v5.0.2) | HLE-Diamond % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
|---|---|---|---|---|---|---|---|---|
| Claude Opus 5.6 (Max) [o] | **Tier 1a** | 65 (v5.1.1) | 75.9 (v5.1.1) | n/a (v5.1.1) | $4.00 | $0.20 | $20.00 | $11.56 |
| Claude Opus 5.5 [a] | Removed 2026-12-22 (replaced by Claude Opus 5.6) | 59 | 67.9 | 59.6 | $4.00 | $0.20 | $20.00 | $10.04 |
| Claude Sonnet 5.6 (Max) [o] | **Tier 1a, 1b** | 59 (v5.1.1) | 65.7 (v5.1.1) | n/a (v5.1.1) | $2.00 | $0.10 | $10.00 | $7.89 (effort not named, [o]) |
| Claude Sonnet 5.5 [a] | Removed 2026-12-22 (replaced by Claude Sonnet 5.6) | 55 | 53.3 | 63.6 | $2.00 | $0.10 | $10.00 | $10.02 |
| Claude Fable 5.1 [a] | **Tier 0** | n/a (v5.1.1) | 60.1 (v5.1.1) | 52.0 (v5.1.1) | $10.00 | $0.25 | $50.00 | $12.99 |
| Claude Haiku 5.5 | **Tier 4** (owner placement) | 34 (v5.1.1) | 29.6 (v5.1.1) | 32.8 (v5.1.1) | $0.10 | $0.01 | $0.50 | $0.41 |

Intelligence Index v4.3.2 (not found on v5; same rows as table 2b):

| Model | Status | Intelligence | HLE % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
|---|---|---|---|---|---|---|---|---|
| Claude Opus 4.8 | Removed | 41.8 | 48.7 | 21.7 | $5.00 | $0.50 | $25.00 | $4.08 |
| Claude Opus 4.7 | Removed | 40.7 | 42.3 | n/a | $5.00 | $0.50 | $25.00 | n/a |
| Claude Haiku 4.5 (reasoning) | Excluded | 16.9 | 10.4 | 0.0 | $1.00 | $0.10 | $5.00 | n/a |

**Meta**

Current rows on Intelligence Index v5.1.1, removed rows on v5.0.2 (same numbers as table 2a):

| Model | Status | Intelligence (v5.0.2) | HLE-Diamond % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
|---|---|---|---|---|---|---|---|---|
| Muse Wonder Full (Max) [h] | **Tier 1b** | 46 (v5.1.1) | 48.5 (v5.1.1) | 57.1 (v5.1.1) | subscription | subscription | subscription | n/a |
| Muse Wonder (Max) [h] | **Tier 2, 2b** | 40 (v5.1.1) | 39.0 (v5.1.1) | 52.0 (v5.1.1) | $4.00 | $0.20 | $20.00 | $6.95 |
| Muse Ember 1.1 (Max) [m] | **Tier 4** | 37 (v5.1.1) | 29.0 (v5.1.1) | n/a (v5.1.1) | $0.07 | $0.002 | $0.35 | $0.0773 |
| Muse Spark 1.3 | **Tier 2** | n/a (v5.1.1) | 33.7 (v5.1.1) | 33.3 (v5.1.1) | $1.25 | $0.15 | $4.25 | $2.39 |
| Muse Ember 1.0 (Max) [j] | Candidate (not placed; Muse Ember 1.1 holds the Tier 4 place) | n/a (v5.1.1) | 25.1 (v5.1.1) | 40.9 (v5.1.1) | $0.10 | $0.004 | $0.50 | $0.14 |

**xAI, Alibaba, Z AI**

Current rows on Intelligence Index v5.1.1, removed rows on v5.0.2 (same numbers as table 2a):

| Model | Status | Intelligence (v5.0.2) | HLE-Diamond % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
|---|---|---|---|---|---|---|---|---|
| Qwen 4 Max [i] | **Tier 2, 2b, 3** | 39 (v5.1.1) | 44.9 (v5.1.1) | 48.5 (v5.1.1) | $1.50 | $0.075 | $4.50 | $3.27 |
| GLM 5.4 [i] | **Tier 2, 2b, 3** | 37 (v5.1.1) | 36.9 (v5.1.1) | n/a (v5.1.1) | $1.40 | $0.26 | $4.40 | $5.08 |
| Grok 4.7 [c] | **Tier 2, 4** | 34 (v5.1.1) | 23.2 (v5.1.1) | 25.8 (v5.1.1) | $2.00 | $0.50 | $6.00 | $7.77 |
| Qwen3.8 Max (0902) [d] | Removed from package 2026-11-30 | 34 | 24.0 | 38.9 | $2.00 | $0.25 | $6.00 | $10.03 |
| GLM-5.3 | Removed from package 2026-11-30 | 32 | 17.9 | 41.9 | $1.40 | $0.26 | $4.40 | $5.01 |
| GLM-5.3-Flash | Candidate (between Tier 2 and 3 on v4.3.2; v5.1.1 score 26, below the Tier 2 range of 34-40 and the Tier 3 range of 37-39) | 26 (v5.1.1) | 18.2 (v5.1.1) | 32.8 (v5.1.1) | $0.15 | $0.03 | $0.50 | $0.58 |

## 4. Removed and excluded models

The reasons below were decided on v4.3.2 numbers.

| Model | Decision | Why |
|---|---|---|
| GLM-5.3 (`glm-5.3`) | Removed from package 2026-11-30 | Owner-directed in-place replacement by `glm-5.4` (issue 926), not a measured score/price comparison. Old measurements stay historical. External Coder slots still require coordination. |
| Qwen3.8 Max (`Qwen3.8-max`) | Removed from package 2026-11-30 | Owner-directed in-place replacement by `qwen4-max` (issue 926), not a measured score/price comparison. Old measurements stay historical. External Coder slots still require coordination. |
| GPT-6 Astra (`gpt-6-astra`) | Removed from package 2026-12-18 | Owner-directed in-place replacement by `gpt-6.3-astra`, now first in Tier 0 (issue 1444; Coder issue 691 for the env slots). GPT-6.3 Astra also scores higher (64 against 57 on v5.0.2) and costs less on input ($8.00 against $10.00), cached input ($0.40, derived, against $1.00) and output ($40.00 against $50.00), so placement rule 1 agrees. Old measurements stay historical. External Coder slots still name the old id until Coder issue 691 merges. |
| Claude Opus 5.5 (`claude-opus-5-5`) | Removed from package 2026-12-22 | Owner-directed in-place replacement by `claude-opus-5-6` (issue 1643; Coder issue 752 for the env slots), not a measured comparison on one index edition: the 5.5 row was read on v5.0.2 (59) and the 5.6 row on v5.1 (65). The 5.6 list prices are the same ($4.00 / $0.20 / $20.00). Old measurements stay historical. External Coder slots still name the old id until Coder issue 752 merges. |
| Claude Sonnet 5.5 (`claude-sonnet-5-5`) | Removed from package 2026-12-22 | Owner-directed in-place replacement by `claude-sonnet-5-6` (issue 1643; Coder issue 752 for the env slots), not a measured comparison on one index edition: the 5.5 row was read on v5.0.2 (55) and the 5.6 row on v5.1 (59). The 5.6 list prices are the same ($2.00 / $0.10 / $10.00). Old measurements stay historical. External Coder slots still name the old id until Coder issue 752 merges. |
| GPT-6 Sol | Removed | GPT-6.1 Sol scores higher on every eval at the same input and output price and half the cached-input price ($0.72 vs $1.05 per AA task). |
| GPT-5.6 Sol | Removed | Beaten by GPT-6.1 Sol on intelligence and terminal score at half the price or less on every token type. |
| GPT-5.6 Terra | Removed | Lower scores than GPT-6.1 Sol and a higher output price. |
| GPT-5.6 Luna | Removed | Same model line as GPT-6 Luna, which matches its intelligence at half the input and under half the output price. |
| Claude Opus 4.8, 4.7 | Removed | Opus 5.5 scored far higher and was cheaper on every token type (59 on v5.0.2 against 41.8 and 40.7 for 4.8 and 4.7 on the older v4.3.2; $4.00 / $0.20 / $20.00 against $5.00 / $0.50 / $25.00); Opus 5.6, which replaced 5.5 on 2026-12-22, is listed at the same prices. |
| Claude Haiku 4.5 | Excluded | Against GPT-6 Luna it costs 10x more on every token type and loses all three evals; GLM-5.3-Flash also beats it on all three and is cheaper. |
| MiniMax M3 | Excluded | GPT-6 Luna scores 38.1 vs 29.2 and is cheaper on every token type. |
| Step 5 Preview, Kimi K3 | Excluded | Original decision, on v4.3.2 numbers: MiMo-V2.6-Pro beat both on all three evals and was cheaper on every token type. Not re-compared on v5.1.1. |

A model removed from the package can still be reachable on the gateway or remain in deployed
Coder slots until those defaults change. Most earlier removals followed score/price comparisons;
the issue 926 pair (unscored when it was decided, first scored on 2026-12-09; table 2a now shows v5.1.1
scores) is the explicit owner-directed exception below.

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
5. **Tier 0 is a price category.** It holds the premium models ($8.00-10.00 input and $40.00-50.00 output),
   even where a Tier 1 model scores higher overall. GPT-6.3 Astra ($8.00 / $40.00, intelligence 61 on v5.1.1) is placed first
   there by owner direction (2026-12-18).
6. **Subscription models.** A model already paid for by a subscription is placed by score alone;
   its token price is ignored.
7. **Gateway first.** A model goes into a tier only when the company gateway serves it; until then
   it stays a Candidate.

**Owner exception: Claude Haiku 5.5.** Claude Haiku 5.5 (`claude-haiku-5-5`) is in Tier 4 by the
owner's instruction (2026-11-10, confirmed 2026-11-12), which overrides rules 1 and 2 above: they would hold
an unscored model back. When the exception was made its status was "unscored"; it has had a score since
2026-12-09 (34 on v5.1.1, table 2a), and its placement is unchanged.

**Owner exception: GLM 5.4 and Qwen 4 Max.** The issue 926 decision applied on 2026-11-30 keeps
`glm-5.4` and `qwen4-max` in their predecessors' positions in Tiers 2/2b/3. Placement was decided unscored,
not inferred from the old models' scores or prices. Tiny direct responses establish only the
reported IDs, not a quality comparison or maximum context. Their scores and prices were first read on
2026-12-09 (table 2a now shows v5.1.1 scores); the placement is unchanged.

## 6. How to update this page

1. Re-check the numbers on Artificial Analysis (intelligence, HLE, Terminal-Bench, $/task) and the
   provider's pricing page; update section 2, then the matching rows in section 3.
2. Change the "checked" date at the top, or note a per-row date when only a few rows change.
3. If a tier changes, update section 1 and also:
   - the `T<N>Model0<M>` and `_WINDOW` lines in the Coder repo's `aienv.d/defaults.sh`;
   - `ccsession-models.json` here: `profiles`, the tier's slot lists under `tiers`,
     and `picker.show`, `picker.one_million_context` and `picker.display_overrides`.
     ccsession stops when a `models_env` slot is not set in the workspace env, so a new slot goes
     only into `order_env`: the full failover order (every `models_env` name in the same order,
     plus the new slot). Such a slot is optional: ccsession reads it once both its model and its
     window are set, and older releases ignore the key. Release IronClaude first; then Coder sets
     the slot together with the matching IronClaude release.
4. Record every removal or exclusion in section 4 with its reason.

## 7. Column meanings and footnotes

- **Intelligence (v5.0.2):** (column header of table 2a and the v5.0.2 tables of section 3) Artificial Analysis Intelligence Index, out of
  100. The header names the edition of the removed rows; a current row's cell names its own, `(v5.1.1)`. The effort
  is named in the Model cell for some rows; the v5.1.1 note below lists it for the other current rows.
- **Intelligence:** (table 2b and the v4.3.2 tables only) Artificial Analysis Intelligence Index v4.3.2, out of 100, at maximum
  reasoning effort where available.
- **HLE-Diamond %:** (table 2a and the v5.0.2 tables of section 3) the HLE-Diamond evaluation line that Artificial Analysis prints for the model.
- **HLE %:** (table 2b and the v4.3.2 tables only) Humanity's Last Exam, text only, no tools.
- **Terminal-Bench 4.0 %:** agentic terminal and coding tasks. In table 2a and the v5.0.2 tables of section 3 this is the Terminal-Bench 4.0
  line of the model page; Terminal-Bench 4.1 values are listed in the v5.1.1 note below, not in these columns.
- **Input / Cached input / Output:** standard short-context USD per million tokens. Cached input
  means cache reads; cache writes, fast mode and long-context premiums are extra.
- **AA $/task:** what Artificial Analysis spent per attempted benchmark task at the listed
  settings, including cache writes and reasoning tokens. Best single measure of real cost.
- **n/a:** no published result.
- **AA $/task (table 2a and the v5.0.2 tables of section 3):** the cost per Intelligence Index task that the model page printed at the
  earlier read (v5.0.2, or v5.1 for the two Claude 5.6 rows); not re-read on 2026-12-26.
- **v5.1.1 score read (2026-12-26):** Intelligence Index, HLE-Diamond and Terminal-Bench 4.0 of every current row of
  table 2a and of the v5.0.2 tables of section 3, from each model's Artificial Analysis page; `n/a` means the page publishes no value. This
  note replaces the edition statements in the footnotes below, which describe the earlier reads. Prices, AA $/task,
  Gateway, tiers and order did not change.
  Published effort of rows whose name shows none: GPT-6.1 Sol max, GPT-6.1 Terra max, Claude Fable 5.1 max, Qwen 4 Max
  xhigh, GLM 5.4 max, Claude Haiku 5.5 max, Muse Spark 1.3 max, Grok 4.7 xhigh, MiMo-V2.6-Pro default, Step 5 Preview
  default, GPT-6 Luna max, GLM-5.3-Flash max, MiMo-V2.6-Flash default, MiniMax M3 default.
  Terminal-Bench 4.1: GPT-6.3 Astra 66.2, GPT-6.2 Astra 64.6, Claude Opus 5.6 73.7, Claude Sonnet 5.6 62.6, GPT-6.2 Sol
  60.1, GPT-6.1 Sol 56.6, GPT-6.1 Terra 56.6, Gemini 4 Argon 58.1, Muse Wonder Full 55.6, Claude Fable 5.1 53.5, Muse
  Wonder 53.5, Qwen 4 Max 49.5, GLM 5.4 46.5, Muse Ember 1.1 54.0, Claude Haiku 5.5 34.3, Muse Spark 1.3 33.3, Muse
  Ember 1.0 41.9, Grok 4.7 25.3, MiMo-V2.6-Pro 35.9, Step 5 Preview 33.8, GPT-6 Luna 12.6, GLM-5.3-Flash 32.8,
  MiMo-V2.6-Flash 23.7, MiniMax M3 2.0, Kimi K3 12.6.
  Price differences seen on those pages and not written (page value, then this table): Gemini 4 Argon cached input
  $0.20, n/a; MiMo-V2.6-Pro input $0.435, $0.43 and cached input $0.0036, n/a; MiMo-V2.6-Flash cached input $0.0028,
  n/a; MiniMax M3 cached input $0.06, n/a; Kimi K3 cached input $0.30, n/a.
  Pages (under https://artificialanalysis.ai/models/): gpt-6-3-astra, gpt-6-2-astra, claude-opus-5-6,
  claude-sonnet-5-6, gpt-6-2-sol, gpt-6-1-sol, gpt-6-1-terra, gemini-4-argon, muse-wonder-full, claude-fable-5-1,
  muse-wonder, qwen4-max, glm-5-4, muse-ember-1-1, claude-haiku-5-5, muse-spark-1-3, muse-ember, grok-4-7,
  mimo-v2-6-pro, step-5-preview, gpt-6-luna, glm-5-3-flash, mimo-v2-6-flash, minimax-m3, kimi-k3.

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
- **[j]** Muse Ember 1.0 (`muse-ember-1.0`; in no tier now that Muse Ember 1.1 holds the Tier 4 place, see [m]; it was the
  Tier 4 model in this change on 2026-12-09, issue 523). Artificial Analysis page
  https://artificialanalysis.ai/models/muse-ember, read 2026-12-09 at Max effort; Meta launch post
  https://research.meta.ai/blog/muse-ember. Prices are Meta's list prices for prompts up to 200K tokens ($0.10 input,
  $0.004 cached input, $0.50 output); above 200K tokens they are $0.30, $0.012 and $1.50. The Terminal-Bench 4.0
  value is the 4.0 line of the page (40.9); the page also lists Terminal-Bench 4.1 (41.9), which feeds the v5.0.2
  Index but not this column. Meta's post says its Terminal-Bench 4.0 result uses each model's best published
  harness (mini-swe-agent for Ember). Muse Ember 1.1 has its own row.
- **[k]** GPT-6.2 Sol (`gpt-6.2-sol`), a Candidate (not placed). Artificial Analysis page
  https://artificialanalysis.ai/models/gpt-6-2-sol, read 2026-12-09 at Max effort. Prices $2.00 input, $0.10 cached
  input and $10.00 output (same as GPT-6.1 Sol; AA article
  https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol,
  cached input from AA's release comparison page). The Terminal-Bench 4.0 line is used; the page also lists a
  Terminal-Bench 4.1 line. The gateway lists `gpt-6.2-sol`.
- **[l]** GPT-6.2 Astra (`gpt-6.2-astra`), a Candidate (not placed). Artificial Analysis page
  https://artificialanalysis.ai/models/gpt-6-2-astra, read 2026-12-09 at Max effort. Prices $8.00 input, $0.40 cached
  input and $40.00 output (input and output are 20% below GPT-6 Astra and cached input is $0.40 against $1.00; same AA
  article as [k]). The Terminal-Bench 4.0 line (64.1) is
  used; the page also lists Terminal-Bench 4.1 (64.6). The gateway lists `gpt-6.2-astra`.
- **[m]** Muse Ember 1.1 (`muse-ember-1.1`, Tier 4 since 2026-12-10, issue 523). Artificial Analysis page
  https://artificialanalysis.ai/models/muse-ember-1-1, read 2026-12-10 at Max effort: Intelligence 41 (v5.0.2), HLE-Diamond
  29.0, $0.0773 per task; Meta's launch post https://research.meta.ai/blog/muse-ember-1-1 gives the precise Intelligence
  score 40.8. The Terminal-Bench 4.0 cell is n/a because the page shows no Terminal-Bench 4.0 line for this model, as
  for GLM 5.4. Meta's post reports Terminal-Bench 4.1-AA of 54.0 for Ember 1.1 against 41.9 for Ember 1.0 (mini-swe-agent
  harness for every model in that table); that is another edition and is not put in the 4.0 column. Prices are Meta's
  list prices (https://dev.meta.ai/docs/pricing-rate-limits): $0.07 input, $0.002 cached input, $0.35 output, with no
  surcharge for long prompts (Ember 1.0 charged more above 200K tokens). Meta's post says Ember 1.1 is free through
  2026-12-15 (11:59 pm Pacific); the table shows the standard prices. Context window 1M (Meta lists 1,048,576) with up to
  512K output. The gateway lists `muse-ember-1.1` (read 2026-12-10), and a small request through ccsession's own proxy
  on its own port was served by `muse-ember-1.1` with HTTP 200 on 2026-12-10 (work package artifact
  `e2e-proof-ember-1.1.md`). The Coder workspace env still names `muse-ember-1.0` in slot `T4Model04` until the Coder defaults change.
  Not checked: whether Meta retires Ember 1.0.
- **[n]** GPT-6.3 Astra (`gpt-6.3-astra`, first in Tier 0 since 2026-12-18, issue 1444). Artificial Analysis page
  https://artificialanalysis.ai/models/gpt-6-3-astra, read 2026-12-18 (two separate reads agreed); the other rows keep
  their own dates. Intelligence 64 (v5.0.2) at Max effort; the page also lists Persistent 63, Xhigh 62, High 61,
  Medium 57 and Low 43. HLE-Diamond 74.6 is the single HLE-Diamond line the page prints, under its Persistent listing,
  with no effort named on the entry itself. The Terminal-Bench 4.0 cell is n/a because the page prints no 4.0 value;
  it lists Terminal-Bench 4.1 = 63.6, also under Persistent, which is another edition and is not put in the 4.0 column
  (as for [l]). Prices: $8.00 input and $40.00 output. Cached input $0.40 is **derived**: the page prints only a "95%
  cache discount", and 5% of $8.00 is $0.40. AA $/task $6.13 is printed and goes with Max. The page also prints a blended
  $5.88 per million tokens and a 1M context window; neither has a column here. The gateway model list read on 2026-12-17
  contains `gpt-6.3-astra`. A listing shows presence only: no request was sent to it, and its maximum context through the
  gateway is unverified. The Coder workspace env still names `gpt-6-astra` in `T0Model02` and `CCSESSION_MODEL_ORDER`
  until Coder issue 691 merges.
- **[o]** Claude Opus 5.6 (`claude-opus-5-6`) and Claude Sonnet 5.6 (`claude-sonnet-5-6`), in Tier 1a (Opus first) and
  Tier 1a and 1b (Sonnet) since 2026-12-22, issue 1643. Artificial Analysis pages
  https://artificialanalysis.ai/models/claude-opus-5-6 and https://artificialanalysis.ai/models/claude-sonnet-5-6, and
  the release article https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6 (dated 2026-12-21),
  read 2026-12-22. **These two rows are on Intelligence Index v5.1, not v5.0.2**: every other row of table 2a is on
  v5.0.2, so the 5.6 scores are not ranked against them. Opus 5.6: Intelligence 65 at Max (the page also lists Xhigh 62,
  High 61, Medium 59, Low 59); HLE-Diamond 75.9 and Terminal-Bench 4.1 = 73.2 at Max. Sonnet 5.6: Intelligence 59 at Max
  (Xhigh 57, High 54, Medium 49, Low 46; medium is the page's default effort); HLE-Diamond 65.7 and Terminal-Bench 4.1 =
  62.6. The Terminal-Bench 4.0 cell is n/a for both because the pages print edition 4.1, which is not put in the 4.0
  column (as for [l] and [n]). Prices (USD per million tokens, equal to the 5.5 prices): Opus $4.00 input and $20.00
  output, Sonnet $2.00 and $10.00; cached input $0.20 and $0.10 are the cache-read prices the release article prints (the
  model pages print only a "95%" cache discount). AA $/task: Opus $11.56 is printed on its page as the Intelligence Index
  cost per task at maximum effort; Sonnet $7.89 is printed on its page as the weighted cost per index task **with no effort
  named**, so it is not confirmed to be the Max configuration. The release article also prints per-effort costs per task
  (Opus Xhigh $3.35 and Low $1.42; Sonnet Xhigh $2.80 and High $1.40) under another configuration; none is entered in a
  cell. Both pages print a 1M context window and a December 21, 2026 release date; neither prints a page update date.
  Gateway: the list read on 2026-12-22 (`GET /v1/models`) holds the bare ids `claude-opus-5-6` and `claude-sonnet-5-6`
  (and the bare 5.5 ids; it has no `[1m]` entries). The cell keeps "by request": a one-word request to each 5.6 id
  (gateway and local ccsession shim) was answered and named the same model. The client sends the bare id for the `[1m]`
  spelling; see the Tier 1a note above. The Coder workspace env still names the 5.5 ids until Coder issue 752 merges.
- **Scored since 2026-12-09:** `glm-5.4`, `qwen4-max`, `claude-haiku-5-5` and `gpt-6.1-terra` have scores and prices in table 2a (scores shown are v5.1.1). Claude Haiku 5.5 sits in
  Tier 4 by the owner's decision of 2026-11-10, confirmed 2026-11-12 (an owner exception to placement rules 1
  and 2, made when it was unscored; see section 5); its placement is unchanged. Claude Haiku 4.5 stays Excluded in section 4.
