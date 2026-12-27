# Build part 05 of the experiment of issue 1670: the in-run review and the one repair, on both sides

## In plain words

Background: issue 1670 is an experiment that compares two versions of the third attempt of a past `/sc:implement` task. Part 04 (merged request pending, pull request 1960) built the runner and the two sides. This part adds the review after the executor's rebuild and the one small repair, the same on both sides. It is built and tested with a stand-in for the models. No model is called and nothing is paid.
What each answer does: Approve: the plan is carried out with `/sc:implement`. Not approved: nothing is built.
Risks: the folder has 41 code lines left under the owner's limit of 2,000 and this part needs about 80, so the plan cannot be carried out in full until the owner chooses cuts or a new limit (section "Line budget" below).

## Source of the requirement

The part file `.dev/issues/1670/sub-issues/05-in-run-review-and-repair.md` (read it in full; its "What it delivers", "Acceptance checks" and "Tests that must fail first" are the requirement). Specification: `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` section 5.3, requirement FR-18 and the token rule of section 8. Design: `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` section 6. Today's rule for the repair: `src/superclaude/skills/sc-implement-protocol/refs/retry.md`, "Repair round", item 3 (at most 5 fault families and at most 2 files named by findings).

## What to build (all under `.dev/eval-workspaces/exp-subtract-first/`)

- The steps `review` and `repair` in `sides.py`, added to the step lists of side A and side B after `execute`.
- `prompts/review.md` and `prompts/fixer.md`.
- Tests in `tests/test_repair.py`, each written first and seen to fail.
- The result line records whether a repair ran and what the fixer was given; every B line records how many removed parts came back in the final files. `score.py` `checked` accepts the new fields.
- Seats (PLAN.md, already recorded): in-run reviewer `gpt-6.1-terra`; fixer in the executor's seat, `claude-sonnet-5-6`.

## Rules that bind the plan

1. Constraint, word for word: "no real or scored run of the executor seat starts before the owner has ruled on the security comment 5064062947". The plan carries this sentence in its Constraints. This part starts no model at all.
2. No code line may take the code files of the folder (the `.py` files directly in the folder, tests not counted, counted with `wc -l`) past 2,000 (owner, chat, 2026-12-26 22:03 UTC: "A1- 2000"; owner, chat, 2026-12-26 00:50 UTC: "code files only"). The count today is 1,959. The plan's first task therefore produces the line budget table below as a file for the coordinator and the owner, and every later task that adds code is blocked until the owner's answer is recorded in the plan package by the coordinator's relay.
3. Experiment only: nothing outside `.dev/eval-workspaces/exp-subtract-first/` and `.dev/tasks/` changes; no installed command, skill, agent or hook changes; tests only in throwaway repositories; no GLM 5.4; no large model in two seats.
4. Regression gate before the one change record: the experiment tests (`uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`), `make lint`, `make verify-sync`, and the full `make test` once.
5. The plan reports both counts at its end: code files and whole folder.

## Line budget (to be put to the owner; figures measured on 2026-12-27 at commit 8e50145955)

Measured today, `wc -l`: `cases.py` 215, `conftest.py` 6, `counter.py` 96, `run.py` 453, `score.py` 391, `sides.py` 699, `size.py` 99: 1,959. Lines that are not blank and not a comment: 1,685.

Need of the remaining parts (estimates by the worker from the size of comparable functions already in the folder: `advise` 22, `remove_first` 21, `execute` 26, `checked` 54, `run_cases` 93, `trial` 27):

| Part | What | Estimated code lines |
|---|---|---|
| 05 | steps `review` and `repair`, the limit test (families, files), the count of removed parts that came back, the new result fields | 80 |
| 06 | `hidden_checks`, `judge`, `accepted`, the validity gate, the goal-quote test, the command `check-env`, and the stop test wired into the runner (review comment 5064163628) | 200 |
| 07 | the commands `freeze` and `verify`, the refusal of a scored call, the cost estimate | 80 |
| open review comments on pull request 1960 | owner-only work folder (comment 5064146121) | 4 |
| Sum | | 364 |

Room today: 41. Missing: about 323.

Cuts and other ways, each with what it loses (the plan lists them; the owner chooses):

| Way | Lines freed | What is lost |
|---|---|---|
| A. Raise the limit to 2,350 | 350 | Nothing of the experiment; the folder is 17 percent larger than the owner's number. |
| B. Count only lines that are not blank and not a comment (1,685 today) | 274 | Nothing of the experiment; the counting rule changes, so the number 2,000 no longer means what it meant on 2026-12-26. |
| C. Remove the command `trial` from `run.py` (it did its job on 2026-12-27: six ids confirmed) | 30 | No repeat of the model trial before the pilot; the pilot of part 07 shows the same per call. |
| D. Remove the command `chances` and `simulate`/`trial` of `score.py` (the two chance figures are already written in PLAN.md) | 65 | The chance figures can no longer be recomputed from the folder; part 07 only copies them. |
| E. Remove the command `counts` of `run.py` and `counter.same_place` (the historical same-place figures of part 02 are recorded) | 85 | The historical figures can no longer be recomputed; `sides.py` keeps using `counter.LINE` and `counter.fields`. |
| F. Shrink the outside-read check `outside` of `sides.py` to the file tools only (no reading of shell commands) | 70 | A model that reads outside its folders through a shell command is no longer reported as broken. This weakens a safety check, so it is the owner's alone. |
| G. Shrink the citation check to "the cited file exists" (no line-range test) | 25 | An advice answer with a made-up line number passes. |
| H. Build part 06 without the validity gate as code (the gate is run by hand and recorded) | 40 | The gate is no longer repeatable by command. |

Worker's recommendation: A or B (nothing is lost). C + D + E together free about 180 and lose only the ability to recompute figures that are already recorded; with them alone about 143 lines are still missing. F is not recommended.

## Later parts (to be carried, not built here)

- Part 06 plan: wire the stop test `score.reachable` into the runner with the judge (review comment 5064163628 on pull request 1960).
- Part 07 plan: "one Makefile target for the experiment's tests before the freeze", placed before the freeze step; and no scored run before the owner's ruling on the security comment 5064062947.
