# Reviewer 3 brief (persona: refactorer; UC-1 pre-execution plan review)

Task: audit the PLAN against its SPEC and the real code. Read-only. Return a card as text; do not write files, do not run shell or git. Plan: .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-072416/TASK-WF-implementIssue10-20261202-072416.md. Spec: .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-072416/source.md. Report only defects whose consequence is a wrong decision, a missing required step, or a safety/data-loss risk (blocking), or real weaknesses that change nothing named (medium); wording is a note. Each finding needs a file:line citation you have Read. Say so plainly if you find nothing.

## T1 card excerpt

Structural / tech-debt slice (verbatim from t1-card.md):

- Dependents outside the allowed files: src/superclaude/cli/review/cluster.py:65,112 and card_convert.py:57-61,131 import findings_v2._check_citation / findings._ID / findings.flat; tests/review/test_review_cluster.py:794 pins cluster's imports.
- Grounding read this run: findings.py:90-121 `_check_finding`; :346-360 `annotate`; findings_v2.py:59-81, :122-134; verify_cmd.py:42-73 and loop :139-157; ledger.py:128-136, :194, :228, :452, :462.
- F-C. Task 5's status map sends minor, minor-form and late-found to `open` with blocking false; the ledger has `deferred`; the choice is not argued.

Look for: a task whose edit breaks a dependent the plan does not name (import cycles between findings.py and findings_v2.py, names pinned by tests, callers of the functions Tasks 1, 2 and 3 change), duplicated logic left behind after a move, and ordering mistakes in the Depends on lines.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-02T07:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1002 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1002 (do not call codegraph; use Read, Grep and Glob)

### src/superclaude/cli/review/cluster.py:65-65

```python
from superclaude.cli.review.findings_v2 import _check_citation
```

### src/superclaude/cli/review/card_convert.py:57-61

```python
from superclaude.cli.review.findings import _ID, flat
```

### src/superclaude/cli/review/verify_cmd.py:139-143

```python
        for f in block["findings"]:
            for i, c in enumerate(f.get("citations") or [], 1):
                if fv2._check_citation(c) is not None:
                    continue  # a malformed citation cannot be read; the block checker reports it
                flag, reason = _check(c, snap, base, cache)
```

### src/superclaude/cli/review/findings_v2.py:15-22

```python
from superclaude.cli.review.findings import (
    _HEAD_FINDINGS,
    _ID,
    CATEGORIES,
    SEVERITIES,
    _blocks_after,
    _check_flat,
)
```

### src/superclaude/cli/review/ledger.py:184-196

```python
            row = {
                "lid": f"L{len(ledger['rows']) + 1}",
                "fp": first["fp"],
                "blocking": any(m["blocking"] for m in group),
                "severity_max": max(
                    (m["severity"] for m in group), key=lambda s: _SEV_RANK[s]
                ),
                "category": first["category"],
                "confidence": "single",
                "status": "open",
                "anchor": first["anchor"],
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-002 code change in src/superclaude/cli/review/ only | F-A | Constraints; Task 2 matched 0.83 | source.md:1 |
| INF-003 reflect code and contract stay untouched | F-A | Constraints and Task 7 acceptance | source.md:1 |
