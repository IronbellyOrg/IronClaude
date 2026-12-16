Part file of worker `map` (Task 11). Sections: `## Final read: map.md`, `## Final read: assign.md`.

## Final read: map.md

Text: `src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md`.

Code read (whole functions): `scripts/lib/mapcheck.py` (`map_7`, `map_10`, `map_12`, `map_13`, `map_14`, `map_18` to `map_21`, the runner), `scripts/lib/assignment.py` (`is_candidate`, `fits_light`), `scripts/lib/selection.py` (`ACCESS_RANK`, `effective_access`, `load_inputs` line 399), `scripts/lib/intake.py` (`people_access`, `gather` lines 522 and 568, `write_facts`, `amend`), `scripts/lib/workmap.py` (`sort_tuple`, `lanes_for`, `start_info`, the dependents count at 463-466, `owner_history` at 570-580), `scripts/iterplan.py` (`_build_map`, `_check_map`, `_live`, `_assign`; `write_facts` is called only at line 608 inside `intake`).

Carried leads:
- MAP-13 row, "the stricter of the config and the live read": HOLDS as a wrong or misleading sentence. `mapcheck.py:270-283` calls `assignment.is_candidate` (`assignment.py:103-117`), which calls `selection.effective_access` (`selection.py:113-119`): the stricter of `person["access"]` and `facts.json` `people_access` (loaded at `selection.py:399`); an unknown or missing value leaves the config value. `people_access` is written only at intake (`intake.py:410-450`, `522`, `568`; `iterplan.py:608`). `_live` (`iterplan.py:1717-1780`) and `live.py` never touch it; `build map` and `check map` read it only. "The live read" therefore meant the wave 0 read, not the `live` verb whose "live read" is used elsewhere in this file. Changed: the row now says "the access that intake read from GitHub and kept in `facts.json` as `people_access`, which the `live` verb does not change; a value there that is unknown or missing leaves the config value" (the wording of `refs/select.md` rule 15).
- "older than the run's files" is a byte comparison: HOLDS as something a reader would act on (a reader could think file times decide). `iterplan.py:1668-1677`: `workmap.dumps(fresh) != mp.read_bytes()`; the message text is the only place "older" appears. Changed: line 6 says the map is refused when it is not byte for byte what the rebuild gives, that file times are not compared, and that the message says "older than the run's files".
- `owner_history` also holds the current owner: HOLDS. `workmap.py:570-580`: old history, the prior build's owner and the current owner, sorted. Changed: line 15 says "for each story the owners it has had in the builds so far, the current owner included".
- "followed at once" allows whitespace (`mapcheck.py:425`, `\s*`): does not change what a reader would do (a stamp with spaces or a newline before the label still passes; the written texts always carry the label directly). Not changed.
- MAP-10 "open question" has no open filter (`mapcheck.py:206-218` tests every row of `plan/questions.tsv` of a story in the map): the rows come from the cards' `open-questions` field, so "open question" names that field; no reader action changes. Not changed.
- Dependents count has no `from != to` filter (`workmap.py:464-466`): a self-edge already fails MAP-4 (said in the MAP-4 row), so no reader action changes. Not changed.

Events in order:
- edit 17 (sha256 24e95e6c3559d62b17d40d78a3d0210b3081f68cbba8024cee0b2c447301ec51) (the three changes above; edit 16 of the earlier section, sha256 69ad3fcf..., had no read after it, and the file sha at the start of this task was that one)
- final read 1: file sha256 24e95e6c3559d62b17d40d78a3d0210b3081f68cbba8024cee0b2c447301ec51, reported 0 (A=0, O=0, N=5), held 0, changed: nothing. Report: `drift-sweep-i2e-reads/final-map-read-1.md`. The reader covered edit 16 (write intents sentence, line 13) and found it equal to `workmap.py:410-452`.

LAST READ: final read 1, 0 disagreements that hold. Order at the end: last edit (edit 17), then last read (final read 1).

LEFT: none. (Open code question carried from the earlier section, unchanged: `rulings.py:160-166` checks a `person` ruling against candidates only when the context supplies them and `iterplan.py:428` always supplies an empty map, so the candidate check never fires through `ruling add`.)

## Final read: assign.md

Text: `src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md`. Not edited before this task.

Code read: `scripts/lib/assignment.py` (whole file), `scripts/lib/rulings.py` (`add`, `_check_value`), `scripts/lib/selection.py` (`effective_access`, `writers`, `load_inputs`), `scripts/lib/intake.py` (`people_access`, `gather`, `write_facts`), `scripts/lib/config.py`, `data/vocabulary.json`, `scripts/iterplan.py` (`_assign`, the run opening).

Carried lead:
- Lines 10 and 63, "the stricter of the config and the live read": HOLDS as misleading, same code as above (`selection.py:113-119`, `intake.py:410-450`, `iterplan.py:1537-1576`: `assign` never creates a `Gh`). Also, only a stored value of exactly `unknown` is reported as "access not verified" (`assignment.py:324-327`); a missing value leaves the config silently. Changed line 10 (now says what intake kept in `facts.json`, that `assign` reads nothing from GitHub, that unknown or missing leaves the config value, and that only `unknown` is reported) and line 63 ("an access value that is unknown or missing leaves the config to decide"). Line 26 and line 59 did not repeat the sentence.

Events in order:
- edit 1 (sha256 302f1c823e6ba1e281d27e879dab6bbe059eb07b6604badb19f60eae01143eb4)
- final read 1: file sha256 302f1c823e6ba1e281d27e879dab6bbe059eb07b6604badb19f60eae01143eb4, reported 1 (A=0, O=1, N=0), held 1. O1: text line 59, "recorded with `ruling add` by the approver, or by the session with a cited source" (and the same words in the line 26 table row); code `rulings.py:247-249, 255`: `--by` may be any configured person, and the quoted-words rule fires only when the author is the approver; the text named two recorders. Changed: line 26 now "(recorded by the approver, by the session or by another person of the config, each with a source)"; line 59 now "by the approver, by the session or by another person of the config (`--by`), each with a source. When the approver records it, the approver's quoted words are required as its source too (...)". Report: `drift-sweep-i2e-reads/final-assign-read-1.md`.
- edit 2 (sha256 51e12a8de7e2138c77e5fe794647d394be66e7ee79d06457a16bb4dba053e33b)
- final read 2: file sha256 51e12a8de7e2138c77e5fe794647d394be66e7ee79d06457a16bb4dba053e33b, reported 0 (A=0, O=0, N=5), held 0, changed: nothing. Report: `drift-sweep-i2e-reads/final-assign-read-2.md`.

LAST READ: final read 2, 0 disagreements that hold. Order at the end: last edit (edit 2), then last read (final read 2).

LEFT: none. Not verified by the readers (outside the code list): the pointer to `refs/select.md` for the hard prerequisites, and the label "gate G7".

Pins: `/tmp/i2e/pins-map.md` (3 blocks: MAP-13 two phrases; the two `ASSIGN_PHRASES` entries about who records a `person` ruling). No new condition needs a new pin.
