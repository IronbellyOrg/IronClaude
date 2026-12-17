sha256 of the file the reader was given: d5bb0af8e3d9d64db06cd80ac92821e8bf257dfc16fa00f4580522ffb2695a67
reader prompt: ./artifacts/reader-prompts/select-read-6.md

**Disagreements (A and O)**

There are no A (text states something wrong) findings. I found one O (text omits something).

O1. Stops section, last sentences. The text lists the failures that end in a Python error with no `ITERPLAN` line and no receipt. These are a missing `manifest.tsv` or `keys.tsv`, an invalid `facts.json`, and a bad `iteration-fit` at rule 14. It does not list an unreadable current snapshot.
- `selection.py:299-308`, `pull_authors`, calls `snapshot.load_current(run)` for every run, whether or not any ongoing row exists.
- `snapshot.py:383-396`, `load_current`, reads `snapshot/<stamp>/issues.json`, `pulls.json` and `board.json` with no guard. If `snapshot/current` exists but one of these files is missing or is not valid JSON, `FileNotFoundError` or `JSONDecodeError` escapes.
- Neither is in `KNOWN_ERRORS` (`iterplan.py:61-71`), so the call fails the same way as the listed Python-error cases.
- The text says "with no current snapshot there are none" and says malformed keys in `ongoing.tsv` stop the run "when a current snapshot exists". It never says an unreadable snapshot also stops the run.
- This is not COMPLETE-CLAIMING. The section is a list of stops and does not present itself as exhaustive. The only hedge in it is "No other failure of reading a card or `buckets.md` is stated here."

**Notes (N, wording only)**

- N1. Line 3: "the latest receipt of the verb that carries wave 5 ... decides whether the wave has ended". `state.py:830-831` (`ends_5`) also requires `plan/selection.tsv` to exist. The "Ends when" section states this, so no reader action changes.
- N2. Line 5: "When a live read exists" really means `live/plan-facts.tsv` exists (`selection.py:342`).
- N3. Line 5: "Sixteen rules apply, the first match wins". Rules 15 and 16 are not first-match with rules 1 to 14 (`selection.py:229-259`). The following sections state this correctly.
- N4. The accounting bullet "a second pass changes nothing" is checked only when no earlier problem was found (`selection.py:277`). The outcome is the same either way.
- N5. Line 5: story-key form. `KEY` (`selection.py:31`) accepts any number of digits. `keys.RE_KEY` (`keys.py:13`) refuses more than 9. A 10-digit token counts as an edge but matches no selection row, so it never puts a story out.

**What held (compared, no disagreement)**

- **Verb and exits:**
  - One verb, no worker; wave 5 (`iterplan.py:1534`).
  - Exit 1 unless wave 4 ended, and exit 1 when an issue has no card (`iterplan.py:1496-1513`).
  - A refusal or failed accounting writes no `selection.tsv`, adds a record line and a "failed" receipt (`iterplan.py:281-306`, `RECEIPT_STATUS`).
  - Exit 0 or 1 carries the wave and exit 2 or 4 does not. `ends_5` reads the latest wave-5 `select` receipt (`state.py:536-541`, `766-768`, `830-831`).
- **Input files:** every file listed is read, and the live read replaces state and board iteration as stated (`selection.py:322-401`).
- **Rule 16 prerequisites:**
  - The prerequisite sources are open blocked-by links, card `hard-depends-on`, `buckets.md` hard edges, `link-dependencies.tsv` hard rows and `dependency` rulings.
  - Only the card tokens and `dependency` ruling values are filtered by story-key form, and a bad one is dropped silently (`selection.py:353-383`).
  - `ruling add` accepts any non-empty `dependency` value (`rulings.py:197-221`).
- **Reasons:** all 15 out reasons and all 5 in reasons match `vocabulary.json:197-220`, each given by exactly one rule.
- **Rules 1 to 14 (`selection.py:151-208`):**
  - Rules 1 to 3 match as stated, including the "latest of exclude, move, include" lookup and the include returning before rule 4.
  - The list of skipped rules 4 to 14 is right.
  - Rules 4, 5 and 6 match, including the "off the board or Iteration empty" case (`live.py:33-34`, `selection.py:342-347`).
  - Rule 7 matches: picked-up, an outsider and no active login, compared case-insensitively. The evidence sources match (assignees column, `closes:`/`names:` pull request authors from the snapshot, text before the first slash of branches, `branch_kind_prefixes`), and so does the no-snapshot case.
  - Rule 8 matches: `open` exactly, state from `keys.tsv` replaced by the live read, an unknown child not counted, and the `umbrella-real-work` ruling.
  - The MAP-2 comparison holds. `mapcheck.py:59` treats a story missing from `keys.tsv` as open (`.get("state", "open")`), while rule 8 does not count an unknown child as open.
  - Rules 9 to 13 match, including the gate head before the colon and the exactly-three-parts question line.
  - Rule 14 maps `ready`, `needs-dependency` and `needs-decision` to the stated in reasons.
- **Rules 15 and 16 (`selection.py:113-148`, `211-260`):**
  - Rule 15 matches: active, write access (stricter of config and live, with unknown or missing leaving config and a missing repository counting as none), card capabilities, and a `person` ruling leaving one person.
  - The live access values are normalized to write, read, none or unknown (`intake.py:410-450`).
  - Rule 16 matches, including the exception for owner-added and carried-over, the "after X" detail, and the last-in-string-order claim (`X-10` before `X-9`).
  - An already-out issue keeps its reason. The fixpoint loop matches.
- **Accounting (`selection.py:263-279`, `iterplan.py:1514-1531`):** the checks, the `problems`/`first` output, and the `errors` list in the receipt all match.
- **Rulings:**
  - The who-may-record lists match `vocabulary.json:27-55` (approver-only, approver-or-cited, session).
  - The exit 4 on a missing approver quote holds (`rulings.py:250-259`).
  - The wave lists match: `person` is under wave 6 only, `answer` under wave 5, and `select` never reads `answer` (`vocabulary.json:382-410`).
  - The `move`-to-iteration conditions match `iteration_moves` (`selection.py:80-89`) and `writeplan.move_rows` and `build` (`writeplan.py:483-522`, `547-558`).
  - The `board-add` re-read row, and the two writes over a set value (move Iteration, ruled `assignee-remove`) plus Status over `Backlog`, match `writeplan.py:200-217` and `399-410`.
  - "The plan tells its owner to start after the prerequisite" is consistent with `workmap.start_info` (`workmap.py:230-238`) and `planrecord.py:132`.
- **Stops:**
  - `E-ITER-RUN-LOCKED` (exit 4), and `E-ITER-OVERWRITE-REFUSED` only via a held stop (`state.py:179-192`, `696-705`; `select` registers no written files).
  - The `E-ITER-RULING-INVALID` remark holds.
  - `E-ITER-RUN-NOT-FOUND` (exit 2) for a missing run, a missing or invalid `config.lock.json`, and a missing `facts.json` (`state.py:109-116`, `iterplan.py:190-204`, `647-653`).
  - `E-ITER-CONFIG-INVALID` (exit 2) for config rule failures, and `E-ITER-USAGE` (exit 2) for a missing `--run` (`iterplan.py:391-392`).
  - Table errors and a malformed `manifest.tsv` key (or `ongoing.tsv` key when a snapshot exists) give exit 1 with `E-ITER-USAGE` (`tables.py:63-86`, `iterplan.py:309-317`, `selection.py:308`, `326`).
  - Malformed keys in the other tables are ignored.
  - Wave 4 not ended, no card, and a failed accounting are exit 1 with no code.
  - An invalid `facts.json`, a missing `manifest.tsv`/`keys.tsv` and a bad `iteration-fit` end in a Python error with no `ITERPLAN` line or receipt.
  - A `card` ruling checks only the field name (`rulings.py:190-193`).
- **Gate:** G6 appears as the gate for wave 5 in `SKILL.md:95`.

**Not verified**

- That `apply` actually writes the Iteration for a `move` ruling. `apply.py` is outside the files you named. I checked only the planning side in `writeplan.py`.
- What `map.md` itself says about MAP-2. I checked only the code in `mapcheck.py:55-70` against the comparison in the text.
- Whether a deleted `keys.tsv` on a run whose wave 4 already ended stops earlier, in the `ends_4` helper `links_repeat_safe`. I did not read that helper.
- How `cards.py` or `themes.py` fail on malformed cards or `buckets.md`. The text says it does not state those.

I read all of `selection.py`, `rulings.py`, `writeplan.py`, `state.py`, `config.py`, `tables.py`, `keys.py`, `iterplan.py` and `vocabulary.json`, and read `tsv-schemas.json` as well. I read `mapcheck.py`, `intake.py`, `snapshot.py`, `workmap.py`, `cards.py` and `themes.py` only where the text touches them.
