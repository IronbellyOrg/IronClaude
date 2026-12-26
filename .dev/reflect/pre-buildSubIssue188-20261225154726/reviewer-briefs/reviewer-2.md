# Reviewer 2 brief (persona: qa)

You review a proposed implementation plan BEFORE it is carried out (mode pre). You are read-only: no edits, no shell, no git. Look for concrete defects of the plan against its source: a requirement that no task delivers, a task that contradicts the source, an acceptance check that cannot pass or cannot fail, a step that would lose data or act outside the allowed scope. A result with no finding is valid; then say what you checked. Do not invent findings. Classify each finding by what changes if the plan text is corrected.

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

Plan under review: `.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md`
Source: `.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/source.md`, which defers to `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` (the sub-issue, 58 lines: read all of it), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` sections 5.5, 5.9 and FR-1 to FR-4 (the specification, lines 171 to 237 and 275 to 278) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` sections 3 to 5 (the design, lines 51 to 127). Read the plan and these files yourself with the Read tool.

## T1 card excerpt

Pass 1 (labelled ids): 0 ids in `source.md`. Pass 2 (inferred): 10 rows, all from `source.md:1`. Parsed 0, inferred 10: `coverage_degraded: parsed-sparse`.

Sub-issue acceptance checks against the plan (sub-issue lines 30 to 36):

- Check 1 (prepare writes the file and prints both counts): Task 2 (plan line 60).
- Check 2 (two runs give the same bytes): Task 2 (plan line 61).
- Check 3 (three archives per selected case, each restores to its tree id): Tasks 3, 4 and 7. The plan lets two cases share one file when they share a tree id (plan line 89), so the count of files can be below 42.
- Check 4 (every sha256 in snapshots.json): Task 4 and Task 7.
- Check 5 (no archive shows as a file to commit): Task 7 (plan line 132).
- Check 6 (coordinator confirms a second copy): Task 7 (plan line 133).
- Check 7 (the test command passes): Tasks 1, 3, 5, 7.

The seven failing-first tests of the sub-issue (lines 40 to 46) each appear as an acceptance bullet: Task 1 (excluded rows, third case, draw), Task 3 (round trip, missing snapshot, damaged archive), Task 5 (text after Steps).

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-25T15:44:44Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1670 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1670

### .dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/source.md:1-1

```text
Build sub-issue 1886 (part 1 of 8 of the issue 1670 experiment): in .dev/eval-workspaces/exp-subtract-first/ add cases.py (selection rule, seeded draw, archive save and restore, case inputs), run.py with the commands prepare and save, frozen/cases.json, frozen/snapshots.json and tests/test_cases.py, exactly as .dev/issues/1670/sub-issues/01-cases-pin-draw-save.md says, following the specification .dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md (sections 5.5, 5.9, FR-1 to FR-4) and the design .dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md (sections 3 to 5). No model call. No file under src/ changes. Also add the specification files under .dev/brainstorms/20261225-141602-exp-subtract-first/ to the same change so later sub-issues can link to them, leaving generated records over 1000 lines out of the commit. @.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md
```

### .dev/issues/1670/sub-issues/01-cases-pin-draw-save.md:9-46

What it delivers, the rules, the seven acceptance checks and the seven failing-first tests.

### .dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:44-49

Acceptance criteria of Task 1.

### .dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:59-64

Acceptance criteria of Task 2.

### .dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:78-95

Acceptance criteria of Tasks 3 and 4.

### .dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:99-134

Tasks 5, 6 and 7 with their acceptance criteria.

## Coverage slice

| Requirement | Matched task | Status |
|---|---|---|
| INF-003 frozen/cases.json | Task 2 | covered |
| INF-004 frozen/snapshots.json | Tasks 4, 7 | covered |
| INF-005 tests/test_cases.py | Task 1 | covered |
| INF-006 exactly as the sub-issue says (7 acceptance checks, 7 failing-first tests) | Tasks 1 to 7 | covered, to audit |
| INF-010 specification files in the same change, generated records over 1000 lines left out | Task 6 | covered |
