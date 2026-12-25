Sub-issue 1863 (part 1 of 8 of the finding follow-ups experiment, issue 1674): build schema.py (six row shapes) and notes.py (notes reader, landing commits, six path rules, hash draw of 30 plus 3 packages, cap of 20, cases.json) with test_schema.py and test_notes.py in .dev/eval-workspaces/exp-finding-followups/, tests written first; build exactly what the sub-issue file lists and nothing of parts 2 to 8; the pull request also adds the specification files under .dev/brainstorms/20261225-140602-finding-followups-experiment/. Runner test command: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q and uv run ruff check .dev/eval-workspaces/exp-finding-followups/ @.dev/issues/1674/sub-issues/01-notes-reader-and-draw.md @.dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md @.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md

## Findings of the first review that this plan must fix

The first plan for this source (package TASK-WF-subIssue1863Part-20261225-145023) was reviewed and failed. The review report is `.dev/reflect/pre-subIssue1863-20261225145457/REPORT.md`. "Old plan" below means that first plan; its line numbers are given for the record.

### Blocking findings to fix

- M1 (old plan lines 41 and 44). `make_row(kind, **values)` cannot build a rating row, because the rating row has its own field `kind` (design specification line 71: `kind` of a rating row is `rating` or `check`). Fix: the row type is a position-only argument, `make_row(kind, /, **values)`, and one test builds a rating row with its `kind` field set.
- M2 (old plan line 131). The last check allowed `.dev/issues/` in the change, read the working-folder status instead of the change being delivered, and could not pass because `.dev/decisions/` and `.dev/reflect/` are untracked. Sub-issue acceptance check 6 allows only the experiment folder, the folder of the specification files and `.dev/tasks/`. Fix: stage by naming those three places (`git add .dev/eval-workspaces/exp-finding-followups/ .dev/brainstorms/20261225-140602-finding-followups-experiment/ .dev/tasks/`, never `git add -A` or `git add .`); save `git diff --cached --merge-base origin/integration --name-only` as `./artifacts/t4-scope.log`; the check passes only when the list is not empty and every line starts with one of the three places; `.dev/issues/` is not an allowed place; untracked folders that are not staged are neither read nor deleted.
- M3 (old plan lines 77 and 128). Sub-issue acceptance check 3 says "For every notes file"; the old plan ran the line-count check only on the 33 drawn packages. Fix: before the pool is built and before the cap, for every notes file at the pool commit, findings plus skipped lines plus unparsed lines must equal a count taken from the raw file text by code that does not call the parser (split on the newline character, drop line 1, count the lines with at least one character that is not white space); the run records the number of files checked, the number of mismatches (which must be 0) and the totals. The per-package check (kept plus not assessed equals findings) stays for the 33 drawn packages.
- M4 (old plan lines 94 and 100). `git diff-tree --no-commit-id --name-only -r -m --first-parent <landing>` lists the wrong files for a merge commit (1,277 files on the pool commit, where a comparison with the first parent lists 52). Fix: `git diff-tree --no-commit-id --name-only -r <landing>^1 <landing>`; when the landing commit has no parent, `git ls-tree -r --name-only <landing>`; two tests: path rule 5 on a merge made after the main line moved and touched a second candidate file, and a notes file added in the first commit of the made-up repository.

### Medium findings and notes the new plan must not repeat

- M5. The 2,000 changed-line limit for code, tests, prompts and plan of the whole experiment (merged requirements NFR-1) was missing. Record the added plus removed lines of `git diff --cached --merge-base origin/integration --numstat` in `./artifacts/t4-scope.log`.
- M6. The evidence check (design specification line 134) was missing. Order: tests and lint pass; stage; scope check; size record; `uv run superclaude evidence check --staged`. The commit and `uv run superclaude evidence check --range origin/integration...HEAD` come after the plan, in the submit step.
- M7. A cited path such as `scripts/release_prep.py:64,306` got an empty path. Strip trailing punctuation and extra line numbers before the path is read.
- M8. "Finding id" was loosely defined. Four real lines read `advisory note`, `impl-note note` or `caveat note` after the tag; say what they are.
- M9. A line with no path had two possible answers (`unresolved` or an empty rule name). Pick one.
- N1. No test fed an empty text or a one-line text (11 of the 784 real notes files have one line).
- N2. The line that names the sub-issue file also says "GitHub issue 1863", because that file is not part of the change.
- N3. Pass `-c core.quotePath=false` on git calls that print paths.
- Side note of the review: sub-issue line 24 puts "the unparsed lines" into `cases.json`. Settle whether that means all notes files or the drawn packages. A read-only count at the pool commit found about 30 unparsed lines in 784 files, so listing all of them is small.

## Revision 1

- Replaces package: TASK-WF-subIssue1863Part-20261225-153000 (archived under .dev/tasks/archive/TASK-WF-subIssue1863Part-20261225-153000/)
- Review report: .dev/reflect/pre-subIssue1863-20261225153459/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
