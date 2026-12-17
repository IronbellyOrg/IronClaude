# Refactoring Plan: Merge into Base (Variant 2)

## Overview

- Base: Variant 2 (Option B: turn Ponytail off, keep Pragmatic), file `adversarial/variant-2-original.md`
- Incorporating strengths from: Variant 1 (keep both), Variant 3 (turn Pragmatic off), Variant 4 (refactor Pragmatic)
- Facts source of truth: `facts.md` (one folder up). Correction to apply everywhere: F5 word count is 5,521 by `wc -w` (the 5,458 in facts.md came from a different tokenizer; bytes 34,310 are right).
- Planned changes: 9
- Risk level: Low overall (a recommendation document; nothing is installed or edited)
- Debate status: depth quick, convergence 69% against 80%, so the merged output is marked `partial` and keeps its open questions visible.

## Planned Changes

### Change 1: Replace R-2 with the verified overlap numbers (from Variant 1, fixes X-010, X-009, X-017)
- **Source**: Variant 1, section "Overlap (R-2)", plus facts.md F7 and F8
- **Target**: Base, section "Overlap (R-2)" (replace)
- **Rationale**: Base R-2 says "the ladder block ... is the duplicate", but removing Ponytail leaves that 815-token block in Pragmatic (X-010, High agreement among advocates). Verified figures: 12 of 16 Ponytail rule lines have a Pragmatic counterpart by meaning, only 2-4% by words (F8); the ladder block is lines 152-185, 505 words, 3,260 B (F7). "Ponytail repeats them" overstates 12 of 16 (X-017).
- **Integration point**: State both numbers, say which text each option removes, and say the 815-token block stays under this option.
- **Risk**: Low, wording only.

### Change 2: Correct the cost section (from Variant 2's own advocate and Variant 1, fixes X-015, X-002, A-002)
- **Source**: Variant 2 advocate concession (map lever); Variant 1 section "Cost (R-1)"; facts.md F1, F2
- **Target**: Base, section "Cost (R-1)" (replace)
- **Rationale**: Only 730 tokens depend on turning Ponytail off; the 530-token map has its own switch (`PONYTAIL_MAP=0`, F2). Per subagent Ponytail is about 8% of the style load, at session start about 13% (X-002). Add that token figures are bytes divided by 4 (A-002, accepted or qualified by all four advocates).
- **Integration point**: Table: item, tokens, what switches it off. Include the lite-versus-full answer (Change 5).
- **Risk**: Low.

### Change 3: Add the largest cost lever (from Variant 3)
- **Source**: Variant 3, Position and Rollout step 2; facts.md F6; `hooks.json:173`
- **Target**: Base, new section "Where the real cost is" after Cost (insert)
- **Rationale**: Pragmatic is injected whole (about 8,580 tokens) into every subagent, about 12 times Ponytail's 730. The V3 advocate itself defended only this part of its option.
- **Integration point**: Present as a separate, optional follow-up that needs an owner decision, because trimming subagent injection changes how every worker is instructed. Not part of the Ponytail decision.
- **Risk**: Medium if acted on (workers could lose rules); Low as a recommendation to evaluate.

### Change 4: Complete the "Lost" list (from facts.md F9, fixes X-016)
- **Source**: facts.md F9 and F11
- **Target**: Base, section "Lost (R-3)" (append)
- **Rationale**: The base list omits the required closing line and "comment only the why", although F11 is the reason V2 gives for removing Ponytail (X-016).
- **Integration point**: Add both items, and state which of the two behaviours the owner might want kept.
- **Risk**: Low.

### Change 5: Answer the lite-versus-full question (from Variant 1 and facts.md, fixes C-005)
- **Source**: Variant 1 "Cost (R-1)"; facts.md F1, F4, F12, "Lite versus full, answer"
- **Target**: Base, section "Cost (R-1)" (insert a sub-block)
- **Rationale**: No variant answered it beyond "tokens equal" (C-005, High). Lite and full send the same rules text, lite 14 tokens longer; they differ in one intensity row. The saving of full over lite is UNVERIFIED; the measured saving (-45% output tokens, -26% cost) is for full, on code tasks, with no output style (A-003 rejected by all four advocates).
- **Integration point**: Three lines: tokens sent, behaviour difference, what is and is not measured. Keep the estimate labelled UNVERIFIED.
- **Risk**: Low.

### Change 6: Keep the benchmark caveat in the risk section (from Variant 1, fixes X-005, A-003, A-010)
- **Source**: Variant 1 evidence bullets; facts.md F12, F13
- **Target**: Base, section "Risk and check (R-4)" (append)
- **Rationale**: Base already says the benchmark had no output style and uses the F13 model warning; add that the saving is model-dependent and that IronClaude lists GPT-class models. All four advocates rejected A-003 and three of four rejected A-010.
- **Integration point**: One short paragraph plus the control measurement of Change 7.
- **Risk**: Low.

### Change 7: Add the do-nothing control to the check (from Variant 1, U-001)
- **Source**: Variant 1 "Risk and check (R-4)"
- **Target**: Base, section "Risk and check (R-4)" (extend)
- **Rationale**: V2's three-task check has no control and no pass condition (S-007). V1's reply-ending count gives a cheap second check on F11.
- **Integration point**: Define a pass condition: Ponytail off passes if lines of code and output tokens on the three tasks are within an agreed margin of Ponytail on, and replies carry no fewer verified risks. State the margin as an owner decision; do not invent one.
- **Risk**: Low.

### Change 8: Note Variant 4 as the fallback if Ponytail stays (from Variant 4)
- **Source**: Variant 4 sections Position, Cost, Lost, Risk; U-012, S-011
- **Target**: Base, new section "If Ponytail stays: the ladder cut" (insert)
- **Rationale**: V4's cut removes the true duplicate, but its own R-3 shows Pragmatic would then depend on an optional external plugin for the ladder (S-011, U-012), and its "no larger than option B" is wrong per subagent (X-006: 815 against 730). Keep it as the option to revisit, with the stub amendment its advocate proposed.
- **Integration point**: Short section, three lines, marked as not recommended now.
- **Risk**: Low.

### Change 9: Add a decision section that states the verdict with its limits
- **Source**: base-selection.md "Selected Base"; debate-transcript.md Convergence Assessment
- **Target**: Base, new first section "Verdict" (insert)
- **Rationale**: The reader must see the answer first: Variant 2 scored highest (0.787) and won most debate points, but the debate did not converge and the key benchmark does not transfer. The verdict must say that plainly, give the next action and give one line per answer.
- **Integration point**: Four short parts: verdict, why it is thin, next action, answer lines.
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|---|---|---|
| C-001, C-004 | Variant 3: turn Pragmatic off | Breaks 19 files and tests, loses the owner's communication rules (F10); its saving is gross and no replacement is named (X-013); V3 scored 0.675, last, and its own advocate defended only one part. |
| C-012, S-011 | Variant 4: make Ponytail the single source for the ladder | Couples the IronClaude hub to an optional external plugin; V4's cost and lost sections contradict each other (X-006, X-007); noisy check (X-019). Kept only as a fallback (Change 8). |
| C-007, X-001 | Variant 1: keep both as the end state | Leaves the closing-line clash (F11) and 730 tokens per subagent for a layer whose value over Pragmatic is unmeasured; V1's own figures contradict "the saving is small" (X-001). Kept as the control (Change 7). |
| C-003 | Variant 4 claim "no capability is lost" | Contradicted by V4's own Lost section (X-007); not carried into the merge. |
| X-003 | Variant 1 claim "lite was chosen to avoid a heavy second layer" | facts.md records the date and commit of the change, not a reason (X-003); not carried into the merge. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|---|---|---|---|
| 1 | Low | Overlap figures stay misleading | Revert section to base text |
| 2 | Low | Token figures stay mixed | Revert section |
| 3 | Medium (if acted on) | Workers lose rules | Recommendation only; nothing installed |
| 4 | Low | Lost list incomplete | Remove added items |
| 5 | Low | Lite-versus-full left unanswered | Remove sub-block |
| 6 | Low | Benchmark over-trusted | Remove paragraph |
| 7 | Low | Check has no control | Remove sentence |
| 8 | Low | Fallback missing | Remove section |
| 9 | Low | Verdict unclear | Remove section |

## Review Status

- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-08T18:43:20+00:00
