e41908ccba87eefe4d13545c90f346857c1c2f94
Review one task for spec compliance.

Task brief: 
## Task 23: Write the false-sentence worksheet

Covers: REQ-13

Depends on: Task 20, Task 21

Write ./artifacts/false-sentences.md. Find candidates mechanically on the final MODEL-TIERS.md: grep -nE '[0-9]|outscor|beat|higher|lower|cheaper|match|lose|ties|half' on non-table lines plus the "Why" cells of section 4, and flag every number in prose that does not also appear in a table cell. Put each candidate in one class: TRUE, FALSE-BY-SCORES, FALSE-BY-B, or HISTORICAL (dated and still true as history). For each FALSE-BY-SCORES sentence record the line, the quote word for word, the contradicting v5.0.2 values and the source URL; those sentences stay unchanged in the page. Expected candidates at 8ba750f63: :105-107 (both Tier 1a models outscore Tier 0), :114-116 ("scores 52"), :214, :219 and :221 (section 4 comparisons), :220 ("GPT-6 Luna scores 38.1 vs 29.2"), :237 ($7.62 vs $5.98), :245-247 and :297-299 (Haiku "unscored"), :287 (footnote [f]), the section 1 Tier 4 cell near :103, and the last sentence of the :46-52 paragraph; the real line numbers shift after the edits, so use the final file.

Acceptance criteria (ids T23.AC1 to T23.AC2):
- T23.AC1: The file lists every candidate with a class; every FALSE-BY-SCORES entry has line, quote, v5.0.2 values and URL.
- T23.AC2: git diff of MODEL-TIERS.md against HEAD shows no FALSE-BY-SCORES sentence edited.
Global constraints: 
## Constraints

- The requirements are REQ-01 to REQ-14 and the corrections COR-1 to COR-5 in ./source.md. Each task has a Covers line naming the ids it delivers. Where a requirement and a correction differ, the correction wins: no CCSESSION_MODELS_REFRESH on the models.py commands; compare pgrep output for local-gateway-alias-proxy.py before and after; key from LITELLM_API_KEY through stdin with one retry using ANTHROPIC_AUTH_TOKEN on HTTP 401; max_tokens 64 in the completion call; read the proxy log only after curl returns.
- "./artifacts/" in this plan always means the artifacts folder of this package (the package folder under .dev/tasks/ that holds this plan). It is staged with git add .dev/tasks like the rest of the package.
- The folder .dev/brainstorms/20261208-ember-tier4-model-tiers-v5/ (the long requirements and design files) is local and untracked; it is never committed and the pull request text never depends on it. ./source.md carries every requirement the tasks need.
- Line numbers below are as of commit 8ba750f63 and may drift. Re-read a file before editing it.
- No code change: models.py, local-gateway-alias-proxy.py and ccsession are not edited. No other tier, window or model changes. GPT-6.2 Sol and GPT-6.2 Astra stay unplaced. Do not write suggested tier changes or recommendations to remove or replace a model.
- Nothing under ~/.claude is written, the Coder repo is not changed, and port 4078 (the shared proxy) is never contacted. Nothing under .claude/ is edited by hand (it is gitignored output of make sync-dev); never stage .claude/. Stage named paths plus git add .dev/tasks.
- A key or token is never printed, passed as a command argument, or saved in a file or log. Keys go in through stdin.
- Write plain English. No em dashes and no en dashes in any file this plan writes. A quote copied from a web page into the evidence file keeps its words but any dash character in it is replaced by a plain hyphen and the row notes "normalized".
- Date rule: the work started on 2026-12-08 UTC and ran past midnight. The ccsession data version is the UTC date on which Task 2 runs (date -u +%F) plus .1, and later tasks call it "the Task 2 version". Wherever this plan writes a date for "when Ember joined Tier 4", use the date part of that same version. If the run crosses UTC midnight again between Task 2 and commit 1, the Task 2 version stands; it only has to be higher than the versions already published.
- The baseline full-suite run on the clean HEAD (8ba750f63) had 19 failed and 11 errors (30 ids, listed in ./artifacts/baseline-summary.txt after Task 1). "No test that passed before may fail" is measured against the tests that passed in that run. The baseline ran without the gitignored .claude/ copies; later full runs have them (made by make sync-dev in Task 13), and the compare report lists any id that changes result because of that.
- The installed copy of MODEL-TIERS.md under ~/.claude changed during the work (23:22:36Z on 2026-12-08) and is a cross-check only; ./artifacts/earlier-read-values.csv holds the numbers read from it before it changed. Every number written to the repo comes from a fresh Artificial Analysis page read.
- Host-state preconditions, checked where used and never assumed: /etc/aidev02/aienv.d/defaults.sh holds T4Model04, T4Model04_WINDOW and T4_WINDOW; CCSESSION_GATEWAY_URL is set and is not the shared shim on 4078; LITELLM_API_KEY is set; the gateway serves muse-ember-1.0; the Artificial Analysis pages show Intelligence Index v5.0.2. Each failure has a stop path in the task that needs it (BLOCKED comment, no PR).
- Accepted risk: no test guards MODEL-TIERS.md (only tests/unit/test_cli_install.py:168 mentions its name), so the table checker of Task 22 is the only gate for Part A numbers.
- Commit order is fixed: commit 1 is Part B (Tasks 2 to 13), commit 2 is Part A (Tasks 14 to 27). The pull request is opened only with /sc:pr-submit --monitor 3 against base integration on IronbellyOrg/IronClaude, never merged, and only if the proof in Task 12 passed.
Start sha: e41908ccba87eefe4d13545c90f346857c1c2f94
Diff against the start snapshot: 
Reviewed tree: 461f4d5214902a9017cdabeea89edeea6a3143ef   (start tree: e41908ccba87eefe4d13545c90f346857c1c2f94)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t23-unedited-check.txt
M	src/superclaude/skills/ccsession-tag/MODEL-TIERS.md

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md (15758 bytes)
(large file: its diff against the start snapshot follows; read the file at the path above for full context)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md
@@ -0,0 +1,198 @@
+# False-sentence worksheet (Task 23)
+
+Page: src/superclaude/skills/ccsession-tag/MODEL-TIERS.md as of the final tree (line numbers are of that file).
+Method: `grep -nE '[0-9]|outscor|beat|higher|lower|cheaper|match|lose|ties|half'` over the non-table lines, plus the Why cells of section 4 and the table cells that carry a claim; every number in prose that is not also a table cell was flagged.
+Classes: TRUE, FALSE-BY-SCORES (false on the v5.0.2 numbers), FALSE-BY-B (made false by commit 1, Part B), HISTORICAL (dated and still true as history).
+Sentences marked FALSE-BY-SCORES or FALSE-BY-B stay word for word in the page; they are listed here and in the pull request description.
+
+## C01 FALSE-BY-SCORES
+- Line: 9
+- Quote: `qwen4-max` replaces `Qwen3.8-max`, in the same positions. New scores and prices are Not known yet.
+- Note: GLM 5.4 scores 42 and Qwen 4 Max 43 on v5.0.2 (table 2a), so their scores and prices are known now.
+- Source URLs: https://artificialanalysis.ai/models/glm-5-4; https://artificialanalysis.ai/models/qwen4-max
+
+## C02 FALSE-BY-SCORES
+- Line: 109-111
+- Quote: **Note on Tier 0 versus Tier 1a.** Tier 0 is a price category, not a capability step: Opus 5.5 and Sonnet 5.5 outscore both Tier 0 models on overall intelligence. Tier 0 is kept for the cases where its specific strengths (Fable's HLE score, Astra's terminal score) are worth 2.5-5x the price.
+- Note: Sonnet 5.5 scores 55 and GPT-6 Astra 57, so Sonnet 5.5 does not outscore both Tier 0 models (Opus 5.5 59 does; Claude Fable 5.1 scores 49). Claude Fable 5.1 HLE-Diamond is 60.1 against 67.9 for Opus 5.5, and GPT-6 Astra Terminal-Bench 4.0 is 59.1 against 59.6 (Opus 5.5) and 63.6 (Sonnet 5.5), so neither named strength is the top value now.
+- Source URLs: https://artificialanalysis.ai/models/claude-opus-5-5; https://artificialanalysis.ai/models/claude-sonnet-5-5; https://artificialanalysis.ai/models/claude-fable-5-1; https://artificialanalysis.ai/models/gpt-6-astra
+
+## C03 FALSE-BY-SCORES
+- Line: 113-116
+- Quote: **Candidates not yet placed** (scored, would fit, but not served by the company gateway on 2026-10-14): Xiaomi MiMo-V2.6-Pro (Tier 2 fit), Z AI GLM-5.3-Flash and DeepSeek V4.1 Flash (a budget-strong band between Tier 2 and Tier 3), Xiaomi MiMo-V2.6-Flash (Tier 3 fit), Google Gemini 4 Argon (Tier 1 watchlist, limited access). See section 2.
+- Note: The fit judgements were made on v4.3.2 scores. On v5.0.2 MiMo-V2.6-Pro scores 30, GLM-5.3-Flash 28 and MiMo-V2.6-Flash 27, below the Tier 2 range (35-55) and the Tier 3 range (42-43) of section 1; DeepSeek V4.1 Flash has no v5.0.2 score. The gateway date in the sentence is historical and still true.
+- Source URLs: https://artificialanalysis.ai/models/mimo-v2-6-pro; https://artificialanalysis.ai/models/glm-5-3-flash; https://artificialanalysis.ai/models/mimo-v2-6-flash; https://artificialanalysis.ai/models/deepseek-v4-1-flash
+
+## C04 FALSE-BY-SCORES
+- Line: 120
+- Quote: and 2b rather than Tier 1b even though it scores 52.
+- Note: Muse Wonder scores 44 on v5.0.2 (52 was the v4.3.2 value), below the Tier 1b range of 50-55.
+- Source URLs: https://artificialanalysis.ai/models/muse-wonder
+
+## C05 FALSE-BY-SCORES
+- Line: 107
+- Quote: Claude Haiku 5.5 (`claude-haiku-5-5`, unscored, placed by the owner)
+- Note: The Tier 4 Models cell (section 1; the quote is the phrase of that cell, the Intelligence and Price cells of the row were recomputed by Task 21). Claude Haiku 5.5 scores 37 on v5.0.2 (table 2a). The word unscored is no longer true; the owner placement stays.
+- Source URLs: https://artificialanalysis.ai/models/claude-haiku-5-5
+
+## C06 FALSE-BY-SCORES
+- Line: 127
+- Quote: Historical scored models are ordered by intelligence; unscored replacements follow them. Status:
+- Note: Table 2a has no unscored replacements: GLM 5.4 (42) and Qwen 4 Max (43) are scored and sit inside the order.
+- Source URLs: https://artificialanalysis.ai/models/glm-5-4; https://artificialanalysis.ai/models/qwen4-max
+
+## C07 FALSE-BY-SCORES
+- Line: 128-129
+- Quote: **Tier N** names packaged membership, not proof of the deployed workspace slots. **Candidate** waits on gateway access, **Removed** is superseded in the package, **Excluded** lost the score/price comparison.
+- Note: Table 2a holds GPT-6.2 Sol (57) and GPT-6.2 Astra (62) as Candidate (not placed), and the gateway list read on 2026-12-09 (./artifacts/gateway-models.txt) shows both ids served, so a Candidate no longer only waits on gateway access. They stay unplaced by decision, not for lack of access.
+- Source URLs: https://artificialanalysis.ai/models/gpt-6-2-sol; https://artificialanalysis.ai/models/gpt-6-2-astra; gateway model list of 2026-12-09 (GET /v1/models)
+
+## C08 HISTORICAL
+- Line: 130
+- Quote: Gateway is the historical 2026-10-14 observation except replacement rows [i], dated 2026-11-30.
+- Note: True for the Gateway cells of table 2b (copied from the old page). Table 2a has its own Gateway sentence, dated 2026-12-09.
+
+## C09 FALSE-BY-SCORES
+- Line: 263
+- Quote: | GPT-6 Sol | Removed | GPT-6.1 Sol scores higher on every eval at the same input and output price and half the cached-input price ($0.72 vs $1.05 per AA task). |
+- Note: On v5.0.2 GPT-6 Sol costs $2.47 per task and GPT-6.1 Sol $1.27 (not $1.05 and $0.72); AA prints no cached-input dollar value for GPT-6 Sol, so half the cached-input price is not shown. The scores (44 against 55) and the equal $2.00 / $10.00 prices still support the first part.
+- Source URLs: https://artificialanalysis.ai/models/gpt-6-sol; https://artificialanalysis.ai/models/gpt-6-1-sol
+
+## C10 HISTORICAL
+- Line: 264
+- Quote: | GPT-5.6 Sol | Removed | Beaten by GPT-6.1 Sol on intelligence and terminal score at half the price or less on every token type. |
+- Note: Decided on v4.3.2 numbers; GPT-5.6 Sol has no v5.0.2 score and stays in table 2b.
+
+## C11 TRUE
+- Line: 265
+- Quote: | GPT-5.6 Terra | Removed | Lower scores than GPT-6.1 Sol and a higher output price. |
+- Note: v5.0.2: GPT-5.6 Terra 32 against GPT-6.1 Sol 55, output $12.00 against $10.00.
+
+## C12 FALSE-BY-SCORES
+- Line: 266
+- Quote: | GPT-5.6 Luna | Removed | Same model line as GPT-6 Luna, which matches its intelligence at half the input and under half the output price. |
+- Note: On v5.0.2 GPT-6 Luna scores 28 and GPT-5.6 Luna 24, so Luna does not just match: it leads by 4 (HLE-Diamond 22.2 against 20.9, Terminal-Bench 4.0 12.6 against 11.6). The price half of the sentence holds (input $0.10 against $0.20, output $0.50 against $1.20).
+- Source URLs: https://artificialanalysis.ai/models/gpt-6-luna; https://artificialanalysis.ai/models/gpt-5-6-luna
+
+## C13 HISTORICAL
+- Line: 267
+- Quote: | Claude Opus 4.8, 4.7 | Removed | Opus 5.5 scores far higher and is cheaper on every token type. |
+- Note: Decided on v4.3.2 numbers; Opus 4.8 and 4.7 have no v5.0.2 score and stay in table 2b. The price comparison ($4.00 / $0.20 / $20.00 against $5.00 / $0.50 / $25.00) still holds.
+
+## C14 HISTORICAL
+- Line: 268
+- Quote: | Claude Haiku 4.5 | Excluded | Against GPT-6 Luna it costs 10x more on every token type and loses all three evals; GLM-5.3-Flash also beats it on all three and is cheaper. |
+- Note: Decided on v4.3.2 numbers; Claude Haiku 4.5 (reasoning) stays in table 2b (see part-a-stop.md).
+
+## C15 FALSE-BY-SCORES
+- Line: 269
+- Quote: | MiniMax M3 | Excluded | GPT-6 Luna scores 38.1 vs 29.2 and is cheaper on every token type. |
+- Note: On v5.0.2 GPT-6 Luna scores 28 and MiniMax M3 19, not 38.1 and 29.2. The conclusion (Luna scores higher and is cheaper on every token type) still holds.
+- Source URLs: https://artificialanalysis.ai/models/gpt-6-luna; https://artificialanalysis.ai/models/minimax-m3
+
+## C16 FALSE-BY-SCORES
+- Line: 270
+- Quote: | Step 5 Preview, Kimi K3 | Excluded | MiMo-V2.6-Pro beats both on all three evals and is cheaper on every token type. |
+- Note: On v5.0.2 MiMo-V2.6-Pro HLE-Diamond is 15.2 against 24.3 (Step 5 Preview) and 26.9 (Kimi K3, Low effort), so it does not beat both on all three evals; Intelligence 30 against 29 and 17 and Terminal-Bench 4.0 34.8 against 33.3 and 12.6 do favour it.
+- Source URLs: https://artificialanalysis.ai/models/mimo-v2-6-pro; https://artificialanalysis.ai/models/step-5-preview; https://artificialanalysis.ai/models/kimi-k3
+
+## C17 FALSE-BY-SCORES
+- Line: 274
+- Quote: the issue 926 pair is the explicit unscored owner-directed exception below.
+- Note: GLM 5.4 (42) and Qwen 4 Max (43) now have v5.0.2 scores, so the pair is no longer unscored on this page.
+- Source URLs: https://artificialanalysis.ai/models/glm-5-4; https://artificialanalysis.ai/models/qwen4-max
+
+## C18 FALSE-BY-SCORES
+- Line: 286
+- Quote: rates can cost more per task (Sonnet 5.5 at $7.62 vs Opus 5.5 at $5.98).
+- Note: On v5.0.2 the per-task costs are $10.02 for Sonnet 5.5 and $10.04 for Opus 5.5, so the example no longer shows the lower-rate model costing more.
+- Source URLs: https://artificialanalysis.ai/models/claude-sonnet-5-5; https://artificialanalysis.ai/models/claude-opus-5-5
+
+## C19 TRUE
+- Line: 287-288
+- Quote: 5. **Tier 0 is a price category.** It holds the $10 / $50 premium models, even where a Tier 1 model scores higher overall.
+- Note: v5.0.2: Opus 5.5 (59) scores higher than both Tier 0 models (GPT-6 Astra 57, Claude Fable 5.1 49).
+
+## C20 FALSE-BY-SCORES
+- Line: 294-296
+- Quote: **Owner exception: Claude Haiku 5.5.** Claude Haiku 5.5 (`claude-haiku-5-5`) is in Tier 4 by the owner's instruction (2026-11-10, confirmed 2026-11-12), which overrides rules 1 and 2 above: they would hold an unscored model back. Its status is "unscored". No score is invented for it; score it and revisit.
+- Note: Claude Haiku 5.5 scores 37 on v5.0.2, so its status is no longer unscored and a score now exists (the owner placement itself is unchanged).
+- Source URLs: https://artificialanalysis.ai/models/claude-haiku-5-5
+
+## C21 FALSE-BY-SCORES
+- Line: 299-301
+- Quote: `glm-5.4` and `qwen4-max` in their predecessors' positions in Tiers 2/2b/3. Placement is unscored, not inferred from the old models' scores or prices. Tiny direct responses establish only the reported IDs, not a quality comparison or maximum context. New measurements remain Not known yet.
+- Note: GLM 5.4 scores 42 and Qwen 4 Max 43 on v5.0.2, so new measurements exist and are no longer Not known yet.
+- Source URLs: https://artificialanalysis.ai/models/glm-5-4; https://artificialanalysis.ai/models/qwen4-max
+
+## C22 FALSE-BY-SCORES
+- Line: 337-338
+- Quote: - **[b]** Gemini 4 Argon access is limited; prices are announced introductory rates that Google says will rise to $4 input / $20 output.
+- Note: Table 2a shows Gemini 4 Argon at $4.00 input and $20.00 output (the page prints these as its price), the rates the sentence says Google will raise to, so the introductory-rate wording no longer matches the row.
+- Source URLs: https://artificialanalysis.ai/models/gemini-4-argon
+
+## C23 FALSE-BY-SCORES
+- Line: 340-341
+- Quote: - **[d]** Qwen prices are US (Virginia) rates with implicit caching. International (Singapore) rates are $2.00 / $0.25 / $6.00.
+- Note: Table 2a shows Qwen3.8 Max at $2.00 / $0.25 / $6.00, equal to the international rates in the sentence; AA prints one rate and does not label it US or international.
+- Source URLs: https://artificialanalysis.ai/models/qwen3-8-max
+
+## C24 FALSE-BY-SCORES
+- Line: 343
+- Quote: - **[f]** GPT-6 Luna's index was updated to 38.1 from an earlier 37.3.
+- Note: The sentence has no date or version and sits on the GPT-6 Luna row, whose v5.0.2 score is 28 (table 2a), not 38.1.
+- Source URLs: https://artificialanalysis.ai/models/gpt-6-luna
+
+## C25 FALSE-BY-SCORES
+- Line: 345-350
+- Quote: - **[h]** Muse Wonder rows checked 2026-10-14. Intelligence, HLE and Terminal-Bench from Artificial Analysis (HLE published as whole numbers; Terminal-Bench decimals from Meta's launch table, labelled as AA-run). Muse Wonder Full has no public API or per-token price; both Muse Wonder models are covered by the Muse Code subscription. Muse Wonder's listed prices are Meta's public API rates, shown for comparison only. Gateway ids: `muse-wonder-full-1.0`, `muse-wonder-1.0` (each also has a `-contributor` copy). Both have 1M context.
+- Note: The Muse Wonder rows of table 2a were read from the Artificial Analysis pages on 2026-12-09, not checked on 2026-10-14. HLE-Diamond is published with a decimal now (Wonder Full 48.5, Wonder 39.0, not whole numbers), and Terminal-Bench 4.0 is the 4.0 line of the AA model page (Wonder Full 57.1, Wonder 52.0), not Meta's launch table. Intelligence is 50 (Wonder Full) and 44 (Wonder).
+- Source URLs: https://artificialanalysis.ai/models/muse-wonder-full; https://artificialanalysis.ai/models/muse-wonder
+
+## C26 HISTORICAL
+- Line: 351-352
+- Quote: - **[i]** GLM 5.4 / Qwen 4 Max observations date to 2026-11-30. HTTP 200 and matching response IDs are not provider-identity, discovery, quality or backend-window proof; maximum context is UNVERIFIED.
+- Note: Dated 2026-11-30 and still true as history.
+
+## C27 FALSE-BY-SCORES
+- Line: 371-373
+- Quote: - **Unscored:** `glm-5.4`, `qwen4-max`, `claude-haiku-5-5` and `gpt-6.1-terra` have no scores or prices on this page yet. Claude Haiku 5.5 sits in Tier 4 by the owner's decision of 2026-11-10, confirmed 2026-11-12 (an owner exception to placement rules 1 and 2, which would hold an unscored model back; see section 5); score it and revisit. Claude Haiku 4.5 stays Excluded in section 4.
+- Note: All four have v5.0.2 scores and prices in table 2a: GLM 5.4 42, Qwen 4 Max 43, Claude Haiku 5.5 37, GPT-6.1 Terra 51.
+- Source URLs: https://artificialanalysis.ai/models/glm-5-4; https://artificialanalysis.ai/models/qwen4-max; https://artificialanalysis.ai/models/claude-haiku-5-5; https://artificialanalysis.ai/models/gpt-6-1-terra
+
+## C28 FALSE-BY-B
+- Line: 56
+- Quote: (owner decision of 2026-11-30). No tier placement, window or runtime access rule changes here.
+- Note: Commit 1 of this pull request (issue 523) places Muse Ember 1.0 in Tier 4 and changes the ccsession model data; the sentence says no tier placement changes.
+
+## C29 HISTORICAL
+- Line: 52-55
+- Quote: switched to another model); on 2026-11-30 `muse-ember-1.0` was such a model and was served for one user, which does not establish acceptance for every user; it joined Tier 4 on 2026-12-09 (issue 523), so it now has a tier fallback chain, while a named request for it has none because its 1,000,000 window is above every other Tier 4 slot. Agent files may name such a model
+- Note: Dated 2026-11-30 and rewritten by commit 1 to say Ember joined Tier 4 on 2026-12-09.
+
+## C30 FALSE-BY-B
+- Line: 8
+- Quote: **Packaged membership last changed:** 2026-11-30 (issue 926)
+- Note: Commit 1 of this pull request (issue 523) changed Tier 4 membership on 2026-12-09 (Muse Ember 1.0 joined), so the packaged membership was last changed on 2026-12-09; the bullet above it says so.
+
+## C31 FALSE-BY-SCORES
+- Line: 161
+- Quote: Candidate (Tier 2)
+- Note: Status cell of table 2a. MiMo-V2.6-Pro scores 30 on v5.0.2, below the Tier 2 range of 35-55 (section 1).
+- Source URLs: https://artificialanalysis.ai/models/mimo-v2-6-pro
+
+## C32 FALSE-BY-SCORES
+- Line: 165
+- Quote: Candidate (Tier 3)
+- Note: Status cell of table 2a. MiMo-V2.6-Flash scores 27 on v5.0.2, below the Tier 3 range of 42-43 (section 1).
+- Source URLs: https://artificialanalysis.ai/models/mimo-v2-6-flash
+
+## C33 FALSE-BY-SCORES
+- Line: 164
+- Quote: Candidate (between Tier 2 and 3)
+- Note: Status cell of table 2a (the section 3 row of GLM-5.3-Flash carries the same status). GLM-5.3-Flash scores 28 on v5.0.2, below the Tier 3 range of 42-43 and the Tier 2 range of 35-55.
+- Source URLs: https://artificialanalysis.ai/models/glm-5-3-flash
+
+## Summary
+
+FALSE-BY-B: 2, FALSE-BY-SCORES: 23, HISTORICAL: 6, TRUE: 2
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t23-unedited-check.txt (1069 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t23-unedited-check.txt
@@ -0,0 +1,26 @@
+C01 FALSE-BY-SCORES unchanged since HEAD
+C02 FALSE-BY-SCORES unchanged since HEAD
+C03 FALSE-BY-SCORES unchanged since HEAD
+C04 FALSE-BY-SCORES unchanged since HEAD
+C05 FALSE-BY-SCORES unchanged since HEAD
+C06 FALSE-BY-SCORES unchanged since HEAD
+C07 FALSE-BY-SCORES unchanged since HEAD
+C09 FALSE-BY-SCORES unchanged since HEAD
+C12 FALSE-BY-SCORES unchanged since HEAD
+C15 FALSE-BY-SCORES unchanged since HEAD
+C16 FALSE-BY-SCORES unchanged since HEAD
+C17 FALSE-BY-SCORES unchanged since HEAD
+C18 FALSE-BY-SCORES unchanged since HEAD
+C20 FALSE-BY-SCORES unchanged since HEAD
+C21 FALSE-BY-SCORES unchanged since HEAD
+C22 FALSE-BY-SCORES unchanged since HEAD
+C23 FALSE-BY-SCORES unchanged since HEAD
+C24 FALSE-BY-SCORES unchanged since HEAD
+C25 FALSE-BY-SCORES unchanged since HEAD
+C27 FALSE-BY-SCORES unchanged since HEAD
+C28 FALSE-BY-B unchanged since HEAD
+C30 FALSE-BY-B unchanged since HEAD
+C31 FALSE-BY-SCORES unchanged since HEAD
+C32 FALSE-BY-SCORES unchanged since HEAD
+C33 FALSE-BY-SCORES unchanged since HEAD
+25 false-sentence quotes checked, 0 edited since HEAD
--- M src/superclaude/skills/ccsession-tag/MODEL-TIERS.md (29668 bytes)
(large file: its diff against the start snapshot follows; read the file at the path above for full context)
@@ -169,9 +169,10 @@ against the gateway model list read on 2026-12-09 (`GET /v1/models`).
 
 ### 2b. Older scores, Intelligence Index v4.3.2 (not found on v5)
 
-These models have no v5.0.2 score on their Artificial Analysis pages, so their numbers stay as read earlier on
-v4.3.2. They are not comparable with table 2a: Artificial Analysis publishes no conversion between the two
-versions.
+These models have no Intelligence Index score that their Artificial Analysis pages show for v5.0.2 (Claude Haiku 4.5
+(reasoning) shows a score of 7 without naming the index version, and DeepSeek V4.1 Flash shows no score but other
+values; both are recorded in `part-a-stop.md` of the work package), so their numbers stay as read earlier on v4.3.2. They
+are not comparable with table 2a: Artificial Analysis publishes no conversion between the two versions.
 
 | Model | Provider | Status | Intelligence | HLE % | Terminal-Bench 4.0 % | Input | Cached input | Output | AA $/task | Gateway |
 |---|---|---|---|---|---|---|---|---|---|---|
@@ -364,7 +365,8 @@ Footnotes:
   Terminal-Bench 4.1 line. The gateway lists `gpt-6.2-sol`.
 - **[l]** GPT-6.2 Astra (`gpt-6.2-astra`), a Candidate (not placed). Artificial Analysis page
   https://artificialanalysis.ai/models/gpt-6-2-astra, read 2026-12-09 at Max effort. Prices $8.00 input, $0.40 cached
-  input and $40.00 output (20% below GPT-6 Astra; same AA article as [k]). The Terminal-Bench 4.0 line (64.1) is
+  input and $40.00 output (input and output are 20% below GPT-6 Astra and cached input is $0.40 against $1.00; same AA
+  article as [k]). The Terminal-Bench 4.0 line (64.1) is
   used; the page also lists Terminal-Bench 4.1 (64.6). The gateway lists `gpt-6.2-astra`.
 - **Unscored:** `glm-5.4`, `qwen4-max`, `claude-haiku-5-5` and `gpt-6.1-terra` have no scores or prices on this page yet. Claude Haiku 5.5 sits in
   Tier 4 by the owner's decision of 2026-11-10, confirmed 2026-11-12 (an owner exception to placement rules 1
Delta diff from the previous reviewed tree (empty on the first review): @@ -169,9 +169,10 @@ against the gateway model list read on 2026-12-09 (`GET /v1/models`).
 
 ### 2b. Older scores, Intelligence Index v4.3.2 (not found on v5)
 
-These models have no v5.0.2 score on their Artificial Analysis pages, so their numbers stay as read earlier on
-v4.3.2. They are not comparable with table 2a: Artificial Analysis publishes no conversion between the two
-versions.
+These models have no Intelligence Index score that their Artificial Analysis pages show for v5.0.2 (Claude Haiku 4.5
+(reasoning) shows a score of 7 without naming the index version, and DeepSeek V4.1 Flash shows no score but other
+values; both are recorded in `part-a-stop.md` of the work package), so their numbers stay as read earlier on v4.3.2. They
+are not comparable with table 2a: Artificial Analysis publishes no conversion between the two versions.
 
 | Model | Provider | Status | Intelligence | HLE % | Terminal-Bench 4.0 % | Input | Cached input | Output | AA $/task | Gateway |
 |---|---|---|---|---|---|---|---|---|---|---|
@@ -364,7 +365,8 @@ Footnotes:
   Terminal-Bench 4.1 line. The gateway lists `gpt-6.2-sol`.
 - **[l]** GPT-6.2 Astra (`gpt-6.2-astra`), a Candidate (not placed). Artificial Analysis page
   https://artificialanalysis.ai/models/gpt-6-2-astra, read 2026-12-09 at Max effort. Prices $8.00 input, $0.40 cached
-  input and $40.00 output (20% below GPT-6 Astra; same AA article as [k]). The Terminal-Bench 4.0 line (64.1) is
+  input and $40.00 output (input and output are 20% below GPT-6 Astra and cached input is $0.40 against $1.00; same AA
+  article as [k]). The Terminal-Bench 4.0 line (64.1) is
   used; the page also lists Terminal-Bench 4.1 (64.6). The gateway lists `gpt-6.2-astra`.
 - **Unscored:** `glm-5.4`, `qwen4-max`, `claude-haiku-5-5` and `gpt-6.1-terra` have no scores or prices on this page yet. Claude Haiku 5.5 sits in
   Tier 4 by the owner's decision of 2026-11-10, confirmed 2026-11-12 (an owner exception to placement rules 1
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T23.AC1 at=src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:8 anchor="The file lists every candidate with a class" chk=y,n,n,n family=missing-candidate fix=add an entry for the Packaged membership last changed date as FALSE-BY-B first=A1 origin=new: line 8 says membership last changed 2026-11-30 but commit 1 placed Ember in Tier 4 on 2026-12-09.
F1.2 sev=blocking trigger=B1 ac=T23.AC1 at=src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:161,164,165,252 anchor="The file lists every candidate with a class" chk=y,n,n,n family=missing-candidate fix=add entries for the Status cells Candidate (Tier 2), Candidate (Tier 3) and Candidate (between Tier 2 and 3) first=A1 origin=new: table cells that carry a fit claim contradicted by the v5.0.2 scores are not listed.
F1.3 sev=blocking trigger=B1 ac=T23.AC1 at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md:144-148 anchor="The file lists every candidate with a class" chk=y,n,n,n family=incomplete-entry fix=extend C25 to the whole footnote h and add the contradicting values first=A1 origin=new: C25 quotes only the first line of footnote h.
F1.4 sev=blocking trigger=B1 ac=T23.AC1 at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md:44-48 anchor="The file lists every candidate with a class" chk=y,n,n,n family=incomplete-entry fix=give C07 v5.0.2 values and AA URLs and merge C08 first=A1 origin=new: C07 has no v5.0.2 values or URL and overlaps C08.
F1.5 sev=blocking trigger=B2 ac=T23.AC1 at=src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:163 anchor=src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:163 chk=n,y,n,n family=misclass fix=reclassify C24 as FALSE-BY-SCORES with the Luna value 28 first=A1 origin=new: footnote f is classed HISTORICAL but is attached to a row whose score is 28.
F1.6 sev=blocking trigger=B2 ac=T23.AC1 at=src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:163,166 anchor=src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:163 chk=n,y,n,n family=misclass fix=reclassify C12 as FALSE-BY-SCORES first=A1 origin=new: the sentence says Luna matches the intelligence of GPT-5.6 Luna; v5.0.2 shows 28 against 24.
F1.7 sev=blocking trigger=B1 ac=T23.AC1 at=src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:367 anchor="The file lists every candidate with a class" chk=y,n,n,n family=missing-candidate fix=correct footnote l so the 20 percent applies to input and output only first=A1 origin=new: footnote l says the three prices are 20 percent below GPT-6 Astra; cached input is 60 percent below.
F1.8 sev=blocking trigger=B2 ac=T23.AC2 at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md:32-36 anchor=HEAD src/superclaude/skills/ccsession-tag/MODEL-TIERS.md line 105 chk=n,y,n,n family=evidence-precision fix=quote only the Models cell phrase in C05 first=A1 origin=new: the C05 quote is the whole Tier 4 row, which is not found at HEAD.
F1.9 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md:115-119 anchor=src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:294-295 chk=n,y,n,n family=nit fix=C20 line range and trailing space first=A1 origin=new: C20 lists lines 294-296 but the quote ends at line 295.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md: all entries C01 to C33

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
