## T1 card excerpt

### Verdict (Tier 1, before calibration)

PASS with notes. Every requirement of the spec, labelled or inferred, is addressed by a task in content. One acceptance line of Task 3 cannot be observed by the executor in the order the plan sets (F1). Two inferred rows are unmatched by the deterministic rule but are covered in the plan's Constraints section and Task 5 acceptance (F2).

### Grounded findings

F1. Medium. Task 3's second acceptance bullet says "Run against the code before Tasks 1 and 2, the None cases fail" (plan line 68). Task 3 depends on Task 2 (plan line 62), so by the time Task 3 runs the production code is already fixed and the executor has no step that restores the pre-fix code. The claim is not checkable in task order. Evidence: plan lines 62 and 68; the pre-fix behaviour is already captured in `.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_before.txt`, so the bullet can cite that file instead of asking for a second run.

F2. Note. Inferred rows `INF-008` (source.md:31, "The change is limited to the files listed under Files ... no pipeline or dispatch wiring") and `INF-009` (source.md:32, "No new lint or type errors introduced") have containment ratios 0.462 and 0.400, below the 0.6 rule, so the matrix marks them unmatched. They are covered in content: the plan's Constraints section restates the file limit, and Task 5 acceptance (plan lines 96 to 98) holds the diff-scope bullet and `make lint`. Evidence: `artifacts/coverage-matrix.md`, plan lines 96 to 98.

F3. Note. Task 5 asserts `removable_reason` is not "frozen plan" for an exempt-only worktree; it does not name the positive value. That is safe, because `removable` can return several other reasons depending on the worktree fixture (`tests/sweep/test_classify.py:2045-2058`, `wtree` defaults).

### Verified as correct (checked against code)

- Every line number and symbol the tasks name exists in the current code: `_RULING_HALT_CODES` at `src/superclaude/cli/sweep/classify.py:105`, `_freeze_codes` at :189-190, `_rule_waiting_signal` at :293-315, `policy_of` at :528-540 (blocked branch :536-539), `classify_all` calls at :1111 and :1140.
- The test anchors exist: `test_resume_needed_alone_is_not_a_frozen_plan` at `tests/sweep/test_classify.py:444`, `test_policy_of_is_independent_of_the_class` at :461 (parameters :450-460, controls :453-455), `test_fr013_frozen_row_makes_its_worktree_a_frozen_plan` at :2207, and the helpers `orca`, `contract`, `row`, `make_ctx`, `run`, `sweep_input`, `wtree`, `by_id`, `UNKNOWN`, `WAITING`.
- The case counts in Task 3 are right: nine cases expect None (four failed, four blocked, one by `blocked_question`) and eight expect "frozen" (seven that must stay frozen, one pinned `E-RESUME-NEEDED`).
- The planned behaviour for a failed row with an exempt code and no Orca row is `UNKNOWN`, the same path as the existing resume test at :444-447 (rule 4 returns None when `_freeze_codes` is empty).
- Task order is sound: Task 2 depends on Task 1, Task 4 on Task 1, Task 5 on Tasks 3 and 4.


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-20T22:39:22Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1363 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1363

### src/superclaude/cli/sweep/classify.py:100-110

```python
POLICY_REPORT_BLOCKED = "report blocked"
POLICY_ASK_COORDINATOR = "ask the coordinator"
POLICY_FROZEN = "frozen"

_RESUME_CODE = "E-RESUME-NEEDED"
_RULING_HALT_CODES = ("E-HALT-QA", "E-NO-RULING")
_SETTLED_OUTCOMES = ("succeeded", "partial", "failed")
_GUARD_REFUSED = "guard refused:"

_STOP_CODE = re.compile(r"\bE-[A-Z0-9]+(?:-[A-Z0-9]+)*\b")
_GATE_LINE = re.compile(
```

### src/superclaude/cli/sweep/classify.py:184-194

```python
def _stop_codes(contract: ContractRecord) -> tuple[str, ...]:
    text = " ".join(t for t in (contract.reason, contract.blocked_question) if t)
    return tuple(dict.fromkeys(_STOP_CODE.findall(text)))


def _freeze_codes(contract: ContractRecord) -> tuple[str, ...]:
    return tuple(c for c in _stop_codes(contract) if c != _RESUME_CODE)


def _ruling_halt(contract: ContractRecord) -> tuple[str, ...]:
    return tuple(c for c in _stop_codes(contract) if c in _RULING_HALT_CODES)
```

### src/superclaude/cli/sweep/classify.py:293-315

```python
def _rule_waiting_signal(row: SessionRow, ctx: SweepContext) -> Classification | None:
    orca, contract = row.orca, row.contract
    if orca is not None and orca.agent_wait is not None:
        since = orca.agent_wait_since  # reserved: no captured field names a wait time
        notes: tuple[str, ...] = ()
        evidence = "agent_wait is non-null (worker-show agentWait)"
        if since is not None and since > ctx.now:
            notes = (NOTE_FUTURE,)
        elif since is not None:
            evidence += f"; waiting since {since.isoformat()}"
        return _classification(C_WAITING, "waiting_signal", evidence, "a", notes)
    if contract is not None and contract.worker_status == "failed":
        codes = _freeze_codes(contract)
        if codes:
            evidence = (
                "frozen plan: contract worker_status failed with STOP code "
                + ", ".join(codes)
            )
            return _classification(C_WAITING, "waiting_signal", evidence, "b")
    if orca is not None and orca.status == "ready":
        evidence = "ready Task: creator not observable; needs ownership review"
        return _classification(C_WAITING, "waiting_signal", evidence, "b")
    return None
```

### src/superclaude/cli/sweep/classify.py:528-540

```python
def policy_of(row: SessionRow) -> str | None:
    """``"frozen"`` or None, independent of the class (GQ-96)."""
    contract = row.contract
    if contract is None:
        return None
    other_codes = bool(_freeze_codes(contract))
    if contract.worker_status == "failed" and other_codes:
        return POLICY_FROZEN
    if contract.worker_status == "blocked":
        implement = contract.command is not None and "sc:implement" in contract.command
        if other_codes or implement:
            return POLICY_FROZEN
    return None
```

### src/superclaude/cli/sweep/classify.py:1105-1113

```python
    # A worktree that hosts a frozen row is a frozen plan (FR-013); needs the rows first.
    frozen_paths = frozenset(
        _norm(b[0].orca.worktree_path)
        for b in built
        if b[0].orca is not None
        and b[0].orca.worktree_path is not None
        and policy_of(b[0]) == POLICY_FROZEN
    )
    worktrees = _prepare_worktrees(inp.worktrees, frozen_paths)
```

### src/superclaude/cli/sweep/classify.py:1136-1143

```python
        classified.append(
            ClassifiedRow(
                row=row,
                classification=cls,
                policy=policy_of(row),
                safe=safe_to_close(row, wt),
            )
        )
```

### src/superclaude/core/WORKER-CONTRACT.md:355-355

```text
1. *Freeze.* A plan is frozen when its latest implement contract is `blocked`, or `failed` with any STOP code other than `E-RESUME-NEEDED`. It is also frozen when the ledger's first non-complete task has `halt` or `blocked` as its last record with no eligible Ruling after it. A contract whose STOP code is `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` or `E-PLAN-NOT-REVIEWED` is exempt from the freeze, like `E-RESUME-NEEDED`, whether it is `failed` or, for a panel FAIL, `blocked`: the first three are written before any plan is read, and the coordinator owns the review loop. The exemption is narrow. `E-NO-RULING` (a brief that passed `--force`) is not exempt and stays frozen, and an `E-NO-TASKS` record from an unreadable source is not exempt either. An exempt record never replaces an earlier freezing record as the plan's latest implement contract: the coordinator skips it when it looks for that contract. While a plan is frozen:
```

### tests/sweep/test_classify.py:444-462

```python
def test_resume_needed_alone_is_not_a_frozen_plan(now):
    failed = row(contract=contract("failed", reason="E-RESUME-NEEDED"))
    assert classify(failed, make_ctx(now)).class_name == UNKNOWN
    assert policy_of(failed) is None


@pytest.mark.parametrize(
    "case_row, expected",
    [
        (row(contract=contract("failed", reason="E-QA-FAIL")), "frozen"),
        (row(contract=contract("blocked", reason="E-QA-FAIL")), "frozen"),
        (row(contract=contract("blocked", command="/sc:implement x")), "frozen"),
        (row(contract=contract("blocked", reason="a question")), None),
        (row(contract=contract("succeeded")), None),
        (row(), None),
    ],
)
def test_policy_of_is_independent_of_the_class(case_row, expected):
    assert policy_of(case_row) == expected
```

### tests/sweep/test_classify.py:2207-2230

```python
def test_fr013_frozen_row_makes_its_worktree_a_frozen_plan(now):
    host = orca(
        "D1",
        worktree_path="/w1",
        task_spec_text="--report-dir /w1/.dev/reports/run",
    )
    frozen = contract(
        "failed", path="/w1/.dev/reports/run/return-contract.yaml", reason="E-QA-FAIL"
    )
    result = run(
        sweep_input(
            now,
            orca_rows=(host,),
            contracts=(frozen,),
            worktrees=(wtree("/w1"), wtree("/w2")),
        ),
        make_ctx(now),
    )
    first, second = result.worktrees
    assert first.frozen is True
    assert (first.removable, first.removable_reason) == ("no", "frozen plan")
    assert second.frozen is None
    assert by_id(result)["orca:D1"].policy == "frozen"
    assert by_id(result)["orca:D1"].safe.worktree == "no"
```

## Coverage slice

| Requirement / Task | Match | Tasks | Grounding |
|---|---|---|---|
| REQ-1363001 | parsed | 26 | exact | Task 1, Task 2, Task 3, Task 4 | - |
| INF-001 | inferred | 11 | containment | Task 1 | 0.958 |
| INF-002 | inferred | 13 | containment | Task 1 | 0.828 |
| INF-003 | inferred | 15 | containment | Task 2 | 0.792 |
| INF-004 | inferred | 17 | containment | Task 2 | 0.833 |
| INF-001 | Edit 1: after line 105 of `src/superclaude/cli/sweep/classify.py` add a tuple constant `_REFUSAL_CODES = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGA
| INF-002 | Edit 2: at line 190 (the `_freeze_codes` filter) change the condition to `c != _RESUME_CODE and c not in _REFUSAL_CODES`. This one change corrects r
| INF-003 | Edit 3: in the blocked branch of `policy_of` (lines 536 to 539) skip the implement-command fallback when the record names one of the four codes. Com
| INF-004 | Result by case. A record that names an exempt code and a freezing code, for example `E-NO-SOURCE E-QA-FAIL`, stays frozen. | source.md:17 | containm
