sha256 of the file the reader was given: d3710bbd1bbee08c25bf0de39659ca0e711f1a46bb67d762034889af9a6a6d68
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

**Disagreements (A and O)**

1. O, low. `refs/map.md` line 12: "a story with no Complexity on the board sorts after Complex".
   - Code: `workmap.py:110` is `COMPLEXITY_RANK.get(fields.get("Complexity", ""), 3)`. A Complexity value that is not Simple, Medium or Complex also gets rank 3. A missing field gets the same rank.
   - The text names only the "no Complexity" case. The same sentence says "empty or outside the four" for Priority, "outside the list" for kind and "outside the list" for size, so a reader will take the Complexity rule as complete (COMPLETE-CLAIMING).
   - A story with an unlisted Complexity sorts after Complex, not at an undefined spot.

I found no A (text states something wrong) in any row, count, exit code, error code, wave or file.

**Notes (N, wording only)**

- Line 11: "A merge takes effect only with the approver's `task-merge` ruling". `build_tasks` (`workmap.py:338-345`) tests only that the ruling's key and value equal a current proposal and that both tasks exist. It never looks at the author. The author rule is enforced by `rulings.add` (`rulings.py:250-252`, with `task-merge` in the approver-only list of `vocabulary.json`) and by MAP-23 (`mapcheck.py:497-502`). The words are true of the system as a whole but not of the build step itself.
- Line 6: "refuses a `plan/map.json` that is older than the run's files". The test (`iterplan.py:1668-1669`) compares the rebuilt map's bytes with the file. It does not compare times. The message text matches the code.
- MAP-10: "a recommended answer to an open question". `map_10` (`mapcheck.py:208-218`) tests every row of `questions.tsv`. The schema columns are key, question, kind and answer, with no open or answered column. So there is no "open" filter in the code.
- MAP-20: "the zone in brackets" means parentheses. The regex at `mapcheck.py:425` is `\(...\)`.

**What held (compared and found equal)**

- Lines 3-6, `build map` and `check map` (`iterplan.py:1582-1705`):
  - `build map` refuses with exit 1 and no code when `state.ends_6` is false. It writes nothing when problems exist or a text fails to build, because all texts are built before any write.
  - It writes `plan/map.json`, `PLAN.md` and one overview per owner, and deletes overview files for people who no longer own a story.
  - `check map` exits 1 when `map.json` or `PLAN.md` is missing, and exits 1 on a stale map ("run build map again").
  - `check map` otherwise runs `mapcheck.check` over the map, `PLAN.md` and the overviews.
- Line 10, lanes (`workmap.py:133-197`):
  - Lane edges are hard, partial and planned-order, plus merge-scope pairs.
  - Order is topological with the sort tuple as tie-break.
  - A merge-scope pair is ordered by the sort tuple unless that closes a cycle.
  - Lanes are sorted by their best story.
  - Cross-owner edges become "between people" entries.
- Line 11, tasks (`workmap.py:293-387`):
  - Task id is `<feature>-<person>`.
  - Proposals use `tasks.min_stories`, with 0 or unset meaning none (config default 0, `config.py:429`).
  - The host is the person's largest task, with ties going to the first feature in config order and `other` last. The host itself never gets a proposal.
  - The duplicate-id refusal exists in the config (`config.py:430-439`, `ConfigError` exit 2, `E-ITER-CONFIG-INVALID`).
  - The `build map` refusal is exit 1 with no code, through the `problems` list (`iterplan.py:1597-1603`).
  - A ruling that no longer matches a proposal is skipped silently.
- Line 12, story order:
  - Priority, kind, most dependents, Complexity, size and key, in that order.
  - Rank 4 for an empty or unlisted priority, 9 for a kind outside the list or an empty kind, `chore` when the kind field is absent, and 9 for an unlisted size.
  - Size order XS, S, M, L, XL (`vocabulary.json`).
  - Dependents count LANE_KINDS edges from any plan story. Edges are de-duplicated by (from, to, kind), so two kinds count twice and one kind counts once.
- Line 13, write intents (`workmap.py:391-452`):
  - Add when the owner is not assigned.
  - Remove only for a login named by an `assignee-remove` ruling, matched case-insensitively.
  - Every other assigned login becomes a start check.
  - Each intent carries `restricted` and `who`.
  - Wave 10 `plan-writes` exists (`iterplan.py:1786`).
- Line 14, start lines (`workmap.py:200-274`):
  - The lane predecessor is named only when no same-owner hard or planned-order waits are open.
  - Closed targets are skipped.
  - Completion and conditional edges give notes only.
  - A partial edge gives a note, plus a "between people" entry when owners differ.
  - A merge-scope pair across owners makes only the later story wait.
  - An outside prerequisite is external, a world state goes to `after_state`, and an assignee check sets `now` false.
- Lines 15-16:
  - The `map.json` keys match: themes, owner_history, task_merge_proposals, task_merges, problems.
  - The counts keys match: stories, tasks, features, lanes, lanes_start_now, by_owner, by_size.
  - MAP-16 compares the overview's story, lane and size counts.
- Line 18: MAP-18 and MAP-19 split the dash and bare-number work as stated (`mapcheck.py:406-420`). `workmap.safe` does the three rewrites on titles and notes.
- Line 20: MAP-2 reads state from `keys.tsv` and treats a missing key as open. In `selection.py:343-347` the live read changes `state_of` and `board`, which `select` uses. The latest of exclude, move and include decides `included`.
- Line 22: the failure line, the `errors` list with check ids, and the catch list of exactly KeyError, IndexError, TypeError, ValueError and StopIteration (`mapcheck.py:627-636`). Other exception types are not caught.
- The 26-check table: I read the full function for MAP-1 to MAP-26 and found no disagreement. This includes:
  - The MAP-6 and MAP-22 substring tests.
  - The MAP-7 exemption pattern and its "still in the config" limit.
  - The MAP-13 and MAP-14 helper with an empty `shared_scope`.
  - The MAP-16 substring and row-count tests.
  - The MAP-17 exempt forms, caps and bar-to-slash variant.
  - The MAP-19 "dash" filter.
  - The MAP-20 stamp and label patterns.
  - The MAP-21 pattern and its text sources.
  - The MAP-25 and MAP-26 conditions.
  - The MAP-15 conditions (`links.py:419-429`: passes with no slices file, otherwise needs no slice problems and an empty dry run).
- Lines 57-61, rulings:
  - The approver-only list, the session list, the approver-or-cited list and the retired kind all equal `vocabulary.json`.
  - `task-merge` host and reason, `feature` reason, and the `assignee-remove` check against `ongoing.tsv`, which is case-insensitive and refuses everything when the file is absent (`iterplan.py:426-443`).
  - The `dependency` ruling becomes a hard edge only when the value fully matches `KEY` (`workmap.py:665-667`).
  - `ends_7` equals "check map exits 0 and `plan/map.json` exists".
- Lines 65-73, stops:
  - Lock codes, the stop-only `E-ITER-OVERWRITE-REFUSED` (the only stop code written is at `state.py:696`; neither verb declares `writes`), and the run-not-found cases.
  - `ConfigError` is not a `ValueError`, so a rule-breaking config gives `E-ITER-CONFIG-INVALID` with exit 2.
  - `TablesError` and `KeysError` have no `code` and exit 1, so they surface as `E-ITER-USAGE` with exit 1.
  - `E-ITER-NO-OWNER` is raised only by `assign`.

**Not verified (not read, or outside the files you named)**

- `planrecord.py`:
  - The `plan_text`, `sections`, `finish`, `start_text` and `gate_text` bodies.
  - The line 16 claim that `PLAN.md` carries no count block and has a left-out count in section 8.
  - Which sections hold what (MAP-3, 8, 9 and 11).
  - The line 18 claim that the whole owner-facing text is rewritten before the render test. I verified only `workmap.safe`.
- `render.py`:
  - `TITLE_CAP`, `FENCE_CLOSE`, and `render.problems` wording.
  - The MAP-19 claim that the word "dash" in a bare number's surrounding words is skipped.
  - The "template field left unfilled" failure.
- `links.GATE_DECIDES`, and the exact `check_slices` problems behind MAP-15.
- `tables.py` header, width and closed-list rules. I confirmed only the exit code and the absence of an error code.
- `E-ITER-ROUTE-MISSING` (not grepped), and "gate G8" (a label).
- Whether `r["by"]` on `select`-read rulings is filtered upstream. `selection.load_inputs` uses `rulings.read_effective` (`selection.py:331`), so effective rulings are used.

I did not open `.dev/`, `tests/` or any design or planning document. The extra files I read (`vocabulary.json`, `config.py`, `selection.py`, `links.py`, `tables.py` and `keys.py` by grep) were only to confirm values the text names.

Files read:
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md`
- `.../scripts/lib/mapcheck.py`, `workmap.py`, `assignment.py`, `rulings.py`, `state.py`
- `.../scripts/iterplan.py`
