sha256 of the file the reader was given: 4d2b21c8eeca452bdda5289b48df8348212ce40268a6ecbd015847590d07ee96
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

I found no A defects (text states something the code contradicts) and one O (omission). I read every sentence and table row in `map.md` against the code you named. I also read `selection.py`, `render.py`, `planrecord.py` and `links.py`, because the text names behaviour that lives there.

## Disagreements

**O1 (not complete-claiming). MAP-13 row, `map.md:40`**
- Text: "has write access to its repository".
- Code: `mapcheck.py:279` calls `assignment.is_candidate` (`assignment.py:103-117`). Write access there is `selection.effective_access` (`selection.py:113-119`), which takes the stricter of the config value and the live-read value. An `unknown` live read falls back to the config value.
- The row is not complete-claiming. It ends with "the owner must pass the candidate test of `assign`", which pulls this rule in by reference. It only fails to say that the live read can lower access below what the config says.

## Notes (N)

- **N1, `map.md:6`.** "refuses a `plan/map.json` that is older than the run's files". `iterplan.py:1669` fails on any byte difference between a fresh in-memory build and the file on disk. Only the message (`iterplan.py:1674`) says "older".
- **N2, `map.md:46` (MAP-19).** The parenthetical "(every issue named as repository, number and title)" leaves out pull requests. `render.problems` (`render.py:111-126`) also reports a bare pull request number, and MAP-19 passes that through (`mapcheck.py:414-420`). `map.md:18` does name pull requests.
- **N3, `map.md:47` (MAP-20).** "followed at once". The label pattern at `mapcheck.py:425` starts with `\s*`, so whitespace, including a line break, may sit between the stamp and the label.
- **N4, `map.md:28` (MAP-3).** "equal what `plan/map.json` rebuilds". The expected text comes from `planrecord.sections(inp, data)` (`mapcheck.py:74`). That uses the run's files too, for example `inp.edges` in section 5. The map-staleness check at `iterplan.py:1669` runs first, so the effect is the same in practice.

## What held

**Opening bullets (`map.md:3-6`)**
- Both verbs are pure functions of the run's files.
- `build map` refuses unless wave 6 ended (`iterplan.py:1585`).
- Nothing is written when a render error or `problems` stops it (`iterplan.py:1597-1623`).
- Overview files for people who no longer own a story are deleted (`iterplan.py:1631-1633`).
- `check map` exits 1 when the map files are missing or the map is stale.

**What the map holds (`map.md:10-16`)**
- Lanes:
  - They are built from the `hard`, `partial` and `planned-order` edges plus merge-scope pairs, in topological order, with a cycle guard.
  - The "between people" rule holds.
- Tasks:
  - Task ids are `<feature>-<person>`.
  - `min_stories` of 0 or unset gives no proposal.
  - The largest task never gets a proposal.
  - Ties go to the feature listed first in the config.
  - Merges are skipped silently when the ruling no longer matches a proposal.
  - The duplicate-task-id rule is enforced in the config check (`config.py:430-439`, exit 2) and in the build (`workmap.py:310-317`, exit 1, no code).
- Sort order:
  - All six tiers and their defaults match: 4 for priority, kind rank 5 for chore and 9 for others, complexity 3, size 9.
  - The dependents count follows the stated rule: `hard`, `partial` and `planned-order` edges, deduplicated by (from, to, kind), over planned stories of any owner.
  - Lanes are ordered by their best story.
- Write intents: add and remove only as stated, with the `restricted` and `who` fields.
- Start lines:
  - The lane predecessor is named only when there is no same-owner `hard` or `planned-order` prerequisite.
  - Closed prerequisites are skipped.
  - `completion` and `conditional` edges add notes only.
  - `partial` adds a note, plus a between-people check when the owners differ.
  - A merge-scope pair across owners makes only the later story wait.
  - World states and other assigned logins block.
- `plan/map.json` contents: themes, owner history, proposals, merges and `problems`.
- Counts: both the `counts` block and the overview counts match. In `PLAN.md`, section 8 gives counts by reason, the task and theme tables give story counts, and section 12 gives the unset-priority count.

**Render rules and MAP-2 (`map.md:18-20`)**
- `build map` rewrites `#n`, `PR n` and wide dashes (`planrecord.py:82-89`) and refuses on a leftover bare number.
- MAP-2 behaves as the text says:
  - It reads state from `keys.tsv` and ignores the live read.
  - Board iteration comes from `keys.tsv`, then `board.tsv`, then the live read, with the pop rule for off-board and no-iteration stories.
  - An include ruling is honoured and a later exclude or move overrules it.

**Receipts and the check runner (`map.md:22`)**
- The result line is `problems` plus `first`, and each problem is in the receipt's `errors` list.
- The caught exception tuple is exactly the five types listed.
- `KeysError` and `TablesError` are not caught by the runner. The driver reports them as `E-ITER-USAGE` with exit 1.

**Table rows**
- All 26 rows were compared against `map_1` to `map_26`, with no disagreement beyond the notes above. Ids, counts and regexes all match, including:
  - the `By size` substring test
  - the `| Feature` header skip
  - the MAP-17 exempt forms and cap sizes
  - the MAP-21 text sources and unit regex
  - the MAP-22 allowed-line regex
  - the MAP-25 and MAP-26 consistency tests

**Rulings (`map.md:57`)**
- The approver-only set (10 kinds), approver-or-cited set (6) and session set (7) match `vocabulary.json`, and together they make the 23 kinds.
- `assignee-keep` is retired, and the `add` checks are as stated:
  - `task-merge` needs the proposed host and the reason `small-task`.
  - `feature` needs the reason `approver-choice`.
  - `assignee-remove` is checked against `ongoing.tsv`, without letter case, and refused when the file is absent.
- A `dependency` ruling becomes a hard edge only when the value fully matches the story-key pattern, and `add` accepts any non-empty value.

**Stops (`map.md:61-73`)**
- All exit codes and the exit-1 list match.
- `E-ITER-OVERWRITE-REFUSED` can only come from a stored stop. `state.py:696` is the only place that sets one, and neither verb declares `writes`.
- `E-ITER-ROUTE-MISSING` is not raised by any wave 7 code. `E-ITER-NO-OWNER` appears only in `_assign` (`iterplan.py:1554`).

## Not verified or not read

- I did not read the regex `links.GATE_DECIDES` beyond its definition, so what counts as "decides a gate" in MAP-10 is unchecked.
- I did not read `data/tsv-schemas.json`, `thresholds.json`, `templates/build/plan-record.md` or `overview.md`, or `links.check_slices` beyond its signature. MAP-15 rests on `repeat_safe` only.
- I did not read `cards.py`, `themes.py` or `live.py` beyond the constants I grepped.
- Whether a "G8" gate exists outside the `iterplan.py:1656` docstring is unchecked.
- Exit 1 for a `build map` render failure is read from the `except` clause. I did not trace every path through `finish`, so I could not confirm a wide dash can actually survive to that check.
