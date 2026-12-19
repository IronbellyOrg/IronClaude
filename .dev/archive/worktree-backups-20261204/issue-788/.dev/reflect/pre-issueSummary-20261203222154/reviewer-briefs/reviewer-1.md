# Reviewer brief 1 (persona: analyzer, model class: sonnet)

Mode: UC-1 (pre-execution). Driving spec: /home/coder/workspaces/worktrees/IronClaude/issue-788/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/source.md. Tasklist under review: /home/coder/workspaces/worktrees/IronClaude/issue-788/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md. You are read-only: return findings, write no file, run no command. Audit the supplied hunks and what you can Read, Grep or Glob.

Task for the analyzer lens: check whether the plan's test steps are TRUE against the real helper code (does each call, argument, refusal reason and end state the plan states actually happen?), and whether any step would fail or pass vacuously. Classify any divergence as authorized, necessary, drift or regression where it applies; a UC-1 plan has no diff, so most findings are plan-versus-source contradictions or missing requirements. Grade each finding: blocking (decision, missing, safety) or medium or note, and cite file:line you Read.

## T1 card excerpt

## Root-cause and deviation section

- No deviation exists in UC-1 (no code diff). Plan-versus-source checks that held on re-Read: `adopt_create` refuses an existing reserved or uncertain row with `uncertain-launch` and a started row with `already-started` (src/superclaude/cli/issue_pipeline/approval_record.py:235-265); `adopt_mark` allows reserved to uncertain, uncertain to started, and refuses started to started with `bad-move` (approval_record.py:268-298); a second `start-reserved` mark carrying execution keys is refused as `execution-key-misplaced` (src/superclaude/cli/issue_pipeline/handoff.py:475-481, 581-612); the pointer is written by the `coordinator-agent-started` mark (handoff.py:642-643) and holds only the handoff id (handoff.py:548-578).
- Possible scope note: the source says "one fault test" (source.md:11); the plan adds two test functions that share one helper (plan lines 30 and 49). One scenario in two functions, same file; no new behaviour.
- Possible plan gap: the second-wake path in the real coordinator skips H5 to H8 and goes to H9 (src/superclaude/core/WORKER-CONTRACT.md:429); the plan's Task 1 additionally calls `adopt_create` and a second mark, which are stricter than the coordinator's own path but still true refusals.

## Grounding hunks

codegraph run state: index_state=error checked_at=2026-12-03T22:18Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-788 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-788

### src/superclaude/cli/issue_pipeline/approval_record.py:235-298

```python
def adopt_create(
    directory: str | Path, issue: int, stage: str, now: str | None = None
) -> dict[str, Any]:
    """Reserve (issue, stage). Only the caller that gets ``created`` may start a worker.

    An existing ``reserved`` or ``uncertain`` row refuses with ``uncertain-launch``
    (a start may or may not have happened; never start again), a ``started`` row
    with ``already-started``.
    """
    d = Path(directory)
    path = _adoption_path(d, issue, stage)
    with _Guard(d):
        existing = _read_row(path, "adoption", issue, stage)
        if existing is not None:
            raise ApprovalError(
                "already-started"
                if existing["state"] == "started"
                else "uncertain-launch"
            )
        stamp = _need(_TIME, now or _now(), "bad-time")
        row = {
            "kind": "adoption",
            "issue": issue,
            "stage": stage,
            "state": "reserved",
            "dispatch_id": None,
            "created_at": stamp,
            "updated_at": stamp,
        }
        _write_row(path, row)
        return {"result": "created", "row": row}


def adopt_mark(
    directory: str | Path,
    issue: int,
    stage: str,
    state: str,
    dispatch_id: str | None = None,
    now: str | None = None,
) -> dict[str, Any]:
    """``reserved`` to ``started`` (needs a Dispatch id) or ``uncertain``; ``uncertain`` to ``started``."""
    d = Path(directory)
    path = _adoption_path(d, issue, stage)
    if state not in ("started", "uncertain"):
        raise ApprovalError("bad-move")
    if state == "started":
        _need(_ID, dispatch_id or "", "bad-dispatch-id")
    with _Guard(d):
        row = _read_row(path, "adoption", issue, stage)
        if row is None:
            raise ApprovalError("no-row")
        if (row["state"], state) not in (
            ("reserved", "started"),
            ("reserved", "uncertain"),
            ("uncertain", "started"),
        ):
            raise ApprovalError("bad-move")
        row["state"] = state
        if state == "started":
            row["dispatch_id"] = dispatch_id
        row["updated_at"] = _need(_TIME, now or _now(), "bad-time")
        _write_row(path, row)
        return {"result": "marked", "row": row}
```

### src/superclaude/cli/issue_pipeline/handoff.py:475-490

```python
def _check_move(doc: dict[str, Any], to_state: str, sets: dict[str, Any]) -> None:
    """Refuse a move the state machine does not allow; never a backward one."""
    cur = doc["state"]
    _need(to_state in STATES, "bad-state")
    if to_state == cur:
        _need(bool(sets), "no-change")
        _need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")
        return
    if cur == "handed-off" and to_state == "settled":
        _need(doc["outcome"] != "ready", "settle-not-allowed")
        _need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")
        return
    _need(STATES.index(to_state) > STATES.index(cur), "backward-move")
    _need(_FORWARD[cur] == to_state, "skipped-state")
    for key in sets:
        _need(_EXEC_WITH.get(key, to_state) == to_state, "execution-key-misplaced")
```

### src/superclaude/cli/issue_pipeline/handoff.py:548-578

```python
def write_dispatch_pointer(issue_dir: str | Path, dispatch_id: str, hid: str) -> str:
    """Write ``handoff/by-dispatch/<dispatch_id>`` holding only ``hid``.

    Returns ``written`` or ``already`` (identical content); a pointer that
    names a different handoff is refused with ``pointer-conflict``.
    """
    _need(
        _ok(_ID, dispatch_id) and dispatch_id not in (".", ".."),
        "bad-dispatch-id",
    )
    _need(isinstance(hid, str) and _HID.fullmatch(hid) is not None, "bad-handoff-id")
    base = Path(issue_dir)
    folder = base / HANDOFF_DIR
    if base.is_symlink() or folder.is_symlink() or not folder.is_dir():
        raise HandoffError("symlink-parent")
    sub = folder / DISPATCH_DIR
    if sub.is_symlink() or (sub.exists() and not sub.is_dir()):
        raise HandoffError("bad-dir")
    sub.mkdir(mode=0o700, exist_ok=True)
    os.chmod(sub, 0o700)
    data = f"{hid}\n".encode()
    try:
        if _publish(sub, dispatch_id, data):
            return "written"
        fd = os.open(sub / dispatch_id, os.O_RDONLY | os.O_NOFOLLOW)
        with os.fdopen(fd, "rb") as handle:
            same = handle.read(256) == data
    except OSError:
        raise HandoffError("pointer-unreadable") from None
    _need(same, "pointer-conflict")
    return "already"
```

### src/superclaude/cli/issue_pipeline/handoff.py:633-645

```python
        if target == "coordinator-agent-started":
            _need(new["execution"]["dispatch_id"] is not None, "dispatch-missing")
        validate_record(new)
        _need(setup_hash(new) == new["handoff_sha256"], "partition-mismatch")
        # Every refusal above ran first, so a refused mark never burns the one start.
        try:
            if target == "start-reserved" and doc["state"] != target:
                if not create_start_intent(base, hid):
                    return _result("blocked", doc, "intent-exists", hid)
            elif target == "coordinator-agent-started" and doc["state"] != target:
                write_dispatch_pointer(base, new["execution"]["dispatch_id"], hid)
        except OSError:
            return _result("failed", doc, "write-failed", hid)
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001: lost reply then second wake | C-01 | covered by Task 1 | plan lines 30-35 |
| INF-002: no second start; recovery via adoption row and by-dispatch pointer | C-02 | covered by Task 2 | plan lines 49-54 |
| INF-003: no new code unless a gap; no second per-issue store | C-03 | unmapped by the 0.6 rule (about 0.58); stated in Constraints | plan lines 19-20 |
| INF-004: acceptance (no second start; recovery via row and pointer) | C-04 | covered by Task 2 | plan lines 56-60 |
