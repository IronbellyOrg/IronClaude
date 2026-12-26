```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.72
citations_total: 22
citations_revalidated: 22
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: sampled
coverage_degraded: null
```

## In plain words

Background: This is a review, made before any building starts, of the plan for issue 1418 (one naming rule for work branches, and the skills that create branches updated to follow it). Two independent reviewers read the plan against the issue summary, a debate merged their two reports, and every file and line this report cites was read again.
What each answer does: No answer needed. The review found 5 defects that would stop the build, 1 medium weakness and 2 small ones; the planning step repairs the plan on a copy and reviews it again without a person.
Risks: Two repairs touch limits the repository tests enforce (a 500-word limit on the guide section and a size limit on `CLAUDE.md`). If the repaired wording does not fit, the plan must stop and the question goes to the coordinator; no limit may be raised. One repair (a refreshed checksum in a test) needs a written exception inside the plan.

> **Citation budget: sampled mode**
> - `citations_revalidated: 22` — the sample is the whole set: all 22 citations were re-read.
> - `citations_dropped: 0` — drops observed in the sample.
> - `citations_dropped_extrapolated: 0` — population-level estimate.
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Scope and method

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md` (9 tasks in 4 phases).
- Driving document: `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/source.md` (8 numbered requirements, REQ-1418001 to REQ-1418008).
- Tier 2 was reached by rule 4 of the tier rubric (three domains: `src/`, `docs/`, `tests/`). Reviewers: reviewer 1 (analyzer, `claude-sonnet-5-6`) and reviewer 2 (qa, pinned `claude-haiku-5-5`, observed `gpt-6.1-sol`). The merge ran through the debate skill: convergence 1.0, base card reviewer 1, no unresolved point, no high-severity invariant left open.
- Input fingerprint unchanged between the start of the run and this report (`input_tree_sha256` a3bb3a2a087a8b795314da951387d4d70504ac698a6707da1e95ea5d42fa6de9, 39 files).

## Coverage

- Numbered requirements: 8 of 8 map to a task (`coverage_pct` 1.0). REQ-1418001 Task 2; REQ-1418002 Tasks 3, 4, 5; REQ-1418003 Tasks 5, 6; REQ-1418004 Task 7; REQ-1418005 Task 8; REQ-1418006 Task 9; REQ-1418007 Tasks 1, 9; REQ-1418008 Tasks 2, 5, 9.
- With inferred requirements: 11 of 13 (`coverage_pct_union` 0.8462). Unmatched by the mechanical rule: INF-003, INF-004.
- [INFERRED] INF-003 and INF-004 are delivered in substance (Tasks 5 to 9 and Task 1); the mechanical match misses them because the plan words them differently. Reviewer 2 states the same; the debate did not recheck it.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Keep the routing guide's "Worktrees and branches" section as the one place that states how to name work branches, including every exception." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/source.md:43` | Task 2 (0.750) |
| INF-002 | "Change the root instructions, contributing guide, shared rules and Git standards guide to point to it and drop the `feature/`, `fix/` and `docs/` prefixes." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/source.md:43` | Task 3 (0.733) |
| INF-003 | "Have the git and pull request skills warn about a non-matching name without refusing it, and have the issue, release, coordinator and worker instructions refer to the rule." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/source.md:43` | unmatched (best 0.529, threshold 0.6) |
| INF-004 | "Add one small test that fails when the repeated rule text or a required pointer drifts." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/source.md:43` | unmatched (best 0.583, threshold 0.6) |
| INF-005 | "Claim worktree name `issue-<N>`; keep unchanged." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/source.md:61` | Task 7 (0.833) |

## Findings

Grades: blocking 5, medium 1, note 2 (the blocking flag, severity MAJOR not blocking, severity MINOR). "Plan" below means the plan file named under Scope. Finding ids are those of the merged card `.dev/reflect/pre-issueSummary-20261226003905/adversarial/merged-card.md`.

### F1 — Blocking (unpassable check): Task 7 cannot pass its own check

- **Plan lines:** Plan:155-161 and Plan:22 (`.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:155-161`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:22`).
- **Requirement:** REQ-1418004.
- **Defect:** Task 7 adds a sentence to the launch-prompt template, which a test locks whole with a checksum, and then requires that test to pass with no existing assertion changed.
- **Sources:** reviewer 1 F1. Calibrated confidence 0.90.

### F2 — Blocking (a locked rule is broken): Task 3 edits a locked section of `CLAUDE.md`

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:83`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:90`.
- **Requirement:** REQ-1418002.
- **Defect:** The edit of line 155 falls inside a section a test locks with a checksum; the test says a change needs the yes of the owner of issue 769. Task 3 does not run that test, so the failure would appear only in the full test run.
- **Sources:** reviewer 1 F2. Calibrated confidence 0.87.

### F3 — Blocking (a locked rule is broken): Task 3 makes `CLAUDE.md` larger than its tested limit

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:83`.
- **Requirement:** REQ-1418002.
- **Defect:** The file is 18785 bytes against a tested limit of 18846, so 61 bytes of room. The planned change to line 128 alone adds about 70 bytes net, so the limit is exceeded even when the line 155 edit is dropped.
- **Sources:** reviewer 1 F3, number corrected in the debate. Calibrated confidence 0.72.

### F4 — Blocking (unpassable check): Task 2's check excuses too few tasks

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:71`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:43`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:195-198`; affected file `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md:1-8`.
- **Requirement:** REQ-1418007.
- **Defect:** The check allows missing pointers only in files that Tasks 3 to 8 change, but the worker contract and the coordinator's start-worker reference get their pointer only in Task 9.
- **Sources:** reviewer 1 F4 and reviewer 2 F1. Calibrated confidence 0.80 and 0.80.

### F5 — Blocking (a rule is lost): Task 2's trim drops two reasons to stop

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:67-70`; rule at `src/superclaude/core/HOW-WE-WORK.md:415`.
- **Requirement:** REQ-1418001.
- **Defect:** The trim removes "several worktrees" and "a worktree missing from `orca worktree list`" as reasons to stop and ask. No listed check covers the first; the second is the weaker leg. The task itself requires that no rule be dropped.
- **Sources:** reviewer 1 F5 and reviewer 2 F2. Calibrated confidence 0.65 and 0.45.

### F8 — Medium: final checks named by the source have no task

- **Lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/source.md:34`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:29`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:202-208`.
- **Defect:** Lint, formatting and a final whole-diff review are named by the source's effort estimate and carried by no task or handoff. The row is an estimate, not an acceptance criterion; CI runs lint and formatting; the whole-diff review stays uncarried.
- **Sources:** reviewer 2 F3 (block label MAJOR, not blocking). Calibrated confidence 0.55.

### F6 — Note: the new examples would set off the new warning

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:118`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:137`.
- **Defect:** The example `issue-289-wtrule` has no login in front. Sources: reviewer 1 F6. Calibrated confidence 0.70.

### F7 — Note: no valid name for work with no issue when the login holds a run of 2 to 4 digits

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md:41`.
- **Defect:** Both the form with the login and the form without it are rejected for such a login. Sources: reviewer 1 F7. Calibrated confidence 0.55.

## Follow-up candidates

- F8 (medium), F6 and F7 (notes) above.
- Outside the issue's file list, noted by reviewer 1 and not a finding: a user guide page still shows an old branch prefix in one example.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 22` = 0.05

## Recommendations

### Recommendation R-001: State one checksum exception in Task 7

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md`
- **Change:** Task 7 also refreshes the pinned checksum of the launch-prompt template in its test file, with a comment naming the previous value, adds that test file to its edits, and the plan's stop rule and Task 7's acceptance line name this one exception; the new sentence stays outside the stage-file clause of the template.
- **Verifier:** Read plan Task 7 for the test file and the exception; later, `uv run pytest tests/skills/test_issue_protocol.py -q` passes after the task.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Drop the edit of line 155 of `CLAUDE.md` from Task 3

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md`
- **Change:** Remove the line 155 edit; word the guide draft so that the new list of other branch kinds is not called "exceptions", because line 155 keeps saying "Two exceptions, as in the guide".
- **Verifier:** `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q` passes after Task 3.
- **Linked deviation(s):** F2
- **Priority:** P0

### Recommendation R-003: Give Task 3 a byte budget and the size test

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md`
- **Change:** No pointer on line 128; net growth of lines 128 and 132 together at most 61 bytes; add `tests/core/test_project_claude_md_absolute_rules.py` to Task 3's check.
- **Verifier:** `wc -c CLAUDE.md` prints at most 18846 after Task 3 and the test above passes.
- **Linked deviation(s):** F3
- **Priority:** P0

### Recommendation R-004: Widen the permitted range in Task 2's check

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md`
- **Change:** Change "Tasks 3 to 8" at plan line 71 to "Tasks 3 to 9".
- **Verifier:** Read plan line 71; every file of the pointer list at plan line 43 is edited by one of Tasks 3 to 9.
- **Linked deviation(s):** F4
- **Priority:** P0

### Recommendation R-005: Keep both stop cases in the guide trim

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md`
- **Change:** Task 2 keeps "several worktrees" and "a worktree missing from `orca worktree list`" and trims 6 more words of explanatory wording elsewhere in the section (measured: 499 words today, 506 with both cases kept, limit 500); if the wording cannot fit, the task stops and the coordinator is asked, the limit is not raised.
- **Verifier:** `uv run pytest tests/core/test_how_we_work_worktree_policy.py -q` passes after Task 2.
- **Linked deviation(s):** F5
- **Priority:** P0

### Recommendation R-006: Name who runs lint, formatting and the final diff review

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md`
- **Change:** Add one line to the plan's closing section saying that lint and formatting run in the regression gate before the commit and that the final review of the whole diff is the implement step's final review.
- **Verifier:** Read the plan's closing section.
- **Linked deviation(s):** F8
- **Priority:** P1
