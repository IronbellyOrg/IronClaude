# Analyzer reviewer brief

## T1 card excerpt

Candidate B-001: coverage worker reports missing shared-file start gate (source.md:21); already run before claim with result [] under story step 3, so no confirmed missing implementation task. Candidate B-002: source.md:16 requires route publication in PR, while Task 1 provides local route evidence; explicit PR publication remains story step 10. Neither candidate is silently dropped: Tier 2 must decide consequence against the entire governing story. No other concrete defect established.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-29T00:06:07Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-915 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-915

### tests/skills/test_model_alias_policy.py:95-101

```python
        pin = ISSUE_WORKER_PINS.get(_rel(path))
        if pin is not None:
            if model != pin:
                bad.append(f"{_rel(path)}: {model!r} (pinned {pin!r})")
        elif model not in ALIASES:
            bad.append(f"{_rel(path)}: {model!r}")
    assert bad == []
```

### src/superclaude/skills/ccsession-tag/models.py:361-378

```python
def assign_aliases(model_ids) -> dict:
    """The picker id the shim shows for each gateway model, in the given order.

    Models whose names sanitize alike get -2, -3, ... in that order. The shim
    and compact_settings both call this with the tier models first, so the
    window map always names the same ids the picker shows.
    """
    alias_of, used = {}, set()
    for model in model_ids:
        if model in alias_of or is_native_model(model):
            continue
        alias = base = gateway_alias(model)
        k = 2
        while alias in used:
            alias, k = f"{base}-{k}", k + 1
        used.add(alias)
        alias_of[model] = alias
    return alias_of
```

Read full plan ../../.. /TASK-WF-issueSummary-20261129-000145.md (resolve from package root, not the spaced explanatory spelling), source.md and governing .dev/iterations/iteration-3/stories/915.md in the worktree. Do not run commands or edit. Review concrete feasibility, missing behavior and scope boundaries, not prose word overlap. Reject unsafe/raw-ID broadening and headless bypass. Treat the already completed shared-file pre-start check as evidence only, not approval for future overlap.

## Coverage slice

INF-001, INF-002, INF-006, INF-007, INF-008, INF-014, INF-017. Full mechanically derived table: ../coverage.md from review root (package artifacts/reflect-pre/coverage.md). Task1 route, Task2 boundary, and publication handoff. Return PASS or FAIL and findings with blocking/minor grade by named consequence, exact source/plan citations, label HIGH/MEDIUM/LOW, and what was checked on zero findings. Parent persists your card; no writes.
