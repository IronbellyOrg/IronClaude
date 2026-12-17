---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-addMuseEmber10To-20261208-235543
version: "1"
priority: Medium
created_date: "2026-12-08"
---

# Muse Ember 1.0 in ccsession Tier 4, and MODEL-TIERS.md on Intelligence Index v5.0.2

Source: ./source.md
Goal: ccsession resolves Tier 4 as GPT-6 Luna, Muse Ember 1.0, Claude Haiku 5.5, Grok 4.7 (commit 1, issue 523), with the picker, review data, tests, docs and an end-to-end proof; then src/superclaude/skills/ccsession-tag/MODEL-TIERS.md carries Artificial Analysis Intelligence Index v5.0.2 numbers with rows for Muse Ember 1.0, GPT-6.2 Sol and GPT-6.2 Astra and a separate v4.3.2 table for models not found on v5 (commit 2).

## Constraints

- Requirements and design live in .dev/brainstorms/20261208-ember-tier4-model-tiers-v5/merged-requirements.md (the spec) and .dev/brainstorms/20261208-ember-tier4-model-tiers-v5/design.md (the design). Where they differ, design section 7 (corrections D-1 to D-5) wins: drop CCSESSION_MODELS_REFRESH from the models.py commands; compare pgrep output for local-gateway-alias-proxy.py before and after instead of "the process on 4078"; key from LITELLM_API_KEY with one retry using ANTHROPIC_AUTH_TOKEN on HTTP 401; max_tokens 64 in the completion call; read the proxy log only after curl returns.
- Line numbers below are as of commit 8ba750f63 and may drift. Re-read a file before editing it.
- No code change: models.py, local-gateway-alias-proxy.py and ccsession are not edited. No other tier, window or model changes. GPT-6.2 Sol and GPT-6.2 Astra stay unplaced. Do not write suggested tier changes or recommendations to remove or replace a model.
- Nothing under ~/.claude is written, the Coder repo is not changed, and port 4078 (the shared proxy) is never contacted. Nothing under .claude/ is edited by hand (it is gitignored output of make sync-dev); never stage .claude/. Stage named paths plus git add .dev/tasks.
- Date rule: the work started on 2026-12-08 UTC and may run past midnight. The ccsession data version is the UTC date on which Task 2 runs (date -u +%F) plus .1, and later tasks call it "the Task 2 version". Wherever this plan writes a date for "when Ember joined Tier 4", use the date part of that same version.
- A key or token is never printed, passed as a command argument, or saved in a file or log. Keys go in through stdin.
- Write plain English. No em dashes and no en dashes in any file this plan writes.
- The baseline full-suite run on the clean HEAD (8ba750f63) had 19 failed and 11 errors (30 ids, listed in ./artifacts/baseline-summary.txt after Task 1). "No test that passed before may fail" is measured against the tests that passed in that run.
- The installed copy of MODEL-TIERS.md under ~/.claude changed during the work (23:22:36Z) and is a cross-check only; ./artifacts/earlier-read-values.csv holds the numbers read from it before it changed. Every number written to the repo comes from a fresh Artificial Analysis page read.
- Commit order is fixed: commit 1 is Part B (Tasks 2 to 13), commit 2 is Part A (Tasks 14 to 26). The pull request is opened only with /sc:pr-submit --monitor 3 against base integration on IronbellyOrg/IronClaude, never merged, and only if the proof in Task 12 passed.

## Phase 1: Baseline evidence and Part B data files

## Task 1: Store the baseline test evidence and write the comparison script

The clean-HEAD baseline full-suite run wrote /tmp/ember-tier4-runs/baseline.xml (JUnit, about 4.9 MB) and /tmp/ember-tier4-runs/baseline.txt (console log, run with uv run pytest -q -p no:randomly -rfE). Keep the XML where it is (too large to stage). Copy the log to ./artifacts/pytest-before.log. Write ./artifacts/baseline-summary.txt with the HEAD sha 8ba750f63, the final pytest line (19 failed, 34693 passed, 96 skipped, 2 xfailed, 11 errors) and the 30 failing ids copied from the FAILED and ERROR lines of the log (they sit in tests/audit/, tests/cli/test_verify_sync_hooks.py, tests/cli/eval/test_claude_process_adapter.py, tests/skills/test_issue_orca_worktree.py and tests/unit/test_ccsession_tiers.py::test_forced_in_window_shim_port_is_skipped). Write ./artifacts/compare_junit.py (run with uv run python) taking two JUnit files: it prints every test id that passed in the first file and is not passed in the second, prints the ids that exist only in the second, and exits 1 if the first list is not empty, else 0.

Acceptance criteria:
- ./artifacts/pytest-before.log, ./artifacts/baseline-summary.txt and ./artifacts/compare_junit.py exist; the summary lists exactly 30 ids and the counts above.
- uv run python ./artifacts/compare_junit.py /tmp/ember-tier4-runs/baseline.xml /tmp/ember-tier4-runs/baseline.xml exits 0 and prints zero regressions and zero new ids.
- No file under src/ or tests/ changed in this task.

## Task 2: Add Muse Ember 1.0 to Tier 4 in ccsession-models.json

Edit src/superclaude/skills/ccsession-tag/ccsession-models.json (read it first; line numbers per the spec: version :3, tier4 models_env :122-126, picker.show :130-147, one_million_context :148-161, display_overrides :162-179). Changes, and only these: set version to the UTC date today (date -u +%F) followed by .1, for example 2026-12-09.1 (it must be greater than the version on origin/master and origin/integration, which are 2026-11-30.1 today; if either already carries a higher or equal version, check with git show origin/master:src/superclaude/skills/ccsession-tag/ccsession-models.json and the same for origin/integration after git fetch origin, then use the next free .N); set tiers.tier4.models_env to ["T4Model01", "T4Model04", "T4Model02", "T4Model03"]; insert "muse-ember-1.0" in picker.show right after "glm-5.4" (index 12, before the image entries); append "muse-ember-1.0" to picker.one_million_context; add "muse-ember-1.0": "Muse Ember 1.0" to picker.display_overrides. Add no profile. Tier windows are not in this file and do not change. Files that read this JSON and must keep working: tests/unit/test_ccsession_tiers.py, tests/unit/test_ccsession_tag.py, tests/review/test_review_panel_live7.py, tests/skills/test_issue_worker_agents.py, tests/skills/test_issue_judge_agents.py, tests/unit/test_cli_install.py, and the proxy and models.py at runtime.

Acceptance criteria:
- The file parses as JSON; git diff for this file shows only the five edits above and the profiles block is unchanged.
- A uv run python one-liner (sys.path.insert of src/superclaude/skills/ccsession-tag, import models) asserts the version matches models._NAME and models._version_key(version) is greater than models._version_key("2026-11-30.1") and greater than the versions read from origin/master and origin/integration; it asserts tiers.tier4.models_env equals the list above, picker.show.index("muse-ember-1.0") == 12, picker.show[10:12] == ["qwen4-max", "glm-5.4"], and the Ember entries exist in one_million_context and display_overrides. The one-liner prints OK.
- models.py and local-gateway-alias-proxy.py are unchanged (git diff --stat shows neither).

## Task 3: Mirror the Tier 4 order in review-tiers.default.json

Depends on: Task 2

Edit src/superclaude/cli/review/data/review-tiers.default.json (read it first): set version at :3 from "1.3.0" to "1.4.0" (issue 926 commit 2f14dcfea set the pattern of a minor bump for a tier-list change); set the tier4 models list at :10 to ["gpt-6-luna", "muse-ember-1.0", "claude-haiku-5-5", "grok-4.7"]. Leave tier5c (:13, the separate review-seat-5c entry), names (:19) and classes (:26) as they are; Ember is already in them. The consistency test tests/review/test_review_panel_live7.py:94-112 requires the length of this list to equal the number of slots in tiers.tier4.models_env (now 4). Do not edit tests/review/fixtures/review-tiers.frozen-1.0.0.json, tests/review/fixtures/panel-golden-default-live7.json or tests/review/fixtures/review-panel.default.frozen.json.

Acceptance criteria:
- The file parses as JSON and git diff shows only the version and the tier4 list changed.
- A uv run python check asserts len(tiers["tier4"]["models"]) == len(ccsession tiers.tier4.models_env) == 4 and that tier5c still equals ["muse-ember-1.0"].
- git diff --exit-code origin/integration -- tests/review/fixtures/review-tiers.frozen-1.0.0.json tests/review/fixtures/panel-golden-default-live7.json tests/review/fixtures/review-panel.default.frozen.json docs/testing/v5.0.0/ prints nothing and exits 0.

## Phase 2: Part B tests

## Task 4: Update the existing fixtures and assertions in test_ccsession_tiers.py

Depends on: Task 2

Edit tests/unit/test_ccsession_tiers.py (read each region first): in TIER_BLOCK, after the T4Model03 lines at about :93, add export T4Model04=muse-ember-1.0 and export T4Model04_WINDOW=1000000 (without them nearly every tier test fails with "T4Model04 is not set (needed by tier4)" because tier_access builds every tier, models.py:631 and :666-669); change the tier4 slot assertion near :247 to ["T4Model01", "T4Model04", "T4Model02", "T4Model03"]; in the show-all list near :1027-1028 insert "claude-gw-muse-ember-1.0[1m]" between the Luna and Haiku entries; in MODEL_ORDER near :3417-3421 add muse-ember-1.0 after muse-spark-1.3 (this mirrors /etc/aidev02/aienv.d/defaults.sh line 104); in the display-name list near :3540-3555 insert "Muse Ember 1.0" after "Muse Spark 1.3" (about :3551). A model missing from MODEL_ORDER sorts last (proxy:366-369), so both edits are needed or test_shim_lists_each_model_by_provider_for_role_holders fails. Do not touch the test at :4087-4095 (test_named_model_chooses_only_allowed_tiers); it must keep returning ["grok-4.7", "gpt-6-luna"].

Acceptance criteria:
- uv run pytest tests/unit/test_ccsession_tiers.py -q shows no failure other than test_forced_in_window_shim_port_is_skipped, which already failed in the baseline.
- test_named_model_chooses_only_allowed_tiers still passes unchanged.
- git diff for this file shows only the five edits above.

## Task 5: Add four tier-data tests to test_ccsession_tiers.py

Depends on: Task 4

Add these tests to tests/unit/test_ccsession_tiers.py, reusing its helpers (_defaults, TIER_BLOCK, models.resolve_tiers, models.model_window, models.load) in the style of the tests near :250-265 and :279-291. test_tier4_order_is_luna_ember_haiku_grok: with TIER_BLOCK the resolved tier4 models equal [("T4Model01","gpt-6-luna",850000), ("T4Model04","muse-ember-1.0",1000000), ("T4Model02","claude-haiku-5-5",900000), ("T4Model03","grok-4.7",500000)] and the tier window is 500000. test_workspace_env_without_t4model04_names_the_missing_slot: TIER_BLOCK without the two T4Model04 lines raises or reports an error whose text names T4Model04 and tier4. test_ember_window_comes_from_t4model04: models.model_window("muse-ember-1.0") equals (1000000, "T4Model04") with TIER_BLOCK, and equals (1000000, "not in any tier; 1M list") when no defaults file is set. test_shipped_picker_lists_muse_ember: in the bundled JSON picker.show.index("muse-ember-1.0") == 12, Ember is in picker.one_million_context, and display_overrides["muse-ember-1.0"] == "Muse Ember 1.0".

Acceptance criteria:
- The four new tests exist with these names and pass: uv run pytest tests/unit/test_ccsession_tiers.py -q -k "tier4_order or missing_slot or ember_window or shipped_picker" shows 4 passed.
- Temporarily removing the T4Model04 lines from TIER_BLOCK makes test_tier4_order_is_luna_ember_haiku_grok fail (shown once in the task log, then restored).

## Task 6: Add two proxy tests for Ember failover to test_ccsession_tiers.py

Depends on: Task 4

Add to tests/unit/test_ccsession_tiers.py, using the shim fixture and the gateway.script, COOLING, _ask and gateway.models_called() helpers exactly as test_named_model_chooses_only_allowed_tiers does at :4087-4095. test_tier4_falls_back_from_luna_to_ember: set gateway.script["gpt-6-luna"] = [COOLING]; asking claude-gw-tier4 returns 200 and gateway.models_called() == ["gpt-6-luna", "muse-ember-1.0"] (Ember is the first backup in a tier request, window 500000). test_named_ember_has_no_smaller_window_backup: set gateway.script["muse-ember-1.0"] = [COOLING]; asking claude-gw-muse-ember-1.0 returns the COOLING reply and gateway.models_called() == ["muse-ember-1.0"] (a named request takes Ember's own 1,000,000 window, every other Tier 4 window is smaller and is skipped, proxy:465 and :867-869). The test docstring says this is a known limit, not a design goal.

Acceptance criteria:
- Both tests exist and pass: uv run pytest tests/unit/test_ccsession_tiers.py -q -k "falls_back_from_luna_to_ember or named_ember_has_no_smaller_window_backup" shows 2 passed.
- test_named_model_chooses_only_allowed_tiers (:4087-4095) still passes unchanged.

## Task 7: Update the "in no tier" pins in test_model_alias_policy.py

Depends on: Task 3

Edit tests/skills/test_model_alias_policy.py (read :425-570 first). NAMED_IDS is built from review-tier rows whose alias starts with claude-gw-tier (:65-78), so Ember joins it once Task 3 lands and two assertions fail by design. At :455 replace the parameter "claude-gw-muse-ember-1.0" with "claude-gw-gpt-6-sol" (GPT-6 Sol is Removed, MODEL-TIERS.md section 4, so it stays in no tier; do not use claude-gw-gpt-6.2-sol, which is an unplaced candidate the owner may place later). In the subset set at about :552-558 add "claude-gw-muse-ember-1.0". At :561 change the assertion to assert "claude-gw-muse-ember-1.0" in NAMED_IDS and add the line assert "claude-gw-gpt-6-sol" not in NAMED_IDS. Do not edit :431, :441, :444, :474 or :484: they test id shape, skills staying alias-only and pinned agents, and still pass.

Acceptance criteria:
- uv run pytest tests/skills/test_model_alias_policy.py -q passes with no failure.
- git diff for this file touches only the :455 parameter, the :552-558 set and the :561 assertions; the parameter id at :455 is the only renamed test id.

## Task 8: Update test_review_panel_live7.py and regenerate the packaged golden fixture

Depends on: Task 3

Edit tests/review/test_review_panel_live7.py: at :108 set the tier4 list to ["gpt-6-luna", "muse-ember-1.0", "claude-haiku-5-5", "grok-4.7"] and update the comment near :152 to say four models. Then regenerate tests/review/fixtures/panel-golden-packaged-tiers.json by calling pnl.sha256_json and pnl.resolve with exactly the arguments used at tests/review/test_review_panel_reflect_profile.py:79-89 (read that test to copy the call; do not hand-edit hashes). The only allowed differences in the golden file are tiers_sha256 (3 places), tiers_version from 1.3.0 to 1.4.0 (2 places) and fallback_depth from 1 to 2 for live7 t4-1 and t4-2 (Haiku moves from list index 1 to 2, panel.py:573). Any other difference means stop and report. Do not edit tests/review/fixtures/panel-golden-default-live7.json.

Acceptance criteria:
- uv run pytest tests/review -q passes with no failure.
- git diff for panel-golden-packaged-tiers.json shows only the allowed fields; the count of changed lines is reported in the task log.
- The check at test_review_panel_live7.py:94-112 (list length equals slot count) passes.

## Phase 3: Part B docs, proof and commit 1

## Task 9: Make the two Part B edits in MODEL-TIERS.md

Depends on: Task 3

Edit src/superclaude/skills/ccsession-tag/MODEL-TIERS.md in exactly two places (read the file first). First, the paragraph at about :46-52 ("A named ID is not a pin..."): keep the paragraph and replace only the clause that calls muse-ember-1.0 a model in no tier with: on 2026-11-30 muse-ember-1.0 was such a model and was served for one user, which does not establish acceptance for every user; it joined Tier 4 on the date of the Task 2 version (issue 523), so it now has a tier fallback chain, while a named request for it has none because its 1,000,000 window is above every other Tier 4 slot. The last sentence of that paragraph ("No tier placement, window or runtime access rule changes here.") stays as written; it will be classified in Task 23. Second, the Tier 4 row of the table in section 1 at about :103: list GPT-6 Luna, Muse Ember 1.0 (muse-ember-1.0, own window 1M, second place by the owner decision of 2026-11-12), Claude Haiku 5.5, Grok 4.7 in that order; leave the Intelligence, price and window cells for commit 2. Touch nothing else, including the header (the header bullet is added in Task 21).

Acceptance criteria:
- git diff for MODEL-TIERS.md shows changes only in those two places and no line removed other than the replaced clause and the replaced row text.
- The words "suggested", "recommend" and "replace" do not appear in the added text; no tier other than Tier 4 changes.

## Task 10: Add the Part B README sentence and CHANGELOG entry

Depends on: Task 2

Edit src/superclaude/skills/ccsession-tag/README.md: after the sentence "Tier 3's packaged order is GLM 5.4 then Qwen 4 Max." (about :631, read the section first) add one sentence giving the Tier 4 order GPT-6 Luna, Muse Ember 1.0, Claude Haiku 5.5, Grok 4.7, saying Ember is slot T4Model04 listed second in models_env, so slot numbers read out of order because ccsession orders a tier by the slot names in its list and not by slot number. Edit CHANGELOG.md: add under [Unreleased] (about :5, above the existing top entry) a heading "### ccsession: Muse Ember 1.0 joins Tier 4 (issue 523)" with bullets covering the data version from Task 2, the new order, the out-of-order slot number, the Coder dependency (T4Model04 and T4Model04_WINDOW=1000000 must exist in the workspace env before this reaches master, because ccsession downloads the JSON from master at launch) and that a named Ember request has no backup.

Acceptance criteria:
- git diff shows one added sentence in README.md and one added CHANGELOG entry, no other line changed.
- The CHANGELOG entry names issue 523, the data version from Task 2 and the Coder dependency.

## Task 11: Update docs/reference/review-panel-live7.md and model-aliases.md

Depends on: Task 3

Edit docs/reference/review-panel-live7.md at about :13, :46 and :52: where Tier 4 is described as GPT-6 Luna, Claude Haiku 5.5 and Grok 4.7, list GPT-6 Luna, Muse Ember 1.0, Claude Haiku 5.5 and Grok 4.7 (read each line first; keep all other words). Edit docs/reference/model-aliases.md: leave the dated observations at about :81, :93 and :121 as written and add one dated note after the table that holds them: from the date of the Task 2 version Muse Ember 1.0 is Tier 4's second model (issue 523), and a named request for it has no eligible backup because its 1,000,000 window is larger than every other Tier 4 slot; this is a known limit, not a design goal. Do not edit docs/testing/v5.0.0/sysop/E01-ccsession-tier-policy.md (it describes the 5.0.0 layout).

Acceptance criteria:
- git diff shows the three review-panel-live7.md lines changed and one added note in model-aliases.md; E01-ccsession-tier-policy.md is untouched.
- Any test that reads these two docs still passes: uv run pytest tests/skills tests/review -q -k "alias or live7" shows no new failure.

## Task 12: Run the own-port end-to-end proof and write the evidence

Depends on: Task 2

Produce ./artifacts/e2e-proof.md and ./artifacts/proxy-log-redacted.txt by running the proof of design section 6, with corrections D-1 to D-5. Set T=$(mktemp -d). Record pgrep -f local-gateway-alias-proxy.py (sorted pids) before. Stop and write BLOCKED if CCSESSION_GATEWAY_URL is unset or points at 127.0.0.1:4078 (ANTHROPIC_BASE_URL and CCSESSION_SHIM_URL are the shared shim on 4078 and are never the upstream). Re-read /etc/aidev02/aienv.d/defaults.sh with grep -nE 'T4Model04|T4_WINDOW' and record that T4Model04=muse-ember-1.0, T4Model04_WINDOW=1000000 and T4_WINDOW=500000 are present. With XDG_CACHE_HOME=$T and AIDEV_AI_DEFAULTS_PATH=/etc/aidev02/aienv.d/defaults.sh (no CCSESSION_MODELS_REFRESH), run uv run python src/superclaude/skills/ccsession-tag/models.py tier-resolve tier4, model-resolve muse-ember-1.0 and status. Ask the OS for a free port (bind port 0; stop if it is 4078) and start local-gateway-alias-proxy.py in the background with GW_PROXY_PORT, GW_PROXY_UPSTREAM="$CCSESSION_GATEWAY_URL", CCSESSION_DIR set to the worktree folder src/superclaude/skills/ccsession-tag, XDG_CACHE_HOME=$T, AIDEV_AI_DEFAULTS_PATH as above and GW_PROXY_LOGFILE=$T/proxy.log; record its PID. GET http://127.0.0.1:PORT/__ccsession_shim (own port only). Make ONE completion call to claude-gw-muse-ember-1.0 on the own port at /v1/messages with max_tokens 64 and the prompt "Reply OK.", sending the key as an x-api-key header read from LITELLM_API_KEY through stdin (curl -H @-), so it never appears in arguments or output; if the gateway answers 401, retry once with ANTHROPIC_AUTH_TOKEN the same way. Read the proxy log only after curl returns. Retry a failed call once; on a second failure list the gateway model ids (count of muse-ember-1.0 only), set the worktree comment with orca worktree set --worktree active --comment "BLOCKED: <reason>", clean up and stop (no commit, no PR). Always kill only the recorded PID, remove $T, and record pgrep before and after (only the own pid may appear and disappear).

Acceptance criteria:
- ./artifacts/e2e-proof.md records: the defaults re-read lines; tier-resolve printing PROFILE_CONTEXT=500000 and PROFILE_LABEL=Tier 4: gpt-6-luna, muse-ember-1.0, claude-haiku-5-5, grok-4.7; model-resolve printing PROFILE_CONTEXT=1000000 and PROFILE_LABEL=muse-ember-1.0 (T4Model04); status printing Model data version: <version from Task 2> (bundled); the health JSON showing model_data equal to that version and tiers.tier4 in the four-model order; HTTP status 200 and the response model field muse-ember-1.0 for the one completion call.
- ./artifacts/proxy-log-redacted.txt holds the REQUEST alias=claude-gw-muse-ember-1.0 -> real=muse-ember-1.0 line, a "RESPONSE backend served model=muse-ember-1.0" line and a "TIER tier4:" line with "muse-ember-1.0; answered status=200". grep -cF of the key value against the log and against every file under ./artifacts/ counts 0 (checked with the key read through stdin, not printed).
- pgrep before and after show the same pids apart from the own proxy; no request was sent to port 4078.

## Task 13: Make commit 1 (Part B) after the test gate

Depends on: Task 1, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10, Task 11, Task 12

Run the Part B gate and keep its outputs under ./artifacts/. First the focused set: uv run pytest tests/unit/test_ccsession_tiers.py tests/unit/test_ccsession_tag.py tests/unit/test_cli_install.py tests/skills/test_model_alias_policy.py tests/skills/test_issue_worker_agents.py tests/skills/test_issue_judge_agents.py tests/review -q. Then the full suite before any make sync-dev: uv run pytest -q -p no:randomly -rfE --junitxml=/tmp/ember-tier4-runs/after-partb.xml, console to ./artifacts/pytest-after-partb.log, then uv run python ./artifacts/compare_junit.py /tmp/ember-tier4-runs/baseline.xml /tmp/ember-tier4-runs/after-partb.xml > ./artifacts/part-b-compare.txt. Rerun alone once (uv run pytest "<node id>" -q) any id the comparison lists as regressed; only an id that fails again counts. Then make lint, make sync-dev and make verify-sync (in that order, after the full run, because make sync-dev creates the gitignored .claude/ copies that some baseline-failing audit tests read), and the frozen check git diff --exit-code origin/integration -- tests/review/fixtures/review-tiers.frozen-1.0.0.json tests/review/fixtures/panel-golden-default-live7.json tests/review/fixtures/review-panel.default.frozen.json docs/testing/v5.0.0/. Then stage named paths: src/superclaude/skills/ccsession-tag/ccsession-models.json, src/superclaude/skills/ccsession-tag/MODEL-TIERS.md, src/superclaude/skills/ccsession-tag/README.md, src/superclaude/cli/review/data/review-tiers.default.json, tests/unit/test_ccsession_tiers.py, tests/skills/test_model_alias_policy.py, tests/review/test_review_panel_live7.py, tests/review/fixtures/panel-golden-packaged-tiers.json, docs/reference/review-panel-live7.md, docs/reference/model-aliases.md, CHANGELOG.md, plus git add .dev/tasks. Commit on branch clayphi/model-tiers-v5-ember-tier4 with the message "feat(ccsession): add Muse Ember 1.0 to Tier 4 as T4Model04 (issue 523)" and the trailer line "Co-Authored-By: Claude Code <noreply@anthropic.com>".

Acceptance criteria:
- ./artifacts/part-b-compare.txt shows zero tests that passed before and do not pass now; the only new ids are the six new tests and the renamed :455 parameter id; ids that failed in the baseline are listed, not fixed.
- make lint and make verify-sync exit 0; the frozen check prints nothing and exits 0; git diff --cached --stat shows no .claude/ path.
- git show --stat HEAD lists only the files above and files under .dev/tasks/; git log -1 shows the message and trailer; the branch is clayphi/model-tiers-v5-ember-tier4, not master or integration.

## Phase 4: Part A evidence (Artificial Analysis v5.0.2 numbers)

## Task 14: Record the gateway model ids for the Gateway column

Depends on: Task 13

Write ./artifacts/gateway-models.txt: the sorted list of model ids returned by GET "$CCSESSION_GATEWAY_URL/v1/models" with the key sent through stdin (curl -H @- ; never printed or saved), ids only (jq -r '.data[].id'). The list decides the Gateway column of the new tables: "yes" only if the id is listed on the run date, otherwise "not checked" or "no" as the evidence says. Record the run time (UTC) in the file header.

Acceptance criteria:
- The file exists, holds only model ids and a header line, and contains no key or token (grep -cF of the key value counts 0).
- The file states whether muse-ember-1.0, gpt-6.2-sol and gpt-6.2-astra (and the dash or dot spelling the gateway uses for each) are listed.

## Task 15: Collect Artificial Analysis v5.0.2 evidence for the OpenAI models

Depends on: Task 13

For each of these models read the Artificial Analysis model page and the OpenAI provider page https://artificialanalysis.ai/providers/openai (tavily_extract): GPT-6.2 Astra, GPT-6.2 Sol, GPT-6 Astra, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6 Sol, GPT-6 Luna, GPT-5.6 Sol, GPT-5.6 Terra, GPT-5.6 Luna. Save the raw extracts under a private folder from mktemp -d /tmp/aa-raw.XXXXXXXX (never staged). Create ./artifacts/v5-evidence.csv with the header model,gateway_id,aa_slug,field,value,effort,index_version_shown,terminal_bench_version,source_url,extracted_at_utc,quote,same_as_earlier_read and append one row per field for each model: intelligence, hle_diamond, terminal_bench_4_0, input, cached_input, output, aa_cost_per_task. Rules (spec section 2 Q1): the same version only (GPT-6 Sol is not GPT-6.1 Sol); use maximum effort and name the effort; if max is not shown use the highest shown and say so; a field AA does not publish is "n/a"; a cached-input value not printed as dollars stays "n/a" or carries a note, never silently computed. A model with no v5 score on its own page or the provider listing gets "not found" rows listing every URL tried. same_as_earlier_read compares with ./artifacts/earlier-read-values.csv (yes, no, or n/a). Index-version rule: record the index version string and the Terminal-Bench version each page shows; if a page does not show v5.0.2, or Terminal-Bench 4.1 feeds the Terminal-Bench 4.0 value, write STOP in ./artifacts/part-a-stop.md with the page and quote and do not label the number v5.0.2 (the model stays in the v4.3.2 table). Every "no" in same_as_earlier_read gets a second read; the AA value wins.

Acceptance criteria:
- ./artifacts/v5-evidence.csv has seven field rows for each of the ten models above (70 rows, or "not found" rows for a model without a v5 score) and a non-empty quote and source_url on every row.
- GPT-6 Sol is decided from the provider page listing, with the page quote.
- No raw page text is committed (the raw extracts stay under /tmp).

## Task 16: Collect Artificial Analysis v5.0.2 evidence for the Anthropic models

Depends on: Task 15

Same method and rules as Task 15 (append to ./artifacts/v5-evidence.csv, raw extracts under /tmp, effort named, index-version rule, same_as_earlier_read from ./artifacts/earlier-read-values.csv) for these models: Claude Opus 5.5, Claude Sonnet 5.5, Claude Fable 5.1, Claude Haiku 5.5, Claude Opus 4.8, Claude Opus 4.7, Claude Haiku 4.5 (reasoning). Use each model's own AA page and the Anthropic provider page https://artificialanalysis.ai/providers/anthropic. Note whether a Claude row carries Anthropic's default-fallback behavior as the AA page labels it (footnote [a] of MODEL-TIERS.md), and record Haiku 5.5's price basis (up to 100K tokens versus above) from the page. Sonnet 5.5 cached input: record exactly what AA prints; do not compute.

Acceptance criteria:
- ./artifacts/v5-evidence.csv has seven field rows for each of the seven models (49 rows, or "not found" rows) with quote and source_url on every row.
- Haiku 5.5 rows state the price basis; Sonnet 5.5 cached-input row states whether AA printed a dollar value.

## Task 17: Collect Artificial Analysis v5.0.2 evidence for the Meta models

Depends on: Task 16

Same method and rules as Task 15 for these models: Muse Ember 1.0 (AA slug https://artificialanalysis.ai/models/muse-ember, not muse-ember-1-0, which returns 404), Muse Wonder Full, Muse Wonder, Muse Spark 1.3. Sources: each AA model page, https://artificialanalysis.ai/models/creators/meta and, for Ember, Meta's launch post https://research.meta.ai/blog/muse-ember (index version, Terminal-Bench harness note, list prices $0.10 input and $0.50 output up to 200K prompt tokens, $0.30, $0.012 and $1.50 beyond). Do not use Muse Ember 1.1 (the gateway does not serve it). Muse Wonder Full has no per-token price: record "subscription". Record both Terminal-Bench 4.0 and 4.1 values if the Ember page lists both, and which one feeds the Terminal-Bench 4.0 column.

Acceptance criteria:
- ./artifacts/v5-evidence.csv has seven field rows for each of the four models (28 rows, or "not found" rows) with quote and source_url on every row.
- The Muse Ember 1.0 rows state the Terminal-Bench version used, and the launch post price basis appears in a note.

## Task 18: Collect Artificial Analysis v5.0.2 evidence for the other providers

Depends on: Task 17

Same method and rules as Task 15 for these models: Grok 4.7 (xAI; note the effort the page shows), Qwen3.8 Max and Qwen 4 Max (Alibaba), GLM-5.3, GLM-5.3-Flash and GLM 5.4 (Z AI), Gemini 4 Argon (Google), MiMo-V2.6-Pro and MiMo-V2.6-Flash (Xiaomi), DeepSeek V4.1 Flash (DeepSeek), Kimi K3 (Moonshot), Step 5 Preview (StepFun), MiniMax M3 (MiniMax). Use each model's own AA page and the creator or provider listing; for Qwen note whether the price is the US or international rate AA prints; for Kimi K3 record that only a Low-effort score exists if Max is not shown; for DeepSeek V4.1 Flash record "n/a" for a field AA does not print.

Acceptance criteria:
- ./artifacts/v5-evidence.csv has seven field rows for each of the thirteen models (91 rows, or "not found" rows listing the URLs tried) with quote and source_url on every row.
- GLM 5.4 and Qwen 4 Max are either filled from v5 pages or carry "not found" rows; they are never filled from the models they replaced.

## Phase 5: Part A rewrite of MODEL-TIERS.md

## Task 19: Split section 2 into the v5.0.2 and v4.3.2 tables and rewrite section 7

Depends on: Task 14, Task 15, Task 16, Task 17, Task 18

Edit src/superclaude/skills/ccsession-tag/MODEL-TIERS.md (read it first; after commit 1 it already has the two Part B edits). Section 2 becomes two tables. 2a "Scoreboard, Intelligence Index v5.0.2": columns Model, Provider, Status, Intelligence (v5.0.2), the HLE column spelled as AA labels the variant v5 uses (HLE-Diamond %, verify against the page), Terminal-Bench 4.0 %, Input, Cached input, Output, AA $/task, Gateway; one row for every model that has a v5 score in ./artifacts/v5-evidence.csv, highest Intelligence first, effort shown in the Model cell as the current page does. Add rows for Muse Ember 1.0 (Status **Tier 4**, never "Candidate"), GPT-6.2 Sol and GPT-6.2 Astra (Status "Candidate (not placed)", no tier-fit wording). 2b "Older scores, Intelligence Index v4.3.2 (not found on v5)": the current repo columns, rows copied unchanged from git show HEAD:src/superclaude/skills/ccsession-tag/MODEL-TIERS.md for every model with only "not found" evidence. Every model is in exactly one of the two tables; every current row stays and keeps its Status text (including "Removed from package 2026-11-30" for GLM-5.3 and Qwen3.8 Max, and "Not known yet" for a field with no evidence). Gateway cells follow ./artifacts/gateway-models.txt. Section 7: limit the current Intelligence and HLE definitions to the v4.3.2 table, add v5.0.2 definitions (Intelligence Index v5.0.2 at maximum reasoning effort, HLE-Diamond, Terminal-Bench 4.0), keep every footnote, and add footnotes for Muse Ember 1.0, GPT-6.2 Sol and GPT-6.2 Astra (prices, gateway id, source URLs, price basis, the Terminal-Bench harness note). Do not copy prose from the installed ~/.claude copy.

Acceptance criteria:
- Tables 2a and 2b exist with the columns above; the count of model rows in 2a plus 2b equals the number of distinct models in ./artifacts/v5-evidence.csv plus the models that were rows before; no model appears twice; no row of the HEAD page is missing.
- Muse Ember 1.0 is **Tier 4**; GPT-6.2 Sol and GPT-6.2 Astra are "Candidate (not placed)".
- git diff for this file shows no deleted sentence of prose other than column definitions moved or limited as stated.

## Task 20: Update section 3 (by provider) with v5.0.2 numbers

Depends on: Task 19

Edit section 3 of src/superclaude/skills/ccsession-tag/MODEL-TIERS.md: each provider block (OpenAI, Anthropic, Meta, xAI/Alibaba/Z AI) gets a v5.0.2 table with the same numbers as section 2a, and, where the provider has a model that is in 2b, a table titled for Intelligence Index v4.3.2 with the HEAD rows. Add the new rows (Muse Ember 1.0 as **Tier 4** in the Meta block; GPT-6.2 Sol and GPT-6.2 Astra as "Candidate (not placed)" in the OpenAI block). Keep every current row and the introductory sentence; a model appears in section 3 in the same table (v5 or v4.3.2) as in section 2.

Acceptance criteria:
- For every model row in section 3 the numbers equal the same model's numbers in section 2 (the checker of Task 22 confirms it).
- No provider block lost a row compared with HEAD.

## Task 21: Update the header, the section 1 tier table and the section 4 note

Depends on: Task 19

Edit src/superclaude/skills/ccsession-tag/MODEL-TIERS.md: header bullet at :5 becomes "Scores and prices checked: <run date>, Artificial Analysis Intelligence Index v5.0.2" and keeps the earlier dates with a "v4.3.2 tables:" prefix; add a new header bullet above the line that begins "Packaged membership last changed" saying Muse Ember 1.0 joined Tier 4 in second place on the date of the Task 2 version (issue 523). In the section 1 table, the column header "Intelligence" becomes "Intelligence (v5.0.2)" and each tier's range is recomputed from the v5.0.2 rows of its members only; a member found only on v4.3.2 is shown as "Name: n (v4.3.2)" and never merged into a range; the Tier 4 row's price range includes Ember ($0.10 / $0.004 / $0.50 if the evidence confirms it). Tier membership, windows and roles do not change except the Ember entry written in Task 9. In section 4 add one line above the table: "The reasons below were decided on v4.3.2 numbers." Change no other sentence.

Acceptance criteria:
- Each Intelligence range in section 1 equals the min and max of that tier's members' v5.0.2 values in section 2a (computed in the task log).
- git diff shows no tier membership change other than Task 9's, and no removed sentence.

## Phase 6: Part A checks, pull request material and commit 2

## Task 22: Write and run the table checker

Depends on: Task 20, Task 21

Write ./artifacts/check_tables.py (run with uv run python) that reads ./artifacts/v5-evidence.csv and the markdown tables of src/superclaude/skills/ccsession-tag/MODEL-TIERS.md. It exits non-zero and prints a line per problem when: a numeric cell in 2a or section 3 differs from the evidence value for that model and field; a model has the same value in section 2 and section 3 but a different one elsewhere; a model appears in both 2a and 2b, or in neither; a 2b model has no "not found" evidence rows; a v5 row has an evidence row with no quote or no index_version_shown. On success it prints "zero mismatches". Run it and save the output to ./artifacts/check-tables-output.txt.

Acceptance criteria:
- The script exists and ./artifacts/check-tables-output.txt ends with "zero mismatches".
- Changing one numeric cell in a scratch copy of the page makes the script exit non-zero (shown once in the task log; the real page is not changed).

## Task 23: Write the false-sentence worksheet

Depends on: Task 21

Write ./artifacts/false-sentences.md. Find candidates mechanically on the final MODEL-TIERS.md: grep -nE '[0-9]|outscor|beat|higher|lower|cheaper|match|lose|ties|half' on non-table lines plus the "Why" cells of section 4, and flag every number in prose that does not also appear in a table cell. Put each candidate in one class: TRUE, FALSE-BY-SCORES, FALSE-BY-B, or HISTORICAL (dated and still true as history). For each FALSE-BY-SCORES sentence record the line, the quote word for word, the contradicting v5.0.2 values and the source URL; those sentences stay unchanged in the page. Expected candidates at 8ba750f63: :105-107 (both Tier 1a models outscore Tier 0), :114-116 ("scores 52"), :214, :219 and :221 (section 4 comparisons), :220 ("GPT-6 Luna scores 38.1 vs 29.2"), :237 ($7.62 vs $5.98), :245-247 and :297-299 (Haiku "unscored"), :287 (footnote [f]), the section 1 Tier 4 cell near :103, and the last sentence of the :46-52 paragraph; the real line numbers shift after the edits, so use the final file.

Acceptance criteria:
- The file lists every candidate with a class; every FALSE-BY-SCORES entry has line, quote, v5.0.2 values and URL.
- git diff of MODEL-TIERS.md against HEAD shows no FALSE-BY-SCORES sentence edited.

## Task 24: Add the Part A CHANGELOG entry

Depends on: Task 22

Edit CHANGELOG.md under [Unreleased], next to the entry added in Task 10: add "### MODEL-TIERS.md moves to Artificial Analysis Intelligence Index v5.0.2" with bullets: scores and prices re-read on the run date, rows added for Muse Ember 1.0, GPT-6.2 Sol and GPT-6.2 Astra (the last two unplaced), models not found on v5 kept in a v4.3.2 table, v4.3.2 and v5 numbers are not comparable (Artificial Analysis publishes no conversion), no tier changed by this edit. Name the count of models kept on v4.3.2 from ./artifacts/check-tables-output.txt or the page.

Acceptance criteria:
- git diff shows one added CHANGELOG entry and no other change to CHANGELOG.md in this task.

## Task 25: Write the pull request body file

Depends on: Task 13, Task 22, Task 23, Task 24

Write ./artifacts/pr-body.md for the pull request, plain English, with these sections: Summary (Part B and Part A in two sentences each); Tier 4 order and the note that issue 523 says second place while an earlier draft suggested third (issue 523 followed); Merge-order hazard (the live defaults re-read result from ./artifacts/e2e-proof.md, and that merging to master is the release because ccsession downloads the JSON from master at launch); Sentences left false by v5.0.2 scores (the full FALSE-BY-SCORES list from ./artifacts/false-sentences.md, with lines); Models kept on v4.3.2 with the evidence file name; Files left unchanged on purpose (frozen fixtures, docs/testing/v5.0.0/, tests/unit/test_ccsession_tag.py, test_model_alias_policy.py :474 and :484, models.py, the proxy); Test comparison (counts before and after from ./artifacts/part-b-compare.txt and the final comparison of Task 26, and the 30 baseline failures listed as pre-existing); End-to-end evidence (status, model field, tier line, no key); the numbers source note (the installed ~/.claude copy changed during the work and was used as a cross-check only); and the closing line "🤖 Generated with [Claude Code](https://claude.com/claude-code)". Ember is described as placed in Tier 4; GPT-6.2 Sol and GPT-6.2 Astra as unplaced candidates.

Acceptance criteria:
- ./artifacts/pr-body.md exists with all sections above and no key, token or absolute home path in it.
- It contains no em dash or en dash and no recommendation to change, remove or replace a model.

## Task 26: Make commit 2 (Part A) after the final test gate

Depends on: Task 25

Run the final gate on the tree with both parts: the focused set of Task 13 plus every test that reads MODEL-TIERS.md or CHANGELOG.md (find them with grep -rln "MODEL-TIERS\|CHANGELOG" tests), then the full suite uv run pytest -q -p no:randomly -rfE --junitxml=/tmp/ember-tier4-runs/after-final.xml with the console in ./artifacts/pytest-after-final.log, then uv run python ./artifacts/compare_junit.py /tmp/ember-tier4-runs/baseline.xml /tmp/ember-tier4-runs/after-final.xml > ./artifacts/final-compare.txt (rerun a regressed id alone once, as in Task 13), then make lint and make verify-sync. Stage src/superclaude/skills/ccsession-tag/MODEL-TIERS.md, CHANGELOG.md and git add .dev/tasks. Commit with the message "docs(models): move MODEL-TIERS.md to Intelligence Index v5.0.2, keep v4.3.2 rows" and the trailer line "Co-Authored-By: Claude Code <noreply@anthropic.com>".

Acceptance criteria:
- ./artifacts/final-compare.txt shows zero tests that passed before and do not pass now; the only new ids are the six new tests and the renamed :455 id; the baseline failures are listed as pre-existing.
- make lint and make verify-sync exit 0; git diff --cached --stat shows no .claude/ path and no file outside MODEL-TIERS.md, CHANGELOG.md and .dev/tasks/.
- git log shows commit 1 then commit 2 on clayphi/model-tiers-v5-ember-tier4.

## Task 27: Push the feature branch and open the pull request with /sc:pr-submit

Depends on: Task 26

Before the push: git remote get-url origin must name IronbellyOrg/IronClaude; git fetch origin && git log HEAD..origin/integration must print nothing (otherwise rebase onto origin/integration, rerun the Task 2 version check and the focused tests, and record it); the Task 2 version check passes again; grep -nE 'T4Model04|T4_WINDOW' /etc/aidev02/aienv.d/defaults.sh still shows T4Model04=muse-ember-1.0, T4Model04_WINDOW=1000000 and T4_WINDOW=500000; and ./artifacts/e2e-proof.md records a passing completion call (if it does not, stop: no push, no PR). Push only the feature branch: git push -u origin clayphi/model-tiers-v5-ember-tier4. Never push master or integration. Open the pull request only with /sc:pr-submit --monitor 3 --head clayphi/model-tiers-v5-ember-tier4 --title "Add Muse Ember 1.0 to Tier 4 and move MODEL-TIERS.md to Intelligence Index v5.0.2" --body-file ./artifacts/pr-body.md, base integration, repo IronbellyOrg/IronClaude (never --monitor 0, never merge). Repeat the defaults re-read just before the PR is opened and add its result to the PR body if it differs.

Acceptance criteria:
- git ls-remote --heads origin clayphi/model-tiers-v5-ember-tier4 shows the branch at the local HEAD; origin/master and origin/integration are untouched.
- The returned pull request URL is https://github.com/IronbellyOrg/IronClaude/pull/N (not SuperClaude-Org); it is recorded in ./artifacts/pr-link.txt and the worktree comment is updated with it.
- The pull request is not merged by this task.
