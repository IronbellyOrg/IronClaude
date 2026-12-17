sha256 of the file the reader was given: 3503fa279682efb0cf3ec50cce2c76b6cb8c0308ac8b5938959c732f486ee3d9
reader prompt: ./artifacts/reader-prompts/select-read-1.md

I found one disagreement of substance (A) and four wording-level notes (N). I found no disagreement in the other checked rows and sentences, listed below.

## Disagreements (A and O)

**A1. "It refuses (exit 1, nothing written)" (line 3)**
- Code: `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1496-1513` returns `Result("failed", 1, ...)` for wave 4 not ended and for an issue with no card.
- `iterplan.py:403-418` then calls `_finish` for every verb that held the lock (`held=True` is set at line 400). `_finish` (`iterplan.py:281-306`) appends a record line to `record.md` and writes a receipt. The receipt carries `wave=5` for exit 0 or 1, because `wave = verb.wave if result.exit_code in (0, 1)`.
- `write_receipt` also rebuilds `state.json` (`state.py:528`, `544-563`).
- What is wrong: only `plan/selection.tsv` is not written. A record line, a receipt and a rebuilt `state.json` are written on a refusal.
- The text contradicts itself here. Line 43 says the `errors` list of "the receipt for that call" holds the problems, so a receipt exists for the failed-accounting case. The same `_finish` path covers the two refusals on line 3.
- Why it matters: `ends_5` (`state.py:830-831`) uses the latest `select` receipt for wave 5 through `_ok` (`state.py:766-768`). A refused rerun after an earlier success therefore leaves `selection.tsv` on disk but makes wave 5 not ended. "Nothing written" hides that.

## Notes (N)

- **N1. "Rules 1 to 14 look at one issue alone" (line 9).**
  - Rule 8 depends on other issues: `selection.py:349-352` builds `children` from the state of other keys, and `selection.py:184-187` uses it.
  - Rules 1 to 14 do not read the selection outcome of any other issue, which is the likely meaning.
- **N2. "The evidence is the issue's assignees" (rule 7).**
  - The code uses the `assignees` column of the `ongoing.tsv` row (`selection.py:62`, `og["assignees"]`).
  - It does not use `issues.tsv`, `keys.tsv` or `live/plan-facts.tsv` assignees.
  - The sentence is in the context "`ongoing.tsv` says ...", so the source is probably clear.
- **N3. The third "What the verb guarantees" bullet (line 34).**
  - It defines "a person who can own it" as "(active, with write access to its repository and the capabilities its card needs)".
  - It omits that a `person` ruling narrows the candidates to the named person (`selection.py:131-135`). It also omits that live access is the stricter of config and live.
  - Row 15 of the table states both in full, so the omission changes nothing a reader acts on there.
- **N4. "writes the Iteration of that one issue at `apply`, by hand" (line 39).**
  - The code gives the move rows route `"manual"` (`writeplan.py:503`, `520`). "By hand" matches that.
  - The code does not say a person performs the write.
- **N5. Rule 9: the order when both sub-conditions hold.**
  - If the card says iteration-fit `stale` and still-relevant `already-done`, the code returns `close-candidate` (`selection.py:189-192`).
  - The row's "for the first, ... for the second" order gives that result, so I count it as stated.

## What held

**Opening paragraph and the facts list (lines 3 and 5)**
- Refusal on wave 4 not ended: `iterplan.py:1496` calls `state.ends_4`, with exit 1 and no code.
- Refusal on a missing card: `iterplan.py:1506-1513`, exit 1 and no code.
- The file list matches `selection.load_inputs` (`selection.py:322-401`): cards, `buckets.md`, `link-dependencies.tsv`, `blocked-by.tsv`, `ongoing.tsv`, rulings in force, config and `facts.json`, `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv`, `live/plan-facts.tsv`, and the snapshot pulls.
- The live read replaces state and board iteration (`selection.py:342-348`).
- The hard prerequisites list and the story-key-form filter match:
  - The `KEY` pattern with `fullmatch` is used for card tokens (`selection.py:353-358`) and for `dependency` rulings (`selection.py:379-383`).
  - Only `blocked-by` rows with `blocker_state == "open"` count.
  - `buckets.md` edges and `link-dependencies.tsv` edges count only when their kind is `hard`.
  - A malformed token is skipped silently.
  - `ruling add` accepts any non-empty `dependency` value (`rulings.py:197-221`).
- "Sixteen rules, first match wins, 15 and 16 repeat until nothing changes" matches `first_rules` and `decide`. No time or capacity figure is read.
- The reason lists: all 15 out reasons and 5 in reasons in `vocabulary.json:197-220` appear in the table, each against the one rule that gives it.

**Rules 1 to 16**
- **Rule 1:** the state is `closed`.
- **Rule 2:** the latest of exclude, move and include; `owner-excluded` for an exclude, `moved` for a move.
- **Rule 3:**
  - It returns before rule 4 (`selection.py:164-165`).
  - The list of skipped rules is correct.
  - Only rule 15 can put an include out, because rule 16 only rewrites the detail for `owner-added` (`selection.py:251-256`).
- **Rule 4:** the board iteration is set and is neither the ending nor the target iteration.
- **Rule 5:** the board iteration equals the ending iteration.
- **Rule 6:** a milestone and no board iteration. The parenthetical holds, because a live `NOT_ON_BOARD` or `NO_ITERATION` pops the board entry.
- **Rule 7:**
  - It needs `picked_up == "picked-up"`, one login outside the team and no active login.
  - Evidence is the assignees, the authors of `closes:` and `names:` pull requests from the current snapshot, and the head before the first slash of each branch.
  - Heads in the `branch_kind_prefixes` list are dropped (`vocabulary.json:148-158`).
  - A branch with no slash adds no login.
  - The `closes:`/`names:` format matches `snapshot.py:479-482`.
- **Rule 8:** the child state must be exactly `open`, taken from `keys.tsv` then replaced by the live read, and an `umbrella-real-work` ruling lifts it. A child that neither file holds is not open (`selection.py:337-352`). The MAP-2 comparison holds: `mapcheck.py:59` defaults a story that `keys.tsv` does not hold to `"open"`, and `workmap.py:611` reads `keys.tsv` directly with no live replacement.
- **Rule 9:** both conditions, both reasons.
- **Rule 10:** the gate head is `hold`, or iteration-fit is `hold`.
- **Rule 11:** architecture-change is `large`, or iteration-fit is `too-large`.
- **Rule 12:** exactly three bar-separated parts and the answer `not-now`.
- **Rule 13:** size L or XL and the answer `issue-owner-decides`.
- **Rule 14:** the three-way fit mapping (`FIT_TIER`).
- **Rule 15:**
  - The conditions are active, write access, every needed capability, and a `person` ruling leaving only the named person.
  - The stricter of config and live holds (`selection.py:113-119`).
  - A live value of `unknown` or a missing one leaves the config value. `intake.people_access` only emits write, read, none or unknown (`intake.py:421-439`).
  - A repository not in the access map counts as `none`.
- **Rule 16:**
  - A prerequisite that is an out row and not closed puts the story out. A prerequisite that is no row or is closed does not (`selection.py:244-259`).
  - The owner-added and carried-over exception keeps the story in with the detail `after <prereq>`.
  - The last prerequisite in plain string sort wins, so `X-10` sorts before `X-9`.

**Guarantees**
- Exactly one row per manifest issue that `keys.tsv` knows, including closed ones.
- No closed issue is in, every reason is from its side's list, and the second-pass check (`selection.py:263-279`).
- Rules 15 and 16 only act on issues still in (`selection.py:237-238`).

**Rulings paragraph**
- **Who may record which kind:**
  - Approver only: `include` and `move`.
  - Approver or a cited source: `exclude`, `umbrella-real-work`, `gate`, `card`, `person` and `answer`.
  - Session: `dependency`.
  - These match `vocabulary.json:27-55`. The exit-4 missing-quote rule for approver-recorded kinds matches `rulings.py:250-259`.
- **Wave staleness:**
  - `person` sits only under wave 6 (`vocabulary.json:393-396`), so it marks wave 6 stale and not wave 5.
  - `answer` sits under wave 5 (`vocabulary.json:383-391`), and `select` reads no value from it.
- **`move` rows:**
  - The board-add and iteration rows are planned only when the Iteration write is on and the issue is open in the live read (`writeplan.py:487-490`, `556-558`). The board-add row is a re-read when the issue is already on the board (`writeplan.py:500`).
  - A `move` iteration row can overwrite a set value (`writeplan.py:509-521`).
  - The other overwrite is the `assignee-remove` row (`writeplan.py:284-300`).
  - A Status of `Backlog` is writable (`writeplan.py:409`).

**Ends when, and Stops**
- **Ends when:** `ends_5` needs an ok `select` receipt at wave 5 and `plan/selection.tsv` to exist (`state.py:830-831`). A failed accounting exits 1 with `problems` and `first`, and `errors=problems` goes into the receipt (`iterplan.py:1515-1522`). SKILL.md:95 gives gate G6 for wave 5.
- **`E-ITER-RUN-LOCKED`:** exit 4 for no lock or another session's lock (`state.py:179-192`).
- **`E-ITER-OVERWRITE-REFUSED`:**
  - `select` is registered with no `writes`, so `check_overwrite` never runs.
  - The code can only come from a stored stop (`state.py:696-698`, `716-723`).
- **`E-ITER-RULING-INVALID`:** raised only by `rulings.RulingError`, not by `select`.
- **`E-ITER-RUN-NOT-FOUND`, exit 2:** no run folder or no `state.json`, a missing or unparseable `config.lock.json`, and a missing `facts.json` (`state.py:109-112`, `iterplan.py:190-204`, `647-653`).
- **`E-ITER-CONFIG-INVALID`:** exit 2 when the config parses but fails the rules (`config.py:101-102`, `220`).
- **Missing `--run`:** `E-ITER-USAGE`, exit 2 (`iterplan.py:391-392`, `404-405`).
- **Table and key errors:** `TablesError` and `KeysError` have `exit_code = 1` and no `code`, so they surface as `E-ITER-USAGE` with exit 1 (`iterplan.py:309-317`). The conditions listed (empty file, wrong header, wrong column count, value outside a closed list, key not a display key) match `tables.py:63-86` and `keys.py:44-49`.

## Not verified

- The text says "the plan tells its owner to start it after the prerequisite" (rule 16 exception, and the fourth guarantee bullet). `selection.py:255` only sets the detail `after <prereq>`. I did not read the downstream code that turns that detail into a start line, so I could not confirm the plan text.
- The text says "(gate G6, selection accounting)". I confirmed only that SKILL.md:95 assigns G6 to wave 5. I did not check the gate's name.
- The text does not mention that a missing `keys.tsv` or `manifest.tsv`, or an unparseable `facts.json`, is not caught as a known error. I did not verify the effect, and the text does not claim anything about it.

## Not read

- `.dev/`, `tests/` and any design or planning document, as instructed.
- `cards.py`, `themes.py` and `snapshot.py` internals. I relied on the call sites in `selection.py`.
- `live.py` constants `NOT_ON_BOARD` and `NO_ITERATION`, which I took from their use only.
- The `tsv-schemas.json` closed lists, except where grep showed them.
