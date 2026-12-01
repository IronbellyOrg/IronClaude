---
topic: "Refactor the claim estimate to use evidence from our own repositories @.dev/issues/721/issue-summary.md"
domain: architecture
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-11-28T21:19:00+00:00
---

# Seed Brief: claim-estimate-evidence

Dialogue mode: non-interactive (`--interactive` not set). The Socratic batches (clarify, validate, adversarial probe) were answered from the issue text, the claim analysis (`.dev/issues/721/analysis/analyze-claim.md`) and the owner instruction in `.dev/issues/721/issue-summary.md`; nothing here was asked of a person.

## Problem Statement

`/sc:issue --claim` rates an issue's complexity and effort with a model's guess. A one-folder change was rated complex and over 16 hours, so the launched agent only planned. Four causes are in today's code: the hours figure has no per-piece breakdown (`templates/issue-summary.md:9`), the estimating worker reads the scout's first complexity guess (`refs/claim.md:56`, worker line 21), "more than one subsystem" is undefined (`refs/claim.md:72`), and the 16-hour line picks the default launch level (`refs/claim.md:82`). Clay (owner, 28 Nov 2026) asked that the estimate be rebuilt on evidence from our own repositories before anything is built.

## Known Context

- Base branch is `integration`, not `master` (accuracy check, row 9).
- The rubric: simple up to 4 h in one area; medium 4 to 16 h; complex over 16 h, or more than one subsystem, or a security or data-migration change (`refs/claim.md:66-74`).
- The launch rule (`refs/claim.md:82`): bug gets `full`; feature that is simple or medium and 16 h or less gets `full`; complex feature or over 16 h gets `worktree`; unreadable gets `worktree`; explicit `--pipeline` always wins. Pinned by `tests/skills/test_issue_protocol.py:878-924`.
- The rule text is repeated in `commands/issue.md:43`, `core/HOW-WE-WORK.md:301` plus its plugin mirror, `docs/user-guide/commands.md:327` and two design docs.
- `refs/create.md:36` maps create depth straight to Complexity (a second definition of complexity).
- Nothing in the repository records active working time today. Possible sources, none confirmed: session transcripts, Orca `worker_done` times, claim comments, `.dev/issues/` records, pull request and issue timestamps, the project board.
- Owner decisions already made: the Pipeline default is computed in one named place in `claim.md` that #773 calls; the 16-hour line is edited last, after #772 says what Full means; merge order for `claim.md` is #774, then #721, then #773 and #891; #918 needs the `Stage:` and `Level:` lines of `templates/next-steps.md` kept; #923 (complexity engine) must share one definition of complexity, "subsystem" and time; #899 must keep the per-piece breakdown field; #572 treats the workers as live and edited by #721; #930 must not parse the hours line.
- Complexity (simple, medium, complex) labels of past issues exist as GitHub issue fields; claim comments carry effort hours; merged pull requests and closed issues carry timestamps.

## Constraints

- Evidence first: the first deliverable is the dataset, per-complexity distributions with sample sizes and a proposal for Clay; build nothing until he agrees (plan approval stops are mandatory).
- Effort is active working time, not wall-clock time; idle waiting is excluded.
- The hours line `Effort estimate: <hours> hours` must stay script-readable (Wave 5 step 3 contract; `.dev/issues/` tests).
- No hardcoded `src/superclaude/` paths in installed primitives; edit `src/`, then `make sync-dev`; never stage `.claude/` or `.dev/issues/`.
- PR target is the fork only (`/sc:pr-submit --monitor 3`); never merge.
- Jev experiments need a data-sharing permission for any live run (public repository only, fresh grant per run, see #611); #602 owns the confidence-score vocabulary.

## Success Criteria

- A dataset built from the IronbellyOrg repositories: per completed issue, its complexity and size, start event, merge and close events, with a stated rule for the start and end of the clock.
- A distribution (median, spread, quantiles) of elapsed and, where reconstructible, active time for each complexity, with sample sizes and a named list of where evidence is thin.
- A written proposal for how the claim uses those distributions in place of the model's guess, including: the per-piece breakdown format, "subsystem" defined once and agreed with #923, whether the scout's first guess stays for tier routing only, and whether the 16-hour line moves (tested on both sides with the data).
- A back-test design that compares the proposal's estimate with measured time on a frozen sample, with the measures and the acceptance threshold named before any run.
- A conflict-free plan against #774, #772, #773, #899, #572, #918, #923 and #930.

## Open Questions

- Which source can rebuild active time reliably (transcripts versus Orca `worker_done` versus claim-to-merge wall clock with idle stripped), and how much history exists for each?
- How many closed, labelled issues exist per complexity, and is the sample large enough for a distribution of Complex work (likely thin)?
- Where does the clock start for an issue claimed by a person, an Orca worker or the watcher, and where does it end (PR opened, merged, issue closed)?
- Does the claim use a lookup (median and quantile of the matching complexity) or a calibrated model, and who owns complexity itself: #721, #923 or both through one shared definition?
- Is complexity decided before hours (rubric) or from hours (distribution), and which is the input to the launch rule when they disagree?
- Does the 16-hour line stay, move or become a probability threshold, and does that wait on #772?
- Does Jev (typed questions, calibrated probabilities) add anything over a plain reference-class table for this problem?
- Does the `create.md` depth-to-Complexity rule change?

## Enrichment Context

Sources: codebase (primary, `enrichment/codebase-context.md`), research deep (primary, `enrichment/research-deep.md`). Codegraph was unavailable; the codebase scan used Augment search and a read-only `gh` count.

- Data is thin: 191 closed issues in total (109 completed, 81 not planned, 1 duplicate), about 64 with an issue type, fewer with the Complexity field. A per-class distribution for Complex work will have a handful of samples.
- Time leads that exist in the repository: session transcript JSONL timestamps (two parsers already written under `.dev/tasks/done/`), `ccsession` birth and modify times, Orca `worker_done` heartbeats, watcher `approved_at`, `launched` and `claimed` events, PR monitor events, plan `progress.md`. None is confirmed as complete or reachable for old issues.
- Method: reference-class forecasting (outside view); report quantiles with n, and say "thin evidence" for a small class. Ten to fifteen comparable items is a floor for a rough range, not for a precise percentile.
- The scout's first guess should not reach the estimator (anchoring holds even when the number is called irrelevant); evidence is on humans, so for the workers it is an inference.
- Active time is a definition: freeze an idle threshold before measuring and report at two or three thresholds.
- Benchmarks such as METR's time horizon measure human task time, not agent time, so they cannot stand in for our measurement.
- Agent-assisted work decouples complexity labels from effort (exploratory study only), which is a reason to measure our own.
- Jev answers typed questions with probabilities, so it fits yes or no and choice questions about an issue, not hours; its calibration varies by model and must be audited on our data; no live Jev call is part of this work.
