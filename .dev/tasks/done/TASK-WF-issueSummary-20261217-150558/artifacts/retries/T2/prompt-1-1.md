3b11b5bc938d68c111555927e2dc2f93a5e771df
Review one task for spec compliance.

Task brief: ## Task 2: Update the two default-mode test expectations

Covers: REQ-1252002

Depends on: Task 1

In `tests/cli/test_install_user_setup.py`, change the two assertions that still expect `lite`: in `test_defaults_ship_ponytail_pinned` (`defaults["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"`, line 138) and in `test_settings_defaults_add_ponytail_for_existing_users` (`settings["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"`, line 205) so both expect `"off"`. Keep `test_settings_defaults_keep_user_ponytail_choices` (existing `full` mode and `false` plugin value) and the pin and opt-out tests as they are.

Acceptance criteria:
- Both assertions expect `"off"`; no other assertion in the file changes.
- `uv run pytest tests/cli/test_install_user_setup.py -v` passes, including `test_defaults_ship_ponytail_pinned`, `test_settings_defaults_add_ponytail_for_existing_users` and `test_settings_defaults_keep_user_ponytail_choices`, which still preserve the user's choices.
- `uv run pytest tests/unit/test_cli_install.py -v` passes, because it exercises the same installer through the install command.

AC ids (in source order):
T2.AC1: Both assertions expect `"off"`; no other assertion in the file changes.
T2.AC2: `uv run pytest tests/cli/test_install_user_setup.py -v` passes, including `test_defaults_ship_ponytail_pinned`, `test_settings_defaults_add_ponytail_for_existing_users` and `test_settings_defaults_keep_user_ponytail_choices`, which still preserve the user's choices.
T2.AC3: `uv run pytest tests/unit/test_cli_install.py -v` passes, because it exercises the same installer through the install command.
Global constraints: ## Constraints

- Leave the Pragmatic output style and helper, the Ponytail pin (v5.4.0, commit `4b36f09c2754e7663f93afe1ee8b79b684e59356`) and every other Ponytail feature unchanged.
- Add no migration code and no change to `src/superclaude/cli/install_user_setup.py`: it already adds only absent keys and keeps a user's value. Any migration is a documented, optional, user-run edit.
- Do not edit or stage anything under `.claude/`, and do not edit the historical Ponytail installation entry in `CHANGELOG.md` or the transcripts under `docs/testing/`.
- Run tests with `uv run pytest`, never `python -m` or bare `pip`.
Start sha: 3b11b5bc938d68c111555927e2dc2f93a5e771df
Diff against the start snapshot: diff --git a/tests/cli/test_install_user_setup.py b/tests/cli/test_install_user_setup.py
index 33c0cc44e..f87e17fc2 100644
--- a/tests/cli/test_install_user_setup.py
+++ b/tests/cli/test_install_user_setup.py
@@ -135,7 +135,7 @@ def test_defaults_ship_ponytail_pinned() -> None:
     # Every catalog entry is pinned to a full commit, never a branch or tag alone.
     for item in catalog["plugins"]:
         assert re.fullmatch(r"[0-9a-f]{40}", item["source"]["sha"]), item["name"]
-    assert defaults["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"
+    assert defaults["env"]["PONYTAIL_DEFAULT_MODE"] == "off"
     assert "pluginConfigs" not in defaults
     # Every default plugin's marketplace must be installable by install_plugins.
     for plugin in defaults["enabledPlugins"]:
@@ -202,7 +202,7 @@ def test_settings_defaults_add_ponytail_for_existing_users(tmp_path: Path) -> No
     # itself when install_plugins adds it.
     assert setup._CATALOG_KEY not in settings
     assert "ironclaude" not in settings["extraKnownMarketplaces"]
-    assert settings["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"
+    assert settings["env"]["PONYTAIL_DEFAULT_MODE"] == "off"
     for plugin, value in old_plugins.items():
         # Earlier defaults turned Playwright on; it is now turned off once.
         expected = False if plugin == "playwright@claude-plugins-official" else value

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
