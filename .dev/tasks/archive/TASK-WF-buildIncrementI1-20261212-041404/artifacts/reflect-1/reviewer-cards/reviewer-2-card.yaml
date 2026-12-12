reviewer: 2
persona: qa
model_class: haiku
model_alias_resolved: claude-gw-tier2
raw_return: |
  # Reflect Reviewer: Deviation Findings

  **Reviewer persona**: Quality assurance, coverage and acceptance criteria
  **Total deviations**: 5   **Verdict**: FAIL, with four blocking findings and one non-blocking finding.

  | # | Category | Location | What diverged | Evidence | Severity |
  |---|----------|----------|---------------|----------|----------|
  | 1 | Drift | plan:201 | Blocking (Missing): the plan does not establish when the planned-write table (`apply-plan.tsv`) is created before the independent plan review consumes it. Review preparation requires that table, but its only producer is assigned to the later wave 10 task. | design-spec.md:607 (candidate holds it), design-spec.md:621 (hash covers it), plan:274-276 (producer, no order before review) | MEDIUM |
  | 2 | Drift | plan:279 | Blocking (Decision): Task 23 acceptance requires an `Approved` piece already at the planned value to produce a re-read row, while the same task (plan:276) says an already-approved issue gets none of the four watcher pieces. A correct implementation fails the acceptance line. | plan:276; design-spec.md:883 preserves the exception | MEDIUM |
  | 3 | Drift | plan:287 | Blocking (Decision): Task 24 directs the watcher-name test to read the allowed-Status list from the launch module; `ALLOWED_STATUSES` is defined in `predicates.py`, not `launch.py`. The test would fail on the unchanged repository. | predicates.py:435; launch.py:72-105 (no ALLOWED_STATUSES); design-spec.md:886 | MEDIUM |
  | 4 | Drift | plan:123 | Blocking (Decision): Task 9 acceptance requires the fixed branch name `issue-12-words`, while the source request says never hardcode a branch name into any skill or test. | source.md:1; plan:119 | MEDIUM |
  | 5 | Drift | coverage-matrix.json:34 | Medium: the matrix omits the instruction "Read all of design-spec.md" (INF-002 starts at "build only what the I-1 row names"). Coverage-record omission only. | source.md:1; coverage-matrix.json:31-34 | MEDIUM |

  Adherence summary: 8 spec units audited, 5 fully adherent; Authorized 0, Necessary 0, Drift 5, Regression 0.
  Notes: the six unmatched fragments are addressed across tasks or Constraints; whether the planner read the whole design could not be verified; no correctness gaps.
