# Refactoring Plan: Merge into Base (Variant 2)

## Overview

- Base: Variant 2 (qa card, opus class, `claude-gw-tier1a`, verdict FAIL, 2 Blocking and 6 Medium findings); combined score 0.88 against 0.74 for Variant 1.
- Incorporating strengths from: Variant 1 (analyzer card, haiku class, verdict FAIL, 1 Blocking and 1 Medium finding).
- Output: ONE reflection card in the variants' own format (persona, model_class, model, verdict, self_confidence, findings with id / grade / plan_ref / evidence / claim / fix, checked, reviewer_model_self_report). It holds six findings F1 to F6 in the order Blocking, Medium, Note. Merged verdict: FAIL, because one Blocking finding (F1) stands.
- Planned changes: 4.
- Risk level: Low to Medium. The Blocking grade is certain (97% on the defect, the orchestrator re-read `has_human_reply` and plan line 33 itself); the debate did not converge (60%, NOT_CONVERGED at quick depth), but the unresolved points are Medium or Note.

## Planned Changes

### Change 1: Merge V2 F1 and V2 F2 into one Blocking finding (F1), with V1's stronger fix
- **Source**: Variant 2 F1 (case 2 cannot pass) and F2 (case 1 never shows unknown coverage), Variant 1 F1 (same fixture defect).
- **Target**: Base F1 and F2 become merged F1, grade Blocking.
- **Rationale**: C-001 (both cards, 97%) and C-002 (Variant 2, 92%) are one root cause, the fixture order at plan line 33, with two consequences: case 2 cannot pass, and case 1 reproduces R1 only on `tail_complete` because the acceptance "or" at plan line 38 hides it. One defect, one fix, one finding.
- **Integration point**: Claim text of the base F1 plus the base F2 sentence about the "or"; fix text takes the evidence order (human record first, then the padded `instructions` record, then assistant records), requires `t1-before.log` to show `tail_complete False` AND `ask_coverage_unknown True` on the old value, and drops the "or".
- **Risk**: Low.

### Change 2: Fold the shared assumption A-002 into the window finding (F2, Medium)
- **Source**: Variant 2 F3 (1 MiB fallback is below the real transcripts) and the Variant 2 advocate's A-002 (the isolation holds only while each transcript stays under the window).
- **Target**: Base F3 becomes merged F2, grade Medium; the closing sentence of the claim carries A-002.
- **Rationale**: C-003 (Variant 2, 75%) and A-002 QUALIFY (80%). Medium, not Blocking: the plan's own ladder is a fallback after a measured run, and the failure only costs a wasted run, not a wrong decision the plan rests on.
- **Integration point**: Fix: 2 MiB is the lowest fallback; stop and end Task 6 as blocked if 2 MiB still exceeds the budget; the Task 6 report records the byte size of each suite transcript next to the window.
- **Risk**: Low.

### Change 3: Keep V2 F4 (C3 append position) as Medium (F3)
- **Source**: Variant 2 F4.
- **Target**: Merged F3, grade Medium, unchanged text.
- **Rationale**: C-004 (Variant 2, 80%, both advocates agreed).
- **Risk**: Low.

### Change 4: Notes F4 to F6 (V2 F5 to F8 and V1 F2)
- **Source**: Variant 2 F5 (None summary), F6 (git status baseline), F7 (unscanned sources), F8 (cap variables); Variant 1 F2 (false "41 lines or fewer").
- **Target**: Merged F4 (None summary), F5 (baseline, unscanned sources, cap variables, folded into one Note), F6 (the false number).
- **Rationale**: C-005, C-006, C-007, C-008 were ruled Note (60 to 70%) because each is conditional or asks for something the spec does not; C-009 is a true but harmless error in the spec text (Variant 1, 90%). Grouping the three small plan gaps in one Note keeps the card readable.
- **Risk**: Low.

## Base weaknesses to address

| Weakness of the base (Variant 2) | Handled by |
|---|---|
| Two Blocking findings for one root cause | Change 1 |
| Four Medium findings that are Notes by consequence (None summary, baseline, unscanned sources, cap variables) | Change 4 |
| Missed the false "41 lines or fewer" | Change 4 (F6) |

## Changes NOT Being Made

| Diff Point | Non-Base Approach | Rationale |
|---|---|---|
| C-005 | Variant 2 grades the `None` summary a Medium | Judge: Variant 1 (Note, 70%); the crash is only inside a failing assertion message. |
| C-007 | Variant 2 grades unscanned sources a Medium | Judge: Variant 1 (Note, 70%); R4(a) names only `unknown_rows`. |
| Variant 1 header | Self-report "OpenAI GPT; exact model identifier unavailable" | Not merged; recorded as identity_mismatch_suspected. |

## Verification the merge-executor must run on the result

1. One card, `verdict: FAIL`, six findings F1 to F6, exactly one Blocking, two Medium, three Note.
2. F1 names the human-first fixture order and drops the "or".
3. F2 makes 2 MiB the lowest fallback.
4. Evidence lines for F1 to F4 keep the `path:line` citations of the cards.

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-08
