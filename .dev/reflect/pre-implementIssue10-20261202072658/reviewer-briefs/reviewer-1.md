# Reviewer 1 brief (persona: analyzer; UC-1 pre-execution plan review)

Task: audit the PLAN against its SPEC and the real code. Read-only. Return a card as text; do not write files, do not run shell or git. Plan: .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-072416/TASK-WF-implementIssue10-20261202-072416.md. Spec: .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-072416/source.md. Report only defects whose consequence is a wrong decision, a missing required step, or a safety/data-loss risk (blocking), or real weaknesses that change nothing named (medium); wording is a note. Each finding needs a file:line citation you have Read. Say so plainly if you find nothing.

## T1 card excerpt

Root-cause / deviation slice (verbatim from t1-card.md):

- F-A. Task 7 lets the executor edit tests/review/test_review_panel.py and tests/review/test_review_panel_live7.py, but Constraints lists the allowed test files without them and Task 7's own acceptance runs `git diff --name-only origin/integration` against that list. If the decision is "relax", the check fails.
- F-B. Task 5 refuses a report whose sentinel `ledger=` value differs from the first 12 hex characters of the digest, and also on a seal-hash mismatch; Task 6 builds the fixture report with stoprule's own commands or pure functions and requires `stoprule.py check` exit 0. It is not shown that the canned-grader route is practical; Task 6 leaves both routes open.
- F-C. Task 5's status map sends minor, minor-form and late-found to `open` with blocking false. The ledger has a `deferred` status that fits "listed, never looped on" better; the choice is not argued.
- F-D. Task 4 departs from RP-4 Convergence C3 rule 3 (no core parameter for coverage proof) and records the reason in the statement only; the issue's Done-when says each of the 4 rules gets a test, which Task 4 provides.

Confirm, refute or sharpen each, and look for defects the card missed (especially Tasks 1, 2 and 5).

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-02T07:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1002 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1002 (do not call codegraph; use Read, Grep and Glob)

### src/superclaude/cli/review/findings.py:104-106

```python
    err = _check_flat(obj.get("anchor"), "anchor", 12, 200)
    if err:
        return err
```

### src/superclaude/cli/review/findings.py:346-350

```python
def annotate(finding: dict, text: str) -> dict:
    """Return a copy of a finding with span, span2, section, refs_norm, fp and anchor flags for a document version."""
    out = dict(finding)
    spans = locate(text, finding["anchor"])
```

### src/superclaude/cli/review/findings_v2.py:122-134

```python
    citations = obj.get("citations")
    if citations is None:
        if obj.get("anchor") is None:
            return "a finding needs an anchor or citations"
        err = _check_flat(obj["anchor"], "anchor", 12, 200)
    else:
        if not isinstance(citations, list) or not 1 <= len(citations) <= 8:
            return "citations must be a list of 1 to 8 citations"
        err = next((e for e in map(_check_citation, citations) if e), None)
        if not err and obj.get("anchor") is not None:
            err = _check_flat(obj["anchor"], "anchor", 12, 200)
    if err:
        return err
```

### src/superclaude/cli/review/ledger.py:93-96

```python
def _decision(ledger: dict, verdict: str, n: int) -> str:
    if verdict == "PASS":
        return "PASS"
    return "REVISE" if n < ledger["cap_reviews"] else "ESCALATE"
```

### src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:202-207

```python
def reviewer_lines(records):
    return [dump(r) for r in records if r.get("k") in REVIEWER_KINDS]


def reviewer_hash(records):
    return sha256_text("\n".join(reviewer_lines(records)))
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 one shared finding model in code | F-A..F-D | covered by Tasks 1-7 (matcher: none) | source.md:1 |
| INF-002 code change in src/superclaude/cli/review/ only | F-A | stated in Constraints; Task 2 matched 0.83 | source.md:1 |
| INF-003 reflect code and contract stay untouched | F-A | Constraints and Task 7 acceptance; matcher none | source.md:1 |
| INF-004 RP-4 plan sections 3, 6.4, 6.5, C1 to C3 | F-D | Tasks 4, 5, 6, 7 follow it; matcher none | source.md:1 |
