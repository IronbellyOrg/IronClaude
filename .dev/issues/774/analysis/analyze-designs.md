# Analysis: watcher and coordinator documentation

## Scope and method

Standard `/sc:analyze` pass, with no depth override, following the installed command's Discover, Scan, Evaluate, Recommend and Report steps. Main scope: `docs/designs/`, with the issue's linked user guide, architecture reference, worker contract, routing-guide copies, Python docstrings and iteration records.

Baseline: `origin/integration` at `55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6`, fetched on 2026-12-03. The Coordinator checkout is older than integration. All current-source findings below come from `git show origin/integration:<path>` or `git grep origin/integration`, not from the older checkout or its graph.

Codegraph: index_state=fresh, checked_at=2026-12-03T13:28:45Z; degraded: graph:unlisted. Access: cli. The local graph is fresh for the Coordinator checkout only. No graph lookup was used for integration. Auggie and codegraph MCP lookup tools are unavailable in this worker's tool list. Used file discovery, text searches, Read of captured source, and read-only git blob inspection instead.

## Findings by severity

### Medium: the restart contradiction and wrong budget remain

`src/superclaude/core/WORKER-CONTRACT.md:196,199,201` permits L4 restarts but still specifies one per rolling hour and two per lineage. Line 442 still says never relaunch a dead worker by itself. The owner answer on issue 774 dated 2 Dec allows a dead worker to restart on positive Orca proof, with no hourly limit and five restarts per worker; sleeping is not dead, and a stalled live worker waits for a person. Apply that exact clarification to the L4 row, its explanation, the restart-budget paragraph and the Never bullet. Do not turn a missing heartbeat, an ended turn alone or a sleeping state into death. Keep WC-6 settlement and failed-start protections intact. Line 406's separate rule for restarting an ended stage after a Status move was rewritten by PR 1130 and remains a person decision; do not silently override that separate rule.

### Medium: summaries overstate outward authority

`docs/user-guide/orchestrator-mode.md:11`, `src/superclaude/core/HOW-WE-WORK.md:377`, its plugin copy at the same line, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:219,320` and the default brief at `src/superclaude/core/WORKER-CONTRACT.md:463` say the coordinator performs every outward action. Current contract lines 23, 24, 300 and 301 contain a narrow Full Submit exception following PR 1125. The coordinator still needs the person's go for its own pushes and merges; it cannot borrow the launched agent's Full Submit go. Correct the summaries without granting a new permission. Keep the ordinary worker brief's default outward-actions ban, and explain its separate Full Submit variant instead of enabling outward actions for every worker.

### Medium: watcher level and approval descriptions mix old and current rules

`src/superclaude/cli/issue_watch/launch.py:176-210` selects Pipeline and Status, including Ready without a stage; the watcher does not always pass None. The unconditional None claims listed in the summary are stale, including the lines expressly left by PR 1130. Several design paragraphs and Python docstrings still call the approval a label. The current loader at `cycle.py:247-254` accepts an explicit default pseudo-label value but rejects a different value; the config table's assertion that every occurrence of the key is rejected is wrong. Preserve the label-shaped internal representation while describing the organization issue field to readers.

### Low: historical and current prose are not clearly separated

The watcher header still says never run live. The main design and Coder handoff still give five-minute cadence. `crontab -l` succeeded on this host during this pass and its active `issue-watch run-all` row has five schedule fields `* * * * *`. A second watcher-related row is hourly and was not treated as the polling entry. This proves the present polling schedule on this host, not a successful cycle or another host's setup. Issue 450's closing comment independently records the completed rollout. Live-test records now exist through PRs 1092, 1097 and 1116, but the retry test remains partial.

Keep old requirements rows as historical records, as the owner requested, and add the one-line supersession note rather than rewriting the old decisions. Correct the R38(D) and iteration wording assigned by S11 and S17. R19 is accepted for now by S17, although the runbook still says acceptance is pending. Limit any change there to that acceptance note and a link to issue 717 W15; do not take over its runbook rewrite or fixture work.

## Already delivered, do not redo

PR 1130 delivered the shared Full description and the stage step-list validator, corrected the Research no-local-commit cell, and changed the Worktree Plan wait behavior. Current tests at `tests/skills/test_issue_protocol.py:2499-2536` pin the shared sentence, manual versus watcher distinction, and absence of the old Full wording. The former assertion at issue lines 878-880 is now in the test starting at line 1024. Full runs the whole selected chain, which may include implementation; watcher claims are not universally restricted to one stage command. Research and Debug remain single-stage chains; Spec and Plan at Full can reach Implement (`refs/chains.md:29-43`).

PR 1131 adds the one-minute ack screen check. PR 1133 changes hand-back rounds and stop outcomes. PR 1134 adds WC-21. Preserve all three when editing the contract. PR 1135 changes sweep contract validation, not WORKER-CONTRACT.md; its changed-file list does not contain that file.

## Quality, security, performance and architecture assessment

- Quality: conflicting instruction prose is the main defect. The summary supplies the exact remaining locations and separates completed work.
- Security: no new executable vulnerability assessment was attempted. Permission wording has safety impact, so preserve the narrow existing A5 exception and do not invent approval.
- Performance: no runtime performance work is needed for this docs-only scope. Polling cadence is documentation evidence, not a request to alter cron.
- Architecture: retain R38 and the merged watcher/coordinator design. No new pipeline, retry mechanism, coordinator role or approval channel is proposed.
- Metrics: 178 merged pull requests were listed by the scout, below the 200 cap; all their file lists were screened for relevance. No test, coverage or performance measurement was run in this read-only pass.

## Recommended implementation and validation

1. Plan one documentation-only change set against current integration using the remaining-location table in the issue summary. Treat the recorded owner answers as settled, not unanswered questions.
2. Correct the prose and Python docstrings, plus tests that pin changed wording. Preserve executable behavior and the merged contract additions. Keep the routing guide and its plugin mirror byte-identical; they are identical at the checked commit. Check the core CLAUDE level-table copy if a shared table changes, but do not change unrelated table text.
3. Add or adjust focused text checks for the five-restart/no-hour-limit rule, sleeping and live-stall boundaries, approval-field terminology, all stale None claims and the narrow Full Submit exception. Preserve PR 1130's shared Full checks rather than rewriting them to match the old issue premise.
4. In the implementation worktree, run the focused issue protocol and worker contract tests, then the issue-pipeline tests, full test suite, lint, sync-dev and verify-sync as required by the issue. These are future checks, not results of this analysis.
5. Review every remaining old phrase: correct it, explicitly label it historical, or link its runbook work to 717 W15. Do not change fixtures, schedules or executable watcher behavior.

## Limits

No source was edited, no tests were run, no GitHub writes were made and no live claim was launched. The current crontab was read, but current enabled state, successful polling, Project option descriptions and Full's real-stage end-to-end operation were not tested. PR 1130 explicitly leaves the latter unverified.
