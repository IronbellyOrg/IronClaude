# Troubleshoot report: panel arm stops after Wave 4 (issue 1007, debug-log P1)

- Date: 2026-12-02. Invocation: `/sc:troubleshoot --fix` (analysis, Tier 1). Status: **partial**. Tier reached: 1. Confidence: 0.55 (analyst's own figure; not independently calibrated, see Grounding Gaps).
- Remediation route: plan route offered, **not taken** (no causal fix established; the proposal below is conditional).

## Summary

A headless `claude -p` session running `/sc:reflect ... --t2-engine panel` ended its own turn after Wave 4 and wrote no `REPORT.md`. The logs show a clean stop, not a crash. They do not show why the model stopped.

## Diagnosis

**UNDETERMINED.** Candidate (not established): the model ended its turn at a natural pause (a progress summary with no tool call) after the `debated` stage, and the skill text has no sentence that says the run is not finished before `REPORT.md` exists.

## Evidence

- `session.json` of `r01-a1` (path `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/runs/invalid/r01-a1/session.json`): `stop_reason end_turn`, `terminal_reason completed`, exit 0, 13 turns, 0 permission denials, cost 10.46 USD. The final message ends "Next is Wave 5."
- `out/panel/manifest.json` stages reached: frozen, resolved, dispatched, collected, calibrated, clustered, debated. Not reached: validated, published.
- `out/audit.log`: last row is Wave 4 at 16:11:22Z, outcome `warn` (convergence 0.79 under 0.80, 6 unresolved).
- Skill text read: `src/superclaude/skills/sc-reflect-protocol/SKILL.md` lines 346 to 349 (shadow steps 7, 8, 10), line 367 (panel block "Unchanged tail"), line 714 (EV-1). None of them says to continue to Wave 5 in the same turn.
- Both runs (`r01-a1` panel, `r02` legacy) show `origin.kind: task-notification`, so that is not what separates them.
- Differences between the arms read from `session.json` (`subagent_stats`): panel run `max_depth 2`, 5 agents started by agents, `debate-orchestrator` 1; legacy run `max_depth 1`, no agent started by an agent, no debate orchestrator, 2 evidence validators. The panel run spent 24 minutes in the debate wave.

## Proposed fix (conditional, not applied)

Smallest skill-text change, only if a controlled trial shows the stop repeats: in `SKILL.md` line 346 (step 7) add "Do not end your turn after `debated`: go straight on to Wave 5 in the same turn"; near EV-1 (line 714) add "the run ends only after `REPORT.md`, `return-contract.yaml` and the `published` stage"; label `debated` and `validated` in line 338 as mid-run checkpoints. Test: a wording test in `tests/cli/reflect/` that pins the three sentences. The test pins wording only; it cannot show the model keeps going. Risk: the sentence must not override EV-1's halt-after-retries rule.

## Next steps

1. The two-run panel trial (`status-A-panel-trial.tsv`) is running with the unchanged setup. If both runs reach `REPORT.md`, treat the stop as chance and apply nothing.
2. If a trial run stops again, re-run that cell with the session saved, to read the last assistant turns. The harness used `--no-session-persistence`, so the transcript does not exist for `r01-a1`.
3. Only then apply the conditional fix above, with a control repeat (2 to 3 runs with and without the sentence).

## Grounding Gaps

- The cause cannot be proven from files: the transcript was not saved.
- This run was abbreviated against the full protocol: Wave 1.5 (documentation grounding), Wave 1.6 (diagnosability audit), Waves 3 and 4 (Tier 2 fan-out and debate) and the independent calibrator and evidence-validator agents were not run. One read-only analyst (`troubleshoot-analyst`, lens root-cause-analyst) produced the card. Its citations were checked by hand against the files named above (`origin.kind`, `subagent_stats`, manifest stages, `SKILL.md` lines 346 to 349, 367 and 714). The analyst did not read `manifest.json` or `r02/session.json`; those two were read by the orchestrator.
