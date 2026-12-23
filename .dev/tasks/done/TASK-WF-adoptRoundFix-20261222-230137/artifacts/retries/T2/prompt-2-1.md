9de26463204fdbe6ace6cc107912b362dadf6cc7
Review one task for spec compliance.

Task brief: ## Task 2: Add the round lookup helper `_rounds` to `approval_record.py`

Depends on: Task 1

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. Add a private helper `_rounds(directory, issue, stage)` used by `adopt_create`, `adopt_show` and `adopt_mark`, called only under the existing lock or in a read-only path. It makes one `os.scandir` of the folder and matches names with `re.fullmatch(rf"adoption-{issue}-{re.escape(stage)}\.r(?:[2-9]|[1-9][0-9]+)\.json")` with no cap on N. The matched set must be exactly the rounds 2 to max, checked by count and minimum (not by building a range); a gap, an orphan (for example r3 with no r2), a `.rN` file with no round-1 file, a symlink, a directory, a dangling symlink, a malformed file, a round file that vanishes between the scan and the read (`_read_row` returns `None` for a missing file, `approval_record.py:211-213`, so the helper maps `None` to `row-invalid`) or an `OSError` from the scan or an `lstat` is `row-invalid`, except that a missing approvals folder still gives `no-row` as today (`approval_record.py:305-306`, `tests/issue_pipeline/test_approval_record.py:67-71`). Names ending `.tmp`, and the names `.r1`, `.r02` and `.bak` variants, do not match and are ignored. No row means no round-1 file and no `.rN` file. The helper returns the validated set and the rows, read through the existing `_read_row` with the file's round, and is wired into `adopt_show` in this task so the public reader exercises it. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`; they build their folders with the test helper of Task 1.

Acceptance criteria:
- Tests show `row-invalid` through `adopt_show` for each of: a gap (r2 deleted, r3 left), an orphan r3, a `.r2` file with no round-1 file, a directory named like a round file, a dangling symlink, a symlink to a real file, a damaged round file; and show that leftover `.tmp`, `.r1`, `.r02` and `.bak` names are ignored.
- Every damaged-history case also asserts that the folder listing (`sorted(os.listdir(d))`) is the same before and after the call, so no next-round file and no stray file was written.
- A test shows that an `OSError` raised by the scan (monkeypatched) is `row-invalid` and does not escape as a traceback, and a test monkeypatches `_read_row` to return `None` for a name the scan found and sees `row-invalid`.
- A test shows that a missing approvals folder still gives `no-row`.
- Name-collision tests: the stage `plan.r2` is refused `bad-stage` (it already passes today because `_STAGE` at `approval_record.py:39` rejects a dot, so it is a pin and not a red case), and round 1 of stage `plan-r2` is independent of round 2 of stage `plan`.
- A directory holding only a `.r2` file is `row-invalid`; a round-1-only directory behaves exactly as today.
- A test with rounds 2 to 10 present shows the latest round is 10, by number and not by string order (P2-2).
- A test with `.r10` present but no `.r9` shows `row-invalid` through `adopt_show`, with the folder listing unchanged (P2-2).
- Red and green logs `./artifacts/t2-red.log` and `./artifacts/t2-green.log` exist.

Acceptance criterion ids (in source order):
T2.AC1: Tests show `row-invalid` through `adopt_show` for each of: a gap (r2 deleted, r3 left), an orphan r3, a `.r2` file with no round-1 file, a directory named like a round file, a dangling symlink, a symlink to a real file, a damaged round file; and show that leftover `.tmp`, `.r1`, `.r02` and `.bak` names are ignored.
T2.AC2: Every damaged-history case also asserts that the folder listing (`sorted(os.listdir(d))`) is the same before and after the call, so no next-round file and no stray file was written.
T2.AC3: A test shows that an `OSError` raised by the scan (monkeypatched) is `row-invalid` and does not escape as a traceback, and a test monkeypatches `_read_row` to return `None` for a name the scan found and sees `row-invalid`.
T2.AC4: A test shows that a missing approvals folder still gives `no-row`.
T2.AC5: Name-collision tests: the stage `plan.r2` is refused `bad-stage` (it already passes today because `_STAGE` at `approval_record.py:39` rejects a dot, so it is a pin and not a red case), and round 1 of stage `plan-r2` is independent of round 2 of stage `plan`.
T2.AC6: A directory holding only a `.r2` file is `row-invalid`; a round-1-only directory behaves exactly as today.
T2.AC7: A test with rounds 2 to 10 present shows the latest round is 10, by number and not by string order (P2-2).
T2.AC8: A test with `.r10` present but no `.r9` shows `row-invalid` through `adopt_show`, with the folder listing unchanged (P2-2).
T2.AC9: Red and green logs `./artifacts/t2-red.log` and `./artifacts/t2-green.log` exist.
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: 9de26463204fdbe6ace6cc107912b362dadf6cc7
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/approval_record.py b/src/superclaude/cli/issue_pipeline/approval_record.py
index 2e465c2e9..f456bb380 100644
--- a/src/superclaude/cli/issue_pipeline/approval_record.py
+++ b/src/superclaude/cli/issue_pipeline/approval_record.py
@@ -327,13 +327,68 @@ def adopt_mark(
         return {"result": "marked", "row": row}
 
 
-def adopt_show(directory: str | Path, issue: int, stage: str) -> dict[str, Any]:
-    row = _read_row(
-        _adoption_path(Path(directory), issue, stage), "adoption", issue, stage
+def _rounds(directory: Path, issue: int, stage: str) -> dict[int, dict[str, Any]]:
+    """Every adoption row of (issue, stage), by round: ``{1: row, 2: row, ...}``; ``{}`` when none.
+
+    Round 1 is the legacy file ``adoption-<issue>-<stage>.json``; round N of 2 or more is
+    ``adoption-<issue>-<stage>.r<N>.json``. One ``os.scandir`` of the folder finds the
+    round files (names ending ``.tmp``, ``.r1``, ``.r02`` and ``.bak`` variants do not
+    match and are ignored). The history must be round 1 plus exactly the rounds 2 to the
+    highest, checked by count and minimum, so a number of any size works and a range is
+    never built. Anything else is ``row-invalid``: a gap, an orphan (a ``.rN`` file with
+    no ``.r<N-1>`` or no round-1 file), a symlink, a directory or a malformed file in a
+    round file's place, a file that vanishes between the scan and its read, an ``OSError``
+    from the scan. A missing folder is no row, as before. Read-only: call it under the
+    lock or from a reader.
+    """
+    round_1 = _adoption_path(directory, issue, stage)  # also checks issue and stage
+    pattern = re.compile(
+        rf"adoption-{issue}-{re.escape(stage)}\.r((?:[2-9]|[1-9][0-9]+))\.json"
     )
-    if row is None:
+    try:
+        with os.scandir(directory) as entries:
+            found = {
+                int(m.group(1)): e.name
+                for e in entries
+                if (m := pattern.fullmatch(e.name))
+            }
+    except FileNotFoundError:
+        found = {}
+    except OSError:
+        raise ApprovalError("row-invalid") from None
+    later = sorted(found)
+    if later and (later[0] != 2 or len(later) != later[-1] - 1):
+        raise ApprovalError("row-invalid")
+
+    def read(path: Path, **kwargs: Any) -> dict[str, Any] | None:
+        try:
+            return _read_row(path, "adoption", issue, stage, **kwargs)
+        except ApprovalError:
+            raise
+        except OSError:
+            # an lstat that is not "no such file" (permission, not a directory)
+            raise ApprovalError("row-invalid") from None
+
+    first = read(round_1)
+    if first is None:
+        if later:  # a .rN file with no round-1 file
+            raise ApprovalError("row-invalid")
+        return {}
+    rows = {1: first}
+    for n in later:
+        row = read(directory / found[n], round=n)
+        if row is None:  # the file vanished between the scan and the read
+            raise ApprovalError("row-invalid")
+        rows[n] = row
+    return rows
+
+
+def adopt_show(directory: str | Path, issue: int, stage: str) -> dict[str, Any]:
+    """The row of the latest round of (issue, stage)."""
+    rows = _rounds(Path(directory), issue, stage)
+    if not rows:
         raise ApprovalError("no-row")
-    return row
+    return rows[max(rows)]
 
 
 # --- approval rows ------------------------------------------------------------
diff --git a/tests/issue_pipeline/test_approval_record.py b/tests/issue_pipeline/test_approval_record.py
index 23ebd3ca3..ae9ae2ca4 100644
--- a/tests/issue_pipeline/test_approval_record.py
+++ b/tests/issue_pipeline/test_approval_record.py
@@ -586,3 +586,212 @@ def test_record_create_still_works_when_the_latest_adoption_row_is_settled(
     made = _create(adir, "label", "e1")
     assert made["result"] == "created"
     assert ar.record_show(adir, 9, "plan", H1)["state"] == "recorded"
+
+
+# --- issue 1626 Task 2: the round lookup helper _rounds, read through adopt_show ------------
+
+
+def _listing(d: Path) -> list[str]:
+    return sorted(os.listdir(d))
+
+
+def _history(d: Path, issue: int, stage: str, last: int) -> None:
+    """Round 1 up to round ``last``: every earlier round ``settled``, the last ``reserved``."""
+    for n in range(1, last + 1):
+        _put_adoption_row(
+            d,
+            issue,
+            stage,
+            "settled" if n < last else "reserved",
+            rnd=n,
+            dispatch_id=f"ctx_{n}" if n < last else None,
+        )
+
+
+def test_adopt_show_returns_the_latest_round_row(adir: Path) -> None:
+    _history(adir, 5, "plan", 3)
+    row = ar.adopt_show(adir, 5, "plan")
+    assert (row["round"], row["state"]) == (3, "reserved")
+    # a round-1-only folder reads exactly as before: no round key, round 1's row
+    _put_adoption_row(adir, 6, "plan", "reserved")
+    assert "round" not in ar.adopt_show(adir, 6, "plan")
+
+
+def test_the_latest_of_rounds_2_to_10_is_10_by_number_not_by_name(adir: Path) -> None:
+    _history(adir, 5, "plan", 10)
+    assert ar.adopt_show(adir, 5, "plan")["round"] == 10
+    assert "adoption-5-plan.r10.json" in _listing(adir)
+
+
+def test_a_round_10_file_with_no_round_9_is_row_invalid_and_writes_nothing(
+    adir: Path,
+) -> None:
+    _history(adir, 5, "plan", 8)
+    _put_adoption_row(adir, 5, "plan", "reserved", rnd=10)
+    before = _listing(adir)
+    with pytest.raises(ar.ApprovalError) as err:
+        ar.adopt_show(adir, 5, "plan")
+    assert err.value.reason == "row-invalid"
+    assert _listing(adir) == before
+
+
+def _gap(d: Path, tmp: Path) -> None:
+    _history(d, 5, "plan", 3)
+    (d / "adoption-5-plan.r2.json").unlink()
+
+
+def _orphan_r3(d: Path, tmp: Path) -> None:
+    _put_adoption_row(d, 5, "plan", "settled", dispatch_id="ctx_1")
+    _put_adoption_row(d, 5, "plan", "reserved", rnd=3)
+
+
+def _r2_without_round_1(d: Path, tmp: Path) -> None:
+    _put_adoption_row(d, 5, "plan", "reserved", rnd=2)
+
+
+def _directory_named_like_a_round_file(d: Path, tmp: Path) -> None:
+    _put_adoption_row(d, 5, "plan", "settled", dispatch_id="ctx_1")
+    (d / "adoption-5-plan.r2.json").mkdir()
+
+
+def _dangling_symlink(d: Path, tmp: Path) -> None:
+    _put_adoption_row(d, 5, "plan", "settled", dispatch_id="ctx_1")
+    os.symlink(tmp / "nowhere.json", d / "adoption-5-plan.r2.json")
+
+
+def _symlink_to_a_real_file(d: Path, tmp: Path) -> None:
+    _put_adoption_row(d, 5, "plan", "settled", dispatch_id="ctx_1")
+    real = _put_adoption_row(tmp, 5, "plan", "reserved", rnd=2)
+    os.symlink(real, d / "adoption-5-plan.r2.json")
+
+
+def _damaged_round_file(d: Path, tmp: Path) -> None:
+    _put_adoption_row(d, 5, "plan", "settled", dispatch_id="ctx_1")
+    (d / "adoption-5-plan.r2.json").write_text("{not json")
+
+
+@pytest.mark.parametrize(
+    "build",
+    [
+        _gap,
+        _orphan_r3,
+        _r2_without_round_1,
+        _directory_named_like_a_round_file,
+        _dangling_symlink,
+        _symlink_to_a_real_file,
+        _damaged_round_file,
+    ],
+)
+def test_a_damaged_round_history_is_row_invalid_and_writes_nothing(
+    adir: Path, tmp_path: Path, build
+) -> None:
+    other = tmp_path / "elsewhere"
+    other.mkdir()
+    build(adir, other)
+    before = _listing(adir)
+    with pytest.raises(ar.ApprovalError) as err:
+        ar.adopt_show(adir, 5, "plan")
+    assert err.value.reason == "row-invalid"
+    assert _listing(adir) == before  # no next-round file and no stray file
+
+
+def test_leftover_tmp_and_look_alike_names_are_ignored(adir: Path) -> None:
+    _put_adoption_row(adir, 5, "plan", "settled", dispatch_id="ctx_1")
+    for name in (
+        "adoption-5-plan.r2.json.tmp",
+        "adoption-5-plan.json.abc123.tmp",
+        "adoption-5-plan.r1.json",
+        "adoption-5-plan.r02.json",
+        "adoption-5-plan.r2.json.bak",
+        "adoption-5-plan.r0.json",
+    ):
+        (adir / name).write_text("junk")
+    before = _listing(adir)
+    row = ar.adopt_show(adir, 5, "plan")
+    assert row["state"] == "settled" and "round" not in row
+    assert _listing(adir) == before
+
+
+def test_an_oserror_from_the_scan_is_row_invalid_not_a_traceback(
+    adir: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    _put_adoption_row(adir, 5, "plan", "reserved")
+
+    def boom(path: object) -> object:
+        raise PermissionError("denied")
+
+    with monkeypatch.context() as m:
+        m.setattr(ar.os, "scandir", boom)
+        with pytest.raises(ar.ApprovalError) as err:
+            ar.adopt_show(adir, 5, "plan")
+    assert err.value.reason == "row-invalid"
+
+
+@pytest.mark.parametrize("suffix", ["plan.json", "plan.r2.json"])
+@pytest.mark.parametrize("error", [PermissionError, NotADirectoryError])
+def test_an_oserror_from_an_lstat_of_a_row_file_is_row_invalid(
+    adir: Path, monkeypatch: pytest.MonkeyPatch, suffix: str, error: type
+) -> None:
+    _history(adir, 5, "plan", 2)
+    real = os.lstat
+
+    def refuse(path: object, *args: object, **kwargs: object):
+        if str(path).endswith(suffix):
+            raise error("refused")
+        return real(path, *args, **kwargs)
+
+    before = _listing(adir)
+    with monkeypatch.context() as m:
+        m.setattr(ar.os, "lstat", refuse)
+        with pytest.raises(ar.ApprovalError) as err:
+            ar.adopt_show(adir, 5, "plan")
+    assert err.value.reason == "row-invalid"
+    assert _listing(adir) == before
+
+
+def test_a_round_file_that_vanishes_after_the_scan_is_row_invalid(
+    adir: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    _history(adir, 5, "plan", 2)
+    real = ar._read_row
+
+    def vanished(path: Path, *args: object, **kwargs: object):
+        if path.name.endswith(".r2.json"):
+            return None  # what _read_row returns for a file that is gone
+        return real(path, *args, **kwargs)
+
+    with monkeypatch.context() as m:
+        m.setattr(ar, "_read_row", vanished)
+        with pytest.raises(ar.ApprovalError) as err:
+            ar.adopt_show(adir, 5, "plan")
+    assert err.value.reason == "row-invalid"
+
+
+def test_a_missing_approvals_folder_is_still_no_row(tmp_path: Path) -> None:
+    with pytest.raises(ar.ApprovalError) as err:
+        ar.adopt_show(tmp_path / "nope", 5, "plan")
+    assert err.value.reason == "no-row"
+    empty = tmp_path / "empty"
+    ar.init_dir(empty)
+    with pytest.raises(ar.ApprovalError) as err:
+        ar.adopt_show(empty, 5, "plan")
+    assert err.value.reason == "no-row"
+
+
+def test_a_stage_with_a_dot_is_refused_and_stage_names_do_not_collide(
+    adir: Path,
+) -> None:
+    # a pin, not a red case: _STAGE already rejects a dot, so `plan.r2` is no stage
+    with pytest.raises(ar.ApprovalError) as err:
+        ar.adopt_show(adir, 5, "plan.r2")
+    assert err.value.reason == "bad-stage"
+    # round 1 of stage `plan-r2` is independent of round 2 of stage `plan`
+    _put_adoption_row(adir, 5, "plan-r2", "reserved")
+    _history(adir, 5, "plan", 2)
+    assert ar.adopt_show(adir, 5, "plan-r2")["state"] == "reserved"
+    assert "round" not in ar.adopt_show(adir, 5, "plan-r2")
+    assert ar.adopt_show(adir, 5, "plan")["round"] == 2
+    # and a round file of issue 5 is not a round file of issue 50
+    with pytest.raises(ar.ApprovalError) as err:
+        ar.adopt_show(adir, 50, "plan")
+    assert err.value.reason == "no-row"

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): adopt_show callers outside the diff: _row_facts (src/superclaude/cli/issue_pipeline/cli.py:707) and _classify (src/superclaude/cli/issue_pipeline/discover.py:150) call it with the unchanged three arguments and now get the latest round's row; test_start_fault.py, test_approval_crash.py and test_approval_concurrency.py read it on round-1-only folders. adopt_create and adopt_mark are not changed by this task and still read only the round-1 file.
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t2-red.log and t2-green.log (a green-only task has only the green log) in the same folder.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/issue_pipeline/approval_record.py b/src/superclaude/cli/issue_pipeline/approval_record.py
index 626cf2614..f456bb380 100644
--- a/src/superclaude/cli/issue_pipeline/approval_record.py
+++ b/src/superclaude/cli/issue_pipeline/approval_record.py
@@ -359,14 +359,24 @@ def _rounds(directory: Path, issue: int, stage: str) -> dict[int, dict[str, Any]
     later = sorted(found)
     if later and (later[0] != 2 or len(later) != later[-1] - 1):
         raise ApprovalError("row-invalid")
-    first = _read_row(round_1, "adoption", issue, stage)
+
+    def read(path: Path, **kwargs: Any) -> dict[str, Any] | None:
+        try:
+            return _read_row(path, "adoption", issue, stage, **kwargs)
+        except ApprovalError:
+            raise
+        except OSError:
+            # an lstat that is not "no such file" (permission, not a directory)
+            raise ApprovalError("row-invalid") from None
+
+    first = read(round_1)
     if first is None:
         if later:  # a .rN file with no round-1 file
             raise ApprovalError("row-invalid")
         return {}
     rows = {1: first}
     for n in later:
-        row = _read_row(directory / found[n], "adoption", issue, stage, round=n)
+        row = read(directory / found[n], round=n)
         if row is None:  # the file vanished between the scan and the read
             raise ApprovalError("row-invalid")
         rows[n] = row
diff --git a/tests/issue_pipeline/test_approval_record.py b/tests/issue_pipeline/test_approval_record.py
index 53583bdde..ae9ae2ca4 100644
--- a/tests/issue_pipeline/test_approval_record.py
+++ b/tests/issue_pipeline/test_approval_record.py
@@ -727,6 +727,28 @@ def test_an_oserror_from_the_scan_is_row_invalid_not_a_traceback(
     assert err.value.reason == "row-invalid"
 
 
+@pytest.mark.parametrize("suffix", ["plan.json", "plan.r2.json"])
+@pytest.mark.parametrize("error", [PermissionError, NotADirectoryError])
+def test_an_oserror_from_an_lstat_of_a_row_file_is_row_invalid(
+    adir: Path, monkeypatch: pytest.MonkeyPatch, suffix: str, error: type
+) -> None:
+    _history(adir, 5, "plan", 2)
+    real = os.lstat
+
+    def refuse(path: object, *args: object, **kwargs: object):
+        if str(path).endswith(suffix):
+            raise error("refused")
+        return real(path, *args, **kwargs)
+
+    before = _listing(adir)
+    with monkeypatch.context() as m:
+        m.setattr(ar.os, "lstat", refuse)
+        with pytest.raises(ar.ApprovalError) as err:
+            ar.adopt_show(adir, 5, "plan")
+    assert err.value.reason == "row-invalid"
+    assert _listing(adir) == before
+
+
 def test_a_round_file_that_vanishes_after_the_scan_is_row_invalid(
     adir: Path, monkeypatch: pytest.MonkeyPatch
 ) -> None:
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/issue_pipeline/approval_record.py:239-242 anchor="or an `OSError` from the scan or an `lstat` is `row-invalid`" chk=n,n,n,y family=lstat-oserror fix=Map an OSError from the two _read_row calls of _rounds to row-invalid and add a monkeypatched os.lstat test covers="an `OSError` from the scan or an `lstat` is `row-invalid`" first=A1 origin=new: `_read_row` catches only `FileNotFoundError` from `os.lstat`, so a `PermissionError` or `NotADirectoryError` from the round-1 lstat or a round-file lstat escapes `_rounds` and `adopt_show` as a raw `OSError`; only the scan is mapped. No test exercises an lstat `OSError`.
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/issue_pipeline/approval_record.py:226:def _read_row(
src/superclaude/cli/issue_pipeline/approval_record.py:276:        existing = _read_row(path, "adoption", issue, stage)
src/superclaude/cli/issue_pipeline/approval_record.py:313:        row = _read_row(path, "adoption", issue, stage)
src/superclaude/cli/issue_pipeline/approval_record.py:365:            return _read_row(path, "adoption", issue, stage, **kwargs)
src/superclaude/cli/issue_pipeline/approval_record.py:421:        if _read_row(_adoption_path(d, issue, stage), "adoption", issue, stage) is None:
src/superclaude/cli/issue_pipeline/approval_record.py:429:        row = _read_row(path, "approval", issue, stage, plan_hash)
src/superclaude/cli/issue_pipeline/approval_record.py:461:    row = _read_row(
src/superclaude/cli/issue_pipeline/approval_record.py:645:        row = _read_row(path, "approval", issue, stage, plan_hash)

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
