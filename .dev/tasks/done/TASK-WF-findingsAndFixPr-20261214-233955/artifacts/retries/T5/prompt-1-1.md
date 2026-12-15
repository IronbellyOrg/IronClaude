2159e7a6d83a898459f8b56e6282095f80a51d6d
Review one task for spec compliance.

Task brief: ## Task 5: Give the watcher two read policies, a read runner and a wider module allowlist

Edit `src/superclaude/cli/coord_watch/policy.py` and `src/superclaude/cli/coord_watch/module.py` (`SPEC`). Add `WATCH_READ_ORCA = Policy((("orchestration", "run-list", "--json"),))`; `WATCH_READ_GIT = Policy((("-C", "<root>", "remote", "get-url", "origin"),), {"<root>": an absolute-path pattern with no NUL})` (the arguments after `git`, as `ASK_READ_GIT` is written in `src/superclaude/cli/asks/policy.py`); `WATCH_ORCA`, one `Policy` whose templates are `WATCH_SEND.templates` plus `WATCH_READ_ORCA.templates` with the placeholders of `WATCH_SEND`; and `read_runner = checked_runner(WATCH_READ_ORCA, lambda: orca.orca_runner)` beside the existing `send_runner`. `SPEC.allowlist` becomes `Allowlist(orca=WATCH_ORCA.templates, git=WATCH_READ_GIT.templates, check_orca=partial(check, WATCH_ORCA), check_git=partial(check, WATCH_READ_GIT))`. Update the docstrings of both files: the watcher is one send argv plus two reads, no longer "the one argv". `WATCH_SEND` and `send_runner` do not change.

Acceptance criteria:
- `tests/engine/test_registry_modules.py` (`test_the_coord_watch_spec_values`) now pins `spec.allowlist.orca == WATCH_ORCA.templates` and `spec.allowlist.git == WATCH_READ_GIT.templates`.
- `tests/engine/test_zero_invocation.py` gains cases, in the style of its existing `WATCH_OK` cases: the exact `run-list` argv reaches the shared runner once through `read_runner`; each runner refuses the other's argv (the send argv through `read_runner`, the run-list argv through `send_runner`); `read_runner` refuses `orchestration run-list` with an extra flag or without `--json`, a different subcommand, and a write verb; the read runner is read at call time like `send_runner`.
- `WATCH_READ_GIT` accepts `-C /abs/path remote get-url origin` and refuses a relative root, another subcommand, an extra token and `-c` options; a test in `tests/engine/test_allowlist_asks.py` style (new `tests/engine/test_allowlist_watch.py`) shows it.
- `tests/engine/test_callsite_inventory.py`: `test_the_checked_runners_are_built_over_their_policies...` expects `built("coord_watch/policy.py")` to hold both `send_runner` and `read_runner` (F-02); Task 6 registers the lookup's process call sites.
- `uv run pytest tests/engine -q` passes.
Global constraints: 
- Keep the 90 s sweep budget and its pins unchanged: `Budget` in `src/superclaude/cli/sweep/probes.py`, `tests/sweep/test_probes_allowlist.py` (the two 90 s assertions), and `tests/engine/test_registry_modules.py` (the 190 s sum). Do not touch `QUIET_FINGERPRINT_FIELDS` or `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py`; their pin in `tests/sweep/test_watch_contract.py` stays green.
- The cutoff never drops a ledger entry that has the reason `live_worktree` or `hook_added`. The first is the owner-approved exception for a live worktree. The second is an addition that the source does not state: `add_run` in `src/superclaude/cli/sweep/ledger.py` gives a Run that was just restarted by the hook the reason `hook_added` and a fresh `added_at` but keeps its old `last_active_at`, so without the exception a restarted Run would drop. Report it as a deviation from the source text.
- The age check is the function `entry_recent` in `src/superclaude/cli/sweep/ledger.py`, not `ledger_entry_recent` in `src/superclaude/cli/sweep/scope.py` as the source note names it: `scope.py` imports only the standard library, while the check needs `STALE_TASK_DAYS` and `_as_dt` from `ledger.py` (which imports `click` and the engine modules). Report it as a deviation from the source text, with this reason.
- The source note says `observe()` takes the Run id as an argument. The plan instead leaves the Run out of `observe` and sets it in the module's `process` stage, so the payload checks still run before the Run lookup (an invalid scan stays `input_unusable` whatever the lookup says, as today) and `Observation` keeps its shape for `src/superclaude/cli/coord_watch/pending.py` and `changes.py`. Report it as a deviation from the source text, with this reason.
- A ledger entry with no usable `last_active_at` (a ledger written before this change, or a Run added by hand) is dropped only when its existing flag `stale_open_tasks_only` is true. Worker times (`worker-show`) are not part of "last active".
- The watcher's lookup of the coordinator Run adds exactly two read-only argvs to its allowlist: `orchestration run-list --json` and `git -C <root> remote get-url origin`. Nothing else is added, and the send argv of `WATCH_SEND` is unchanged. Missing, ambiguous and unreadable all end the tick with the existing token `run_mismatch`: no send, no state change.
- Existing pins change only where the design changes on purpose, and only in the files the tasks name. Tests that pin the old exactly-one-Run rule are rewritten, not deleted.
- Out of scope: the cron line, the host, X-006, switching the wake on, the 90 s budget, reading `git status` in parallel, a timing record in the report, and `/usr/local/bin/superclaude`. The documents keep saying that stage two (the wake) is not switched on.
- Use `uv run` for every Python command and `uvx ruff@0.15.20` for lint and format checks (the version CI uses).
Start sha: 2159e7a6d83a898459f8b56e6282095f80a51d6d
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_watch/module.py b/src/superclaude/cli/coord_watch/module.py
index 48bcb6d99..c10d24a81 100644
--- a/src/superclaude/cli/coord_watch/module.py
+++ b/src/superclaude/cli/coord_watch/module.py
@@ -2,7 +2,8 @@
 
 ``coord_watch`` needs the ``sweep`` module and reads its scan in process, from
 ``ctx.upstream["sweep"].payload["sweep"]``; it reads no file under the checkout and never asks for the
-current folder. Its own data is ``watch.json`` in ``ctx.state_dir`` (``state.py``).
+current folder. Its own data is ``watch.json`` in ``ctx.state_dir`` (``state.py``). It runs one send
+and two read-only lookups of the coordinator Run (``policy.py``), nothing else.
 
 The four stages:
 
@@ -41,7 +42,7 @@ from superclaude.cli.sweep.ledger import RUN_ID_RE
 from . import pending, state
 from .changes import STUCK_TICKS
 from .observation import RUN_MISMATCH, Observation, Unusable, observe
-from .policy import WATCH_SEND
+from .policy import WATCH_ORCA, WATCH_READ_GIT
 from .send import send_wake
 
 WATCH_DEGRADED = "watch_degraded"
@@ -127,8 +128,10 @@ SPEC = ModuleSpec(
     cadence_s=300.0,  # unused: a module with ``needs`` is due in the ticks where the sweep ran
     timeout_s=60.0,  # 100 (sweep) + 60 + 30 overhead = 190 s of the 240 s tick
     allowlist=Allowlist(
-        orca=WATCH_SEND.templates,
-        check_orca=functools.partial(check, WATCH_SEND),
+        orca=WATCH_ORCA.templates,
+        git=WATCH_READ_GIT.templates,
+        check_orca=functools.partial(check, WATCH_ORCA),
+        check_git=functools.partial(check, WATCH_READ_GIT),
     ),
     needs=("sweep",),
 )
diff --git a/src/superclaude/cli/coord_watch/policy.py b/src/superclaude/cli/coord_watch/policy.py
index 154146a69..a78fa2c2a 100644
--- a/src/superclaude/cli/coord_watch/policy.py
+++ b/src/superclaude/cli/coord_watch/policy.py
@@ -1,12 +1,17 @@
-"""The one argv the watcher may run (issue 1347, Task 9; DA-7).
+"""The argv the watcher may run: one send and two reads (issue 1347, Task 9; DA-7).
 
 ``WATCH_SEND`` is the single template of the wake send, checked before any process starts. A Run id is
 the only target; subject, body and payload are free text; ``--from`` is the fixed name ``coord-watch``.
 The owner's X-006 live check (the runbook, docs/developer-guide/sweep-engine-runbook.md) showed that
 Orca refuses a send from cron without ``--from``, so the template carries it.
 
-``send_runner`` checks the argv, then calls ``orca.orca_runner`` as that module names it at the
-moment of the call (so a test that patches ``ORCA_TIMEOUT_SECONDS`` or ``orca_binary_path`` lands).
+The two reads find the coordinator Run named ``COORD-<RepoName>``: ``WATCH_READ_ORCA``
+(``orchestration run-list --json``) and ``WATCH_READ_GIT`` (``git -C <root> remote get-url origin``).
+``WATCH_ORCA`` is the send plus the Orca read, the module's whole Orca allowlist.
+
+``send_runner`` and ``read_runner`` each check the argv against their own policy, then call
+``orca.orca_runner`` as that module names it at the moment of the call (so a test that patches
+``ORCA_TIMEOUT_SECONDS`` or ``orca_binary_path`` lands).
 """
 
 from __future__ import annotations
@@ -52,3 +57,20 @@ WATCH_SEND = Policy(
 )
 
 send_runner = checked_runner(WATCH_SEND, lambda: orca.orca_runner)
+
+# The watcher finds the coordinator Run itself (issue 1347, follow-up): two read-only argvs, no more.
+# ``WATCH_READ_ORCA`` lists the Runs; ``WATCH_READ_GIT`` (the arguments after ``git``) reads the origin
+# remote of the checkout, whose absolute path is the one placeholder. Neither sends or changes anything.
+WATCH_READ_ORCA = Policy((("orchestration", "run-list", "--json"),))
+WATCH_READ_GIT = Policy(
+    (("-C", "<root>", "remote", "get-url", "origin"),),
+    {"<root>": r"/[^\x00]*"},
+)
+
+# The module's whole Orca allowlist: the send plus the one read. The send placeholders are those of
+# ``WATCH_SEND``; ``read_runner`` and ``send_runner`` each check against their own, narrower policy.
+WATCH_ORCA = Policy(
+    (*WATCH_SEND.templates, *WATCH_READ_ORCA.templates), WATCH_SEND.placeholders
+)
+
+read_runner = checked_runner(WATCH_READ_ORCA, lambda: orca.orca_runner)
diff --git a/tests/engine/test_allowlist_watch.py b/tests/engine/test_allowlist_watch.py
new file mode 100644
index 000000000..636b50a4a
--- /dev/null
+++ b/tests/engine/test_allowlist_watch.py
@@ -0,0 +1,82 @@
+"""The watcher's three argv (issue 1347): one send and two reads that find the coordinator Run.
+
+``WATCH_READ_GIT`` is written as the arguments after ``git``, as the ask policy is. These tests pin
+what it accepts and refuses, and that the module's allowlist is the send plus the one Orca read.
+"""
+
+from __future__ import annotations
+
+import pytest
+
+from superclaude.cli.coord_watch import module as watch_module
+from superclaude.cli.coord_watch.policy import (
+    WATCH_FROM,
+    WATCH_ORCA,
+    WATCH_READ_GIT,
+    WATCH_READ_ORCA,
+    WATCH_SEND,
+)
+from superclaude.cli.engine.allowlist import ArgvRejected, check
+
+RUN = "run_0123456789ab"
+SEND = [
+    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
+    *("--subject", "s", "--body", "b", "--payload", "{}", "--from", WATCH_FROM),
+    "--json",
+]
+LIST = ["orchestration", "run-list", "--json"]
+
+
+def test_the_watch_orca_policy_is_the_send_plus_the_one_read():
+    assert WATCH_ORCA.templates == (*WATCH_SEND.templates, *WATCH_READ_ORCA.templates)
+    check(WATCH_ORCA, SEND)
+    check(WATCH_ORCA, LIST)
+    with pytest.raises(ArgvRejected):
+        check(WATCH_ORCA, ["orchestration", "run-current"])
+
+
+def test_the_module_allowlist_names_both_policies_and_their_checkers():
+    allowlist = watch_module.SPEC.allowlist
+    assert allowlist.orca == WATCH_ORCA.templates
+    assert allowlist.git == WATCH_READ_GIT.templates
+    allowlist.check_orca(SEND)
+    allowlist.check_orca(LIST)
+    allowlist.check_git(
+        ["-C", "/home/coder/workspaces/IronClaude", "remote", "get-url", "origin"]
+    )
+    with pytest.raises(ArgvRejected):
+        allowlist.check_git(["status"])
+
+
+@pytest.mark.parametrize(
+    "root", ["/", "/home/coder/workspaces/IronClaude", "/srv/my repo/IronClaude"]
+)
+def test_the_git_read_accepts_an_absolute_root(root):
+    check(WATCH_READ_GIT, ["-C", root, "remote", "get-url", "origin"])
+
+
+@pytest.mark.parametrize(
+    "argv",
+    [
+        ["-C", "relative/path", "remote", "get-url", "origin"],  # a relative root
+        ["-C", "", "remote", "get-url", "origin"],
+        ["-C", "/x\x00y", "remote", "get-url", "origin"],  # a NUL in the root
+        ["-C", "/x", "remote", "get-url", "upstream"],  # another remote
+        ["-C", "/x", "remote", "set-url", "origin"],  # another subcommand
+        ["-C", "/x", "remote", "get-url", "origin", "--push"],  # an extra token
+        ["-c", "core.pager=x", "-C", "/x", "remote", "get-url", "origin"],  # -c options
+        ["-C", "/x", "-c", "core.pager=x", "remote", "get-url", "origin"],
+        ["remote", "get-url", "origin"],  # no root at all
+        ["-C", "/x", "status"],
+        [],
+    ],
+)
+def test_the_git_read_refuses_anything_else(argv):
+    with pytest.raises(ArgvRejected):
+        check(WATCH_READ_GIT, argv)
+
+
+def test_the_read_orca_policy_has_one_template_and_no_send():
+    assert WATCH_READ_ORCA.templates == (("orchestration", "run-list", "--json"),)
+    with pytest.raises(ArgvRejected):
+        check(WATCH_READ_ORCA, SEND)
diff --git a/tests/engine/test_callsite_inventory.py b/tests/engine/test_callsite_inventory.py
index 6fce104ac..df12220d9 100644
--- a/tests/engine/test_callsite_inventory.py
+++ b/tests/engine/test_callsite_inventory.py
@@ -175,7 +175,10 @@ def test_the_checked_runners_are_built_over_their_policies_and_the_shared_runner
         "send_runner": "ASK_SEND",
     }
     assert built("asks/commands.py") == {"control_runner": "ASK_CONTROL"}
-    assert built("coord_watch/policy.py") == {"send_runner": "WATCH_SEND"}
+    assert built("coord_watch/policy.py") == {
+        "send_runner": "WATCH_SEND",
+        "read_runner": "WATCH_READ_ORCA",
+    }
     # no check sits inside the shared runner or the ledger code that hands it out
     for path in ("engine/orca.py", "sweep/ledger.py"):
         assert "allowlist" not in (CLI / path).read_text(encoding="utf-8"), path
diff --git a/tests/engine/test_registry_modules.py b/tests/engine/test_registry_modules.py
index 2934c06b3..2b9673a4f 100644
--- a/tests/engine/test_registry_modules.py
+++ b/tests/engine/test_registry_modules.py
@@ -4,7 +4,7 @@ from __future__ import annotations
 
 from superclaude.cli.asks import module as ask_module
 from superclaude.cli.coord_watch import module as watch_module
-from superclaude.cli.coord_watch.policy import WATCH_SEND
+from superclaude.cli.coord_watch.policy import WATCH_ORCA, WATCH_READ_GIT
 from superclaude.cli.engine import registry
 from superclaude.cli.engine.contract import ModuleSpec
 from superclaude.cli.sweep import module as sweep_module
@@ -29,8 +29,10 @@ def test_the_coord_watch_spec_values():
     spec = watch_module.SPEC
     assert (spec.trigger, spec.cadence_s, spec.timeout_s) == ("engine-tick", 300, 60.0)
     assert spec.needs == ("sweep",)
-    assert spec.allowlist.orca == WATCH_SEND.templates
-    assert spec.allowlist.git == ()
+    assert spec.allowlist.orca == WATCH_ORCA.templates  # the send plus the Run lookup
+    assert (
+        spec.allowlist.git == WATCH_READ_GIT.templates
+    )  # the origin read of the lookup
     assert spec.module == "superclaude.cli.coord_watch.module:MODULE"
 
 
diff --git a/tests/engine/test_zero_invocation.py b/tests/engine/test_zero_invocation.py
index 91e46a5d7..219e1f5eb 100644
--- a/tests/engine/test_zero_invocation.py
+++ b/tests/engine/test_zero_invocation.py
@@ -143,6 +143,67 @@ def test_the_wake_send_runner_is_read_at_call_time(monkeypatch):
     assert seen == [WATCH_OK]
 
 
+# --- the watcher's Run lookup: one read argv through its own checked runner (issue 1347) ----------
+
+WATCH_READ_OK = ["orchestration", "run-list", "--json"]
+
+
+def test_the_watcher_run_list_reaches_the_shared_runner_once_through_read_runner(
+    started,
+):
+    assert watch_policy.read_runner(WATCH_READ_OK) == (0, "{}")
+
+    assert started == [["/fake/orca", *WATCH_READ_OK]]
+
+
+def test_the_watcher_runners_refuse_each_others_argv_before_any_process_starts(
+    started,
+):
+    with pytest.raises(ArgvRejected):
+        watch_policy.read_runner(WATCH_OK)  # the send argv through the read runner
+    with pytest.raises(ArgvRejected):
+        watch_policy.send_runner(
+            WATCH_READ_OK
+        )  # the run-list argv through the send runner
+
+    assert started == []
+
+
+@pytest.mark.parametrize(
+    "argv",
+    [
+        ["orchestration", "run-list"],  # no --json
+        ["orchestration", "run-list", "--json", "--x"],  # an extra flag
+        ["orchestration", "run-list", "--json", "--include-remote"],
+        ["orchestration", "run-current", "--json"],  # another subcommand
+        ["orchestration", "worker-list", "--run", RUN, "--json"],
+        [
+            "orchestration",
+            "check",
+            "--run",
+            RUN,
+            "--json",
+        ],  # a read that marks messages read
+        ["orchestration", "run-create", "--objective", "x", "--json"],  # a write verb
+        ["worktree", "create", "--name", "x"],
+        [],
+    ],
+)
+def test_the_watcher_read_runner_refuses_anything_but_run_list(started, argv):
+    with pytest.raises(ArgvRejected):
+        watch_policy.read_runner(argv)
+
+    assert started == []
+
+
+def test_the_watcher_read_runner_is_read_at_call_time(monkeypatch):
+    seen = []
+    monkeypatch.setattr(orca, "orca_runner", lambda argv: seen.append(argv) or (0, "r"))
+
+    assert watch_policy.read_runner(WATCH_READ_OK) == (0, "r")
+    assert seen == [WATCH_READ_OK]
+
+
 def test_the_runner_is_read_at_call_time(monkeypatch):
     seen = []
     monkeypatch.setattr(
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
