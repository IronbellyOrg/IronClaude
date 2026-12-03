c9a0096441a913ac2d4e7cadd6df3db6a7668433
Review one task for spec compliance.

Task brief: ## Task 4: Carry the recommendation text in the reader

Depends on: Task 2, Task 3

Gate: same as Task 3.

In `src/superclaude/cli/observe/sweepfile.py`, add `recommendation` to `SweepRowFacts` (None when the row has no `detail` or no string `recommendation`), read from `detail.recommendation` and passed through `sanitize` like every other kept string. A valid version 1 file whose rows lack `detail` still reads as OK with unknown facts and nothing in `bad_rows`. The fixture sweep file `src/superclaude/cli/observe/fixtures/sweeps/latest.json` (renamed by Task 2) gets the key on its rows. In `tests/observe/test_sweepfile.py` the key is added only to the rows of the new tests, not to the shared `orca_row` helper: the size test (near line 607, `abs(measured - 224_719) < 2_000`) measures a file built from that helper and would break otherwise.

Acceptance criteria:
- T4.AC1: `tests/observe/test_sweepfile.py` shows `recommendation` is present and sanitized in `SweepRowFacts` (control sequences in the text are stripped) and is None for a row without `detail`.
- T4.AC2: The existing reader tests (states, reasons, counts, `asks` never held, no new process use) still pass unchanged, and `uv run pytest tests/observe/test_sweepfile.py -q` passes.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, no new write path in the observer (the only new writes of this plan are the sweep's own, in Task 1: `latest.json` and the removal of its own old reports, both only directly in the default folder `<root>/.dev/sweeps`, never in a folder given by `--output` below it), and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Stable ids only: nothing is shown as a live handle to act on. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep field is never presented as an Orca field; every fact names its source.
- Fixture mode never reads the real sweep folder. The recorded release-1 screens, records and snapshots stay byte-identical unless a task names the change; the sweep line and group show only when `show_sweep` is on, as in stage 1.
- Every owner answer a task relies on is the recorded copy in `./artifacts/owner-answers.md` (Q1 = a, Q2 = yes, Q3 = yes; Q4 a scheduled job every 10 minutes with a 20-minute stale limit; Q5 the view cannot open sessions; Q6 and Q7 recommendation text and watcher state, read-only, collapsed by default; third answer: the sweep writes a fixed `latest.json` by atomic rename, the observer reads it directly without scanning the folder, and the sweep keeps one hour of timestamped history behind one constant). A task stops and reports when that record says something else.
- The code stage 1 built is on the branch this plan starts from: `src/superclaude/cli/observe/sweepfile.py`, the `sweep` field of `CycleResult`, `build_view(result, session, clock, sweep_max_age, show_sweep)` and `View.sweep_text` in `src/superclaude/cli/observe/view.py`, and the `detail` object in `src/superclaude/cli/sweep/report.py`. Read them before changing them.
- The two readings the planner made, which the owner can redirect: recommendation text is the sweep's own next-inspection sentence per rule; watcher state is the ask relay's last complete scan and its overdue flag from the sweep file.
- Release note, outside this plan: the join is checked in code (Task 5) but its runtime check, that the observer's dispatch id and the sweep's `<dispatch>` have the same text, still needs a person with Orca access; no task here runs an Orca command.
Start sha: c9a0096441a913ac2d4e7cadd6df3db6a7668433
Diff against the start snapshot: diff --git a/src/superclaude/cli/observe/fixtures/sweeps/latest.json b/src/superclaude/cli/observe/fixtures/sweeps/latest.json
index 75a63f0fb..e9c28b1f3 100644
--- a/src/superclaude/cli/observe/fixtures/sweeps/latest.json
+++ b/src/superclaude/cli/observe/fixtures/sweeps/latest.json
@@ -18,7 +18,8 @@
         "branch": "fixture/issue-1-words",
         "links": {"issue": {"number": 1, "url": "https://example.invalid/issues/1", "basis": "branch name"}},
         "dimensions": {"lifecycle": "running", "health": "ok", "result": "none"},
-        "summary": "working: fixture worker active"
+        "summary": "working: fixture worker active",
+        "recommendation": "read the worker's last transcript lines to confirm it is active"
       }
     }
   ],
diff --git a/src/superclaude/cli/observe/sweepfile.py b/src/superclaude/cli/observe/sweepfile.py
index d8de5598e..e4c85094d 100644
--- a/src/superclaude/cli/observe/sweepfile.py
+++ b/src/superclaude/cli/observe/sweepfile.py
@@ -52,6 +52,9 @@ class SweepRowFacts:
     health: str | None = None
     result: str | None = None
     summary: str | None = None
+    # The sweep's own "Next inspection" sentence for the row's rule (detail.recommendation).
+    # The observer shows it verbatim and never composes advice text of its own.
+    recommendation: str | None = None
     worktree_path: str | None = None
     branch: str | None = None
     issue_number: int | None = None
@@ -196,6 +199,7 @@ def _facts(row: dict[str, Any]) -> SweepRowFacts:
         health=_text(dims.get("health")),
         result=_text(dims.get("result")),
         summary=_text(detail.get("summary")),
+        recommendation=_text(detail.get("recommendation")),
         worktree_path=_text(detail.get("worktree_path")),
         branch=_text(detail.get("branch")),
         issue_number=number
diff --git a/tests/observe/test_sweepfile.py b/tests/observe/test_sweepfile.py
index 8a62c8d90..e9ed3ba8e 100644
--- a/tests/observe/test_sweepfile.py
+++ b/tests/observe/test_sweepfile.py
@@ -399,6 +399,7 @@ def test_facts_and_collected_end(tmp_path):
     assert got.ask_relay_scan == "2026-12-03T11:59:00Z"
     assert got.ask_relay_lapsed is False
     assert got.cut is False
+    assert got.rows["disp_0007"].recommendation is None  # the helper rows carry none
     assert got.rows["disp_0007"] == SweepRowFacts(
         cls="working",
         rule="R3",
@@ -417,6 +418,34 @@ def test_facts_and_collected_end(tmp_path):
     )
 
 
+def test_recommendation_is_kept_sanitized_and_unknown_without_a_string(tmp_path):
+    # added only to the rows of this test, not to orca_row: the size test measures a file built
+    # from that helper
+    with_text = orca_row(1)
+    with_text["detail"]["recommendation"] = f"read the {ESC}transcript{OSC} lines"
+    without_key = orca_row(2)
+    not_a_string = orca_row(3)
+    not_a_string["detail"]["recommendation"] = 5
+    no_detail = orca_row(4)
+    del no_detail["detail"]
+    put(tmp_path, NAME, doc(rows=[with_text, without_key, not_a_string, no_detail]))
+    got = read_sweep(tmp_path)
+    assert got.state == OK and got.bad_rows == 0
+    assert got.rows["disp_0001"].recommendation == "read the transcript lines"
+    for key in ("disp_0002", "disp_0003", "disp_0004"):
+        assert got.rows[key].recommendation is None, key
+    assert "\x1b" not in repr(got) and "\\x07" not in repr(got)
+
+
+def test_the_fixture_sweep_file_carries_a_recommendation():
+    folder = Path(sweepfile.__file__).parent / "fixtures" / "sweeps"
+    got = read_sweep(folder)
+    assert got.state == OK
+    assert got.rows["disp_fixture_0001"].recommendation == (
+        "read the worker's last transcript lines to confirm it is active"
+    )
+
+
 @pytest.mark.parametrize(
     ("text", "expected"),
     [

Codegraph context
index_state: unlisted (the codegraph MCP server was disconnected) | checked_at: 2026-12-03T21:55:47Z | worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706 | projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-706
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents of `SweepRowFacts` and `_facts`: `superclaude.cli.observe.view` reads some fields of `SweepRowFacts` (not changed; a defaulted new field breaks no construction site, `SweepRowFacts(` is constructed only in `_facts` and in tests/observe/test_sweepfile.py).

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
