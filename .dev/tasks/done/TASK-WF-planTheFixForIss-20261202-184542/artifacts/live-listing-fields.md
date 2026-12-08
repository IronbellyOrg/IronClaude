# Live listing fields (Task 2)

Status: **not run**. Every row below says `not run` for the live count, with the reason. Nothing in this file is a live measurement.

## Why it was not run

The session that executes this plan was started by `/sc:issue --claim` at level `full --submit`. Its launch-level guard blocked the first command that named the `orca` CLI ("starting or messaging another agent or session (claude, ccsession, orca, ...)"), before any listing ran. The guard does not tell a read-only listing from a launch. Going around it (a script or another wrapper that calls the CLI) would defeat the launch level, so the five commands were not run and no `--issue` or `--pr` flag was passed anywhere.

## What each listing is expected to carry (from the accuracy check, not re-measured)

Source: `.dev/issues/1094/accuracy-check.md` (rows 2 to 6) and the issue body. These are claims, marked unverified here.

| Listing | Command to run later (read-only) | Field to decide "own project" | Reliability | Own rows | Foreign rows |
|---|---|---|---|---|---|
| inbox | `orca orchestration inbox --json` with a small limit | `run_id` on each message (issue claims it is present; not re-inspected) | unverified | not run | not run |
| worktree ps | `orca worktree ps --json` | canonical worktree path under the project's own worktree folder; repo id only as a second check | path: unverified; repo id: known to be stale for the 25 worktrees created before 2026-11-26 (they still carry `github:superclaude-org/superclaude_framework`, per the repository CLAUDE.md) | not run | not run |
| terminal list | `orca terminal list --json` | the terminal's worktree path, same filter as worktree ps; the CLI offers `--worktree` to select one worktree | unverified | not run | not run |
| worker-list | `orca orchestration worker-list --run <the bound Run>` | the `--run` selector itself (live help confirmed `--run` in the accuracy check) | the help text was read live by the accuracy check; no rows listed here | not run | not run |
| run-current | `orca orchestration run-current` | the bound Run id the inbox filter compares against | not run | not run | not run |

## Filter that Task 3 puts in the contract

- Inbox: keep a message only when its `run_id` equals the bound Run (`run-current`).
- Terminals, worktrees and prompt-wait rows: keep a row only when its worktree path is under the project's own worktree folder; the repo id may be used only as a second check and never alone, because of the stale ids above.
- Fallback when a row has no such field or the field cannot be read: the row is treated as foreign and is not read or relayed.

The wording therefore does not depend on the unverified field names: it names the filter by meaning (the bound Run, the project's own worktree folder) and not by a JSON key, so it stays correct if a listing names the field differently.

## To close this gap

A person or the coordinator can run the five commands above from an ordinary session and add the counts here (field names and counts only, no message bodies, no terminal screens). Until then the field names stay unverified.
