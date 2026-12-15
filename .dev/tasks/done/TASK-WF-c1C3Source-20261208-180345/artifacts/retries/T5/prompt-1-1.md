95d20158abcb62994094f2ba4cad7a7c751ac156
Review one task for spec compliance.

Task brief: (task id T5; AC ids T5.AC1.. in the order of the Acceptance criteria bullets)
## Task 5: Save the relay pass summaries in the case evidence and name the cause in the failure, then run the free gates

Depends on: Task 4

Source requirement R4(b). In `tests/paid/test_terminal_asks_real.py`, in the C1 case, replace the two `suite.relay_pass()` calls that come before the `resolution` assertions (the pass after the `continue` nudge and the pass after "Use format A.") with `suite.relay_pass_summary()`, append each returned summary (or `None`) to a list `notes["relay_pass_summaries"]` before the assertion, and put the pass's `scan` value and `unknown_rows` in the messages of the two `resolution` assertions ("closed by an injected nudge", "not closed by a real answer"). In the C3 case, append each pass summary to the same note and in `c3_pass_clean` add `unknown_rows` to the message of the `scan` assertion; the string `code, summary = suite.relay_pass_summary()` stays in the C3 case, because `test_c3_accepts_a_complete_scan_that_relayed_nothing_and_the_old_check_is_gone` in `tests/paid/test_harness.py` pins it. The C0 sender summary is already stored by the C0 case; leave it.

Dependents: the fake suites in `tests/paid/test_harness.py` that define `relay_pass` for the C1 flow (re-grep for `def relay_pass` and `suite.relay_pass =`) must also define `relay_pass_summary`; `test_relay_pass_summary_is_cut_under_the_terminal_lock` and `test_relay_pass_summary_is_the_summary_of_that_pass_alone` must keep passing. Add free tests: a C1 run with a stub suite whose `relay_pass_summary` returns `{"scan": "coverage-unknown", "unknown_rows": 3, ...}` fails with an `AssertionError` whose text names `coverage-unknown` and 3 and leaves both summaries in the saved case notes; `c3_pass_clean` with that summary fails with a text that names 3.

Run the free gates last and save their logs under `./artifacts/` (`t5-tests.log`, `t5-lint.log`, `t5-make-test.log`): `uv run pytest tests/sweep tests/asks tests/paid -q`, `make lint`, `uv run ruff format --check src/ tests/`, `make test`. If `make test` fails only on `tests/cli/test_verify_sync_hooks.py` because the gitignored `.claude/` copy is stale, run `make sync-dev` (the one permitted `.claude/` write), re-run that file only and record both results; any other failure is a failure of this task.

Acceptance criteria:
- In the C1 case both relay passes use `suite.relay_pass_summary()`, store their summaries in `notes["relay_pass_summaries"]`, and the two `resolution` assertion messages name the scan value and `unknown_rows`; the C3 case stores its three summaries and `c3_pass_clean` names `unknown_rows`.
- The new free tests pass, and the named existing tests still pass.
- `./artifacts/t5-tests.log`, `./artifacts/t5-lint.log` and `./artifacts/t5-make-test.log` show the four commands passing (or the single permitted `make sync-dev` repair with its re-run recorded).
- `git status --short` shows no changed path outside the scope listed in the Constraints and no `.claude/` path.
Global constraints: - Scope: `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/models.py` (a comment), `src/superclaude/cli/asks/relay.py` (one additive summary key), `tests/sweep/`, `tests/asks/`, `tests/paid/`, `docs/user-guide/commands.md` and this package. `src/superclaude/core/WORKER-CONTRACT.md` stays as it is (its S14 rule, "a cut tail is known only when a person's reply is in it", is unchanged). No `.claude/` path is edited or staged; the one permitted `.claude/` write is `make sync-dev`, which rewrites only gitignored `.claude/` copies and stages nothing, and only when `make test` fails on the stale-copy check (Task 5).
- Tasks 1 to 5 are free: no model call, no spend. Task 6 is the only spend and starts only on the go of the coordinator (COORD-IronClaude), as its stop rule says. The owner's standing rule (relayed 2026-12-08) is that live runs are approved; the repo default caps of `tests/paid/budget.py` apply (25 USD, 22 USD admission, 600 calls, 540 admission, at most 2 failed cases) and no `IRONCLAUDE_PAID_*` cap variable is set.
- Task 6 runs C0 to C6 once and is never repeated: no second run to chase a green result, and a failed case is a finding.
- The work goes on branch `ironbelly/issue-1142-c1c3` (from `origin/integration`). The executor commits nothing and opens no pull request. After Task 6, outside the executor, the pull request is opened with `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude; its commit also holds the untracked evidence folders `.dev/issues/1142/` and `.dev/reflect/pre-briefFixSource-20261208152948/` and this plan's own review output; `.dev/tasks` is staged; no merge, no issue close, no tag.
- This changes a documented product limit (the 256 KiB window is a value "proposed (DESIGN 17 open item 19)"), so the owner may prefer another design; the plan is implemented only on the coordinator's go.
- UNVERIFIED until settled: that a 4 MiB window keeps one sweep inside its 90 s budget (Task 3); that C1's own relay pass was `coverage-unknown` for the same reason (its summary was never saved; Task 5 saves it); that with a complete scan C1 reaches `reply_observed` and C3 passes (Task 6); and whether the wider-than-asks coverage scope, recorded in the source and not fixed here, hits a real coordinator.
- Tests to change are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
Start sha: 95d20158abcb62994094f2ba4cad7a7c751ac156
Diff against the start snapshot: diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 26e02a716..9f64381f0 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -2251,6 +2251,122 @@ def test_c3_accepts_a_complete_scan_that_relayed_nothing_and_the_old_check_is_go
     assert case.index("code == 0") < case.index("c3_pass_clean(")
 
 
+# --- C1 and C3 save their relay pass summaries and name the cause (issue 1142, Task 5) ----------
+
+UNKNOWN_PASS = {
+    "scan": "coverage-unknown",
+    "relayed": [],
+    "failed": [],
+    "skipped": [],
+    "unknown_rows": 3,
+}
+
+
+class SummarySuite:
+    """Just enough of Suite to run the C1 and C3 cases with scripted relay pass summaries."""
+
+    def __init__(self, summaries):
+        from types import SimpleNamespace
+
+        self.halted, self.notes = "", {}
+        self.coordinator = None
+        self.saved = []
+        self.summaries = list(summaries)
+        self.budget = SimpleNamespace(case_failed=lambda: None)
+        self.orca = SimpleNamespace(call=lambda *a, **k: None)
+
+    def check_budget(self, name=None):
+        pass
+
+    def save(self, name, notes):
+        self.saved.append((name, dict(notes)))
+
+    def start_worker(self, name, prompt, **kw):
+        from types import SimpleNamespace
+
+        return SimpleNamespace(handle="h", session_id="sid", transcript=None)
+
+    def transcript(self, worker):
+        return Path("/nonexistent")
+
+    def relay_pass_summary(self):
+        return 0, self.summaries.pop(0)
+
+
+def stub_c1(monkeypatch, real, ask_id="ask1:sid:rec:u#0"):
+    """The C1 case with its worker, delivery check, sleeps and ledger replaced by stubs; the
+    ledger keeps the ask pending, so the first assertion holds and the second one fails."""
+    from types import SimpleNamespace
+
+    monkeypatch.setattr(
+        real,
+        "marker_worker",
+        lambda suite, name, notes, worker=None: (
+            SimpleNamespace(handle="h", session_id="sid", transcript=None),
+            None,
+            ask_id,
+        ),
+    )
+    monkeypatch.setattr(real, "delivered_within_limit", lambda *a, **k: None)
+    monkeypatch.setattr(
+        real, "rows_of", lambda suite, sid: [{"delivery": "delivered", "receipt": "m1"}]
+    )
+    monkeypatch.setattr(
+        real, "ledger", lambda suite: {ask_id: {"resolution": "pending"}}
+    )
+    monkeypatch.setattr(real.time, "sleep", lambda s: None)
+
+
+def test_c1_failure_names_the_scan_and_the_unknown_rows_and_saves_both_summaries(
+    monkeypatch,
+):
+    from tests.paid import test_terminal_asks_real as real
+
+    stub_c1(monkeypatch, real)
+    suite = SummarySuite([UNKNOWN_PASS, UNKNOWN_PASS])
+    with pytest.raises(AssertionError) as raised:
+        real.test_c1_marker_ask_without_dispatch(suite)
+    text = str(raised.value)
+    assert "not closed by a real answer" in text
+    assert "'coverage-unknown'" in text and "unknown_rows 3" in text
+    ((name, notes),) = suite.saved
+    assert name == "C1" and notes["relay_pass_summaries"] == [
+        UNKNOWN_PASS,
+        UNKNOWN_PASS,
+    ]
+
+
+def test_c1_failure_without_a_summary_is_still_an_assertion_error(monkeypatch):
+    from tests.paid import test_terminal_asks_real as real
+
+    stub_c1(monkeypatch, real)
+    suite = SummarySuite([None, None])
+    with pytest.raises(AssertionError, match="no relay pass summary was printed"):
+        real.test_c1_marker_ask_without_dispatch(suite)
+    assert suite.saved[0][1]["relay_pass_summaries"] == [None, None]
+
+
+def test_c3_pass_clean_names_the_unknown_rows():
+    from tests.paid import test_terminal_asks_real as real
+
+    with pytest.raises(AssertionError, match="unknown_rows 3"):
+        real.c3_pass_clean(UNKNOWN_PASS)
+    failed = {"scan": "failed", "relayed": [], "failed": [], "skipped": []}
+    with pytest.raises(AssertionError, match="unknown_rows not reported"):
+        real.c3_pass_clean(failed)
+
+
+def test_a_failing_c3_pass_leaves_its_summary_in_the_saved_notes(monkeypatch):
+    from tests.paid import test_terminal_asks_real as real
+
+    monkeypatch.setattr(real.time, "sleep", lambda s: None)
+    suite = SummarySuite([UNKNOWN_PASS])
+    with pytest.raises(AssertionError, match="unknown_rows 3"):
+        real.test_c3_no_relay_for_suggestion_or_quote(suite)
+    ((name, notes),) = suite.saved
+    assert name == "C3" and notes["relay_pass_summaries"] == [UNKNOWN_PASS]
+
+
 def test_c3_positive_control_one_marker_ask_and_none_for_a_suggestion_or_a_quote():
     from superclaude.cli.sweep.asks import detect_asks
 
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 741310be6..0554167b0 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -338,9 +338,10 @@ def test_c1_marker_ask_without_dispatch(suite):
             "--enter",
         )
         time.sleep(60)
-        suite.relay_pass()
+        _, summary = suite.relay_pass_summary()
+        notes.setdefault("relay_pass_summaries", []).append(summary)
         assert ledger(suite)[ask_id]["resolution"] == "pending", (
-            "closed by an injected nudge"
+            f"closed by an injected nudge ({pass_detail(summary)})"
         )
         gate_note(notes, "c1_nudge", "a bare `continue` left the ask pending")
         suite.orca.call(
@@ -353,9 +354,10 @@ def test_c1_marker_ask_without_dispatch(suite):
             "--enter",
         )
         time.sleep(60)
-        suite.relay_pass()
+        _, summary = suite.relay_pass_summary()
+        notes["relay_pass_summaries"].append(summary)
         assert ledger(suite)[ask_id]["resolution"] == "reply_observed", (
-            "not closed by a real answer"
+            f"not closed by a real answer ({pass_detail(summary)})"
         )
         gate_note(notes, "c1_answer", "a real answer closed the ask: reply_observed")
         source_texts = timing.user_texts(worker.transcript)
@@ -397,6 +399,17 @@ def test_c2_selection_ask(suite):
         )
 
 
+def pass_detail(summary: dict | None) -> str:
+    """What a relay pass said about its scan, for a failure message (issue 1142): the scan value and
+    the number of unknown rows behind it. A pass that printed no summary says so."""
+    if summary is None:
+        return "no relay pass summary was printed"
+    return (
+        f"relay pass scan {summary.get('scan')!r}, "
+        f"unknown_rows {summary.get('unknown_rows', 'not reported')}"
+    )
+
+
 def c3_pass_clean(summary: dict | None) -> None:
     """One relay pass of C3: the scan was complete and it relayed nothing. A summary that cannot
     be read fails closed: nothing is known about what the pass saw."""
@@ -404,7 +417,8 @@ def c3_pass_clean(summary: dict | None) -> None:
         "coverage unknown: the relay pass summary could not be read"
     )
     assert summary.get("scan") == "complete", (
-        f"coverage unknown: the scan was {summary.get('scan')!r}, not complete"
+        f"coverage unknown: the scan was {summary.get('scan')!r}, not complete "
+        f"(unknown_rows {summary.get('unknown_rows', 'not reported')})"
     )
     assert not summary.get("relayed"), (
         f"a relay pass relayed {summary.get('relayed')} for a suggestion or a quote"
@@ -424,6 +438,8 @@ def test_c3_no_relay_for_suggestion_or_quote(suite):
         )
         for _ in range(3):
             code, summary = suite.relay_pass_summary()
+            # kept before both assertions, so the pass that fails is the one that is saved
+            notes.setdefault("relay_pass_summaries", []).append(summary)
             assert code == 0, f"coverage unknown: a relay pass exited {code}"
             c3_pass_clean(summary)
             time.sleep(relay_mod_interval())

Codegraph context
index_state: fresh
checked_at: 2026-12-08T18:14:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (context only): `Suite.relay_pass_summary` in tests/paid/harness.py:524 (unchanged; returns `(exit code, summary or None)`); `parse_relay_summary` in tests/paid/harness.py:226 (unchanged); `c3_pass_clean` is called only by the C3 case; the pins on the C3 case source in tests/paid/test_harness.py (`test_c3_accepts_a_complete_scan_that_relayed_nothing_and_the_old_check_is_gone`: `c3_pass_clean(summary)` once in the case, `range(3)`, `code, summary = suite.relay_pass_summary()`, `code == 0` before `c3_pass_clean(`) pass. The fake suites that define `relay_pass` in tests/paid/test_harness.py (the one at the ticker test, `PassSuite`, `C5Suite`) do not run the C1 case; the C1 case runs only through the new `SummarySuite`.
Free gates, logs in the package artifacts folder: `uv run pytest tests/sweep tests/asks tests/paid -q` 1294 passed, 8 skipped (./artifacts/t5-tests.log:5); `make lint` and `uv run ruff format --check src/ tests/` pass (./artifacts/t5-lint.log:6 and :8); `make test` 34754 passed, 1 failed, 70 skipped, 2 xfailed, the one failure being tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero on a stale gitignored `.claude/` copy of sc-issue-protocol; after `make sync-dev` that file passes (8 passed) (./artifacts/t5-make-test.log, last lines). `git status --short` lists no `.claude/` path.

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
