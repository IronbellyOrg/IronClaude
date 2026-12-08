ea1b890770e71fdd8e44cac614becd92c2cd739c
Review one task for spec compliance.

Task brief: ## Task 3: Put the suite ledger into env_prefix and Suite.prefix

Source section 3.4 (U1-R7, DD-11). In `tests/paid/harness.py` change `env_prefix(real_home, iso_home, environ, ledger: Path | None = None)` to add `SUPERCLAUDE_ASK_LEDGER=<ledger>` to its assignments when `ledger` is given, and make `Suite.prefix()` pass `self.work / "asks.json"`. Remove any second explicit `SUPERCLAUDE_ASK_LEDGER` assignment that `Suite.net_command` makes once the prefix carries it. The bare command text in C0's prompt (`tests/paid/test_terminal_asks_real.py`) stays as it is; `suite.net_command("send")` is not used for C0. Dependents to keep working: `Suite.prefix` and `test_env_prefix_isolates_home_and_keeps_xdg` (`tests/paid/test_harness.py`); the relay shell export, `net_command` and C4's manual start then carry the ledger by construction.

Acceptance criteria:
T3.AC1: Free test (a): `env_prefix` output with a `ledger` holds `SUPERCLAUDE_ASK_LEDGER=`, and without one it is unchanged.
T3.AC2: Free test (b): for default XDG, custom XDG and an inherited wrong `SUPERCLAUDE_ASK_LEDGER`, the assignment string from `Suite.prefix()` applied to a clean environment makes `store_path()` (`src/superclaude/cli/asks/store.py`) return `work/asks.json`.
T3.AC3: Free test (c): a scan of `tests/paid/*.py` finds every literal `asks relay` only inside `relay_pass`, `precheck`, `net_command` or the C0 prompt, and each of those runs under `prefix()`. The scan builds the literal in code (for example `"asks " + "relay"`) so it does not match its own source, and skips comment lines and docstrings (the literal also appears in comments and the module docstring of `tests/paid/harness.py` and in a comment of `tests/paid/test_terminal_asks_real.py`).
T3.AC4: Free test (d): a temporary "owner" ledger file keeps its bytes while a stub `asks relay` runs under the harness environment.
T3.AC5: Free test (e): the command text from `Suite.net_command` holds exactly one `SUPERCLAUDE_ASK_LEDGER=` assignment.
T3.AC6: `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: ea1b890770e71fdd8e44cac614becd92c2cd739c
Diff against the start snapshot: 
diff --git a/tests/paid/harness.py b/tests/paid/harness.py
index c0e157b00..a7d0463bf 100644
--- a/tests/paid/harness.py
+++ b/tests/paid/harness.py
@@ -153,8 +153,17 @@ class Orca:
         return result if isinstance(result, dict) else data
 
 
-def env_prefix(real_home: Path, iso_home: Path, environ: dict[str, str]) -> str:
-    """Shell assignments that point ``HOME`` at the isolated folder and keep the real XDG folders."""
+def env_prefix(
+    real_home: Path,
+    iso_home: Path,
+    environ: dict[str, str],
+    ledger: Path | None = None,
+) -> str:
+    """Shell assignments that point ``HOME`` at the isolated folder and keep the real XDG folders.
+
+    With ``ledger`` the ask ledger (``SUPERCLAUDE_ASK_LEDGER``) is part of the assignments too, so
+    every command that runs under the prefix reads and writes the suite's own ledger and never
+    the owner's."""
     xdg = {
         "XDG_CONFIG_HOME": ".config",
         "XDG_STATE_HOME": ".local/state",
@@ -164,6 +173,8 @@ def env_prefix(real_home: Path, iso_home: Path, environ: dict[str, str]) -> str:
     pairs = {"HOME": str(iso_home)}
     for name, default in xdg.items():
         pairs[name] = environ.get(name) or str(real_home / default)
+    if ledger is not None:
+        pairs["SUPERCLAUDE_ASK_LEDGER"] = str(ledger)
     return " ".join(f"{k}={shlex.quote(v)}" for k, v in pairs.items())
 
 
@@ -250,7 +261,9 @@ class Suite:
         return self.work / "home"
 
     def prefix(self) -> str:
-        return env_prefix(Path.home(), self.iso_home, dict(os.environ))
+        return env_prefix(
+            Path.home(), self.iso_home, dict(os.environ), self.work / "asks.json"
+        )
 
     def setup(self) -> None:
         """Worktree, overlay, installed contract, Run, coordinator and relay ticker, in that order."""
@@ -303,10 +316,7 @@ class Suite:
         self.relay_handle = self._terminal("relay")
         # The relay shell is not bound to the Run (run-use would take the Run from the coordinator
         # session); `superclaude asks relay --run <id>` names the Run instead.
-        self._shell(
-            f"export {self.prefix()} SUPERCLAUDE_ASK_LEDGER={self.work / 'asks.json'}; "
-            f"cd {shlex.quote(str(self.worktree))}"
-        )
+        self._shell(f"export {self.prefix()}; cd {shlex.quote(str(self.worktree))}")
         self.coordinator = self._claude("coordinator", COORDINATOR_MODEL, COORDINATOR_BRIEF,
                                         coordinator_terminal)  # fmt: skip
         threading.Thread(target=self._ticker, daemon=True).start()
@@ -430,7 +440,7 @@ class Suite:
     def net_command(self, verb: str) -> str:
         """The relay command the automation runs: the suite's isolated HOME, ledger and Run."""
         return (
-            f"{self.prefix()} SUPERCLAUDE_ASK_LEDGER={shlex.quote(str(self.work / 'asks.json'))} "
+            f"{self.prefix()} "
             f"uv run --project {shlex.quote(str(self.repo))} superclaude asks relay "
             f"--{verb} --run {self.run_id}"
         )
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index f0395e8ee..695ef6336 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -1047,3 +1047,130 @@ def test_a_delivery_that_is_never_acknowledged_stays_listed(tmp_path):
     )
     assert timing.unacked_deliveries(scan) == ("delivery_1",)
     assert timing.unacked_deliveries(timing.CheckScan()) == ()
+
+
+# --- the suite ledger rides in the prefix (issue 1142, Task 3) ---------------------------------
+
+LEDGER_ENV = "SUPERCLAUDE_ASK_LEDGER"
+
+
+def prefix_pairs(prefix: str) -> dict[str, str]:
+    import shlex
+
+    return dict(item.split("=", 1) for item in shlex.split(prefix))
+
+
+def test_env_prefix_adds_the_ledger_only_when_one_is_given(tmp_path):
+    env = {"XDG_STATE_HOME": "/s"}
+    without = harness.env_prefix(Path("/real"), tmp_path / "iso", env)
+    assert LEDGER_ENV not in without
+    assert without == harness.env_prefix(Path("/real"), tmp_path / "iso", env, None)
+    ledger = tmp_path / "work" / "asks.json"
+    held = harness.env_prefix(Path("/real"), tmp_path / "iso", env, ledger)
+    assert f"{LEDGER_ENV}={ledger}" in held
+    assert prefix_pairs(held)["HOME"] == str(tmp_path / "iso")
+
+
+@pytest.mark.parametrize(
+    "xdg_state, wrong_ledger",
+    [
+        (None, None),
+        ("/custom/state", None),
+        (None, "/owner/asks.json"),
+        ("/x", "/y.json"),
+    ],
+    ids=["default-xdg", "custom-xdg", "inherited-wrong-ledger", "both"],
+)
+def test_the_suite_prefix_makes_the_ledger_resolve_to_the_suite_file(
+    tmp_path, monkeypatch, xdg_state, wrong_ledger
+):
+    from superclaude.cli.asks import store
+
+    for name in (LEDGER_ENV, "XDG_STATE_HOME"):
+        monkeypatch.delenv(name, raising=False)
+    if xdg_state:
+        monkeypatch.setenv("XDG_STATE_HOME", xdg_state)
+    if wrong_ledger:
+        monkeypatch.setenv(LEDGER_ENV, wrong_ledger)
+    suite = harness.Suite(repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev")
+    pairs = prefix_pairs(suite.prefix())
+    # a clean environment that holds only the assignments of the prefix
+    for name in (LEDGER_ENV, "XDG_STATE_HOME"):
+        monkeypatch.delenv(name, raising=False)
+    for name, value in pairs.items():
+        monkeypatch.setenv(name, value)
+    assert store.store_path() == tmp_path / "asks.json"
+
+
+def test_every_literal_relay_command_lives_in_a_function_that_runs_under_the_prefix():
+    import ast
+
+    needle = "asks " + "relay"  # built here so this file never matches itself
+    allowed = {
+        "harness.py": {"relay_pass", "precheck", "net_command"},
+        "test_terminal_asks_real.py": {"test_c0_pilot"},  # the C0 sender's prompt
+    }
+    found: dict[str, set[str]] = {}
+    for path in sorted(Path(harness.__file__).parent.glob("*.py")):
+        tree = ast.parse(path.read_text(encoding="utf-8"))
+        docstrings = {
+            id(node.body[0].value)
+            for node in ast.walk(tree)
+            if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef))
+            and node.body
+            and isinstance(node.body[0], ast.Expr)
+            and isinstance(node.body[0].value, ast.Constant)
+        }
+
+        def visit(node, owner):
+            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
+                owner = node.name
+            if (
+                isinstance(node, ast.Constant)
+                and isinstance(node.value, str)
+                and needle in node.value
+                and id(node) not in docstrings
+            ):
+                found.setdefault(path.name, set()).add(owner or "<module>")
+            for child in ast.iter_child_nodes(node):
+                visit(child, owner)
+
+        visit(tree, None)
+    for name, owners in found.items():
+        assert owners <= allowed.get(name, set()), (name, owners)
+    assert found["harness.py"] == allowed["harness.py"]
+    source = inspect.getsource(harness.Suite)
+    # the relay shell exports the prefix, `_claude` and `net_command` start from it
+    assert "export {self.prefix()}" in inspect.getsource(harness.Suite.setup)
+    assert "self.prefix()" in inspect.getsource(harness.Suite.net_command)
+    assert "self.prefix()" in inspect.getsource(harness.Suite._claude)
+    assert (
+        source.count("self._shell(") >= 2
+    )  # relay_pass and precheck use the exported shell
+
+
+def test_a_stub_relay_under_the_prefix_never_touches_the_owners_ledger(
+    tmp_path, monkeypatch
+):
+    owner = tmp_path / "owner" / "asks.json"
+    owner.parent.mkdir()
+    owner.write_bytes(b'{"version": 1, "asks": {"keep": "me"}}')
+    before = owner.read_bytes()
+    monkeypatch.setenv(
+        LEDGER_ENV, str(owner)
+    )  # the owner's ledger is what the shell inherits
+    work = tmp_path / "work"
+    work.mkdir()
+    suite = harness.Suite(repo=Path("/repo"), work=work, evidence=tmp_path / "ev")
+    stub = f"{suite.prefix()} sh -c 'printf stubbed > \"${LEDGER_ENV}\"'"
+    subprocess.run(["sh", "-c", stub], check=True)
+    assert owner.read_bytes() == before
+    assert (work / "asks.json").read_bytes() == b"stubbed"
+
+
+def test_net_command_holds_exactly_one_ledger_assignment(tmp_path):
+    suite = harness.Suite(repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev")
+    suite.run_id = "run_0123456789ab"
+    for verb in ("check", "send"):
+        assert suite.net_command(verb).count(f"{LEDGER_ENV}=") == 1
+    assert f"{LEDGER_ENV}={tmp_path / 'asks.json'}" in suite.net_command("check")


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): Dependents of the changed symbols: Suite.prefix is called by Suite._claude (tests/paid/harness.py), Suite.setup (relay shell export), Suite.net_command and tests/paid/test_terminal_asks_real.py:303 (claude_command(suite.prefix(), ...)); env_prefix is called only by Suite.prefix and tests/paid/test_harness.py. The new ledger assignment rides in every one of them; the removed second assignments were in setup and net_command only. ruff format was run over tests/paid; HEAD was already formatted.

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
