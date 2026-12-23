reviewer: 1
reviewer_id: t5a-1
persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5
verdict: FAIL
card_text: |
  verdict: FAIL. The plan's layout check never says it counts only level-2 headings, so the Task 8 acceptance check cannot pass for `ISSUE-FULL.md` as written.

  ## Deviations and gaps

  1. Blocking (Decision), unpassable check. The source fixes rule L4 as "the non-wrapper **level-2** headings after Priority equal the template's closing set" (`.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:48`).
     - The plan restates it without the level. Constraints say "after `## Priority` only the template's closing headings follow" (plan line 21). The Task 1 message reads `headings after Priority are {found}, expected {row.closing}` (plan line 34).
     - Task 8 acceptance says "`Pick-up note` is the only non-wrapper heading after `## Priority`" (plan line 136). Task 7 has the same wording (plan line 123).
     - In `src/superclaude/core/ISSUE-FULL.md`, `## Pick-up note` (line 265) is followed by level-3 headings: `### Read this first` (267), `### Re-check these first` (271), `### Decisions: made, open, forbidden` (278), `### Hazards and gotchas` (293), `### Not verified` (297), `### How to answer` (301).
     - The plan tells the implementer to classify lines with the reader's `_classify`, which returns the heading level. An implementer who counts every level makes the FULL T-real case fail after Task 8. The Task 9 "all 28 items passed" check then also fails.
     - Affected action: writing `layout_problems` (Task 1), the "extra heading after Priority" mutation (Task 3, plan line 61), and the Task 7 and Task 8 acceptance checks.
     - Correcting it: add "level-2" to Task 1, to Constraints and to the two acceptance lines. That changes the required behaviour of the checker and the acceptance wording. The create templates and `ISSUE-STANDARD.md` have no level-3 headings after Priority, so only FULL is affected.

  2. Medium: the plan asks for a commit, and the source does not. Constraints say "The new test is committed red before any template edit" (plan line 26). The source says only "Write the new test first; run it alone" (`source.md:97`).
     - The same Constraints line says to push nothing, and the next bullet says the coordinator stages. Task 3 already records the red result in `./artifacts/t3-red-run.txt`.
     - Correcting it: change to "written and run red before any template edit". No acceptance check changes. This agrees with the T1 card's F1.

  3. Note: the Task 4 edge row `full_style_nested_criteria` does not name its opening criteria heading. The reader's rules (`issue_criteria.py:184-213`) make `## Acceptance Criteria` the natural choice, so this is low risk.

  What I checked, with no defect found:
  - Source-to-plan coverage: all ten scope files and every edit in source sections 5, 7 and 8 have a task. Section 6 (the tiers prose and its guards) and the section 8 gates are also covered.
  - Template edits match the real files: the quoted phrases in the line 1 comments of `ISSUE-HANDOFF.md` and `ISSUE-STANDARD.md` match the files. In `ISSUE-FULL.md`, `Done when` appears on lines 6, 10 (twice), 96 and 222, and `Priority` on lines 6 and 104. In `ISSUE-STANDARD.md`, lines 7-12 are the Priority paragraph, the "Only Owner answer" sentence sits at line 13, and the last checkbox is at line 56.
  - Lite templates: `ISSUE-BACKLOG.md` has only the four `##` headings. The byte-identity pin and the non-empty-line-under-heading pin (`tests/cli/test_issue_body_templates.py:44-47`, `:93-96`) are satisfied by the plan's spacing rules.
  - Create templates: all four have a single `## Priority` and a blank line before the phrase line. `Fix approach` and `Test plan` follow it, and the bug templates carry `Expected Behavior`. No bold criteria labels exist in any of the eight files. The folder glob `issue-*-*.md` matches exactly the four create templates. The 19 and 28 item counts add up.
  - Test pins: the `ISSUE-TIERS.md` guards (`:253-293`) fit the Task 9 prose. The five wording pins of Task 10 match lines 21, 40, 88, 126, 137 and 179-180.
  - Reader rows: the expected items for the new `SHAPES` rows follow from `_sections`, `_section_items` and the case-folded duplicate check in `extract_items` (`issue_criteria.py:184-306`). The reader's `_BOLD_LINE` does not match `**Priority.** High: blocked`, so the old-layout row is right.
  - Task 12 and Task 11: the Task 12 quoted lines match `docs/testing/release/G01-routing-help.md:268` and `:270`, and `ask_format.py:32` holds the comment Task 11 replaces.
  - Not verified: the 28-item and 5-failure red-run counts, which are predictions the plan turns into a stop rule.

  ## Findings block

  ```findings-v2
  {"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"The plan drops the spec's 'level-2' limit on headings after Priority. The Task 8 acceptance check ('only non-wrapper heading after Priority') fails for ISSUE-FULL.md, whose Pick-up note has level-3 headings.","refs":["REQ-1301003","REQ-1301002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":21,"line_end":21,"quote":"after `## Priority` only the template's closing headings follow"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":136,"line_end":136,"quote":"only non-wrapper heading after `## Priority`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":48,"line_end":48,"quote":"the non-wrapper level-2 headings after Priority equal the template's closing set"},{"role":"spec","path":"src/superclaude/core/ISSUE-FULL.md","line_start":265,"line_end":301,"quote":"### Read this first (30 seconds)"}]}
  {"id":"F2","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Constraints require the new test to be 'committed red' before template edits. The source says only to write and run it, and the plan elsewhere says push nothing and leave staging to the coordinator.","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":26,"line_end":26,"quote":"The new test is committed red before any template edit"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":97,"line_end":97,"quote":"Write the new test first; run it alone"}]}
  ```

  reviewer_model_self_report: claude-gw-tier1b (1M-context variant), running as reflect-pre reviewer 1.
