# Reviewer brief 2 (persona: qa)

## T1 card excerpt

# Tier 1 reflection card (UC-1, orchestrator inline pass)

Mode: pre. Spec: `.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/source.md` (1 line). Tasklist: `.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/TASK-WF-planWorkPackageW-20261201-004017.md` (6 tasks, 4 phases).

### Coverage and acceptance (qa slice)

Pass 1 found 0 parsed ids (the regex looks for R-, REQ-, SPEC- and T- ids; the source has none). Pass 2 inferred 6 rows, each quote-pinned to `source.md:1`:

| Row | Quote (verbatim, shortened here only by the table) | Containment match | Ratio |
|---|---|---|---|
| INF-001 | edit src/superclaude/core/WORKER-CONTRACT.md to add row S13 (hook cap reached) after the S12 row | Task 1 | 0.8889 |
| INF-002 | one sentence in the sweep paragraph making a cap_reached row a trigger for one L1 probe, repeated only after 15 minutes | Task 2 | 0.9231 |
| INF-003 | add the pinned test group liveness-cap-row in tests/skills/test_worker_contract.py | Task 3 | 0.8333 |
| INF-004 | WC-7 and the launch guard stay unchanged. | none | 0.4 |
| INF-005 | Follow .dev/issues/950/worker-design/design-addendum-answer4.md sections 3, 6.3, 6.4 and 7. | none | 0.0 |
| INF-006 | Plan only: no code edit, no commit, no push. | none | 0.2 |

coverage_pct (parsed-only) is null; coverage_pct_union is 0.5 (3 of 6). The three unmapped rows are constraints, not deliverables. Content-level reading of each: INF-004 is carried by the plan's Constraints bullet 2 (plan line 20) and by Task 6's test (plan lines 117 to 127); INF-005 is carried by Constraints bullet 4 (plan line 22) and by the addendum-derived texts of Tasks 1 to 3; INF-006 is carried by Constraints bullet 1 (plan line 19) and bullet 7 (plan line 25). `inferred_count` (6) is greater than `parsed_count` (0), so the parse-density guard sets `coverage_degraded: parsed-sparse` and forbids the Tier 1 stop.

### Recommendations (actionability slice)

- Name the test functions of Tasks 4 to 6 and make the `-k` selectors match them (plan lines 93 to 126).
- Restate the per-task diff criteria of Tasks 1 and 2 relative to the previous task's state, or drop them in favour of the pinned tests (plan lines 40 and 55).
- Keep Constraints bullet 5 (plan line 23) as the owner decision about the `retry_cap` clause.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T00:38:07Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-950 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-950

### src/superclaude/core/WORKER-CONTRACT.md:116-120

```text
- A semantic change is a substantive change of the progress token, the contract file or the transcript content. A message arrival or a repeated identical read is not one.
- Starting values: startup grace 10 minutes; a read-only probe after 10 minutes with no semantic change; a named state or an L5 report by 15 minutes after the last semantic change; an unreachable report after 10 minutes of continuous `unverifiable`.

| State | Trigger | Response |
|---|---|---|
```

### src/superclaude/core/WORKER-CONTRACT.md:131-135

```text
| S10 settled | `worker_done` received | None |
| S11 unknown | The deciding evidence is stale or unknown | L1, then as the resulting state; no typed input while S11 |
| S12 API-error halt | Terminal API error in the latest completed worker turn AND every S3 idle-at-prompt condition, with retry/failover completion positively established | L1, then **API-error continuation** (the same L2 allowance) or L5; no generic L3 text or L4 restart on this error |

**Answers and acks.** The coordinator never resends a mailbox copy of an answer; the worker confirms each answer with an ack line (WC-12). The ack timeline, from the moment the answer is sent:
```

### src/superclaude/core/WORKER-CONTRACT.md:305-307

```text
### WC-16. Coordinator loop

The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged an [line cut at 400 chars for the brief; full line in the file]
```

### src/superclaude/core/WORKER-CONTRACT.md:153-155

```text
|---|---|---|---|
| L0 observe | Watch only | Always | None |
| L1 probe | Read-only: `worker-show`, `worker-read --source transcript`, a screen read, the contract `stat` | A trigger fired | Every sweep; at most 2 costly probes per triggered worker per sweep |
```

### tests/skills/test_worker_contract.py:212-222

```python
    "liveness-sweep-and-states": (
        None,
        [
            "at most once every 5 minutes, the coordinator runs one sweep",
            "A message arrival or a repeated identical read is not one",
            "| S9 finished but unreported | Contract present, the brief has no `Command:` line after the step that wrote it,",
            "Token unchanged for W while heartbeats arrive, or the S3 trigger fires;",
            "| S10 settled |",
            "| S11 unknown |",
        ],
    ),
```

### tests/skills/test_worker_contract.py:856-867

```python
def _check_rule(text: str, rule: str) -> None:
    if rule.startswith("api-error-"):
        heading = "**API-error continuation.**"
        assert text.count(heading) == 1, "API-error rule must have one owned subsection"
        text = text.split(heading, 1)[1].split("**The resume note.**", 1)[0]
    ident, phrases = RULE_PHRASES[rule]
    for phrase in phrases:
        assert phrase in text, f"{rule}: missing phrase {phrase!r}"
    if ident is not None:
        assert any(
            ident in line and phrases[0] in line for line in text.splitlines()
        ), f"{rule}: {ident} is not stated on the line carrying {phrases[0]!r}"
```

### tests/skills/test_worker_contract.py:1012-1014

```python
@pytest.mark.parametrize("rule", sorted(RULE_PHRASES))
def test_contract_states_rule(rule):
    _check_rule(_contract(), rule)
```

### tests/skills/test_worker_contract.py:1172-1175

```python
def _patched_copy(tmp_path, monkeypatch, text: str) -> None:
    copy = tmp_path / "WORKER-CONTRACT.md"
    copy.write_text(text, encoding="utf-8")
    monkeypatch.setattr(_THIS, "CONTRACT_PATH", copy)
```

### tests/skills/test_worker_contract.py:1241-1248

```python
@pytest.mark.parametrize("rule", sorted(RULE_PHRASES))
def test_rule_check_fails_when_rule_removed(rule, tmp_path, monkeypatch):
    text = _contract()
    for phrase in RULE_PHRASES[rule][1]:
        text = text.replace(phrase, "")
    _patched_copy(tmp_path, monkeypatch, text)
    with pytest.raises(AssertionError):
        _check_rule(_contract(), rule)
```

### .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/source.md:1-1

```text
Plan work package W9 of issue 950: edit src/superclaude/core/WORKER-CONTRACT.md to add row S13 (hook cap reached) after the S12 row and one sentence in the sweep paragraph making a cap_reached row a trigger for one L1 probe, repeated only after 15 minutes; add the pinned test group liveness-cap-row in tests/skills/test_worker_contract.py. WC-7 and the launch guard stay unchanged. Follow .dev/issues/950/worker-design/design-addendum-answer4.md sections 3, 6.3, 6.4 and 7. Plan only: no code edit, no commit, no push.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-001: edit src/superclaude/core/WORKER-CONTRACT.md to add row S13 (hook cap reached) after the S12 row | T1 card | covered (containment Task 1, ratio 0.8889) | source.md:1 |
| INF-002: one sentence in the sweep paragraph making a cap_reached row a trigger for one L1 probe, repeated only after 15 minutes | T1 card | covered (containment Task 2, ratio 0.9231) | source.md:1 |
| INF-003: add the pinned test group liveness-cap-row in tests/skills/test_worker_contract.py | T1 card | covered (containment Task 3, ratio 0.8333) | source.md:1 |
| INF-004: WC-7 and the launch guard stay unchanged. | T1 card | not matched by containment (ratio 0.4) | source.md:1 |
| INF-005: Follow .dev/issues/950/worker-design/design-addendum-answer4.md sections 3, 6.3, 6.4 and 7. | T1 card | not matched by containment (ratio 0.0) | source.md:1 |
| INF-006: Plan only: no code edit, no commit, no push. | T1 card | not matched by containment (ratio 0.2) | source.md:1 |
