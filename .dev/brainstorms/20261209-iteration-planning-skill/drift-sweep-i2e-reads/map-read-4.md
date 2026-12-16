sha256 of the file the reader was given: b2182c04dc587f1a623bd42b6ae87ad5f8b399601b099276a1f5ab5638f190fc
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

**Disagreements (A and O)**

A-1. Text (line 12): "a card with no kind counts as `chore` and a kind outside the list sorts last".
- Code: `workmap.py:108` reads `card.get("kind", "chore")`, and `KIND_RANK.get(..., 9)` follows it. The `chore` default applies only when the `kind` key is absent. A card that passes `check cards` always has the key, because `cards.py:257-261` requires every field to be present and non-empty, and `cards.py:275` limits `kind` to the card kinds.
- The only way to get "no kind" is a `card` ruling. `selection.py:288-294` copies the ruling value into the card, and `rulings.py:190-193` checks only the field name, so an empty value is accepted. A card with `kind` set to "" then hits `KIND_RANK.get("", 9)` and sorts last, not as `chore`.
- The text states a rule for "no kind" that the code does not apply to the only reachable no-kind case.

O-1. Text (MAP-17 row): "no note is cut off with an ellipsis (`...` or `…`)". The row then lists an exemption set and says "Any other text the build shortens is not exempt."
- Code: `mapcheck.py:374-379` runs `re.search("…|\\.\\.\\.", text)` over the whole of `PLAN.md` plus every overview, once the exempt forms are removed.
- Any `...` or `…` that is not one of the exempt forms fails, whether or not the build shortened it. A short title or a worker text that holds `...` by itself fails, and so does a title under the cap, since `bounded_forms` (`mapcheck.py:388-392`) returns "" when nothing was cut.
- The row reads as the whole rule but describes cut-off notes only.

O-2. Text (line 18): "MAP-19 repeats the bare-number test over the written texts". The MAP-19 row says the texts "pass the render rules of `lib/render.py`".
- Code: `mapcheck.py:414-420` drops every problem string that contains the substring "dash" (`if "dash" not in p`). A bare-number problem string is built from the text near the number (`render.py:107`, 20 characters before and 5 after). If that context holds "dash" (for example "dashboard"), the bare number is dropped and MAP-19 does not fail.
- The text names no such exclusion, so a reader takes MAP-19 as a complete bare-number test. This is a narrow case, and `build map` refuses the same text first (`planrecord.py:108` calls `render.check_text`).

O-3. Text (line 57): "`ruling add` refuses a kind outside the list; a key that is not a story key, for the kinds in `STORY_KEY_KINDS` of `rulings.py`; and a value or key outside the closed set of `pipeline`, ... `theme-owner`".
- This reads as the full list of refusals. It leaves out these code refusals:
  - An empty value for `move` (`rulings.py:194-196`).
  - An empty value for `dependency`, `route`, `scope`, `note`, `start`, `answer` and `config-change` (`rulings.py:197-221`).
  - The retired kind `assignee-keep` (`rulings.py:239-240`).
  - A `--by` that is not a person of the config (`rulings.py:248-249`).
  - A `--supersedes` that names no earlier ruling, or one already corrected (`rulings.py:262-271`).
- The text's own aside about `dependency` says only that `ruling add` accepts any non-empty value.

**Notes (N)**

- N-1. Line 6, "refuses a `plan/map.json` that is older than the run's files". `iterplan.py:1668-1669` compares the bytes of a fresh build with the file. It does not compare times, so any difference counts, not only an older file.
- N-2. Line 22, "An error of any other kind is not caught". That holds inside `mapcheck.check` (`mapcheck.py:627-633`). The driver (`iterplan.py:61-71, 406-407`) does catch the known errors (`KeysError`, `TablesError`, `StateError`, `ConfigError` and others). One raised inside a check therefore reaches the user as a coded stop, not a crash. Line 71 describes the `KeysError` and `TablesError` case. Only unlisted kinds such as `RenderError`, `MapError` or `AttributeError` crash.
- N-3. MAP-19 row, "(every issue named as repository, number and title)". The code also tests bare pull request numbers (`render.py:124-125`). It excludes the dash message because MAP-18 owns it. Line 18 covers both.
- N-4. MAP-16 row. The story count and lane counts are found with `re.search` for `Stories: (\d+)` and `Lanes: (\d+), of which (\d+) start now` (`mapcheck.py:318, 323`), the first match anywhere in the text. The row calls only the `By size` line a plain substring match.

**What held (compared and equal)**

- Verbs and exit paths:
  - Line 5: `build map` refuses unless wave 6 ended (`state.py:834-835`, `iterplan.py:1585`). Nothing is written when a problem, render or template failure occurs (`iterplan.py:1597-1623`). A person who no longer owns a story loses their overview file (`iterplan.py:1631-1633`).
  - Line 6: `check map` exits 1 when `plan/map.json` or `PLAN.md` is missing, or when the map is stale.
  - Line 61: the wave ends on a `check map` ok plus an existing map (`state.py:838-839`).
- Lanes and task rules in lines 10-11:
  - Lanes use the `hard`, `partial` and `planned-order` edges, plus merge-scope pairs unless they close a cycle (`workmap.py:32, 138-160`).
  - The task id is `<feature>-<person>`, and the `task-merge` proposal rule matches (largest task, tie to the first configured feature, none at 0 or unset).
  - The config check refuses two pairs that share a task id (`config.py:428-439`, `ConfigError` exit 2). `build map` refuses it with exit 1 and no code (`workmap.py:310-316`).
  - A merge requires a ruling whose key and value equal a proposal, and a non-matching one is skipped silently (`workmap.py:338-345`).
- Story order (line 12): the key is priority (Urgent, High, Medium, Low, else after), kind (the seven-item order, else last), dependents, Complexity (else after Complex), size (XS to XL, else last), then key. This includes the counted-twice rule, with lanes listed by their best story (`workmap.py:103-113, 194-196, 464-467`).
- Write intents and start lines (lines 13-14):
  - Write intents: `assignee-add`, `assignee-remove` only when ruled, other logins become start checks, and the restricted/who fields match (`workmap.py:391-452`).
  - Start-line blockers, the closed-edge skip, the note-only `completion` and `conditional` edges, the `partial` rule, and "only the later story of a merge-scope pair waits" all match (`workmap.py:200-274`).
  - The previous-story wait applies only when no same-owner `hard` or `planned-order` prerequisite exists (`workmap.py:260-263`).
- Map contents and counts (lines 15-16): the `plan/map.json` fields and the counts (`workmap.py:552-591`). The overview counts (`planrecord.py:478-480`) also match.
- Line 18 and MAP-2 (line 20):
  - The rewrite of `#123`, `PR 123` and wide dashes, and the refusal that follows (`planrecord.py:77-108`, `render.py:129-134`).
  - MAP-2 reads state from `keys.tsv`, takes the board from the live read, and honours the latest of `exclude`, `move` and `include` (`mapcheck.py:55-70`, `selection.py:322-348`).
- Failed-check output (line 22): the result line, the `errors` list in the receipt, and the "could not read the map" wording with its five caught error types (`mapcheck.py:621-637`, `iterplan.py:1689-1696`).
- The 26-check table: all 26 rows match their `map_N` functions (MAP-1 to MAP-26) except the notes above. This includes the tests quoted as plain substring matches:
  - MAP-6 and MAP-22.
  - The MAP-16 `By size` line.
  - The MAP-7 exception.
  - The MAP-13 and MAP-14 light-profile `shared-scope` exception.
  - The MAP-15 pass and skip cases (`links.py:419-429`).
- Rulings section (line 57):
  - The approver-only, approver-or-cited and session kind lists equal `vocabulary.json:27-55`.
  - The closed-set refusals and the `task-merge`, `feature` and `assignee-remove` rules match `rulings.py:116-221`.
  - A `dependency` ruling becomes a `hard` edge only for a value that fully matches `KEY` (`workmap.py:665-667`).
- Stops (lines 65-73):
  - The codes and exits match: `RUN-LOCKED` 4, `OVERWRITE-REFUSED` 4 (only through a stored stop, since `writes=()`), `RUN-NOT-FOUND` 2, `CONFIG-INVALID` 2, `USAGE` 2.
  - `TablesError` and `KeysError` carry no code and exit 1, so they report as `E-ITER-USAGE` with exit 1 (`iterplan.py:309-317`).
  - `E-ITER-NO-OWNER` is raised only in `assign` (wave 6), and `E-ITER-ROUTE-MISSING` appears nowhere in the scripts.

**Not read or not verified**

- "Gate G8" (line 61) and the "producer self-check" naming have no code counterpart that I checked.
- MAP-10's "open question": `mapcheck.py:208-218` reads every row of `questions.tsv` with no open or closed filter, and I did not open the `questions.tsv` schema to see whether such a column exists. The `GATE_DECIDES` regex (`links.py:32-35`) is a coarse word test, and the text says only "decides a gate".
- I did not read the bodies of `PLAN.md` sections 4, 5, 7 and 11, or `planrecord.sections` beyond sections 1 to 3. "PLAN.md has no count block" is supported only by `templates/build/plan-record.md` and the `planrecord.py` grep, which show counts only in the overview.
- I did not open `ruling_kinds` lines 17-26 of `vocabulary.json`, or the card-ruling use of the `card_fields` list.
- Beyond the files you listed, I also read parts of these:
  - `lib/config.py`
  - `lib/render.py`
  - `lib/planrecord.py`
  - `lib/selection.py`
  - `lib/links.py`
  - `lib/cards.py`
  - `lib/tables.py`
  - `lib/keys.py`
  - `data/vocabulary.json`
  - `templates/build/*.md`
- I did not open `.dev/`, `tests/` or any design document.
