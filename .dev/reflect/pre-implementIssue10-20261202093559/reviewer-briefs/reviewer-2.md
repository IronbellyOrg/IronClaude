# Reviewer 2 brief (persona: qa, model class: haiku)

You are a read-only Tier-2 reviewer in a UC-1 (pre-execution) reflection. Audit the plan against its spec. Do not run commands and do not edit files. Return your card as your final message (the orchestrator saves it). Grade each finding Blocking (Decision | Missing | Safety, name which and the affected action), Medium or Note, by what changes if the text is corrected. A zero-finding result is valid if you state what you checked. Cite `path:line` for every claim; tag unsupported claims `[INFERRED]`.

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

Spec: `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-093316/source.md` (read the whole file; it is the spec body, 70 or fewer lines of prose plus tables)
Plan: `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-093316/TASK-WF-implementIssue10-20261202-093316.md`

## T1 card excerpt

Persona slice (coverage / acceptance), verbatim from `.dev/reflect/pre-implementIssue10-20261202093559/t1-card.md`:

- Pass 1 (ID regex R-/REQ-/SPEC-/T-): 0 parsed ids in the spec.
- Pass 2: 16 candidate rows, 14 valid (INF-007 and INF-012 dropped: quote not verbatim).
- Containment matching (script, threshold 0.6): 10 of 14 matched; unmatched INF-006, INF-013, INF-014, INF-015.
- coverage_pct_union = 0.7143; S_dev_density = 0.2857; coverage_degraded = parsed-sparse.
- D-3 (Task 4): Task 4 depends only on Task 1 but its "Cross-caller test" section must list which legs run and which wait, which Tasks 2 and 3 decide.
- D-4 (Task 1): a task that only records state and decides depth is close to the template's "no task that only reads context" rule.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-02T09:34Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1009 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1009 (not fresh: use Read, Grep and Glob only)

### .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-093316/source.md:1-90

The spec body is the whole file. Read it from disk: lines 1-3 prompt and flags, lines 5-44 attached summary, lines 46-58 accuracy decisions, lines 60-68 analysis findings, lines 70-73 the rule for the implement stage. Find requirement-bearing spans the 14-row matrix omits: for example the 38-test minimum, the G-A order, the D2-b wording, the under-350-line estimate, the PR target branch `integration`, the link-back on issue 1009 being a coordinator action.

## Coverage slice

| Requirement | Matched task | Method |
|---|---|---|
| INF-004 No production feature code | Task 4 (string match; the plan Constraints also state it) | containment 0.6 |
| INF-008 contract test participates; at least 38 verdict tests | Task 5 | containment 0.6667 |
| INF-010 PR body lists which parts wait for which issue | Task 1 (string match; plan Task 5 notes cover it by reading) | containment 0.6154 |
| INF-011 post nothing on any issue | Task 2 (string match; plan Constraints state it) | containment 0.6667 |
| INF-016 update the existing document, do not recreate it | Task 4 | containment 0.875 |
| INF-006 re-read dependency implementations before final assertions | none (plan Task 1 covers it by reading) | none 0.25 |
| INF-013 reverting this PR does not reverse other steps | none (plan Task 4 covers it by reading) | none 0.4444 |
