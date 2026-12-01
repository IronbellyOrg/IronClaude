---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-planSourceR3Rev1-20261201-085401
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Complexity follow-up: re-score evidence in the repository, the Breadth wording, and the note that Simple is rarely reached (issue 923, revised plan)

Source: ./source.md
Goal: Put the blind re-score of 5 fit items and the holdout re-score of all 12 holdout items into the repository (an evidence page under `docs/reference/` plus the raw inputs under `.dev/issues/923/rescore/`), adopt the Breadth wording of `.dev/issues/923/breadth-fix.md` in the framework document, state in the framework that Simple is rarely reached and that the cutoffs wait for outcome-based labels, and bring the evaluation document and the README in line with what now exists. Documents only.

## Constraints

- Documents only. Do not change `scripts/complexity_facts.py`, anything under `tests/` or `src/`, the band cutoffs, the Labelled set table rows, the Bands table or the Consumers table. Do not change the claim rubric, the Complexity field logic, any issue template or any file of issues 721, 898, 899, 930 or 921. Do not post the tier rule for issue 921; it needs the owner's typed go.
- Never stage `.claude/` and never use `git add -f`. Running `make sync-dev` is allowed: it writes only the gitignored `.claude/` mirrors, which are not part of the change set. `.dev/tasks/` is always staged (`git add .dev/tasks`).
- Base for every diff: `HEAD` of this branch, which is 6cc2e8291258e25d6fce531a72137ee8a7b0002e (the branch was fast-forwarded to `origin/integration` and holds no commit of its own). The plan commits nothing, so `HEAD` stays the base. Source AC2, AC3, AC4, AC6 and AC7 name `origin/integration`; they are read as `HEAD` because that ref moves when other work merges (pull request 990 moved it while this work ran). A diff criterion in this plan is `git diff HEAD -- <file>` for the hunks of one document and `git diff --name-only HEAD` for the changed-file list.
- Python only through UV (`uv run pytest`, `uv run python`). Do not commit or push in this plan; the pull request is opened afterwards by `/sc:pr-submit --monitor 3`. A task stages the files it creates with `git add <path>` so that `git diff --name-only HEAD` lists them. Untracked folders made by other work (`.dev/issues/991`, `.dev/issues/993` to `.dev/issues/996`, `.dev/reflect/`) are outside every file-list criterion.
- No live Jev call, no paid run and no GitHub write in this plan; `gh` is not called.
- New text uses no em dashes and no en-dash ranges, and is plain English. Every number in new text equals the number in the local record it comes from: `.dev/issues/923/blind-rescore.md`, `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/breadth-fix.md`. Nothing is re-derived.
- A statement about the holdout scorer's model is limited to what the records show: the gateway proxy log shows `gpt-6.1-sol` served both holdout batches with no fallback line, and the log has no run id.
- Issue numbers are plain text (for example "issue 991"); never pass a link flag to any tool.
- Where a task quotes text of a document to replace, it finds the text by that quoted wording, not by a line number: line numbers move when another task edits the same document.

## Phase 1: Evidence in the repository

## Task 1: Keep the re-score inputs, scores and proxy lines under .dev/issues/923/rescore/

Create the folder `.dev/issues/923/rescore/` and put these files in it (copies; the originals are scratch files outside the repository, so copy them first; if any source file is missing, stop and report the missing path instead of recreating it):
- `framework.md` from `/tmp/impl923/holdout/framework.md` (the framework text the scorers read, lines 1 to 203 of the framework document; sha256 fda51f68bf71fdb5e3206bd1d481bcffa9068147a36fd8634c65daf4693b236d).
- `items-blind.json` from `/tmp/impl923/blind/items.json` (5 items; sha256 2e7a227046a441cd4b939b32d645095461ddd09b1a1c42d806a371b0594c97f4).
- `items-holdout-a.json` from `/tmp/impl923/holdout/items.json` (items 290, 320, 324, 375, 387; sha256 d6c07592ae09bdcddb48241065f2a10d484d3ea1ec10fa8da8ecc72bc79ddf27).
- `items-holdout-b.json` from `/tmp/impl923/holdout/items-b.json` (items 438, 551, 571, 573, 607, 610, 926; sha256 1158f89392f84ca6812b5f11409215bb971f7255a6196762aa7892c24d588b88).
- `scores-blind.json`, `scores-holdout.json`, `scores-holdout-b.json` from `/tmp/impl923/blind/`.
- `compare.py` (from `/tmp/impl923/blind/compare.py`, the blind re-score comparison) and `compare-all12.py` (from `/tmp/impl923/blind/compare-all12.py`, the holdout totals). In the copies, change only the places that read `/tmp/impl923/blind/<file>.json` (one in `compare.py`, a loop over two names in `compare-all12.py`) so each reads the file of the same name from its own folder (`Path(__file__).resolve().parent`); add the `from pathlib import Path` import that needs; update the docstring so it no longer names a `/tmp` path and says to run the script from the repository root with `uv run python .dev/issues/923/rescore/<script>`. The scripts import `band` and `FACTORS` from `scripts/complexity_facts.py` and read the labelled set table of `docs/reference/complexity-framework.md`; do not change that logic.
- `proxy-lines-a.txt`: the 20 `gpt-6.1-sol` lines of the first holdout batch, from `/tmp/impl923/holdout/proxy-lines.txt`.
- `proxy-lines-b.txt`: the 25 `gpt-6.1-sol` lines of the second batch, taken with `grep 'gpt-6.1-sol'` from `/tmp/impl923/holdout/window-b.txt` (the window of proxy log lines 19080 to 19172).
- `hashes.txt`: sha256 of every file above, in `sha256sum` format, written with `sha256sum` run in the folder.
Before staging, run `git diff --quiet -- .dev/issues/923/blind-rescore.md .dev/issues/923/holdout-rescore.md .dev/issues/923/breadth-fix.md` and require exit code 0: the three records are staged new files, so a nonzero exit means this task changed one of them (N1). Then run `git add .dev/issues/923`. Leave `.dev/issues/923/blind-rescore.md`, `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/breadth-fix.md` unchanged.

Acceptance criteria:
- `.dev/issues/923/rescore/` holds the 12 files named above (4 inputs, 3 score files, 2 scripts, 2 proxy-line files and `hashes.txt`), and `cd .dev/issues/923/rescore && sha256sum -c hashes.txt` prints OK for every other file; the sha256 of `framework.md`, `items-blind.json`, `items-holdout-a.json` and `items-holdout-b.json` equal the four values above.
- `proxy-lines-a.txt` has 20 lines and `proxy-lines-b.txt` has 25 lines, all containing `gpt-6.1-sol`, with no line naming another model.
- From the repository root, `uv run python .dev/issues/923/rescore/compare.py` prints the six summary lines of its end (`blind=script 4 / 5`, `blind=reference 2 / 5`, `script=reference 3 / 5`, `blind within1 of reference 5 / 5`, `blind within1 of script 5 / 5` and `factors exact 27 / 35  within1 34 / 35`).
- From the repository root, `uv run python .dev/issues/923/rescore/compare-all12.py` prints, in its `all 12` block, `new=script strict 11`, `new=label strict 7`, `script=label 6` and `factors equal 58 / 84  within1 80 / 84`.
- `git diff --name-only HEAD` lists no path under `scripts/`, `tests/`, `src/` or `.claude/`, and the `git diff --quiet` check of the three local records, run before `git add`, exited 0 (N1).

## Task 2: Write the evidence page docs/reference/complexity-rescore-evidence.md

Depends on: Task 1

Create `docs/reference/complexity-rescore-evidence.md`, in the style of the two existing pages `docs/reference/complexity-framework.md` and `docs/reference/complexity-evaluator-evaluation.md` (a title, an opening paragraph with a status line, plain headings, tables). It carries, in repository-facing form, the content of `.dev/issues/923/blind-rescore.md` and `.dev/issues/923/holdout-rescore.md` (read both in full; their wording is the source; do not add a claim they do not make and do not change a figure). Sections, in this order:
- What was run: the three runs (5 fit items by a scorer of the same model family as the first scorer; 12 holdout items in two batches by a scorer of another model family, `gpt-6.1-sol`), the fixed rule that chose the holdout items (batch 1 the 5 lowest-numbered, batch 2 the other 7), what the scorers saw (the framework text cut off before "Bands", the item fields, no cutoffs, labels, reference bands or earlier scores), that bands were computed afterwards with `band()` from `scripts/complexity_facts.py`, that blindness is an instruction and not enforced, and the hashes of the inputs. Say that the raw inputs, scores, comparison scripts and proxy lines are in `.dev/issues/923/rescore/` and give the two commands that reproduce the figures the scripts print (`uv run python .dev/issues/923/rescore/compare.py` and `uv run python .dev/issues/923/rescore/compare-all12.py`, from the repository root); say that the Trivial-as-Simple blind figures and the 17-item per-factor counts are not printed by those scripts and are taken from the two records. Refer to that folder as code-formatted paths, not as links.
- Blind re-score of 5 fit items (545, 463, 703, 826, 323): items and why those, the scores table (blind against first scorer), the bands table, agreement (blind equals script band on 4 of 5 strictly and 5 of 5 counting a computed Trivial as Simple; equals the label on 2 of 5 strictly and 3 of 5 counting Trivial as Simple; all 5 within one band; factor values equal on 27 of 35 and within 1 on 34 of 35), and what it means (the points of `blind-rescore.md`, "What it means for the bands"). Add one sentence that the later holdout run showed that "Breadth is the least stable factor" is too strong: Unknowns also differs.
- Holdout re-score by another model family: which model served it (the proxy log reading of `holdout-rescore.md`, with both blocks of proxy lines printed in full, 20 lines and 25 lines, and the limits of that evidence), batch 1 (290, 320, 324, 375, 387) scores and bands, batch 2 (438, 551, 571, 573, 607, 610, 926) scores and bands, with the Breadth notes of each batch.
- Totals for all 12 holdout items: the agreement table (new band against script band 11 of 12; against the label 7 of 12; script band against label 6 of 12; factor values equal 58 of 84, within 1 80 of 84), the by-reference-band table, the sorted new sums, the per-factor difference table, and the 17-item figures (Unknowns differed on 8, Breadth on 7, Authority on 6, Options on 5, Consequence on 3, Coupling on 3, Size on 2).
- What it means: the six points of the "What it means" section of `holdout-rescore.md`, with the same figures.
- The Breadth wording: two sentences that the reading difference (areas named in the text against areas the work edits) is why the framework now carries the Breadth wording of `.dev/issues/923/breadth-fix.md`, which has not been applied to the Labelled set table (see the framework document).
- What was not checked: the lists of both records, merged without losing an item.
Link the framework and the evaluation document with relative links (`./complexity-framework.md`, `./complexity-evaluator-evaluation.md`). Do not edit the framework or the evaluation document in this task. Then run `git add docs/reference/complexity-rescore-evidence.md`.

Acceptance criteria:
- `docs/reference/complexity-rescore-evidence.md` exists with the seven sections above in that order, and contains both proxy-line blocks (20 and 25 lines, identical to `proxy-lines-a.txt` and `proxy-lines-b.txt`).
- Spot-check figures equal the records: 5 of 5 within one band (blind run); 11 of 12 equal to the script band; 7 of 12 equal to the label; 6 of 12 for the script band against the label; 58 of 84 equal and 80 of 84 within one; per reference band Simple 0 of 3, Medium 5 of 5, Complex 2 of 4; all 12 new sums sorted 9, 10, 10, 10, 11, 11, 12, 13, 13, 13, 15, 18.
- The page contains no em dash, no en-dash range and no claim about the scorer model beyond "served by `gpt-6.1-sol` per the proxy log, no fallback line, no run id in the log".
- The page names the folder `.dev/issues/923/rescore/` and both commands, and says which figures those scripts print and which come from the records; the figures the scripts print equal the figures the page quotes for them (the lines named in Task 1's criteria).

## Phase 2: Framework document

## Task 3: Adopt the Breadth wording and note that the Labelled set was scored under the earlier wording

Depends on: Task 2

Edit `docs/reference/complexity-framework.md` in two places only.
- In section "### 2. Breadth", replace the single line that starts `Meaning: how many areas the work touches or must look at` with the block under the heading "Proposed text (exact replacement of that one line)" in `.dev/issues/923/breadth-fix.md` (the quoted block without the leading `> `, as one line, keeping `tests/` and `.dev/` in code formatting). The anchor table, the "Why" table and every other line of the section stay.
- In section "## Labelled set", insert one short paragraph (plain words) after the opening paragraph and before the table: the Breadth column of the table below was scored under the earlier wording of Breadth ("touches or must look at", with the first scorer counting the areas the text names), before the wording of section 2 was adopted; it has not been re-scored; a re-score of the 36 Breadth values by a scorer who sees the new wording, with the sums, computed bands, agreement figures and the cutoff fit that follow from them, waits for outcome-based labels (see "Bands"); the table and every figure derived from it are unchanged. Link `./complexity-rescore-evidence.md` once.
Then run `git add docs/reference/complexity-framework.md`.

Acceptance criteria:
- `git diff HEAD -- docs/reference/complexity-framework.md` shows, for this task, exactly one changed line in section 2 (the Meaning line, equal character for character to the "Proposed text" block of `.dev/issues/923/breadth-fix.md` without the leading `> `) and one added paragraph in "Labelled set"; no table row, anchor or score changes.
- The new Meaning line still contains `tests/` and `.dev/` in code formatting, and the five illustrative-case Breadth values (1, 2, 1, 2, 1) still follow it.
- `uv run pytest tests/complexity_facts -q` passes (the test that parses the Labelled set table is unaffected).

## Task 4: State in Bands that Simple is rarely reached and that the cutoffs wait for outcome-based labels

Depends on: Task 3

In `docs/reference/complexity-framework.md`, add one paragraph at the end of section "## Bands", after the paragraph that starts "The Trivial floor is the same condition" and before "## Labelled set". Plain words. It states, with these exact figures: in the Labelled set table 4 of 36 items compute as Simple (545, 404, 610 and 60), none as Trivial, 26 as Medium and 6 as Complex; 9 items are labelled Simple and 7 of them compute Medium (the "Reference band against computed band" counts of the Agreement section); in the re-score of the 12 holdout items by a scorer of another model family no item came out Simple (its lowest sum was 9) and all 3 holdout items labelled Simple (324, 387 and 573) came out Medium, as they did for the first scorer; the two scorers (different model families) gave the same band on 11 of the 12 holdout items, so the gap is between the labels and the text-based bands and not scoring noise; some Simple labels are defaults (the evidence "none reached") and some Complex labels reflect how big the work turned out to be, which the text did not show when the issue was filed. It then states that the cutoffs are not changed: they are refitted, on the fit items and checked on the holdout items as before, only when outcome-based labels exist (labels built from recorded outcome evidence by a rule agreed before scoring, not one agent's reading); until then a computed Medium is the usual result and says little. It links `./complexity-rescore-evidence.md`. Then run `git add docs/reference/complexity-framework.md`.

Acceptance criteria:
- The new paragraph sits between the Trivial-floor paragraph and the "## Labelled set" heading, and every figure in it equals the figure in the Agreement section of the same document or in `.dev/issues/923/holdout-rescore.md`.
- `git diff HEAD -- docs/reference/complexity-framework.md` shows no change to the Bands table, the override line or the five steps of "How the cutoffs were set".
- The paragraph contains no em dash and says in plain words that the cutoffs are not changed.

## Task 5: Update the Agreement bullet and add the Lite sentence to the tier rule

Depends on: Task 4

In `docs/reference/complexity-framework.md`:
- In section "## Agreement", under "What this says, plainly", replace the last bullet (the one that starts "**Clay or a reviewer must re-score 5 items**") with one bullet saying the re-score was done, with these figures: 5 fit items re-scored blind by the same model family, all 5 within one band of the table; all 12 holdout items re-scored by a scorer of another model family, all 12 within one band of both the script band and the label, equal to the script band on 11 of 12, equal to the label on 7 of 12 (the table's own holdout agreement is 6 of 12), factor values equal on 58 of 84; Unknowns and Breadth are the factors that differ most between scorers; the labels are still one agent's. Link `./complexity-rescore-evidence.md`. Leave every other bullet unchanged.
- In section "## Tier rule for issue 921 (ready to post, NOT posted)", in the paragraph that starts "Checked on the five illustrative cases above", add one sentence at its end: for the same reason as in "Bands" (Simple is rarely reached from the text until the cutoffs are refitted), Lite, the tier that follows the Simple band, is rarely reached too. Link to the Bands section with `#bands`. Do not change the tier table.
Then run `git add docs/reference/complexity-framework.md`.

Acceptance criteria:
- The Agreement section has no sentence asking Clay or a reviewer to re-score 5 items, and the new bullet's figures equal those of `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/blind-rescore.md`.
- `git diff HEAD -- docs/reference/complexity-framework.md` across Tasks 3 to 5 shows only the five edits of those tasks (the Bands and Labelled set insertions may show as one hunk), with no change to any table, and the "NOT posted" marker of the tier rule heading is intact.
- No text of issue 921 is posted anywhere: `gh` is not called in this task.

## Phase 3: Evaluation document and index

## Task 6: Bring gates 3 and 5, the arm 0 line and the Clay list in line with the re-scores

Depends on: Task 2

In `docs/reference/complexity-evaluator-evaluation.md` (part two):
- Gate 3, "The labels are one agent's": replace the two sentences that start "Before a margin means anything, Clay or a reviewer re-scores 5 items, blind." and end "and at least two should be holdout items." with two sentences saying the blind re-scores were done (5 fit items by the same model family; all 12 holdout items by another model family; link `./complexity-rescore-evidence.md`) and what they found (every band within one band of the table; none of the 3 holdout items labelled Simple came out Simple). Keep the sentence about a failed check ("If those do not fall within one band of the table, the labelled set is fixed first.") as it is.
- Gate 5: the sentence "Independent labels exist only for the re-scored items (5 items, so about 35 factor labels)" becomes the 17 re-scored items (5 fit and 12 holdout, so about 119 factor labels), followed by the limits in plain words (one scorer per item and run; the 5 fit items were re-scored by the same model family; blindness is an instruction), so the gate is still thin.
- The table "What Clay must provide before a live run": the row "Which 5 items to re-score, and the re-scoring itself by Clay or a reviewer, blind" becomes a row saying the 17 items were re-scored (see the evidence page) and that Clay decides whether those labels count as independent for the precision gate.
- The arm 0 row of the arms table, "What judges the text" cell: add one sentence at the end of the cell saying that under the Breadth wording of the framework the areas named in the text are only a lead, so the baseline's Breadth rule uses them as a proxy and its result says so.
- Search the whole document for "re-score", "Re-score" and "re-scored", leaving out the "Follow-up issues" section and the keep rules (the arm 2 keep rule and the other lines under "Rules by arm"), and change only a statement that is now untrue because the re-scores were done.
Then run `git add docs/reference/complexity-evaluator-evaluation.md`.

Acceptance criteria:
- The phrase "5 items, so about 35 factor labels" no longer appears and "about 119 factor labels" appears once, in gate 5; the sentence "The framework document asks for 5 and does not name them" no longer appears.
- The row about which 5 items to re-score is replaced, and no sentence outside the Follow-up issues section says the re-score is still to be done.
- `git diff HEAD -- docs/reference/complexity-evaluator-evaluation.md` for this task shows changes only in gate 3, gate 5, the Clay table row, the arm 0 row and any untrue re-score sentence found by the search; gates 1, 2, 4 and 6 to 9 and the arm descriptions other than the one added sentence are unchanged.

## Task 7: Name the filed follow-up issues and point the open decision at issue 996

Depends on: Task 6

In `docs/reference/complexity-evaluator-evaluation.md`:
- Part two introduction: the sentence "Everything below is a design. Nothing in it has been run, built or filed." keeps its meaning that nothing in part two has been run or built and that no live Jev call and no paid run happened, and no longer says "filed": add that the follow-up issues 991, 993, 994, 995 and 996 were filed on 2026-12-01.
- Section "### Follow-up issues, proposed as text only (none is filed)": rename the heading to "### Follow-up issues (filed)". Replace the sentence "Each is one issue per arm worth testing. Titles and the first lines are drafts for the owner to accept, change or drop." with one saying the issues were filed on 2026-12-01 and the numbers follow. Add the filed issue to each entry: entry 1 is issue 991, entry 2 is issue 993, entry 3 is issue 994, entry 4 is issue 995. In entry 1 replace "Needs: the framework's labelled set and the re-score of 5 items." so it no longer says the re-score is still needed. In entry 4 replace the last sentence ("One issue is proposed for both because they share the same inputs, and it is not worth filing before an earlier arm is kept.") with "Filed as one issue (995) because they share the same inputs; it does not start before an earlier arm is kept." After the list add one short paragraph: issue 996 moves the facts script into the package as the `superclaude complexity` command (candidate C of part one); it must not start before the owner confirms decision D2-c. Issue numbers are plain text.
- At the end of "### The decision that remains open (D2-c)", after "Until the owner answers, nothing here is wired into any caller.", add one sentence that issue 996 carries candidate C when the owner says yes.
- In both "### What this part did not check" lists (part one and part two) and in the "Status" paragraph near the top of the document, change only a line that is now untrue (for example a statement that nothing was filed); leave every other line.
Then run `git add docs/reference/complexity-evaluator-evaluation.md`.

Acceptance criteria:
- A search of the whole evaluation document for "filed", "none is filed", "proposed as text only", "not filed" and "nothing in it" finds no statement that is untrue after the edits, and the document names issues 991, 993, 994, 995 and 996 with the arm or purpose each carries (arm 0, arm 1, arm 2, arms 3a and 3b, the package move).
- Part one still says that the owner decision D2-c is open and that nothing is wired into any caller.
- `gh` is not called in this task; the numbers come from this task's text only.

## Task 8: Add the README row and pass the repository gates

Depends on: Task 5, Task 7

In `docs/reference/README.md`, add one row for `complexity-rescore-evidence.md` next to the two existing complexity rows, in the same style (read them first; keep the table's column format); then run `git add docs/reference/README.md` and `git add .dev/tasks`. Then run the gates from the repository root: `make sync-dev` first (it writes only the gitignored `.claude/` mirrors, which are never staged), then `make verify-sync`, `make lint` and the tests. Fix only what this change caused.

Acceptance criteria:
- `docs/reference/README.md` lists `complexity-rescore-evidence.md` with a one-line description of the page, in the same format as the neighbouring rows.
- `uv run pytest tests/complexity_facts tests/docs -q` passes; `make sync-dev` exits 0 and then `make verify-sync` exits 0; `make lint` passes.
- The full `uv run pytest -q` shows no failure beyond the three known environment failures (two in `tests/cli/eval/test_claude_process_adapter.py` because ruff is not importable in the virtual environment, one in `tests/skills/test_issue_orca_worktree.py`); any failure is named with its test id, and none is in a path this change touches.
- `git diff --name-only HEAD` lists only: `docs/reference/complexity-rescore-evidence.md`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`, files under `.dev/issues/923/` and files under `.dev/tasks/`; nothing under `scripts/`, `tests/`, `src/` or `.claude/`. The untracked folders named in the Constraints are not listed and are not part of the criterion.
