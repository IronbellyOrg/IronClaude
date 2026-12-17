# Reviewer 1 brief (persona: analyzer; model class: opus alias)

You audit a PLAN against its SPEC before any code is written (UC-1, pre-execution). You are read-only: use only Read, Grep and Glob. Run no shell, no git, edit nothing. Audit the hunks below and what you can Read from the repository root `/home/coder/workspaces/worktrees/IronClaude/issue-820`.

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222150/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222150/TASK-WF-issueSummary-20261203-222150.md`. Read both in full first.

Your lens (analyzer): find where the plan would produce wrong code or wrong behaviour: task order and dependencies that cannot be met, acceptance bullets that cannot be checked, claims about existing code that are false, races and data-loss risks in the design the plan prescribes. Do not repeat style points.

Return ONE markdown card in your final message (the orchestrator saves it). Required shape:

1. `## Verdict` one line: PASS or FAIL for the plan as it stands, with one sentence why.
2. `## Deviations` a table with columns: id (D-1...), location (file:line, plan or repo), claim (one sentence), label (HIGH, MEDIUM or LOW), grade, evidence (a short verbatim quote with its file:line), fix (one sentence).
   Grade each row exactly as one of: `Blocking (Decision)`, `Blocking (Missing)`, `Blocking (Safety)`, `Medium:` or `Note:`. A row is Blocking only when correcting it would change a named decision, required behaviour or acceptance check the plan rests on (Decision), a required deliverable or step named by the spec is absent in substance (Missing), or following the plan would lose or expose data or break a safety boundary (Safety); say which and name the affected task. A real weakness nothing named rests on is `Medium:`; wording, formatting or a wrong label on a true statement is `Note:`. The label (HIGH/MEDIUM/LOW) is information, not the grade.
3. `## Checked, no defect` a bullet list of what you checked and found sound (a zero-finding area is valid; say what you checked).
4. `## Self-reported confidence` a number 0.00 to 1.00, then the line `reviewer_model_self_report: <the model you are running as>`.

Rules: every citation is `file:line` and must be re-read by you before you quote it; tag any claim you cannot cite as `[INFERRED]` at the start of the line; findings you cannot tag either way are dropped. Do not invent requirements. A review that finds nothing must say what it checked.

## T1 card excerpt

### Deviations and risks (analyzer slice)

1. Dependency order defect: Task 2 declares `Depends on: Task 1` (plan line 40) but its third acceptance bullet (plan line 47) needs "the longer name list of Task 3". Task 2 cannot meet that bullet until Task 3 exists.
2. Window mismatch: `cycle.slo_numbers` applies the 7-day window only to cycle lines (cycle.py:2362); the p95 wait and the claimed share use every launched line read. Task 5 (plan line 82) puts `window_days` in the report, which can read as if all four numbers cover 7 days.
3. The plan edits the design (Task 9) after the code (Tasks 1-8): acceptable, but Task 9 says no sentence may still call the SLO caller "future work" while the first live enable date is still open.
4. Rotation race: Task 1 says a duplicate-identity handle is skipped and "the walk continues with the next name". After a rotation mid-read the file that held the newest older lines may now sit under the next name; the plan's acceptance covers duplicates (plan line 36) but not a line lost between two renames.
5. The Constraints section (plan line 20) says no task edits the live-test record; consistent with docs/designs/issue-watcher.md:33.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:21:50Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-820 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-820

(index_state is not fresh: do not call codegraph; use Read, Grep and Glob only.)

### src/superclaude/cli/issue_watch/audit.py:131-138

```python
ROTATE_BYTES = 5 * 1024 * 1024
_ROTATIONS = 4

# Read budget of ``AuditLog.read_tail`` for ``status``: bytes read in total, across
# the current file and ``.1``. Unmeasured; tune after the FU-1 live numbers. It must
# stay below ``ROTATE_BYTES`` (a pin test checks it): the reader's race argument
# depends on it (design section 5.4).
STATUS_TAIL_BYTES = 256 * 1024
```

### src/superclaude/cli/issue_watch/audit.py:243-258

```python
    def rotate_if_needed(self) -> None:
        """Rotate at ``ROTATE_BYTES`` or more; call only with the lock held."""
        try:
            size = os.stat(self.path).st_size
        except FileNotFoundError:
            return
        if size < ROTATE_BYTES:
            return
        base = str(self.path)
        for n in range(_ROTATIONS - 1, 0, -1):
            try:
                os.replace(f"{base}.{n}", f"{base}.{n + 1}")
            except FileNotFoundError:
                pass
        os.replace(base, f"{base}.1")
        _fsync_dir(self.state_dir)
```

### src/superclaude/cli/issue_watch/audit.py:270-317

```python
        remaining = budget_bytes
        names: list[str] = []
        raw_current: list[bytes] = []
        raw_older: list[bytes] = []
        read_error: str | None = None
        exhausted = False
        with contextlib.ExitStack() as stack:
            try:
                current = stack.enter_context(open(self.path, "rb"))
            except FileNotFoundError:
                current = None
            except OSError:
                return AuditTail((), 0, (), False, "audit_unreadable")
            reached_start = True  # a missing current file has nothing newer
            if current is not None:
                try:
                    size = os.fstat(current.fileno()).st_size
                    sl = _tail_raw_lines(current, size, remaining)
                except OSError:
                    return AuditTail((), 0, (), False, "audit_unreadable")
                raw_current = sl.lines
                remaining -= sl.consumed
                reached_start = sl.reached_start
                if sl.consumed > 0:
                    names.append(self.path.name)
                if not reached_start or remaining <= 0:
                    exhausted = True  # conservative when no budget is left for .1
            if reached_start and remaining > 0:
                older_path = self.path.with_name(self.path.name + ".1")
                try:
                    older = stack.enter_context(open(older_path, "rb"))
```

### src/superclaude/cli/issue_watch/cycle.py:2343-2373

```python
def slo_numbers(lines: Iterable[dict], doc: StoreDoc, now: datetime) -> SloNumbers:
    """Reduce audit lines (oldest first) and the store to the four SLO numbers.

    Pure: no I/O. Dry-run lines count toward none of (a) to (c). A line that
    lacks a field, or holds a malformed time, drops out of the number that
    needs it and never raises.
    """
    waits: list[float] = []
    cycles = ok_cycles = 0
    launched: list[tuple[int, datetime]] = []
    claimed: dict[int, list[datetime]] = {}
    for ln in lines:
        if not isinstance(ln, dict) or ln.get("dry_run") is True:
            continue
        ts = _line_time(ln, "ts")
        if ts is None:
            continue
        kind, reason = ln.get("kind"), ln.get("reason")
        if kind == "cycle":
            if ts < now - _SLO_WINDOW or reason in _SLO_EXCLUDED_REASONS:
                continue
            cycles += 1
            ok_cycles += ln.get("exit") == 0
        elif kind == "decision" and type(ln.get("issue")) is int:
            if reason == "launched":
                launched.append((ln["issue"], ts))
                approved = _line_time(ln, "approved_at")
                if approved is not None:
                    waits.append((ts - approved).total_seconds())
            elif reason == "claimed":
                claimed.setdefault(ln["issue"], []).append(ts)
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 reader built (status field or command) | T1-1 | covered by Tasks 5 and 7 (matcher: none) | plan lines 78-119 |
| INF-002 reach audit.jsonl.2 to .4 | T1-2 | covered by Task 3 (matcher: Task 2, false hit) | plan line 52 |
| INF-003 bigger read budget | T1-3 | covered by Task 3 (matcher: none) | plan line 56 |
| INF-004 handle-identity guard first (DC-1) | T1-4 | covered by Task 1 | plan line 28 |
