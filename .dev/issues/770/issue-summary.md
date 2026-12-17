# Summary: #770 [FEATURE] The watcher hands each claim to the coordinator, and results come back to it

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/770
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; one bounded issue-pipeline discovery workflow using existing watcher/adoption sources, plus its instructions and tests; no scheduler, sweep redesign, security-control change or data migration)
- Effort estimate: 12 hours
- spec-route: design — Medium scope with explicit automatic-adoption, result-discovery and recorded live-chain acceptance criteria; the 2026-12-02 owner answer already selects option (c).

## What the issue asks for

Add one small, read-only `issue-pipeline` list command that the coordinator runs at each wake to find unadopted level-None watcher claims and new `result.md` or `stage.md` files, without a person passing them on. The owner's 2026-12-02 answer chooses option (c), treats PR #968's Worktree/Full handoff as already covered, and keeps scheduled wake #757 separate. Use the existing `dispatch.json` claim source together with existing adoption and worktree identity records, not another claim store; update the wake instructions and remove the false claim that sweep reads these files. Preserve the issue's acceptance criterion for a recorded cron tick → claim → adoption → Run worker → `issue-pipeline complete` chain tied to audit and dispatch evidence: a partial live-test file now exists, but that complete chain was not verified here. The command name, flags and output schema are Not known yet and belong in the design, not in an invented interface.

## Relevant files and systems (cheatsheet)

All source references describe `origin/integration` at `55fb2a574963667f42af5b776cb1636d1e9a37cd`; the Coordinator checkout's HEAD is older. Paths in this table are repository-relative.

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_pipeline/cli.py` | Register the chosen list command beside existing adoption, eligibility and completion verbs. Per-issue handoff-show does not implement the requested project-wide list. |
| `src/superclaude/cli/issue_watch/record.py` | Existing dispatch.json schema and read-only FileStore.load; Entry carries claimed state, approval event, launch_cwd and attempt-bound launch_prompt. Reuse without saving migrations or adding a store. |
| `src/superclaude/cli/issue_pipeline/approval_record.py` | Existing adoption rows and adopt_show. Reserved, uncertain and started are all existing reservations, not permission to start another worker. |
| `src/superclaude/cli/issue_pipeline/handoff.py` | Existing governed-level records, validated worktree identity and start-intent safeguards; preserve PR #968's H1–H10 path. |
| `src/superclaude/cli/issue_pipeline/complete.py` | Closed result-file format, per-run/per-stage result markers and coordinator-only completion. Listing discovers files but never calls this write path. |
| `src/superclaude/core/WORKER-CONTRACT.md` | Add the wake-time list read; correct both Completion and Stage progress sweep attributions. Keep fresh claim-status, grant, reservation, rename-to-done and project-boundary rules. The line 354 in the owner comment is obsolete. |
| `docs/designs/issue-watcher-status-pipelines.md` | Align the discovery sentence with the new list command; preserve presence-based result.md/stage.md handling and result.done/stage.done consumption. |
| `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md` | New coordinator framework surface, currently explicit scaffolding; do not mistake its proposed wake-check/state/wake-ack verbs for an existing list implementation or expand this issue into building that framework. |
| `src/superclaude/cli/issue_watch/launch.py` and watcher `launch-prompts.json` | Existing closed claim-prompt vocabulary and older-entry fallback. Use current source precedence; no option-(b) launch redesign is needed. |
| `src/superclaude/cli/sweep/`, `src/superclaude/skills/sc-sweep-protocol/`, `src/superclaude/commands/sweep.md` | Checked negative evidence: no result.md/stage.md discovery. Under chosen (c), correct the attribution instead of extending sweep. |
| `tests/issue_pipeline/` | Add discovery tests for None claims, every adoption state, missing/conflicting evidence, pending/done files, repeated wakes, project isolation, invalid inputs and no side effects. Keep handoff and uncertain-start regressions intact. |
| `tests/cli/test_issue_pipeline_registered.py` | Extend registration coverage for the command once its name is chosen. |
| `tests/skills/test_worker_contract.py` | Pin the new wake read and corrected discovery wording while preserving current coordinator gates. |
| `docs/designs/issue-watcher-live-test.md` | Existing partial observations and watcher launch/replay results; extend with the requested authorized full-chain record, not a claim that previous launch tests already prove it. |
| #757; #716/#717; #755/#590/#761/#450 | #757 is OPEN and remains a separate scheduler issue. #716/#717 are OPEN. #755/#590/#761/#450 are CLOSED; historical review statuses are stale and closure is not live-test proof. |

The 12-hour estimate allocates 2 hours to interface/path resolution, 4 to implementation, 3 to tests, 1 to instruction alignment and 2 to authorized live evidence. Assumption: normal host access and the appropriate grants are available for that final observation; waiting for access is not included. Re-score if implementation expands into a scheduler, sweep subsystem, adoption-state migration or another independently changed subsystem.

## Analysis

- [Standard static code analysis](analysis/analyze-issue_pipeline.md)
- [Accuracy check and merged-change evidence](accuracy-check.md)

The merged-PR retry succeeded with 200 returned entries: the requested limit was reached, so the list is truncated. Returned file arrays also reached 100 entries for 38 PRs; path-scoped integration history supplemented those limits. Codegraph and Augment MCP tools were unavailable, CLI graph status was skipped because an init/index was running, and dedicated Glob/Grep failed to spawn ripgrep; read-only git inspection and Read supplied the analysis instead. No tests or live chain ran in this pass, and external Coder-repository claims remain Not known yet.
