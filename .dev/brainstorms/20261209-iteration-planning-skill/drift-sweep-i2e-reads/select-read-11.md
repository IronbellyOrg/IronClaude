sha256 of the file the reader was given: 4533b8017b103be48a67ad619639cdbc95431cda257d818069948f0acf671d2e
reader prompt: ./artifacts/reader-prompts/select-read-11.md

I found one disagreement (A) and two wording notes (N). I compared every row and sentence of `select.md` against the named code. I did not run anything and I did not open `.dev/` or `tests/`.

## Disagreements

**1. A. "a file or folder of the run that `select` opens and that resolves outside the run folder (a link that leaves it, `state.json` included) are each `E-ITER-RUN-NOT-FOUND` (exit 2)"** (Stops paragraph)

This reads as a general rule, but the code enforces it only for paths opened through `Run.p`. `Run.p` calls `safe_join`, which resolves the real path (`state.py:55-67`). `select` opens some files without that check:
- `selection.py:329-330` finds the card files with `run.p("cards").glob("batch-*.md")` and then reads each one with `f.read_text(...)`. Only the `cards` folder is checked. A `batch-*.md` that is a link leaving the run is read with no error.
- `snapshot.py:385-395` (`load_current`, called from `selection.py:301` through `pull_authors`) checks only `snapshot/current` and the `snapshot/<stamp>` folder. It reads `issues.json`, `pulls.json` and `board.json` through `(base / n).read_text`, with no check on those three files.
- `state.py:532-533` (`receipts`, reached from the receipt write after the verb) reads `receipts/*.json` from a glob, also unchecked.

A link that leaves the run folder is stopped only when it is the run folder, `state.json`, a table or `facts.json`, `config.lock.json`, a sub-folder named through `run.p`, or the `snapshot/<stamp>` folder. The text reads as the whole rule and does not exclude the card files, the three snapshot JSON files or the receipts.

I found no other disagreement of type A or O.

## Notes (N)

1. **"It puts every open in-scope issue in or out of the plan"** (first paragraph). The code gives a row to every issue in `manifest.tsv` that `keys.tsv` knows, closed ones included (`selection.py:266`, `selection.py:155-156`). The text says so itself under "What the verb guarantees" (a closed one gets `closed`), so only the first sentence is loose.
2. **"a row that breaks one of these fails the accounting"** (guarantees list). The "second pass changes nothing" check compares the whole selection (`decide(inp) != rows`, `selection.py:277`). It is not a test on a single row. It also runs only when the other checks found no problem.

## What held (compared and found equal)

**Opening paragraph and the shared run opening**
- Refusal at exit 1 when wave 4 has not ended (`iterplan.py:1496`) and when an issue has no card (`iterplan.py:1506-1513`).
- A refusal and a failed accounting write no `selection.tsv` but still add a record line and a "failed" receipt (`iterplan.py:281-306`, `RECEIPT_STATUS`).
- Receipt wave: only exit 0 or 1 carries wave 5, and exit 2 or 4 carries none (`iterplan.py:291`).
- The wave-end check is the latest receipt of `select` with wave 5, plus `plan/selection.tsv` existing (`state.py:536-541`, `state.py:830-831`).
- The list of files the facts come from matches what `load_inputs` reads. That covers the cards, `buckets.md`, `link-dependencies.tsv`, `blocked-by.tsv`, `ongoing.tsv`, the snapshot pull requests, the rulings in force, the config, `facts.json`, `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv` and `live/plan-facts.tsv`.
- The live read replaces the snapshot's state and board iteration (`selection.py:342-348`).
- The hard-prerequisite sources (`selection.py:353-383`):
  - open blocked-by links only;
  - hard dependencies from the cards, `buckets.md` and `link-dependencies.tsv`;
  - `dependency` rulings;
  - the story-key form for card tokens and ruling values, with no message when it does not match.
- `ruling add` accepts any non-empty `dependency` value (`rulings.py:208-221`).
- The reason lists: all 15 out reasons and 5 in reasons in `vocabulary.json` each appear next to exactly one rule in the table.

**Rules 1 to 14**
- Rules 1 to 14 each match the code, including rule 3's list of skipped rules (rule 9 carries two reasons) and rule 3 returning before rule 4.
- Rule 7 is correct on all of these:
  - the evidence sources (assignees, pull-request authors from the snapshot, branch text before the first slash);
  - the branch-prefix list;
  - case-insensitive comparison;
  - the team being all configured people and "active" being status active.
- Rule 8 is correct: children are counted only when their state is exactly `open`, from `keys.tsv` replaced by the live read, and a child that neither file holds is not counted. `mapcheck.map_2` does treat a story missing from `keys.tsv` as open, and `inp.keys` there is the `keys.tsv` rows (`workmap.py:50`).
- Rules 9 to 14 match, including the three-part `open-questions` line, the L/XL size set, and the `ready`, `after-dependency`, `answered-in-work` mapping.

**Rules 15 and 16**
- Rule 15 matches on all of these:
  - the candidate filter (active, write access, capabilities);
  - the stricter-of-config-and-live access rule, where an unknown or missing live value leaves the config value;
  - a repository missing from the access map counting as none;
  - the `person` ruling leaving only the person it names.
- `people_access` is written by `intake.py:568` and values are write, read, none or unknown. `live.py` never writes it.
- Rule 16 matches on all of these:
  - the prerequisite being out and not closed;
  - a prerequisite that is no row, or is closed, being ignored;
  - the owner-added and carried-over exception, with the detail naming the last prerequisite in plain string order;
  - the repeat until nothing changes.
- "Rules 15 and 16 act only on issues that are still in", so an issue already out keeps its earlier reason.

**Guarantees and rulings**
- The accounting checks match `check()`. The failed-accounting output carries the problem count and the first problem, and the receipt `errors` list holds all of them.
- Ruling classes match `vocabulary.json`:
  - approver only: `include`, `move`;
  - approver or cited: `exclude`, `umbrella-real-work`, `gate`, `card`, `person`, `answer`;
  - session: `dependency`.
- The exit 4 on a missing approver quote applies to exactly those six approver-or-cited kinds when the approver records them (`rulings.py:250-259`).
- `person` appears under wave 6 only in `ruling_kinds_by_wave`, so it does not mark wave 5 stale. `answer` appears under wave 5, and `select` reads no value from an `answer` ruling.
- The `move` ruling to an iteration matches `iteration_moves`, `build` and `move_rows`:
  - a value that is not a person id;
  - an Iteration write that is on and an issue open in the live read;
  - a `board-add` row first when that write is on, as a re-read row when the issue is already on the board;
  - route "manual".
- The two writes over a set value (the Iteration move and a ruled `assignee-remove`) and the Status being writable over `Backlog` (`writeplan.py:409`).

**Stops**
- `E-ITER-RUN-LOCKED` exit 4 for no lock or another session's lock (`state.py:179-192`).
- `E-ITER-OVERWRITE-REFUSED` appears only through a recorded stop, because `select` has no `writes` files (the only place that sets a stop is `check_install`).
- `E-ITER-RULING-INVALID` is raised only by `ruling add`.
- `E-ITER-RUN-NOT-FOUND` (exit 2) for:
  - a missing run or `state.json`;
  - a missing or non-JSON `config.lock.json`;
  - a missing `facts.json`.
- `E-ITER-CONFIG-INVALID` (exit 2) for a `config.lock.json` that parses but fails the config rules.
- `E-ITER-USAGE` (exit 2) for:
  - a missing or empty `--run`;
  - an unknown option such as `--rebuild`;
  - an option given without its value;
  - an extra word.
- These usage stops come before `open_run`.
- `--help` exits 0 with no `ITERPLAN` line.
- A table or key error exits 1 with `E-ITER-USAGE`, because `TablesError` and `KeysError` carry no `code` and have exit code 1.
- The `ongoing.tsv` key check happens only when a current snapshot exists, because `parse_key` sits behind `if snap` (`selection.py:308`).
- Malformed keys in other tables are ignored.
- Uncaught Python errors with no `ITERPLAN` line or receipt, for each case the text names:
  - a missing `manifest.tsv` or `keys.tsv`;
  - non-JSON `facts.json`, `state.json` or `run.lock`;
  - a missing or non-JSON snapshot file;
  - a `KeyError` from `FIT_TIER[fit]` when a `card` ruling leaves a bad `iteration-fit` (`ruling add` checks only the field name, `rulings.py:190-193`).
- None of the driver's known error classes is a `ValueError`.
- The logging-failure behaviour: stderr message, and exit code kept or set to 1 when it was 0 (`iterplan.py:417-422`).

## Not verified

- "gate G6, selection accounting": no file I was given names gates.
- "the plan tells its owner to start it after the prerequisite": I saw only the `after <prereq>` detail written in `selection.tsv`. The code that turns it into a plan sentence is outside the files I was given.
- The `apply` verb's own handling of the `move` row ("at `apply`, by hand"): I read the rows `writeplan.py` plans (route "manual"), not `apply.py`.
- `map.md` as a file: I checked only that `mapcheck.map_2` behaves as the text describes.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `refs/select.md`
- `scripts/iterplan.py`
- `scripts/lib/selection.py`, `rulings.py`, `writeplan.py`, `state.py`, `config.py`, `tables.py`, `keys.py`
- `scripts/lib/mapcheck.py` (`map_2` only)
- `scripts/lib/cards.py`, `themes.py`, `snapshot.py` (the parsing and loading functions the sentences rest on)
- `scripts/lib/intake.py` (`people_access` only)
- `data/vocabulary.json`
- `data/tsv-schemas.json`

I did not read `apply.py`, `live.py` beyond a grep, `assignment.py` or `planrecord.py`.
