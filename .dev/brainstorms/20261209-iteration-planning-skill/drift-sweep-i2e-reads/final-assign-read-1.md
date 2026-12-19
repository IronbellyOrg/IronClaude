sha256 of the file the reader was given: 302f1c823e6ba1e281d27e879dab6bbe059eb07b6604badb19f60eae01143eb4
reader prompt: ./artifacts/reader-prompts/final-assign-read-1.md

I found one omission (O) and no places where the text states something wrong (A). I also found one doubt I could not settle. I read all of `assign.md` against `assignment.py`, `rulings.py`, `selection.py`, `config.py`, `vocabulary.json`, and the `assign`, `ruling add` and run-opening code in `iterplan.py`. I also read parts of `intake.py`, `state.py`, `snapshot.py` and `live.py` to check claims that depend on them.

## Disagreements

**O1, who can record a `person` ruling (minor, not COMPLETE-CLAIMING)**
- Text, line 59: "`person` (one story, one owner) is recorded with `ruling add` by the approver, or by the session with a cited source".
- Code: `rulings.py:247` sets `who = by or (approver if kind in APPROVER_ONLY else "session")`. `rulings.py:248` accepts any configured person as `--by`. `person` is in `ruling_kinds_approver_or_cited` (`vocabulary.json:39-46`), and the quoted-words rule at `rulings.py:255` fires only when `who == approver`. So `--by <another configured person>` records a `person` ruling with no quote requirement.
- The text names only two recorders and does not say a third is possible.

## Notes (N)

None. I found nothing that is wording only.

## What held (shortened)

Opening and closing lines (3, 63); candidate list (6-12) including `effective_access` (`selection.py:113-119`), `people_access` from `facts.json` (`selection.py:399`), `unknown` stored only on `GhError` (`intake.py:437-438`), the "access not verified" note only for the owner finally given (`assignment.py:298-300`, `iterplan.py:1575`); light profile (14-18); rule table (24-32) including rule orders, sort orders and the sweep of `same-owner.tsv`; ratio (34); theme owner proposal (38); split table (42-53); result line and notes (55); rulings (59) apart from O1; stops (67).

## Not verified

- Hard prerequisites (line 16): "The hard prerequisites are those named in `refs/select.md`" points to a document the reader did not read. The code builds them in `selection.load_inputs` (`selection.py:353-383`).
- Gate G7 (line 63): "no end check tests it (gate G7, owner per story)" is not checkable from the files given. `ends_6` itself does no ceiling test.
- Writers of `ongoing.tsv` and `issues.tsv`: the sorted-order claims for assignees and branches rest on `snapshot.py`, read only in part.

## Not read

`.dev/`, `tests/`, design or planning documents, `refs/select.md`, most of `snapshot.py` and `live.py`, the rest of `state.py`, `config.py` and `intake.py`.
