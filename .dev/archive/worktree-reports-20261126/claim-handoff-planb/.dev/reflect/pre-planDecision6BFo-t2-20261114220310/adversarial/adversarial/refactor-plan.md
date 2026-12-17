# Refactor Plan (base V3)

## Keep from base (V3 as ruled)
M1, M2 (blocking), M4, M12, M14, M15, M16 (medium), M17 (minor), with severity unchanged. V3 F3 and V1 F1 merged as M4.

## Integrate from V2
- M2: V2 F2 adds duplicate-start and crash-recovery tests, split out as M3 (PARTIAL medium). Risk: low.
- M5: V2 F1 downgraded from blocking to PARTIAL medium (Decision 3 text unseen; plan inconsistency T4 vs T16 stands). Risk: medium.
- M6: V2 F3 downgraded to PARTIAL minor, with the wording fix. Risk: low.

## Integrate from V1
- M4 (merged with V3 F3), M7 (minor), M8 (minor), M9 (minor).

## Weaknesses in base
V3 did not check T4 vs T16 (M5), the GET-only test (M6), T11 test constants (M7) or T4 mapping (M9); filled from V1 and V2.

## Changes not made
- V1 F5 (M10) and F6 (M11) rejected; V2 F1 and F3 not kept as blocking; V1 verdict PASS-WITH-NOTES not adopted because M1 and M2 hold.
- V3 F5 (M13) kept at minor, not medium.

Review: auto-approved (non-interactive).
