# Refactoring Plan (merge of the two reviewer cards)

Approval: auto-approved (non-interactive).

## Planned Changes
1. Take variant 1's findings F1 to F6, F8 to F12 as the base list, with grades from calibrator 1 (F1 Medium, F9 Note).
2. Add variant 2's F2 (Task 7 capture order) and F3 (outside-repo check) as Blocking (Decision), as upheld by calibrator 2.
3. Add variant 2's F1 (atomic test) as Medium, F4 (run list) as Medium, F6 (949 premise) as Medium.
4. Merge variant 1's F7 and variant 2's F5 into one Medium finding (contract bullet: unverified claim and narrower veto wording). Keep the label HIGH from variant 2 for counting.
5. Carry the Tier 1 defect D1 (claim.md colon placement) as Medium and D6 (symlink swap race) as Note; both confirmed by reviewer 1.
6. Add INV-001 and INV-002 from the invariant probe as follow-up notes under Task 2 and Task 7.

## Changes NOT Being Made
- Variant 2's F1, F5, F6 stay at Medium, not Blocking (calibrator 2).
- Variant 1's F1 stays Medium, not Blocking (calibrator 1).
- Variant 2's refutation of G4 is not adopted (see X-001).

## Risk Summary
Low: the merge only combines graded rows.

## Review Status
auto-approved, 2026-11-30T21:08:00Z
