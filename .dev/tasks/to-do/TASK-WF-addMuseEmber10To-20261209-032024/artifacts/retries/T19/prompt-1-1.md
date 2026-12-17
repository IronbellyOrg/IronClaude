05c8fb396357979ba659a793106f8e937616c690
Review one task for spec compliance.

Task brief: 
## Task 19: Split section 2 into the v5.0.2 and v4.3.2 tables and rewrite section 7

Covers: REQ-11, REQ-12

Depends on: Task 14, Task 15, Task 16, Task 17, Task 18

Edit src/superclaude/skills/ccsession-tag/MODEL-TIERS.md (read it first; after commit 1 it already has the two Part B edits). First read ./artifacts/part-a-stop.md if it exists: every model it names stays in 2b with its old numbers. Section 2 becomes two tables. 2a "Scoreboard, Intelligence Index v5.0.2": columns Model, Provider, Status, Intelligence (v5.0.2), the HLE column spelled as AA labels the variant v5 uses (HLE-Diamond %, verify against the page), Terminal-Bench 4.0 %, Input, Cached input, Output, AA $/task, Gateway; one row for every model that has a v5 score in ./artifacts/v5-evidence.csv, highest Intelligence first, effort shown in the Model cell as the current page does. Add rows for Muse Ember 1.0 (Status **Tier 4**, never "Candidate"), GPT-6.2 Sol and GPT-6.2 Astra (Status "Candidate (not placed)", no tier-fit wording). 2b "Older scores, Intelligence Index v4.3.2 (not found on v5)": the current repo columns, rows copied unchanged from git show HEAD:src/superclaude/skills/ccsession-tag/MODEL-TIERS.md for every model with only "not found" evidence. A model that has no section 2 row at HEAD (Claude Haiku 5.5, GPT-6.1 Terra) or is new (Muse Ember 1.0, GPT-6.2 Sol, GPT-6.2 Astra) and has no v5 score goes to 2b as a row whose score and price cells say "Not known yet" and whose Status keeps the wording the page already uses for it (Haiku 5.5 "Tier 4 (owner placement, unscored)", Terra "Tier 2b", Ember "Tier 4", the GPT-6.2 models "Candidate (not placed)"). Every model is in exactly one of the two tables; every current row stays and keeps its Status text (including "Removed from package 2026-11-30" for GLM-5.3 and Qwen3.8 Max, and "Not known yet" for a field with no evidence). Gateway cells follow ./artifacts/gateway-models.txt. Section 7: limit the current Intelligence and HLE definitions to the v4.3.2 table, add v5.0.2 definitions (Intelligence Index v5.0.2 at maximum reasoning effort, HLE-Diamond, Terminal-Bench 4.0), keep every footnote, and add footnotes for Muse Ember 1.0, GPT-6.2 Sol and GPT-6.2 Astra (prices, gateway id, source URLs, price basis, the Terminal-Bench harness note). Do not copy prose from the installed ~/.claude copy.

Acceptance criteria (ids T19.AC1 to T19.AC3):
- T19.AC1: Tables 2a and 2b exist with the columns above; the model rows of 2a plus 2b number 34, the 34 distinct models of ./artifacts/v5-evidence.csv (all 29 rows of the HEAD scoreboard and the two section 3 only models Haiku 5.5 and Terra are inside that set); no model appears twice; no row of the HEAD page is missing.
- T19.AC2: Muse Ember 1.0 is **Tier 4**; GPT-6.2 Sol and GPT-6.2 Astra are "Candidate (not placed)"; every model named in ./artifacts/part-a-stop.md is in 2b.
- T19.AC3: git diff for this file shows no deleted sentence of prose other than column definitions moved or limited as stated.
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
Start sha: 05c8fb396357979ba659a793106f8e937616c690
Diff against the start snapshot: 
Reviewed tree: ba1d76063bd4034eeaa7b6239b3571a0421ed4b0   (start tree: 05c8fb396357979ba659a793106f8e937616c690)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
M	src/superclaude/skills/ccsession-tag/MODEL-TIERS.md

--- M src/superclaude/skills/ccsession-tag/MODEL-TIERS.md (28358 bytes)
(large file: its diff against the start snapshot follows; read the file at the path above for full context)
@@ -127,37 +127,57 @@ Historical scored models are ordered by intelligence; unscored replacements foll
 on gateway access, **Removed** is superseded in the package, **Excluded** lost the score/price comparison.
 Gateway is the historical 2026-10-14 observation except replacement rows [i], dated 2026-11-30.
 
+### 2a. Scoreboard, Intelligence Index v5.0.2
+
+Read from the Artificial Analysis model pages on 2026-12-09 at the effort named in the Model cell (maximum
+where the page shows one). Every model with a v5.0.2 score is in this table. In this table Gateway is checked
+against the gateway model list read on 2026-12-09 (`GET /v1/models`).
+
+| Model | Provider | Status | Intelligence (v5.0.2) | HLE-Diamond % | Terminal-Bench 4.0 % | Input | Cached input | Output | AA $/task | Gateway |
+|---|---|---|---|---|---|---|---|---|---|---|
+| GPT-6.2 Astra (Max) [l] | OpenAI | Candidate (not placed) | 62 | 72.2 | 64.1 | $8.00 | $0.40 | $40.00 | $4.00 | yes |
+| Claude Opus 5.5 [a] | Anthropic | **Tier 1a** | 59 | 67.9 | 59.6 | $4.00 | $0.20 | $20.00 | $10.04 | yes |
+| GPT-6.2 Sol (Max) [k] | OpenAI | Candidate (not placed) | 57 | 64.0 | 60.1 | $2.00 | $0.10 | $10.00 | $1.01 | yes |
+| GPT-6 Astra | OpenAI | **Tier 0** | 57 | 63.8 | 59.1 | $10.00 | $1.00 | $50.00 | $6.24 | yes |
+| GPT-6.1 Sol | OpenAI | **Tier 1b, 2** | 55 | 58.8 | 56.1 | $2.00 | $0.10 | $10.00 | $1.27 | yes |
+| Claude Sonnet 5.5 [a] | Anthropic | **Tier 1a, 1b** | 55 | 53.3 | 63.6 | $2.00 | $0.10 | $10.00 | $10.02 | yes |
+| GPT-6.1 Terra | OpenAI | **Tier 2b** | 51 | 47.3 | 55.6 | $1.00 | $0.05 | $5.00 | $0.96 | yes |
+| Gemini 4 Argon (High) [b] | Google | Candidate (Tier 1 watchlist) | 51 | 56.7 | 57.1 | $4.00 | n/a | $20.00 | $7.06 | no |
+| Muse Wonder Full (Max) [h] | Meta | **Tier 1b** | 50 | 48.5 | 57.1 | subscription | subscription | subscription | n/a | yes |
+| Claude Fable 5.1 [a] | Anthropic | **Tier 0** | 49 | 60.1 | 52.0 | $10.00 | $0.25 | $50.00 | $12.99 | yes |
+| GPT-6 Sol | OpenAI | Removed | 44 | 45.2 | 43.9 | $2.00 | n/a | $10.00 | $2.47 | yes |
+| Muse Wonder (Max) [h] | Meta | **Tier 2, 2b** | 44 | 39.0 | 52.0 | $4.00 | $0.20 | $20.00 | $6.95 | yes |
+| Qwen 4 Max [i] | Alibaba | **Tier 2, 2b, 3** | 43 | 44.9 | 48.5 | $1.50 | $0.075 | $4.50 | $3.27 | yes [i] |
+| GLM 5.4 [i] | Z AI | **Tier 2, 2b, 3** | 42 | 36.9 | n/a | $1.40 | $0.26 | $4.40 | $5.08 | yes [i] |
+| Claude Haiku 5.5 | Anthropic | **Tier 4** (owner placement) | 37 | 29.6 | 32.8 | $0.10 | $0.01 | $0.50 | $0.41 | yes |
+| Muse Spark 1.3 | Meta | **Tier 2** | 37 | 33.7 | 33.3 | $1.25 | $0.15 | $4.25 | $2.39 | yes |
+| Muse Ember 1.0 (Max) [j] | Meta | **Tier 4** | 36 | 25.1 | 40.9 | $0.10 | $0.004 | $0.50 | $0.14 | yes |
+| Grok 4.7 [c] | xAI | **Tier 2, 4** | 35 | 23.2 | 25.8 | $2.00 | $0.50 | $6.00 | $7.77 | yes |
+| Qwen3.8 Max (0902) [d] | Alibaba | Removed from package 2026-11-30 | 34 | 24.0 | 38.9 | $2.00 | $0.25 | $6.00 | $10.03 | yes |
+| GPT-5.6 Terra | OpenAI | Removed | 32 | 28.8 | 35.4 | $2.00 | $0.20 | $12.00 | $3.73 | yes |
+| GLM-5.3 | Z AI | Removed from package 2026-11-30 | 32 | 17.9 | 41.9 | $1.40 | $0.26 | $4.40 | $5.01 | yes |
+| MiMo-V2.6-Pro | Xiaomi | Candidate (Tier 2) | 30 | 15.2 | 34.8 | $0.43 | n/a | $0.87 | $0.26 | no |
+| Step 5 Preview | StepFun | Excluded | 29 | 24.3 | 33.3 | $1.00 | $0.10 | $2.70 | $3.94 | no |
+| GPT-6 Luna [f] | OpenAI | **Tier 4** | 28 | 22.2 | 12.6 | $0.10 | $0.01 | $0.50 | $0.15 | yes |
+| GLM-5.3-Flash | Z AI | Candidate (between Tier 2 and 3) | 28 | 18.2 | 32.8 | $0.15 | $0.03 | $0.50 | $0.58 | no |
+| MiMo-V2.6-Flash | Xiaomi | Candidate (Tier 3) | 27 | 13.7 | 22.7 | $0.14 | n/a | $0.28 | $0.13 | no |
+| GPT-5.6 Luna | OpenAI | Removed | 24 | 20.9 | 11.6 | $0.20 | $0.02 | $1.20 | $0.33 | yes |
+| MiniMax M3 [g] | MiniMax | Excluded | 19 | 16.0 | 2.0 | $0.30 | n/a | $1.20 | $1.29 | no |
+| Kimi K3 (Low) | Moonshot | Excluded | 17 | 26.9 | 12.6 | $3.00 | n/a | $15.00 | n/a | no |
+
+### 2b. Older scores, Intelligence Index v4.3.2 (not found on v5)
+
+These models have no v5.0.2 score on their Artificial Analysis pages, so their numbers stay as read earlier on
+v4.3.2. They are not comparable with table 2a: Artificial Analysis publishes no conversion between the two
+versions.
+
 | Model | Provider | Status | Intelligence | HLE % | Terminal-Bench 4.0 % | Input | Cached input | Output | AA $/task | Gateway |
 |---|---|---|---|---|---|---|---|---|---|---|
-| Claude Opus 5.5 [a] | Anthropic | **Tier 1a** | 57.6 | 61.4 | 59.6 | $4.00 | $0.20 | $20.00 | $5.98 | yes |
-| Claude Sonnet 5.5 [a] | Anthropic | **Tier 1a, 1b** | 56.0 | 55.0 | 63.6 | $2.00 | $0.20 | $10.00 | $7.62 | yes |
-| Muse Wonder Full (Max) [h] | Meta | **Tier 1b** | 56 | 54 | 57.1 | subscription | subscription | subscription | n/a | yes |
-| Claude Fable 5.1 [a] | Anthropic | **Tier 0** | 53.4 | 59.1 | 52.0 | $10.00 | $0.25 | $50.00 | $7.63 | yes |
-| GPT-6 Astra | OpenAI | **Tier 0** | 52.7 | 54.7 | 59.1 | $10.00 | $1.00 | $50.00 | $3.26 | yes |
-| Gemini 4 Argon (High) [b] | Google | Candidate (Tier 1 watchlist) | 52.6 | 57.1 | 57.1 | $2.00 | $0.10 | $10.00 | n/a | no |
-| Muse Wonder (Max) [h] | Meta | **Tier 2, 2b** | 52 | 50 | 52.0 | $4.00 | $0.20 | $20.00 | $4.52 | yes |
-| GPT-6.1 Sol | OpenAI | **Tier 1b, 2** | 51.8 | 52.9 | 56.1 | $2.00 | $0.10 | $10.00 | $0.72 | yes |
-| Muse Spark 1.3 | Meta | **Tier 2** | 48.1 | 48.7 | 33.3 | $1.25 | $0.15 | $4.25 | $1.60 | yes |
-| GPT-6 Sol | OpenAI | Removed | 47.5 | 47.9 | 43.9 | $2.00 | $0.20 | $10.00 | $1.05 | yes |
 | GPT-5.6 Sol | OpenAI | Removed | 47.0 | 49.5 | 39.9 | $4.00 | $0.40 | $20.00 | $1.99 | yes |
-| Grok 4.7 [c] | xAI | **Tier 2, 4** | 46.4 | 43.1 | 25.8 | $2.00 | $0.50 | $6.00 | $3.74 | yes |
-| MiMo-V2.6-Pro | Xiaomi | Candidate (Tier 2) | 46.3 | 49.4 | 34.8 | $0.435 | $0.0036 | $0.87 | n/a | no |
-| Qwen3.8 Max (0902) [d] | Alibaba | Removed from package 2026-11-30 | 45.4 | 43.1 | 38.9 | $1.65 | $0.206 | $4.951 | $5.41 | yes |
-| GLM-5.3 | Z AI | Removed from package 2026-11-30 | 44.8 | 42.3 | 41.9 | $1.40 | $0.26 | $4.40 | $2.01 | yes |
-| Step 5 Preview | StepFun | Excluded | 43.7 | 46.5 | 33.3 | $1.00 | $0.05 | $2.70 | n/a | no |
-| Kimi K3 (Max) | Moonshot | Excluded | 43.6 | 46.9 | 12.6 | $3.00 | $0.30 | $15.00 | n/a | no |
-| GPT-5.6 Terra | OpenAI | Removed | 42.1 | 42.9 | 35.4 | $2.00 | $0.20 | $12.00 | $1.40 | yes |
 | Claude Opus 4.8 | Anthropic | Removed | 41.8 | 48.7 | 21.7 | $5.00 | $0.50 | $25.00 | $4.08 | yes |
-| GLM-5.3-Flash | Z AI | Candidate (between Tier 2 and 3) | 41.8 | 39.9 | 32.8 | $0.15 | $0.03 | $0.50 | n/a | no |
 | Claude Opus 4.7 | Anthropic | Removed | 40.7 | 42.3 | n/a | $5.00 | $0.50 | $25.00 | n/a | yes |
-| DeepSeek V4.1 Flash (Max) [e] | DeepSeek | Candidate (between Tier 2 and 3) | 39.5 | 39.2 | 26.8 | $0.15 | $0.003 | $0.60 | n/a | no |
-| GPT-6 Luna [f] | OpenAI | **Tier 4** | 38.1 | 38.5 | 12.6 | $0.10 | $0.01 | $0.50 | $0.07 | yes |
-| MiMo-V2.6-Flash | Xiaomi | Candidate (Tier 3) | 37.9 | 35.1 | 22.7 | $0.14 | $0.0028 | $0.28 | n/a | no |
-| GPT-5.6 Luna | OpenAI | Removed | 37.3 | 39.5 | 11.6 | $0.20 | $0.02 | $1.20 | $0.18 | yes |
-| MiniMax M3 [g] | MiniMax | Excluded | 29.2 | 39.0 | 2.0 | $0.30 | $0.06 | $1.20 | n/a | no |
 | Claude Haiku 4.5 (reasoning) | Anthropic | Excluded | 16.9 | 10.4 | 0.0 | $1.00 | $0.10 | $5.00 | n/a | yes |
-| GLM 5.4 [i] | Z AI | **Tier 2, 2b, 3** (unscored) | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | direct 200 [i] |
-| Qwen 4 Max [i] | Alibaba | **Tier 2, 2b, 3** (unscored) | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | direct 200 [i] |
+| DeepSeek V4.1 Flash (Max) [e] | DeepSeek | Candidate (between Tier 2 and 3) | 39.5 | 39.2 | 26.8 | $0.15 | $0.003 | $0.60 | n/a | no |
 
 ## 3. By provider
 
@@ -267,15 +287,22 @@ reported IDs, not a quality comparison or maximum context. New measurements rema
 
 ## 7. Column meanings and footnotes
 
-- **Intelligence:** Artificial Analysis Intelligence Index v4.3.2, out of 100, at maximum
+- **Intelligence (v5.0.2):** Artificial Analysis Intelligence Index v5.0.2, out of 100, at maximum reasoning
+  effort where the page shows one; the effort is named in the Model cell when it is not Max. Used in table 2a
+  and the v5.0.2 tables of section 3.
+- **Intelligence:** (table 2b and the v4.3.2 tables only) Artificial Analysis Intelligence Index v4.3.2, out of 100, at maximum
   reasoning effort where available.
-- **HLE %:** Humanity's Last Exam, text only, no tools.
-- **Terminal-Bench 4.0 %:** agentic terminal and coding tasks.
+- **HLE-Diamond %:** (v5.0.2 tables) the HLE-Diamond evaluation line that Artificial Analysis prints for the model.
+- **HLE %:** (table 2b and the v4.3.2 tables only) Humanity's Last Exam, text only, no tools.
+- **Terminal-Bench 4.0 %:** agentic terminal and coding tasks. In the v5.0.2 tables this is the Terminal-Bench 4.0
+  line of the model page; the v5.0.2 Index itself uses Terminal-Bench 4.1, which is not shown here.
 - **Input / Cached input / Output:** standard short-context USD per million tokens. Cached input
   means cache reads; cache writes, fast mode and long-context premiums are extra.
 - **AA $/task:** what Artificial Analysis spent per attempted benchmark task at the listed
   settings, including cache writes and reasoning tokens. Best single measure of real cost.
 - **n/a:** no published result.
+- **AA $/task (v5.0.2 tables):** the cost per Intelligence Index task that the model page prints, at the
+  same effort as the score.
 
 Footnotes:
 
@@ -296,6 +323,23 @@ Footnotes:
   has a `-contributor` copy). Both have 1M context.
 - **[i]** GLM 5.4 / Qwen 4 Max observations date to 2026-11-30. HTTP 200 and matching response IDs
   are not provider-identity, discovery, quality or backend-window proof; maximum context is UNVERIFIED.
+- **[j]** Muse Ember 1.0 (`muse-ember-1.0`, Tier 4 since 2026-12-09, issue 523). Artificial Analysis page
+  https://artificialanalysis.ai/models/muse-ember, read 2026-12-09 at Max effort; Meta launch post
+  https://research.meta.ai/blog/muse-ember. Prices are Meta's list prices for prompts up to 200K tokens ($0.10 input,
+  $0.004 cached input, $0.50 output); above 200K tokens they are $0.30, $0.012 and $1.50. The Terminal-Bench 4.0
+  value is the 4.0 line of the page (40.9); the page also lists Terminal-Bench 4.1 (41.9), which feeds the v5.0.2
+  Index but not this column. Meta's post says its Terminal-Bench 4.0 result uses each model's best published
+  harness (mini-swe-agent for Ember). The gateway also lists `muse-ember-1.1`; this page does not use it.
+- **[k]** GPT-6.2 Sol (`gpt-6.2-sol`), a Candidate (not placed). Artificial Analysis page
+  https://artificialanalysis.ai/models/gpt-6-2-sol, read 2026-12-09 at Max effort. Prices $2.00 input, $0.10 cached
+  input and $10.00 output (same as GPT-6.1 Sol; AA article
+  https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol,
+  cached input from AA's release comparison page). The Terminal-Bench 4.0 line is used; the page also lists a
+  Terminal-Bench 4.1 line. The gateway lists `gpt-6.2-sol`.
+- **[l]** GPT-6.2 Astra (`gpt-6.2-astra`), a Candidate (not placed). Artificial Analysis page
+  https://artificialanalysis.ai/models/gpt-6-2-astra, read 2026-12-09 at Max effort. Prices $8.00 input, $0.40 cached
+  input and $40.00 output (20% below GPT-6 Astra; same AA article as [k]). The Terminal-Bench 4.0 line (64.1) is
+  used; the page also lists Terminal-Bench 4.1 (64.6). The gateway lists `gpt-6.2-astra`.
 - **Unscored:** `glm-5.4`, `qwen4-max`, `claude-haiku-5-5` and `gpt-6.1-terra` have no scores or prices on this page yet. Claude Haiku 5.5 sits in
   Tier 4 by the owner's decision of 2026-11-10, confirmed 2026-11-12 (an owner exception to placement rules 1
   and 2, which would hold an unscored model back; see section 5); score it and revisit. Claude Haiku 4.5 stays Excluded in section 4.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
