# Analysis: #1399 coordinator restart and duplicate sessions (deep)

Date: 2026-12-15. Target: `/usr/local/bin/coordinator-ensure` (Coder template copy), `src/superclaude/cli/asks/net.py`, the Run and ownership rules in `src/superclaude/core/WORKER-CONTRACT.md`, and the session-reopen code in `src/superclaude/skills/ccsession-tag/`. Checked against `origin/integration` at c233ae3ab42cb988c92ac86797e9b917c3041612 (fetched 2026-12-15).

Codegraph: index_state=unavailable, checked_at=2026-12-15T14:56:05Z; degraded: graph:disabled (no codegraph tool is exposed to this worker; Glob, Grep, Read and read-only Bash only)

## Scope

Read, not run: the installed script (165 lines), the live Orca automation row, the live terminal, worktree and Run lists, the Orca daemon log, the coordinator-ensure log, the evidence folder `.dev/troubleshoot/deployment-multiple-coordinator-sessions-after-restart-20261215140943/`, and the files above. Nothing was changed, started or closed. The other workspace in the report (ironflow-gd) is not reachable from here, so its symptoms are taken from the issue text only.

## Findings

Severity scale: High = the owner's acceptance test cannot pass without fixing it; Medium = makes it fail or get noisy under some conditions; Low = hygiene.

### F1 (High): the script's launch can never resume a saved session

- `/usr/local/bin/coordinator-ensure:155` starts the session with `orca agent launch --agent claude --worktree ... --surface terminal --prompt ...`. `orca agent launch --help` lists no resume option (only `--agent --worktree --prompt --model --effort --surface --focus --retry-launch`).
- The code that resumes a session is `ccsession-orca` (`src/superclaude/skills/ccsession-tag/ccsession`, function `orca_tab_reopen`). It reopens a session only when Orca itself relaunches the same tab: same `ORCA_PANE_KEY`, a new terminal handle, same folder, conversation still saved. The README of that skill says a launch that carries a prompt "never reopens". The script's launch always carries a prompt and always makes a new tab, so it always starts a fresh session.
- Consequence: the owner's rule "the previous COORD session is resumed" cannot come from changing the wait time. Either the script must stop launching when a saved coordinator tab exists and let Orca restore it, or it must resume a known session by name or id through a path `orca agent launch` does not offer today. No option was verified; this is the main design question.

### F2 (High): a fixed 600 second wait does not match when Orca restores tabs

- After the restart of 2026-12-13T20:25:28Z the Orca daemon logged `automatic-work-paused`, reason `unclean_host_death` (`/home/coder/.config/orca/logs/daemon.log` line 10570). Nothing came back inside the wait, and the script launched at 20:40:02Z (daemon.log line 10577).
- Old coordinator tabs then came back at 22:41, 01:53 and 16:39 (13 terminals in about one second on 2026-12-14T16:39:14, with no Orca startup event; evidence `wave1_6-branch-B.md`). Orca keeps resume records for saved tabs until they are closed (Orca CLI guide, quoted in `tier1-observation.md` O9), but when it replays them is not documented. UNVERIFIED.
- The script's own comment (lines 16-20) assumes Orca reopens the old tab within the wait. That assumption fails after an unclean host death.

### F3 (High): the session count is blind and never acted on

- `live_sessions()` (line 65) counts every connected Claude terminal in the Coordinator worktree. It cannot tell a coordinator from an automation session, a claim tab or a resumed old tab.
- More than one session only logs `WARN n connected Claude sessions ... close the extras by hand` (line 125). The log shows the count at 22 on 2026-12-14T16:40 and 18 at 21:20, dropping to 1 only when a person closed them.
- WORKER-CONTRACT.md lets the coordinator close another terminal only under its closure clause (recorded handle, idle on two reads); nothing there covers duplicate coordinator tabs. Any automatic reduction to one session needs a new rule written first, and closing tabs is destructive, so the owner must approve it.

### F4 (Medium here, High where the job is enabled): the ask-net automation starts a new session per run

- `src/superclaude/cli/asks/net.py:44` creates the job with `--fresh-session`. The live row reads `reuseSession: false`, `workspaceMode: existing`, `workspaceId` = the IronClaude Coordinator worktree, `rrule */5 * * * *`, `precheck: superclaude asks relay --check` (120 s), `extraAgentArgs: --model sonnet`. Each run that passes the precheck opens a new Claude terminal in the Coordinator worktree, and `live_sessions()` counts it.
- The precheck is not in the issue text. It exits 1 only when a complete scan found nothing; it exits 0 when coverage is unknown or the scan failed (WORKER-CONTRACT.md ask safety net section; `docs/user-guide/cli-groups.md` line 123). So a failing scan keeps the job running every 5 minutes. That would match the "every 5 minutes" symptom on the other workspace; this is an inference, since that workspace could not be read.
- On this host the job is `enabled: false` today. `lastRunAt` and `updatedAt` both read 2026-12-13T20:26:28Z, one minute after the restart; the job's missed-run policy is `run_once_within_grace` (720 minutes). `docs/developer-guide/sweep-engine.md` lines 157-158 say it is "installed and switched off" until cutover step 2 (FU-7, line 149), after which the relay runs from the host tick with no Claude session at all. Who switched it off, and when, is not known.
- Orca already has the owner's wanted behaviour: `orca automations create --help` offers `--reuse-session` ("submit later runs to the previous live automation session"). `net.py` chooses the opposite flag.

### F5 (High): ownership of all worktrees and consolidation under one Run have no mechanism

- WORKER-CONTRACT.md (lines 99-104 on origin/integration) fixes one Run per project and the rebind after a restart (`run-current`, then `run-use`). Line 442 gives the coordinator ownership of watcher-claimed issues only. No rule or code puts every worktree under the coordinator's Run.
- `orca orchestration --help` has no verb that attaches an existing worktree or its agent to a Run. Workers join a Run only through `worker-start`. A precedent exists: Run `run_194a4f5c4a71` ("COORD-IronClaude: take over the agents in issue-468, issue-766 and issue-891 via handoff", owner go 2026-11-30). Orca lists 40 IronClaude worktrees today and 6 non-coordinator IronClaude worktrees have a connected Claude terminal; how many are under the Run is not known.
- A search of `src/superclaude/cli`, `core` and `skills/sc-coordinator-protocol` for consolidation or takeover code found none.

### F6 (Medium): the Run lookup depends on an exact name that two projects do not follow

- `asks/relay.py` (`_names_project`, `discover_project_run`) finds the project Run by the objective prefix `COORD-<RepoName>`, case-sensitive. In `orchestration run-list`, the IronClaude and IronOrca Runs follow it; the Ironbrain and Ironeye Runs read "Standing Ironbrain ..." and "Standing Ironeye ...", so the lookup finds none for them. A restart-time "find my Run and rebind" step cannot rely on this for every project. The list showed exactly 100 Runs, so it may be cut at a limit; this was not checked.
- The live terminal title in the Coordinator worktree is `COORD-Ironclaude-2`, not `COORD-IronClaude`. Why the case and the `-2` differ is not known; issue 925 (open) is about COORD naming in ccsession-orca. The script's "another coordinator" title test (lines 73-74) is case-sensitive, so this title would not match it.

### F7 (Low): silent fail-open paths in the script

- A `mkdir -p` failure at line 131 skips the wait with no log line; a null terminal title makes the jq test at lines 73-74 fail with an unstamped error (seen in the log at lines 862 and 2025); the launch result (with the new terminal handle) is discarded on success (line 156). These hide the cause of a duplicate. See `wave1_6-branch-A.md`.
- Newly seen today: the script fails every run for the project `orchestrator-sandbox` (log 14:50:02Z and 14:55:02Z: Coordinator worktree is on `refs/heads/ironbelly/Coordinator`, "Orca renamed it"), so it exits 1 each run. Not part of this issue, but a fix to the script has to keep that exit code meaningful.

### F8 (Medium): the cross-repository boundary is real

- `git grep coordinator-ensure origin/integration -- src` finds nothing: the script lives only in the Coder repo (template `templates/VSCode-AIDev02/image/bin/coordinator-ensure`, same hash as the installed file per `tier1-observation.md` O3). The only references in this repo are design documents under `docs/designs/`. The owner's "one branch" needs either the decision logic moved into a `superclaude` verb that the Coder script calls, or a paired Coder change.

## Recommendations

1. Settle the resume mechanism first (F1, F2): a short experiment, run once with the owner's go, that restarts a disposable workspace and records when Orca replays saved coordinator tabs and whether `ccsession-orca` reopens them. The result decides between "script waits for Orca" and "script resumes by id".
2. Change `net.py` to `--reuse-session` (F4), or finish cutover step 2 so no Claude session is involved, and make a failed scan skip and report instead of run. Add a test under `tests/asks/` that pins the flag.
3. Move the "is a coordinator already there" decision into a `superclaude` verb with a clear answer (one connected coordinator, a saved coordinator tab, none), so IronClaude and Coder share one rule (F3, F8). Give the 600 second wait a reason that matches F2.
4. Write the ownership and consolidation rule into WORKER-CONTRACT.md only after the owner says which actions count: which worktrees are adopted, and which duplicate tabs may be closed (F5). Closing duplicate tabs is destructive and needs the owner's approval.
5. Turn the owner's acceptance test into a live check on the owner's workspace (restart; the Coordinator session 2471fb62 is resumed; one coordinator terminal; every worktree under its Run) and keep a read-only script that prints those facts, so the result is evidence and not a recollection.
6. Keep Coder issues 516, 531 and 552 as sub-issues as the owner ordered; their live state could not be read from here (outside this repository).
