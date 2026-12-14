# False-sentence worksheet (Task 23, attempt 3)

Page: src/superclaude/skills/ccsession-tag/MODEL-TIERS.md as of the final tree (line numbers are of that file).
Method: `grep -nE '[0-9]|outscor|beat|higher|lower|cheaper|match|lose|ties|half'` over the non-table lines, plus the section 4 Why cells, the section 1 tier rows, the table 2a Status cells that carry a fit claim and the header bullets. Every hit has a class in the coverage list at the end.
Classes: TRUE, FALSE-BY-SCORES (false on the v5.0.2 numbers), FALSE-BY-B (made false by commit 1, Part B), HISTORICAL (dated and still true as history).
Every v5.0.2 value below is printed with its row of ./v5-evidence.csv and the source URL of that row; no source is described by hand. Sentences marked FALSE-BY-SCORES or FALSE-BY-B stay word for word in the page; they are listed here and in the pull request description.

## C01 FALSE-BY-SCORES
- Line: 9
- Quote: `qwen4-max` replaces `Qwen3.8-max`, in the same positions. New scores and prices are Not known yet.
- Note: Header bullet. GLM 5.4 and Qwen 4 Max have v5.0.2 scores and prices now (table 2a), so their scores and prices are no longer Not known yet.
- v5.0.2 values:
  - GLM 5.4 Intelligence = 42 (v5-evidence.csv:184, https://artificialanalysis.ai/models/glm-5-4)
  - GLM 5.4 input = 1.40 (v5-evidence.csv:187, https://artificialanalysis.ai/models/glm-5-4)
  - GLM 5.4 output = 4.40 (v5-evidence.csv:189, https://artificialanalysis.ai/models/glm-5-4)
  - Qwen 4 Max Intelligence = 43 (v5-evidence.csv:163, https://artificialanalysis.ai/models/qwen4-max)
  - Qwen 4 Max input = 1.50 (v5-evidence.csv:166, https://artificialanalysis.ai/models/qwen4-max)
  - Qwen 4 Max output = 4.50 (v5-evidence.csv:168, https://artificialanalysis.ai/models/qwen4-max)
- Source URLs: https://artificialanalysis.ai/models/glm-5-4; https://artificialanalysis.ai/models/qwen4-max

## C02 FALSE-BY-SCORES
- Line: 109-111
- Quote: **Note on Tier 0 versus Tier 1a.** Tier 0 is a price category, not a capability step: Opus 5.5 and Sonnet 5.5 outscore both Tier 0 models on overall intelligence. Tier 0 is kept for the cases where its specific strengths (Fable's HLE score, Astra's terminal score) are worth 2.5-5x the price.
- Note: Sonnet 5.5 (55) does not outscore GPT-6 Astra (57), so the two Claude models do not both outscore both Tier 0 models (Opus 5.5 at 59 does, Fable 5.1 scores 49). Fable's HLE value (60.1) is below Opus 5.5 (67.9) and GPT-6 Astra (63.8), and Astra's Terminal-Bench value (59.1) is below both Claude models (59.6 and 63.6).
- v5.0.2 values:
  - Claude Opus 5.5 Intelligence = 59 (v5-evidence.csv:72, https://artificialanalysis.ai/models/claude-opus-5-5)
  - Claude Opus 5.5 HLE-Diamond = 67.9 (v5-evidence.csv:73, https://artificialanalysis.ai/models/claude-opus-5-5)
  - Claude Opus 5.5 Terminal-Bench 4.0 = 59.6 (v5-evidence.csv:74, https://artificialanalysis.ai/models/claude-opus-5-5)
  - Claude Sonnet 5.5 Intelligence = 55 (v5-evidence.csv:79, https://artificialanalysis.ai/models/claude-sonnet-5-5)
  - Claude Sonnet 5.5 HLE-Diamond = 53.3 (v5-evidence.csv:80, https://artificialanalysis.ai/models/claude-sonnet-5-5)
  - Claude Sonnet 5.5 Terminal-Bench 4.0 = 63.6 (v5-evidence.csv:81, https://artificialanalysis.ai/models/claude-sonnet-5-5)
  - Claude Fable 5.1 Intelligence = 49 (v5-evidence.csv:86, https://artificialanalysis.ai/models/claude-fable-5-1)
  - Claude Fable 5.1 HLE-Diamond = 60.1 (v5-evidence.csv:87, https://artificialanalysis.ai/models/claude-fable-5-1)
  - Claude Fable 5.1 Terminal-Bench 4.0 = 52.0 (v5-evidence.csv:88, https://artificialanalysis.ai/models/claude-fable-5-1)
  - GPT-6 Astra Intelligence = 57 (v5-evidence.csv:16, https://artificialanalysis.ai/models/gpt-6-astra)
  - GPT-6 Astra HLE-Diamond = 63.8 (v5-evidence.csv:17, https://artificialanalysis.ai/models/gpt-6-astra)
  - GPT-6 Astra Terminal-Bench 4.0 = 59.1 (v5-evidence.csv:18, https://artificialanalysis.ai/models/gpt-6-astra)
- Source URLs: https://artificialanalysis.ai/models/claude-opus-5-5; https://artificialanalysis.ai/models/claude-sonnet-5-5; https://artificialanalysis.ai/models/claude-fable-5-1; https://artificialanalysis.ai/models/gpt-6-astra

## C03 FALSE-BY-SCORES
- Line: 113-116
- Quote: **Candidates not yet placed** (scored, would fit, but not served by the company gateway on 2026-10-14): Xiaomi MiMo-V2.6-Pro (Tier 2 fit), Z AI GLM-5.3-Flash and DeepSeek V4.1 Flash (a budget-strong band between Tier 2 and Tier 3), Xiaomi MiMo-V2.6-Flash (Tier 3 fit), Google Gemini 4 Argon (Tier 1 watchlist, limited access). See section 2.
- Note: The fit judgements were made on v4.3.2 scores. On v5.0.2 these candidates score below the Tier 2 range (35-55) and the Tier 3 range (42-43) of section 1, and DeepSeek V4.1 Flash has no v5.0.2 score. The gateway date in the sentence is historical and still true.
- v5.0.2 values:
  - MiMo-V2.6-Pro Intelligence = 30 (v5-evidence.csv:198, https://artificialanalysis.ai/models/mimo-v2-6-pro)
  - GLM-5.3-Flash Intelligence = 28 (v5-evidence.csv:177, https://artificialanalysis.ai/models/glm-5-3-flash)
  - MiMo-V2.6-Flash Intelligence = 27 (v5-evidence.csv:205, https://artificialanalysis.ai/models/mimo-v2-6-flash)
  - DeepSeek V4.1 Flash Intelligence = n/a (v5-evidence.csv:212, https://artificialanalysis.ai/models/deepseek-v4-1-flash)
- Source URLs: https://artificialanalysis.ai/models/mimo-v2-6-pro; https://artificialanalysis.ai/models/glm-5-3-flash; https://artificialanalysis.ai/models/mimo-v2-6-flash; https://artificialanalysis.ai/models/deepseek-v4-1-flash

## C04 FALSE-BY-SCORES
- Line: 120
- Quote: and 2b rather than Tier 1b even though it scores 52.
- Note: Muse Wonder scores 44 on v5.0.2 (52 was the v4.3.2 value), below the Tier 1b range of 50-55.
- v5.0.2 values:
  - Muse Wonder Intelligence = 44 (v5-evidence.csv:135, https://artificialanalysis.ai/models/muse-wonder)
- Source URLs: https://artificialanalysis.ai/models/muse-wonder

## C05 FALSE-BY-SCORES
- Line: 107
- Quote: Claude Haiku 5.5 (`claude-haiku-5-5`, unscored, placed by the owner)
- Note: The Tier 4 Models cell of section 1 (the quote is the phrase of that cell; the Intelligence and Price cells of the row were recomputed). The word unscored is no longer true; the owner placement stays.
- v5.0.2 values:
  - Claude Haiku 5.5 Intelligence = 37 (v5-evidence.csv:93, https://artificialanalysis.ai/models/claude-haiku-5-5)
- Source URLs: https://artificialanalysis.ai/models/claude-haiku-5-5

## C06 FALSE-BY-SCORES
- Line: 127
- Quote: Historical scored models are ordered by intelligence; unscored replacements follow them. Status:
- Note: Table 2a has no unscored replacements: GLM 5.4 and Qwen 4 Max are scored and sit inside the order (and table 2b is not ordered by intelligence).
- v5.0.2 values:
  - GLM 5.4 Intelligence = 42 (v5-evidence.csv:184, https://artificialanalysis.ai/models/glm-5-4)
  - Qwen 4 Max Intelligence = 43 (v5-evidence.csv:163, https://artificialanalysis.ai/models/qwen4-max)
- Source URLs: https://artificialanalysis.ai/models/glm-5-4; https://artificialanalysis.ai/models/qwen4-max

## C07 FALSE-BY-SCORES
- Line: 128-129
- Quote: **Tier N** names packaged membership, not proof of the deployed workspace slots. **Candidate** waits on gateway access, **Removed** is superseded in the package, **Excluded** lost the score/price comparison.
- Note: Table 2a holds GPT-6.2 Sol and GPT-6.2 Astra as Candidate (not placed) and the gateway list read on 2026-12-09 (./artifacts/gateway-models.txt) shows both ids served, so a Candidate no longer only waits on gateway access. They stay unplaced by decision, not for lack of access.
- v5.0.2 values:
  - GPT-6.2 Sol Intelligence = 57 (v5-evidence.csv:9, https://artificialanalysis.ai/models/gpt-6-2-sol)
  - GPT-6.2 Astra Intelligence = 62 (v5-evidence.csv:2, https://artificialanalysis.ai/models/gpt-6-2-astra)
- Source URLs: https://artificialanalysis.ai/models/gpt-6-2-sol; https://artificialanalysis.ai/models/gpt-6-2-astra

## C08 HISTORICAL
- Line: 130
- Quote: Gateway is the historical 2026-10-14 observation except replacement rows [i], dated 2026-11-30.
- Note: True for the Gateway cells of table 2b (kept as read on that date). Table 2a has its own Gateway sentence, dated 2026-12-09.

## C09 FALSE-BY-SCORES
- Line: 263
- Quote: | GPT-6 Sol | Removed | GPT-6.1 Sol scores higher on every eval at the same input and output price and half the cached-input price ($0.72 vs $1.05 per AA task). |
- Note: The per-task figures differ ($0.72 vs $1.05 were v4.3.2 values) and no cached-input dollar value is printed for GPT-6 Sol, so half the cached-input price cannot be shown. The scores and the equal input and output prices still support the first part.
- v5.0.2 values:
  - GPT-6 Sol Intelligence = 44 (v5-evidence.csv:37, https://artificialanalysis.ai/models/gpt-6-sol)
  - GPT-6 Sol HLE-Diamond = 45.2 (v5-evidence.csv:38, https://artificialanalysis.ai/models/gpt-6-sol)
  - GPT-6 Sol Terminal-Bench 4.0 = 43.9 (v5-evidence.csv:39, https://artificialanalysis.ai/models/gpt-6-sol)
  - GPT-6 Sol input = 2.00 (v5-evidence.csv:40, https://artificialanalysis.ai/models/gpt-6-sol)
  - GPT-6 Sol cached input = n/a (v5-evidence.csv:41, https://artificialanalysis.ai/models/gpt-6-sol)
  - GPT-6 Sol output = 10.00 (v5-evidence.csv:42, https://artificialanalysis.ai/models/gpt-6-sol)
  - GPT-6 Sol $ per task = 2.47 (v5-evidence.csv:43, https://artificialanalysis.ai/models/gpt-6-sol)
  - GPT-6.1 Sol Intelligence = 55 (v5-evidence.csv:23, https://artificialanalysis.ai/models/gpt-6-1-sol)
  - GPT-6.1 Sol HLE-Diamond = 58.8 (v5-evidence.csv:24, https://artificialanalysis.ai/models/gpt-6-1-sol)
  - GPT-6.1 Sol Terminal-Bench 4.0 = 56.1 (v5-evidence.csv:25, https://artificialanalysis.ai/models/gpt-6-1-sol)
  - GPT-6.1 Sol input = 2.00 (v5-evidence.csv:26, https://artificialanalysis.ai/models/gpt-6-1-sol)
  - GPT-6.1 Sol cached input = 0.10 (v5-evidence.csv:27, https://artificialanalysis.ai/models/comparisons/gpt-6-1-sol-low-vs-deepseek-v4-pro)
  - GPT-6.1 Sol output = 10.00 (v5-evidence.csv:28, https://artificialanalysis.ai/models/gpt-6-1-sol)
  - GPT-6.1 Sol $ per task = 1.27 (v5-evidence.csv:29, https://artificialanalysis.ai/models/gpt-6-1-sol)
- Source URLs: https://artificialanalysis.ai/models/gpt-6-sol; https://artificialanalysis.ai/models/gpt-6-1-sol; https://artificialanalysis.ai/models/comparisons/gpt-6-1-sol-low-vs-deepseek-v4-pro

## C10 HISTORICAL
- Line: 264
- Quote: | GPT-5.6 Sol | Removed | Beaten by GPT-6.1 Sol on intelligence and terminal score at half the price or less on every token type. |
- Note: Decided on v4.3.2 numbers; GPT-5.6 Sol has no v5.0.2 score and stays in table 2b.

## C11 TRUE
- Line: 265
- Quote: | GPT-5.6 Terra | Removed | Lower scores than GPT-6.1 Sol and a higher output price. |
- Note: On v5.0.2 GPT-5.6 Terra scores lower and has the higher output price.
- v5.0.2 values:
  - GPT-5.6 Terra Intelligence = 32 (v5-evidence.csv:58, https://artificialanalysis.ai/models/gpt-5-6-terra)
  - GPT-5.6 Terra output = 12.00 (v5-evidence.csv:63, https://artificialanalysis.ai/models/gpt-5-6-terra)
  - GPT-6.1 Sol Intelligence = 55 (v5-evidence.csv:23, https://artificialanalysis.ai/models/gpt-6-1-sol)
  - GPT-6.1 Sol output = 10.00 (v5-evidence.csv:28, https://artificialanalysis.ai/models/gpt-6-1-sol)

## C12 FALSE-BY-SCORES
- Line: 266
- Quote: | GPT-5.6 Luna | Removed | Same model line as GPT-6 Luna, which matches its intelligence at half the input and under half the output price. |
- Note: GPT-6 Luna does not just match GPT-5.6 Luna on v5.0.2: it leads. The price half of the sentence holds.
- v5.0.2 values:
  - GPT-6 Luna Intelligence = 28 (v5-evidence.csv:44, https://artificialanalysis.ai/models/gpt-6-luna)
  - GPT-6 Luna HLE-Diamond = 22.2 (v5-evidence.csv:45, https://artificialanalysis.ai/models/gpt-6-luna)
  - GPT-6 Luna Terminal-Bench 4.0 = 12.6 (v5-evidence.csv:46, https://artificialanalysis.ai/models/gpt-6-luna)
  - GPT-6 Luna input = 0.10 (v5-evidence.csv:47, https://artificialanalysis.ai/models/gpt-6-luna)
  - GPT-6 Luna output = 0.50 (v5-evidence.csv:49, https://artificialanalysis.ai/models/gpt-6-luna)
  - GPT-5.6 Luna Intelligence = 24 (v5-evidence.csv:65, https://artificialanalysis.ai/models/gpt-5-6-luna)
  - GPT-5.6 Luna HLE-Diamond = 20.9 (v5-evidence.csv:66, https://artificialanalysis.ai/models/gpt-5-6-luna)
  - GPT-5.6 Luna Terminal-Bench 4.0 = 11.6 (v5-evidence.csv:67, https://artificialanalysis.ai/models/gpt-5-6-luna)
  - GPT-5.6 Luna input = 0.20 (v5-evidence.csv:68, https://artificialanalysis.ai/models/gpt-5-6-luna)
  - GPT-5.6 Luna output = 1.20 (v5-evidence.csv:70, https://artificialanalysis.ai/models/gpt-5-6-luna)
- Source URLs: https://artificialanalysis.ai/models/gpt-6-luna; https://artificialanalysis.ai/models/gpt-5-6-luna

## C13 HISTORICAL
- Line: 267
- Quote: | Claude Opus 4.8, 4.7 | Removed | Opus 5.5 scores far higher and is cheaper on every token type. |
- Note: Decided on v4.3.2 numbers; Opus 4.8 and 4.7 have no v5.0.2 score and stay in table 2b. The price comparison still holds.

## C14 HISTORICAL
- Line: 268
- Quote: | Claude Haiku 4.5 | Excluded | Against GPT-6 Luna it costs 10x more on every token type and loses all three evals; GLM-5.3-Flash also beats it on all three and is cheaper. |
- Note: Decided on v4.3.2 numbers; Claude Haiku 4.5 (reasoning) stays in table 2b (see part-a-stop.md).

## C15 FALSE-BY-SCORES
- Line: 269
- Quote: | MiniMax M3 | Excluded | GPT-6 Luna scores 38.1 vs 29.2 and is cheaper on every token type. |
- Note: The numbers 38.1 and 29.2 are v4.3.2 values. The conclusion (Luna scores higher and is cheaper on every token type) still holds.
- v5.0.2 values:
  - GPT-6 Luna Intelligence = 28 (v5-evidence.csv:44, https://artificialanalysis.ai/models/gpt-6-luna)
  - MiniMax M3 Intelligence = 19 (v5-evidence.csv:233, https://artificialanalysis.ai/models/minimax-m3)
- Source URLs: https://artificialanalysis.ai/models/gpt-6-luna; https://artificialanalysis.ai/models/minimax-m3

## C16 FALSE-BY-SCORES
- Line: 270
- Quote: | Step 5 Preview, Kimi K3 | Excluded | MiMo-V2.6-Pro beats both on all three evals and is cheaper on every token type. |
- Note: MiMo-V2.6-Pro does not beat both on all three evals: its HLE-Diamond is below both. Intelligence and Terminal-Bench 4.0 favour it. Kimi K3 is at Low effort.
- v5.0.2 values:
  - MiMo-V2.6-Pro Intelligence = 30 (v5-evidence.csv:198, https://artificialanalysis.ai/models/mimo-v2-6-pro)
  - MiMo-V2.6-Pro HLE-Diamond = 15.2 (v5-evidence.csv:199, https://artificialanalysis.ai/models/mimo-v2-6-pro)
  - MiMo-V2.6-Pro Terminal-Bench 4.0 = 34.8 (v5-evidence.csv:200, https://artificialanalysis.ai/models/mimo-v2-6-pro)
  - Step 5 Preview Intelligence = 29 (v5-evidence.csv:226, https://artificialanalysis.ai/models/step-5-preview)
  - Step 5 Preview HLE-Diamond = 24.3 (v5-evidence.csv:227, https://artificialanalysis.ai/models/step-5-preview)
  - Step 5 Preview Terminal-Bench 4.0 = 33.3 (v5-evidence.csv:228, https://artificialanalysis.ai/models/step-5-preview)
  - Kimi K3 Intelligence = 17 (v5-evidence.csv:219, https://artificialanalysis.ai/models/kimi-k3)
  - Kimi K3 HLE-Diamond = 26.9 (v5-evidence.csv:220, https://artificialanalysis.ai/models/kimi-k3)
  - Kimi K3 Terminal-Bench 4.0 = 12.6 (v5-evidence.csv:221, https://artificialanalysis.ai/models/kimi-k3)
- Source URLs: https://artificialanalysis.ai/models/mimo-v2-6-pro; https://artificialanalysis.ai/models/step-5-preview; https://artificialanalysis.ai/models/kimi-k3

## C17 FALSE-BY-SCORES
- Line: 274
- Quote: the issue 926 pair is the explicit unscored owner-directed exception below.
- Note: GLM 5.4 and Qwen 4 Max now have v5.0.2 scores, so the pair is no longer unscored on this page.
- v5.0.2 values:
  - GLM 5.4 Intelligence = 42 (v5-evidence.csv:184, https://artificialanalysis.ai/models/glm-5-4)
  - Qwen 4 Max Intelligence = 43 (v5-evidence.csv:163, https://artificialanalysis.ai/models/qwen4-max)
- Source URLs: https://artificialanalysis.ai/models/glm-5-4; https://artificialanalysis.ai/models/qwen4-max

## C18 FALSE-BY-SCORES
- Line: 286
- Quote: rates can cost more per task (Sonnet 5.5 at $7.62 vs Opus 5.5 at $5.98).
- Note: On v5.0.2 Sonnet 5.5 costs less per task than Opus 5.5, so the example no longer shows the lower-rate model costing more.
- v5.0.2 values:
  - Claude Sonnet 5.5 $ per task = 10.02 (v5-evidence.csv:85, https://artificialanalysis.ai/models/claude-sonnet-5-5)
  - Claude Opus 5.5 $ per task = 10.04 (v5-evidence.csv:78, https://artificialanalysis.ai/models/claude-opus-5-5)
- Source URLs: https://artificialanalysis.ai/models/claude-sonnet-5-5; https://artificialanalysis.ai/models/claude-opus-5-5

## C19 TRUE
- Line: 287-288
- Quote: 5. **Tier 0 is a price category.** It holds the $10 / $50 premium models, even where a Tier 1 model scores higher overall.
- Note: On v5.0.2 Opus 5.5 (a Tier 1 model) scores higher than both Tier 0 models.
- v5.0.2 values:
  - Claude Opus 5.5 Intelligence = 59 (v5-evidence.csv:72, https://artificialanalysis.ai/models/claude-opus-5-5)
  - GPT-6 Astra Intelligence = 57 (v5-evidence.csv:16, https://artificialanalysis.ai/models/gpt-6-astra)
  - Claude Fable 5.1 Intelligence = 49 (v5-evidence.csv:86, https://artificialanalysis.ai/models/claude-fable-5-1)

## C20 FALSE-BY-SCORES
- Line: 294-296
- Quote: **Owner exception: Claude Haiku 5.5.** Claude Haiku 5.5 (`claude-haiku-5-5`) is in Tier 4 by the owner's instruction (2026-11-10, confirmed 2026-11-12), which overrides rules 1 and 2 above: they would hold an unscored model back. Its status is "unscored". No score is invented for it; score it and revisit.
- Note: Claude Haiku 5.5 has a v5.0.2 score, so its status is no longer unscored (the owner placement itself is unchanged).
- v5.0.2 values:
  - Claude Haiku 5.5 Intelligence = 37 (v5-evidence.csv:93, https://artificialanalysis.ai/models/claude-haiku-5-5)
- Source URLs: https://artificialanalysis.ai/models/claude-haiku-5-5

## C21 FALSE-BY-SCORES
- Line: 299-301
- Quote: `glm-5.4` and `qwen4-max` in their predecessors' positions in Tiers 2/2b/3. Placement is unscored, not inferred from the old models' scores or prices. Tiny direct responses establish only the reported IDs, not a quality comparison or maximum context. New measurements remain Not known yet.
- Note: GLM 5.4 and Qwen 4 Max have v5.0.2 measurements now, so they are no longer Not known yet.
- v5.0.2 values:
  - GLM 5.4 Intelligence = 42 (v5-evidence.csv:184, https://artificialanalysis.ai/models/glm-5-4)
  - Qwen 4 Max Intelligence = 43 (v5-evidence.csv:163, https://artificialanalysis.ai/models/qwen4-max)
- Source URLs: https://artificialanalysis.ai/models/glm-5-4; https://artificialanalysis.ai/models/qwen4-max

## C22 FALSE-BY-SCORES
- Line: 337-338
- Quote: - **[b]** Gemini 4 Argon access is limited; prices are announced introductory rates that Google says will rise to $4 input / $20 output.
- Note: Table 2a shows Gemini 4 Argon at the rates the sentence says Google will raise to, so the introductory-rate wording no longer matches the row.
- v5.0.2 values:
  - Gemini 4 Argon input = 4.00 (v5-evidence.csv:194, https://artificialanalysis.ai/models/gemini-4-argon)
  - Gemini 4 Argon output = 20.00 (v5-evidence.csv:196, https://artificialanalysis.ai/models/gemini-4-argon)
- Source URLs: https://artificialanalysis.ai/models/gemini-4-argon

## C23 FALSE-BY-SCORES
- Line: 340-341
- Quote: - **[d]** Qwen prices are US (Virginia) rates with implicit caching. International (Singapore) rates are $2.00 / $0.25 / $6.00.
- Note: Table 2a shows Qwen3.8 Max at the figures that the sentence gives as the international rates; AA prints one rate per column and does not label it US or international.
- v5.0.2 values:
  - Qwen3.8 Max input = 2.00 (v5-evidence.csv:159, https://artificialanalysis.ai/models/qwen3-8-max)
  - Qwen3.8 Max cached input = 0.25 (v5-evidence.csv:160, https://artificialanalysis.ai/models/caching)
  - Qwen3.8 Max output = 6.00 (v5-evidence.csv:161, https://artificialanalysis.ai/models/qwen3-8-max)
- Source URLs: https://artificialanalysis.ai/models/qwen3-8-max; https://artificialanalysis.ai/models/caching

## C24 FALSE-BY-SCORES
- Line: 343
- Quote: - **[f]** GPT-6 Luna's index was updated to 38.1 from an earlier 37.3.
- Note: The sentence has no date or version and sits on the GPT-6 Luna row, whose v5.0.2 score is not 38.1.
- v5.0.2 values:
  - GPT-6 Luna Intelligence = 28 (v5-evidence.csv:44, https://artificialanalysis.ai/models/gpt-6-luna)
- Source URLs: https://artificialanalysis.ai/models/gpt-6-luna

## C25 FALSE-BY-SCORES
- Line: 345-350
- Quote: - **[h]** Muse Wonder rows checked 2026-10-14. Intelligence, HLE and Terminal-Bench from Artificial Analysis (HLE published as whole numbers; Terminal-Bench decimals from Meta's launch table, labelled as AA-run). Muse Wonder Full has no public API or per-token price; both Muse Wonder models are covered by the Muse Code subscription. Muse Wonder's listed prices are Meta's public API rates, shown for comparison only. Gateway ids: `muse-wonder-full-1.0`, `muse-wonder-1.0` (each also has a `-contributor` copy). Both have 1M context.
- Note: The Muse Wonder rows of table 2a were read on 2026-12-09, not checked on 2026-10-14; HLE-Diamond has decimals now, and Terminal-Bench 4.0 is the 4.0 line of the AA model page, not Meta's launch table.
- v5.0.2 values:
  - Muse Wonder Full Intelligence = 50 (v5-evidence.csv:128, https://artificialanalysis.ai/models/muse-wonder-full)
  - Muse Wonder Full HLE-Diamond = 48.5 (v5-evidence.csv:129, https://artificialanalysis.ai/models/muse-wonder-full)
  - Muse Wonder Full Terminal-Bench 4.0 = 57.1 (v5-evidence.csv:130, https://artificialanalysis.ai/models/muse-wonder-full)
  - Muse Wonder Full input = subscription (v5-evidence.csv:131, https://artificialanalysis.ai/articles/muse-wonder)
  - Muse Wonder Full cached input = subscription (v5-evidence.csv:132, https://artificialanalysis.ai/articles/muse-wonder)
  - Muse Wonder Full output = subscription (v5-evidence.csv:133, https://artificialanalysis.ai/articles/muse-wonder)
  - Muse Wonder Intelligence = 44 (v5-evidence.csv:135, https://artificialanalysis.ai/models/muse-wonder)
  - Muse Wonder HLE-Diamond = 39.0 (v5-evidence.csv:136, https://artificialanalysis.ai/models/muse-wonder-high)
  - Muse Wonder Terminal-Bench 4.0 = 52.0 (v5-evidence.csv:137, https://artificialanalysis.ai/models/muse-wonder-high)
  - Muse Wonder input = 4.00 (v5-evidence.csv:138, https://artificialanalysis.ai/models/muse-wonder)
  - Muse Wonder cached input = 0.20 (v5-evidence.csv:139, https://artificialanalysis.ai/articles/muse-wonder)
  - Muse Wonder output = 20.00 (v5-evidence.csv:140, https://artificialanalysis.ai/models/muse-wonder)
  - Muse Wonder $ per task = 6.95 (v5-evidence.csv:141, https://artificialanalysis.ai/models/muse-wonder)
- Source URLs: https://artificialanalysis.ai/models/muse-wonder-full; https://artificialanalysis.ai/articles/muse-wonder; https://artificialanalysis.ai/models/muse-wonder; https://artificialanalysis.ai/models/muse-wonder-high

## C26 HISTORICAL
- Line: 351-352
- Quote: - **[i]** GLM 5.4 / Qwen 4 Max observations date to 2026-11-30. HTTP 200 and matching response IDs are not provider-identity, discovery, quality or backend-window proof; maximum context is UNVERIFIED.
- Note: Dated 2026-11-30 and still true as history.

## C27 FALSE-BY-SCORES
- Line: 371-373
- Quote: - **Unscored:** `glm-5.4`, `qwen4-max`, `claude-haiku-5-5` and `gpt-6.1-terra` have no scores or prices on this page yet. Claude Haiku 5.5 sits in Tier 4 by the owner's decision of 2026-11-10, confirmed 2026-11-12 (an owner exception to placement rules 1 and 2, which would hold an unscored model back; see section 5); score it and revisit. Claude Haiku 4.5 stays Excluded in section 4.
- Note: All four have v5.0.2 scores and prices in table 2a.
- v5.0.2 values:
  - GLM 5.4 Intelligence = 42 (v5-evidence.csv:184, https://artificialanalysis.ai/models/glm-5-4)
  - Qwen 4 Max Intelligence = 43 (v5-evidence.csv:163, https://artificialanalysis.ai/models/qwen4-max)
  - Claude Haiku 5.5 Intelligence = 37 (v5-evidence.csv:93, https://artificialanalysis.ai/models/claude-haiku-5-5)
  - GPT-6.1 Terra Intelligence = 51 (v5-evidence.csv:30, https://artificialanalysis.ai/models/gpt-6-1-terra)
- Source URLs: https://artificialanalysis.ai/models/glm-5-4; https://artificialanalysis.ai/models/qwen4-max; https://artificialanalysis.ai/models/claude-haiku-5-5; https://artificialanalysis.ai/models/gpt-6-1-terra

## C28 FALSE-BY-B
- Line: 56
- Quote: (owner decision of 2026-11-30). No tier placement, window or runtime access rule changes here.
- Note: Commit 1 of this pull request (issue 523) places Muse Ember 1.0 in Tier 4 and changes the ccsession model data; the sentence says no tier placement changes.

## C29 HISTORICAL
- Line: 52-55
- Quote: switched to another model); on 2026-11-30 `muse-ember-1.0` was such a model and was served for one user, which does not establish acceptance for every user; it joined Tier 4 on 2026-12-09 (issue 523), so it now has a tier fallback chain, while a named request for it has none because its 1,000,000 window is above every other Tier 4 slot. Agent files may name such a model
- Note: Dated 2026-11-30 and rewritten by commit 1 to say Ember joined Tier 4 on 2026-12-09.

## C30 FALSE-BY-B
- Line: 8
- Quote: **Packaged membership last changed:** 2026-11-30 (issue 926)
- Note: Commit 1 changed Tier 4 membership on 2026-12-09 (Muse Ember 1.0 joined), so the packaged membership was last changed on 2026-12-09; the bullet above it says so.

## C31 FALSE-BY-SCORES
- Line: 161
- Quote: Candidate (Tier 2)
- Note: Status cell of table 2a. MiMo-V2.6-Pro scores below the Tier 2 range of 35-55 (section 1).
- v5.0.2 values:
  - MiMo-V2.6-Pro Intelligence = 30 (v5-evidence.csv:198, https://artificialanalysis.ai/models/mimo-v2-6-pro)
- Source URLs: https://artificialanalysis.ai/models/mimo-v2-6-pro

## C32 FALSE-BY-SCORES
- Line: 165
- Quote: Candidate (Tier 3)
- Note: Status cell of table 2a. MiMo-V2.6-Flash scores below the Tier 3 range of 42-43 (section 1).
- v5.0.2 values:
  - MiMo-V2.6-Flash Intelligence = 27 (v5-evidence.csv:205, https://artificialanalysis.ai/models/mimo-v2-6-flash)
- Source URLs: https://artificialanalysis.ai/models/mimo-v2-6-flash

## C33 FALSE-BY-SCORES
- Line: 164
- Quote: Candidate (between Tier 2 and 3)
- Note: Status cell of table 2a (the section 3 row of GLM-5.3-Flash carries the same status). GLM-5.3-Flash scores below the Tier 3 range of 42-43 and the Tier 2 range of 35-55.
- v5.0.2 values:
  - GLM-5.3-Flash Intelligence = 28 (v5-evidence.csv:177, https://artificialanalysis.ai/models/glm-5-3-flash)
- Source URLs: https://artificialanalysis.ai/models/glm-5-3-flash

## C34 FALSE-BY-SCORES
- Line: 6
- Quote: (Muse Wonder rows: 2026-10-14)
- Note: Header bullet 'Scores and prices checked' (the quote is the parenthetical phrase left unchanged). No v4.3.2 table holds a Muse Wonder row any more: the Muse Wonder rows are v5.0.2 rows of table 2a read on 2026-12-09.
- v5.0.2 values:
  - Muse Wonder Full Intelligence = 50 (v5-evidence.csv:128, https://artificialanalysis.ai/models/muse-wonder-full)
  - Muse Wonder Intelligence = 44 (v5-evidence.csv:135, https://artificialanalysis.ai/models/muse-wonder)
- Source URLs: https://artificialanalysis.ai/models/muse-wonder-full; https://artificialanalysis.ai/models/muse-wonder

## C35 FALSE-BY-SCORES
- Line: 278-280
- Quote: 1. **Prune first.** Drop any model that a newer model from the same provider ties or beats on score while costing the same or less on input, cached input and output. Never tier a superseded model, not even as a fallback.
- Note: Rule 1 says never to tier a model that a newer model from the same provider ties or beats at the same or lower prices. On v5.0.2 GPT-6.2 Astra beats GPT-6 Astra and GPT-6.2 Sol beats GPT-6.1 Sol at the same or lower prices, while GPT-6 Astra and GPT-6.1 Sol stay in tiers.
- v5.0.2 values:
  - GPT-6.2 Astra Intelligence = 62 (v5-evidence.csv:2, https://artificialanalysis.ai/models/gpt-6-2-astra)
  - GPT-6.2 Astra input = 8.00 (v5-evidence.csv:5, https://artificialanalysis.ai/models/gpt-6-2-astra)
  - GPT-6.2 Astra cached input = 0.40 (v5-evidence.csv:6, https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol)
  - GPT-6.2 Astra output = 40.00 (v5-evidence.csv:7, https://artificialanalysis.ai/models/gpt-6-2-astra)
  - GPT-6 Astra Intelligence = 57 (v5-evidence.csv:16, https://artificialanalysis.ai/models/gpt-6-astra)
  - GPT-6 Astra input = 10.00 (v5-evidence.csv:19, https://artificialanalysis.ai/models/gpt-6-astra)
  - GPT-6 Astra cached input = 1.00 (v5-evidence.csv:20, https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol)
  - GPT-6 Astra output = 50.00 (v5-evidence.csv:21, https://artificialanalysis.ai/models/gpt-6-astra)
  - GPT-6.2 Sol Intelligence = 57 (v5-evidence.csv:9, https://artificialanalysis.ai/models/gpt-6-2-sol)
  - GPT-6.2 Sol input = 2.00 (v5-evidence.csv:12, https://artificialanalysis.ai/models/gpt-6-2-sol)
  - GPT-6.2 Sol cached input = 0.10 (v5-evidence.csv:13, https://artificialanalysis.ai/models/releases/comparisons/gpt-6-2-sol-vs-gpt-6-luna)
  - GPT-6.2 Sol output = 10.00 (v5-evidence.csv:14, https://artificialanalysis.ai/models/gpt-6-2-sol)
  - GPT-6.1 Sol Intelligence = 55 (v5-evidence.csv:23, https://artificialanalysis.ai/models/gpt-6-1-sol)
  - GPT-6.1 Sol input = 2.00 (v5-evidence.csv:26, https://artificialanalysis.ai/models/gpt-6-1-sol)
  - GPT-6.1 Sol cached input = 0.10 (v5-evidence.csv:27, https://artificialanalysis.ai/models/comparisons/gpt-6-1-sol-low-vs-deepseek-v4-pro)
  - GPT-6.1 Sol output = 10.00 (v5-evidence.csv:28, https://artificialanalysis.ai/models/gpt-6-1-sol)
- Source URLs: https://artificialanalysis.ai/models/gpt-6-2-astra; https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol; https://artificialanalysis.ai/models/gpt-6-astra; https://artificialanalysis.ai/models/gpt-6-2-sol; https://artificialanalysis.ai/models/releases/comparisons/gpt-6-2-sol-vs-gpt-6-luna; https://artificialanalysis.ai/models/gpt-6-1-sol; https://artificialanalysis.ai/models/comparisons/gpt-6-1-sol-low-vs-deepseek-v4-pro

## C36 FALSE-BY-SCORES
- Line: 281-282
- Quote: 2. **Drop dominated models.** Exclude a model when another model beats it on all three evals and costs less on all three token prices.
- Note: Rule 2 says to exclude a model that another model beats on all three evals at lower prices. On v5.0.2 Qwen 4 Max beats Grok 4.7 on all three evals at lower input, cached input and output prices, while Grok 4.7 stays in Tiers 2 and 4.
- v5.0.2 values:
  - Qwen 4 Max Intelligence = 43 (v5-evidence.csv:163, https://artificialanalysis.ai/models/qwen4-max)
  - Qwen 4 Max HLE-Diamond = 44.9 (v5-evidence.csv:164, https://artificialanalysis.ai/models/qwen4-max)
  - Qwen 4 Max Terminal-Bench 4.0 = 48.5 (v5-evidence.csv:165, https://artificialanalysis.ai/models/qwen4-max)
  - Qwen 4 Max input = 1.50 (v5-evidence.csv:166, https://artificialanalysis.ai/models/qwen4-max)
  - Qwen 4 Max cached input = 0.075 (v5-evidence.csv:167, https://artificialanalysis.ai/models/caching)
  - Qwen 4 Max output = 4.50 (v5-evidence.csv:168, https://artificialanalysis.ai/models/qwen4-max)
  - Grok 4.7 Intelligence = 35 (v5-evidence.csv:149, https://artificialanalysis.ai/models/grok-4-7)
  - Grok 4.7 HLE-Diamond = 23.2 (v5-evidence.csv:150, https://artificialanalysis.ai/models/grok-4-7)
  - Grok 4.7 Terminal-Bench 4.0 = 25.8 (v5-evidence.csv:151, https://artificialanalysis.ai/models/grok-4-7)
  - Grok 4.7 input = 2.00 (v5-evidence.csv:152, https://artificialanalysis.ai/models/grok-4-7)
  - Grok 4.7 cached input = 0.50 (v5-evidence.csv:153, https://artificialanalysis.ai/articles/benchmarking-grok-4-7)
  - Grok 4.7 output = 6.00 (v5-evidence.csv:154, https://artificialanalysis.ai/models/grok-4-7)
- Source URLs: https://artificialanalysis.ai/models/qwen4-max; https://artificialanalysis.ai/models/caching; https://artificialanalysis.ai/models/grok-4-7; https://artificialanalysis.ai/articles/benchmarking-grok-4-7

## C37 TRUE
- Line: 291-292
- Quote: 7. **Gateway first.** A model goes into a tier only when the company gateway serves it; until then it stays a Candidate.
- Note: A necessary condition: GPT-6.2 Sol and GPT-6.2 Astra are on the gateway but stay Candidates by decision, which the rule does not contradict.

## Summary

FALSE-BY-B: 2, FALSE-BY-SCORES: 26, HISTORICAL: 6, TRUE: 3

## Coverage list (every grep hit and claim-carrying cell of the final page)

- line 5: HISTORICAL: dated decision or deployment history (2026-10-28 to 2026-11-30), still true as history
- line 6: covered by C34
- line 7: HISTORICAL: dated decision or deployment history (2026-10-28 to 2026-11-30), still true as history
- line 8: covered by C30
- line 9: covered by C01
- line 10: HISTORICAL: dated decision or deployment history (2026-10-28 to 2026-11-30), still true as history
- line 11: HISTORICAL: dated decision or deployment history (2026-10-28 to 2026-11-30), still true as history
- line 12: HISTORICAL: dated decision or deployment history (2026-10-28 to 2026-11-30), still true as history
- line 13: HISTORICAL: dated decision or deployment history (2026-10-28 to 2026-11-30), still true as history
- line 14: HISTORICAL: dated decision or deployment history (2026-10-28 to 2026-11-30), still true as history
- line 16: HISTORICAL: dated decision or deployment history (2026-10-28 to 2026-11-30), still true as history
- line 19: HISTORICAL: dated decision or deployment history (2026-10-28 to 2026-11-30), still true as history
- line 20: HISTORICAL: dated decision or deployment history (2026-10-28 to 2026-11-30), still true as history
- line 22: HISTORICAL: dated decision or deployment history (2026-10-28 to 2026-11-30), still true as history
- line 27: TRUE: no claim: contents list
- line 28: TRUE: no claim: contents list
- line 29: TRUE: no claim: contents list
- line 30: TRUE: no claim: contents list
- line 31: TRUE: no claim: contents list
- line 32: TRUE: no claim: contents list
- line 33: TRUE: no claim: contents list
- line 37: TRUE: agent-file and failover policy text; no score or price claim
- line 44: TRUE: agent-file and failover policy text; no score or price claim
- line 52: covered by C29
- line 53: covered by C29
- line 54: covered by C29
- line 55: covered by C29
- line 56: covered by C28
- line 66: TRUE: agent-file and failover policy text; no score or price claim
- line 69: TRUE: agent-file and failover policy text; no score or price claim
- line 70: TRUE: agent-file and failover policy text; no score or price claim
- line 72: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 74: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 77: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 78: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 79: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 81: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 85: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 87: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 88: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 89: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 92: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 93: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 94: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 96: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 97: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 101: TRUE: tier row: Intelligence and Price cells recomputed from table 2a by Task 21 (t21-ranges.txt); membership, window and profile cells unchanged
- line 102: TRUE: tier row: Intelligence and Price cells recomputed from table 2a by Task 21 (t21-ranges.txt); membership, window and profile cells unchanged
- line 103: TRUE: tier row: Intelligence and Price cells recomputed from table 2a by Task 21 (t21-ranges.txt); membership, window and profile cells unchanged
- line 104: TRUE: tier row: Intelligence and Price cells recomputed from table 2a by Task 21 (t21-ranges.txt); membership, window and profile cells unchanged
- line 105: TRUE: tier row: Intelligence and Price cells recomputed from table 2a by Task 21 (t21-ranges.txt); membership, window and profile cells unchanged
- line 106: TRUE: tier row: Intelligence and Price cells recomputed from table 2a by Task 21 (t21-ranges.txt); membership, window and profile cells unchanged
- line 107: covered by C05
- line 109: covered by C02
- line 110: covered by C02
- line 111: covered by C02
- line 114: covered by C03
- line 115: covered by C03
- line 116: covered by C03
- line 119: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 120: covered by C04
- line 122: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 123: TRUE: configured windows, access rules and dated gateway observations; not scores
- line 125: TRUE: table 2a and 2b introductions written in Part A; values come from the evidence file
- line 130: covered by C08
- line 132: TRUE: table 2a and 2b introductions written in Part A; values come from the evidence file
- line 134: TRUE: table 2a and 2b introductions written in Part A; values come from the evidence file
- line 135: TRUE: table 2a and 2b introductions written in Part A; values come from the evidence file
- line 136: TRUE: table 2a and 2b introductions written in Part A; values come from the evidence file
- line 170: TRUE: table 2a and 2b introductions written in Part A; values come from the evidence file
- line 172: TRUE: table 2a and 2b introductions written in Part A; values come from the evidence file
- line 173: TRUE: table 2a and 2b introductions written in Part A; values come from the evidence file
- line 174: TRUE: table 2a and 2b introductions written in Part A; values come from the evidence file
- line 175: TRUE: table 2a and 2b introductions written in Part A; values come from the evidence file
- line 185: TRUE: section 3 introduction or table caption: same numbers as table 2a or 2b
- line 187: TRUE: section 3 introduction or table caption: same numbers as table 2a or 2b
- line 188: TRUE: section 3 introduction or table caption: same numbers as table 2a or 2b
- line 192: TRUE: section 3 introduction or table caption: same numbers as table 2a or 2b
- line 206: TRUE: section 3 introduction or table caption: same numbers as table 2a or 2b
- line 214: TRUE: section 3 introduction or table caption: same numbers as table 2a or 2b
- line 223: TRUE: section 3 introduction or table caption: same numbers as table 2a or 2b
- line 233: TRUE: section 3 introduction or table caption: same numbers as table 2a or 2b
- line 244: TRUE: section 3 introduction or table caption: same numbers as table 2a or 2b
- line 255: TRUE: The reasons below were decided on v4.3.2 numbers (Part A line)
- line 257: TRUE: The reasons below were decided on v4.3.2 numbers (Part A line)
- line 261: TRUE: owner-directed replacement, not a measured comparison
- line 262: TRUE: owner-directed replacement, not a measured comparison
- line 263: covered by C09
- line 264: covered by C10
- line 265: covered by C11
- line 266: covered by C12
- line 267: covered by C13
- line 268: covered by C14
- line 269: covered by C15
- line 270: covered by C16
- line 274: covered by C17
- line 276: TRUE: placement method or owner exception text; no score claim of its own
- line 278: covered by C35
- line 281: covered by C36
- line 283: TRUE: placement method or owner exception text; no score claim of its own
- line 284: TRUE: placement method or owner exception text; no score claim of its own
- line 285: TRUE: placement method or owner exception text; no score claim of its own
- line 286: covered by C18
- line 287: covered by C19
- line 288: covered by C19
- line 289: TRUE: placement method or owner exception text; no score claim of its own
- line 291: covered by C37
- line 294: covered by C20
- line 295: covered by C20
- line 298: TRUE: placement method or owner exception text; no score claim of its own
- line 299: covered by C21
- line 303: TRUE: update procedure, no score claim
- line 305: TRUE: update procedure, no score claim
- line 306: TRUE: update procedure, no score claim
- line 307: TRUE: update procedure, no score claim
- line 308: TRUE: update procedure, no score claim
- line 309: TRUE: update procedure, no score claim
- line 313: TRUE: update procedure, no score claim
- line 315: TRUE: column definition or footnote, no claim contradicted by v5.0.2
- line 317: TRUE: column definition or footnote, no claim contradicted by v5.0.2
- line 318: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 319: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 320: TRUE: column definition or footnote, no claim contradicted by v5.0.2
- line 322: TRUE: column definition or footnote, no claim contradicted by v5.0.2
- line 323: TRUE: column definition or footnote, no claim contradicted by v5.0.2
- line 324: TRUE: column definition or footnote, no claim contradicted by v5.0.2
- line 325: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 331: TRUE: column definition or footnote, no claim contradicted by v5.0.2
- line 337: covered by C22
- line 338: covered by C22
- line 339: TRUE: column definition or footnote, no claim contradicted by v5.0.2
- line 341: covered by C23
- line 343: covered by C24
- line 344: TRUE: column definition or footnote, no claim contradicted by v5.0.2
- line 345: covered by C25
- line 349: covered by C25
- line 350: covered by C25
- line 351: covered by C26
- line 353: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 354: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 355: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 356: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 357: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 358: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 359: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 360: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 361: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 362: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 363: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 364: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 365: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 366: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 367: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 368: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 369: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 370: TRUE: footnote or definition written in Part A; values and URLs match the evidence file
- line 371: covered by C27
- line 372: covered by C27
- line 373: covered by C27
