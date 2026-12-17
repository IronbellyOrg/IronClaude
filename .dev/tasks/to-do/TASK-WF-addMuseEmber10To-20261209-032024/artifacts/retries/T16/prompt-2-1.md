5fe09cfde4187a706a97b2746858f9b7a36e2cf8
Review one task for spec compliance.

Task brief: 
## Task 16: Collect Artificial Analysis v5.0.2 evidence for the Anthropic models

Covers: REQ-11

Depends on: Task 15

Same method and rules as Task 15 (append to ./artifacts/v5-evidence.csv, raw extracts under /tmp, effort named, index-version rule and part-a-stop.md, same_as_earlier_read from ./artifacts/earlier-read-values.csv) for these models: Claude Opus 5.5, Claude Sonnet 5.5, Claude Fable 5.1, Claude Haiku 5.5, Claude Opus 4.8, Claude Opus 4.7, Claude Haiku 4.5 (reasoning). Use each model's own AA page and the Anthropic provider page https://artificialanalysis.ai/providers/anthropic. Note whether a Claude row carries Anthropic's default-fallback behavior as the AA page labels it (footnote [a] of MODEL-TIERS.md), and record Haiku 5.5's price basis (up to 100K tokens versus above) from the page. Sonnet 5.5 cached input: record exactly what AA prints; do not compute.

Acceptance criteria (ids T16.AC1 to T16.AC2):
- T16.AC1: ./artifacts/v5-evidence.csv has seven field rows for each of the seven models (49 rows, or "not found" rows) with quote and source_url on every row.
- T16.AC2: Haiku 5.5 rows state the price basis; the Sonnet 5.5 cached-input row states whether AA printed a dollar value.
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
Start sha: 5fe09cfde4187a706a97b2746858f9b7a36e2cf8
Diff against the start snapshot: 
Reviewed tree: b1aece3bf5241d6b6075265e7ea6ef4d57b0a2c4   (start tree: 5fe09cfde4187a706a97b2746858f9b7a36e2cf8)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/part-a-stop.md
M	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/part-a-stop.md (980 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/part-a-stop.md
@@ -0,0 +1,9 @@
+# Part A stops: models that stay in the v4.3.2 table although a score was read
+
+Rule (Task 15): if a page does not show Intelligence Index v5.0.2 for a model, or Terminal-Bench 4.1 feeds the Terminal-Bench 4.0 value, the model is recorded here, its number is not labeled v5.0.2, and it stays in table 2b with its old numbers.
+
+## Claude Haiku 4.5 (reasoning)
+
+- Page: https://artificialanalysis.ai/models/claude-4-5-haiku (also listed at https://artificialanalysis.ai/models/creators/anthropic)
+- Quote: "Claude 4.5 Haiku (Reasoning) scores 7 on the Artificial Analysis Intelligence Index"
+- Why: neither the model page, the creator page nor the https://artificialanalysis.ai/models leaderboard text prints an index version for this model or names it, so a v5.0.2 score is not proved. The older v4.3.2 provider listing (https://artificialanalysis.ai/providers/anthropic) shows no score for it. The value 7 stays in ./v5-evidence.csv for the record and is not written to table 2a.
--- M .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv (52282 bytes)
(large file: read it at the path above)
Delta diff from the previous reviewed tree (empty on the first review): @@ -97,20 +97,20 @@ Claude Haiku 5.5,claude-haiku-5-5,claude-haiku-5-5,input,0.10,max (no fallback l
 Claude Haiku 5.5,claude-haiku-5-5,claude-haiku-5-5,cached_input,0.01,max (no fallback label on page),"none printed on model page; v5.0.2 on /models leaderboard (model listed in its chart, no score text there); creator page lists same score",4.0 and 4.1 listed; 4.0 used,https://artificialanalysis.ai/articles/claude-haiku-5-5,2026-12-09T04:46:52Z,Cache reads $0.01 ($0.05 above 100k) (AA launch article; up-to-100K tier used; model page and providers page print no cache dollar value in text),yes
 Claude Haiku 5.5,claude-haiku-5-5,claude-haiku-5-5,output,0.50,max (no fallback label on page),"none printed on model page; v5.0.2 on /models leaderboard (model listed in its chart, no score text there); creator page lists same score",4.0 and 4.1 listed; 4.0 used,https://artificialanalysis.ai/models/claude-haiku-5-5,2026-12-09T04:46:52Z,"Claude Haiku 5.5 costs $0.10 per 1M input tokens and $0.50 per 1M output tokens (based on Anthropic's API) | model page prints only this one price (no tiers). AA article articles/claude-haiku-5-5: up to 100k tokens $0.10/$0.50, above 100k $0.50/$2.50. Value i
 Claude Haiku 5.5,claude-haiku-5-5,claude-haiku-5-5,aa_cost_per_task,0.41,max (no fallback label on page),"none printed on model page; v5.0.2 on /models leaderboard (model listed in its chart, no score text there); creator page lists same score",4.0 and 4.1 listed; 4.0 used,https://artificialanalysis.ai/models/claude-haiku-5-5,2026-12-09T04:46:52Z,"On average, it costs $0.41 per task to evaluate Claude Haiku 5.5 (Max) on the Intelligence Index.",yes
-Claude Opus 4.8,claude-opus-4-8,claude-opus-4-8,intelligence,not found,none (no v5 score),v4.3.2 (printed on this model page; NOT v5.0.2; creator page shows no v5 score for this model),none listed (page has no benchmark list; v4.3.2 index description names Terminal-Bench 4.0 but prints no per-model value),https://artificialanalysis.ai/models/claude-opus-4-8,2026-12-09T04:46:52Z,"No v5.0.2 score for this model: the page prints Intelligence Index v4.3.2 and the creator page shows no v5 score. Page value at v4.3.2 was 42. Original quote: Claude Opus 4.8 (Max) scores 42 on the Artificial Analysis
-Claude Opus 4.8,claude-opus-4-8,claude-opus-4-8,hle_diamond,not found,none (no v5 score),v4.3.2 (printed on this model page; NOT v5.0.2; creator page shows no v5 score for this model),none listed (page has no benchmark list; v4.3.2 index description names Terminal-Bench 4.0 but prints no per-model value),https://artificialanalysis.ai/models/claude-opus-4-8,2026-12-09T04:46:52Z,"No v5.0.2 score for this model: the page prints Intelligence Index v4.3.2 and the creator page shows no v5 score. Page value at v4.3.2 was n/a. Original quote: NOT PRINTED: the page has no ""evaluated ... on the follow
-Claude Opus 4.8,claude-opus-4-8,claude-opus-4-8,terminal_bench_4_0,not found,none (no v5 score),v4.3.2 (printed on this model page; NOT v5.0.2; creator page shows no v5 score for this model),none listed (page has no benchmark list; v4.3.2 index description names Terminal-Bench 4.0 but prints no per-model value),https://artificialanalysis.ai/models/claude-opus-4-8,2026-12-09T04:46:52Z,No v5.0.2 score for this model: the page prints Intelligence Index v4.3.2 and the creator page shows no v5 score. Page value at v4.3.2 was n/a. Original quote: NOT PRINTED: no per-benchmark values on the page; v4
-Claude Opus 4.8,claude-opus-4-8,claude-opus-4-8,input,not found,none (no v5 score),v4.3.2 (printed on this model page; NOT v5.0.2; creator page shows no v5 score for this model),none listed (page has no benchmark list; v4.3.2 index description names Terminal-Bench 4.0 but prints no per-model value),https://artificialanalysis.ai/models/claude-opus-4-8,2026-12-09T04:46:52Z,No v5.0.2 score for this model: the page prints Intelligence Index v4.3.2 and the creator page shows no v5 score. Page value at v4.3.2 was 5.00. Original quote: Claude Opus 4.8 (Max) costs $5.00 per 1M input tokens and $25.00
-Claude Opus 4.8,claude-opus-4-8,claude-opus-4-8,cached_input,not found,none (no v5 score),v4.3.2 (printed on this model page; NOT v5.0.2; creator page shows no v5 score for this model),none listed (page has no benchmark list; v4.3.2 index description names Terminal-Bench 4.0 but prints no per-model value),https://artificialanalysis.ai/articles/claude-opus-4-8-analysis-and-benchmarks,2026-12-09T04:46:52Z,"No v5.0.2 score for this model: the page prints Intelligence Index v4.3.2 and the creator page shows no v5 score. Page value at v4.3.2 was 0.50. Original quote: 90% discount for cache hits ($
-Claude Opus 4.8,claude-opus-4-8,claude-opus-4-8,output,not found,none (no v5 score),v4.3.2 (printed on this model page; NOT v5.0.2; creator page shows no v5 score for this model),none listed (page has no benchmark list; v4.3.2 index description names Terminal-Bench 4.0 but prints no per-model value),https://artificialanalysis.ai/models/claude-opus-4-8,2026-12-09T04:46:52Z,No v5.0.2 score for this model: the page prints Intelligence Index v4.3.2 and the creator page shows no v5 score. Page value at v4.3.2 was 25.00. Original quote: Claude Opus 4.8 (Max) costs $5.00 per 1M input tokens and $25.
-Claude Opus 4.8,claude-opus-4-8,claude-opus-4-8,aa_cost_per_task,not found,none (no v5 score),v4.3.2 (printed on this model page; NOT v5.0.2; creator page shows no v5 score for this model),none listed (page has no benchmark list; v4.3.2 index description names Terminal-Bench 4.0 but prints no per-model value),https://artificialanalysis.ai/models/claude-opus-4-8,2026-12-09T04:46:52Z,"No v5.0.2 score for this model: the page prints Intelligence Index v4.3.2 and the creator page shows no v5 score. Page value at v4.3.2 was 4.08. Original quote: On average, it costs $4.08 per task to evaluate Clau
-Claude Opus 4.7,claude-opus-4-7,claude-opus-4-7,intelligence,not found,none (no v5 score),v4.3.2 (printed on this model page; NOT v5.0.2; score is an AA estimate; creator page shows no v5 score for this model),none listed (page has no benchmark list),https://artificialanalysis.ai/models/claude-opus-4-7,2026-12-09T04:46:52Z,"No v5.0.2 score for this model: the page prints Intelligence Index v4.3.2 and the creator page shows no v5 score. Page value at v4.3.2 was 41. Original quote: Claude Opus 4.7 (Max) scores 41 (estimated) on the Artificial Analysis Intelligence Index | Artificial Analysis In
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:100-113 anchor="listing every URL tried" chk=n,n,n,y family=urls-tried-incomplete fix=add https://artificialanalysis.ai/providers/anthropic to the URLs tried in the 14 Opus 4.8 and Opus 4.7 rows first=A1 origin=new: the URLs tried in the not found rows of Opus 4.8 and Opus 4.7 omit the Anthropic provider page, which the task names as a source.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:100
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:101
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:102
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:103
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:104
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:105
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:106
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:107
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:108
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:109
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:110
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:111
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:112
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/v5-evidence.csv:113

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
