# Reviewer brief 2 (persona: qa, model class: haiku)

You are reviewer 2 of 2 in a read-only Tier-2 review of a PROPOSED tasklist against its driving spec (UC-1, pre-execution). Persona lens: qa (look at coverage, acceptance criteria and whether each criterion can be proven). Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. You have only read tools; you change nothing and run nothing. Audit only the hunks and tables in this brief plus what you can Read from the files named in it. Return your card as plain text in your final message: a short `## Review` section (verdict and reasons, at most 12 lines), then the findings block and self-report line described in the last paragraph of the first section below. In findings citations use these repo-relative paths: spec = `.dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/spec.md`, plan = `.dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/tasklist.md`.

## T1 card excerpt

(verbatim excerpt of `t1-card.md`, section "Coverage / acceptance (Step 1B.0 two-pass extraction)")

### Pass 1 (parsed, regex ID_REGEX)

| Requirement | Source | Spec citation | Matched task | Method |
|-------------|--------|---------------|--------------|--------|
| REQ-1 | parsed | spec.md:7 | Task 1 (tasklist.md:10 "covers REQ-1") | exact |
| REQ-2 | parsed | spec.md:8 | Task 2 (tasklist.md:17 "covers REQ-2") | exact |

The tasklist has no `T-NNN` ids; its tasks are headed `Task 1` and `Task 2` (tasklist.md:5, tasklist.md:12).

### Pass 2 (inferred, quote-pinned)

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | "The function lives in one Python file `greeting.py` and uses no third-party package." | spec.md:12 | none (containment ratio 0.11 on Task 1 via the shared word "greeting.py", below 0.6) |

Dedup check: spec.md:12 lies outside the spans of REQ-1 (spec.md:7) and REQ-2 (spec.md:8), so INF-001 stays. No other requirement-shaped span exists (spec.md:3 is a provenance note, not a requirement).

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-22T23:54:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1361 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1361

### .dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/spec.md:1-13

```markdown
# Greeting function spec

Source: live acceptance fixture for issue 1361 (a tiny spec; no code exists for it).

## Requirements

- REQ-1: A function `greet(name)` returns the text `Hello, <name>!` for a non-empty name.
- REQ-2: `greet("")` returns the text `Hello, world!`.

## Constraints

- The function lives in one Python file `greeting.py` and uses no third-party package.
```

### .dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/tasklist.md:1-17

```markdown
# Greeting function tasklist

Source: ./spec.md

## Task 1: Implement greet for a non-empty name

Write `greeting.py` with `greet(name)` returning `Hello, <name>!`.

Acceptance criteria:
- `greet("Ada")` returns `Hello, Ada!` (covers REQ-1).

## Task 2: Handle the empty name

Extend `greet` so an empty name gives `Hello, world!`.

Acceptance criteria:
- `greet("")` returns `Hello, world!` (covers REQ-2).
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| REQ-1: greet returns `Hello, <name>!` for a non-empty name | T1 Pass 1 | covered by Task 1 (exact) | spec.md:7, tasklist.md:10 |
| REQ-2: greet("") returns `Hello, world!` | T1 Pass 1 | covered by Task 2 (exact) | spec.md:8, tasklist.md:17 |
| INF-001: one file `greeting.py`, no third-party package | T1 Pass 2 | unmapped (containment 0.11) | spec.md:12 |
