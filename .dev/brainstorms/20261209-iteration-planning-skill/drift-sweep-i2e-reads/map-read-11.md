sha256 of the file the reader was given: 7fc8831bfb54c3a8247048413213263c3e24648758b3a6e910ea411841b85fcf
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

I found no A-level disagreements, one small O, and a few N wording points. Everything else I checked agrees with the code. One doubt could not be settled from the listed code, and it is under "not verified".

## Disagreements (A and O)

**O-1: MAP-4, self-edge case (degenerate).**
- Text: "`MAP-4` | Two stories of one owner joined by a lane edge (hard, partial or planned-order) sit in one lane, the prerequisite first."
- Code:
  - `mapcheck.py:84-97` (`map_4`) has no `from != to` guard. For an edge whose `from` equals `to`, `a` and `b` are the same story, so `b["position"] >= a["position"]` is always true. The check reports "X must come before X in one lane".
  - `workmap.py:139-143` (`lanes_for`) skips self-edges with `e["from"] != e["to"]`.
  - `workmap.py:207` (`start_info`) skips self-edges with `e["to"] == key`.
  - Nothing at the edge sources refuses a self-edge. The `add` function at `workmap.py:619-632` only drops duplicates and empty ends, and the card source at `workmap.py:634-637` only tests `KEY.fullmatch(d)`.
- What is wrong: a card that lists its own key in `hard-depends-on` builds a map (`build map` exits 0) and then fails `check map` on MAP-4. The text reads as the whole rule and names only the case of two stories.
- The same self-edge is also counted in `unblocks` at `workmap.py:464-466`. The text's "edges that point to it from a story of the plan" is literally satisfied there, so I report no disagreement for line 12.

## Notes (N)

- **N-1, "refuses a `plan/map.json` that is older than the run's files".**
  - `iterplan.py:1668-1669` compares the rebuilt map's bytes with the file. It does not test age or modification time.
  - `build` is also given the existing map as `prior` (`workmap.py:456`, `572-574`).
  - An input change that leaves the map's bytes unchanged is not refused.
  - The code's own message says "older".
- **N-2, "the owners each story has had in earlier builds".** `owner_history` also holds the story's current owner (`workmap.py:574`: `{*old, was, stories[k]["owner"]}`). MAP-7 relies on this, because it skips stories whose list has fewer than 2 entries (`mapcheck.py:144`).
- **N-3, MAP-3 "(story, link, start line, lane, gate)".**
  - The code compares whole sections 1 and 5 for equality (`mapcheck.py:76-80`).
  - Section 1 also holds the Owner column.
  - Section 5 also holds the Prerequisite and Evidence columns (`planrecord.py:165-176`, `251-276`).
  - The parenthetical lists only some of what is compared.
- **N-4, "Each overview repeats its owner's story count, size counts and lane counts".** `map.json` holds only per-owner story and start-now lane counts, plus by-size counts over all owners (`workmap.py:552-569`). The per-owner size counts are computed in `planrecord.py:458-465`, not repeated from the map.
- **N-5, "A merge takes effect only with the approver's `task-merge` ruling".** `build_tasks` (`workmap.py:338-345`) does not test who recorded the ruling. The author is enforced by `ruling add` (`rulings.py:250-254`) and later by MAP-23 (`mapcheck.py:497-502`).
- **N-6, line 14, "the start line names it only when the story has no `hard` or `planned-order` prerequisite of the same owner".**
  - The code uses `waits`, which holds same-owner, planned, non-closed prerequisites only (`workmap.py:213-232`, `260-263`).
  - The closed-edge exemption is stated in a later sentence of the same paragraph, so this is only a reading-order point.
- **N-7, `dependency` ruling "fully the form of a story key".** The value is `.strip()`ped before `KEY.fullmatch` (`workmap.py:666`). A value with surrounding spaces still counts.
- **N-8, "A failed MAP check prints one result line".** There is one line per `check map` call, not per failing check (`iterplan.py:1690-1696`). The text's later wording, "the number of problems and the first one", shows it means the call.

## What held (compared, no disagreement)

**Verbs and run opening**
- `build map` refuses unless wave 6 ended (`state.ends_6` at `state.py:834-835`; `iterplan.py:1585-1591`).
- `build map` writes `plan/map.json`, `PLAN.md` and `overview/<person>.md`, one per owner. All texts are built before any write, and stale overview files are deleted (`iterplan.py:1597-1635`).
- `check map` exits 1 when the map or `PLAN.md` is missing, when the map is stale, and when a MAP check fails. It reads overviews from `overview/*.md` (`iterplan.py:1655-1702`).

**Lanes, order and tasks**
- Lane edge kinds are `hard`, `partial` and `planned-order` (`LANE_KINDS`, `workmap.py:32`). `merge-scope` pairs come from `overlaps.tsv` and are skipped when they would close a cycle (`workmap.py:148-160`). Lanes are sorted by their best story (`workmap.py:194-196`).
- The sort key order is priority, kind, dependents, Complexity, size, key (`workmap.py:103-113`).
  - The rank lists match: priority (4 for other values), kind (default `chore`, 9 for an unknown or empty value), Complexity (3), size (9).
  - Dependent counting matches the text, including "different kinds count twice, same kind once" (`workmap.py:464-466` with the dedupe at `619-632`).
- Task ids and proposals:
  - Task ids are `<feature>-<person>` (`workmap.py:309`).
  - Proposals use `tasks.min_stories` and go only to the largest task, with ties to the first feature listed. `other` ranks last and the host gets no proposal (`workmap.py:325-336`).
  - A merge needs a ruling matching a proposal. A non-matching ruling is skipped silently (`workmap.py:337-345`).
  - The config check refuses two pairs that share a task id with `E-ITER-CONFIG-INVALID`, exit 2 (`config.py:428-439`, `ConfigError.exit_code = 2`).
  - `build map` records a problem and exits 1 with no code if a pair still reaches the build (`workmap.py:309-317`; `iterplan.py:1597-1603`).

**Write intents and start lines**
- Write intents:
  - `assignee-add` is made when the owner is not assigned.
  - `assignee-remove` is made only for a ruled login. Every other assigned login becomes a start check.
  - Each intent carries `restricted` and `who` (`workmap.py:391-452`).
- Start lines:
  - The blockers are the previous story, an outside item, a prerequisite of another owner, a world state and another assigned login (`workmap.py:200-274`, `523-526`).
  - Closed edges are ignored, using the live-replaced `state_of` (`selection.py:337-347`).
  - `completion` and `conditional` edges add notes. `partial` adds a note plus a between-people check when the owners differ. For a merge-scope pair, only the later story waits.

**Map contents and counts**
- `map.json` holds themes (feature, reason, owner), `owner_history`, `task_merge_proposals`, `task_merges` and `problems` (`workmap.py:575-591`).
- The count fields match line 16 (`workmap.py:552-569`).
- `PLAN.md` has a left-out count by reason in section 8, story counts in the task and theme tables, and the "no Priority" count in section 12 (`planrecord.py:205-217`, `277-286`, `311-326`, `389-406`).
- The overview carries `Stories:`, `By size:` and `Lanes: n, of which m start now` (`planrecord.py:476-482`).

**Render rules**
- `finish` rewrites `#123`, `PR 123` and wide dashes, then `render.check_text` refuses a leftover bare number. `fill` refuses an unfilled template field. `build map` catches both and exits 1 (`planrecord.py:25-32`, `77-108`; `iterplan.py:1622-1623`).
- MAP-18 tests dashes. MAP-19 drops problems containing "dash" (`mapcheck.py:406-420`).

**MAP-2 paragraph**
- State comes from `inp.keys` (`keys.tsv`) with a default of open (`mapcheck.py:59`).
- The board iteration comes from `keys.tsv`, then `board.tsv`, then the live read. The live read pops a story that is not on the board or has no iteration (`selection.py:333-347`).
- An `include` ruling exempts the story only if it is the latest of exclude, move and include (`mapcheck.py:62-66`).

**Check runner and receipts**
- `MAP-1` to `MAP-26` exist (`mapcheck.py:618`). The runner catches exactly `KeyError`, `IndexError`, `TypeError`, `ValueError` and `StopIteration`, with the message "the check could not read the map: <Name> <exc>" (`mapcheck.py:627-636`).
- The result line carries `problems` and `first` (`iterplan.py:1693`). The receipt's `errors` list holds every `ID: message` (`iterplan.py:1694`).
- `KNOWN_ERRORS` includes `TablesError` and `KeysError`, both exit 1, which fall through to `E-ITER-USAGE` (`iterplan.py:61-71`, `309-317`; `tables.py:23`; `keys.py:21`).
- `RenderError` and `MapError` are not in `KNOWN_ERRORS` and not in the runner's caught tuple. The text says only that "any other kind is not caught", which is correct.

**The 26-check table, each row against its function**
- MAP-1 to MAP-26 all match, including every parenthetical about substring tests:
  - MAP-6, MAP-7, MAP-16, MAP-17, MAP-19, MAP-20, MAP-21 and MAP-22.
  - The MAP-17 exempt forms and caps (100 and 300) match `bounded_forms` and `planrecord.py:321` and `334-338`.
  - The fenced `...>>` exemption matches `mapcheck.py:374`.
  - The MAP-13 and MAP-14 `shared-scope` exclusion is absent because the helper passes `shared_scope=set()` (`mapcheck.py:272-274`, `288-290`).
- MAP-5, MAP-9, MAP-10, MAP-11, MAP-12, MAP-23, MAP-24, MAP-25 and MAP-26 match their rows without needing a parenthetical.

**Rulings section**
- The approver-only list has 10 kinds, the approver-or-cited list has 6, and the session list has 7. They partition the 23 kinds in `vocabulary.json:2-55`.
- The `assignee-keep` retirement, the exit-4 quote rule, the `task-merge` and `feature` reason rules, and the `assignee-remove` check against `ongoing.tsv` all match (`rulings.py:239-260`, `138-159`; `iterplan.py:426-443`).
- The `dependency` ruling becomes a hard edge from the key to the value only when the value fully matches the story-key form (`workmap.py:665-667`).

**Stops and ends-when**
- `E-ITER-RUN-LOCKED` is exit 4 (`state.py:179-192`).
- `E-ITER-OVERWRITE-REFUSED` appears only through a stored stop. Both verbs register with `writes=()`, and the only code that sets a stop uses that code (`iterplan.py:1652`, `1705`; `state.py:696`).
- `E-ITER-RUN-NOT-FOUND` is exit 2 for each listed case (`state.py:109-112`, `55-67`; `iterplan.py:190-204`, `647-653`).
- `E-ITER-CONFIG-INVALID` is exit 2.
- `E-ITER-USAGE` is exit 2 for UsageError (`iterplan.py:392`, `404-405`) and exit 1 for table and key errors.
- Exit 1 with no code: a cycle with the message `<person>: a cycle among <keys>` (`workmap.py:189-191`), unfinished wave 6, and a render or template failure.
- `E-ITER-NO-OWNER` is raised only in `assign` (`iterplan.py:1554`), and `E-ITER-ROUTE-MISSING` appears nowhere under `scripts/`.
- `ends_7` is `check map` ok plus `plan/map.json` existing (`state.py:838-839`).

## Not verified

- "The other board writes are planned at wave 10, not here." I saw only that `plan-writes` is registered at wave 10 and writes `apply-plan.tsv` (`iterplan.py:1787-1850`). I did not read what rows it plans, so I cannot confirm the claim.
- The "gate G8" label.
- Whether the `PLAN.md` and overview templates carry other counts or other lines starting with `| `. I did not open `templates/build/plan-record.md` or `overview.md`. The MAP-16 row count depends on the overview having only the one table.
- `links.apply_links`, `links.check_slices` and `GATE_DECIDES` internals beyond the regex and `repeat_safe`. The MAP-15 and MAP-10 rows are checked only at the call sites.
- Where exactly `themes.py` and `cards.py` produce the `kind` and `Complexity` values.
- `tsv-schemas.json` closed lists.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`: `refs/map.md`, `scripts/lib/mapcheck.py`, `scripts/lib/assignment.py`, `scripts/lib/rulings.py`, `scripts/lib/workmap.py`, `scripts/lib/state.py`, `scripts/lib/config.py`, `scripts/lib/tables.py`, `scripts/lib/keys.py`, `data/vocabulary.json`, and the relevant parts of `scripts/iterplan.py`. I also read parts of `scripts/lib/selection.py`, `scripts/lib/render.py`, `scripts/lib/planrecord.py` and `scripts/lib/links.py` (not in your list), because the text's sentences describe behavior defined there.
