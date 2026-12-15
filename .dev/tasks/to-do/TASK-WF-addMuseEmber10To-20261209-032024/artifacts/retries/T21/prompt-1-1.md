39f13898097738a477d01c1c3b5ec0d9375663ee
Review one task for spec compliance.

Task brief: 
## Task 21: Update the header, the section 1 tier table and the section 4 note

Covers: REQ-11

Depends on: Task 19

Edit src/superclaude/skills/ccsession-tag/MODEL-TIERS.md: header bullet at :5 becomes "Scores and prices checked: <run date>, Artificial Analysis Intelligence Index v5.0.2" and keeps the earlier dates with a "v4.3.2 tables:" prefix; add a new header bullet above the line that begins "Packaged membership last changed" saying Muse Ember 1.0 joined Tier 4 in second place on the date of the Task 2 version (issue 523). In the section 1 table, the column header "Intelligence" becomes "Intelligence (v5.0.2)" and each tier's range is recomputed from the v5.0.2 rows of its members only; a member found only on v4.3.2 is shown as "Name: n (v4.3.2)" and never merged into a range; the Tier 4 row's price range includes Ember ($0.10 / $0.004 / $0.50 if the evidence confirms it). Tier membership, windows and roles do not change except the Ember entry written in Task 9. In section 4 add one line above the table: "The reasons below were decided on v4.3.2 numbers." Change no other sentence.

Acceptance criteria (ids T21.AC1 to T21.AC2):
- T21.AC1: Each Intelligence range in section 1 equals the min and max of that tier's members' v5.0.2 values in section 2a (computed in the task log).
- T21.AC2: git diff shows no tier membership change other than Task 9's, and no removed sentence.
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
Start sha: 39f13898097738a477d01c1c3b5ec0d9375663ee
Diff against the start snapshot: 
Reviewed tree: 8a8efd1f95c2bf586ff16472eb54acf0326079a3   (start tree: 39f13898097738a477d01c1c3b5ec0d9375663ee)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t21-ranges.txt
M	src/superclaude/skills/ccsession-tag/MODEL-TIERS.md

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t21-ranges.txt (577 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t21-ranges.txt
@@ -0,0 +1,7 @@
+Tier 0: intelligence 49-57; price $10.00 / $0.25-1.00 / $50.00
+Tier 1a: intelligence 55-59; price $2.00-4.00 / $0.10-0.20 / $10.00-20.00
+Tier 1b: intelligence 50-55; price $2.00 / $0.10 / $10.00; Muse Wonder Full on subscription
+Tier 2: intelligence 35-55; price $1.25-4.00 / $0.075-0.50 / $4.25-20.00; Muse Wonder on subscription
+Tier 2b: intelligence 42-51; price $1.00-4.00 / $0.05-0.26 / $4.40-20.00; Muse Wonder on subscription
+Tier 3: intelligence 42-43; price $1.40-1.50 / $0.075-0.26 / $4.40-4.50
+Tier 4: intelligence 28-37; price $0.10-2.00 / $0.004-0.50 / $0.50-6.00
--- M src/superclaude/skills/ccsession-tag/MODEL-TIERS.md (29376 bytes)
(large file: its diff against the start snapshot follows; read the file at the path above for full context)
@@ -2,7 +2,9 @@
 
 One place to see which model sits in which tier, and the evals and prices that put it there.
 
-- **Scores and prices checked:** 2026-09-30 (Muse Wonder rows: 2026-10-14).
+- **Scores and prices checked:** 2026-12-09, Artificial Analysis Intelligence Index v5.0.2. v4.3.2 tables: 2026-09-30
+  (Muse Wonder rows: 2026-10-14).
+- **Muse Ember 1.0 joined Tier 4:** 2026-12-09, in second place (issue 523).
 - **Packaged membership last changed:** 2026-11-30 (issue 926): `glm-5.4` replaces `glm-5.3` and
   `qwen4-max` replaces `Qwen3.8-max`, in the same positions. New scores and prices are Not known yet.
 - **Earlier tier decisions:** 2026-11-11 (owner decisions of 2026-11-10 and 2026-11-11, IronClaude issue 488 and Coder
@@ -94,15 +96,15 @@ supported context is **UNVERIFIED**. These are response-reported IDs, not indepe
 provider identities, agent-file discovery or quality scores. One shared check for issues 915/922/926
 preserves these observations; the earlier 915 pilot sent neither replacement to the gateway.
 
-| Tier | Role | Models in failover order (gateway id) | Intelligence | Price range | Tier window | ccsession profile |
+| Tier | Role | Models in failover order (gateway id) | Intelligence (v5.0.2) | Price range | Tier window | ccsession profile |
 |---|---|---|---|---|---|---|
-| **Tier 0** | Premium. Top-priced reasoning, used on purpose, never by default. | Claude Fable 5.1 (`claude-fable-5-1`), GPT-6 Astra (`gpt-6-astra`) | 52.7-53.4 | $10.00 / $0.25-1.00 / $50.00 | 850K | none |
-| **Tier 1a** | Claude frontier. | Claude Opus 5.5 (`claude-opus-5-5`), Claude Sonnet 5.5 (`claude-sonnet-5-5`) | 56.0-57.6 | $2.00-4.00 / $0.20 / $10.00-20.00 | 850K | `claude` (Opus) |
-| **Tier 1b** | Frontier mix. Start tier for roles above Member. | Claude Sonnet 5.5 (`claude-sonnet-5-5`), GPT-6.1 Sol (`gpt-6.1-sol`), Muse Wonder Full 1.0 (`muse-wonder-full-1.0`) | 51.8-56.0 | $2.00 / $0.10-0.20 / $10.00; Muse Wonder Full on subscription | 850K | `gpt` (6.1 Sol), `wonderfull` |
-| **Tier 2** | Start tier for Members; replacements retain predecessor positions by owner direction. | GPT-6.1 Sol (`gpt-6.1-sol`), GLM 5.4 (`glm-5.4`), Grok 4.7 (`grok-4.7`), Qwen 4 Max (`qwen4-max`), Muse Wonder 1.0 (`muse-wonder-1.0`), Muse Spark 1.3 (`muse-spark-1.3`) | Not known yet for replacements; other models in section 2 | Not known yet for replacements; other models in section 2 | 500K | `grok`, `qwen`, `glm`, `muse`, `wonder` |
-| **Tier 2b** | Review-panel and fallback tier. Terra follows the unchanged general 429 count: first two other 429s go back to Claude Code, third parks Terra; immediate-switch errors switch at once. The historical 2026-11-12 next model was GLM-5.3; the desired replacement is GLM 5.4 (see README). | GPT-6.1 Terra (`gpt-6.1-terra`), GLM 5.4 (`glm-5.4`), Qwen 4 Max (`qwen4-max`), Muse Wonder 1.0 (`muse-wonder-1.0`) | Not known yet for replacements/Terra; Muse Wonder 52 | Not known yet for replacements/Terra; Muse Wonder on subscription | 900K | none |
-| **Tier 3** | GLM 5.4 first; unchanged relative positions. | GLM 5.4 (`glm-5.4`), Qwen 4 Max (`qwen4-max`) | Not known yet | Not known yet | 900K | none |
-| **Tier 4** | Budget. Bulk and low-stakes work. | GPT-6 Luna (`gpt-6-luna`), Muse Ember 1.0 (`muse-ember-1.0`, own window 1M, second place per issue 523), Claude Haiku 5.5 (`claude-haiku-5-5`, unscored, placed by the owner), Grok 4.7 (`grok-4.7`, last because its own window is 500K) | 38.1 (Luna); Haiku 5.5 not scored yet | $0.10 / $0.01 / $0.50 (Luna); Haiku 5.5 not priced here yet | 500K | none |
+| **Tier 0** | Premium. Top-priced reasoning, used on purpose, never by default. | Claude Fable 5.1 (`claude-fable-5-1`), GPT-6 Astra (`gpt-6-astra`) | 49-57 | $10.00 / $0.25-1.00 / $50.00 | 850K | none |
+| **Tier 1a** | Claude frontier. | Claude Opus 5.5 (`claude-opus-5-5`), Claude Sonnet 5.5 (`claude-sonnet-5-5`) | 55-59 | $2.00-4.00 / $0.10-0.20 / $10.00-20.00 | 850K | `claude` (Opus) |
+| **Tier 1b** | Frontier mix. Start tier for roles above Member. | Claude Sonnet 5.5 (`claude-sonnet-5-5`), GPT-6.1 Sol (`gpt-6.1-sol`), Muse Wonder Full 1.0 (`muse-wonder-full-1.0`) | 50-55 | $2.00 / $0.10 / $10.00; Muse Wonder Full on subscription | 850K | `gpt` (6.1 Sol), `wonderfull` |
+| **Tier 2** | Start tier for Members; replacements retain predecessor positions by owner direction. | GPT-6.1 Sol (`gpt-6.1-sol`), GLM 5.4 (`glm-5.4`), Grok 4.7 (`grok-4.7`), Qwen 4 Max (`qwen4-max`), Muse Wonder 1.0 (`muse-wonder-1.0`), Muse Spark 1.3 (`muse-spark-1.3`) | 35-55 | $1.25-4.00 / $0.075-0.50 / $4.25-20.00; Muse Wonder on subscription | 500K | `grok`, `qwen`, `glm`, `muse`, `wonder` |
+| **Tier 2b** | Review-panel and fallback tier. Terra follows the unchanged general 429 count: first two other 429s go back to Claude Code, third parks Terra; immediate-switch errors switch at once. The historical 2026-11-12 next model was GLM-5.3; the desired replacement is GLM 5.4 (see README). | GPT-6.1 Terra (`gpt-6.1-terra`), GLM 5.4 (`glm-5.4`), Qwen 4 Max (`qwen4-max`), Muse Wonder 1.0 (`muse-wonder-1.0`) | 42-51 | $1.00-4.00 / $0.05-0.26 / $4.40-20.00; Muse Wonder on subscription | 900K | none |
+| **Tier 3** | GLM 5.4 first; unchanged relative positions. | GLM 5.4 (`glm-5.4`), Qwen 4 Max (`qwen4-max`) | 42-43 | $1.40-1.50 / $0.075-0.26 / $4.40-4.50 | 900K | none |
+| **Tier 4** | Budget. Bulk and low-stakes work. | GPT-6 Luna (`gpt-6-luna`), Muse Ember 1.0 (`muse-ember-1.0`, own window 1M, second place per issue 523), Claude Haiku 5.5 (`claude-haiku-5-5`, unscored, placed by the owner), Grok 4.7 (`grok-4.7`, last because its own window is 500K) | 28-37 | $0.10-2.00 / $0.004-0.50 / $0.50-6.00 | 500K | none |
 
 **Note on Tier 0 versus Tier 1a.** Tier 0 is a price category, not a capability step: Opus 5.5 and
 Sonnet 5.5 outscore both Tier 0 models on overall intelligence. Tier 0 is kept for the cases where
@@ -251,6 +253,8 @@ Intelligence Index v5.0.2 (same numbers as table 2a):
 
 ## 4. Removed and excluded models
 
+The reasons below were decided on v4.3.2 numbers.
+
 | Model | Decision | Why |
 |---|---|---|
 | GLM-5.3 (`glm-5.3`) | Removed from package 2026-11-30 | Owner-directed in-place replacement by `glm-5.4` (issue 926), not a measured score/price comparison. Old measurements stay historical. External Coder slots still require coordination. |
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
