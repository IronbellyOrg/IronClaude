R1 grade=Blocking at=32 code=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:223,232,243 disagreement=The ref says rules 15 and 16 run "in key order" (lines 5 and 13) and that an owner-added or carried-over issue's detail names "the last one in key order". The code loops with `sorted(result)` and `sorted(edges.get(key, ()))`, which sort the key strings as text, while the final rows use `keymod.parse_key` (repository, then number). For prerequisites such as IC-9 and IC-10 the text order puts IC-9 last, so the detail reads "after IC-9" where key order gives IC-10. A person reads that detail in the plan as the prerequisite to start after.
R2 grade=Note at=9 code=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:330-333 disagreement=The ref says the live Iteration, state and milestone "replace the snapshot's for that issue". The code replaces the state only for keys in `state_of` and the milestone only for keys that have an `issues.tsv` row. An issue with no `issues.tsv` row keeps no milestone, so rule 6 never sees the live one.
R3 grade=Note at=13 code=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:172-175 disagreement=The ref says rules 1 to 14 "look at one issue alone". Rule 8 reads `inp.children`, built from `parents.tsv` and the overlaid state of other issues. Line 9 of the ref says this itself, so line 13 is loose.
R4 grade=Note at=3 code=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:374-378 disagreement=The ref says the verb puts "every open in-scope issue" in or out. The rows are every `manifest.tsv` issue that `keys.tsv` knows, closed ones included, and each gets `closed`. Line 40 states this correctly.

checked: every table row 1 to 16 (conditions, reason words and ids, and their order against `select_reasons_in` and `select_reasons_out`). I also checked these against the code:
- `first_rules`, `decide`, `writers`, `effective_access`, `evidence_logins`, `pull_authors`, `check`, `load_inputs`, `apply_card_rulings`, `_overlay_live`, `_snapshot_values` and `live_delta` in `selection.py`.
- `effective`, `add` and `_check_value` in `rulings.py`: who may record which kind, the exit 4 without quoted words, and the supersedes handling.
- `vocabulary.json`: the reason lists, the ruling kind lists, and `ruling_kinds_by_wave` for wave 5 (include, exclude, move, umbrella-real-work, gate, dependency, card, answer) against wave 6 (person).
- `_select` and `_main` in `iterplan.py`: the wave 4 refusal, the missing card refusal and the exit codes. `select` registers no `writes`, so it has no overwrite check of its own.
- `open_run`, `hold` and `refuse_if_stopped` in `state.py`: the E-ITER-RUN-NOT-FOUND and E-ITER-RUN-LOCKED codes.
- `ends_5` and `_ok` in `state.py`, and the wave 5 entries of `WAVE_INPUTS`.
- The `@live-overlay` hashing through `live_delta`.

I found no other disagreement, and the ref's other statements match the code. One more item I checked: the `person` ruling marks wave 6 stale and not wave 5, as the ref says.

I did not trace what `live.py` writes into `plan-facts.tsv`.
