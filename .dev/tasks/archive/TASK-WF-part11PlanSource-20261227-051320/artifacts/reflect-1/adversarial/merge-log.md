# Merge execution log

Base: variant-1-original.md. Plan: refactor-plan.md. Output: merged-card.yaml. The plan under review was not edited.

## Changes applied

| Change | Result | Source | Before (base) | After (merged) | Status |
|---|---|---|---|---|---|
| 1 | F1 | variant-1 F1 (variant-2 F1 agrees) | MAJOR, blocking | Same grade; claim and citations as the plan words them; new line 56 text | Applied |
| 2 | F2 | debate A-002 | absent | MAJOR, blocking; new lines 49 and 51, both in one recommended_fix in that order | Applied |
| 3 | F3 | invariant probe INV-005 | absent | Medium, not blocking; new line 19 text | Applied |
| 4 | F4 | variant-1 F3 (C-001) | MINOR | Medium, not blocking; new line 57 text | Applied |
| 5 | F5 | X-001, variant-2 F2 | half of variant-1 F2 | Medium, not blocking; new line 24 text | Applied |
| 6 | F6 | variant-1 F4 (C-002) | MINOR | Note; quotes the last sentence of the new line 51 | Applied |
| 7 | F7 | X-002, variant-2 F3 | half of variant-1 F2 | Note; quotes the pull request sentence of the new line 24 | Applied |

Not applied, as the plan directs: variant-2's blocking grades for X-001 and X-002 (withdrawn in the debate), and INV-006 (file removed between the check and the save).

The base fields plan_line, code and verified_by_orchestrator are not carried over: the plan's finding layout replaces them with citations.

## Validation

Run with `uv run --no-project --with pyyaml python -I`.

- YAML parses: yes.
- Seven findings (F1 to F7): yes.
- The six fenced texts in refactor-plan.md (lines 56, 49, 51, 19, 57, 24, in that order) each appear unchanged in recommended_fix of F1, F2, F2, F3, F4, F5: yes.
- F6 quotes the last sentence of the new line 51: yes.
- F7 quotes the pull request sentence of the new line 24: yes. The first run printed False because the check compared against the wrong fenced text (line 57 instead of line 24); the card was not changed, and the corrected check passed.

Source citations (file and line numbers inside the findings) were copied from the plan and not rechecked against the code.
