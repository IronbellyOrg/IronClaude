# Issue 753: activation evidence for `approver_roles`

Status: DONE 2026-12-08 for all four configs (switched 16:56 to 17:00 UTC). The text below up to "Results" is the plan as written before the switch; "Results" holds what was observed. The block described in "Why it waits" was cleared at 16:56 UTC, when the coordinator updated the installed binary to a build of origin/integration (commit dfe699cfd).

## Authority

- Owner answer: "753 - yes", typed 2026-12-08, relayed by COORD-IronClaude (a coordinator relay counts as a confirmation channel).
- Coordinator order of 2026-12-08: switch IronClaude first, run `check-config` and `status` after each, roll back any config that is not healthy, wait for the installed binary first.

## Why it waits (observed 2026-12-08 16:43 UTC)

- The watcher cron runs `/usr/local/bin/superclaude` (symlink to `/opt/uv/tools/superclaude/bin/superclaude`, version 6.1.0, installed 2026-12-06), every minute.
- That build has no `check-config --roles` option and rejects the key. A temp copy of the IronClaude config with `approver_roles` on gave `config_invalid: unknown configuration key: approver_roles`, exit 2.
- So a switch now would fail every cycle. Setup doc section 3.4 step 1 (install the code on the host first) applies.
- The install is root-owned and reaches workspaces only through the Coder template release. PR 1229 (integration to master) merged on 2026-12-08 and is the input for that release. The coordinator is asking the owner about the update.

## Steps, once the installed binary has PR 1167

Run from any directory. `<P>` is each of `IronClaude`, `Coder`, `IronOrca`, `orchestrator-sandbox`, in that order; finish and check one before starting the next. Use the installed binary (`/usr/local/bin/superclaude`), not `uv run`.

1. Gate: `superclaude issue-watch check-config --roles --config ~/.config/superclaude/issue-watch.d/<P>.json`. It must exit 0 and print `approver_roles_read: readable (<n> holders)`. Anything else: stop, do not edit that config, report to the coordinator.
2. Back up and set the key (mode 600, nothing else changed):

   ```bash
   cd ~/.config/superclaude/issue-watch.d
   cp -p <P>.json <P>.json.bak-20261208
   (umask 077; jq '.approver_roles = "on"' <P>.json > <P>.json.new) && mv <P>.json.new <P>.json
   ```

3. Check: `superclaude issue-watch check-config --config ~/.config/superclaude/issue-watch.d/<P>.json` must exit 0 and print `approver_roles: on` and `approver_roles_read: readable`.
4. Status: `superclaude issue-watch status` (for this project) must show no `approver roles unreadable` line and `approver_roles_warning` null in `--json`. After one cron minute, look at the newest `cycle` line in the audit log: no `approver_roles_unreadable` warning, no `config_invalid`.
5. Healthy: record the outputs under "Results" below and report to the coordinator. Not healthy: roll back that config at once (below) and tell the coordinator.

Expected effect from the read-only report of 2026-12-08 (`.dev/issues/753/artifacts/transition-report-20261208.md`): nobody loses authority in any of the four; on IronClaude one maintainer (id 363222915, BrunoCG-IB) gains it.

## Rollback (remove the one key)

Remove the key `approver_roles` from each config. Do not set it to `"off"`: that is enough for the current build only, and the older build of the build rollback below rejects the key whatever its value. This is paste-able as written (tested on copies of the four configs on 2026-12-08: it prints `false`, `configuration is valid` and `approver_roles: off` for each). It rewrites each file in place, mode 600, and changes nothing else:

```bash
cd ~/.config/superclaude/issue-watch.d
for P in IronClaude Coder IronOrca orchestrator-sandbox; do
  (umask 077; jq 'del(.approver_roles)' "$P.json" > "$P.json.new") && mv "$P.json.new" "$P.json"
  jq 'has("approver_roles")' "$P.json"                                # must print false
  superclaude issue-watch check-config --config "$PWD/$P.json"        # exit 0, approver_roles: off
done
```

To roll back one config only, set `P` to its name and run the three lines of the loop body. Restoring `"$P.json.bak-20261208"` over `"$P.json"` (`cp -p`) also works, because the backup has no `approver_roles` key. The next cycle gives the earlier answers; no code is removed.

## Results

Binary used: `/usr/local/bin/superclaude` (version string 6.1.0; `check-config --help` lists `--roles`). Gate run first on all four with `--roles`: all `readable`, same numbers as the transition report.

| Config | Gate (step 1) | Switched (UTC) | check-config (step 3) | status (step 4) | Live cron cycle after the switch | Healthy |
|---|---|---|---|---|---|---|
| IronClaude | readable (4 holders), 1 gains (363222915), 0 lose | 16:56 | exit 0, `approver_roles: on`, readable (4 holders) | healthy: yes, `approver_roles_warning` null | `cycle_complete` exit 0 at 16:57:11 | yes |
| Coder | readable (2 holders), 0 gain, 0 lose | 16:58 | exit 0, `approver_roles: on`, readable (2 holders) | healthy: yes, warning null | `cycle_complete` exit 0 at 16:59:09 | yes |
| IronOrca | readable (2 holders), 0 gain, 0 lose | 16:59 | exit 0, `approver_roles: on`, readable (2 holders) | healthy: yes, warning null | `cycle_complete` exit 0 at 17:00:23 | yes |
| orchestrator-sandbox | readable (2 holders), 0 gain, 0 lose | 17:00 | exit 0, `approver_roles: on`, readable (2 holders) | healthy: no, "last completed cycle age: never" (same output with the pre-switch backup config) | none: the dispatcher skips it with `not_enabled` | n/a, not run by cron |

- For each config the audit log had no `approver_roles_unreadable` and no `config_invalid` line in the lines read after the switch.
- Each config was backed up as `<P>.json.bak-20261208` (mode 600); only the key `approver_roles` differs from its backup.
- `orchestrator-sandbox` has never run a cycle, so its `status` exit 1 is not caused by the switch; the rule is set there but nothing exercises it until the project is enabled.
- Not checked: that a demoted person stops approving within one cycle (needs a real role change, gate U-6), and large rosters (gates U-8, U-9).
- No rollback was needed. Rollback of a config: the loop in "Rollback (remove the one key)" above.
- Rollback of the build, from the coordinator. **Precondition: first run the whole loop in "Rollback (remove the one key)" above, and check that each `has("approver_roles")` line printed `false`.** Setting it to `"off"` is not enough: the pinned commit `e20e8cce6` (integration, 2026-11-26) has no `approver_roles` key in `cycle.py`, so that build rejects the key whatever its value, with `config_invalid` (the same failure as in "Why it waits"), and every watcher cycle on a config that still has the key would fail. Only then run: `sudo env UV_TOOL_DIR=/opt/uv/tools UV_TOOL_BIN_DIR=/usr/local/bin uv tool install --force --python /usr/bin/python3 "git+https://github.com/IronbellyOrg/IronClaude.git@e20e8cce6d4ed41657556467783f4ffee71f3171"`.
