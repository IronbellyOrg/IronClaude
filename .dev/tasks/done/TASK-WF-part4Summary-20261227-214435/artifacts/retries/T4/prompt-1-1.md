e09a8c9978ba4b59a8af4b66df17429817077895
Review one task for spec compliance.

Task brief: ## Task 4: Give every git and gh start a timeout

Add a timeout to `issue_criteria._fetch_body`, `origin_repo.read_origin`, `jev_trial.store_dir` and both processes of `eval_allowed_files.extract_checkout`. An expiry is the same failure as a non-zero exit: `CriteriaError`, `ClaimError` `E-NO-ORIGIN`, `EvalRefusal` `extract-failed`. `store_dir` only gets the timeout: an expiry or a missing `git` is raised, not turned into no folder, so `_start` prints `skipped`, `_report` prints `report failed` and exits 1, and `_arm` prints `refused` and exits 1; a non-zero `git` exit still gives no folder (F1). `extract_checkout` leaves no process running and no partial folder (C-0858).

Acceptance criteria:
- Each of the three besides `store_dir` answers a hanging or expired call with its own failure and no traceback; `report` exits 1 with a hanging fake `git` and with no `git` (F1). The hanging-call tests fail without the change.
- `uv run pytest tests/skills -q -k "issue_criteria or repo_resolution or jev or allowed_files"` passes.
- `extract_checkout` with a hanging fake `git` ends with `extract-failed`, the fake process is killed and no partial folder is left (F6).
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py:159


AC ids in order:
T4.AC1: Each of the three besides `store_dir` answers a hanging or expired call with its own failure and no traceback; `report` exits 1 with a hanging fake `git` and with no `git` (F1). The hanging-call tests fail without the change.
T4.AC2: `uv run pytest tests/skills -q -k "issue_criteria or repo_resolution or jev or allowed_files"` passes.
T4.AC3: `extract_checkout` with a hanging fake `git` ends with `extract-failed`, the fake process is killed and no partial folder is left (F6).
T4.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py:159

Coordinator instruction given during the build; it overrides the task text where they differ: [coordinator] Part 4 approved; the exact line is in your orchestration messages. In the build: a link pointing to nothing is replaced. The task is still yours.
Global constraints: 

- One pull request for this part; no follow-up issues.
- Not a task (F7): after `/sc:implement` and the checks, commit the change, fill the `<commit>` slots, and open the pull request with `/sc:pr-submit --monitor 3` against `integration` with `--repo IronbellyOrg/IronClaude`.
- Do not weaken any guard or check. Do not edit an existing test to make a change pass, except to add cases, and to raise the frozen-file count in `test_allowed_files_eval.py` from 7 to 8 (F2).
- `issue_criteria.py`, `precedent_lookup.py` and `origin_repo.py` stay on the standard library only: they import no sibling script.
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Do not run the formatter on `eval_allowed_files.py`. Do not edit `refs/estimate.md`.
- Change no stop code, output key or command line of a script unless its task says so.
- Scripts named below are under `src/superclaude/skills/sc-issue-protocol/scripts/`.


Start sha: e09a8c9978ba4b59a8af4b66df17429817077895
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
index f73f40eaa7..9e79f7ef63 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
@@ -104,6 +104,7 @@ SKILL_FILES = (
     "scripts/atomic_file.py",
 )
 COPY_PIN = ("copy", "byte-copy-pin")
+EXTRACT_TIMEOUT = 600.0  # seconds for each process
 STAGES = ("inputs", "gold")
 KNOWN_LIMIT = (
     "Known limit: the eval runs each model as a headless main session that holds Read, "
@@ -1024,8 +1025,12 @@ def extract_checkout(commit: str, dest: Path, repo: Path) -> None:
             ["tar", "-x", "--exclude=.claude", "-C", str(dest)],
             stdin=archive.stdout,
             check=False,
+            timeout=EXTRACT_TIMEOUT,
         )
-    except OSError as exc:
+        archive.stdout.close()
+        archive.wait(timeout=EXTRACT_TIMEOUT)
+    except (OSError, subprocess.TimeoutExpired) as exc:
+        archive.kill()
         shutil.rmtree(dest, ignore_errors=True)
         raise EvalRefusal(f"extract-failed:{commit[:12]}") from exc
     finally:
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
index 331b6b9d4a..1684bacf53 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
@@ -54,6 +54,7 @@ import sys
 import tempfile
 from pathlib import Path
 
+GH_TIMEOUT = 120.0  # seconds; an expiry is a failed read
 _REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
 EXIT_BAD_INPUT = 2
 EXIT_INTEGRITY = 3
@@ -509,7 +510,10 @@ def _fetch_body(repo: str, number: int) -> str:
             encoding="utf-8",
             errors="replace",
             check=False,
+            timeout=GH_TIMEOUT,
         )
+    except subprocess.TimeoutExpired as exc:
+        raise CriteriaError(EXIT_BAD_INPUT, "gh issue view timed out") from exc
     except OSError as exc:
         raise CriteriaError(EXIT_BAD_INPUT, f"gh could not run: {exc}") from exc
     if result.returncode != 0:
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
index 46026408a5..5d09dc776a 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
@@ -52,6 +52,7 @@ ISSUE_URL = f"https://github.com/{REPO}/issues/"
 MODEL = "jev-1.14.0"
 LIMIT = 0.23
 TARGET = 20
+GIT_TIMEOUT = 30.0  # seconds
 BATCH = 32
 FILING_TOKENS = 2_000_000  # coordinator order of 2026-12-24; was 1,000,000
 REQUEST_TOKENS = 60_000
@@ -281,13 +282,17 @@ def over_limit(bodies: list[bytes]) -> bool:
 
 
 def store_dir() -> Path | None:
-    """The trial folder of the main checkout, shared by all its worktrees."""
+    """The trial folder of the main checkout, shared by all its worktrees.
+
+    A missing or hanging ``git`` raises: an unread folder is not an empty trial.
+    """
     result = subprocess.run(
         ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
         capture_output=True,
         text=True,
         encoding="utf-8",
         errors="replace",
+        timeout=GIT_TIMEOUT,
     )
     common = Path(result.stdout.strip())
     if result.returncode != 0 or common.name != ".git":
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py b/src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py
index 8cbabbeab1..71326e3efc 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py
@@ -60,6 +60,7 @@ import sys
 
 EXIT_NO_ORIGIN = 1
 EXIT_FOREIGN_REPO = 3
+GIT_TIMEOUT = 30.0  # seconds; an expiry is no origin
 EXIT_NOT_AN_ISSUE = 4
 
 _NAME = r"[A-Za-z0-9._-]+"
@@ -163,7 +164,12 @@ def read_origin() -> str:
             encoding="utf-8",
             errors="replace",
             check=False,
+            timeout=GIT_TIMEOUT,
         )
+    except subprocess.TimeoutExpired as exc:
+        raise ClaimError(
+            "E-NO-ORIGIN", EXIT_NO_ORIGIN, "git remote get-url timed out"
+        ) from exc
     except OSError as exc:
         raise ClaimError(
             "E-NO-ORIGIN", EXIT_NO_ORIGIN, f"git could not run: {exc}"
diff --git a/tests/skills/test_issue_timeouts.py b/tests/skills/test_issue_timeouts.py
new file mode 100644
index 0000000000..59c3327e88
--- /dev/null
+++ b/tests/skills/test_issue_timeouts.py
@@ -0,0 +1,83 @@
+"""A hanging ``git`` or ``gh`` is a failure, not a wait (issue 1777, part 4)."""
+
+from __future__ import annotations
+
+import importlib.util
+import os
+import sys
+import time
+from pathlib import Path
+
+import pytest
+
+SCRIPTS = (
+    Path(__file__).resolve().parents[2]
+    / "src/superclaude/skills/sc-issue-protocol/scripts"
+)
+
+
+def load(name: str):
+    spec = importlib.util.spec_from_file_location(
+        f"_timeouts_{name}", SCRIPTS / f"{name}.py"
+    )
+    module = importlib.util.module_from_spec(spec)
+    sys.modules[spec.name] = module  # dataclasses look their module up
+    spec.loader.exec_module(module)
+    return module
+
+
+def hanging(tmp_path: Path, monkeypatch, tool: str) -> Path:
+    """Put a fake ``tool`` first on PATH that records its pid and sleeps."""
+    bin_dir = tmp_path / "bin"
+    bin_dir.mkdir()
+    pid = tmp_path / "pid"
+    fake = bin_dir / tool
+    fake.write_text(f"#!/bin/sh\necho $$ > '{pid}'\nexec sleep 20\n")
+    fake.chmod(0o755)
+    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
+    return pid
+
+
+def test_a_hanging_issue_read_is_a_failed_read(tmp_path, monkeypatch):
+    module = load("issue_criteria")
+    monkeypatch.setattr(module, "GH_TIMEOUT", 0.5)
+    hanging(tmp_path, monkeypatch, "gh")
+    with pytest.raises(module.CriteriaError, match="timed out"):
+        module._fetch_body("Acme/widgets", 1)
+
+
+def test_a_hanging_origin_read_is_no_origin(tmp_path, monkeypatch):
+    module = load("origin_repo")
+    monkeypatch.setattr(module, "GIT_TIMEOUT", 0.5)
+    hanging(tmp_path, monkeypatch, "git")
+    with pytest.raises(module.ClaimError, match="timed out"):
+        module.read_origin()
+
+
+@pytest.mark.parametrize("broken", ["hanging", "missing"])
+def test_the_trial_report_fails_when_git_cannot_answer(
+    broken, tmp_path, monkeypatch, capsys
+):
+    module = load("jev_trial")
+    monkeypatch.setattr(module, "GIT_TIMEOUT", 0.5)
+    if broken == "hanging":
+        hanging(tmp_path, monkeypatch, "git")
+    else:
+        monkeypatch.setenv("PATH", str(tmp_path))
+    assert module.main(["report"]) == 1
+    out = capsys.readouterr().out
+    assert out.startswith("report failed: error_") and "recorded" not in out
+
+
+def test_a_hanging_extract_is_killed_and_leaves_nothing(tmp_path, monkeypatch):
+    module = load("eval_allowed_files")
+    monkeypatch.setattr(module, "EXTRACT_TIMEOUT", 0.5)
+    pid = hanging(tmp_path, monkeypatch, "git")
+    started = time.monotonic()
+    with pytest.raises(module.EvalRefusal) as caught:
+        module.extract_checkout("0" * 40, tmp_path / "dest", tmp_path)
+    assert time.monotonic() - started < 10
+    assert caught.value.code.startswith("extract-failed:")
+    assert not (tmp_path / "dest").exists()
+    with pytest.raises(ProcessLookupError):
+        os.kill(int(pid.read_text()), 0)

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
