# Reflect pre-execution review: TASK-WF-issueSummary-20261203-081201

Mode: pre. Tier reached: 1, run inline by the orchestrating session (no calibrator or evidence-validator sub-agents were spawned; recorded as `calibration: inline-fallback`, `evidence_validator_ran: false`, so status is partial by protocol). The sparse-label guard (`coverage_degraded: parsed-sparse`, the spec has no requirement IDs) would normally route to Tier 2; it was not run, to keep a one-bullet change proportionate. This is a degraded review, stated plainly.

Verdict: PASS (with notes). Blocking findings: 0. Medium: 1. Notes: 1.

## Coverage of the spec (source.md and the issue body Part A)

| Requirement (Part A, issue 918) | Task |
|---|---|
| Contract names the kept claim line (`launch-prompts.json`) as first source of level and stage | Task 1 |
| `next-steps.md` treated as a copy | Task 1 |
| Ask the owner when no source exists | Task 1 |
| Worker starts only at level `none` | Task 1 |
| Report an `unknown` entry, no relaunch by the coordinator | Task 1 |
| H3 sentence stops naming `next-steps.md` as the source | Task 1 |
| A test pins the new wording | Task 2 |
| Part B (`status` change), D1 to D4, C3 to C5 | Excluded on purpose (Constraints), not silently dropped |

Coverage of Part A: 7 of 7. Part B is optional and gated on owner decisions D2 and D3.

## Checked against today's code

- Contract line 394 (adoption bullet) and 402 (H3) read and match the plan's quoted sentences (read 2026-12-03).
- `src/superclaude/cli/issue_watch/cycle.py:1785` `PROMPTS_FILE`, `_read_prompts`, `_remember_prompt`: matches. Entry for 534 prints `/sc:issue --claim 534 --pipeline full --submit --stage spec`.
- `tests/skills/test_worker_contract.py:4264-4272` and `:4780` pin the bullet by its start and require `dispatch.json`, `.dev/issues/<N>/issue-summary.md`, the `claim-status` sentence and the `stage-status` sentence. The plan keeps all of them.

## Findings

1. Medium (follow-up candidate, not blocking). Today's code replays one `unknown` launch behind a closed gate (`cycle.py:795` `_recover_unknown`; `launch.py:107` `AUTO_RETRY_ALLOWED = False`, from PR 1069). The plan words the rule as "never relaunched by the coordinator", which is correct. The implementer must not write "the watcher never relaunches an unknown launch" in the bullet, because that is no longer an absolute truth. Consequence if ignored: the contract would again state something the code contradicts. Guidance given to the implementer in the hand-off below.
2. Note. The plan names line numbers (394, 402, 4780) "at planning time"; they can shift. Harmless: the plan also names each by its text.

## Hand-off notes for /sc:implement (not plan edits)

- Say "the coordinator never relaunches an `unknown` entry; the watcher's own replay is gated and is not the coordinator's to start".
- Name the state directory as "the watcher state directory beside `dispatch.json`" (it holds `launch-prompts.json`).
- If `launch-prompts.json` has no entry (the file is best effort), that counts as "no source": ask the owner.

## Grounding gaps

- Owner decisions D1 to D4 on the issue are still open. This plan needs none of D1, D3. D2 is assumed to be option A (contract only), which the owner's order of 2026-12-03 to run the full chain at level Full Submit implies; D4 is answered by the `--base integration` in `next-steps.md`.
