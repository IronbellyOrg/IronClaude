b8e7bc4317ed5d76c40aecab27d36fb2083707db
Review one task for spec compliance.

Task brief: 
Depends on: Task 2, Task 3, Task 4, Task 5, Task 6

In `tests/skills/test_model_alias_policy.py`, directly after `test_every_agent_has_an_explicit_model_outcome` (line 186), add `test_plugin_agent_copies_carry_their_sources_model_line`. For every `plugins/superclaude/agents/*.md` it reads the model with `_frontmatter_model` and compares it with the same file name under `src/superclaude/agents/`; it fails with a message naming each plugin file whose model line differs or whose source is missing, and hard-codes no count. Put a one-line comment above it saying the plugin copies mirror their sources' model line (issue 916). Prove it fails: temporarily change the model line of one plugin copy, see the test fail and name that file, and restore the file byte for byte (compare `git hash-object` before and after).

Acceptance criteria:
- T7.AC1: `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py -v` passes and lists the new test as passed.
- T7.AC2: The temporary change made the new test fail with the plugin file name in the message, and the restored file has the same `git hash-object` as before; the log is saved under `./artifacts/t7-test.log`.
- T7.AC3: `uv run ruff check tests/skills/test_model_alias_policy.py` and `uv run ruff format --check tests/skills/test_model_alias_policy.py` both pass.
Global constraints: 
- Only these agent files change: the 12 sources named in Tasks 2 to 5 (to `model: claude-gw-tier1b`), their one plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (same line), and the 20 plugin copies named in Task 6 (to `model: inherit`). The 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, the 32 source agents that already say `model: inherit`, and every `effort:`, `tools:` and `permissionMode:` line stay as they are.
- An edited `model:` line keeps its position in the frontmatter, and no undated native model id (for example `claude-sonnet-5-5`) is added to any file.
- Edit `src/superclaude/agents/`, `plugins/superclaude/agents/`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason unrelated to this change.
Start sha: b8e7bc4317ed5d76c40aecab27d36fb2083707db
Diff against the start snapshot: diff --git a/tests/skills/test_model_alias_policy.py b/tests/skills/test_model_alias_policy.py
index 4dd4a03fe..18b6e18d9 100644
--- a/tests/skills/test_model_alias_policy.py
+++ b/tests/skills/test_model_alias_policy.py
@@ -198,6 +198,29 @@ def test_every_agent_has_an_explicit_model_outcome() -> None:
     assert missing == [], f"agent files with no model line: {missing}"
 
 
+# Issue 916: the plugin agent copies mirror their source's model line.
+def test_plugin_agent_copies_carry_their_sources_model_line() -> None:
+    """Every plugin agent copy states the same ``model:`` value as its source (issue #916).
+
+    The plugin ships these copies on their own, so a copy that drifts from its source
+    would run on another model. ``README.md`` is an index, not an agent.
+    """
+    folder = ROOT / "plugins" / "superclaude" / "agents"
+    copies = [path for path in sorted(folder.glob("*.md")) if path.name != "README.md"]
+    assert copies, f"no plugin agent copies found under {_rel(folder)}"
+    bad = []
+    for path in copies:
+        source = SRC / "agents" / path.name
+        if not source.is_file():
+            bad.append(f"{_rel(path)}: no source file {_rel(source)}")
+        elif _frontmatter_model(path) != _frontmatter_model(source):
+            bad.append(
+                f"{_rel(path)}: model {_frontmatter_model(path)!r}, "
+                f"source says {_frontmatter_model(source)!r}"
+            )
+    assert bad == [], f"plugin agent copies that differ from their source: {bad}"
+
+
 def test_agent_effort_is_one_its_named_model_accepts() -> None:
     """An agent naming a model in REFUSED_EFFORTS sets an effort that model serves."""
     bad = []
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
