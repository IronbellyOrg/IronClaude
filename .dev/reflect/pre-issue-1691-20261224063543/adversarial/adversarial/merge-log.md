# Merge Log

Base: `variant-1-original.md`. Plan: `refactor-plan.md`. Output: `merged-output.md`.

## Changes applied

| # | Change | Source | Before | After | Status |
|---|--------|--------|--------|-------|--------|
| 1 | Coverage record, appended at the end of the base | `variant-2-original.md`, "Coverage and acceptance checks" | No coverage record | New section "Coverage record" | Applied |
| 2 | Debate outcome added under F1 | `invariant-probe.md` (INV-002, INV-003, INV-004) | F1's fix did not say which file a rename line refers to, which records to read, or how the ledger interacts | Three sub-points after F1's "Fix" bullet | Applied |

- Also added: provenance comments (one at the top, a start and end pair around each addition).
- Change 1 carries one qualifying sentence that is not in the plan's wording: the checks are not complete for F1's whole-file skip case or F3's arrow case. It comes from F1, F3 and the debate transcript, and stops the record reading as "all requirements met", which variant 2 withdrew.
- Change 1 keeps the plan's "five parsed requirements". Variant 2 counted five explicit and five inferred; the inferred five are not restated.

## Structural check

- `diff` of base against output shows added lines only. No base line was changed or removed.
- Finding ids and severities are unchanged: F1 MAJOR (blocking), F2 MAJOR (not blocking), F3 MINOR (not blocking). No finding was added. The `findings-v2` block is unchanged from the base.
- The new "Coverage record" heading is level 2. It sits after the base's last line (the model's self-report), as the plan's "end of the base" says.
- Variant 2's empty `findings-v2` block was not copied, so the output has one such block.
- The `findings-v2` entry for F1 does not mention change 2. A tool that reads only that block will not see the three added points.

## Reference check

Read and confirmed:

- `tests/ci_support/record.py:136-141` (skipped-file list) and `:311-329` (outcomes for collected ids only).
- `scripts/ci_selection.py:988-1006` (records of a lane group merged) and `:1121-1132` (difference loop; line 1123 takes the file as the text before `::`).
- `tests/ci_support/lanes.yaml:32` (shard lanes belong to the group "big").
- `tests/ci_support/test_selection_check.py:821-839` (an approved row accepts a changed result).
- `tests/observe/test_keys_spike.py:16` (`pytest.importorskip`).
- Task file lines 24, 30-36, 65, 72-76 and `source.md` lines 13 and 53-55, including both quoted strings.

Not checked: the base's `test_selection_check.py:791-1124` range, and its claims that there are no other callers and that rename chains are safe. No tests were run.

## Contradiction check

Open, for the orchestrator (not changed, because the plan does not call for it):

1. **"Newly skipped" wording.** F1's "Fix" bullet still says "whose file is newly skipped there". `debate-transcript.md` says variant 1 conceded this condition was too narrow, and the rule probed in `invariant-probe.md` drops "newly". Change 2 does not list this point, so the merged output keeps the narrower wording. Decide this before the task file is changed.
2. **Known limit not recorded.** `refactor-plan.md` says not to fail every newly skipped file and to "record as a known limit" what that leaves open (INV-005: listing only the old name passes; INV-006: an unlisted new file skipped as a whole shows no difference). It says this under "Changes NOT Being Made" and names no place for the record, so it is not in the merged output.

Checked, no conflict:

- "Fire whatever the ledger says" applies only to the new rule, so it does not break "existing approved changes must keep working outside that rule" (`source.md` line 13).
- The coverage record does not conflict with F1 or F3 because it states what its checks miss.
- Variant 2's "PASS" verdict was not carried over (C-001, X-001).

Limit on the source: `debate-transcript.md` records that one helper wrote both rebuttals and the invariant probe, so the probe behind change 2 is not independent of the debate.
