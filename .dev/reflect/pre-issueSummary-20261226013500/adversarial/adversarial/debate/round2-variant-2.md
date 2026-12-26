## Rebuttal: Variant 2

### Response to criticisms

1. **Grade contradicts itself: conceded.** The table row says category "Drift" and severity "MEDIUM"; the same cell opens "Blocking (Missing)" and the block says `blocking: true`. This is a real defect of the card. It does not change whether the finding is true. The merge must set the grade from the evidence, not from either label.
2. **Thin coverage: conceded.** One finding, no measured value, and all six of Variant 1's true findings missed. The card says it checked "relevant existing tests" but names no test file, so that claim is unsupported. Missing the audit-test risk is a failure for a qa persona.
3. **Over-graded: partly conceded, grade kept.** Conceded: no acceptance check fails, and none of the eight acceptance items (`source.md:77-84`) names pull request text. Not conceded: plan line 30 puts only "Follow-ups" outside the tasks, and these two statements are not follow-ups. The point about `decisions.md:3` (the same session received the decisions) is speculation about recall; Variant 1's advocate withdrew it in round 2.
4. **Citation of the review brief: conceded.** I read `reviewer-briefs/reviewer-2.md:798-818`. It is the brief's coverage table, labelled `role: spec` in the block, which is wrong. It supports only the side remark that no coverage row exists for `source.md:105`. That remark is about the brief, not the plan. I did not check whether the plan holds its own coverage table.

### Updated assessment of Variant 1

Steelman: Variant 1 remains the better card. Six findings true on disk, measured values, a stated "not checked" list, and honest concessions in round 2 (finding 1 to medium, the missed decisions clauses, the label mismatch). Its advocate re-read plan line 29 and confirmed my round 1 point instead of defending its own blocker. Remaining weakness: its only blocker did not survive, so on its own it would have produced a wrong PASS-side or wrong-reason FAIL.

### New evidence

- **The plan treats pull request text duties as its own to pass on.** `decisions.md:11` says "follow-ups go into the pull request text"; plan line 30 carries it and names the owner ("the session that submits"). `decisions.md:17` and `:18` hold two more pull request duties; plan line 29 carries each decision and drops exactly those clauses. So the plan passed on one of three duties of the same kind.
- **The summary reads as complete.** Plan line 29 opens "Decisions already taken by the coordinator (recorded in `.dev/issues/1418/decisions.md`)" and lists them. Nothing tells a reader to open the file, and `launch-prompt.md:27,31` gives the pull request body as `"..."` plus the issue line only.
- **Test of the round 2 "blocking" position.** Against it: the statements are not a deliverable named by an acceptance item; the rule still exists on disk one hop away (line 29 names the path); the harm is two missing informational sentences; the coordinator who required them may notice their absence in the pull request (speculation). For it: `source.md:105` says the decisions "bind the plan", so the task itself names them; the plan only had to pass the duty on, and even that is absent; a session following the plan and the submit steps to the letter produces a pull request that breaks a binding decision. The earlier Medium precedent (`source.md:101`) differs: lint and tests had a later step (`launch-prompt.md:26`).

### Final answer on F1 (U-007)

**Blocking, on the ground "a rule is lost", not "deliverable missing".** I concede the pull request statement is a duty of the submit step, not a plan deliverable. But the plan is the only carrier between `decisions.md` and that step, it carried the sibling duty, and it dropped these two. If the judges read "lost" as "exists nowhere", medium is the honest fallback; I do not hold that reading because nothing directs anyone to the file.

### Final per-point positions

| Point | Superior or keep/drop and grade | Changed since round 1? | Reason |
|---|---|---|---|
| S-001 | equal | No | Presentation only. |
| S-002 | variant-1 | No | States what was not checked. |
| S-003 | variant-1 | No | Six true findings against one. |
| C-001 | variant-2 | No | Its blocker survives; Variant 1's was conceded. |
| C-002 | variant-1 | No | Variant 2's labels flip the grade. |
| C-003 | variant-1 | No | Measured values; Variant 2's test claim unsupported. |
| X-001 | variant-2 | Yes (was equal) | Variant 1's blocker fell; the missed item is the blocker. |
| A-001 | variant-2 | No | Line 29 omits the clauses; reading it does not deliver them. |
| U-001 | keep, medium | No | Conditional; fails loudly in Task 7. |
| U-002 | keep, medium | No | False warning; run continues. |
| U-003 | keep, minor | No | Wording only. |
| U-004 | keep, minor | No | Wrong line range on a true statement. |
| U-005 | keep, minor | No | Placement not stated. |
| U-006 | keep, minor | No | File outside the issue's list. |
| U-007 | keep, blocking | No (ground narrowed to "rule lost") | Binding clauses dropped by the only carrier; medium is the fallback. |
| U-008 | keep as context | No | Confirmations, not findings. |
| U-009 | drop | No | About the brief; folded into U-007. |
