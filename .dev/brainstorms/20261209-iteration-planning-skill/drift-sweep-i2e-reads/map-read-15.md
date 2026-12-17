sha256 of the file the reader was given: ca0f2ce9c620f7fdb6a59a2211005ba274ccbce0fee0247a9ca391c909ef7bbd
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

**Disagreements (A and O)**

O1. Write intents. Text line 13: "an `assignee-remove` only for a login the approver's `assignee-remove` ruling names; every other login that is assigned stays and becomes a start check."
- Code: `workmap.py:434-449`, in `write_intents`. The remove intent is made only for a login in `inp.assignees.get(k)` that also matches a ruling `(key, login.lower())`. `inp.assignees` comes from `issues.tsv` (`workmap.py:612-615`).
- What is wrong: a ruling that names a login which `issues.tsv` no longer lists for the story makes no intent. It makes no start check either, because the loop only visits logins that are assigned now.
- The text does not say the login must be assigned now in `issues.tsv`. It reads as if a ruling alone makes the intent.
- Line 57 says `ruling add` validates the login against `ongoing.tsv` (`iterplan.py:432-434`, `rulings.py:138-143`). The map reads a different file, and the ref never says so.
- This is not marked COMPLETE-CLAIMING, since "only for" restricts in one direction only.

I found no A-type disagreements: every checked statement of a value, order, count, exit code, error code or file agreed with the code.

**Notes (N)**

N1. Line 6: "refuses a `plan/map.json` that is older than the run's files". The code compares bytes (`iterplan.py:1668-1677`). Any difference between the rebuilt map and the stored one is refused, including a hand edit. It does not compare ages. The message text does say "older than the run's files".

N2. MAP-3: "Sections 1 and 5 of `PLAN.md` equal what `plan/map.json` rebuilds (story, link, start line, lane, gate)."
- `mapcheck.py:73-81` rebuilds from `planrecord.sections(inp, data)`, which uses the map and the run's files.
- Section 5's Dependencies table comes from `inp.edges` (`planrecord.py:251-260`), not from the map.
- Section 1 also holds the Owner column (`planrecord.py:165-177`). The parenthesis leaves it out.
- No action changes, because `check map` refuses a stale map first.

N3. Line 15: "the owners each story has had in earlier builds". `workmap.py:570-574` also puts the story's current owner into `owner_history`.

**What held (compared and equal)**

Verbs and run opening (lines 3-6, 61-73):
- `build map`: refuses unless `ends_6` (`iterplan.py:1585`). It computes the map, `PLAN.md` and every overview before any write (`1604-1623`, then writes at `1624-1635`). It removes overview files for people who own no story (`1631-1633`).
- `check map`: exit 1 when `plan/map.json` or `PLAN.md` is missing (`1659-1665`) or the map is stale (`1669-1677`).
- Failed-check output: the first problem starts with its check id, and every problem is in the receipt `errors` list (`1689-1696`; `state.write_receipt`).
- Caught error types: the check runner catches exactly KeyError, IndexError, TypeError, ValueError and StopIteration, with the message "the check could not read the map" (`mapcheck.py:627-636`). The 26 checks come from `range(1, 27)`.
- "Ends when" is `ends_7`, and G8 appears in `iterplan.py:1656` and `SKILL.md:97`.
- Stops:
  - `hold` raises E-ITER-RUN-LOCKED (exit 4) for no lock or another session, then `refuse_if_stopped`.
  - Neither verb sets `writes`, and the only stop setter is `check_install`, so E-ITER-OVERWRITE-REFUSED appears only on an existing stop.
  - RUN-NOT-FOUND (exit 2): no run folder, no `state.json`, a path leaving the folder, no `config.lock.json`, unreadable JSON, no `facts.json`.
  - CONFIG-INVALID (exit 2) comes from `ConfigError`.
  - TablesError and KeysError carry exit 1 and no code, so they print as E-ITER-USAGE with exit 1 (`iterplan.py:309-317`).
  - The exit-1-with-no-code list matches. E-ITER-NO-OWNER is raised only by `assign`, and E-ITER-ROUTE-MISSING is not raised in any script.

Lanes and tasks (lines 10-12):
- Lanes: `LANE_KINDS` is hard, partial and planned-order, plus merge-scope pairs skipped when they would close a cycle. They are in topological order and sorted by best story. A cross-owner edge never shares a lane. Self-edges are dropped from lanes and fail MAP-4.
- Sort order: the key order, the rank tables, the defaults (priority 4, kind chore then 9, complexity 3, size 9) and `unblocks` all match. `unblocks` counts the LANE_KINDS edges once per (from, to, kind), deduplicated in `load_inputs` `add` (`workmap.py:619-623`).
- Tasks and proposals:
  - Task ids are `<feature>-<person>`.
  - Proposals appear only when `min_stories` is above 0, and only toward the largest task, with ties going to the first-listed feature and `other` last. The largest task never gets a proposal.
  - A merge needs a `task-merge` ruling that equals a current proposal; otherwise it is skipped silently.
  - The config check on task-id collisions is at `config.py:430-439`. The build's own collision problem is at `workmap.py:310-317`, which gives exit 1 and no code.

Write intents and start lines (lines 13-14):
- `assignee-add`, the writer-restricted `who` and `restricted` fields, the other assigned logins becoming start checks, and the other board writes being planned at wave 10 (`iterplan.py:1787`) all match.
- Start lines: the lane-predecessor rule, external items, between-people for another owner's hard, planned-order and partial edges, the completion and conditional notes, world states and assignee checks all match.
- Closed-story edges are ignored using `sel.state_of`, which `keys.tsv` supplies and the live read overrides. The merge-scope "later story waits" rule matches.

`plan/map.json` contents and counts (lines 15-16):
- Contents: the list matches the keys of `data`.
- Counts: the counts block matches. `PLAN.md` has no count block in its template. It has the section 8 Reason/Count table, story counts in the task and theme tables, and the section 12 "N stories have no Priority" line.
- Overviews: each overview repeats its owner's counts.

Render rules (line 18): the `finish` and `safe` rewrites, the `check_text` refusal, and the dash and bare-number rules match. MAP-19 drops problems containing "dash", and the +-20-character window can hold "dashboard".

Checks:
- MAP-1 to MAP-26: every row agrees with `map_1` to `map_26`. That includes:
  - MAP-2's keys.tsv, board.tsv and live-read precedence, and its `latest(exclude, move, include)` rule.
  - MAP-13's use of `effective_access`; intake only produces write, read, none or unknown (`intake.py:432-439`).
  - MAP-16's row-count and `| Feature` header rules.
  - MAP-17's exempt forms and caps (100 and 300).
  - MAP-20's regexes, MAP-21's regex and the texts it reads, and MAP-22's branch sources, 3-character minimum and allowed line pattern.
  - MAP-23's tests, and MAP-25's and MAP-26's sub-rules.
- Edge cases confirmed: the `(Name's, ...)` between-people form in MAP-7 matches `planrecord.py:129` and `263`. MAP-6's resolver and scope inclusion matches `planrecord.py:127-135`. MAP-15 passes with no `slices.tsv` or no run (`links.py:419-429`).

Rulings (lines 55-57):
- The 10 approver-only kinds, 6 approver-or-cited kinds and 7 session kinds match `vocabulary.json` exactly.
- Every ruling needs a key, reason and source. The retired kind `assignee-keep` is refused. A `task-merge` ruling needs the proposed host and the reason `small-task`. A `feature` ruling needs `approver-choice`.
- An `assignee-remove` login is checked against `ongoing.tsv` without regard to case, and with no `ongoing.tsv` every such ruling is refused.
- A `dependency` ruling becomes a hard edge only when its value is a full story key (`workmap.py:665-667`), with no message otherwise.

**Not verified**

- I did not read `tsv-schemas.json` (the closed-list contents), `live.py`, `writeplan.py` or the body of `links.check_slices` beyond `repeat_safe` (MAP-15's "link slices have no problems" rests on the `repeat_safe` docstring and call).
- I did not read how `keys.tsv` and `board.tsv` rows are produced upstream, how `facts.json["repositories"][..]["roles"]` is built (MAP-22), or the `themes.py` and `cards.py` parsers.
- I did not open `.dev/` or `tests/`.
