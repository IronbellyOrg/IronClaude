sha256 of the file the reader was given: 57b82dd25854fed803e63357a4fd82ce132e49c1d00f5993f200ac806031b24d
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

Read of `refs/map.md` against the code. I found 1 wrong statement (A), 2 omissions (O) and 6 wording notes (N). (The reader's seventh note, N7, is listed below with the others.)

Paths below are relative to `SKILL` = `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol`. I also read `lib/config.py`, `lib/tables.py`, `lib/keys.py`, `lib/planrecord.py`, `lib/render.py`, `lib/selection.py`, `data/vocabulary.json` and `templates/build/plan-record.md`, because several sentences rest on them.

## Disagreements (A and O)

**A1. Counts paragraph.** Text: "`PLAN.md` has no count block."
- `SKILL/scripts/lib/planrecord.py:312-317` builds PLAN.md section 8 with a `Reason | Count` table. It counts the left-out issues per selection reason.
- `SKILL/templates/build/plan-record.md` places that section in PLAN.md as `{{SECTION_8}}`. Sections 4 and 6 also carry per-task and per-theme story counts (`planrecord.py:205-217`, `277-286`).
- The text's own sentence is about the map's counts of stories, tasks, features and lanes. PLAN.md has no such block (`planrecord.py:162-424`). Read as written, though, the sentence is false, because PLAN.md does hold a counts table.
- Whether "count block" meant the map's counts or any counts table is the one doubt here.

**O1. Story order, dependents.** Text: "so a dependent with two edges to it counts twice".
- The count is `unblocks[e["to"]] += 1` over `inp.edges` (`SKILL/scripts/lib/workmap.py:464-466`).
- `inp.edges` is deduplicated on (from, to, kind) by `add` (`workmap.py:619-632`). Two edges of the same kind from different sources collapse into one and count once. Examples are a card's `hard-depends-on` plus a `dependency` ruling, or a card plus a buckets row.
- Only edges of different kinds (for example `hard` and `planned-order`) count twice.
- The text reads as the whole rule (COMPLETE-CLAIMING).

**O2. `ruling add` empty-value refusals.** Text: "an empty value for `move`, `dependency`, `route`, `scope`, `note`, `start`, `answer` and `config-change`".
- `rulings.py:172-176` also refuses an empty `goal` value ("the value is the goal text").
- `rulings.py:177-185` also refuses an empty `branch-role` value ("the value is the branch name").
- Neither is in the empty-value list. In the later sentence `goal` is grouped with "a value or key outside the closed set", but its value is free text and only has to be non-empty.
- The list reads as complete (COMPLETE-CLAIMING).
- The path is `SKILL/scripts/lib/rulings.py`.

## Notes (N)

- **N1. Stale map.** Text: "refuses a `plan/map.json` that is older than the run's files". The test is byte inequality between the file and the in-memory rebuild (`SKILL/scripts/iterplan.py:1668-1669`). Any difference fails, whether the file is older or hand-edited.
- **N2. MAP-20.** Text: "followed at once by its zone label". The label regex starts with `\s*` and takes any non-space token as the short name (`SKILL/scripts/lib/mapcheck.py:425`). Any whitespace, a newline included, may sit between the stamp and the label.
- **N3. Owner history.** Text: "the owners each story has had in earlier builds". The stored list also includes the story's current owner (`workmap.py:572-574`).
- **N4. Themes in `map.json`.** Text: "each theme with its feature, reason and proposed owner". Each theme row also holds a `stories` list (`workmap.py:530-537`).
- **N5. Overview counts.** Text: "Each overview repeats its owner's ... size counts". Per-owner size counts are not in `map.json`. `counts.by_size` is over all owners, and the overview computes its own per-owner sizes (`planrecord.py:458-465`).
- **N6. MAP-7 exemption.** Text: "except inside a between-people mention". The exemption is only the parenthesised form `(<name>'s, ...)` up to the first `)` (`mapcheck.py:150-152`). The generated mentions have that form (`planrecord.py:129`, `263`).
- **N7. Complexity.** Text: "a story with no Complexity on the board sorts after Complex". A Complexity value outside the three also sorts there (`workmap.py:110`, `.get(..., 3)`). The text states the outside-the-list rule for priority, kind and size, but not for Complexity.

## What held

- **Verbs and writes.**
  - `build map` refuses unless wave 6 ended, with exit 1 and no code (`iterplan.py:1585-1591`).
  - It writes `plan/map.json`, `PLAN.md` and one overview per owner, and writes nothing on a problem, render error or unfilled field (`iterplan.py:1597-1635`).
  - It removes the overview of a person who no longer owns a story (`iterplan.py:1631-1633`).
  - `check map` exits 1 when `map.json` or `PLAN.md` is missing, or the map is stale, with the quoted messages.
- **Rewrites in `build map`.** The `#123`, `PR 123` and wide-dash rewrites match `workmap.safe` and `planrecord.finish` (`workmap.py:71-76`, `planrecord.py:82-108`). The refusal comes from `render.check_text`, caught at `iterplan.py:1622`. MAP-18 and MAP-19 split the dashes and bare numbers as stated.
- **Lanes.**
  - They are built from `hard`, `partial` and `planned-order` edges plus merge-scope pairs, in topological order, and listed by best story.
  - Merge-scope ordering is skipped when it would close a cycle.
  - A cycle gives `<person>: a cycle among <keys>` with exit 1.
- **Task proposals.**
  - The task id is `<feature>-<person>`.
  - A proposal goes to the person's largest task, never to the largest itself, and only when `min_stories` is above 0.
  - Ties go to the feature listed first in the config, and `other` ranks last.
  - A merge needs a `task-merge` ruling whose key and value equal a proposal, and a mismatch is skipped silently.
- **Duplicate task ids.** The config check refuses two feature-and-person pairs that share an id, across every feature plus `other` with every person, as `E-ITER-CONFIG-INVALID` with exit 2 (`config.py:430-439`, `95`, `102`). `build map` fails with exit 1 and no code, with the problem naming both pairs (`workmap.py:309-316`).
- **Sort key.**
  - Priority (Urgent, High, Medium, Low, else last), then kind (a missing `kind` counts as `chore`, an empty or unknown one sorts last), then dependents, then Complexity.
  - Then size (the vocabulary order XS, S, M, L, XL is smallest first), then key.
- **Write intents.** An `assignee-add` is made when the owner is not assigned, an `assignee-remove` only for a ruled login, and every other login becomes a start check. Each intent carries the restricted flag and who could write instead (`workmap.py:391-452`).
- **Start lines.**
  - The previous story in the lane is named only when there is no open same-owner `hard` or `planned-order` prerequisite.
  - Outside items, other-owner prerequisites, world states and other assigned logins all block starting now.
  - Closed targets are ignored, and `completion` and `conditional` edges only add notes.
  - A `partial` edge adds a note, plus a between-people check when the owners differ.
  - A merge-scope pair across owners makes only the later story wait.
- **Other map contents.** The contents list of `map.json` matches, including the `problems` list. The counts match: stories, tasks, features and lanes, plus per owner the stories and the lanes that start now, plus sizes over all owners.
- **MAP-2 and its paragraph.**
  - State comes from `keys.tsv`, a story missing from it counts as open, and the board comes from the live read when one exists (`selection.py:333-347`).
  - The latest of `exclude`, `move` and `include` wins, as in select rule 3 (`selection.py:157-165`).
  - Select takes its state from the live read and MAP-2 does not, as stated.
- **Receipt and error reporting.** The result line is `problems=<n> first="MAP-x: ..."`, and every problem goes to the receipt `errors` list. The caught-error list matches exactly: `KeyError`, `IndexError`, `TypeError`, `ValueError`, `StopIteration`, with message `the check could not read the map: <Name> <exc>`. The count of 26 checks is right.
- **MAP checks.** The table rows for MAP-1, 3 to 6, 8 to 14, 16 to 19, 21 to 26 match their functions. I checked these in particular:
  - MAP-16: substring `By size`, rows counted not compared.
  - MAP-17: exemption forms, bar-to-slash variant, fenced `...` before the closing sign.
  - MAP-21: regex units, decimals, the texts read.
  - MAP-22: names of 3 or more characters, the one allowed line form.
  - MAP-25: all clauses. MAP-26: all clauses, with the reason list `listed`, `meaning`, `none`, `approver-choice`.
- **Rulings.**
  - The approver-only list, the approver-or-cited list and the session list match `vocabulary.json`, and `assignee-keep` is the retired kind.
  - Refusals match: unknown kind, retired kind, bad `--by`, bad `--supersedes`, the `STORY_KEY_KINDS` rule, the closed-set kinds, `task-merge` host and reason, `feature` reason, `assignee-remove` login.
  - The quoted-words rule (exit 4) and the approver-only rule (exit 2) are as written.
  - A `dependency` ruling value needs a full story-key match, and others are ignored silently (`workmap.py:665-667`).
- **Stops.**
  - Exit codes and conditions hold for `E-ITER-RUN-LOCKED`, `E-ITER-OVERWRITE-REFUSED` (neither verb declares `writes`), `E-ITER-RUN-NOT-FOUND`, `E-ITER-CONFIG-INVALID` and `E-ITER-USAGE`. `ConfigError` is not a `ValueError`, so a readable but invalid config is not turned into RUN-NOT-FOUND.
  - Table and key errors carry no code, so they report as `E-ITER-USAGE` with exit 1 (`tables.py:23`, `keys.py:21`, `iterplan.py:309-317`).
  - `E-ITER-RULING-INVALID` is raised only in `rulings.py`.
  - `E-ITER-NO-OWNER` appears only in `assign` (`iterplan.py:1554`), and `E-ITER-ROUTE-MISSING` does not appear in the scripts at all.
- **End condition.** "Ends when `check map` exits 0 and `plan/map.json` exists" matches `state.py:838-839`.

## Not verified

- MAP-15: whether `links.repeat_safe` also covers "the link slices have no problems" and passes when the run has no link slices. `lib/links.py` was not read.
- MAP-10: `links.GATE_DECIDES`, and whether every row of `questions.tsv` is an "open" question. The code applies no status filter.
- The label "gate G8" is not in any file I read.
- MAP-19: the claim that a bare number near the word `dashboard` is not reported. `render.problems` puts about 20 characters of context in its messages (`render.py:107`), so it is plausible but not tested.
- MAP-20: the exact shape `render.time_label` writes. Line 98 gives `YYYY-MM-DD HH:MM <tzname> (<zone>)`, which fits the regex, but I did not trace every caller.
- The "no `>` survives inside it" reasoning behind the fenced-text exemption, and the 300-character cap behaviour of `render.fenced`.
- The `data/tsv-schemas.json` closed lists behind "a cell outside its closed list".
- A self-edge (a story that depends on itself) would count in the dependents tally (`workmap.py:464-466`). I did not trace whether input loading can produce one.
