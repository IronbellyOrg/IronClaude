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
Reviewed tree: 93c5b380751ec240e0ba2da0468f5cc74ff25cde   (start tree: e41908ccba87eefe4d13545c90f346857c1c2f94)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t23-unedited-check.txt
M	src/superclaude/skills/ccsession-tag/MODEL-TIERS.md

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md (44311 bytes)
(large file: read it at the path above)
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t23-unedited-check.txt (1192 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t23-unedited-check.txt
@@ -0,0 +1,29 @@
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
+C34 FALSE-BY-SCORES unchanged since HEAD
+C35 FALSE-BY-SCORES unchanged since HEAD
+C36 FALSE-BY-SCORES unchanged since HEAD
+28 false-sentence quotes checked, 0 edited since HEAD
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
