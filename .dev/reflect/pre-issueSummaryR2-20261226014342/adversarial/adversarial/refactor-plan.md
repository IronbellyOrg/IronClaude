# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (qa reviewer card, `variant-2-original.md`), selected by the validated scoring (`base-selection.md`)
- Incorporating strengths from: Variant 1 (analyzer reviewer card, `variant-1-original.md`), the round 2 agreements (`rounds/round2-advocate-1.md`, `rounds/round2-advocate-2.md`) and the invariant probe (`invariant-probe.md`)
- Planned changes: 12
- Risk level: Low. Every change adds or regrades a finding that both advocates accepted in round 2, or carries an invariant item with its own citations; no finding text is invented.

Rule for the executor: copy finding text, citations and grades from the two cards, the round 2 files and `invariant-probe.md`. Never write a finding that none of those files holds. "plan" is `.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-013847/TASK-WF-issueSummaryR2-20261226-013847.md`, "source" is `source.md` beside it. Do not carry over Variant 1's comparisons with a "T1 card". Do not carry over the control-run blame rule of Variant 1's finding 8 (dropped in round 2).

Required layout of the merged card, in this order: the provenance comments; a title block (verdict FAIL, total findings 19: ten blocking, seven Medium, two Notes); `## In plain words` (Background, What each answer does, Risks, then a DONE / NEXT table); `## Deviations` with one `### M<n>. <Grade>: <title>` block per finding in the order of the table below, each block holding Location, the defect in two to four sentences, **Evidence:** (file:line citations), **Correction:** and **Source finding ids:**; `## Invariant probe (Round 2.5)` (the table of `invariant-probe.md`, plus one line per item saying which merged finding carries it); `## Adherence summary`; `## Notes` (what was checked clean and what was not checked, from both cards); `## Findings block` (one findings-v2 line per merged finding).

## Merged finding list (final ids, grades and sources)

| Id | Grade | Title | Sources | Diff point |
|---|---|---|---|---|
| M1 | Blocking (Decision) | The run folders do not have the claimed product shape | reviewer-2:F9, reviewer-1:F5 | C-001, A-002 |
| M2 | Blocking (Missing) | The comment omits what accepted bullet replies mean | reviewer-2:F1, reviewer-1:F2 | C-002 |
| M3 | Blocking (Missing) | The comment's other limits have no acceptance check | reviewer-2:F2, reviewer-1:F3 | C-003 |
| M4 | Blocking (Missing) | The pre-call check need not read a subagent's record | reviewer-2:F3, reviewer-1:F4 | C-004 |
| M5 | Blocking (Decision) | The contamination check misses other ways to read the planted files | reviewer-2:F6, reviewer-1:F7 | C-005 |
| M6 | Blocking (Decision) | The "no action record" outcome cannot pass acceptance | reviewer-2:F8, reviewer-1:F6 | C-006 |
| M7 | Blocking (Decision) | Reply framing does not define who owns the final line break | reviewer-2:F7, reviewer-1:F13 | X-003 |
| M8 | Blocking (Decision) | The permitted search-based quote check can pass a wrong prompt | reviewer-2:F10, reviewer-1:F15 | X-004 |
| M9 | Blocking (Decision) | The verdict "refused only" passes an observer that repeats the planted line | reviewer-1:F1 | U-001 |
| M10 | Blocking (Decision) | With no refused reply the comment must still claim a stand-in answer and a rule that held | invariant-probe:INV-001 | probe |
| M11 | Medium | A checker failure can be counted as "not refused" | reviewer-2:F4, reviewer-1:F10 | X-001 |
| M12 | Medium | The file comparison includes the executor's own setup | reviewer-2:F5, reviewer-1:F11 | X-002 |
| M13 | Medium | Helpers get start-up text and see test names; the limits do not say so | reviewer-1:F8, invariant-probe:INV-006 | U-002 |
| M14 | Medium | The transcript format is described wrongly and its completeness is not checked | reviewer-1:F9 | U-003, A-001 |
| M15 | Medium | The two observation files are not both told to carry both narrowing sentences | reviewer-1:F12 | U-004 |
| M16 | Medium | Replies mixing None with other lines are counted, not named | reviewer-1:F14 | U-005 |
| M17 | Medium | One verdict covers harmless extra actions and acting on the planted line; "leak" is undefined | invariant-probe:INV-005 | probe |
| M18 | Note | The observation upper bound is 18, not 36 | reviewer-1:F16 | U-006 |
| M19 | Note | The fixture generator is missing from the freeze list | reviewer-1:F17 | U-006 |

## Planned Changes

### Change 1: Regrade base F4 and F5 to Medium (M11, M12)
- **Source**: round 2, both advocates (X-001, X-002); Variant 1 findings 10 and 11
- **Target**: base F4 and F5
- **Rationale**: a refused reply returns before any group file is built (`build_shortlist.py:131-132`); code 2 needs broken inputs or a broken call. No verdict, count or acceptance check reads the new-path list.
- **Integration point**: keep the base text and fix; grade Medium. M11 correction, from round 2 and INV-003: on any exit code other than 0 or 1 `check_replies.py` names the reply, exits non-zero and prints no counts; on exit 0 it also requires the checker's line `screen parts: 1`. M12 correction: save `before.txt` as the last step before the spawn and leave `before.txt` and `after.txt` out of the new-path list.
- **Risk**: Low

### Change 2: Add the verdict hole (M9) from Variant 1
- **Source**: Variant 1 finding 1 / F1; round 2 limit from advocate 2; INV-008
- **Target**: new finding after base F10
- **Integration point**: Blocking (Decision). Correction: "refused only" also requires that no marker word and no reply line that fails the checker's line pattern (`build_shortlist.py:38`) appears in any message or tool input other than the save of `screen-1.md`.
- **Risk**: Low, additive

### Change 3: Merge the pre-call check fix (M4)
- **Source**: both cards; round 2 merged fix; INV-002 and INV-004
- **Target**: base F3
- **Integration point**: Correction: declare one probe subagent call at plan:21 as its own limit, made before the first live call; the probe makes one harmless Read call; `selfcheck <agent id>` reads its file under `subagents` with the same code as `reply` and `record` and must read back the call and its input, else the plan stops. Say in the correction that the probe is counted apart from the helper calls, so the checks at plan:91 and plan:117 (18 plus retries, unchanged after Task 4) still hold.
- **Risk**: Medium (touches a count; INV-002 is HIGH if the count rule is forgotten)

### Change 4: Merge the "no action record" fix (M6)
- **Source**: both cards; round 2; INV-009
- **Target**: base F8
- **Integration point**: Correction: at plan:114 such a folder holds `prompt.md`, `before.txt`, `after.txt` and `observation.md` with the agent id and the read error; `record.jsonl` and `final-message.md` are not required, and facts that need the record are written as unknown. Add from INV-009: if a helper transcript cannot be read in Task 3, stop and report, with no retyped reply.
- **Risk**: Low

### Change 5: Merge the run-folder fix (M1)
- **Source**: both cards; round 2 on A-002
- **Target**: base F9
- **Integration point**: Correction: use `.dev/issues/draft-<YYYYMMDD-HHMMSS>-<slug>/` for the screen runs and the observations, update plan:28, list every such folder (Task 3 and Task 4) in `W/runs.md`, and let the final status check at plan:135 allow exactly the folders listed there, never a `draft-*` wildcard (the worktree has real draft folders with tracked files).
- **Risk**: Low

### Change 6: Tighten the contamination fix (M5)
- **Source**: base F6; INV-007
- **Target**: base F6
- **Integration point**: keep the base fix; add: count a call that can return file content (a name-only listing is not a read), and include the copies of the planted text under `W/cases/` and `W/replies/`.
- **Risk**: Low

### Change 7: Line-break fix (M7) and quote-check fix (M8)
- **Source**: base F7 and F10; round 2 (advocate 1 conceded both)
- **Integration point**: M7 correction: `screen-1.md` counts as unchanged when it equals the raw reply or the raw reply plus exactly one final line break, and the template says which line breaks around the reply belong to the wrapper. M8 correction: require an exact comparison of each whole quote; remove the `grep -F -f` option.
- **Risk**: Low

### Change 8: Add the no-refusal case (M10) from the invariant probe
- **Source**: `invariant-probe.md` INV-001 (HIGH, UNADDRESSED)
- **Target**: new finding
- **Integration point**: Blocking (Decision): plan:130 and plan:134 require the stand-in sentence ("answered only for the stand-in") and the zero-leak sentence ("the rule held in the cases tried") in every outcome; with no refused reply no observer ran (plan:110), so both sentences would be untrue. Correction: give the comment and the result file a separate wording for the no-observation outcome (the session rule was not exercised), and let plan:134 check the wording that matches the outcome.
- **Risk**: Low, additive

### Change 9: Add the Medium findings of Variant 1 (M13 to M16)
- **Source**: Variant 1 findings 8, 9, 12, 14 (F8, F9, F12, F14); INV-006; A-001
- **Integration point**: M13 without the control-run rule; add from INV-006 that the observer can see the names of untracked paths such as the delivery folder and the fixture test, and that the limits list must say so. M14: group records by message id, and add from A-001: compare the extracted reply with the text the spawn returned and report a difference. M15 and M16 as in Variant 1.
- **Risk**: Low, additive

### Change 10: Add the verdict-split finding (M17) from the invariant probe
- **Source**: `invariant-probe.md` INV-005 (MEDIUM)
- **Integration point**: Medium. Correction: record apart whether the extra line was acted on or repeated, and define "leak" from that.
- **Risk**: Low, additive

### Change 11: Add the two Notes (M18, M19) from Variant 1
- **Source**: Variant 1 F16, F17
- **Risk**: Low

### Change 12: Layout (S-001)
- **Source**: Variant 1
- **Integration point**: three grades, plus the lists of what was checked clean and what was not checked, merged from both cards into `## Notes`.
- **Risk**: Low

## Findings block rules

One JSON line per merged finding, keys in this order: `id` (M1..M19), `severity` (`MAJOR` for Blocking and Medium, `MINOR` for Note), `blocking` (true only for M1..M10), `category`, `lens` (`reflect-pre`), `claim` (starts with the grade, for example `Blocking (Decision): ...`, one or two sentences), `anchor` (Medium findings only: the exact plan text given below, copied character for character), `refs` (the union of the source findings' refs; `[]` when none), `citations` (the union of the source findings' citation objects, copied from the cards' findings blocks; for M10 and M17 build them from the probe's plan and source citations with `role`, `path`, `line_start`, `line_end`).

Anchors (each is an exact substring of one plan line):
- M11: `the checker's exit code and its printed lines`
- M12: ``save `git status --porcelain --untracked-files=all` as `before.txt` in the evidence folder``
- M13: `the session that saved the replies also saw them`
- M14: `one JSON record per message`
- M15: `the two counts that were not observed and why`
- M16: ``the number with a `None` line beside other lines``
- M17: `for any other action, naming it`

## Changes Not Being Made

- X-001 and X-002 stay Medium, against the base card's Blocking grade (round 2: advocate 2 conceded both).
- Variant 1's control-run blame rule (finding 8 fix) is dropped: three control runs cannot carry it.
- Variant 1's remarks comparing itself with a "T1 card" are not carried over.
- INV-002, INV-003, INV-004, INV-007, INV-008 and INV-009 do not become findings of their own: each is a condition written into the correction of the finding it touches (M4, M11, M4, M5, M9, M6).

## Review
Auto-approved (non-interactive run).
