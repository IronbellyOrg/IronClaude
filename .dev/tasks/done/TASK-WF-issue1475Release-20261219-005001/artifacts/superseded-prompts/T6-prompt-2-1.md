e982f3c1bd530929b970bd3ea831188ca39242a5
Review one task for spec compliance.

Task brief:
## Task 6: Test the runner behaviours and register the script

Create `tests/skills/test_release_testing_run_test.py` (a new script has no existing test file that fits), using `ScratchRepo`, `FakeGh` and `random_roles` from `tests/skills/release_testing_fakes.py` and the scan script setting the `record` tests use (`RELEASE_TESTING_COMMENT_SCAN_SCRIPT`, see `tests/skills/test_release_testing_record.py` lines 66 to 82). The fixture commits tiny step files of its own under `docs/testing/release/` named as the real catalogue rows name them (a `Gnn` file and `XC-cross-cutting.md`) and a stand-in `docs/testing/release/e2e-install.sh` that makes `/tmp/rt-install.XXXXXXXX/inst/home/.local/bin/superclaude` and prints `ROOT=`, `REAL_HOME_UNCHANGED` and `RESULT: GREEN`. Three tests, one per behaviour:
- Plan: `plan` of the fixture group row prints the blocks with the four placeholders filled, lists the `[NOT RUN: 16 Nov ruling]` step and the entry with only a `reuse:` line as not run, and runs no block (a marker file the blocks would create is absent).
- Cross-cutting run: `run` of a fixture `row: C1` writes the evidence file and one output file per block; a block that echoes an environment variable the test set shows it (no `env -i`); after replacing line 1 with `RESULT C1 <sha> PASS`, `record.sh result` prints `POSTED`; and the file is refused as `bad_form` before that replacement.
- Group run: `run` of the fixture group row gives the tier blocks `HOME` and `PATH` of the stand-in install (`command -v superclaude` is under it), a function defined in a tier's first block works in its later block, the files of the test's real HOME folder are the same before and after, and the install root is removed.

Change `tests/skills/test_release_testing_protocol.py` only if one of its existing tests fails because of the new script or the edited `refs/run.md` or `SKILL.md`, and then change the script or the text first and the test last. Do not register the script in that file's `SCRIPTS` list for its own sake.

Acceptance criteria:
- T6.AC1: `uv run pytest tests/skills/test_release_testing_run_test.py -v` passes and each of the three tests fails when the behaviour it names is broken.
- T6.AC2: `uv run pytest tests/skills/ -k release_testing -q` passes in full.
- T6.AC3: The test file is under 250 lines and has no test of prose wording.
- T6.AC4: The pull request size is stated by the executor as lines added and removed, code and tests apart (read from `git diff --stat origin/integration...HEAD`).

Depends on: Task 3, Task 4

Global constraints:

- Clay's "Build small" order of 18 Dec binds this plan: reuse what exists (`step_entries`, `load_steps`, `catalogue_rows`, `origin_repo`, `make_work`, `parse_flags`, the evidence form `record.sh result` checks, and `e2e-install.sh`), copy no stage logic, and add no framework, option, configuration file, module or test the issue does not ask for.
- Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The models for shape and size are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Tests cover script behaviour only: one small test per behaviour the issue names, added to an existing test file where one fits. No test pins prose, no test per error code, no broken copy tests, no edge case matrix.
- Prose says what the session does; rules live in the script. No new rules and no new rules file about how skills are designed.
- Plain English, plain ASCII punctuation (no em or en dashes) in every changed text. A script types no branch name and no version tag (`tests/skills/test_release_testing_e2e_install.py` checks the install script for both).
- The new `CHANGELOG.md` heading under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit under `src/superclaude/` and `docs/` only, never under `.claude/`; run `make sync-dev` and `make verify-sync` afterwards.
- Only the sub-issue 7 work: the runner does not run Tier C, `GnnC` rows, row `R1` or any `[PERSON]` step, and it decides no verdict.


Start sha: e982f3c1bd530929b970bd3ea831188ca39242a5

Diff against the start snapshot (produced by: git diff <start tree> <current tree>, untracked files included, the package folder .dev/tasks and .dev/issues left out; the repository root is the current directory):
```diff
diff --git a/docs/testing/release/G01-routing-help.md b/docs/testing/release/G01-routing-help.md
index 3bdd5269f..001315a05 100644
--- a/docs/testing/release/G01-routing-help.md
+++ b/docs/testing/release/G01-routing-help.md
@@ -65,7 +65,7 @@ B=~/.claude/skills/sc-release-testing-protocol
 test -f "$B/SKILL.md"; echo "exit=$?"
 sed -n '1,4p' "$B/SKILL.md" | grep -c '^name: sc:release-testing-protocol'
 grep -c 'Skill sc:release-testing-protocol' ~/.claude/commands/sc/release-testing.md
-for f in refs/promote.md refs/run.md templates/catalogue.md templates/parent-body.md templates/test-body.md templates/record.md templates/result.md scripts/promote.sh scripts/file-tests.sh scripts/record.sh scripts/build-template.sh; do test -f "$B/$f" || echo "missing $f"; done; echo "files done"
+for f in refs/promote.md refs/run.md templates/catalogue.md templates/parent-body.md templates/test-body.md templates/record.md templates/result.md scripts/promote.sh scripts/file-tests.sh scripts/run-test.sh scripts/record.sh scripts/build-template.sh; do test -f "$B/$f" || echo "missing $f"; done; echo "files done"
 ```
 
 **Expected result:** `exit=0`, then `1`, then `1`, then `files done` with no `missing` line before it.
diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index bb9fc3788..8ee6a3d7c 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -24,9 +24,9 @@ src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:121
 src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:669
 src/superclaude/skills/sc-issue-protocol/refs/prepare.md:48
 src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:72
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:266
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:270
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:276
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:268
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:272
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:278
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:172
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:515
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:617
diff --git a/tests/skills/test_release_testing_e2e_install.py b/tests/skills/test_release_testing_e2e_install.py
index 4b042750a..16255008f 100644
--- a/tests/skills/test_release_testing_e2e_install.py
+++ b/tests/skills/test_release_testing_e2e_install.py
@@ -852,6 +852,7 @@ def test_the_installed_skill_folder_holds_common_sh_next_to_the_scripts(
         "file-tests.sh",
         "promote.sh",
         "record.sh",
+        "run-test.sh",
     ]
     for name in (
         "build-template.sh",
@@ -859,13 +860,20 @@ def test_the_installed_skill_folder_holds_common_sh_next_to_the_scripts(
         "file-tests.sh",
         "promote.sh",
         "record.sh",
+        "run-test.sh",
     ):
         syntax = subprocess.run(
             [BASH, "-n", str(scripts / name)], capture_output=True, text=True
         )
         assert syntax.returncode == 0, (name, syntax.stderr)
     # Run from the installed folder, each script loads its library and prints its own usage.
-    for name in ("build-template.sh", "file-tests.sh", "promote.sh", "record.sh"):
+    for name in (
+        "build-template.sh",
+        "file-tests.sh",
+        "promote.sh",
+        "record.sh",
+        "run-test.sh",
+    ):
         run = subprocess.run(
             [BASH, str(scripts / name)],
             capture_output=True,
diff --git a/tests/skills/test_release_testing_run_test.py b/tests/skills/test_release_testing_run_test.py
new file mode 100644
index 000000000..cf410fe8a
--- /dev/null
+++ b/tests/skills/test_release_testing_run_test.py
@@ -0,0 +1,235 @@
+"""Tests for ``scripts/run-test.sh`` of the sc-release-testing-protocol skill.
+
+Each test builds a scratch git repository (``ScratchRepo``) that also holds small step files of
+its own under ``docs/testing/release/``, named as the real catalogue names them, and runs the real
+script on the commit that holds them. The install of a group row is a stand-in ``e2e-install.sh``
+committed with the fixture. ``record.sh result`` runs against the fake ``gh``. No network.
+"""
+
+from __future__ import annotations
+
+import shutil
+import sys
+from pathlib import Path
+
+import pytest
+
+from tests.skills.release_testing_fakes import (
+    BASH,
+    FAKE_UV,
+    GIT,
+    JQ,
+    ScratchRepo,
+    random_roles,
+)
+from tests.skills.test_release_testing_record import ROW_N, SCAN_SCRIPT, arm, sub
+
+SKILL_DIR = (
+    Path(__file__).resolve().parents[2]
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-release-testing-protocol"
+)
+RUNNER = SKILL_DIR / "scripts" / "run-test.sh"
+RECORD = SKILL_DIR / "scripts" / "record.sh"
+
+pytestmark = pytest.mark.skipif(
+    GIT is None or BASH is None or JQ is None,
+    reason="git, bash and jq are all needed to run the runner",
+)
+
+STUB_INSTALL = """#!/bin/bash
+R=$(mktemp -d /tmp/rt-install.XXXXXXXX)
+mkdir -p "$R/inst/home/.local/bin" "$R/inst/shims"
+printf '#!/bin/sh\\necho candidate superclaude\\n' > "$R/inst/home/.local/bin/superclaude"
+chmod +x "$R/inst/home/.local/bin/superclaude"
+echo "ROOT=$R"; echo REAL_HOME_UNCHANGED; echo "RESULT: GREEN"
+"""
+
+GROUP_STEPS = """# G05 fixture
+
+## Steps
+
+### Tier A - smoke
+
+#### Step 1 - a helper and a write to the home
+
+**Do:**
+
+```bash
+show() { echo "home=$HOME bin=$(command -v superclaude) <R> <staging> <head> <baseline>"; }
+touch ~/probe
+```
+
+**Expected result:** nothing.
+
+#### cmd: second
+
+**Do:**
+
+```bash
+show
+touch __RAN__
+```
+
+**Expected result:** one line.
+
+#### Step 3 - pointer only
+
+**Do:**
+
+reuse: docs/testing/v5.0.0/user/D09.md Steps 4 to 15 (Do blocks)
+
+**Expected result:** a line.
+
+### Tier B - scripts
+
+#### Step 4 - headless [NOT RUN: 16 Nov ruling]
+
+**Do:**
+
+```bash
+touch __MARK__
+```
+
+**Expected result:** NOT RUN: 16 Nov ruling.
+
+#### Step 5 - own shell
+
+**Do:**
+
+```bash
+type show >/dev/null 2>&1 && echo leaked || echo own-shell
+```
+
+**Expected result:** one line.
+"""
+
+CROSS_STEPS = """# Cross-cutting
+
+## Rows
+
+#### row: C1
+
+**Do:**
+
+```bash
+echo "session=$RT_SESSION_VAR"
+cd /tmp
+```
+
+```bash
+echo "second block in $PWD"
+```
+
+**Expected result:** a line.
+"""
+
+
+class Fixture:
+    def __init__(self, tmp_path: Path) -> None:
+        r = self.r = ScratchRepo(tmp_path, random_roles())
+        uv = r.bin_dir / "uv"
+        uv.write_text(FAKE_UV, encoding="utf-8")
+        uv.chmod(0o755)
+        (tmp_path / "uv-calls.log").write_text("", encoding="utf-8")
+        r.extra_env.update(
+            {
+                "RELEASE_TESTING_COMMENT_SCAN_SCRIPT": str(SCAN_SCRIPT),
+                "FAKE_UV_LOG": str(tmp_path / "uv-calls.log"),
+                "REAL_PYTHON": sys.executable,
+            }
+        )
+        self.mark = tmp_path / "must-not-exist"  # touched by a NOT RUN step
+        self.ran = tmp_path / "ran"  # touched by a block that is in scope
+        steps = r.work / "docs" / "testing" / "release"
+        steps.mkdir(parents=True)
+        (steps / "G05-ideation-panels.md").write_text(
+            GROUP_STEPS.replace("__MARK__", str(self.mark)).replace(
+                "__RAN__", str(self.ran)
+            ),
+            encoding="utf-8",
+        )
+        (steps / "XC-cross-cutting.md").write_text(CROSS_STEPS, encoding="utf-8")
+        (steps / "e2e-install.sh").write_text(STUB_INSTALL, encoding="utf-8")
+        r.git(r.work, "add", "-A")
+        r.git(r.work, "commit", "-q", "-m", "fixture steps")
+        self.sha = r.git(r.work, "rev-parse", "HEAD")
+        self.staging = r.roles.staging
+        self.evidence = tmp_path / "evidence.md"
+
+    def runner(self, sub_cmd: str, row: str, *extra: str, env=None):
+        args = [sub_cmd, "--row", row, "--commit", self.sha, "--staging", self.staging]
+        return self.r.run(RUNNER, *args, *extra, env=env)
+
+    def run_row(self, row: str, env=None):
+        res = self.runner(
+            "run", row, "--baseline", "v5.0.0", "--file", str(self.evidence), env=env
+        )
+        assert res.code == 0, (res.stdout, res.stderr)
+        return Path(f"{self.evidence}.out")
+
+    def post(self, row: str):
+        return self.r.run(
+            RECORD,
+            "result",
+            "--row",
+            row,
+            "--file",
+            str(self.evidence),
+            "--commit",
+            self.sha,
+            *self.r.roles.args(),
+        )
+
+
+@pytest.fixture()
+def fx(tmp_path: Path) -> Fixture:
+    return Fixture(tmp_path)
+
+
+def test_plan_prints_the_filled_blocks_and_lists_what_it_does_not_run(fx):
+    res = fx.runner("plan", "G05", "--baseline", "v5.0.0")
+    assert res.code == 0, res.stderr
+    assert "<R>" not in res.stdout and "<head>" not in res.stdout
+    assert f"acme/widgets {fx.staging} {fx.sha} v5.0.0" in res.stdout
+    assert "NOT RUN: Step 4 - headless" in res.stdout
+    assert "NOT RUN BY THE RUNNER: Step 3 - pointer only" in res.stdout
+    assert not fx.ran.exists() and not fx.mark.exists()  # plan runs no block
+    assert fx.runner("plan", "G05").stdout.startswith("REFUSE need_baseline")
+
+
+def test_a_cross_cutting_run_keeps_the_session_environment_and_its_evidence_posts(fx):
+    arm(fx.r, head=fx.sha, subs=[sub(ROW_N, "C1")])
+    out = fx.run_row("C1", env={"RT_SESSION_VAR": "kept"})
+    assert "session=kept" in (out / "row-001.out").read_text()
+    assert "second block in /tmp" in (out / "row-002.out").read_text()  # one shell
+    lines = fx.evidence.read_text().splitlines()
+    assert lines[0] == f"RESULT C1 {fx.sha} {{{{VERDICT}}}}"
+    assert sum(line.startswith("cmd: ") for line in lines) == 3
+    assert fx.post("C1").stdout.startswith("REFUSE bad_form")  # no verdict yet
+    lines[0] = f"RESULT C1 {fx.sha} PASS"
+    fx.evidence.write_text("\n".join(lines) + "\n", encoding="utf-8")
+    assert fx.post("C1").stdout == f"POSTED C1 #{ROW_N} PASS {fx.sha}\n"
+
+
+def test_a_group_run_uses_the_throwaway_install_and_leaves_the_real_home(fx):
+    home = fx.r.home
+    before = sorted(p.name for p in home.rglob("*"))
+    out = fx.run_row("G05")
+    show = (out / "A-002.out").read_text()
+    install_home = show.split("home=")[1].split(" ")[0]
+    assert install_home.startswith("/tmp/rt-install.") and install_home.endswith(
+        "/inst/home"
+    )
+    assert f"bin={install_home}/.local/bin/superclaude" in show
+    assert (out / "B-001.out").read_text() == "own-shell\n"  # one shell per tier
+    assert "REAL_HOME_UNCHANGED" in (out / "install.out").read_text()
+    assert (
+        sorted(p.name for p in home.rglob("*")) == before
+        and not (home / "probe").exists()
+    )
+    assert not Path(install_home).parent.parent.exists()  # the install root is removed
+    assert fx.ran.exists() and not fx.mark.exists()  # NOT RUN steps stay unrun
+    shutil.rmtree(Path(install_home).parent.parent, ignore_errors=True)
```
Codegraph context: index_state: absent; checked_at: 2026-12-19T00:53:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1475; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1475. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: no dependents outside the touched files were found by the orchestrator beyond the ones named in the task.

Delta diff from the previous reviewed tree (empty on the first review): 
```diff
diff --git a/tests/skills/test_release_testing_run_test.py b/tests/skills/test_release_testing_run_test.py
index d189b69f9..cf410fe8a 100644
--- a/tests/skills/test_release_testing_run_test.py
+++ b/tests/skills/test_release_testing_run_test.py
@@ -70,6 +70,7 @@ touch ~/probe
 
 ```bash
 show
+touch __RAN__
 ```
 
 **Expected result:** one line.
@@ -140,11 +141,15 @@ class Fixture:
                 "REAL_PYTHON": sys.executable,
             }
         )
-        self.mark = tmp_path / "must-not-exist"
+        self.mark = tmp_path / "must-not-exist"  # touched by a NOT RUN step
+        self.ran = tmp_path / "ran"  # touched by a block that is in scope
         steps = r.work / "docs" / "testing" / "release"
         steps.mkdir(parents=True)
         (steps / "G05-ideation-panels.md").write_text(
-            GROUP_STEPS.replace("__MARK__", str(self.mark)), encoding="utf-8"
+            GROUP_STEPS.replace("__MARK__", str(self.mark)).replace(
+                "__RAN__", str(self.ran)
+            ),
+            encoding="utf-8",
         )
         (steps / "XC-cross-cutting.md").write_text(CROSS_STEPS, encoding="utf-8")
         (steps / "e2e-install.sh").write_text(STUB_INSTALL, encoding="utf-8")
@@ -191,7 +196,7 @@ def test_plan_prints_the_filled_blocks_and_lists_what_it_does_not_run(fx):
     assert f"acme/widgets {fx.staging} {fx.sha} v5.0.0" in res.stdout
     assert "NOT RUN: Step 4 - headless" in res.stdout
     assert "NOT RUN BY THE RUNNER: Step 3 - pointer only" in res.stdout
-    assert not fx.mark.exists()  # plan runs no block
+    assert not fx.ran.exists() and not fx.mark.exists()  # plan runs no block
     assert fx.runner("plan", "G05").stdout.startswith("REFUSE need_baseline")
 
 
@@ -226,5 +231,5 @@ def test_a_group_run_uses_the_throwaway_install_and_leaves_the_real_home(fx):
         and not (home / "probe").exists()
     )
     assert not Path(install_home).parent.parent.exists()  # the install root is removed
-    assert not fx.mark.exists()
+    assert fx.ran.exists() and not fx.mark.exists()  # NOT RUN steps stay unrun
     shutil.rmtree(Path(install_home).parent.parent, ignore_errors=True)
```

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T6.AC1 at=tests/skills/test_release_testing_run_test.py:194 anchor="each of the three tests fails when the behaviour it names is broken" chk=y,n,n,n family=vacuous-check fix=put the marker touch in a block of an entry that is in scope first=start origin=new: the only touch of the marker is in the NOT RUN step, so the plan test cannot fail if plan runs a block
F1.2 sev=blocking trigger=B1 ac=T6.AC2 at=./artifacts/t6-test.log:3 anchor="passes in full" chk=y,n,n,n family=ac-not-green fix=restore the file mode of build-template.sh and rerun the command named in the AC first=start origin=new: the logged run has 1 failed and is not the command the AC names
F1.3 sev=blocking trigger=B1 ac=T6.AC4 at=./artifacts/t6-test.log:1 anchor="stated by the executor as lines added and removed, code and tests apart" chk=y,n,n,n family=evidence-missing fix=add the statement to the log first=start origin=new: no statement of lines added and removed exists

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
