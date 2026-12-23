9172b864391433c12b40da426d23206085dbeccd
Review one task for spec compliance.

Task brief: ## Task 7: Build the frozen inputs (cases, models, prices, rule), format and lint the frozen files, and freeze them

Covers: REQ-1616006

Depends on: Task 2, Task 6

Create in `./artifacts/allowed-files-eval/` the four input files. `cases.json`: one entry for each of issues 1454, 1301, 1319, 1276, 1270, 1452 and 1436 of `IronbellyOrg/IronClaude` (a case whose issue cannot be read is dropped and named in the file; fewer than five cases left blocks the task). For each, read the issue once with `gh issue view <N> --repo IronbellyOrg/IronClaude --json number,title,body,createdAt` (read only), store the title, body, `createdAt` and the fetch time, and record the base commit as the output of `git rev-list -n 1 --first-parent --before=<createdAt> origin/integration` (the tree as it was when the issue was filed; the commit must exist locally, else fetch `origin` only). `models.json`: the gold entry with picker id `claude-gw-tier1a` and expected native id `claude-opus-5-5` (the tier whose first model is Opus; the `RESPONSE` line decides whether Opus answered), and exactly these eight candidates, each with its picker id and expected native id: `claude-gw-gpt-6.1-terra`, `claude-gw-gpt-6.1-sol`, `claude-gw-glm-5.4`, `claude-gw-qwen4-max`, `claude-gw-muse-wonder-1.0`, `claude-gw-gpt-6-luna`, `claude-gw-muse-ember-1.1` and `claude-gw-grok-4.7`. `prices.json`: the input, cached-input and output price per million tokens of the gold model and every candidate from section 2 of `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`, each with its source line and `subscription: true` for the Muse Wonder model. `rule.json`: `min_models` 6, `min_cases` 5, `min_recall` 0.80, `min_recall_copy_pin` 0.80 and `tie_cost_margin` 0.10 (starting values chosen here, before any scored call, and recorded in the file as such). Before the freeze, make the frozen files stable under the repository's own hooks: run `uv run ruff format` and `uv run ruff check` on the two scripts, add both script paths to the `ruff format` exclude list of `pyproject.toml` (the precedent for frozen scorers is at lines 180 to 189), end every JSON input with one newline, and, when `uv run pre-commit --version` prints a version, run `uv run pre-commit run --files` on `refs/allowed-files.md`, the two scripts and `pyproject.toml` twice and confirm the second run changes nothing (otherwise record in `probe-notes.md` that the hooks could not run). Then run `eval_allowed_files.py freeze --stage inputs --work-dir ./artifacts/allowed-files-eval`.

Acceptance criteria:
- `cases.json` holds at least five cases, each with number, title, body, `createdAt`, fetch time and a base commit that `git cat-file -e <commit>` accepts; `models.json` holds the gold entry and exactly eight `claude-gw-` candidates; `prices.json` has a priced entry or a subscription flag for every model in `models.json`.
- `uv run ruff check` and `uv run ruff format --check` pass on the two scripts, `eval_allowed_files.py verify --stage inputs --work-dir ./artifacts/allowed-files-eval` exits 0, and `manifest.json` lists the seven hashed inputs of the freeze rule.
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
Start sha: 9172b864391433c12b40da426d23206085dbeccd
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/models.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/models.json
new file mode 100644
index 000000000..8db9b241a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/models.json
@@ -0,0 +1,17 @@
+{
+  "gold": {
+    "picker_id": "claude-gw-tier1a",
+    "expected_native": "claude-opus-5-5",
+    "note": "Tier 1a, whose first model is Claude Opus 5.5; the isolated log of each call decides whether Opus answered"
+  },
+  "candidates": [
+    {"picker_id": "claude-gw-gpt-6.1-terra", "expected_native": "gpt-6.1-terra"},
+    {"picker_id": "claude-gw-gpt-6.1-sol", "expected_native": "gpt-6.1-sol"},
+    {"picker_id": "claude-gw-glm-5.4", "expected_native": "glm-5.4"},
+    {"picker_id": "claude-gw-qwen4-max", "expected_native": "qwen4-max"},
+    {"picker_id": "claude-gw-muse-wonder-1.0", "expected_native": "muse-wonder-1.0"},
+    {"picker_id": "claude-gw-gpt-6-luna", "expected_native": "gpt-6-luna"},
+    {"picker_id": "claude-gw-muse-ember-1.1", "expected_native": "muse-ember-1.1"},
+    {"picker_id": "claude-gw-grok-4.7", "expected_native": "grok-4.7-build"}
+  ]
+}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/prices.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/prices.json
new file mode 100644
index 000000000..d2f49bb20
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/prices.json
@@ -0,0 +1,38 @@
+{
+  "claude-gw-tier1a": {
+    "input": 4.0, "cached_input": 0.2, "output": 20.0, "subscription": false,
+    "source": "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:167 (Claude Opus 5.5, section 2a, USD per million tokens)"
+  },
+  "claude-gw-gpt-6.1-terra": {
+    "input": 1.0, "cached_input": 0.05, "output": 5.0, "subscription": false,
+    "source": "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:172 (GPT-6.1 Terra)"
+  },
+  "claude-gw-gpt-6.1-sol": {
+    "input": 2.0, "cached_input": 0.1, "output": 10.0, "subscription": false,
+    "source": "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:170 (GPT-6.1 Sol)"
+  },
+  "claude-gw-glm-5.4": {
+    "input": 1.4, "cached_input": 0.26, "output": 4.4, "subscription": false,
+    "source": "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:179 (GLM 5.4)"
+  },
+  "claude-gw-qwen4-max": {
+    "input": 1.5, "cached_input": 0.075, "output": 4.5, "subscription": false,
+    "source": "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:178 (Qwen 4 Max)"
+  },
+  "claude-gw-muse-wonder-1.0": {
+    "input": 4.0, "cached_input": 0.2, "output": 20.0, "subscription": true,
+    "source": "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:177 (Muse Wonder, list prices) and :142-143 (covered by the Muse Code subscription, so its per-token price does not count against it)"
+  },
+  "claude-gw-gpt-6-luna": {
+    "input": 0.1, "cached_input": 0.01, "output": 0.5, "subscription": false,
+    "source": "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:190 (GPT-6 Luna)"
+  },
+  "claude-gw-muse-ember-1.1": {
+    "input": 0.07, "cached_input": 0.002, "output": 0.35, "subscription": false,
+    "source": "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:180 (Muse Ember 1.1)"
+  },
+  "claude-gw-grok-4.7": {
+    "input": 2.0, "cached_input": 0.5, "output": 6.0, "subscription": false,
+    "source": "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:184 (Grok 4.7)"
+  }
+}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-gpt-6-luna/row.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-gpt-6-luna/row.json
new file mode 100644
index 000000000..a9f4066b7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-gpt-6-luna/row.json
@@ -0,0 +1,23 @@
+{
+  "case": "probe",
+  "model": "claude-gw-gpt-6-luna",
+  "role": "candidate",
+  "attempt": 1,
+  "expected_native": "gpt-6-luna",
+  "served_native": "gpt-6-luna",
+  "proof": "gateway",
+  "status": "served",
+  "check": "ok",
+  "seconds": 21.92,
+  "tokens_in": 41092,
+  "tokens_cached": 74278,
+  "tokens_out": 716,
+  "client_cost": 0.260499,
+  "client_ms": 18383,
+  "isolated": true,
+  "proxy_log": "probe-candidate-gpt-6-luna/proxy.log",
+  "reply": "probe-candidate-gpt-6-luna/reply.md",
+  "request_lines": 3,
+  "tier_lines": 3,
+  "response_lines": 3
+}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-grok-4.7/row.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-grok-4.7/row.json
new file mode 100644
index 000000000..f43839549
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-grok-4.7/row.json
@@ -0,0 +1,23 @@
+{
+  "case": "probe",
+  "model": "claude-gw-grok-4.7",
+  "role": "candidate",
+  "attempt": 1,
+  "expected_native": "grok-4.7",
+  "served_native": "grok-4.7-build",
+  "proof": "gateway",
+  "status": "substituted",
+  "check": "ok",
+  "seconds": 118.437,
+  "tokens_in": 72190,
+  "tokens_cached": 757632,
+  "tokens_out": 12245,
+  "client_cost": 1.0458910000000001,
+  "client_ms": 115077,
+  "isolated": true,
+  "proxy_log": "probe-candidate-grok-4.7/proxy.log",
+  "reply": "probe-candidate-grok-4.7/reply.md",
+  "request_lines": 16,
+  "tier_lines": 16,
+  "response_lines": 16
+}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-muse-ember-1.1/row.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-muse-ember-1.1/row.json
new file mode 100644
index 000000000..77ca9b2ff
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-muse-ember-1.1/row.json
@@ -0,0 +1,23 @@
+{
+  "case": "probe",
+  "model": "claude-gw-muse-ember-1.1",
+  "role": "candidate",
+  "attempt": 1,
+  "expected_native": "muse-ember-1.1",
+  "served_native": "muse-ember-1.1",
+  "proof": "gateway",
+  "status": "served",
+  "check": "ok",
+  "seconds": 21.793,
+  "tokens_in": 51815,
+  "tokens_cached": 176208,
+  "tokens_out": 2570,
+  "client_cost": 0.411429,
+  "client_ms": 18006,
+  "isolated": true,
+  "proxy_log": "probe-candidate-muse-ember-1.1/proxy.log",
+  "reply": "probe-candidate-muse-ember-1.1/reply.md",
+  "request_lines": 5,
+  "tier_lines": 5,
+  "response_lines": 5
+}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-muse-wonder-1.0/row.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-muse-wonder-1.0/row.json
new file mode 100644
index 000000000..ad5277b40
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-muse-wonder-1.0/row.json
@@ -0,0 +1,23 @@
+{
+  "case": "probe",
+  "model": "claude-gw-muse-wonder-1.0",
+  "role": "candidate",
+  "attempt": 1,
+  "expected_native": "muse-wonder-1.0",
+  "served_native": "muse-wonder-1.0",
+  "proof": "gateway",
+  "status": "served",
+  "check": "ok",
+  "seconds": 36.297,
+  "tokens_in": 183809,
+  "tokens_cached": 359608,
+  "tokens_out": 3191,
+  "client_cost": 1.178624,
+  "client_ms": 32975,
+  "isolated": true,
+  "proxy_log": "probe-candidate-muse-wonder-1.0/proxy.log",
+  "reply": "probe-candidate-muse-wonder-1.0/reply.md",
+  "request_lines": 8,
+  "tier_lines": 8,
+  "response_lines": 8
+}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-qwen4-max/row.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-qwen4-max/row.json
new file mode 100644
index 000000000..4506ed256
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-candidate-qwen4-max/row.json
@@ -0,0 +1,23 @@
+{
+  "case": "probe",
+  "model": "claude-gw-qwen4-max",
+  "role": "candidate",
+  "attempt": 1,
+  "expected_native": "qwen4-max",
+  "served_native": "qwen4-max",
+  "proof": "gateway",
+  "status": "served",
+  "check": "ok",
+  "seconds": 79.849,
+  "tokens_in": 52333,
+  "tokens_cached": 273664,
+  "tokens_out": 4107,
+  "client_cost": 0.501172,
+  "client_ms": 76191,
+  "isolated": true,
+  "proxy_log": "probe-candidate-qwen4-max/proxy.log",
+  "reply": "probe-candidate-qwen4-max/reply.md",
+  "request_lines": 7,
+  "tier_lines": 0,
+  "response_lines": 7
+}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
index 0bf67f80d..692359f4e 100644
--- a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
@@ -43,6 +43,26 @@ The coordinator ran both corrected commands once, with `--allow-cleartext-upstre
 - Both probe replies parse (`check` ok) and name the same files for the rename of `SCOPE_NOTE`; the gold reply gives search hits with line numbers, the candidate a shorter reason. Nothing is scored here.
 - No further adapter correction is needed: the fields, the flag and the route are settled as listed above.
 
+## Probe 3: the served model names of five candidates (Task 7, before the freeze)
+
+The coordinator ran five more isolated probes (`--probe-tag <model>`, folders `probe-candidate-<model>/`) on the owner's word "1616 - yes" (2026-12-23 chat) to learn the name that the proxy log gives for each candidate. All exit 0, no gateway address in any file (checked).
+
+| Candidate | Row status | Served native model | Answered lines | Tool turns | Seconds |
+|---|---|---|---|---|---|
+| claude-gw-qwen4-max | served | qwen4-max | 7 | 15 | 79.8 |
+| claude-gw-muse-wonder-1.0 | served | muse-wonder-1.0 | 8 | 25 | 36.3 |
+| claude-gw-gpt-6-luna | served | gpt-6-luna | 3 | 5 | 21.9 |
+| claude-gw-muse-ember-1.1 | served | muse-ember-1.1 | 5 | 17 | 21.8 |
+| claude-gw-grok-4.7 | substituted | grok-4.7-build | 16 | 54 | 118.4 |
+
+`grok-4.7` is served under the name `grok-4.7-build`, so `models.json` names `grok-4.7-build` as its expected native id (the guessed name `grok-4.7` would have made all seven rows INVALID). The other four names matched. `claude-gw-gpt-6.1-sol` and `claude-gw-glm-5.4` were not probed: both native names (`gpt-6.1-sol`, `glm-5.4`) appear as served models in the shared proxy log; a mismatch would show as INVALID rows in Task 9.
+
+Cost by the frozen price table for these probe calls (tokens from `row.json`): qwen4-max 0.12 USD, muse-wonder-1.0 0.00 (subscription), gpt-6-luna 0.005, muse-ember-1.1 0.005, grok-4.7 0.60, terra 0.05, gold (Opus) 0.53. The client's own cost estimate (`total_cost_usd`) is much higher (0.26 to 1.38 USD per probe) and is not used for the comparison.
+
+## Hooks could not run (Task 7)
+
+`uv run pre-commit --version` fails in this checkout ("Failed to spawn: `pre-commit`: No such file or directory"), so the double run of the repository hooks on `refs/allowed-files.md`, the two scripts and `pyproject.toml` was not done. What was done instead, by hand: the pinned ruff of the `ruff-format` hook (`scripts/ruff.sh format --check --force-exclude`, ruff 0.17.7 from `.ruff-version`) reports the finder reference, both scripts and the three test files already formatted; `uv run ruff check src tests/skills` passes; the four JSON inputs parse, end with exactly one newline and have no trailing whitespace; the `detect-secrets` hook excludes `.dev/` by its baseline filter; `markdownlint` and the other hooks were not run.
+
 ## Known limit
 
 The eval runs each model as a headless main session (a `claude -p` call with the tools Read, Grep and Glob), while in production the finder runs as an agent-file subagent with a different system prompt and hooks, so cost, time and accuracy may differ in production.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/rule.json b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/rule.json
new file mode 100644
index 000000000..ef5e57453
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/rule.json
@@ -0,0 +1,8 @@
+{
+  "min_models": 6,
+  "min_cases": 5,
+  "min_recall": 0.8,
+  "min_recall_copy_pin": 0.8,
+  "tie_cost_margin": 0.1,
+  "note": "Starting values chosen on 2026-12-22 before any scored call (Task 7 of the plan). min_models: models with every case valid that report needs; min_cases: cases a run and a model need; min_recall and min_recall_copy_pin: recall floors over all gold files and over copy plus byte-copy-pin files; tie_cost_margin: two total costs tie when they differ by at most this share of the larger one, and two costs of 0.0 always tie."
+}
diff --git a/pyproject.toml b/pyproject.toml
index 03468f1d2..9d3bfd44e 100644
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -186,6 +186,9 @@ exclude = [
     "src/superclaude/cli/review/decide/eval/judge.py",
     "src/superclaude/cli/review/decide/eval/leak.py",
     "src/superclaude/cli/review/decide/eval/stats.py",
+    # the allowed-files eval of issue 1616 hashes these two scripts at its freeze
+    "src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py",
+    "src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py",
 ]
 
 [tool.ruff.lint]
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
index bdf1e0f5f..866163873 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
@@ -30,7 +30,8 @@ Usage:
         ``refused:no-model-eligible:<why>``.
     eval_allowed_files.py run --role gold|candidate --work-dir <dir> [--model <picker id>]
             [--case <n>] [--dry-run] [--upstream <url>] [--checkout-root <dir>]
-            [--shared-log [--proxy-log <path>]] [--probe --expect <native id>]
+            [--shared-log [--proxy-log <path>]] [--probe --expect <native id>
+            [--probe-tag <tag>]]
         Make the model calls, one at a time. Each call runs through its own proxy on its
         own port with a new log file (``<work-dir>/proxy-logs/``), so the log holds that
         call only; the shared proxy log mixes the lines of every session of the
@@ -1248,6 +1249,19 @@ def run_pair(
     return row
 
 
+_PROBE_TAG = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
+
+
+def probe_folder(role: str, tag: str | None = None) -> str:
+    """The folder name of a probe: ``probe-<role>``, or ``probe-<role>-<tag>`` so that
+    several probes of one role (one per candidate model) never overwrite each other."""
+    if tag is None:
+        return f"probe-{role}"
+    if not _PROBE_TAG.fullmatch(tag):
+        raise EvalRefusal("bad-probe-tag")
+    return f"probe-{role}-{tag}"
+
+
 def run_probe(
     work_dir: Path,
     role: str,
@@ -1258,6 +1272,7 @@ def run_probe(
     shared_log: bool = False,
     upstream: str | None = None,
     allow_cleartext: bool = False,
+    tag: str | None = None,
     skill_dir: Path = SKILL_DIR,
     timeout: float = 1800,
     call=None,
@@ -1266,18 +1281,20 @@ def run_probe(
 ) -> dict:
     """One call against a built-in issue in the current checkout.
 
-    Writes only under ``<work-dir>/probe-<role>/`` (one folder per role, so the second
-    probe never overwrites the first), through its own proxy unless ``shared_log``."""
+    Writes only under ``<work-dir>/probe-<role>[-<tag>]/`` (one folder per role and tag,
+    so a second probe never overwrites the first), through its own proxy unless
+    ``shared_log``."""
     call = call or call_model
     log = (proxy_log or default_proxy_log()) if shared_log else None
     checkout = cwd or Path.cwd()
-    probe_dir = work_dir / f"probe-{role}"
+    folder = probe_folder(role, tag)
+    probe_dir = work_dir / folder
     iso = (
         None
         if shared_log
         else {
             "log": probe_dir / "proxy.log",
-            "name": f"probe-{role}/proxy.log",
+            "name": f"{folder}/proxy.log",
             "upstream": resolve_upstream(upstream, None, allow_cleartext),
             "skill_dir": skill_dir,
         }
@@ -1294,7 +1311,7 @@ def run_probe(
         attempt=1,
         done=done,
         checkout=checkout,
-        reply_path=f"probe-{role}/reply.md",
+        reply_path=f"{folder}/reply.md",
     )
     (probe_dir / "reply.md").write_text(reply or "", encoding="utf-8")
     (probe_dir / "raw.json").write_text(done["stdout"], encoding="utf-8")
@@ -1337,6 +1354,8 @@ def describe_proxy(
 def cmd_run(args: argparse.Namespace) -> int:
     if args.proxy_log and not args.shared_log:
         raise EvalRefusal("proxy-log-needs-shared-log")
+    if args.probe_tag and not args.probe:
+        raise EvalRefusal("probe-tag-needs-probe")
     shared = (args.proxy_log or default_proxy_log()) if args.shared_log else None
     if args.probe:
         if not args.model or not args.expect:
@@ -1347,7 +1366,8 @@ def cmd_run(args: argparse.Namespace) -> int:
             shown = model_argv(f"<prompt {len(prompt)} characters>", args.model)
             print(
                 describe_proxy(
-                    f"{args.work_dir / f'probe-{args.role}' / 'proxy.log'} (a new file)",
+                    f"{args.work_dir / probe_folder(args.role, args.probe_tag) / 'proxy.log'}"
+                    " (a new file)",
                     shared,
                     args.upstream,
                     args.allow_cleartext_upstream,
@@ -1364,6 +1384,7 @@ def cmd_run(args: argparse.Namespace) -> int:
             shared_log=args.shared_log,
             upstream=args.upstream,
             allow_cleartext=args.allow_cleartext_upstream,
+            tag=args.probe_tag,
             skill_dir=args.skill_dir,
             timeout=args.timeout,
         )
@@ -1465,6 +1486,11 @@ def build_parser() -> argparse.ArgumentParser:
         "probe-<role>/ (one folder per role)",
     )
     run.add_argument("--expect", help="with --probe: the native model id to expect")
+    run.add_argument(
+        "--probe-tag",
+        help="with --probe: write to probe-<role>-<tag>/ so that several probes of one "
+        "role keep their own folders",
+    )
     run.add_argument("--timeout", type=float, default=1800, help="seconds per call")
     run.add_argument(
         "--repo-root", type=Path, default=Path("."), help=argparse.SUPPRESS
diff --git a/tests/skills/test_allowed_files_eval.py b/tests/skills/test_allowed_files_eval.py
index 447aa66b3..2aefdbcad 100644
--- a/tests/skills/test_allowed_files_eval.py
+++ b/tests/skills/test_allowed_files_eval.py
@@ -1024,6 +1024,40 @@ def test_the_probe_runs_with_expect_and_writes_only_under_its_role_folder(tmp_pa
     assert fake.calls[0]["cwd"] == tmp_path and "the ref" in fake.calls[0]["argv"][2]
 
 
+def test_a_probe_tag_gives_each_candidate_probe_its_own_folder(tmp_path):
+    work, skill = probe_env(tmp_path)
+    log = tmp_path / "proxy.log"
+    log.write_text("")
+    for picker, native in (("claude-gw-a", "na"), ("claude-gw-b", "nb")):
+        fake = FakeModel(log, lambda argv, n=native: request_lines(picker, n))
+        row = ev.run_probe(
+            work, "candidate", picker, native, proxy_log=log, shared_log=True,
+            tag=native, skill_dir=skill, call=fake, out=lambda line: None, cwd=tmp_path,
+        )  # fmt: skip
+        assert row["reply"] == f"probe-candidate-{native}/reply.md"
+    assert sorted(p.name for p in work.iterdir()) == [
+        "probe-candidate-na",
+        "probe-candidate-nb",
+    ]
+    assert ev.probe_folder("gold") == "probe-gold"
+    for bad in ("../x", "a/b", "", "-x", "a b"):
+        with pytest.raises(ev.EvalRefusal, match="bad-probe-tag"):
+            ev.probe_folder("candidate", bad)
+
+
+def test_the_probe_tag_needs_probe_and_the_dry_run_names_the_tagged_folder(
+    tmp_path, capsys
+):
+    base = ["run", "--role", "candidate", "--work-dir", str(tmp_path / "w")]
+    assert ev.main([*base, "--probe-tag", "x"]) == 1
+    assert capsys.readouterr().out.strip() == "refused:probe-tag-needs-probe"
+    argv = [*base, "--probe", "--model", "m9", "--expect", "n9", "--probe-tag", "n9",
+            "--skill-dir", str(SKILL), "--shared-log", "--proxy-log", str(tmp_path / "p.log"),
+            "--dry-run"]  # fmt: skip
+    assert ev.main(argv) == 0
+    assert not (tmp_path / "w").exists()
+
+
 def test_each_probe_role_keeps_its_own_folder(tmp_path):
     work, skill = probe_env(tmp_path)
     log = tmp_path / "proxy.log"
@@ -1371,6 +1405,7 @@ def test_run_help_lists_the_flags():
         "--checkout-root",
         "--probe",
         "--expect",
+        "--probe-tag",
     ):
         assert flag in out
     assert "GW_PROXY_LOGFILE" in out and "GW_PROXY_UPSTREAM" in out

Codegraph context
index_state: fresh
checked_at: 2026-12-22T19:11:06Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1616
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1616
call codegraph only when index_state: fresh, never to widen scope
Only probe-notes.md changed since the previous review (one new section); the freeze has not been run yet and runs after this review. The same pre-freeze context as in the previous review applies: cases.json is checked with the commands of the task, the manifest cannot exist yet.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
index 41b29e776..692359f4e 100644
--- a/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
+++ b/.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
@@ -59,6 +59,10 @@ The coordinator ran five more isolated probes (`--probe-tag <model>`, folders `p
 
 Cost by the frozen price table for these probe calls (tokens from `row.json`): qwen4-max 0.12 USD, muse-wonder-1.0 0.00 (subscription), gpt-6-luna 0.005, muse-ember-1.1 0.005, grok-4.7 0.60, terra 0.05, gold (Opus) 0.53. The client's own cost estimate (`total_cost_usd`) is much higher (0.26 to 1.38 USD per probe) and is not used for the comparison.
 
+## Hooks could not run (Task 7)
+
+`uv run pre-commit --version` fails in this checkout ("Failed to spawn: `pre-commit`: No such file or directory"), so the double run of the repository hooks on `refs/allowed-files.md`, the two scripts and `pyproject.toml` was not done. What was done instead, by hand: the pinned ruff of the `ruff-format` hook (`scripts/ruff.sh format --check --force-exclude`, ruff 0.17.7 from `.ruff-version`) reports the finder reference, both scripts and the three test files already formatted; `uv run ruff check src tests/skills` passes; the four JSON inputs parse, end with exactly one newline and have no trailing whitespace; the `detect-secrets` hook excludes `.dev/` by its baseline filter; `markdownlint` and the other hooks were not run.
+
 ## Known limit
 
 The eval runs each model as a headless main session (a `claude -p` call with the tools Read, Grep and Glob), while in production the finder runs as an agent-file subagent with a different system prompt and hooks, so cost, time and accuracy may differ in production.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md:64 anchor="otherwise record in `probe-notes.md` that the hooks could not run" chk=n,n,n,y family=precommit-note fix=add the note to probe-notes.md before the freeze first=A1 origin=new: pre-commit cannot be run here, and the plan requires that fact to be recorded in probe-notes.md; the artifact held no such note.
Saved-probe re-check hit locations (may be empty): grep -n -i -E 'pre-commit|hooks could not run' .dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md: now hits the section "Hooks could not run (Task 7)".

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
