4a94a7e1bf2b14883c16623611cccc0dca719e9f
Review one task for spec compliance.

Task brief: ## Task 3: Add a test that an existing lite choice is kept

Covers: REQ-1252002, REQ-1252006

Depends on: Task 2

In `tests/cli/test_install_user_setup.py`, next to `test_settings_defaults_keep_user_ponytail_choices`, add `test_settings_defaults_keep_existing_ponytail_lite`. It writes a `~/.claude/settings.json` under `tmp_path` whose `env` holds `"PONYTAIL_DEFAULT_MODE": "lite"` (the value earlier releases wrote) and whose `enabledPlugins` holds `"ponytail@ironclaude": true`, runs `setup.apply_settings_defaults(home=tmp_path)`, and reads the result with the file's `_settings` helper. Use the same helpers and style as the neighbouring test.

Acceptance criteria:
- After the run `settings["env"]["PONYTAIL_DEFAULT_MODE"]` is still `"lite"` and `settings["enabledPlugins"]["ponytail@ironclaude"]` is still `True`: installing over an existing user's `lite` value does not overwrite it.
- The test fails when the merge is changed to overwrite an existing `env.PONYTAIL_DEFAULT_MODE` (it cannot pass by reading the shipped default alone).
- `uv run pytest tests/cli/test_install_user_setup.py -v` passes with the new test included.

AC ids (in source order):
T3.AC1: After the run `settings["env"]["PONYTAIL_DEFAULT_MODE"]` is still `"lite"` and `settings["enabledPlugins"]["ponytail@ironclaude"]` is still `True`: installing over an existing user's `lite` value does not overwrite it.
T3.AC2: The test fails when the merge is changed to overwrite an existing `env.PONYTAIL_DEFAULT_MODE` (it cannot pass by reading the shipped default alone).
T3.AC3: `uv run pytest tests/cli/test_install_user_setup.py -v` passes with the new test included.
Global constraints: ## Constraints

- Leave the Pragmatic output style and helper, the Ponytail pin (v5.4.0, commit `4b36f09c2754e7663f93afe1ee8b79b684e59356`) and every other Ponytail feature unchanged.
- Add no migration code and no change to `src/superclaude/cli/install_user_setup.py`: it already adds only absent keys and keeps a user's value. Any migration is a documented, optional, user-run edit.
- Do not edit or stage anything under `.claude/`, and do not edit the historical Ponytail installation entry in `CHANGELOG.md` or the transcripts under `docs/testing/`.
- Run tests with `uv run pytest`, never `python -m` or bare `pip`.
Start sha: 4a94a7e1bf2b14883c16623611cccc0dca719e9f
Diff against the start snapshot: diff --git a/tests/cli/test_install_user_setup.py b/tests/cli/test_install_user_setup.py
index f87e17fc2..906249e09 100644
--- a/tests/cli/test_install_user_setup.py
+++ b/tests/cli/test_install_user_setup.py
@@ -261,6 +261,24 @@ def test_settings_defaults_keep_user_ponytail_choices(tmp_path: Path) -> None:
     assert settings["enabledPlugins"]["ponytail@ironclaude"] is False
 
 
+def test_settings_defaults_keep_existing_ponytail_lite(tmp_path: Path) -> None:
+    """A workspace that already holds `lite` keeps it: only absent keys are added."""
+    claude = tmp_path / ".claude"
+    claude.mkdir()
+    (claude / "settings.json").write_text(
+        json.dumps(
+            {
+                "env": {"PONYTAIL_DEFAULT_MODE": "lite"},
+                "enabledPlugins": {"ponytail@ironclaude": True},
+            }
+        )
+    )
+    assert setup.apply_settings_defaults(home=tmp_path)[0]
+    settings = _settings(tmp_path)
+    assert settings["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"
+    assert settings["enabledPlugins"]["ponytail@ironclaude"] is True
+
+
 def test_settings_defaults_carry_old_ponytail_opt_out(
     tmp_path: Path, monkeypatch
 ) -> None:

Codegraph context
index_state=fresh checked_at=2026-12-17T15:12Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1252 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1252
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none found on the Grep and Read floor (the changed values are a JSON value, test functions and prose).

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
