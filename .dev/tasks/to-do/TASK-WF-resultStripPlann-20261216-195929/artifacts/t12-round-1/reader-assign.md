# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md
Status: complete
## Findings
none
## Checked
Read assign.md in full (9 lines, 5 checkable sentences) and compared each with the code and data:
- "One verb, no worker: `assign --run <run dir>`": `assign` is registered at scripts/iterplan.py:1579 as wave 6, listed in the verb list (iterplan.py:90), takes `--run` (iterplan.py:248, 392), and `_assign` (iterplan.py:1537-1576) spawns no worker.
- "refuses unless wave 5 ended": iterplan.py:1540-1546 checks `state.ends_5` (state.py:830, select ok and plan/selection.tsv present) and fails with exit 1.
- "gives every selected story one owner and proposes theme owners ... rules in scripts/lib/assignment.py ... closed lists assign_rules and split_rules of data/vocabulary.json": assignment.py `assign()` (lines 198-321) places every story and builds theme rows with an owner and basis; `assign_rules` and `split_rules` exist at vocabulary.json:343 and 352 and match the rule names used in assignment.py.
- "writes plan/assignment.tsv and plan/themes.tsv, both only when every story has a candidate": iterplan.py:1549-1562 returns E-ITER-NO-OWNER before either `tables.write`, and writes both after.
- "A story with no candidate is E-ITER-NO-OWNER (not a stop). Fix the input ... rerun from wave 5": error-codes.json:165-170 (wave 6, "not a stop; fix the input and rerun", exit 1); the result message at iterplan.py:1557 says "fix the input and rerun from wave 5". Candidate conditions at assignment.py:103-117 (active, write access, `needs` held, light profile) match "the card's needs, the config's people or the light profile". "a `person` ruling does not make anyone a candidate": assignment.py:146-148 and rulings.py:160-166 only accept a ruling whose person is already in the candidate list.
- "`person` ... recorded by the approver, by the session or by another person of the config, each with a source": `person` is in `ruling_kinds_approver_or_cited` (vocabulary.json:39-46); rulings.py:246-259 sets `by` to the given person or "session", requires a source for all, and a quoted source only when the approver records it.
- "`theme-owner` ... recorded by the approver only, with the approver's own words": in `ruling_kinds_approver_only` (vocabulary.json:27-38); rulings.py:250-254 refuses a non-approver `--by` and a source without a quote. Both kinds belong to wave 6 (vocabulary.json:393-396).
- "`assign` ignores a ruling whose person cannot take the story": assignment.py:147 uses the ruling only if its value is in the story's candidate ids.
Code files read: scripts/lib/assignment.py (all), scripts/lib/rulings.py (all), scripts/iterplan.py (lines 80-130, 1500-1610, grep of the `--run` flag), scripts/lib/state.py (ends_5, ends_6, WAVE_INPUTS excerpt). Data read: data/vocabulary.json (ruling kinds, assign_rules, split_rules, ruling_kinds_by_wave), data/error-codes.json (E-ITER-NO-OWNER). No other sentence exists in the file.
## Counts
blocking=0 medium=0 note=0
