# Reader report: refs/select.md
Status: complete
## Findings
- R1 | Note | "`data/vocabulary.json` lists the kinds that bear on it and who may record each kind." | refs/select.md:7 | data/vocabulary.json `ruling_kinds_by_wave["5"]` (no `person`); scripts/lib/selection.py:131 (`writers` reads the `person` ruling) | `ruling_kinds_by_wave["5"]` lists include, exclude, move, umbrella-real-work, gate, dependency, card, answer; the `person` kind, which `select` also reads (rule 15), is listed only under wave 6. The next sentence of the file already says this, so the pair is true; only the first sentence alone is short of it.
## Checked
Read refs/select.md (7 lines) in full and compared each sentence with:
- scripts/lib/selection.py (all 401 lines): sixteen rules, closed reasons from `select_reasons_in`/`select_reasons_out` (data/vocabulary.json, both lists exist and match `OUT`/`IN`), `check` refusals, no time or capacity figure read, `iteration_moves`, `person` ruling read at line 131.
- scripts/iterplan.py `_select` (1493-1534): refuses with exit 1 unless `state.ends_4` and with "no card for <key>" when a row has no card; writes `plan/selection.tsv`; registered as wave 5 with `--run`.
- scripts/lib/state.py `WAVE_INPUTS` (392-451) and data/vocabulary.json `ruling_kinds_by_wave`: wave 6 reads `person` and `theme-owner` rulings, wave 5 does not, so a `person` ruling marks wave 6 stale and not wave 5; confirmed.
- scripts/lib/writeplan.py `build`/`move_rows` (483-558) and scripts/lib/apply.py (989): a `move` ruling whose value is not a person id takes the story out of the plan (selection rule 2, reason `moved`) and plans one `iteration` write for that issue, which `apply` carries out.
- data/vocabulary.json `ruling_kinds_approver_only`, `ruling_kinds_approver_or_cited`, `ruling_kinds_session`: every wave-5 kind has a "who may record" list.
No other sentence disagrees: each remaining sentence is a direct restatement of the checks above.
## Counts
blocking=0 medium=0 note=1
