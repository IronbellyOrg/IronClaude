# Find, then disprove: a review experiment

This folder holds the experiment of issue 1671; these files are issue 1671, part 01. It compares today's
one-step code review of a finished task with a two-step review that first finds defects and
then tries to disprove them.

- `SPEC.md` is the specification and `DESIGN.md` the design. SPEC.md is the text DESIGN.md calls
  `merged-requirements.md`, and SPEC.md wins over DESIGN.md.
- Run the tests with `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`.
- `ftd/formats.py` reads and writes the five record formats (case list, finding, repeat row,
  label, check record) and three working-file formats (candidate, rejection, draw).
- `ftd/difflines.py` reads the added and shown lines of a saved diff. It is a new file, not the
  design's `ftd/numbered_diff.py`, which issue 1671, part 02 builds.
- `ftd/casecheck.py` passes or refuses a saved case and the case list. Run it with
  `uv run python .dev/eval-workspaces/exp-find-then-disprove/check_cases.py [--full] [<cases folder>]`.
  Exit code 0: every case passed. 1: one line per refusal. 2: wrong usage, or a list that
  cannot be read.
- `ftd/candidates.py` lists the finished tasks of this clone that can become a case, `ftd/draw.py`
  gives them their slots from a seed, and `ftd/trim.py` shortens a task's text by the rule in
  `TRIMMING.md`. Run them with `uv run python .dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py`
  followed by one of:
  - `candidates --out <file> [--repo <folder>]`
  - `draw --seed <integer> --candidates <file> [--rejections <file>] --out <file>`
  - `trim --plan <file> --task <id> [--drop <label>]... --out <file>`

  Exit code 0: the file was written. 1: the draw or the trimming failed and no file was written
  or changed. 2: wrong usage, a folder that is no git repository, or a file that cannot be read
  or written.
- `draw/` holds the candidate list (`draw/candidates.jsonl`), later the rejections and the draw.
  The draw file says which case is planted and is never sent to a model. The real seed is named
  by the coordinator; none is written in this folder.
- `private/` is never tracked.
