sha256 of the file the reader was given: ca80a35aa50d545e3a1682e15fbcd85434b2ce4834122196eb6a87521baca38d
reader prompt: ./artifacts/reader-prompts/select-read-8.md

I found one disagreement (an omission) and four wording-only notes. Everything else I compared matched the code.

All paths below are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`. In the code references, `writeplan.py` means `scripts/lib/writeplan.py`.

## Disagreements (A and O)

**O-1, COMPLETE-CLAIMING. The Status write conditions in "Rulings that change it" are incomplete.**

- Text: "the Status is also written when it holds `Backlog`, which the code counts as not set, but only for a story with the watcher route that is not already approved and only when the `status` write is on in the config."
- Code, `writeplan.py:357-366`: `if route != "watcher": return rows`, then `if live["approved"]: return rows`. The comment there says the test also covers "an approval that cannot be read". `live["approved"]` is truthy for `unknown` as well as for approved.
- So a story whose approval cannot be read also gets no Status row. The text's "not already approved" reads as if only an approved story is excluded.
- Code, `writeplan.py:552-555` (`build`): `story_rows` is called only when `inp.live[key]["state"] == "open"` and the key is not in `moves`. A story that is closed in the live read gets no Status row either.
- The text says "only", so a reader would take its three conditions as the whole rule.
- Grade: Medium. It changes what a reader predicts for the Status write.

## Notes (N)

- **N-1.** Line 3 says "It puts every open in-scope issue in or out". The bullet "In plus out equals all" and the code (`selection.py:325-327`, `:155-156`) give a row to every manifest issue that `keys.tsv` knows, closed ones included (reason `closed`). The two statements are worded differently; no action depends on it.
- **N-2.** The guarantees bullet says "a row that breaks one of these fails the accounting", with "a second pass changes nothing" in the list. In `check` (`selection.py:263-279`), the second-pass test compares the whole selection rather than a row. It runs only when no earlier problem exists (`if not problems`).
- **N-3.** Rule 10 says "The card's gate is a hold". The code tests the part of the gate value before the first colon, trimmed (`selection.py:96-97`, `:193`). Rule 12 (`selection.py:107`) also strips a leading `- ` from each question line, and the text does not mention that.
- **N-4.** Rule 16's exception says "its detail says it starts after the prerequisite". The code writes exactly `after <prereq>` (`selection.py:255`). For a non-exempt issue the detail is the first qualifying prerequisite in sorted order (`selection.py:257`). The text says nothing on that, so it is not an error.

## What held

**Opening paragraph, line 3** (`iterplan.py:1493-1531`, `:281-306`, `state.py:830-831`, `:536-541`):
- `select` refuses with exit 1 unless wave 4 ended (`state.ends_4`) and when any issue has no card.
- A refusal, a failed accounting and a table error each write no `plan/selection.tsv`, but add a record line and a receipt with status `failed`.
- A receipt carries wave 5 only for exit 0 or 1. The latest wave-5 `select` receipt must be `ok`, and the file must exist (`ends_5`).

**Fact sources, line 5** (`selection.py:322-401`):
- The list of source files is complete.
- Live state and board iteration replace the snapshot's (`selection.py:342-348`).
- The hard prerequisites are the open `blocked-by` links, the card, `buckets.md` and `link-dependencies.tsv` hard edges, and the `dependency` rulings.
- Story-key form is enforced by `KEY.fullmatch` for card tokens and for ruling values. `ruling add` accepts any non-empty dependency value (`rulings.py:197-221`).
- The closed reason lists are `select_reasons_in` and `select_reasons_out`, and every reason in the table appears in them.

**Rules 1 to 14** (`selection.py:151-208`):
- All checked: 1, 2 (reasons `owner-excluded` and `moved`), 3 (read before rule 4, returns at once), 4, 5, and 6.
- Rule 7: it uses all configured people as "the team" and only active ones as "active". The evidence sources are as the text lists them, including the branch-prefix list (`vocabulary.json:148-158`) and the case-insensitive comparison. Pull-request authors come only from a current snapshot (`selection.py:299-319`).
- Rule 8: `open` exactly, replaced by `live/plan-facts.tsv`, and a child held by neither file is not counted (`selection.py:337-352`).
- Rule 8 and MAP-2: `mapcheck.py:55-70` reads `keys.tsv` and treats a story it does not hold as open, so the parenthetical is right.
- Rules 9 to 14: the precedence (close-candidate before stale), the three-part question lines, the `L`/`XL` test, and the fit mapping `ready`, `after-dependency`, `answered-in-work`.

**Rules 15 and 16** (`selection.py:113-148`, `:211-260`):
- Rule 15: the stricter of config and live access, with config kept for an `unknown` or missing live value. A repository missing from the map counts as none. Live values are limited to write, read, none and unknown (`intake.py:410-450`). A `person` ruling leaves only that person.
- Rule 16: a prerequisite that is no selection row, or is closed, never puts a story out.
- The owner-added and carried-over exception keeps the story in. When several prerequisites qualify, the detail names the last in plain string order.
- Both rules act only on issues still in and repeat until nothing changes.

**Guarantees and rulings** (`selection.py:263-279`, `rulings.py:224-260`, `vocabulary.json:27-55`, `:382-411`):
- The accounting problems, and the ruling roles for each kind.
- `person` is listed under wave 6 only. `answer` is listed under wave 5, but `select` reads no value from it.
- `ruling add` exits 4 for a missing approver quote on the listed kinds.
- `card` rulings are checked only for the field name (`rulings.py:190-193`).
- Move rulings: `iteration_moves` has the stated test (`selection.py:80-89`). The `writeplan.py` move rows depend on the iteration write, the board-add write and live state `open`. A board-add row is a re-read when the issue is already on the board (`writeplan.py:483-522`, `:556-558`).
- Status over `Backlog` is written, and the assignee-remove login is the other write over a set value (`writeplan.py:274-300`, `:399-410`).

**Stops** (`iterplan.py:182-204`, `:385-422`, `:647-653`, `state.py:109-116`, `:179-192`, `:716-723`, `tables.py`, `keys.py`, `snapshot.py:383-396`):
- The `E-ITER-RUN-LOCKED` cases, and `E-ITER-OVERWRITE-REFUSED` appearing only through an existing stop (`select` registers no `writes`; the stop is set only at `state.py:696`).
- `E-ITER-RULING-INVALID` is not raised by `select`.
- Missing run, missing or invalid `config.lock.json`, missing `facts.json`, and missing `--run`, with the stated codes and exit 2.
- Table and key errors exit 1 with `E-ITER-USAGE`, because `TablesError` and `KeysError` carry exit code 1 and no code.
- Manifest keys are parsed always; `ongoing.tsv` keys only when a snapshot exists.
- A missing `manifest.tsv` or `keys.tsv`, a `facts.json` that is not valid JSON, and a snapshot with a missing or non-JSON `issues.json`, `pulls.json` or `board.json` are all uncaught, so there is no `ITERPLAN` line and no receipt.
- The `KeyError` at rule 14 from a bad `iteration-fit` is real.

## Not verified

- "gate G6, selection accounting" (line 43): a search of the skill's `.py` and `.json` files for `G6` found nothing, so I could not check the gate name.
- "the plan tells its owner to start it after the prerequisite" (guarantees bullet): the selection detail `after <prereq>` is written (`selection.py:255`), and `planrecord.py:311-324` prints detail only for out rows. `workmap.py:200-259` (`start_info`) derives start waits from hard edges, not from that detail. I did not trace a full path from this detail to an owner message.
- `themes.py` and `cards.py` (how `buckets.md` and cards are parsed) were not read, so "No other failure of reading a card or `buckets.md` is stated here" is unchecked.
- I did not read `map.md`, so the parenthetical's claim that MAP-2 appears there is unchecked. Only `mapcheck.py` was compared.

I did not open `.dev/`, `tests/` or any design document. I read `intake.py`, `snapshot.py`, `planrecord.py` and `workmap.py` only at the functions named above.
