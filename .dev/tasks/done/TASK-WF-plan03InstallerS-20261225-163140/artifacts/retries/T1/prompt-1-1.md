ab2dd69e6f007bb3afb534e9a3221790c3f3e8b9
Review one task for spec compliance.

Task brief: 
## Task 1: Add the failing tests and the guard tests for the settings write

In `tests/unit/test_ccsession_tag.py`, beside the retention tests (after `test_install_sh_leaves_user_settings_alone_where_managed_settings_win`, near line 5561), add the tests below. They use the helpers already there: `SKILL_DIR`, `RETENTION`, `_allowed_env()`, `_user_settings(tmp_path, content)` and the way `test_install_sh_sets_retention_only_when_absent_or_lower` runs `install.sh` with `HOME` set to `tmp_path / "home"`. Tests that call `write_settings` directly load `retention.py` from `RETENTION` with `importlib.util.spec_from_file_location`.

New tests, named as in the Source section "Failing-first tests":

- `test_install_sh_keeps_the_original_settings_in_a_backup`: the temporary home holds a settings file without hooks and without `cleanupPeriodDays` (so the hook step and the retention step both write in one run) and an older file `settings.json.bak` with other bytes. After one run of `install.sh`: exactly one file matching `settings.json.bak.*` has the original bytes of the settings file, and `settings.json.bak` still has its own bytes.
- `test_install_sh_replaces_settings_in_one_step`: the settings file already holds `cleanupPeriodDays` 90 and no hooks; a second hard link to it is made with `os.link` before the run. After the run the settings file holds the hooks and the second link still holds the original bytes.
- `test_two_backups_in_one_second_are_both_kept`: `write_settings` is called twice on one settings file with the clock of the loaded module fixed (monkeypatch `time.gmtime` or `time.strftime` of that module so both calls get the same stamp). Afterwards there are two files matching `settings.json.bak.*`, the first equals the original bytes and the second equals the content after the first call.
- `test_install_sh_stops_when_the_backup_cannot_be_written`: the settings path in the temporary home is a link to a real settings file whose name is about 250 characters long in another temporary folder, so a stamped backup name beside it is too long for the file system. The run of `install.sh` exits non-zero, the target file has its original bytes, the output holds one line saying the settings were not changed, and the output does not hold "Install complete".

One more test, not in the Source list (F5), which fails on the unchanged code:

- `test_install_sh_stops_when_the_writer_cannot_be_loaded`: `install.sh` runs from a copy of the skill without `retention.py`, over a settings file without hooks. It exits non-zero, the settings bytes are unchanged, and the output holds the one line saying the settings were not changed and does not hold "Install complete".

Guard tests for behaviour that must stay (add each one that the file does not already have):

- `test_write_settings_keeps_a_linked_settings_file_a_link`: the settings path is a link; after `write_settings` it is still a link and its target holds the new content.
- `test_write_settings_keeps_the_file_mode`: a settings file with mode 0640 has mode 0640 afterwards.
- `test_write_settings_leaves_the_original_when_the_replace_fails`: with `os.replace` of the loaded module made to raise `OSError`, the call raises, the settings file has its original bytes and no file starting with `.settings-` is left in the folder.
- `test_install_sh_second_run_changes_nothing` (F2): after one run of `install.sh`, a second run leaves the settings bytes the same, adds no file matching `settings.json.bak.*` and prints "Already registered".

Save the output of the first run of the new tests on the unchanged code to `./artifacts/t1-failing-run.log`.

Acceptance criteria:
- The tests above (F2) exist in `tests/unit/test_ccsession_tag.py` under the names above, and each uses only a temporary home folder.
- On the unchanged code, `./artifacts/t1-failing-run.log` shows `test_install_sh_keeps_the_original_settings_in_a_backup` failing because `settings.json.bak` was overwritten or no stamped backup holds the original, `test_install_sh_replaces_settings_in_one_step` failing because the second link changed, and `test_two_backups_in_one_second_are_both_kept` failing because only one backup exists. These three are the failing-first proof.
- The same log shows `test_install_sh_stops_when_the_backup_cannot_be_written` failing; the log or the task notes say that this failure has another cause than the finding (the unchanged hook step uses a short fixed backup name and does not stop) and does not count as proof.
- The guard tests (F2) pass on the unchanged code.
- No existing test of the file is changed.

AC ids: the bullets under 'Acceptance criteria:' are T1.AC1, T1.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-163140

Global constraints: 
## Constraints

- Change only these files: `src/superclaude/skills/ccsession-tag/install.sh`, `src/superclaude/skills/ccsession-tag/retention.py` and `tests/unit/test_ccsession_tag.py`. `tests/unit/test_install_ccsession.py` is not touched (issue 1766 is changing it). The packaged installer under `src/superclaude/cli/` is not changed; `src/superclaude/cli/install_keep.py` is only read.
- Out of scope: a lock against another program that writes the settings file between the read and the replace.
- Every test runs the installer or `retention.py` with a temporary home folder under pytest's `tmp_path` (`HOME` set to it, environment from the existing `_allowed_env()` helper). No test and no hand check runs either installer against the real home folder, and nothing under the real `~/.claude/` is read or written.
- Nothing is installed on this machine: no `superclaude install`. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- `write_settings` keeps what it does today: a linked settings file stays a link and its target is updated, the file mode is kept, the new content is written to a temporary file in the same folder and moved into place with one `os.replace`, and the temporary file is removed when anything fails. The time format `%Y%m%dT%H%M%SZ` stays.
- The hook step never falls back to writing the settings file in place. A settings file that is not valid JSON, or whose top level or `hooks` value has the wrong type, is left untouched with the warnings printed today and exit 0 of that step.
- The retention step of `install.sh` (lines 176-180) keeps its rule: warn and continue.
- No existing test in `tests/unit/test_ccsession_tag.py` is removed or weakened.
- While building, run only `tests/unit/test_ccsession_tag.py` (the named tests, then the whole file). A failure in that file counts only after a re-run with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset, because the file reads the running session's settings. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: ab2dd69e6f007bb3afb534e9a3221790c3f3e8b9
Diff against the start snapshot: 
diff --git a/tests/unit/test_ccsession_tag.py b/tests/unit/test_ccsession_tag.py
index cb9e9cb58..36d44be29 100644
--- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -6,6 +6,7 @@ import ast
 import fcntl
 import gzip
 import http.server
+import importlib.util
 import json
 import os
 import pty
@@ -5560,6 +5561,161 @@ def test_install_sh_leaves_user_settings_alone_where_managed_settings_win(
     assert "managed settings file" in run.stdout
 
 
+# The hook step of install.sh writes the settings file through write_settings of
+# the installed retention.py: one-step replace, a backup under a name that is
+# never reused, and a stop (no "Install complete") when that cannot be done.
+
+
+def _retention_module():
+    spec = importlib.util.spec_from_file_location("retention_under_test", RETENTION)
+    module = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(module)
+    return module
+
+
+def _skill_copy(tmp_path: Path, *leave_out: str) -> Path:
+    copy = tmp_path / "skill-copy"
+    shutil.copytree(
+        SKILL_DIR, copy, ignore=shutil.ignore_patterns("__pycache__", *leave_out)
+    )
+    return copy
+
+
+def _install_sh(home: Path, skill: Path = SKILL_DIR):
+    return subprocess.run(
+        [str(skill / "install.sh")],
+        env={**_allowed_env(), "HOME": str(home)},
+        text=True,
+        capture_output=True,
+    )
+
+
+def test_install_sh_keeps_the_original_settings_in_a_backup(tmp_path: Path) -> None:
+    # No hooks and no cleanupPeriodDays: the hook step and the retention step
+    # both write in this one run.
+    settings = _user_settings(tmp_path, {"theme": "dark"})
+    raw = settings.read_bytes()
+    older = settings.with_name("settings.json.bak")
+    older.write_bytes(b"an older backup\n")
+    run = _install_sh(tmp_path / "home")
+    assert run.returncode == 0, run.stdout + run.stderr
+    stamped = list(settings.parent.glob("settings.json.bak.*"))
+    assert [p.read_bytes() for p in stamped].count(raw) == 1
+    assert older.read_bytes() == b"an older backup\n"
+
+
+def test_install_sh_replaces_settings_in_one_step(tmp_path: Path) -> None:
+    settings = _user_settings(tmp_path, {"cleanupPeriodDays": 90, "theme": "dark"})
+    raw = settings.read_bytes()
+    second = tmp_path / "second-link"
+    os.link(settings, second)
+    home = tmp_path / "home"
+    run = _install_sh(home, _skill_copy(tmp_path))
+    assert run.returncode == 0, run.stdout + run.stderr
+    assert "SessionStart" in json.loads(settings.read_text())["hooks"]
+    # An in-place write would have changed the other name of the same file too.
+    assert second.read_bytes() == raw
+    # Loading the installed writer leaves no bytecode cache in the installed skill.
+    installed = home / ".claude" / "skills" / "ccsession-tag"
+    assert (installed / "retention.py").is_file()
+    assert not list(installed.rglob("__pycache__"))
+
+
+def test_two_backups_in_one_second_are_both_kept(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    module = _retention_module()
+    monkeypatch.setattr(module.time, "strftime", lambda *_: "20260101T000000Z")
+    settings = _user_settings(tmp_path, {"theme": "dark"})
+    raw = settings.read_bytes()
+    module.write_settings(settings, {"theme": "dark", "step": 1})
+    after_first = settings.read_bytes()
+    module.write_settings(settings, {"theme": "dark", "step": 2})
+    backups = sorted(p.name for p in settings.parent.glob("settings.json.bak.*"))
+    assert backups == [
+        "settings.json.bak.20260101T000000Z",
+        "settings.json.bak.20260101T000000Z-2",
+    ]
+    assert settings.with_name(backups[0]).read_bytes() == raw
+    assert settings.with_name(backups[1]).read_bytes() == after_first
+
+
+def test_install_sh_stops_when_the_backup_cannot_be_written(tmp_path: Path) -> None:
+    # The real settings file has a name so long that a stamped backup name beside
+    # it is longer than the file system allows.
+    far = tmp_path / "far"
+    far.mkdir()
+    target = far / ("s" * 245 + ".json")
+    target.write_text(json.dumps({"theme": "dark"}))
+    raw = target.read_bytes()
+    settings = _user_settings(tmp_path, None)
+    settings.symlink_to(target)
+    run = _install_sh(tmp_path / "home")
+    out = run.stdout + run.stderr
+    assert run.returncode != 0, out
+    assert target.read_bytes() == raw
+    assert out.count("was not changed") == 1
+    assert "Install complete" not in out
+
+
+def test_install_sh_stops_when_the_writer_cannot_be_loaded(tmp_path: Path) -> None:
+    settings = _user_settings(tmp_path, {"theme": "dark"})
+    raw = settings.read_bytes()
+    run = _install_sh(tmp_path / "home", _skill_copy(tmp_path, "retention.py"))
+    out = run.stdout + run.stderr
+    assert run.returncode != 0, out
+    assert settings.read_bytes() == raw
+    assert out.count("was not changed") == 1
+    assert "Install complete" not in out
+
+
+def test_write_settings_keeps_a_linked_settings_file_a_link(tmp_path: Path) -> None:
+    target = tmp_path / "real-settings.json"
+    target.write_text(json.dumps({"theme": "dark"}))
+    settings = _user_settings(tmp_path, None)
+    settings.symlink_to(target)
+    _retention_module().write_settings(settings, {"theme": "light"})
+    assert settings.is_symlink()
+    assert json.loads(target.read_text()) == {"theme": "light"}
+
+
+def test_write_settings_keeps_the_file_mode(tmp_path: Path) -> None:
+    settings = _user_settings(tmp_path, {"theme": "dark"})
+    settings.chmod(0o640)
+    _retention_module().write_settings(settings, {"theme": "light"})
+    assert stat.S_IMODE(settings.stat().st_mode) == 0o640
+
+
+def test_write_settings_leaves_the_original_when_the_replace_fails(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    module = _retention_module()
+    settings = _user_settings(tmp_path, {"theme": "dark"})
+    raw = settings.read_bytes()
+
+    def refuse(*_args, **_kwargs):
+        raise OSError("replace refused")
+
+    monkeypatch.setattr(module.os, "replace", refuse)
+    with pytest.raises(OSError):
+        module.write_settings(settings, {"theme": "light"})
+    assert settings.read_bytes() == raw
+    assert not list(settings.parent.glob(".settings-*"))
+
+
+def test_install_sh_second_run_changes_nothing(tmp_path: Path) -> None:
+    home = tmp_path / "home"
+    settings = _user_settings(tmp_path, {"theme": "dark"})
+    assert _install_sh(home).returncode == 0
+    raw = settings.read_bytes()
+    backups = sorted(settings.parent.glob("settings.json.bak.*"))
+    run = _install_sh(home)
+    assert run.returncode == 0, run.stdout + run.stderr
+    assert settings.read_bytes() == raw
+    assert sorted(settings.parent.glob("settings.json.bak.*")) == backups
+    assert "Already registered" in run.stdout
+
+
 @pytest.mark.parametrize("days", [90, 365])
 def test_retention_ensure_accepts_a_managed_value_that_is_long_enough(
     tmp_path: Path, days: int

--- new untracked file .dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-163140/artifacts/t1-failing-run.log (full contents) ---
removed variables: 43
FFFFF....                                                                [100%]
=================================== FAILURES ===================================
___________ test_install_sh_keeps_the_original_settings_in_a_backup ____________
tests/unit/test_ccsession_tag.py:5603: in test_install_sh_keeps_the_original_settings_in_a_backup
    assert [p.read_bytes() for p in stamped].count(raw) == 1
E   assert 0 == 1
E    +  where 0 = <built-in method count of list object at 0x75a690258e40>(b'{\n  "theme": "dark"\n}')
E    +    where <built-in method count of list object at 0x75a690258e40> = [b'{\n  "theme": "dark",\n  "hooks": {\n    "SessionStart": [\n      {\n        "matcher": "startup|resume",\n        .../ccsession-tag/hooks/session-name.sh\\"",\n            "timeout": 5\n          }\n        ]\n      }\n    ]\n  }\n}\n'].count
________________ test_install_sh_replaces_settings_in_one_step _________________
tests/unit/test_ccsession_tag.py:5617: in test_install_sh_replaces_settings_in_one_step
    assert second.read_bytes() == raw
E   assert b'{\n  "clean...  ]\n  }\n}\n' == b'{\n  "clean...e": "dark"\n}'
E     
E     At index 46 diff: b',' != b'\n'
E     Use -v to get more diff
_________________ test_two_backups_in_one_second_are_both_kept _________________
tests/unit/test_ccsession_tag.py:5635: in test_two_backups_in_one_second_are_both_kept
    assert backups == [
E   AssertionError: assert ['settings.js...0101T000000Z'] == ['settings.js...01T000000Z-2']
E     
E     Right contains one more item: 'settings.json.bak.20260101T000000Z-2'
E     Use -v to get more diff
___________ test_install_sh_stops_when_the_backup_cannot_be_written ____________
tests/unit/test_ccsession_tag.py:5655: in test_install_sh_stops_when_the_backup_cannot_be_written
    assert run.returncode != 0, out
E   AssertionError: Installing ccsession skill
E       source: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/ccsession-tag
E       target: /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the0/home/.claude/skills/ccsession-tag
E     
E     [1/4] Copied skill folder to: /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the0/home/.claude/skills/ccsession-tag
E     
E     [2/4] Linked shell wrappers:
E           /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the0/home/.local/bin/ccsession -> /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the0/home/.claude/skills/ccsession-tag/ccsession
E           /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the0/home/.local/bin/ccsession-orca -> /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the0/home/.claude/skills/ccsession-tag/ccsession-orca
E     
E     [3/4] Created env file (edit to add your proxy/auth values):
E           /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the0/home/.claude/ccsession.env
E     
E     [4/4] Registering SessionStart, UserPromptSubmit and SessionEnd hooks:
E           Scripts:  /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the0/home/.claude/skills/ccsession-tag/hooks
E           Settings: /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the0/home/.claude/settings.json
E           Backed up existing settings to settings.json.bak
E           Registered SessionStart, UserPromptSubmit, SessionEnd hooks.
E     
E           Session retention (cleanupPeriodDays):
E           WARNING: could not update ~/.claude/settings.json: [Errno 36] File name too long: '/tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the0/far/sssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss.json.bak.20261225T163959Z'
E     
E     Install complete. The source folder (/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/ccsession-tag)
E     can now be deleted — everything self-contained under ~/.claude/ and ~/.local/bin/.
E     
E     Test with:
E       ccsession --list
E       ccsession --help
E     
E   assert 0 != 0
E    +  where 0 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/ccsession-tag/in...self-contained under ~/.claude/ and ~/.local/bin/.\n\nTest with:\n  ccsession --list\n  ccsession --help\n", stderr='').returncode
____________ test_install_sh_stops_when_the_writer_cannot_be_loaded ____________
tests/unit/test_ccsession_tag.py:5666: in test_install_sh_stops_when_the_writer_cannot_be_loaded
    assert run.returncode != 0, out
E   AssertionError: Installing ccsession skill
E       source: /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/skill-copy
E       target: /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/home/.claude/skills/ccsession-tag
E     
E     [1/4] Copied skill folder to: /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/home/.claude/skills/ccsession-tag
E     
E     [2/4] Linked shell wrappers:
E           /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/home/.local/bin/ccsession -> /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/home/.claude/skills/ccsession-tag/ccsession
E           /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/home/.local/bin/ccsession-orca -> /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/home/.claude/skills/ccsession-tag/ccsession-orca
E     
E     [3/4] Created env file (edit to add your proxy/auth values):
E           /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/home/.claude/ccsession.env
E     
E     [4/4] Registering SessionStart, UserPromptSubmit and SessionEnd hooks:
E           Scripts:  /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/home/.claude/skills/ccsession-tag/hooks
E           Settings: /tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/home/.claude/settings.json
E           Backed up existing settings to settings.json.bak
E           Registered SessionStart, UserPromptSubmit, SessionEnd hooks.
E     
E     Install complete. The source folder (/tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/skill-copy)
E     can now be deleted — everything self-contained under ~/.claude/ and ~/.local/bin/.
E     
E     Test with:
E       ccsession --list
E       ccsession --help
E     
E   assert 0 != 0
E    +  where 0 = CompletedProcess(args=['/tmp/pytest-of-coder/pytest-1340/test_install_sh_stops_when_the1/skill-copy/install.sh'], retu...self-contained under ~/.claude/ and ~/.local/bin/.\n\nTest with:\n  ccsession --list\n  ccsession --help\n', stderr='').returncode
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/unit/test_ccsession_tag.py::test_install_sh_keeps_the_original_settings_in_a_backup
FAILED tests/unit/test_ccsession_tag.py::test_install_sh_replaces_settings_in_one_step
FAILED tests/unit/test_ccsession_tag.py::test_two_backups_in_one_second_are_both_kept
FAILED tests/unit/test_ccsession_tag.py::test_install_sh_stops_when_the_backup_cannot_be_written
FAILED tests/unit/test_ccsession_tag.py::test_install_sh_stops_when_the_writer_cannot_be_loaded
5 failed, 4 passed, 560 deselected, 1 warning in 4.10s

Note on this log (run on the unchanged code, before any fix):
- The three failing-first proofs are test_install_sh_keeps_the_original_settings_in_a_backup (no stamped backup holds the original bytes), test_install_sh_replaces_settings_in_one_step (the second link changed with the in-place write) and test_two_backups_in_one_second_are_both_kept (only one backup exists).
- test_install_sh_stops_when_the_backup_cannot_be_written also fails here, but for another cause than the finding: the unchanged hook step uses the short fixed backup name next to the link and does not stop, so the install goes on to "Install complete". This failure does not count as proof.
- test_install_sh_stops_when_the_writer_cannot_be_loaded fails here because the unchanged hook step never loads the writer.
- The four guard tests pass on the unchanged code.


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
