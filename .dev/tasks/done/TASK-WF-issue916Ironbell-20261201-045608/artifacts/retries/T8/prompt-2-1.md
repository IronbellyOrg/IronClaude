3eea352b0f600e7445d8cc0331c50f412d672aa8
Review one task for spec compliance.

Task brief: 
Depends on: Task 6

In `tests/skills/test_model_alias_policy.py` add `test_every_agent_has_an_explicit_model_outcome`, placed beside `test_frontmatter_model_is_an_alias_when_present`. It lists every `src/superclaude/agents/*.md` except `README.md`, reads each with `_frontmatter_model`, and asserts the list of files whose model is `None` is empty, with a failure message naming each file. Add a one-line comment saying the owner decision D3 (issue 915) requires one explicit outcome per agent. Do not hard-code a count of 49.

Acceptance criteria:
- T8.AC1: `uv run pytest tests/skills/test_model_alias_policy.py -v` passes, and the new test is in the output as passed.
- T8.AC2: With `model: inherit` temporarily removed from one agent file the new test fails and names that file; the file is restored before the task ends (`git diff` shows the line present).
- T8.AC3: `make lint` passes for the changed test file.
Global constraints: 
- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.
Start sha: 3eea352b0f600e7445d8cc0331c50f412d672aa8
Diff against the start snapshot: diff --git a/tests/skills/test_model_alias_policy.py b/tests/skills/test_model_alias_policy.py
index ea92788a7..ef51d1d7b 100644
--- a/tests/skills/test_model_alias_policy.py
+++ b/tests/skills/test_model_alias_policy.py
@@ -177,6 +177,22 @@ def test_frontmatter_model_is_an_alias_when_present() -> None:
     assert bad == []
 
 
+# D3 (issue 915): the owner requires one explicit model outcome per agent file.
+def test_every_agent_has_an_explicit_model_outcome() -> None:
+    """Every agent file states one ``model:`` value (owner decision D3, issue #915).
+
+    A file with no line silently inherits the caller's model. An explicit ``inherit``
+    (or an alias, tier id or pin) makes the choice visible, so an eval can tell a
+    deliberate inherit from a forgotten line. ``README.md`` is an index, not an agent.
+    """
+    missing = [
+        _rel(path)
+        for path in sorted((SRC / "agents").glob("*.md"))
+        if path.name != "README.md" and not _frontmatter_model(path)
+    ]
+    assert missing == [], f"agent files with no model line: {missing}"
+
+
 def test_agent_effort_is_one_its_named_model_accepts() -> None:
     """An agent naming a model in REFUSED_EFFORTS sets an effort that model serves."""
     bad = []
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t8-test.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t8-test.log
new file mode 100644
index 000000000..c726e701e
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t8-test.log
@@ -0,0 +1,16 @@
+$ uv run pytest tests/skills/test_model_alias_policy.py -v -k "explicit_model_outcome or frontmatter_model"
+collecting ... collected 168 items / 166 deselected / 2 selected
+
+tests/skills/test_model_alias_policy.py::test_frontmatter_model_is_an_alias_when_present PASSED [ 50%]
+tests/skills/test_model_alias_policy.py::test_every_agent_has_an_explicit_model_outcome PASSED [100%]
+
+====================== 2 passed, 166 deselected in 0.08s =======================
+$ uv run ruff check tests/skills/test_model_alias_policy.py
+All checks passed!
+$ uv run ruff format --check tests/skills/test_model_alias_policy.py
+1 file already formatted
+$ (with the model line removed from self-review.md) uv run pytest -k explicit_model_outcome
+E   AssertionError: agent files with no model line: ['src/superclaude/agents/self-review.md']
+E     Left contains one more item: 'src/superclaude/agents/self-review.md'
+====================== 1 failed, 167 deselected in 0.12s =======================
+(file restored; hash equal)
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t8-full.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t8-full.log
new file mode 100644
index 000000000..d964289c5
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t8-full.log
@@ -0,0 +1,178 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-916/.venv/bin/python
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-916
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collecting ... collected 168 items
+
+tests/skills/test_model_alias_policy.py::test_frontmatter_model_is_an_alias_when_present PASSED [  0%]
+tests/skills/test_model_alias_policy.py::test_every_agent_has_an_explicit_model_outcome PASSED [  1%]
+tests/skills/test_model_alias_policy.py::test_agent_effort_is_one_its_named_model_accepts PASSED [  1%]
+tests/skills/test_model_alias_policy.py::test_refused_effort_rule[claude-gw-glm-5.4-None-False] PASSED [  2%]
+tests/skills/test_model_alias_policy.py::test_refused_effort_rule[claude-gw-glm-5.4-medium-False] PASSED [  2%]
+tests/skills/test_model_alias_policy.py::test_refused_effort_rule[claude-gw-glm-5.4[1m]-medium-False] PASSED [  3%]
+tests/skills/test_model_alias_policy.py::test_refused_effort_rule[claude-gw-glm-5.4-low-True] PASSED [  4%]
+tests/skills/test_model_alias_policy.py::test_refused_effort_rule[claude-gw-glm-5.4-max-True] PASSED [  4%]
+tests/skills/test_model_alias_policy.py::test_refused_effort_rule[claude-gw-gpt-6.1-sol-None-True] PASSED [  5%]
+tests/skills/test_model_alias_policy.py::test_refused_effort_rule[claude-gw-gpt-6.1-sol-medium-True] PASSED [  5%]
+tests/skills/test_model_alias_policy.py::test_tier_ids_appear_only_in_allowed_paths PASSED [  6%]
+tests/skills/test_model_alias_policy.py::test_python_selection_constants_are_not_full_model_ids PASSED [  7%]
+tests/skills/test_model_alias_policy.py::test_markdown_does_not_pass_full_model_ids_to_model_flags PASSED [  7%]
+tests/skills/test_model_alias_policy.py::test_reflect_default_model_is_an_alias PASSED [  8%]
+tests/skills/test_model_alias_policy.py::test_d12_manual_test_does_not_pin_the_old_reflect_model PASSED [  8%]
+tests/skills/test_model_alias_policy.py::test_issue_chains_use_the_default_brainstorm_models PASSED [  9%]
+tests/skills/test_model_alias_policy.py::test_cleanup_audit_docs_match_the_audit_scanner_pin PASSED [ 10%]
+tests/skills/test_model_alias_policy.py::test_retry_ladder_uses_the_variable_names_the_workspace_exports PASSED [ 10%]
+tests/skills/test_model_alias_policy.py::test_mapping_document_states_the_exports_and_tiers_exist PASSED [ 11%]
+tests/skills/test_model_alias_policy.py::test_issue_worker_allow_list_entries_exist[src/superclaude/agents/issue-worker-t1.md] PASSED [ 11%]
+tests/skills/test_model_alias_policy.py::test_issue_worker_allow_list_entries_exist[src/superclaude/agents/issue-worker-t2.md] PASSED [ 12%]
+tests/skills/test_model_alias_policy.py::test_issue_worker_allow_list_entries_exist[src/superclaude/agents/issue-worker-t3.md] PASSED [ 13%]
+tests/skills/test_model_alias_policy.py::test_owner_pin_entries_exist[src/superclaude/agents/auggie-reviewer.md] PASSED [ 13%]
+tests/skills/test_model_alias_policy.py::test_owner_pin_entries_exist[src/superclaude/agents/eval-suite-author.md] PASSED [ 14%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-glm-5.4] PASSED [ 14%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-gpt-6-luna] PASSED [ 15%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-gpt-6.1-sol] PASSED [ 16%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-gpt-6.1-terra] PASSED [ 16%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-grok-4.7] PASSED [ 17%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-muse-spark-1.3] PASSED [ 17%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-muse-wonder-1.0] PASSED [ 18%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-muse-wonder-full-1.0] PASSED [ 19%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-qwen4-max] PASSED [ 19%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-tier0] PASSED [ 20%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-tier1a] PASSED [ 20%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-tier1b] PASSED [ 21%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-tier2] PASSED [ 22%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-tier2b] PASSED [ 22%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-tier3] PASSED [ 23%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-claude-gw-tier4] PASSED [ 23%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-haiku] PASSED [ 24%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-inherit] PASSED [ 25%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-opus] PASSED [ 25%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[-sonnet] PASSED [ 26%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-glm-5.4] PASSED [ 26%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-gpt-6-luna] PASSED [ 27%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-gpt-6.1-sol] PASSED [ 27%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-gpt-6.1-terra] PASSED [ 28%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-grok-4.7] PASSED [ 29%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-muse-spark-1.3] PASSED [ 29%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-muse-wonder-1.0] PASSED [ 30%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-muse-wonder-full-1.0] PASSED [ 30%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-qwen4-max] PASSED [ 31%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-tier0] PASSED [ 32%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-tier1a] PASSED [ 32%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-tier1b] PASSED [ 33%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-tier2] PASSED [ 33%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-tier2b] PASSED [ 34%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-tier3] PASSED [ 35%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-claude-gw-tier4] PASSED [ 35%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-haiku] PASSED [ 36%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-inherit] PASSED [ 36%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-opus] PASSED [ 37%]
+tests/skills/test_model_alias_policy.py::test_ordinary_agent_model_boundary[[1m]-sonnet] PASSED [ 38%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-tier99] PASSED [ 38%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-tier5a] PASSED [ 39%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-tier2c] PASSED [ 39%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-tier2-extra] PASSED [ 40%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-opus-5-5] PASSED [ 41%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[gpt-6.1-sol] PASSED [ 41%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[muse-ember-1.0] PASSED [ 42%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[fable] PASSED [ 42%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-gpt-image-2.5] PASSED [ 43%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-image] PASSED [ 44%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-gpt-6.1-sol[1m][1m]] PASSED [ 44%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-gpt-6.1-sol[2m]] PASSED [ 45%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-] PASSED [ 45%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw--x] PASSED [ 46%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-x-] PASSED [ 47%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-.x] PASSED [ 47%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-Muse-Ember-1.0] PASSED [ 48%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-has space] PASSED [ 48%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[claude-gw-a_b] PASSED [ 49%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[gw-muse-ember-1.0] PASSED [ 50%]
+tests/skills/test_model_alias_policy.py::test_unknown_or_native_agent_models_fail[] PASSED [ 50%]
+tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[-claude-gw-muse-ember-1.0] PASSED [ 51%]
+tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[-claude-gw-muse-spark-2.0] PASSED [ 51%]
+tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[-claude-gw-some-future-model-9] PASSED [ 52%]
+tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[[1m]-claude-gw-muse-ember-1.0] PASSED [ 52%]
+tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[[1m]-claude-gw-muse-spark-2.0] PASSED [ 53%]
+tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[[1m]-claude-gw-some-future-model-9] PASSED [ 54%]
+tests/skills/test_model_alias_policy.py::test_skill_command_still_reject_a_model_in_no_tier[claude-gw-muse-ember-1.0-src/superclaude/skills/example/SKILL.md] PASSED [ 54%]
+tests/skills/test_model_alias_policy.py::test_skill_command_still_reject_a_model_in_no_tier[claude-gw-muse-ember-1.0-src/superclaude/commands/example.md] PASSED [ 55%]
+tests/skills/test_model_alias_policy.py::test_skill_command_still_reject_a_model_in_no_tier[claude-gw-glm-5.4-src/superclaude/skills/example/SKILL.md] PASSED [ 55%]
+tests/skills/test_model_alias_policy.py::test_skill_command_still_reject_a_model_in_no_tier[claude-gw-glm-5.4-src/superclaude/commands/example.md] PASSED [ 56%]
+tests/skills/test_model_alias_policy.py::test_pinned_agents_do_not_gain_the_new_allowance[src/superclaude/agents/auggie-reviewer.md-opus] PASSED [ 57%]
+tests/skills/test_model_alias_policy.py::test_pinned_agents_do_not_gain_the_new_allowance[src/superclaude/agents/eval-suite-author.md-opus] PASSED [ 57%]
+tests/skills/test_model_alias_policy.py::test_pinned_agents_do_not_gain_the_new_allowance[src/superclaude/agents/issue-worker-t1.md-claude-gw-tier1b] PASSED [ 58%]
+tests/skills/test_model_alias_policy.py::test_pinned_agents_do_not_gain_the_new_allowance[src/superclaude/agents/issue-worker-t2.md-claude-gw-tier2] PASSED [ 58%]
+tests/skills/test_model_alias_policy.py::test_pinned_agents_do_not_gain_the_new_allowance[src/superclaude/agents/issue-worker-t3.md-claude-gw-tier2b] PASSED [ 59%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-glm-5.4-src/superclaude/skills/example/SKILL.md] PASSED [ 60%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-glm-5.4-src/superclaude/commands/example.md] PASSED [ 60%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-gpt-6-luna-src/superclaude/skills/example/SKILL.md] PASSED [ 61%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-gpt-6-luna-src/superclaude/commands/example.md] PASSED [ 61%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-gpt-6.1-sol-src/superclaude/skills/example/SKILL.md] PASSED [ 62%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-gpt-6.1-sol-src/superclaude/commands/example.md] PASSED [ 63%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-gpt-6.1-terra-src/superclaude/skills/example/SKILL.md] PASSED [ 63%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-gpt-6.1-terra-src/superclaude/commands/example.md] PASSED [ 64%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-grok-4.7-src/superclaude/skills/example/SKILL.md] PASSED [ 64%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-grok-4.7-src/superclaude/commands/example.md] PASSED [ 65%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-muse-spark-1.3-src/superclaude/skills/example/SKILL.md] PASSED [ 66%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-muse-spark-1.3-src/superclaude/commands/example.md] PASSED [ 66%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-muse-wonder-1.0-src/superclaude/skills/example/SKILL.md] PASSED [ 67%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-muse-wonder-1.0-src/superclaude/commands/example.md] PASSED [ 67%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-muse-wonder-full-1.0-src/superclaude/skills/example/SKILL.md] PASSED [ 68%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-muse-wonder-full-1.0-src/superclaude/commands/example.md] PASSED [ 69%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-qwen4-max-src/superclaude/skills/example/SKILL.md] PASSED [ 69%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-qwen4-max-src/superclaude/commands/example.md] PASSED [ 70%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier0-src/superclaude/skills/example/SKILL.md] PASSED [ 70%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier0-src/superclaude/commands/example.md] PASSED [ 71%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier1a-src/superclaude/skills/example/SKILL.md] PASSED [ 72%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier1a-src/superclaude/commands/example.md] PASSED [ 72%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier1b-src/superclaude/skills/example/SKILL.md] PASSED [ 73%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier1b-src/superclaude/commands/example.md] PASSED [ 73%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier2-src/superclaude/skills/example/SKILL.md] PASSED [ 74%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier2-src/superclaude/commands/example.md] PASSED [ 75%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier2b-src/superclaude/skills/example/SKILL.md] PASSED [ 75%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier2b-src/superclaude/commands/example.md] PASSED [ 76%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier3-src/superclaude/skills/example/SKILL.md] PASSED [ 76%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier3-src/superclaude/commands/example.md] PASSED [ 77%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier4-src/superclaude/skills/example/SKILL.md] PASSED [ 77%]
+tests/skills/test_model_alias_policy.py::test_skill_command_frontmatter_stays_alias_only[claude-gw-tier4-src/superclaude/commands/example.md] PASSED [ 78%]
+tests/skills/test_model_alias_policy.py::test_exact_pins_precede_generic_allowance[src/superclaude/agents/auggie-reviewer.md-opus] PASSED [ 79%]
+tests/skills/test_model_alias_policy.py::test_exact_pins_precede_generic_allowance[src/superclaude/agents/eval-suite-author.md-opus] PASSED [ 79%]
+tests/skills/test_model_alias_policy.py::test_exact_pins_precede_generic_allowance[src/superclaude/agents/issue-worker-t1.md-claude-gw-tier1b] PASSED [ 80%]
+tests/skills/test_model_alias_policy.py::test_exact_pins_precede_generic_allowance[src/superclaude/agents/issue-worker-t2.md-claude-gw-tier2] PASSED [ 80%]
+tests/skills/test_model_alias_policy.py::test_exact_pins_precede_generic_allowance[src/superclaude/agents/issue-worker-t3.md-claude-gw-tier2b] PASSED [ 81%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-agents/example.md-True] PASSED [ 82%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-cli/review/data/tiers.json-True] PASSED [ 82%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-cli/eval/slots/example.yaml-True] PASSED [ 83%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-skills/sc-issue-protocol/refs/tiers.md-True] PASSED [ 83%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-skills/ccsession-tag/models.py-True] PASSED [ 84%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-agents-extra/example.md-False] PASSED [ 85%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-agents.md-False] PASSED [ 85%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-cli/review/database/tiers.json-False] PASSED [ 86%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-cli/review/data.json-False] PASSED [ 86%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-cli/eval/slots-extra/example.yaml-False] PASSED [ 87%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-cli/eval/slots.yaml-False] PASSED [ 88%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-skills/sc-issue-protocol-extra/tiers.md-False] PASSED [ 88%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-skills/ccsession-tag-extra/models.py-False] PASSED [ 89%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-commands/example.md-False] PASSED [ 89%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-tier2-hooks/example.py-False] PASSED [ 90%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-agents/example.md-True] PASSED [ 91%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-cli/review/data/tiers.json-True] PASSED [ 91%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-cli/eval/slots/example.yaml-True] PASSED [ 92%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-skills/sc-issue-protocol/refs/tiers.md-True] PASSED [ 92%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-skills/ccsession-tag/models.py-True] PASSED [ 93%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-agents-extra/example.md-False] PASSED [ 94%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-agents.md-False] PASSED [ 94%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-cli/review/database/tiers.json-False] PASSED [ 95%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-cli/review/data.json-False] PASSED [ 95%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-cli/eval/slots-extra/example.yaml-False] PASSED [ 96%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-cli/eval/slots.yaml-False] PASSED [ 97%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-skills/sc-issue-protocol-extra/tiers.md-False] PASSED [ 97%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-skills/ccsession-tag-extra/models.py-False] PASSED [ 98%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-commands/example.md-False] PASSED [ 98%]
+tests/skills/test_model_alias_policy.py::test_gateway_text_location_boundaries[claude-gw-gpt-6.1-sol-hooks/example.py-False] PASSED [ 99%]
+tests/skills/test_model_alias_policy.py::test_named_id_authority_uses_curated_tiers_and_launcher_spelling PASSED [100%]
+
+============================= 168 passed in 3.14s ==============================
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t8-lint.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t8-lint.log
new file mode 100644
index 000000000..e75f5f3ef
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t8-lint.log
@@ -0,0 +1,4 @@
+$ make lint
+Running linter...
+uv run ruff check .
+All checks passed!
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_model_alias_policy.py b/tests/skills/test_model_alias_policy.py
index 46d20faa8..ef51d1d7b 100644
--- a/tests/skills/test_model_alias_policy.py
+++ b/tests/skills/test_model_alias_policy.py
@@ -177,6 +177,7 @@ def test_frontmatter_model_is_an_alias_when_present() -> None:
     assert bad == []
 
 
+# D3 (issue 915): the owner requires one explicit model outcome per agent file.
 def test_every_agent_has_an_explicit_model_outcome() -> None:
     """Every agent file states one ``model:`` value (owner decision D3, issue #915).
 
@@ -189,7 +190,7 @@ def test_every_agent_has_an_explicit_model_outcome() -> None:
         for path in sorted((SRC / "agents").glob("*.md"))
         if path.name != "README.md" and not _frontmatter_model(path)
     ]
-    assert missing == []
+    assert missing == [], f"agent files with no model line: {missing}"
 
 
 def test_agent_effort_is_one_its_named_model_accepts() -> None:
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_model_alias_policy.py:192 anchor="with a failure message naming each file" chk=amiss:n,false:n,harm:n,constraint:y family=T8-message fix=change the assert to assert missing == [], f"agents with no model line: {missing}" first=A1 origin=new: the test is a bare assert missing == [], so without -v pytest names only the first extra item of several
F1.2 sev=blocking trigger=B4 ac=scope at=tests/skills/test_model_alias_policy.py:181 anchor="Add a one-line comment saying the owner decision D3 (issue 915) requires one explicit outcome per agent" chk=amiss:n,false:n,harm:n,constraint:y family=T8-comment fix=add a # comment above the test first=A1 origin=new: the D3 and issue 915 reference sits in a five-line docstring, not a one-line comment
Saved-probe re-check hit locations (may be empty): tests/skills/test_model_alias_policy.py:193 (probe: assert missing == [])
tests/skills/test_model_alias_policy.py:180 and :182 (probe: D3)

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
