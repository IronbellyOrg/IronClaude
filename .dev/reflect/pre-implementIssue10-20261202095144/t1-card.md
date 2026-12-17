# T1 reflection card (UC-1, pre-execution), second review (regenerated plan)

Spec: `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-095012/source.md` (the first source plus a `## Revision 1` section)
Tasklist: `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-095012/TASK-WF-implementIssue10-20261202-095012.md` (5 tasks, 4 phases)
Prior review: `.dev/reflect/pre-implementIssue10-20261202093559/REPORT.md` (blocking M1 to M4; medium M6 to M8; notes M10 to M13)

## Coverage

- Parsed requirement ids: 0 (the spec uses RP-, G-, D2-style labels). Inferred rows: 14 valid (INF-007 and INF-012 dropped, quote not verbatim); `artifacts/inferred-matrix.json`.
- Containment matching (threshold 0.6): 9 of 14 matched; coverage_pct_union 0.6429; S_dev_density 0.3571; coverage_degraded parsed-sparse. Unmatched: INF-006, INF-009, INF-013, INF-014, INF-015; by reading, the plan covers them (Task 1 re-reads dependencies, Constraints "Do not fake the missing pieces and do not build them", Task 4 rollback wording, Task 2 "do not run one command twice under two labels", Task 3 "defines no grading policy of its own").

## Prior blockers, checked against the new plan by reading

- M1 (template equality): Task 2 now asserts `template_sha256` equality and skips or expected-fails, naming both template names, when they differ (Task 2 text). Looks resolved.
- M2 (merge route): Task 3 splits leg C into a spec-panel half through `review merge` and a reflect half through `findings_v2.parse_block` and `review cluster`; the joint merge is leg C-joint, skipped until issue 1002 (Task 3 text). Looks resolved.
- M3 (leg D symmetry): Task 3 leg D cases name the parser or parsers per rule and read or quote RP-5's statement. Looks resolved.
- M4 (diff check): Task 4's acceptance check is limited to `-- docs/reference/review-panel-callers.md`. Looks resolved.

## Possible new issues

- N-1 (Task 3, reflect half): `review cluster` needs a cards folder and a `--snapshot` file (`src/superclaude/cli/review/cluster_cmd.py`); the plan does not say how the test builds them. [INFERRED] from the command's role in SKILL.md section 4.3a step 6; the reviewer should read `cluster_cmd.py`.
- N-2 (Task 2, leg B): the plan omits `--hard-exclude-class`; check the reflect skill's own wording at `src/superclaude/skills/sc-reflect-protocol/SKILL.md:340` that this is the documented unknown-executor path.
- N-3: the plan is longer and Task 3 holds six legs; the "about 350 lines" figure is an estimate only.

## Recommendations

- Confirm M1 to M4 resolved; grade N-1 to N-3 by consequence.
