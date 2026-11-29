start=44203f10c73b4f82dbcc425e45fe10d3992c2669
Review one task for spec compliance.

Task brief: Task 2: Clarify alias requests and review-seat labels in the companion references

Depends on: Task 1

In src/superclaude/skills/ccsession-tag/MODEL-TIERS.md add a concise clarification that the launcher's default aliases request tiers using [1m] subject to owner access, that this suffix is not backend identity, and that review seats are not ccsession tiers. In src/superclaude/cli/review/data/review-tiers.default.json append the review-seat-versus-tier distinction to the gateway note only. Preserve the merged PR 935 route, evaluation invalidation and availability caveats. (F1) After the final note edit, regenerate only tests/review/fixtures/panel-golden-packaged-tiers.json; its pinned hash changes by design.

Acceptance criteria:
- T2.AC1: Both companion references clearly distinguish review-seat-5a/5b/5c labels (legacy tier5a/tier5b/tier5c data keys) from ccsession tiers. MODEL-TIERS.md explains alias suffix/access without copying or changing tier membership or promising backend identity.
- T2.AC2: Parsed review JSON differs from the baseline only at environments.gateway.note; no alias, model list, order, availability, stand-in or launch mapping changes. MODEL-TIERS.md retains PR 935's selection/failover section and unchanged tier contents. No new installed-primitive instruction uses a checkout-only src/superclaude path.
- T2.AC3: Run the targeted policy and retry-alias tests and the relevant existing alias-export cases in tests/unit/test_ccsession_tiers.py, plus (F1) tests/review/test_review_panel_reflect_profile.py, whose 3 expected hashes in the golden fixture must match the final note. Confirm documentation-only scope and valid relative file/heading links. Save the observed checks under ./artifacts/; do not claim a live backend probe or issue 926's shared model-tier check ran.
Global constraints: 
- Preserve the policy, agent-file route and attribution caveats shipped in PR 935 for issue 915. Its policy is current; issue 916's agent migration alone remains pending. Record the historical owner decisions without presenting the superseded pending premise as current.
- Documentation only (F1: except the golden test data named below): no agent migration, proxy/launcher changes, model-selection/access/window/retry/reflect-default changes, new dependencies or live model evaluation. Do not modify policy-test behavior or relax its boundaries.
- Do not copy model names from tier contents into the reference page. Link its maintained tier table instead. Use stable headings/symbols rather than source/test line numbers. Date any retained inventory.
- Limit delivery changes to docs/reference/model-aliases.md, documentation text in src/superclaude/skills/ccsession-tag/MODEL-TIERS.md and the gateway note in src/superclaude/cli/review/data/review-tiers.default.json, plus (F1) test-data regeneration of tests/review/fixtures/panel-golden-packaged-tiers.json only; runtime data and frozen fixtures stay unchanged. All JSON keys/values outside that note remain byte-for-byte unchanged in parsed form. The story decision annotation is already recorded separately.
- The merged PR 935 shared-file changes have been read and there were no open PRs on the shared files. Preserve them. Issue 926 owns the shared model-tier check; this work runs its targeted regression checks. Never merge. Stage .dev/tasks including artifacts, not .dev/issues or generated .claude mirrors.

Start sha: 44203f10c73b4f82dbcc425e45fe10d3992c2669
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/data/review-tiers.default.json b/src/superclaude/cli/review/data/review-tiers.default.json
index ef608071d..f27552186 100644
--- a/src/superclaude/cli/review/data/review-tiers.default.json
+++ b/src/superclaude/cli/review/data/review-tiers.default.json
@@ -28,7 +28,7 @@
   },
   "environments": {
     "gateway": {
-      "note": "Gateway model lists are configuration, not live availability evidence. For the agent-file route, use a literal maintained picker ID in model frontmatter and Agent(subagent_type) without a model override; the exposed per-call model enum is alias-only. Fresh scratch types were undiscoverable in the issue 915 probe, so named backend delivery and no-allowed-tier downstream acceptance remain unverified. Named requests are not pins: production accepts silent tier failover. Eval scoring stops as INVALID for unserved, substituted or unknown served identity; record requested and observed served IDs separately. This note does not change panel dispatch or the headless hold.",
+      "note": "Gateway model lists are configuration, not live availability evidence. For the agent-file route, use a literal maintained picker ID in model frontmatter and Agent(subagent_type) without a model override; the exposed per-call model enum is alias-only. Fresh scratch types were undiscoverable in the issue 915 probe, so named backend delivery and no-allowed-tier downstream acceptance remain unverified. Named requests are not pins: production accepts silent tier failover. Eval scoring stops as INVALID for unserved, substituted or unknown served identity; record requested and observed served IDs separately. This note does not change panel dispatch or the headless hold. The legacy tier5a, tier5b and tier5c keys name review-seat-5a, review-seat-5b and review-seat-5c panel seats, not ccsession tiers; they do not extend the gateway-tier picker-ID authority.",
       "available": "all",
       "stand_ins": {},
       "launch": {}
diff --git a/src/superclaude/skills/ccsession-tag/MODEL-TIERS.md b/src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
index 8edcdc1a6..0de1d4e29 100644
--- a/src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
+++ b/src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
@@ -49,6 +49,12 @@ separate, without a shared request ID or guaranteed pairing. The initial respons
 miss a model field. Do not infer identity from nearby concurrent log lines or frontend telemetry,
 and do not expose secrets or unrelated request content when collecting evidence.
 
+The launcher's default aliases request tiers with `[1m]`, only for tiers the workspace owner
+may use; other alias variables remain inherited. The suffix identifies a request convention,
+not the backend that served it, and does not override the configured windows below.
+The review-panel labels `review-seat-5a`, `review-seat-5b` and `review-seat-5c` (legacy review-data
+keys `tier5a`, `tier5b`, `tier5c`) are review seats, not ccsession tiers or additions to this table.
+
 ## 1. Tiers at a glance
 
 Tier names match the Coder env slots (`T0Model01` is Tier 0, `T1aModel01` is Tier 1a); a tier is a
diff --git a/tests/review/fixtures/panel-golden-packaged-tiers.json b/tests/review/fixtures/panel-golden-packaged-tiers.json
index b842c5c97..a0c2290af 100644
--- a/tests/review/fixtures/panel-golden-packaged-tiers.json
+++ b/tests/review/fixtures/panel-golden-packaged-tiers.json
@@ -1,5 +1,5 @@
 {
- "default|anthropic-only|first": "{\"environment\":\"anthropic-only\",\"review_kind\":\"first\",\"reviewers\":[{\"alias\":\"claude-gw-tier1b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"sonnet\",\"model\":\"claude-sonnet-5-5\",\"model_name\":\"Claude Sonnet 5.5\",\"reviewer_id\":\"t1b-1\",\"seed\":null,\"slot_id\":\"t1b\",\"stand_in\":false,\"strategy\":\"fixed\",\"tier\":\"tier1b\"},{\"alias\":\"claude-gw-tier2[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2-1\",\"seed\":\"1228767805|t2|1\",\"slot_id\":\"t2\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-1\",\"seed\":\"1228767805|t3|1\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-2\",\"seed\":\"1228767805|t3|2\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"}],\"run_id\":\"golden-run\",\"schema\":\"review-panel-resolution/1\",\"template_id\":\"default\",\"template_sha256\":\"fd2ef963a5c5e6dab3f405ebe980523101bca51802fe372fc019927a787146ba\",\"template_version\":\"1.0.0\",\"tiers_sha256\":\"97740ba4eb186ccd4f1d94eae21f5dd2c4078cd768230092bf63cdd8715ce4ed\",\"tiers_version\":\"1.2.0\"}",
- "live7|anthropic-only|first": "{\"environment\":\"anthropic-only\",\"review_kind\":\"first\",\"reviewers\":[{\"alias\":\"claude-gw-tier1b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"sonnet\",\"model\":\"claude-sonnet-5-5\",\"model_name\":\"Claude Sonnet 5.5\",\"reviewer_id\":\"t1b-1\",\"seed\":null,\"slot_id\":\"t1b\",\"stand_in\":false,\"strategy\":\"fixed\",\"tier\":\"tier1b\"},{\"alias\":\"claude-gw-tier2[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2-1\",\"seed\":\"1228767805|t2|1\",\"slot_id\":\"t2\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2\"},{\"alias\":\"claude-gw-tier2b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2b-1\",\"seed\":\"1228767805|t2b|1\",\"slot_id\":\"t2b\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2b\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-1\",\"seed\":\"1228767805|t3|1\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-2\",\"seed\":\"1228767805|t3|2\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier4[1m]\",\"fallback_depth\":1,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t4-1\",\"seed\":\"1228767805|t4|1\",\"slot_id\":\"t4\",\"stand_in\":false,\"strategy\":\"random\",\"tier\":\"tier4\"},{\"alias\":\"claude-gw-tier4[1m]\",\"fallback_depth\":1,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t4-2\",\"seed\":\"1228767805|t4|2\",\"slot_id\":\"t4\",\"stand_in\":false,\"strategy\":\"random\",\"tier\":\"tier4\"}],\"run_id\":\"golden-run\",\"schema\":\"review-panel-resolution/1\",\"template_id\":\"live7\",\"template_sha256\":\"191ea47fb9c5617b24e132c81e173fb0f67896c22be122736ffb9e4bc463a848\",\"template_version\":\"1.0.0\",\"tiers_sha256\":\"97740ba4eb186ccd4f1d94eae21f5dd2c4078cd768230092bf63cdd8715ce4ed\",\"tiers_version\":\"1.2.0\"}",
- "tiers_sha256": "97740ba4eb186ccd4f1d94eae21f5dd2c4078cd768230092bf63cdd8715ce4ed"
+ "default|anthropic-only|first": "{\"environment\":\"anthropic-only\",\"review_kind\":\"first\",\"reviewers\":[{\"alias\":\"claude-gw-tier1b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"sonnet\",\"model\":\"claude-sonnet-5-5\",\"model_name\":\"Claude Sonnet 5.5\",\"reviewer_id\":\"t1b-1\",\"seed\":null,\"slot_id\":\"t1b\",\"stand_in\":false,\"strategy\":\"fixed\",\"tier\":\"tier1b\"},{\"alias\":\"claude-gw-tier2[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2-1\",\"seed\":\"1228767805|t2|1\",\"slot_id\":\"t2\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-1\",\"seed\":\"1228767805|t3|1\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-2\",\"seed\":\"1228767805|t3|2\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"}],\"run_id\":\"golden-run\",\"schema\":\"review-panel-resolution/1\",\"template_id\":\"default\",\"template_sha256\":\"fd2ef963a5c5e6dab3f405ebe980523101bca51802fe372fc019927a787146ba\",\"template_version\":\"1.0.0\",\"tiers_sha256\":\"ee6515febd0a182be3667ed01af7e7eb9f9172c3ef3265220b5bf4f45187d3d9\",\"tiers_version\":\"1.2.0\"}",
+ "live7|anthropic-only|first": "{\"environment\":\"anthropic-only\",\"review_kind\":\"first\",\"reviewers\":[{\"alias\":\"claude-gw-tier1b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"sonnet\",\"model\":\"claude-sonnet-5-5\",\"model_name\":\"Claude Sonnet 5.5\",\"reviewer_id\":\"t1b-1\",\"seed\":null,\"slot_id\":\"t1b\",\"stand_in\":false,\"strategy\":\"fixed\",\"tier\":\"tier1b\"},{\"alias\":\"claude-gw-tier2[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2-1\",\"seed\":\"1228767805|t2|1\",\"slot_id\":\"t2\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2\"},{\"alias\":\"claude-gw-tier2b[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t2b-1\",\"seed\":\"1228767805|t2b|1\",\"slot_id\":\"t2b\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier2b\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-1\",\"seed\":\"1228767805|t3|1\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier3[1m]\",\"fallback_depth\":0,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t3-2\",\"seed\":\"1228767805|t3|2\",\"slot_id\":\"t3\",\"stand_in\":true,\"strategy\":\"random\",\"tier\":\"tier3\"},{\"alias\":\"claude-gw-tier4[1m]\",\"fallback_depth\":1,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t4-1\",\"seed\":\"1228767805|t4|1\",\"slot_id\":\"t4\",\"stand_in\":false,\"strategy\":\"random\",\"tier\":\"tier4\"},{\"alias\":\"claude-gw-tier4[1m]\",\"fallback_depth\":1,\"fallbacks\":[],\"launch\":\"haiku\",\"model\":\"claude-haiku-5-5\",\"model_name\":\"Claude Haiku 5.5\",\"reviewer_id\":\"t4-2\",\"seed\":\"1228767805|t4|2\",\"slot_id\":\"t4\",\"stand_in\":false,\"strategy\":\"random\",\"tier\":\"tier4\"}],\"run_id\":\"golden-run\",\"schema\":\"review-panel-resolution/1\",\"template_id\":\"live7\",\"template_sha256\":\"191ea47fb9c5617b24e132c81e173fb0f67896c22be122736ffb9e4bc463a848\",\"template_version\":\"1.0.0\",\"tiers_sha256\":\"ee6515febd0a182be3667ed01af7e7eb9f9172c3ef3265220b5bf4f45187d3d9\",\"tiers_version\":\"1.2.0\"}",
+ "tiers_sha256": "ee6515febd0a182be3667ed01af7e7eb9f9172c3ef3265220b5bf4f45187d3d9"
 }

Codegraph context
index_state: fresh
checked_at: 2026-11-29T18:33:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-922
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-922
call codegraph only when index_state: fresh, never to widen scope
No production symbol definition, signature or behavior changes. Documentation consumers found on the Grep/Read floor: tests/skills/test_implement_launch_alias.py:test_alias_set_matches_doc and tests/skills/test_model_alias_policy.py; Task2 also reaches tests/review/test_review_panel_reflect_profile.py:test_packaged_tiers_hash_and_resolutions_are_pinned.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
