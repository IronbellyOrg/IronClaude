fa3ab1d97a0d86633b3221b2a5486f275094127f
Review one task for spec compliance.

Task brief: 
## Task 6: Let the paid-harness enumerator see the spread automations create call (item f)

Covers: REQ-1324001

`harness_orca_argvs` in `tests/asks/test_sentinel_pins.py` skips every `<x>.orca.call(...)` that has a starred argument, so the one `reply = self.orca.call(*argv)` in `install_real_net` (`tests/paid/harness.py`) never reaches the engine allowlist inventory in `tests/engine/test_callsite_inventory.py`. That `argv` is `net.create_args(...)` with the values after `--name`, `--precheck` and `--prompt` replaced and `--json` removed (`Orca.call` appends `--json`).

Change the enumerator so it takes an optional source path (default the real harness, so the two existing callers are unchanged). For a starred call it accepts exactly one form, `*argv` inside `install_real_net`, and adds the argv built from `net.create_args("<arg>")` with the values after `--name`, `--precheck` and `--prompt` set to `<arg>` and `--json` last; any other starred call raises an AssertionError that names the line, so a new spread call can no longer be skipped silently.

Acceptance criteria:
- T6.AC1: A new test fails before the change: the enumerated set contains an `("automations", "create", ...)` argv ending in `--json`, and a temporary harness source with a different spread call, or `*argv` in another function, makes the enumerator raise.
- T6.AC2: A new test in `tests/paid/test_harness.py` runs `install_real_net` with the fake runner already used there and checks that the argv it sends matches the enumerated create argv token for token, where `<arg>` stands for a value.
- T6.AC3: `tests/engine/test_callsite_inventory.py::test_every_harness_orca_argv_is_known_and_none_fits_a_checked_ask_policy` and `tests/asks/test_sentinel_pins.py::test_every_orca_call_of_the_paid_harness_goes_through_orca_runner` pass: the create argv is admitted by no ask policy (its name, precheck and prompt are `<arg>`, the policy has literals) and the shared runner does not reject it. The floor tuple of the second test gains `("automations", "create")`.
- T6.AC4: `uv run pytest tests/asks/test_sentinel_pins.py tests/engine/test_callsite_inventory.py tests/paid/test_harness.py -q` passes and starts no live session.

Global constraints: 
- Issue 1330 is merged (PR 1335), so the checkout root rule it set is already in the code this plan reads: `src/superclaude/cli/asks/module.py` passes `root=Path(".")` and ignores it, and a sweep payload gets `scope.root` from `_find_root(Path.cwd())` in `src/superclaude/cli/sweep/commands.py`. Do not touch the per-variable environment cleaning in `src/superclaude/cli/engine/worker.py`.
- Do not switch on `engine tick` (no crontab line, no automation change) and do not switch the ask-net automation on. No task starts a paid or live Orca session; every test uses fakes.
- Never pass Orca link flags; any pull request goes only to IronbellyOrg/IronClaude.
- The seven fixes are independent; keep each one a separate commit-sized change. A change to the retry bound (D1) or to the degraded classification (D2) is out of scope: only the owner's answer is recorded here.
- Edit only `src/superclaude/`, `tests/` and `docs/`; never stage or edit `.claude/` copies.

Start sha: fa3ab1d97a0d86633b3221b2a5486f275094127f
Diff against the start snapshot: 
diff --git a/tests/asks/test_sentinel_pins.py b/tests/asks/test_sentinel_pins.py
index bf9b778d6..1b17ef99a 100644
--- a/tests/asks/test_sentinel_pins.py
+++ b/tests/asks/test_sentinel_pins.py
@@ -42,13 +42,30 @@ def test_run_current_stays_allowed_for_the_ask_command():
     assert ("orchestration", "run-current") in probes.ALLOWED_ORCA
 
 
-def harness_orca_argvs() -> set[tuple[str, ...]]:
+def create_argv_shape() -> tuple[str, ...]:
+    """The argv ``Suite.install_real_net`` sends: ``net.create_args`` with the words it replaces
+    (workspace, name, precheck, prompt) as ``<arg>``; ``Orca.call`` puts ``--json`` last."""
+    argv = net.create_args("<arg>")
+    for flag in ("--name", "--precheck", "--prompt"):
+        argv[argv.index(flag) + 1] = "<arg>"
+    argv.remove("--json")
+    return (*argv, "--json")
+
+
+def harness_orca_argvs(path: Path = HARNESS) -> set[tuple[str, ...]]:
     """Every ``<x>.orca.call(...)`` of ``tests/paid/harness.py`` with its literal words.
 
-    A word that is not a string literal (a variable or f-string) becomes ``<arg>``. A call that
-    spreads a list (``call(*argv)``) is skipped. ``Orca.call`` adds ``--json`` last.
+    A word that is not a string literal (a variable or f-string) becomes ``<arg>``. The one call
+    that spreads a list, ``call(*argv)`` inside ``install_real_net``, is the automation create
+    argv (``create_argv_shape``); any other spread call raises ``AssertionError``, so a new one
+    cannot hide from the enumeration. ``Orca.call`` adds ``--json`` last.
     """
-    tree = ast.parse(HARNESS.read_text(encoding="utf-8"))
+    tree = ast.parse(path.read_text(encoding="utf-8"))
+    owner: dict[int, str] = {}  # walk is breadth first, so the innermost function wins
+    for fn in ast.walk(tree):
+        if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
+            for inner in ast.walk(fn):
+                owner[id(inner)] = fn.name
     found: set[tuple[str, ...]] = set()
     for node in ast.walk(tree):
         if not (
@@ -60,6 +77,19 @@ def harness_orca_argvs() -> set[tuple[str, ...]]:
         ):
             continue
         if any(isinstance(a, ast.Starred) for a in node.args):
+            only = node.args[0] if len(node.args) == 1 else None
+            if not (
+                owner.get(id(node)) == "install_real_net"
+                and isinstance(only, ast.Starred)
+                and isinstance(only.value, ast.Name)
+                and only.value.id == "argv"
+            ):
+                raise AssertionError(
+                    f"{path.name}:{node.lineno}: an orca.call that spreads a list is only "
+                    "known as `*argv` in install_real_net; spell the words out or extend "
+                    "harness_orca_argvs"
+                )
+            found.add(create_argv_shape())
             continue
         words = [
             a.value
@@ -96,6 +126,7 @@ def test_every_orca_call_of_the_paid_harness_goes_through_orca_runner(monkeypatc
         ("terminal", "read"),
         ("orchestration", "worker-list"),
         ("orchestration", "worker-show"),
+        ("automations", "create"),
         ("automations", "remove"),
         ("automations", "runs"),
         ("automations", "list"),
@@ -113,3 +144,40 @@ def test_every_orca_call_of_the_paid_harness_goes_through_orca_runner(monkeypatc
     assert len(seen) == len(argvs)
     # none is rejected, and each reaches the process starter whole, behind the binary name only
     assert seen == [["/fake/orca", *argv] for argv in sorted(argvs)]
+
+
+def test_the_enumeration_includes_the_automation_create_argv():
+    argvs = harness_orca_argvs()
+    create = create_argv_shape()
+    assert create in argvs
+    assert create[:2] == ("automations", "create") and create[-1] == "--json"
+    assert create.count("<arg>") == 4  # workspace, name, precheck, prompt
+    assert "--enabled" in create and net.TRIGGER in create
+
+
+@pytest.mark.parametrize(
+    "source",
+    [
+        # a spread call in another function
+        "class S:\n    def other(self):\n        self.orca.call(*argv)\n",
+        # a spread call in install_real_net that is not `*argv`
+        "class S:\n    def install_real_net(self):\n        self.orca.call(*self.args)\n",
+        # `*argv` plus more words
+        "class S:\n    def install_real_net(self):\n        self.orca.call('a', *argv)\n",
+    ],
+)
+def test_any_other_spread_orca_call_makes_the_enumeration_fail(tmp_path, source):
+    fake = tmp_path / "harness.py"
+    fake.write_text(source, encoding="utf-8")
+    with pytest.raises(AssertionError, match=r"harness\.py:3"):
+        harness_orca_argvs(fake)
+
+
+def test_the_starred_argv_of_install_real_net_is_the_only_spread_accepted(tmp_path):
+    fake = tmp_path / "harness.py"
+    fake.write_text(
+        "class S:\n    def install_real_net(self):\n        self.orca.call(*argv)\n",
+        encoding="utf-8",
+    )
+    found = harness_orca_argvs(fake)
+    assert create_argv_shape() in found
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index f1801ba9b..962c891b5 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -338,6 +338,32 @@ def test_the_throwaway_automation_is_created_unique_and_removed(tmp_path, monkey
     assert suite.remove_net() is True and suite.net_id is None
 
 
+def test_the_create_argv_the_harness_sends_matches_the_enumerated_one(
+    tmp_path, monkeypatch
+):
+    """``harness_orca_argvs`` lists the starred create call from ``net.create_args``; the argv
+    ``install_real_net`` really sends must equal it once the four test-only words are masked."""
+    from tests.asks.test_sentinel_pins import create_argv_shape
+
+    calls = []
+
+    def runner(args):
+        calls.append(args)
+        return 0, json.dumps({"ok": True, "result": {"automation": {"id": "auto_1"}}})
+
+    monkeypatch.setattr(harness, "orca_runner", runner)
+    suite = harness.Suite(
+        repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
+    )
+    suite.run_id, suite.worktree = "run_0123456789ab", Path("/scratch")
+    suite.install_real_net()
+    sent = next(c for c in calls if c[:2] == ["automations", "create"])
+    masked = list(sent)
+    for flag in ("--workspace", "--name", "--precheck", "--prompt"):
+        masked[masked.index(flag) + 1] = "<arg>"
+    assert tuple(masked) == create_argv_shape()
+
+
 def test_the_launch_retry_ignores_the_wrapper_warning(tmp_path):
     """A live-session screen that only says "ccsession-orca not found" must not resend the command."""
     import re


Codegraph context: index_state: fresh; checked_at: 2026-12-13T03:31:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1324; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1324. Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (context only): Dependents of harness_orca_argvs (tests/asks/test_sentinel_pins.py), not in the touched set:
- tests/engine/test_callsite_inventory.py:28 imports it; :374 test_every_harness_orca_argv_is_known_and_none_fits_a_checked_ask_policy calls it and checks no ask policy admits any argv except ("automations","list","--json"); it passes with the new create argv (run: 149 passed).
- tests/paid/harness.py install_real_net (the only starred orca.call, `self.orca.call(*argv)`) is the source the enumerator reads; not edited.
- src/superclaude/cli/asks/net.py create_args is read by create_argv_shape; not edited.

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
