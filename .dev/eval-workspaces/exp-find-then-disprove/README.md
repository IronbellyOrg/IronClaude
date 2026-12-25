# Find, then disprove: a review experiment

This folder holds the experiment of issue 1671 and its sub-issue 1873. It compares today's
one-step code review of a finished task with a two-step review that first finds defects and
then tries to disprove them.

- `SPEC.md` is the specification and `DESIGN.md` the design. SPEC.md wins over DESIGN.md.
- Run the tests with `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`.
- This first change request adds `ftd/formats.py`, the reader and writer of the five record
  formats (case list, finding, repeat row, label, check record).
- The diff reader, the case checker and the case draw come in later change requests.
- `private/` is never tracked.
