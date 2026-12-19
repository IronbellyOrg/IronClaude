sha256 of the file the reader was given: 596f46905f079f6d8fc7d7b472a449097648f911953055aeafc5f3929995c138
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

**Result:** I found no place where the text states something the code contradicts (A). I found one omission (O) and a few wording notes (N). Every row of the 26-check table was compared against its `map_N` function.

## Disagreements (A and O)

**O-1 (COMPLETE-CLAIMING, minor): which dashes count as "wide".**
- Text: MAP-18 says "No dash wider than a hyphen appears in `PLAN.md` or an overview." Line 18 says "no wide dash is used" and that `build map` rewrites "a wide dash to a hyphen".
- Code:
  - `render.py:15-18` defines only `EM_DASH` (U+2014) and `EN_DASH` (U+2013).
  - `mapcheck.py:410` tests only those two.
  - `render.py:118` tests only those two.
  - `planrecord.py:83` and `workmap.py:74` rewrite only those two.
- What is wrong: the text reads as the whole rule for dashes wider than a hyphen. Other wide dashes, such as U+2015 or U+2212, are neither rewritten nor flagged.

## Notes (N)

- **N-1, line 15, "the owners each story has had in earlier builds".** `workmap.py:574` builds the list from the older list, the previous map's owner, and the current owner. The list therefore always includes the current owner. MAP-7 relies on this when it skips stories with fewer than 2 entries (`mapcheck.py:144`).
- **N-2, line 10, "An edge between two owners never shares a lane; it becomes a start check 'between people'."** This is true for `hard`, `planned-order` and `partial` edges (`workmap.py:219-238`). A merge-scope pair across owners gives a start check only to the later story (`workmap.py:244-259`). `completion` and `conditional` edges give only a note (`workmap.py:215-218`). Line 14 states all of this, so the line 10 sentence is just broader than the code.
- **N-3, line 22, "the driver still reports a known error ... with its own code and exit".** `TablesError` (`tables.py:20-24`) and `KeysError` (`keys.py:16-22`) carry no code. The driver gives them `E-ITER-USAGE` (`iterplan.py:310`) with their own exit 1. Under Stops the text says exactly this.
- **N-4, MAP-3, "(story, link, start line, lane, gate)".** The words are the failure message (`mapcheck.py:79`). The check compares sections 1 and 5 as whole text (`mapcheck.py:77`), so an owner or evidence cell that differs also fails.
- **N-5, line 12, "most direct dependents".** `workmap.py:465` does not exclude an edge from a story to itself, so a self-edge counts the story as its own dependent. This is consistent with the words "from a story of the plan".
- **N-6, line 5, what `build map` writes.** It also updates `state.json` (generation and map hash) through `state.note_map_written` (`iterplan.py:1627`, `state.py:566-574`). It reports `generation` and `merges` on the result line (`iterplan.py:1645-1646`). The text does not mention either, and its list of written files matches the declared `outputs`.

## What held (compared and equal)

**Line 3 and lines 5-6, the two verbs.**
- Lines 5 and 73: the wave 6 refusal is exit 1 with no code (`iterplan.py:1585-1591`, `state.py:834`).
- Line 5: nothing is written when the problems list, `MapError` or `RenderError` stops the build (`iterplan.py:1597-1623`).
- Line 5: stale overviews are deleted (`iterplan.py:1631-1633`).
- Line 6: `check map` exits 1 when `map.json` or `PLAN.md` is missing, or when the rebuilt bytes differ (`iterplan.py:1659-1677`).

**Lines 10-16, what the map holds.**
- Lane edge kinds are `hard`, `partial` and `planned-order` (`workmap.py:32`). Merge-scope pairs are added unless that closes a cycle (`workmap.py:148-160`).
- Lanes are in topological order and sorted by their best story (`workmap.py:176-196`).
- Task names are `<feature>-<person>` (`workmap.py:309`).
- The merge proposal rule: `min_stories` greater than 0, host is the largest task with ties to the feature listed first and `other` last, and the host gets no proposal (`workmap.py:326-336`).
- The config check covers every feature plus `other` against every person, with `E-ITER-CONFIG-INVALID` and exit 2 (`config.py:430-439`, `config.py:101-102`).
- The build-time task id collision is a problem string, so `build map` fails with exit 1 and no code (`workmap.py:310-317`, `iterplan.py:1597-1603`).
- A merge takes effect only when the ruling matches a current proposal, and a non-matching ruling is skipped silently (`workmap.py:338-345`).
- The sort order, step by step:
  - Priority: Urgent, High, Medium, Low, otherwise 4.
  - Kind: the 7-item list, with a missing `kind` counted as `chore` and anything else 9.
  - Dependents: counted per edge kind, deduplicated by (from, to, kind) in `add` (`workmap.py:619-632`).
  - Complexity: Simple, Medium, Complex, otherwise 3.
  - Size: from the `card_sizes` order, otherwise 9.
  - Then the key (`workmap.py:23-30`, `workmap.py:103-113`).
- Write intents: `assignee-add` for an unassigned owner, `assignee-remove` only when ruled, other logins become start checks, plus the writer-restricted fields (`workmap.py:391-452`).
- `map.json` contents: themes, `owner_history`, proposals, merges and `problems` (`workmap.py:575-591`).
- The counts keys and what each overview repeats (`workmap.py:552-569`, `planrecord.py:457-482`).
- `PLAN.md` section 8 counts by reason, task and theme tables carry story counts, and section 12 says how many stories lack a Priority (`planrecord.py:313-326`, `planrecord.py:205-217`, `planrecord.py:277-285`, `planrecord.py:389-406`).

**Line 14, start lines.**
- The previous story is named only when no same-owner `hard` or `planned-order` prerequisite exists (`workmap.py:260-263`).
- Outside items go to `external`, other-owner prerequisites go to `between`, and world states and assignee checks block `now`.
- Closed prerequisites are skipped (`workmap.py:213`).
- `completion` and `conditional` edges add notes only (`workmap.py:215-218`).
- `partial` adds a note and, across owners, a `between` check (`workmap.py:219-229`).
- For a merge-scope pair across owners, only the later story waits.

**Lines 18 and 20, text rewriting and MAP-2.**
- Line 18: the `#N` and `PR N` rewrites and `render.check_text` refusing with `RenderError` (`planrecord.py:77-108`, `render.py:129-134`).
- Line 20: MAP-2's state comes from `keys.tsv` with a default of open (`mapcheck.py:59`).
- Line 20: the board comes from `keys.tsv`, then `board.tsv`, then the live read (`selection.py:333-347`).
- Line 20: the include exemption matches select rule 3 (`selection.py:164`).
- Line 20: the latest of exclude, move and include wins (`mapcheck.py:62-65`).

**Line 22, failed checks.**
- The result line has `problems` and `first` as `<id>: <msg>`, and the `errors` list goes into the receipt (`iterplan.py:1690-1696`).
- The five caught exception types and the `the check could not read the map` message (`mapcheck.py:627-636`).

**Table rows MAP-1 to MAP-26.**
- MAP-1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24, 25 and 26 match their `map_N` functions, including every parenthetical quirk the text names.
- MAP-4: the self-edge failing.
- MAP-6: the writer and between-people exceptions, and the plain substring match.
- MAP-7: the earlier owner still in the config, only `PLAN.md`, and the `(Name's, ...)` exception.
- MAP-13: no `shared-scope` test, because the helper has an empty set.
- MAP-15: `links.repeat_safe`, which returns true when there are no slices and runs `check_slices` plus a dry-run `apply_links` (`links.py:419-429`); `run is None` skips the check.
- MAP-16: the `| Feature` header filter, the substring match on `By size`, and the owner-with-no-overview check.
- MAP-17: the five exempt forms plus the fenced `...>>` form, each bar-to-slash variant, and the plain `...|…` search after removal.
- MAP-19: `"dash" not in p`.
- MAP-20 and MAP-21: both regexes and the five text sources.
- MAP-22: the regex for the allowed line, the 3-character floor, and no allowed place in overviews.
- MAP-25: all clauses.
- MAP-26: all clauses.
- MAP-18 matches apart from the width point in O-1.
- MAP-3: sections 1 and 5 only.
- The table has exactly 26 rows, and `CHECKS` covers 1 to 26.

**Line 57, rulings.**
- The approver-only set (10 kinds), the approver-or-cited set (6) and the session set (7) equal `vocabulary.json:27-55`.
- `ruling add` refusals: retired kind, kind outside the list, needs key, reason and source, and the quote rule with exit 4 (`rulings.py:239-259`).
- The `task-merge` checks (host from `plan/map.json` proposals, reason `small-task`) and the `feature` reason `approver-choice` (`rulings.py:144-159`).
- The `assignee-remove` check against `ongoing.tsv` assignees, case-insensitive, with no `ongoing.tsv` meaning all refused (`rulings.py:138-143`, `iterplan.py:426-443`).
- The `dependency` rule: hard edge through `KEY.fullmatch`, other forms ignored silently, and `ruling add` accepting any non-empty value (`workmap.py:665-667`, `rulings.py:208-221`).

**Lines 59-73, ends and stops.**
- `ends_7` is the latest `check map` receipt for wave 7 being ok, plus `map.json` existing (`state.py:838`).
- `E-ITER-RULING-INVALID` is raised only by `ruling add`.
- `E-ITER-RUN-LOCKED`: no lock or another session, exit 4 (`state.py:179-191`).
- `E-ITER-OVERWRITE-REFUSED`: only through a stored stop, since `writes=()` for both verbs (`state.py:716-723`, `state.py:696`).
- `E-ITER-RUN-NOT-FOUND` cases: no run folder or `state.json`, a path leaving the run folder, `config.lock.json` missing or unreadable, and `facts.json` missing (`state.py:109-112`, `state.py:55-67`, `iterplan.py:190-204`, `iterplan.py:647-653`).
- `E-ITER-CONFIG-INVALID` has exit 2.
- `E-ITER-USAGE`: missing `--run` gives exit 2, and table and key errors give exit 1.
- The empty file gives "no header row" (`tables.py:69-70`).
- Neither `E-ITER-ROUTE-MISSING` nor `E-ITER-NO-OWNER` is raised in these verbs; the only hit is `iterplan.py:1554`, in `assign`.

## Not verified

- The `G8` gate label.
- Whether the templates (`plan-record.md`, `overview.md`) carry any counts, which bears on "`PLAN.md` carries none of these counts as a block". I did not open the templates, only `planrecord.py`.
- Whether every parsed card always has a `kind` key.
- `live.NOT_ON_BOARD` and `live.NO_ITERATION` semantics (`live.py` unread).
- What the exact `GATE_DECIDES` regex catches in MAP-10 (I saw only that it exists and its shape).

Files read were under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`: `refs/map.md`, `scripts/iterplan.py`, `data/vocabulary.json`, `scripts/lib/` (`mapcheck.py`, `workmap.py`, `rulings.py`, `state.py`, `config.py`, `tables.py`, `keys.py`, `assignment.py`, `planrecord.py`, `render.py`), parts of `selection.py` and `links.py`.
