# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
Status: complete
## Findings
none
## Checked
The file has 13 lines of prose in two sections. I read all of it and compared each statement with the code and data below.

Paragraph 1 (select.md:3):
- "One verb, no worker: `select --run <run dir>`": `register("select", _select, 5)` at iterplan.py:1534 names no worker. `--run <run dir>` is the common flag (iterplan.py:6, 392).
- "refuses unless wave 4 ended": `state.ends_4` is checked first, and a miss returns exit 1 (iterplan.py:1496-1504).
- "when an issue has no card": `missing` is built from the rows without a card, and the verb returns exit 1 with "no card for <key>" (iterplan.py:1505-1513).
- "every open in-scope issue in or out with one closed reason": `selection.decide` and `selection.check` (selection.py:211-279). The reasons come from `select_reasons_in` and `select_reasons_out` in vocabulary.json:197-220.
- "writes `plan/selection.tsv`": `tables.write(...)` at iterplan.py:1524.
- "The rules are in `scripts/lib/selection.py`": the file exists, with rules 1-16.
- "No time or capacity figure is a reason": none of the rules in selection.py reads one (module docstring, selection.py:3-5).
- "A failed accounting writes no `plan/selection.tsv`": the `problems` branch returns before the write (iterplan.py:1516-1522).
- "prints the number of problems and the first one": the kv is `{"problems": n, "first": problems[0]}`.
- "every problem is in the `errors` list of the call's receipt": `errors=problems`, and `state.write_receipt` stores `"errors": errors` (state.py:521). `_finish` passes `result.errors` (iterplan.py:304).

Paragraph 2 (select.md:7-13):
- Rulings are recorded with `ruling add`, a registered verb (iterplan.py:527). The next `select` reads them through `rulings.read_effective` (selection.py:331).
- "`include` and `move`: the approver only, with the approver's own words": both are in `ruling_kinds_approver_only` (vocabulary.json:27-38). rulings.py:250-254 requires `--by` to be the approver and a quote in the source.
- "`exclude`, `umbrella-real-work`, `gate`, `card` and `person`: the approver, or the session with a cited source": all five are in `ruling_kinds_approver_or_cited` (vocabulary.json:39-46). rulings.py:255-259 requires a quote only when the approver records it, and every ruling needs a non-empty source (rulings.py:243-245).
- "`dependency`: the session": `dependency` is in `ruling_kinds_session` (vocabulary.json:47-55).
- "`data/vocabulary.json` lists the kinds and who may record each": every one of the 23 kinds is in exactly one of the three lists.
- "a ruling the approver records carries the approver's quoted words": rulings.py:250-259, in both the approver-only and approver-or-cited branches.
- "A `person` ruling marks wave 6 stale and not this wave": `ruling_kinds_by_wave` puts `person` under "6" and not "5" (vocabulary.json:382-396). `WAVE_INPUTS` 5 uses `@rulings:5` and 6 uses `@rulings:6` (state.py:410, 430).
- "run `select` again by hand after one is recorded": `person` is read by `writers()` (selection.py:131), so a re-run does change the result. Nothing re-runs `select` by itself.
- "A `move` ruling to an iteration takes the story out of the plan": rule 2 gives out/moved (selection.py:158-163), and `iteration_moves` treats a non-person value as an iteration (selection.py:80-89).
- "writes the Iteration of that one issue at `apply`": `writeplan.build` adds `move_rows` for each moved open story (writeplan.py:550-558). That is an `iteration` row plus a `board-add` row, and `apply` handles the `iteration` and `board-add` kinds (apply.py:167-177, 284, 773). `apply.count_rule` takes the `move` title as the story's target (apply.py:984-993).

Code files read: scripts/iterplan.py (the `select` and `assign` verbs, Result, receipt writing), scripts/lib/selection.py (whole file), scripts/lib/rulings.py (whole file), scripts/lib/state.py (WAVE_INPUTS, ends_4, ends_5, write_receipt), scripts/lib/writeplan.py (move_rows, build), scripts/lib/apply.py (count_rule, iteration kinds), scripts/lib/live.py (moved-story comment), data/vocabulary.json (ruling kinds, reasons, ruling_kinds_by_wave).

No sentence disagrees with the code or data. The file names no flag, exit code, error code or other ref, so no further claim could fail.
## Counts
blocking=0 medium=0 note=0
