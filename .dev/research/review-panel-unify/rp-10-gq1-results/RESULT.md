# G-Q1 result (issue 1007, written 2026-12-02)

Context for a reader with no history. G-Q1 is the quality check that decides whether reflect's default Tier 2 engine may flip from `legacy` to `panel`. Its rule is `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`, committed before this file existed and not changed since. The rule needs 42 live reflect runs and a blind judge. This file reports what could and could not be done.

## What happened

- **No run started: 0 of 42.** Section 4 of the rule defines a run as one fresh headless Claude Code process. The session that executed this plan was launched at a level that blocks starting any other Claude session (its launch guard refused the first attempt to start one). The guard was not worked around. The owner's approval of live runs covers cost, not that mechanism. Evidence, the guard's own refusal text for the one attempt (a command that would have started `claude`): "Launch-level guard: this session was started by /sc:issue --claim at level full --submit. Blocked: starting or messaging another agent or session (claude, ccsession, orca, SendMessage, /sc:issue, a remote subagent, a workflow, a remote trigger)". No run was attempted after that, so the section 6 row "the first scheduled run of an arm is INVALID twice in a row" does not apply and is not claimed. The INVALID verdict rests on two other rows of section 6 that do hold: the ledger re-grade could not run on the pinned models (next bullet), and fewer than 13 valid S1 runs remain in each arm (0 valid runs in each).
- **The pinned models were not served as pinned.** Section 4 pins the models to the tier file (`src/superclaude/cli/review/data/review-tiers.default.json`, anthropic-only: `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`). In this session the Agent tool takes only the aliases `opus`, `sonnet` and `haiku`, and they resolved to gateway ids: the Opus grader reported `claude-gw-tier1a[1m]` and the Sonnet grader reported `claude-gw-tier1b[1m]`. Sections 3 and 4 make a model the tier file does not pin INVALID, so the ledger re-grade below is kept for information and is not counted. The self-report of a model id is not proof of the served model; the rule counts a run on an unknown identity as INVALID in the same way.
- **The in-session pilot was not run.** I had planned one panel-arm run on the S1 spec in this session. I did not do it: the aliases would again resolve to gateway ids, so the run could not be counted, and one run cannot produce the 13 valid S1 runs per arm that section 6 requires. The panel engine text is therefore exercised by tests (flag, manifest recipe, panel lint, `@wonsol` resolution) but has not been run end to end by a live reflect run.

## Ledger re-grade (information only, not counted)

File: `.dev/research/review-panel-unify/rp-10-gq1-results/ledger-regrade.json` (`valid: false`). Source ledger `p17/score/ledger-blind.json`, 44 defects, old labels 20 blocking, 19 medium, 5 minor.

| Grader | Blocking | Non-blocking |
|---|---|---|
| A (asked for opus, reported `claude-gw-tier1a[1m]`) | 16 | 28 |
| B (asked for sonnet, reported `claude-gw-tier1b[1m]`) | 10 | 34 |

Final under the rule (blocking only when both agree): 8 blocking, 26 non-blocking, 10 disputed. Disputed for the owner: D03, D05, D08, D12, D27, D28, D32, D33, D38, D40. Both graders found far fewer blocking defects than the old labels (20), which agrees with the intent of the consequence rule.

## Per-run list

None. No run was started, so there is no run, no score, no key (`key.json` is an empty object) and no measured cost. Cost per run: Not known yet.

## Outcome and what it means

- The default stays `legacy`. Task 7 changes no skill file and writes `NO-FLIP.md`. RP-10 closes with the opt-in `panel` engine only, as the rule says for INVALID.
- This is not evidence that `panel` is worse or better than `legacy`. It is the absence of a valid test.
- To get a valid result: run section 4 of the rule from a session that may start headless Claude processes and whose `opus`, `sonnet` and `haiku` aliases resolve to the three pinned ids (check with the run's own observed model line), then redo the ledger re-grade on those ids. The rule needs no change for that.

G-Q1: INVALID
