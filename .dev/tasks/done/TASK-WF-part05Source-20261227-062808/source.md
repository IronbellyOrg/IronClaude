# Build part 05 of the experiment of issue 1670: the in-run review and the one repair, on both sides

## In plain words

Background: issue 1670 is an experiment that compares two versions of the third attempt of a past `/sc:implement` task. Part 04 (pull request 1960, a draft) built the runner and the two sides. This part adds the review after the executor's rebuild and the one small repair, the same on both sides. It is built and tested with a stand-in for the models. No model is called and nothing is paid.
What each answer does: Approve: the plan is carried out with `/sc:implement`. Not approved: nothing is built.
Risks: the folder has 37 code lines left under the owner's limit of 2,000 and this part needs about 115, so no code is added before the owner chooses a new limit or cuts (section "Line budget").

## Source of the requirement

The part file `.dev/issues/1670/sub-issues/05-in-run-review-and-repair.md` (read it in full; its "What it delivers", "Acceptance checks" and "Tests that must fail first" are the requirement). Specification: `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` section 5.3, requirement FR-18 and the token rule of section 8. Design: `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` section 6. Today's rule for the repair: `src/superclaude/skills/sc-implement-protocol/refs/retry.md`, "Repair round", item 3 (at most 5 fault families and at most 2 files named by findings).

## What to build (all under `.dev/eval-workspaces/exp-subtract-first/`)

- The steps `review` and `repair` in `sides.py`, added to the step lists of side A and side B after `execute`.
- `prompts/review.md` and `prompts/fixer.md`.
- Tests in `tests/test_repair.py`, each written first and seen to fail.
- The result line records whether a repair ran and what the fixer was given; every valid B line records how many removed parts came back in the final files. `score.py` already accepts extra fields and already reads `repair` and `came_back`.
- Seats (PLAN.md): in-run reviewer `gpt-6.1-terra`; fixer in the executor's seat, `claude-sonnet-5-6`.

## Rules that bind the plan

1. Constraint, word for word: "no real or scored run of the executor seat starts before the owner has ruled on the security comment 5064062947". The fixer has the same tools as the executor, so the same holds for the fixer seat. This part starts no model at all.
2. Line limit: the code files of the folder (the `.py` files directly in the folder, tests not counted, counted with `wc -l`) stay at or under 2,000 (owner, chat, 2026-12-26 22:03 UTC: "A1- 2000"; owner, chat, 2026-12-26 00:50 UTC: "code files only"). The count today is 1,963. No task that adds code starts before the owner's answer is recorded in the plan package.
3. Experiment only: nothing outside `.dev/eval-workspaces/exp-subtract-first/` and `.dev/tasks/` changes; no installed command, skill, agent or hook changes; tests only in throwaway repositories; no GLM 5.4; no large model in two seats.
4. Regression gate before the one change record: the experiment tests (`uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`), `make lint`, `make verify-sync`, and the full `make test` once.
5. The plan reports both counts at its end: code files and whole folder.

## Line budget (to be put to the owner; measured on 2026-12-27 at commit 2372f7e0f1)

`wc -l`: `cases.py` 215, `conftest.py` 6, `counter.py` 96, `run.py` 457, `score.py` 391, `sides.py` 699, `size.py` 99: 1,963. Lines that are not blank and not a comment: 1,689.

Estimated need of the remaining parts (worker's estimates from functions of similar size: `advise` 22, `remove_first` 21, `execute` 26, `checked` 54, `run_cases` 93, `trial` 27):

| Part | What | Estimated code lines |
|---|---|---|
| 05 | steps `review` and `repair`, the repair limit, the strict reading of the review, saving the files again, the came-back count, the new fields | 115 (the first estimate of 80, plus about 35 for the repairs of the plan review) |
| 06 | `hidden_checks`, `judge`, `accepted`, the validity check, the goal-quote test, the command `check-env`, the stop test wired into the runner | 200 |
| 07 | the commands `freeze` and `verify`, the refusal of a scored call, the cost estimate | 80 |
| Sum | | 395 |

Room today: 37. Missing: about 358.

| Way | Lines freed | What is lost |
|---|---|---|
| A. Raise the limit to 2,450 | 487 of room, 92 spare | Nothing of the experiment; the folder is 23 percent larger than the owner's number. |
| B. Count only lines that are not blank and not a comment | 311 of room against about 340 needed in the same counting: about 29 short | The counting rule changes, and it still does not fit. |
| C. Remove the command `trial` | about 30 (its function is 27 lines) | No repeat of the model trial before the pilot. |
| D. Remove `chances` of `run.py` and `simulate` and `trial` of `score.py` | about 55 (the three functions are 50 lines) | The two chance figures recorded in PLAN.md can no longer be recomputed. |
| E. Remove the command `counts` and `counter.same_place` | about 85 (the two functions are 85 lines) | The historical same-place figures can no longer be recomputed. |
| F. Shrink the outside-read check to the file tools only | about 70 (estimate) | A read outside the folders through a shell command is no longer reported. It weakens a safety check, so it is the owner's alone. |
| G. Shrink the citation check to "the cited file exists" | about 25 (estimate) | An advice answer with a made-up line number passes. |
| H. Build part 06 without the validity check as code | about 40 (estimate; the code does not exist yet) | The check is run by hand and recorded. |

C to H together free about 305, which is still less than the 358 missing. Worker's recommendation: A with 2,450. It is the only way that fits and loses nothing.

## Later parts (to be carried, not built here)

- Part 06 plan: an acceptance check with its own failing-first test: "the runner asks the stop test after each judged pair and starts no further side when PASS is out of reach" (review comment 5064163628 on pull request 1960). The same stop goes to the check list of part 08.
- Part 07 plan: "one Makefile target for the experiment's tests before the freeze", placed before the freeze step; no scored run before the owner's ruling on the security comment 5064062947.

## Faults of the first plan that this plan must not repeat (review `.dev/reflect/pre-part05Source-20261227030700/REPORT.md`)

Blocking: (P1) the settings loader keeps limits only for the seats in `LIMITED`, so reviewer and fixer must be added there, to the settings of the tests and to `PLAN.md`. (P2) `counter.place` reads the file only from `at=<file>` and rejects absolute paths; every line holding `sev=blocking` counts, and one that cannot be read puts the review outside the limit. (P3) the second save must clear `final/` and `deleted.json` first; only files of the start tree can be listed as deleted. (P4) added lines and characters are taken again after a repair, reusing the untouched copy `base`. (P5) the old assertions that must change go far beyond lists of calls; take the list from a test run. (P6) every valid side B line carries the came-back count, early exits included; `repair` stays true when a limit follows the fixer call; a broken line carries neither. (P7) a removed part came back only when the final file holds more copies of its consecutive lines than the starting file; guard missing files, links and binary files. (P8) a saving for unwritten code stays a labelled estimate. (P9) counting only non-blank lines does not close the gap.

Medium: (P10) the tests of the limit must call the limit function itself so that they can fail first. (P11) the removed lines must be kept in memory before the failed folder is deleted. (P12) the reviewer is told which files changed and the constraints; its folder also holds the two earlier reviews. (P13) a rule for a pass with blocking lines and for two verdict lines. (P14) no check that cannot fail. (P15) a reviewer or fixer limit ends the side "not accepted", and this is intended. (P16) the reason of a refused review goes to its own saved file, never to the line's `reason`.

## Revision 1

- Replaces package: TASK-WF-part05Source-20261227-042014 (archived under .dev/tasks/archive/TASK-WF-part05Source-20261227-042014/)
- Review report: .dev/reflect/pre-part05Source-20261227042215/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part05Source-20261227-043803 (archived under .dev/tasks/archive/TASK-WF-part05Source-20261227-043803/)
- Review report: .dev/tasks/archive/TASK-WF-part05Source-20261227-043803/artifacts/rereview.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 2026-12-27: the line limit

This section replaces rule 2, the section "Line budget" and every other statement above that names 2,000 lines as the limit.

- Limit: 2,450 code lines (owner, chat, 2026-12-27: "have that agent invoke /sc:decide to make the decisions"; Decide result `.dev/decide/20261227T062024Z-1670-owner-queue/result.json`, q05). Today 1,969.
- The second count after a repair uses a fresh copy of the starting files, not the first copy `base` (this replaces the sentence of P4 above).
- Kept from the same Decide result: the removal helper stays `claude-fable-5-2` (q06); no real or scored run of the executor seat starts before the owner rules on comment 5064062947 (q07).
