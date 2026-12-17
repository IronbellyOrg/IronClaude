# Refactor plan (merge into variant 1)

| # | Change | Source | Rationale |
|---|---|---|---|
| 1 | Add variant 2's F2 as a Medium finding: plan line 121 says the phrase checks prove WC-7 and the no-`--to` rule intact, but `_check_rule` checks only substrings and same-line placement | V2 F2, U-004 | Both advocates agreed the statement is false as worded; grade Medium (nothing named rests on it) |
| 2 | Keep V1 F1 (per-task diff wording, plan lines 40, 55) and F2 (unnamed tests behind `-k`) at Medium; V2's F1 is the same finding as V1 F1 | V1 F1, V1 F2, V2 F1 | Debate matrix C-001, C-002 |
| 3 | Keep V1 F3 (`cap_reached` inert until W8) as a Note | V1 F3 | Plan line 23 already states it |
| 4 | Add V2's fix for change 1: reword plan line 121 to say the run proves the checked phrases are present, and rely on the name-only diff for preservation | V2 F2 fix | Cheap, concrete |

Not changed: V2's "Blocking (Decision)" prose label is not carried over; the debate settled it as Medium.
