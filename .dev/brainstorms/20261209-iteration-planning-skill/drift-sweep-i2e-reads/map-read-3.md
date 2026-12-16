sha256 of the file the reader was given: c926273017e1cb01903aa7c88dbc5446574e61a943f3a596e01c3bc70e121115
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

# Read of `refs/map.md` against the Wave 7 code

I compared every row and sentence of `refs/map.md` with the code. Two sentences disagree with it, both because they omit something the code enforces. The other defects are wording only. The text's line numbers are from the file as read; code paths are relative to `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`.

## Disagreements (A and O)

**There are no A (text states something wrong) findings.** I checked each stated condition, value, order, count, exit code, error code and file against the code, and none was contradicted.

**O1: MAP-21 row (text line 48), COMPLETE-CLAIMING.**
- Text: "No number with a time unit (minutes or min, hours or hr, days, weeks, months, or h, d, w after a number; a decimal such as 1.5 hours counts)".
- Code, `lib/mapcheck.py:17-19` (`TIME_FIGURE`): the pattern is `(?i)\b\d+(?:\.\d+)?\s*(?:minutes?|mins?|hours?|hrs?|days?|weeks?|months?)\b|\b\d+\s*[hdw]\b(?!\w)`.
- What is missing: the pattern also catches the singular forms (`1 day`, `1 week`, `1 month`, `1 hour`, `1 minute`) and the plural abbreviations `mins` and `hrs`. It is case-insensitive, so `5 H`, `5 D` and `5 W` match too.
- The list reads as the whole set of units, and `days, weeks, months` reads as plural only. A producer could write "1 day" in a reason and expect it to pass. `map_21` (`mapcheck.py:440-456`) would fail it.
- Minor: nothing named rests on it.

**O2: Rulings paragraph (text line 57), COMPLETE-CLAIMING.**
- Text: "`ruling add` refuses a kind outside the list, and a value or key outside the closed set of `pipeline`, `release-status`, `launch`, `feature`, `branch-role` and `gate`."
- Code, `lib/rulings.py:_check_value` (116-221): `ruling add` also refuses a value or key outside a closed set for four more kinds:
  - `person`: the value must be an active person and a candidate for the story (160-166).
  - `theme-owner`: the value must be an active person (167-171).
  - `goal`: the key must be a person id (172-176).
  - `card`: the key must be `<story key>:<card field>` with the field in the card-field list (190-193).
- For every kind in `STORY_KEY_KINDS` (33-50, which includes `person` and `assignee-remove`), the key must also be a story key (120-124).
- The sentence reads as the full list of closed-set refusals. `person` and `theme-owner` are named earlier in the same paragraph, so the omission is visible.
- Minor.

## Notes (N, wording only)

- **N1: "the approver's `task-merge` ruling" (text line 11) and "the approver's `assignee-remove` ruling" (line 13).** `workmap.build_tasks` (`lib/workmap.py:337-345`) and `write_intents` (414-418) never test who wrote the ruling. The approver-only rule is enforced by `rulings.add` (`lib/rulings.py:250-254`) and by MAP-23 (`mapcheck.py:497-502`). Through the verbs the statement holds.
- **N2: "A table ... that is empty" (line 71).** The code (`lib/tables.py:69-70`) refuses a file with no header row at all, a zero-byte file. A table with a header and no rows is read as zero rows and is not refused.
- **N3: "`build map` first rewrites a bare `#123` ... a wide dash to a hyphen" (line 18).** The same rewrite step also does these things, which the sentence does not list:
  - it turns a table bar into a slash (`lib/workmap.py:74`, `lib/planrecord.py:37`);
  - it turns every configured-repository issue key in running text into a full reference (`lib/planrecord.py:86-88`).
- **N4: MAP-20 "followed at once" (line 47).** The label test (`mapcheck.py:425`) starts with `\s*`, so any whitespace, including a line break, may sit between the stamp and its label.
- **N5: MAP-10 "an open question" (line 37).** `questions.tsv` has no state column (`data/tsv-schemas.json:413-420`). `map_10` tests every question row whose key is a story of the map (`mapcheck.py:208-217`).
- **N6: MAP-19 (line 46).** `map_19` drops every render problem containing the word "dash" (`mapcheck.py:419`). Line 18 already says MAP-18 tests the dashes, so a reader is not misled.

## What held (compared and equal)

**Verbs, exit codes and files**
- Line 3: both verbs are registered with no worker (`iterplan.py:1652`, `1705`).
- Line 5, `build map`:
  - It refuses with exit 1 and no code unless wave 6 ended (`iterplan.py:1585-1591`, `state.py:834-835`).
  - It writes `plan/map.json`, `PLAN.md` and one `overview/<person id>.md` per owner (`iterplan.py:1611-1635`).
  - Nothing is written when `problems` is non-empty or a `MapError` or `RenderError` is raised (`iterplan.py:1597-1623`).
  - An overview of a person who no longer owns a story is unlinked (`iterplan.py:1631-1633`).
- Line 6, `check map`:
  - It fails with exit 1 when `plan/map.json` or `PLAN.md` is missing (`iterplan.py:1659-1665`).
  - It rebuilds in memory and compares bytes. The stale message is "plan/map.json is older than the run's files: run build map again" (1668-1677).
  - It then runs the checks over the map, `PLAN.md` and the overviews (1687).
- Line 22, failed-check output:
  - The result line carries `problems` and `first`, and `first` starts with the check id (`iterplan.py:1693`).
  - Every error goes to the receipt's `errors` list as `<id>: <message>` (1694, `state.py:500-529`).
  - `check` catches exactly `KeyError`, `IndexError`, `TypeError`, `ValueError` and `StopIteration`, with the message "the check could not read the map: <name>" (`mapcheck.py:627-636`). Other errors are not caught.
  - `CHECKS` runs `MAP-1` to `MAP-26` (`mapcheck.py:618`).
- Line 61: the end condition equals `ends_7` (`state.py:838-839`).

**Lanes, tasks and story order (lines 10-16)**
- Lane edge kinds are `hard`, `partial` and `planned-order`, with `merge-scope` pairs added unless that closes a cycle. Lanes are topological, listed by their best story, and an edge between two owners never shares a lane (`workmap.py:32`, `133-197`, `230-259`).
- Task names are `<feature id>-<person id>` (`workmap.py:309`).
- Merge proposals (`workmap.py:325-336`):
  - They exist only when `min_stories` is above 0, so none when 0 or unset.
  - Each goes only into the person's largest task.
  - Ties go to the feature listed first in the config, with `other` last.
  - The largest task never gets one.
- A merge needs a `task-merge` ruling whose key and value equal a proposal of the current build. A ruling that no longer matches is skipped without a message (337-345).
- A task id shared by two pairs is added to `problems`, naming both pairs. `build map` then fails with exit 1 and no code (`workmap.py:310-317`, `iterplan.py:1597-1603`).
- The config check also refuses it with `E-ITER-CONFIG-INVALID`, exit 2, over every configured feature plus `other` and every person (`lib/config.py:90-102`, `428-439`).
- The sort order matches: priority (Urgent to Low, else after Low), kind, most direct dependents, Complexity, size, key (`workmap.py:23-31`, `103-113`).
- The unlisted-value rules hold: a missing kind counts as `chore`, an unlisted kind sorts last, a missing Complexity sorts after Complex, and an unlisted size sorts last (`workmap.py:107-111`).
- Dependents are counted over `hard`, `partial` and `planned-order` edges between two plan stories, so two edges of different kinds count twice (`workmap.py:463-466`).
- The kind, priority and size lists equal `data/vocabulary.json` (`card_kinds`, `card_priority`, `card_sizes`).
- Write intents (`workmap.py:410-452`):
  - `assignee-add` is planned when the owner is not assigned.
  - `assignee-remove` is planned only for a ruled login. Every other assigned login becomes a start check.
  - Each intent carries `restricted` and `who` (391-407).
- Start lines (`workmap.py:200-274`):
  - The story before it in the lane is named only when there is no same-owner `hard` or `planned-order` prerequisite. Otherwise the prerequisite is named.
  - An unplanned prerequisite is an outside item, and an other-owner prerequisite is a between-people check.
  - A world state blocks, and so does an assigned login (`workmap.py:526`).
  - Edges to a closed story are ignored.
  - A `completion` or `conditional` edge adds only a note.
  - A `partial` edge adds a note, plus a between-people check when the other owner differs.
  - For a merge-scope pair across owners only the later story waits.
- Map contents and counts (`workmap.py:552-591`): themes with feature, reason and owner; `owner_history` from the previous map; task-merge proposals and merges; `problems`. The counts are as line 16 says.
- `overview_text` writes `Stories:`, `By size:` and `Lanes: n, of which m start now` (`planrecord.py:476-482`). The `PLAN.md` section builders use no counts (the grep for "count" in `planrecord.py` hit only the overview lines).
- Line 18, the render rewrite:
  - The wide-dash, `#123` and `PR 123` rewrites exist (`workmap.py:74-76`, `planrecord.py:83-85`).
  - A bare number or wide dash that is left makes `RenderError` (`render.py:129-134`).
  - An unfilled template field makes `MapError` (`planrecord.py:25-32`).
  - MAP-19 repeats the bare-number test and MAP-18 tests the dashes.

**The 26 checks**
- All 26 rows match their `map_N` functions, except the MAP-21 wording in O1. This covers the detail the row texts claim, for example:
  - MAP-2: the state is read from `keys.tsv`, a missing story counts as open, and the latest of `exclude`, `move` and `include` wins.
  - MAP-3: sections 1 and 5 only.
  - MAP-4: three kinds, prerequisite first.
  - MAP-5: both the `now` test and the resolver test.
  - MAP-6: substring match over the whole start text, which includes the scope, predicate and resolver (`planrecord.py:119-145`).
  - MAP-7: the exempt form `(<name>'s, ...)` matches what `start_text` writes (`planrecord.py:129`).
  - MAP-8: sections 4 and 5, and section 7 for overlaps.
  - MAP-9: the gate rule and the section 11 test.
  - MAP-10: gate test only when the gate is not `none`, start-now test for every map story.
  - MAP-11, MAP-12.
  - MAP-13 and MAP-14: they use `is_candidate` with an empty `shared_scope`, and only `person-ruling` and `picked-up` are exempt in MAP-14.
  - MAP-15: passes with no slices (`links.py:419-429`) and is skipped with no run.
  - MAP-16: substring test for `By size`, rows counted by the `"| "` prefix.
  - MAP-17: the exempt forms (`bounded_forms`) and the fenced `...` rule.
  - MAP-18 to MAP-20.
  - MAP-21: the texts read.
  - MAP-22: the length-3 floor, the `- X is Y (from Z)` exemption for `PLAN.md` only, and the substring match.
  - MAP-23 to MAP-26.

**MAP-2 and `select`**
- `select` overrides state and board from `live/plan-facts.tsv` (`selection.py:342-347`). MAP-2 reads state from `keys.tsv` through `workmap.Inputs.keys`, and the board iteration from `inp.sel.board`, which includes the live override.

**Rulings (lines 55-57)**
- The approver-only list is exactly the ten kinds (`data/vocabulary.json:27-38`).
- The approver-or-cited list is exactly the six kinds (39-46).
- The session kinds are exactly the seven (47-55).
- `by` may be the session or any configured person (`rulings.py:247-249`).
- Key, reason and source are required (243-245).
- The `task-merge` host and reason, the `feature` reason, and the `assignee-remove` login check match (144-159, 138-143).
- The `dependency` ruling becomes a `hard` edge only when `KEY.fullmatch` holds, and otherwise is skipped silently (`workmap.py:665-667`, `33`). `ruling add` rejects only an empty value (`rulings.py:208-221`).

**Stops (lines 63-73)**
- `E-ITER-RULING-INVALID` comes only from `rulings.add` (`rulings.py:53-62`, `224-287`).
- `E-ITER-RUN-LOCKED` (exit 4) comes from a missing lock or another session (`state.py:179-192`).
- `E-ITER-OVERWRITE-REFUSED` (exit 4) comes through `refuse_if_stopped`. The only code that stores a stop is `check_install` (`state.py:696`), and neither verb declares `writes` (`iterplan.py:1652`, `1705`).
- `E-ITER-RUN-NOT-FOUND` (exit 2):
  - no run folder or no `state.json` (`state.py:109-112`);
  - a path leaving the folder (`state.py:55-67`);
  - no `config.lock.json`, or one that is not readable JSON (`iterplan.py:190-204`);
  - no `facts.json` (`iterplan.py:647-653`).
- `ConfigError` is not a `ValueError`, so a readable but broken config gives `E-ITER-CONFIG-INVALID` with exit 2 (`config.py:90-98`).
- `E-ITER-USAGE`: exit 2 from a missing `--run` or a bad argument (`iterplan.py:391-392`, `176-181`). Exit 1 from `TablesError` and `KeysError`, which carry no code and `exit_code` 1 (`tables.py:20-24`, `keys.py:16-22`, `iterplan.py:309-317`).
- The exit-1-without-code list matches the code: wave 6 not ended, a cycle (`workmap.py:189-191`), a render or template failure, a missing or stale map, and a failed check.
- `E-ITER-ROUTE-MISSING` appears nowhere under `scripts/`. `E-ITER-NO-OWNER` appears only in `_assign` (`iterplan.py:1554`).

## Not verified

- **Templates:** I did not read `templates/build/plan-record.md` or `overview.md`. I confirmed only that no section builder in `planrecord.py` uses counts.
- **Caps:** I did not check where `planrecord` actually applies the 300-character cap on carry-over `remaining` and `why` notes, or the 100-character cap on titles (`render.TITLE_CAP = 100`). I read `bounded_forms` and the exempt forms it removes, not whether the build shortens those fields at those caps.
- **Selection:** I did not read `selection.py` end to end. I did not verify "as select rule 3 does" beyond the grep hits at `selection.py:158-169`.
- **Rulings and links:** I did not confirm that `inp.sel.rulings` is the in-force set, which is only inferred from `selection.py:331`. I read only the head and tail of `links.check_slices`, so MAP-15's "link slices have no problems" rests on `repeat_safe` (`links.py:419-429`).
- **Priority default:** `sort_tuple` indexes `card["priority-proposal"]` directly (`workmap.py:107`). A card lacking that key would raise `KeyError` rather than sort after Low. I did not check whether a card can lack it after `parse_cards`.
- **Gate G8:** I did not check the label "gate G8". Only a code comment in `_check_map` names it (`iterplan.py:1656`).

I did not open `.dev/`, `tests/` or any design document.
