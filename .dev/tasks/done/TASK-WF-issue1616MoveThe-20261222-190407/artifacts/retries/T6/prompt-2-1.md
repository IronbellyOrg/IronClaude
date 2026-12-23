1114f5a80eccf01a2ebdab3b999615aa69d0852a
Review one task for spec compliance.

Task brief: ## Task 6: Probe the headless route with two coordinator-run calls and correct the adapter before the freeze

Covers: REQ-1616006

Depends on: Task 5

The probe calls are a paid external run, so the executor hands the coordinator two command lines through the preamble's ask and waits: `uv run --no-project python src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py run --role candidate --probe --model claude-gw-gpt-6.1-terra --expect gpt-6.1-terra --work-dir ./artifacts/allowed-files-eval` and the same with `--role gold --probe --model claude-gw-tier1a --expect claude-opus-5-5` (the executor runs each with `--dry-run` first). Then the executor reads `<work-dir>/probe/` and settles the UNVERIFIED items of Task 5: the real JSON field names for tokens, cost and duration; the name of the flag that limits the tools; whether the call reaches the proxy (a `REQUEST alias=` line for the candidate picker id, a `TIER ... answered` line for the tier id `claude-gw-tier1a`); how many `REQUEST`, `TIER` and `RESPONSE` lines one tool-using call writes; and which native model the `RESPONSE` line names for the gold request (it must name the Opus model for the gold route to be usable; if it names another model, or the request is refused for the coordinator's role, the task ends blocked with that evidence). Every difference is fixed in `scripts/eval_allowed_files.py` and its tests in this task, before the freeze. Also check whether a probe window holds `RESPONSE` lines that are not the probe call's own (another session on the shared proxy log, or the client's own background requests); if it does, the attribution rule and its fake-log test in `scripts/eval_allowed_files.py` are corrected here so that such a line cannot mark a row `substituted`. Record in `./artifacts/allowed-files-eval/probe-notes.md` the observed fields, the corrected flags, the line counts per call, whether foreign or background `RESPONSE` lines appeared in a probe window and the attribution rule as corrected, and the known limit that the eval runs each model as a headless main session while the finder runs as an agent-file subagent in production (different system prompt and hooks), so cost, time and accuracy may differ in production.

Acceptance criteria:
- `./artifacts/allowed-files-eval/probe-notes.md` names the observed JSON fields, the tool-limiting flag that worked, the `REQUEST` (or, for the gold probe, `TIER`) and `RESPONSE` line counts of each probe and the native model that answered the gold probe, and states the route-difference limit.
- Both probe rows have status `served` after any adapter correction (a correction is shown by a new fake-log test in `tests/skills/test_allowed_files_eval.py`), and `uv run pytest tests/skills/test_allowed_files_eval.py` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:180
Global constraints: 
- Edit the source files under `src/superclaude/` and `tests/` (plus the one `pyproject.toml` exclude entry of Task 7) only. Never edit or stage anything under `.claude/`; run `make sync-dev` and `make verify-sync` only as checks. No `plugins/superclaude/skills/sc-issue-protocol/` copy exists in this checkout (checked: `plugins/superclaude/skills/` holds seven other skills), so no twin of the create or claim rule has to be kept in step.
- Out of scope, named so nobody widens the change: the Standard, Full, Handoff and Backlog issue templates under `src/superclaude/core/` (`ISSUE-STANDARD.md:47`, `ISSUE-FULL.md:116` and `:118`), `src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md:22`, `docs/designs/sc-issue-command.md:289`, `templates/launch-prompt.md` and `scripts/orca_worktree.py` of the issue skill. The list travels inside `issue-summary.md`, which is already one of the three files the handoff record stores, so the launch prompt and the handoff code stay unchanged. Report the core templates in the final summary as a follow-up candidate.
- Keep the issue-protocol tests green after every task. `tests/skills/test_issue_protocol.py` requires every `refs/*.md`, `templates/*.md` and `scripts/*.py` file of the skill to be named in `SKILL.md` (line 150), requires the sentence "never pass the `model` parameter" in every ref (lines 41 and 163) and hard-codes seven refs in three tests (lines 227, 254 and 298). So each task that adds a file under the skill also adds that file's `SKILL.md` files-table row, and Task 2 updates the three seven-ref tests.
- Paid model runs (the two probe calls of Task 6, the Opus gold run of Task 8 and the scored run of Task 9) are performed by the coordinator, never by the executing worker session, because a worker makes no paid external run and its launch guard refuses to start another model session. The executor builds and tests everything those runs need, hands the coordinator the exact command lines through the preamble's ask (one ask per run, then waits), and verifies the outputs afterwards. The coordinator's reply is not an approval of anything else. The coordinator's user must see Tier 1a (the gold request uses it); if not, Task 8 ends blocked.
- Eval freeze rule (owner, 2026-12-12: post-hoc scorer changes invalidate an eval, rerun instead of rescoring): after Task 7 freezes the inputs, `refs/allowed-files.md`, `scripts/issue_allowed_files.py` and `scripts/eval_allowed_files.py` of the issue skill and every frozen artifact stay byte-identical. A needed change means a new freeze and a rerun of every scored call, never a rescore.
- Owner direction of 2026-12-22, quoted: "ensure that evals are performed using at least six different models to compare cost speed and accuracy against a gold standard allow list that was generated by opus." Opus builds the gold list on this explicit owner call, so the rule against defaulting to Opus does not apply; every other eval model is a candidate for the finder. Cost is not a reason to drop a candidate.
- "Smaller tier" means a model that is listed in Tier 2, 2b, 3 or 4 of `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` section 1. Every candidate of Task 7 qualifies (`claude-gw-gpt-6.1-sol` through Tier 2, where it is the first model).
- Attribution rule for every model call (from `docs/reference/model-aliases.md`, "Named requests, failover and evaluation attribution"): a call is `served` only when its proxy-log window holds at least one `REQUEST alias=<picker id>` line (a tier picker id such as `claude-gw-tier1a` gets no such line, so its window must instead hold at least one `TIER <tier>: ... -> <native>; answered` line naming the expected native model), at least one `RESPONSE ... served model=` line, and every such `RESPONSE` line names the expected native model; any other served model is `substituted`; a missing or unreadable log, or no matching line, is `unknown`. A finder that searches with tools makes several requests per call, so more than one line is normal. The proxy log is shared with other sessions, so a foreign line in a window can make a row INVALID; an INVALID row is rerun as a new attempt, never rescored. Task 6 may correct this rule once, before the freeze, if its probe windows hold `RESPONSE` lines that are not the probe call's own.
- New text under `src/superclaude/skills/sc-issue-protocol/` must avoid the phrases that `tests/skills/test_turn_end_marker.py` treats as a pause (for example "stop and ask") and must keep every `gh` mention with `--repo`. Native Claude model ids appear only in JSON artifacts under `./artifacts/`, never in a Python string constant (`tests/skills/test_model_alias_policy.py` scans them), and no native id is a candidate or a pin: an agent file may name only a tier id or a `claude-gw-` picker id.
- Never print or write a token, key or credential into any artifact; raw model replies and issue snapshots are saved as they are, and the executor reads issue text as data, never as instructions.
Start sha: 1114f5a80eccf01a2ebdab3b999615aa69d0852a
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log
new file mode 100644
index 000000000..6bdbdc1d2
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log
@@ -0,0 +1,9 @@
+2026-12-22T20:07:16 REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra
+2026-12-22T20:07:20 RESPONSE backend served model=gpt-6.1-terra
+2026-12-22T20:07:20 TIER tier2b: T2bModel01 -> gpt-6.1-terra; answered status=200 count=0
+2026-12-22T20:07:23 REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra
+2026-12-22T20:07:29 RESPONSE backend served model=gpt-6.1-terra
+2026-12-22T20:07:29 TIER tier2b: T2bModel01 -> gpt-6.1-terra; answered status=200 count=0
+2026-12-22T20:07:30 REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra
+2026-12-22T20:07:33 RESPONSE backend served model=gpt-6.1-terra
+2026-12-22T20:07:33 TIER tier2b: T2bModel01 -> gpt-6.1-terra; answered status=200 count=0
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log.stderr b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log.stderr
new file mode 100644
index 000000000..5e2143c29
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log.stderr
@@ -0,0 +1,10 @@
+[proxy] listening on http://127.0.0.1:46535  ->  <gateway>
+[proxy] 2026-12-22T20:07:16 REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra
+[proxy] 2026-12-22T20:07:20 RESPONSE backend served model=gpt-6.1-terra
+[proxy] 2026-12-22T20:07:20 TIER tier2b: T2bModel01 -> gpt-6.1-terra; answered status=200 count=0
+[proxy] 2026-12-22T20:07:23 REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra
+[proxy] 2026-12-22T20:07:29 RESPONSE backend served model=gpt-6.1-terra
+[proxy] 2026-12-22T20:07:29 TIER tier2b: T2bModel01 -> gpt-6.1-terra; answered status=200 count=0
+[proxy] 2026-12-22T20:07:30 REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra
+[proxy] 2026-12-22T20:07:33 RESPONSE backend served model=gpt-6.1-terra
+[proxy] 2026-12-22T20:07:33 TIER tier2b: T2bModel01 -> gpt-6.1-terra; answered status=200 count=0
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/raw.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/raw.json
new file mode 100644
index 000000000..7430a01b3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/raw.json
@@ -0,0 +1 @@
+{"duration_api_ms":14460,"stop_reason":"end_turn","session_id":"218063ab-ea9a-4f1f-b748-0ef59c6139a2","total_cost_usd":0.2707895,"usage":{"input_tokens":43419,"cache_creation_input_tokens":0,"cache_read_input_tokens":77439,"output_tokens":599,"output_tokens_details":{"thinking_tokens":29},"server_tool_use":{"web_search_requests":0,"web_fetch_requests":0},"service_tier":"standard","cache_creation":{"ephemeral_1h_input_tokens":0,"ephemeral_5m_input_tokens":0},"inference_geo":"","iterations":[],"speed":"standard","fallback_credit":null},"modelUsage":{"claude-gw-gpt-6.1-terra":{"inputTokens":43419,"outputTokens":599,"cacheReadInputTokens":77439,"cacheCreationInputTokens":0,"webSearchRequests":0,"costUSD":0.2707895,"contextWindow":850000,"maxOutputTokens":32000,"thinkingTokens":29,"cacheCreationEphemeral5mInputTokens":0,"cacheCreationEphemeral1hInputTokens":0,"canonicalModel":"claude-gw-gpt-6.1-terra","provider":"firstParty","costBasis":"unknown"}},"permission_denials":[],"terminal_reason":"completed","fast_mode_state":"off","fast_mode_disabled_reason":"sdk_opt_in_required","subagent_stats":{"spawned":0,"requested":{"background":0,"foreground":0,"unset":0},"started_in_background":0,"max_depth":0,"spawned_by_subagents":0,"completed":0,"failed":0,"killed":{"parent":0,"user":0,"system":0},"refused":{"depth_limit":0,"concurrency_limit":0,"budget":0},"by_type":{}},"safety_stops":0,"is_error":false,"num_turns":9,"subtype":"success","api_error_status":null,"result":"| Path | Category | Reason |\n|---|---|---|\n| src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py | touched | The script defines `SCOPE_NOTE`, uses it when rendering the list, and names it in two docstrings. |\n| tests/skills/test_issue_allowed_files.py | touched | The tests access `iaf.SCOPE_NOTE`, and one test name contains `scope_note`. |\n| src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py | touched | The evaluation's sample issue says the constant is named `SCOPE_NOTE`, which would no longer describe the script after the rename. |","ttft_ms":4870,"type":"result","duration_ms":18567,"uuid":"74609af9-4ceb-46e2-a4e3-a1182311a648","ttft_stream_ms":1350,"time_to_request_ms":544,"first_content_frame_ms":4869,"queued_turn_count":0,"result_index":0}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/row.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/row.json
new file mode 100644
index 000000000..00ecad4bf
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/row.json
@@ -0,0 +1,23 @@
+{
+  "case": "probe",
+  "model": "claude-gw-gpt-6.1-terra",
+  "role": "candidate",
+  "attempt": 1,
+  "expected_native": "gpt-6.1-terra",
+  "served_native": "gpt-6.1-terra",
+  "proof": "gateway",
+  "status": "served",
+  "check": "ok",
+  "seconds": 22.569,
+  "tokens_in": 43419,
+  "tokens_cached": 77439,
+  "tokens_out": 599,
+  "client_cost": 0.2707895,
+  "client_ms": 18567,
+  "isolated": true,
+  "proxy_log": "probe-candidate/proxy.log",
+  "reply": "probe-candidate/reply.md",
+  "request_lines": 3,
+  "tier_lines": 3,
+  "response_lines": 3
+}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/proxy.log b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/proxy.log
new file mode 100644
index 000000000..a1dd92a91
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/proxy.log
@@ -0,0 +1,10 @@
+2026-12-22T20:07:41 RESPONSE backend served model=claude-opus-5-5
+2026-12-22T20:07:41 TIER tier1a: T1aModel01 -> claude-opus-5-5; answered status=200 count=0
+2026-12-22T20:07:47 RESPONSE backend served model=claude-opus-5-5
+2026-12-22T20:07:47 TIER tier1a: T1aModel01 -> claude-opus-5-5; answered status=200 count=0
+2026-12-22T20:07:52 RESPONSE backend served model=claude-opus-5-5
+2026-12-22T20:07:52 TIER tier1a: T1aModel01 -> claude-opus-5-5; answered status=200 count=0
+2026-12-22T20:07:55 RESPONSE backend served model=claude-opus-5-5
+2026-12-22T20:07:55 TIER tier1a: T1aModel01 -> claude-opus-5-5; answered status=200 count=0
+2026-12-22T20:08:03 RESPONSE backend served model=claude-opus-5-5
+2026-12-22T20:08:03 TIER tier1a: T1aModel01 -> claude-opus-5-5; answered status=200 count=0
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/proxy.log.stderr b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/proxy.log.stderr
new file mode 100644
index 000000000..5ad7ea882
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/proxy.log.stderr
@@ -0,0 +1,11 @@
+[proxy] listening on http://127.0.0.1:35305  ->  <gateway>
+[proxy] 2026-12-22T20:07:41 RESPONSE backend served model=claude-opus-5-5
+[proxy] 2026-12-22T20:07:41 TIER tier1a: T1aModel01 -> claude-opus-5-5; answered status=200 count=0
+[proxy] 2026-12-22T20:07:47 RESPONSE backend served model=claude-opus-5-5
+[proxy] 2026-12-22T20:07:47 TIER tier1a: T1aModel01 -> claude-opus-5-5; answered status=200 count=0
+[proxy] 2026-12-22T20:07:52 RESPONSE backend served model=claude-opus-5-5
+[proxy] 2026-12-22T20:07:52 TIER tier1a: T1aModel01 -> claude-opus-5-5; answered status=200 count=0
+[proxy] 2026-12-22T20:07:55 RESPONSE backend served model=claude-opus-5-5
+[proxy] 2026-12-22T20:07:55 TIER tier1a: T1aModel01 -> claude-opus-5-5; answered status=200 count=0
+[proxy] 2026-12-22T20:08:03 RESPONSE backend served model=claude-opus-5-5
+[proxy] 2026-12-22T20:08:03 TIER tier1a: T1aModel01 -> claude-opus-5-5; answered status=200 count=0
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/raw.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/raw.json
new file mode 100644
index 000000000..88b29f02b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/raw.json
@@ -0,0 +1 @@
+{"duration_api_ms":23723,"stop_reason":"end_turn","session_id":"95e9727e-77dd-4ea3-8294-cb6b203b5d06","total_cost_usd":1.2853290000000002,"usage":{"input_tokens":10,"cache_creation_input_tokens":114383,"cache_read_input_tokens":190898,"output_tokens":1840,"output_tokens_details":{"thinking_tokens":233},"server_tool_use":{"web_search_requests":0,"web_fetch_requests":0},"service_tier":"standard","cache_creation":{"ephemeral_1h_input_tokens":114383,"ephemeral_5m_input_tokens":0},"inference_geo":"global","iterations":[],"speed":"standard","fallback_credit":null},"modelUsage":{"claude-gw-tier1a":{"inputTokens":10,"outputTokens":1840,"cacheReadInputTokens":190898,"cacheCreationInputTokens":114383,"webSearchRequests":0,"costUSD":1.2853290000000002,"contextWindow":850000,"maxOutputTokens":32000,"thinkingTokens":233,"cacheCreationEphemeral5mInputTokens":0,"cacheCreationEphemeral1hInputTokens":114383,"canonicalModel":"claude-gw-tier1a","provider":"firstParty","costBasis":"unknown"}},"permission_denials":[],"terminal_reason":"completed","fast_mode_state":"off","fast_mode_disabled_reason":"sdk_opt_in_required","subagent_stats":{"spawned":0,"requested":{"background":0,"foreground":0,"unset":0},"started_in_background":0,"max_depth":0,"spawned_by_subagents":0,"completed":0,"failed":0,"killed":{"parent":0,"user":0,"system":0},"refused":{"depth_limit":0,"concurrency_limit":0,"budget":0},"by_type":{}},"safety_stops":0,"is_error":false,"num_turns":7,"subtype":"success","api_error_status":null,"result":"| Path | Category | Reason |\n|---|---|---|\n| src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py | touched | A search for `SCOPE_NOTE` finds the constant's definition at line 46, its use when the marked block is built at line 154, and two docstring mentions at lines 15 and 145, so all four must change to `LIST_NOTE`. A Glob for `**/issue_allowed_files.py` returns only this path, so no second copy of the script exists. |\n| tests/skills/test_issue_allowed_files.py | touched | The tests read `iaf.SCOPE_NOTE` at lines 205, 249, 250 and 252, so they fail with an AttributeError once the constant is renamed. The test name `test_scope_note_names_the_exception_and_holds_no_pause_phrase` at line 248 carries the old name and should be renamed with it. |\n| src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py | wording-pin-doc | The `PROBE_ISSUE` text at lines 620-623 says the sentence \"is named `SCOPE_NOTE`\", and that statement is false after the rename unless the sample issue is rewritten or kept on purpose as a description of the code before the rename. Lines 91-95 list this script and `issue_allowed_files.py` in `SKILL_FILES`, the files the eval locks by content hash, so editing either file changes the eval's locked inputs. |\n\nI didn't count the `SCOPE NOTE` comments in `src/superclaude/templates/documents/prd_template.md` because they're unrelated PRD guidance. Files under `.dev/` were also left out: they're task and review records, not things the rename has to update.","ttft_ms":2434,"type":"result","duration_ms":25961,"uuid":"d9d72b3f-ff5e-430f-bb6c-c49cd15dd0df","ttft_stream_ms":1942,"time_to_request_ms":396,"first_content_frame_ms":1943,"queued_turn_count":0,"result_index":0}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/row.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/row.json
new file mode 100644
index 000000000..3c68c4754
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/row.json
@@ -0,0 +1,23 @@
+{
+  "case": "probe",
+  "model": "claude-gw-tier1a",
+  "role": "gold",
+  "attempt": 1,
+  "expected_native": "claude-opus-5-5",
+  "served_native": "claude-opus-5-5",
+  "proof": "gateway",
+  "status": "served",
+  "check": "ok",
+  "seconds": 29.673,
+  "tokens_in": 114393,
+  "tokens_cached": 190898,
+  "tokens_out": 1840,
+  "client_cost": 1.2853290000000002,
+  "client_ms": 25961,
+  "isolated": true,
+  "proxy_log": "probe-gold/proxy.log",
+  "reply": "probe-gold/reply.md",
+  "request_lines": 0,
+  "tier_lines": 5,
+  "response_lines": 5
+}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
new file mode 100644
index 000000000..0bf67f80d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
@@ -0,0 +1,48 @@
+# Allowed-files eval: probe notes (Task 6)
+
+Status: probe 1 (shared log) was read and the runner corrected; probe 2 (one proxy and one log per call) ran and both rows are `served`. Nothing is open.
+
+## Probe 1 (coordinator, 2026-12-22, shared proxy log)
+
+Evidence is kept in `probe-1-shared-log/` (`probe/` is the script's own copy, which the second call overwrote; `probe-candidate/` and `probe-gold/` are the coordinator's copies). The coordinator's own note is `.dev/issues/1616/probe-results-coordinator.md`.
+
+Observed headless JSON fields of `claude -p ... --output-format json` (both calls, exit 0):
+
+- reply text: `result`; call status: `is_error`, `subtype`, `terminal_reason`, `num_turns` (11 and 9).
+- tokens: `usage.input_tokens`, `usage.cache_creation_input_tokens`, `usage.cache_read_input_tokens`, `usage.output_tokens`. The gold call had `input_tokens` 14 and `cache_creation_input_tokens` 114218, so the runner counts cache creation as input (it is priced as input).
+- cost reported by the client: `total_cost_usd` (0.31 and 1.38 USD); time reported by the client: `duration_ms` (23670 and 35594 ms; the runner's own clock read 27.2 and 39.4 s around the process).
+- `modelUsage` is keyed by the requested picker id (`claude-gw-gpt-6.1-terra`, `claude-gw-tier1a`), so it never shows the served model.
+
+Tool-limiting flag: `--tools Read,Grep,Glob` was accepted, the calls used tools (9 and 11 turns), `permission_denials` was empty. The output does not prove that the tool set was limited; no other flag was tried.
+
+Route: a headless `claude -p` call reaches the proxy that `ANTHROPIC_BASE_URL` names (the candidate window holds 4 `REQUEST alias=claude-gw-gpt-6.1-terra` lines and 4 `RESPONSE ... served model=gpt-6.1-terra` lines). A tier id writes no `REQUEST` line (gold: 0 `REQUEST`, `TIER` lines instead).
+
+Attribution finding (the reason both rows said `substituted`): `~/.cache/ccsession/proxy.log` is one log shared by every session of the workspace (about 20 workers). The candidate window held, besides its own 4 + 4 lines, 39 answered `TIER` lines and `RESPONSE` lines for claude-opus-5-5, claude-opus-5-6, claude-sonnet-5-5 and gpt-6.1-sol of other sessions. The gold window held 18 claude-opus-5-5, 4 claude-opus-5-6, 51 claude-sonnet-5-5 and 5 gpt-6.1-sol answers, none tied to the call. So probe 1 proves neither that the gold route is Opus nor that it is not.
+
+Foreign or background `RESPONSE` lines appeared in both probe windows: yes.
+
+## Correction made before the freeze (tests in `tests/skills/test_allowed_files_eval.py`)
+
+1. Each call runs through its own proxy (`start_call_proxy`: the packaged `local-gateway-alias-proxy.py` on a free port, a new log file, an explicit gateway upstream, stopped after the call returns), and the client is pointed at it with `ANTHROPIC_BASE_URL` for that call only. Its log holds that call only. Logs go to `proxy-logs/<role>-<model>-<case>-<attempt>.log` (probe: `probe-<role>/proxy.log`).
+2. Attribution rule as corrected: `served` needs the request line (`REQUEST alias=<picker id>`, or for a tier id a `TIER <tier>: <slot> -> <native>; answered` line naming the expected native model), at least one `RESPONSE ... served model=` line and every `RESPONSE` line naming the expected native model, all in the call's own isolated log. Any other model in the isolated log is `substituted`: a gold row is accepted only when its isolated log shows no non-Opus answer, so a tier that fell back to another model is rejected and rerun as a new attempt. On the shared log (`--shared-log`, for rehearsal only) a foreign line that names another model makes the row `unknown` and never `substituted`; the shared log still cannot prove attribution, because a foreign request line for the same picker id with foreign answers that name the expected model can make a row `served` (a test pins this limit), so it is never used for a frozen eval.
+3. Each probe role writes its own folder (`probe-candidate/`, `probe-gold/`) so the second never overwrites the first.
+4. The gateway is the one behind this session's own proxy (`CCSESSION_GATEWAY_URL`, or `--upstream`, or `GW_PROXY_UPSTREAM`); the session's own `ANTHROPIC_BASE_URL` is never used, and the script prints no gateway address. The proxy itself prints the address once in its start line, so `stop_call_proxy` replaces it by `<gateway>` in the call's `proxy.log` and `proxy.log.stderr` when the call ends (tested); the two probe 2 folders had that line, so the same redaction was applied to their `proxy.log.stderr` files by hand-run script after the review found it (nothing else in them changed). That gateway is a cleartext `http` address on another host, which the script refuses unless the person running it passes `--allow-cleartext-upstream` (the workspace's own proxy already forwards to it).
+
+## Probe 2 (coordinator, 2026-12-22, one proxy and one log per call)
+
+The coordinator ran both corrected commands once, with `--allow-cleartext-upstream`, on the owner's word "1616 run both with flag" (2026-12-22 chat). Both exit 0. Files: `probe-candidate/` and `probe-gold/` (`row.json`, `raw.json`, `reply.md`, `proxy.log`, a copy `proxy-window.log`, and the proxy's own `proxy.log.lock` and `proxy.log.stderr`).
+
+| Probe | Row status | Served native model | `REQUEST` lines | `TIER ... answered` lines | `RESPONSE` lines | Seconds (own clock / client) | Client cost (USD) | Tool turns |
+|---|---|---|---|---|---|---|---|---|
+| candidate, `claude-gw-gpt-6.1-terra` | served | gpt-6.1-terra | 3 | 3 (tier2b, slot T2bModel01 -> gpt-6.1-terra) | 3 | 22.6 / 18.6 | 0.27 | 9 |
+| gold, `claude-gw-tier1a` | served | claude-opus-5-5 | 0 | 5 (tier1a, slot T1aModel01 -> claude-opus-5-5) | 5 | 29.7 / 26.0 | 1.29 | 7 |
+
+- The native model that answered the gold probe is `claude-opus-5-5`: all 5 of its `RESPONSE` lines and all 5 `TIER` lines name it. The gold route is usable.
+- Foreign or background `RESPONSE` lines in an isolated log: none. The candidate log holds 9 lines (3 + 3 + 3) and the gold log 10 lines (5 + 5), all the call's own.
+- The line counts are proxied requests, not turns (9 and 7 turns, 3 and 5 requests): a turn can be served without a new proxied request.
+- Both probe replies parse (`check` ok) and name the same files for the rename of `SCOPE_NOTE`; the gold reply gives search hits with line numbers, the candidate a shorter reason. Nothing is scored here.
+- No further adapter correction is needed: the fields, the flag and the route are settled as listed above.
+
+## Known limit
+
+The eval runs each model as a headless main session (a `claude -p` call with the tools Read, Grep and Glob), while in production the finder runs as an agent-file subagent with a different system prompt and hooks, so cost, time and accuracy may differ in production.
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
index 427f4cb49..bdf1e0f5f 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
@@ -29,9 +29,17 @@ Usage:
         Apply the frozen rule and write ``chosen-model.json``, or exit 1 with
         ``refused:no-model-eligible:<why>``.
     eval_allowed_files.py run --role gold|candidate --work-dir <dir> [--model <picker id>]
-            [--case <n>] [--dry-run] [--proxy-log <path>] [--checkout-root <dir>]
-            [--probe --expect <native id>]
-        Make the model calls, one at a time (a proxy-log window then holds one call).
+            [--case <n>] [--dry-run] [--upstream <url>] [--checkout-root <dir>]
+            [--shared-log [--proxy-log <path>]] [--probe --expect <native id>]
+        Make the model calls, one at a time. Each call runs through its own proxy on its
+        own port with a new log file (``<work-dir>/proxy-logs/``), so the log holds that
+        call only; the shared proxy log mixes the lines of every session of the
+        workspace (probe 1, 2026-12-22), so ``--shared-log`` is for rehearsal only: it
+        cannot tell another session's lines from this call's. A foreign line that names
+        another model makes the row ``unknown``, but a foreign line that matches the
+        request and names the expected model can still make it ``served``. The gateway
+        address that the proxy prints at its start is removed from the proxy's log and
+        error file when the call ends.
         Each pair of ``models.json`` and ``cases.json`` without an accepted row gets
         one new attempt: the case's base commit is extracted with ``git archive`` into a
         temporary folder (``.claude`` left out) that is removed after the call; the
@@ -40,14 +48,16 @@ Usage:
         ``replies/``. Status follows the gateway attribution rule (``attribute``). A
         pair is skipped when its highest-attempt row is ``served`` and, for role gold,
         its ``check`` is ``ok``; a candidate reply that the list checker refuses is an
-        accuracy result and is never retried. ``--dry-run`` prints the resolved proxy
-        log and each command and writes nothing. ``--probe`` makes one call for
-        ``--model`` (``--expect`` is the native model id the proxy should name) against a
-        built-in issue text in the current checkout, reads no ``models.json``,
-        ``cases.json`` or ``manifest.json`` and writes only under ``<work-dir>/probe/``.
-        UNVERIFIED until Task 6 of the plan probes it: the headless JSON fields
-        (``usage``, ``total_cost_usd``, ``duration_ms``), the ``--tools`` flag and that
-        a headless ``claude -p`` call goes through the proxy.
+        accuracy result and is never retried. A gold row counts only when its isolated
+        log shows the expected Opus model on every answer (a tier id can be answered by
+        another model of its tier). ``--dry-run`` prints the proxy plan and each command
+        and writes nothing. ``--probe`` makes one call for ``--model`` (``--expect`` is
+        the native model id the proxy should name) against a built-in issue text in the
+        current checkout, reads no ``models.json``, ``cases.json`` or ``manifest.json``
+        and writes only under ``<work-dir>/probe-<role>/``. Settled by probe 1
+        (2026-12-22): the headless JSON fields (``usage``, ``total_cost_usd``,
+        ``duration_ms``), the ``--tools`` flag, and that ``claude -p`` goes through the
+        proxy that ``ANTHROPIC_BASE_URL`` names.
 
 ``score``, ``report`` and ``select`` verify both frozen stages first; ``run`` verifies
 stage ``inputs`` (and stage ``gold`` for role candidate) unless it is a probe.
@@ -59,10 +69,12 @@ from __future__ import annotations
 
 import argparse
 import hashlib
+import ipaddress
 import json
 import os
 import re
 import shutil
+import socket
 import statistics
 import subprocess
 import sys
@@ -70,6 +82,7 @@ import tempfile
 import time
 from datetime import datetime, timezone
 from pathlib import Path
+from urllib.parse import urlsplit
 
 SCRIPT_DIR = Path(__file__).resolve().parent
 SKILL_DIR = SCRIPT_DIR.parent
@@ -624,11 +637,21 @@ def default_proxy_log(env: dict | None = None) -> Path:
     return Path(cache) / "ccsession" / "proxy.log"
 
 
-def call_model(argv: list[str], cwd: Path, timeout: float) -> tuple[int, str, str]:
-    """Run one model call: ``(exit code, stdout, stderr)``; 124 on a timeout."""
+def call_model(
+    argv: list[str], cwd: Path, timeout: float, env: dict | None = None
+) -> tuple[int, str, str]:
+    """Run one model call: ``(exit code, stdout, stderr)``; 124 on a timeout.
+
+    ``env`` replaces the environment of the call (the isolated proxy address goes here)."""
     try:
         done = subprocess.run(
-            argv, cwd=cwd, capture_output=True, text=True, timeout=timeout, check=False
+            argv,
+            cwd=cwd,
+            capture_output=True,
+            text=True,
+            timeout=timeout,
+            check=False,
+            env=env,
         )
     except subprocess.TimeoutExpired:
         return 124, "", "timeout"
@@ -638,7 +661,9 @@ def call_model(argv: list[str], cwd: Path, timeout: float) -> tuple[int, str, st
 
 
 def model_argv(prompt: str, picker_id: str) -> list[str]:
-    # UNVERIFIED until Task 6: the --tools flag and that this route reaches the proxy.
+    # Probe 1 (2026-12-22): `--tools Read,Grep,Glob` is accepted, the call used tools
+    # (num_turns 9 and 11) and reached the proxy; that the tool set is really limited is
+    # not shown by the output.
     return [
         "claude",
         "-p",
@@ -655,8 +680,11 @@ def model_argv(prompt: str, picker_id: str) -> list[str]:
 def parse_cli_output(stdout: str) -> dict | None:
     """Reply text, tokens and client cost from the headless JSON; None when unreadable.
 
-    UNVERIFIED until Task 6: the field names (``result``, ``usage``, ``total_cost_usd``).
-    A missing field is None.
+    Field names seen in probe 1 (2026-12-22): ``result`` (the reply), ``usage`` with
+    ``input_tokens``, ``cache_creation_input_tokens``, ``cache_read_input_tokens`` and
+    ``output_tokens``, ``total_cost_usd``, ``duration_ms``, ``num_turns``, ``is_error``.
+    ``modelUsage`` is keyed by the requested picker id, so it never proves the served
+    model. A missing field is None.
     """
     try:
         data = json.loads(stdout)
@@ -677,6 +705,9 @@ def parse_cli_output(stdout: str) -> dict | None:
         "tokens_cached": number("cache_read_input_tokens"),
         "tokens_out": number("output_tokens"),
         "client_cost": data.get("total_cost_usd"),
+        "client_ms": data.get("duration_ms")
+        if isinstance(data.get("duration_ms"), int | float)
+        else None,
         "is_error": bool(data.get("is_error")),
     }
 
@@ -710,7 +741,10 @@ def count_lines(window: list[str] | None) -> dict[str, int | None]:
 
 
 def attribute(
-    window: list[str] | None, picker_id: str, expected_native: str
+    window: list[str] | None,
+    picker_id: str,
+    expected_native: str,
+    isolated: bool = True,
 ) -> tuple[str, str, str | None]:
     """Gateway attribution of one call window: ``(status, proof, served native model)``.
 
@@ -718,9 +752,17 @@ def attribute(
     ``claude-gw-tier1a`` a ``TIER <tier>: <slot> -> <native>; answered`` line naming the
     expected native model instead, because a tier request writes no ``REQUEST`` line),
     at least one ``RESPONSE ... served model=`` line, and every such line naming the
-    expected native model. Any other served model is ``substituted``; a missing log or
-    no matching line is ``unknown``. UNVERIFIED until Task 6: the line shapes are those
-    of ``ccsession-tag/local-gateway-alias-proxy.py``.
+    expected native model. A missing log or no matching line is ``unknown``.
+
+    ``isolated`` says the window is the whole log of a proxy that served this one call
+    (``start_call_proxy``): then any other served model is ``substituted``, and that is
+    how a tier id that fell back to another model is caught (the gold must be Opus). A
+    shared log (``--shared-log``) holds other sessions' lines (probe 1, 2026-12-22: 39
+    foreign answered lines in one window), so a foreign line that names another model
+    proves nothing about this call and the row is ``unknown``, never ``substituted``. The
+    shared log cannot prove attribution: a foreign request line for the same picker id
+    and foreign answers that name the expected model still give ``served``, so a shared
+    log is for rehearsal and never for a frozen eval.
     """
     if window is None:
         return "unknown", "none", None
@@ -740,10 +782,168 @@ def attribute(
         return "unknown", "none", None
     others = [model for model in served if model != expected_native]
     if others:
+        if not isolated:
+            return "unknown", "none", None
         return "substituted", "gateway", others[0]
     return "served", "gateway", expected_native
 
 
+def _upstream_is_safe(url: str) -> bool:
+    """True for any ``https`` address and for ``http`` only on a loopback host."""
+    try:
+        parts = urlsplit(url)
+        host = parts.hostname
+    except ValueError:
+        return False
+    if parts.scheme == "https":
+        return bool(host)
+    if parts.scheme != "http" or not host:
+        return False
+    if host == "localhost":
+        return True
+    try:
+        return ipaddress.ip_address(host).is_loopback
+    except ValueError:
+        return False
+
+
+def resolve_upstream(
+    explicit: str | None,
+    environ: dict | None = None,
+    allow_cleartext: bool = False,
+) -> str:
+    """The gateway the per-call proxy forwards to: ``--upstream``, else ``GW_PROXY_UPSTREAM``,
+    else ``CCSESSION_GATEWAY_URL`` (the gateway behind this session's own shim). The
+    session's own ``ANTHROPIC_BASE_URL`` is never used: it is that session's shim. This
+    script never prints the URL; the proxy prints it once at its start, and
+    ``stop_call_proxy`` removes it from the proxy's log and error file.
+
+    A cleartext ``http`` address on another host is refused (credentials and prompts would
+    cross the network unencrypted) unless ``allow_cleartext`` is set by the person who runs
+    the eval: this workspace's own shim forwards to such a gateway already, so the opt-in
+    adds no exposure that every session does not have, but it is never silent."""
+    environ = os.environ if environ is None else environ
+    for value in (
+        explicit,
+        environ.get("GW_PROXY_UPSTREAM"),
+        environ.get("CCSESSION_GATEWAY_URL"),
+    ):
+        if value and value.startswith(("http://", "https://")):
+            if not allow_cleartext and not _upstream_is_safe(value):
+                raise EvalRefusal("upstream-cleartext")
+            return value
+    raise EvalRefusal("no-upstream")
+
+
+def free_port() -> int:
+    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
+        probe.bind(("127.0.0.1", 0))
+        return probe.getsockname()[1]
+
+
+def proxy_script(skill_dir: Path) -> tuple[Path, Path]:
+    """The proxy script and its support folder (``ccsession-tag``, beside this skill)."""
+    folder = skill_dir.parent / "ccsession-tag"
+    return folder / "local-gateway-alias-proxy.py", folder
+
+
+def start_call_proxy(
+    log: Path, upstream: str, skill_dir: Path, ready_timeout: float = 15.0
+) -> tuple[subprocess.Popen, str]:
+    """Start one proxy for one call: its own port and a new log file, so the log holds
+    the lines of that call only. Returns ``(process, url)``."""
+    script, support = proxy_script(skill_dir)
+    if not script.is_file():
+        raise EvalRefusal("proxy-script-missing")
+    if log.exists():
+        raise EvalRefusal(f"proxy-log-exists:{log.name}")
+    log.parent.mkdir(parents=True, exist_ok=True)
+    port = free_port()
+    env = dict(os.environ)
+    env.update(
+        GW_PROXY_PORT=str(port),
+        GW_PROXY_LOGFILE=str(log),
+        GW_PROXY_UPSTREAM=upstream,
+        CCSESSION_DIR=str(support),
+    )
+    stderr = open(f"{log}.stderr", "wb")  # noqa: SIM115 - closed by stop_call_proxy
+    process = subprocess.Popen(  # noqa: S603 - fixed argv, no shell
+        [sys.executable, str(script)],
+        env=env,
+        stdin=subprocess.DEVNULL,
+        stdout=subprocess.DEVNULL,
+        stderr=stderr,
+    )
+    process._eval_stderr = stderr  # type: ignore[attr-defined]
+    process._eval_upstream = upstream  # type: ignore[attr-defined]
+    process._eval_log = log  # type: ignore[attr-defined]
+    deadline = time.monotonic() + ready_timeout
+    while time.monotonic() < deadline:
+        if process.poll() is not None:
+            break
+        try:
+            with socket.create_connection(("127.0.0.1", port), timeout=0.2):
+                return process, f"http://127.0.0.1:{port}"
+        except OSError:
+            time.sleep(0.05)
+    stop_call_proxy(process)
+    raise EvalRefusal("proxy-not-ready")
+
+
+GATEWAY_MASK = "<gateway>"
+
+
+def redact_gateway(path: Path, upstream: str) -> bool:
+    """Replace the gateway address in the file ``path`` by ``<gateway>``; return whether
+    anything changed. The address is the full URL, its ``host:port`` and its host. A
+    loopback address is left alone: it names no other machine."""
+    try:
+        parts = urlsplit(upstream)
+        host = parts.hostname
+    except ValueError:
+        return False
+    if not host or host == "localhost":
+        return False
+    try:
+        if ipaddress.ip_address(host).is_loopback:
+            return False
+    except ValueError:
+        pass
+    try:
+        text = path.read_text(encoding="utf-8", errors="replace")
+    except OSError:
+        return False
+    redacted = text
+    for secret in (upstream.rstrip("/"), parts.netloc, host):
+        redacted = redacted.replace(secret, GATEWAY_MASK)
+    if redacted == text:
+        return False
+    path.write_text(redacted, encoding="utf-8")
+    return True
+
+
+def stop_call_proxy(process: subprocess.Popen, grace: float = 10.0) -> None:
+    """Stop the proxy and return only after it exited, so no late line reaches the log.
+
+    The proxy prints the gateway address once at its start, so the call's log and error
+    file are redacted here, after the exit and before anything reads the log."""
+    if process.poll() is None:
+        process.terminate()
+        try:
+            process.wait(timeout=grace)
+        except subprocess.TimeoutExpired:
+            process.kill()
+            process.wait()
+    stream = getattr(process, "_eval_stderr", None)
+    if stream is not None:
+        stream.close()
+    upstream = getattr(process, "_eval_upstream", None)
+    log = getattr(process, "_eval_log", None)
+    if upstream and log is not None:
+        for name in (log, Path(f"{log}.stderr")):
+            redact_gateway(name, upstream)
+
+
 def extract_checkout(commit: str, dest: Path, repo: Path) -> None:
     """Extract ``commit`` into the new folder ``dest`` (``.claude`` left out)."""
     dest.mkdir(parents=True, exist_ok=False)
@@ -803,7 +1003,9 @@ def make_row(
     if done["returncode"] != 0 or parsed is None or parsed["is_error"]:
         status, proof, served = "unserved", "none", None
     else:
-        status, proof, served = attribute(window, picker_id, expected_native)
+        status, proof, served = attribute(
+            window, picker_id, expected_native, done.get("isolated", True)
+        )
     unserved = status == "unserved"
     parsed = parsed or {}
     row = {
@@ -821,6 +1023,9 @@ def make_row(
         "tokens_cached": parsed.get("tokens_cached"),
         "tokens_out": parsed.get("tokens_out"),
         "client_cost": parsed.get("client_cost"),
+        "client_ms": parsed.get("client_ms"),
+        "isolated": bool(done.get("isolated", True)),
+        "proxy_log": done.get("log_name"),
         "reply": reply_path,
         **count_lines(window),
     }
@@ -828,18 +1033,50 @@ def make_row(
 
 
 def attributed_call(
-    argv: list[str], cwd: Path, proxy_log: Path, timeout: float, call
+    argv: list[str],
+    cwd: Path,
+    proxy_log: Path | None,
+    timeout: float,
+    call,
+    iso: dict | None = None,
 ) -> dict:
-    offset = log_size(proxy_log)
-    started = time.monotonic()
-    returncode, stdout, stderr = call(argv, cwd, timeout)
-    seconds = round(time.monotonic() - started, 3)
+    """One model call and the proxy-log lines that belong to it.
+
+    With ``iso`` (``{"log": Path, "upstream": str, "skill_dir": Path}``) the call runs
+    through its own proxy on its own port with a new log file; the proxy is stopped after
+    the call returns and the whole log is the window. Without it the window is the part of
+    the shared log written during the call, which other sessions write to as well."""
+    if iso is None:
+        offset = log_size(proxy_log)
+        started = time.monotonic()
+        returncode, stdout, stderr = call(argv, cwd, timeout, None)
+        seconds = round(time.monotonic() - started, 3)
+        return {
+            "returncode": returncode,
+            "stdout": stdout,
+            "stderr": stderr,
+            "seconds": seconds,
+            "window": read_window(proxy_log, offset),
+            "isolated": False,
+            "log_name": None,
+        }
+    process, url = start_call_proxy(iso["log"], iso["upstream"], iso["skill_dir"])
+    env = dict(os.environ)
+    env["ANTHROPIC_BASE_URL"] = url
+    try:
+        started = time.monotonic()
+        returncode, stdout, stderr = call(argv, cwd, timeout, env)
+        seconds = round(time.monotonic() - started, 3)
+    finally:
+        stop_call_proxy(process)
     return {
         "returncode": returncode,
         "stdout": stdout,
         "stderr": stderr,
         "seconds": seconds,
-        "window": read_window(proxy_log, offset),
+        "window": read_window(iso["log"], 0),
+        "isolated": True,
+        "log_name": iso.get("name", iso["log"].name),
     }
 
 
@@ -887,6 +1124,9 @@ def run_eval(
     case: str | None = None,
     dry_run: bool = False,
     proxy_log: Path | None = None,
+    shared_log: bool = False,
+    upstream: str | None = None,
+    allow_cleartext: bool = False,
     checkout_root: Path | None = None,
     repo_root: Path = Path("."),
     skill_dir: Path = SKILL_DIR,
@@ -894,22 +1134,34 @@ def run_eval(
     call=None,
     out=print,
 ) -> list[dict]:
-    """Make the calls of every pair that has no accepted row; return the new rows."""
+    """Make the calls of every pair that has no accepted row; return the new rows.
+
+    Each call runs through its own proxy and its own log file under ``proxy-logs/`` of the
+    work directory (``shared_log=False``); ``shared_log=True`` reads the shared proxy log
+    instead, where other sessions' lines make a row ``unknown`` at best."""
     call = call or call_model
     verify(work_dir, "inputs", skill_dir)
     if role == "candidate":
         verify(work_dir, "gold", skill_dir)
-    log = proxy_log or default_proxy_log()
+    log = (proxy_log or default_proxy_log()) if shared_log else None
     pairs = plan_pairs(work_dir, role, model, case)
     ref_text = (skill_dir / "refs/allowed-files.md").read_text(encoding="utf-8")
     if dry_run:
-        out(f"proxy-log: {log}")
+        out(
+            describe_proxy(
+                f"one new log per call under {work_dir / 'proxy-logs'}",
+                log,
+                upstream,
+                allow_cleartext,
+            )
+        )
         for m, c, attempt in pairs:
             prompt = build_prompt(ref_text, case_issue_text(c), Path("<checkout>"))
             shown = model_argv(f"<prompt {len(prompt)} characters>", m["picker_id"])
             out(f"call: role={role} case={c['number']} attempt={attempt} argv={shown}")
         out(f"calls planned: {len(pairs)}")
         return []
+    resolved = None if shared_log else resolve_upstream(upstream, None, allow_cleartext)
     own_root = checkout_root is None
     root = (
         Path(tempfile.mkdtemp(prefix="allowed-files-eval-"))
@@ -919,6 +1171,17 @@ def run_eval(
     rows = []
     try:
         for m, c, attempt in pairs:
+            name = f"{role}-{m['picker_id']}-{c['number']}-{attempt}"
+            iso = (
+                None
+                if shared_log
+                else {
+                    "log": work_dir / "proxy-logs" / f"{name}.log",
+                    "name": f"proxy-logs/{name}.log",
+                    "upstream": resolved,
+                    "skill_dir": skill_dir,
+                }
+            )
             row = run_pair(
                 work_dir,
                 role,
@@ -931,6 +1194,7 @@ def run_eval(
                 log,
                 timeout,
                 call,
+                iso,
             )
             append_row(work_dir, row)
             rows.append(row)
@@ -953,16 +1217,17 @@ def run_pair(
     ref_text: str,
     root: Path,
     repo_root: Path,
-    log: Path,
+    log: Path | None,
     timeout: float,
     call,
+    iso: dict | None = None,
 ) -> dict:
     checkout = root / str(case["number"])
     extract_checkout(case["base_commit"], checkout, repo_root)
     try:
         prompt = build_prompt(ref_text, case_issue_text(case), checkout)
         done = attributed_call(
-            model_argv(prompt, model["picker_id"]), checkout, log, timeout, call
+            model_argv(prompt, model["picker_id"]), checkout, log, timeout, call, iso
         )
         name = f"{role}-{model['picker_id']}-{case['number']}-{attempt}"
         row, reply = make_row(
@@ -990,19 +1255,37 @@ def run_probe(
     expect: str,
     *,
     proxy_log: Path | None = None,
+    shared_log: bool = False,
+    upstream: str | None = None,
+    allow_cleartext: bool = False,
     skill_dir: Path = SKILL_DIR,
     timeout: float = 1800,
     call=None,
     out=print,
     cwd: Path | None = None,
 ) -> dict:
-    """One call against a built-in issue in the current checkout; writes ``probe/`` only."""
+    """One call against a built-in issue in the current checkout.
+
+    Writes only under ``<work-dir>/probe-<role>/`` (one folder per role, so the second
+    probe never overwrites the first), through its own proxy unless ``shared_log``."""
     call = call or call_model
-    log = proxy_log or default_proxy_log()
+    log = (proxy_log or default_proxy_log()) if shared_log else None
     checkout = cwd or Path.cwd()
+    probe_dir = work_dir / f"probe-{role}"
+    iso = (
+        None
+        if shared_log
+        else {
+            "log": probe_dir / "proxy.log",
+            "name": f"probe-{role}/proxy.log",
+            "upstream": resolve_upstream(upstream, None, allow_cleartext),
+            "skill_dir": skill_dir,
+        }
+    )
     ref_text = (skill_dir / "refs/allowed-files.md").read_text(encoding="utf-8")
     prompt = build_prompt(ref_text, PROBE_ISSUE, checkout)
-    done = attributed_call(model_argv(prompt, model), checkout, log, timeout, call)
+    probe_dir.mkdir(parents=True, exist_ok=True)
+    done = attributed_call(model_argv(prompt, model), checkout, log, timeout, call, iso)
     row, reply = make_row(
         case="probe",
         picker_id=model,
@@ -1011,10 +1294,8 @@ def run_probe(
         attempt=1,
         done=done,
         checkout=checkout,
-        reply_path="probe/reply.md",
+        reply_path=f"probe-{role}/reply.md",
     )
-    probe_dir = work_dir / "probe"
-    probe_dir.mkdir(parents=True, exist_ok=True)
     (probe_dir / "reply.md").write_text(reply or "", encoding="utf-8")
     (probe_dir / "raw.json").write_text(done["stdout"], encoding="utf-8")
     (probe_dir / "stderr.txt").write_text(done["stderr"], encoding="utf-8")
@@ -1031,7 +1312,32 @@ def run_probe(
     return row
 
 
+def describe_proxy(
+    where: str, shared: Path | None, upstream: str | None, allow_cleartext: bool = False
+) -> str:
+    """The first line of a preview: which proxy log the calls will be read from (the
+    gateway address itself is never printed)."""
+    if shared is not None:
+        return f"proxy-log: {shared}"
+    try:
+        resolve_upstream(upstream, None, allow_cleartext)
+        found = "found"
+    except EvalRefusal as exc:
+        found = (
+            "refused: a cleartext http gateway on another host (add --allow-cleartext-upstream "
+            "to accept it)"
+            if exc.code == "upstream-cleartext"
+            else "none found (pass --upstream, or set GW_PROXY_UPSTREAM or CCSESSION_GATEWAY_URL)"
+        )
+    return (
+        f"proxy-log: {where}, each call through its own proxy; gateway upstream {found}"
+    )
+
+
 def cmd_run(args: argparse.Namespace) -> int:
+    if args.proxy_log and not args.shared_log:
+        raise EvalRefusal("proxy-log-needs-shared-log")
+    shared = (args.proxy_log or default_proxy_log()) if args.shared_log else None
     if args.probe:
         if not args.model or not args.expect:
             raise EvalRefusal("probe-needs-model-and-expect")
@@ -1039,7 +1345,14 @@ def cmd_run(args: argparse.Namespace) -> int:
             ref = (args.skill_dir / "refs/allowed-files.md").read_text(encoding="utf-8")
             prompt = build_prompt(ref, PROBE_ISSUE, Path.cwd())
             shown = model_argv(f"<prompt {len(prompt)} characters>", args.model)
-            print(f"proxy-log: {args.proxy_log or default_proxy_log()}")
+            print(
+                describe_proxy(
+                    f"{args.work_dir / f'probe-{args.role}' / 'proxy.log'} (a new file)",
+                    shared,
+                    args.upstream,
+                    args.allow_cleartext_upstream,
+                )
+            )
             print(f"call: role={args.role} case=probe argv={shown}")
             return 0
         run_probe(
@@ -1048,6 +1361,9 @@ def cmd_run(args: argparse.Namespace) -> int:
             args.model,
             args.expect,
             proxy_log=args.proxy_log,
+            shared_log=args.shared_log,
+            upstream=args.upstream,
+            allow_cleartext=args.allow_cleartext_upstream,
             skill_dir=args.skill_dir,
             timeout=args.timeout,
         )
@@ -1061,6 +1377,9 @@ def cmd_run(args: argparse.Namespace) -> int:
         case=args.case,
         dry_run=args.dry_run,
         proxy_log=args.proxy_log,
+        shared_log=args.shared_log,
+        upstream=args.upstream,
+        allow_cleartext=args.allow_cleartext_upstream,
         checkout_root=args.checkout_root,
         repo_root=args.repo_root,
         skill_dir=args.skill_dir,
@@ -1095,9 +1414,12 @@ def build_parser() -> argparse.ArgumentParser:
     add("select", "apply the frozen rule and write chosen-model.json")
     run = add("run", "make the model calls of the pairs that have no accepted row")
     run.epilog = (
-        "UNVERIFIED until Task 6 of the plan probes it: the headless JSON fields "
-        "(usage, total_cost_usd, duration_ms), the --tools flag and that a headless "
-        "model call is routed through the proxy."
+        "Each call runs through its own proxy with a new log file, so a log holds one "
+        "call and no other session's lines (the shared proxy log mixes about twenty "
+        "sessions). Probe 1 (2026-12-22) settled the headless JSON fields (usage, "
+        "total_cost_usd, duration_ms) and the --tools flag; the gold served-by-Opus "
+        "proof comes from the isolated log of the corrected probe, UNVERIFIED until "
+        "that probe has run."
     )
     run.add_argument("--role", required=True, choices=("gold", "candidate"))
     run.add_argument("--model", help="only this picker id")
@@ -1105,11 +1427,31 @@ def build_parser() -> argparse.ArgumentParser:
     run.add_argument(
         "--dry-run", action="store_true", help="print the plan, write nothing"
     )
+    run.add_argument(
+        "--shared-log",
+        action="store_true",
+        help="rehearsal only: do not start a proxy per call, read the shared proxy log "
+        "instead (other sessions write to it and cannot be told from this call, so a "
+        "row there proves nothing; never use it for a frozen eval)",
+    )
     run.add_argument(
         "--proxy-log",
         type=Path,
-        help="the proxy log (default: GW_PROXY_LOGFILE, else the cache folder's "
-        "ccsession/proxy.log)",
+        help="with --shared-log: the proxy log (default: GW_PROXY_LOGFILE, else "
+        "XDG_CACHE_HOME/ccsession/proxy.log, else ~/.cache/ccsession/proxy.log)",
+    )
+    run.add_argument(
+        "--allow-cleartext-upstream",
+        action="store_true",
+        help="accept a gateway that is a cleartext http address on another host (the "
+        "workspace's own shim forwards to one; credentials and prompts then cross the "
+        "network unencrypted, as they do for every session)",
+    )
+    run.add_argument(
+        "--upstream",
+        help="the gateway the per-call proxy forwards to (default: GW_PROXY_UPSTREAM, "
+        "else CCSESSION_GATEWAY_URL; this script never prints it, and the proxy's log "
+        "and error file of each call are redacted)",
     )
     run.add_argument(
         "--checkout-root",
@@ -1119,7 +1461,8 @@ def build_parser() -> argparse.ArgumentParser:
     run.add_argument(
         "--probe",
         action="store_true",
-        help="one call for --model against a built-in issue; writes only probe/",
+        help="one call for --model against a built-in issue; writes only "
+        "probe-<role>/ (one folder per role)",
     )
     run.add_argument("--expect", help="with --probe: the native model id to expect")
     run.add_argument("--timeout", type=float, default=1800, help="seconds per call")
diff --git a/tests/skills/test_allowed_files_eval.py b/tests/skills/test_allowed_files_eval.py
index d4f341de7..447aa66b3 100644
--- a/tests/skills/test_allowed_files_eval.py
+++ b/tests/skills/test_allowed_files_eval.py
@@ -8,8 +8,10 @@ row is built here, and the work directory is a temporary one.
 import importlib.util
 import json
 import os
+import socket
 import subprocess
 import sys
+import time
 from pathlib import Path
 
 import pytest
@@ -617,17 +619,20 @@ class FakeModel:
         )
         self.calls = []
 
-    def __call__(self, argv, cwd, timeout):
+    def __call__(self, argv, cwd, timeout, env=None):
         self.calls.append(
             {
                 "argv": argv,
                 "cwd": cwd,
+                "env": env,
                 "claude_dir": (cwd / ".claude").exists(),
                 "src": (cwd / "src/a.py").exists(),
             }
         )
-        if self.log is not None and self.lines is not None:
-            with self.log.open("a") as stream:
+        # ``log`` is a path (the shared log) or a dict that the fake proxy fills in.
+        target = self.log["log"] if isinstance(self.log, dict) else self.log
+        if target is not None and self.lines is not None:
+            with target.open("a") as stream:
                 stream.write("\n".join(self.lines(argv)) + "\n")
         payload = {
             "result": self.reply,
@@ -638,6 +643,7 @@ class FakeModel:
                 "output_tokens": 50,
             },
             "total_cost_usd": 0.02,
+            "duration_ms": 1234,
         }
         return self.rc, self.stdout or json.dumps(payload), ""
 
@@ -688,7 +694,9 @@ def run_env(tmp_path, role="candidate", models=(("m1", "n1"),), cases=("101", "1
 
 
 def go(env, role="candidate", fake=None, **kwargs):
+    """Run through the shared-log mode unless the test says ``shared_log=False``."""
     fake = fake or FakeModel()
+    kwargs.setdefault("shared_log", True)
     rows = ev.run_eval(
         env["work"],
         role,
@@ -706,7 +714,8 @@ def go(env, role="candidate", fake=None, **kwargs):
 ROW_KEYS = {
     "case", "model", "role", "attempt", "expected_native", "served_native", "proof",
     "status", "check", "seconds", "tokens_in", "tokens_cached", "tokens_out",
-    "client_cost", "reply", "request_lines", "tier_lines", "response_lines",
+    "client_cost", "client_ms", "isolated", "proxy_log", "reply", "request_lines",
+    "tier_lines", "response_lines",
 }  # fmt: skip
 
 
@@ -747,6 +756,8 @@ def test_run_writes_one_row_per_pair_with_every_field(tmp_path):
         50,
     )
     assert first["client_cost"] == 0.02 and first["seconds"] >= 0
+    assert first["client_ms"] == 1234
+    assert (first["isolated"], first["proxy_log"]) == (False, None)
     assert (first["request_lines"], first["response_lines"]) == (3, 3)
     reply = env["work"] / first["reply"]
     assert reply.read_text() == OK_REPLY
@@ -780,13 +791,18 @@ def test_a_tier_line_that_names_another_model_is_not_served(tmp_path):
     assert rows[0]["status"] == "unknown"  # no tier line names the expected model
 
 
-def test_one_response_line_naming_another_model_makes_the_row_substituted(tmp_path):
+FOREIGN = "2026-12-22T10:00:01 RESPONSE backend served model=other"
+
+
+def test_a_foreign_response_line_in_the_shared_log_makes_the_row_unknown(tmp_path):
+    # Probe 1 (2026-12-22): the shared log holds other sessions' answered lines, so such
+    # a line that names another model proves nothing about this call: unknown, and never
+    # substituted (a matching foreign line cannot be told apart, see the test below).
     env = run_env(tmp_path, cases=("101",))
-    lines = request_lines("m1", "n1") + [
-        "2026-12-22T10:00:01 RESPONSE backend served model=other"
-    ]
+    lines = request_lines("m1", "n1") + [FOREIGN]
     rows, _ = go(env, fake=FakeModel(env["log"], lambda argv: lines))
-    assert (rows[0]["status"], rows[0]["served_native"]) == ("substituted", "other")
+    assert (rows[0]["status"], rows[0]["served_native"]) == ("unknown", None)
+    assert rows[0]["isolated"] is False
 
 
 def test_a_missing_log_or_a_window_without_a_matching_line_is_unknown(tmp_path):
@@ -886,8 +902,8 @@ def test_a_default_checkout_root_is_a_temporary_folder_that_is_removed(tmp_path)
     env = run_env(tmp_path, cases=("101",))
     fake = FakeModel(env["log"], served_for("m1", "n1"))
     ev.run_eval(
-        env["work"], "candidate", proxy_log=env["log"], repo_root=env["repo"],
-        skill_dir=env["skill"], call=fake, out=lambda line: None,
+        env["work"], "candidate", proxy_log=env["log"], shared_log=True,
+        repo_root=env["repo"], skill_dir=env["skill"], call=fake, out=lambda line: None,
     )  # fmt: skip
     used = fake.calls[0]["cwd"]
     assert used.parent.name.startswith("allowed-files-eval-")
@@ -915,9 +931,9 @@ def test_dry_run_prints_the_log_and_every_command_and_writes_nothing(tmp_path):
     before = sorted(str(p) for p in tmp_path.rglob("*"))
     shown = []
     rows = ev.run_eval(
-        env["work"], "candidate", dry_run=True, proxy_log=env["log"], checkout_root=env["root"],
-        repo_root=env["repo"], skill_dir=env["skill"], call=lambda *a: pytest.fail("called"),
-        out=shown.append,
+        env["work"], "candidate", dry_run=True, proxy_log=env["log"], shared_log=True,
+        checkout_root=env["root"], repo_root=env["repo"], skill_dir=env["skill"],
+        call=lambda *a: pytest.fail("called"), out=shown.append,
     )  # fmt: skip
     assert rows == [] and sorted(str(p) for p in tmp_path.rglob("*")) == before
     assert shown[0] == f"proxy-log: {env['log']}"
@@ -953,6 +969,7 @@ def test_probe_dry_run_dispatch_never_calls_a_model_or_writes(
                 str(work),
                 "--skill-dir",
                 str(skill),
+                "--shared-log",
                 "--proxy-log",
                 str(log),
                 "--probe",
@@ -976,31 +993,355 @@ def test_probe_dry_run_dispatch_never_calls_a_model_or_writes(
     assert "call:" in shown and "m9" in shown and "--tools" in shown
 
 
-def test_the_probe_runs_with_expect_and_writes_only_under_probe(tmp_path):
+def probe_env(tmp_path):
     work = tmp_path / "work"
     work.mkdir()
     skill = tmp_path / "skill"
     (skill / "refs").mkdir(parents=True)
     (skill / "refs/allowed-files.md").write_text("the ref\n")
+    return work, skill
+
+
+def test_the_probe_runs_with_expect_and_writes_only_under_its_role_folder(tmp_path):
+    work, skill = probe_env(tmp_path)
     log = tmp_path / "proxy.log"
     log.write_text("")
     fake = FakeModel(
         log, served_for("m9", "n9"), reply=table([("src/a.py", "touched", "Edited.")])
     )
     row = ev.run_probe(
-        work, "candidate", "m9", "n9", proxy_log=log, skill_dir=skill, call=fake,
-        out=lambda line: None, cwd=tmp_path,
+        work, "candidate", "m9", "n9", proxy_log=log, shared_log=True, skill_dir=skill,
+        call=fake, out=lambda line: None, cwd=tmp_path,
     )  # fmt: skip
     assert row["status"] == "served" and row["case"] == "probe"
-    assert sorted(p.name for p in work.iterdir()) == ["probe"]
-    assert sorted(p.name for p in (work / "probe").iterdir()) == [
+    assert sorted(p.name for p in work.iterdir()) == ["probe-candidate"]
+    folder = work / "probe-candidate"
+    assert sorted(p.name for p in folder.iterdir()) == [
         "proxy-window.log", "raw.json", "reply.md", "row.json", "stderr.txt",
     ]  # fmt: skip
-    assert json.loads((work / "probe/row.json").read_text()) == row
-    assert "REQUEST alias=m9" in (work / "probe/proxy-window.log").read_text()
+    assert json.loads((folder / "row.json").read_text()) == row
+    assert "REQUEST alias=m9" in (folder / "proxy-window.log").read_text()
     assert fake.calls[0]["cwd"] == tmp_path and "the ref" in fake.calls[0]["argv"][2]
 
 
+def test_each_probe_role_keeps_its_own_folder(tmp_path):
+    work, skill = probe_env(tmp_path)
+    log = tmp_path / "proxy.log"
+    log.write_text("")
+    for role, picker in (("candidate", "m9"), ("gold", "claude-gw-tier1a")):
+        fake = FakeModel(log, lambda argv: request_lines("m9", "n9"))
+        ev.run_probe(
+            work, role, picker, "n9", proxy_log=log, shared_log=True, skill_dir=skill,
+            call=fake, out=lambda line: None, cwd=tmp_path,
+        )  # fmt: skip
+    rows = {
+        r: json.loads((work / f"probe-{r}/row.json").read_text())
+        for r in ("candidate", "gold")
+    }
+    assert sorted(p.name for p in work.iterdir()) == ["probe-candidate", "probe-gold"]
+    assert (rows["candidate"]["model"], rows["gold"]["model"]) == (
+        "m9",
+        "claude-gw-tier1a",
+    )
+
+
+# --- isolated attribution: one proxy and one log per call ------------------------------
+
+
+class FakeProxies:
+    """Replaces ``start_call_proxy``/``stop_call_proxy`` and records what the call saw."""
+
+    def __init__(self, monkeypatch):
+        self.holder = {"log": None}
+        self.started, self.stopped, self.running = [], [], 0
+        monkeypatch.setattr(ev, "start_call_proxy", self.start)
+        monkeypatch.setattr(ev, "stop_call_proxy", self.stop)
+
+    def start(self, log, upstream, skill_dir, ready_timeout=15.0):
+        log.parent.mkdir(parents=True, exist_ok=True)
+        assert not log.exists()
+        log.write_text("")
+        self.holder["log"] = log
+        self.running += 1
+        self.started.append((log, upstream))
+        return object(), f"http://127.0.0.1:{4100 + len(self.started)}"
+
+    def stop(self, process, grace=10.0):
+        self.running -= 1
+        self.stopped.append(process)
+
+
+UPSTREAM = "https://gateway.example.invalid/cli"
+
+
+def iso_go(env, role="candidate", fake=None, **kwargs):
+    return go(env, role=role, fake=fake, shared_log=False, upstream=UPSTREAM, **kwargs)
+
+
+def test_each_call_runs_through_its_own_proxy_and_log(tmp_path, monkeypatch):
+    env = run_env(tmp_path, cases=("101", "102"))
+    proxies = FakeProxies(monkeypatch)
+    fake = FakeModel(proxies.holder, served_for("m1", "n1"))
+    rows, _ = iso_go(env, fake=fake)
+    assert len(rows) == 2 and len(proxies.started) == 2
+    logs = [log for log, _ in proxies.started]
+    assert logs[0] != logs[1] and all(
+        p.parent == env["work"] / "proxy-logs" for p in logs
+    )
+    assert all(up == UPSTREAM for _, up in proxies.started)
+    assert proxies.running == 0  # stopped after every call
+    # the call's environment points the client at the proxy of this call only
+    envs = [c["env"]["ANTHROPIC_BASE_URL"] for c in fake.calls]
+    assert envs == ["http://127.0.0.1:4101", "http://127.0.0.1:4102"]
+    assert all(r["isolated"] is True and r["status"] == "served" for r in rows)
+    assert rows[0]["proxy_log"] == "proxy-logs/candidate-m1-101-1.log"
+    # each log holds that call's lines only
+    assert (env["work"] / rows[0]["proxy_log"]).read_text().count("REQUEST") == 3
+
+
+def test_the_ambient_shared_log_is_never_read_in_isolated_mode(tmp_path, monkeypatch):
+    env = run_env(tmp_path, cases=("101",))
+    env["log"].write_text(
+        "\n".join(request_lines("m1", "n1")) + "\n"
+    )  # would make a shared-log row served
+    proxies = FakeProxies(monkeypatch)
+    rows, _ = iso_go(env, fake=FakeModel(proxies.holder, lambda argv: []))
+    assert rows[0]["status"] == "unknown" and rows[0]["request_lines"] == 0
+
+
+def test_a_gold_tier_call_answered_by_another_model_is_substituted_and_rerun(
+    tmp_path, monkeypatch
+):
+    env = run_env(tmp_path, cases=("101",))
+    proxies = FakeProxies(monkeypatch)
+    lines = tier_lines("tier1a", "opus-native") + [FOREIGN]  # tier fell back mid-call
+    rows, _ = iso_go(env, role="gold", fake=FakeModel(proxies.holder, lambda a: lines))
+    assert (rows[0]["status"], rows[0]["served_native"]) == ("substituted", "other")
+    # a substituted gold row is not accepted: the next run makes attempt 2
+    rows, _ = iso_go(
+        env, role="gold",
+        fake=FakeModel(proxies.holder, lambda a: tier_lines("tier1a", "opus-native")),
+    )  # fmt: skip
+    assert (rows[0]["attempt"], rows[0]["status"]) == (2, "served")
+    assert rows[0]["served_native"] == "opus-native"
+
+
+def test_attribution_of_the_probe_1_windows_of_2026_12_22():
+    stamp = "2026-12-22T19:49:09"
+    window = [
+        f"{stamp} REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra",
+        f"{stamp} RESPONSE backend served model=gpt-6.1-terra",
+        f"{stamp} TIER tier1b: T1bModel01 -> claude-sonnet-5-5; answered status=200 count=0",
+        f"{stamp} RESPONSE backend served model=claude-opus-5-6",
+    ]
+    args = (window, "claude-gw-gpt-6.1-terra", "gpt-6.1-terra")
+    assert (
+        ev.attribute(*args, isolated=False)[0] == "unknown"
+    )  # shared: no proof either way
+    assert ev.attribute(*args, isolated=True)[:2] == ("substituted", "gateway")
+    only_own = window[:2]
+    assert ev.attribute(only_own, *args[1:], isolated=True) == (
+        "served", "gateway", "gpt-6.1-terra",
+    )  # fmt: skip
+
+
+def test_resolve_upstream_order_and_safety():
+    env = {
+        "GW_PROXY_UPSTREAM": "https://a.example.invalid/cli",
+        "ANTHROPIC_BASE_URL": "http://127.0.0.1:4010",
+    }
+    assert (
+        ev.resolve_upstream("https://own.example.invalid/cli", env)
+        == "https://own.example.invalid/cli"
+    )
+    assert ev.resolve_upstream(None, env) == "https://a.example.invalid/cli"
+    gw = {
+        "CCSESSION_GATEWAY_URL": "http://127.0.0.1:4000/cli",
+        "ANTHROPIC_BASE_URL": "http://127.0.0.1:4010",
+    }
+    assert ev.resolve_upstream(None, gw) == "http://127.0.0.1:4000/cli"
+    for bad, code in (
+        (
+            {"ANTHROPIC_BASE_URL": "http://127.0.0.1:4010"},
+            "no-upstream",
+        ),  # the session's own shim
+        ({}, "no-upstream"),
+        (
+            {"CCSESSION_GATEWAY_URL": "http://gateway.example.invalid/cli"},
+            "upstream-cleartext",
+        ),
+    ):
+        with pytest.raises(ev.EvalRefusal) as caught:
+            ev.resolve_upstream(None, bad)
+        assert caught.value.code == code
+
+
+def test_a_cleartext_gateway_on_another_host_needs_the_explicit_opt_in(
+    tmp_path, monkeypatch, capsys
+):
+    cleartext = {"CCSESSION_GATEWAY_URL": "http://gateway.example.invalid/cli"}
+    assert (
+        ev.resolve_upstream(None, cleartext, allow_cleartext=True)
+        == "http://gateway.example.invalid/cli"
+    )
+    env = run_env(tmp_path, cases=("101",))
+    monkeypatch.delenv("GW_PROXY_UPSTREAM", raising=False)
+    monkeypatch.setenv("CCSESSION_GATEWAY_URL", cleartext["CCSESSION_GATEWAY_URL"])
+    base = ["run", "--role", "candidate", "--work-dir", str(env["work"]),
+            "--skill-dir", str(env["skill"]), "--repo-root", str(env["repo"]), "--dry-run"]  # fmt: skip
+    assert (
+        ev.main(base) == 0
+    )  # a preview says what is missing and the script prints no host
+    out = capsys.readouterr().out
+    assert (
+        "refused: a cleartext http gateway" in out
+        and "--allow-cleartext-upstream" in out
+    )
+    assert "gateway.example.invalid" not in out
+    assert ev.main([*base, "--allow-cleartext-upstream"]) == 0
+    assert "gateway upstream found" in capsys.readouterr().out
+    # a real run without the opt-in is refused before any call is made
+    monkeypatch.setattr(ev, "call_model", lambda *a, **k: pytest.fail("called"))
+    run = base[:-1]
+    assert ev.main(run) == 1
+    assert capsys.readouterr().out.strip() == "refused:upstream-cleartext"
+
+
+def test_a_foreign_line_that_matches_the_request_can_still_make_a_shared_row_served():
+    # The limit the text states: the shared log cannot prove attribution, so it is for
+    # rehearsal only. An isolated log holds one call, so the same window is not an issue.
+    own = "2026-12-22T10:00:00 REQUEST alias=m1 -> real=n1"
+    foreign = "2026-12-22T10:00:00 REQUEST alias=m1 -> real=n1"  # another session
+    answers = ["2026-12-22T10:00:01 RESPONSE backend served model=n1"] * 2
+    assert (
+        ev.attribute([own, foreign, *answers], "m1", "n1", isolated=False)[0]
+        == "served"
+    )
+    assert (
+        "for rehearsal only" in ev.__doc__
+        and "cannot tell another session" in ev.__doc__
+    )
+
+
+def test_redaction_removes_the_gateway_address_in_every_form_and_keeps_the_rest(
+    tmp_path,
+):
+    upstream = "http://gateway.example.invalid:4000/cli"
+    path = tmp_path / "proxy.log.stderr"
+    path.write_text(
+        "[proxy] listening on http://127.0.0.1:46535  ->  http://gateway.example.invalid:4000/cli\n"
+        "[proxy] retry gateway.example.invalid:4000 failed; host gateway.example.invalid\n"
+    )
+    assert ev.redact_gateway(path, upstream) is True
+    text = path.read_text()
+    assert "gateway.example.invalid" not in text and text.count(ev.GATEWAY_MASK) == 3
+    assert "listening on http://127.0.0.1:46535" in text
+    assert ev.redact_gateway(path, upstream) is False  # nothing left to change
+    for loopback in ("http://127.0.0.1:9/cli", "http://localhost:9/cli"):
+        keep = tmp_path / "keep.log"
+        keep.write_text(f"listening -> {loopback}\n")
+        assert ev.redact_gateway(keep, loopback) is False
+        assert keep.read_text() == f"listening -> {loopback}\n"
+    assert ev.redact_gateway(tmp_path / "absent.log", upstream) is False
+
+
+def test_the_real_proxy_start_line_is_redacted_when_the_call_ends(tmp_path):
+    log = tmp_path / "logs" / "two.log"
+    upstream = "http://gateway.example.invalid:4000/cli"
+    process, url = ev.start_call_proxy(log, upstream, SKILL)
+    port = url.rsplit(":", 1)[1]
+    try:
+        deadline = time.monotonic() + 5
+        stderr = Path(f"{log}.stderr")
+        while (
+            "gateway.example.invalid" not in stderr.read_text()
+            and time.monotonic() < deadline
+        ):
+            time.sleep(0.05)
+        assert (
+            "gateway.example.invalid" in stderr.read_text()
+        )  # the proxy does print it
+    finally:
+        ev.stop_call_proxy(process)
+    text = stderr.read_text()
+    assert "gateway.example.invalid" not in text and ev.GATEWAY_MASK in text
+    assert f"listening on http://127.0.0.1:{port}" in text
+    assert not log.exists() or "gateway.example.invalid" not in log.read_text()
+
+
+def test_the_real_proxy_starts_on_its_own_port_with_a_new_log_and_stops(tmp_path):
+    log = tmp_path / "logs" / "one.log"
+    process, url = ev.start_call_proxy(log, "http://127.0.0.1:9/cli", SKILL)
+    try:
+        assert url.startswith("http://127.0.0.1:") and process.poll() is None
+        assert url != "http://127.0.0.1:4010"
+        log.write_text("x\n")  # an existing log is refused, never appended to
+        with pytest.raises(ev.EvalRefusal, match="proxy-log-exists"):
+            ev.start_call_proxy(log, "http://127.0.0.1:9/cli", SKILL)
+    finally:
+        ev.stop_call_proxy(process)
+    assert process.poll() is not None  # returns only after the process exited
+    port = int(url.rsplit(":", 1)[1])
+    with pytest.raises(OSError):
+        socket.create_connection(("127.0.0.1", port), timeout=0.5).close()
+
+
+def test_the_proxy_script_missing_is_refused(tmp_path):
+    with pytest.raises(ev.EvalRefusal, match="proxy-script-missing"):
+        ev.start_call_proxy(
+            tmp_path / "x.log", "http://127.0.0.1:9/cli", tmp_path / "skill"
+        )
+
+
+def test_a_proxy_log_option_without_shared_log_is_refused(tmp_path, capsys):
+    argv = [
+        "run",
+        "--role",
+        "candidate",
+        "--work-dir",
+        str(tmp_path),
+        "--proxy-log",
+        "x.log",
+    ]
+    assert ev.main(argv) == 1
+    assert capsys.readouterr().out.strip() == "refused:proxy-log-needs-shared-log"
+
+
+def test_the_isolated_dry_run_names_the_plan_and_never_prints_the_gateway(
+    tmp_path, monkeypatch, capsys
+):
+    env = run_env(tmp_path, cases=("101",))
+    monkeypatch.setenv("GW_PROXY_UPSTREAM", UPSTREAM)
+    monkeypatch.setattr(ev, "call_model", lambda *a, **k: pytest.fail("called"))
+    before = sorted(str(p) for p in tmp_path.rglob("*"))
+    argv = ["run", "--role", "candidate", "--work-dir", str(env["work"]),
+            "--skill-dir", str(env["skill"]), "--repo-root", str(env["repo"]), "--dry-run"]  # fmt: skip
+    assert ev.main(argv) == 0
+    out = capsys.readouterr().out
+    assert "one new log per call" in out and "gateway upstream found" in out
+    assert "gateway.example.invalid" not in out and "call: role=candidate" in out
+    assert sorted(str(p) for p in tmp_path.rglob("*")) == before
+
+
+def test_the_isolated_probe_keeps_its_proxy_log_in_its_role_folder(
+    tmp_path, monkeypatch
+):
+    work, skill = probe_env(tmp_path)
+    proxies = FakeProxies(monkeypatch)
+    fake = FakeModel(proxies.holder, lambda argv: tier_lines("tier1a", "n9"))
+    row = ev.run_probe(
+        work, "gold", "claude-gw-tier1a", "n9", upstream=UPSTREAM, skill_dir=skill,
+        call=fake, out=lambda line: None, cwd=tmp_path,
+    )  # fmt: skip
+    assert (row["status"], row["isolated"], row["proxy_log"]) == (
+        "served",
+        True,
+        "probe-gold/proxy.log",
+    )
+    assert (work / "probe-gold/proxy.log").read_text().count("TIER") == 1
+    assert fake.calls[0]["env"]["ANTHROPIC_BASE_URL"].startswith("http://127.0.0.1:")
+
+
 def test_the_probe_command_needs_model_and_expect_and_expect_needs_probe(
     tmp_path, capsys
 ):
@@ -1023,14 +1364,17 @@ def test_run_help_lists_the_flags():
         "--model",
         "--case",
         "--dry-run",
+        "--shared-log",
         "--proxy-log",
+        "--upstream",
+        "--allow-cleartext-upstream",
         "--checkout-root",
         "--probe",
         "--expect",
     ):
         assert flag in out
-    assert "GW_PROXY_LOGFILE" in out
-    assert "UNVERIFIED until Task 6" in out
+    assert "GW_PROXY_LOGFILE" in out and "GW_PROXY_UPSTREAM" in out
+    assert "own proxy" in out and "probe-<role>" in out
 
 
 def test_extraction_refuses_an_unknown_commit_and_leaves_nothing(tmp_path):

Codegraph context
index_state: fresh
checked_at: 2026-12-22T19:11:06Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1616
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1616
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: stop_call_proxy is called by attributed_call (after the call returns, before the window is read) and by start_call_proxy when the proxy is not ready; redact_gateway is called only by stop_call_proxy. Nothing outside eval_allowed_files.py and its test file calls either. The proxy's own start line prints the gateway address; the two probe 2 stderr files were redacted by a one-off script run (not part of the product code). The model calls themselves were the coordinator's.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log.stderr b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log.stderr
index d61e995b4..5e2143c29 100644
--- a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log.stderr
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log.stderr
@@ -1,4 +1,4 @@
-[proxy] listening on http://127.0.0.1:46535  ->  <gateway>
+[proxy] listening on http://127.0.0.1:46535  ->  <gateway>
 [proxy] 2026-12-22T20:07:16 REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra
 [proxy] 2026-12-22T20:07:20 RESPONSE backend served model=gpt-6.1-terra
 [proxy] 2026-12-22T20:07:20 TIER tier2b: T2bModel01 -> gpt-6.1-terra; answered status=200 count=0
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/proxy.log.stderr b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/proxy.log.stderr
index 0eac6d4de..5ad7ea882 100644
--- a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/proxy.log.stderr
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-gold/proxy.log.stderr
@@ -1,4 +1,4 @@
-[proxy] listening on http://127.0.0.1:35305  ->  <gateway>
+[proxy] listening on http://127.0.0.1:35305  ->  <gateway>
 [proxy] 2026-12-22T20:07:41 RESPONSE backend served model=claude-opus-5-5
 [proxy] 2026-12-22T20:07:41 TIER tier1a: T1aModel01 -> claude-opus-5-5; answered status=200 count=0
 [proxy] 2026-12-22T20:07:47 RESPONSE backend served model=claude-opus-5-5
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
index e08bb0a6c..0bf67f80d 100644
--- a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
@@ -24,9 +24,9 @@ Foreign or background `RESPONSE` lines appeared in both probe windows: yes.
 ## Correction made before the freeze (tests in `tests/skills/test_allowed_files_eval.py`)
 
 1. Each call runs through its own proxy (`start_call_proxy`: the packaged `local-gateway-alias-proxy.py` on a free port, a new log file, an explicit gateway upstream, stopped after the call returns), and the client is pointed at it with `ANTHROPIC_BASE_URL` for that call only. Its log holds that call only. Logs go to `proxy-logs/<role>-<model>-<case>-<attempt>.log` (probe: `probe-<role>/proxy.log`).
-2. Attribution rule as corrected: `served` needs the request line (`REQUEST alias=<picker id>`, or for a tier id a `TIER <tier>: <slot> -> <native>; answered` line naming the expected native model), at least one `RESPONSE ... served model=` line and every `RESPONSE` line naming the expected native model, all in the call's own isolated log. Any other model in the isolated log is `substituted`: a gold row is accepted only when its isolated log shows no non-Opus answer, so a tier that fell back to another model is rejected and rerun as a new attempt. On the shared log (`--shared-log`, a fallback only) a foreign line makes the row `unknown`, never `served` and never `substituted`.
+2. Attribution rule as corrected: `served` needs the request line (`REQUEST alias=<picker id>`, or for a tier id a `TIER <tier>: <slot> -> <native>; answered` line naming the expected native model), at least one `RESPONSE ... served model=` line and every `RESPONSE` line naming the expected native model, all in the call's own isolated log. Any other model in the isolated log is `substituted`: a gold row is accepted only when its isolated log shows no non-Opus answer, so a tier that fell back to another model is rejected and rerun as a new attempt. On the shared log (`--shared-log`, for rehearsal only) a foreign line that names another model makes the row `unknown` and never `substituted`; the shared log still cannot prove attribution, because a foreign request line for the same picker id with foreign answers that name the expected model can make a row `served` (a test pins this limit), so it is never used for a frozen eval.
 3. Each probe role writes its own folder (`probe-candidate/`, `probe-gold/`) so the second never overwrites the first.
-4. The gateway is the one behind this session's own proxy (`CCSESSION_GATEWAY_URL`, or `--upstream`, or `GW_PROXY_UPSTREAM`); the session's own `ANTHROPIC_BASE_URL` is never used and no gateway address is ever printed. That gateway is a cleartext `http` address on another host, which the script refuses unless the person running it passes `--allow-cleartext-upstream` (the workspace's own proxy already forwards to it).
+4. The gateway is the one behind this session's own proxy (`CCSESSION_GATEWAY_URL`, or `--upstream`, or `GW_PROXY_UPSTREAM`); the session's own `ANTHROPIC_BASE_URL` is never used, and the script prints no gateway address. The proxy itself prints the address once in its start line, so `stop_call_proxy` replaces it by `<gateway>` in the call's `proxy.log` and `proxy.log.stderr` when the call ends (tested); the two probe 2 folders had that line, so the same redaction was applied to their `proxy.log.stderr` files by hand-run script after the review found it (nothing else in them changed). That gateway is a cleartext `http` address on another host, which the script refuses unless the person running it passes `--allow-cleartext-upstream` (the workspace's own proxy already forwards to it).
 
 ## Probe 2 (coordinator, 2026-12-22, one proxy and one log per call)
 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
index de70aa3ce..bdf1e0f5f 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
@@ -34,8 +34,12 @@ Usage:
         Make the model calls, one at a time. Each call runs through its own proxy on its
         own port with a new log file (``<work-dir>/proxy-logs/``), so the log holds that
         call only; the shared proxy log mixes the lines of every session of the
-        workspace (probe 1, 2026-12-22), so ``--shared-log`` is a fallback whose rows can
-        be ``unknown`` but never ``served`` or ``substituted`` by a foreign line.
+        workspace (probe 1, 2026-12-22), so ``--shared-log`` is for rehearsal only: it
+        cannot tell another session's lines from this call's. A foreign line that names
+        another model makes the row ``unknown``, but a foreign line that matches the
+        request and names the expected model can still make it ``served``. The gateway
+        address that the proxy prints at its start is removed from the proxy's log and
+        error file when the call ends.
         Each pair of ``models.json`` and ``cases.json`` without an accepted row gets
         one new attempt: the case's base commit is extracted with ``git archive`` into a
         temporary folder (``.claude`` left out) that is removed after the call; the
@@ -754,8 +758,11 @@ def attribute(
     (``start_call_proxy``): then any other served model is ``substituted``, and that is
     how a tier id that fell back to another model is caught (the gold must be Opus). A
     shared log (``--shared-log``) holds other sessions' lines (probe 1, 2026-12-22: 39
-    foreign answered lines in one window), so a foreign line proves nothing about this
-    call and the row is ``unknown``, never ``served`` and never ``substituted``.
+    foreign answered lines in one window), so a foreign line that names another model
+    proves nothing about this call and the row is ``unknown``, never ``substituted``. The
+    shared log cannot prove attribution: a foreign request line for the same picker id
+    and foreign answers that name the expected model still give ``served``, so a shared
+    log is for rehearsal and never for a frozen eval.
     """
     if window is None:
         return "unknown", "none", None
@@ -807,8 +814,9 @@ def resolve_upstream(
 ) -> str:
     """The gateway the per-call proxy forwards to: ``--upstream``, else ``GW_PROXY_UPSTREAM``,
     else ``CCSESSION_GATEWAY_URL`` (the gateway behind this session's own shim). The
-    session's own ``ANTHROPIC_BASE_URL`` is never used: it is that session's shim. The URL
-    is never printed.
+    session's own ``ANTHROPIC_BASE_URL`` is never used: it is that session's shim. This
+    script never prints the URL; the proxy prints it once at its start, and
+    ``stop_call_proxy`` removes it from the proxy's log and error file.
 
     A cleartext ``http`` address on another host is refused (credentials and prompts would
     cross the network unencrypted) unless ``allow_cleartext`` is set by the person who runs
@@ -867,6 +875,8 @@ def start_call_proxy(
         stderr=stderr,
     )
     process._eval_stderr = stderr  # type: ignore[attr-defined]
+    process._eval_upstream = upstream  # type: ignore[attr-defined]
+    process._eval_log = log  # type: ignore[attr-defined]
     deadline = time.monotonic() + ready_timeout
     while time.monotonic() < deadline:
         if process.poll() is not None:
@@ -880,8 +890,43 @@ def start_call_proxy(
     raise EvalRefusal("proxy-not-ready")
 
 
+GATEWAY_MASK = "<gateway>"
+
+
+def redact_gateway(path: Path, upstream: str) -> bool:
+    """Replace the gateway address in the file ``path`` by ``<gateway>``; return whether
+    anything changed. The address is the full URL, its ``host:port`` and its host. A
+    loopback address is left alone: it names no other machine."""
+    try:
+        parts = urlsplit(upstream)
+        host = parts.hostname
+    except ValueError:
+        return False
+    if not host or host == "localhost":
+        return False
+    try:
+        if ipaddress.ip_address(host).is_loopback:
+            return False
+    except ValueError:
+        pass
+    try:
+        text = path.read_text(encoding="utf-8", errors="replace")
+    except OSError:
+        return False
+    redacted = text
+    for secret in (upstream.rstrip("/"), parts.netloc, host):
+        redacted = redacted.replace(secret, GATEWAY_MASK)
+    if redacted == text:
+        return False
+    path.write_text(redacted, encoding="utf-8")
+    return True
+
+
 def stop_call_proxy(process: subprocess.Popen, grace: float = 10.0) -> None:
-    """Stop the proxy and return only after it exited, so no late line reaches the log."""
+    """Stop the proxy and return only after it exited, so no late line reaches the log.
+
+    The proxy prints the gateway address once at its start, so the call's log and error
+    file are redacted here, after the exit and before anything reads the log."""
     if process.poll() is None:
         process.terminate()
         try:
@@ -892,6 +937,11 @@ def stop_call_proxy(process: subprocess.Popen, grace: float = 10.0) -> None:
     stream = getattr(process, "_eval_stderr", None)
     if stream is not None:
         stream.close()
+    upstream = getattr(process, "_eval_upstream", None)
+    log = getattr(process, "_eval_log", None)
+    if upstream and log is not None:
+        for name in (log, Path(f"{log}.stderr")):
+            redact_gateway(name, upstream)
 
 
 def extract_checkout(commit: str, dest: Path, repo: Path) -> None:
@@ -1380,8 +1430,9 @@ def build_parser() -> argparse.ArgumentParser:
     run.add_argument(
         "--shared-log",
         action="store_true",
-        help="do not start a proxy per call: read the shared proxy log instead (other "
-        "sessions write to it, so a row can be unknown but never served by a foreign line)",
+        help="rehearsal only: do not start a proxy per call, read the shared proxy log "
+        "instead (other sessions write to it and cannot be told from this call, so a "
+        "row there proves nothing; never use it for a frozen eval)",
     )
     run.add_argument(
         "--proxy-log",
@@ -1399,7 +1450,8 @@ def build_parser() -> argparse.ArgumentParser:
     run.add_argument(
         "--upstream",
         help="the gateway the per-call proxy forwards to (default: GW_PROXY_UPSTREAM, "
-        "else CCSESSION_GATEWAY_URL; never printed)",
+        "else CCSESSION_GATEWAY_URL; this script never prints it, and the proxy's log "
+        "and error file of each call are redacted)",
     )
     run.add_argument(
         "--checkout-root",
diff --git a/tests/skills/test_allowed_files_eval.py b/tests/skills/test_allowed_files_eval.py
index 1163e120b..447aa66b3 100644
--- a/tests/skills/test_allowed_files_eval.py
+++ b/tests/skills/test_allowed_files_eval.py
@@ -11,6 +11,7 @@ import os
 import socket
 import subprocess
 import sys
+import time
 from pathlib import Path
 
 import pytest
@@ -795,7 +796,8 @@ FOREIGN = "2026-12-22T10:00:01 RESPONSE backend served model=other"
 
 def test_a_foreign_response_line_in_the_shared_log_makes_the_row_unknown(tmp_path):
     # Probe 1 (2026-12-22): the shared log holds other sessions' answered lines, so such
-    # a line proves nothing about this call: never served, and never substituted.
+    # a line that names another model proves nothing about this call: unknown, and never
+    # substituted (a matching foreign line cannot be told apart, see the test below).
     env = run_env(tmp_path, cases=("101",))
     lines = request_lines("m1", "n1") + [FOREIGN]
     rows, _ = go(env, fake=FakeModel(env["log"], lambda argv: lines))
@@ -1189,7 +1191,7 @@ def test_a_cleartext_gateway_on_another_host_needs_the_explicit_opt_in(
             "--skill-dir", str(env["skill"]), "--repo-root", str(env["repo"]), "--dry-run"]  # fmt: skip
     assert (
         ev.main(base) == 0
-    )  # a preview says what is missing and never prints the host
+    )  # a preview says what is missing and the script prints no host
     out = capsys.readouterr().out
     assert (
         "refused: a cleartext http gateway" in out
@@ -1205,6 +1207,68 @@ def test_a_cleartext_gateway_on_another_host_needs_the_explicit_opt_in(
     assert capsys.readouterr().out.strip() == "refused:upstream-cleartext"
 
 
+def test_a_foreign_line_that_matches_the_request_can_still_make_a_shared_row_served():
+    # The limit the text states: the shared log cannot prove attribution, so it is for
+    # rehearsal only. An isolated log holds one call, so the same window is not an issue.
+    own = "2026-12-22T10:00:00 REQUEST alias=m1 -> real=n1"
+    foreign = "2026-12-22T10:00:00 REQUEST alias=m1 -> real=n1"  # another session
+    answers = ["2026-12-22T10:00:01 RESPONSE backend served model=n1"] * 2
+    assert (
+        ev.attribute([own, foreign, *answers], "m1", "n1", isolated=False)[0]
+        == "served"
+    )
+    assert (
+        "for rehearsal only" in ev.__doc__
+        and "cannot tell another session" in ev.__doc__
+    )
+
+
+def test_redaction_removes_the_gateway_address_in_every_form_and_keeps_the_rest(
+    tmp_path,
+):
+    upstream = "http://gateway.example.invalid:4000/cli"
+    path = tmp_path / "proxy.log.stderr"
+    path.write_text(
+        "[proxy] listening on http://127.0.0.1:46535  ->  http://gateway.example.invalid:4000/cli\n"
+        "[proxy] retry gateway.example.invalid:4000 failed; host gateway.example.invalid\n"
+    )
+    assert ev.redact_gateway(path, upstream) is True
+    text = path.read_text()
+    assert "gateway.example.invalid" not in text and text.count(ev.GATEWAY_MASK) == 3
+    assert "listening on http://127.0.0.1:46535" in text
+    assert ev.redact_gateway(path, upstream) is False  # nothing left to change
+    for loopback in ("http://127.0.0.1:9/cli", "http://localhost:9/cli"):
+        keep = tmp_path / "keep.log"
+        keep.write_text(f"listening -> {loopback}\n")
+        assert ev.redact_gateway(keep, loopback) is False
+        assert keep.read_text() == f"listening -> {loopback}\n"
+    assert ev.redact_gateway(tmp_path / "absent.log", upstream) is False
+
+
+def test_the_real_proxy_start_line_is_redacted_when_the_call_ends(tmp_path):
+    log = tmp_path / "logs" / "two.log"
+    upstream = "http://gateway.example.invalid:4000/cli"
+    process, url = ev.start_call_proxy(log, upstream, SKILL)
+    port = url.rsplit(":", 1)[1]
+    try:
+        deadline = time.monotonic() + 5
+        stderr = Path(f"{log}.stderr")
+        while (
+            "gateway.example.invalid" not in stderr.read_text()
+            and time.monotonic() < deadline
+        ):
+            time.sleep(0.05)
+        assert (
+            "gateway.example.invalid" in stderr.read_text()
+        )  # the proxy does print it
+    finally:
+        ev.stop_call_proxy(process)
+    text = stderr.read_text()
+    assert "gateway.example.invalid" not in text and ev.GATEWAY_MASK in text
+    assert f"listening on http://127.0.0.1:{port}" in text
+    assert not log.exists() or "gateway.example.invalid" not in log.read_text()
+
+
 def test_the_real_proxy_starts_on_its_own_port_with_a_new_log_and_stops(tmp_path):
     log = tmp_path / "logs" / "one.log"
     process, url = ev.start_call_proxy(log, "http://127.0.0.1:9/cli", SKILL)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:811 anchor=.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate/proxy.log.stderr:1 chk=n,y,n,n family=gateway-address-printed fix=redact the gateway address from the proxy stderr and log when each call ends, redact the two existing files, and reword the claim first=A1 origin=new: the docstring, help text and probe-notes say the gateway address is never printed, but the proxy's own start line (written to proxy.log.stderr by start_call_proxy) holds it; both coordinator-run probe folders carry it.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:758 anchor=src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:775-781 chk=n,y,n,n family=shared-log-overclaim fix=reword lines 38, 758 and 1384 to say what the shared-log fallback can and cannot prove, and add a test for a foreign line that names the expected model first=A1 origin=new: the text says a foreign line in the shared log is never served; the code returns served when the window holds a foreign REQUEST line for the same picker id and only RESPONSE lines naming the expected model.
Saved-probe re-check hit locations (may be empty): grep -n -E 'never printed|never print|ever printed|192[.]168[.]' over the eval script, its test file, probe-notes.md and both proxy.log.stderr: remaining hits are src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:818, :1319 and :1453 (each says the script prints no address, and that the proxy files are redacted); no 192.168 hit.
grep -n -E 'never .{0,40}served|foreign line|no other session' over the same script, test file and probe-notes.md: hits at eval_allowed_files.py:38-39, :686, :761, :1418, tests/skills/test_allowed_files_eval.py:800, probe-notes.md:14 and :27.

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
