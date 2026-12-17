sha256 of the file the reader was given: 780883623a42020cb1ab0fedb30037e86c90f91be3c206f52818e2009e79951e
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

I found two omissions (O) and no statements the code contradicts (A). I read the whole of every function named below and checked each of them against the text.

## Disagreements

**O1. The "Exit 1 with no error code" list in Stops leaves out two `build map` refusals. It reads as the complete list.**
- Text (Stops, last paragraph): "Exit 1 with no error code: `build map` when wave 6 has not ended; a cycle among one owner's stories ...; `check map` when `plan/map.json` or `PLAN.md` is missing or the map is stale, and when a MAP check fails."
- Code: `iterplan.py:1622-1623` catches `workmap.MapError` and `render.RenderError` in `_build_map` and returns `Result("failed", 1, {"message": ...})`. That is exit 1 with no `code` key.
- `RenderError` is raised by `render.check_text` (`render.py:129-134`), called from `planrecord.finish` (`planrecord.py:108`). It fires on a bare issue or pull request number, or on a wide dash still left in the text.
- `MapError` is raised by `planrecord.fill` (`planrecord.py:31`) when "the template has fields nobody filled".
- The bare-number refusal is stated in the paragraph that starts "Owner-facing text goes through `lib/render.py`" (exit 1, nothing written). The template-field refusal appears nowhere in the text.
- Effect: a reader using the Stops list to classify an exit 1 from `build map` would not find these two causes.

**O2. A `task-merge` ruling takes effect only if its key and value still match a current proposal. The text omits this condition.**
- Text (Features and tasks): "A merge takes effect only with the approver's `task-merge` ruling."
- Code: `workmap.py:338-345` builds a merge only when `proposals.get(r["key"]) == r["value"]` and both `r["key"]` and `r["value"]` are in `tasks`.
- A ruling that no longer matches the current proposals is skipped without a message. This can happen after the story counts change and the proposals change with them.
- The text's "only with" reads as a necessary condition, so it is not complete-claiming. Line 57 does say the ruling "names the small task and the host proposed by the last `build map`", but that is the rule when the ruling is added (`rulings.py:152-159`). The build applies the same match again.

## Notes (N, wording only)

- **N1.** The text says `build map` "refuses ... when a bare number is still left in the text". `render.check_text` (`render.py:129-134`) uses `problems()`, which also refuses a wide dash still left in the text (`render.py:118-119`). Dashes outside markers are already rewritten (`planrecord.py:83`), so a reader would not act on this.
- **N2.** MAP-20 says the zone label must follow the time "at once". The code (`mapcheck.py:425`, `label.match(t[m.end():])`) starts the label pattern with `\s*`, so any whitespace, newlines included, may come between the time and the label.
- **N3.** "Ties go to the feature listed first in the config". The tie-break order is the configured features and then `other` (`workmap.py:278-279` and `331`). `other` is last and is not in the config list. The wording is only loose when a tie includes `other`.
- **N4.** "A story with no Priority proposal ... sorts after Low" and "a card with no kind counts as `chore`".
  - Kind: `card.get("kind", "chore")` (`workmap.py:108`) gives `chore` only when the field is absent. A present but empty or unlisted value sorts last (`KIND_RANK.get(..., 9)`).
  - Priority: `card["priority-proposal"]` (`workmap.py:107`) is indexed without a default. A value outside the four sorts after Low. A field that is absent would raise `KeyError` in `build map`.
  - I could not tell whether "no Priority proposal" means an absent field or an empty value, so this is listed here and also under not verified.

## What held (compared and found equal)

**Opening and the two verbs**
- Line 3: both verbs are pure functions of the run's files, with the prior `plan/map.json` an input of the build (`workmap.build(inp, prior)`).
- `build map`:
  - refuses unless wave 6 ended, with exit 1 (`iterplan.py:1585-1591`);
  - writes `plan/map.json`, `PLAN.md` and `overview/<id>.md` for each owner;
  - builds the texts in memory first, so nothing is written on a failure;
  - deletes the overview file of a person who no longer owns a story (`iterplan.py:1631-1633`).
- `check map`:
  - exit 1 when `plan/map.json` or `PLAN.md` is missing;
  - rebuilds in memory and refuses a stale map by byte comparison, with the message "run build map again";
  - runs the MAP checks over `PLAN.md` and `overview/*.md`.

**Lanes, tasks and ordering**
- Lanes: the `hard`, `partial`, `planned-order` and `merge-scope` edges, topological order, an edge between owners never shares a lane, and lanes ordered by their best story.
- Tasks: one task per person and feature, named `<feature>-<person>`.
- Task-merge proposals: the `min_stories > 0` condition, the host being the person's largest task with ties by feature order, and the host never getting a proposal itself.
- Task-id uniqueness is checked in two places, both as the text says:
  - the config check (`config.py:430-439`, `_bad` raising `E-ITER-CONFIG-INVALID`, exit 2);
  - `build map` (`workmap.py:310-317`, exit 1 and no code).
- Sort order: the key order priority, kind, dependents, Complexity, size, key, with these details checked:
  - the rank lists (Urgent to Low; the kind list; Simple, Medium, Complex; XS to XL smallest first);
  - unlisted values sorting after the listed ones;
  - the dependents count over `LANE_KINDS` with both ends planned, so two edges count twice;
  - merge-scope ordered by the same key unless it would close a cycle.

**Write intents, start lines and the map's contents**
- Write intents:
  - `assignee-add` when the owner is not assigned;
  - `assignee-remove` only for a ruled login;
  - every other assigned login becomes a start check;
  - the `restricted` and `who` fields.
  - Wave 10 is registered for `plan-writes` (`iterplan.py:1850`).
- Start lines:
  - the lane predecessor is named only when `waits` is empty;
  - an outside item (`external`);
  - another owner's prerequisite as a "between people" check;
  - a world state;
  - an assigned login clears `now`;
  - edges to a closed story are skipped;
  - `completion` and `conditional` edges only add notes;
  - a `partial` edge adds a note, plus a between-people check when the owner differs;
  - for a merge-scope pair across owners only the later story waits.
- Contents of `plan/map.json`: themes, `owner_history`, proposals, merges, `problems`, and the counts (stories, tasks, features, lanes, `lanes_start_now`, `by_owner`, `by_size`).
- The overview counts line (`Stories:`, `By size:`, `Lanes: n, of which m start now`) matches `planrecord.py:476-482`.

**Output rules**
- `safe()` rewrites `#123`, `PR 123` and the dashes (`workmap.py:71-76`).
- MAP-19 uses `render.problems` minus the dash problems.

**Failure reporting**
- The result line carries the problem count and the first problem prefixed with its check id (`iterplan.py:1693`).
- Every problem goes to the receipt `errors` list.
- Exactly the five exception types are caught per check, with the message "the check could not read the map: <Name> <exc>".

**The 26 checks:** all 26 rows of the table match their `map_N` functions.
- The tested files and sections: MAP-3 (sections 1 and 5), MAP-7 (`PLAN.md` only), MAP-8 (sections 4, 5 and 7), MAP-9 (section 11).
- The substring and regex behaviours: MAP-6, MAP-16 (including the row counting), MAP-22 (including the allowed line form) and MAP-21 (the regex, including a decimal like `1.5 hours`, and its exact list of texts).
- The MAP-17 exemption set, including the bar-to-slash form and the fenced `...` before the closing sign.
- MAP-13 and MAP-14 against `assignment.is_candidate`, with `shared_scope=set()` and the person-ruling and picked-up exception.
- MAP-15 (`links.repeat_safe`): it passes when there is no `slices.tsv` and is skipped when `run is None`.
- MAP-23, MAP-25 and MAP-26 clause by clause.
- MAP-2's board, state and `include` behaviour: state from `keys.tsv` (unaffected by a live read, unlike `select`, `selection.py:342-348`) and an unknown key counted as open. The board comes from `sel.board`, which the live read overrides. The latest of `exclude`, `move` and `include` wins.

**Rulings paragraph**
- The approver-only list, the session list and the approver-or-cited list match `vocabulary.json:27-55`.
- Key, reason and source are required.
- `ruling add` refuses a kind outside the list, plus a value or key outside the closed sets.
- `feature` needs the reason `approver-choice`; `task-merge` needs the reason `small-task` and a host equal to the last map's proposal.
- `assignee-remove` must name a login on `ongoing.tsv`, which has one row per open issue. The text names no file, so there is no conflict.
- The `dependency` ruling becomes a hard edge only for a value that fully matches `KEY`, and `ruling add` accepts any non-empty value.

**Stops and Ends when**
- `E-ITER-RUN-LOCKED` (exit 4) for no lock or another session.
- `E-ITER-OVERWRITE-REFUSED` appears only via `refuse_if_stopped`. The only place that sets a stop is `state.py:696`, and neither verb has `writes`.
- `E-ITER-RUN-NOT-FOUND` (exit 2) for a missing folder or `state.json`, a path that leaves the folder, a missing or non-JSON `config.lock.json`, and a missing `facts.json`.
- `E-ITER-CONFIG-INVALID` has exit 2.
- Table and key errors have no `code` attribute and exit code 1, so they are reported as `E-ITER-USAGE` with exit 1 (`tables.py:63-86`, `keys.py:16-22`, `iterplan.py:309-317`).
- `E-ITER-USAGE` from a missing `--run` or a bad argument has exit 2.
- `E-ITER-RULING-INVALID` is raised only by `ruling add`.
- `E-ITER-NO-OWNER` is raised only by `assign` (`iterplan.py:1554`), and `E-ITER-ROUTE-MISSING` appears nowhere in the scripts.
- `ends_7` is a latest `check map` receipt with status ok, and `plan/map.json` being a file.

## Not verified

- "`PLAN.md` has no count block". I read the template skeleton (12 headed sections) but not the content `planrecord.sections` fills into each of them.
- "as select rule 3 does". I did not read the select rules, only `selection.latest` and the `select`-side live-read handling.
- MAP-10's "decides a gate" test uses `links.GATE_DECIDES`, whose pattern I did not read.
- N4's reading of "no Priority proposal" and "no kind" (absent field or empty value). Whether `check cards` guarantees both fields are always present was not read.
- Priority and kind wording for "(Urgent, High, Medium, Low)" matches the rank tables. The behaviour for a card field absent from the card block was not exercised.
- Whether any module outside `scripts/` raises `E-ITER-ROUTE-MISSING`; I searched only `scripts/`.

I did not open `.dev/`, `tests/` or any design or planning document. `config.py`, `tables.py`, `keys.py`, `render.py`, `links.repeat_safe` and `planrecord.py` (the `finish`, `fill`, `plan_text` and `overview_text` functions) were read only where the text names them, together with `data/vocabulary.json` and the two `templates/build` files. The text and code are all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`.
