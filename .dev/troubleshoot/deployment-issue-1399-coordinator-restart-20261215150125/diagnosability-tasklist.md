# Diagnosability Tasklist
**Issue**: Issue #1399: after a workspace restart the coordinator session is not resumed and coordinator sessions multiply
**Verdict**: insufficient  **Complexity**: trivial  **failing_component**: /usr/local/bin/coordinator-ensure  **Round**: 1 of 3  **re-run permitted**: unknown  **discriminator-required**: yes  **capability-verdict**: n/a
**branch**: ironbelly/issue-1399  **repro-venue-id**: coordinator-ensure-cron-restart

## Emitter search
emitters-found: 4
- /usr/local/bin/coordinator-ensure:44 `log()` and :125 WARN line, :126 ok line, :141 wait line, :154 "starting one" line (existing emit calls in the function that holds producer P1 and its caller loop).
already-read-files: 3 (the script, its log, the earlier tier1-observation)
usable-capture-routes: 1
- Route R1: the cron line `*/5 * * * * /usr/bin/flock -n ... /usr/local/bin/coordinator-ensure >> ~/.aidev/logs/coordinator-ensure.log` is an invocation site. A wrapper script or an extra cron line beside it (not an edit of the script) can append the raw Orca terminal-list JSON (handle, title, agent identity, connected flag, creation time per terminal of the Coordinator worktree) to a dated file next to the log. This reaches the datum (the terminal rows) without touching production source. Excluded: editing coordinator-ensure itself to log identities (production source, not an authorized edit site for a probe; it is the fix, listed under Fix candidate).
- Authorization/transport: re-run permitted: unknown. The launch-level guard of the session that wrote this file blocks any command naming the Orca CLI, so no row below was executed (could-not-run: artifact-only). This is not a refusal in the issue, flags or a prior artifact, so the verdict is not blocked-on-authorization.

## Discriminator rows
core-rows=7, pack-rows=0, total-rows=7. All rows are pending; none was executed. A disposable workspace is required for rows that start a session (mutating), so each needs the owner's go in chat.

| ID | role | claim | observable | probe (inert text) | value-if-true | value-if-false | outcome mapping | provenance | state |
|---|---|---|---|---|---|---|---|---|---|
| P1-exact | core | A launch with a prompt always opens a new session and never reopens a saved one | does the new terminal's Claude session id equal the saved coordinator session id | `orca agent launch --agent claude --worktree id:<wid> --surface terminal --prompt <PROMPT> --json` on a disposable worktree that has a saved Claude tab; capture the new terminal handle and its session id (exit status, `key=value`) | new session id (README.md:557-558 predicts this) | saved session id | consistent / refuted / inconclusive on session id equality | to be captured by the parent in a disposable workspace | pending: needs owner go, mutating |
| P1-ref | core | The same launch without `--prompt` (Orca relaunch shape) reopens the saved session | same observable | same call without `--prompt` | saved session id (README.md:539-543) | new session id | same | same | pending: needs owner go, mutating |
| P2-exact | core | Worktree creation is not reached on a host that has a Coordinator worktree | whether :102 executes | read-only: the log has no "creating the Coordinator worktree" line in either file | unknown — no producer signal expected (row is a check of the existing log, not a probe) | n/a | consistent if no such line | log files, parent grep | pending: parent grep of the two log files |
| P2-ref | core | Log line :101 is the only marker of P2 | count of "creating the Coordinator worktree" lines | `grep -c "creating the Coordinator worktree"` over both log files | 0 | >0 | refuted if >0 | same | pending |
| P3-exact | core | The ask-net automation opens a new session in the Coordinator worktree on each run that passes its precheck | number of new Claude terminals per run in the Coordinator worktree | read the automation's run records and the terminal creation times around lastRunAt 2026-12-13T20:26:28Z | at least one new terminal at 20:26:28Z | none | consistent / refuted / inconclusive | Orca automation run record (not read) | pending: could-not-run: artifact-only |
| P3-ref | core | The same job created with `--reuse-session` would submit later runs to the previous live automation session | count of terminals after two runs | create a disposable job with `--reuse-session` and run it twice | one terminal | two terminals | same | disposable job | pending: needs owner go, mutating |
| CONTROL | control | A host with a standing coordinator and no restart keeps count 1 | count per run | the log's "ok" lines of 2026-12-13T21:25Z to now | 1 | >1 | consistent if every run reads ok | coordinator-ensure.log | observed in tier1-observation O5 (1 from 2026-12-14T21:25 after hand closing; the arm also shows the symptom, so it is a control only for the quiet period) |

Rows appended after Tier 2 (Wave 3 step 4.5 and the root-cause and devops cards; all pending, none executed, read-only unless stated). core-rows is now 7 + 4 = 11 (still at most 19); pack-rows=0.

| ID | role | claim | observable | probe (inert text) | value-if-true | value-if-false | outcome mapping | provenance | state |
|---|---|---|---|---|---|---|---|---|---|
| TAB-REC | core | The ccsession tab records can identify the standing coordinator session before any terminal connects | `rec-ok`: a record under `${XDG_STATE_HOME:-~/.local/state}/ccsession/orca-tabs/` has line 1 = 2471fb62-497b-40bb-8f15-efa296348b43, line 2 = the Coordinator worktree path | print the three lines of each record whose line 2 is the Coordinator worktree path (read-only file read, no Orca CLI) | true: records can pin the session | false (or no record): a disk record cannot identify it, so the pin must be written by the new verb itself | consistent / refuted / inconclusive; an unreadable folder is unobserved | files on this host, parent read | pending: not run in this session |
| TL-all | core | Saved but unconnected tabs are visible to the script's terminal list | `saved-visible`: rows of the Coordinator worktree with `connected` not true | the Orca terminal list as JSON, rows of that worktree without the connected filter, taken in the first 10 minutes after a restart | true: the script can see saved tabs and `:65` ignores them | false: the script is blind to saved tabs until Orca reconnects them | same | Orca CLI (blocked by the launch guard in this session) | pending: could-not-run, needs a person to run it |
| M1-TRIGGER | core | Orca's late restores follow a person's action (an attach or a click), not a timer | `trigger-before-restore`: a client-attach or UI event within 60 s before each restore creation time (22:41:17, 00:32:41, 01:53:01, 16:39:14 on 2026-12-13/14) | read `/home/coder/.config/orca/logs/main.trace.ndjson` and the UI log around those times | true: restore is person-triggered, so no wait length can fit | false: restore is timer-driven, so a longer bounded wait could work | same; equal predictions on the fix (the fix does not depend on it) | Orca logs, parent read | pending: not run |
| CMD-LEN | core | commandLength 105 carries a resume of an old session and 70 a plain start | `len105-has-resume-id` | read the delivered startup command text for one 70 and one 105 record of `daemon.log` | true: 105 = resume | false: the length is not a producer id | same | daemon log | pending: not run |
| AL-ARGS | optional | `orca agent launch` can forward extra agent arguments (so a resume by id could be launched) | `launch-forwards-args` | read the help text of `orca agent launch` for an option that forwards agent arguments | true: resume-by-id is launchable | false: only a prompt can be passed | informational | Orca CLI help (blocked in this session) | pending: not run |
| SC-PATH | optional | The `superclaude` verb is reachable from the cron environment | `superclaude-on-cron-path` | `command -v superclaude` under `env -i PATH=/usr/local/bin:/usr/bin:/bin` | true: the Coder script can call it by name | false: it must call an absolute path | informational | this host | pending: not run |

Also pending, optional and informational: M1 (Orca restores saved tabs late): record the Orca daemon-log creation times of Coordinator terminals together with whether the Orca desktop client was attached at that time (prediction: restores happen when a client attaches; unknown — the daemon log has no client-attach record).

## Bracket
Not triggered (no numeric limit in the error text; the 600 s grace is a configured value, not an observed failing threshold).

## Fix candidate
Proposal only (applied only through the existing `--fix` gate and the user-run /sc:implement): the decision logic of coordinator-ensure moves into a `superclaude` verb that answers "one connected coordinator / a saved coordinator tab / none", logs terminal identities, and resumes by session id; net.py switches to `--reuse-session`; a ownership step attaches all worktrees to the project Run. Paired verification: a fake-Orca test of each answer; the owner's restart check. See REPORT.md.

## Hard Constraints
- INVOCATION SITES only; ADDITIVE only; each task is annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.`
- Every row is inert data; the parent executes a row only at an established confined boundary and under the existing authorization gate.

## Implementation tasks
### Task 1: Capture terminal identities at the cron invocation site (task type 4 + 5)
- Invocation site: the crontab line for coordinator-ensure (the line quoted in tier1-observation O2) or a new line beside it.
- Current code: `*/5 * * * * /usr/bin/flock -n /home/coder/.aidev/coordinator-ensure.lock /usr/local/bin/coordinator-ensure >> /home/coder/.aidev/logs/coordinator-ensure.log 2>&1`
- Change: add a sibling cron line that appends the Coordinator-worktree rows of the Orca terminal list (handle, title, agentIdentity, connected, creation time) as one JSON line per run to `~/.aidev/logs/coordinator-terminals.jsonl`; prints `terminals=unobserved` if the list cannot be read. Comment `# Diagnosability-tasklist instrumentation: revert after defect closed.`
- Links: rows P1-exact, P1-ref, P3-exact, M1. Rationale: answers When and Where.
- Operational verification: after two cron runs the file has two lines. Rollback: remove the line.
### Task 2: Keep the launch result (task type 4)
- Invocation site: same wrapper; record the terminal handle returned by the launch (script :156 discards it on success) by running the script with its stdout teed to a per-run file. Links: P1-exact. Rationale: answers Why. Rollback: remove the tee.

## Verification
Rows are verified by their preregistered observables; Task 1 by two cron runs producing two JSON lines; Task 2 by one launch leaving a handle in the per-run file.

## Rollback
Remove the sibling cron line and the tee; delete the `.jsonl` file.

## Patch-round counter
branch ironbelly/issue-1399, venue coordinator-ensure-cron-restart: authoritative value 1 in /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/diagnosability-rounds.json; snapshot in this folder. Written without a file lock (single session, no concurrent writer observed); the store was read first and replaced by one edit.
