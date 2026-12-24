---
ask_format: 1
---

# Task 8: confirm the threshold, the matrix and the frozen choices (issue 1438)

## In plain words

Background: the study that compares grader setups is built and tested but not run. Before anything is frozen and paid for, the owner confirms the numbers below. The grader is the model that marks each review claim as blocking or minor; the study asks whether bigger models are needed to match Opus, and whether a small panel of cheap models can match it.

What each answer does:

- Confirm all as proposed: the worker records the owner's words in `artifacts/threshold-confirmation.md`, changes the threshold line of `tests/review/grader_eval/analysis-plan.md` to the confirmed margin, and Task 9 (the preflight and the freeze, run by the coordinator) can start.
- Change a number: the worker edits `analysis-plan.md`, `arms.json` and the tests that derive from it, and asks again only if the change adds a new choice.
- No answer: nothing downstream runs. Tasks 9 to 13 and 16 to 17 stay unstarted.

Risks: a number changed after the first scored call means a rerun of the whole study (new study id), not a rescore. A margin that is too small can fail every arm; a margin that is too large can pass a weak setup.

DECISION NEEDED: Do you confirm the proposed margin, repeat counts, case count, reference rule and arm rules for the grader study, or what do you change?
Category: owner-only
Context: The study is built (36 claims, 6 batches, 74 arms) and its numbers are proposals until you confirm them. Only your own words may confirm them; a change after the first scored call forces a rerun.
Options:
- confirm-all: you accept every proposed number in the table below; the worker records your words and Task 9 can start.
- change: you name the numbers to change (for example the margin); the worker edits the plan and arms and the tests, then asks the coordinator to run Task 9.
Recommend: confirm-all (Agent triage): the numbers follow the issue's own order and the analysis plan; none is a guess about cost, and a later change would cost a rerun.
Risk: confirming locks the scorers, arms and cases at the freeze; a wrong margin cannot be fixed without a new study id.
Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/threshold-confirmation-request.md

## What is proposed (all from `tests/review/grader_eval/analysis-plan.md` and `arms.json`)

| Item | Proposed value |
|---|---|
| Threshold margin | 0.05, written as 5 over 100; an arm passes when its consistent items times 100 are at least Opus's times 100 minus 5 times the item count (integers only) |
| Cases | 36 claim items (28 authored: 14 blocking and 14 minor; 8 real claims from the stop-rule fixture) in 6 batches of 6 claims plus one blocking and one minor canary |
| Repeats | Opus 5 per batch (the gold standard); larger models 5; smaller models 10 per batch so a same-model two-seat panel has two separate calls per seat and repeat |
| Gold reference | an item has a usable Opus reference when at least 3 of its 5 Opus repeats are valid with a strict majority; below 80 percent usable items the study stops as "reference unavailable" |
| Models | gold: claude-opus-5-5; larger: claude-sonnet-5-5, gpt-6.1-sol, muse-wonder-full-1.0; smaller (9): glm-5.4, grok-4.7, qwen4-max, muse-wonder-1.0, muse-spark-1.3, gpt-6.1-terra, gpt-6-luna, muse-ember-1.1, claude-haiku-5-5 |
| Effort | "high" for every model (glm-5.4 refuses "medium"); each effort is verified by the preflight before the freeze |
| Arms | 74: 1 Opus, 3 larger solo, 70 smaller (9 solo, 9 same-model pairs, 32 pairs of two families, 20 triples of three families) |
| Panel composition | built offline from the per-model call pools; same-model pair uses calls 2r-1 and 2r for repeat r; majority is the only mode that can pass an arm; unanimous and average are reported |
| Undecided verdict | an exact tie of a panel is "undecided" and counts against consistency |
| Best passing setup | highest consistency, then fewest seats, then lower median tokens, then lower median seconds, then arm id |
| Order of questions | first whether a single larger model passes, then whether a panel of one to three smaller models passes and at what time and token cost against Opus |
| Fallback | a passing shippable smaller-model setup (GLM and Qwen included) takes the pass branch; otherwise 2 to 3 templates on different families among Sonnet, Sol and Wonder, each equal to a larger arm that passed; fewer than 2 such families blocks shipping and the owner is asked |

## Call counts per stage (6 batches)

| Stage | Command (run by the coordinator, Tasks 9 to 12) | Calls |
|---|---|---|
| Preflight | `uv run superclaude review grader-eval preflight` | 13, tiny and unscored |
| Gold | `uv run superclaude review grader-eval run --stage gold` | 30 (Opus, 6 batches x 5) |
| H1 | `uv run superclaude review grader-eval run --stage h1` | 90 (3 larger models x 6 x 5) |
| H2 | `uv run superclaude review grader-eval run --stage h2` | 540 (9 smaller models x 6 x 10) |
| Total scored | | 660 |

Each prompt is about 4.5 KB (roughly 1,200 tokens) plus the command-line tool's own overhead, and each reply is about eight short JSON lines, so expect a few thousand tokens in and a few hundred out per call. Each attempt runs through its own proxy with its own proxy log, so the served model of every call is recorded; a call served by another model is INVALID and is never counted.
