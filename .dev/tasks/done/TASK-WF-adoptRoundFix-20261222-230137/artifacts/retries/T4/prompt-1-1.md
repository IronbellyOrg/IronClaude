7b0c563119dae606cc9cb855ad431cb4a6c11ebc
Review one task for spec compliance.

Task brief: ## Task 4: Make `adopt_show` and `adopt_create` round-aware in `approval_record.py`

Depends on: Task 3

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. `adopt_show(directory, issue, stage)` keeps its three positional parameters (tests spy on that shape in `tests/issue_pipeline/test_discover.py` near lines 398 to 403 and 435 to 446) and returns the latest row. Change `adopt_create` to `adopt_create(directory, issue, stage, now=None, *, round=None)` with these rules. Default call: no row creates round 1; a latest row that is not `settled` refuses with today's words (`already-started` for `started`, `uncertain-launch` for `reserved` and `uncertain`); a `settled` latest row creates the next round in `adoption-<issue>-<stage>.r<N>.json` with `round` equal to N. Explicit `round=N`: `type(round) is int` else `bad-round`; if row N exists refuse by its state (`settled` and `started` give `already-started`; `reserved` and `uncertain` give `uncertain-launch`); otherwise N below 1 or above latest+1 gives `bad-round` (with no row at all, anything but 1 gives `bad-round`); otherwise a latest row that is not `settled` gives `round-unsettled`; otherwise create round N. `bad-round` and `round-unsettled` are refusal words of this module only. The result carries a top-level `round`. Update the docstring of `adopt_create` (lines 238 to 243) to say the reservation is per issue, stage and round. Pin by test the word for an explicit round beyond the latest. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`; they settle round 1 through the public `adopt_mark` of Task 3.

Acceptance criteria:
- Tests show: round 2 is created after round 1 is `started` then `settled` through `adopt_mark` (file `adoption-5-plan.r2.json`, `row["round"] == 2`, result `round` equal to 2); the same round twice gives `already-started` for a `started` row and `uncertain-launch` for a `reserved` row; an explicit `round=2` while round 1 is `reserved`, `uncertain` or `started` gives `round-unsettled`; `bad-round` for 0, -1, `True`, `"2"`, a gap, and 2 with no row.
- A test shows (V2-1) that an explicit `round=1` on a pair whose round 1 is `settled` and round 2 is absent is refused `already-started` and `sorted(os.listdir(d))` is unchanged (no round-2 file), while the default call on the same pair creates round 2; that with round 2 present and `settled`, an explicit `round=2` is refused `already-started` and no round-3 file appears; and that an explicit `round=2` on a pair whose round 1 is `settled` and round 2 is absent creates round 2.
- A test shows that after the round-2 reserve a second default `adopt_create` is refused `uncertain-launch`, and that after `adopt_mark` `started` with a Dispatch id (which targets round 2 by default) a further `adopt_create` is refused `already-started`.
- A sequential repeated default `adopt_create` on a `settled` pair opens the next round (documented behaviour, one test pins it).
- `adopt_show` returns the latest round's row and a round-1-only directory behaves as today; the spy tests in `tests/issue_pipeline/test_discover.py` stay green.
- Damaged-history cases that call `adopt_create` assert the folder listing is unchanged (no round-3 file).
- Red and green logs `./artifacts/t4-red.log` and `./artifacts/t4-green.log` exist.
- Dependents kept working: the callers `adopt_create_command` (`src/superclaude/cli/issue_pipeline/cli.py` line 123), `_row_facts` (cli.py line 714) and `_classify` (`src/superclaude/cli/issue_pipeline/discover.py` line 169) still pass their existing arguments.

Acceptance criterion ids (in source order):
T4.AC1: Tests show: round 2 is created after round 1 is `started` then `settled` through `adopt_mark` (file `adoption-5-plan.r2.json`, `row["round"] == 2`, result `round` equal to 2); the same round twice gives `already-started` for a `started` row and `uncertain-launch` for a `reserved` row; an explicit `round=2` while round 1 is `reserved`, `uncertain` or `started` gives `round-unsettled`; `bad-round` for 0, -1, `True`, `"2"`, a gap, and 2 with no row.
T4.AC2: A test shows (V2-1) that an explicit `round=1` on a pair whose round 1 is `settled` and round 2 is absent is refused `already-started` and `sorted(os.listdir(d))` is unchanged (no round-2 file), while the default call on the same pair creates round 2; that with round 2 present and `settled`, an explicit `round=2` is refused `already-started` and no round-3 file appears; and that an explicit `round=2` on a pair whose round 1 is `settled` and round 2 is absent creates round 2.
T4.AC3: A test shows that after the round-2 reserve a second default `adopt_create` is refused `uncertain-launch`, and that after `adopt_mark` `started` with a Dispatch id (which targets round 2 by default) a further `adopt_create` is refused `already-started`.
T4.AC4: A sequential repeated default `adopt_create` on a `settled` pair opens the next round (documented behaviour, one test pins it).
T4.AC5: `adopt_show` returns the latest round's row and a round-1-only directory behaves as today; the spy tests in `tests/issue_pipeline/test_discover.py` stay green.
T4.AC6: Damaged-history cases that call `adopt_create` assert the folder listing is unchanged (no round-3 file).
T4.AC7: Red and green logs `./artifacts/t4-red.log` and `./artifacts/t4-green.log` exist.
T4.AC8: Dependents kept working: the callers `adopt_create_command` (`src/superclaude/cli/issue_pipeline/cli.py` line 123), `_row_facts` (cli.py line 714) and `_classify` (`src/superclaude/cli/issue_pipeline/discover.py` line 169) still pass their existing arguments.
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: 7b0c563119dae606cc9cb855ad431cb4a6c11ebc
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/approval_record.py b/src/superclaude/cli/issue_pipeline/approval_record.py
index e280eecec..5d7c44783 100644
--- a/src/superclaude/cli/issue_pipeline/approval_record.py
+++ b/src/superclaude/cli/issue_pipeline/approval_record.py
@@ -267,27 +267,59 @@ def _write_row(path: Path, row: dict[str, Any]) -> None:
 # --- adoption rows ------------------------------------------------------------
 
 
+def _refused_by(row: dict[str, Any]) -> ApprovalError:
+    """The refusal for a second reservation of a round that already has this row."""
+    return ApprovalError(
+        "already-started"
+        if row["state"] in ("started", "settled")
+        else "uncertain-launch"
+    )
+
+
 def adopt_create(
-    directory: str | Path, issue: int, stage: str, now: str | None = None
+    directory: str | Path,
+    issue: int,
+    stage: str,
+    now: str | None = None,
+    *,
+    round: int | None = None,
 ) -> dict[str, Any]:
-    """Reserve (issue, stage). Only the caller that gets ``created`` may start a worker.
-
-    An existing ``reserved`` or ``uncertain`` row refuses with ``uncertain-launch``
-    (a start may or may not have happened; never start again), a ``started`` row
-    with ``already-started``.
+    """Reserve a round of (issue, stage). Only the caller that gets ``created`` may start a worker.
+
+    The reservation is per issue, stage and round. A default call (no ``round``) creates
+    round 1 when there is no row, and the next round when the latest round is ``settled``;
+    a latest round that is not ``settled`` refuses as before: ``reserved`` or ``uncertain``
+    with ``uncertain-launch`` (a start may or may not have happened; never start again),
+    ``started`` with ``already-started``. An explicit ``round`` N must be an int
+    (``bad-round`` otherwise): a round that exists is refused by its state (``settled`` and
+    ``started`` give ``already-started``, ``reserved`` and ``uncertain`` give
+    ``uncertain-launch``); N below 1 or above latest + 1 is ``bad-round`` (with no row at
+    all, anything but 1); otherwise a latest round that is not ``settled`` is
+    ``round-unsettled``; otherwise round N is created. ``bad-round`` and
+    ``round-unsettled`` are refusal words of this module only. The result carries the
+    round under ``round``.
     """
     d = Path(directory)
-    path = _adoption_path(d, issue, stage)
+    _adoption_path(d, issue, stage)  # issue and stage are checked before anything else
+    if round is not None and type(round) is not int:
+        raise ApprovalError("bad-round")
     with _Guard(d):
-        existing = _read_row(path, "adoption", issue, stage)
-        if existing is not None:
-            raise ApprovalError(
-                "already-started"
-                if existing["state"] == "started"
-                else "uncertain-launch"
-            )
+        rows = _rounds(d, issue, stage)
+        latest = max(rows) if rows else 0
+        if round is None:
+            if rows and rows[latest]["state"] != "settled":
+                raise _refused_by(rows[latest])
+            n = latest + 1
+        elif round in rows:
+            raise _refused_by(rows[round])
+        elif round < 1 or round > latest + 1:
+            raise ApprovalError("bad-round")
+        elif rows and rows[latest]["state"] != "settled":
+            raise ApprovalError("round-unsettled")
+        else:
+            n = round
         stamp = _need(_TIME, now or _now(), "bad-time")
-        row = {
+        row: dict[str, Any] = {
             "kind": "adoption",
             "issue": issue,
             "stage": stage,
@@ -296,8 +328,10 @@ def adopt_create(
             "created_at": stamp,
             "updated_at": stamp,
         }
-        _write_row(path, row)
-        return {"result": "created", "row": row}
+        if n > 1:
+            row["round"] = n
+        _write_row(_round_path(d, issue, stage, n), row)
+        return {"result": "created", "row": row, "round": n}
 
 
 def adopt_mark(
diff --git a/tests/issue_pipeline/test_approval_record.py b/tests/issue_pipeline/test_approval_record.py
index 34edd458a..d57b7bfdb 100644
--- a/tests/issue_pipeline/test_approval_record.py
+++ b/tests/issue_pipeline/test_approval_record.py
@@ -971,3 +971,161 @@ def test_record_create_works_against_a_settled_latest_row_made_by_adopt_mark(
     _adopt_started(adir)
     ar.adopt_mark(adir, 9, "plan", "settled", "ctx_abc123", T)
     assert _create(adir, "label", "e1")["result"] == "created"
+
+
+# --- issue 1626 Task 4: adopt_create opens the next round; adopt_show reads the latest -------
+
+
+def _settle_round_1(d: Path, issue: int = 5) -> None:
+    ar.adopt_create(d, issue, "plan", T)
+    ar.adopt_mark(d, issue, "plan", "started", "ctx_1", T)
+    ar.adopt_mark(d, issue, "plan", "settled", "ctx_1", T)
+
+
+def test_round_2_is_created_after_round_1_is_started_then_settled(adir: Path) -> None:
+    _settle_round_1(adir)
+    made = ar.adopt_create(adir, 5, "plan", T)
+    assert made["result"] == "created" and made["round"] == 2
+    assert made["row"]["round"] == 2 and made["row"]["state"] == "reserved"
+    assert made["row"]["dispatch_id"] is None
+    assert (adir / "adoption-5-plan.r2.json").exists()
+    assert ar.adopt_show(adir, 5, "plan")["round"] == 2
+    # round 1 keeps its legacy file name and its seven keys
+    round_1 = json.loads((adir / "adoption-5-plan.json").read_text())
+    assert "round" not in round_1 and round_1["state"] == "settled"
+
+
+def test_the_first_create_is_round_1_with_the_legacy_row(adir: Path) -> None:
+    made = ar.adopt_create(adir, 5, "plan", T)
+    assert made["round"] == 1 and "round" not in made["row"]
+    assert sorted(os.listdir(adir)) == ["adoption-5-plan.json", "lock"]
+
+
+def test_the_same_round_twice_is_refused_by_its_state(adir: Path) -> None:
+    _settle_round_1(adir)
+    ar.adopt_create(adir, 5, "plan", T)  # round 2, reserved
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T)) == "uncertain-launch"
+    ar.adopt_mark(adir, 5, "plan", "started", "ctx_2", T)  # by default round 2
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T)) == "already-started"
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=2)) == (
+        "already-started"
+    )
+    assert sorted(os.listdir(adir)) == [
+        "adoption-5-plan.json",
+        "adoption-5-plan.r2.json",
+        "lock",
+    ]
+
+
+@pytest.mark.parametrize("state", ["reserved", "uncertain", "started"])
+def test_an_explicit_round_2_while_round_1_is_not_settled_is_round_unsettled(
+    adir: Path, state: str
+) -> None:
+    _put_adoption_row(
+        adir, 5, "plan", state, dispatch_id="ctx_1" if state == "started" else None
+    )
+    before = sorted(os.listdir(adir))
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=2)) == (
+        "round-unsettled"
+    )
+    assert sorted(os.listdir(adir)) == before
+
+
+def test_a_default_create_while_the_latest_round_is_not_settled_keeps_todays_words(
+    adir: Path,
+) -> None:
+    ar.adopt_create(adir, 5, "plan", T)
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T)) == "uncertain-launch"
+    ar.adopt_mark(adir, 5, "plan", "uncertain", None, T)
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T)) == "uncertain-launch"
+    ar.adopt_mark(adir, 5, "plan", "started", "ctx_1", T)
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T)) == "already-started"
+
+
+@pytest.mark.parametrize("bad", [0, -1, True, "2", 2.0])
+def test_create_with_an_explicit_round_that_is_not_a_positive_int_is_bad_round(
+    adir: Path, bad: object
+) -> None:
+    _settle_round_1(adir)
+    before = sorted(os.listdir(adir))
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=bad)) == (
+        "bad-round"
+    )
+    assert sorted(os.listdir(adir)) == before
+
+
+def test_an_explicit_round_with_a_gap_or_with_no_row_is_bad_round(adir: Path) -> None:
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=2)) == "bad-round"
+    assert sorted(os.listdir(adir)) == ["lock"]
+    _settle_round_1(adir)
+    before = sorted(os.listdir(adir))
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=3)) == "bad-round"
+    assert sorted(os.listdir(adir)) == before
+    # round 1 on an empty folder is the first create
+    made = ar.adopt_create(adir, 6, "plan", T, round=1)
+    assert made["round"] == 1 and made["result"] == "created"
+
+
+def test_an_explicit_round_naming_a_settled_round_is_already_started_and_writes_nothing(
+    adir: Path,
+) -> None:
+    _settle_round_1(adir)
+    before = sorted(os.listdir(adir))
+    # explicit round=1 on a settled round 1, round 2 absent: refused, no round-2 file
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=1)) == (
+        "already-started"
+    )
+    assert sorted(os.listdir(adir)) == before
+    # while the default call on the same pair creates round 2
+    assert ar.adopt_create(adir, 5, "plan", T)["round"] == 2
+    ar.adopt_mark(adir, 5, "plan", "started", "ctx_2", T)
+    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_2", T)
+    before = sorted(os.listdir(adir))
+    # with round 2 present and settled, an explicit round=2 is refused, no round-3 file
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=2)) == (
+        "already-started"
+    )
+    assert sorted(os.listdir(adir)) == before
+    assert "adoption-5-plan.r3.json" not in before
+
+
+def test_an_explicit_round_2_on_a_settled_round_1_creates_round_2(adir: Path) -> None:
+    _settle_round_1(adir)
+    made = ar.adopt_create(adir, 5, "plan", T, round=2)
+    assert (made["result"], made["round"], made["row"]["round"]) == ("created", 2, 2)
+
+
+def test_repeated_default_creates_on_a_settled_pair_open_the_next_round(
+    adir: Path,
+) -> None:
+    _settle_round_1(adir)
+    assert ar.adopt_create(adir, 5, "plan", T)["round"] == 2
+    ar.adopt_mark(adir, 5, "plan", "started", "ctx_2", T)
+    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_2", T)
+    third = ar.adopt_create(adir, 5, "plan", T)
+    assert third["round"] == 3 and third["row"]["round"] == 3
+    assert ar.adopt_show(adir, 5, "plan")["round"] == 3
+
+
+@pytest.mark.parametrize(
+    "build",
+    [_gap, _orphan_r3, _r2_without_round_1, _damaged_round_file],
+)
+def test_create_over_a_damaged_history_is_row_invalid_and_writes_nothing(
+    adir: Path, tmp_path: Path, build
+) -> None:
+    other = tmp_path / "elsewhere"
+    other.mkdir()
+    build(adir, other)
+    before = sorted(os.listdir(adir))
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T)) == "row-invalid"
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=4)) == (
+        "row-invalid"
+    )
+    assert sorted(os.listdir(adir)) == before  # no round-3 file and no stray file
+
+
+def test_a_round_1_only_folder_creates_and_shows_as_today(adir: Path) -> None:
+    ar.adopt_create(adir, 5, "plan", T)
+    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T)) == "uncertain-launch"
+    assert ar.adopt_show(adir, 5, "plan")["state"] == "reserved"

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): adopt_create has one production caller outside the diff: adopt_create_command (src/superclaude/cli/issue_pipeline/cli.py:123), which passes its existing three arguments (approvals_dir, issue, stage) and prints the helper's result as it is, so the printed JSON now also holds a top-level round; adopt_show callers _row_facts (cli.py:714) and _classify (src/superclaude/cli/issue_pipeline/discover.py:169) pass their existing three arguments. tests: test_start_fault.py, test_approval_crash.py, test_approval_concurrency.py and test_discover.py (the adopt_show spy shape near lines 398-403 and 435-446) pass. All of tests/issue_pipeline passes (t4-green.log).
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t4-red.log and t4-green.log (a green-only task has only the green log) in the same folder.
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
