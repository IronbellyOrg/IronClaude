# DRAFT (not posted). New body for IronbellyOrg/Coder#545, replacing the current one

Title (new): Run ledger schedule for the coordinator sweep: rebuild it on a timer and register its hook

## What was tried

The coordinator's `/sc:sweep` needs Orca Run ids and fails with `no Run bound: pass --run <id>`. The fix is a Run ledger that lists only the Runs with live work, rebuilt by a deterministic script. The script, the sweep change and the hook file are built in IronClaude: `<IronClaude issue link, filled in when filed>`. This issue holds only the part that belongs to the Coder workspace.

Why it is a Coder job: on a workspace the crontab is "managed: rewritten on every boot" (entries `aidev02-issue-watch`, `aidev02-log-rotate`, `aidev02-coordinator-ensure`), so an entry added by hand is lost on the next boot. IronClaude code also reaches workspaces only through a Coder template release.

Measurements that motivated it (2026-11-26): a sweep with 1 Run took 3.5 s, with 5 recent Runs 17 s and with all 62 Runs 48.6 s (a 3,666-line report); Orca has no Run delete and no open or settled status on a Run. The full measurements are in the IronClaude issue.

## Relevant files and links

- The managed crontab source in the Coder template (the `aidev02-*` entries); to be located.
- Where the template registers Claude Code hooks in the workspace settings, if it does; to be located (UNVERIFIED).
- IronClaude companion issue: `<link>`.

## Done when

- The managed boot-time crontab has one new entry that runs the ledger rebuild every 30 minutes under `flock` (same pattern as `aidev02-issue-watch`), with its log in the rotated log set, and the entry survives a reboot.
- If the template registers hooks, the `run-create` and `worker-start` hook from IronClaude is registered there; if it does not, that is written down.
- The entry only runs after the IronClaude release that contains the script has reached the template.
- Checked on a workspace after boot: the ledger file exists and its "built at" time moves.

## Who it is for

The owner (ironbelly), through the issue watcher and a worker agent. Complexity: Simple. Blocked by the IronClaude issue's release.
