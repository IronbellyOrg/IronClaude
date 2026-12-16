# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
Status: complete
## Findings
none
## Checked
The file has 7 lines, all prose. I compared each claim with the code and data under src/superclaude/skills/sc-iteration-plan-protocol/:
- "One verb, no worker: `select --run <run dir>`": `select` is in ALL_VERBS (scripts/iterplan.py:89) and registered at wave 5 with no worker and no extra args (iterplan.py:1534). `--run` is defined in build_parser (iterplan.py:246-250).
- "puts every open in-scope issue in or out of the plan with one closed reason from data/vocabulary.json": decide() and check() in scripts/lib/selection.py take their reasons from `select_reasons_out` and `select_reasons_in` (vocabulary.json). check() refuses unless in plus out is every open in-scope issue. The output goes to plan/selection.tsv (iterplan.py:1524).
- "recorded with `ruling add` and read by the next `select`": `ruling add` is a registered verb (iterplan.py:95, 527). load_inputs reads rulings via rulings.read_effective (selection.py).
- "vocabulary.json lists the kinds that bear on it and who may record each kind": `ruling_kinds_by_wave["5"]` lists include, exclude, move, umbrella-real-work, gate, dependency, card and answer. The lists `ruling_kinds_approver_only`, `ruling_kinds_approver_or_cited` and `ruling_kinds_session` give who may record each kind.
- "a `person` ruling is listed under wave 6 and is read here too": `ruling_kinds_by_wave["6"]` = person, theme-owner. selection.writers() reads the `person` ruling (rule 15).
- "A `person` ruling marks wave 6 stale and not this wave": state.py WAVE_INPUTS (lines ~395-440) hashes `@rulings:5` for wave 5 and `@rulings:6` for wave 6, filtered by ruling_kinds_by_wave (state.py:464-470). `person` is only in the wave 6 list.
- "A `move` ruling to an iteration takes the story out of the plan": selection.first_rules rule 2 gives out/moved. iteration_moves (selection.py:80-90) counts only a move whose value is not a person id.
- "writes the Iteration of that one issue at `apply`": writeplan.build skips a moved story's story rows and adds move_rows(), one `iteration` row (plus a board-add if needed). apply.py:989 uses iteration_moves for the read-back targets.

Code files read: scripts/iterplan.py (select, verb registry, parser, live verb), scripts/lib/selection.py (all), scripts/lib/state.py (WAVE_INPUTS and wave_input_hash), scripts/lib/writeplan.py (build, move_rows), scripts/lib/apply.py (lines ~975-1010), scripts/lib/rulings.py (move check and read_effective), data/vocabulary.json (all). No other sentence exists to disagree.
## Counts
blocking=0 medium=0 note=0
