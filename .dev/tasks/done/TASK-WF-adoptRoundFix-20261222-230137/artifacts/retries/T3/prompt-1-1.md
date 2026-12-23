4f6411c2469dbdc1e02eaa4d4d6757c388573471
Review one task for spec compliance.

Task brief: ## Task 3: Add the settle transition and the round argument to `adopt_mark` in `approval_record.py`

Depends on: Task 2

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. Change `adopt_mark` to `adopt_mark(directory, issue, stage, state, dispatch_id=None, now=None, *, round=None)`; it targets the latest round unless `round` is given. Three places change, not one: the early state check that today rejects any state outside `("started", "uncertain")` with `bad-move` before it reads a row (`approval_record.py:279-280`) must accept `settled`; the Dispatch id shape check that today runs only `if state == "started"` (`:281-282`) must also run for `settled`; and the legal-move table (lines 287 to 292) gains `("started", "settled")`. Check order for a call: state value, then the Dispatch id shape (a settle with no or a malformed id gives `bad-dispatch-id` before any row is read), then an explicit `round` that is not an int or is below 1 gives `bad-round`, then no row gives `no-row` as today, then an explicit round above the latest gives `bad-round`, then the row's own rules. The settle move: `started` with the same id moves to `settled` (result `marked`); `settled` with the same id returns `{"result": "already", "row": row}` and writes nothing (this branch runs before the legal-move check); `settled` or `started` with a different id gives `bad-dispatch-id`; `reserved` and `uncertain` give `bad-move`. The result carries a top-level `round`. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`; tests that need round files beyond round 1 write them with the helper of Task 1.

Acceptance criteria:
- Tests show: a wrong id gives `bad-dispatch-id`; a settle with no id on a `reserved` row gives `bad-dispatch-id` (the id check runs first) and with a valid id gives `bad-move`; `reserved` and `uncertain` give `bad-move`; no row gives `no-row`; a level-none settle path (reserve, start, settle, with no handoff) works.
- Tests show `adopt_mark` with an explicit `round` of 0, -1, `True`, `"2"` gives `bad-round`, an explicit `round` of 3 with only round 1 present gives `bad-round`, and an explicit round on an empty folder gives `bad-round` for a bad type and `no-row` for a valid round of 1 (the order stated in the body).
- A settle repeat gives `already` and writes nothing: the repeat call passes a later `now` than the first settle and the test asserts that the file's inode, `st_mtime_ns` and bytes are unchanged (the clock is second-resolution, `approval_record.py:57-58`, and writes go through a temp file plus `os.replace`, `src/superclaude/cli/swarm/atomic.py:22-32`, so a rewrite always makes a new inode).
- Tests show (V2-2) that the `marked` result of `adopt_mark` carries a top-level `round` equal to the round it changed (1 when round 1 is settled with no other file, 2 when round 2 is started and then settled by default, 1 for an explicit `round=1` while round 2 exists), and that the `already` result of the settle repeat carries the same `round`.
- An explicit `round=1` targets the settled round 1 and the default targets the latest round, using hand-written round files.
- `record_create` still works against a `settled` latest row (pins the open behaviour); the existing `test_record_mark_allows_only_forward_moves_and_revoke` and the other approval-row tests stay green.
- Red and green logs `./artifacts/t3-red.log` and `./artifacts/t3-green.log` exist.

Acceptance criterion ids (in source order):
T3.AC1: Tests show: a wrong id gives `bad-dispatch-id`; a settle with no id on a `reserved` row gives `bad-dispatch-id` (the id check runs first) and with a valid id gives `bad-move`; `reserved` and `uncertain` give `bad-move`; no row gives `no-row`; a level-none settle path (reserve, start, settle, with no handoff) works.
T3.AC2: Tests show `adopt_mark` with an explicit `round` of 0, -1, `True`, `"2"` gives `bad-round`, an explicit `round` of 3 with only round 1 present gives `bad-round`, and an explicit round on an empty folder gives `bad-round` for a bad type and `no-row` for a valid round of 1 (the order stated in the body).
T3.AC3: A settle repeat gives `already` and writes nothing: the repeat call passes a later `now` than the first settle and the test asserts that the file's inode, `st_mtime_ns` and bytes are unchanged (the clock is second-resolution, `approval_record.py:57-58`, and writes go through a temp file plus `os.replace`, `src/superclaude/cli/swarm/atomic.py:22-32`, so a rewrite always makes a new inode).
T3.AC4: Tests show (V2-2) that the `marked` result of `adopt_mark` carries a top-level `round` equal to the round it changed (1 when round 1 is settled with no other file, 2 when round 2 is started and then settled by default, 1 for an explicit `round=1` while round 2 exists), and that the `already` result of the settle repeat carries the same `round`.
T3.AC5: An explicit `round=1` targets the settled round 1 and the default targets the latest round, using hand-written round files.
T3.AC6: `record_create` still works against a `settled` latest row (pins the open behaviour); the existing `test_record_mark_allows_only_forward_moves_and_revoke` and the other approval-row tests stay green.
T3.AC7: Red and green logs `./artifacts/t3-red.log` and `./artifacts/t3-green.log` exist.
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: 4f6411c2469dbdc1e02eaa4d4d6757c388573471
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/approval_record.py b/src/superclaude/cli/issue_pipeline/approval_record.py
index f456bb380..e280eecec 100644
--- a/src/superclaude/cli/issue_pipeline/approval_record.py
+++ b/src/superclaude/cli/issue_pipeline/approval_record.py
@@ -130,6 +130,12 @@ def _adoption_path(directory: Path, issue: int, stage: str) -> Path:
     )
 
 
+def _round_path(directory: Path, issue: int, stage: str, n: int) -> Path:
+    """The file of round ``n``: the legacy name for round 1, ``.r<n>.json`` after it."""
+    base = _adoption_path(directory, issue, stage)
+    return base if n == 1 else base.with_name(f"{base.stem}.r{n}.json")
+
+
 def _approval_path(directory: Path, issue: int, stage: str, plan_hash: str) -> Path:
     name = f"approval-{_issue(issue)}-{_need(_STAGE, stage, 'bad-stage')}-{_need(_HASH, plan_hash, 'bad-hash')}.json"
     return directory / name
@@ -301,19 +307,46 @@ def adopt_mark(
     state: str,
     dispatch_id: str | None = None,
     now: str | None = None,
+    *,
+    round: int | None = None,
 ) -> dict[str, Any]:
-    """``reserved`` to ``started`` (needs a Dispatch id) or ``uncertain``; ``uncertain`` to ``started``."""
+    """Move a row: ``reserved`` to ``started`` (needs a Dispatch id) or ``uncertain``;
+    ``uncertain`` to ``started``; ``started`` to ``settled`` (the same Dispatch id).
+
+    The row marked is the latest round's unless ``round`` names one. The result carries
+    the round it names under ``round``. A settle of a row already ``settled`` with the
+    same id is ``already`` and writes nothing. Checks run in this order: the state value
+    (``bad-move``), the Dispatch id shape for ``started`` and ``settled``
+    (``bad-dispatch-id``, before any row is read), an explicit ``round`` that is not an
+    int of 1 or more (``bad-round``), no row at all (``no-row``), an explicit round above
+    the latest (``bad-round``), then the row's own rules (``bad-move``, ``bad-dispatch-id``).
+    """
     d = Path(directory)
-    path = _adoption_path(d, issue, stage)
-    if state not in ("started", "uncertain"):
+    _adoption_path(d, issue, stage)  # issue and stage are checked before anything else
+    if state not in ("started", "uncertain", "settled"):
         raise ApprovalError("bad-move")
-    if state == "started":
+    if state in ("started", "settled"):
         _need(_ID, dispatch_id or "", "bad-dispatch-id")
+    if round is not None and (type(round) is not int or round < 1):
+        raise ApprovalError("bad-round")
     with _Guard(d):
-        row = _read_row(path, "adoption", issue, stage)
-        if row is None:
+        rows = _rounds(d, issue, stage)
+        if not rows:
             raise ApprovalError("no-row")
-        if (row["state"], state) not in (
+        latest = max(rows)
+        if round is not None and round > latest:
+            raise ApprovalError("bad-round")
+        n = latest if round is None else round
+        row = rows[n]
+        path = _round_path(d, issue, stage, n)
+        if state == "settled":
+            if row["state"] not in ("started", "settled"):
+                raise ApprovalError("bad-move")
+            if row["dispatch_id"] != dispatch_id:
+                raise ApprovalError("bad-dispatch-id")
+            if row["state"] == "settled":
+                return {"result": "already", "row": row, "round": n}
+        elif (row["state"], state) not in (
             ("reserved", "started"),
             ("reserved", "uncertain"),
             ("uncertain", "started"),
@@ -324,7 +357,7 @@ def adopt_mark(
             row["dispatch_id"] = dispatch_id
         row["updated_at"] = _need(_TIME, now or _now(), "bad-time")
         _write_row(path, row)
-        return {"result": "marked", "row": row}
+        return {"result": "marked", "row": row, "round": n}
 
 
 def _rounds(directory: Path, issue: int, stage: str) -> dict[int, dict[str, Any]]:
diff --git a/tests/issue_pipeline/test_approval_record.py b/tests/issue_pipeline/test_approval_record.py
index ae9ae2ca4..34edd458a 100644
--- a/tests/issue_pipeline/test_approval_record.py
+++ b/tests/issue_pipeline/test_approval_record.py
@@ -795,3 +795,179 @@ def test_a_stage_with_a_dot_is_refused_and_stage_names_do_not_collide(
     with pytest.raises(ar.ApprovalError) as err:
         ar.adopt_show(adir, 50, "plan")
     assert err.value.reason == "no-row"
+
+
+# --- issue 1626 Task 3: the settle transition and the round argument of adopt_mark -----------
+
+
+def _reason(call) -> str:
+    with pytest.raises(ar.ApprovalError) as err:
+        call()
+    return err.value.reason
+
+
+def test_a_level_none_settle_path_works_with_no_handoff(adir: Path) -> None:
+    ar.adopt_create(adir, 5, "plan", T)
+    ar.adopt_mark(adir, 5, "plan", "started", "ctx_1", T)
+    done = ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", "2026-11-16T11:00:00Z")
+    assert done["result"] == "marked"
+    assert done["row"]["state"] == "settled" and done["row"]["dispatch_id"] == "ctx_1"
+    assert ar.adopt_show(adir, 5, "plan")["state"] == "settled"
+
+
+def test_a_settle_with_a_wrong_id_is_bad_dispatch_id(adir: Path) -> None:
+    _adopt_started(adir, 5)
+    assert _reason(
+        lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_other", T)
+    ) == ("bad-dispatch-id")
+    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_abc123", T)
+    assert _reason(
+        lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_other", T)
+    ) == ("bad-dispatch-id")
+
+
+def test_a_settle_checks_the_id_shape_before_it_reads_any_row(adir: Path) -> None:
+    ar.adopt_create(adir, 5, "plan", T)  # reserved
+    for bad in (None, "", "has space", "x" * 81):
+        assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "settled", bad, T)) == (
+            "bad-dispatch-id"
+        )
+    # with a valid id the reserved row cannot move to settled
+    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", T)) == (
+        "bad-move"
+    )
+    ar.adopt_mark(adir, 5, "plan", "uncertain", None, T)
+    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", T)) == (
+        "bad-move"
+    )
+
+
+def test_a_settle_with_no_row_is_no_row(adir: Path) -> None:
+    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", T)) == (
+        "no-row"
+    )
+
+
+def test_a_started_or_uncertain_mark_on_a_settled_latest_row_is_bad_move(
+    adir: Path,
+) -> None:
+    _put_adoption_row(adir, 5, "plan", "settled", dispatch_id="ctx_1")
+    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "started", "ctx_2", T)) == (
+        "bad-move"
+    )
+    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "uncertain", None, T)) == (
+        "bad-move"
+    )
+
+
+@pytest.mark.parametrize("bad", [0, -1, True, "2", 2.0])
+def test_an_explicit_round_that_is_not_a_positive_int_is_bad_round(
+    adir: Path, bad: object
+) -> None:
+    _adopt_started(adir, 5)
+    assert (
+        _reason(
+            lambda: ar.adopt_mark(
+                adir, 5, "plan", "settled", "ctx_abc123", T, round=bad
+            )
+        )
+        == "bad-round"
+    )
+    # on an empty folder the type check still comes first
+    assert (
+        _reason(
+            lambda: ar.adopt_mark(adir, 6, "plan", "settled", "ctx_1", T, round=bad)
+        )
+        == "bad-round"
+    )
+
+
+def test_an_explicit_round_beyond_the_latest_is_bad_round_and_a_valid_one_on_an_empty_folder_is_no_row(
+    adir: Path,
+) -> None:
+    _adopt_started(adir, 5)
+    assert (
+        _reason(
+            lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_abc123", T, round=3)
+        )
+        == "bad-round"
+    )
+    assert (
+        _reason(
+            lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_abc123", T, round=2)
+        )
+        == "bad-round"
+    )
+    assert (
+        _reason(lambda: ar.adopt_mark(adir, 6, "plan", "settled", "ctx_1", T, round=1))
+        == "no-row"
+    )
+
+
+def test_a_settle_repeat_gives_already_and_writes_nothing(adir: Path) -> None:
+    _adopt_started(adir, 5)
+    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_abc123", T)
+    path = adir / "adoption-5-plan.json"
+    before = (os.stat(path), path.read_bytes(), sorted(os.listdir(adir)))
+    again = ar.adopt_mark(
+        adir, 5, "plan", "settled", "ctx_abc123", "2026-11-16T12:00:00Z"
+    )
+    after = (os.stat(path), path.read_bytes(), sorted(os.listdir(adir)))
+    assert again["result"] == "already"
+    assert (
+        again["row"]["updated_at"] == T
+    )  # the repeat's later clock value was not written
+    assert before[0].st_ino == after[0].st_ino  # a rewrite always makes a new inode
+    assert before[0].st_mtime_ns == after[0].st_mtime_ns
+    assert before[1:] == after[1:]
+
+
+def test_an_explicit_round_1_targets_the_settled_round_and_the_default_the_latest(
+    adir: Path,
+) -> None:
+    _put_adoption_row(adir, 5, "plan", "settled", dispatch_id="ctx_1")
+    _put_adoption_row(adir, 5, "plan", "started", rnd=2, dispatch_id="ctx_2")
+    again = ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", T, round=1)
+    assert (again["result"], again["row"]["dispatch_id"]) == ("already", "ctx_1")
+    # the default targets round 2, whose id is ctx_2
+    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", T)) == (
+        "bad-dispatch-id"
+    )
+    done = ar.adopt_mark(adir, 5, "plan", "settled", "ctx_2", T)
+    assert (done["result"], done["row"]["round"], done["row"]["state"]) == (
+        "marked",
+        2,
+        "settled",
+    )
+    assert (
+        json.loads((adir / "adoption-5-plan.r2.json").read_text())["state"] == "settled"
+    )
+    assert json.loads((adir / "adoption-5-plan.json").read_text())["state"] == "settled"
+
+
+def test_the_result_of_adopt_mark_carries_the_round_it_changed(adir: Path) -> None:
+    # round 1 settled with no other file: 1
+    _adopt_started(adir, 5)
+    assert ar.adopt_mark(adir, 5, "plan", "settled", "ctx_abc123", T)["round"] == 1
+    # round 2 started and then settled by default: 2 (and 2 again on the repeat)
+    _put_adoption_row(adir, 5, "plan", "reserved", rnd=2)
+    assert ar.adopt_mark(adir, 5, "plan", "started", "ctx_2", T)["round"] == 2
+    marked = ar.adopt_mark(adir, 5, "plan", "settled", "ctx_2", T)
+    assert (marked["result"], marked["round"]) == ("marked", 2)
+    repeat = ar.adopt_mark(adir, 5, "plan", "settled", "ctx_2", T)
+    assert (repeat["result"], repeat["round"]) == ("already", 2)
+    # an explicit round=1 while round 2 exists: 1 (a marked case needs round 1 still started)
+    _put_adoption_row(adir, 7, "plan", "started", dispatch_id="ctx_7")
+    _put_adoption_row(adir, 7, "plan", "reserved", rnd=2)
+    first = ar.adopt_mark(adir, 7, "plan", "settled", "ctx_7", T, round=1)
+    assert (first["result"], first["round"]) == ("marked", 1)
+    again = ar.adopt_mark(adir, 7, "plan", "settled", "ctx_7", T, round=1)
+    assert (again["result"], again["round"]) == ("already", 1)
+
+
+def test_record_create_works_against_a_settled_latest_row_made_by_adopt_mark(
+    adir: Path,
+) -> None:
+    _adopt_started(adir)
+    ar.adopt_mark(adir, 9, "plan", "settled", "ctx_abc123", T)
+    assert _create(adir, "label", "e1")["result"] == "created"

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): adopt_mark callers outside the diff: adopt_mark_command (src/superclaude/cli/issue_pipeline/cli.py:132) via _run_record (cli.py:44-54), which prints the helper's result as it is, so the JSON it prints now also holds a top-level round; the verb still offers only started and uncertain (Task 5 adds settled and --round). tests: test_start_fault.py, test_approval_crash.py, test_approval_concurrency.py call adopt_mark with the old positional arguments. All of tests/issue_pipeline passes (t3-green.log).
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t3-red.log and t3-green.log (a green-only task has only the green log) in the same folder.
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
