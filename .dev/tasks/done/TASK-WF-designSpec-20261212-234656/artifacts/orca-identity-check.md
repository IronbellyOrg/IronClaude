# Orca identity comparison (issue 1330, task 12)

- Date (UTC): 2026-12-13T00:40:21Z
- Host: Linux 6.8.0-155-generic (a Coder workspace)
- Orca version: 1.4.245-aidev02.5fa1a6608658
- Identity variables set in this session (names only, values never recorded): ORCA_TERMINAL_HANDLE 
- Run ids are shortened to their first 8 characters.

## The four read-only run-current calls

### 1. from / with the identity of this session

```
No Run is bound to this terminal.
exit=0
```

### 2. from the checkout with the identity of this session

```
No Run is bound to this terminal.
exit=0
```

### 3. from / without identity (env -u ORCA_TERMINAL_HANDLE -u ORCA_AGENT_SESSION_ID -u ORCA_CLI_CWD)

```
Could not determine the sender terminal for this orchestration command. Pass --from with your own terminal's handle — another pane's handle would act on its mailbox — or run the command inside a live Orca terminal with ORCA_TERMINAL_HANDLE set.
exit=1
```

### 4. from the checkout without identity (same env -u)

```
Could not determine the sender terminal for this orchestration command. Pass --from with your own terminal's handle — another pane's handle would act on its mailbox — or run the command inside a live Orca terminal with ORCA_TERMINAL_HANDLE set.
exit=1
```

## The identity-free engine tick

Command: `env -u ORCA_TERMINAL_HANDLE -u ORCA_AGENT_SESSION_ID -u ORCA_CLI_CWD XDG_STATE_HOME=/tmp/sc1330-t12/state SUPERCLAUDE_RUN_LEDGER=/tmp/sc1330-t12/run-ledger.json uv run superclaude engine tick --root <checkout>`

```
{"modules": [{"duration_s": 41.0, "name": "sweep", "reason_code": null, "status": "success"}], "root": "/home/coder/workspaces/worktrees/IronClaude/issue-1330", "schema_version": 1, "status": "ran"}
exit=0
```

Folders written by that tick: engine state under `/tmp/sc1330-t12/state` (temporary); the report and `latest.json` under the checkout's gitignored `.dev/sweeps/`. Ledger file used: `/tmp/sc1330-t12/run-ledger.json` (written for this check, no Runs). The real state folder and the real Run ledger were not touched.

## Result

- Match with identity: calls 1 and 2 gave the same answer from `/` and from the checkout ("No Run is bound to this terminal."), but no Run was bound to this terminal, so a match of Run ids was not established.
- Without identity: calls 3 and 4 both failed with exit 1 ("Could not determine the sender terminal ..."). On this Orca version the CLI does not guess a terminal from the folder once `ORCA_TERMINAL_HANDLE` is gone (this session sets no `ORCA_AGENT_SESSION_ID`), so the folder guess the design feared was not reproduced here. The guard of Task 10 stays as a safeguard for a terminal or version where the guess applies; a failed `run-current` also ends in the same Run-ledger branch.
- The identity-free tick ran: status `ran`, the sweep module `success` in 41 s. Line 3 of its report (`.dev/sweeps/20261213-004022-sweep.md`, gitignored) reads "Run ids from the Run ledger built 2026-12-13T00:00:00Z", so the sweep took the ledger fallback.
- Side effect found: the tick's history trim removed four old reports under `.dev/sweeps/` that are tracked in git (names starting `20261117-` and `20261121-`). They were restored with `git restore -- .dev/sweeps`, so the working tree and this change do not delete them. A later tick on a checkout with tracked reports will do the same, which is outside the scope of issue 1330.
- No secret, token or identity value is recorded in this file (variable names only).
