5779d0f4af7cb371fb651aec4023a70858587754
Review one task for spec compliance.

Task brief: ## Task 4: Add the test helpers and the optional `cwd` and `check` arguments

Covers: REQ-925003

In `tests/unit/test_ccsession_tag.py`, next to `_orca_no_tty` (line 2133):
- Give `_orca_tty` (line 2106) an optional `cwd` argument (default `tmp_path / "work"`, so existing callers are unchanged) and give `_orca_no_tty` optional keyword-only `cwd` and `check` arguments (defaults `tmp_path / "work"` and `True`); `check=False` lets a test assert exit status 75: with `check=False` the helper reads `record.json` only when it exists (a refused launch never writes it) and returns the exit status along with the record (`None` when absent); with the default `check=True` the return value stays exactly as today (MF3). The existing `**extra` of `_orca_no_tty` carries environment variables, so name the new keywords in lower case and keep them out of `**extra`.
- Add `_coord_repo(tmp_path, origin, folder="Coordinator")`: makes `tmp_path/folder`, runs `git init`, and adds `origin` as the `origin` remote when given.
- Add `_seed_repo_label(tmp_path, cwd, name)`: writes the label file and a saved transcript under the list key printed by `ccsession --key` run in `cwd` (reuse the approach of `_name_key`, line 3878; never rebuild the slug by hand), with `SESSION_ID` on line 1.
- Add `_holder(*args)`: starts `[sys.executable, "-c", "import time; time.sleep(60)", *args]` so its command text holds the exact words, and returns the process; callers kill it in a `finally`.
- Add `_fake_ps(tmp_path, mode)`: writes an executable `ps` into `tmp_path/tools` (the folder `_orca_env` puts first on `PATH`) for the modes exits-1, prints-nothing and prints-rows-without-own-pid, used only by the unreadable-list cases.
- Give `_tab_runs` (line 2521) an optional `folder` argument (default `tmp_path / "work"`, so existing callers are unchanged) that sets both the recorded folder and the saved-transcript path, so the reopen test of Task 6 can record the tab in the Coordinator folder (MF6).

Acceptance criteria:
- With the defaults unchanged, the 18 callers of `_orca_no_tty` and 38 callers of `_orca_tty` (listed in `./artifacts/codegraph-grounding.md`) still pass: `uv run pytest tests/unit/test_ccsession_tag.py -k orca -q` reports no failure that was not failing before the change.
- `_coord_repo`, `_seed_repo_label`, `_holder` and `_fake_ps` each have a one-line docstring and are used by at least one test of Task 5, 6 or 7.
- The fake `ps` is written only inside `tmp_path/tools`, so no test changes the real `ps` or the real `PATH` of the test runner.
- A refused launch run through `_orca_no_tty(..., check=False)` gives exit status 75 and no `record.json` without raising `FileNotFoundError`, and the existing callers keep their return values (MF3).

AC ids (source order):
T4.AC1: With the defaults unchanged, the 18 callers of `_orca_no_tty` and 38 callers of `_orca_tty` (listed in `./artifacts/codegraph-grounding.md`) still pass: `uv run pytest tests/unit/test_ccsession_tag.py -k orca -q` reports no failure that was not failing before the change.
T4.AC2: `_coord_repo`, `_seed_repo_label`, `_holder` and `_fake_ps` each have a one-line docstring and are used by at least one test of Task 5, 6 or 7.
T4.AC3: The fake `ps` is written only inside `tmp_path/tools`, so no test changes the real `ps` or the real `PATH` of the test runner.
T4.AC4: A refused launch run through `_orca_no_tty(..., check=False)` gives exit status 75 and no `record.json` without raising `FileNotFoundError`, and the existing callers keep their return values (MF3).
Global constraints: - Owner decision (2026-12-22, chat, quoted in `./source.md` section 1): "925 - yes resume, refuse 2nd copy". Resume the saved conversation; refuse a second live copy; never fall back to an automatic name when a holder is found.
- Edit only `src/superclaude/skills/ccsession-tag/ccsession`, `src/superclaude/skills/ccsession-tag/ccsession-orca`, `src/superclaude/skills/ccsession-tag/README.md` and `tests/unit/test_ccsession_tag.py`. `src/superclaude/` is the source of truth: run `make sync-dev` afterwards and never stage a `.claude/` path.
- No lock, no new state file, no change to ccsession's own resume code (`ccsession` lines 2502-2568), no guard inside `ccsession --name`, and no change to which sessions the ordinary list shows (the session stays agent-named, so `ccsession --here --agents` shows it). The issue words Coder's check as `ccsession --here`, which hides an agent-named session, so this plan checks `ccsession --here --agents` instead; showing Coordinator launches in the ordinary list is the owner's decision, not this plan's (MF5).
- The new wrapper block must never prompt or wait: Orca fails a supervised worker whose Claude is not ready within 60 seconds (`ccsession-orca` header, lines 38-40).
- Explicit names and resume choices keep their behavior: `CCSESSION_NAME`, Claude `--name` / `-n` / `--name=`, resume options, `--session-id`, print mode, `CCSESSION_AUTOSTART=0`, no-session launches and the plain-tab reopen all stay ahead of the new default.
- Run Python through `uv run`; never `python -m` or bare `pip`.
Start sha: 5779d0f4af7cb371fb651aec4023a70858587754
Diff against the start snapshot: diff --git a/tests/unit/test_ccsession_tag.py b/tests/unit/test_ccsession_tag.py
index 8c67676a3..1b1607103 100644
--- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -22,6 +22,7 @@ import termios
 import threading
 import time
 import urllib.request
+import uuid
 from collections import Counter
 from pathlib import Path
 
@@ -2109,11 +2110,15 @@ def _orca_tty(
     keys: str | None,
     env: dict[str, str] | None = None,
     typed_ahead: str = "",
+    cwd: Path | None = None,
 ) -> tuple[str, dict]:
-    """Launch ccsession-orca on a terminal. keys=None: expect no question."""
+    """Launch ccsession-orca on a terminal. keys=None: expect no question.
+
+    cwd is the launch folder (default tmp_path / "work").
+    """
     env = env or _orca_env(tmp_path)
     proc, master = _spawn_on_pty(
-        [str(ORCA), *args], env, tmp_path / "work", typed_ahead
+        [str(ORCA), *args], env, cwd or tmp_path / "work", typed_ahead
     )
     try:
         output = ""
@@ -2130,20 +2135,95 @@ def _orca_tty(
     return output, json.loads((tmp_path / "record.json").read_text())
 
 
-def _orca_no_tty(tmp_path: Path, *args: str, **extra: str) -> tuple[str, dict]:
+def _orca_no_tty(
+    tmp_path: Path,
+    *args: str,
+    cwd: Path | None = None,
+    check: bool = True,
+    **extra: str,
+):
+    """Launch ccsession-orca with no terminal; returns (output, record).
+
+    cwd is the launch folder (default tmp_path / "work"). With check=False the
+    launch may fail: the record is None when Claude never started (a refused
+    launch writes none) and the result is (output, record, exit status).
+    """
     result = subprocess.run(
         [str(ORCA), *args],
         env=_orca_env(tmp_path, **extra),
-        cwd=tmp_path / "work",
+        cwd=cwd or tmp_path / "work",
         stdin=subprocess.DEVNULL,
         text=True,
         capture_output=True,
         timeout=60,
-        check=True,
+        check=check,
     )
-    return result.stdout + result.stderr, json.loads(
-        (tmp_path / "record.json").read_text()
+    output = result.stdout + result.stderr
+    record_file = tmp_path / "record.json"
+    if check:
+        return output, json.loads(record_file.read_text())
+    record = json.loads(record_file.read_text()) if record_file.exists() else None
+    return output, record, result.returncode
+
+
+def _repo_name() -> str:
+    """A repository name unique to this call, so tests that run side by side never share a holder name."""
+    return f"Repo{uuid.uuid4().hex[:10]}"
+
+
+def _coord_repo(
+    tmp_path: Path, origin: str | None, folder: str = "Coordinator"
+) -> Path:
+    """Make tmp_path/folder a git repository, with `origin` as its origin when given."""
+    path = tmp_path / folder
+    path.mkdir(parents=True, exist_ok=True)
+    subprocess.run(["git", "init", "-q"], cwd=path, check=True)
+    if origin:
+        subprocess.run(["git", "remote", "add", "origin", origin], cwd=path, check=True)
+    return path
+
+
+def _seed_repo_label(
+    tmp_path: Path, cwd: Path, name: str, session: str | None = None
+) -> str:
+    """Save label `name` and its transcript under the `ccsession --key` key of cwd; line 1 is `session` (default SESSION_ID), returned."""
+    session = session or SESSION_ID
+    key = subprocess.run(
+        [str(SKILL_DIR / "ccsession"), "--key"],
+        cwd=cwd,
+        env=_orca_env(tmp_path),
+        text=True,
+        capture_output=True,
+        check=True,
+    ).stdout.strip()
+    topics = tmp_path / "home" / ".claude" / "projects" / key / "topics"
+    topics.mkdir(parents=True, exist_ok=True)
+    (topics / f"{name}.txt").write_text(f"{session}\n")
+    (topics.parent / f"{session}.jsonl").write_text("{}\n")
+    return session
+
+
+def _holder(*args: str) -> subprocess.Popen:
+    """Start a process whose command text holds the given words; the caller kills it in a finally."""
+    holder = subprocess.Popen(
+        [sys.executable, "-c", "import time; time.sleep(60)", *args]
     )
+    time.sleep(0.3)  # let the process start, so the process list shows it
+    return holder
+
+
+def _fake_ps(tmp_path: Path, mode: str) -> None:
+    """Write a fake ps into tmp_path/tools: exits-1, prints-nothing or prints-rows-without-own-pid."""
+    bodies = {
+        "exits-1": "exit 1",
+        "prints-nothing": "exit 0",
+        "prints-rows-without-own-pid": "printf '    1 init\\n   22 sleep 1\\n'",
+    }
+    tools = tmp_path / "tools"
+    tools.mkdir(exist_ok=True)
+    fake = tools / "ps"
+    fake.write_text(f"#!/bin/sh\n{bodies[mode]}\n")
+    fake.chmod(0o700)
 
 
 def test_version_through_orca_keeps_stdout_clean(tmp_path: Path) -> None:
@@ -2526,14 +2606,16 @@ def _tab_runs(
     handle: str = "term_before",
     launched: bool = True,
     nested: bool = False,
+    folder: Path | None = None,
     **extra: str,
 ) -> None:
     """The hooks of the Claude Code ccsession launched in an Orca tab, reporting
-    a session; the transcript is saved as Claude Code saves it."""
+    a session; the transcript is saved as Claude Code saves it. The tab runs in
+    `folder` (default tmp_path / "work")."""
     env = _orca_env(tmp_path, ORCA_PANE_KEY=pane, ORCA_TERMINAL_HANDLE=handle, **extra)
     if launched:
         env["CCSESSION_LAUNCH_ID"] = f"{os.getpid()}.1"
-    work = (tmp_path / "work").resolve()
+    work = (folder or tmp_path / "work").resolve()
     saved = tmp_path / "home" / ".claude" / "projects" / str(work).replace("/", "-")
     saved.mkdir(parents=True, exist_ok=True)
     (saved / f"{session}.jsonl").write_text("{}\n")

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T03:48:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-925
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-925
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (codegraph rows are leads; each confirmed by Grep and Read): `_orca_no_tty` has 18 callers and `_orca_tty` 38 callers in tests/unit/test_ccsession_tag.py, all in the same file and all passing only positional and environment arguments, so the new keyword-only `cwd` and `check` (defaults unchanged) do not reach them; the 15 callers of `_tab_runs` pass `pane`, `handle`, `event`, `launched` or `nested` by keyword, so the new `folder` keyword (default unchanged) does not reach them. The existing tests were run after the change (118 launcher tests in the file's orca group). The new helpers `_coord_repo`, `_seed_repo_label`, `_holder`, `_fake_ps` and `_repo_name` have no test using them yet: the tests that use them are Tasks 5, 6 and 7 of the plan, which come after this task, so the clause "used by at least one test of Task 5, 6 or 7" is checked at the reviews of those tasks. They were exercised here by a scratch run against real launches (no holder: three-element result with the record and status 0; a live holder: status 75, record None and the two refusal lines; a fake ps that exits 1: warning and status 0; a seeded label: the launch resumed the seeded session).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/unit/test_ccsession_tag.py b/tests/unit/test_ccsession_tag.py
index 91c5ef31e..1b1607103 100644
--- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -2167,8 +2167,7 @@ def _orca_no_tty(
 
 
 def _repo_name() -> str:
-    """A repository name no other test or run shares (the holder check reads every
-    process of the user, so a fixed name would make parallel tests refuse each other)."""
+    """A repository name unique to this call, so tests that run side by side never share a holder name."""
     return f"Repo{uuid.uuid4().hex[:10]}"
 
 
@@ -2187,11 +2186,7 @@ def _coord_repo(
 def _seed_repo_label(
     tmp_path: Path, cwd: Path, name: str, session: str | None = None
 ) -> str:
-    """Save a label and its transcript under the list key `ccsession --key` prints in cwd.
-
-    SESSION_ID is on line 1 unless `session` is given (a test that may run beside
-    others passes its own unique id); the id is returned.
-    """
+    """Save label `name` and its transcript under the `ccsession --key` key of cwd; line 1 is `session` (default SESSION_ID), returned."""
     session = session or SESSION_ID
     key = subprocess.run(
         [str(SKILL_DIR / "ccsession"), "--key"],
@@ -2209,7 +2204,7 @@ def _seed_repo_label(
 
 
 def _holder(*args: str) -> subprocess.Popen:
-    """A process whose command text holds the given words; the caller kills it in a finally."""
+    """Start a process whose command text holds the given words; the caller kills it in a finally."""
     holder = subprocess.Popen(
         [sys.executable, "-c", "import time; time.sleep(60)", *args]
     )
@@ -2218,11 +2213,11 @@ def _holder(*args: str) -> subprocess.Popen:
 
 
 def _fake_ps(tmp_path: Path, mode: str) -> None:
-    """Put a fake ps first on PATH (tmp_path/tools): exits-1, prints-nothing or no-own-pid."""
+    """Write a fake ps into tmp_path/tools: exits-1, prints-nothing or prints-rows-without-own-pid."""
     bodies = {
         "exits-1": "exit 1",
         "prints-nothing": "exit 0",
-        "no-own-pid": "printf '    1 init\\n   22 sleep 1\\n'",
+        "prints-rows-without-own-pid": "printf '    1 init\\n   22 sleep 1\\n'",
     }
     tools = tmp_path / "tools"
     tools.mkdir(exist_ok=True)
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B1 ac=T4.AC2 at=tests/unit/test_ccsession_tag.py:2190 anchor=each have a one-line docstring chk=y,n,n,n family=docstring-one-line fix=cut the `_seed_repo_label` docstring to one line first=A1 origin=late: the `_seed_repo_label` docstring runs over five lines (2190-2194), against the AC wording.
F2.2 sev=blocking trigger=B4 ac=scope at=tests/unit/test_ccsession_tag.py:2222 anchor=for the modes exits-1, prints-nothing and prints-rows-without-own-pid chk=n,n,n,y family=fake-ps-mode-name fix=rename the dictionary key and the docstring text from `no-own-pid` to `prints-rows-without-own-pid` first=A1 origin=late: the third mode is keyed `no-own-pid` (2225), not the name the task gives; a later test written from the task text would raise KeyError.
Saved-probe re-check hit locations (may be empty): tests/unit/test_ccsession_tag.py:2171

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
