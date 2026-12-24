9aa4c5de104f9b74b4aa64d5f82cd989fff17ca5
Review one task for spec compliance.

Task brief: ## Task 1: Enable skill-creator in the shipped defaults and test it

Add `"skill-creator@claude-plugins-official": true` under `enabledPlugins` in `src/superclaude/cli/user_settings_defaults.json`. Its marketplace, `claude-plugins-official`, is already listed under `extraKnownMarketplaces` in the same file. In `tests/cli/test_install_user_setup.py`, add a test that runs `setup.apply_settings_defaults` and then `setup.install_plugins` (with `shutil.which` and `subprocess.run` faked, as `test_plugins_install_missing_enabled_defaults` does) for three starting states: an empty home folder, a settings file whose `enabledPlugins` has other names but not this one, and a settings file that sets this name to `false`.

Covers: REQ-1739001, REQ-1739002

Acceptance criteria:
T1.AC1: The shipped `enabledPlugins` list holds `skill-creator@claude-plugins-official` with the value `true`.
T1.AC2: A fresh home folder and an existing setup with no choice for the plugin each end with it set to `true` and with a `claude plugin install skill-creator@claude-plugins-official --scope user` request.
T1.AC3: An existing `false` choice stays `false` and no install request is made for the plugin.
T1.AC4: `uv run pytest tests/cli/test_install_user_setup.py` passes, including the existing tests that walk every default plugin (`test_settings_defaults_add_ponytail_for_existing_users`, `test_plugins_install_missing_enabled_defaults`).
T1.AC5: The shipped plugin step is tried once for real against a new temporary home folder (`setup.apply_settings_defaults(home=<tmp>)` then `setup.install_plugins(home=<tmp>)`, never the real home), and the command and its printed result, including any plugin that failed or timed out, are saved to `./artifacts/t1-temp-home-install.log`.
Global constraints: ## Constraints

- The coordinator's scope comment on issue 1739 (2026-12-24) says: "the line about the evaluation-folder rule \"in a project without our repository's own settings\" is dropped. The owner asked only that the plugin is installed by default; the guard that sends evaluation folders to `.dev/eval-workspaces/` stays active in this repository only, as today. The pull request says in one sentence that in other projects the plugin puts those folders beside the skill." This replaces the source's text about making the guard work in other projects.
- No hook change: `src/superclaude/hooks/`, `plugins/superclaude/hooks/`, `.claude/settings.json` and `src/superclaude/cli/install_hooks.py` stay as they are.
- No change to `src/superclaude/cli/install_user_setup.py`: its existing merge already adds a missing `enabledPlugins` name, keeps a `false` value and skips installing a plugin that is off.
- Never run `superclaude install` or the plugin step against this machine's real home folder; a trial run uses a temporary home folder only.
- While building, run only the affected test files. The full test run happens once, right before the commit, and is owned by the launch prompt's regression gate.


Start sha: 9aa4c5de104f9b74b4aa64d5f82cd989fff17ca5
Diff against the start snapshot: diff --git a/src/superclaude/cli/user_settings_defaults.json b/src/superclaude/cli/user_settings_defaults.json
index 5562a3480..ffc4b42ee 100644
--- a/src/superclaude/cli/user_settings_defaults.json
+++ b/src/superclaude/cli/user_settings_defaults.json
@@ -37,6 +37,7 @@
     "notion@claude-plugins-official": true,
     "dropbox@claude-plugins-official": true,
     "google-cloud-storage@claude-plugins-official": true,
+    "skill-creator@claude-plugins-official": true,
     "understand-anything@understand-anything": true,
     "ponytail@ironclaude": true,
     "typesafe@ironclaude": true
diff --git a/tests/cli/test_install_user_setup.py b/tests/cli/test_install_user_setup.py
index 906249e09..c6a6e7499 100644
--- a/tests/cli/test_install_user_setup.py
+++ b/tests/cli/test_install_user_setup.py
@@ -712,6 +712,37 @@ def test_plugins_install_missing_enabled_defaults(tmp_path: Path, monkeypatch) -
     assert calls.count(add) == 1
 
 
+SKILL_CREATOR = "skill-creator@claude-plugins-official"
+
+
+@pytest.mark.parametrize(
+    ("before", "wanted"),
+    [
+        (None, True),  # fresh home
+        ({"notion@claude-plugins-official": True}, True),  # no choice made yet
+        ({SKILL_CREATOR: False}, False),  # switched off by the user
+    ],
+)
+def test_skill_creator_installs_unless_switched_off(
+    tmp_path: Path, monkeypatch, before, wanted
+) -> None:
+    if before is not None:
+        _plugin_home(tmp_path, before)
+    calls = []
+
+    def fake_run(command, **_kwargs):
+        calls.append(command[1:])
+        return subprocess.CompletedProcess(command, 0, "", "")
+
+    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
+    monkeypatch.setattr(setup.subprocess, "run", fake_run)
+    assert setup.apply_settings_defaults(home=tmp_path)[0]
+    assert setup.install_plugins(home=tmp_path)[0]
+    assert _settings(tmp_path)["enabledPlugins"][SKILL_CREATOR] is wanted
+    install = ["plugin", "install", SKILL_CREATOR, "--scope", "user", "-y"]
+    assert (install in calls) is wanted
+
+
 def test_plugins_move_typesafe_to_its_pin(tmp_path: Path, monkeypatch) -> None:
     """A TypeSafe copy at another commit is updated to the pin; ponytail stays."""
     home = _plugin_home(tmp_path, {"typesafe@ironclaude": True})

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-064802/artifacts/t1-temp-home-install.log (full contents):
command: uv run python .dev/tasks/to-do/TASK-WF-issueSummary-20261224-064802/artifacts/t1-temp-home-trial.py
temporary home: /tmp/skill-creator-home-y7vedz6h
folder settings in the environment: ['CLAUDE_CODE_CHILD_NOTES_DIR', 'CLAUDE_CODE_PLUGIN_DIRS']
defaults: ✅ Settings defaults: added 29 (outputStyle, model, effortLevel, alwaysThinkingEnabled, verbose, teammateMode, agentPushNotifEnabled, skipDangerousModePermissionPrompt, skillListingBudgetFraction, enableArtifact, env.CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS, env.CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION, env.PONYTAIL_DEFAULT_MODE, modelSettings.gpt-6.3-astra, modelSettings.gpt-6-astra, modelSettings.gpt
attempt 1: ✅ Plugins: installed frontend-design@claude-plugins-official, notion@claude-plugins-official, dropbox@claude-plugins-official, google-cloud-storage@claude-plugins-official, skill-creator@claude-plugins-official, understand-anything@understand-anything, ponytail@ironclaude, typesafe@ironclaude
attempt 1: skill-creator@claude-plugins-official in installed_plugins.json: True
skill files: ['.claude/plugins/cache/claude-plugins-official/skill-creator/c9308d8f85c0/skills/skill-creator/SKILL.md', '.claude/plugins/marketplaces/claude-plugins-official/plugins/skill-creator/skills/skill-creator/SKILL.md']
exit code: 0

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-064802/artifacts/t1-temp-home-trial.py (full contents):
"""Try the shipped plugin step against a new temporary home, never the real one."""

import json
import os
import pathlib
import tempfile

from superclaude.cli import install_user_setup as setup

PLUGIN = "skill-creator@claude-plugins-official"
real = pathlib.Path(os.environ["HOME"]).resolve()
home = pathlib.Path(tempfile.mkdtemp(prefix="skill-creator-home-")).resolve()
assert home != real and real not in home.parents, "temporary home required"
redirects = sorted(k for k in os.environ if k.startswith("CLAUDE") and ("DIR" in k or "PLUGIN" in k))
print("temporary home:", home)
print("folder settings in the environment:", redirects or "none")


def landed() -> bool:
    record = home / ".claude" / "plugins" / "installed_plugins.json"
    if not record.exists():
        return False
    return PLUGIN in json.loads(record.read_text()).get("plugins", {})


print("defaults:", setup.apply_settings_defaults(home=home)[1].splitlines()[0][:400])
for attempt in (1, 2):
    print(f"attempt {attempt}:", setup.install_plugins(home=home)[1])
    print(f"attempt {attempt}: {PLUGIN} in installed_plugins.json: {landed()}")
    if landed():
        break
skill = sorted((home / ".claude" / "plugins").rglob("skill-creator/**/SKILL.md"))
print("skill files:", [str(p.relative_to(home)) for p in skill][:3])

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
