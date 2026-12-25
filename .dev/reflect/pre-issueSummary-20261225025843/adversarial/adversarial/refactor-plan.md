# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (`variant-2-original`, haiku:qa)
- Incorporating strengths from: Variant 1 (`variant-1-original`, sonnet:analyzer)
- Output: ONE merged review card. It keeps the base's layout: header lines, `## Assessment`, then `## Findings block` holding one `findings-v2` block. One new section, `## Open design inputs for the rewritten plan`, goes between them.
- Planned changes: 13
- Risk level: Medium (overall)

"Direction" below means `.dev/issues/1368/coordinator-direction-20261225.md`, the coordinator's message. It is not the owner's answer.

### Final finding list (every finding of both cards, exactly once)

Base ids F1 to F8 keep their numbers. Findings found only in Variant 1 become F9 to F15. In the findings block, "blocking" is severity MAJOR with `blocking` true, "medium" is MAJOR with `blocking` false, and "note" is MINOR with `blocking` false.

| Merged id | From | Final grade | Subject |
|---|---|---|---|
| F1 | V2 F1 + V1 F7 | blocking | Coverage of existing and new workspaces is claimed, but nothing calls the command |
| F2 | V2 F2 + V1 F1 | blocking | The plan halts where the direction says to build and test now |
| F3 | V2 F3 + V1 F6 | medium | The forbidden-verb check names no search pattern |
| F4 | V2 F4 + V1 F5 | blocking | A fast-forward that git refuses has no defined report |
| F5 | V2 F5 + V1 F12 | medium | The guide test filter selects no test |
| F6 | V2 F6 | medium (was blocking) | The two-file test limit conflicts with the five-file check |
| F7 | V2 F7 | note | The "own installed copy first" condition is missing from coverage |
| F8 | V2 F8 | blocking | The status call can write Git's index |
| F9 | V1 F2 | blocking | A fast-forward overwrites ignored local files by default |
| F10 | V1 F3 | blocking, rests on a recommendation | Updating only when nothing is modified blocks the real checkout |
| F11 | V1 F4 | blocking, rests on a recommendation | No locks held and no start check around an update |
| F12 | V1 F8 | medium, rests on a recommendation | No one-day wait before a merge commit |
| F13 | V1 F9 | medium | The refusal option has no name, trusts the caller, has no test |
| F14 | V1 F10 | note | The plan does not say why it leaves the brainstorm route |
| F15 | V1 F11 | note | Four acceptance criteria name no check |

Totals: 15 findings: 7 blocking (F1, F2, F4, F8, F9, F10, F11), 5 medium (F3, F5, F6, F12, F13), 3 notes (F7, F14, F15). Source check: Variant 1 has 12 findings and Variant 2 has 8; five pairs merge, so 12 + 8 - 5 = 15.

## Planned Changes

### Change 1: Header, verdict sentence and definition of "Direction"
- **Source**: Variant 1, Assessment opening (definition of "Direction"); final finding list above
- **Target**: Base, header lines and first two paragraphs of Assessment (replace)
- **Rationale**: The base's "Five blocking findings" no longer matches the merged list. Variant 1's definition is needed by F2 and F10 to F12.
- **Integration point**: Mark the header as a merged card built from both reviewers, and do not carry either card's `model` lines as the author of the merged card. Keep "Verdict: FAIL." and state 7 blocking, 5 medium, 3 notes. Define "Direction" as the coordinator's message, not the owner's answer.
- **Risk**: Low: wording and counts only

### Change 2: Merge the two coverage findings into F1
- **Source**: Variant 1, F7
- **Target**: Base, Assessment F1 and its block row (append)
- **Rationale**: C-002 and X-002, Variant 2 at 95%; the Variant 1 advocate conceded blocking in Round 2.
- **Integration point**: Keep the base text and the blocking grade. Add that the new-workspace requirement also has no test and no handoff telling the Coder repository that its script must call the command on creation. Add a citation to plan line 58.
- **Risk**: Low: additive

### Change 3: Merge the two "build now" findings into F2 and add the A-001 qualification
- **Source**: Variant 1, F1; debate point A-001
- **Target**: Base, Assessment F2 and its block row (append)
- **Rationale**: C-001 agreed at 96%; A-001 agreed as QUALIFY at 90%.
- **Integration point**: Keep the base text and its quotation of direction line 5. Add that holding the merge-commit work (Task 6) agrees with the direction. Add refs REQ-1368001 and REQ-1368002. Then add this qualification: "Building and testing the command now is authorised and leaves the real checkout alone only while tests use temporary repositories, the command stays switched off, and the default target, activation and merge commits stay behind the owner's answers. The plan names nothing that enforces 'switched off': once the code is in the checkout, anyone can run it (INV-009). Parts of the design still depend on the two answers: the default target and merging on the first, the refusal option and safeguards on the second."
- **Risk**: Medium: the qualification must not weaken the finding that building now is directed

### Change 4: Rewrite the remedy of F3
- **Source**: Variant 1, F6; debate Round 2 (both advocates)
- **Target**: Base, Assessment F3 and its block row (replace the remedy sentence)
- **Rationale**: C-003 and X-001, Variant 2 at 92%. Both advocates end at medium, and the Variant 2 advocate narrowed the remedy.
- **Integration point**: Keep the medium grade and the point that a plain search for `checkout` matches the required state `not-a-checkout`. Replace "Specify a check of executed Git arguments rather than arbitrary source words" with: "Name the search pattern, for example the quoted argument `"checkout"`, so that the state name does not match." Block claim: "Medium: The forbidden-verb check names no search pattern. A plain search for checkout would match the required state not-a-checkout. Name the pattern, for example the quoted git argument; an unavoidable failure is not established." Do not carry the word "unpassable" or the category `unpassable-check`.
- **Risk**: Medium: replaces base text, so the prose and the block row must change together

### Change 5: Merge the two refused-update findings into F4
- **Source**: Variant 1, F5
- **Target**: Base, Assessment F4 and its block row (append)
- **Rationale**: C-004 agreed at 94%, blocking in both cards.
- **Integration point**: Keep the base text. Add Variant 1's consequence: as planned, the command can exit 3 with no report. Add a pointer to INV-001 and INV-008 for the missing result states.
- **Risk**: Low: additive

### Change 6: Merge the two empty-filter findings into F5
- **Source**: Variant 1, F12
- **Target**: Base, Assessment F5 and its block row (keep the base; note the second reviewer)
- **Rationale**: C-005 at 91% and X-003 at 90%: both advocates end at medium.
- **Integration point**: Keep the base text and grade. Drop Variant 1's "note" grade.
- **Risk**: Low: no new content

### Change 7: Lower F6 to medium
- **Source**: Debate Round 2 (both advocates)
- **Target**: Base, Assessment F6 and its block row (replace the grade and one sentence)
- **Rationale**: C-006 at 80%. Plan line 27 says "affected test files", and the five files at line 82 can reasonably count as affected.
- **Integration point**: Change the grade to medium and set `blocking` to false. Remove "but its grade is blocking". Replace "The executor cannot run the named acceptance check while obeying the restriction" with: "Line 27 names two files and line 82 requires five, so the executor has to guess which line wins; state that the limit covers the affected tests, including the five files of line 82." Block claim: "Medium: Line 27 names two test files as the only ones to run while building, but Task 3's acceptance command runs five. State that the limit includes the five files."
- **Risk**: Medium: changes a grade, and the verdict totals must follow

### Change 8: Add F9, ignored files overwritten by a fast-forward
- **Source**: Variant 1, F2 and its block row
- **Target**: Base, after F8 (insert)
- **Rationale**: Unique contribution U-001, High value; the Variant 2 advocate conceded the omission in Round 2.
- **Integration point**: Copy the finding and row with id F9, blocking, category `data-loss`. Keep "From knowledge of git, not run". State the reach precisely: it affects an ignored file only when the incoming commits track a file at the same path. Correct the remark on plan line 127: the gap is real there too, but `--no-overwrite-ignore` may only work for fast-forwards, so a merge commit needs its own guard.
- **Risk**: Medium: a safety finding whose git behaviour was not reproduced

### Change 9: Add F10, the modified-files rule
- **Source**: Variant 1, F3 and its block row
- **Target**: Base, after F9 (insert)
- **Rationale**: Unique contribution U-002, High value; not disputed.
- **Integration point**: Copy with id F10, blocking. Add this marker to the prose and a short form to the claim: "Rests on direction line 7, which line 5 calls a recommendation only; it applies if the owner accepts it." Point to INV-003, INV-004 and INV-006, which limit how the rule may be changed.
- **Risk**: Medium: a careless fix opens the stash case of INV-003

### Change 10: Add F11, locks and start check
- **Source**: Variant 1, F4 and its block row
- **Target**: Base, after F10 (insert)
- **Rationale**: Unique contribution U-003, High value; not disputed.
- **Integration point**: Copy with id F11, blocking, category `safety`, with the same marker as F10. Point to INV-001, INV-002, INV-005 and INV-007. Do not state that holding the two locks is enough, because INV-002 finds that it is not for the ledger job.
- **Risk**: Medium: the finding's own remedy is incomplete according to the probe

### Change 11: Add F12 to F15 and the check lists
- **Source**: Variant 1, F8, F9, F10, F11, and the "Checked and correct" paragraph
- **Target**: Base, after F11 (insert), and the closing paragraph (append)
- **Rationale**: Unique contributions U-004 (Medium) and U-005 (Low); not disputed.
- **Integration point**: F12 is medium with the recommendation marker, citing direction line 6. F13 is medium; add a cross-reference to F7, which covers a different part of the same "no" answer. F14 and F15 are notes. On first use, explain "T1-F8", "T1-F9" and "T1-F10" as findings of the earlier single-reviewer pass. Merge both "checked" and "not checked" lists; keep the statement that no test or git command was run.
- **Risk**: Low: additive

### Change 12: Add the section "Open design inputs for the rewritten plan"
- **Source**: `invariant-probe.md`, INV-001 to INV-009
- **Target**: Base, new section between Assessment and Findings block (insert)
- **Rationale**: Round 2.5 left these nine items UNADDRESSED. The four HIGH ones block convergence.
- **Integration point**: Open the section with: "These items came from the fault-finder round, not from either reviewer. They are open inputs for whoever rewrites the plan, and they are not findings in the block below." Then carry this table:

| Id | Severity | Open design input for the rewritten plan | Related findings |
|---|---|---|---|
| INV-001 | **HIGH, blocks convergence** | The output has no result for "git refused", "a lock is busy" or "updated, but superclaude no longer starts". A start failure is reported once at most, because the next run sees nothing left to bring in. | F4, F11 |
| INV-002 | **HIGH, blocks convergence** | Holding both locks does not keep the ledger job out: it takes its lock only around the final file write. The engine lock works only if the same folder and state folder are used. Neither was checked against the real crontab. | F11 |
| INV-003 | **HIGH, blocks convergence** | Without the "nothing modified" rule, the git setting `merge.autoStash` can make the update stash local changes. Use `--no-autostash` and test with the setting on. | F10 |
| INV-004 | MEDIUM | A separate list of touched files built from `git status` can disagree with git. Rest on git's own refusal plus a report. | F9, F10 |
| INV-005 | MEDIUM | Two locks may not cover every user of the checkout's code: the five-minute workspace script, people, sessions and hooks also call superclaude. Not checked. | F11 |
| INV-006 | MEDIUM | The status command still calls `dirty` a blocked update. Its wording, output and tests must change together with the update rule. | F10 |
| INV-007 | **HIGH, blocks convergence** | If the incoming code stops superclaude from starting, the check runs too late and the checkout stays broken. Try the target in a temporary checkout first, or write down a recovery step for a person. The check must be a new process of the same install the jobs use. | F11 |
| INV-008 | MEDIUM | A merge killed by the time limit or a restart can leave a half-updated checkout that every later run skips. It needs its own result and no time-limit kill of the write step, or a stated manual recovery. | F4 |
| INV-009 | MEDIUM | Nothing enforces "switched off". Say that it means only "no scheduled caller", or name a guard. | F2 |

- **Risk**: Low: additive, but the HIGH marks must survive the merge

### Change 13: Rebuild the findings block
- **Source**: Findings blocks of both cards, as changed by Changes 2 to 11
- **Target**: Base, Findings block (replace)
- **Rationale**: The prose and the block must agree on ids, grades and counts (S-001, 90%).
- **Integration point**: Keep the exact heading `## Findings block` and one `findings-v2` fence with 15 JSON lines, ids F1 to F15 in order. Each claim is at most 300 characters. Each row has 1 to 8 citations with role `plan` or `spec`; the direction file is named in the claim text, because the format has no role for it. Exactly seven rows have `blocking` true: F1, F2, F4, F8, F9, F10, F11.
- **Risk**: Medium: a wrong flag changes the verdict that later steps read

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|---|---|---|
| S-001 | One terse line per finding with no reason for the grade | Both advocates prefer the base's explained grades (90%). |
| C-002, X-002 | Grade the coverage overclaim medium | The Variant 1 advocate conceded blocking in Round 2 (95%). |
| C-003, X-001 | Call the forbidden-verb check "unpassable" and blocking | Withdrawn by the Variant 1 advocate in Round 2 (92%). |
| C-005, X-003 | Grade the empty test filter as a note | Both advocates end at medium (91% and 90%). |
| U-008 | Raise the missing remote reference as a finding | The base rejects it with a reason (exit 3 is the defined fallback), and Variant 1 does not raise it. Keep the base paragraph. |
| INV-010 | Add it to the open design inputs | The probe marks it ADDRESSED and LOW. Change 8 already says a merge commit needs its own guard. |
| INV-001 to INV-009 | Turn the probe items into numbered findings | No reviewer raised or graded them. As findings they would change the panel's verdict without a review. |

One base position is also not kept: the blocking grade of F6 (C-006). Both advocates agreed on medium; see Change 7.

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|---|---|---|---|
| 1 | Low | The verdict counts do not match the findings | Restore the base opening and recount |
| 2 | Low | The missing handoff to the Coder repository is lost | Restore base F1 |
| 3 | Medium | Readers take "build now" as "switch on now", or as not directed | Remove the qualification and restore base F2 |
| 4 | Medium | Prose and block give different remedies | Restore base F3 |
| 5 | Low | The consequence of the unreported refusal is lost | Restore base F4 |
| 6 | Low | A duplicate finding remains | Keep only base F5 |
| 7 | Medium | An extra blocking finding remains in the verdict | Set F6 to medium in prose, block and verdict |
| 8 | Medium | The data-loss risk is missing or overstated | Copy Variant 1 F2 unchanged, with the note on line 127 |
| 9 | Medium | A recommendation is read as an approved requirement | Remove the inserted finding and re-insert it with the marker |
| 10 | Medium | The plan is rewritten as if two locks were enough | Remove the inserted finding and re-insert it with the INV-002 pointer |
| 11 | Low | A minor finding is lost | Remove the inserted items and re-copy them from Variant 1 |
| 12 | Low | The rewritten plan misses four HIGH design gaps | Re-copy the table from this plan |
| 13 | Medium | Later steps read a wrong blocking count | Rebuild the block from the final finding list above |

## Review Status

Review status: auto-approved

- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-25T03:22:56Z
