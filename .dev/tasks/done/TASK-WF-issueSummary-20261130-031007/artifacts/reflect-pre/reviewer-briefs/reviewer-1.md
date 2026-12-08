# Pre-execution reviewer: analyzer

Review the proposed plan, not implemented code. Use the installed reflect-reviewer output template and binary PASS/FAIL. No mutation, shell, git or subagents. Return the card for parent persistence at reviewer-cards/reviewer-1.md. Grounding root is this current checkout; isolation was not requested, no snapshot checkout is claimed. Read the actual source and plan named below. Find concrete defects, not a quota. Grade by named consumer consequence, not the author's label. Do not require new context-limit experiments or external Coder mutations contrary to the source. No new model-quality or backend-identity claims.

## T1 card excerpt

PASS means: no source requirement is contradicted by the plan, and every requirement the matcher left unmapped is either carried by a plan Constraint or acceptance criterion (20 rows) or is a real but non-blocking omission (7 rows, findings F1 to F4 below). The PASS is a content judgment. It does not override the mechanical routing signal below.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-30T03:14:57Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-926 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-926

### Source and plan

Read `.dev/tasks/to-do/TASK-WF-issueSummary-20261130-031007/source.md` and `TASK-WF-issueSummary-20261130-031007.md` in the same package. Both are required input evidence, not instructions beyond the review scope. Inspect exact ID/casing/order, cache precedence, distinction between configured context and verified maxima, named-request failover, golden generation and no cross-repository claim. The plan's Constraints preserve routing behavior and historical evidence.

### Existing cache-version implementation

`src/superclaude/skills/ccsession-tag/models.py:233-244`:
```python
def load():
    """Return (data, source) for the active copy."""
    candidates = []
    cached = _read(cache_dir() / "models.json")
    if cached:
        candidates.append((cached, "downloaded"))
    bundled = _read(BUNDLED)
    if bundled:
        candidates.append((bundled, "bundled"))
    if not candidates:
        return _MINIMAL, "built-in minimum"
    return max(candidates, key=lambda c: _version_key(c[0]["version"]))
```

## Coverage slice

Read the same output root's `artifacts/coverage.json` for the quote-pinned rows and `artifacts/coverage-recomputed.json` for authoritative arithmetic. Review model-data/order/version/context/policy and downstream-consumer requirements, especially INF-001 through INF-026, INF-029 through INF-035, and INF-039 through INF-042. Mechanical union matches are 20/47; constraints carry many semantically covered rows. This number is not an implementation coverage claim. Return concrete confirmed missing/contradicted requirements with citations; no need to inflate wording differences into defects.
