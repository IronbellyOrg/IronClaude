# Find, then disprove: a review experiment

This folder holds the experiment of issue 1671; these files are issue 1671, part 01. It compares today's
one-step code review of a finished task with a two-step review that first finds defects and
then tries to disprove them.

- `SPEC.md` is the specification and `DESIGN.md` the design. SPEC.md is the text DESIGN.md calls
  `merged-requirements.md`, and SPEC.md wins over DESIGN.md.
- Run the tests with `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`.
- `ftd/formats.py` reads and writes the five record formats (case list, finding, repeat row,
  label, check record).
- `ftd/difflines.py` reads the added and shown lines of a saved diff. It is a new file, not the
  design's `ftd/numbered_diff.py`, which issue 1671, part 02 builds.
- `ftd/casecheck.py` passes or refuses a saved case and the case list. Run it with
  `uv run python .dev/eval-workspaces/exp-find-then-disprove/check_cases.py [--full] [<cases folder>]`.
  Exit code 0: every case passed. 1: one line per refusal. 2: wrong usage, or a list that
  cannot be read.
- The candidate list, the seeded draw and the trimming rule come in a later change request.
- `private/` is never tracked.
