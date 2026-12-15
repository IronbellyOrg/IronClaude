# Peer coordinator discovery check (PCC-D)

Grounding: 2026-12-11 UTC, branch ironbelly/issue-1091, commit 8ba750f63; read the naming logic of `/usr/local/bin/coordinator-ensure` (host path) as text and ran the two read-only Orca listings three times, at least 5 minutes apart.

| Field | Value |
|---|---|
| Check id | PCC-D |
| Acceptance criterion | REQ-1091001 |
| Latest record | PCC-D-R1 |
| Status | inconclusive |
| Index | docs/designs/peer-coordinator-checks.md |

## Question

Which coordinator names are live, and which listing command is reliable?

- D1. Which name patterns mark a project coordinator today?
- D2. Which coordinator-named sessions are live at the time of the check, in this project and in any other project?
- D3. Which listing command or commands are reliable?

### PCC-D-R1 record of 2026-12-11

- Date: 2026-12-11 13:15 to 13:27 UTC
- Executor: worker (a session started by the issue claim script at launch level full; no personal name)
- Reason for this record: first record
- Environment: Orca version 1.4.245-aidev02.5fa1a6608658; mtime of ~/.claude/WORKER-CONTRACT.md not visible (a Bash text that names that path is blocked by the launch-level guard; the real-prompt check reads the file with the Read tool); mtime of /usr/local/bin/coordinator-ensure 2026-12-09 22:19:34 UTC (host path); git commit of WORKER-CONTRACT.md ecea0ba3a (`src/superclaude/core/WORKER-CONTRACT.md`, last commit touching it in this worktree); executor session mode bypassPermissions (the session-context line of the prompt hook shows `mode=bypassPermissions`)
- Method: (1) Read `/usr/local/bin/coordinator-ensure` as text with the Read tool and recorded the naming and selection logic at lines 58-77 and the comments at lines 22 and 24. (2) Read rows R9, R10 and R17 of `docs/designs/issue-watcher-zero-setup-coder-handoff.md`. (3) Re-read the guard allow list at `src/superclaude/hooks/scripts/launch-level-guard.sh` lines 623-634 before relying on it. (4) Ran `orca --version`, `orca worktree list --help` and `orca terminal list --help`; both help texts describe a listing ("List Orca-managed worktrees", "List live Orca-managed terminals") and neither names a write option, which is the read-only confirmation. (5) Took three samples (spec choice: three), each with `orca worktree list --json` and `orca terminal list --json` as plain commands (no glob character, no pipe), the raw output of each command redirected to its own temporary file under `/tmp` (six files, outside the repository). Those files held the rows of every project; they were deleted with `rm -f` at about 13:28 UTC, after the reduced rows were saved, and none was kept. The plan Constraints say that rows and names of other projects are never copied into a file, so this short-lived copy deviates from that wording; it is disclosed here, and a re-check reads the command output directly and writes no such file. (6) Reduced each sample by reading it with `jq` filters: this project's matching rows in full and, for every other project, only counts per name pattern. (7) Called the `ListAgents` tool once. (8) Scored each sample on the four criteria of the spec.
- Action ledger: files read: `/usr/local/bin/coordinator-ensure` (host path), `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (rows R9, R10, R17), `src/superclaude/hooks/scripts/launch-level-guard.sh` (lines 618-635); commands run: `orca --version`, `orca worktree list --help`, `orca terminal list --help`, `orca worktree list --json` (3 times), `orca terminal list --json` (3 times), `jq` over the temporary files, `date -u` before and after each pair of listings, `sleep` run twice in the background as the wait between samples, `rm -f` on the six temporary files, `stat -c %y /usr/local/bin/coordinator-ensure`, `git log -1`, `git rev-parse`; tool called: `ListAgents` (once); no earlier record of this check exists.

#### Operations not performed

No session or coordinator was started and no message was sent. `/usr/local/bin/coordinator-ensure` was read as text and neither run nor sourced. No `orca agent launch`, `orca worktree create`, `orca repo list`, or any `orca` send command was run. `orca terminal read`, `orca terminal show` and `orca worktree show` were not run on any row. No other project's terminal or worktree was read. No `Cron*` or `Schedule*` tool was used; the wait between samples was a background command that only waits. No `SendMessage`, `orca orchestration send` or `ask`, or `orca terminal send` was called. No `claude` or `ccsession-orca` command was run. There was no contact with SuperClaude upstream and no `git fetch`. No file under `src/`, `plugins/`, `tests/` or `.claude/` was edited. The raw listing output was not saved in the repository; it passed through six temporary files outside it, described in the Method and in Limits.

#### Sources

| Source id | Path or tool | Anchor (heading or name) | Line | Read at (UTC) | Source kind | Coverage |
|---|---|---|---|---|---|---|
| S1 | `/usr/local/bin/coordinator-ensure` (host path) | `ensure_repo()` and `coord_row()` | 58-77 | 2026-12-11 13:14 | code read | the name tests of the script: worktree displayName `ORCH-<name>` or `COORD-<name>`, a connected Claude terminal whose title contains either string, and the own worktree `Coordinator` |
| S2 | `/usr/local/bin/coordinator-ensure` (host path) | comment "Session name: COORD-<Repo>" | 22 | 2026-12-11 13:14 | code read | the session is asked to rename itself `COORD-<Repo>`; a comment, not an inspected state |
| S3 | `/usr/local/bin/coordinator-ensure` (host path) | comment "Runs from cron every 5 minutes" | 24 | 2026-12-11 13:14 | code read | the 5-minute cron interval used for the sample spacing; a script comment, not an inspected schedule |
| S4 | `/usr/local/bin/coordinator-ensure` (host path) | `live_sessions()` | 65 | 2026-12-11 13:14 | code read | the test for a live terminal: `agentIdentity == "claude"` and `connected == true` |
| S5 | `docs/designs/issue-watcher-zero-setup-coder-handoff.md` | table rows R9, R10, R17 | 11-13 | 2026-12-11 13:14 | code read | target name `Coordinator` worktree at `/home/coder/workspaces/worktrees/<repo>/Coordinator`, session named `COORD-<RepoName>` |
| S6 | `src/superclaude/hooks/scripts/launch-level-guard.sh` | allow list of read-only `orca` forms (`worktree list`, `terminal list` among them) | 623-634 | 2026-12-11 13:15 | code read | which `orca` forms a launch-level-bound session may run |
| S7 | `orca worktree list --help` and `orca terminal list --help` | usage lines "List Orca-managed worktrees" and "List live Orca-managed terminals" | none | 2026-12-11 13:15 | live capture | both commands are listings; the help names no write option |
| S8 | `orca worktree list --json` | three samples (table below) | none | 2026-12-11 13:15 to 13:26 | live capture | worktree rows of every project on this host |
| S9 | `orca terminal list --json` | three samples (table below) | none | 2026-12-11 13:15 to 13:26 | live capture | terminal rows of every project on this host |
| S10 | `ListAgents` tool | one call, about 13:19 | none | 2026-12-11 13:19 | live capture | names and states of the peer sessions, with no project field |

Quoted source text of S1 (the script's own tests; the two `jq` programs read the listings):

```text
[.result.worktrees[] | select(.repoId == $id and (.displayName == "Coordinator" or (.path | endswith("/Coordinator"))))] | first // empty
[.result.worktrees[] | select(.repoId == $id and (.displayName == $o or .displayName == $c))] | first | .path // empty
[.result.terminals[] | select((.worktreeId | startswith($id + "::")) and .agentIdentity == "claude" and .connected == true and (.title | (contains($o) or contains($c))))] | first | .worktreePath // empty
```

Samples (the times are the start of each pair of listings; both commands of every pair exited 0 and returned `.ok` true, `truncated` false):

| Sample | UTC time | Worktree rows (this project, other projects) | Terminal rows (this project, other projects) | This project's matching rows | Other projects, counts only |
|---|---|---|---|---|---|
| 1 | 2026-12-11 13:15:32 | 34 (24, 10) | 23 (19, 4) | 1 worktree `Coordinator` and 3 live terminals in it | worktree: 4 named `Coordinator`, 4 with a path ending `/Coordinator`, 0 named `ORCH-` or `COORD-`; terminal: 4 rows, all in a `Coordinator` worktree and all live, 0 titles with `ORCH-` or `COORD-` |
| 2 | 2026-12-11 13:20:55 | 34 (24, 10) | 23 (19, 4) | the same row set as sample 1 | the same counts as sample 1 |
| 3 | 2026-12-11 13:26:10 | 35 (25, 10) | 24 (20, 4) | the same row set as sample 1 | the same counts as sample 1 |

The spacing is 5 min 23 s between samples 1 and 2 and 5 min 15 s between samples 2 and 3. The row set changed between samples 2 and 3 by one worktree row and one terminal row of this project (not a coordinator row); that is recorded as a finding of the listing, not as a failure.

This project's matching rows, identical in all three samples:

| Listing | Field | Value |
|---|---|---|
| worktree | displayName, path, branch | `Coordinator`, `/home/coder/workspaces/worktrees/IronClaude/Coordinator`, `refs/heads/Coordinator` |
| terminal 1 | title, connected, agentIdentity | `Coordinator-run-superclaude-asks-relay-1210-034123-7ec7 · Claude Code`, true, `claude` |
| terminal 2 | title, connected, agentIdentity | `Claude Code`, true, `claude` |
| terminal 3 | title, connected, agentIdentity | `Coordinator-1211-003523-7578 · Claude Code`, true, `claude` |

All three terminals sit in the worktree path `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. Of this project's terminal rows, none was disconnected in any sample (19 of 19, 19 of 19, 20 of 20 had `connected` true).

The `ListAgents` call listed 19 peer sessions: 7 named `Coordinator-<time>-<hex>` (two of them equal this project's terminal titles above, without the suffix ` · Claude Code`), 11 named `issue-<n>-...`, 1 named `IronClaude-<time>-<hex>`, and none named `ORCH-` or `COORD-`. The output shows a name, a state (idle, busy or shell) and a start time, and no project or worktree.

Criteria per listing, scored on each sample on its own (the same result in all three):

| Criterion | `orca worktree list --json` | `orca terminal list --json` |
|---|---|---|
| (i) exits 0, `.ok` true, shows this project's coordinator row | met (the `Coordinator` worktree row) | met by location (3 live terminals in the `Coordinator` worktree); no row matches by title |
| (ii) ties the row to this project by worktree path | met (`repoId` and `path`) | met (`worktreeId` prefix and `worktreePath`) |
| (iii) separates connected from disconnected | not met (no connected field on any worktree row) | met by field only: every row carries `connected`; no disconnected row existed, so the separation was not exercised |
| (iv) the two listings agree | met (the worktree path equals the terminals' `worktreePath`) | met |

#### Findings

| Finding id | Sub-question | Answer | Class | Source ids |
|---|---|---|---|---|
| PCC-D-R1-F1 | D1 | The script marks a project coordinator by a worktree displayName `ORCH-<name>` or `COORD-<name>`, or a connected Claude terminal whose title contains either string, and treats a worktree named `Coordinator` (displayName or a path ending `/Coordinator`) as the project's own coordinator worktree; the session is asked to rename itself `COORD-<Repo>`. Today this project's coordinator worktree is named `Coordinator` and none of its three live sessions has `ORCH-` or `COORD-` in its title, so the title test matches none of them. | documented | S1, S2, S5 |
| PCC-D-R1-F2 | D2 | By the script's own name tests no coordinator-named session is live, in this project or in any other project, in any of the three samples (0 worktree names, 0 terminal titles; `ListAgents` shows no `ORCH-` or `COORD-` name). By location, this project has one `Coordinator` worktree with 3 live Claude terminals in all three samples, and the other projects together have 4 `Coordinator` worktrees with 4 live terminals (counts only). Partial: the requirement "a coordinator-named live row seen in at least two of the three samples" is not met by name, and "no peer present" is a limit, not an answer. | observed | S1, S4, S8, S9, S10 |
| PCC-D-R1-F3 | D3 | `orca terminal list --json` meets criteria (i) to (iv) in every sample when the coordinator is found by worktree path, with (iii) met by field only; `orca worktree list --json` fails (iii) in every sample. Discovery by title fails: the title test of the script returns no row although 3 sessions are live in the coordinator worktree. `ListAgents` carries no project field, so it ties a name to this project only by equal terminal title. Reliability across cron runs is not shown (three samples in 11 minutes). | observed | S3, S7, S8, S9, S10 |

False-match examples for D3: none of this project's rows matches the script's `contains` title test, so there is no row that matches loosely and fails an exact test. The opposite case was observed: three live sessions in the coordinator worktree that the title test would miss (titles `Claude Code` and `Coordinator-<time>-<hex> · Claude Code`).

#### Result

The documented name patterns are `ORCH-<name>`, `COORD-<name>` and a `Coordinator` worktree. The running coordinator of this project is found today only by its worktree (`Coordinator`, path ending `/Coordinator`), not by a name the script tests. The terminal listing separates live sessions by its `connected` and `agentIdentity` fields and agrees with the worktree listing on the path in all three samples. By the script's own definition (live row with `ORCH-` or `COORD-` in the title or worktree name), no coordinator-named session is live, so D2 stays partial. Derived from the script's logic, not from a log: with 3 connected Claude sessions in one `Coordinator` worktree, the script would take its warning branch at line 125 (`WARN 3 connected Claude sessions`); this record did not read the script's log.

#### Limits

- L1 (D2, D3): each sample is a snapshot; a peer coordinator that is not present now says nothing about reliability for a peer that appears later. Reliability across cron runs is not shown: three samples in about 11 minutes, with the 5-minute interval taken from a script comment (S3), not from an inspected schedule.
- (D3): criterion (iii) was met by field only; no disconnected row existed in any sample, so a disconnected row's handling was not observed.
- (D2): name matching by title depends on a session renaming itself; the three sessions here did not, so the title test is not exercised by a real match.
- (D3): `ListAgents` output has a name, a state and a start time only; the mapping of a name to a project was possible only for the two names that equal a terminal title of this project.
- (D2, D3): the listings cover the `local` host only (`hostScope` lists `local`, none omitted); other projects appear only as counts, and no row of another project was read.
- (D3): the first attempt to take sample 1 was blocked by the launch-level guard because my command text held the characters `$?`, which the guard reads as a glob. The block message read: "Blocked: starting or messaging another agent or session (claude, ccsession, orca, SendMessage, /sc:issue, a remote subagent, a workflow, a remote trigger) or typing into a terminal (tmux, screen, xdotool)." I rewrote the command without glob characters and it ran; the listings themselves were not blocked, and the block did not change any result.
- (D2, D3): the full listings of every project were written to six temporary files under `/tmp` for about 13 minutes (13:15 to about 13:28 UTC) and deleted; the plan Constraints say rows and names of other projects are never copied into a file, so this is a deviation of the method, not of the record: no row of another project is in this file or in the saved reduced samples. A re-check reads the command output directly.
- (D1): the script is host text owned by the Coder template; the installed copy was read, and whether the Coder repository copy is the same is open question Q5 of the requirements.

#### Status

inconclusive. Partial finding: PCC-D-R1-F2 (no coordinator-named live session by the script's own tests; "no peer present" is a limit, not an answer). A later record could answer it when a live session with `ORCH-` or `COORD-` in its title or worktree name appears in at least two of three samples, or when the owner accepts the `Coordinator` worktree with live Claude terminals as the definition of a live coordinator.

#### Follow-up

- If a rule names a discovery command, the evidence supports `orca terminal list --json` matched by worktree path, not title matching (not decided here).
- The `COORD-<Repo>` rename that the launch prompt asks for did not take effect for the running sessions (not decided here).

#### Deferred probes

Written as text only, not run in issue 1091 and not a condition of `answered`. A person, through the coordinator and on a typed go in chat, repeats the two listings of this record at the 5-minute cadence for a longer period (spec choice: 12 samples) and, once, with one own-project session disconnected on purpose, to observe criterion (iii) and the behaviour across cron runs. The probe uses own-project sessions only, sends nothing, and records the reduced rows verbatim.

#### Re-check commands

```bash
orca --version                        # 1.4.245-aidev02.5fa1a6608658
orca worktree list --help             # "List Orca-managed worktrees"
orca terminal list --help             # "List live Orca-managed terminals"
orca worktree list --json             # sample 1: exit 0, ok true, 34 rows
orca terminal list --json             # sample 1: exit 0, ok true, 23 rows
stat -c %y /usr/local/bin/coordinator-ensure   # 2026-12-09 22:19:34 UTC
```

#### Amendments

none
