sha256 of the file the reader was given: 72b913d0ab7a2cb4860ef52949c5b6971bb26f2e3d38583aaece7dac41ef2462
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

**Result:** I found no A (text states something wrong) disagreement. I found one low-impact O (omission) and two N (wording only) items. I read the whole of `map.md` against every `map_N` function and the runner in `mapcheck.py`, plus `workmap.py`, `assignment.py`, `rulings.py`, `state.py` and `iterplan.py`. I also read `planrecord.py`, `render.py`, `tables.py`, `config.py`, parts of `selection.py` and `links.py`, and `data/vocabulary.json`. The text names these, and they were needed to settle claims about `PLAN.md` sections, render rules, error codes and ruling kinds.

## Disagreements (A and O)

**O-1 (low impact), MAP-7.** The row reads: "no longer shows the earlier owner's name on any `PLAN.md` line that holds the story's reference".
- The code only tests earlier owners who are still in the team file. `mapcheck.py:147` is `for old in (o for o in owners if o != s["owner"] and o in people)`.
- An earlier owner who has since been removed from the config is never tested.
- The row reads as the whole rule.
- Whether a consumer could act on this is unknown (`consumer-unknown`).

## Notes (N)

**N-1, MAP-2 paragraph (line 20).** The text says "a live read does not change it, as it does for `select`".
- The code agrees with the first half. `mapcheck.py:59` reads `inp.keys`, which is `keys.tsv` as it stands (`workmap.py:611`).
- In `select`, the live read does change the state. `selection.py:347` sets `state_of[r["key"]] = r["state"]`, and `selection.py:348` rewrites the row states.
- "as it does for `select`" can be read as "select also ignores the live read", which is the opposite of the code. The condition for MAP-2 is correct either way.

**N-2, "Story order in a lane" (line 12).** "Two stories joined by a merge-scope link are ordered by that same key unless that would close a cycle" leaves out that this applies only when both stories have the same owner (`workmap.py:151`, `a in own and b in own`).
- Lines 10 and 14 already say that across owners the merge-scope pair becomes a start check where only the later story waits, so no reader acts on a wrong rule.

## What held (read against the code, no disagreement)

**Lines 3 to 6 and line 18 (the two verbs)**
- Both verbs are registered at wave 7 (`iterplan.py:1652`, `1705`).
- `build map` refuses with exit 1 and no code when `state.ends_6` fails (`1585-1591`).
- Everything is built in memory before any write (`1592-1623`), so nothing is written when it fails.
- Stale overview files are deleted for anyone who no longer owns a story (`1631-1633`).
- `check map` refuses with exit 1 when `plan/map.json` or `PLAN.md` is missing (`1659`). It rebuilds with the old map as input and compares bytes (`1668-1669`), with the message "run build map again".
- `workmap.safe` and `planrecord.finish` rewrite `#123` to `number 123`, `PR 123` to `pull request 123` and wide dashes to hyphens. `render.check_text` then raises, and `build map` catches it (`1622`).
- MAP-19 repeats the bare-number test and skips problems whose message holds `dash`. MAP-18 tests the dashes.

**Lines 10 to 16 (what the map holds)**
- Lanes use the `hard`, `partial` and `planned-order` edges plus merge-scope pairs, in topological order, ordered by best story. Cross-owner edges never share a lane (`workmap.py:133-197`).
- A task is named `<feature>-<person>`, and proposals follow `min_stories`. Min 0 or unset gives none. The host is the largest task, with ties going to the first-listed feature, and the largest task gets no proposal (`workmap.py:325-336`).
- A merge needs a `task-merge` ruling whose key and value equal a current proposal. A ruling that does not match is silently skipped (`338-345`).
- A task id collision is added to `problems`, so `build map` exits 1 with no code (`310-317`). The config check raises `E-ITER-CONFIG-INVALID`, exit 2, over all features plus `other` and all people (`config.py:430-439`, `90-98`).
- The sort key is correct in every part: priority (`Urgent`, `High`, `Medium`, `Low`, else last), kind, dependents, complexity, size and key (`workmap.py:23-31`, `103-113`).
  - A missing `kind` counts as `chore`, and an unknown or empty one sorts last.
  - A dependent with two edge kinds counts twice, and one kind counts once. This follows from the (from, to, kind) dedupe in `load_inputs` (`619-625`).
  - A missing complexity sorts after `Complex`, and a size outside the list sorts last. The size order is XS, S, M, L, XL.
- Write intents are correct. `assignee-add` is planned for an owner who is not assigned. `assignee-remove` is planned only for a ruled login. Other logins become start checks. Each intent carries restricted/who from `writer_restricted` (`workmap.py:391-452`). The other board writes are planned at wave 10 by `plan-writes` (`iterplan.py:1850`).
- Start lines are correct (`workmap.py:200-274`):
  - The lane predecessor is named only when there is no same-owner `hard` or `planned-order` waiter.
  - An outside item goes to `external`.
  - A cross-owner prerequisite becomes a between-people check.
  - Edges to closed stories are skipped.
  - `completion` and `conditional` edges only add notes.
  - A `partial` edge adds a note, plus a between-people check for another owner.
  - In a merge-scope pair across owners only the later story waits.
  - An assigned login clears `now` (`523-526`).
- The `map.json` contents match the code: themes, `owner_history`, proposals, merges and `problems`. The counts match (`workmap.py:552-569`). `PLAN.md` section 8 and the task and theme tables carry counts, and the overview carries the three count lines (`planrecord.py:315-326`, `205-217`, `277-286`, `473-483`).

**MAP-1 to MAP-26 (all 26 checked)**
- Row text matches the code for every check (`mapcheck.py:44-615`). The things I checked were the tested sections, conditions, substring and regex tests, exemptions and outputs. That includes:
  - MAP-5's resolver test and MAP-6's whole-text substring test.
  - MAP-7's between-people exemption form `(Name's, ...)`.
  - MAP-9's "outside the map" test and MAP-10's two tests with their scopes.
  - MAP-13 and MAP-14 with an empty `shared_scope`.
  - MAP-15, MAP-16's substring and row counting, and MAP-17's exemptions: `bounded_forms`, the slash variant, and the fence-close replacement.
  - The MAP-20 regexes, the MAP-21 regex and its five text sources, MAP-22's length 3 and allowed-line regex, and MAP-23.
  - Every sub-test of MAP-25, plus MAP-26's reason list.
- The runner matches. `CHECKS` has 26 entries. The five caught exception types give "the check could not read the map: <Name> <msg>". Other errors are not caught (`mapcheck.py:618-637`).
- The result line carries `problems` and `first` as `<id>: <msg>`. The receipt `errors` list holds every problem (`iterplan.py:1690-1696`, `state.py:500-529`).

**MAP-2 paragraph (line 20), apart from N-1**
- The `keys.tsv` state with an "open" default (`mapcheck.py:59`).
- The board comes from the live read (`selection.py:333-346`).
- A latest `include` exempts a story from the iteration test only (`mapcheck.py:62-66`), and a later `exclude` or `move` wins (`selection.py:72-77`).

**Rulings section (line 57)**
- The approver-only, approver-or-cited and session kind lists equal `vocabulary.json` lines 27 to 55.
- `assignee-keep` is retired (`56-58`), and the key, reason and source are required (`rulings.py:243-245`).
- The `task-merge` host and `small-task` reason, the `feature` reason, and the `assignee-remove` check against `ongoing.tsv`, compared in lower case, all match (`rulings.py:138-159`, `iterplan.py:426-443`).
- A `dependency` ruling matches the code. It becomes a `hard` edge only when the value fully matches `KEY`, a non-matching value is ignored silently, and `ruling add` accepts any non-empty value (`workmap.py:665-667`, `rulings.py:197-221`).

**Ends when, and Stops**
- `ends_7` checks the `check map` receipt and `plan/map.json` (`state.py:838-839`).
- `RUN-LOCKED`: no lock, or another session (`state.py:179-191`).
- `OVERWRITE-REFUSED`: only via a stop. The stop is written in one place, `state.py:696`. Neither verb has `writes`.
- `RUN-NOT-FOUND` has these causes: no run folder, no `state.json`, a path leaving the run folder, no `config.lock.json`, unreadable JSON, and no `facts.json` (`state.py:109-112`, `iterplan.py:190-204`, `647-653`).
- `ConfigError` is not a `ValueError`, so a rule break gives `CONFIG-INVALID` with exit 2.
- `TablesError` and `KeysError` have no `code` and exit 1, so `_error_result` reports them as `E-ITER-USAGE` with exit 1.
- The cycle message matches (`workmap.py:189-191`). The unfilled-template failure is `MapError` (`planrecord.py:31`).
- `RULING-INVALID` is raised only by `ruling add`. `NO-OWNER` is raised only by `assign`. `ROUTE-MISSING` appears nowhere in the scripts.

## Not verified

- Whether a bare number can actually survive `planrecord.finish` into the `check_text` refusal. The refusal path exists in code. I did not find an input that reaches it.
- Whether `config.validate` can raise something other than `ConfigError` or `ValueError`. That would fall outside the text's error classification.
- The exact breadth of `links.GATE_DECIDES` (MAP-10), the card parser's default for `kind`, and the board-state constants in `live.py`. I read the pieces the text names, not these.
- The consumer behind "gate G8". Only the docstring at `iterplan.py:1656` mentions it.

Files read (all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`):
- `refs/map.md`
- `scripts/iterplan.py`
- `scripts/lib/mapcheck.py`
- `scripts/lib/workmap.py`
- `scripts/lib/assignment.py`
- `scripts/lib/rulings.py`
- `scripts/lib/state.py`
- `scripts/lib/planrecord.py`
- `scripts/lib/render.py`
- `scripts/lib/tables.py`
- `scripts/lib/config.py`
- `scripts/lib/selection.py`
- `scripts/lib/links.py`
- `data/vocabulary.json`
