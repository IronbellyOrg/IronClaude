9d7f6668df84c13cec742971eb2a2fb15c3cdc5c
Review one task for spec compliance.

Task brief: 
## Task 5: Add four tier-data tests to test_ccsession_tiers.py

Covers: REQ-05

Depends on: Task 4

Add these tests to tests/unit/test_ccsession_tiers.py, reusing its helpers (_defaults, TIER_BLOCK, models.resolve_tiers, models.model_window, models.load) in the style of the tests near :250-265 and :279-291. test_tier4_order_is_luna_ember_haiku_grok: with TIER_BLOCK the resolved tier4 models equal [("T4Model01","gpt-6-luna",850000), ("T4Model04","muse-ember-1.0",1000000), ("T4Model02","claude-haiku-5-5",900000), ("T4Model03","grok-4.7",500000)] and the tier window is 500000. test_workspace_env_without_t4model04_names_the_missing_slot: TIER_BLOCK without the two T4Model04 lines raises or reports an error whose text names T4Model04 and tier4. test_ember_window_comes_from_t4model04: models.model_window("muse-ember-1.0") equals (1000000, "T4Model04") with TIER_BLOCK, and equals (1000000, "not in any tier; 1M list") when no defaults file is set. test_shipped_picker_lists_muse_ember: in the bundled JSON picker.show.index("muse-ember-1.0") == 12, Ember is in picker.one_million_context, and display_overrides["muse-ember-1.0"] == "Muse Ember 1.0".

Acceptance criteria (ids T5.AC1 to T5.AC2):
- T5.AC1: The four new tests exist with these names and pass: uv run pytest tests/unit/test_ccsession_tiers.py::test_tier4_order_is_luna_ember_haiku_grok tests/unit/test_ccsession_tiers.py::test_workspace_env_without_t4model04_names_the_missing_slot tests/unit/test_ccsession_tiers.py::test_ember_window_comes_from_t4model04 tests/unit/test_ccsession_tiers.py::test_shipped_picker_lists_muse_ember -q shows 4 passed (node ids are used because a -k filter would also select the existing test_workspace_env_without_t2b_slots_names_the_missing_slot).
- T5.AC2: Temporarily removing the T4Model04 lines from TIER_BLOCK makes test_tier4_order_is_luna_ember_haiku_grok fail (shown once in the task log, then restored).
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
Start sha: 9d7f6668df84c13cec742971eb2a2fb15c3cdc5c
Diff against the start snapshot: 
Reviewed tree: b430025652ce37547185825159e2b28c31412ca8   (start tree: 9d7f6668df84c13cec742971eb2a2fb15c3cdc5c)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t5-tests.log
M	tests/unit/test_ccsession_tiers.py

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t5-tests.log (600 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t5-tests.log
@@ -0,0 +1,10 @@
+== four new tests
+
+tests/unit/test_ccsession_tiers.py ....                                  [100%]
+
+============================== 4 passed in 0.61s ===============================
+== negative check: T4Model04 lines removed from TIER_BLOCK (temporary copy of the file, original untouched)
+E   ValueError: T4Model04 is not set (needed by tier4)
+=========================== short test summary info ============================
+FAILED tests/unit/_neg_tmp_test_ccsession_tiers.py::test_tier4_order_is_luna_ember_haiku_grok
+============================== 1 failed in 0.66s ===============================
--- M tests/unit/test_ccsession_tiers.py (169169 bytes)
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
