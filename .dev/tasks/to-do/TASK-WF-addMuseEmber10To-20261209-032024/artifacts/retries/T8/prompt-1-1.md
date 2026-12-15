08baad56f2b4fb34b511d51196e21674aa942ae0
Review one task for spec compliance.

Task brief: 
## Task 8: Update test_review_panel_live7.py and regenerate the packaged golden fixture

Covers: REQ-05

Depends on: Task 3

Edit tests/review/test_review_panel_live7.py: at :108 set the tier4 list to ["gpt-6-luna", "muse-ember-1.0", "claude-haiku-5-5", "grok-4.7"] and update the comment near :152 to say four models. Then regenerate tests/review/fixtures/panel-golden-packaged-tiers.json by calling pnl.sha256_json and pnl.resolve with exactly the arguments used at tests/review/test_review_panel_reflect_profile.py:79-89 (read that test to copy the call; do not hand-edit hashes). The only allowed differences in the golden file are tiers_sha256 (3 places), tiers_version from 1.3.0 to 1.4.0 (2 places) and fallback_depth from 1 to 2 for live7 t4-1 and t4-2 (Haiku moves from list index 1 to 2, panel.py:573). Any other difference means stop and report. Do not edit tests/review/fixtures/panel-golden-default-live7.json.

Acceptance criteria (ids T8.AC1 to T8.AC3):
- T8.AC1: uv run pytest tests/review -q passes with no failure.
- T8.AC2: git diff for panel-golden-packaged-tiers.json shows only the allowed fields; the count of changed lines is reported in the task log.
- T8.AC3: The check at test_review_panel_live7.py:94-112 (list length equals slot count) passes.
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
Start sha: 08baad56f2b4fb34b511d51196e21674aa942ae0
Diff against the start snapshot: 
Reviewed tree: 52f4babf42a70ed15e1c83dd3efdd9fe72ec1985   (start tree: 08baad56f2b4fb34b511d51196e21674aa942ae0)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t8-golden.log
M	tests/review/fixtures/panel-golden-packaged-tiers.json
M	tests/review/test_review_panel_live7.py

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t8-golden.log (1682 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/t8-golden.log
@@ -0,0 +1,29 @@
+style {'indent': 1} '\n' keys ['default|anthropic-only|first', 'live7|anthropic-only|first', 'tiers_sha256']
+== diff stat
+ tests/review/fixtures/panel-golden-packaged-tiers.json | 6 +++---
+ 1 file changed, 3 insertions(+), 3 deletions(-)
+== changed lines (count of + lines)
+3
+== field-level differences
+tiers_sha256 changed: True
+default .tiers_sha256 'bf3451640782c5eeb766bad17ac5d6bd80289fd0ddd33416e4da9ea33bab3dfe' -> '868d5a3bf757d748b185ead3bae05faffaa199b92d2c77487f12c2279046320b'
+default .tiers_version '1.3.0' -> '1.4.0'
+live7 .reviewers[5].fallback_depth 1 -> 2
+live7 .reviewers[6].fallback_depth 1 -> 2
+live7 .tiers_sha256 'bf3451640782c5eeb766bad17ac5d6bd80289fd0ddd33416e4da9ea33bab3dfe' -> '868d5a3bf757d748b185ead3bae05faffaa199b92d2c77487f12c2279046320b'
+live7 .tiers_version '1.3.0' -> '1.4.0'
+reviewers[5],[6] ids: t4-1 t4-2
+tests/review/test_review_stoprule_roundtrip.py ....................      [ 95%]
+tests/review/test_review_telemetry.py ..............................     [ 98%]
+tests/review/test_review_verify_citations.py .........                   [100%]
+
+======================== 801 passed, 1 skipped in 6.86s ========================
+
+======================= 1 passed, 14 deselected in 0.41s =======================
+ .../cli/review/data/review-tiers.default.json      |  4 +-
+ .../skills/ccsession-tag/ccsession-models.json     | 10 ++-
+ .../fixtures/panel-golden-packaged-tiers.json      |  6 +-
+ tests/review/test_review_panel_live7.py            |  4 +-
+ tests/skills/test_model_alias_policy.py            |  8 ++-
+ tests/unit/test_ccsession_tiers.py                 | 79 +++++++++++++++++++++-
+ 6 files changed, 97 insertions(+), 14 deletions(-)
--- M tests/review/fixtures/panel-golden-packaged-tiers.json (4219 bytes)
@@ -1,5 +1,5 @@
 {
- "default|anthropic-only|first": "{\"environment\":\"anthropic-only\",\"review_kind\":\"first\",\"reviewers\":[{\"alias\":\"claude-gw-tier1b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"sonnet\",\"model\":\"claude-sonnet-5-5\",\"model_name\":\"Claude Sonnet 5.5\",\"reviewer_id\":\"t1b-1\",\"seed\":null,\"slot_id\":\"t1b\",\"stand_in\":false,\"strategy\":\"fixed\",\"tier\":\"tier1b\"},{\"alias\":\"claude-gw-tier2[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2-1\",\"seed\":\"1228767805|t2|1\",\"slot_id\":\"t2\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-1\",\"seed\":\"1228767805|t3|1\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-2\",\"seed\":\"1228767805|t3|2\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"}],\"run_id\":\"golden-run\",\"schema\":\"review-panel-resolution/1\",\"template_id\":\"default\",\"template_sha256\":\"fd2ef963a5c5e6dab3f405ebe980523101bca51802fe372fc019927a787146ba\",\"template_version\":\"1.0.0\",\"tiers_sha256\":\"bf3451640782c5eeb766bad17ac5d6bd80289fd0ddd33416e4da9ea33bab3dfe\",\"tiers_version\":\"1.3.0\"}",
- "live7|anthropic-only|first": "{\"environment\":\"anthropic-only\",\"review_kind\":\"first\",\"reviewers\":[{\"alias\":\"claude-gw-tier1b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"sonnet\",\"model\":\"claude-sonnet-5-5\",\"model_name\":\"Claude Sonnet 5.5\",\"reviewer_id\":\"t1b-1\",\"seed\":null,\"slot_id\":\"t1b\",\"stand_in\":false,\"strategy\":\"fixed\",\"tier\":\"tier1b\"},{\"alias\":\"claude-gw-tier2[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2-1\",\"seed\":\"1228767805|t2|1\",\"slot_id\":\"t2\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2\"},{\"alias\":\"claude-gw-tier2b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2b-1\",\"seed\":\"1228767805|t2b|1\",\"slot_id\":\"t2b\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2b\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-1\",\"seed\":\"1228767805|t3|1\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-2\",\"seed\":\"1228767805|t3|2\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier4[1m]\",\"fallback_depth\":1,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t4-1\",\"seed\":\"1228767805|t4|1\",\"slot_id\":\"t4\",\"stand_in\":false,\"strategy\":\"random\",\"tier\":\"tier4\"},{\"alias\":\"claude-gw-tier4[1m]\",\"fallback_depth\":1,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t4-2\",\"seed\":\"1228767805|t4|2\",\"slot_id\":\"t4\",\"stand_in\":false,\"strategy\":\"random\",\"tier\":\"tier4\"}],\"run_id\":\"golden-run\",\"schema\":\"review-panel-resolution/1\",\"template_id\":\"live7\",\"template_sha256\":\"191ea47fb9c5617b24e132c81e173fb0f67896c22be122736ffb9e4bc463a848\",\"template_version\":\"1.0.0\",\"tiers_sha256\":\"bf3451640782c5eeb766bad17ac5d6bd80289fd0ddd33416e4da9ea33bab3dfe\",\"tiers_version\":\"1.3.0\"}",
- "tiers_sha256": "bf3451640782c5eeb766bad17ac5d6bd80289fd0ddd33416e4da9ea33bab3dfe"
+ "default|anthropic-only|first": "{\"environment\":\"anthropic-only\",\"review_kind\":\"first\",\"reviewers\":[{\"alias\":\"claude-gw-tier1b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"sonnet\",\"model\":\"claude-sonnet-5-5\",\"model_name\":\"Claude Sonnet 5.5\",\"reviewer_id\":\"t1b-1\",\"seed\":null,\"slot_id\":\"t1b\",\"stand_in\":false,\"strategy\":\"fixed\",\"tier\":\"tier1b\"},{\"alias\":\"claude-gw-tier2[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2-1\",\"seed\":\"1228767805|t2|1\",\"slot_id\":\"t2\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-1\",\"seed\":\"1228767805|t3|1\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-2\",\"seed\":\"1228767805|t3|2\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"}],\"run_id\":\"golden-run\",\"schema\":\"review-panel-resolution/1\",\"template_id\":\"default\",\"template_sha256\":\"fd2ef963a5c5e6dab3f405ebe980523101bca51802fe372fc019927a787146ba\",\"template_version\":\"1.0.0\",\"tiers_sha256\":\"868d5a3bf757d748b185ead3bae05faffaa199b92d2c77487f12c2279046320b\",\"tiers_version\":\"1.4.0\"}",
+ "live7|anthropic-only|first": "{\"environment\":\"anthropic-only\",\"review_kind\":\"first\",\"reviewers\":[{\"alias\":\"claude-gw-tier1b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"sonnet\",\"model\":\"claude-sonnet-5-5\",\"model_name\":\"Claude Sonnet 5.5\",\"reviewer_id\":\"t1b-1\",\"seed\":null,\"slot_id\":\"t1b\",\"stand_in\":false,\"strategy\":\"fixed\",\"tier\":\"tier1b\"},{\"alias\":\"claude-gw-tier2[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2-1\",\"seed\":\"1228767805|t2|1\",\"slot_id\":\"t2\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2\"},{\"alias\":\"claude-gw-tier2b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2b-1\",\"seed\":\"1228767805|t2b|1\",\"slot_id\":\"t2b\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2b\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-1\",\"seed\":\"1228767805|t3|1\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-2\",\"seed\":\"1228767805|t3|2\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier4[1m]\",\"fallback_depth\":2,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t4-1\",\"seed\":\"1228767805|t4|1\",\"slot_id\":\"t4\",\"stand_in\":false,\"strategy\":\"random\",\"tier\":\"tier4\"},{\"alias\":\"claude-gw-tier4[1m]\",\"fallback_depth\":2,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t4-2\",\"seed\":\"1228767805|t4|2\",\"slot_id\":\"t4\",\"stand_in\":false,\"strategy\":\"random\",\"tier\":\"tier4\"}],\"run_id\":\"golden-run\",\"schema\":\"review-panel-resolution/1\",\"template_id\":\"live7\",\"template_sha256\":\"191ea47fb9c5617b24e132c81e173fb0f67896c22be122736ffb9e4bc463a848\",\"template_version\":\"1.0.0\",\"tiers_sha256\":\"868d5a3bf757d748b185ead3bae05faffaa199b92d2c77487f12c2279046320b\",\"tiers_version\":\"1.4.0\"}",
+ "tiers_sha256": "868d5a3bf757d748b185ead3bae05faffaa199b92d2c77487f12c2279046320b"
 }
--- M tests/review/test_review_panel_live7.py (9467 bytes)
@@ -105,7 +105,7 @@ def _assert_tiers_match_ccsession_slots(tiers):
         ],
         "tier2b": ["gpt-6.1-terra", "glm-5.4", "qwen4-max", "muse-wonder-1.0"],
         "tier3": ["glm-5.4", "qwen4-max"],
-        "tier4": ["gpt-6-luna", "claude-haiku-5-5", "grok-4.7"],
+        "tier4": ["gpt-6-luna", "muse-ember-1.0", "claude-haiku-5-5", "grok-4.7"],
     }
     for tier, models in expected.items():
         assert tiers["aliases"][tier]["models"] == models
@@ -149,7 +149,7 @@ def test_gateway_resolves_all_seven_with_the_packaged_tier2b(tiers, live7):
     assert got["t2b-1"]["model"] in tiers["aliases"]["tier2b"]["models"]
     assert got["t2b-1"]["alias"] == "claude-gw-tier2b[1m]"
     assert got["t2-1"]["model"] != got["t2b-1"]["model"]
-    # Tier 4 lists three models (Luna, Haiku 5.5, Grok 4.7) and Tier 3 two (GLM, Qwen); the
+    # Tier 4 lists four models (Luna, Ember, Haiku 5.5, Grok 4.7) and Tier 3 two (GLM, Qwen); the
     # distinctness rule applies while another candidate exists.
     assert got["t4-1"]["model"] != got["t4-2"]["model"]
     assert {got["t4-1"]["model"], got["t4-2"]["model"]} <= set(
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
