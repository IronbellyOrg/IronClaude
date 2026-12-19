# [FEATURE] Issue watcher: watcher-made operation id on the first launch so a timeout is recoverable (follow-up of W11, issue 819)

## Issue body

## What was tried
Nothing is built. Issue 819 (issue watcher W11, one automatic retry of an unknown launch outcome) designed the retry around the operation id that Orca's reply carries. Reading Orca's installed JavaScript (never run) shows that the Orca command makes the operation id itself before the call and prints it only when it ends. If the watcher kills the launch at its own 120-second limit, no id is printed, so that case cannot be retried and stays manual. The same source shows the command accepts any well-formed `--retry-launch <id>` and sends it on the replay route that a first launch also uses, so the watcher could make its own id (a 13-digit millisecond time, a dash, 32 hex digits), save it with the entry before the first launch, and pass it from the start. Then every lost reply, including a timeout, would leave a known id. The owner asked for this follow-up on 2026-12-02 (answer OQ-ID: yes in the W11 design review).

Unverified, all of it (read in Orca's source, never run): that the Orca host admits an id the client made as a new operation; that this is a supported contract and not an implementation detail; that the host refuses a replay whose parameters differ; how the first send's refusals are classed once the call is marked as a replay (`unknown` instead of `failed` or `unsupported`, which is the safe direction); that a host without replay support refuses locally before any call.

## Relevant files and links
- Design to extend: `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/design/issue-watcher-w11-retry-design.md`; requirements: `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/brainstorm/merged-requirements.md`
- Watcher code (read-only references): `/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/launch.py` (`launch_argv`, `retry_argv`, `outcome_of`, `OPERATION_ID_PATHS`), `cycle.py` (`_launch`, lines 1261-1369), `record.py` (`mark_pending`, `mark_unknown`, `OPERATION_ID` rules)
- Orca source read: `/opt/Orca/resources/app.asar.unpacked/out/cli/agent-launch-request.js`, `cli/agent-launch-recovery.js`, `shared/agent-session-host-authority.js`, `shared/agent-launch-replay-refusal.js`
- Parent: issue 819 (W11) under umbrella issue 717. No pull request yet.

## Done when
A recorded live test on a separately approved disposable issue shows, with observed counts of sessions and of submitted prompts, whether (1) a first launch sent with a watcher-made operation id starts exactly one session, (2) the watcher's own forced kill at 120 seconds followed by a replay of that same id gives exactly one session, and (3) a replay with changed parameters is refused. Then a written decision, given by the owner in chat, to build it or to drop it. If the answers are unfavourable, the issue closes with the evidence and W11 keeps timeouts manual.

## Pick-up note
Do not change the first-launch path until W11 has shipped and its own live test (U1 to U12 in the design) has passed: this follow-up changes how every first launch is sent. The first-launch `pending` save already gains a bound prompt in W11; this issue adds the operation id to that same save. Never run the live test against a real issue. Suggested title: "[FEATURE] Issue watcher: watcher-made operation id on the first launch so a timeout is recoverable (follow-up of W11, issue 819)".

## Comments

(none)

## Merged pull requests

- #1066 | feat(issue-watch): claim a Ready issue with no --stage (issue 1057) | 2026-12-02T16:40:45Z | src/superclaude/cli/issue_watch/launch.py, cycle.py, predicates.py
- #1069 | feat(issue-watch): gated one-time replay of an unknown launch (W11) and Implement re-arm repair (#819) | 2026-12-02T17:56:56Z | cycle.py, test_launch.py, test_cycle.py
- #1092 | fix(issue-watch): read the operation id at result.operationId; record the live test Part A (#819) | 2026-12-02T19:04:29Z | test_github.py
- #1097 | docs(issue-watch): record the retry live test, Part B (#819) | 2026-12-02T19:30:21Z | none
- #1116 | docs(issue-watch): record the U2 PASS from a normal watcher launch (#819) | 2026-12-03T06:10:58Z | none
- #1167 | feat(issue-watch): always accept maintainers and admins as approvers (issue 753) | 2026-12-03T17:31:08Z | none
- #1191 | feat(issue-watch): add the read-only slo verb for the seven-day review (issue 820) | 2026-12-04T03:06:32Z | src/superclaude/cli/issue_watch/cycle.py, audit.py
- #1204 | feat(issue-pipeline): hand each claim to the coordinator through a pending list (issue 770) | 2026-12-04T09:04:43Z | none
- #1212 | feat(issue-watch): read each project's approvers list from the IronClaude repo (issue 900) | 2026-12-04T23:27:59Z | none

## Commits

- 053b77198 | src/superclaude/cli/issue_watch/launch.py, cycle.py, test_launch.py, test_cycle.py
- 83eaa6b7b | src/superclaude/cli/issue_watch/launch.py
- c3d3638d3 | src/superclaude/cli/issue_watch/launch.py, test_cycle.py
