sha256 of the file the reader was given: 86fe9cd40040b8a6a4a98fbd3be848e8f9b492441377ac66d7d4cd61f4d947a0
reader prompt: ./artifacts/reader-prompts/select-read-2.md

**Disagreements (A and O)**

A1. Line 3: "the latest receipt of the verb decides whether the wave has ended".
- Code: `state.ends_5` (state.py:830-831) calls `_ok(run, "select", 5)`, which calls `latest(run, "select", 5)` (state.py:536-541). That function keeps only receipts whose `wave == 5`.
- `_finish` (iterplan.py:291) gives a receipt a wave only when the exit code is 0 or 1. Receipts for exit 2, 3, 4 and 5 are written with `wave=None` (iterplan.py:291-306). `latest` skips them.
- So a later `select` call that exits 2 (for example config invalid) or 4 does not override an earlier ok receipt. Only the latest wave-5 receipt, meaning the latest exit 0 or exit 1 call, decides.
- The sentence follows the exit-1 refusals, so it is read as the whole rule. It is COMPLETE-CLAIMING.
- Narrower claims in the same sentence hold. An exit-1 refusal writes no `selection.tsv`, adds a record line and a "failed" receipt (iterplan.py:288-306, RECEIPT_STATUS), and that receipt carries wave 5.

No O findings that I could verify.

**Notes (N)**

N1. Line 33: "a second pass changes nothing".
- `check` (selection.py:277) calls `decide(inp)` again from the inputs and compares it with the rows. It is a full recomputation, not a second pass of rules 15 and 16 over the result.
- It runs only when no earlier problem was found.
- The error message at selection.py:278 does say "a second pass of rules 15 and 16".

N2. Rule 7 and rule 15 comparisons.
- The login comparisons in rule 7 are case-insensitive (selection.py:176-182). The text does not say so.

N3. Line 3: "every open in-scope issue".
- The rows also include closed issues, which get `closed`. The text says so in the guarantees section.

**What held (compared and found equal)**

- **Line 3.**
  - The exit 1 refusals for wave 4 not ended (iterplan.py:1496-1504) and for a missing card (iterplan.py:1505-1513).
  - A refusal writes no `selection.tsv`.
  - `check` and `decide` are the "accounting".
- **Line 5, files read.** The set of files read: manifest, keys, cards, rulings, board, `live/plan-facts.tsv`, parents, buckets (themes and dependencies), link-dependencies, blocked-by, ongoing, issues, the current snapshot's pulls, config and facts (selection.py:322-401).
- **Line 5, live read.** The live read replaces state and board iteration (selection.py:342-348). It covers the rule 1 state, the child state and the prerequisite closed test.
- **Line 5, hard prerequisites and rule counts.**
  - The five hard-prerequisite sources (selection.py:353-383).
  - Only card tokens and dependency-ruling values are filtered by the story-key form, with no message.
  - `ruling add` takes any non-empty dependency value (rulings.py:197-221), and the ruling's key is validated as a story key.
  - Rules 15 and 16 repeat to a fixpoint.
- **Reasons list.** All 20 reasons in `select_reasons_in` and `select_reasons_out` map to exactly one rule in the table (5 in, 15 out). The tsv-schemas closed list is identical.
- **Rules 1 to 14.** All of rules 1-14 match `first_rules` (selection.py:151-208), in order and in result:
  - Rule 3's include precedence and its skip list.
  - Rule 5's ending iteration.
  - Rule 6's empty-board test.
  - Rule 7's evidence sources: the assignees column, PR authors from the `closes:` and `names:` entries, and the branch head with the prefix list.
  - Rule 7's "team" (any listed person) versus "active" test.
  - Rule 8's open-child test and the MAP-2 comparison. mapcheck.py:59 defaults a story missing from `keys.tsv` to open, and `inp.keys` is `keys.tsv` (workmap.py:611).
  - Rule 9's two proposals, and rules 10 to 13.
  - Rule 14's fit-to-reason mapping, in the order the text lists it.
- **Rule 15.**
  - The filter is active status, write access and capabilities. A person ruling narrows it to the one person it names.
  - The stricter-of-config-and-live logic holds. Live values can only be write, read, none or unknown (intake.py:410-450), and unknown or missing leaves the config value. A repository missing from the access map counts as none.
- **Rule 16.**
  - A prerequisite that is not a selection row, or is closed, is skipped.
  - The owner-added and carried-over exception stays in with detail "after X". With several prerequisites the last in plain string order wins, so X-10 sorts before X-9.
  - Rules 15 and 16 act only on issues that are still in.
- **Guarantees.**
  - One row per manifest key that `keys.tsv` holds.
  - No closed issue is in, and every reason is from its own side's list.
- **Rulings section.**
  - The approver-only, approver-or-cited and session kind lists match vocabulary.json.
  - The person ruling is read by rule 15 and is listed under wave 6 only (`ruling_kinds_by_wave`; `@rulings:6` in `WAVE_INPUTS[6]`).
  - An answer ruling is listed under wave 5, and `selection.py` reads no answer ruling.
  - The exit 4 for a missing approver quote on the six cited kinds (rulings.py:255-259).
  - The move ruling only takes effect when the iteration write is on and the issue is open in the live read (writeplan.py:483-522, 556-558).
  - The board-add row is planned first and is a re-read when the issue is already on the board.
  - The two writes over a set value, and Status over `Backlog` (writeplan.py:409).
- **Ends and stops.**
  - A failed accounting exits 1 with `problems`, `first` and `errors` (iterplan.py:1516-1522).
  - `E-ITER-RUN-LOCKED` (state.py:179-192).
  - `E-ITER-OVERWRITE-REFUSED` appears only through a stored stop. `select` registers no `writes`, and only state.py:696 sets a stop.
  - `E-ITER-RULING-INVALID` is raised only by `ruling add`.
  - `E-ITER-RUN-NOT-FOUND` for a missing run, `state.json`, `config.lock.json`, bad JSON or missing `facts.json`.
  - `E-ITER-CONFIG-INVALID` for a config that parses but fails the rules.
  - `E-ITER-USAGE` for a missing `--run`.
  - Table and key errors give exit 1 with `E-ITER-USAGE` (tables.py:20-25, keys.py:16-22, iterplan.py:309-317).
  - "Wave 4 not ended", "no card" and "failed accounting" carry no code.

**Not verified**

- "gate G6, selection accounting" (line 43): I found no "G6" in the scripts directory.
- "the plan tells its owner to start it after the prerequisite" (line 35): the code only writes the detail "after X" into `selection.tsv` (selection.py:255). I did not read how the map or plan code uses it.
- "writes the Iteration ... at `apply`, by hand": `apply` was not in the files you named.
- `map.md` MAP-2 wording itself: I read only `mapcheck.py` `map_2`.

**Not read**

I did not open `.dev/`, `tests/`, design or planning documents, `apply.py`, `workmap.py` beyond the `inp.keys` and `sel` lines, `planrecord.py` beyond a grep hit, `cards.py`, `themes.py`, `snapshot.py` or `live.py` beyond the two constants.

Files read: `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md`, and under `scripts/lib/` the files `selection.py`, `rulings.py`, `writeplan.py`, `state.py`, `config.py`, `tables.py`, `keys.py`, plus `mapcheck.py` (the `map_2` part) and `intake.py` (lines 405-475). I also read `scripts/iterplan.py`, `data/vocabulary.json` and `data/tsv-schemas.json` (the schema entries only).
