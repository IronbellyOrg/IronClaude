---
topic: "closeout releases the finished worker's terminal after a done closeout @.dev/issues/1209/issue-summary.md"
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-11T14:55:00Z
---

# Seed Brief: closeout-releases-the-finished-workers-terminal

## Problem Statement

After `/sc:closeout` settles a merged pull request as `done`, the finished worker's terminal stays open. The coordinator already ends it today by standing order O9 and the "Terminal settlement" paragraph of `WORKER-CONTRACT.md` (built by PR 1219 for closed #771), but the owner asked that this step be part of the closeout command itself, not a coordinator habit. A live session's lock file (`.claude/scheduled_tasks.lock`) also makes the archive and retire steps of `scripts/worktree_cleanup.py` refuse until the terminal is gone. The work is to move the release into closeout on the `done` path, report it in the result block, and narrow the rule "never release, stop, abandon or message a worker" in the skill, the command and the contract.

## Known Context

- Full issue text and acceptance criteria: `.dev/issues/1209/issue-summary.md` (REQ-1209001 to REQ-1209005). Accuracy check: `.dev/issues/1209/accuracy-check.md` (verdict out_of_date).
- The owner's decision is already made (summary section "Decided for this work (iteration 4)"): closeout owns the release on the `done` path; the coordinator releases only a kept terminal before a hand-back round; the Orca verb is `worker-release` (never `terminal close`, never `worker-stop` or `worker-abandon`); the step is safe when the terminal is already gone; it goes before the task settling if a throwaway release shows that closing flips the task; it is built after #1088.
- Today the rule lives at `src/superclaude/skills/sc-closeout-protocol/SKILL.md:120` and `src/superclaude/commands/closeout.md:76`; the contract text is O9 (`WORKER-CONTRACT.md:326`) and Terminal settlement (`:461`); `settle.sh` is the only place that calls `orca` (its `task` step, about lines 1204-1317); the result block (`refs/result.md`) has no terminal field.
- `tests/skills/test_closeout_protocol.py:4197` fails when `settle.sh` calls `worker-release`, `worker-stop`, `worker-abandon` or `send`; `tests/skills/test_worker_contract.py` pins the Terminal settlement wording. Both must change.
- Coordinator-side keep codes from #771 (`terminal-retained`, `handback-open`, `not-releasable`) exist in `WORKER-CONTRACT.md:461`; "no hand-back pending" in closeout must name the same moment.
- Neighbouring work touches the same files: #1088 (drops the work-report ENTRY item, `check` input goes from three lines to two), #1053 (docs-only edits to `refs/settle.md`, `SKILL.md`, the `settle.sh` header), #881 (what counts as ignored local state; must not whitelist the lock file), #869 (other paragraphs of `WORKER-CONTRACT.md`).

## Constraints

- Use Orca's `worker-release`, not the plan's `release-worker` verb (`src/superclaude/cli/issue_pipeline/cli.py:201`, which only removes a launch-guard record) and never the terminal close command.
- Never `worker-stop` or `worker-abandon`; never release while a hand-back may still be sent; `not_done`, `unclear_escalate`, escalated items and a pull request that is not merged keep the terminal, and the result block says why.
- `settle.sh` stays the one place that calls `orca`; the step must not fail the closeout when the terminal is already gone.
- Installed primitives must not hardcode `src/superclaude/` paths; edit `src/superclaude/` then `make sync-dev`, never stage `.claude/`.
- Build on the two-item base of #1088 (`ISSUE`, `TASK`); the terminal line is not a settled item, so the plan must say whether `check` counts it.
- Change O9 and "Terminal settlement" in the same pull request, and update the tests that pin the old wording.
- The throwaway release that decides the order against task settling is UNVERIFIED until run once on a test Run.

## Success Criteria

- On `done` with a merged pull request and no hand-back pending, closeout releases the issue's worker terminal with `worker-release` and the result block names the terminal released.
- On `not_done`, `unclear_escalate`, an escalated item or a hand-back pending, no terminal is released and the result block says the terminal was kept and why.
- A terminal that is already gone ends in a reported "already gone" outcome, not a closeout failure.
- The rule is narrowed identically in the skill, the command and `WORKER-CONTRACT.md`, citing the owner's 2026-12-04 standing order; O9 and Terminal settlement now say closeout releases on done and the coordinator releases only a kept terminal.
- Tests cover close-on-done, keep-on-not-done, keep-on-pending-hand-back and a terminal already gone, on the two-item base.
- After the step, `worktree_cleanup.py` archive and retire pass without the lock-file refusal (checked live once).

## Open Questions

- Which handle identifies "the finished worker's terminal" inside `settle.sh` (a `worker-list` lookup by the issue's worktree or Dispatch, or a value the caller passes), and what happens when several workers match?
- How does closeout learn "no hand-back pending" and "pull request merged" mechanically, and does the terminal line count as an item line for `check` (the story says it is not a settled item)?
- Does releasing the terminal send the worker's Orca Task back to ready (decides whether the release goes before or after the task settling)?
- Where does the step live: inside the existing `task` step of `settle.sh`, a new `terminal` subcommand called by the skill, or the coordinator calling it after closeout?
- What does the result block's terminal line look like, and which values are allowed (released, kept with reason, already gone, not applicable)?
- Does a closeout run by the coordinator itself (not by the worker) differ from one run inside the worker's own terminal, since releasing your own terminal ends the session running closeout?

## Enrichment Context

Full artifact: `enrichment/codebase-context.md` (codebase scan, quality_tier primary; research skipped). Key facts:

- The branch was fast-forwarded to `origin/integration` b0de334c1, so #1088 (two items `ISSUE` and `TASK`, no entry step) and #1053 are in the base. The rule now sits at `SKILL.md:118` and `closeout.md:75`; `settle.sh task` (`cmd_task`) is still the only orca caller.
- `orca orchestration worker-release --dispatch <id> [--json]` releases only the terminal of a settled Dispatch, preserves the output archive, is idempotent (`already_released`), exits 1 only on `release_unknown`, and reports a Dispatch made by `orchestration dispatch` as retained with no process action.
- Closeout's task step already takes `--dispatch`, so the Dispatch id is available; "no hand-back pending" is derivable from the `ISSUE` line and `issue.handback`, but `settle.sh task` receives only `--issue-done` today.
- The terminal line is not a settled item; `check` reads two item lines and the closed `how`/`why` token set lives in `refs/settle.md`.
- UNVERIFIED: whether a release flips the Task or Dispatch state (decides the order against `task-update`), and whether it removes `.claude/scheduled_tasks.lock`.
