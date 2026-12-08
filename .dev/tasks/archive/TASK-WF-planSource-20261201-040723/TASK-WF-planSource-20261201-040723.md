---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planSource-20261201-040723
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Complexity framework, labelled set, placement evaluation and facts script (issue 923)

Source: ./source.md
Goal: One written complexity scoring framework with a checkable labelled set of 36 closed items, an evaluation of where the evaluator lives and how Jev and an LLM would be compared, and the smallest script that gathers the facts, all without touching any consumer's files.

## Constraints

- Python only through UV (`uv run pytest`, `uv run python`, `uv run ruff`). No live Jev call, no paid model run, no write to GitHub (no comment, label, edit or close); only read-only `gh` calls on closed items of IronbellyOrg/IronClaude.
- Do not edit the claim rubric (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`), the Complexity field logic (`refs/labels.md`), any issue template, or any file of the sibling issues 721, 898, 899, 930 and 921.
- Do not score or relabel any open issue. The labelled set uses closed issues only.
- Delivery files: `scripts/complexity_facts.py`, `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`. Evidence goes under `./artifacts/` of this package.

## Phase 1: Facts script

## Task 1: Write the facts script

Create `scripts/complexity_facts.py`, following the layout of `scripts/merged_pr_log.py` (module docstring, `main(argv)`, `if __name__ == "__main__"`). Pure functions: `area_of(path)` maps a repo path to an area (for `src/superclaude/<x>/<y>/...` the area is `<x>/<y>` for `skills`, `cli`, `agents`, `commands`, `hooks`, `core` and `<x>` for other `src/superclaude` folders; for `tests/<z>/...` the area is the area of its subject, so a test file never adds an area by itself and is reported under `tests`; `docs/...` is area `docs`; `scripts/...` is area `scripts`; anything else is its first path segment), `areas_of(paths)` returns the sorted distinct non-test areas, and `facts_from(issue, pr)` builds the facts dict from the JSON that `gh issue view` and `gh pr view` print. Network part: `fetch_issue(repo, n)` and `fetch_pr(repo, n)` call `gh` with `subprocess.run` (read-only `issue view` and `pr view` with `--json`), repo fixed by `--repo` with default `IronbellyOrg/IronClaude`. CLI: `uv run python scripts/complexity_facts.py <numbers...> [--repo R] [--pr N ...]` prints one JSON list. Facts per item: number, title, issue type, labels, body characters, comment count, distinct referenced issue numbers in the body, closing pull request numbers, and for a pull request its changed files, areas, additions, deletions, commit count and review count. A missing pull request is recorded as `pr: null`, never guessed.

Acceptance criteria:
- `uv run python scripts/complexity_facts.py --help` exits 0 and lists the arguments.
- The script contains no write call to GitHub: the only `gh` subcommands are `issue view` and `pr view`.
- `area_of` and `areas_of` are importable without network access.

## Task 2: Test the facts script

Depends on: Task 1

Create `tests/complexity_facts/test_complexity_facts.py` (plus `tests/complexity_facts/__init__.py` if the other test folders have one), loading the script with `importlib.util.spec_from_file_location` as `tests/merged_pr_log/test_merged_pr_log.py` does. Hand-written dicts in the shape of `gh ... --json` output cover: `area_of` for a skill file, a CLI file, a doc, a script, a test file and an unknown top-level path; `areas_of` ignoring tests and de-duplicating; `facts_from` with and without a pull request; referenced issue numbers de-duplicated and the issue's own number excluded.

Acceptance criteria:
- `uv run pytest tests/complexity_facts -v` passes with at least one test for each pure function and one failing-input case (empty file list).
- No test calls `gh` or the network.

## Phase 2: Labelled evidence

## Task 3: Gather facts for the 36 closed items

Depends on: Task 1

Run the script on exactly these closed issues of IronbellyOrg/IronClaude and save the JSON to `./artifacts/facts.json`. Bugs: 496, 545, 404, 387, 517, 780, 607, 566. Features: 811, 926, 523, 330, 438, 305, 323, 655. Tasks: 922, 610, 703, 60, 324, 363, 576. Decisions: 290, 289, 580, 551, 723, 826, 571. Questions: 444, 463, 320, 304, 574, 573. For each item with a closing pull request that the issue lists, pass that pull request's number so its files are counted. If any item is open, not found or in another repo, replace it with another closed issue of the same kind from `gh issue list --state closed` and record the swap in `./artifacts/facts-notes.md`.

Acceptance criteria:
- `./artifacts/facts.json` has 36 entries, each with a number, title and comment count, and at least 5 per kind in `./artifacts/facts-notes.md`'s kind table.
- Every entry's state is closed (stated in `./artifacts/facts-notes.md`).

## Task 4: Fix the reference band of every item before any factor score

Depends on: Task 3

Write `./artifacts/reference-bands.md`: one row per item with the item number, kind, the reference band (Simple, Medium or Complex) and the outcome evidence it rests on (pull request size and areas from `facts.json`, comment and review counts, whether an owner decision was needed, what the closing text says). Mark each item `fit` or `holdout`: every third item in the order of Task 3 is `holdout` (12 items), the rest are `fit` (24). This file is written before any factor score exists and is not edited after Task 6 starts.

Acceptance criteria:
- 36 rows, each with a band and an evidence cell that is not empty.
- 12 rows are `holdout`, chosen by position, not by outcome.

## Phase 3: Framework document

## Task 5: Write the framework document: factors, scale, area rule, consumers and the tier rule for 921

Depends on: Task 2

Create `docs/reference/complexity-framework.md` with: what the framework is and what it replaces (the claim rubric hours rule at `refs/claim.md` lines 66 to 72, the Complexity field set from `--depth` at `refs/labels.md` lines 28 to 36, the open tier choice of issue 921); the seven factors Size, Breadth, Unknowns, Consequence, Coupling, Authority and Options, each with a 0 to 3 definition that works for a bug, feature, task, decision and question and one worked line per kind; the area rule of `area_of` as the definition of "subsystem" for Breadth and for issue 721; why cost of waiting is not a factor (urgency belongs to Priority) flagged for Clay to confirm; the consumer map (721, 898 and 899, 930, 921 and the GitHub Complexity field: what each reads and the band-to-value mapping, plus the rule that `/sc:implement` and every other consumer read the band and never score again); and the tier rule for issue 921 decision D2 (None, Lite, Standard, Full) written in terms of factor scores and marked as ready-to-post text that is not posted. State plainly that nothing here is wired into any consumer yet. The sections Bands and Labelled set are added by Task 6.

Acceptance criteria:
- The document names all seven factors with a 0 to 3 anchor for each score and a worked line for each of the five kinds.
- The consumer map has one row each for issues 721, 898, 899, 930, 921 and the Complexity field, and states that no file of those consumers is changed.
- The 921 tier rule is a table keyed on factor scores and is labelled as not posted to GitHub.

## Task 6: Score the 36 items, fit the bands and add the band rule

Depends on: Task 4, Task 5

Score every item on the seven factors from its issue text and `./artifacts/facts.json` (write `./artifacts/scores.md` first). Fit the band thresholds and override rules on the 24 `fit` items against their reference bands, freeze them, then report agreement on the 12 `holdout` items without changing the thresholds. Add `band(scores)` to `scripts/complexity_facts.py` implementing the final rule (sum thresholds plus overrides, Trivial floor), and add to the framework document the sections Bands (exact thresholds, overrides, Trivial) and Labelled set (a table with columns item, kind, the seven scores, sum, computed band, reference band, split and evidence). Report fit and holdout agreement honestly, including every miss, and state that one agent made all labels, that the thresholds are provisional, and that Clay or a reviewer must re-score 5 items to within one band.

Acceptance criteria:
- `./artifacts/scores.md` exists before the thresholds are written, and the framework's Labelled set table has 36 rows with at least 5 per kind.
- The document states fit agreement and holdout agreement as counts (for example 20 of 24 and 9 of 12) and lists every disagreeing row.
- `band` in `scripts/complexity_facts.py` returns, for every Labelled set row, the computed band the table shows.

## Task 7: Test the band rule against the document's table

Depends on: Task 6

Extend `tests/complexity_facts/test_complexity_facts.py`: unit tests for `band` at each threshold edge and for each override, and a test that parses the Labelled set table of `docs/reference/complexity-framework.md` (pipe-split rows under that heading) and asserts for every row that `band` of its seven scores equals the computed band shown, that the sum column equals the sum of the scores, that there are at least 30 rows, and that each of bug, feature, task, decision and question has at least 5 rows.

Acceptance criteria:
- `uv run pytest tests/complexity_facts -v` passes.
- Changing one score in the table makes the test fail (checked once by hand and recorded in the task's reply, then reverted).

## Phase 4: Evaluation document

## Task 8: Write the placement evaluation (G2)

Depends on: Task 5

Create `docs/reference/complexity-evaluator-evaluation.md` with part one, where the evaluator lives. Evidence to read and cite before writing: `uv run superclaude review panel resolve --help`; `src/superclaude/cli/review/panel.py` (`_PANEL_KEYS` line 37, `_SLOT_KEYS` line 46, `validate_panel` line 160, `_REFLECT_MAX_REVIEWERS` line 73, `resolve` line 585); the packaged templates under `src/superclaude/cli/review/data/`; `docs/reference/review-panel-live7.md`; the Jev operations guide `docs/docs-product/ops/jev-litellm-gateway-operational-guide.md` (Jev is a decision API, not a chat model); issues 520 and 549. Compare three candidates in one table: extend the Review Panel (a template with a scorer slot and an evidence slot), a standalone skill that consumer skills call, and a script library with a CLI. Say yes or no to hosting in the panel, name the smallest change if yes, recommend one candidate and state the owner decision that remains open (decision D2-c says it is decided after this evaluation).

Acceptance criteria:
- The document answers G2 with an explicit yes or no and cites the real schema keys and line numbers it read.
- The standalone-skill shape is evaluated against the same criteria as the other two, including how a consumer skill would call it and what it would read from the framework.
- Every cited path and line number was read in this task.

## Task 9: Write the comparison design (G3)

Depends on: Task 8

Add part two to `docs/reference/complexity-evaluator-evaluation.md`: the measured comparison, scripts baseline first. Arms in order: the scripts baseline (scripts gather the facts, fixed questions, a fixed rule gives the band); a small LLM that gathers the evidence and phrases the fixed questions; Jev answering the typed questions with the fixed rule turning probabilities into a band; and the combinations the issue lists (Jev scores first and an LLM explains; LLM only). For each arm: inputs, who writes the questions, what is measured (agreement with the reference bands of the labelled set, miss size in bands, cost, latency), and the keep rule (kept only if it beats the scripts baseline on the labelled set by a margin Clay fixes before the run). Add the gates from the sources: freeze the labelled set and the margin before any run; public fixtures only; a precision gate against independent labels before Jev is enabled (operations guide line 288; the earlier trial in issue 346 was right on 6 of 24); no live Jev call and no paid run without Clay's typed go; follow the structure of issue 611. List what Clay must provide before a live run and propose one follow-up issue per arm worth testing as text only, not filed.

Acceptance criteria:
- The document lists the arms in the order baseline, small LLM gatherer, Jev, combinations, with a keep rule for each.
- It states that no live Jev call and no paid run happened for this issue and that none may happen without Clay's go.
- The labelled-set size and the split (24 fit, 12 holdout) are referenced from the framework document, not restated with different numbers.

## Phase 5: Index and close-out

## Task 10: Add the documents to the reference index and check nothing else changed

Depends on: Task 7, Task 9

Add one row each for `complexity-framework.md` and `complexity-evaluator-evaluation.md` to the Contracts and design notes table of `docs/reference/README.md`. Write nothing else outside the delivery files and this package.

Acceptance criteria:
- `docs/reference/README.md` links both documents and the links resolve.
- `uv run ruff check scripts/complexity_facts.py tests/complexity_facts` and `uv run ruff format --check scripts/complexity_facts.py tests/complexity_facts` pass.
- `git diff --name-only origin/integration` lists only the delivery files, the files of this plan's own package folder under `.dev/tasks/` and `.dev/issues/923/`; no file of `src/superclaude/skills/sc-issue-protocol/` is changed.
- `uv run pytest tests/complexity_facts tests/docs -q` passes.
