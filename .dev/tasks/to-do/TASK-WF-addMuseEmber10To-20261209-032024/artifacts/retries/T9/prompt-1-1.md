e845a89df95460704566098176a59ffac8b2fa75
Review one task for spec compliance.

Task brief: 
## Task 9: Make the two Part B edits in MODEL-TIERS.md

Covers: REQ-10

Depends on: Task 3

Edit src/superclaude/skills/ccsession-tag/MODEL-TIERS.md in exactly two places (read the file first). First, the paragraph at about :46-52 ("A named ID is not a pin..."): keep the paragraph and replace only the clause that calls muse-ember-1.0 a model in no tier with: on 2026-11-30 muse-ember-1.0 was such a model and was served for one user, which does not establish acceptance for every user; it joined Tier 4 on the date of the Task 2 version (issue 523), so it now has a tier fallback chain, while a named request for it has none because its 1,000,000 window is above every other Tier 4 slot. The last sentence of that paragraph ("No tier placement, window or runtime access rule changes here.") stays as written; it is classified in Task 23. Second, the Tier 4 row of the table in section 1 at about :103: list GPT-6 Luna, Muse Ember 1.0 (muse-ember-1.0, own window 1M, second place per issue 523), Claude Haiku 5.5, Grok 4.7 in that order; do not write a decision date for the placement; leave the Intelligence, price and window cells for commit 2. Touch nothing else, including the header (the header bullet is added in Task 21).

Acceptance criteria (ids T9.AC1 to T9.AC2):
- T9.AC1: git diff for MODEL-TIERS.md shows changes only in those two places and no line removed other than the replaced clause and the replaced row text.
- T9.AC2: The words "suggested", "recommend" and "replace" do not appear in the added text; no tier other than Tier 4 changes; the added text contains no date other than the one derived from the Task 2 version, except the existing "2026-11-30" kept from the paragraph.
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
Start sha: e845a89df95460704566098176a59ffac8b2fa75
Diff against the start snapshot: 
Reviewed tree: 5f234d26d74d9905716e6e02ccb5398b5534780f   (start tree: e845a89df95460704566098176a59ffac8b2fa75)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t9-diff.txt
M	src/superclaude/skills/ccsession-tag/MODEL-TIERS.md

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t9-diff.txt (1328 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t9-diff.txt
@@ -0,0 +1,17 @@
+ src/superclaude/skills/ccsession-tag/MODEL-TIERS.md | 8 +++++---
+ 1 file changed, 5 insertions(+), 3 deletions(-)
+-switched to another model); one such model, `muse-ember-1.0`, was served on 2026-11-30 for one
+-user, which does not establish acceptance for every user. Agent files may name such a model
++switched to another model); on 2026-11-30 `muse-ember-1.0` was such a model and was served for
++one user, which does not establish acceptance for every user; it joined Tier 4 on 2026-12-09
++(issue 523), so it now has a tier fallback chain, while a named request for it has none because
++its 1,000,000 window is above every other Tier 4 slot. Agent files may name such a model
+-| **Tier 4** | Budget. Bulk and low-stakes work. | GPT-6 Luna (`gpt-6-luna`), Claude Haiku 5.5 (`claude-haiku-5-5`, unscored, placed by the owner), Grok 4.7 (`grok-4.7`, last because its own window is 500K) | 38.1 (Luna); Haiku 5.5 not scored yet | $0.10 / $0
++| **Tier 4** | Budget. Bulk and low-stakes work. | GPT-6 Luna (`gpt-6-luna`), Muse Ember 1.0 (`muse-ember-1.0`, own window 1M, second place per issue 523), Claude Haiku 5.5 (`claude-haiku-5-5`, unscored, placed by the owner), Grok 4.7 (`grok-4.7`, last becaus
+== forbidden words in added text:
+0
+== dashes in added text:
+0
+== dates in added text:
+      1 2026-11-30
+      1 2026-12-09
--- M src/superclaude/skills/ccsession-tag/MODEL-TIERS.md (24676 bytes)
(large file: read it at the path above)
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
