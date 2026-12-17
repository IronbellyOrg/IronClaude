# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md
Status: complete
## Findings
none
## Checked
Read refs/assign.md in full (9 lines, 4 claims). Compared against:
- scripts/iterplan.py: `_assign` (lines 1537-1576) and `register("assign", _assign, 6)`; the verb has no add_args and no worker call, so `assign --run <run dir>` with no worker is true (`--run` is the common flag, iterplan.py:392). It writes plan/assignment.tsv and plan/themes.tsv, one owner per selected story plus a theme-owner row per theme, so "gives every selected story one owner and proposes theme owners" holds. `ruling add` exists (iterplan.py:95, 527).
- E-ITER-NO-OWNER: raised at iterplan.py:1554 with exit 1 and the message "fix the input and rerun from wave 5"; data/error-codes.json:165-170 says wave 6, "not a stop; fix the input and rerun", exit 1. Matches "(not a stop)" and "rerun from wave 5".
- scripts/lib/assignment.py: `is_candidate` (active status, effective write access from config/live, card `needs` held by the person's capabilities, light profile via `fits_light` for light people) matches "the card's needs, the config's people or the light profile". `rules_1_to_4` only picks a `person` ruling's value when it is in the candidate ids, so a ruling makes nobody a candidate and `assign` ignores one whose person cannot take the story. The theme-owner ruling is read per theme name in `assign`.
- scripts/lib/rulings.py:160-171: `person` ruling is keyed by story, value is one person; `theme-owner` is keyed by theme, value is one person. Matches "one owner for one story" and "one owner for one theme".
- data/vocabulary.json: `person` is in ruling_kinds_approver_or_cited and `theme-owner` in ruling_kinds_approver_only (lines 27-45), and both are listed for wave 6 in ruling_kinds_by_wave (lines 382-396). So the file does list who may record each.
- Also read SKILL.md lines 57 and 87 (refs/assign.md is wave 6); consistent.
No other sentence in the file states anything the code decides.
Code files read: scripts/iterplan.py (parts), scripts/lib/assignment.py (all), scripts/lib/rulings.py (lines 150-178), scripts/lib/state.py (ends_5/ends_6), data/error-codes.json, data/vocabulary.json.
## Counts
blocking=0 medium=0 note=0
