```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 113
citations_revalidated: 79
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the pre-execution review of the plan `TASK-WF-designSpec-20261222-082824.md` (13 tasks) against the design spec it was built from (`source.md`). Two reviewers read the plan, and a debate merged their cards into one verdict.
What each answer does: The verdict is FAIL because two findings block the plan: it drops the spec's "level-2" limit on headings after Priority, and its final scope check cannot fail. Repairing the plan (the next workflow step) fixes both; ignoring them lets an implementer build a checker that fails on the Full template, or let out-of-scope edits pass unnoticed. No answer is needed from a person for the review itself.
Risks: The two blocking findings are cheap to repair, but the repair changes the predicted test counts (28 and 23) if a test is added for the one untested message, so every place those counts appear must change together.

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (reviewer 1, analyzer lens, verdict FAIL) -->
<!-- Merge date: 2026-12-22T09:22:31Z -->
<!-- Plan applied: artifacts/reflect-pre/adversarial/adversarial/refactor-plan.md (13 planned changes) -->

<!-- Source: Variant 1, verdict line (modified per Change 1; debate consensus keeps FAIL and drops "cannot pass") -->
verdict: FAIL. The plan restates the closing-heading rule without its level-2 limit, so its written acceptance checks conflict with `ISSUE-FULL.md`, and its Task 13 scope gate compares commits only, so it cannot catch an out-of-scope working-tree edit. Both must be corrected before execution.

Paths used below: the plan is `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md`; the spec is `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md`. Each finding gives its grade, file:line evidence, the consequence of correcting it, and the suggested correction. Findings are ordered Blocking, then Medium, then Note.

## Deviations and gaps

<!-- Source: Variant 1, Deviations and gaps item 1 and findings-block F1 (restated per Change 2); debate merged findings 1 and 2; invariant probe INV-001 -->
### F1. Blocking (Decision): the closing-heading rule lost its level-2 limit, so the acceptance text is false for the Full template

- Grade: Blocking (Decision), narrow form: the plan's written acceptance text is false for the FULL template; this is not a claim that no correct implementation can pass. If the review gate reserves Blocking for proof that no correct implementation can pass, this one defect is Medium instead and must still be corrected before execution.
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:48` ("the non-wrapper level-2 headings after Priority equal the template's closing set").
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:21` (Constraints: "after `## Priority` only the template's closing headings follow"), `:34` (Task 1 message `headings after Priority are {found}, expected {row.closing}`; it does not say which classified items form the closing set), `:123` (Task 7 acceptance: "`Pick-up note` as the only non-wrapper heading after Priority") and `:136` (Task 8 acceptance: "`Pick-up note` is the only non-wrapper heading after `## Priority`").
- Evidence (repo): `src/superclaude/core/ISSUE-FULL.md` lines 265-301 (`## Pick-up note` at 265, then `###` headings at 267, 271, 278, 293, 297, 301) and the full-line bold label `**Forbidden (a "do not" list for any agent):**` at `src/superclaude/core/ISSUE-FULL.md:284`; the full-line bold label `**Forbidden, and stop and ask the owner when:**` at `src/superclaude/core/ISSUE-STANDARD.md:66`. The reader's `_classify` returns kind and level (`src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:173-181`) and `_BOLD_LINE` (`src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:76`) matches both bold labels, so a checker that counts every classified item would count them. An implementer who counts every level makes the FULL T-real case fail after Task 8, and the Task 9 "all 28 items passed" check then also fails. The STANDARD case is a conditional risk, not an observed failure.
- Consequence of correcting: the required behaviour of `layout_problems` (Task 1) and the wording of the Task 7 and Task 8 acceptance checks change; the test counts do not change by this item alone (F4 covers the mutation it touches).
- Suggested correction: at plan lines 21, 34, 123 and 136 say "non-wrapper level-2 (`##`) headings only; `###` headings and full-line bold labels are not counted", and keep bold labels in the criteria-source detection (rule L2).

<!-- Source: invariant probe INV-009 (new Blocking item per Change 7) -->
### F3. Blocking (Decision): the Task 13 scope gate compares commits only, so it cannot fail

- Grade: Blocking (Decision).
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:205` (Task 13: "`git diff --name-only origin/integration...HEAD` lists only the ten scope files ..."). `HEAD` and `origin/integration` both resolve to `d865ad2fc` (no branch commit). `.dev/issues/1301/launch-prompt.md:21` ("Make no commit, push no branch") and `.dev/issues/1301/launch-prompt.md:23` (commit only "After the last step"). A three-dot diff compares commits only, so at Task 13 it is empty and passes whatever the working tree holds.
- Evidence (spec): the out-of-scope list kept byte-identical, `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:28`, restated at plan line 22. The four create templates, `refs/create.md`, `SKILL.md`, `core/CLAUDE.md` and `tests/skills/test_issue_protocol.py` have no working-tree check; only `issue_criteria.py` gets one (plan line 82).
- Consequence of correcting: the Task 13 gate becomes able to fail; an out-of-scope edit or a stray file now stops the run before the commit step.
- Suggested correction: at plan line 205 replace the command with `git diff --name-only origin/integration` (working tree against the base) plus `git status --short` (for untracked files), with the same expected list.

<!-- Source: invariant probe INV-002 (new Medium item per Change 4) -->
### F4. Medium: the "extra heading after Priority" mutation names no heading level

- Grade: Medium.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:61` (T-mut "add an extra heading after Priority (the closing-set message)") names no heading level; the stop rule is at `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:67`.
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:48` (level-2 limit).
- Consequence of correcting: without it, after the F1 repair a `###` mutation no longer fires the closing-set message, the red run shows 6 failures instead of 5, and the stop rule at plan line 67 halts Task 3 with no pointer to the cause. With it, the 28-item and 5-failure predictions hold.
- Suggested correction: at plan line 61 write "an extra `##` heading after Priority".

<!-- Source: invariant probe INV-005 (new Medium item per Change 5) -->
### F5. Medium: no mutation proves the Priority phrase-line message can fire

- Grade: Medium.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:40` (Task 1 acceptance: "every message above is produced by a body that breaks exactly that rule") against `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:61` (the 8 mutations cover criteria sources (2), order, closing set, bold line, criteria count (2) and Priority count; none breaks the phrase line); plan lines 66-67 (28 items, exactly 5 failures, 23 passed).
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:66` (item inventory, 28) and `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:97` (28 items, exactly 5 failed, 23 passed).
- Consequence of correcting: adding the mutation makes 29 items; the 28 and 23 predictions at plan lines 66-67 (and the matching spec counts) must change to 29 and 24, or the stop rule halts Task 3. Every count site must change together.
- Suggested correction: add a ninth T-mut item that removes or breaks the Priority value line, and update the counts to 29 items and 24 passed in the plan; or, if the counts must stay, state in Task 1 acceptance that the phrase message is proven by an in-memory check outside the 28 items.

<!-- Source: invariant probe INV-010 (new Medium item per Change 6) -->
### F6. Medium: the Task 13 diff-size measurement has no method and omits the untracked test file

- Grade: Medium.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:198` and `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:206` ("The measured total of changed lines is recorded; if it exceeds 300 ...") give no method; `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:69` (Task 3 adds the untracked test file's line count to `git diff --shortstat origin/integration`). `.dev/issues/1301/launch-prompt.md:21` (nothing committed or staged before the last step), so `git diff` omits the new untracked test file.
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:98` (size check against the issue's 300-line limit).
- Consequence of correcting: the recorded total can rise by the new test file's size and may cross the 300-line limit, which triggers the two-pull-request note at plan line 206.
- Suggested correction: at plan line 206 state the method: `git diff --shortstat origin/integration` plus the line count of every untracked file in scope (the same method as plan line 69).

<!-- Source: Variant 1, Deviations and gaps item 2 and findings-block F2 (regraded and corrected per Change 3); debate merged findings 3 and 8; invariant probe INV-011 -->
### F2. Note: the plan asks for the red test to be committed; the spec and the launch rule do not

- Grade: Note.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:26` ("The new test is committed red before any template edit"); plan line 20 says the coordinator stages `.dev/tasks`.
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:97` ("Write the new test first; run it alone"). The launch rule is stronger than spec silence: `.dev/issues/1301/launch-prompt.md:21` ("Make no commit, push no branch"), `.dev/issues/1301/launch-prompt.md:23` (commit and push only "After the last step") and `.dev/issues/1301/launch-prompt.md:28` (the commit step).
- Consequence of correcting: no acceptance check and no count changes; the red run is still recorded in `./artifacts/t3-red-run.txt`.
- Suggested correction: change plan line 26 to "written and run red before any template edit".

<!-- Source: Variant 1, Deviations and gaps item 3 (replaced per Change 10); debate merged finding 6; invariant probe INV-018 -->
### F7. Note: the nested-criteria reader row names no opening criteria heading

- Grade: Note.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:75` (Task 4 row `full_style_nested_criteria` names no opening criteria heading).
- Evidence (spec and reader): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:100` (the Full-style nested criteria row); `_starts_section` needs a name starting "acceptance" or in `_SECTION_EQUALS` (`src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:165-166`), with the reader rules at `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:184-213`; without an opening heading the reader returns zero items.
- Consequence of correcting: the expected items of that one reader row become defined; no count changes.
- Suggested correction: name the opening criteria heading in that row at plan line 75, for example `## Acceptance Criteria`.

<!-- Source: Variant 2, Deviations and gaps F1 and its four bullets (per Change 8); debate merged finding 4 -->
### F8. Note: the coverage record omits four explicit spec obligations that the plan carries

- Grade: Note.
- Evidence: the coverage record `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/artifacts/coverage-matrix.json` has no row for:
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:28` (out-of-scope list kept byte-identical; plan line 22);
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:52` (classify heading and criteria lines with the reader; plan line 34);
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:66` (each broken example starts from a body first checked as valid; plan line 61);
  - `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:93` (whole-line heading check against the 20,000-character limit; plan line 159).
- Consequence of correcting: only the coverage record changes; no plan task, check or count changes.
- Suggested correction: add the four rows to the coverage record.

<!-- Source: invariant probe INV-019 (regraded from the probe's MEDIUM to Note per Change 9) -->
### F9. Note: the change reaches people who file issues only through steps outside the plan

- Grade: Note.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:198` only writes a note. The installed copies `~/.claude/ISSUE-HANDOFF.md:21`, `~/.claude/ISSUE-BACKLOG.md:21`, `~/.claude/ISSUE-STANDARD.md:51` and `~/.claude/ISSUE-FULL.md:222` still read `## Done when`. Steps outside the plan: commit and push (`.dev/issues/1301/launch-prompt.md` lines 23-28), pull request review and CI, merge into `integration`, release to `master`, and each user running `superclaude update`.
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:20` and `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:118` (installed copies keep the old layout until `superclaude update`).
- Consequence of correcting: none to the plan's tasks; the pull request notes gain one sentence.
- Suggested correction: in the Task 13 notes (plan line 198) state that the change reaches filed issues only after release and `superclaude update`.

<!-- Source: invariant probe INV-003 (per Change 11) -->
### F10. Note: wrapper tokens and closing names are not said to be compared casefolded

- Grade: Note.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:21` and `:34` give `WRAPPER_TOKENS` as `[HUMAN]`, `[/AGENT]` and closing names as `Fix approach`; plan line 34 casefolds only `extra_criteria`. `_normalise_heading` casefolds (`src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:162`).
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:52` (the test uses the reader's normalised name).
- Consequence of correcting: none to counts; a wrong-case comparison would fail loudly in the red run.
- Suggested correction: say at plan line 34 that tokens and closing names are compared casefolded.

<!-- Source: invariant probe INV-006 (per Change 11) -->
### F11. Note: Task 1 acceptance cannot be proven without changing the fixed item count

- Grade: Note.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:40-41` (Task 1 acceptance) against the fixed 28-item total at plan lines 66-67.
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:66` (item inventory, 28).
- Consequence of correcting: none to counts; without it, Task 1 acceptance is unproven until Task 3.
- Suggested correction: say in Task 1 that its acceptance is checked in memory, adding no pytest items.

<!-- Source: invariant probe INV-012 (per Change 11) -->
### F12. Note: task dependencies do not encode what the Task 9 and Task 10 checks need

- Grade: Note.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:144` (Task 9 "Depends on: Task 8") against plan line 152 (needs all 28 passed, which needs Tasks 5, 6, 7); plan line 157 (Task 10 depends on Task 9) against plan line 164.
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:99-101` (edit order, then the test updates).
- Consequence of correcting: none to counts; today the plan is safe only under strict number order.
- Suggested correction: list Tasks 5-8 as dependencies of Tasks 9 and 10.

<!-- Source: invariant probe INV-013 (per Change 11) -->
### F13. Note: the red run does not prove the closing-set level filter

- Grade: Note.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:48` (the T-base core-wrapper body need not hold a `###` heading or full-line bold label under its closing heading).
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:66` (mutations start from a T-base body).
- Consequence of correcting: none to counts; without it, the level filter of F1 is first proven only by the FULL T-real case after Task 8.
- Suggested correction: put one `###` heading and one full-line bold label under the closing heading of the T-base core body.

<!-- Source: debate merged finding 7; invariant probe INV-024 (per Change 12) -->
### F14. Note: the tiers-guide prose repeats the closing rule without its level

- Grade: Note.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:146` ("after `## Priority` only the route's closing headings follow", no level).
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:89` (same wording, no level).
- Consequence of correcting: prose only; no check changes.
- Suggested correction: add "level-2" when the F1 wording is applied.

<!-- Source: debate merged finding 5 (per Change 13) -->
### F15. Note: the coverage record is sparse and marks the closing-set rule as matched although the level was lost

- Grade: Note.
- Evidence: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/artifacts/coverage-matrix.json` is `parsed-sparse` with 20 unmapped inferred rows, and its row INF-014 (the quote of `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:48`) is matched by containment (0.7273) to Task 1, although the plan lost "level-2" (plan line 21).
- Consequence of correcting: limits how far the record can be trusted as proof of coverage; no plan task changes. This note does not claim the missing row caused the lost level.
- Suggested correction: treat containment matches as unverified when the record is sparse.

## What was checked

<!-- Source: Variant 1, "What I checked, with no defect found" list (kept unchanged); "Not verified" line extended per the plan's kept-from-base note (debate merged findings, last paragraph; invariant probe summary "Not run") -->
Checked, with no defect found:

- Source-to-plan coverage: all ten scope files and every edit in source sections 5, 7 and 8 have a task. Section 6 (the tiers prose and its guards) and the section 8 gates are also covered.
- Template edits match the real files: the quoted phrases in the line 1 comments of `ISSUE-HANDOFF.md` and `ISSUE-STANDARD.md` match the files. In `ISSUE-FULL.md`, `Done when` appears on lines 6, 10 (twice), 96 and 222, and `Priority` on lines 6 and 104. In `ISSUE-STANDARD.md`, lines 7-12 are the Priority paragraph, the "Only Owner answer" sentence sits at line 13, and the last checkbox is at line 56.
- Lite templates: `ISSUE-BACKLOG.md` has only the four `##` headings. The byte-identity pin and the non-empty-line-under-heading pin (`tests/cli/test_issue_body_templates.py:44-47`, `:93-96`) are satisfied by the plan's spacing rules.
- Create templates: all four have a single `## Priority` and a blank line before the phrase line. `Fix approach` and `Test plan` follow it, and the bug templates carry `Expected Behavior`. No bold criteria labels exist in any of the eight files. The folder glob `issue-*-*.md` matches exactly the four create templates. The 19 and 28 item counts add up.
- Test pins: the `ISSUE-TIERS.md` guards (`:253-293`) fit the Task 9 prose. The five wording pins of Task 10 match lines 21, 40, 88, 126, 137 and 179-180.
- Reader rows: the expected items for the new `SHAPES` rows follow from `_sections`, `_section_items` and the case-folded duplicate check in `extract_items` (`issue_criteria.py:184-306`). The reader's `_BOLD_LINE` does not match `**Priority.** High: blocked`, so the old-layout row is right.
- Task 12 and Task 11: the Task 12 quoted lines match `docs/testing/release/G01-routing-help.md:268` and `:270`, and `ask_format.py:32` holds the comment Task 11 replaces.
- Not verified: the 28-item and 5-failure red-run counts, which are predictions the plan turns into a stop rule; no checker, test or `/sc:implement` run; the owner-decision state and the live GitHub issue body were not checked.

## Findings summary

<!-- Source: merge of Variant 1, Variant 2, invariant probe and debate per refactor-plan Changes 1-13 -->
| id | grade | one line |
|---|---|---|
| F1 | Blocking (Decision) | Closing-heading rule lost its level-2 limit; Task 7 and Task 8 acceptance text is false for `ISSUE-FULL.md` |
| F3 | Blocking (Decision) | Task 13 three-dot scope gate compares commits only and cannot fail while nothing is committed |
| F4 | Medium | "Extra heading after Priority" mutation names no level; after the F1 repair the red run would show 6 failures |
| F5 | Medium | No mutation proves the phrase-line message; adding one changes the 28 and 23 counts |
| F6 | Medium | Task 13 diff-size measurement has no method and omits the untracked test file |
| F2 | Note | "Committed red" is not in the spec and conflicts with the launch rule's no-commit-before-the-last-step |
| F7 | Note | `full_style_nested_criteria` reader row names no opening criteria heading |
| F8 | Note | Coverage record omits four spec obligations that the plan carries |
| F9 | Note | The change reaches people who file issues only through steps outside the plan |
| F10 | Note | Wrapper tokens and closing names are not said to be compared casefolded |
| F11 | Note | Task 1 acceptance cannot be proven without changing the fixed 28-item count |
| F12 | Note | Task 9 and Task 10 dependencies do not list Tasks 5-8 |
| F13 | Note | The T-base core body does not exercise the level filter of F1 |
| F14 | Note | Tiers-guide prose repeats the closing rule without its level |
| F15 | Note | Coverage record is sparse and marks the closing-set rule as matched by containment |

finding_counts: {blocking: 2, label_high: 0, medium: 3, note: 10}

### Findings block

Rows exist only where the refactoring plan assigns one (F7, F14 and F15 carry no block row); each row's severity and `blocking` flag match the prose grade (Blocking: `MAJOR` with `blocking: true`; Medium: `MAJOR` with `blocking: false`; Note: `MINOR`).

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"The plan drops the spec's level-2 limit on headings after Priority (plan 21, 34, 123, 136). Its Task 7 and Task 8 acceptance text is false for ISSUE-FULL.md, whose Pick-up note holds ### headings and a full-line bold label; STANDARD's bold label is a conditional risk.","refs":["REQ-1301003","REQ-1301002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":21,"line_end":21,"quote":"after `## Priority` only the template's closing headings follow"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":34,"line_end":34,"quote":"headings after Priority are {found}, expected {row.closing}"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":123,"line_end":123,"quote":"`Pick-up note` as the only non-wrapper heading after Priority"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":136,"line_end":136,"quote":"only non-wrapper heading after `## Priority`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":48,"line_end":48,"quote":"the non-wrapper level-2 headings after Priority equal the template's closing set"},{"role":"spec","path":"src/superclaude/core/ISSUE-FULL.md","line_start":265,"line_end":301,"quote":"### Read this first (30 seconds)"},{"role":"spec","path":"src/superclaude/core/ISSUE-FULL.md","line_start":284,"line_end":284,"quote":"**Forbidden (a \"do not\" list for any agent):**"},{"role":"spec","path":"src/superclaude/core/ISSUE-STANDARD.md","line_start":66,"line_end":66,"quote":"**Forbidden, and stop and ask the owner when:**"}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Constraints require the new test to be 'committed red' before template edits. The source says only to write and run it, and the launch rule allows no commit before the last step.","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":26,"line_end":26,"quote":"The new test is committed red before any template edit"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":97,"line_end":97,"quote":"Write the new test first; run it alone"},{"role":"spec","path":".dev/issues/1301/launch-prompt.md","line_start":21,"line_end":21,"quote":"Make no commit, push no branch"},{"role":"spec","path":".dev/issues/1301/launch-prompt.md","line_start":23,"line_end":23,"quote":"After the last step:"}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"vacuous-check","lens":"reflect-pre","claim":"Task 13's scope gate uses a three-dot diff against HEAD, which equals origin/integration because nothing is committed before the last step, so it passes whatever the working tree holds and cannot guard the byte-identical out-of-scope list.","refs":["REQ-1301002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":205,"line_end":205,"quote":"`git diff --name-only origin/integration...HEAD` lists only the ten scope files"},{"role":"spec","path":".dev/issues/1301/launch-prompt.md","line_start":21,"line_end":21,"quote":"Make no commit, push no branch"},{"role":"spec","path":".dev/issues/1301/launch-prompt.md","line_start":23,"line_end":23,"quote":"After the last step:"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":28,"line_end":28,"quote":"Out of scope: the four create templates, `refs/create.md`, `SKILL.md`, `core/CLAUDE.md` rule 10, `issue_criteria.py`"}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The T-mut 'extra heading after Priority' names no level; after the level-2 repair a ### mutation no longer fires the closing-set message and the red run shows 6 failures, tripping the stop rule.","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":61,"line_end":61,"quote":"add an extra heading after Priority (the closing-set message)"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":48,"line_end":48,"quote":"the non-wrapper level-2 headings after Priority equal the template's closing set"}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 1 acceptance needs every checker message produced by a body breaking only that rule, but none of the 8 mutations breaks the Priority phrase line; adding one makes 29 items and breaks the 28 and 23 predictions.","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":40,"line_end":40,"quote":"every message above is produced by a body that breaks exactly that rule"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":61,"line_end":61,"quote":"add an extra heading after Priority (the closing-set message)"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":67,"line_end":67,"quote":"exactly 5 failed (the four core-template T-real cases and T6) and 23 passed"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":97,"line_end":97,"quote":"expect exit 1 with 28 items, exactly 5 failed"}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 13 records the measured diff total with no method; with nothing staged, git diff omits the new untracked test file, so the total can read low against the 300-line limit.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":206,"line_end":206,"quote":"The measured total of changed lines is recorded; if it exceeds 300"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":69,"line_end":69,"quote":"`git diff --shortstat origin/integration` plus the line count of the new test file"},{"role":"spec","path":".dev/issues/1301/launch-prompt.md","line_start":21,"line_end":21,"quote":"Make no commit, push no branch"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":98,"line_end":98,"quote":"if the total is likely above the issue's 300-line limit"}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The coverage record has no rows for scope exclusions, reader-based line classification, known-valid mutation baselines and the whole-line 20,000-character check. The plan carries these obligations; correcting the record does not change implementation.","refs":["REQ-1301002","REQ-1301003"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":28,"line_end":28,"quote":"Out of scope: the four create templates"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":22,"line_end":22,"quote":"Out of scope and byte-identical to `origin/integration`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":52,"line_end":52,"quote":"the test classifies each visible line with the reader's `_classify(line)`"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":34,"line_end":34,"quote":"`layout_problems` classifies each visible line with the reader's `_classify` and `_starts_section`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":66,"line_end":66,"quote":"Mutations start from a T-base body (an in-memory text first checked to give `[]`)"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":61,"line_end":61,"quote":"each applying one defect to a T-base body that was first checked to return an empty list"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":93,"line_end":93,"quote":"the 20,000-character check uses the whole-line"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":159,"line_end":159,"quote":"a whole-line match so that guide text quoting the heading cannot satisfy the check"}]}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Filed issues get the new layout only after commit, review, merge, release and each user's superclaude update, all outside the plan; the installed copies still read '## Done when'.","refs":["REQ-1301001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":198,"line_end":198,"quote":"the sentence telling users to run `superclaude update` because installed copies under `~/.claude/` keep the old layout until then"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":20,"line_end":20,"quote":"installed copies keep the old layout until `superclaude update`"},{"role":"spec","path":"~/.claude/ISSUE-HANDOFF.md","line_start":21,"line_end":21,"quote":"## Done when"}]}
{"id":"F10","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Plan 34 casefolds only extra_criteria; wrapper tokens and closing names are given in mixed case while the reader's norm is casefolded.","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":34,"line_end":34,"quote":"plus the casefolded `row.extra_criteria`"},{"role":"spec","path":"src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py","line_start":162,"line_end":162,"quote":"return \" \".join(text.split()).casefold()"}]}
{"id":"F11","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 1 acceptance cannot be shown without adding pytest items to the fixed 28-item total, so it stays unproven until Task 3.","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":40,"line_end":41,"quote":"`layout_problems` returns an empty list for an in-memory create-shaped body"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":66,"line_end":66,"quote":"The test file holds 28 items in six groups"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":66,"line_end":66,"quote":"Item inventory (28)"}]}
{"id":"F12","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 9 depends only on Task 8 and Task 10 only on Task 9, but their acceptance needs the edits of Tasks 5-8; safe only under strict number order.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":144,"line_end":144,"quote":"Depends on: Task 8"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":152,"line_end":152,"quote":"now reports all 28 items passed"}]}
{"id":"F13","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The T-base core-wrapper body need not hold a ### heading or full-line bold label under its closing heading, so the red run does not prove the closing-set level filter.","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":48,"line_end":48,"quote":"T-base: two items, one create-shaped and one core-wrapper-shaped in-memory body"}]}
```

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | This design makes all eight templates use the first form, adds one test that keeps them aligned, and leaves the reader that extracts criteria from filed issues unchanged. | source.md:16 | unmapped by the string rule (best Task 8 at 0.4) |
| INF-002 | In scope: the four core templates, `ISSUE-TIERS.md` (new final section), a comment in `ask_format.py`, three lines of `docs/testing/release/G01-routing-help.md`, | source.md:26 | unmapped by the string rule (best Task 12 at 0.5238) |
| INF-003 | five pinned wording spots in `tests/cli/test_issue_body_templates.py`, new `SHAPES` rows in `tests/skills/test_issue_criteria.py`, and the new `tests/skills/test_issue_template_consistency.py`. | source.md:26 | unmapped by the string rule (best Task 4 at 0.5714) |
| INF-004 | rename `Done when`, replace bold Priority line by a `## Priority` section after the criteria | source.md:35 | matched Task 3 (containment 0.875) |
| INF-005 | \| `src/superclaude/core/ISSUE-TIERS.md` \| prose home of the contract \| new final section \| | source.md:36 | matched Task 9 (containment 0.9167) |
| INF-006 | \| `tests/skills/test_issue_template_consistency.py` \| enforcement \| new \| | source.md:37 | matched Task 1 (containment 0.8333) |
| INF-007 | \| `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` \| reader (consumer) \| none \| | source.md:38 | DROPPED by the evidence validator |
| INF-008 | \| `tests/skills/test_issue_criteria.py` \| reader regression \| new `SHAPES` rows only \| | source.md:39 | matched Task 4 (containment 1.0) |
| INF-009 | \| `tests/cli/test_issue_body_templates.py` \| core-template pins \| five wording edits (section 7) \| | source.md:40 | matched Task 6 (containment 0.7273) |
| INF-010 | Constants: criteria heading `## Acceptance Criteria` (level 2, exact case); Priority heading `## Priority` (level 2); Priority value phrase `Exactly one of Urgent, High, Medium or Low`. | source.md:46 | matched Task 1 (containment 0.875) |
| INF-011 | L1 exactly one criteria heading line; | source.md:48 | matched Task 1 (containment 0.8333) |
| INF-012 | L2 the set of heading or bold-label names that the reader treats as criteria starts equals `{acceptance criteria}` (plus `{expected behavior}` for the two bug templates); | source.md:48 | matched Task 1 (containment 0.7222) |
| INF-013 | L3 exactly one `## Priority`, first non-empty line after it contains the phrase, no line starts with `**Priority.**`; | source.md:48 | matched Task 5 (containment 0.7273) |
| INF-014 | L4 criteria before Priority, and the non-wrapper level-2 headings after Priority equal the template's closing set; | source.md:48 | matched Task 1 (containment 0.7273) |
| INF-015 | L5 any route heading may sit above Priority; | source.md:48 | matched Task 9 (containment 0.6667) |
| INF-016 | L6 the four level bullets keep their current wording and source. | source.md:48 | unmapped by the string rule (best Task 3 at 0.5) |
| INF-017 | Closing sets: create templates `Fix approach`, `Test plan`; HANDOFF `Who it is for`; BACKLOG, STANDARD, FULL `Pick-up note`. | source.md:50 | matched Task 9 (containment 0.9333) |
| INF-018 | Design decision D-1 (a refinement of the requirements, to confirm in the plan): | source.md:52 | unmapped by the string rule (best Task 5 at 0.3333) |
| INF-019 | If `_classify` is judged too private, the fallback is to copy the two regexes with a comment pointing at `issue_criteria.py:74-76`. | source.md:52 | matched Task 1 (containment 1.0) |
| INF-020 | Load the reader with `importlib.util.spec_from_file_location` under a module name distinct from the one in `test_issue_criteria.py` (that file uses `issue_criteria_under_test`, :47), pointing at the reader's path. | source.md:56 | matched Task 1 (containment 0.8235) |
| INF-021 | Data: `Row(path, closing, extra_criteria=())` frozen dataclass and the `ROWS` tuple of eight rows | source.md:58 | matched Task 1 (containment 0.9) |
| INF-022 | for the FULL row, returns text up to and including the line `<!-- issue-template: full -->` (cut by string match, today line 313; never by number); otherwise returns text unchanged. | source.md:62 | matched Task 1 (containment 0.7059) |
| INF-023 | yields lines outside fenced code (backtick and tilde) and outside HTML comments (single-line and multi-line); `<details>` blocks stay visible. | source.md:63 | matched Task 1 (containment 0.9375) |
| INF-024 | one message per broken rule, with the exact messages of `merged-requirements.md` 6.1 (T1 to T4). | source.md:64 | unmapped by the string rule (best Task 1 at 0.4545) |
| INF-025 | All counts and positions use whole-line equality, never substring search, because line 1 of each create template is a comment quoting `## Priority, ## Fix approach and ## Test plan`. | source.md:64 | matched Task 1 (containment 0.6842) |
| INF-026 | Item inventory (28): T-real 8, T-count 1, T-leak 8, T-base 2, T-mut 8, T6 1. | source.md:66 | matched Task 3 (containment 0.8889) |
| INF-027 | no mutation reads a template file, so no `tmp_path`. | source.md:66 | matched Task 2 (containment 0.8) |
| INF-028 | for each of the eight bodies it calls the reader's public `extract_items(body)` (reader :288) and checks that neither kept items nor dropped texts start with `Urgent:`, `High:`, `Medium:` or `Low:`; | source.md:68 | matched Task 2 (containment 0.6842) |
| INF-029 | reads `src/superclaude/core/ISSUE-TIERS.md`, finds `## Shared layout of issue bodies`, and requires a code span of the form `## <name>` for every name in `{Acceptance Criteria, Priority}` plus every row's closing set (six names). | source.md:70 | matched Task 3 (containment 0.88) |
| INF-030 | The list is derived from `ROWS`, so a new closing section fails T6 until the prose names it. | source.md:70 | matched Task 3 (containment 0.7273) |
| INF-031 | Each edit is located by its quoted whole-line text; the line number is only a hint; if the text is not found exactly once, stop and re-read. | source.md:74 | unmapped by the string rule (best Task 3 at 0.5333) |
| INF-032 | the heading `## Priority`, the placeholder line without its bold label, and the four unchanged level bullets. | source.md:74 | matched Task 6 (containment 0.9) |
| INF-033 | E1 comment phrase `Done when` to `Acceptance Criteria` (line 1); E2 delete lines 5-10; E3 line 21 heading rename; E4 insert Priority block after the criteria item and before `## Who it is for` | source.md:78 | matched Task 5 (containment 0.619) |
| INF-034 | placeholder directly under the heading (pinned for Lite, `tests/cli/test_issue_body_templates.py:44-47`) | source.md:78 | matched Task 6 (containment 0.7273) |
| INF-035 | same E1 to E4, last heading `## Pick-up note`; text before the last heading stays byte-identical to HANDOFF (`test_issue_body_templates.py:93-96`) | source.md:79 | matched Task 6 (containment 0.6875) |
| INF-036 | E1 phrase; E2 delete lines 7-12 (Priority block inside `[HUMAN]` plus trailing blank); E3 line 51 rename; E4 insert Priority block before `## Pick-up note` | source.md:80 | unmapped by the string rule (best Task 7 at 0.5238) |
| INF-037 | E1 line 6 phrase; E2 line 10 both mentions; E3 line 96 read-order sentence names | source.md:81 | unmapped by the string rule (best Task 8 at 0.5385) |
| INF-038 | E4 delete lines 104-109 from the Quick reference; E5 line 222 rename; E6 insert Priority block before `## Pick-up note` (:265) | source.md:81 | unmapped by the string rule (best Task 8 at 0.5) |
| INF-039 | blank line after the heading; the 20,000-character rule stays | source.md:81 | matched Task 8 (containment 0.875) |
| INF-040 | Total: 18 template edits in four files. This is above the 5-edit limit of the repository rule, so implementation goes through a written plan. | source.md:83 | unmapped by the string rule (best Task 13 at 0.5625) |
| INF-041 | it moves from line 13 to line 7 once lines 7-12 go | source.md:85 | unmapped by the string rule (best Task 13 at 0.5714) |
| INF-042 | FULL's Metadata line (:102); all markers (`<!-- issue-template: lite\|full -->`); FULL Part 2 cards. | source.md:85 | matched Task 8 (containment 0.8) |
| INF-043 | Heading `## Shared layout of issue bodies` at the end of the file. At most 12 lines of prose, no table (a table row starting `\| Breadth \|` or `\| Coupling \|` would break `tests/cli/test_issue_body_templates.py:256-262`). | source.md:89 | DROPPED by the evidence validator |
| INF-044 | Required content, in this order: (1) every issue body uses `## Acceptance Criteria` then `## Priority`, with the value as `<Level>: <reason>`; | source.md:89 | matched Task 9 (containment 0.9167) |
| INF-045 | (2) after `## Priority` only the route's closing headings follow (create: `## Fix approach`, `## Test plan`; Lite handoff `## Who it is for`; Lite backlog, Standard and Full `## Pick-up note`); | source.md:89 | matched Task 9 (containment 1.0) |
| INF-046 | (3) route-specific sections may sit above Priority; (4) the create templates are at `~/.claude/skills/sc-issue-protocol/templates/issue-<type>-<size>.md`; | source.md:89 | matched Task 9 (containment 1.0) |
| INF-047 | (5) last sentence: issues already filed with `## Done when` or a bold `**Priority.**` line stay valid, because the reader accepts both. | source.md:89 | matched Task 9 (containment 1.0) |
| INF-048 | Guards from the existing tests: no `_FORBIDDEN_TEXT` entry (including `<!-- sc:issue:`), no `src/superclaude/`, `/home/` or `<!-- issue-template:` text, exactly two `gh issue ... --body-file` code spans stay in the file, the area sentence is not quoted. | source.md:89 | matched Task 9 (containment 0.8333) |
| INF-049 | `:21` `_COMMON` gains `"Acceptance Criteria", "Priority"` in place of `"Done when"` | source.md:93 | matched Task 10 (containment 0.75) |
| INF-050 | :40` test name `four_headings` becomes `five_headings`; `:88` and `:126` comment phrase; `:137` heading tuple; | source.md:93 | unmapped by the string rule (best Task 1 at 0.3846) |
| INF-051 | No assertion is deleted or loosened. | source.md:93 | unmapped by the string rule (best Task 10 at 0.3333) |
| INF-052 | the `AUTHORITY_LABELS` tuple and `tests/cli/test_ask_format.py:484` are untouched. | source.md:93 | matched Task 11 (containment 0.75) |
| INF-053 | `docs/testing/release/G01-routing-help.md:33, :268, :270`: Lite heading lists become the five headings; line 252 (a plain-words prompt) stays. | source.md:93 | matched Task 12 (containment 0.7273) |
| INF-054 | Write the new test first; run it alone; expect exit 1 with 28 items, exactly 5 failed (the four core T-real cases and T6) and 23 passed. | source.md:97 | matched Task 3 (containment 0.8947) |
| INF-055 | Any other count or failing set: stop before editing a template and re-read the test and the section 6.3 reasoning of the requirements. | source.md:97 | matched Task 3 (containment 0.7692) |
| INF-056 | Size check: after the test exists, estimate the remaining diff; if the total is likely above the issue's 300-line limit, stop and tell the owner (fallback: two pull requests, offered, not assumed). | source.md:98 | matched Task 13 (containment 0.6522) |
| INF-057 | Edit the four core templates, then `ISSUE-TIERS.md`, the `ask_format.py` comment and G01. | source.md:99 | matched Task 3 (containment 0.7273) |
| INF-058 | Update `tests/cli/test_issue_body_templates.py`; add the `SHAPES` rows (three layout rows plus five edge rows: empty criteria then Priority, Full-style nested criteria, both old names in either order, Priority hidden in a comment or fence). | source.md:100 | unmapped by the string rule (best Task 4 at 0.5926) |
| INF-059 | Gates: `make sync-dev` then `make verify-sync` (both must exit 0; `core/` is not copied by `sync-dev`), the seven focused test files, `make lint`, `make test`, | source.md:101 | matched Task 13 (containment 0.8571) |
| INF-060 | `git diff --name-only origin/integration...HEAD` limited to the ten scope files plus `.dev/` paths, nothing under `.claude/`. | source.md:101 | matched Task 13 (containment 0.875) |
| INF-061 | Evidence rule (issue 1591): keep only the summary line and the `FAILED`/`ERROR` lines of full test runs under `.dev/tasks/<plan>/artifacts/`, never a whole verbose log. | source.md:102 | matched Task 13 (containment 0.7727) |
| INF-062 | The red-run evidence of step 1 follows the same rule (counts plus the five failing ids). | source.md:102 | unmapped by the string rule (best Task 3 at 0.5) |
| INF-063 | Decision 1, Priority leaving the top of Standard and Full: recommended (a) accept. Decision 2, relative order versus adjacency: recommended (a) relative order. | source.md:106 | unmapped by the string rule (best Task 1 at 0.4167) |
| INF-064 | Decision 3, scope approval for the four files outside the issue's allowed list (`tests/cli/test_issue_body_templates.py`, `ISSUE-TIERS.md`, `ask_format.py`, G01) and the create-only status of `## Fix approach` and `## Test plan`: recommended (a) approve all ten files. | source.md:106 | matched Task 13 (containment 0.7778) |
| INF-065 | These need the owner's answer before `/sc:implement` starts; the plan approval request carries them. | source.md:106 | unmapped by the string rule (best Task 7 at 0.5455) |
| INF-066 | \| New create template added without a row \| T-count fails \| | source.md:113 | matched Task 2 (containment 0.8571) |
| INF-067 | mutation tests 1 and 4 prove the checks can fail | source.md:115 | matched Task 2 (containment 0.6) |
| INF-068 | rebase, rerun the new test and the heading, marker, extraction and install tests; reconcile L3 and the Lite heading pin if a `priority:` key appears | source.md:117 | unmapped by the string rule (best Task 13 at 0.5625) |
| INF-069 | both layouts parse; the PR body tells users to run `superclaude update` | source.md:118 | matched Task 13 (containment 0.6) |
| INF-070 | All four are confirmed by the first real run and the step 2 measurement, not by this document. | source.md:126 | unmapped by the string rule (best Task 3 at 0.5) |

Postscript: 2 inferred row(s) dropped by the evidence validator: INF-007, INF-043. Pass 1 parsed 5 requirements (all matched, `coverage_pct` 1.0); Pass 2 inferred 70. `coverage_pct_union` 0.726, `S_dev_density` 0.274. The 20 unmapped rows were each re-read against the plan (see `t1-card.md`); none is a requirement the plan drops.

