# Diagnosability tasklist

discriminator-required: yes (the kernel OOM-kill record for the pre-fix crashes is absent from every captured output)
round: 1 of 3 (counter key Coordinator:aidev02-workspace-orca)
re-run permitted: unknown
capability-verdict: viable (host-side reads exist; they need owner access to the VM root shell or the Proxmox host)

## Emitter search

emitters-found: 2 (VM kernel log; Proxmox host task log / VM config)
already-read-files: 4 (daemon.log, main.trace.ndjson.*, /proc/vmstat, /sys/fs/cgroup/memory.events)
candidate exclusions: container dmesg (empty, no permission); /proc/vmstat oom_kill (reset by the 2026-12-10 VM reboot)
usable-capture-routes: 2 (owner-run, read-only, outside this container)

## Discriminator rows

| id | run site | read-only command | value-if-OOM-cause-true | value-if-false | status |
|---|---|---|---|---|---|
| D1 | VM root shell (not the Coder container) | `journalctl -k --since "2026-12-08" --until "2026-12-10 00:45" \| grep -iE "out of memory\|oom-kill\|Killed process"` | lines at about 2026-12-09 15:26, 15:48, 21:50, 21:55 naming orca-ide (GPU) or claude | no OOM lines at those times | pending: owner access |
| D2 | Proxmox host | the host's memory/balloon history for this VM on 2026-12-08/09 (RRD graphs or `pvesh get /nodes/<node>/qemu/<vmid>/rrddata --timeframe week`), plus host memory use by other VMs | guest memory squeezed well below its assigned size during the failure windows | guest kept close to its assigned size throughout | pending: owner access (revised 14:19Z: owner says ballooning was on until the Dec 10 change, so the config alone no longer discriminates) |
| D3 (control) | this workspace | `jq -c 'select(.name=="crash.breadcrumb")' /home/coder/.config/orca/logs/main.trace.ndjson` after 24-48 h | no new GPU killed/9 breadcrumbs with balloon off | new kills with balloon off (memory not the only cause) | pending: time |

## Fix candidate

Proposal only (needs the owner's go; WORKER-CONTRACT.md:155 makes the job owner-controlled): disable the ironclaude-ask-net automation, or change the precheck so unknown coverage that persists does not start a session every run. Verification: Orca daemon.log shows at most a few IronClaude/Coordinator session-created events per hour. Rollback: re-enable the automation (`orca automations edit` / `superclaude asks install-net` with the owner's go).

## Hard Constraints

No task targets Orca or IronClaude production source; all rows are reads at the VM, host or log level.

## Patch-round counter

/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/diagnosability-rounds.json, key Coordinator / aidev02-workspace-orca = 1
