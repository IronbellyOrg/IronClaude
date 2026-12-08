## T1 card excerpt

Persona lens: qa. Own coverage and acceptance: audit the coverage matrix AGAINST the spec body below; surface any requirement-bearing span absent from the matrix, and any acceptance criterion that does not demonstrate its task.

Task for you: audit the PLAN against the SPEC (pre-execution review, UC-1). The spec is the issue summary at `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-072255/source.md`; the plan is `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-072255/TASK-WF-issueSummary-20261203-072255.md`. You are read-only: never edit, never run a shell. Read the two files and the code they name (Read, Grep, Glob only). Look for concrete defects: a requirement of the spec with no task, a task whose acceptance criterion cannot be met or does not test what it claims, a wrong file, symbol, line or command, a wrong task order or dependency, or a contradiction between tasks. Do not confirm the plan is good; report defects with evidence. A zero-defect answer is allowed, but then say exactly what you checked.

Grade each finding by consequence: Blocking only when correcting it changes a named decision, required behaviour or acceptance check the plan rests on (say which), or a required item is missing, or following the plan would lose or expose data or act outside scope. Medium = a real defect nothing named rests on. Note = form only (wording, a wrong line number on a true statement).

Orchestrator T1 card (excerpt, full text in `.dev/reflect/pre-issueSummary-20261203072554/artifacts/t1-card.md`): the T1 pass found 10 inferred requirements, 9 of 10 matched by a crude containment rule (coverage_pct_union 0.9), and 4 candidate findings: F1 Task 3's acceptance criterion cannot hold because `mailbox_arrival` is the time the coordinator READ the message; F2 the `[ASK-RELAY]` decision is pre-set to options a plus c; F3 the `automations list` cleanup check in Task 8 is not a command the harness uses; F4 Task 8's retry wording is vague. Treat these as leads, not facts: confirm or reject each from the code, then add your own.

Return a card in this exact shape, nothing else:

```
reviewer: <N> persona: <persona> model_self_report: <one line>
## Findings
- id: F1 | grade: Blocking|Medium|Note | where: <plan file:line> | spec: <source.md:line or n/a> | claim: <one line> | consequence: <what changes if corrected> | evidence: <file:line citations you Read, with a short verbatim quote>
## Checked and found sound
- <one line each: what you checked and why it holds>
## Self-assessed confidence: <0.00-1.00>
```

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T07:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1118 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1118 (do not call codegraph; use Read, Grep, Glob)

### src/superclaude/cli/sweep/asks.py:341-352

```python
    def is_copy(ask: AskEvidence) -> bool:
        m = index.get(ask.record_uuid)
        if m is None:
            return False
        for b, q in bash:
            if not q or not (q in ask.question or ask.question in q):
                continue
            low, high = sorted((m, b))
            if not any(_is_human_reply(r) for r in records[low + 1 : high]):
                return True
        return False
```

### tests/paid/timing.py:185-202

```python
def mailbox_arrival(path: Path, ask_id: str) -> datetime | None:
    """Time of the first coordinator tool result that holds the relay message of ``ask_id``.

    The message reached the coordinator's mailbox; it is NOT the owner-visible relay line."""
    for rec in records(path):
        message = rec.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if rec.get("type") != "user" or not isinstance(content, list):
            continue
        for block in content:
            if (
                isinstance(block, dict)
                and block.get("type") == "tool_result"
                and ask_id in str(block.get("content"))
                and "Ask relay" in str(block.get("content"))
            ):
                return parse_time(rec.get("timestamp"))
    return None
```

### tests/paid/timing.py:205-223

```python
def outstanding_bash(path: Path, needle: str) -> str | None:
    """Id of the first Bash tool use whose command holds ``needle`` and has no tool result yet."""
    ...
    return next((i for i, c in calls if needle in c and i not in done), None)
```

### tests/paid/harness.py:448-470

```python
        reply = self.orca.call(*argv)                    # line 448
        ...
        self.net_installed_at = time.time()              # line 454, after the create call returned
        ...
            if path.stem in known or path.stat().st_mtime < self.net_installed_at:   # line 470
```

### tests/paid/test_terminal_asks_real.py:371-384

```python
            busy = suite.wait_for(
                lambda: timing.outstanding_bash(suite.coordinator_transcript(), "sleep 240"), 180)
            notes["coordinator_busy"] = bool(busy)
            assert busy, "the coordinator did not start its long Bash step"
            worker, when, ask_id = marker_worker(suite, "c5-worker", notes)
            delivered_within_limit(suite, when, ask_id, notes)
```

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-072255/source.md:1-28

The whole spec (28 lines): read it in full from that file; every line is in scope for the coverage audit.

## Coverage slice

| Requirement (inferred, source.md line) | Matcher result | Real task |
|---|---|---|
| INF-001 substring marker comparison (11) | Task 1 (0.80) | Task 1 |
| INF-002 loose and one-time C5 sleep check (11) | none (0.50) | Tasks 2, 3 |
| INF-003 automation timing window (11) | Task 3 (0.71) | Task 4 |
| INF-004 make the coordinator print the [ASK-RELAY] line (11) | Task 4 (0.83) | Tasks 5, 6 |
| INF-005 run C1 to C6 to a recorded PASS or FAIL (11) | Task 8 (1.00) | Task 8 |
| INF-006 work starts from integration (11) | Task 3 (0.67) | Constraints |
| INF-007 owner lifted the budget cap (11) | Task 7 (0.70) | Task 7 |
| INF-008 the "Use A" vs "Use A or B?" test (18) | Task 2 (0.80) | Task 1 |
| INF-009 unit tests for findings 2 to 4 without paid spend (22) | Task 3 (0.63) | Tasks 2, 3, 4 |
| INF-010 decide the ASK-RELAY printing before any paid rerun (7) | Task 5 (0.64) | Constraints, Task 5 |
