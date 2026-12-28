## In plain words

Background: the coordinator reviewed the scorer plan and did not approve it (message msg_aa03d32b8f77).
What each answer does: No answer needed.
Risks: without these repairs the command could overwrite saved records, or pass with token records missing.

## Findings

C1. Blocking (Safety): the command puts no limit on `--out`, so a successful run can replace the labels, rows or freeze file, or another study's `result.md` (SPEC.md line 247: labels are never edited). Repair: exit 2 when `--out` is an input file, a marker or another study's result, with a test. Compare resolved paths; inside the results folder only `<results>/<study>/result.md` of the scored study may be written.

C2. Blocking (Decision): PASS is reachable with token records missing. A successful run with an empty list of model calls is accepted (`ftd/formats.py:278`), adds no tokens (`ftd/robustness.py:153`) and lowers that arm's cost. Repair: a successful run without its review call (arm A) or find call (arm B) stops the scorer, with a test. The same hole in two neighbouring places, to close in the same rule: a run lost to the arm's own failure without that call, and a successful arm B run with an unprotected finding and no disprove call. Existing test records that lack a needed call get one with zero tokens; no asserted number changes.

C3. Blocking (Decision): a freeze or marker file that is not an object, or lacks `study` (the freeze file also `root_hash`), must not crash with exit code 1, which means "no verdict". Repair: exit 2, with a test; any other unexpected error also exits 2.

C4. Blocking (Missing): the result must say that a loosened case list or loosened pass-rule numbers are only warned about until part 11. Repair: warn when the scored cases are not 15 planted and 15 clean with 5 security cases (SPEC.md FR-01, FR-07) or the numbers differ from `passrule.RULE`, and say in the result that these are warnings only until part 11.
