# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
Status: complete
## Findings
- R1 | Medium | "a ruling the approver records carries the approver's quoted words." | refs/select.md:6 | scripts/lib/rulings.py:247-259 (quote is required only for kinds in `ruling_kinds_approver_only` and, when `--by` is the approver, `ruling_kinds_approver_or_cited`; `dependency` is in `ruling_kinds_session`, data/vocabulary.json) | The quote rule covers the approver-only kinds (include, move) and the approver-or-cited kinds (exclude, person, umbrella-real-work, gate, card); a `dependency` ruling, which the sentence's list names, needs no quote even when `--by` is the approver.
## Checked
Read refs/select.md in full (7 lines) and compared every sentence with:
- scripts/iterplan.py `_select` (lines 1493-1534): refuses with exit 1 when `state.ends_4` is false and when any open in-scope issue has no card; runs `selection.decide` and `selection.check`; writes `plan/selection.tsv`; registered as wave 5 with no worker (no mention of select in scripts/lib/workers.py). `--run <run dir>` is the common argument (iterplan.py:6, 248).
- scripts/lib/state.py `ends_4` (809-827) and `WAVE_INPUTS` (392-451): wave 5 reads `@rulings:5`, wave 6 reads `@rulings:6`; `person` is in `ruling_kinds_by_wave["6"]` only, so a `person` ruling marks wave 6 stale and not wave 5, while selection.py:131 (`writers`, rule 15) reads it; so a by-hand `select` is needed.
- scripts/lib/selection.py (all 401 lines): the ruling kinds it reads are exclude, move, include (rules 2, 3), umbrella-real-work (rule 8), person (rule 15), card and gate (`apply_card_rulings`), dependency (`load_inputs`); this matches the eight kinds named. `select_reasons_in` and `select_reasons_out` are the closed lists checked in `check`. No rule reads a time or capacity figure.
- scripts/lib/rulings.py `add` and iterplan.py `ruling add` (registered line 527): `ruling add` exists; the ruling file is read via `read_effective` by `load_inputs`.
- data/vocabulary.json: `select_reasons_in`, `select_reasons_out`, `ruling_kinds_approver_only`, `ruling_kinds_approver_or_cited`, `ruling_kinds_session`, `ruling_kinds_by_wave` all exist; together they list who may record each kind.
- `move` to an iteration: selection.py rule 2 puts the story out (reason `moved`); `iteration_moves` (selection.py:80) is used by scripts/lib/writeplan.py:550-558 (`move_rows`: one `iteration` row for that issue, plus a board-add row when it is not on the board) and scripts/lib/apply.py:989. The sentence agrees.
No other sentence disagrees: the remaining sentences (verb name, refusal conditions, output file, rules location, closed reason lists, `ruling add` recording) all match the code lines above.
## Counts
blocking=0 medium=1 note=0
