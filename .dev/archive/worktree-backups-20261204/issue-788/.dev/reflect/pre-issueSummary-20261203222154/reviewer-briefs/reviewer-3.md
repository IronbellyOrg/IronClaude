# Reviewer brief 3 (persona: refactorer, model class: opus)

Mode: UC-1 (pre-execution). Driving spec: /home/coder/workspaces/worktrees/IronClaude/issue-788/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/source.md. Tasklist under review: /home/coder/workspaces/worktrees/IronClaude/issue-788/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md. You are read-only: return findings, write no file, run no command. Audit the supplied hunks and what you can Read, Grep or Glob.

Task for the refactorer lens: check structure and tech debt. Does the plan fit the repo's test conventions, avoid duplication (reuse over copy), order its tasks correctly, and avoid adding anything beyond the spec? Does a reasonable implementer, following only the plan, produce a test that can pass? Grade each finding: blocking (decision, missing, safety) or medium or note, and cite file:line you Read.

## T1 card excerpt

## Structural and tech-debt section

- The plan adds one new test file and no source file (plan line 19). Self-contained helpers copy the pattern of test_handoff_crash.py:19-74, which is the repo's own convention (no shared conftest helper is imported).
- Task 2 depends on Task 1 through a shared in-file helper (plan lines 47-49); the dependency ordering is valid (lower K only).
- Known limit: the approvals directory check counts `adoption-*.json` files and relies on the file naming in `_adoption_path` (approval_record.py, name seen in tests/issue_pipeline/test_approval_record.py:219).

## Grounding hunks

codegraph run state: index_state=error checked_at=2026-12-03T22:18Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-788 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-788

### tests/issue_pipeline/test_handoff_crash.py:19-74

```python
T = "2026-12-01T10:00:00Z"
H = "ab" * 32
NONCE = "0123456789abcdef" * 2
RESERVE = {
    "cleanup.claim": "retired",
    "cleanup.by": "coord_1",
    "cleanup.at": T,
    "execution.nonce": NONCE,
    "execution.start_intent_id": "intent_1",
}


def _fields() -> dict[str, Any]:
    return {
        "repo": "Owner/repo",
        "issue": 9,
        "stage": "implement",
        "level": "full",
        "worktree_path": "/tmp/wt/issue-9",
        "worktree_key": "wt-key-9",
        "branch": "me/issue-9",
        "claim": {
            "operation_id": None,
            "session_id": "sess_1",
            "terminal": "term_1",
            "started_at": T,
        },
        "inputs": {
            name: {"path": f".dev/issues/9/{name}", "sha256": H}
            for name in ho.INPUT_NAMES
        },
        "worktree": {"status": "reused", "first_tab": "closed", "warnings": []},
        "outcome": "ready",
        "reason": None,
    }


def _killed_after(code: str, directory: Path) -> None:
    """Run ``code`` (with ``ho`` and ``d`` bound) in a child; it SIGKILLs itself at the end."""
    script = (
        "import os, signal\n"
        "from superclaude.cli.issue_pipeline import handoff as ho\n"
        f"d = {str(directory)!r}\n"
        f"{code}\n"
        "os.kill(os.getpid(), signal.SIGKILL)\n"
    )
    proc = subprocess.run(
        [sys.executable, "-c", script], capture_output=True, timeout=60
    )
    assert proc.returncode == -9, proc.stderr.decode()[-300:]


def _made(tmp_path: Path) -> tuple[str, Path]:
    res = ho.create(tmp_path, _fields())
    assert res["status"] == "written"
    return res["handoff_id"], tmp_path / "handoff" / f"{res['handoff_id']}.json"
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

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| Task 1 and Task 2 ordering and shared helper | C-05 | Task 2 depends on Task 1 | plan lines 47-49 |
| New file only, no source change | C-06 | stated in Constraints | plan line 19 |
