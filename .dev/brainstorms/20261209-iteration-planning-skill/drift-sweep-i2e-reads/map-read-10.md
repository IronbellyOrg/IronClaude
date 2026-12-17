sha256 of the file the reader was given: 4c9fbf44842269269b90d6bee999b1fba43940ec392ba04a278762f1ebbcbe48
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

(An earlier attempt at read 10 was cut short by a status message from the worker and is not counted: see map-read-10-aborted.md. This is the fresh redo, started with the exact template and not messaged.)

I found one omission that has real effect and two minor ones. I found no sentence that states a condition the code does not enforce. All line numbers below are from the files as I read them.

## Disagreements (A and O)

**O1. MAP-16 row, "the number of table rows equals the owner's story count (the rows are counted, not compared)".**
- Code: `mapcheck.py:346-352` counts lines that start with `"| "` and then drops any line that starts with `"| Feature"` or `"|---"`.
- The `"| Feature"` filter is a prefix test meant to remove the header row. The first cell of each data row is the feature's display name from the config (`planrecord.py:440-450`, written by `table()` at `planrecord.py:40-48`). A feature named "Feature flags" therefore gives rows that are not counted, and MAP-16 reports "N table rows for M stories".
- The text names no such filter or exclusion. It reads as the whole rule, so I mark it COMPLETE-CLAIMING.

**O2. Line 16, "`PLAN.md` carries none of these counts as a block; it holds a count of the left-out issues by reason (section 8) and a story count in its task and theme tables".**
- Code: `planrecord.py:389-406` writes a third count into section 12. When any story has no valid Priority, it adds the bullet "`{unset} stories have no Priority`".
- The sentence reads as the full list of counts in `PLAN.md`, so I mark it COMPLETE-CLAIMING.
- This count is not in a task or theme table and is not a left-out count. It only appears when `unset` is above 0.

**O3. Line 20, MAP-2 "takes the board iteration from the live read when one exists".**
- Code: `selection.py:333-347` builds `board` from the `iteration` column of `keys.tsv`, then overrides it with `board.tsv`, then with the live read (`plan-facts.tsv`). A live row with `NOT_ON_BOARD` or `NO_ITERATION` removes the entry. `mapcheck.py:61` reads that merged `inp.sel.board`.
- The text names only the live read. It does not say where the iteration comes from when there is none. This is not complete-claiming, since "when one exists" implies a fallback.

## Notes (N)

- **Line 10, "An edge between two owners never shares a lane; it becomes a start check 'between people'".**
  - Taken alone, this is wider than the code. Only `hard`, `planned-order` and `partial` edges to a planned story create the check (`workmap.py:219-236`).
  - `completion` and `conditional` edges only add a note (`workmap.py:215-218`). A merge-scope pair across owners makes only the later story wait (`workmap.py:244-259`).
  - Line 14 states these correctly.
- **Line 5, "A person who no longer owns a story loses their overview file".**
  - The code deletes every `*.md` in `overview/` whose name is not a current owner id (`iterplan.py:1631-1633`). That includes files that were never a person's.
- **Line 6, "refuses a `plan/map.json` that is older than the run's files".**
  - The test is that the rebuilt bytes differ from the file (`iterplan.py:1668-1669`), whatever the reason. "Older" is the message wording only.
- **MAP-20, "followed at once by its zone label".**
  - The label regex starts with `\s*` (`mapcheck.py:425`), so whitespace, including a line break, may sit between the stamp and the label.

## What held (compared and found equal)

**`build map` and `check map` (`iterplan.py:1582-1705`, `state.py`)**
- Line 3: both verbs register with no `writes`, so neither calls `check_overwrite`.
- Line 5:
  - Wave 6 gate via `state.ends_6`, exit 1, no code.
  - Nothing is written when data problems, `MapError` or `RenderError` occur, because all of those are raised before the first write.
  - Outputs are `plan/map.json`, `PLAN.md` and one `overview/<owner>.md` per owner.
- Line 6:
  - Both missing-file cases give exit 1.
  - The stale test is a byte comparison against an in-memory rebuild, using the old map as the prior.
  - The message is "plan/map.json is older than the run's files: run build map again".
- Line 22:
  - The result line carries `problems` and `first`, where `first` is "MAP-n: msg".
  - `errors` is a list of "MAP-n: msg" written to the receipt.
  - The five caught exception types are exactly those in `mapcheck.py:627-633`, with the message "the check could not read the map: <Type> <exc>".
  - `KeysError` and `TablesError` are not subclasses of the caught types.
  - The 26 checks come from `range(1, 27)`.
- Ends when: `ends_7` requires an ok `check map` receipt at wave 7 and an existing `map.json`.

**Stops (lines 63-73)**
- RUN-LOCKED (exit 4): no lock, or another session holds it (`state.py:179-192`).
- OVERWRITE-REFUSED:
  - Only `check_install` sets a stop (`state.py:696`), and it uses this code.
  - `refuse_if_stopped` re-raises that code with exit 4.
- RUN-NOT-FOUND (exit 2):
  - `open_run` with no folder or no `state.json`.
  - `safe_join` for a path that leaves the folder.
  - `Ctx.config` for a missing or unreadable `config.lock.json`.
  - `_facts` for a missing `facts.json`.
- CONFIG-INVALID: `ConfigError` has exit_code 2. The task-id collision across feature and person pairs is raised at `config.py:431-439`, covering every configured feature plus `other`, crossed with all people.
- USAGE:
  - Exit 2 for a missing `--run` or a bad argument.
  - `TablesError` and `KeysError` carry no `code`, so they surface as E-ITER-USAGE with exit 1.
- No code in this wave raises ROUTE-MISSING (no hit anywhere in `scripts/`) or NO-OWNER (only `_assign`, `iterplan.py:1554`).
- `RulingError` is not raised by either verb.

**Map contents (`workmap.py`)**
- Lanes:
  - Lanes are built from `hard`, `partial` and `planned-order` edges plus merge-scope pairs.
  - A merge-scope pair is skipped when it would close a cycle.
  - Lanes are sorted by their best story.
- Sort tuple order: priority (unknown sorts 4), kind (missing field means `chore`, other values 9), most direct dependents, Complexity (unknown 3), size (unknown 9), then key.
- Dependent counting: edges are deduplicated by (from, to, kind), so two different kinds count twice and one kind counts once.
- Tasks and merge proposals:
  - Tasks are named `<feature>-<person>`.
  - Proposals use `tasks.min_stories`, the largest task is the host, and ties go to config feature order with `other` last.
  - A merge needs a `task-merge` ruling whose key and value equal a proposal.
- Start lines:
  - The previous-in-lane wait is added only when there is no same-owner `hard` or `planned-order` wait.
  - Closed targets are skipped using `sel.state_of`.
  - The after-state, partial, completion, conditional and external handling matches the text.
- Write intents:
  - An `assignee-add` is made when the owner is not assigned.
  - An `assignee-remove` is made only for a ruled login.
  - Other assignees become start checks, which set `now` to False.
  - `writer_restricted` gives yes or no plus who.
- Counts:
  - Counts hold stories, tasks, features, lanes, per-owner `lanes_start_now`, `by_owner` and `by_size`.
  - The map also carries themes, `owner_history`, proposals, merges and `problems`.
- Line 18: `safe()` and `planrecord.finish` rewrite `#n`, `PR n` and wide dashes, then `render.check_text` refuses what is left.
- Line 20: the `include`, `exclude` and `move` latest-wins logic in `map_2` matches `selection.first_rules` rule 3.

**MAP rows**
- Rows MAP-1, 3, 4, 5, 6, 8 to 12, 15, 17 to 19, and 21 to 26 match their functions. Details checked:
  - MAP-3 compares sections 1 and 5.
  - MAP-6 allows between-people owners and the writer for assignee checks.
  - MAP-8 uses sections 4 or 5 and section 7.
  - MAP-9 uses section 11.
  - MAP-10 applies the gate test only when the gate is not `none` and the start-now test to every story.
  - MAP-17 handles the fence, exempt forms, `...` and the ellipsis character.
  - MAP-18 and MAP-19 match, including the "dash" filter.
  - MAP-21 matches the regex and the five text sources.
  - MAP-22 matches the names source, 3-character minimum and the allowed line shape.
  - MAP-25 matches each clause.
- MAP-2, MAP-7, MAP-13, MAP-14 and MAP-16 also match the text except for O1 and O3 above:
  - MAP-2: state comes from `keys.tsv`, missing counts as open, and the iteration test has an include exemption.
  - MAP-7: the regex `\(Name's, [^)]*\)` matches the `start_text` form, `PLAN.md` only, earlier owners still in the config.
  - MAP-13 and MAP-14: both use the `assignment.is_candidate` helper with an empty `shared_scope`.
  - MAP-16: the three regexes, the substring test for "By size" and the owner-without-overview check.
- MAP-20 matches the stamp regex, the configured-zone comparison and the label shape.
- Counts in sections: section 8 holds a reason and count table, section 4 and section 6 tables hold story counts, and the overview COUNTS bullets match MAP-16's regexes.

**Rulings (lines 55-57, `rulings.py`, `vocabulary.json`)**
- The approver-only list (10 kinds), the approver-or-cited list (6 kinds) and the session list (7 kinds) match `vocabulary.json`.
- `add` refuses retired kinds and kinds outside the list, requires key, reason and source, and exits 4 for a missing approver quote.
- `task-merge` needs a proposed host and reason `small-task`.
- `feature` needs reason `approver-choice`.
- `assignee-remove` is checked against the `ongoing.tsv` assignees, case-insensitive, and every such ruling is refused when the file is absent (`iterplan.py:426-443`).
- `dependency`:
  - `ruling add` requires only a non-empty value.
  - `workmap.load_inputs` ignores a value that does not fully match the story key regex (`workmap.py:665-667`).
- Line 13, "other board writes are planned at wave 10": `plan-writes` is registered at wave 10 (`iterplan.py:1850`).

## Not verified

- I read `links.repeat_safe` (`links.py:419-429`), which matches MAP-15, but not the internals of `check_slices` or `apply_links`.
- I did not run anything, so the render-refusal paths in line 18 and line 73 (a bare number or wide dash left after cleaning) are checked as code paths only. I did not establish whether `finish` can ever leave one.
- I did not check what `cards.parse_cards` returns when a card has no `kind` field. The "counts as `chore`" claim is verified only at the `card.get("kind", "chore")` call.
- I did not open `live.py` beyond the constants used in `selection.py`, `thresholds.json`, `tsv-schemas.json` or `SKILL.md`.

## Not read

- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/themes.py`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py` and `writeplan.py` (only grepped)
- `.dev/`, `tests/` and any design or planning document, as instructed

Files read: `refs/map.md`; `scripts/lib/mapcheck.py`, `workmap.py`, `assignment.py`, `rulings.py`, `state.py`, `config.py`, `tables.py`, `keys.py`; `scripts/iterplan.py` (lines 150-450, 444-535, 636-665, 1575-1710, plus greps); `data/vocabulary.json`; `scripts/lib/selection.py`, `render.py`, `planrecord.py`; `templates/build/plan-record.md`, `overview.md`.
