# Pass 2 (reverse order) scoring

Source claims checked: WORKER-CONTRACT.md:102, 109, 111, 290; probes.py:49-60, 124-132, 214-216, 397-407; dispatch.py:152-171; sweep/commands.py:267-278. All matched the specs that cited them.

## Variant 3 (haiku-backend)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | MET | Cron, state schema, send argv, WC-16 replacement text, test list all present |
| C2 | MET | "A crash after send acceptance but before state replacement can duplicate delivery" |
| C3 | MET | "Require `--run`; unbound lookup otherwise fails"; binary paths, precreated 0700 dir |
| C4 | MET | Test list plus "require verification before enabling cron" gates |
| C5 | NOT MET | No out-of-scope section; only "Keep sweep's read allowlist unchanged" |
| K1 | MET | probes.py:49-60 and 214-216, dispatch.py:152-171, WC:109 all match |
| K2 | NOT MET | Body carries `report_path` while S9 fires on status naming a report path; no line-109 edit text |
| K3 | MET | "pending", "baseline", "event_id" used consistently |
| K4 | MET | "calls the existing publisher only on change" matches "no new report" stance |
| K5 | MET | "Local `orchestration send --help` verified these flags" |
| T1 | MET | Boundary, cron, state, retry, wake, ops, tests, unverified |
| T2 | MET | Uniform `##` sections |
| T3 | MET | State, fingerprint, wake, operations in separate sections |
| T4 | NOT MET | No tables; few cross-references |
| T5 | MET | Boundary, schema, wording, tests, UNVERIFIED list |
| L1 | MET | "promise at-least-once delivery, idempotent handling, not exactly-once" |
| L2 | MET | Exact cron line, argv, 4 MiB cap, 10 s timeout |
| L3 | MET | Each section has a single stated purpose |
| L4 | NOT MET | "S9", "WC-6/WC-10" used undefined |
| L5 | MET | UNVERIFIED gates before enabling cron; live scratch-Run test |
| R1 | MET | "orphan report", "duplicate delivery", "A→B→A suppressed" with impact |
| R2 | MET | Pending retry, event identity, quota fail-visible |
| R3 | MET | "Retry an existing pending event before collecting another observation" |
| R4 | MET | "Orca outage records degradation and retains pending until recovery" |
| R5 | MET | `last_error` field; fake-seam tests then live acceptance |
| E1 | MET | "oversized (>4 MiB)", "Missing state initializes", 200-report quota |
| E2 | MET | Distinct cron/state locks; pending vs baseline promotion |
| E3 | MET | "malformed, oversized, wrong-version or mismatched state fails closed" |
| E4 | MET | "Five minutes exceeds the current 90-second probe budget" |
| E5 | MET | Overlap truncating tick.log before flock declines |

## Variant 2 (opus-analyzer)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | MET | Scheduler, state, wake, WC-16 and line-109 wording, tests |
| C2 | MET | "If the send fails, the state stays unchanged... sends again" |
| C3 | MET | "`--run` is mandatory"; ORCA_CLI_COMMAND for cron PATH |
| C4 | MET | Nine numbered tests plus gates |
| C5 | MET | "Out of scope. Taking `heartbeat` out of `--types`..." |
| K1 | MET | probes.py:397-407, 214-216, 49-60; WC:102, 109, 290 verified |
| K2 | MET | "must never contain a file path or the word 'complete'" (S9 rule) |
| K3 | MET | "coord-watch", "digest", "wake_seq" consistent |
| K4 | MET | "The watcher publishes no report" consistent throughout |
| K5 | MET | Excluded-field table cites classify.py:305-309, 322-325 |
| T1 | MET | Root cause, scheduler, comparison, state, wake, cost, wording |
| T2 | MET | Numbered sections 1-10 |
| T3 | MET | State, wake, residual cost, contract wording separated |
| T4 | MET | Tables for turn sources, exclusions, cost, risks |
| T5 | MET | Root cause, risks, tests, UNVERIFIED sections |
| L1 | MET | "wake only when seen on 2 ticks in a row" |
| L2 | MET | Full cron line, JSON state shape, send template |
| L3 | MET | "Cost that remains, and what to do about it" |
| L4 | NOT MET | "S0 to S9 deadlines" never defined |
| L5 | MET | "**Owner decision:** the memory is an owner order" |
| R1 | MET | Risk table with six risks |
| R2 | MET | "Make it the first implementation step: one live send" |
| R3 | MET | "Lost wake (at-least-once delivery)" recovery path |
| R4 | MET | "Orca runtime cannot be reached from the cron environment" |
| R5 | MET | Coordinator `stat`s `last_tick_at`; >15 min falls back |
| E1 | MET | "First tick (no state file)... wake only if waiting lists not empty" |
| E2 | MET | "`run` does not match the Run being watched" check |
| E3 | MET | "The lock is held: exit 0, `collect` never called" |
| E4 | MET | "12 per hour down to 1"; 2-tick unknown guard; 15-min stale |
| E5 | MET | Long timeout vs dead watcher "staleness fallback" |

## Variant 1 (opus-architect)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | MET | Module layout, cron, state, wake argv, WC-16/109/111 wording, tests |
| C2 | MET | "Lost-wake recovery (at least once)" three steps |
| C3 | MET | "Cron has no PATH... must set `ORCA_CLI_COMMAND`" |
| C4 | MET | Four test files plus gates and boundary tests |
| C5 | MET | "the re-arm is out of scope (issue-body.md:34)" |
| K1 | MET | probes.py:49-60, 130, 214-216; dispatch.py:152-171 match |
| K2 | MET | Subject/payload carry no report path; "never an ack, a completion" |
| K3 | MET | "facts", "baseline", "wake" consistent |
| K4 | MET | State-outside-checkout deviation flagged openly, not contradicted |
| K5 | MET | "All of these keys are listed in report.py:619-695" |
| T1 | MET | Scheduler, modules, state, wake, contract, risks, tests |
| T2 | MET | Numbered sections 1-8 |
| T3 | MET | Module table with one writer, one process-starter |
| T4 | MET | Module table, risk table, cross-references |
| T5 | MET | Boundaries, UNVERIFIED, risks, tests |
| L1 | MET | "A tick sends at most one wake" |
| L2 | MET | Exact argv, cron line, JSON state, WAKE_RULES kinds |
| L3 | MET | Sections each name a role |
| L4 | NOT MET | "A3", "Q4", "S9" used without definition |
| L5 | MET | UNVERIFIED items include owner choice on crontab hook |
| R1 | MET | Six-row risk table |
| R2 | MET | "The `last_tick.at` age check on every wait timeout" |
| R3 | MET | Resend once, then `unconfirmed: true` |
| R4 | MET | Schema-version gate; send-failure path |
| R5 | MET | `coord-watch status`; boundary and AST tests |
| E1 | MET | "at most 20" changes; first-tick silent baseline |
| E2 | MET | decisions_seen vs pending vs baseline interplay |
| E3 | MET | "unsupported sweep schema <n>" exit 1; run-id exit 2 |
| E4 | MET | "within 15 minutes... resends once"; 2-tick debounce |
| E5 | MET | "confirmation by report file can be a false positive" manual sweep |

## Totals

| Dimension (max) | V3 | V2 | V1 |
|---|---|---|---|
| Completeness (5) | 4 | 5 | 5 |
| Correctness (5) | 4 | 5 | 5 |
| Structure (5) | 4 | 5 | 5 |
| Clarity (5) | 4 | 4 | 4 |
| Risk coverage (5) | 5 | 5 | 5 |
| Invariant/edge (5) | 5 | 5 | 5 |
| **Total (30)** | **26** | **29** | **29** |
