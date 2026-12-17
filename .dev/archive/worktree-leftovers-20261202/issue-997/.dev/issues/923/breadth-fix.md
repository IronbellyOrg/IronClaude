# Proposed Breadth wording (issue 923): NOT applied

Status: a proposal only. Nothing in `docs/`, `scripts/`, `tests/` or pull request 986 was changed. It goes in after Clay decides on merging pull request 986, as its own commit on whatever branch that decision leaves open.

## The problem

The framework's Breadth factor does not say which areas to count, and scorers read it two ways:

- **named areas:** every area the issue text names (the scorer input lists them as `areas_named`);
- **edited areas:** only the areas where files are changed.

Evidence that this moves scores:

- First re-score ([blind-rescore.md](./blind-rescore.md), same model family): Breadth differed on 3 of 5 items (323, 545, 703). On 545 the first scorer counted the four areas the body names (score 3), the re-scorer counted the one area where the edit happens (score 1).
- Holdout re-score ([holdout-rescore.md](./holdout-rescore.md), different model family, `gpt-6.1-sol`): Breadth differed on 2 of 5 (324: 1 against 3; 375: 0 against 2). For 290 and 320 the new scorer counted areas it must examine; for 324 it counted only the one named area and said the text gives no edit paths; for 375 it counted none.
- Over the 17 items re-scored in the three runs (5 fit items by the same family, all 12 holdout items by `gpt-6.1-sol`), Breadth differed on 7 (323, 545, 703, 324, 375, 607, 610) and by 2 on three of them (545, 324, 375). Breadth is not the only unstable factor: Unknowns differed on 8 (by 2 once, on 610), Authority on 6, Options on 5, Consequence on 3, Coupling on 3 (by 2 once, on 610) and Size on 2. This proposal fixes only Breadth; it does not address Unknowns or Options. (This line replaces an earlier one, written after the first holdout batch, that said Breadth was the only factor with differences of 2; the second holdout batch showed that was wrong.)
- The first scorer's own notes show the same split: for 545, 922, 607 and 610 the note says Breadth came from `areas_named` "though the edit is one help string / one docs page / one skill".
- The reference side counts edited areas: the facts script's `areas_of` runs on the files a pull request changed. A score that counts named areas is therefore measured differently from the label it is compared with.
- One more gap: the current text says to take the higher of two nearest anchors when the text does not say (How to score, step 1), but for an item with no paths one scorer used 0 (375) and the first used 2.

## Current text (docs/reference/complexity-framework.md, section "2. Breadth", the "Meaning" line)

> Meaning: how many areas the work touches or must look at, counted by the area rule below. Files under `tests/` and `.dev/`, and files at the repository root, never count.

## Proposed text (exact replacement of that one line)

> Meaning: how many areas the work changes, counted by the area rule below. For a bug, a feature or a task, an area counts when the work edits, adds, moves or deletes a file in it. For a decision or a question, an area counts when its files must be read or compared to reach the decision or the answer. An area that the text only mentions, or that a bug, feature or task only reads, does not count. Paths listed in the text are leads, not the count: write down the areas you counted and the step that puts the work in each. If the text names no path and you cannot tell which files change or are read, score the higher of the two nearest anchors. Files under `tests/` and `.dev/`, and files at the repository root, never count.

The anchor table (0, 1, 2 or 3 for none, one, two or three, four or more areas) and the area rule stay as they are. Why edited areas for the first three kinds: "more than one subsystem" in the claim rubric (issue 721) asks about where the work happens, and the labels are built from changed files. Why read areas for decisions and questions: the framework already says to score the work to reach the decision or answer (How to score, step 4), and a question usually changes no file, so counting only edits would give every question Breadth 0.

## What would have to be re-done if it is adopted

1. **Breadth column of the labelled set (all 36 rows).** The reading changes for every item, so all 36 need a fresh Breadth score by a scorer who sees the new wording. The first scorer's own notes flag rows whose Breadth came from named areas while the edit is in fewer: 545, 404, 607, 922 and 610 (these would most likely move down). Rows whose Breadth came from body text with no paths (324, 239, 330, 305, 323, 375 and others) are the ones the new "higher of the two nearest anchors" sentence decides, and could move either way.
2. **Everything computed from the table:** the sums, the computed bands and the split of fit and holdout agreement; the "Agreement" tables (all groups), the list of disagreeing rows, the confusion matrix, the line "Computed Trivial rows: 0", and the bullets of "What this says, plainly" that quote 18 of 36, 12 of 24, 6 of 12 and 35 of 36.
3. **Bands, steps 3 to 5 of "How the cutoffs were set":** the fit result (12 of 24), the tie among five Medium cutoffs and the choice of 14 were all computed with the old Breadth column, so the fit has to be run again on the 24 fit items and the cutoffs may change. `band()` and its constants in `scripts/complexity_facts.py`, and the band tests, change only if the cutoffs change. `test_labelled_set_table_matches_band` reads the table, so it passes again once the table is consistent.
4. **Files that quote the numbers:** the pull request 986 body ("18 of 36, 12 of 24, 6 of 12, within one band on 35 of 36"); `.dev/tasks/done/.../artifacts/scores.md` and its hash in `ledger.txt` stay as the record of the first run, and the new scores need their own file.
5. **docs/reference/complexity-evaluator-evaluation.md:** the scripts baseline (arm 0) turns areas named in the text into Breadth (line 120). Under the proposed wording that number is only a lead, so the arm 0 description and its expected weakness on Breadth need one sentence.
6. **Unchanged:** the five illustrative cases in the framework (their Breadth values already follow the proposed reading: bug 1, feature 2, task 1, decision 2, question 1), the area rule, the other six factors, and the tier rule.

## How much it could move (sensitivity, not a re-score)

Computed from the current table only, by lowering Breadth and recomputing with `band()`:

| Change to the Breadth column | Bands that change | Agreement with the labels (Trivial counted as Simple) |
|---|---|---|
| none (now) | none | 18 of 36 |
| Breadth lowered by 1 on every row where it is 2 or 3 | 456 Medium to Simple, 610 Simple to Trivial, 551 Complex to Medium | 16 of 36 |
| Breadth set to 1 on every row where it is above 1 (all work in one area; an extreme) | 545 Simple to Trivial, 456 Medium to Simple, 323 Complex to Medium, 891 Complex to Medium, 610 Simple to Trivial, 551 Complex to Medium | 14 of 36 |

So most bands would not move, a few near a cutoff would, and agreement with the labels would go down, not up. That is a reason to fix the wording anyway (it makes the score mean one thing and match how the labels are built), not a reason to expect better numbers.

## Who decides

Clay, after the decision on merging pull request 986. If the wording is adopted, the work is: edit the one line, re-score the 36 Breadth values with a scorer who sees only the new wording and the item text, regenerate the table and the agreement figures, refit the cutoffs on the 24 fit items, and then re-run `uv run pytest tests/complexity_facts tests/docs`.
