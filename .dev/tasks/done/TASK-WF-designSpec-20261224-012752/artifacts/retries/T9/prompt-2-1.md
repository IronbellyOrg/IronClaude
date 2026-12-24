a6c29cd4e22440caf15908e150fcfd09e5842e51
Review one task for spec compliance.

Task brief: ## Task 9: Document the two names

Depends on: Task 6
Depends on: Task 7
Depends on: Task 8

In `docs/reference/model-aliases.md`, add a section for the two stand-in forms from `./source.md` sections 3 to 8, and correct the sentence that says log lines have no guaranteed pairing, for stand-in requests only.

Covers: REQ-1716002, REQ-1716003

Acceptance criteria:
- T9.AC1: The page says how an agent's name, its log lines and the tests cope when the model behind a name changes, including a new version of the same family, another family in a slot and a model that moves to another slot.
- T9.AC2: It says when to use a tier name, a family name, a bare slot or an exact name; that the number in a bare slot is the slot number, that Tier 4 lists 01, 04, 02, 03, and what "second best" therefore needs; and that `--model`, skills and commands do not take stand-ins.
- T9.AC3: It states every refusal, what happens for an empty slot and for a failing model, the GLM rule for bare slots, the `asked=`, `agent=` and `served=` fields, and the limits: `served=` is what the server reports, status 200 does not prove a complete reply, the window set at launch can be wrong after a slot changes during a session, a real model whose name starts like a stand-in is refused while the server's model list cannot be fetched, and the names work only through the local proxy.
- T9.AC4: The page shows both forms with an example each, and its sentence on log lines without guaranteed pairing now says that the answered line of a stand-in request holds the name asked for and the model that answered; it stays as before for other requests.
- T9.AC5: The three export lines that `test_mapping_document_states_the_exports_and_tiers_exist` reads are unchanged, and `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_implement_launch_alias.py` passes.
- T9.AC6: With all tasks in place, `uv run pytest`, `make lint` and `make verify-sync` pass, or each failure is shown to happen without this change too.
Global constraints: ## Constraints

- The build runs in this checkout at once. No file below is edited until Task 2's evidence file says `gate: met`. Issue 1402 takes integration before its new lock and not again until its study has ended. The change may merge, but it is not installed on this machine (`superclaude install`) before the last stage of that study, because the study runs the real command through the installed proxy.
- Only these five files change: `src/superclaude/skills/ccsession-tag/models.py`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md`. A need for any other file stops the task and is reported.
- Issue 1717 edits two of the same files (`tests/unit/test_ccsession_tiers.py`, `docs/reference/model-aliases.md`), so whichever merges second is checked again. Issue 1402 also edits `tests/skills/test_model_alias_policy.py`.
- Not built here: the agent file and code of issue 1402, the launcher README, any Coder repository change, renumbering Tier 4, stand-in names in skills, commands, review panels or `ccsession --model`, and a "latest" list.
- Requests that use an exact model name or a tier name keep their routing, errors and log lines unchanged.
- Tests use the stand-in model server and made-up slot values. No test calls a real model. No test uses GLM 5.4.
- Edit under `src/`, then run `make sync-dev`. Never stage a path under `.claude/`.
- The choices in `./source.md` section 10 are not the owner's decisions; do not describe them as such in code, docs or notes.
Start sha: a6c29cd4e22440caf15908e150fcfd09e5842e51
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t9-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t9-test.log
new file mode 100644
index 000000000..811ab2b16
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t9-test.log
@@ -0,0 +1,55 @@
+== 1. uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_implement_launch_alias.py
+241 passed, 1 warning in 9.74s
+== 2. make lint
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+scripts/ruff.sh check .
+All checks passed!
+exit=0
+== 3. make sync-dev, make verify-sync
+sync-dev exit=0
+verify-sync exit=0
+✅ All components in sync.
+== 4. uv run pytest (whole suite, before the two-line test fix in section 6)
+FAILED tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[ordinary]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[show-all]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[member-models]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[restricted]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[compact-override]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[individual]
+FAILED tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids
+FAILED tests/unit/test_ccsession_tiers.py::test_show_all_window_map_names_the_ids_the_picker_shows
+FAILED tests/unit/test_ccsession_tiers.py::test_stand_in_request_follows_one_settings_reading
+FAILED tests/unit/test_ccsession_tiers.py::test_stand_in_served_is_unknown_when_streaming_fails
+11 failed, 50391 passed, 93 skipped, 10 xfailed, 24 warnings in 4596.28s (1:16:36)
+== 5. Cause: .dev/issues/1104/research/run.py:82-89 loads a temporary copy of models.py into sys.modules["models"] during tests/skills/test_issue_research_runner.py and leaves it there; later in-process loads of the proxy use that copy. Same tests in the same order on a copy of the tree with the five changed files at their HEAD versions:
+FAILED tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[ordinary]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[show-all]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[member-models]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[restricted]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[compact-override]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[individual]
+FAILED tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids
+FAILED tests/unit/test_ccsession_tiers.py::test_show_all_window_map_names_the_ids_the_picker_shows
+9 failed, 10 passed, 914 deselected, 1 warning in 80.35s (0:01:20)
+== 6. Two of the 11 were new stand-in tests; each now puts the real models module back with monkeypatch. Same order, this change:
+FAILED tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[ordinary]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[show-all]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[member-models]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[restricted]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[compact-override]
+FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[individual]
+FAILED tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids
+FAILED tests/unit/test_ccsession_tiers.py::test_show_all_window_map_names_the_ids_the_picker_shows
+9 failed, 12 passed, 990 deselected, 1 warning in 76.13s (0:01:16)
+The 9 FAILED lines of sections 5 and 6 are identical.
+== 7. uv run pytest tests/unit/test_ccsession_tiers.py (after the fix)
+318 passed, 1 warning in 292.27s (0:04:52)
+The whole suite was not run again after the two-line fix.
+== 8. After the last wording edits to the page: section 1 again
+241 passed, 1 warning in 3.75s
+== 9. After the fix of review finding F1.1: section 1 again
+241 passed, 1 warning in 3.21s
diff --git a/docs/reference/model-aliases.md b/docs/reference/model-aliases.md
index ff4b432d6..e41589366 100644
--- a/docs/reference/model-aliases.md
+++ b/docs/reference/model-aliases.md
@@ -31,7 +31,7 @@ Named picker IDs select a model to try first, not a guaranteed backend. In [mode
 The [model-policy test](../../tests/skills/test_model_alias_policy.py) enforces these boundaries:
 
 - Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A skill or command with no model field is still skipped. Every agent file except `README.md` states one explicit `model:` value: `inherit` for the 32 agents that had no line before issue #916, enforced by `test_every_agent_has_an_explicit_model_outcome`. The 12 agents that said `model: sonnet` now say `claude-gw-tier1b`, the tier the `sonnet` alias resolves to in a tier workspace; issue #932 (role tier limits must not apply to models named in agent files) is done in PR #983. Each plugin agent copy under `plugins/superclaude/agents/` carries the same `model:` value as its source, enforced by `test_plugin_agent_copies_carry_their_sources_model_line`. Outside a tier workspace `sonnet` follows Claude Code's own default while `claude-gw-tier1b` names a gateway tier; how those 12 agents run there is UNVERIFIED.
-- Ordinary agent frontmatter may also use a known tier picker ID or the picker ID of **any gateway model, whether or not it is in a tier** (owner decision of 2026-11-30, below), optionally ending in one `[1m]`. A picker ID is `claude-gw-` plus a lowercase slug of letters, digits, `.` and `-` (the spelling `gateway_alias` produces). Unknown tier-shaped names (`claude-gw-tier99`, `claude-gw-tier5a`), image-generation entries, malformed names, a doubled suffix and raw native IDs fail. Exact worker and owner pins below take precedence and do not gain this allowance.
+- Ordinary agent frontmatter may also use a known tier picker ID or the picker ID of **any gateway model, whether or not it is in a tier** (owner decision of 2026-11-30, below), optionally ending in one `[1m]`. A picker ID is `claude-gw-` plus a lowercase slug of letters, digits, `.` and `-` (the spelling `gateway_alias` produces). Unknown tier-shaped names (`claude-gw-tier99`, `claude-gw-tier5a`), image-generation entries, malformed names, a doubled suffix and raw native IDs fail. Exact worker and owner pins below take precedence and do not gain this allowance. Ordinary agent files may also use the two forms in "Stand-in names for agent files" below.
 - Known tier names come from packaged [ccsession-models.json](../../src/superclaude/skills/ccsession-tag/ccsession-models.json). The repository cannot list every model the gateway serves, so for a model name the test checks the spelling, not existence: `claude-gw-made-up-1.0` passes the test and is simply not served. The tier models of the packaged review data (through `assign_aliases`) are the curated set the tests use for examples. Review seats and display metadata add nothing. This static allowance establishes neither workspace access nor gateway availability.
 - **A model outside every tier has no tier fallback chain.** `named_fallback` returns nothing for it, so the proxy forwards the request as sent: if the gateway does not serve that model to the user, the request fails with the gateway's own error and no other model answers. A tier ID or a tier model keeps its fallback chain (see "Named requests, failover and evaluation attribution").
 - `MODEL_ID_LOCATIONS` permits tier and named gateway text in `src/superclaude/agents/` and `src/superclaude/cli/review/data/`. Its `src/superclaude/cli/eval/slots/` entry is an **UNVERIFIED conditional reserve**, only if slot data later ships there; the folder need not exist. No shipped eval framework is inferred from that reserve.
@@ -189,7 +189,85 @@ A named request outside every allowed tier has no tier fallback chain and reache
 
 For every evaluation attempt, retain requested picker ID, resolved native request, observed served ID and its evidence source, effort/context, and outcome separately. Stop new scoring and mark the attempt **INVALID** when unserved, substituted or served identity is unknown. A successful text reply or model self-identification does not prove which backend answered.
 
-The proxy logs `REQUEST alias=... -> real=...` on alias resolution. It separately emits `RESPONSE backend served model=...` only when a model field appears in its bounded initial response sample. There is no shared request identifier or guaranteed pairing: do not match concurrent lines by proximity. Missing metadata, a field outside the sample or absent attribution remains unknown. Frontend resolved-model telemetry is not independent backend proof. Never expose credentials or unrelated request bodies while collecting evidence.
+The proxy logs `REQUEST alias=... -> real=...` on alias resolution. It separately emits `RESPONSE backend served model=...` only when a model field appears in its bounded initial response sample. There is no shared request identifier or guaranteed pairing between these two lines: do not match concurrent lines by proximity. A request made with a stand-in name (see the next section) differs in one way: its answered `TIER` line holds both the name asked for and the model that answered, as the server reports it (`served=`). Missing metadata, a field outside the sample or absent attribution remains unknown. Frontend resolved-model telemetry is not independent backend proof. Never expose credentials or unrelated request bodies while collecting evidence.
+
+## Stand-in names for agent files
+
+An agent file can name its model by a stand-in instead of a fixed ID (issue 1716). The local proxy works out the real model on each request, so a changed slot value applies to the next request without a restart. A slot is one numbered entry in a tier's list, such as `T3Model02`. Either form may end in `[1m]`.
+
+| Form | Example line in an agent file | What answers |
+|---|---|---|
+| Family name, `claude-gw-current-<family>` | `model: claude-gw-current-claude-haiku` | The newest version of that family that a slot holds |
+| Bare slot, `claude-gw-t<tier>model<NN>` | `model: claude-gw-t3model02` | The model slot `T3Model02` holds, except GLM (below) |
+
+### Which kind of name to use
+
+- **Tier name** (`claude-gw-tier2`): you want that tier's list in its order.
+- **Family name:** you want one kind of model because it does this job well, and newer versions of it are welcome.
+- **Bare slot:** you want one place in a tier's list, whichever model is put there.
+- **Exact name** (`claude-gw-gpt-6.1-sol`): you want that model tried first. It is not a pin (see "Named requests, failover and evaluation attribution").
+
+The number in a bare slot name is the slot number, not a rank. Tier 4 lists its slots in the order 01, 04, 02, 03, so `claude-gw-t4model02` is its third model. A name means "the second best model of tier three" only while slot `T3Model02` holds that model, so whoever reorders models by benchmark results changes the slot values until number and rank agree.
+
+Stand-ins are for ordinary agent files only. Skill and command `model:` lines and the pinned agents do not take them. In a tier workspace `ccsession --model` stops with `<name> is a stand-in name, for agent files only`.
+
+### How the model is chosen
+
+An agent's request may use any tier. A person's own request (one without the `x-claude-code-agent-id` header) may use only the owner's tiers.
+
+**Family name.** The family is the model name without its version numbers and date: `claude-haiku-5-5` is `claude-haiku`, `gpt-6.1-sol` is `gpt-sol`, and `Qwen3.8-max` and `qwen4-max` are both `qwen-max`. The newest version wins, whichever slot holds it. A date only breaks a tie, and dates of different shapes or without a year are not reliably ordered. A model held in several slots is used where an exact request for it would use it, in the owner's tiers first. The backups are the other models of the same family, newest first; no other family answers.
+
+**Bare slot.** The named slot is tried first, then the rest of its tier in list order, each model once. **GLM rule:** every model whose family holds `glm` moves to the end of that list, so a bare slot holding GLM is answered by the first model of the tier's list that is not GLM, and GLM answers only when no other model can. Naming GLM asks for it: `claude-gw-current-glm` gets it.
+
+In both forms the context window is that of the first model to be tried, and a backup with a smaller window is skipped.
+
+### When the model behind a name changes
+
+| Change | Family name | Bare slot |
+|---|---|---|
+| A newer version of the same family is put in a slot | Moves to it on the next request | Changes only if it was put in that slot |
+| Another family is put in the slot | Follows its own family; refused if no slot holds that family any more | Answers with the new family |
+| A model moves to another slot | Follows the model | Answers with what its slot holds now |
+
+- **The agent's name.** An agent file that uses a stand-in has no digit in its file name or `name:`, so the name claims no version. The test enforces this.
+- **The logs.** The answered line of a stand-in request says which model was sent and which one the server reported (below).
+- **The tests.** [The model-name test](../../tests/skills/test_model_alias_policy.py) allows the two forms by rules, not by a list of model names, so a new version needs no test edit. A family must be that of a model in the packaged review tiers or of a non-image model the picker shows. A slot must be listed by a tier in `ccsession-models.json`; what it holds is not checked. Effort levels that the test refuses for a model of a family are refused for that family name too; a bare slot gets no effort check. The test also refuses `claude-gw-claude-...` and `claude-gw-anthropic-...`, because the proxy gives Claude models no such name. A passing test does not show that a name resolves in a given workspace.
+
+### Refusals, empty slots and failing models
+
+A refused request gets HTTP 400 `invalid_request_error` with `ccsession <name>: <reason>`. No model request is sent, and each refusal writes one `STAND-IN refused` line: `STAND-IN refused asked=<name> agent=<id>: <reason>`. A mistyped name (the first row below) writes other lines before it, among them a warning that the server's model list does not have the name.
+
+| Case | Reason |
+|---|---|
+| The name starts like a stand-in (`claude-gw-t<digit>` or `claude-gw-current-`), matches neither form and the server has no such model | `not a stand-in name; use claude-gw-current-<family> or claude-gw-t<tier>model<NN>` |
+| No tier lists the slot | `<slot> is not a slot of any tier` |
+| No slot the request may use holds the family | `no slot holds a <family> model` |
+| A slot is empty (unset) | `<slot> is not set (needed by <tier>)` |
+| Tier routing is off | `tier routing is off` |
+| The tier settings are broken in another way | the recorded problem |
+| A person's role lacks the slot's tier | `<tier> is not available to <user> (available: ...)` |
+
+One empty slot in any tier refuses every stand-in request. A model that fails after the name is resolved is handled as in "When the proxy tries another model". When the usage of every family model is exhausted, the reply says `ccsession: all <family> family models are out of usage`. An unreachable server gives HTTP 502 without switching.
+
+### Log lines and limits
+
+On a stand-in request every `TIER` line carries `asked=<name> agent=<id>`: right after `TIER <tier>: `, except on the answered line, where the two follow `; answered`, together with `served=<model>`:
+
+```text
+TIER tier4: T4Model02 -> claude-haiku-5-5; answered asked=claude-gw-current-claude-haiku agent=a1b2 served=claude-haiku-5-5 status=200 count=0
+```
+
+`asked=` is the name without `[1m]`. `agent=` is the agent's id, or `-` when there is none. `served=` is the model named in the reply, or `unknown`. A passed-over GLM slot adds a line that says so. No `REQUEST alias=` line is written for a stand-in.
+
+Limits:
+
+- `served=` is what the server reports, not proof of the backend.
+- `status=200` does not prove a complete reply: the line is also written when streaming fails.
+- The window of each stand-in is set when the session starts, so it can be wrong after a slot changes during the session.
+- A real server model whose name starts like a stand-in is refused while the server's model list cannot be fetched.
+- The two exact forms are reserved: they are never looked up as server model names.
+- The names work only through the local proxy.
+- **UNVERIFIED:** how Claude Code itself treats these names inside an agent (window, thinking and effort). No real model was called with them.
 
 ## Role-eval pilot (issue 915, 2026-11-30)
 
diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index 962975bf3..7815abc4f 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -4694,6 +4694,8 @@ def test_shim_stand_in_names_keep_the_role_limit_for_a_person(shim, name: str) -
 def test_stand_in_request_follows_one_settings_reading(tmp_path, monkeypatch) -> None:
     path = _defaults(tmp_path)
     monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(path))
+    # Another test file may leave a temporary copy of models in sys.modules.
+    monkeypatch.setitem(sys.modules, "models", models)
     module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
     state = module["curation"].__globals__
     read = state["curation"]
@@ -4908,6 +4910,7 @@ def test_stand_in_served_is_unknown_when_streaming_fails(
     tmp_path, monkeypatch, capsys
 ) -> None:
     monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
+    monkeypatch.setitem(sys.modules, "models", models)  # as above
     module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
 
     class Reply:

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t9-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t9-test.log
index d2ca02f23..811ab2b16 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t9-test.log
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t9-test.log
@@ -51,3 +51,5 @@ The 9 FAILED lines of sections 5 and 6 are identical.
 The whole suite was not run again after the two-line fix.
 == 8. After the last wording edits to the page: section 1 again
 241 passed, 1 warning in 3.75s
+== 9. After the fix of review finding F1.1: section 1 again
+241 passed, 1 warning in 3.21s
diff --git a/docs/reference/model-aliases.md b/docs/reference/model-aliases.md
index 80dcf04e3..e41589366 100644
--- a/docs/reference/model-aliases.md
+++ b/docs/reference/model-aliases.md
@@ -235,7 +235,7 @@ In both forms the context window is that of the first model to be tried, and a b
 
 ### Refusals, empty slots and failing models
 
-A refused request gets HTTP 400 `invalid_request_error` with `ccsession <name>: <reason>`. No model request is sent, and the log gets one line, `STAND-IN refused asked=<name> agent=<id>: <reason>`.
+A refused request gets HTTP 400 `invalid_request_error` with `ccsession <name>: <reason>`. No model request is sent, and each refusal writes one `STAND-IN refused` line: `STAND-IN refused asked=<name> agent=<id>: <reason>`. A mistyped name (the first row below) writes other lines before it, among them a warning that the server's model list does not have the name.
 
 | Case | Reason |
 |---|---|

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/reference/model-aliases.md:238 anchor=src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:713 chk=n,y,n,n family=refusal-log-line-count fix=Say "the log gets one `STAND-IN refused` line" and, if wanted, add that a mistyped name also logs the model-list lookup first=A1 origin=new: The page says a refused request puts one line in the log. That is false for a mistyped name, the first row of the refusal table. The proxy first logs the model-list refresh result (`local-gateway-alias-proxy.py:770` or `:772`), then `WARN unknown alias` (`:713`), then the refusal line (`:751`). The requirement itself, exactly one `STAND-IN refused` line, is correctly met by the code.
Saved-probe re-check hit locations (may be empty): docs/reference/model-aliases.md:44, docs/reference/model-aliases.md:82, docs/reference/model-aliases.md:260, docs/reference/model-aliases.md:280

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
