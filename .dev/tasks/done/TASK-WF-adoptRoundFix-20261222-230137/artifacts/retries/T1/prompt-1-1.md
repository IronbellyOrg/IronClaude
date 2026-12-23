30b8799091ac438fcf46f691ec745df2f477b7e2
Review one task for spec compliance.

Task brief: ## Task 1: Add the `settled` state and the round-aware row check to `approval_record.py`

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. Add `settled` to `ADOPTION_STATES` (line 44). Change the validity predicate in `_row_is_valid` (line 196) to `(state in ("started", "settled")) == (dispatch is not None) or state == "uncertain"`. Give `_read_row` and `_row_is_valid` a keyword-only parameter for the file's round, default none and ignored for approval rows, because approval callers pass `plan_hash` positionally (`approval_record.py:345`, `:561`, `:377-383`): the exact key check at line 184 accepts `_ADOPTION_KEYS` for round 1 (so a `round` key there, including `round: 1`, is `row-invalid`) and `_ADOPTION_KEYS | {"round"}` for a round N file, where `type(row["round"]) is int` and `row["round"] == N` (so `round: 1`, `True` and `"2"` in a `.rN` file are `row-invalid`). `record_create` (line 337) keeps reading only the round-1 path through `_adoption_path` and is not edited otherwise. Update the module docstring: add `settled` to its list of adoption states, say the row is keyed by issue, stage and round, and reword "settled by a person" for an `uncertain` row (lines 9 and 10) to "resolved by a person" so `settled` has one meaning. Add a small test helper that writes an adoption row of any state and round directly with `_write_row` (line 225), for the tasks that need a `settled` row before the public settle exists. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`; they call the private helpers `_read_row` and `_row_is_valid` with a round argument directly, because no public function reads a `.rN` file yet.

Acceptance criteria:
- `ADOPTION_STATES` is `("reserved", "started", "uncertain", "settled")` and a hand-written `settled` row with a valid Dispatch id is accepted by `adopt_show`, while a `settled` row with no Dispatch id is `row-invalid`.
- A legacy round-1 row with exactly the 7 existing keys still reads as before (the pinned assertions of `test_adoption_reserve_start_and_uncertain_paths`, `test_started_needs_a_valid_dispatch_id` and `test_a_structurally_damaged_adoption_row_is_a_closed_refusal` in `tests/issue_pipeline/test_approval_record.py` stay green, including the `already-started` assertion near line 164).
- New tests in `tests/issue_pipeline/test_approval_record.py` call `_read_row` and `_row_is_valid` with a round argument and show: a round-1 file carrying a `round` key (including 1) is `row-invalid`; a `.r2` file with `round` equal to 2 is valid; `.r2` files with `round` 1, `True`, `"2"` or a missing key are `row-invalid`; the approval-row tests that pass `plan_hash` positionally stay green; `record_create` still works when the latest adoption row is `settled`.
- The test helper that writes an adoption row of any state and round exists, is named in the task's body and is used by Tasks 2, 3 and 10.
- The red log `./artifacts/t1-red.log` shows the new tests failing before the change and `./artifacts/t1-green.log` shows `uv run pytest tests/issue_pipeline -q` passing after it.
- Callers that must keep working: `adopt_create` (line 235), `adopt_mark` (line 268), `adopt_show` (line 301) and `record_create` (line 337), all in the same file.

Acceptance criterion ids (in source order):
T1.AC1: `ADOPTION_STATES` is `("reserved", "started", "uncertain", "settled")` and a hand-written `settled` row with a valid Dispatch id is accepted by `adopt_show`, while a `settled` row with no Dispatch id is `row-invalid`.
T1.AC2: A legacy round-1 row with exactly the 7 existing keys still reads as before (the pinned assertions of `test_adoption_reserve_start_and_uncertain_paths`, `test_started_needs_a_valid_dispatch_id` and `test_a_structurally_damaged_adoption_row_is_a_closed_refusal` in `tests/issue_pipeline/test_approval_record.py` stay green, including the `already-started` assertion near line 164).
T1.AC3: New tests in `tests/issue_pipeline/test_approval_record.py` call `_read_row` and `_row_is_valid` with a round argument and show: a round-1 file carrying a `round` key (including 1) is `row-invalid`; a `.r2` file with `round` equal to 2 is valid; `.r2` files with `round` 1, `True`, `"2"` or a missing key are `row-invalid`; the approval-row tests that pass `plan_hash` positionally stay green; `record_create` still works when the latest adoption row is `settled`.
T1.AC4: The test helper that writes an adoption row of any state and round exists, is named in the task's body and is used by Tasks 2, 3 and 10.
T1.AC5: The red log `./artifacts/t1-red.log` shows the new tests failing before the change and `./artifacts/t1-green.log` shows `uv run pytest tests/issue_pipeline -q` passing after it.
T1.AC6: Callers that must keep working: `adopt_create` (line 235), `adopt_mark` (line 268), `adopt_show` (line 301) and `record_create` (line 337), all in the same file.
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: 30b8799091ac438fcf46f691ec745df2f477b7e2
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/approval_record.py b/src/superclaude/cli/issue_pipeline/approval_record.py
index b7bd4a823..2e465c2e9 100644
--- a/src/superclaude/cli/issue_pipeline/approval_record.py
+++ b/src/superclaude/cli/issue_pipeline/approval_record.py
@@ -3,11 +3,12 @@
 Two kinds of row live in an approvals directory of their own, never inside the
 watcher's state directory and never touching ``dispatch.json``:
 
-* An **adoption row** is keyed (issue, stage). It is created before any plan
+* An **adoption row** is keyed (issue, stage, round). It is created before any plan
   exists, so it needs no plan hash. It is the per-issue reservation that stops a
   second start: state ``reserved``, then ``started`` (with the Dispatch id) or
-  ``uncertain`` when ``worker-start`` did not report ready. An ``uncertain`` row is
-  settled by a person or by reading ``worker-list``, never by starting again.
+  ``uncertain`` when ``worker-start`` did not report ready, and ``settled`` once the
+  worker's run is over (a ``settled`` row keeps its Dispatch id). An ``uncertain`` row
+  is resolved by a person or by reading ``worker-list``, never by starting again.
 * An **approval row** is keyed (issue, stage, plan hash) and hangs under the
   adoption row. States: ``recorded``, ``instructed``, ``acked``, ``revoked``.
 
@@ -41,7 +42,7 @@ _HASH = re.compile(r"[0-9a-f]{64}")
 _ID = re.compile(r"[0-9A-Za-z_:.=-]{1,80}")
 _TIME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
 CHANNELS = ("label", "comment", "reply")
-ADOPTION_STATES = ("reserved", "started", "uncertain")
+ADOPTION_STATES = ("reserved", "started", "uncertain", "settled")
 APPROVAL_STATES = ("recorded", "instructed", "acked", "revoked")
 _FORWARD = {"recorded": "instructed", "instructed": "acked"}
 
@@ -175,14 +176,31 @@ def _valid_evidence(entries: object) -> bool:
 
 
 def _row_is_valid(
-    row: object, kind: str, issue: int, stage: str, plan_hash: str | None
+    row: object,
+    kind: str,
+    issue: int,
+    stage: str,
+    plan_hash: str | None,
+    *,
+    round: int | None = None,
 ) -> bool:
-    """Structural check: exact keys, fixed patterns, and the row names its own file's key."""
+    """Structural check: exact keys, fixed patterns, and the row names its own file's key.
+
+    ``round`` is the round of an adoption row's file: ``None`` (or 1) for the legacy
+    round-1 file, whose keys are exactly ``_ADOPTION_KEYS`` (a ``round`` key there is
+    not valid), and N of 2 or more for a ``.rN`` file, which also holds an int ``round``
+    equal to N. It has no meaning for an approval row and is ignored there.
+    """
     if not isinstance(row, dict):
         return False
     keys = _ADOPTION_KEYS if kind == "adoption" else _APPROVAL_KEYS
+    later_round = kind == "adoption" and round is not None and round > 1
+    if later_round:
+        keys = _ADOPTION_KEYS | {"round"}
     if set(row) != keys or row["kind"] != kind:
         return False
+    if later_round and (type(row["round"]) is not int or row["round"] != round):
+        return False
     if row["issue"] != issue or type(row["issue"]) is not int or row["stage"] != stage:
         return False
     if not _matches(_TIME, row["created_at"]) or not _matches(_TIME, row["updated_at"]):
@@ -193,7 +211,9 @@ def _row_is_valid(
             return False
         if dispatch is not None and not _matches(_ID, dispatch):
             return False
-        return (state == "started") == (dispatch is not None) or state == "uncertain"
+        return (state in ("started", "settled")) == (
+            dispatch is not None
+        ) or state == "uncertain"
     return (
         row["state"] in APPROVAL_STATES
         and plan_hash is not None
@@ -204,9 +224,18 @@ def _row_is_valid(
 
 
 def _read_row(
-    path: Path, kind: str, issue: int, stage: str, plan_hash: str | None = None
+    path: Path,
+    kind: str,
+    issue: int,
+    stage: str,
+    plan_hash: str | None = None,
+    *,
+    round: int | None = None,
 ) -> dict[str, Any] | None:
-    """Read one row; a row that is not exactly the expected shape is ``row-invalid``."""
+    """Read one row; a row that is not exactly the expected shape is ``row-invalid``.
+
+    ``round`` is the round of the adoption file being read (see ``_row_is_valid``).
+    """
     try:
         st = os.lstat(path)
     except FileNotFoundError:
@@ -217,7 +246,7 @@ def _read_row(
         row = json.loads(path.read_bytes())
     except (OSError, ValueError):
         raise ApprovalError("row-invalid") from None
-    if not _row_is_valid(row, kind, issue, stage, plan_hash):
+    if not _row_is_valid(row, kind, issue, stage, plan_hash, round=round):
         raise ApprovalError("row-invalid")
     return row
 
diff --git a/tests/issue_pipeline/test_approval_record.py b/tests/issue_pipeline/test_approval_record.py
index fd3539584..23ebd3ca3 100644
--- a/tests/issue_pipeline/test_approval_record.py
+++ b/tests/issue_pipeline/test_approval_record.py
@@ -464,3 +464,125 @@ def test_the_record_create_verb_requires_plan_hash(adir: Path) -> None:
         ],
     )
     assert result.exit_code != 0 and "--plan-hash" in result.output
+
+
+# --- issue 1626 Task 1: the settled state and the round-aware row check ------------
+
+
+def _put_adoption_row(
+    d: Path,
+    issue: int,
+    stage: str,
+    state: str,
+    rnd: int = 1,
+    dispatch_id: str | None = None,
+    **changes: object,
+) -> Path:
+    """Write an adoption row of any state and round straight to its file with ``_write_row``.
+
+    For the tests that need a ``settled`` row or a round file before the public
+    ``adopt_mark`` / ``adopt_create`` can make one. Round ``rnd`` 1 uses the legacy file
+    name and the seven legacy keys; round N (2 or more) uses ``.r<N>.json`` and also a
+    ``round`` key. ``changes`` overwrites or adds keys afterwards, for damaged rows
+    (so ``round=...`` there is a key of the row, not the round to write).
+    """
+    row: dict = {
+        "kind": "adoption",
+        "issue": issue,
+        "stage": stage,
+        "state": state,
+        "dispatch_id": dispatch_id,
+        "created_at": T,
+        "updated_at": T,
+    }
+    suffix = ""
+    if rnd > 1:
+        row["round"] = rnd
+        suffix = f".r{rnd}"
+    row.update(changes)
+    path = d / f"adoption-{issue}-{stage}{suffix}.json"
+    ar._write_row(path, row)
+    return path
+
+
+def test_a_settled_row_with_a_dispatch_id_is_accepted_and_without_one_is_not(
+    adir: Path,
+) -> None:
+    assert ar.ADOPTION_STATES == ("reserved", "started", "uncertain", "settled")
+    _put_adoption_row(adir, 5, "plan", "settled", dispatch_id="ctx_1")
+    assert ar.adopt_show(adir, 5, "plan")["state"] == "settled"
+    _put_adoption_row(adir, 6, "plan", "settled", dispatch_id=None)
+    with pytest.raises(ar.ApprovalError) as err:
+        ar.adopt_show(adir, 6, "plan")
+    assert err.value.reason == "row-invalid"
+
+
+@pytest.mark.parametrize(
+    "extra", [{"round": 1}, {"round": 2}, {"round": True}, {"round": None}]
+)
+def test_a_round_1_file_with_a_round_key_is_row_invalid(
+    adir: Path, extra: dict
+) -> None:
+    path = _put_adoption_row(adir, 5, "plan", "reserved", **extra)
+    with pytest.raises(ar.ApprovalError) as err:
+        ar._read_row(path, "adoption", 5, "plan")
+    assert err.value.reason == "row-invalid"
+    with pytest.raises(ar.ApprovalError) as err:
+        ar.adopt_show(adir, 5, "plan")
+    assert err.value.reason == "row-invalid"
+
+
+def test_a_round_2_file_with_round_equal_to_2_is_valid(adir: Path) -> None:
+    path = _put_adoption_row(adir, 5, "plan", "reserved", rnd=2)
+    row = ar._read_row(path, "adoption", 5, "plan", round=2)
+    assert row is not None and row["round"] == 2 and row["state"] == "reserved"
+    assert ar._row_is_valid(row, "adoption", 5, "plan", None, round=2)
+    # the same row read as a round-1 file has an extra key and is not valid
+    assert not ar._row_is_valid(row, "adoption", 5, "plan", None)
+
+
+@pytest.mark.parametrize("bad", [1, 3, True, "2", None, 2.0])
+def test_a_round_2_file_with_a_wrong_round_value_is_row_invalid(
+    adir: Path, bad: object
+) -> None:
+    path = _put_adoption_row(adir, 5, "plan", "reserved", rnd=2)
+    row = json.loads(path.read_text())
+    row["round"] = bad
+    path.write_text(json.dumps(row))
+    with pytest.raises(ar.ApprovalError) as err:
+        ar._read_row(path, "adoption", 5, "plan", round=2)
+    assert err.value.reason == "row-invalid"
+
+
+def test_a_round_2_file_with_the_round_key_missing_is_row_invalid(adir: Path) -> None:
+    path = _put_adoption_row(adir, 5, "plan", "reserved", rnd=2)
+    row = json.loads(path.read_text())
+    del row["round"]
+    path.write_text(json.dumps(row))
+    with pytest.raises(ar.ApprovalError) as err:
+        ar._read_row(path, "adoption", 5, "plan", round=2)
+    assert err.value.reason == "row-invalid"
+
+
+def test_the_round_argument_is_keyword_only_and_ignored_for_approval_rows(
+    adir: Path,
+) -> None:
+    _adopt_started(adir)
+    _create(adir, "label", "e1")
+    path = _row_path(adir, "approval")
+    # approval callers pass plan_hash positionally; a round has no meaning for them
+    assert ar._read_row(path, "approval", 9, "plan", H1)["state"] == "recorded"
+    assert ar._read_row(path, "approval", 9, "plan", H1, round=2)["state"] == "recorded"
+    row = json.loads(path.read_text())
+    assert ar._row_is_valid(row, "approval", 9, "plan", H1)
+    with pytest.raises(TypeError):
+        ar._read_row(path, "approval", 9, "plan", H1, 2)  # type: ignore[misc]
+
+
+def test_record_create_still_works_when_the_latest_adoption_row_is_settled(
+    adir: Path,
+) -> None:
+    _put_adoption_row(adir, 9, "plan", "settled", dispatch_id="ctx_abc123")
+    made = _create(adir, "label", "e1")
+    assert made["result"] == "created"
+    assert ar.record_show(adir, 9, "plan", H1)["state"] == "recorded"

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b, Grep and Read floor): `_read_row` and `_row_is_valid` have callers only inside src/superclaude/cli/issue_pipeline/approval_record.py (adopt_create, adopt_mark, adopt_show, record_create, record_show, record_mark), none of which pass the new keyword; `ADOPTION_STATES` is read only inside the same file (the `_row_is_valid` state check). No file outside the diff calls the changed functions.
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t1-red.log and t1-green.log in the same folder.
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
