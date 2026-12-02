# G-Q1 accepted departures from the frozen rule (issue 1007)

Owner ruling, 2026-12-02, given in the coordinator chat and relayed by the coordinator (a relay counts, issue 1078): "1007 - all 4 accepted".

These four are copied into `RESULT.md` when it is written after the runs. The frozen rule file (`.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`) is not edited.

| # | Rule text | What the runner did instead | Why | Status |
|---|---|---|---|---|
| 1 | Section 4: each run is built with the rig's sandbox builder `build-sandbox.sh`. | The runner builds its own sandbox: a copy of this checkout's HEAD with all of `.dev` removed. A run sees only `inputs/spec.md` and `inputs/plan.md`. | The rig builder builds old commits that lack the panel engine, and its raw mode leaves `.dev/research` and `.dev/tasks` (answer keys, earlier reflect reports) in place. | Accepted by the owner, 2026-12-02 |
| 2 | Not stated. | Every call uses a throwaway HOME that holds this tree's skills, agents and commands; the sandbox's `.claude/settings.json` is `{}`. | Without it the older installed copies in `~/.claude` would shadow the new engine. | Accepted by the owner, 2026-12-02 |
| 3 | Not stated (the rule names no session model). | The session that runs `/sc:reflect` is `claude-sonnet-5-5`; `--executor-model` is not passed. | A pinned model that is not Opus; the rule leaves it open. | Accepted by the owner, 2026-12-02 |
| 4 | Section 4: blind scoring by judges. | The runner stops after writing the anonymised score files and `key.json`. The coordinator starts the judges. | This session may not start Claude processes. | Accepted by the owner, 2026-12-02 |
| 5 | Not stated. | Set B only: in the throwaway HOME copy of the reflect skill, the two `--env anthropic-only` resolve calls name `--env gateway`. | Owner wanted the 3-model gateway panel tried. | Ordered by the owner, 2026-12-02 |
| 6 | Section 4: one fresh process per run, no help. | From the new scripts on, for both arms: `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`; a `Stop` hook guard (fixed message, at most 6 blocks, logged) in the sandbox; failed sandboxes kept. Not applied to the 12 runs finished earlier. | Early stops of headless runs hid working runs (debug-log P1). | Accepted by the owner, 2026-12-02: "1007 yes" |

Also on record, not a departure: the first start of the runner stopped at the ledger re-grade (all 88 grading calls started at once and many failed to launch). The job limit was fixed and the runner restarted at 15:29Z. The invalid attempt is kept as `ledger-regrade.invalid-attempt1.json`; the valid re-grade is `ledger-regrade.json`.
