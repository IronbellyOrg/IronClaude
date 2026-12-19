# Tier 1 observation (captured 2026-12-10T13:53Z-13:58Z, same-shell, read-only, run site = workspace aidev02)

Every block below is copied from a command run in this session. Arm: the single workspace (no matrix).

## O1. Memory now (cmd: free -m; cat /sys/fs/cgroup/memory.{max,events,current,peak}; /proc/vmstat; /proc/pressure/memory) at 13:53:19Z

```
Mem: total 107995  used 11929  free 59994  buff/cache 37141  available 96066   (MB)
Swap: 5284 total, 0 used
memory.max: max
memory.events: low 0 high 0 max 0 oom 0 oom_kill 0 oom_group_kill 0
memory.current: 29114503168   memory.peak: 29882634240   (container start 02:03Z)
/proc/vmstat: oom_kill 0, pswpin 0, pswpout 0, allocstall_* 0
/proc/pressure/memory: some avg10=0.00 avg60=0.00 avg300=0.00; full avg300=0.00
load average: 2.24 2.11 1.82 on 28 CPUs
```

## O2. Balloon device (cmd: ls /sys/bus/virtio/drivers/virtio_balloon; cat /sys/bus/virtio/devices/*/device)

```
virtio_balloon driver directory has no bound device; devices present: 0x0003 console, 0x0001 net, 0x0008 scsi x3 (no 0x0005 balloon)
virtio driver dir timestamp: Dec 10 00:41 (VM boot after the balloon change)
```

## O3. Orca daemon startups and shutdowns (cmd: jq on /home/coder/.config/orca/logs/daemon.log, events startup/shutdown)

```
2026-11-27T23:04 startup  (no shutdown logged before next startup)
2026-11-30T16:25 startup  (no shutdown logged before next startup)
2026-12-01T18:13 startup  (no shutdown logged before next startup)
2026-12-05T20:17 startup ; 2026-12-06T20:29 shutdown
2026-12-07T06:41 startup  (no shutdown logged before next startup)
2026-12-09T07:04 startup ; 2026-12-09T20:48 shutdown SIGTERM
2026-12-09T20:49 startup ; 2026-12-09T22:05 shutdown SIGTERM
2026-12-09T22:21 startup ; 2026-12-10T00:39 shutdown SIGTERM
2026-12-10T02:03 startup (current)
```

## O4. Orca Chromium GPU child killed with signal 9 (cmd: jq crash.breadcrumb over main.trace.ndjson.6 .. main.trace.ndjson)

```
process_gone_suppressed GPU killed exitCode 9 at:
10-27 18:28, 10-27 18:31, 11-09 03:09, 11-09 13:58, 11-13 19:45, 11-13 19:47, 11-19 02:00,
11-24 11:33, 11-24 11:36, 11-24 11:45, 11-24 11:46 (plus renderer_recovery_reload_exhausted killed 9 at 11-24 11:45 and 18:09),
11-25 04:30, 04:32, 04:54, 12-02 18:46, 12-04 21:12,
12-08 05:15, 05:49, 06:01, 12-09 15:26, 15:48, 15:49, 21:50, 21:55
None after 12-10 02:03.
```

GPU process now: pid 775 oom_score_adj=200 oom_score=800; other Orca and Claude processes oom_score_adj=0 oom_score 666-669 (cmd: cat /proc/<pid>/oom_score_adj, oom_score).

## O5. Orca daemon process-growth-level not ok, per day (cmd: jq on daemon.log)

```
11-09 2, 11-13 2, 11-19 5, 11-24 13, 11-25 7, 11-26 1, 12-02 4, 12-03 18, 12-04 1, 12-08 9, 12-09 24, 12-10 1 (at 00:05, before the VM change)
```

## O6. Orca git command latency per hour (cmd: jq on main.trace.ndjson, name=git.exec, durationMs)

```
typical quiet hour Dec 4-9: avg 40-60 ms
12-09 15: n=30 then no trace lines at all 16:00-20:00 (main process silent 4 h; daemon silent after 16:32 until SIGTERM 20:48)
12-09 21: n=412 avgMs=956 maxMs=109610 fail=57 ; git worktree list took 90287, 109610, 105974 ms at 21:47:45, 21:49:17, 21:51:13
daemon: shell-ready-timeout (bash not ready in 15 s) at 12-09 21:52:38 and 21:53:25
12-10 03..13 (after the VM change): avg 15-20 ms, maxQ <= 28
```

## O7. Release and image timing

```
origin/master first-parent: e20e8cce6 2026-11-26T19:49 -> 4f60416f0 2026-12-08T11:42-05:00 (#1229) -> 51f0c9a13 2026-12-08T13:13-05:00 (#1248)  [7.0 lands on master 2026-12-08 16:42Z-18:13Z]
/opt/Orca binary mtime 2026-11-26 (version 1.4.245-aidev02); /opt/Orca and /opt/codegraph dirs Dec 9 22:06-22:08 (image rebuilt during the 22:05-22:21 restart)
installed CLI: /usr/local/bin/superclaude reports version 6.1.0
```

## O8. New recurring load: Orca automation "ironclaude-ask-net" (cmd: orca automations list/runs --json)

```
createdAt 1796852634148 = 2026-12-09T21:43:54Z ; rrule */5 * * * * ; reuseSession false ; workspace IronClaude/Coordinator
precheck: superclaude asks relay --check (timeout 120 s); extraAgentArgs --model sonnet
runNumber 174 at 13:55Z Dec 10 ; last 100 runs: precheckResult.exitCode 0 in 100/100, status completed
manual `superclaude asks relay --check` at 13:57Z: exit=0
```

Orca daemon session-created in worktrees/IronClaude/Coordinator per day: 12-01 26, 12-02 4, 12-03 4, 12-04 6, 12-07 6, 12-08 1, 12-09 24, 12-10 152.
Each run is a fresh Claude Code process (`--name Coordinator-run-superclaude-asks-relay-<time>`) plus its MCP children; at 13:58Z five such relay processes were alive (03:41, 13:41, 13:46, 13:51, 13:56 starts).
coordinator-ensure.log 13:50:02Z and 13:55:02Z: "IronClaude: WARN 5 connected Claude sessions in the Coordinator worktree; none started, close the extras by hand".

## O9. Process memory by type at 13:55Z (cmd: ps -eo rss,comm,args grouped)

```
claude n=11 5247 MB ; codegraph serve/other n=19 2432 MB ; codegraph watchdog (node -e) n=18 945 MB ; orca-ide n=11 1026 MB
```

## O10. Long-standing background jobs (crontab -l; ~/.aidev/logs)

```
* * * * *   superclaude issue-watch run-all (flock)      ; */5 coordinator-ensure ; */30 superclaude sweep ledger
codegraph-sweep resident loop (log since 2026-11-05, so not new in 7.0)
```

## O11. Which precheck branch returns 0 (cmd: `superclaude sweep run` x2, the same sweep the precheck calls; 14:02Z-14:04Z)

```
run 1: rc=0, 40 s wall time; ask_coverage present; ask_coverage.complete=false; report contains "Ask coverage unknown" (grep -c = 1)
run 2: ask_coverage keys [complete, unknown_rows, unscanned_sources]; unknown_rows=249 (all transcript:<uuid> rows); asks=2
```

So check() returns 0 through `not complete` (src/superclaude/cli/asks/relay.py:214, via coverage_unknown at relay.py:70-73), on every run, independent of whether any ask is waiting.

## O12. Relay session lifetime (cmd: jq pairing session-created/session-killed for IronClaude/Coordinator since 02:03Z)

```
paired=141 avgLifetime=922 s min=730 s max=925 s  -> 3-4 relay Claude sessions alive at any time
long-lived Coordinator sessions (Coder, IronOrca, Ironeye, Ironbrain), subtree RSS 695-1066 MB each (ps, partial run before timeout)
```

## O13. The Dec 9 4-hour Orca silence was an Orca hang, not a frozen host (cmd: grep ~/.aidev/logs/coordinator-ensure.log{,.1} and codegraph-sweep.log, 2026-12-09T15-22)

```
coordinator-ensure lines per hour: 15h 52, 16h 12, 17h 12, 18h 12, 19h 12, 20h 25 (cron kept firing every 5 min)
2026-12-09T16:01:02Z .. 20:4xZ: "coordinator-ensure: Orca runtime not reachable; skipped" every 5 minutes
codegraph-sweep heartbeat on time each hour 16:09, 17:10, 18:11, 19:11, 20:12
```

So after the GPU kills at 15:26-15:49 the container stayed alive and responsive, while the Orca runtime stopped answering until the SIGTERM restart at 20:48.

## O14. Orca reachability since 2026-12-02 (cmd: grep "Orca runtime not reachable" ~/.aidev/logs/coordinator-ensure.log{.1,}; .1 starts 2026-12-02T20:05Z)

```
2026-12-09: 63 lines (16:01Z-20:4xZ and 21:xx-22:05Z)
every other day 2026-12-02 .. 2026-12-10: 0 lines (a check every 5 minutes)
last: 2026-12-09T22:05:14Z
```

## O15. The unknown-coverage rows are mostly the relay job's own sessions (cmd: `superclaude sweep run` at ~14:14Z, unknown_rows mapped to ~/.claude/projects/*/<uuid>.jsonl; grep -l "asks relay --send"; stat -c %s)

```
unknown_rows: 250
by project folder: IronClaude worktrees 206, not found on disk 44
of those, transcripts containing the relay prompt "asks relay --send": 179
relay transcript size (179 files): min 791253 B, median 813722 B, max 81483866 B  (all larger than the 262144 B tail the sweep reads)
```

Code read (src/superclaude/cli/sweep/probes.py): line 114 `TRANSCRIPT_TAIL = 256 * 1024`; lines 975-977 read only the last 256 KiB of a larger file; line 947 `ask_coverage_unknown=readable and not complete and not saw_reply`.
So each relay session (about 800 KB, no human reply) becomes a new "coverage unknown" row, which keeps the precheck at exit 0, which starts the next relay session.

## O16. Age and origin of the unknown rows (cmd: `superclaude sweep run` at ~14:17Z; each unknown uuid located under ~/.claude/projects/*/<uuid>.jsonl, mtime vs now, relay prompt in the first 400 KB)

```
unknown=251 found=251 fresh6h=76 fresh6h_relay=76 fresh6h_nonrelay=0
```

Every unknown row active in the last 6 hours (the sweep's default window) is a relay session of the ask-net job itself; no other session holds the gate open. The prompt record sits at the start of each ~800 KB transcript, outside the 256 KiB tail the sweep reads, so no human reply is seen (probes.py:947).

## Behaviour definitions

Row 1 (behaviour-definitions.md): Chromium's zygote host raises oom_score_adj on child processes so the kernel OOM killer picks them first (fetched via Tavily: github.com/chromium/chromium content/browser/zygote_host/zygote_host_impl_linux.cc `AdjustRendererOOMScore`; bugzilla.redhat.com 581256 "We are adjusting oom_adj to make the renderer processes more likely to be killed"). That any specific kill on Dec 8-9 was an OOM kill remains unobserved (D1).

## Owner correction (2026-12-10 ~14:17Z, relayed through the resumed Tier 1 agent)

Memory ballooning on this VM was ON until the 2026-12-10 change, not "always off" as the original issue text read.
