sha256 of the file the reader was given: 93f48bab5ed51054a23d18a7212697ee0b7f6899d26bc6bbf77399136aead105
reader prompt: ./artifacts/reader-prompts/select-read-12.md

I found one real disagreement, an omission in the Stops section. I also found three wording notes. Everything else in the text matched the code.

## Disagreements

**1. O (COMPLETE-CLAIMING): the list of paths that `select` opens by name and checks (Stops section).**

- **Text:** "a path that `select` opens by name in the run (`state.json`, `config.lock.json`, `facts.json`, a table, `plan/buckets.md`, the `cards` folder, the `snapshot/current` file and the snapshot folder it names) and that resolves outside the run folder (a link that leaves it) are each `E-ITER-RUN-NOT-FOUND` (exit 2)". The parenthesis reads as the whole set.
- **Code:** the same check, `Run.p` to `safe_join`, state.py:55-67 and 84-85, raises `E-ITER-RUN-NOT-FOUND` with exit 2 for these paths too. None of them is in the list.
  - **`run.lock`:** read by `lock_holder` at state.py:175, called from `hold` at state.py:181 on every `select` call.
  - **`record.md`:** read by `record_text` at state.py:609, called from `ends_4` at state.py:813.
  - **`plan/links/slices.tsv`:** opened by `ends_4` at state.py:818.
  - **The `receipts` folder:** opened by `state.receipts` at state.py:533, called from `latest` and `_ok` in `ends_4`.
- **Contradiction:** the next sentence says "the receipts are read without that check". Only the receipt files found inside the folder are read unchecked (state.py:533). The folder itself goes through `run.p`, so it is checked. The text lists the `cards` folder as checked and the card files inside as unchecked, but it does not treat the receipts folder the same way.
- **Effect:** a `run.lock` or `record.md` that is a link leaving the run folder gives exit 2 `E-ITER-RUN-NOT-FOUND`. A reader of the list would not expect that.

## Notes (N)

- **Argument abbreviations.** "an option `select` does not have (it takes only `--run` and `--session`...)": `_Parser` is built without `allow_abbrev=False` (iterplan.py:176, 246), so argparse accepts a unique prefix such as `--ru` or `--sess`. The text does not say so. It changes nothing for the examples the text gives.
- **"no card" includes closed issues.** The "an issue has no card" refusal tests every row of `inp.rows`. That includes closed issues, because `load_inputs` keeps every manifest key that `keys.tsv` knows (selection.py:325-327; iterplan.py:1506). The text only says "an issue".
- **The ITERPLAN line.** "prints the number of problems and the first one" is correct (iterplan.py:1520). The text does not give the field names `problems=` and `first=`. This is wording only.

## What held (compared, no disagreement)

- **Opening paragraph, line 3**
  - Wave 4 refusal and "no card" refusal both exit 1 with no code (iterplan.py:1496-1513).
  - A refusal writes no `selection.tsv` but still gets a record line and a receipt with status `failed`. The wave is carried only for exit 0 or 1 (iterplan.py:278-306).
  - Exit 2 and exit 4 receipts have no wave, and an exit 4 lock refusal writes nothing.
  - `ends_5` uses the latest `select` receipt with wave 5 plus the file check (state.py:830-831, 536-541).
- **Facts paragraph, line 5**
  - The file list matches `load_inputs` (selection.py:322-401).
  - Live state and board value replace the snapshot's (selection.py:342-347).
  - The hard prerequisite sources match: open blocked-by rows, card `hard-depends-on`, `buckets.md` hard edges, hard `link-dependencies.tsv` rows and `dependency` rulings (selection.py:353-383).
  - The story-key form test uses `KEY.fullmatch`, so other forms are silently dropped.
  - `ruling add` requires a non-empty `dependency` value (rulings.py:219-221).
  - The `select_reasons_in` and `select_reasons_out` lists (5 and 15 entries) map one to one onto the table's reasons.
- **Rules 1 to 14**
  - The order, conditions and reason names match selection.py:151-208.
  - The line 9 claims about rules 1 to 14 hold (rule 8 reads sub-issue state, none reads another issue's selection result).
  - Rule 3's skip list holds. The latest-ruling logic matches.
  - Rule 7: evidence sources, case-insensitive compare, "outside the team and no active person", the no-snapshot case, the slash and prefix handling, and the `closes|names` regex all match (selection.py:59-69, 173-183, 299-319).
  - Rule 8: the child's state comes from `keys.tsv` with the live row overriding, and a child in neither file is not counted as open (selection.py:337-352).
  - The MAP-2 remark holds (mapcheck.py:59; keys read at workmap.py:611).
  - Rule 12: exactly three bar-separated parts (selection.py:100-110).
  - Rule 13: size L or XL (selection.py:30).
  - Rule 14: the fit-to-reason mapping (selection.py:24-28).
- **Rules 15 and 16**
  - Rule 15: the candidate filter, the stricter-of rule, and the live value being unknown or missing leaving the config value. `intake.people_access` writes only write, read, none or unknown (intake.py:410-450).
  - `facts.json` is written only by intake, and `live.py` has no `people_access`.
  - Rule 15: an absent repository counts as none (selection.py:115), and a `person` ruling leaves only that person (selection.py:131-135).
  - Rule 16: the prerequisite must be a selection row that is out and not closed (selection.py:244-250). The exception for owner-added and carried-over keeps the issue in, and the detail names the last prerequisite in plain string sort order (selection.py:251-256).
  - The loop repeats until nothing changes, and rules 15 and 16 act only on issues that are still in.
- **Guarantees**
  - The accounting checks match `check` (selection.py:263-279).
  - The exit 1 output with `problems` and `first`, and the receipt `errors` list, match (iterplan.py:1516-1522).
- **Rulings section**
  - The approver-only, approver-or-cited and session kind groups match vocabulary.json:27-55.
  - The exit 4 for a missing approver quote holds (rulings.py:250-259).
  - `person` appears under wave 6 only and `answer` under wave 5 (vocabulary.json:382-411). `select` reads no `answer` value.
  - `iteration_moves`: the latest of exclude, move and include is a `move` with a non-empty value that is not a person id (selection.py:80-89).
  - The writeplan move rows hold. The Iteration write needs the config switch on and the issue open in the live read, and `board-add` comes first or as a re-read (writeplan.py:483-522, 556-558).
  - The Status `Backlog` rule holds (writeplan.py:409). The `assignee-remove` rows are the other write over a set value (writeplan.py:282-299).
- **Stops (everything except finding 1)**
  - `E-ITER-RUN-LOCKED`, and `E-ITER-OVERWRITE-REFUSED` only through an existing stop. `select` registers no `writes` (iterplan.py:1534), and the only stop writer is `check_install` (state.py:696).
  - `--rebuild` is not an option of `select`.
  - `E-ITER-USAGE` exit 2 for usage errors, raised before the run is opened. `--help` exits 0 with no ITERPLAN line.
  - The config errors: a missing or non-JSON `config.lock.json` gives `E-ITER-RUN-NOT-FOUND`, and one that fails the rules gives `E-ITER-CONFIG-INVALID` (iterplan.py:190-204).
  - A missing `facts.json` gives exit 2.
  - Table and key errors (`TablesError` and `KeysError`, exit 1, no code) become `E-ITER-USAGE` (iterplan.py:309-317). The manifest key and the ongoing key checks hold (the ongoing check only with a snapshot). The other tables' malformed keys are ignored.
  - Uncaught Python errors: a missing `manifest.tsv` or `keys.tsv`, non-JSON `facts.json`, `state.json` or `run.lock`, and a missing or non-JSON snapshot file (snapshot.py:383-396). So is a `KeyError` at rule 14 from an unmapped `iteration-fit`, which a `card` ruling can cause (rulings.py:190-193).
  - The stderr line and the `exit_code or 1` return hold (iterplan.py:417-422).
- **Ends when:** the exit 0 and file condition holds (state.py:830).

## Not verified

- **Files outside my reading list.** I did not read links.py (`links_repeat_safe`), the review ledger code (`ledger_gate`), or the `ongoing` verb. Wave 4's end check calls the first two, so they may open more checked paths and enlarge finding 1. I did not check how `ongoing.tsv` fills `branches` and `pull_requests`.
- **Read only in part:** intake.py, snapshot.py, live.py, workmap.py, cards.py and themes.py. I read only the parts the text names.
- **"gate G6":** I confirmed only that `SKILL.md` line 95 uses the same label. I did not check what the label means.

I left out `tests/`, `.dev/` and the design documents, as instructed.

Not checked: the other skill refs and how `apply` runs the move rows.
