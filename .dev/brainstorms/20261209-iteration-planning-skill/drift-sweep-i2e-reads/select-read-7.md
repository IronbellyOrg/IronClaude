sha256 of the file the reader was given: 2f51ac5d4d11e74b5e6e822de686046ecc2874b9fe96f2240f7ae6e031a55ea9
reader prompt: ./artifacts/reader-prompts/select-read-7.md

I found one omission (O) and two wording-only notes. I found no place where the text states something the code contradicts.

All code paths below are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/`. The text is `.../sc-iteration-plan-protocol/refs/select.md`.

## Disagreements (A and O)

**O-1. Status write on `Backlog` (line 39).**
- Text: "the Status is also written when it holds `Backlog`, which the code counts as not set."
- Code: `lib/writeplan.py:409` gives the Status piece `writable=("", "Backlog")`, so the "counts as not set" part is true. The Status row only exists under three more conditions, and the text does not state them:
  - The story's route must be `watcher`. For any other route, `story_rows` returns early at `writeplan.py:357-358`.
  - The story must not already be approved. If `live["approved"]` is set, it returns early at `writeplan.py:359-366`.
  - The `status` write must be on in the config (`writeplan.py:411`, `stat_rows = [stat_row] if on("status") else []`).
- Why it counts as an omission: the sentence reads as an unconditional rule. It sits in the `move` paragraph, so it does not change any `select` decision.
- Grade: **Medium**, not blocking. Only wave 10 behaviour depends on it.

## Notes (N)

**N-1. Rule 9 overlap (line 21).**
- Text: "`close-candidate` for the first, `stale` for the second".
- Code: `lib/selection.py:189-192` tests the close-candidate group first. A card with iteration-fit `stale` and still-relevant `already-done` gets `close-candidate`.
- The "first match wins" sentence in line 5 covers this. The row does not say it.

**N-2. Line 3 wave-end test.**
- Text: "the latest receipt of the verb that carries wave 5 ... decides whether the wave has ended."
- Code: `lib/state.py:830-831` also requires `plan/selection.tsv` to exist.
- Line 43 states the file requirement, so this is wording only.

## What held (compared and found equal)

**Opening, line 3 (`iterplan.py:1493-1531`, `iterplan.py:281-306`, `lib/state.py:830-831`):**
- Exit 1 when wave 4 has not ended and when an issue has no card.
- A failed accounting writes no `selection.tsv` but still adds a record line and a `failed` receipt.
- Only exit 0 or 1 carries wave 5 in the receipt.
- Exit 4 from a lock refusal writes nothing.

**Facts list, line 5 (`selection.py:322-401`):**
- Every file named is read and none is missing from the list. The live read's state and board value replace the snapshot's, and a not-on-board or no-iteration value removes the iteration.
- Rule 16's hard prerequisites are the open blocked-by links, the cards' `hard-depends-on`, `buckets.md` hard edges, hard rows of `link-dependencies.tsv`, and `dependency` rulings.
- A card token or ruling value only counts if it matches the story-key form, and others are silently ignored.
- `ruling add` accepts any non-empty `dependency` value (`rulings.py:197-221`).
- The closed reason lists have 15 out reasons and 5 in reasons, matching the table (`vocabulary.json:197-220`).

**Rules 1 to 14 (`selection.py:151-208`):**
- Rules 1 to 14 in the order given, including:
  - rule 2's "latest of exclude, move, include" and rule 3's early return;
  - rule 4's "neither ending nor target" test and rule 5's ending-iteration test;
  - rule 6's milestone-and-no-iteration test;
  - rule 7's evidence sources, its case-insensitive compare, and its "any outsider and no active person" test;
  - rule 7's branch prefix list and the `closes:`/`names:` pull-request regex;
  - rule 8's `state == "open"` child test with live replacement, and the umbrella-real-work override;
  - rules 9 to 13, including the three-part question line and the fit mapping in rule 14.
- Rule 3's list of skipped rules matches rules 4 to 14. Rule 8 is the only one of 1 to 14 that reads other issues' state, and none reads another issue's selection result.

**Rules 15 and 16 (`selection.py:113-148`, `selection.py:211-260`):**
- Rule 15's filter holds as written. Live access is the stricter of the two values, and an unknown or missing live value leaves the config value. An absent repository counts as `none`, and a `person` ruling leaves only the person it names.
- The live access values in facts are only write, read, none or unknown (`lib/intake.py:431-439`), so the "unknown or missing" wording is complete.
- Rule 16's prerequisite conditions hold: the prerequisite is a selection row that is out and not closed.
- The owner-added and carried-over exception holds. Its detail names the last qualifying prerequisite in plain string order, so `X-10` comes before `X-9`.
- Rules 15 and 16 act only on issues still in, and the loop repeats until nothing changes.

**Guarantees (`selection.py:263-279`):** all four guarantees match.

**Rulings section (`rulings.py`, `vocabulary.json:27-55,382-411`):**
- The approver-only and approver-or-cited lists match.
- `select` reads `include`, `move`, `exclude`, `umbrella-real-work`, `gate`, `card`, `person` and `dependency`, and reads nothing from `answer`.
- `person` is listed under wave 6 only, so it does not mark wave 5 stale. `answer` is listed under wave 5.
- Exit 4 for a missing approver quote applies to the six listed kinds (`rulings.py:250-259`).
- `iteration_moves` matches the `move` description (`selection.py:80-89`). The `board-add` row is written first, as a re-read when already on the board, and the issue must be open in the live read (`writeplan.py:483-522`, `writeplan.py:547-557`).
- The only writes over a set value are the `move` Iteration row, the `assignee-remove` row, and the Status `Backlog` case.

**Ends when and Stops (`iterplan.py`, `state.py`, `tables.py`, `keys.py`, `config.py`, `snapshot.py`):**
- Ends when: failed accounting prints `problems=` and `first=`, and all problems go in the receipt's `errors`.
- Stops, lock and overwrite: `E-ITER-RUN-LOCKED` is exit 4. `E-ITER-OVERWRITE-REFUSED` can only come from an existing stop, since `select` registers no output files and only `check_install` sets a stop.
- Stops, usage and not-found: a missing `--run` is `E-ITER-USAGE` (exit 2). A missing run folder, `state.json`, `config.lock.json`, bad-JSON `config.lock.json` or missing `facts.json` is `E-ITER-RUN-NOT-FOUND` (exit 2). A config that parses but breaks the rules is `E-ITER-CONFIG-INVALID` (exit 2). `ConfigError` is not a `ValueError`, so it is not swallowed.
- Table and key errors: they carry no code, so they print `E-ITER-USAGE` with exit 1. Only manifest keys are parsed, and ongoing keys only when a current snapshot exists (`selection.py:308`). A malformed key in other tables is never parsed.
- Uncrashed paths: a missing `manifest.tsv` or `keys.tsv`, non-JSON `facts.json`, and a missing or non-JSON snapshot `issues.json`, `pulls.json` or `board.json` are all uncaught. A bad `iteration-fit` at rule 14 is also uncaught (`FIT_TIER[fit]` raises `KeyError`). The `card` ruling check only looks at the field name (`rulings.py:190-193`).

**MAP-2 comparison in rule 8:** `mapcheck.py:59` defaults a story that `keys.tsv` lacks to `"open"`. That input is `keys.tsv` alone (`workmap.py:611`), with no live replacement. Rule 8 uses the live-replaced state and counts a child that neither file holds as not open.

## Not verified

- Whether `apply` really performs the `move` Iteration write. `apply.py` was not read. The `writeplan.py` row is route `manual`.
- Line 35's claim that "the plan tells its owner to start it after the prerequisite". Only the `after <key>` detail was checked.
- `map.md`'s own wording of MAP-2. I read only the code.
- `links_repeat_safe` and `ledger_gate`, called through `state.ends_4`. `lib/links.py` was not read, so other failures there are not covered by "a malformed key in the other tables ... is ignored".
- `cards.parse_cards`, `themes.parse_themes` and `themes.parse_dependencies`. The text's "no other failure of reading a card or `buckets.md` is stated here" is left unchecked.
- The wording "gate G6". It appears in `SKILL.md:95`, so the text and that file are consistent, but I did not read the gate's own code.
