sha256 of the file the reader was given: 5af8430837e8205181c107f5c10d7d64d0ff5a2a09695b3b6acd57a498549c60
reader prompt: ./artifacts/reader-prompts/select-read-3.md

**select.md against the selection code: one omission, three wording notes. Everything else matched.**

## Disagreements (A and O)

**O1. A missing `manifest.tsv` or `keys.tsv` is not in the Stops list, which reads as complete. Medium. COMPLETE-CLAIMING.**
- Text, line 47: the Stops paragraph lists the ways `select` stops and ends with "Wave 4 not ended, an issue with no card and a failed accounting are exit 1 with no code."
- Code: `selection.py:323-324` reads `manifest.tsv` and `keys.tsv` with `tables.read(run.p(...))` directly, with no `is_file` guard. The guarded `_read` helper at `selection.py:283-285` is used for the other tables only.
- `tables.read` (`tables.py:66`) calls `p.read_text`, which raises `FileNotFoundError` for a missing file.
- `FileNotFoundError` is not in `KNOWN_ERRORS` (`iterplan.py:61-71`), and `_main` only catches `UsageError` and `KNOWN_ERRORS` (`iterplan.py:404-407`). So the error escapes as a raw traceback, with no `ITERPLAN` line and no receipt.
- The text's "A table the verb reads that is empty, has a wrong header..." sentence covers a table that exists but is malformed. It does not cover a missing one.

## Notes (N)

**N1. Which tables a non-display key stops `select` for.**
- Text, line 47: "or holds a key that is not a display key stops with exit 1 and `E-ITER-USAGE`". This reads as true for every table the verb reads.
- Code: `keymod.parse_key` is applied to these keys only:
  - the `manifest.tsv` keys (`selection.py:326`)
  - the keys of the selection result (`selection.py:260`)
  - the story key in `writers` (`selection.py:124`)
  - `ongoing.tsv` keys, and only when a current snapshot exists (`selection.py:308`)
- The `parents.tsv` parent and child, the `blocked-by.tsv` blocker, the `link-dependencies.tsv` from and to columns, and the buckets edges are never parsed. A malformed value there is ignored, not a stop.
- The exit code and error code in the sentence are right: `TablesError` and `KeysError` set `exit_code=1` and have no `code` (`tables.py:23`, `keys.py:21`), so `_error_result` falls back to `E-ITER-USAGE` (`iterplan.py:310`).

**N2. Line 3, "decides whether the wave has ended".**
- Line 3 names only the latest receipt. `ends_5` also requires `plan/selection.tsv` to exist (`state.py:830-831`).
- Line 41 states the file requirement, so no reader is misled.

**N3. Line 3, "every open in-scope issue".**
- The rows are the issues in `manifest.tsv` that `keys.tsv` knows, and that includes closed ones (`selection.py:325-327`, rule 1 at `selection.py:155`).
- Line 32 says this correctly. The opening sentence is looser than the code.

## What held

**Opening paragraph and refusal behaviour (lines 3 and 5)**
- Refusal order and exit codes:
  - Wave 4 not ended gives exit 1 (`iterplan.py:1496-1504`).
  - An issue with no card gives exit 1 (`iterplan.py:1506-1513`).
  - A failed accounting gives exit 1, with `problems` and `first` in the output and all problems in `errors` (`iterplan.py:1516-1522`).
- On a refusal or a failed accounting, no `selection.tsv` is written (`iterplan.py:1523-1524`).
- A refusal still adds a record line and a failed receipt (`iterplan.py:288-306`).
- Receipt waves: exits 0 and 1 carry wave 5, while exits 2 and 4 carry none (`iterplan.py:291`). A call refused for the lock writes nothing (`iterplan.py:288`).
- `ends_5` takes the latest `select` receipt of wave 5 (`state.py:766-768`).
- Live read replaces state and board iteration (`selection.py:333-348`).
- The list of input files and the sources of the facts (`selection.py:322-401`).
- The hard prerequisites:
  - open blocked-by links (`selection.py:374-378`)
  - card `hard-depends-on`, `buckets.md` hard edges and `link-dependencies.tsv` hard edges (`selection.py:353-373`)
  - `dependency` rulings (`selection.py:379-383`)
- The story-key regex filter applies to the card token and the ruling value only (`selection.py:31, 357, 382`). `ruling add` accepts any non-empty dependency value (`rulings.py:197-221`).
- The reason names are the vocabulary keys `select_reasons_in` and `select_reasons_out` (`vocabulary.json:197-220`).
- Every reason in both lists appears in the rule table, and each is given by the rule the table names. The 15 out reasons and 5 in reasons were counted.

**The rule table (rules 1 to 16)**
- Rule 1: closed.
- Rule 2: the latest of exclude, move and include gives `owner-excluded` or `moved`.
- Rule 3:
  - It is read before rule 4 and returns at once.
  - The list of skipped rules 4 to 14 is complete and in order.
  - Rule 16 leaves an owner-added issue in.
  - Rule 15 can still put it out.
- Rule 4: a board iteration that is neither the ending nor the target gives `other-iteration`.
- Rule 5: the board iteration is the ending iteration, which gives `carried-over`.
- Rule 6: a milestone with no board iteration gives `release-milestone`.
- Rule 7:
  - Condition: picked-up, with at least one login outside the team and no active login.
  - Evidence: assignees, PR authors taken from the snapshot, and the branch head before the first slash (a branch with no slash adds nothing, and prefixes from `branch_kind_prefixes` are skipped). With no snapshot there are no PR authors.
- Rule 8:
  - It needs a child whose state is exactly `open`, and no `umbrella-real-work` ruling in force.
  - A child's state comes from `keys.tsv`, replaced by the live read.
  - An unheld child is not counted as open.
  - The MAP-2 contrast holds: `mapcheck.py:59` defaults a story that `keys.tsv` does not hold to open, and `workmap.py:611` builds `inp.keys` from `keys.tsv` alone.
- Rule 9: the close-candidate and stale conditions, each a proposal only, and the order in which they match.
- Rule 10: the gate kind `hold` or fit `hold`.
- Rule 11: architecture-change `large` or fit `too-large`.
- Rule 12: a question with exactly three bar-separated parts and the answer `not-now`.
- Rule 13: size L or XL together with `issue-owner-decides`.
- Rule 14: the fit mapping to `ready`, `after-dependency` or `answered-in-work`. All seven fit values are covered by rules 9 to 14.
- Rule 15:
  - The filter is active status, write access and every capability the card needs.
  - Access is the stricter of the config and the live read. Live values are only `write`, `read`, `none` or `unknown` (`intake.py:422-438`), and an unknown or missing one leaves the config value. A repository missing from the access map counts as none.
  - A `person` ruling leaves only the person it names.
- Rule 16:
  - A prerequisite that is out and not closed puts the story out. A prerequisite that is not a selection row, or is closed, never does.
  - The carried-over and owner-added exception leaves the story in.
  - The detail is `after <prereq>`, and with several prerequisites the last in plain string order wins, because `sorted()` runs over the prerequisites (`selection.py:244`, `255`).
- Rules 15 and 16 repeat until a pass changes nothing, and act only on issues still in.
- "No rule of the group reads another issue's selection result" holds for rules 1 to 14.

**Guarantees (lines 32 to 35)**
- In plus out equals all (`selection.py:266-268`).
- No closed issue is in, and every reason is from the closed list of its side (`selection.py:270-276`).
- A second pass changes nothing (`selection.py:277-278`).
- The no-writer and behind-left-out bullets, including the exception.

**Rulings section (line 39)**
- Who may record each kind matches `ruling_kinds_approver_only`, `ruling_kinds_approver_or_cited` and `ruling_kinds_session` (`vocabulary.json:27-55`).
- Exit 4 for a missing approver quote when the approver records an `exclude`, `umbrella-real-work`, `gate`, `card`, `person` or `answer` ruling (`rulings.py:250-259`).
- `person` is listed under wave 6 only and `answer` under wave 5 (`vocabulary.json:382-411`). `select` reads no value from an `answer` ruling.
- The `move` write:
  - It is planned only when the Iteration write is on and the issue is open in the live read (`writeplan.py:489, 556-558`).
  - The board-add row is planned first when that write is on, and it is a re-read row when the issue is already on the board (`writeplan.py:492-508`).
  - The route is manual (`writeplan.py:520`).
  - The Status is also written over `Backlog` (`writeplan.py:409`).
  - A ruled `assignee-remove` is the other write over a set value (`writeplan.py:277-298`).

**Ends when and Stops (lines 41 to 47)**
- Exit 0 together with `plan/selection.tsv` existing.
- `E-ITER-RUN-LOCKED` exit 4 (`state.py:179-191`).
- `E-ITER-OVERWRITE-REFUSED` appears only through a stop, because `select` registers no `writes` (`iterplan.py:1534`) and the only place a stop is set is `state.py:696`.
- `E-ITER-RULING-INVALID` is raised by `ruling add`, not by `select`.
- `E-ITER-RUN-NOT-FOUND` exit 2 for a run folder without `state.json`, for a missing or non-JSON `config.lock.json`, and for a missing `facts.json` (`state.py:111-112`, `iterplan.py:193-204`, `iterplan.py:647-653`).
- `E-ITER-CONFIG-INVALID` exit 2 for a lock file that parses but fails the config rules. `ConfigError` is not a `ValueError`, so it passes the `except ValueError` in `Ctx.config` (`config.py:90-102`).
- `E-ITER-USAGE` exit 2 for a missing `--run` (`iterplan.py:391-392`).

## Not verified

- "the plan tells its owner to start it after the prerequisite" (line 35). The code only sets the selection detail to `after <prereq>` (`selection.py:255`). Whether the plan text or map uses that detail was outside the files I read.
- The parse functions in `cards.py` and `themes.py` (`parse_cards`, `parse_themes`, `parse_dependencies`), and any errors they could raise. I did not read them, so I could not say whether a malformed card or `buckets.md` adds a stop path.
- That the `writes` defaults in `config.validate` fill `iteration` and `board-add` to on. `writeplan.py` uses `enabled.get(kind, True)`, but I did not read the config default-filling.
- The contents of `data/tsv-schemas.json`, so which closed lists exist per table.
- "gate G6" as a name. It appears in `SKILL.md:95` and `select.md:43` only, and no code in the files I read uses it.

## Files read

All paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `refs/select.md`
- `data/vocabulary.json`
- `scripts/iterplan.py` (the `select` verb, `Ctx.config`, the error and receipt handling)
- `scripts/lib/selection.py`
- `scripts/lib/rulings.py`
- `scripts/lib/state.py`
- `scripts/lib/tables.py`
- `scripts/lib/keys.py`
- `scripts/lib/config.py` (error class and the `validate` person and access section)
- `scripts/lib/mapcheck.py` (the MAP-2 comparison, `map_2` at line 55)
- `scripts/lib/writeplan.py` (the `move` and `story_rows` parts)

I also read parts of `scripts/lib/intake.py` (`people_access`) and `scripts/lib/workmap.py` (how `keys` is built), and grepped `scripts/lib/live.py` for the board-value constants.
