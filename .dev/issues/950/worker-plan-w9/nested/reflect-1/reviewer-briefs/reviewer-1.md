# Reviewer brief 1 (persona: analyzer)

## T1 card excerpt

# Tier 1 reflection card (UC-1, orchestrator inline pass)

Mode: pre. Spec: `.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/source.md` (1 line). Tasklist: `.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/TASK-WF-planWorkPackageW-20261201-004017.md` (6 tasks, 4 phases).

### Findings (orchestrator self-review; a self-review is the biased path, so each is a lead for the reviewers)

- F1 (Medium). Plan lines 40 and 55 give per-task `git diff -U0` acceptance lines ("shows one added line for this task"). The plan commits nothing, and Tasks 1 and 2 edit the same file, so after Task 2 the diff against HEAD shows Task 1's added line as well; the criterion can only be read as "the increment since the previous task".
- F2 (Medium). Plan lines 100, 111 and 124 select tests with `-k s13_placement`, `-k cap_sentence` and `-k s13_read_only`, but Tasks 4 to 6 name no test functions, so nothing guarantees those substrings occur in the names the executor chooses.
- F3 (Note). Plan line 87 says `-k liveness-cap-row` "selects exactly two tests"; the two parametrized tests exist at `tests/skills/test_worker_contract.py:1012` and `:1241`, and the baseline run with the new selectors selects 0 today, so the count is checkable.
- F4 (Medium). The S13 row (plan line 34) names the rule `cap_reached` of the `/sc:sweep` report, which no code prints yet (addendum section 7, package W8). The plan states this in its Constraints (plan line 23), so the contract text is inert until W8.
- F5 (Note). The S13 row also names the kind `retry_cap` (StopFailure retries), for which no code or design exists; Constraints bullet 5 (plan line 23) flags it for the owner.

### Risk surface (analyzer slice)

Blast radius of the two edits: `RULE_PHRASES` has five dependents inside the one test module (`tests/skills/test_worker_contract.py:25`, `:856`, `:918`, `:1178`, `:1242`); the contract file has three other readers (`tests/commands/test_worktrees_command.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_implement_commit_rules.py`), which Task 6 runs. The baseline `uv run pytest tests/skills/test_worker_contract.py` gives 808 passed. No test counts the S rows and the write-verb audit does not scan `src/superclaude/core/`, so one added row breaks nothing known. Untested invariant: the sweep sentence is inserted into a one-line paragraph, and an editor that wraps the line would break the single-line check of Task 5.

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

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-001: edit src/superclaude/core/WORKER-CONTRACT.md to add row S13 (hook cap reached) after the S12 row | T1 card | covered (containment Task 1, ratio 0.8889) | source.md:1 |
| INF-002: one sentence in the sweep paragraph making a cap_reached row a trigger for one L1 probe, repeated only after 15 minutes | T1 card | covered (containment Task 2, ratio 0.9231) | source.md:1 |
| INF-003: add the pinned test group liveness-cap-row in tests/skills/test_worker_contract.py | T1 card | covered (containment Task 3, ratio 0.8333) | source.md:1 |
| INF-004: WC-7 and the launch guard stay unchanged. | T1 card | not matched by containment (ratio 0.4) | source.md:1 |
