# Reviewer 1 brief (persona: analyzer)

You review a proposed implementation plan BEFORE it is carried out (mode pre). You are read-only: no edits, no shell, no git. Look for concrete defects of the plan against its source: a requirement that no task delivers, a task that contradicts the source, an acceptance check that cannot pass or cannot fail, a step that would lose data or act outside the allowed scope. A result with no finding is valid; then say what you checked. Do not invent findings. Classify each finding by what changes if the plan text is corrected.

Plan under review: `.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md`
Source: `.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/source.md`, which defers to `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` sections 5.5, 5.9 and FR-1 to FR-4 (the specification, lines 171 to 237 and 275 to 278) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` sections 3 to 5 (the design, lines 51 to 127). Read the plan and these files yourself with the Read tool.

## T1 card excerpt

- F1. The sub-issue (line 26) says "The starting list of snapshot ids is `.dev/issues/1670/worker-spec/snapshot-list.tsv`". No task reads that list or compares the drawn snapshot ids with it. A case found by the live census but absent from the list would have snapshots that the coordinator's protecting refs do not cover, and nothing would report it.
- F2. The plan defines an archive as a pack file (plan line 25) and gives a measured reason. The specification (section 5.9) and the sub-issue only say "archive"; the choice is inside the wording, but it changes disk use and what the coordinator copies. It should be named to the coordinator before approval.
- F3. The specification (section 5.5) says an invalid case "is replaced by the next reserve, with the reason recorded". The plan writes `replaced` as an empty list (Task 2) and gives `save` an option `--case` (Task 4), but no task writes a replacement into `frozen/cases.json`. The sub-issue does not list replacement among its deliverables; a later part may own it.
- F4. `eligible` adds three conditions that the sub-issue's rule does not list (`complete`, `review2`, `ac_block`, plan line 40). On the saved census they change no count (26 with and without), but they are an addition to the stated rule.
- F5. Task 7 depends on a person outside the run (the coordinator). If no reply comes, the plan cannot finish; the plan says the task then stays open (plan line 127), which is honest but leaves the change without `frozen/snapshots.json`.
- F6. `draw` applies the cap in draw order (plan line 42). The specification does not say which two cases of a package are kept; the plan's reading is unbiased but is a choice.
- F7. [INFERRED] The restore proof (read the tree into the index and write it back) proves every object is present only if the write step checks object presence; the plan does not say so in words.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-25T15:44:44Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1670 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1670

### .dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:17-30

The Constraints section (scope, archive format, who runs the real `save`, size limit).

### .dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:34-49

Task 1: `census`, `eligible`, `draw`.

### .dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:68-95

Tasks 3 and 4: `save`, `export`, the `save` command.

### .dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:123-134

Task 7: the real `save` run by the coordinator.

### src/superclaude/cli/review/decide/eval/runner_env.py:155-185

`sha256_file`, `atomic_write`, `write_json_atomic`, `seeded`: the reused functions.

### .dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py:28-105

The ledger reading that Task 1 ports.

## Coverage slice

| Requirement | Matched task | Status |
|---|---|---|
| INF-001 cases.py with selection rule, draw, archive save and restore, inputs | Tasks 1, 3, 5 | covered |
| INF-002 run.py with prepare and save | Tasks 2, 4 | covered |
| INF-007 follows specification sections 5.5, 5.9, FR-1 to FR-4 and design sections 3 to 5 | Constraints, Tasks 1 to 5 | covered, to audit |
| INF-008 no model call | Constraints | covered |
| INF-009 no file under src/ changes | Constraints | covered |
