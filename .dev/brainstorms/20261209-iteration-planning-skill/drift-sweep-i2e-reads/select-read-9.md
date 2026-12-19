sha256 of the file the reader was given: 292e128a9b7fa796b6477049c0831fb1dc8ed2f22ec60a10358de6fec8ae07a9
reader prompt: ./artifacts/reader-prompts/select-read-9.md

**Reading result: select.md matches the code except in one place.** The access description in rule 15 and in the guarantees section names the wrong source. I found no omission that a reader would act on.

## Disagreements (A and O)

**A-1. "live read" for write access names the wrong source.**
- Text, rule 15: "write access to the issue's repository (the stricter of the config and the live read; a live read that is unknown or missing leaves the config value ...)".
- Text, guarantees bullet 3: "the live read can lower write access".
- Code: `selection.py:399` sets `live_access=facts.get("people_access") or {}`. `selection.py:113-119` (`effective_access`) reads that dict.
- `people_access` is written only by `intake.py:410-413, 522, 568` into `facts.json`. Nothing else in `scripts/` sets it.
- The text uses "live read" for the `live` verb's output, `live/plan-facts.tsv`. Line 5 says "When a live read exists, its state and board iteration of an issue replace the snapshot's". Rule 8 says "replaced by the one in `live/plan-facts.tsv` when the live read has the child".
- Rules 1, 4, 6 and 8 read `live/plan-facts.tsv`. The access comparison in rule 15 reads `facts.json`, which intake made, and the `live` verb does not change it.
- A reader would take "live read" in rule 15 to be the same thing line 5 defines. They would then expect a later `live` run to lower write access, and it does not.
- The code for "unknown or missing leaves the config value" is right (`selection.py:117-119`). Only the source name is wrong.

## Omissions (O)

None that I could verify as changing a condition a reader would act on.

## Notes (N)

- **N-1, line 3.** "the latest receipt of the verb that carries wave 5 ... decides whether the wave has ended" omits the second condition, that `plan/selection.tsv` exists (`state.py:830-831`, `ends_5`). The "Ends when" section states it, so nothing is lost.
- **N-2, line 3.** "every open in-scope issue" is not what the rows are. Rows are every manifest key that `keys.tsv` knows, closed ones included (`selection.py:325-327`, rule 1). The guarantees section states this correctly.
- **N-3, rule 12.** The code strips a leading `- ` from the line before splitting on `|` (`selection.py:107`). The text says only "exactly three parts separated by a vertical bar".

## What held

- **Line 3, refusals.**
  - Wave 4 not ended and a missing card both return exit 1 with no code (`iterplan.py:1496-1513`).
  - A refusal or failed accounting writes no `selection.tsv` (`iterplan.py:1523`).
  - Exit 0 or 1 writes a record line and a receipt that carries the wave. A receipt from exit 2 or 4 carries none (`iterplan.py:281-306`; `state.py:536-541`).
  - Exit 1 maps to receipt status "failed" (`iterplan.py:278`).
- **Line 5, inputs and hard prerequisites.**
  - The input files listed match what `load_inputs` reads (`selection.py:322-401`). The live read replaces state and board iteration, and removes the board entry for "(not on the board)" and "(no iteration)".
  - The five hard-prerequisite sources match `selection.py:353-383`, including `blocker_state == "open"` and `kind == "hard"`.
  - `KEY` filters only the card tokens and the `dependency` ruling value (`selection.py:31, 357, 382`). `ruling add` requires only a non-empty value and a story-key key (`rulings.py:120-124, 197-221`).
  - The closed reason lists match `vocabulary.json:197-220`.
- **Rules 1 to 14.**
  - Rules 1 to 3 match `selection.py:155-165`. An include returns before rule 4, and the skipped-rule list is right.
  - Rules 4 to 6 match `selection.py:166-172`.
  - Rule 7:
    - `picked-up`, a login outside the team and no active login all match `selection.py:173-183`.
    - Letter-case-insensitive comparison matches.
    - The evidence sources match `selection.py:59-69, 299-319`.
    - The branch prefix list matches `vocabulary.json:148-158`.
    - The `closes:`/`names:` format matches `snapshot.py:479-482`.
  - Rule 8:
    - A child counts only when its state is exactly `open` (`selection.py:349-352, 184-187`).
    - A child held by neither file is not counted.
    - Any in-force `umbrella-real-work` ruling lifts the rule.
    - MAP-2 reads a story that `keys.tsv` does not hold as open (`mapcheck.py:59`).
  - Rules 9 to 13 match `selection.py:188-207`. Rule 9 checks `close-candidate` first and `stale` second, and `questions()` gives the three-part split (`selection.py:100-110`).
  - Rule 14 maps fit to reason as the text lists them (`selection.py:24-28, 208`).
- **Rules 15 and 16.**
  - Rule 15:
    - The filter conditions match `selection.py:122-148`, including "a repository not in the access map counts as none" and a `person` ruling leaving only the person it names.
    - The "stricter of" comparison matches `selection.py:113-119`; only the source name is wrong (A-1).
  - Rule 16:
    - The conditions match `selection.py:244-259`.
    - The prerequisite is skipped when it is not a row, not out, or its state is closed.
    - The owner-added/carried-over exception sets the detail to "after X".
    - `sorted()` is plain string order, so `X-10` comes before `X-9`.
  - Both rules act only on issues still in, and repeat until nothing changes (`selection.py:233-259`).
- **Guarantees.** Each bullet matches `selection.py:263-279`.
- **Rulings.**
  - Approver-only, approver-or-cited and session lists match `vocabulary.json:27-55`.
  - Exit 4 for a missing quote matches `rulings.py:253-259`.
  - By-wave staleness matches `vocabulary.json:382-411`: `person` is under wave 6 only, and `answer` is under wave 5 and unread by `select`.
  - `iteration_moves` matches `selection.py:80-89`.
  - The move rows match `writeplan.py:483-522, 547-558`. The Iteration write is gated on `writes.iteration` and the issue being open in the live read, and `board-add` is planned first as a re-read when already on the board.
  - Status counts `Backlog` as writable (`writeplan.py:409`), and the move row and the ruled `assignee-remove` are the two writes over a set value (`writeplan.py:266-268, 282-300`).
  - The card ruling's value is unchecked (`rulings.py:190-193`).
- **Ends when and Stops.**
  - The exit 0 plus `selection.tsv` condition matches `state.py:830-831`.
  - The failed-accounting output matches `iterplan.py:1517-1522`.
  - `E-ITER-RUN-LOCKED` matches `state.py:179-192`.
  - `E-ITER-OVERWRITE-REFUSED` is stored only by `check_install` (`state.py:696`), and `select` registers no `writes` (`iterplan.py:1534`).
  - The `E-ITER-RUN-NOT-FOUND` cases (exit 2) match `state.py:109-112` and `iterplan.py:190-204, 647-653`. A config that parses but fails validation is `E-ITER-CONFIG-INVALID` (exit 2, `config.py:101-102`).
  - A missing `--run` is `E-ITER-USAGE` (exit 2, `iterplan.py:391-392`).
  - Table and key errors get exit 1 and `E-ITER-USAGE` (`tables.py:20-25`, `keys.py:16-22`, `iterplan.py:309-317`). The `manifest.tsv` and `ongoing.tsv` key cases match `selection.py:326, 308`.
  - A missing `manifest.tsv` or `keys.tsv` raises a Python error (`selection.py:323-324`). `facts.json` that is not JSON, and a current snapshot with a missing `issues.json`, `pulls.json` or `board.json`, are uncaught as well (`iterplan.py:653`; `snapshot.py:383-396`).
  - `FIT_TIER[fit]` at `selection.py:208` is an uncaught `KeyError` for an invalid fit.

## Not verified

- **Unread code.** I did not read the following, so these claims were not checked:
  - `workmap.py`, which builds `inp.keys` for MAP-2. Only the `.get(k, {}).get("state", "open")` default at `mapcheck.py:59` was checked.
  - `apply` and `planrecord`, so I could not check "by hand" for the Iteration write, or "the plan tells its owner to start it after the prerequisite".
  - `live.py` and the `plan-facts.tsv` schema beyond the two constants. I assumed the `board_value` and `state` columns.
  - `themes.parse_dependencies` beyond the first branch, and the closed-list schemas for tables other than those seen.
- **Wave-4 gating.** Table and key failures, and the Python-error cases for missing tables, happen only after the wave-4 check passes (`iterplan.py:1496`). The text is silent on that ordering. I left it unreported because it changes no stated condition.
- **Other card fields.** Other required card fields missing would also raise a `KeyError` (`selection.py:216-227`). The text's closing sentence, "No other failure of reading a card ... is stated here", already covers this.
