sha256 of the file the reader was given: b31f6eb3c3b523b18d331fdfcd2dcd310e8b94b227ac8db4d965b889c7290a16
reader prompt: ./artifacts/reader-prompts/select-read-13.md

**Disagreements (A and O): none found.**

Every checkable sentence in `select.md` agrees with the code. Two wording points are listed under N, and the parts I could not check are listed at the end.

**Notes (N)**

- N1. "the form of a story key such as `ABC-12`" (line 5). The filter in `selection.py:31` is `[A-Z][A-Z0-9]{1,7}-[1-9][0-9]*`, so the number can have any length. `keys.py:13` limits it to 9 digits. A 10-digit token passes the filter but is not a display key. It is then not a selection row, so rule 16 skips it (`selection.py:246`). No action a reader takes changes.
- N2. Rule 16: "out and is not closed". The code (`selection.py:246-249`) tests `state_of.get(prereq) == "closed"`, which is the state, not the reason. A closed issue always gets reason `closed` from rule 1, so the two readings give the same result.

**What held**

Wave and receipt behaviour (line 3):
- Exit 1 when wave 4 has not ended, or an issue has no card (`iterplan.py:1496-1513`). Both leave `plan/selection.tsv` unwritten. `_finish` still writes a record line and a receipt with status `failed` (`iterplan.py:281-306`, `RECEIPT_STATUS[1]`).
- The wave decision: `ends_5` uses `latest(run,"select",5)` and requires status ok plus the file (`state.py:830`).
- Receipts from exit 0 or 1 carry wave 5. A receipt from exit 2 or 4 has wave None, and only if one was written (`iterplan.py:291`).

Inputs (line 5):
- The input list matches `load_inputs`. The live read replaces both state and board iteration (`selection.py:342-348`).
- The five sources of hard prerequisites, and the story-key filter on card tokens and `dependency` rulings (`selection.py:353-383`).
- `ruling add` accepts any value that is non-empty after stripping (`rulings.py:208-221`).
- 20 reasons in total: 15 out and 5 in. All appear in the table, each beside one rule.

Rules 1 to 16:
- Order and wording of rules 1 to 14 match `first_rules`. This includes:
  - the include shortcut at rule 3, and what it skips;
  - the fit tiers at rule 14;
  - the "exactly three parts" question format at rule 12;
  - the `close-candidate` and `stale` split at rule 9.
- Rule 7: the evidence list (assignees, snapshot pull-request authors, branch text before the first slash with the conventional-prefix filter), the case-insensitive comparison, and "no current snapshot gives no authors".
- Rule 8: the child state comes from `keys.tsv`, replaced by the live read, and a child in neither file does not count. The MAP-2 remark is correct (`mapcheck.py:59`: a missing key defaults to `open`).
- Rule 15: the `people_access` merge matches `effective_access`. `intake.py:410-450` writes only write, read, none or unknown, and `live.py` does not write it. The `person` ruling narrows candidates.
- Rule 16: the exception for owner-added and carried-over, and the detail naming the last prerequisite in plain string order (`selection.py:244-259`).
- The guarantees list matches `check()` (`selection.py:263-279`).

Rulings paragraph:
- Approver-only, approver-or-cited and session classes (`vocabulary.json:27-55`). Exit 4 for a missing quote on the six approver-or-cited kinds (`rulings.py:255-259`).
- `person` is not in the wave-5 list, `answer` is, and selection reads no `answer` value.
- The `move` path:
  - `iteration_moves` requires the latest ruling to be a move whose value is not a person id.
  - `build` and `move_rows` require the Iteration write on and the issue open in the live read.
  - A `board-add` row comes first and is a re-read when the issue is already on the board.
  - The only other write over a set value is `assignee-remove`, plus Status over `Backlog` (`writeplan.py:409`).

Ends when and Stops:
- "Ends when": a failed accounting prints `problems` and `first`, and the full list goes into the receipt's `errors`.
- `E-ITER-RUN-LOCKED` (exit 4). `E-ITER-OVERWRITE-REFUSED` only through a recorded stop (`state.py:696` is the only place that sets it; `select` registers no `writes`).
- `E-ITER-RUN-NOT-FOUND` (exit 2) for the cases the text lists. `E-ITER-CONFIG-INVALID` (exit 2).
- The usage stops (exit 2), including `--rebuild` and an empty `--run`. They happen before the run folder is opened. `--help` exits 0 with no `ITERPLAN` line.
- Table and key errors give exit 1 with code `E-ITER-USAGE`. The `ongoing.tsv` key is parsed only when a snapshot exists (`selection.py:308`).
- The unhandled-error list: a missing `manifest.tsv`/`keys.tsv`, non-JSON `facts.json`/`state.json`/`run.lock`, and a bad snapshot JSON file. The card-ruling `KeyError` at `FIT_TIER[fit]`.
- A logging failure: `could not log the verb`, with exit code `result.exit_code or 1`.

**Not verified**

- The snapshot's JSON files are read from `base / n` with no check (`snapshot.py:393`). I confirmed that. I did not read the other code that touches the snapshot folder.
- "the plan tells its owner to start it after the prerequisite" (guarantees list). I confirmed the `after <prereq>` detail in `selection.tsv`. I did not read `workmap.py` or `planrecord.py`, so I could not check the plan text.
- "writes the Iteration ... at `apply`, by hand". I confirmed the planned row (route `manual`) in `writeplan.py`. I did not read `apply.py`.
- "gate G6" appears only in `SKILL.md:95`, not in the code I read.
- `cards.parse_cards`: whether it can fail on a malformed card. The text itself says other card failures are not stated.

Files read:
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md`
- `.../scripts/lib/selection.py`, `rulings.py`, `writeplan.py`, `state.py`, `config.py`, `tables.py`, `keys.py`
- `.../scripts/iterplan.py`
- `.../data/vocabulary.json`

Also read to check the text's claims about them:
- `.../scripts/lib/mapcheck.py` (lines 1-70)
- `.../scripts/lib/intake.py` (lines 408-458)
- `.../scripts/lib/snapshot.py` (`load_current`)
- `.../scripts/lib/themes.py` (the `parse_*` functions)
- `.../data/tsv-schemas.json` (grep only)

I did not read `.dev/` or `tests/`.
