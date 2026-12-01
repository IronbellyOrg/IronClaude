---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planSourceR2-20261201-045448
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Complexity framework, labelled set, placement evaluation and facts script (issue 923, revised plan)

Source: ./source.md
Goal: One written complexity scoring framework with a checkable labelled set of 36 closed items, an evaluation of where the evaluator lives and how Jev and an LLM would be compared, and the smallest script that gathers the facts, without touching any consumer's files.

## Constraints

- Python only through UV (`uv run pytest`, `uv run python`, `uv run ruff`). No live Jev call and no paid model run.
- GitHub is read-only: `gh issue view`, `gh issue list`, `gh pr view` and `gh api` GET calls on IronbellyOrg/IronClaude are allowed on any issue whatever its state (the sibling issues 721, 898, 899, 930, 921, the evidence issues 923, 520, 549, 611, 346, and the labelled items). No comment, label, edit, close or any other write. Open issues are read, never scored or relabelled; the labelled set uses closed issues only.
- Do not edit the claim rubric (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`), the Complexity field logic (`refs/labels.md`), any issue template, or any file of the sibling issues 721, 898, 899, 930 and 921.
- Do not stage `.claude/` mirrors; `.dev/tasks/` is always staged, and so is `.dev/issues/923/` (M-01). Review folders under `.dev/reflect/` stay on disk, are not staged and are not part of the change set.
- Delivery files: `scripts/complexity_facts.py`, `tests/complexity_facts/__init__.py`, `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`. Evidence goes under `./artifacts/` of this package.
- The area rule is one rule, defined in Task 1 and stated in Task 5: product areas only. `src/superclaude/skills/<name>/...` is `skills/<name>`; `src/superclaude/cli/<name>/...` is `cli/<name>`; every other file under `src/superclaude/` (flat folders agents, commands, core, hooks, and the top-level files of skills and cli) is `<first folder under src/superclaude>`; `docs/...` is `docs`; `scripts/...` is `scripts`; any other first segment (for example `.github`) is its own area; paths under `tests/` are reported as `tests`, paths under `.dev/` and `plugins/` and files at the repository root as `meta`, and `tests` and `meta` never count as an area.

## Phase 1: Facts script

## Task 1: Write the facts script

Create `scripts/complexity_facts.py`, following the layout of `scripts/merged_pr_log.py` (module docstring, `main(argv)`, `if __name__ == "__main__"`). Pure functions: `area_of(path)` implements the area rule of the Constraints and returns the area string, or `tests` or `meta` for the paths that never count; `areas_of(paths)` returns the sorted distinct counting areas; `paths_named(text)` returns the repository paths a text names (tokens that contain a `/` and start with a known first segment: `src/`, `tests/`, `docs/`, `scripts/`, `.github/`); `facts_from(issue, pr)` builds the facts dict from the JSON that `gh issue view` and `gh pr view` print, including `areas_named` (the counting areas of `paths_named(body)`). Network part: `fetch_issue(repo, n)` and `fetch_pr(repo, n)` call `gh` with `subprocess.run` (read-only `issue view` and `pr view` with `--json`, the issue fetch including `closedByPullRequestsReferences`, `stateReason` and `issueType`), repo fixed by `--repo` with default `IronbellyOrg/IronClaude`. CLI: `uv run python scripts/complexity_facts.py <NUMBER or NUMBER:PR>... [--repo R]` prints one JSON list; when no pull request is given with a number, the closing pull requests listed by the issue are fetched. Facts per item: number, title, issue type, state and state reason, labels, body characters, comment count, distinct referenced issue numbers in the body (the issue's own number excluded), `areas_named`, closing pull request numbers, and for a pull request its changed files, `areas`, additions, deletions, commit count and review count. A missing pull request is recorded as `pr: null`, never guessed.

Acceptance criteria:
- `uv run python scripts/complexity_facts.py --help` exits 0 and lists the arguments, including the `NUMBER:PR` form.
- The script contains no write call to GitHub: the only `gh` subcommands are `issue view` and `pr view`.
- `area_of`, `areas_of`, `paths_named` and `facts_from` are importable and run without network access.

## Task 2: Test the facts script

Depends on: Task 1

Create `tests/complexity_facts/__init__.py` (empty, as `tests/merged_pr_log/__init__.py`) and `tests/complexity_facts/test_complexity_facts.py`, loading the script with `importlib.util.spec_from_file_location` as `tests/merged_pr_log/test_merged_pr_log.py` does. Hand-written dicts in the shape of `gh ... --json` output cover: `area_of` for a skill file (`skills/<name>`), a cli subfolder file (`cli/<name>`), a top-level cli file (`cli`), a flat-folder file under agents, commands and core (the folder name), a hooks file, a doc, a script, a `.github` file, a test file (expected value `tests`), a `.dev` file, a `plugins` file and a root file (expected value `meta`); `areas_of` ignoring `tests` and `meta` and de-duplicating, and an empty list; `paths_named` on a body that names two paths and one non-path; `facts_from` with and without a pull request, with `areas_named`, with referenced issue numbers de-duplicated and the issue's own number excluded.

Acceptance criteria:
- `uv run pytest tests/complexity_facts -v` passes with at least one test for each pure function, the exact expected values above, and one failing-input case (empty file list).
- No test calls `gh` or the network.

## Phase 2: Labelled evidence

## Task 3: Gather facts for the 36 closed items

Depends on: Task 2

Run the script on exactly these closed issues of IronbellyOrg/IronClaude and save the JSON to `./artifacts/facts.json`. Bugs: 545, 404, 387, 517, 780, 607, 566, 456. Features: 926, 523, 330, 438, 305, 323, 375, 891. Tasks: 922, 610, 703, 60, 324, 239, 357. Decisions: 290, 289, 580, 551, 723, 826, 571. Questions: 444, 463, 320, 574, 575, 573. Items 580, 551, 723, 444, 463, 320 and 573 were closed NOT_PLANNED; for a decision or a question that closure is the recorded answer (no), so the item stays and its row will be marked `outcome: answered-no`. Every other item must be closed COMPLETED. If an item is open, not found, in another repository, closed DUPLICATE, or (for a bug, feature or task) closed NOT_PLANNED, replace it with another closed COMPLETED issue of the same kind from `gh issue list --state closed` and record the swap. The kind of an item is decided by this rule, not by the GitHub issue type: bug if it reports wrong behaviour; feature if it asks for new behaviour; task if it is a bounded chore with no design choice; decision if it asks someone with authority to choose between options; question if it asks to find something out. Write `./artifacts/facts-notes.md` with the kind of every item, its state reason, any swap, and the kind counts.

Acceptance criteria:
- `./artifacts/facts.json` has 36 entries, each with a number, title, state reason and comment count.
- `./artifacts/facts-notes.md` shows at least 5 items per kind, every bug, feature and task closed COMPLETED, and every swap or its absence.

## Task 4: Fix the reference band of every item before any factor score

Depends on: Task 3

Write `./artifacts/reference-bands.md`: one row per item with the item number, kind, the reference band (Simple, Medium or Complex), `outcome` (`done` or `answered-no`) and the outcome evidence it rests on. For a done item the evidence is the pull request size and areas from the `pr` block of `facts.json` (areas by the Task 1 rule), comment and review counts, and what the closing text says; for an item with no linked pull request it is the comment count, the referenced issues and the closing text. For an `answered-no` decision or question it is the number of options, decisions and owner comments. The main agent reads the `pr` block and the closing text only in this task, and the bands are frozen before any scoring (M-02). Mark each item `fit` or `holdout`: every third item in the order of Task 3 is `holdout` (12 items), the rest are `fit` (24). After writing the file, append its sha256 to `./artifacts/ledger.txt` with a UTC timestamp. The file is not edited afterwards.

Acceptance criteria:
- 36 rows, each with a band, an outcome value and a non-empty evidence cell; 12 rows are `holdout`, chosen by position.
- `./artifacts/ledger.txt` has one line with the sha256 of `./artifacts/reference-bands.md` and it matches the file.

## Phase 3: Framework document

## Task 5: Write the framework document: factors, scale, area rule, consumers and the tier rule for 921

Depends on: Task 2

First read, with read-only `gh issue view <N> --repo IronbellyOrg/IronClaude --json title,body,state,comments`, issues 721, 898, 899, 930 and 921 and note what each reads from a complexity or depth signal. Then create `docs/reference/complexity-framework.md` with: what the framework is and what it replaces (the claim rubric hours rule at `refs/claim.md` lines 66 to 72, the Complexity field set from `--depth` at `refs/labels.md` lines 28 to 36, the open tier choice of issue 921); the seven factors with the meaning the source fixes for each, Size (hours of active work, summed per piece), Breadth (areas touched, counted by the area rule of the Constraints), Unknowns (share of causes, answers or methods not yet verified), Consequence (harm and reversibility, outward action, security, data loss, spend), Coupling (blocked-by, overlapping issues and PRs), Authority (who must decide) and Options (credible alternatives and how close they are), each with a 0 to 3 anchor and one worked line per kind (bug, feature, task, decision, question); the area rule as the definition of "subsystem" for issue 721; why cost of waiting is not a factor (urgency belongs to Priority), flagged for Clay to confirm; the consumer map (721, 898 and 899, 930, 921 and the GitHub Complexity field: what each reads and the band-to-value mapping, plus the rule that `/sc:implement` and every other consumer read the band and never score again); and the tier rule for issue 921 decision D2 (None, Lite, Standard, Full) written in terms of factor scores and marked as ready-to-post text that is not posted. State plainly that nothing here is wired into any consumer yet. The sections Bands and Labelled set are added by Task 6.

Acceptance criteria:
- The document names all seven factors, each with the meaning above, a 0 to 3 anchor for every score and a worked line for each of the five kinds.
- The consumer map has one row each for issues 721, 898, 899, 930, 921 and the Complexity field, a line naming which of those five issues were read, and states that no file of those consumers is changed.
- The 921 tier rule is a table keyed on factor scores and is labelled as not posted to GitHub.

## Task 6: Score the 36 items, fit the bands and add the band rule

Depends on: Task 4, Task 5

First check that the sha256 in `./artifacts/ledger.txt` still matches `./artifacts/reference-bands.md`. Then, before anything else, the main agent writes `./artifacts/issue-inputs.json` from `facts.json` (fields number, title, type, labels, body size, referenced issues, `areas_named`) plus the raw issue body fetched with the read-only `gh issue view <N> --json body` for each of the 36 items, with no `pr` block, no closing text, no state reason and no comment count (M-02). It then hands scoring to a fresh subagent that receives only `issue-inputs.json` and the factor definitions of the framework document, and that writes `./artifacts/scores.md`: one row per item with the seven factor scores and a `fields used` column (Breadth is scored from `areas_named`). `scores.md` lists the files that scorer read; blindness is instructed, not enforced, and the framework document says so (M-02). Append the sha256 of `scores.md` to `./artifacts/ledger.txt`. Then fit the band thresholds and override rules on the 24 `fit` items against their reference bands, freeze them, and report agreement on the 12 `holdout` items without changing the thresholds. Add `band(scores)` to `scripts/complexity_facts.py` implementing the final rule (sum thresholds plus overrides, Trivial floor), and add to the framework document the sections Bands (exact thresholds, overrides, Trivial) and Labelled set (a table with columns item, kind, outcome, the seven scores, sum, computed band, reference band, split and evidence). A computed Trivial counts as agreeing with a reference Simple and is reported separately. Report agreement as counts for all items, for fit and holdout, for items with and without a closing pull request, and for the `answered-no` items, list every disagreeing row, and state that one agent made all labels, that the thresholds are provisional, that bodies may have been edited after filing (8 of the 36 were: 517, 780, 607, 523, 323, 571, 574, 575) and agreement is reported for those items separately, that referenced issues feed both the bands of items without a pull request and the scores (M-02), that the fields are present-day values and not reconstructed filing-time evidence, and that Clay or a reviewer must re-score 5 items to within one band.

Acceptance criteria:
- The ledger shows the reference-bands hash unchanged and the `scores.md` hash logged before the Bands section exists in the document; `./artifacts/scores.md` has a `fields used` column that names no `pr` field and lists the files the scorer read (M-02).
- The framework's Labelled set table has 36 rows with at least 5 per kind, and the document states the agreement counts listed above and every disagreeing row.
- `band` in `scripts/complexity_facts.py` returns, for every Labelled set row, the computed band the table shows.

## Task 7: Test the band rule against the document's table

Depends on: Task 6

Extend `tests/complexity_facts/test_complexity_facts.py`: unit tests for `band` at each threshold edge and for each override, and a test that parses the Labelled set table of `docs/reference/complexity-framework.md` (pipe-split rows under that heading) and asserts for every row that `band` of its seven scores equals the computed band shown, that the sum column equals the sum of the scores, that there are at least 30 rows, and that each of bug, feature, task, decision and question has at least 5 rows.

Acceptance criteria:
- `uv run pytest tests/complexity_facts -v` passes.
- Changing one score in the table makes the test fail (checked once by hand and stated in the task's reply, then reverted).

## Phase 4: Evaluation document

## Task 8: Write the placement evaluation (G2)

Depends on: Task 5

Read, with read-only `gh issue view`, issues 520 and 549 (both open; reading them is allowed). Create `docs/reference/complexity-evaluator-evaluation.md` with part one, where the evaluator lives. Evidence to read and cite before writing: `uv run superclaude review panel resolve --help`; `src/superclaude/cli/review/panel.py` (`_PANEL_KEYS` line 37, `_SLOT_KEYS` line 46, `validate_panel` line 160, `_REFLECT_MAX_REVIEWERS` line 73, `resolve` line 585); the packaged templates under `src/superclaude/cli/review/data/`; `docs/reference/review-panel-live7.md`; the Jev operations guide `docs/docs-product/ops/jev-litellm-gateway-operational-guide.md` (Jev is a decision API, not a chat model); issues 520 and 549. Compare three candidates in one table: extend the Review Panel (a template with a scorer slot and an evidence slot), a standalone skill that consumer skills call, and a script library with a CLI. Say yes or no to hosting in the panel, name the smallest change if yes, recommend one candidate and state the owner decision that remains open (decision D2-c says it is decided after this evaluation).

Acceptance criteria:
- The document answers G2 with an explicit yes or no and cites the real schema keys and line numbers it read.
- The standalone-skill shape is evaluated against the same criteria as the other two, including how a consumer skill would call it and what it would read from the framework document.
- Every cited path and line number was read in this task, and the reply names issues 520 and 549 as read.

## Task 9: Write the comparison design (G3)

Depends on: Task 6, Task 8

Read, with read-only `gh issue view`, issues 611 and 346 (611 is open; reading it is allowed). Add part two to `docs/reference/complexity-evaluator-evaluation.md`: the measured comparison, scripts baseline first. Arms in order: the scripts baseline (scripts gather the facts, fixed questions, a fixed rule gives the band); a small LLM that gathers the evidence and phrases the fixed questions; Jev answering the typed questions with the fixed rule turning probabilities into a band; and the combinations the issue lists (Jev scores first and an LLM explains; LLM only). For each arm: inputs, who writes the questions, what is measured (agreement with the reference bands of the labelled set, miss size in bands, cost, latency), and the keep rule (kept only if it beats the scripts baseline on the labelled set by a margin Clay fixes before the run). Add the gates from the sources: freeze the labelled set and the margin before any run; public fixtures only; a precision gate against independent labels before Jev is enabled (operations guide line 288; the earlier trial in issue 346 was right on 6 of 24); no live Jev call and no paid run without Clay's go; follow the structure of issue 611. List what Clay must provide before a live run and propose one follow-up issue per arm worth testing as text only, not filed.

Acceptance criteria:
- The document lists the arms in the order baseline, small LLM gatherer, Jev, combinations, with a keep rule for each.
- It states that no live Jev call and no paid run happened for this issue and that none may happen without Clay's go.
- The labelled-set size and the split (24 fit, 12 holdout) are referenced from the framework document, not restated with different numbers.

## Phase 5: Index and close-out

## Task 10: Add the documents to the reference index and check the change set

Depends on: Task 7, Task 9

Add one row each for `complexity-framework.md` and `complexity-evaluator-evaluation.md` to the Contracts and design notes table of `docs/reference/README.md`. Run `git add .dev/tasks`, `git add .dev/issues/923` and `git add` of the delivery files, then check the change set. The allowed changed files are the delivery files, the files under `.dev/tasks/` of every package whose id starts with `TASK-WF-planSource` (this plan's own package, its eventual `done/` folder, and each earlier plan of this issue in `archive/`), nothing else under `.dev/tasks/`, and `.dev/issues/923/` (M-01). Write nothing else.

Acceptance criteria:
- `docs/reference/README.md` links both documents and the links resolve.
- `uv run ruff check scripts/complexity_facts.py tests/complexity_facts` and `uv run ruff format --check scripts/complexity_facts.py tests/complexity_facts` pass.
- `git diff --cached --name-only` shows no `.claude/` path and only the allowed changed files named in the step (M-01), and `git status --porcelain` lists no untracked file other than `.dev/reflect/` review folders.
- `git diff --name-only origin/integration...HEAD` plus `git diff --cached --name-only` list only the allowed changed files named in the step: the delivery files, the files under `.dev/tasks/` of packages whose id starts with `TASK-WF-planSource` (this plan's package, its `done/` folder, earlier plans in `archive/`) and `.dev/issues/923/` (M-01); no file of `src/superclaude/skills/sc-issue-protocol/` is changed.
- `uv run pytest tests/complexity_facts tests/docs -q` passes.
