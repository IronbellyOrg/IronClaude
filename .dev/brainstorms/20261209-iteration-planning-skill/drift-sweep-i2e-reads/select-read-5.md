sha256 of the file the reader was given: 895902ca2f7ccef827c0ef422cd3cf9f97a8eb3295532bb11dee887a968f154e
reader prompt: ./artifacts/reader-prompts/select-read-5.md

**Reader report on `refs/select.md`**

Abbreviations: S = `scripts/lib/selection.py`, R = `scripts/lib/rulings.py`, W = `scripts/lib/writeplan.py`, ST = `scripts/lib/state.py`, I = `scripts/iterplan.py`, V = `data/vocabulary.json`. All paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`.

## Disagreements (A and O)

No A findings. I found one O.

**O1 (Medium, not COMPLETE-CLAIMING).** The text is the last sentence group of "Stops": "A missing `manifest.tsv` or `keys.tsv`, and a `facts.json` that is not valid JSON, are not caught by the driver: the call ends in a Python error with no `ITERPLAN` line and no receipt. Any other failure of reading a card or `buckets.md` is not stated here."
- The list of uncaught Python errors omits one reachable case. A `card` ruling can set `iteration-fit` to a value outside `card_fit`.
- `ruling add` does not check a card ruling's value. `R:190-193` checks only that the field name is in `card_fields`.
- `S:288-296` (`apply_card_rulings`) copies the value into the card unchecked.
- If no earlier rule matches, `S:208` runs `FIT_TIER[fit]`. A value outside `ready`, `needs-dependency` and `needs-decision` raises `KeyError`.
- `KeyError` is not in `KNOWN_ERRORS` (`I:61-71`). The `try` at `I:387-407` catches only `UsageError` and `KNOWN_ERRORS`, so the call ends in a traceback with no `ITERPLAN` line and no receipt.
- The closing disclaimer limits itself to "failure of reading a card or `buckets.md`", and this is not a reading failure.
- Affected action: someone diagnosing a crash of `select` after recording a `card` ruling.

## Notes (N)

- **N1.** Line 3: the latest receipt "decides whether the wave has ended". `ST:830-831` (`ends_5`) also requires `plan/selection.tsv` to exist. The "Ends when" section states the file, so this is the same rule split across two places.
- **N2.** Row 16: "its detail says it starts after the prerequisite". The detail is the text `after <prereq>` (`S:255`). Wording only.
- **N3.** Line 39: a `move` ruling counts as an iteration move when "its value is not a person id". `S:87` also requires a non-empty value. `R:194-196` already forces a non-empty value at `ruling add`, so no reader would act differently.

## What held (compared and equal)

**Line 3 and the receipt logic**
- Exit 1 when wave 4 has not ended (`I:1496-1504`), when an issue has no card (`I:1506-1513`), and on a failed accounting (`I:1517-1522`).
- None of the three writes `plan/selection.tsv` (`I:1523-1524` comes after them).
- Each still adds a record line and a receipt with status `failed` (`I:278`, `I:281-306`).
- A receipt carries its wave only for exit 0 or 1 (`I:291`).
- `state.latest(run, "select", 5)` therefore skips exit 2 and exit 4 calls (`ST:536-541`, `ST:766-768`).

**Line 5 (inputs)**
- Every file in the list is read in `load_inputs` (`S:322-401`), and nothing else is read.
- The live read replaces the board iteration and the state (`S:342-347`).
- The sources of hard prerequisites are the four tables plus `dependency` rulings (`S:353-383`).
- The story-key form is `KEY.fullmatch` (`S:31`, `S:357`, `S:382`).
- `ruling add` accepts any non-empty `dependency` value (`R:197-221`).
- The reason lists match `select_reasons_in` and `select_reasons_out` (V:197-220), and each reason has exactly one rule.

**Lines 7-9 (rule structure)**
- Rules 1 to 14 run in the stated order (`S:151-208`).
- Rules 15 and 16 loop to a fixpoint (`S:232-259`).
- Rule 8 reads only the state of children.

**The 16 rule rows**
- Rules 1, 2 and 3: `S:155-165`. This includes the include-before-rule-4 order, the skip of rules 4 to 14, and the rule 15 and 16 behaviour for an owner-added issue.
- Rules 4, 5 and 6: `S:166-172`.
- Rule 7: `S:173-183`. This includes the evidence sources (`S:59-69`, `S:299-319`), the lower-cased comparison, the "outside the team" test against all people, and "no active person". The prefix list is `branch_kind_prefixes` (V:148-158).
- Rule 8: `S:184-187`, with children from `S:349-352`.
- Rules 9 to 13: `S:188-207`, including the first-match order of close-candidate and stale, the gate head taken before the colon, and the three-part question lines (`S:100-110`).
- Rule 14: the `FIT_TIER` mapping (`S:24-28`, `S:208`).
- Rule 15: `S:113-148`. This includes the stricter-of-two access test (`S:113-119`), the missing-repository case giving `none`, the capability test and the `person` ruling filter.
- Rule 16: `S:244-259`. This includes the closed and not-a-row skips, the owner-added and carried-over exception, and the sorted string order for the detail.

**"What the verb guarantees"**
- All four bullets match `check` (`S:263-279`) and `decide`.
- A live access value cannot fall outside `write`, `read`, `none` and `unknown`, because `intake.people_access` normalises it (`lib/intake.py:410-450`). So "unknown or missing leaves the config value" is complete.

**Rulings section**
- The approver-only, approver-or-cited and session sets match V:27-55.
- `answer` is read nowhere in `selection.py`.
- `person` is listed under wave 6 only (V:393-396).
- `answer`, `include`, `exclude`, `move`, `umbrella-real-work`, `gate`, `dependency` and `card` are listed under wave 5 (V:383-392).
- The approver-quote exit 4 covers exactly the six kinds named (`R:250-259`).
- The `move` description matches `S:80-89`, `W:483-522` and `W:551-558`.
- The `board-add` re-read, the iteration write switch and the open-in-live-read test also match.
- The "two writes over a set value" claim matches `W:200-217`, `W:266-271`, `W:277-300` and `W:399-410`.

**Ends when and Stops**
- A failed accounting prints `problems` and `first` and puts all problems in the receipt `errors` (`I:1517-1522`).
- `E-ITER-RUN-LOCKED` has exit 4 for both no lock and another session (`ST:179-192`).
- `E-ITER-OVERWRITE-REFUSED` can come only from a stop already recorded. `select` is registered with no `writes` (`I:1534`), and the only code that sets `stopped` is `ST:696`.
- `E-ITER-RULING-INVALID` comes from `ruling add` (`R:53-62`).
- `E-ITER-RUN-NOT-FOUND` with exit 2 covers a missing run folder or `state.json` (`ST:109-116`), a missing or non-JSON `config.lock.json` (`I:190-204`), and a missing `facts.json` (`I:647-653`).
- `E-ITER-CONFIG-INVALID` with exit 2 comes from `ConfigError` (`config.py:101-102`), which is not a `ValueError`.
- A missing `--run` gives `E-ITER-USAGE` with exit 2 (`I:390-392`).
- Table and key errors have `exit_code = 1` and no `code`, so they surface as `E-ITER-USAGE` with exit 1 (`tables.py:20-24`, `keys.py:16-22`, `I:309-317`).
- The `manifest.tsv` key check is `sorted(..., key=parse_key)` (`S:326`).
- The `ongoing.tsv` key check runs only when a snapshot exists (`S:308`).
- Malformed keys in the other tables are never parsed.
- A missing `manifest.tsv` or `keys.tsv` raises `FileNotFoundError` (`S:323-324`), which is uncaught.
- A `facts.json` that is not valid JSON (`I:653`) is also uncaught.

## Not verified

- The ref name `map.md` and the claim that MAP-2 treats a story absent from `keys.tsv` as open. `mapcheck.py:59` does `inp.keys.get(k, {}).get("state", "open")`, which matches. I did not read `workmap.py`, so I did not confirm that `inp.keys` is `keys.tsv`.
- "gate G6, selection accounting". A search of the skill's `.py` and `.json` files found no "G6" or "selection accounting". The label may live in a design document, which I was told not to open.
- "the plan tells its owner to start it after the prerequisite". Only the `after <prereq>` detail (`S:255`) is in the files I read. How the plan text uses it is in code I did not read.
- "each matching branch name" and "closing or naming" in rule 7. Only the consumers are verified: the `branches` column split on commas (`S:65`) and the `(?:closes|names):(\d+)` regex (`S:306`). How `ongoing.tsv` is built (`snapshot.ongoing_rows`) is code I did not read.
- "at `apply`, by hand" in the `move` paragraph. `W:503` and `W:520` set the route of a move row to `manual`. I could not tie that to the phrase "by hand".

## Not read

- `.dev/`, `tests/` and any design or planning document.
- `refs/map.md`.
- `workmap.py`, `planrecord.py`, `snapshot.py`, `themes.py` and `cards.py` beyond a search for the function names.
- `live.py`, so the constants `NOT_ON_BOARD` and `NO_ITERATION` are unchecked beyond how they are used.
- `data/tsv-schemas.json` outside the `selection.tsv` entry.
