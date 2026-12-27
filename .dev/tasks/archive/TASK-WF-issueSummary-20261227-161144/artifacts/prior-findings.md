# Pre-execution review of TASK-WF-issueSummary-20261227-160354 (issue 1778, part 1 of 3)

## In plain words

Background: two independent reviewers checked the plan against the code before any code is written.
What each answer does: No answer needed.
Risks: the plan as written could fail to recognize the skill's own ClickUp tasks, or adopt someone else's.

Verdict: FAIL (3 blocking, 4 medium, 2 note). Mode pre, tier 2, 2 reviewers (haiku analyzer, opus qa), one debate round, scored 0.59 and 0.75.

## Findings

Paths: S = src/superclaude/skills/sc-iteration-clickup-protocol, P = the plan file.

| Id | Grade | Task | Finding and fix | Evidence |
|---|---|---|---|---|
| F1 | Blocking (Missing) | 2 | derive never sees a task description: the read step stores rows without the text. Fix: run the ownership test inside the read step, store only its result, and make derive ask for read again when a saved file lacks it. | S/scripts/iterclick.py:233-264, 440-447 |
| F2 | Blocking (Decision) | 2, 3 | Recovery of an uncertain create adopts by name and parent with no text check. Fix: apply the full-text comparison to every same-name, same-parent task during recovery; if none passes, stop with E-CLK-UNCERTAIN; correct refs/apply.md. | S/scripts/iterclick.py:980-984, 1007-1019 |
| F3 | Blocking (Decision) | 2 | Template lines without written text still hold story counts and issue titles, so the skill would stop recognizing its own tasks after the plan changes and could offer to close current work. Fix: match only template lines with no marker, whitespace normalised; test a feature after an issue is added. | S/templates/item-parent.md:1-7, S/templates/item-subtask.md:10, S/scripts/lib/rollover.py:127-135 |
| F4 | Medium | 3 | A repaired cut line counted as a finding makes a finished apply partial. Fix: print it as a notice that does not count against complete. | S/scripts/iterclick.py:1177-1197 |
| F5 | Medium | 3 | A last line that lost only its newline parses and is kept, and the next append is glued to it. Fix: add the newline before appending; test it. | S/scripts/iterclick.py:776-787 |
| F6 | Medium | 1, 4 | Task 1 allows skipping the end-to-end proof; Task 4 does not name the SKILL.md sentence that every stop prints a code. Fix: require a flow test with a current-shape story list reaching preview; name the SKILL.md stop-code sentence and error table. | S/SKILL.md:61, tests/skills/iteration_clickup/test_flow.py:17-25 |
| F7 | Medium | 6, 7 | C-0861 is listed under "fixed" while noted as open. Fix: one wording in both tasks, "limit documented; stronger tie not built", left open and reported before merge. | P lines 102, 110 |
| F8 | Note | 1 | Both skills have a package named lib; build the story list in a subprocess. | tests/skills/iteration_clickup/loader.py:39-53 |
| F9 | Note | 6 | brief.py is outside the allowed files with no reason recorded. | source.md:94-161 |

## Coverage

All five issue criteria and all eight part 1 findings have a task. The other 16 findings are assigned to parts 2 and 3 by the coordinator's order. Pass-2 inferred requirement extraction was not run separately.

## Grounding Gaps

- Whether real ClickUp returns the template lines unchanged is unverified; the fake ClickUp does.

## Departures from the review protocol

- Panel engine could not resolve (no model left after excluding the writer's class); the legacy rotation ran.
- The first-pass single-reviewer card and its score were not produced; the plan spans three domains, so tier 2 applied regardless.
- Debate ran at quick depth (one round, no invariant probe); no base-selection scoring, as the cards hold additive findings.
