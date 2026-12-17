sha256 of the file the reader was given: 7d0bf207e849cb9510a99b758cfa55c2e582730324e18740d828dab9ffef509c
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

I found one omission (O) and no places where the text states something wrong (A). The other findings are wording-only notes (N).

## Disagreements (A and O)

**O-1: the check on an `assignee-remove` ruling's login reads a different file from the one `build map` reads.**
- Text (refs/map.md:57): "an `assignee-remove` ruling names a login assigned on the issue."
- Code: `ruling add` builds its context in `iterplan.py:426-443` (`ruling_context`). It fills `ctx["assignees"]` only from the `assignees` column of `ongoing.tsv`, split on commas and spaces. `rulings.py:138-143` refuses the ruling unless the login is in that list, compared case-insensitively. Without `ongoing.tsv` the list is empty, so every such ruling is refused.
- `build map` and `check map` take the assigned logins from the `assignees` column of `issues.tsv` (`workmap.py:612-615`, `workmap.py:422`). So the text names the issue as the source, but `ruling add` actually checks `ongoing.tsv`.
- The key must also be a story key (`rulings.py:33-50, 120-124`). The text does not say this. Its wording ("this ref does not list all of those checks") covers it, which is why I rate it low impact.

I found no COMPLETE-CLAIMING omission anywhere else in the text.

## Notes (N, wording only)

- **N-1.** MAP-18 ("No dash wider than a hyphen") and line 18 ("no wide dash"): the code tests only U+2014 and U+2013 (`render.py:15-18`, `mapcheck.py:410`). Other wide dashes are not tested.
- **N-2.** MAP-6 ("the whole start text"): the text tested is `planrecord.start_text`, built before issue references are expanded (`mapcheck.py:125`, `planrecord.py:119-145`). Issue keys are still markers at that point, so a person's name inside an issue title is not seen. Resolver, scope, predicate and notes are seen.
- **N-3.** MAP-20 ("followed at once"): the label pattern starts with `\s*` (`mapcheck.py:425`), so whitespace, including line breaks, may sit between the stamp and its label.
- **N-4.** Line 22 ("An error of any other kind is not caught"): the check runner catches only the five named types (`mapcheck.py:627-633`). A `KeysError` or `TablesError` raised inside a check reaches `main`, which reports it as `E-ITER-USAGE` with exit 1 (`iterplan.py:406-407`, `iterplan.py:309-317`). The Stops section already covers that case.
- **N-5.** Line 6 ("older than the run's files"): the stale test is a byte comparison of the rebuilt map with the file on disk (`iterplan.py:1668-1669`). Any difference gives the "older" message, not only age.
- **N-6.** Line 14 ("only when the story has no `hard` or `planned-order` prerequisite of the same owner"): a closed prerequisite is skipped first (`workmap.py:213-214`). A story whose only same-owner prerequisite is closed still gets the lane predecessor named. The text's later sentence "Edges to a closed story are ignored" covers this.

## What held

I compared every item below against the code and found it equal.

**Procedure and verbs (lines 3-6, 18)**
- Both verbs read only run files and the skill's own templates, with no worker (`iterplan.py:1582-1705`).
- `build map` refuses unless wave 6 ended, which means `ends_6` (`iterplan.py:1585`, `state.py:834`).
- All three outputs are built before any is written (`iterplan.py:1604-1635`). A cycle, a task-id clash, a render error or an unfilled template field gives exit 1 with nothing written.
- A person who no longer owns a story loses their overview file (`iterplan.py:1631-1633`).
- `check map` refuses with exit 1 when `plan/map.json` or `PLAN.md` is missing. It rebuilds the map in memory and refuses a stale file. It then runs the checks.
- `finish` rewrites `#123` to `number 123`, `PR 123` to `pull request 123` and wide dashes to a hyphen, then `check_text` refuses (`planrecord.py:77-108`).
- MAP-19 skips problems whose message holds "dash", including the `dashboard` case (`mapcheck.py:414-420`, `render.py:107, 119, 123, 125`).

**Lanes, tasks and what the map holds (lines 10-16)**
- Lane edges are `hard`, `partial` and `planned-order`, plus `merge-scope` ordered by the sort key unless it would close a cycle. They are listed in topological order, and lanes sort by their best story (`workmap.py:133-197`).
- Cross-owner edges never share a lane. They become "between people" start checks.
- The sort order held in full: priority, kind, dependents, Complexity, size, key. That includes every default and fallback rank the text names (empty or unknown priority after Low, missing `kind` as chore, unknown or empty `kind` last, missing Complexity after Complex, unknown size last).
- The dependents count follows the text, including counting edges of two kinds twice and one kind once, any owner, and only stories in the plan (`workmap.py:103-113, 464-467`, `workmap.py:617-622`).
- Task naming, the `tasks.min_stories` proposal rule and the host choice (largest task, ties to the feature listed first, `other` last) held (`workmap.py:293-351`).
- A merge takes effect only on a ruling whose key and value equal a current proposal. A stale ruling is skipped with no message (`workmap.py:338-345`).
- The config check refuses clashing task ids with `E-ITER-CONFIG-INVALID`, exit 2, over every feature plus `other` and every person (`config.py:428-439`, `config.py:101-102`, `config.py:95`). `build map` refuses a leftover clash with exit 1 and no code (`workmap.py:309-317`, `iterplan.py:1597-1603`).
- Write intents held (`workmap.py:410-452`, `workmap.py:391-407`):
  - `assignee-add` for an owner who is not assigned yet.
  - `assignee-remove` only for a ruled login that is assigned.
  - Every other assigned login becomes a start check.
  - Each intent carries the restricted flag and who could write instead.
- Start lines held (`workmap.py:200-274`, `workmap.py:523-526`):
  - Each of the following blocks a start, with the lane predecessor named only when no same-owner prerequisite waits: an outside item, a between-people check, a world state, or another assigned login.
  - `completion` and `conditional` edges add only a note.
  - A `partial` edge adds a note, plus a between-people check when the other story has another owner.
  - Edges to closed stories are ignored.
  - For a merge-scope pair across owners only the later story waits.
- The plan-writes verb (`_plan_writes`, `apply-plan.tsv`) is documented as wave 10 (`iterplan.py:1786-1787`), which matches "planned at wave 10".
- The contents of `plan/map.json` held (`workmap.py:552-591`): themes, owner history from the prior map, proposals and merges, `problems`, and all the counts named in line 16.
- The counts in the overviews and in `PLAN.md` held (`planrecord.py:205-217, 297-304, 315-326, 457-483`). Section 8 has the left-out reason counts, and the task and theme tables have story counts.

**MAP-2 through MAP-26 (lines 20 and 26-53)**
- The line-20 paragraph and the MAP-2 row held (`mapcheck.py:55-70`, `selection.py:157-165, 331-347`):
  - State comes from `keys.tsv`, with a missing row counted as open.
  - The board iteration includes the live read.
  - The latest of `exclude`, `move` and `include` decides the exemption.
- Every row from MAP-1 through MAP-26 held, including the details of MAP-6, MAP-16, MAP-17, MAP-19, MAP-20, MAP-21, MAP-22 and MAP-25.
- The runner holds 26 checks in `CHECKS` (`mapcheck.py:618`) and catches the five named exception types. Its message is "the check could not read the map: <name> ...".
- The result line and receipt behaved as described. The line carries the problem count and a first problem that starts with its check id (`iterplan.py:1689-1695`), and the receipt `errors` list holds one `<id>: <msg>` per problem (`iterplan.py:297-306`).

**Rulings (line 57)**
- The approver-only list of 10 kinds, the 7 session kinds, and the 6 "approver or cited" kinds held (`vocabulary.json:2-55`).
- The retired kind `assignee-keep` is refused (`rulings.py:239-240`).
- Approver-only kinds are refused unless the author is the approver, with exit 4 when the quote is missing (`rulings.py:250-254`).
- The `task-merge` rules held: key and value must equal the last map's proposal, and the reason must be `small-task` (`rulings.py:152-159`).
- The `feature` rules held: the reason must be `approver-choice` (`rulings.py:144-151`).
- A `dependency` ruling makes its key's story wait on its value. A value that is not exactly a story key is ignored without a message, while `ruling add` accepts any non-empty value (`workmap.py:665-667`, `rulings.py:197-221`).

**Ends when and Stops (lines 61-73)**
- `ends_7` needs a good `check map` receipt and `plan/map.json` on disk (`state.py:838`).
- `E-ITER-RULING-INVALID` is raised only in `rulings.py`.
- `E-ITER-RUN-LOCKED`, exit 4, for no lock or another session (`state.py:179-192`).
- `E-ITER-OVERWRITE-REFUSED`, exit 4, only through a stored stop. That stop is set only in `state.py:696`, and neither verb registers `writes`.
- `E-ITER-RUN-NOT-FOUND`, exit 2, for each case listed.
- `E-ITER-CONFIG-INVALID`, exit 2.
- `E-ITER-USAGE`, exit 2, for a missing `--run`.
- `E-ITER-USAGE` with exit 1 for table and key errors (`tables.py:20-24`, `keys.py:16-22`, `iterplan.py:309-317`).
- The exit-1-without-code list held, including the cycle message `<person>: a cycle among <keys>`.
- `E-ITER-NO-OWNER` is raised only in `assign`. `E-ITER-ROUTE-MISSING` does not appear in `scripts/` at all.

## Not verified

- The two templates `plan-record.md` and `overview.md` (under `TEMPLATES/build`). I took the section numbers and the overview line formats from `planrecord.py`, not from the templates.
- "gate G8" as a name; no code names it in the files I read.
- Whether `config.validate` can raise a plain `ValueError`. If it could, `ctx.config` would report it as `E-ITER-RUN-NOT-FOUND` (`iterplan.py:199-204`). I saw only `ConfigError` raised in the part I read.
- Whether the card parser always sets a `kind` key. The "no kind field counts as chore" sentence depends on that.
- `live.py` and the contents of `live/plan-facts.tsv` beyond the board and state overrides in `selection.py`.
- Whether `ongoing.tsv` holds a row for every issue. It decides how much weight O-1 carries.
