sha256 of the file the reader was given: 9d3d954694a7abb3cb5474ebc080c56ccaecb25a3458a886f896ccb4f672a860
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

Read of `refs/map.md` against the code. I found 2 omissions that read as the whole rule (D1, D2), 1 further omission (D3), and 5 wording notes.

## Disagreements (A and O)

**D1. O, COMPLETE-CLAIMING. The task-id collision is stated as a `build map` exit 1, but the config refuses it first with exit 2 and a code.**
- Text, line 11: "the build refuses a task id that two different pairs of feature and person would share". Line 73: "A task id that two pairs of feature and person would share also makes `build map` fail with exit 1 and no error code (the problem names both pairs)."
- Code: every verb opens with `Ctx.config()` (`iterplan.py:190-204`). It calls `config.validate`, and `config.py:430-439` raises `E-ITER-CONFIG-INVALID` (exit 2) when two (feature, person) pairs join to one task id. The loop covers every configured feature id plus `other`, crossed with every person id. `validate` is defined at `config.py:220`.
- The build-time check (`workmap.py:309-317`, failing through `iterplan.py:1597-1603` with exit 1 and no code) is only reached for a pair outside that configured set. For configured features and people, the stop is `E-ITER-CONFIG-INVALID`, exit 2. Line 70 says only "breaks a rule of the config" and does not tie this case to it.

**D2. O, COMPLETE-CLAIMING. The authorship of `exclude`, `person`, `umbrella-real-work`, `gate`, `answer` and `card` is stated as only "the session, or ... the approver".**
- Text, line 57: these kinds "are recorded by the session, or by the approver with the approver's quoted words as the source".
- Code: `rulings.py:247-249` accepts `--by` as any person in the config (`_person(cfg, who) is None` is the only refusal). The quote rule at `rulings.py:255` applies only when `who == approver`. A non-approver configured person records these kinds with no quote.
- `mapcheck.py:493` (MAP-23) accepts any `by` in the person ids or `session`, so the check also lets it pass. The same wider acceptance holds for the session-only kinds.

**D3. O (minor). The `E-ITER-RUN-NOT-FOUND` "no run folder" case leaves out a folder that exists but has no `state.json`.**
- Text, line 69: "`E-ITER-RUN-NOT-FOUND` (exit 2): no run folder, ...".
- Code: `state.py:111-112` raises it (message "no run folder at ...") when the folder is missing or `state.json` is missing. `state.py:55-67` (`safe_join`) raises the same code for a path that leaves the run folder.
- The code and exit are the same, so a reader's action does not change.

## Notes (N)

- **N1, line 6, "a `plan/map.json` that is older than the run's files".** `iterplan.py:1668-1676` compares bytes (`workmap.dumps(fresh) != mp.read_bytes()`), not time. A hand-edited map is refused the same way. The stop message is "plan/map.json is older than the run's files: run build map again".
- **N2, line 47 (MAP-20), "followed at once by its zone label".** The label regex is `\s*\S+ \(zone\)` (`mapcheck.py:425,431`). Any whitespace, a line break included, may sit between the stamp and the label.
- **N3, line 16, "`PLAN.md` has no count block".** True for the map counts. `PLAN.md` still holds a Reason/Count table of left-out issues (`planrecord.py:317`, section 8) and story counts per theme and per task (`planrecord.py:206-216,283`).
- **N4, line 30 (MAP-3), "(story, link, start line, lane, gate)".** This is the wording of the failure message (`mapcheck.py:79`). The test is whole-section text equality (`mapcheck.py:77`), covering owner and dependency rows too.
- **N5, line 12, "most direct dependents".** The count loop at `workmap.py:464-466` has no `from != to` guard, so a self-edge counts as a dependent. `lanes_for` (`workmap.py:142`) and `start_info` (`workmap.py:207`) both exclude self-edges. This is an edge case, and I am not certain a self-edge can reach the edge list.

## What held (compared and equal)

- **Lines 3-6.**
  - `build map`: the wave-6 guard (`iterplan.py:1585`, `state.py:834`); the files it writes; the write order; "Nothing is written" when a problem or a `RenderError`/`MapError` arises (`iterplan.py:1597-1623`); the stale-overview unlink (`iterplan.py:1631-1633`).
  - `check map`: exit 1 when `plan/map.json` or `PLAN.md` is missing, and the stale-map refusal.
- **Lines 10-11.**
  - Lane kinds `hard`, `partial` and `planned-order` plus merge-scope ordering; the cycle message `<person>: a cycle among <keys>`; lane id and lane order by best story.
  - Task id `<feature>-<person>`; the `tasks.min_stories` proposal rule (0 or unset gives none; host = largest, ties to the first-listed feature; the host never gets a proposal); the merge needs a matching ruling.
- **Line 12.**
  - Sort tuple order and every rank list (priority, kind, complexity, size ascending, key).
  - The fallbacks: priority 4, kind chore (absent key) or 9, complexity 3, size 9.
  - The unblocks count over `hard`, `partial` and `planned-order`, deduplicated by (from, to, kind), so two kinds count twice.
- **Line 13.** `assignee-add` and the ruled `assignee-remove`; the other assignees become start checks; the `restricted` and `who` fields (`workmap.py:391-407`).
- **Line 14.** Every blocking condition, including the closed-story skip, the `completion`/`conditional` notes, the `partial` note plus between-people, the later-story-only merge-scope rule, and the lane-predecessor rule that applies only when `waits` is empty.
- **Lines 15-16.** Map contents (themes, owner history built from the prior map, proposals, merges, problems) and the counts keys.
- **Line 18.**
  - Rewrites: `workmap.safe` (`workmap.py:71-76`) and `planrecord.finish` (`planrecord.py:82-85`) rewrite `#123`, `PR 123` and wide dashes.
  - Refusal: `render.check_text` refuses a bare number that is left (`render.py:129-134`).
  - MAP-19: `mapcheck.py:414-420` repeats `render.problems` minus the "dash" messages.
- **Line 20 (MAP-2 paragraph).**
  - State comes from raw `keys.tsv`, and a missing key counts as open.
  - The board comes from `selection.load_inputs`, where `live/plan-facts.tsv` overrides it (`selection.py:333-347`).
  - `include` as in select rule 3 (`selection.py:164`), and the latest of `exclude`, `move` and `include` wins.
- **Lines 22 and 24.**
  - Result line and receipt `errors` format; the "could not read the map" wording and its five caught exception types.
  - There are 26 checks.
- **MAP-1 through MAP-26 rows.** Equal to the code, apart from N2 and N4. The substring and regex details also match:
  - MAP-6 substring over the whole start text.
  - MAP-7 line-level test and the `(Name's, ...)` exemption.
  - MAP-16 substring `By size`, counted rows and the missing-overview test.
  - MAP-17 exemption set, including the bar-to-slash variant and `"..." + FENCE_CLOSE`.
  - MAP-21 text sources and the time regex.
  - MAP-22 names, minimum length 3 and allowed line.
  - MAP-25 and MAP-26, clause by clause.
- **Line 57 (rulings).**
  - The three kind lists match `vocabulary.json` exactly (10 approver-only, 7 session, 6 approver-or-cited).
  - The key, reason and source requirement, and the refusal of kinds outside the list.
  - The closed sets for pipeline, release-status, launch, feature, branch-role and gate; feature's `approver-choice` reason; task-merge's host and `small-task` reason; `assignee-remove`'s assigned login.
  - The `dependency` ruling: the `KEY.fullmatch` form, a non-matching value ignored silently (`workmap.py:665-667`), and `ruling add` accepting any non-empty value (`rulings.py:208-221`).
- **Lines 61-73.**
  - `ends_7`.
  - `E-ITER-RUN-LOCKED` and `E-ITER-OVERWRITE-REFUSED`: no `writes` is declared for either verb (`iterplan.py:1652,1705`), and the stop code can only come from `check_install`.
  - `E-ITER-RUN-NOT-FOUND`: no `config.lock.json`, a config that is not readable JSON, and no `facts.json`.
  - `E-ITER-CONFIG-INVALID`: `ConfigError` is not a `ValueError`, so it is not remapped to `RUN-NOT-FOUND`.
  - `E-ITER-USAGE` exit 2; `E-ITER-USAGE` with exit 1 for `TablesError` and `KeysError`, which have no `code` attribute (`tables.py:20-24`, `keys.py:16-22`, `iterplan.py:310`).
  - The list of exit-1 cases; `E-ITER-ROUTE-MISSING` is absent from the scripts and `E-ITER-NO-OWNER` is raised only by `assign`.

## Not verified

- **`vocabulary.json` pairing at line 44.** I confirmed `data/vocabulary.json` has no per-kind note beyond the lists above.
- **"Open" in MAP-10.** Whether `questions.tsv` holds only open questions. The code applies no status filter (`mapcheck.py:208`); rows come from cards' `open-questions` (`links.py:380-396`).
- **Which lines the build's exit-1 task-id path can still reach.** I did not trace whether `buckets.md` or `themes.tsv` can carry a feature id outside the config.
- **`assignee-remove` source.** `ruling add` validates against `ongoing.tsv`'s assignees (`iterplan.py:429-434`), while the map reads `issues.tsv` (`workmap.py:612-615`). I did not compare their contents.
- **Gate name "G8" and `lib/render.py` beyond the functions named above.**
- **`check_cards`.** I did not trace the card validator for `kind`, only that it checks the field against `card_kinds`.

Files read:
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md`
- `.../scripts/lib/mapcheck.py`, `assignment.py`, `rulings.py`, `workmap.py`, `state.py`, `render.py`, `planrecord.py`, `tables.py`, `keys.py`
- `.../scripts/lib/config.py`, `selection.py`, `links.py` (partial, around the lines cited)
- `.../scripts/iterplan.py`
- `.../data/vocabulary.json`
- `.../templates/build/plan-record.md`
