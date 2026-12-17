# Backend variant: durable change notifications

## Boundary and verified corrections

Add a **proposed** `superclaude coordinator-watch tick` command outside the sweep package. It imports collection/classification, compares observations, and calls the existing publisher only on change. Keep sweep’s read allowlist unchanged: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py:49-60` contains no send. Sending is an explicit, narrowly permitted exception to the issue’s otherwise read-only requirement; it necessarily changes Orca’s mailbox.

The brief’s no-new-report criterion is stronger than the issue’s no-coordinator-output criterion. Adopt it. Existing `sweep run` always publishes, so do not shell out to it (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/commands.py:267-278`). Publication uses a temporary file plus **hard link**, not rename (`:153-208` in that same absolute file). State replacement below uses rename instead.

## Cron and environment contract

Proposed deployment example, not installed by this specification. Replace `run_000000000001` with the existing coordinator Run; never create or discover a replacement automatically.

```cron
SHELL=/bin/sh
HOME=/home/coder
PATH=/home/coder/.local/bin:/usr/local/bin:/usr/bin:/bin
XDG_STATE_HOME=/home/coder/.local/state
ORCA_CLI_COMMAND=/home/coder/.local/bin/orca-ide
*/5 * * * * /usr/bin/flock -n /home/coder/.local/state/superclaude/coordinator-watch/run_000000000001/cron.lock /usr/bin/timeout -k 5s 120s /usr/local/bin/superclaude coordinator-watch tick --root /home/coder/workspaces/worktrees/IronClaude/Coordinator --run run_000000000001 >/home/coder/.local/state/superclaude/coordinator-watch/run_000000000001/tick.log 2>&1
```

Binary locations were verified with `command -v`. Deployment must precreate the private directory. The new command/flags are a proposed API, not existing functionality. Successful unchanged ticks emit nothing. Errors emit at most 4 KiB; truncating redirection bounds the log, retaining only the last tick. An overlapping invocation can truncate that diagnostic before `flock` declines; authoritative error state therefore belongs in JSON, not this log. Do not enable cron mail for routine success.

The environment override is supported by `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py:214-216`. The overlap model follows `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/dispatch.py:449-451`.

## State schema and integrity

Use `/home/coder/.local/state/superclaude/coordinator-watch/<run-id>/state.json`. Require all fields, reject unknown fields:

```text
schema_version: integer, exactly 1
root: canonical absolute string
run_id: string matching run_[0-9a-f]{12}
sequence: nonnegative integer
baseline: null | canonical observation object
pending: null | {event_id:string, fingerprint:64-hex-string,
                observation:object, report_path:absolute-string,
                created_at:UTC-string, attempts:nonnegative-integer}
last_success_at: null | UTC-string
last_error: null | {stage:string, code:string, at:UTC-string}
```

Hold a separate `state.lock` across read, collection, publication, send and replacement, including direct invocations. Open without following symlinks; use nonblocking exclusive `fcntl.flock`, like `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/dispatch.py:152-171`. Distinct cron/state locks avoid self-deadlock.

Directories are mode 0700; state/temp/lock files 0600. Serialize to an exclusively created same-directory temporary file, flush, fsync, close, `os.replace`, then fsync the directory. Never lock the replaceable JSON inode. Validate root/Run identity before use. Missing state initializes; malformed, oversized (>4 MiB), wrong-version or mismatched state fails closed without overwriting or sending. Preserve it for explicit operator recovery. Permission errors also fail closed.

## Fingerprint and retry semantics

SHA-256 canonical JSON: sorted keys, compact separators, sorted set-like arrays. Include scope, row identity/class/waiting-kind/rule/policy, waiting sets, Orca availability, source name/coverage/normalized failure category, bound/truncation flags, and existing collected contract path/status/question/reason/report/artifact/command values. Include dispatch status/outcome from the collected observations. Exclude timestamps, ages, prose evidence, transcript activity times, report locations, and watcher-generated output. Do not hash broad dirty-worktree flags that the watcher’s own reports can change.

The public JSON fields and volatile ages/evidence are verified at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/report.py:619-694`. Contract/dispatch additions reuse already-collected data, not new probes. Mere age changes do not notify; classification transitions do. This is sampled state, not an event journal: changes that reverse between ticks can be missed.

On healthy startup, store the baseline silently unless waiting sets are nonempty; initial degradation also notifies. Thereafter:

1. Retry an existing pending event before collecting another observation. Never overwrite it.
2. On a difference, publish once, increment sequence, and atomically persist pending before sending. Event identity combines Run, sequence and fingerprint, so A→B→A is not incorrectly suppressed.
3. On confirmed send success, atomically promote pending observation to baseline and clear pending. Failed/ambiguous sends retain the same event identity and report for next tick.

A crash after publication but before persistence can leave an orphan report. A crash after send acceptance but before state replacement can duplicate delivery. Local state and Orca cannot commit atomically: promise **at-least-once delivery, idempotent handling**, not exactly-once sends. Coordinator run notes retain processed event IDs before mailbox acknowledgement. Replayed IDs do not repeat actions; failed handling is not marked complete.

## Wake API

Execute argv directly, never interpolate a shell command:

```sh
/home/coder/.local/bin/orca-ide orchestration send --to "run:${RUN_ID}" --type status --subject "coordinator-watch.v1:${EVENT_ID}" --body "${BODY_JSON}" --json
```

Body fields: `schema_version:1`, `kind:"sweep_changed"`, `event_id`, `run_id`, `root`, `fingerprint`, `observed_at`, `report_path`, and sorted `changed_keys`. No worker completion/outcome fields. Local `orchestration send --help` verified these flags, `status`, and explicit Run addressing for unbound senders; it exposes no idempotency-key flag.

Bound send timeout: 10 seconds. Nonzero exit, timeout, unavailable binary, or invalid success receipt keeps pending. Never fall back to terminal typing. Observer `status` must be recognized before worker S9 handling: current status/report-path behavior is at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:109`.

## Operations and contract replacement

Five minutes exceeds the current 90-second probe budget, but that is not a hard whole-process bound (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py:124-132`). The outer timeout handles overruns; locks skip overlaps. Orca outage records degradation and retains pending until recovery. Require `--run`; unbound lookup otherwise fails (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py:397-407`). Never consume/ack mailbox messages externally; ordinary new mail already belongs to the coordinator wait.

State stays one baseline and one pending event per Run. Retired Run directories require explicit operator removal. Reports remain immutable; impose a proposed 200-report/50-MiB watcher quota, then fail visibly without advancing baseline. Do not silently delete evidence. Operators archive explicitly; retries reuse reports.

Replace WC-16’s scheduling sentences with:

> The coordinator re-arms every expired Orca wait and retains the liveness supervision pass, heartbeat records and timed escalation duties. A model-free external observer collects and classifies the added sweep read every five minutes. Unchanged observations produce no notification or report. On a new observer event, the coordinator reads its local report, handles it once by event ID, records the result before acknowledgement, and acts only under existing WC-6/WC-10 rules. A timeout alone does not run `/sc:sweep` or print an unchanged summary. Manual `/sc:sweep` remains available. The observer recommends nothing; absence is never death. All other WC-16 escalation and admission obligations remain unchanged.

Update “Liveness supervision” to distinguish that retained pass from external observation. These are explicitly separate today (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:111,290`). Timeout turns may still cost tokens; this design removes scheduled empty sweep turns, not the required wait re-arm.

## Tests and UNVERIFIED gates

Test unchanged/reordered/age-only observations; first waiting appearance, recurrence and recovery; self-output exclusion; lock contention; corrupt/version/identity rejection; symlink escapes; every crash boundary; ambiguous send replay and receiver deduplication; quota exhaustion; unavailable Orca; explicit Run validation; write confinement; and unchanged sweep read allowlist. Use fake send/probe seams, then a separately authorized live scratch-Run acceptance test.

**UNVERIFIED:** headless cron can reach Orca and wake the existing waiter; successful-send JSON receipt shape/durability; coordinator run-note crash-safe deduplication; required runtime socket/authentication environment beyond the variables above; installed package containing the proposed command; actual runtime/volume and suitability of proposed caps. These require verification before enabling cron. No live sends, installation, tests or scheduling were performed for this specification.
