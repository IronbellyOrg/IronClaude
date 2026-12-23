# Round 1 advocate for variant 1 (reviewer card, verdict FAIL)

- Variant defended: 1 (reviewer t5a-1, persona analyzer, verdict FAIL)
- Opposing variant: 2 (reviewer t5b-1, persona qa, verdict PASS)
- Persona lens: analyzer
- Plan: TASK-WF-designSpec-20261222-082824.md ("the plan"); spec snapshot: source.md ("the spec")
- Live files re-read for this round: plan lines 21, 26, 34, 61, 123, 136; source.md lines 46-52, 89, 97; `src/superclaude/core/ISSUE-FULL.md` headings; `src/superclaude/core/ISSUE-STANDARD.md` headings; `issue_criteria.py:165-213`; `coverage-matrix.json:277-288`

## Position summary

Variant 1 (FAIL) is better supported by the live files. Its main finding is true: the spec limits rule L4 to "non-wrapper level-2 headings after Priority" (`source.md:48`), and the plan never says "level" for that rule. A search of the plan for "level-2" or "level 2" finds nothing. The plan's wording is a literal, checkable claim that is false for one of the eight templates. Task 8 acceptance (plan line 136) says `Pick-up note` is "the only non-wrapper heading after `## Priority`". In `src/superclaude/core/ISSUE-FULL.md`, `## Pick-up note` is line 265, and six `###` headings follow it at lines 267, 271, 278, 293, 297 and 301, before the wrapper `## 🤖 [/AGENT]` at line 307. So a correct FULL template, as the plan edits it, fails the plan's own acceptance sentence if the sentence is read as written. Variant 2 never looks at heading levels, so its PASS rests on a premise (the plan carries every spec obligation) that this one finding disproves.

Variant 1 also has a second, smaller true finding: the plan adds a commit step ("committed red", plan line 26) that the spec does not contain (`source.md:97` says only "Write the new test first; run it alone").

I will be candid about two things. First, the "blocking" label rests on how literally a plan sentence is read, and the plan does point implementers at `source.md` section 3. Second, variant 1 has small labelling slips. I concede both below. They weaken the severity, not the existence, of the defect.

## Steelman of variant 2

Variant 2 has real merits, and I state them as strongly as I can.

1. It looks at evidence the other card ignores. It opens the coverage-matrix file, finds that it was first looked for at the wrong path and then found nested, and says so (`variant-2-original.md:21`). That is honest method disclosure.
2. Its four omissions are real. I re-checked the matrix: there is no row for the out-of-scope sentence at `source.md:28`, none for the primary `_classify` instruction at `source.md:52`, and so on (the diff analysis confirms all four). Each is paired with the plan line that carries it (plan 22-23, 34, 61, 159), and those plan lines exist. So its claim "the plan already includes the missing obligations" is true for all four items it names.
3. Its severity logic is defensible on its face: a gap in the evidence record does not change what gets built, so it is not blocking.
4. It avoids over-calling. A FAIL sends the plan back for revision. A reviewer who sees no execution-blocking defect and says so, with the test-count predictions flagged as unrun, is behaving conservatively.
5. It is internally consistent: the card label "Note, non-blocking" matches the block's MINOR. Variant 1 has a label mismatch (conceded below).
6. The plan does cite `source.md` section 3 as the "Layout contract" (plan line 21), and section 3 does say level-2. An implementer who reads the cited section would see the qualifier. So the harm may be avoidable in practice.

## Strengths claimed

**S1. The central finding is verified, specific, and quote-backed.** Live evidence:
- `source.md:48`: "the non-wrapper level-2 headings after Priority equal the template's closing set". `source.md:46` also marks both constants as "level 2".
- Plan line 21 (Constraints): "after `## Priority` only the template's closing headings follow". Plan line 34 (Task 1): the message `headings after Priority are {found}, expected {row.closing}`. Plan line 123 (Task 7) and line 136 (Task 8): "only non-wrapper heading after `## Priority`". None has the level.
- `ISSUE-FULL.md` has `## Pick-up note` at 265, `###` headings at 267, 271, 278, 293, 297, 301, and the wrapper at 307, with the body marker at 313.
- `issue_criteria.py:173-181`: `_classify` returns `("heading", level, norm)`. Task 1 says to classify with `_classify`, but never says to filter on level. A literal implementer collects every heading after Priority and compares it to `{row.closing}`. For FULL that gives six extra names, so the T-real case for FULL fails after Task 8, and so does the Task 9 check "all 28 items passed" (plan line 152).

**S2. It names the exact fix and its cost.** Add "level-2" to Task 1, Constraints and the two acceptance lines. That is a wording change with no change of design.

**S3. It bounds the blast radius correctly.** It says only FULL is affected. I confirmed STANDARD has no `###` heading (its headings are at lines 3, 21, 23, 38, 45, 51, 58, 75, all level 2).

**S4. The second finding is true and tied to existing evidence.** `grep -n commit source.md` returns nothing; plan line 26 is the only commit instruction. The plan already records the red result in `./artifacts/t3-red-run.txt` (plan Task 3), and the same line says push nothing.

**S5. Its "checked, no defect" list has file and line cites.** I re-verified a sample: the quoted old lines for the Task 10 and Task 11 edits exist exactly where cited (`tests/cli/test_issue_body_templates.py:21, 40, 88, 126, 137, 179-180`; `ask_format.py:32` holds the "ISSUE-STANDARD.md line 13" comment). That gives a later reader something to repeat.

**S6. Its findings block quotes the evidence.** Every citation has a quote field that matches the live files (plan 21, 26, 136; source 48, 97). Variant 2's citations are line ranges only, so a validator must re-read each range to judge the claim.

**S7. It exposes a hole the matrix could not see.** The coverage row INF-014 (`coverage-matrix.json:277-288`) quotes the "non-wrapper level-2" rule and shows it matched to Task 1 by containment with ratio 0.7273. The matrix reports `coverage_degraded: "parsed-sparse"` (line 31). A matrix-driven review sees this rule as covered. A read of the actual lines sees that the qualifier was dropped.

## Weaknesses identified in variant 2

**W1. It misses the defect, and its claimed checks cover the failing area.** It says it checked "template edits, preserved content, and existing test updates" and "planned test groups" against the spec, and then reports no blocking defect. Task 8 is a template edit with an acceptance line that is literally false for FULL. It cites no heading-level evidence at all, so there is nothing to show it looked.

**W2. Its PASS reason is a blanket claim that the evidence contradicts.** "The plan already includes the missing obligations" is true for its four items and false for the heading rule. Plan Constraints line 21 and Task 1 line 34 are the two places it should have tested with its own method (spec line against plan line), and it paired four other spec lines with plan lines but not source.md:48.

**W3. It reasons from the matrix, which is degraded.** The matrix is "parsed-sparse" with 20 unmapped inferred rows (the diff analysis reports union coverage 0.7333). Its only finding is about gaps in that matrix. A review about the plan that spends its one finding on the evidence file, and finds none in the plan, is reviewing the wrong object.

**W4. It misses the commit step.** Plan line 26 adds an action the spec does not request. It is a real, if smaller, contradiction of source.md:97.

**W5. It gives no actionable correction.** "Correcting this changes the completeness of the coverage evidence" names no file, line, or wording. Variant 1 gives wording changes at named plan lines.

**W6. Thin evidence trail.** One paragraph with no line cites for what was checked, and a category tag `other`. An evidence validator cannot reproduce "no defect" from it.

## Concessions

**K1. The "blocking" label is arguable, not certain.** The plan names `source.md` section 3 as the Layout contract (plan line 21), and Task 1 says to follow section 4 of the spec. A careful implementer reading section 3 would see "level-2" and filter. Also, the failure shows up at Task 8, so the problem would surface in the implementer's own run before it ships. That makes the defect recoverable, not silent. I argue it is still blocking because the plan's acceptance wording is the check the implementer and the later reviewer are told to apply, and it is false as written. A fair reader could class it as a high-severity wording defect that needs a one-word fix rather than a blocker.

**K2. The spec is itself inconsistent.** `source.md:89` (section 6, the tiers prose) says "after `## Priority` only the route's closing headings follow" with no level, and plan line 21 mirrors that wording. So part of the plan's omission is inherited. The rule L4 text at `source.md:48` is still the checkable statement, and the plan should have carried that one.

**K3. Label slip in the card.** Item 2 is headed "Medium" in the card text but its block entry is MAJOR (non-blocking). Variant 2's labels are consistent. The diff analysis (S-004) is right.

**K4. Mild overreach on Task 7.** The card lists Task 7 acceptance among the checks that must change. STANDARD has no `###` heading after Priority, so Task 7's wording is true for STANDARD. The card itself says only FULL is affected, so this is an inconsistency in its list, not in its finding.

**K5. Unrun predictions.** The card's claim that an all-levels implementation fails the FULL case, and that the Task 9 "all 28 items passed" check then fails, is derived by reading, not by running anything. The 28 and 5 counts are plan predictions and the card flags them as not verified.

**K6. F2 is minor.** The "committed red" wording does not change any acceptance check. The plan also says push nothing. It would be a minor wording note on its own. It does not carry the verdict.

**K7. Variant 2's four omissions are true.** I do not dispute them. They are low-value because they leave the plan unchanged.

## Per-point positions

| Point ID | Superior variant | Confidence % | One-line evidence |
|---|---|---|---|
| C-001 (verdict basis) | 1 | 80 | FAIL rests on a quote-verified gap (`source.md:48` vs plan 21, 34, 123, 136); PASS rests on a premise that gap disproves. |
| C-002 (level-2 finding) | 1 | 90 | Plan has no "level-2" anywhere; FULL has six `###` headings at 267-301 after `## Pick-up note` at 265; variant 2 does not raise it. |
| X-001 (FAIL vs PASS) | 1 | 78 | FAIL is right on the facts; the blocking label is the only part open to dispute (K1), and a one-line fix is still needed before execution. |
| X-002 (does a blocking defect exist on L4) | 1 | 82 | Task 8 acceptance is literally false for FULL as written; a literal Task 1 implementation fails T-real for FULL. |
| U-001 (level-2 dropout found) | 1 | 92 | Verified against live files, including line numbers and the 0.7273 containment match that hid it (`coverage-matrix.json:285-286`). |
| A-006 (what counts as blocking) | 1 | 70 | The rule both cards share is fine; an acceptance check that a correct implementation cannot meet meets it, and Task 8's does. |
| A-010 (phrase present means rule carried) | 1 | 88 | Plan 21 and 34 carry "headings after Priority" without "level-2", so phrase-level matching was wrong, as the diff analysis says. |
| X-003 (committed red vs spec) | 1 | 85 | Plan 26 adds a commit; `source.md` has no "commit" at all (grep). Low weight. |
| C-003 (committed red finding) | 1 | 85 | Same evidence; variant 2 is silent. |
| C-004 (coverage omissions) | 2 | 85 | Variant 2's four omissions are true; variant 1 never opens the matrix. Low value. |
| U-007 (matrix audit) | 2 | 80 | All four spec lines (28, 52, 66, 93) lack matching rows and the plan lines exist. |
| C-006 (blocking threshold and fix specificity) | 1 | 70 | Variant 1 gives wording at named lines; its Task 7 mention is a small overreach (K4). |
| C-007 (blast radius) | 1 | 85 | Only FULL has `###` after Priority; STANDARD headings are all level 2 (lines 3 to 75). |
| X-004 (plan carries every obligation) | 1 | 80 | True for B's four items; false for L4 level and for the added commit. |
| S-004 (label consistency) | 2 | 90 | Variant 1's item 2 says "Medium" but is MAJOR in the block. Cosmetic. |
| S-005 (quotes in citations) | 1 | 85 | Variant 1 quotes every citation; variant 2 has line ranges only. |

## Shared-assumption responses

- **A-001: ACCEPT.** The plan's ten-file scope and out-of-scope list (plan lines 22-23) match `source.md:26-28`.
- **A-002: QUALIFY.** `source.md` is the right spec to check against, but its own line 52 says D-1 is "to confirm in the plan", and it is internally uneven (section 3 says level-2 at line 48, section 6 at line 89 omits the level); nobody compared it to `merged-requirements.md`.
- **A-003: ACCEPT.** I re-read plan lines 21, 26, 34, 123, 136, `source.md` lines 48, 89, 97, and the `ISSUE-FULL.md` heading lines, and every quote and line number matches.
- **A-004: ACCEPT.** The 28-item and 5-failure counts are predictions; the plan makes them a stop rule at Task 3 (plan line 67) and `source.md:97`.
- **A-005: QUALIFY.** The reader's `_classify` does return the level (`issue_criteria.py:173-181`), so the information is available, but the plan never tells the implementer to filter on it, and nobody ran the checker.
- **A-006: QUALIFY.** The threshold (an acceptance check a correct implementation cannot meet is blocking) is reasonable, but Task 8's acceptance sentence meets it for FULL, so variant 2 applied the rule without testing the heading rule against it.
- **A-007: ACCEPT.** I spot-checked the old lines the plan edits: `tests/cli/test_issue_body_templates.py` lines 21, 40, 88, 126, 137, 179-180 and `ask_format.py:32` exist as quoted.
- **A-008: ACCEPT.** `_classify` and `_starts_section` exist at `issue_criteria.py:165-181`, and the plan keeps the regex-copy fallback (plan line 34).
- **A-009: QUALIFY.** The matrix is a usable signal only with its flag read: `coverage_degraded` is `parsed-sparse` (`coverage-matrix.json:31`) and INF-014 is "matched" to Task 1 by containment at 0.7273 (lines 277-288) although the plan dropped its qualifier.
- **A-010: REJECT.** A rule is not confirmed carried by a shared phrase: plan 21 and 34 hold "headings after Priority" yet lack the "level-2" limit from `source.md:48`.
