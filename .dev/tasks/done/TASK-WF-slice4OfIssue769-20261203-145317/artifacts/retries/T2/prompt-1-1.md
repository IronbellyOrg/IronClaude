2d62c68ee106fda74a51bb623e88dd07956bc0b0
Review one task for spec compliance.

Task brief: 
## Task 2: Pin the add-only-when-absent behaviour of the two keys

Depends on: Task 1

In `tests/cli/test_install_user_setup.py` add tests after `test_settings_defaults_refuse_malformed_file` (line 300) and leave every existing test unchanged. Reuse the module's `setup` import, the `_settings(home)` helper and the `_defaults()` helper, call `setup.apply_settings_defaults(home=tmp_path)` with `tmp_path` as the home, and never touch the real home. Add these tests, using `pytest.mark.parametrize` where a table fits. First, a settings file that is missing and a settings file holding `{}` both end with `skillListingBudgetFraction == 0.006` and `enableArtifact is False`; the missing-file case leaves no `settings.json.bak.*` file and the `{}` case leaves exactly one. Second, existing user values are kept: a file with `skillListingBudgetFraction: 0.01` and `enableArtifact: true` keeps both; a file with only `enableArtifact: true` keeps it and gains the fraction `0.006`; a file with only `skillListingBudgetFraction: 0.01` keeps it and gains `enableArtifact` `false`; a file with `enableArtifact: false` already present stays `false`. Third, a file holding `hooks` (a `Stop` entry), `env`, `model`, `skillOverrides` with one user entry and an unrelated custom key keeps every one of those entries equal to what was written, and a file without `skillOverrides` gains none. Fourth, idempotence: after one changing call, a second call returns `(True, "✅ Settings defaults: already present")`, the settings file bytes are identical and the list of `settings.json.bak.*` files is unchanged. Fifth, the shipped defaults hold `skillListingBudgetFraction` equal to `0.006` as a `float`, `enableArtifact` as `False` (an `is False` check) and no `skillOverrides` key. The malformed-file requirement is already covered by `test_settings_defaults_refuse_malformed_file` (it asserts the file is unchanged and the message says "left untouched"); leave it as it is.

Acceptance criteria:
- T2.AC1: `uv run pytest tests/cli/test_install_user_setup.py -q` passes and shows the existing tests plus at least 9 new cases.
- T2.AC2: A one-off check logged to `./artifacts/t2-base-defaults-check.log` shows the tests tell the base data from the new data: save the edited defaults file to `./artifacts/user_settings_defaults.edited.json`, put `git show origin/integration:src/superclaude/cli/user_settings_defaults.json` in its place, run the new tests, record that the two-key-added cases, the user-value cases that expect a gained key, the idempotence case and the shipped-defaults pin fail while the keep-existing-only cases pass, then restore the edited file and record that `cmp` against the saved copy reports no difference.
- T2.AC3: Every new test passes only a `tmp_path` home, and `git diff` for the file adds lines only below line 300 and in no existing test.
Global constraints: 
- The installer already has the merge this slice needs: `apply_settings_defaults` in `src/superclaude/cli/install_user_setup.py` (line 230) adds a top-level key only when `key not in settings`, writes one `settings.json.bak.<time>` backup and one atomic write per run, writes nothing when no key was added, and refuses a malformed or non-object file ("left untouched"). Its data is `src/superclaude/cli/user_settings_defaults.json`. So the change is data plus tests plus one doc sentence. Do not edit `src/superclaude/cli/install_user_setup.py` or `src/superclaude/cli/install_hooks.py`, and do not write a second merge routine. If a test written from the requirements fails against the unchanged code, stop and report the failure instead of changing the code.
- The source text names `src/superclaude/cli/install_hooks.py`, `tests/unit/test_cli_install.py` and `tests/cli/test_install_hooks.py`; the code found in Wave 1 puts the plain-key merge in `install_user_setup.py`, so the new tests go in `tests/cli/test_install_user_setup.py`. `tests/unit/test_cli_install.py` and `tests/cli/test_install_hooks.py` still run in the gates unchanged.
- Edit only `src/superclaude/cli/user_settings_defaults.json`, `tests/cli/test_install_user_setup.py` and `docs/getting-started/installation.md`. Do not touch `src/superclaude/hooks`, agents, the project `CLAUDE.md`, `hooks.json`, the plugin hook registration, the Coder template or any `plugins/` file (there is no plugin copy of the defaults file). No environment switch, flag or `skillOverrides` key is added.
- Every test and every live step uses a temporary `HOME` and never the real `~/.claude`. Run Python only through `uv run`. Any live Claude session uses Sonnet, never Opus.
- Do not stage anything under `.claude/` (edit `src/`, then `make sync-dev`).
- Work on branch `ironbelly/issue-769-ins4`, based on origin/integration.
Start sha: 2d62c68ee106fda74a51bb623e88dd07956bc0b0
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T14:58Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b): the task only adds tests; the code they exercise is apply_settings_defaults at src/superclaude/cli/install_user_setup.py:230 and the data in src/superclaude/cli/user_settings_defaults.json (changed by Task 1, outside this task's touched set).
Package-relative paths: "./artifacts/<file>" in the task text means ".dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/<file>" in the repository.

diff --git a/tests/cli/test_install_user_setup.py b/tests/cli/test_install_user_setup.py
index 67fea6a41..b983882b9 100644
--- a/tests/cli/test_install_user_setup.py
+++ b/tests/cli/test_install_user_setup.py
@@ -307,6 +307,107 @@ def test_settings_defaults_refuse_malformed_file(tmp_path: Path) -> None:
     assert "left untouched" in message
 
 
+# Issue 769: the two startup-size keys are added only when absent.
+_FRACTION = "skillListingBudgetFraction"
+_ARTIFACT = "enableArtifact"
+
+
+def _seed_settings(home: Path, content: dict) -> Path:
+    path = home / ".claude" / "settings.json"
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(json.dumps(content))
+    return path
+
+
+def _backups(home: Path) -> list[Path]:
+    return sorted((home / ".claude").glob("settings.json.bak.*"))
+
+
+@pytest.mark.parametrize(
+    ("existing", "backups"),
+    [(None, 0), ({}, 1)],
+    ids=["missing-file", "empty-object"],
+)
+def test_settings_defaults_add_the_two_startup_keys(
+    tmp_path: Path, existing: dict | None, backups: int
+) -> None:
+    if existing is not None:
+        _seed_settings(tmp_path, existing)
+    ok, message = setup.apply_settings_defaults(home=tmp_path)
+    assert ok, message
+    settings = _settings(tmp_path)
+    assert settings[_FRACTION] == 0.006
+    assert settings[_ARTIFACT] is False
+    assert "skillOverrides" not in settings
+    assert len(_backups(tmp_path)) == backups
+
+
+@pytest.mark.parametrize(
+    ("existing", "expected"),
+    [
+        ({_FRACTION: 0.01, _ARTIFACT: True}, {_FRACTION: 0.01, _ARTIFACT: True}),
+        ({_ARTIFACT: True}, {_FRACTION: 0.006, _ARTIFACT: True}),
+        ({_FRACTION: 0.01}, {_FRACTION: 0.01, _ARTIFACT: False}),
+        ({_ARTIFACT: False}, {_FRACTION: 0.006, _ARTIFACT: False}),
+        ({_FRACTION: 0, _ARTIFACT: None}, {_FRACTION: 0, _ARTIFACT: None}),
+    ],
+    ids=["both-kept", "only-artifact", "only-fraction", "artifact-false", "odd-values"],
+)
+def test_settings_defaults_never_change_an_existing_startup_key(
+    tmp_path: Path, existing: dict, expected: dict
+) -> None:
+    _seed_settings(tmp_path, existing)
+    ok, message = setup.apply_settings_defaults(home=tmp_path)
+    assert ok, message
+    settings = _settings(tmp_path)
+    assert {key: settings[key] for key in (_FRACTION, _ARTIFACT)} == expected
+
+
+def test_settings_defaults_keep_other_keys_and_hooks_beside_the_startup_keys(
+    tmp_path: Path,
+) -> None:
+    user = {
+        "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "mine.sh"}]}]},
+        "env": {"MY_VAR": "1"},
+        "model": "sonnet",
+        "skillOverrides": {"my-skill": "off"},
+        "customKey": {"a": [1, 2]},
+    }
+    _seed_settings(tmp_path, user)
+    ok, message = setup.apply_settings_defaults(home=tmp_path)
+    assert ok, message
+    settings = _settings(tmp_path)
+    assert settings[_FRACTION] == 0.006 and settings[_ARTIFACT] is False
+    for key, value in user.items():
+        if key == "env":  # nested maps are filled entry by entry; the user entry stays
+            assert value.items() <= settings[key].items()
+        else:
+            assert settings[key] == value
+
+
+def test_settings_defaults_second_run_changes_nothing(tmp_path: Path) -> None:
+    path = _seed_settings(tmp_path, {})
+    ok, message = setup.apply_settings_defaults(home=tmp_path)
+    assert ok, message
+    assert _settings(tmp_path)[_FRACTION] == 0.006
+    assert _settings(tmp_path)[_ARTIFACT] is False
+    content, backups = path.read_bytes(), _backups(tmp_path)
+    assert len(backups) == 1
+    assert setup.apply_settings_defaults(home=tmp_path) == (
+        True,
+        "✅ Settings defaults: already present",
+    )
+    assert path.read_bytes() == content
+    assert _backups(tmp_path) == backups
+
+
+def test_defaults_ship_the_two_startup_keys() -> None:
+    defaults = _defaults()
+    assert defaults[_FRACTION] == 0.006 and isinstance(defaults[_FRACTION], float)
+    assert defaults[_ARTIFACT] is False
+    assert "skillOverrides" not in defaults
+
+
 def test_orca_skills_skip_when_orca_is_absent(tmp_path: Path, monkeypatch) -> None:
     monkeypatch.setattr(setup.shutil, "which", lambda _name: None)
     assert setup.install_orca_skills(home=tmp_path) == (

Evidence file .dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/t2-base-defaults-check.log (the task's evidence; read it from the repository):
     1	== base data in place (git show origin/integration:src/superclaude/cli/user_settings_defaults.json)
     2	[false,false]
     3	== pytest of the 10 new cases against the base data
     4	FAILED tests/cli/test_install_user_setup.py::test_settings_defaults_add_the_two_startup_keys[missing-file]
     5	FAILED tests/cli/test_install_user_setup.py::test_settings_defaults_add_the_two_startup_keys[empty-object]
     6	FAILED tests/cli/test_install_user_setup.py::test_settings_defaults_never_change_an_existing_startup_key[only-artifact]
     7	FAILED tests/cli/test_install_user_setup.py::test_settings_defaults_never_change_an_existing_startup_key[only-fraction]
     8	FAILED tests/cli/test_install_user_setup.py::test_settings_defaults_never_change_an_existing_startup_key[artifact-false]
     9	FAILED tests/cli/test_install_user_setup.py::test_settings_defaults_keep_other_keys_and_hooks_beside_the_startup_keys
    10	FAILED tests/cli/test_install_user_setup.py::test_settings_defaults_second_run_changes_nothing
    11	FAILED tests/cli/test_install_user_setup.py::test_defaults_ship_the_two_startup_keys
    12	================== 8 failed, 2 passed, 57 deselected in 2.42s ==================
    13	== edited data restored
    14	cmp: no difference
    15	[0.006,false]
    16	== pytest of the same cases against the edited data
    17	
    18	====================== 10 passed, 57 deselected in 0.49s =======================

Saved copy .dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/user_settings_defaults.edited.json holds the edited defaults file as it was before the check.
Plain pytest run of the file after the final edit: "67 passed in 1.19s" (tests/cli/test_install_user_setup.py, 57 old plus 10 new).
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
