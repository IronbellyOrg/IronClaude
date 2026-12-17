# RP-10 G-Q1: pilot addendum (issue 1007)

Written 2026-12-02 after the first runs; updated the same day after the owner's answers. The frozen rule `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` is not edited and stays as committed.

## Owner words (chat, 2026-12-02, relayed by the coordinator)

1. "Continue the runs but only do 10. We cannot compare old engine vs new engine if the models are not the same. Stop all opus runs and ensure it is 10 runs of sonnet+haiku on both versions only. Parity of models will tell us the differences between the engine versions. While those 10 are running, begin another parallel run of 10 more using --env gateway so the panel of 3 can run."
2. Answers to the question "10 in total or 10 per arm": "10 runs on sonnet+haiku each" (so 10 per arm) and "judge can stay opus yes".
3. For the gateway set: the owner wants the 3-model gateway panel tried, with the two hardcoded `--env anthropic-only` resolve calls of the reflect skill changed to `--env gateway` in the throwaway copy of the skill only, never in the repo (departure 5 below). The permanent change is a follow-up issue.

## What changes

- The 42-run design of the rule (section 4) is replaced by two pilot sets. The runner of the 42 runs was stopped after `r02` (legacy, with an opus reviewer, valid), `r01` (panel, no `REPORT.md`) and two interrupted runs. Nothing was deleted.
- **Set A (parity):** `SUPERCLAUDE_REVIEW_ENV=anthropic-only`, input 9 (the S1 spec) only. **20 runs: 10 legacy and 10 panel**, in 10 blocks of 2, order by `random.Random(20261202).shuffle(["L", "P"])` per block (the first 5 blocks are the ones of the earlier 10-run draft). Both arms run with `--reviewers 2`, so the reviewers are sonnet and haiku on both engines. A run is INVALID if a reviewer card does not name exactly the classes sonnet and haiku, if a panel run's resolved reviewers are not `claude-sonnet-5-5` and `claude-haiku-5-5`, or if the session served an id outside the three pinned Claude ids. An invalid run is re-run once in its slot.
- **Set B (gateway panel of 3):** `SUPERCLAUDE_REVIEW_ENV=gateway`, input 9, `--t2-engine panel`, `--reviewers 3`; the panel `@wonsol` resolves `muse-wonder-1.0`, `gpt-6.1-sol` and `muse-ember-1.0`. One gate run goes first. The 10 runs start only if the gate shows `t2_engine_effective: panel`, 3 reviewers complete and the three named models served. If reflect cannot launch the non-Claude reviewers (the gateway environment has an empty launch map), the gate shows which step fails; no other mechanism is used to work around it.
- Both sets: at most 2 runs at once per set, no tier-file override, the real `claude` binary with the three pinned variables, the same blind judging procedure of rule section 4 (the judge stays `claude-opus-5-5`; the coordinator starts the judges). The ledger re-grade of rule section 3 is unchanged and is reused (`ledger-regrade.json`, valid).

## Split of set A (owner, 2026-12-02)

Owner words: "If legacy engine was able to run no problems, then let that run to completion and collect the results while we debug the new engine and why it is failing." Set A is therefore started in two parts: the 10 legacy runs first (`run-A-legacy.sh`, status `status-A-legacy.tsv`), the 10 panel runs after the panel engine is debugged (`run-A-panel.sh`, status `status-A-panel.tsv`); a 2-run panel trial for debugging (`run-A-panel-trial.sh`, status `status-A-panel-trial.tsv`) is separate. The coin-flip pairing in blocks of 2 no longer applies: the two arms are not run in the same period, so time-of-day effects are not balanced. Every problem found while debugging is recorded in `rp-10-gq1-results/debug-log.md`, as the owner ordered ("Record all debugging steps needed to run the tests properly and then add those details to the new issue about defaulting to gateway ...").

## Departure 5 (set B only)

In the throwaway HOME copy of the reflect skill (`.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/set-B/home/.claude/skills/sc-reflect-protocol/SKILL.md`), made by `run-set.sh` before the runs, the two `review panel resolve ... --env anthropic-only` calls (shadow step 1 and the panel block) name `--env gateway`. The runner stops if it does not find exactly those calls to patch. The repo's skill file is unchanged. Owner order: see "Owner words" item 3.

## Departure 6 (runs of the new scripts, both arms)

Owner words (chat, 2026-12-02, relayed by the coordinator): "1007 yes", to departure 6 and to the design proposed with it (`rp-10-gq1-results/deterministic-design.md`). The departure has three parts, all in the eval harness, the same for both arms, not applied to the 12 runs finished before it:

1. The runner exports `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` to every `claude` process, so a headless run keeps waiting for the debate's background agents instead of ending after 10 idle minutes (documented setting; `rp-10-gq1-results/stophook-facts.md`). No model-visible text.
2. A `Stop` hook in the test sandbox (`stop-guard.sh`) that, when `REPORT.md` or `return-contract.yaml` is missing and no background work is pending, makes the session continue with one fixed message, at most 6 times per run, every block logged. Used by the runner `run-set-h.sh` (set AH, trial `run-A-panel-trial-3.sh`).
3. Kept sandboxes: a sandbox that fails a check is kept in `/tmp` with `sandbox-status.txt` and `sandbox-diff.txt` in the run folder, so the file that changed can be read afterwards (debug-log P6).

The same owner answer approves two repo changes outside the issue's allowed-file list: `src/superclaude/cli/review/manifest.py` (advancing `collected` on a panel run is refused until every resolved reviewer has a recorded attempt) and `tests/review/test_review_manifest.py` (its tests, and five existing tests that skipped the attempts). The pull request body says so and why: the P5 skip made a working run count as invalid, and a prose rule told the model to repair something the manifest does not allow after the stage commits.

## What is not decided by these runs

- The results are **descriptive**. 10 runs per arm cannot meet the 13-run bar of rule section 5, so rule section 6 cannot return PASS from them.
- **No default flip follows from them.** The default of `--t2-engine` stays `legacy`. A flip would need a run that meets the frozen rule, or a new owner decision.
- Set B has no legacy arm, so it measures only whether a gateway panel of 3 can run and what it reports; it is not a comparison of engines.

## Known facts that bound the reading

- The calibrator and the debate in Wave 4 use opus in both arms (reflect picks a calibrator class disjoint from the reviewer classes). "Sonnet and haiku only" therefore applies to the **reviewers**, not to every model call of a run. The runs keep this equal on both arms.
- First panel run (`r01`, attempt 1): the headless session ended its turn after Wave 4 ("Next is Wave 5", exit 0, 13 turns). The panel steps through the debate verdict worked. Attempt 2 was cut short by the stop order (exit 143) and is not evidence about the engine. A session can stop early again; the runner re-runs an invalid run once and the report counts how many runs each arm needed.

## Records for `RESULT.md`

`RESULT.md` records, with dates and the owner's words: the four accepted departures (`rp-10-gq1-results/departures.md`, owner 2026-12-02 "1007 - all 4 accepted"), the change to two pilot sets and 10 runs per arm (owner words above), and departure 5.

## Top-up to 13 valid runs per arm (owner ruling, chat, 2026-12-02, relayed by the coordinator)

Owner words: "YES. Run the top-up: 4 more valid legacy and 3 more valid panel runs, same rules as the main set (recorded departures 7 to 9 stay in force, same validity check for both arms)." The aim is the 13 valid S1 runs per arm that rule section 6 row 1 asks for (main set before the top-up: 9 legacy, 10 panel).

- New run ids `l11` to `l14` (legacy) and `p11` to `p13` (panel), the same seeded draw continued (the first 10 rows of both schedules are unchanged). Scripts: `run-topup-legacy-3.sh`, `run-topup-legacy-4.sh`, `run-topup-panel-3.sh`, `run-topup-panel-4.sh`; status files `status-A-legacy-3.tsv`, `status-A-legacy-4.tsv`, `status-A-panel-3.tsv`, `status-A-panel-4.tsv`.
- The sandbox of these runs is built from the repo HEAD at their start, which holds the two later manifest fixes of PR 1073 (commits `133c5a76b`, `30c1549fb`, `401f789cb`: the collected gate reads the reviewer ids of `panel/resolution.json`). The 10 earlier panel runs ran on `4dc6a60b4`. Legacy runs do not reach the manifest. This is recorded as a difference between the two panel batches.
- Each run gets two attempts as before; a run invalid twice does not count, so a further top-up is possible if the count stays under 13.
