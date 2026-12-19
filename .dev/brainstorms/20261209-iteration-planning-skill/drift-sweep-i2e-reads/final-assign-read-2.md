sha256 of the file the reader was given: 51e12a8de7e2138c77e5fe794647d394be66e7ee79d06457a16bb4dba053e33b
reader prompt: ./artifacts/reader-prompts/final-assign-read-2.md

## Disagreements (A and O)

None. Every sentence the reader could check against the code matched, apart from the wording notes below.

## Notes (N)

1. "The first rule that gives the story an owner wins." Rule 6 always places every story (`assignment.py:258-277`); rule 7 (`_light_rule`, `assignment.py:278`) then re-places stories whose rule is `theme-owner` (`assignment.py:344`). The rule 7 table row says "moved from the stories that rule 6 placed", so the table is right; only the lead sentence is loose.
2. Rule 4 `github-assignee`: the text is silent on case; the code compares `p["login"].lower() == login.lower()` (`assignment.py:161`).
3. Under "Rulings that change it", "each with a source": the code also requires a non-empty key and reason (`rulings.py:243-245`) and a story key for `person` (`rulings.py:120-124`). The text does not claim to list all the checks.
4. The theme owner proposal also runs when the ruling's person is unknown or not active (`assignment.py:238-245`); line 59 covers this ("`assign` ignores a ruling whose person is not active").
5. "access not verified": the receipt field is `access_not_verified`, a list of `[person id, repository key]` pairs (`iterplan.py:1575`); the phrase is the note text in the story's `detail` (`assignment.py:299`). Label difference only.

## What held (shortened)

Run opening and `assign` verb (`iterplan.py:1537-1579`, `state.py:830`, `state.py:696`); candidates (`assignment.py:103-117`), `effective_access` (`selection.py:113-119`), `people_access` written only at intake (`intake.py:410-450`, `568`, `620`) and the `live` verb does not write `facts.json`; light profile and ceiling (`assignment.py:74-100`, `124-128`, `config.py:450-457`); rules 1 to 5; rule 6 and the theme owner proposal (`assignment.py:166-195`, `233-277`); split rules; rule 7 (`assignment.py:330-369`); results and rulings (`rulings.py:243-259`, `iterplan.py:428`, `selection.py:122-148`); the "Ends when" claim (`state.py:834`).

## Not verified

- The pointer to `refs/select.md` for the hard prerequisites (code builds `hard_edges` from five sources, `selection.py:353-382`).
- That wave 4 produces `plan/same-owner.tsv` (only that `assign` reads it was confirmed).
- "gate G7, owner per story" (no search for the G7 gate).
- `snapshot.branch_matches` and `pr_link`.
- Other code paths that might set a stop (only `state.py:696` found).
