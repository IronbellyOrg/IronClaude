b0d0f5190a4d202f4e01f301fec875f2434d48de
Review one task for spec compliance.

Task brief: 
## Task 11: Update docs/reference/review-panel-live7.md and model-aliases.md

Covers: REQ-10

Depends on: Task 3, Task 7, Task 8

Edit docs/reference/review-panel-live7.md at about :13, :46 and :52: where Tier 4 is described as GPT-6 Luna, Claude Haiku 5.5 and Grok 4.7, list GPT-6 Luna, Muse Ember 1.0, Claude Haiku 5.5 and Grok 4.7 (read each line first; keep all other words). Edit docs/reference/model-aliases.md: leave the dated observations at about :81, :93 and :121 as written and add one dated note after the table that holds them: from the date of the Task 2 version Muse Ember 1.0 is Tier 4's second model (issue 523), and a named request for it has no eligible backup because its 1,000,000 window is larger than every other Tier 4 slot; this is a known limit, not a design goal. Do not edit docs/testing/v5.0.0/sysop/E01-ccsession-tier-policy.md (it describes the 5.0.0 layout).

Acceptance criteria (ids T11.AC1 to T11.AC2):
- T11.AC1: git diff shows the three review-panel-live7.md lines changed and one added note in model-aliases.md; E01-ccsession-tier-policy.md is untouched.
- T11.AC2: uv run pytest tests/skills tests/review -q -k "alias or live7" shows no new failure.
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
Start sha: b0d0f5190a4d202f4e01f301fec875f2434d48de
Diff against the start snapshot: 
Reviewed tree: c01ade57f6014f4b4eb718c142837251fda70888   (start tree: b0d0f5190a4d202f4e01f301fec875f2434d48de)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t11-checks.txt
M	docs/reference/model-aliases.md
M	docs/reference/review-panel-live7.md

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t11-checks.txt (359 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t11-checks.txt
@@ -0,0 +1,9 @@
+ docs/reference/model-aliases.md      | 2 ++
+ docs/reference/review-panel-live7.md | 6 +++---
+ 2 files changed, 5 insertions(+), 3 deletions(-)
+dashes in added lines: 0
+0
+== tests (alias or live7)
+tests/review/test_review_panel_live7.py ...............                  [100%]
+
+===================== 225 passed, 5738 deselected in 4.31s =====================
--- M docs/reference/model-aliases.md (40169 bytes)
(large file: read it at the path above)
--- M docs/reference/review-panel-live7.md (7998 bytes)
@@ -10,7 +10,7 @@ Issue #346. This page records the panel shape for the live gateway, the `tier2b`
 | `t2` | `tier2` | 1 | random | parallel reviewer |
 | `t2b` | `tier2b` | 1 | random | parallel reviewer |
 | `t3` | `tier3` | 2 | random | parallel reviewers |
-| `t4` | `tier4` | 2 | random | parallel reviewers drawn from GPT-6 Luna, Claude Haiku 5.5 and Grok 4.7 (`distinct_across_slots` keeps the two draws different) |
+| `t4` | `tier4` | 2 | random | parallel reviewers drawn from GPT-6 Luna, Muse Ember 1.0, Claude Haiku 5.5 and Grok 4.7 (`distinct_across_slots` keeps the two draws different) |
 
 Seven reviewers, one Sonnet anchor and six parallel. The file is `src/superclaude/cli/review/data/review-panel.live7.json`; `@live7` is unchanged by the default-panel change described in the next section.
 
@@ -43,13 +43,13 @@ The experiments ran this shape with Claude Haiku 5.5 standing in for every non-S
 | 1 Sonnet + 3 Haiku (the shape of the `@classic` panel, the default before `@wonsol`) | 15.7 and 15.3 (two batches of 6) | 63.0 and 63.0 |
 | 1 Sonnet + 6 Haiku (this shape) | 19.3 and 17.7 (two batches of 6) | 53.0 and 56.8 |
 
-Pooled over both batches the extra Haiku reviewers add about 3 fixed defects per run (p = 0.013); the second batch alone is +2.3 (p = 0.17). These are Haiku stand-ins: the live Tier 2, 2b and 3 models are not Haiku, and Tier 4 mixes GPT-6 Luna, Claude Haiku 5.5 and Grok 4.7 (Haiku 5.5 is a real Tier 4 model). The live-environment evals in `.dev/research/346-review-loop-experiments/p20/live-evals/` exist to measure that.
+Pooled over both batches the extra Haiku reviewers add about 3 fixed defects per run (p = 0.013); the second batch alone is +2.3 (p = 0.17). These are Haiku stand-ins: the live Tier 2, 2b and 3 models are not Haiku, and Tier 4 mixes GPT-6 Luna, Muse Ember 1.0, Claude Haiku 5.5 and Grok 4.7 (Haiku 5.5 is a real Tier 4 model). The live-environment evals in `.dev/research/346-review-loop-experiments/p20/live-evals/` exist to measure that.
 
 ## `tier2b`
 
 `tier2b` is declared in `review-tiers.default.json` with the gateway alias `claude-gw-tier2b[1m]` and, in packaged order, `gpt-6.1-terra`, `glm-5.4`, `qwen4-max`, `muse-wonder-1.0`. The owner-supplied 2026-11-11 list used `glm-5.3` and `Qwen3.8-max`; issue 926 replaces them in place on 2026-11-30, not as a new measurement of the historical experiment. `anthropic-only` still resolves it to the Haiku stand-in.
 
-Packaged Tier 3 is GLM 5.4 and Qwen 4 Max, and Tier 4 remains GPT-6 Luna, Claude Haiku 5.5 and Grok 4.7 (issue 488 layout, with issue 926's in-place GLM/Qwen replacements). `tier2b` adds Terra and Muse Wonder 1.0 beyond what `t3` can draw; with `distinct_across_slots` the draws still differ where the pools allow. Whether the slot earns its place is a question for the live evals.
+Packaged Tier 3 is GLM 5.4 and Qwen 4 Max, and Tier 4 remains GPT-6 Luna, Muse Ember 1.0 (added in second place by issue 523), Claude Haiku 5.5 and Grok 4.7 (issue 488 layout, with issue 926's in-place GLM/Qwen replacements). `tier2b` adds Terra and Muse Wonder 1.0 beyond what `t3` can draw; with `distinct_across_slots` the draws still differ where the pools allow. Whether the slot earns its place is a question for the live evals.
 
 Packaged membership is not a deployed Coder change. Defaults inspected on 2026-11-30 still name
 the old pair; the owner-filed follow-up must update slots, short aliases and model order together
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
