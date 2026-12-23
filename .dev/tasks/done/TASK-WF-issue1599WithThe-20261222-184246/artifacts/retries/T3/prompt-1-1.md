cdfe573b3a0894b956d1a02984648273b6b3cfe0
Review one task for spec compliance.

Task brief:
## Task 3: Test the progress value in the classifier

Depends on: Task 2

Add tests to `tests/sweep/test_classify.py`, using its existing helpers (`make_ctx`, `orca`, `tail`, `sweep_input`, `run`, `by_id`), beside `test_the_lifecycle_the_change_watcher_reads_leaves_to_json_with_its_row`.

Covers: REQ-1599002

Acceptance criteria:
- T3.AC1: A parametrized test pins the boundary: transcript age 44 minutes 59 seconds, exactly 45 minutes and 45 minutes 1 second give `advancing`, `advancing`, `quiet`; a second case with a newer last record gives `advancing` (resumed progress).
- T3.AC2: Tests pin `unknown` for no joined transcript, a settled outcome, a terminal-ask row and a transcript-only person row. These tests pin the default and are not part of the failure check below.
- T3.AC3: One test runs the same input with an old and a fresh transcript and asserts the class, rule, notes and `summary` counts are equal and, in the same test, that the two rows' `progress` values are `quiet` and `advancing` (quiet changes nothing but `progress`).
- T3.AC4: One test reads `to_json` for a row whose transcript is older than 45 minutes and asserts `detail.dimensions.progress` is `quiet` and equals the row's `progress`.
- T3.AC5: The tests that assert `advancing` or `quiet` (the boundary cases, the resumed case, the old-and-fresh case and the `to_json` case) each fail when the `replace(row, progress=...)` line of Task 1 is removed (the executor shows this once and records it in `./artifacts/t3-fails-without.md`); the `unknown` tests pass in both states.

Global constraints:

- Owner answers (quoted in `./source.md`): D1-a (progress value plus the existing change wake), D2-a (a refusing gate plus one sentence in WC-10), D3 read as drop. No repository text holds the coordinator's own timed sweep (it lives in the coordinator's session and memory notes), so D3 removes no repository text: `### WC-16. Coordinator loop` in `src/superclaude/core/WORKER-CONTRACT.md` already says no session schedules the pass, and it stays word for word (`tests/skills/test_worker_contract.py` pins it). The coordinator drops its own timed sweep only after a quiet wake has reached it in a live run; the executor reports that sentence in its completion message to the coordinator (never in the three-line result file) and does nothing else about it.
- Dependency on issue 1614 (the sweep row-reader fix, open, its worktree is at the same commit as this branch and has no pull request). Do not edit `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/ledger.py`. Tasks 1 to 10 build and test the progress value from synthetic sweep input and do not need 1614. The live end-to-end check in Task 2 needs it: when the branch lacks the 1614 fix, that check is recorded as `not run` and the executor tells the coordinator, who decides whether to merge `origin/integration` again; the pull request body then uses the weaker issue line.
- Allowed files (from the source): `src/superclaude/cli/sweep/{classify,models,report}.py`, `src/superclaude/cli/coord_watch/observation.py`, one new script under `src/superclaude/hooks/scripts/`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/core/WORKER-CONTRACT.md`, and their tests under `tests/sweep/`, `tests/coord_watch/`, `tests/hooks/`. One line outside that list is needed: the script-name list in `tests/cli/test_install_hooks.py` (the installer test fixture writes one fake source per script name, and a name with no source is reported as a failed copy). The source says to stop and ask the owner when a diff would leave the allowed files, so Task 8 makes that one-line edit only when the plan approval the executor received names that file; without that, the executor stops at Task 8 and ends its message with a `DECISION NEEDED:` line that names the file and the reason. `src/superclaude/cli/sweep/contract.py` is not edited: the watcher reads the new path without it being in `WATCH_CONSUMED_FIELDS`, the way issue 1443 did for `lifecycle`, because a quiet publication tick still hands the watcher the fresh scan (`quiet_step` in `src/superclaude/cli/sweep/module.py`). The coordinator-protocol skill files `refs/wake.md` and `refs/watch.md` are scaffolding placeholders owned by a later child of issue 716 and are not edited; the coordinator procedure goes into WORKER-CONTRACT.md, where the liveness rules already live. Keep the whole diff under 900 changed lines.
- Not delivered by this plan: the concise-shape worker-list fixture and its tie test (the criterion for tests names them) belong to the row-reader fix of issue 1614, which owns `tests/sweep/fixtures/`. Unless that fix and its fixture are on the branch when the pull request is made, the pull request names issue 1599 with the weaker `Refs` line, never `Fixes`.
- Known limit, kept on purpose: a row that is first seen already quiet (a first seed, a restart, or a row that joins the baseline while quiet) is adopted silently by the existing seed and join rules of `changes.py`; only a change after the row is in the baseline sends a wake. A worker that is first seen as `could not determine` is still announced once after the existing 10-minute hold.
- A progress value of `quiet` is a request to inspect. It never changes a row's class, rule, class counts or `waiting_kind`, and the statement that a stalled worker is proved only by Orca stays as it is.
- Existing tests pin exact shapes that the new key and the new registration change. Besides the tests named in the tasks, the executor runs the whole of `tests/sweep/`, `tests/coord_watch/` and `tests/hooks/` after each code task and updates every expectation that fails only because of `progress` or the new Bash registration, in those folders.
- The launch-level guard of a claimed session may refuse an edit under `src/superclaude/hooks/`. If it does, stop that task, report it as blocked with the refused path, and never work around the guard.
- Never stage anything under `.claude/`; `make sync-dev` writes its copies there and they stay unstaged.

Start sha: cdfe573b3a0894b956d1a02984648273b6b3cfe0
Diff against the start snapshot:
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index b8a253bab..b59d3856b 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -938,6 +938,80 @@ def test_the_lifecycle_the_change_watcher_reads_leaves_to_json_with_its_row(
     ] == [("orca:D1", lifecycle)]
 
 
+# --- The progress value of a running Orca row (issue 1599) ------------------------------------
+
+
+def _joined(
+    age_s: int, *, outcome: str = "in_progress", end=None, status="dispatched", asks=()
+):
+    """A path-B sweep at 12:00 whose one Orca row joined a transcript last written ``age_s`` seconds ago."""
+    now = at(12)
+    d1 = pane_row("D1", at(10), end, status, outcome=outcome)
+    s = tail("S", now - timedelta(seconds=age_s), first=at(10, 5), asks=asks)
+    return b_result([d1], [s], now=now)
+
+
+@pytest.mark.parametrize(
+    ("age_s", "progress"),
+    [
+        pytest.param(2700 - 1, "advancing", id="44m59s"),
+        pytest.param(2700, "advancing", id="exactly-45m"),
+        pytest.param(2700 + 1, "quiet", id="45m01s"),
+        pytest.param(60, "advancing", id="newer-record-resumes-progress"),
+    ],
+)
+def test_a_running_orca_row_is_quiet_only_after_more_than_45_minutes(
+    path_b, age_s, progress
+):
+    c = by_id(_joined(age_s))["orca:D1"]
+
+    assert c.row.lifecycle == "running"
+    assert c.row.progress == progress
+
+
+def test_progress_is_unknown_without_a_joined_transcript_for_a_settled_row_a_waiting_row_and_a_person_session(
+    path_b,
+):
+    now = at(12)
+    no_tail = run(
+        sweep_input(now, orca_rows=[orca(outcome="in_progress")]), make_ctx(now)
+    )
+    settled = _joined(3 * 3600, outcome="succeeded", end=at(11), status="completed")
+    asking = _joined(2 * 3600, asks=(marker_ask(at(10, 30)),))
+    person = run(
+        sweep_input(now, transcripts=[tail("P", now - 3 * HOUR)]), make_ctx(now)
+    )
+
+    assert by_id(no_tail)["orca:D1"].row.progress == "unknown"
+    assert by_id(settled)["orca:D1"].row.lifecycle == "settled"
+    assert by_id(settled)["orca:D1"].row.progress == "unknown"
+    waiting = by_id(asking)["orca:D1"]
+    assert waiting.classification.class_name == WAITING
+    assert waiting.row.progress == "unknown"
+    assert by_id(person)["transcript:P"].row.progress == "unknown"
+
+
+def test_a_quiet_row_differs_from_a_fresh_one_only_in_its_progress(path_b):
+    quiet = _joined(2 * 3600)
+    fresh = _joined(60)
+    q, f = by_id(quiet)["orca:D1"], by_id(fresh)["orca:D1"]
+
+    assert (q.row.progress, f.row.progress) == ("quiet", "advancing")
+    assert q.classification == f.classification
+    assert quiet.summary == fresh.summary
+
+
+def test_the_progress_of_a_row_leaves_to_json_with_its_row(path_b):
+    now = at(12)
+    result = _joined(2 * 3600)
+    data = report_module.to_json(result, make_ctx(now), "")
+
+    assert by_id(result)["orca:D1"].row.progress == "quiet"
+    assert [
+        (r["row_id"], r["detail"]["dimensions"]["progress"]) for r in data["rows"]
+    ] == [("orca:D1", "quiet")]
+
+
 def test_rule1_without_orca_row_declines_unless_ruling_halt(now):
     plain = classify(row(contract=contract("blocked", reason="q")), make_ctx(now))
     assert (plain.class_name, plain.notes) == (UNKNOWN, (N_NOT_OBSERVED,))
diff --git a/.dev/tasks/to-do/TASK-WF-issue1599WithThe-20261222-184246/artifacts/t3-fails-without.md b/.dev/tasks/to-do/TASK-WF-issue1599WithThe-20261222-184246/artifacts/t3-fails-without.md
new file mode 100644
index 000000000..6c75f564a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1599WithThe-20261222-184246/artifacts/t3-fails-without.md
@@ -0,0 +1,7 @@
+Check: the new tests of Task 3 with the `replace(row, progress=progress_of(...))` line of Task 1 disabled (the guard `if not forced:` changed to `if False and not forced:` for one run, then restored).
+
+Command: uv run pytest tests/sweep/test_classify.py -q -p no:cacheprovider -k "progress or quiet"
+Result with the line disabled: 6 failed, 4 passed.
+Failed: test_a_running_orca_row_is_quiet_only_after_more_than_45_minutes (all four cases: 44m59s, exactly-45m, 45m01s, newer-record-resumes-progress), test_a_quiet_row_differs_from_a_fresh_one_only_in_its_progress, test_the_progress_of_a_row_leaves_to_json_with_its_row.
+Passed: the `unknown` tests (they pin the default) and the existing lifecycle test.
+Result with the line in place: 10 passed.
Codegraph context
index_state: fresh; checked_at: 2026-12-22T18:49:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b, Grep and Read floor): the new tests call b_result, pane_row, marker_ask, tail, run, by_id, make_ctx and report_module.to_json, all defined in the same file or imported there already; no source file changed in this task (a one-run disabling of the progress assignment line was restored, see the artifact).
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
