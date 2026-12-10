e0a5fb385b12e49688363bd4ce40170ba7c88045
Review one task for spec compliance.

Task brief: 
## Task 24: Add the Part A CHANGELOG entry

Covers: REQ-10, REQ-11

Depends on: Task 22

Edit CHANGELOG.md under [Unreleased], next to the entry added in Task 10: add "### MODEL-TIERS.md moves to Artificial Analysis Intelligence Index v5.0.2" with bullets: scores and prices re-read on the run date, rows added for Muse Ember 1.0, GPT-6.2 Sol and GPT-6.2 Astra (the last two unplaced), models not found on v5 kept in a v4.3.2 table, v4.3.2 and v5 numbers are not comparable (Artificial Analysis publishes no conversion), no tier changed by this edit. Name the count of models kept on v4.3.2 from the page.

Acceptance criteria (ids T24.AC1 to T24.AC1):
- T24.AC1: git diff shows one added CHANGELOG entry and no other change to CHANGELOG.md in this task.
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
Start sha: e0a5fb385b12e49688363bd4ce40170ba7c88045
Diff against the start snapshot: 
Reviewed tree: f45d727f6365334aa34eb75d7ca3f2c7dcdb3199   (start tree: e0a5fb385b12e49688363bd4ce40170ba7c88045)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
M	CHANGELOG.md

--- M CHANGELOG.md (135059 bytes)
(large file: its diff against the start snapshot follows; read the file at the path above for full context)
@@ -11,6 +11,14 @@ All notable changes to IronClaude are documented in this file.
 - Coder dependency: `T4Model04=muse-ember-1.0` and `T4Model04_WINDOW=1000000` must exist in the workspace env file before this reaches master, because ccsession downloads the model data from master at launch and a workspace without `T4Model04` stops tier-mode launches with a message naming the missing slot. The Coder side is already live in the central defaults; Tier 2 and Tier 4 windows stay 500000.
 - Known limit: a tier request that cannot use Luna falls back to Ember first, but a request that names `claude-gw-muse-ember-1.0` has no backup, because Ember's own 1,000,000 window is above every other Tier 4 slot.
 
+### MODEL-TIERS.md moves to Artificial Analysis Intelligence Index v5.0.2
+
+- Scores and prices in `MODEL-TIERS.md` were re-read from the Artificial Analysis pages on 2026-12-09: Intelligence, HLE-Diamond, Terminal-Bench 4.0, the three token prices and the dollars-per-task figure.
+- Rows were added for Muse Ember 1.0 (Tier 4), GPT-6.2 Sol and GPT-6.2 Astra. The last two are listed as Candidate (not placed) and no tier uses them.
+- 5 models were not found on v5.0.2 and stay in a separate table with their v4.3.2 numbers: GPT-5.6 Sol, Claude Opus 4.8, Claude Opus 4.7, Claude Haiku 4.5 (reasoning) and DeepSeek V4.1 Flash.
+- v4.3.2 and v5.0.2 numbers are not comparable: Artificial Analysis publishes no conversion between the two versions, so none was applied.
+- This edit changes no tier. Sentences of the owner's rationale that the new scores make false were left as written and are listed in the pull request description.
+
 ### Breaking: six more agents removed (IronClaude issue 1188)
 
 - `business-panel-experts` is removed: it was a persona agent that no command or skill named. Its plugin copy under `plugins/superclaude/agents/` is removed too. The installer removes an unchanged installed copy through the retire step. The retire step removes only copies whose bytes match a released tag (v5.0.0, v6.0.0 or v6.1.0), so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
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
