# Task 8 reads: work-map checks

## Check bodies read

All in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py` unless said otherwise. The check count is the range bound of `CHECKS` (`:623`, `range(1, 27)`), 26, and `./artifacts/t8-ids.log` shows the 26 `def map_<n>(` equal the 26 table ids.

- MAP-1 `:44-52`, MAP-2 `:55-68`, MAP-3 `:71-79`, MAP-4 `:82-95`, MAP-5 `:98-116`, MAP-6 `:119-135`, MAP-7 `:138-153`, MAP-8 `:156-180`.
- MAP-9 `:184-201`, MAP-10 `:204-216`, MAP-11 `:219-228`, MAP-12 `:231-265`, MAP-13 `:268-281`, MAP-14 `:284-300`, MAP-15 `:303-308` (with `lib/links.py:419-429`, `repeat_safe`), MAP-16 `:311-357`, MAP-17 `:360-400`.
- MAP-18 `:404-409`, MAP-19 `:412-418`, MAP-20 `:421-435`, MAP-21 `:438-454`, MAP-22 `:457-485`, MAP-23 `:488-508`, MAP-24 `:511-518`, MAP-25 `:522-583`, MAP-26 `:586-620`, `check` `:626-642`.
- `scripts/lib/assignment.py:59-117` (`area_owner`, `excluded_by`, `fits_light`, `is_candidate`), read for MAP-13 and MAP-14.
- `scripts/lib/workmap.py`: `:23-33` (ranks and `LANE_KINDS`), `:103-113` (`sort_tuple`), `:133-197` (`lanes_for`), `:200-274` (`start_info`), `:293-387` (`build_tasks`), `:391-452` (`writer_restricted`, `write_intents`), `:456-610` (`build`, with the cross-owner cycle check at `:476-493`), `:624-709` (`load_inputs`: the five sources of edges).
- `scripts/iterplan.py:1588-1711` (`_build_map`, `_check_map`), `scripts/lib/themes.py:34-39,174-199,300-304` (`ORDER_KINDS`, `find_cycle`, the only line holding `E-ITER-CYCLE`), `scripts/lib/rulings.py:138-166` (what `ruling add` checks for `assignee-remove`, `feature`, `task-merge`), `scripts/lib/render.py:111-134` (`problems`, `check_text`), `scripts/lib/planrecord.py:108` (`finish` calls `check_text`), `templates/build/plan-record.md` (12 sections, no count block), `templates/build/overview.md` and `planrecord.py:460-483` (the `Counts` block of an overview), `scripts/lib/state.py:511-545` (receipts folder).
- `grep -rn "E-ITER-ROUTE-MISSING" scripts` finds nothing (`./artifacts/t8-cycle.log`). `E-ITER-NO-OWNER` is raised only at `scripts/iterplan.py:1560` (wave 6).

## Conditions of the named rows, row by row

Each condition of the function body, and the words of `refs/map.md` that carry it (checked row by row after writing):

- MAP-2 (`:55-68`): (a) `keys.state` of a story is not `open` -> row: "Every story is open". (b) `board` of the story is non-empty, the story is not in the `owner-added` set of the selection rows, and the board value is neither the plan's iteration nor the ending iteration -> row: "Its board iteration is empty, the plan's iteration or the ending one; a story whose selection reason is `owner-added` is exempt from the iteration test". Both present.
- MAP-12 (`:231-265`): (a) a planned `assignee-remove` write whose (story, login, lower-case) has no `assignee-remove` ruling -> row: "Every planned `assignee-remove` has an `assignee-remove` ruling for that story and login". (b) the owner's login is neither among the issue's assignees nor in a planned `assignee-add` -> row: "the owner of each story is assigned on the issue or has a planned `assignee-add`". (c) another assigned login that is neither in a planned removal nor in the story's `assignee_checks` -> row: "every other login assigned on the issue has a planned removal or is one of the story's start checks". All three present.
- MAP-13 (`:268-281`): (a) owner `status` is not `active`; (b) `is_candidate` fails: no write access (stricter of config and live), a capability the card needs is missing, or the person has `load: light` and `fits_light` fails (card size not in the profile sizes, a gate kind other than none, or an excluded tag applies); the `shared-scope` tag never applies because the helper has an empty `shared_scope`. Row: "is active, has write access to its repository (the stricter of the config and the live read), has every capability the card needs and, for a person on a light load, the story fits the light profile (size in the profile, no gate, none of the profile's exclusions) ... except that the `shared-scope` exclusion ... is not tested here". All present.
- MAP-22 (`:457-485`): names are the role branches of the facts' repositories plus the branches of `ongoing.tsv`, of 3 or more characters; a name counts only as a whole name (not inside a longer word); the generated branch-role lines of `PLAN.md` are removed first; overviews are searched whole. Row: "No branch name of 3 or more characters that the run knows (...) appears as a whole name in `PLAN.md` or an overview; the generated branch-role lines of `PLAN.md` are the one allowed place". All present.
- MAP-23 (`:488-508`): (a) kind in the vocabulary's ruling kinds; (b) non-empty reason and source; (c) `by` is a person id or `session`; (d) an approver-only kind needs `by` equal to the approver and a quoted source. Row carries all four.
- MAP-25 (`:522-583`): duplicate task ids; a merged task named by two hosts; a merged task that is also a task; a (person, feature) pair with neither a task nor a host; a task whose person has no story; a task id that is not `<feature>-<person>`; a merge across people; held stories differing from the plan's stories or a story's task not live; a story in a task of another person or neither its own nor a host that merged it; `task_merges` against `merged_from` in both directions; a merge without a `task-merge` ruling. Row carries all.
- MAP-26 (`:586-620`): theme twice; feature not configured and not `other`; reason outside `listed`, `meaning`, `none`, `approver-choice`; a listed theme not in its listed feature or without the reason `listed` unless a `feature` ruling exists for it; `other` with a reason other than `none` or `approver-choice`; reason `none` outside `other`; a story whose feature differs from its theme's. Row carries all.

## Where the patch's text said something this code does not

The patch hunk for `refs/map.md` did not apply as it stands (it describes the later branch in places). I wrote the file from the patch text and the code above. Corrections:

1. Lane edges: the patch text and the old text both said `merge-scope` is an edge of the lane. In the code `LANE_KINDS` is `hard`, `partial`, `planned-order` (`workmap.py:32`); merge-scope pairs enter `lanes_for` as ordered pairs only (`:148-160`). MAP-4 checks only the three kinds. Written that way.
2. The patch said a task-merge ruling exists "for a person with more stories than `min_stories`" in the old text; the code proposes for a task with fewer stories than `min_stories` (`workmap.py:335`). The patch had it right; kept.
3. Start lines: the patch said the story before it in its lane blocks. The code adds the previous story only when the story has no same-owner prerequisite (`workmap.py:260-263`). Corrected. It also said blocking includes "a world state"; kept, and a cross-owner `partial` edge also gives a between-people check (`:219-228`), added.
4. Write intents: the patch said "The other board writes are planned at wave 10, not here". On this branch `plan-writes` (wave 10) exists and writes `apply-plan.tsv`, so that is true; the text now also says nothing in this version writes to the board.
5. The cycle check: the patch described only the in-lane cycle. The code also checks the whole graph of planned stories when no other problem was found (`workmap.py:476-493`). Added, with the message form for both.
6. `E-ITER-CYCLE`: the old Stops line listed it as raised here. The only line of code holding the text is `themes.py:303`, a wave 3 problem line. `E-ITER-ROUTE-MISSING` is raised by no script. `data/error-codes.json` lists `E-ITER-CYCLE` for waves "3, 7" and `E-ITER-ROUTE-MISSING` for waves "7, 8"; the data file is not changed here (recorded for the design page).
7. MAP-13: the patch said "the owner must pass the candidate test of `assign`, except `shared-scope`". The row now spells out the filter, because `is_candidate` also tests the light profile's size and gate.
8. MAP-22: the patch's row lacked "as a whole name"; added (`:476-479`). MAP-26: the patch said "a reason from the closed list"; the list is now written out (`FEATURE_REASONS`, `:23`).
9. MAP-2 paragraph: the patch said the ruling is "honoured as select rule 3 does". The code exempts rows whose selection reason is `owner-added` (`:59`); written that way.
10. Stops: `build map` and `check map` have no `writes`, so they raise neither `E-ITER-OVERWRITE-REFUSED` nor `E-ITER-RULING-INVALID` themselves; the line now says when each can appear.

## Requirements versus code

The planning skill's requirements file is not in this checkout; the points below come from `evidence/revised-design.md` section 1.2 (DV15) and are NOT re-read against the file.

- MAP-12: the code reads it as the ruled `assignee-remove` (with the retired `assignee-keep` gone); DV15 says the check changed when `assignee-keep` was retired.
- MAP-25 and MAP-26: not in the requirements table (DV15). The code has them (`mapcheck.py:522-620`).
- Lane order: `sort_tuple` (`workmap.py:103-113`) starts with the card's `priority-proposal` (`:107`), while DV15 says the requirements read Priority live from the organization field. Trace: `priority-proposal` is a card field the worker writes from the closed list `card_priority` (`cards.py:133,279`); a grep of `scripts` for `priority-proposal|Priority` finds no read of a live Priority field (`planrecord.py:345-406` only shows the card's value). The board's Complexity comes from `fields.tsv` of the snapshot (`workmap.py:691-693`, `:110`). Recorded: the card value is not filled from the live field by this code.
- Added for the design page: the cross-owner cycle check of `build` (point 5) and `E-ITER-CYCLE` listed for wave 7 in the data file (point 6).
