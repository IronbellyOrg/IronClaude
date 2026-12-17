sha256 of the file the reader was given: 9a06d4e4e245dc1e95fb7409ab927dbf96413ca2e185ce668168d88e4960a085
reader prompt: ./artifacts/reader-prompts/select-read-10.md

**Verdict: I found no A or O disagreements.** I read each sentence of `select.md` against the whole function it names. Where the text and the code could differ, they agree. The three notes below are wording only.

Base path used below: `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`. I write it as `<S>`.

## Disagreements (A and O)

None.

## Notes (N, wording only)

1. **N.** Text: "a second pass changes nothing; a row that breaks one of these fails the accounting."
   - Code: `<S>/scripts/lib/selection.py:263-279`. The second-pass test is not about a row. It is a whole-selection comparison, `decide(inp) != rows`, with its own message.
   - It runs only when the row checks found no problem (`selection.py:277-278`).
   - No reader action changes.

2. **N.** Text: a `hard-depends-on` token or a `dependency` ruling value "has the form of a story key such as `ABC-12`."
   - Code: the test is the `KEY` regex at `selection.py:31`, with no cap on the number of digits.
   - `parse_key` (`<S>/scripts/lib/keys.py:13`) allows at most 9 digits.
   - A token of 10 or more digits passes `KEY` but matches no selection row, so rule 16 ignores it (`selection.py:246`). No outcome changes.

3. **N.** Text, rule 12: "a line of `open-questions` with exactly three parts separated by a vertical bar."
   - Code: `questions()` at `selection.py:100-110` first strips a leading `- ` and trims each part.
   - The text leaves this out, but it only widens what is accepted.

## What held (compared and found equal)

**Opening paragraph (line 3)**
- `_select` (`<S>/scripts/iterplan.py:1493-1531`) refuses with exit 1 unless `state.ends_4` holds.
- It also refuses with exit 1 when any row has no card.
- A refusal or a failed accounting writes no `selection.tsv`. `_finish` (`iterplan.py:281-306`) still adds a record line and a receipt with status `failed`.
- Only exit 0 or 1 carries wave 5 in the receipt. An exit of 2 or 4 gets `wave=None`.
- `ends_5` (`<S>/scripts/lib/state.py:830-831`) uses the latest `select`/wave 5 receipt and requires `plan/selection.tsv` to exist.

**Facts list (line 5)**
- Every file the text names is read in `load_inputs` (`selection.py:322-401`). I found no other file read.
- The live read replaces state and board iteration (`selection.py:338-348`). `NOT_ON_BOARD` and `NO_ITERATION` remove the board entry.
- The hard prerequisites match the code:
  - open blocked-by links only: `blocker_state == "open"` and a non-empty blocker (`selection.py:374-378`);
  - card tokens (`selection.py:353-358`);
  - `buckets.md` edges of kind `hard` (`selection.py:367-368`);
  - `link-dependencies.tsv` rows of kind `hard` (`selection.py:369-373`);
  - `dependency` rulings (`selection.py:379-383`).
- `ruling add` takes any non-empty `dependency` value (`<S>/scripts/lib/rulings.py:197-221`).
- The in-reasons and out-reasons in `<S>/data/vocabulary.json:197-220` are the 5 and 15 reasons. The table assigns each to exactly one rule.

**The sixteen rules (table)**
- Rules 1 to 14 match `first_rules` (`selection.py:151-208`):
  - rules 2 and 3 use the latest ruling among exclude, move and include;
  - rule 3 returns before rule 4;
  - rule 4 against ending and target;
  - rule 5 `inp.ending and board == inp.ending`;
  - rule 6 milestone with no board iteration;
  - rule 7 picked-up, an outside login, and no active login, compared case-insensitively;
  - rule 8 children whose state is exactly `open` (from `keys.tsv`, then the live read), and no `umbrella-real-work` ruling;
  - rule 9 `close-candidate` before `stale`, on both fit and still-relevant;
  - rule 10 `gate_kind` of hold or fit hold;
  - rule 11 architecture-change `large` or fit `too-large`;
  - rule 12 `not-now`;
  - rule 13 size L or XL with `issue-owner-decides`;
  - rule 14 mapping of ready, needs-dependency and needs-decision to ready, after-dependency and answered-in-work.
- Rule 7 evidence matches `evidence_logins` (`selection.py:59-69`) and `pull_authors` (`selection.py:299-319`):
  - the assignees column;
  - authors of `closes:N` and `names:N` pull requests from the current snapshot, none without one;
  - the text before the first slash of each branch, skipping branches with no slash and the `branch_kind_prefixes`.
- Rules 15 and 16 match `decide` (`selection.py:211-260`):
  - `writers()` tests active status, write access and capabilities, and a `person` ruling restricts to one person;
  - `effective_access` takes the stricter value and falls back to the config when the live value is unknown or missing;
  - a repository missing from the access map counts as none;
  - rule 16 needs a prerequisite that is a selection row, out, and not closed;
  - owner-added and carried-over stay in with the detail `after <prereq>`;
  - the detail is the last prerequisite in plain string order.
- `people_access` is written only by intake (`<S>/scripts/lib/intake.py:410-450, 568`). The `live` verb does not write `facts.json` (the only writer is `intake.py:620`).
- MAP-2 reads a story missing from `keys.tsv` as open (`<S>/scripts/lib/mapcheck.py:55-60`). This matches the text's contrast with rule 8.

**Guarantees**
- `check` (`selection.py:263-279`) enforces:
  - one row for each manifest key that `keys.tsv` knows;
  - a reason from the closed list of its side;
  - no closed issue in.
- Rules 15 and 16 act only on rows that are still in (`selection.py:237-238`).

**Rulings**
- The approver-only, approver-or-cited and session kinds match `vocabulary.json:27-55`.
- `ruling add` exits 4 when the approver's quoted words are missing (`rulings.py:250-259`).
- `ruling_kinds_by_wave` puts `person` under wave 6 only and `answer` under wave 5 (`vocabulary.json:382-411`).
- `selection.py` never reads an `answer` ruling.
- `iteration_moves` (`selection.py:80-89`) matches the move description: the latest ruling is a move and the value is not a person id.
- `writeplan.build` and `move_rows` (`<S>/scripts/lib/writeplan.py:547-569, 483-522`) match:
  - the Iteration write switched on;
  - the issue open in the live read;
  - `board-add` first, as a re-read row when already on the board;
  - route `manual`.
- `Backlog` is overwritable for the Status piece (`writeplan.py:409`).
- The other writes over a set value are the move iteration row and the ruled `assignee-remove`.

**Ends when and Stops**
- A failed accounting returns kv `problems` and `first`, with all problems in `errors` (`iterplan.py:1516-1522`).
- Exit codes and codes check out:
  - `E-ITER-RUN-LOCKED` exit 4 for a missing lock or another session (`state.py:179-192`);
  - a stopped run raises the stop's own code. The only stop writer is `check_install`, which sets `E-ITER-OVERWRITE-REFUSED` (`state.py:687-705`), and `select` declares no `writes`;
  - a run folder or `state.json` missing gives `E-ITER-RUN-NOT-FOUND` exit 2 (`state.py:109-112`);
  - a missing or unparsable `config.lock.json` gives `E-ITER-RUN-NOT-FOUND` (`iterplan.py:190-204`);
  - a missing `facts.json` gives `E-ITER-RUN-NOT-FOUND` (`iterplan.py:647-653`);
  - `ConfigError` from `validate` gives `E-ITER-CONFIG-INVALID` exit 2 (`config.py:101-102`);
  - a missing `--run` gives `E-ITER-USAGE` exit 2 (`iterplan.py:391-392, 404-405`).
- `TablesError` and `KeysError` have exit code 1 and no code, so `_error_result` (`iterplan.py:309-317`) reports exit 1 with `E-ITER-USAGE`. The table checks are in `tables.py:42-86`.
- Key parsing:
  - `manifest.tsv` keys are parsed by the sort at `selection.py:326`.
  - `ongoing.tsv` keys are parsed only when a snapshot exists (`selection.py:308`).
  - Keys in the other tables are used as plain strings and never parsed.
- A missing `manifest.tsv` or `keys.tsv` raises an uncaught `FileNotFoundError` (`selection.py:323-324`). A bad `facts.json` raises an uncaught `ValueError` (`iterplan.py:653`).
- `snapshot.load_current` (`<S>/scripts/lib/snapshot.py:383-396`) loads exactly `issues.json`, `pulls.json` and `board.json`, and is called unconditionally.
- An unknown `iteration-fit` at rule 14 raises an uncaught `KeyError` at `FIT_TIER[fit]` (`selection.py:208`).
- A `card` ruling checks only the field name (`rulings.py:190-193`).

## Not verified (not read, or outside the named files)

- The card parser in `<S>/scripts/lib/cards.py` (`parse_cards`) and the buckets parsers in `<S>/scripts/lib/themes.py`. So I did not check whether a malformed key in `buckets.md` is ignored or raises.
- The writer of the `ongoing.tsv` `pull_requests` column. I only confirmed that the reader looks for `closes:N` and `names:N`.
- What `apply` does with a move row's Iteration write. I checked only the plan side (`writeplan.py`).
- The "gate G6" label. It appears in `<S>/SKILL.md:95`, but it is not defined in the code files.
- Whether `facts.json` that parses but is not a JSON object fails differently from "not valid JSON". The text does not claim a result for this.
