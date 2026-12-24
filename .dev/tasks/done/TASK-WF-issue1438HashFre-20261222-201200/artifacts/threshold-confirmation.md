---
ask_format: 1
---

# Task 8: the owner's confirmation (issue 1438)

## In plain words

Background: the owner was asked to confirm the numbers of the grader study before anything is frozen and paid for, and whether to use the 5.6 models.

What each answer did: the owner's answer confirms every proposed number. It also makes Opus 5.6 the gold model. Nothing else about the models changed.

Risks: the arms file cannot name Opus 5.6 until the tier file lists it (issue 1643, pull request 1654), so the preflight and the freeze wait for that.

## Record

- Channel: coordinator relay (COORD-IronClaude), chat answer of the owner.
- Date and time: 2026-12-23 00:08 UTC (relayed after that time).
- The owner's words, verbatim as relayed: "Or 1438 - confirmed, opus 5.6"
- Scope the owner was asked about, as the coordinator wrote it: margin 0.05, 36 cases, 74 arms, 660 scored calls plus 13 preflight calls, repeats 5 and 10, the 80 percent reference rule, and whether to use the 5.6 models.
- Question the answer closes: the ask `msg_748e1314cb64`, with its request file `./artifacts/threshold-confirmation-request.md`.

## What is confirmed (from `tests/review/grader_eval/analysis-plan.md` and `arms.json`)

| Item | Confirmed value |
|---|---|
| Threshold margin | 0.05, written as 5 over 100 (integer pass rule) |
| Repeat counts | 5 for Opus and the larger models, 10 for the smaller models |
| Cases | 36 claim items in 6 batches |
| Usable gold reference | 80 percent of the items, at least 3 of 5 Opus repeats valid with a strict majority |
| Arms | 74 arms; majority is the only mode that can pass; panel composition built offline with the seat-to-pool map |
| Frozen choices | effort "high" for every model; undecided verdict counts against consistency; best-passing order and fallback rule as written |

## What changed

- Numbers changed by the owner: none.
- Model change: Opus becomes `claude-opus-5-6` (gold model and the Opus arm). The owner named only Opus, so Sonnet stays `claude-sonnet-5-5` unless the owner says otherwise.
- Applied on 2026-12-23: the arms check accepts only models that the tier file lists (`src/superclaude/cli/review/grader_eval/arms.py`, `validate_arms`). Pull request 1654 (issue 1643, another person; merged as commit 28d5ec0c9) replaced both 5.5 models with 5.6 in the tier file (version 1.5.0), which this plan does not edit. `arms.json` was then regenerated from the tier file: gold and the Opus arm are `claude-opus-5-6`.
- Sonnet: Sonnet 5.5 is no longer listed in the tier file, so the larger model is `claude-sonnet-5-6`. The coordinator told the owner about this move (coordinator message of 2026-12-23); the owner's own words on it are not in this file.
