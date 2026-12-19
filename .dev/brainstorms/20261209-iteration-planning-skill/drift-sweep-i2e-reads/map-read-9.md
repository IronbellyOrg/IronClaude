sha256 of the file the reader was given: a3d2189dca16466e53544dc4708a127f909f5842719a99f5f5189070d651814b
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

**Read verdict:** I found no A (text states something wrong) and two O (text omits something) disagreements. The remaining notes are wording only.

## A and O disagreements

**A: none.** I found no sentence that states a condition the code does not enforce, or a wrong value, order, count, exit code, wave, error code or file.

**O1 (low, not COMPLETE-CLAIMING): where "closed" comes from for start lines.**
- Text, line 14: "Edges to a closed story are ignored".
- Text, line 20: "reads the state of a story from the snapshot's `keys.tsv` (a live read does not change it, whereas for `select` it does ...)".
- Code, `workmap.py:213`: `inp.sel.state_of.get(to) == "closed"`.
- Code, `selection.py:337-347`: `state_of` starts from `keys.tsv`, then each row of `live/plan-facts.tsv` overwrites it.
- Only MAP-2 reads `keys.tsv` unchanged (`mapcheck.py:59`, `inp.keys`). The start-line rule for closed prerequisites uses the live-updated state, and line 14 does not say so. A reader could take it to mean the `keys.tsv` state that line 20 describes.

**O2 (low): errors that are not caught inside a check.**
- Text, line 22: "An error of any other kind is not caught."
- Code, `mapcheck.py:627-633`: only `KeyError`, `IndexError`, `TypeError`, `ValueError` and `StopIteration` are caught.
- Code, `iterplan.py:61-71` and `iterplan.py:406-407`: the driver catches `KNOWN_ERRORS` (`TablesError`, `KeysError`, `ConfigError`, `RulingError`, `GhError`, `BranchError` and others).
- A `TablesError` or `KeysError` raised inside a check (for example from `links.repeat_safe` in MAP-15, which reads tables) is therefore caught by the driver. It ends as a failed result with that error's code and exit code, not a crash. The Stops section covers the table and key case for `E-ITER-USAGE` exit 1 (lines 71, 73). Line 22 does not connect the two.

## Notes (N, wording only)

- **N1, line 6:** "refuses a `plan/map.json` that is older than the run's files". `iterplan.py:1668-1677` refuses on any byte difference between the rebuilt map and the file (`workmap.dumps(fresh) != mp.read_bytes()`), not on age. The next step ("run `build map` again") is the same.
- **N2, line 11:** "A merge takes effect only with the approver's `task-merge` ruling". `workmap.py:338-345` does not look at the ruling's author. The approver-only rule is enforced by `rulings.add` (`rulings.py:250-252`) and afterwards by MAP-23 (`mapcheck.py:497-502`). MAP-25 (`mapcheck.py:572-577`) checks only that a `task-merge` row with the same key and value exists.
- **N3, line 20 and the MAP-2 row:** "takes the board iteration from the live read when one exists". `selection.py:333-346` builds the board from `keys.tsv`, then `board.tsv`, then the live `plan-facts.tsv`. A live "not on board" or "no iteration" value removes the story's entry.
- **N4, MAP-10 row:** "A recommended answer to an open question". `mapcheck.py:208-217` reads every row of `questions.tsv` whose key is a story of the map. It does not filter on "open". The PLAN.md section 3 table (`planrecord.py:202`) does leave out answers `not-now` and `issue-owner-decides`, but MAP-10 does not.
- **N5, MAP-8 row:** the check is satisfied for any story in the plan, because section 4's first table lists every story (`planrecord.py:228-238`). The text matches what the code tests.

## What held (compared and found equal)

**Lines 3 to 6 and the build and check flow**
- `build map` refuses unless wave 6 ended (`iterplan.py:1585`, `state.ends_6`).
- Its outputs are `plan/map.json`, `PLAN.md` and `overview/<person>.md` for each owner.
- Nothing is written when `data["problems"]` is non-empty or `MapError` or `RenderError` is raised (`iterplan.py:1597-1623`).
- A stale overview file of a person who no longer owns a story is deleted (`iterplan.py:1631-1633`).
- `check map` exits 1 when `map.json` or `PLAN.md` is missing, rebuilds in memory, then runs the MAP checks over the map and the texts.

**Lines 10 to 16 (what the map holds)**
- Lane edge kinds (`workmap.LANE_KINDS`, `workmap.py:32`) and topological order by sort tuple.
- Cross-owner edges never share a lane.
- One task per (person, feature), id `<feature>-<person>`.
- Proposal rule: `min_stories > 0`, the host is the largest task with ties going to the first-configured feature (`other` last), and the host never gets a proposal.
- Task-id collision gives a problem and exit 1 with no code (`workmap.py:310-317`).
- The config check lists every feature plus `other`, with every person, and raises `E-ITER-CONFIG-INVALID` exit 2 (`config.py:430-439`, `config.py:90-102`).
- A merge needs a ruling whose key and value equal a current proposal; a non-matching ruling is skipped silently.
- Sort order and defaults: priority (Urgent, High, Medium, Low, else 4), kind order (missing counts as chore, empty or unknown is 9), dependents count (edges of kinds hard, partial and planned-order, deduplicated by kind), Complexity (missing or unknown is 3), size (XS to XL, unknown is 9), then key.
- Merge-scope pairs are ordered by the sort key unless that closes a cycle (`workmap.py:148-160`). Lanes are sorted by their best story.
- Write intents: `assignee-add` when the owner is not assigned, `assignee-remove` only for a ruled login, other logins become start checks, and the writer-restricted `restricted` and `who` fields.
- Start line rules: the lane predecessor is named only when there is no open same-owner hard or planned-order prerequisite; an unplanned prerequisite goes to `external`, another owner's to between-people, and `after-state` edges to the world-state list. Closed targets are ignored. `completion` and `conditional` only add notes. A `partial` edge adds a note, plus a between-people entry when the owner differs. For a cross-owner merge-scope pair only the later story waits. An assignee check clears `now`.
- The `map.json` contents (themes, `owner_history`, proposals, merges, `problems`) and `counts`.
- PLAN.md has the section 8 reasons table and the "Stories" column in the tasks and themes tables (`planrecord.py:205-217`, `planrecord.py:297-300`, `planrecord.py:315-317`).
- The overview carries `Stories:`, `By size:` and `Lanes: n, of which m start now` (`planrecord.py:476-482`).

**Line 18**
- `finish` and `clean_plain` rewrite `#123` to `number 123`, `PR 123` to `pull request 123`, and em and en dashes to a hyphen (`planrecord.py:82-85`).
- `render.check_text` then raises `RenderError`, which gives exit 1 with nothing written.
- MAP-19 drops problems containing "dash".

**Line 20 (MAP-2) and the MAP-2 row**
- State comes from `inp.keys` (`keys.tsv`) and a missing key counts as open.
- The board, ending iteration and plan iteration test is as described.
- The latest of `exclude`, `move` and `include` decides whether the story is exempt.

**Line 22**
- Result line fields `problems` and `first` (starting with `MAP-n:`).
- The `errors` list in the receipt (`state.write_receipt`).
- The wrapped-error message `the check could not read the map: <Type> <msg>` and the five caught exception types.

**The 26 checks table**
- MAP-1, MAP-3 through MAP-9, MAP-11, MAP-12, MAP-16 through MAP-18, MAP-20 through MAP-26, and MAP-19 apart from its "dash" detail (see "Not verified").
- MAP-2, MAP-10, MAP-13, MAP-14 and MAP-15 hold apart from N3 and N4. For MAP-15, `links.repeat_safe` (`links.py:419-429`) agrees: it passes when `slices.tsv` is absent, otherwise it needs no problems and an empty dry run, and the check is skipped when `run is None`.
- MAP-6 includes `fenced` resolver and scope in the start text (`planrecord.py:127`, `planrecord.py:135`).
- MAP-7's allowed between-people pattern is `(Name's, ...)`.
- MAP-17's exemption set is the shortened refs, iteration, carry `remaining` and `why` (cap 300) and selection `detail`, plus the slash-for-bar forms and the `...` before the fence close.
- MAP-21's text sources are the selection row detail and reason, the assignment detail, the rulings' reasons, the cards' `fit-reason` for stories in the map, and each question's answer.
- MAP-22's names come from the facts' repository roles and the `ongoing` branches, with a minimum of 3 characters, and the allowed `- x is y (from z)` line.
- 26 checks total (`CHECKS = range(1, 27)`).

**Rulings section (line 57)**
- The approver-only list of 10 kinds, the approver-or-cited list of 6, and the session kinds all match `vocabulary.json`.
- `assignee-keep` is retired. `ruling add` needs a key, reason and source.
- `task-merge` needs the proposed host and reason `small-task`. `feature` needs reason `approver-choice`.
- `assignee-remove` is checked against `ongoing.tsv` assignees, compared case-insensitively. With no `ongoing.tsv` every such ruling is refused (`iterplan.py:426-443`, `rulings.py:138-143`).
- A `dependency` ruling becomes a hard edge from the key story to the value story, only when the value fully matches the story-key pattern (`workmap.py:665-667`). `ruling add` only requires a non-empty value (`rulings.py:197-221`).

**Ends when and Stops**
- `ends_7` is an ok `check map` receipt plus an existing `map.json` (`state.py:838-839`).
- `E-ITER-RULING-INVALID` is raised only by `ruling add`.
- `E-ITER-RUN-LOCKED` (exit 4) comes from `state.hold`.
- `E-ITER-OVERWRITE-REFUSED` (exit 4) comes only through `refuse_if_stopped`. `stopped` is set only in `check_install` (`state.py:696`), and neither verb registers `writes` (`iterplan.py:1652`, `iterplan.py:1705`).
- The `E-ITER-RUN-NOT-FOUND` (exit 2) cases: no run or `state.json`, a path leaving the run folder, no `config.lock.json`, a non-JSON lock file, no `facts.json`.
- `E-ITER-CONFIG-INVALID` (exit 2) is raised for a config that breaks a rule, and `ConfigError` is not a `ValueError`, so it is not turned into `RUN-NOT-FOUND`.
- `E-ITER-USAGE` is exit 2 for `UsageError`. `TablesError` and `KeysError` carry no code, so they become `E-ITER-USAGE` with exit 1 (`iterplan.py:309-317`, `tables.py:20-24`, `keys.py:16-22`).
- The exit 1 cases with no code, including the message `<person>: a cycle among <keys>` (`workmap.py:189-191`).
- `E-ITER-ROUTE-MISSING` appears nowhere in the scripts, and `E-ITER-NO-OWNER` is raised only in `assign` (`iterplan.py:1554`).

## Not verified

- **Line 20:** that `select` "rule 3" honours an `include` ruling, because `selection.decide` is outside the files you listed.
- **MAP-19 row:** the claim about a bare number "whose surrounding words hold `dash`". `render._bare` returns a window of text around the match (`render.py:107`), which is consistent with the claim, but I did not trace the exact window rule.
- **Gate label G8** in "Ends when", and "the other board writes are planned at wave 10" (line 13). Neither is in the code I read.
- **Config file contents:** whether `config.validate` keeps the `tasks.min_stories` key in its output. I read it only as `inp.cfg.get("tasks")` at `workmap.py:326`.
- **Tasks table:** whether `render.fenced` leaves a person's name intact in the text, which MAP-6 relies on. I assumed it does.
