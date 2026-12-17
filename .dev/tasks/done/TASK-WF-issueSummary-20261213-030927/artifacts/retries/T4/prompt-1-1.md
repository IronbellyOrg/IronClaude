48ec89682bff8d208927ecde1e935aa55e9ae755
Review one task for spec compliance.

Task brief: 
## Task 4: Make bind_run fail open when its Orca argv is refused (item b)

Covers: REQ-1324001

`probes._orca` in `src/superclaude/cli/sweep/probes.py` raises `ValueError` from `check_orca_argv` before any process starts. Tests pin that behaviour (`tests/sweep/test_probes_allowlist.py`), and the worker-list paging code in the same file catches it for a bad cursor, so leave `_orca` and `_call` alone. The ask path reaches it only through `probes.bind_run`, and `_resolve_run` in `src/superclaude/cli/asks/commands.py` catches only `probes.BindingError`, so a refused `orchestration run-current` would escape `asks relay --check` as exit 1.

In `bind_run`, catch `ValueError` around the `_call` and raise `BindingError` with a message that starts `Orca unavailable` (never `no Run bound`, which `_resolve_run` treats as the go-ahead for the project lookup; reuse the wording of the existing unavailable branch). `_resolve_run` then returns the problem, `--check` prints it to stderr and exits 0, and `--send` prints the failed summary and exits 1. The other caller, `_build_context` in `src/superclaude/cli/sweep/commands.py`, already maps `BindingError` to its Run-ledger fallback. The broader rule "fail open on every Exception" stays guide item FU-8 and is not done here.

Acceptance criteria:
- T4.AC1: A new test in `tests/sweep/test_probes_allowlist.py` fails before the change: with `probes.ALLOWED_ORCA` patched to a tuple that lacks `("orchestration", "run-current")`, `probes.bind_run(probes.Budget())` raises `probes.BindingError` (not `ValueError`), the message starts `Orca unavailable`, and no process was started.
- T4.AC2: New tests in `tests/asks/test_run_discovery.py` (it has the `Fakes` helper and real-binding cases) show the same patch gives `asks relay --check` exit 0 with the message on stderr, and `--send` exit 1 with a `failed` summary, and the project Run lookup (`run-list`) is never called.
- T4.AC3: `tests/sweep/test_probes_allowlist.py` cases for the other `bind_run` outcomes and `tests/asks/test_sentinel_pins.py::test_run_current_stays_allowed_for_the_ask_command` still pass.

Global constraints: 
- Issue 1330 is merged (PR 1335), so the checkout root rule it set is already in the code this plan reads: `src/superclaude/cli/asks/module.py` passes `root=Path(".")` and ignores it, and a sweep payload gets `scope.root` from `_find_root(Path.cwd())` in `src/superclaude/cli/sweep/commands.py`. Do not touch the per-variable environment cleaning in `src/superclaude/cli/engine/worker.py`.
- Do not switch on `engine tick` (no crontab line, no automation change) and do not switch the ask-net automation on. No task starts a paid or live Orca session; every test uses fakes.
- Never pass Orca link flags; any pull request goes only to IronbellyOrg/IronClaude.
- The seven fixes are independent; keep each one a separate commit-sized change. A change to the retry bound (D1) or to the degraded classification (D2) is out of scope: only the owner's answer is recorded here.
- Edit only `src/superclaude/`, `tests/` and `docs/`; never stage or edit `.claude/` copies.

Start sha: 48ec89682bff8d208927ecde1e935aa55e9ae755
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index ef5c23072..7a220f993 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -481,7 +481,17 @@ def _call(budget: Budget, *args: str) -> OrcaResult:
 
 def bind_run(budget: Budget) -> str:
     """``run-current``: the bound Run id, else ``BindingError`` (commands maps it to exit 2)."""
-    result = _call(budget, "orchestration", "run-current")
+    try:
+        result = _call(budget, "orchestration", "run-current")
+    except ValueError:
+        # The allowlist refused the argv before any process started (issue 1324 item b). The ask
+        # path catches only BindingError, so a ValueError here would end `asks relay --check` with
+        # exit 1; say "Orca unavailable" (never "no Run bound") so `_resolve_run` stops and the
+        # check fails open.
+        raise BindingError(
+            "Orca unavailable (orca arguments are not allowed); "
+            "no Run binding could be established: pass --run <id>"
+        ) from None
     if result.kind == "ok" and isinstance(result.data, str):
         return result.data
     if result.kind == "no_binding":
diff --git a/tests/asks/test_run_discovery.py b/tests/asks/test_run_discovery.py
index 81410f2c6..53e8c2d9e 100644
--- a/tests/asks/test_run_discovery.py
+++ b/tests/asks/test_run_discovery.py
@@ -449,6 +449,28 @@ def test_a_failed_real_binding_call_stops_before_the_project_lookup(
     fakes.assert_nothing_scanned_or_sent()
 
 
+def test_a_refused_run_current_argv_fails_open_in_check_and_fails_the_send(
+    tmp_path, monkeypatch
+):
+    """Issue 1324 item (b): a ValueError from the probe allowlist is not an exit-1 crash."""
+    monkeypatch.setattr(
+        probes,
+        "ALLOWED_ORCA",
+        tuple(
+            t
+            for t in probes.ALLOWED_ORCA
+            if tuple(t) != ("orchestration", "run-current")
+        ),
+    )
+    fakes = Fakes(tmp_path, monkeypatch, binding="real", runs=[MATCH])
+    checked = invoke(tmp_path, "--check")
+    assert checked.exit_code == 0 and "Orca unavailable" in checked.output
+    sent = invoke(tmp_path, "--send")
+    assert "Orca unavailable" in failed_summary(sent)["reason"]
+    assert fakes.run_list_calls == []  # the project Run was never looked up
+    fakes.assert_nothing_scanned_or_sent()
+
+
 # --- the whole `--check` must fit the automation's precheck limit (review finding, PR 1274) ----
 
 
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 06d98694b..d1751f832 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -4602,3 +4602,21 @@ def test_a_row_with_an_end_and_no_start_checks_the_upper_bound_and_says_start_un
         ("unscanned", "kept copy refused: kept_at outside the dispatch window")
     ]
     assert "dispatch_ended absent" not in str(sources)
+
+
+def test_bind_run_fails_open_when_the_orca_argv_is_refused(
+    fake_run, clock, monkeypatch
+):
+    # Issue 1324 item (b): the allowlist raises ValueError before any process starts. The ask path
+    # catches only BindingError, so bind_run must turn the refusal into one that says "Orca
+    # unavailable" (never "no Run bound", which lets the project lookup go on).
+    monkeypatch.setattr(
+        probes,
+        "ALLOWED_ORCA",
+        tuple(t for t in probes.ALLOWED_ORCA if tuple(t) != RUN_CURRENT),
+    )
+    with pytest.raises(probes.BindingError) as exc:
+        probes.bind_run(probes.Budget(clock=clock))
+    assert str(exc.value).startswith("Orca unavailable")
+    assert not str(exc.value).startswith("no Run bound")
+    assert fake_run.calls == []  # no process was started


Codegraph context: index_state: fresh; checked_at: 2026-12-13T03:31:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1324; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1324. Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (context only): Callers of `probes.bind_run`: `_resolve_run` in src/superclaude/cli/asks/commands.py (catches BindingError; a message that does not start with "no Run bound" stops the lookup and `--check` exits 0), `_build_context` in src/superclaude/cli/sweep/commands.py (catches BindingError and falls back to the Run ledger); tests/sweep/test_probes_allowlist.py, tests/asks/test_run_discovery.py and tests/engine/test_zero_invocation.py (patches bind_run). `tests/sweep` and `tests/engine` (1551 tests) and `tests/asks` ran and pass. `probes._orca` and `probes._call` are unchanged, so the worker-list paging `except ValueError` at the cursor call still works. No dependent outside the touched files was found whose behaviour the change breaks.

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
