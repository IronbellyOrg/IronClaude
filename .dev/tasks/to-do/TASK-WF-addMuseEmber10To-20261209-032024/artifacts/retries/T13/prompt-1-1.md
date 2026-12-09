f6500d2f873e1026391334fc20c864bd189b253b
Review one task for spec compliance.

Task brief: 
## Task 13: Make commit 1 (Part B) after the test gate

Covers: REQ-06, REQ-07, REQ-14

Depends on: Task 1, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10, Task 11, Task 12

Run the Part B gate and keep its outputs under ./artifacts/. First the focused set: uv run pytest tests/unit/test_ccsession_tiers.py tests/unit/test_ccsession_tag.py tests/unit/test_cli_install.py tests/skills/test_model_alias_policy.py tests/skills/test_issue_worker_agents.py tests/skills/test_issue_judge_agents.py tests/review -q. Then the full suite before any make sync-dev: uv run pytest -q -p no:randomly -rfE --junitxml=/tmp/ember-tier4-runs/after-partb.xml, console to ./artifacts/pytest-after-partb.log; save uv run pytest --collect-only -qq -p no:randomly to ./artifacts/collect-after-partb.txt; then uv run python ./artifacts/compare_junit.py /tmp/ember-tier4-runs/baseline.xml /tmp/ember-tier4-runs/after-partb.xml --collect-before ./artifacts/collect-before.txt --collect-after ./artifacts/collect-after-partb.txt > ./artifacts/part-b-compare.txt. Rerun alone once (uv run pytest "<node id>" -q) any id the comparison lists as regressed and append each result to ./artifacts/part-b-compare.txt as a line "RERUN <node id>: passed|failed"; an id that passed on its rerun is removed from the final regression list, and only an id that failed again counts. Then make lint, make sync-dev and make verify-sync (in that order, after the full run, because make sync-dev creates the gitignored .claude/ copies that some baseline-failing audit tests read), and the frozen check git diff --exit-code origin/integration -- tests/review/fixtures/review-tiers.frozen-1.0.0.json tests/review/fixtures/panel-golden-default-live7.json tests/review/fixtures/review-panel.default.frozen.json docs/testing/v5.0.0/. Then stage named paths: src/superclaude/skills/ccsession-tag/ccsession-models.json, src/superclaude/skills/ccsession-tag/MODEL-TIERS.md, src/superclaude/skills/ccsession-tag/README.md, src/superclaude/cli/review/data/review-tiers.default.json, tests/unit/test_ccsession_tiers.py, tests/skills/test_model_alias_policy.py, tests/review/test_review_panel_live7.py, tests/review/fixtures/panel-golden-packaged-tiers.json, docs/reference/review-panel-live7.md, docs/reference/model-aliases.md, CHANGELOG.md, plus git add .dev/tasks. Commit on branch clayphi/model-tiers-v5-ember-tier4 with the message "feat(ccsession): add Muse Ember 1.0 to Tier 4 as T4Model04 (issue 523)" and the trailer line "Co-Authored-By: Claude Code <noreply@anthropic.com>". Stop without committing if ./artifacts/e2e-proof.md does not end with PROOF: PASS.

Acceptance criteria (ids T13.AC1 to T13.AC3):
- T13.AC1: ./artifacts/part-b-compare.txt, read after the reruns, shows an empty final regression list; the allowed-rename list holds only ids of test_model_alias_policy.py that contain claude-gw-muse-ember-1.0; the new-id list holds only the six new tests of Tasks 5 and 6 and ids of test_model_alias_policy.py that contain muse-ember-1.0 or gpt-6-sol; ids that failed in the baseline are listed, not fixed.
- T13.AC2: make lint and make verify-sync exit 0; the frozen check prints nothing and exits 0; git diff --cached --stat shows no .claude/ path.
- T13.AC3: git show --stat HEAD lists only the files above and files under .dev/tasks/; git log -1 shows the message and trailer; the branch is clayphi/model-tiers-v5-ember-tier4, not master or integration.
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
Start sha: f6500d2f873e1026391334fc20c864bd189b253b
Diff against the start snapshot: 
Reviewed tree: 06d0d93c808ac5844e492803544c6485d3c900ba   (start tree: f6500d2f873e1026391334fc20c864bd189b253b)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/collect-after-partb.txt
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/focused-partb.log
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/part-b-compare.txt
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/part-b-gate.txt
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/pytest-after-partb.log

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/collect-after-partb.txt (3405138 bytes)
(large file: read it at the path above)
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/focused-partb.log (562 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/focused-partb.log
@@ -0,0 +1,8 @@
+tests/review/test_review_rules_text.py .....                             [ 95%]
+tests/review/test_review_safety_cmd.py ........                          [ 95%]
+tests/review/test_review_safety_route.py ..........................      [ 97%]
+tests/review/test_review_stoprule_roundtrip.py ....................      [ 98%]
+tests/review/test_review_telemetry.py ..............................     [ 99%]
+tests/review/test_review_verify_citations.py .........                   [100%]
+
+================= 1997 passed, 1 skipped in 399.14s (0:06:39) ==================
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/part-b-compare.txt (1721 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/part-b-compare.txt
@@ -0,0 +1,20 @@
+== regressions (0)
+== allowed renames (vanished from collection) (2)
+tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[-claude-gw-muse-ember-1.0]
+tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[[1m]-claude-gw-muse-ember-1.0]
+== new tests (6)
+tests/unit/test_ccsession_tiers.py::test_ember_window_comes_from_t4model04
+tests/unit/test_ccsession_tiers.py::test_named_ember_has_no_smaller_window_backup
+tests/unit/test_ccsession_tiers.py::test_shipped_picker_lists_muse_ember
+tests/unit/test_ccsession_tiers.py::test_tier4_falls_back_from_luna_to_ember
+tests/unit/test_ccsession_tiers.py::test_tier4_order_is_luna_ember_haiku_grok
+tests/unit/test_ccsession_tiers.py::test_workspace_env_without_t4model04_names_the_missing_slot
+== renamed or added parametrizations (6)
+tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[-claude-gw-gpt-6-sol]
+tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[[1m]-claude-gw-gpt-6-sol]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-muse-ember-1.0]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-muse-ember-1.0]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-muse-ember-1.0-src/superclaude/commands/example.md]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-muse-ember-1.0-src/superclaude/skills/example/SKILL.md]
+== failed or errored before, passed now (reported only) (1)
+tests/unit/test_ccsession_tiers.py::test_forced_in_window_shim_port_is_skipped
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/part-b-gate.txt (465 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/part-b-gate.txt
@@ -0,0 +1,21 @@
+== make lint
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
+lint_exit=0
+== make sync-dev
+   Commands:  38 files
+   Hooks:     20 files
+   Templates: 52 files
+sync_exit=0
+== make verify-sync
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+verify_exit=0
+== frozen check
+frozen_exit=0
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/pytest-after-partb.log (146395 bytes)
(large file: read it at the path above)

== commit made by this task (git log -1 and file list; commit 1 is in HEAD, so its content is not part of the tree diff above) ==
95012698ce76c72cfe91a918732c37d47474611b
feat(ccsession): add Muse Ember 1.0 to Tier 4 as T4Model04 (issue 523)

Tier 4 now resolves GPT-6 Luna, Muse Ember 1.0, Claude Haiku 5.5, Grok 4.7 in that
order. ccsession-models.json is version 2026-12-09.1: tier4 models_env is
T4Model01, T4Model04, T4Model02, T4Model03, and muse-ember-1.0 joins picker.show
(after glm-5.4), picker.one_million_context and picker.display_overrides. The review
tier data is version 1.4.0 with the same Tier 4 list.

Tests: test_ccsession_tiers.py fixtures and six new tests, the in-no-tier pins in
test_model_alias_policy.py move to claude-gw-gpt-6-sol, the live7 tier list and the
packaged golden fixture follow. Docs: MODEL-TIERS.md (two places), ccsession README,
review-panel-live7.md, model-aliases.md note, CHANGELOG.

Proof: an own-port proxy served one call to claude-gw-muse-ember-1.0 through the
gateway; the full suite shows no test that passed before failing now.

Co-Authored-By: Claude Code <noreply@anthropic.com>

branch: clayphi/model-tiers-v5-ember-tier4
files in the commit outside .dev/tasks/:
CHANGELOG.md
docs/reference/model-aliases.md
docs/reference/review-panel-live7.md
src/superclaude/cli/review/data/review-tiers.default.json
src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
src/superclaude/skills/ccsession-tag/README.md
src/superclaude/skills/ccsession-tag/ccsession-models.json
tests/review/fixtures/panel-golden-packaged-tiers.json
tests/review/test_review_panel_live7.py
tests/skills/test_model_alias_policy.py
tests/unit/test_ccsession_tiers.py
files in the commit under .claude/: 0
origin/integration is an ancestor of HEAD: yes; commits ahead of origin/integration: 1
== part-b-gate.txt (make lint, sync-dev, verify-sync, frozen check) is in artifacts; part-b-compare.txt holds the compare lists; pytest-after-partb.log the full run ==
== artifacts/part-b-compare.txt (full) ==
== regressions (0)
== allowed renames (vanished from collection) (2)
tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[-claude-gw-muse-ember-1.0]
tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[[1m]-claude-gw-muse-ember-1.0]
== new tests (6)
tests/unit/test_ccsession_tiers.py::test_ember_window_comes_from_t4model04
tests/unit/test_ccsession_tiers.py::test_named_ember_has_no_smaller_window_backup
tests/unit/test_ccsession_tiers.py::test_shipped_picker_lists_muse_ember
tests/unit/test_ccsession_tiers.py::test_tier4_falls_back_from_luna_to_ember
tests/unit/test_ccsession_tiers.py::test_tier4_order_is_luna_ember_haiku_grok
tests/unit/test_ccsession_tiers.py::test_workspace_env_without_t4model04_names_the_missing_slot
== renamed or added parametrizations (6)
tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[-claude-gw-gpt-6-sol]
tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[[1m]-claude-gw-gpt-6-sol]
tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-muse-ember-1.0]
tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-muse-ember-1.0]
tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-muse-ember-1.0-src/superclaude/commands/example.md]
tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-muse-ember-1.0-src/superclaude/skills/example/SKILL.md]
== failed or errored before, passed now (reported only) (1)
tests/unit/test_ccsession_tiers.py::test_forced_in_window_shim_port_is_skipped
== final line of pytest-after-partb.log ==
1796:= 18 failed, 34704 passed, 96 skipped, 2 xfailed, 9 warnings, 11 errors in 1930.11s (0:32:10) =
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
