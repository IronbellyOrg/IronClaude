# Reviewer 2 brief (persona: qa, UC-1 pre-execution)

You audit a PLAN (tasklist) against its SPEC before any code is written. You are read-only: use Read, Grep and Glob only; never run commands, never edit files. Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-053833/source.md` (38 lines, included whole below). Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-053833/TASK-WF-issueSummary-20261204-053833.md` (184 lines, 14 tasks, 6 phases). Working tree root: `/home/coder/workspaces/worktrees/IronClaude/issue-1102`.

Your lens (qa): coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check, task by task, whether each task's acceptance criteria are observable and would actually fail if the work were wrong, and whether any acceptance criterion contradicts another task or the spec.

Grade every finding by what changes if the flawed text is corrected:
- `Blocking (Decision)`: correcting it would change a named decision, required behaviour, acceptance check or quoted number that the plan rests on, or the stated reason for it is false.
- `Blocking (Missing)`: a deliverable, behaviour or step the spec names is absent in substance.
- `Blocking (Safety)`: following the plan would lose or expose data, break a safety boundary or act outside the declared scope.
- `Medium`: a real defect in substance that nothing named rests on.
- `Note`: wording, formatting, or a wrong label or line number on a true statement.
A zero-finding result is valid if you state what you checked. Do not invent findings. Tag a claim you cannot cite `[INFERRED]`; claims with no citation and no tag are dropped.

Return ONE YAML card as your final message with this shape (the orchestrator saves it; do not write files):

```yaml
reviewer: 2
persona: qa
verdict: pass | pass-with-notes | fail
self_confidence: <0.0-1.0>
checked: <one paragraph: what you read and verified>
findings:
  - id: Q1
    grade: Blocking (Decision|Missing|Safety) | Medium | Note
    claim: <one or two sentences>
    citations: [<repo-relative file:line>, ...]
    consequence: <what changes if the text is corrected>
    inferred: false | true
reviewer_model_self_report: <the model you are running as, one line>
```

## T1 card excerpt

Verbatim from `.dev/reflect/pre-issueSummary-20261204054333/t1-card.md` (the orchestrator's first-pass findings; treat them as claims to confirm or refute, not as facts):

- Pass 1 (ID_REGEX): 0 parsed requirement ids in the spec, 0 in the tasklist.
- Pass 2: 20 inferred rows INF-001..INF-020, every quote verified verbatim on its cited line of source.md.
- Deterministic containment match: 7 of 20 matched, coverage_pct_union 0.35, S_dev_density 0.65.
- Manual cross-check (not used for the contract number): all 13 rows the matcher left unmapped are covered in substance by a named task or a Constraints bullet: INF-001 and INF-002 by tasklist Task 1 (line 30) and Task 9 (line 118); INF-003 and INF-006 and INF-019 by the Constraints section (lines 17-26); INF-004 by Phases 1-4; INF-008 by Task 2 (line 40); INF-010 by Task 4 (line 62); INF-011 and INF-012 by Task 5 (line 73); INF-014 by Task 10 (line 128); INF-018 by Task 14 (line 175); INF-020 by Task 13 (line 162). The low union number is lexical-match loss, not missing scope.
- F2 (Note): Task 13's last acceptance bullet says no file outside a named path list is modified by the plan, but the package's own artifacts and the run output directories are also written; the bullet can be read as violated by normal output. Evidence: tasklist line 171.
- F3 (Note): Task 8 edits a historical release document although source.md:29 says to assess it without rewriting past results; the plan limits the edit to one added note and keeps recorded results untouched (tasklist line 106-114).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T05:40:24Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1102 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1102

### .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053833/source.md:1-38 (whole spec)

Read this file in full from the path above; it is 38 lines. Its requirement-bearing spans are: line 11 (the five asks), line 13 (the clamp correction and the live-run dependency), lines 19-31 (the table of twelve files and systems), line 33 (the effort and gates statement), and lines 37-38 (analysis links). Source line numbers are the citation anchors for the coverage rows below.

### .dev/reflect/pre-issueSummary-20261204054333/artifacts/coverage-matrix.json

The deterministic matcher output (20 rows; fields id, line, verbatim, best_task, ratio, match_method). Read it from the path above.

### .dev/reflect/pre-issueSummary-20261204054333/artifacts/inferred-requirements.json

The 20 inferred rows with verbatim quotes and source lines. Read it from the path above.

## Coverage slice

| Requirement | Source line | Matcher result | Plan owner by orchestrator's manual read |
|---|---|---|---|
| INF-004 update implementation, instructions, guides, tests | source.md:11 | none (0.3333) | Phases 1 to 4 |
| INF-005 record a real PR run reaching a fourth repair round without override | source.md:11 | containment (0.7, Task 14) | Task 14 |
| INF-009 command file default, cap, synopsis, examples; monitor unchanged | source.md:21 | containment (0.6, Task 3) | Task 3 |
| INF-010 protocol option bounds | source.md:22 | none (0.25) | Task 4 |
| INF-011 loop-guard reference budget and invariants | source.md:23 | none (0.4) | Task 5 |
| INF-013 parse tests: new default and cap, keep zero-budget and monitor tests | source.md:25 | containment (0.625, Task 9) | Task 9 |
| INF-014 loop-guard tests: four-round and six-round coverage | source.md:26 | none (0.25) | Task 10 |
| INF-015 edge-case test covers cap 6 | source.md:27 | containment (0.7143, Task 10) | Task 11 (matcher picked the wrong task) |
| INF-016 current user guides | source.md:28 | containment (0.6, Task 6) | Task 6, Task 7 |
| INF-017 historical D07 assessed, not rewritten | source.md:29 | containment (0.7, Task 8) | Task 8 |
| INF-019 issue 1047 not bundled | source.md:31 | none (0.1) | Constraints bullet 4 |
