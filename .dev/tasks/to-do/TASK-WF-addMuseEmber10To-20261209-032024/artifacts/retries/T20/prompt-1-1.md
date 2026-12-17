5960d5af6cb6a4de0d49335838e8b711d3fb4bbf
Review one task for spec compliance.

Task brief: 
## Task 20: Update section 3 (by provider) with v5.0.2 numbers

Covers: REQ-11, REQ-12

Depends on: Task 19

Edit section 3 of src/superclaude/skills/ccsession-tag/MODEL-TIERS.md: each provider block (OpenAI, Anthropic, Meta, xAI/Alibaba/Z AI) gets a v5.0.2 table with the same numbers as section 2a, and, where the provider has a model that is in 2b, a table titled for Intelligence Index v4.3.2 with the same rows as 2b. Add the new rows (Muse Ember 1.0 as **Tier 4** in the Meta block; GPT-6.2 Sol and GPT-6.2 Astra as "Candidate (not placed)" in the OpenAI block). Keep every current row and the introductory sentence; a model appears in section 3 in the same table (v5 or v4.3.2) as in section 2. The section 3 row of a model that sits in 2b takes the 2b cells ("Not known yet") in place of any "n/a" the head page had, so the cells equal the 2b cells and the Task 22 checker treats them as equal.

Acceptance criteria (ids T20.AC1 to T20.AC2):
- T20.AC1: For every model row in section 3 the numbers equal the same model's numbers in section 2 (the checker of Task 22 confirms it).
- T20.AC2: No provider block lost a row compared with HEAD.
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
Start sha: 5960d5af6cb6a4de0d49335838e8b711d3fb4bbf
Diff against the start snapshot: 
Reviewed tree: 6be5f05084df075d43ed5fc28d1c033180d6abe4   (start tree: 5960d5af6cb6a4de0d49335838e8b711d3fb4bbf)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
M	src/superclaude/skills/ccsession-tag/MODEL-TIERS.md

--- M src/superclaude/skills/ccsession-tag/MODEL-TIERS.md (29301 bytes)
(large file: its diff against the start snapshot follows; read the file at the path above for full context)
@@ -186,46 +186,68 @@ Only providers with a model in a tier are shown; candidates and excluded provide
 
 **OpenAI**
 
+Intelligence Index v5.0.2 (same numbers as table 2a):
+
+| Model | Status | Intelligence (v5.0.2) | HLE-Diamond % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
+|---|---|---|---|---|---|---|---|---|
+| GPT-6.2 Astra (Max) [l] | Candidate (not placed) | 62 | 72.2 | 64.1 | $8.00 | $0.40 | $40.00 | $4.00 |
+| GPT-6.2 Sol (Max) [k] | Candidate (not placed) | 57 | 64.0 | 60.1 | $2.00 | $0.10 | $10.00 | $1.01 |
+| GPT-6 Astra | **Tier 0** | 57 | 63.8 | 59.1 | $10.00 | $1.00 | $50.00 | $6.24 |
+| GPT-6.1 Sol | **Tier 1b, 2** | 55 | 58.8 | 56.1 | $2.00 | $0.10 | $10.00 | $1.27 |
+| GPT-6.1 Terra | **Tier 2b** | 51 | 47.3 | 55.6 | $1.00 | $0.05 | $5.00 | $0.96 |
+| GPT-6 Sol | Removed | 44 | 45.2 | 43.9 | $2.00 | n/a | $10.00 | $2.47 |
+| GPT-5.6 Terra | Removed | 32 | 28.8 | 35.4 | $2.00 | $0.20 | $12.00 | $3.73 |
+| GPT-6 Luna [f] | **Tier 4** | 28 | 22.2 | 12.6 | $0.10 | $0.01 | $0.50 | $0.15 |
+| GPT-5.6 Luna | Removed | 24 | 20.9 | 11.6 | $0.20 | $0.02 | $1.20 | $0.33 |
+
+Intelligence Index v4.3.2 (not found on v5; same rows as table 2b):
+
 | Model | Status | Intelligence | HLE % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
 |---|---|---|---|---|---|---|---|---|
-| GPT-6 Astra | **Tier 0** | 52.7 | 54.7 | 59.1 | $10.00 | $1.00 | $50.00 | $3.26 |
-| GPT-6.1 Sol | **Tier 1b, 2** | 51.8 | 52.9 | 56.1 | $2.00 | $0.10 | $10.00 | $0.72 |
-| GPT-6 Sol | Removed | 47.5 | 47.9 | 43.9 | $2.00 | $0.20 | $10.00 | $1.05 |
 | GPT-5.6 Sol | Removed | 47.0 | 49.5 | 39.9 | $4.00 | $0.40 | $20.00 | $1.99 |
-| GPT-5.6 Terra | Removed | 42.1 | 42.9 | 35.4 | $2.00 | $0.20 | $12.00 | $1.40 |
-| GPT-6 Luna | **Tier 4** | 38.1 | 38.5 | 12.6 | $0.10 | $0.01 | $0.50 | $0.07 |
-| GPT-5.6 Luna | Removed | 37.3 | 39.5 | 11.6 | $0.20 | $0.02 | $1.20 | $0.18 |
 
 **Anthropic**
 
+Intelligence Index v5.0.2 (same numbers as table 2a):
+
+| Model | Status | Intelligence (v5.0.2) | HLE-Diamond % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
+|---|---|---|---|---|---|---|---|---|
+| Claude Opus 5.5 [a] | **Tier 1a** | 59 | 67.9 | 59.6 | $4.00 | $0.20 | $20.00 | $10.04 |
+| Claude Sonnet 5.5 [a] | **Tier 1a, 1b** | 55 | 53.3 | 63.6 | $2.00 | $0.10 | $10.00 | $10.02 |
+| Claude Fable 5.1 [a] | **Tier 0** | 49 | 60.1 | 52.0 | $10.00 | $0.25 | $50.00 | $12.99 |
+| Claude Haiku 5.5 | **Tier 4** (owner placement) | 37 | 29.6 | 32.8 | $0.10 | $0.01 | $0.50 | $0.41 |
+
+Intelligence Index v4.3.2 (not found on v5; same rows as table 2b):
+
 | Model | Status | Intelligence | HLE % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
 |---|---|---|---|---|---|---|---|---|
-| Claude Opus 5.5 [a] | **Tier 1a** | 57.6 | 61.4 | 59.6 | $4.00 | $0.20 | $20.00 | $5.98 |
-| Claude Sonnet 5.5 [a] | **Tier 1a, 1b** | 56.0 | 55.0 | 63.6 | $2.00 | $0.20 | $10.00 | $7.62 |
-| Claude Fable 5.1 [a] | **Tier 0** | 53.4 | 59.1 | 52.0 | $10.00 | $0.25 | $50.00 | $7.63 |
-| Claude Haiku 5.5 | **Tier 4** (owner placement, unscored) | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
 | Claude Opus 4.8 | Removed | 41.8 | 48.7 | 21.7 | $5.00 | $0.50 | $25.00 | $4.08 |
 | Claude Opus 4.7 | Removed | 40.7 | 42.3 | n/a | $5.00 | $0.50 | $25.00 | n/a |
 | Claude Haiku 4.5 (reasoning) | Excluded | 16.9 | 10.4 | 0.0 | $1.00 | $0.10 | $5.00 | n/a |
 
 **Meta**
 
-| Model | Status | Intelligence | HLE % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
+Intelligence Index v5.0.2 (same numbers as table 2a):
+
+| Model | Status | Intelligence (v5.0.2) | HLE-Diamond % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
 |---|---|---|---|---|---|---|---|---|
-| Muse Wonder Full (Max) [h] | **Tier 1b** | 56 | 54 | 57.1 | subscription | subscription | subscription | n/a |
-| Muse Wonder (Max) [h] | **Tier 2, 2b** | 52 | 50 | 52.0 | $4.00 | $0.20 | $20.00 | $4.52 |
-| Muse Spark 1.3 | **Tier 2** | 48.1 | 48.7 | 33.3 | $1.25 | $0.15 | $4.25 | $1.60 |
+| Muse Wonder Full (Max) [h] | **Tier 1b** | 50 | 48.5 | 57.1 | subscription | subscription | subscription | n/a |
+| Muse Wonder (Max) [h] | **Tier 2, 2b** | 44 | 39.0 | 52.0 | $4.00 | $0.20 | $20.00 | $6.95 |
+| Muse Spark 1.3 | **Tier 2** | 37 | 33.7 | 33.3 | $1.25 | $0.15 | $4.25 | $2.39 |
+| Muse Ember 1.0 (Max) [j] | **Tier 4** | 36 | 25.1 | 40.9 | $0.10 | $0.004 | $0.50 | $0.14 |
 
 **xAI, Alibaba, Z AI**
 
-| Model | Status | Intelligence | HLE % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
+Intelligence Index v5.0.2 (same numbers as table 2a):
+
+| Model | Status | Intelligence (v5.0.2) | HLE-Diamond % | Terminal 4.0 % | Input | Cached | Output | AA $/task |
 |---|---|---|---|---|---|---|---|---|
-| Grok 4.7 [c] | **Tier 2, 4** | 46.4 | 43.1 | 25.8 | $2.00 | $0.50 | $6.00 | $3.74 |
-| Qwen 4 Max [i] | **Tier 2, 2b, 3** (unscored) | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet |
-| GLM 5.4 [i] | **Tier 2, 2b, 3** (unscored) | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet | Not known yet |
-| Qwen3.8 Max (0902) [d] | Removed from package 2026-11-30 | 45.4 | 43.1 | 38.9 | $1.65 | $0.206 | $4.951 | $5.41 |
-| GLM-5.3 | Removed from package 2026-11-30 | 44.8 | 42.3 | 41.9 | $1.40 | $0.26 | $4.40 | $2.01 |
-| GLM-5.3-Flash | Candidate | 41.8 | 39.9 | 32.8 | $0.15 | $0.03 | $0.50 | n/a |
+| Qwen 4 Max [i] | **Tier 2, 2b, 3** | 43 | 44.9 | 48.5 | $1.50 | $0.075 | $4.50 | $3.27 |
+| GLM 5.4 [i] | **Tier 2, 2b, 3** | 42 | 36.9 | n/a | $1.40 | $0.26 | $4.40 | $5.08 |
+| Grok 4.7 [c] | **Tier 2, 4** | 35 | 23.2 | 25.8 | $2.00 | $0.50 | $6.00 | $7.77 |
+| Qwen3.8 Max (0902) [d] | Removed from package 2026-11-30 | 34 | 24.0 | 38.9 | $2.00 | $0.25 | $6.00 | $10.03 |
+| GLM-5.3 | Removed from package 2026-11-30 | 32 | 17.9 | 41.9 | $1.40 | $0.26 | $4.40 | $5.01 |
+| GLM-5.3-Flash | Candidate (between Tier 2 and 3) | 28 | 18.2 | 32.8 | $0.15 | $0.03 | $0.50 | $0.58 |
 
 ## 4. Removed and excluded models
 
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
