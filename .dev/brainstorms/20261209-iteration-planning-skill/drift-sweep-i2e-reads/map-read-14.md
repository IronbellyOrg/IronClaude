sha256 of the file the reader was given: fa70f3a572628ea1e6f15eaee8bd08f5875092e32cbec828469d79061f1e908a
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

**Disagreements (A and O)**

No A (states something wrong) found. One O (omission):

O-1. MAP-13 row (map.md line 40: "has write access to its repository (the stricter of the config and the live read)"). MAP-14 (line 41) says "tested as in MAP-13", so it inherits the same gap. The text reads as the whole rule, so I mark it COMPLETE-CLAIMING.
- Code: `mapcheck.py:270-283` and `286-302` call `assignment.is_candidate` (`assignment.py:103-107`), which calls `selection.effective_access` (`selection.py:113-119`).
- That function takes the stricter value only when the live read is one of `none`, `read` or `write` (`selection.py:29`, `:117`). Otherwise it returns the config value.
- A failed live read is stored as `unknown` (`intake.py:437-439`). A repository that is not in scope gets no live entry (`intake.py:419-420`). Both cases use the config value (`assignment.py:3-4` also says so).
- What is wrong: the text omits the "live read unknown or missing, so the config value counts" case.

**Notes (N)**

- N-1. Line 6, "refuses a `plan/map.json` that is older than the run's files". The test is not about age. `iterplan.py:1668-1669` rebuilds the map and refuses on any byte difference from the file on disk. The code's own message (`iterplan.py:1674`) uses the word "older".
- N-2. Line 15, "the owners each story has had in earlier builds". `workmap.py:570-574` builds a sorted set of the earlier owners, the previous map's owner and the current owner. So the list also holds the current owner and is not in time order.
- N-3. Line 18, "Owner-facing text goes through `lib/render.py`". The rewriting of `#123`, `PR 123` and wide dashes is done in `planrecord.py:77-108` (`finish`) and `workmap.py:71-76` (`safe`). `render.py:129-134` (`check_text`) only does the final refusal, and `render.py:84-89` builds the references.
- N-4. MAP-3 row, "(story, link, start line, lane, gate)". The code compares whole sections 1 and 5 (`mapcheck.py:73-81`). Section 1 also has an Owner column (`planrecord.py:165-176`). Section 5 also has dependency evidence and the between-people list (`planrecord.py:268-275`). The parenthesis is the code's own message text (`mapcheck.py:79`) and is not a full list.
- N-5. Line 10, "An edge between two owners never shares a lane; it becomes a start check 'between people'". Line 14 gives the exceptions, and they match the code: an edge to a closed story is ignored (`workmap.py:213-214`) and a merge-scope pair makes only the later story wait (`workmap.py:244-259`).

**What I compared and found equal**

- **Lines 3-6 (the two verbs):**
  - `build map` refuses unless wave 6 ended, with exit 1 and no code (`iterplan.py:1585-1591`).
  - A cycle or a task-id clash stops it before any write (`1597-1603`), as does a render or template error (`1622-1623`).
  - Writes are `plan/map.json`, `PLAN.md` and `overview/<id>.md`. Stale overview files are deleted only after all text built (`1624-1635`).
  - `check map` refuses with exit 1 when `plan/map.json` or `PLAN.md` is missing or the map is stale (`1658-1677`).
  - It then runs the checks over the map, `PLAN.md` and the overviews (`1687`).
  - Neither verb has a `writes` entry (`1652`, `1705`).
- **Line 10 (lanes):**
  - Lane edge kinds are hard, partial and planned-order (`workmap.py:32`), plus merge-scope pairs.
  - Merge-scope is skipped when it would close a cycle (`workmap.py:148-160`).
  - Lanes are per owner, in topological order, listed by best story (`workmap.py:169-197`).
- **Line 11 (tasks):**
  - Tasks are one per owner and feature, named `<feature>-<person>`.
  - Proposals use `tasks.min_stories` with 0 or unset meaning none (`workmap.py:326-336`).
  - The host is the largest task, ties to the earlier feature, and the largest task gets no proposal.
  - A merge needs a ruling that still equals a proposal, and a stale ruling is skipped silently (`workmap.py:338-345`).
  - The config check refuses duplicate task ids with `E-ITER-CONFIG-INVALID` and exit 2 (`config.py:430-439`). `build map` reports them with exit 1 and no code (`workmap.py:309-317`, `iterplan.py:1597-1603`).
- **Line 12 (story order):**
  - The sort key order is priority, kind, dependents, Complexity, size, then key (`workmap.py:103-113`).
  - The ranks, the defaults (`chore` for a missing kind, 4 for a bad priority, 3 for a bad Complexity, 9 for a bad kind or size) and the kind list all match.
  - Dependents count hard, partial and planned-order edges (`workmap.py:464-466`).
  - Edges are de-duplicated per kind (`workmap.py:620-622`).
  - The merge-scope tie-break is as stated.
- **Line 13 (write intents):**
  - `assignee-add` is planned when the owner is not assigned. `assignee-remove` is planned only for a ruled login. Every other login becomes a start check.
  - Each intent carries `restricted` and `who` (`workmap.py:391-452`).
- **Line 14 (start lines):**
  - The blockers match: the previous story, an outside item, an owner-to-owner start check, a world state and another assigned login (`workmap.py:200-274`, `525-526`).
  - Closed-story edges are ignored using `state_of`, which is keys.tsv replaced by the live read (`selection.py:337-347`).
  - Completion and conditional edges only add notes, and a partial edge adds a note and a between-people check across owners.
- **Lines 15-16 (map contents and counts):**
  - The map holds themes, `owner_history`, task-merge proposals and merges, and `problems` (`workmap.py:575-591`).
  - The counts match (`workmap.py:552-569`). The PLAN.md counts match (`planrecord.py:205-216`, `285-295`, `315-317`, `389-406`).
  - The overview counts match (`planrecord.py:476-482`).
- **Lines 18 and 73 (render rules):**
  - `finish` rewrites wide dashes, `#n` and `PR n` (`planrecord.py:82-85`). It then calls `check_text`, which refuses.
  - An unfilled template field raises `MapError` (`planrecord.py:25-32`). `build map` turns both into exit 1 (`iterplan.py:1622`).
- **Line 20 (MAP-2 sources):**
  - The state comes from keys.tsv only, and a missing story counts as open (`mapcheck.py:59`).
  - The board comes from keys.tsv, replaced by board.tsv, then by the live read (`selection.py:333-347`).
  - The latest of exclude, move and include decides the include exemption (`mapcheck.py:62-66`).
- **Line 22 (failure output):**
  - The result line carries the problem count and the first problem, which starts with its check id (`iterplan.py:1693`). The receipt `errors` list holds all of them (`1694`).
  - The five caught error types and the message match (`mapcheck.py:627-636`).
  - A table or key error is not caught by the runner. It gets `E-ITER-USAGE` with exit 1 (`tables.py:20-24`, `keys.py:16-22`, `iterplan.py:309-317`).
- **Lines 26-53 (the check table):** I compared every row with its `map_N` function, and all except MAP-13 and MAP-14 (see O-1) match.
  - There are 26 checks (`mapcheck.py:618`).
  - MAP-1 to MAP-12 and MAP-15 to MAP-26 match, including the regexes in MAP-20, 21 and 22 and the allowed-place line in MAP-22.
  - MAP-15 matches `links.repeat_safe` (`links.py:419-429`), which checks slice problems and the dry run, and passes when there are no slices.
  - MAP-17's exempt set matches `bounded_forms` (`mapcheck.py:383-402`), including the `...>>` rule.
  - MAP-16's header and `By size` behaviours match (`mapcheck.py:344-356`).
  - MAP-6's check includes resolver and scope text, because `start_text` puts them in (`planrecord.py:119-145`).
- **Line 57 (rulings):**
  - The approver-only list (10 kinds), the cited-quote list (6) and the session list (7) match `vocabulary.json` (lines 27-55).
  - The retired kind and the author and quote rules match (`rulings.py:239-259`).
  - The `task-merge`, `feature` and `assignee-remove` value checks match (`rulings.py:138-159`, `iterplan.py:426-443`).
  - The `dependency` ruling needs a full story key in its value, and anything else is ignored silently (`workmap.py:665-667`).
- **Lines 61-73 (end condition and stops):**
  - The end condition matches `ends_7` (`state.py:838-839`).
  - Exit codes and error codes match (`state.py:109-116`, `179-192`, `iterplan.py:190-204`).
  - The only stop code ever stored is `E-ITER-OVERWRITE-REFUSED` (`state.py:696`).
  - `E-ITER-NO-OWNER` appears only in `assign` (`iterplan.py:1554`), and `E-ITER-ROUTE-MISSING` appears nowhere under `scripts/`.

**What I did not read or could not verify**

- I did not read the template files `templates/build/plan-record.md` and `overview.md`. So I did not check that the section headings `## n.` exist there, or that `{{...}}` fields are the only placeholders.
- I did not read `cards.py`, so I did not verify how a card's `kind` or `priority-proposal` is parsed or defaulted. I only checked what `workmap.py` does with them.
- I did not read the body of `links.apply_links` or `links.check_slices`. I read only the `repeat_safe` wrapper and `GATE_DECIDES`, and I did not test that regex against sample answers.
- I did not read `live.py`, so I did not check the values of `NOT_ON_BOARD` and `NO_ITERATION`. I took their effect from `selection.py:342-346`.
- I did not check what happens if a required run table is absent. `workmap.py:608-611` calls `tables.read` directly on four tables (selection.tsv, assignment.tsv, themes.tsv, keys.tsv). A missing file there would be an uncaught file error, not a coded stop. The text does not claim otherwise. I did not check whether wave 6 ending guarantees those files exist.
- Beyond the files you named, I also read `selection.py`, `render.py`, `planrecord.py`, `links.py` (the `repeat_safe` and `GATE_DECIDES` parts) and `intake.py:410-450`, only to settle claims the named files cite.
