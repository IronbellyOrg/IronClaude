# Deep research: a model-free scheduled watcher that wakes a standing LLM agent only on change

Date: 2026-12-04. Depth: deep. Strategy: planning. Status: being written section by section.

Legend. CONFIRMED = I read the cited page in this run. CONFIRMED (secondary) = I read a third-party page, not the project's own page. UNVERIFIED = not found, only a snippet, or my own inference.

## Summary

- Mature monitors notify on change plus a long repeat interval, and keep the "last notified" state in a log that is updated only after a successful send (Alertmanager). CONFIRMED.
- Flapping is damped with two thresholds or N agreeing observations (Nagios, Icinga, `keep_firing_for`). CONFIRMED.
- Kubernetes controllers are level-triggered: recompute from current state, persist status, never trust event history. CONFIRMED (secondary).
- Cron skips missed ticks and has a minimal environment; `flock -n -E`, `timeout -k`, and an external heartbeat cover overlap, hangs and a dead watcher. CONFIRMED.
- Orca: `send`, `check --wait`, and automations with `--precheck` are documented. A send needs a sender identity; a send from a headless process with no bound terminal is UNVERIFIED. A plain `check` from a script consumes the agent's mail.
- Prompt cache TTL is 5 minutes (refreshed on use) or 1 hour; a cold wake costs about 12.5 times a warm one. CONFIRMED.
- Claude Code scheduling (`/loop`, `CronCreate`, `ScheduleWakeup`, `Monitor`) is session-bound, expires after 30 days (7 before v2.1.330) and has no catch-up. CONFIRMED.
- A no-LLM precheck before a paid run is shipped in Orca and recommended for Claude Code (Monitor); other prior art is mostly requests and opinion.

## 1. Edge-triggered vs level-triggered alerting

### Findings

**Alertmanager (grouping and repeat)**

- Defaults: `group_wait` 30s, `group_interval` 5m, `repeat_interval` 4h. CONFIRMED (secondary): grobinson.net and Robust Perception both quote them.
- The flush rule: a new group flushes after `group_wait`, an existing group every `group_interval`. If the alerts changed since the last flush, a notification is sent. If they did not change, one is sent only when more than `repeat_interval` has passed since the last notification. Otherwise the flush is ignored. CONFIRMED (secondary): grobinson.net.
- The dedupe stage, in the project's own HA page: firing set changed means notify; resolved set changed and `send_resolved` means notify; repeat interval elapsed means notify; otherwise skip. CONFIRMED (primary): prometheus.io/docs/alerting/latest/high_availability.
- The state that is persisted is a notification log (nflog), keyed by receiver plus group. The same page lists the pipeline order: dedupe, then "notify and retry intermittent failures", then "update notification log". So the baseline moves only after a successful send. CONFIRMED (primary). The log line `firing_alerts:<number>` in an Alertmanager bug report suggests the entry stores a hash of the firing set (a number, not a list). That the number is a hash is my inference. UNVERIFIED.
- Delivery guarantee: at-least-once, "fail open". In a network partition each side sends, so duplicates are preferred over a missed page. CONFIRMED (primary, same HA page). A bug report shows two replicas both sending after a webhook outage and retries. CONFIRMED (secondary): github.com/prometheus/alertmanager/issues/4108.
- Quantization: users report that a repeat arrives after roughly `group_interval + repeat_interval`, not `repeat_interval`. That fits the flush-tick rule above, because the repeat check only runs at flush ticks. The Stack Overflow report is a user observation, not documentation. UNVERIFIED as a formula.
- Alert identity: one secondary source (DeepWiki) says each alert is hashed from its labels, and Hookdeck advises keying receivers on the alert `fingerprint` and `status`. I did not read the Alertmanager source or API docs, so "labels only, annotations excluded" is UNVERIFIED.

**Prometheus rules (flapping and missing data)**

- `for` holds an alert in "pending" until the condition has held for the whole duration. `keep_firing_for` keeps an alert firing for a set time after the condition was last met, "to prevent situations such as flapping alerts, false resolutions due to lack of data". Without it, an alert deactivates on the first evaluation where the condition is not met. CONFIRMED (primary): prometheus.io/docs/prometheus/latest/configuration/alerting_rules.
- Missing data: use `absent()` as a separate signal for a vanished series, and treat telemetry gaps as their own alert, not as recovery. CONFIRMED (secondary): Prometheus discussion #18186 and danielcosenza.com.

**Nagios and Icinga (flap detection)**

- Nagios stores the last 21 check results, counts state transitions, turns them into a "percent state change" (newest transition weighted about 50 percent more than the oldest), and compares it with two thresholds. Flapping starts when the value reaches the high threshold and stops only when it falls below the low threshold. Between the two, nothing changes. CONFIRMED (primary): assets.nagios.com/downloads/nagioscore/docs/nagioscore/4/en/flapping.html.
- While flapping, normal notifications are suppressed. CONFIRMED (secondary): simplified.guide/nagios/flap-detection-configure shows the status comment Nagios writes.
- Soft and hard states: a non-OK result is SOFT until `max_check_attempts` consecutive checks agree. Only then is it HARD, and problem notifications go out on the HARD change. CONFIRMED (primary): Nagios Core "State Types" page; the "notifications fire only on hard changes" summary is from nagmon.app (secondary).
- Icinga 2 uses the last 20 results, weights 0.8 (oldest) to 1.15 (newest), defaults of 30 percent (high) and 25 percent (low), and sends FlappingStart and FlappingEnd notifications. It makes no soft/hard distinction for flapping. CONFIRMED (primary): icinga.com/docs/icinga-2/latest/doc/08-advanced-topics.

**Kubernetes controllers**

- Controllers are level-triggered. A watch event is a hint that something changed, not the thing to act on. The reconciler re-reads current state, diffs it with desired state and acts. A lost or duplicated event is harmless because the next pass recomputes. A periodic resync is a safety net. CONFIRMED (secondary, several agreeing pages): kbytechnologies.com, devopsbeast.com, golinuxcloud.com, runbook.academy. I did not read kubernetes.io for this; the primary page is UNVERIFIED.
- Common mistake: keeping "already processed" flags in memory. They are lost on restart, so the status must be persisted as observable state. CONFIRMED (secondary): kbytechnologies.com.
- "Changed" vs "same": `metadata.resourceVersion` changes on every write (status and metadata too). `metadata.generation` changes only when `spec` changes. The controller writes `status.observedGeneration` to record the last generation it acted on. If the two differ, there is work to do. CONFIRMED (secondary): Stack Overflow answer and sailor.sh. `GenerationChangedPredicate` exists to filter status-only noise. CONFIRMED (secondary): dev.to operator deep dive.
- Failed work is retried with backoff (controller-runtime default 5 ms doubling to a 1000 s cap). CONFIRMED (secondary): golinuxcloud.com.

### Fingerprint rules (what the sources support)

No single source states a rule for "hash of stable fields, excluding timestamps". The recommendation below is assembled from three patterns and is my synthesis. UNVERIFIED as a published rule.

1. Split identity from state, as Alertmanager does (group key vs content) and as Kubernetes does (object name and uid vs generation).
2. Hash only the fields that mean "a decision or a status changed". Leave out anything that changes on every write or every tick (timestamps, durations, counters, resourceVersion-like values). This is the `generation` vs `resourceVersion` split.
3. Serialize canonically (sorted keys, fixed number format) before hashing, so the same state always yields the same bytes.
4. Keep the set of outstanding decision ids as its own field, so "a decision first becomes outstanding" is a set difference against the baseline and not only a hash mismatch.
5. Add hysteresis on the way back: Nagios and Icinga use two thresholds, Prometheus uses `keep_firing_for`, Nagios uses N consecutive observations before a SOFT state becomes HARD.

### Missing data

- Prometheus: absent data is not recovery. Use `absent()` or target health as a separate rule. CONFIRMED (secondary).
- Kubernetes: a missed event is repaired by the next full read. CONFIRMED (secondary).
- Dead-man's switch: absence of a heartbeat is itself the alert (section 2).

### Sources

- https://prometheus.io/docs/alerting/latest/high_availability
- https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules
- https://www.grobinson.net/group-wait-group-interval-and-repeat-interval-explained.html
- https://robustperception.io/whats-the-difference-between-group_interval-group_wait-and-repeat_interval
- https://github.com/prometheus/alertmanager/issues/4108
- https://assets.nagios.com/downloads/nagioscore/docs/nagioscore/4/en/flapping.html
- https://assets.nagios.com/downloads/nagioscore/docs/nagioscore/4/en/statetypes.html
- https://icinga.com/docs/icinga-2/latest/doc/08-advanced-topics
- https://www.kbytechnologies.com/lexicon/level-triggered-reconciliation
- https://www.golinuxcloud.com/kubernetes-reconcile-loop-explained
- https://stackoverflow.com/questions/47100389/what-is-the-difference-between-a-resourceversion-and-a-generation
- https://github.com/prometheus/prometheus/discussions/18186

### Confidence

High on Alertmanager, Prometheus rules, Nagios and Icinga (primary pages read). Medium on Kubernetes (secondary sources agree, primary not read). Low on the fingerprint recommendation (synthesis).

## 2. Reliability of cron-driven watchers

### Findings

**Overlap protection and run time limits**

- `flock -n` fails at once if the lock is held. The exit status for that case is 1 by default and can be changed with `-E` (0 to 255), which lets logs tell "skipped" from "failed". `-w seconds` waits then gives up. When the command variant runs and succeeds, the exit status is the child's. A lock is dropped when its file descriptor closes, so a crash does not leave a stale lock (unlike a PID file). CONFIRMED (primary): man7.org flock(1). The "no PID files" advice and "without -n or -w, blocked runs pile up in cron" are CONFIRMED (secondary): mironsoft.de, crondrive.com.
- `timeout DURATION cmd` sends TERM when time is up, exits 124 on timeout, and `-k DURATION` adds a KILL if the command is still alive. 137 means KILL. `--foreground` changes how children are handled (children are not timed out). CONFIRMED (primary): man7.org timeout(1).
- A combined cron line seen in practice: `timeout -k 30 900 flock -n <lock> <script>`, logging start and end, writing a `last_success` file. CONFIRMED (secondary): wurk.fun. Whether `timeout` should wrap `flock` or the reverse depends on whether the command forks children; I did not find a source that settles it. UNVERIFIED.

**Cron environment and missed ticks**

- Cron sets `SHELL=/bin/sh`, `LOGNAME` and `HOME` from the account. `PATH` is implementation-defined (`/usr/bin:/bin` on Debian-style cron, inherited on newer versions). Assignments in a crontab are not expanded, so `PATH=$HOME/bin:$PATH` and `~` do not work. Login files such as `.bashrc` are not read; there is no terminal. CONFIRMED (primary for SHELL/LOGNAME/HOME and no expansion: man7.org crontab(5); secondary for the PATH value and the rest: thebackroomtech.com, mywebuniversity.com copy of the man page).
- Sockets and session variables (for example an ssh-agent socket or a user runtime directory) are not inherited from a login session. This follows from "minimal environment", but no source I read states it for sockets. UNVERIFIED. Any CLI that finds its server through a socket or an environment variable must be tested from a cron-like environment: `env -i HOME=$HOME LOGNAME=$USER PATH=/usr/bin:/bin SHELL=/bin/sh <cmd>` is the check used in a secondary source (linuxjunkies.org).
- Cron skips runs missed while the host was down. CONFIRMED (secondary): kindatechnical.com. Anacron exists for hosts that are not always on (linuxblog.io, secondary).

**systemd timers vs cron**

- A timer triggers a service unit (usually `Type=oneshot`), which has a defined environment, journal logging and a visible exit status. CONFIRMED (secondary): servercake.in, kindatechnical.com.
- `Persistent=true` stores the last trigger time on disk and, when the timer is activated again, starts the service once if it would have run while the timer was inactive. It only affects `OnCalendar=` timers. `RandomizedDelaySec=` adds a random delay. CONFIRMED (primary): man7.org and freedesktop.org systemd.timer(5).
- Overlap: a oneshot service already running is not started twice, so no `flock` is needed. CONFIRMED (secondary): mironsoft.de only. UNVERIFIED in primary documentation. `TimeoutStartSec=` bounds a hung run (secondary: kindatechnical.com).

**Dead-man's switch and heartbeat**

- Healthchecks.io: the job sends an HTTP ping when it finishes. If no ping arrives by the expected time plus the grace time, it alerts. This "heartbeat monitoring" is described as a type of dead man's switch. It supports a `start` signal, an explicit fail signal and a request body for output. Grace time should exceed the job's expected duration. CONFIRMED (primary): healthchecks.io/docs/monitoring_cron_jobs.
- Prometheus pattern: an always-firing `Watchdog` alert (`expr: vector(1)`) is routed to an external check, re-sent every `repeat_interval` (5m in the examples) with `send_resolved: false`. Silence at the external service is the failure signal. CONFIRMED (secondary): paulsprogrammingnotes.com, blog.ediri.io. The failure mode of a heartbeat sent to a service that does not expect an interval (a plain push service) is described in a bug report: nothing watches for absence. CONFIRMED (secondary): github.com/Gerrrt/HomeLab/issues/359.
- Simple file variant: touch `last_success` on each good run and have a second job alert when the file is old. CONFIRMED (secondary): wurk.fun.

**Delivery semantics and the baseline**

- Consumer pattern: process first, commit the offset after, gives at-least-once (a crash between the two causes reprocessing, never loss). Commit first gives at-most-once (a crash loses the item). CONFIRMED (secondary): conduktor.io, choicespecs.github.io Kafka notes. Both stress that at-least-once needs an idempotent receiver.
- Alertmanager does the equivalent: update the notification log after the notify step succeeds, retry on failure, and accept duplicates (section 1). CONFIRMED (primary).
- Mapping to the watcher: persist the new baseline only after the send call returns success, and write it atomically. A crash after the send and before the write gives a duplicate wake, not a lost one. This mapping is my inference from the sources above. UNVERIFIED as a published recipe for LLM wakes.
- What counts as "success" matters: Orca's own guide says a send receipt means the mail was stored, not that the agent read it or started work (section 3). So "success" is "stored", and a lost or ignored wake needs a separate re-wake rule.

### Sources

- https://man7.org/linux/man-pages/man1/flock.1.html
- https://man7.org/linux/man-pages/man1/timeout.1.html
- https://man7.org/linux/man-pages/man5/crontab.5.html
- https://www.freedesktop.org/software/systemd/man/systemd.timer.html
- https://man7.org/linux/man-pages/man5/systemd.timer.5.html
- https://healthchecks.io/docs/monitoring_cron_jobs
- https://www.paulsprogrammingnotes.com/2026/07/dead-mans-switch-single-host-monitoring.html
- https://wurk.fun/blog/run-your-ai-agent-on-a-schedule-with-cron-and-know-when-it-fails
- https://www.mironsoft.de/en/blog/linux-cron-jobs-prevent-overlap-flock-locking
- https://kindatechnical.com/linux-administration/scheduling-cron-systemd-timers.html
- https://www.conduktor.io/kafka/delivery-semantics-for-kafka-consumers

### Confidence

High on flock, timeout, crontab environment and systemd `Persistent=` (man pages read). Medium on heartbeat patterns (one primary, several secondary). Low on socket inheritance and on the at-least-once mapping (inference).

## 3. Orca (stablyai) CLI messaging and automations

### Findings

Versions seen: guides at tags v1.4.164, v1.4.192 and v1.4.261, and the `main` branch. Behaviour may differ by version.

**`orca orchestration` messaging**

- Commands: `send` (flags `--to`, `--subject`, `--from`, `--body`, `--type`, `--priority`, `--thread-id`, `--payload`, `--json`), `check` (`--terminal`, `--ack`, `--peek|--all`, `--types`, `--format`, `--wait`, `--timeout-ms`), `reply`, `ask`, `inbox`. CONFIRMED (primary): raw.githubusercontent.com/stablyai/orca/v1.4.192/skill-guides/orchestration.md (read as search snippets and extract fragments).
- `check --wait` is a long poll. A timeout or `{count:0}` is "a checkpoint, not a worker failure". It returns one message at a time. Always pass `--timeout-ms`. CONFIRMED (primary): same guide.
- Address forms for `--to`: a terminal handle, `run:<id>` (a coordinator), `dispatch:<id>` (a supervised worker), `orca_session_id:<id>` (a chat). Sending to `dispatch:<id>` reaches a working worker "when its current turn ends"; a finished worker gets it as a follow-up task. CONFIRMED (primary): orchestration.md (main) and orca-cli.md (main).
- A terminal mailbox is "live terminal-only" and "not durable after that terminal closes". A receipt means the mail was stored, not read. A sleeping terminal agent cannot be messaged. CONFIRMED (primary): orca-cli.md (main).
- `check --peek --format` shows unread mail without consuming it and "never writes to terminal input or remotely wakes another terminal". CONFIRMED (primary): guide v1.4.164.
- Important trap: "Never poll or run watch scripts: a script's plain `check` takes your mail, so it is hidden from you and Orca has nothing to wake you with." A watcher must not call a plain `check` on the agent's mailbox. CONFIRMED (primary): orchestration.md (main).
- Conflicting guidance across versions: the v1.4.192 guide says to use `terminal send` when an existing agent needs a free-form prompt; the `main` guide says to message an agent with Orca mail "never by typing into its terminal". CONFIRMED (primary, both read).
- Sending to an unknown terminal handle was reported as silently accepted (`ok: true`, message unreadable). The report is closed; I did not confirm the fix. CONFIRMED (primary) that the report exists: github.com/stablyai/orca/issues/13363. Current behaviour UNVERIFIED.

**Sends from a process with no bound terminal**

- Sender identity is resolved in this order: explicit `--from` or `--terminal`, then `ORCA_TERMINAL_HANDLE` in the environment (set when Orca spawns a PTY), then the active terminal of the current worktree. CONFIRMED (secondary): grok-wiki.com page on agent orchestration. A bug report quotes the error when none resolves: code `no_active_sender_terminal`, "Pass --from with your own terminal's handle ... or run the command inside a live Orca terminal with ORCA_TERMINAL_HANDLE set". CONFIRMED (primary): github.com/stablyai/orca/issues/25775.
- The guide says to omit `--from` unless impersonating another terminal, and that another pane's handle "would act on its mailbox". So a cron process has no sender unless it is given one.
- Whether a headless process can send with `--from <some valid terminal handle>` and have the message accepted and delivered: not documented anywhere I found. UNVERIFIED. It must be tested.
- Runtime dependence: the `orca` CLI is "a thin, spec-driven remote control for a running Orca runtime" (desktop app or headless `orcad`). With no runtime reachable it fails with `runtime_unavailable`; it may try to start the app (15 s open timeout). CONFIRMED (secondary): zread.ai and grok-wiki.com. How the CLI finds the runtime from a minimal cron environment is UNVERIFIED.
- Headless runtime: `orca serve` runs the runtime without a window, in the foreground, supports `--supervise` and a pairing address. The Linux CLI is called `orca-ide`. A server-only download (orcad plus Node runtime, no GTK/X11) is published for Linux x64 and arm64. CONFIRMED (primary): orca.dev/docs/remote-servers. A GitHub issue notes `terminal create --focus` failed on a headless server with "No renderer window available" (fixed by creating in background). CONFIRMED (primary issue): github.com/stablyai/orca/issues/10333.

**Orca automations with a precheck**

- `orca automations create --trigger <hourly|daily|weekdays|weekly|cron|RRULE> --prompt ... --provider <agent> --repo <r> | --workspace <w> [--precheck "<cmd>"] [--precheck-timeout <s>] [--reuse-session] [--missed-run-grace-minutes <n>] [--disabled]`. CONFIRMED (primary): raw.githubusercontent.com/stablyai/orca/main/docs/site/content/docs/cli/automations.mdx and src/cli/specs/automations.ts.
- Precheck: "runs a shell command only before scheduled runs. Exit code 0 continues; any other exit, error, or timeout skips the run." Default timeout 60 s. Skips show in run history as `skipped_precheck`. "Run now" and `orca automations run` bypass the precheck. CONFIRMED (primary): same page.
- `--reuse-session` (existing-workspace automations only) continues in the previous live terminal; if that terminal is gone, Orca falls back to a fresh session. CONFIRMED (primary).
- Limits: `--prompt` and `--provider` are required, so an automation always starts an agent. A feature request asks for command-only automations and says the only way to run a plain script on a schedule is `--precheck` with a non-zero exit, which fills history with `skipped_precheck` rows. CONFIRMED (primary issue, status of the request not checked): github.com/stablyai/orca/issues/55101. Whether the precheck's output can be passed into the prompt is not documented. UNVERIFIED. Whether schedules fire when no Orca runtime is running: not documented. UNVERIFIED. One third-party note says a precheck avoids the model run "although the host and probe still consume resources" (developer.tenten.co, secondary).
- Fit: an automation is a way to gate a new or reused agent run on a model-free check. It is not a way to send a message to an already-running standing session, except through `--reuse-session` on an existing workspace.

### Sources

- https://raw.githubusercontent.com/stablyai/orca/main/skill-guides/orchestration.md
- https://raw.githubusercontent.com/stablyai/orca/v1.4.192/skill-guides/orchestration.md
- https://raw.githubusercontent.com/stablyai/orca/main/skill-guides/orca-cli.md
- https://raw.githubusercontent.com/stablyai/orca/main/docs/site/content/docs/cli/automations.mdx
- https://github.com/stablyai/orca/blob/5f51ff5e8336eba6271de2b094e8cf4c896a69bb/src/cli/specs/automations.ts
- https://orca.dev/docs/remote-servers
- https://github.com/stablyai/orca/issues/25775
- https://github.com/stablyai/orca/issues/13363
- https://github.com/stablyai/orca/issues/55101
- https://github.com/stablyai/orca/issues/10333
- https://grok-wiki.com/public/docs/stablyai-orca-2036d532bf1c/pages/09-agent-orchestration.md

### Confidence

High on command syntax, `check --wait` semantics, the "do not plain-check" trap and the precheck contract. Medium on headless runtime. Low (UNVERIFIED) on the key question: a send from a headless process with no bound terminal. The evidence says a sender must be named, and nothing says a non-terminal sender is accepted.

## 4. Cost of idle polling for an LLM agent

### Findings

**Anthropic prompt cache**

- Default lifetime is 5 minutes, "refreshed each time the cached content is used". A 1-hour TTL is also offered. There is no way to clear the cache by hand; prefixes expire after a minimum of 5 minutes of inactivity. CONFIRMED (primary): platform.claude.com/docs/en/build-with-claude/prompt-caching.
- Price multipliers on base input: 5-minute write 1.25x, 1-hour write 2x, cache read 0.1x. Exceptions: reads at 0.05x on Opus 5.5 and Sonnet 5.5, 0.025x on Fable and Mythos 5.1/5.2. CONFIRMED (primary): same page.
- The docs say the 1-hour cache suits prompts used less often than every 5 minutes but more often than every hour, and that cache hits are not deducted from rate limits. A 5-minute entry that is read restarts its 5-minute life. Longer-TTL entries must come before shorter ones in one request. CONFIRMED (primary).
- Break-even: a 5-minute write pays for itself after one read, a 1-hour write after two. This is arithmetic from the multipliers (1.25 + 0.1 < 2; 2 + 0.1 + 0.1 < 3). CONFIRMED (secondary, with my check): sandbase.ai and tensormesh.ai.
- Implication of the numbers. A warm turn costs about 0.1x the input price of the whole context. A turn after the cache has gone cold re-writes the whole context at 1.25x (or 2x with the 1-hour TTL), about 12.5 times as much as a warm turn. So a standing session woken every 6 to 60 minutes pays the cold price on every wake, while a session woken every 5 minutes or less stays warm but pays the warm price on every poll. The honest saving is to not wake at all when nothing changed. This reading is my arithmetic. UNVERIFIED as published guidance.
- Whether Claude Code lets the user choose the 1-hour TTL for a session: not found. UNVERIFIED.
- The TTL clock is said to start when the request starts, not when the response ends (tensormesh.ai, secondary). UNVERIFIED in primary docs.

**Claude Code scheduling (public docs)**

- Claude Code itself treats the 5-minute cache as a design constraint: a task written `*/5 * * * *` "isn't delayed. A run exactly five minutes after the last one would start after a five-minute prompt cache had expired, so each run starts 15 seconds sooner." CONFIRMED (primary): code.claude.com/docs/en/scheduled-tasks.
- Session-scoped scheduled tasks (`/loop`, `CronCreate`): fire only while Claude Code is running and idle; the scheduler checks every second and enqueues at low priority; a due prompt waits until the current turn ends; no catch-up for missed fires (a busy session runs it once when idle); `--resume` and `--continue` restore tasks except expired recurring ones, and a restored task does not fire for runs missed while the session was down. CONFIRMED (primary): same page.
- Expiry: recurring tasks expire 30 days after creation, fire one final time, then delete themselves. Before v2.1.330 the limit was 7 days, and tasks created on those versions keep it. CONFIRMED (primary): same page (current text). A secondary page dated 2026-11-22 still showed 7 days, so older write-ups disagree. CONFIRMED (secondary): agentpatterns.ai.
- Jitter: a recurring task starts late by up to half the gap to the next run, at most 30 minutes (except the every-5-minutes case above). CONFIRMED (primary).
- Self-paced `/loop` (no interval): Claude picks a delay between 1 minute and 1 hour after each iteration; the loop is cancelled with the `ScheduleWakeup` tool and `stop: true`; the loop expires 30 days after it starts; it is listed in the scheduled task list. CONFIRMED (primary): same page.
- Limit of 50 tasks per session and cloud scheduled tasks running at most once an hour: CONFIRMED (secondary only): vicoa.ai, matthewswong.com. UNVERIFIED in primary docs. Desktop scheduled tasks run only while the app is open and the machine awake, with one catch-up run for the latest missed time (secondary).
- Durable alternatives named by the docs: cloud scheduled tasks and Desktop scheduled tasks. CONFIRMED (primary).
- `Monitor`: runs a background script and streams each output line back. The docs say this "avoids polling altogether and is often more token-efficient and responsive than re-running a prompt on an interval". The watch ends at its deadline (`timeout_ms`), after which Claude gets one notice; it stops when the session ends or on `TaskStop`; it uses the same permission rules as Bash. In a non-interactive `-p` run the default watch lifetime is 5 minutes. CONFIRMED (primary): code.claude.com/docs/en/scheduled-tasks, tools-reference, headless.
- The `Monitor` tool in this running environment says a monitor expires after its `timeout_ms` (default 300000 ms, at most 30 minutes) and that too many events cause it to be stopped. That text is from the tool description in this session, not a public URL. CONFIRMED (tool schema read), UNVERIFIED in public docs.
- Background shell commands in unattended sessions (`-p`, SDK, CI, cloud) have a time limit: 30 minutes by default, 2 hours at most (v2.1.285 and later). A local interactive terminal session has no limit. CONFIRMED (primary): code.claude.com/docs/en/tools-reference.
- All of `/loop`, `CronCreate`, `ScheduleWakeup` and `Monitor` live inside one session. If the session is closed, or sleeps through the time, they stop or skip. This is why a watcher that must survive a session needs to sit outside it.

### Sources

- https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- https://code.claude.com/docs/en/scheduled-tasks
- https://code.claude.com/docs/en/tools-reference
- https://code.claude.com/docs/en/headless
- https://agentpatterns.ai/tools/claude/session-scheduling
- https://www.tensormesh.ai/learn/anthropic-prompt-caching-pricing
- https://blog.sandbase.ai/anthropic-cache-pricing-5m-1h-explained
- https://vicoa.ai/blog/claude-code-scheduled-tasks

### Confidence

High on TTL, multipliers, expiry, jitter and Monitor behaviour (primary pages read). Medium on the 50-task and cloud one-hour limits (secondary). The cost reading is arithmetic from the multipliers; I did not find a published "how often to wake a standing session" rule.

## 5. Prior art: a no-LLM precheck gating a paid LLM run

### Findings

- **Orca `--precheck` (shipped).** A shell command runs before each scheduled agent run; exit 0 continues, anything else skips and is logged as `skipped_precheck`. This is a direct, documented "check before you wake the model". CONFIRMED (primary): orca automations docs (section 3). Note its failure polarity: an error or timeout also skips, so a broken probe silently suppresses every run. That is fail-closed for waking.
- **Claude Code `Monitor` over polling prompts.** The docs prefer a background script that emits a line only when something happens, over re-running a prompt on an interval, as more token-efficient. CONFIRMED (primary): code.claude.com/docs/en/scheduled-tasks.
- **Request for a pre-run gate in another agent scheduler.** An issue describes a scheduler that runs a full agent turn on every due tick and asks for an optional cheap "pre-run" script that says "skip this tick, nothing changed". CONFIRMED (secondary, a feature request): github.com/MervinPraison/PraisonAI/issues/2234. It shows the gap is common; I did not check whether it was built.
- **Delta gate for scheduled LLM audits.** A design issue in another project proposes a deterministic pre-check so that an unchanged fleet costs zero LLM tokens, with a record of the quiet run, while a weekly and a first run still do the full synthesis, and open actions still force a run. CONFIRMED (secondary, a design issue, not shown to be shipped): github.com/gke-labs/kube-agents/issues/4724. The useful ideas are the forced periodic run and the "pending actions" override.
- **Practitioner pattern.** A forum answer lists a per-run receipt: trigger, input hash, cheap precheck result (changed, no-op, needs model), model tier, spend cap, skip reason, next allowed run; "deterministic pull/diff first; if the data did not materially change, do not call a model"; hard caps per job and per day; emit a skipped-run report when a cap is hit. CONFIRMED (secondary, opinion, one commenter): reddit.com/r/ClaudeAI thread 1u6z7f6. UNVERIFIED as established practice.
- **Spend gate before the call.** Check and reserve the next request's maximum cost before dispatch, so the check sits above the model call. CONFIRMED (secondary): blog.laozhang.ai. For gates that are themselves a cheap model, "fail toward doing the work" when unsure (agenticfabriq.com, secondary). That advice is for model-based gates; a deterministic gate can be exact, but its error path still needs a rule.
- **`claude -p` from cron with ceilings.** One secondary page says a cron job running `claude -p` can be bounded with `--max-turns` and `--max-budget-usd`. CONFIRMED (secondary): vicoa.ai. UNVERIFIED in primary docs.
- **Older, non-LLM analogues** (sections 1 and 2): Alertmanager is a gate in front of a human pager (group, dedupe, inhibit, repeat interval); Kubernetes controllers use a cheap generation compare before doing work; Healthchecks covers the "gate stopped working" case.

### Sources

- https://orca.dev/docs/cli/automations (raw: https://raw.githubusercontent.com/stablyai/orca/main/docs/site/content/docs/cli/automations.mdx)
- https://code.claude.com/docs/en/scheduled-tasks
- https://github.com/MervinPraison/PraisonAI/issues/2234
- https://github.com/gke-labs/kube-agents/issues/4724
- https://www.reddit.com/r/ClaudeAI/comments/1u6z7f6/how_are_you_running_scheduled_llm_workflows
- https://blog.laozhang.ai/en/posts/llm-agent-api-spend-kill-switch
- https://www.agenticfabriq.com/blog/optimizing-agent-cost-latency

### Confidence

High that the pattern exists and is shipped in at least two products (Orca precheck, Claude Code Monitor). Low-to-medium on best-practice details (secondary and opinion sources).

## Implications for design

These follow from the findings above. Each is a design suggestion for a human to decide, not a decision.

1. Compute level-triggered, notify edge-triggered. Rebuild the full state snapshot on every tick (never rely on event history, as Kubernetes controllers do), and wake the agent only when the snapshot's fingerprint differs from the last fingerprint that was delivered, or when a decision id is new to the baseline.
2. Fingerprint only stable fields: canonical JSON of statuses and the set of outstanding decision ids, with timestamps, durations and write counters left out. Keep the identity key separate from the state hash (Alertmanager group key vs content; Kubernetes `generation` vs `resourceVersion`). This is a synthesis; test it against real churn before trusting it.
3. Persist the baseline atomically and move it only after the send returns success. That gives at-least-once delivery, the same choice Alertmanager makes. Put the fingerprint and a sequence number in the wake message so the agent can drop a duplicate.
4. Treat a send receipt as "stored", not "read" (Orca says so). Add a re-wake rule for a decision that stays outstanding, like `repeat_interval` (hours, not minutes), plus a forced periodic wake so a stuck gate cannot hide a problem for long (the pending-actions and weekly-run ideas in the gate prior art).
5. Damp flapping with the tools mature systems use: a minimum gap between wakes (`group_interval`), N consecutive agreeing observations before a change counts (Nagios soft to hard), and a two-threshold or hold-down rule before clearing (`keep_firing_for`, Nagios and Icinga low/high thresholds).
6. Give "could not read state" its own outcome. Do not read it as "no change" or "all clear", do not overwrite the baseline with a partial read, and surface it through the heartbeat. Orca's precheck treats errors as "skip", which is the failure to avoid.
7. Harden the scheduler: absolute paths and a literal `PATH` in the crontab (or a systemd timer with a oneshot service, `Persistent=true` and `TimeoutStartSec=`); `flock -n -E <code>` so a skipped tick is distinguishable from a failure; `timeout -k` around the work; log start and end of every tick. Cron does not catch up missed ticks, so the watcher must recompute from current state each time (which the level-triggered design already does).
8. Run an external dead-man's switch: ping a heartbeat service after the baseline is saved on every completed tick, including ticks with no change, with a grace time longer than the tick interval. Silence then means "watcher stopped".
9. Orca specifics to verify before building on them: (a) whether `orca orchestration send --from <explicit handle> --to <target>` is accepted and delivered from a cron process with no terminal (the evidence shows a sender is required; nothing shows a non-terminal sender works); (b) how the CLI finds the runtime from a minimal cron environment, and what happens when the runtime is down (`runtime_unavailable`: keep the baseline, retry next tick); (c) never use a plain `orchestration check` on the agent's mailbox from a script, because it consumes the agent's mail. A native alternative is `orca automations ... --precheck`, which gates a new or reused session but does not message a running one, and whose schedule dependence on a live Orca runtime is undocumented.
10. Cost: a wake after more than 5 minutes idle pays a full cache rewrite (1.25x of the context, or 2x with a 1-hour TTL) against 0.1x warm, so a session woken every 6 to 60 minutes pays the worst price on every wake. Do the polling outside the model, wake rarely, and batch changes into one wake. Do not use `/loop`, `CronCreate`, `ScheduleWakeup` or `Monitor` as the outside watcher: they live and die with the session, expire after 30 days (7 days on older versions), and do not catch up. `Monitor` is a fair in-session complement for streaming events to an already-awake agent.
