# Invariant Probe (Round 2.5)

Fault-finder: an independent sonnet agent (not an advocate), run after Round 2. It probed the emerging consensus in 6 categories and checked real files and `--help` output. Facts it confirmed: `TRANSCRIPT_TAIL` 256 KiB (probes.py:107), first partial line dropped (probes.py:936-939), `Budget.total_s` 90.0 (probes.py:169); `ledger.locked` takes a flock on the sidecar `run-ledger.lock` (ledger.py:436); `ask --help` says a timeout leaves the question pending; `automations create --help` says a non-zero precheck skips the run and the default `--precheck-timeout` is 60 s; the `--to` guard binds only bound workers (WORKER-CONTRACT.md:61, :69); `launch-prompt.md` waiting lines at 31 and 64 carry no marker; a real 21 MB transcript has single records of about 298 KB, larger than the 256 KiB window; no automation exists today, so no gate of the safety net has been shown to pass.

| ID | Category | Assumption | Status | Severity | Resolution after the debate (Round 2.5b) |
|----|----------|------------|--------|----------|-------------------------------------------|
| INV-001 | interaction_effects | S5 suppression of the poll when a Dispatch has an open question only prevents a double relay | UNADDRESSED | HIGH | see below, filled by Round 2.5b |
| INV-002 | sufficiency_challenge | The fresh automation agent is permitted to send the relay (Bash permission, which verb) | UNADDRESSED | HIGH | see below |
| INV-003 | sufficiency_challenge | The design alone gets every ask to the coordinator or the owner: gates precheck, automation start, send permission, owner reading, coverage | UNADDRESSED | HIGH | see below |
| INV-004 | guard_conditions | Precheck exit 0 versus non-zero cleanly means "something to relay" versus "nothing" (default timeout 60 s against a 90 s sweep budget; lock timeout; PATH) | UNADDRESSED | HIGH | see below |
| INV-005 | collection_boundaries | 256 KiB tail plus a 2 MiB backward read finds the pending ask (single records of about 298 KB exist; a multi-byte character can straddle chunks; 7 or more blobs can exceed 2 MiB) | ADDRESSED (small gaps) | MEDIUM | carry raw bytes across chunks; exhaustion gives "could not determine" |
| INV-006 | count_divergence | 490 planned plus 110 spare with at most 2 retries (two big retries need 140 or more; observer runs are not in the per-case caps; two call counters diverge) | UNADDRESSED | MEDIUM | see below |
| INV-007 | guard_conditions | Marker is a line starting with `DECISION NEEDED:` (a styled `**DECISION NEEDED:**`, list item or heading is missed; an unbalanced fence hides the rest; no false-negative case) | UNADDRESSED | MEDIUM | see below |
| INV-008 | state_variables | A marker ask ends only on a later non-tool_result user record with no injected prefix | ADDRESSED (residual: an unrelated typed line closes it) | MEDIUM | wording "no longer pending, never approved"; C1b |
| INV-009 | interaction_effects | The idempotent relay is safe when overlapping (shared lock file with the run ledger; how long `relaying` may stand; `uncertain` resend or report) | UNADDRESSED | MEDIUM | see below |
| INV-010 | count_divergence | 10 minutes = 5 + 2 + 3 (the 60 s marker age gate and cron jitter fall outside it) | UNADDRESSED | MEDIUM | see below |
| INV-011 | state_variables | A Bash `ask` is settled only by a tool_result carrying a reply (record shapes of timeout versus reply not captured; a worker crash between timeout and resume leaves Orca pending with no transcript event) | ADDRESSED (needs live capture) | LOW | C1 or C2 live capture |
| INV-012 | sufficiency_challenge | Person-started sessions are covered, with delivery to the coordinator or owner (WC-16: never messaged; the coordinator has no authority to answer) | UNADDRESSED | MEDIUM | see below |
| INV-013 | state_variables | "Worker moved on" marker rows stay open and are reported (the cadence is not stated; one record per content block is UNVERIFIED) | UNADDRESSED | MEDIUM | see below |
| INV-014 | sufficiency_challenge | No-Opus and unknown-cost stops work through the gateway alias (`claude-gw-tier1b`; cost may be unknown for an alias, so the suite may never start) | UNADDRESSED | MEDIUM | see below |

Detail of the HIGH items, as raised:

- INV-001. The failure in issue 980 is a push that does not reach the coordinator. Suppression is lifted by the Dispatch question closing, not by the coordinator confirming it saw the ask. A lost push plus suppression leaves an ask that no channel delivers. Needed: suppression must depend on a delivery receipt and lapse after the acceptance limit.
- INV-002. A-003 was QUALIFY and UNVERIFIED for all three advocates; no variant names the send command of the unbound agent; a fresh unattended Claude session may stop at a permission prompt (itself an unseen ask); `--extra-agent-args` accepts only "model, effort, and a few safe options". The pilot C0 contents do not name permissions.
- INV-003. Falsifiers per gate: (a) precheck never run (PATH, cwd, lock timeout), a silent skip looks like "nothing to relay"; (b) the 3-minute start is UNVERIFIED and the 10-minute sum has zero margin; (c) send permission not shown; (d) owner reading: no dashboard (issue 718), a dead coordinator is not covered, the stale card comment is passive; (e) coverage: an unmarked prose question, a permission prompt in an unbound session and an ExitPlanMode wait are out of scope by decision 2.
- INV-004. The precheck contract is undefined: it must exit 0 on "unrelayed ask OR coverage unknown OR scan failed" and non-zero only on "complete scan found nothing"; any error must fail open (exit 0); `--precheck-timeout` must be at least the sweep's 90 s budget plus margin; a lock wait must not raise.

HIGH UNADDRESSED at the end of Round 2: INV-001, INV-002, INV-003, INV-004 (they block convergence until the advocates answer them; see the transcript, Round 2.5b).

## Final settlement (after Round 2.5b; V1 and V2 did not answer, [OMISSION] logged; V3's answers plus the orchestrator's evidence checks)

The column "Resolution after the debate" above reads as follows.

| ID | Final status | Resolution (checkable) |
|----|--------------|------------------------|
| INV-001 | ADDRESSED | Poll suppression applies per ask and only while a durable delivery receipt for its canonical id or alias exists; with no receipt the poll relays; the failed-join window expires 10 minutes after first sight; C4 includes a lost-push case. |
| INV-002 | UNADDRESSED (HIGH) | Verb named: `orca orchestration send --to run:<id> --type escalation` (verified against `send --help`), but permission of a fresh unattended automation session to run it, and the surface it prints to, are not shown. Pilot C0 must run it before the paid suite. |
| INV-003 | UNADDRESSED (HIGH) | Six gates each have a pass or fail check in the merged spec; none has run (`orca automations list` is empty) and the dead-coordinator and owner-visible surface gates have no verified mechanism. |
| INV-004 | ADDRESSED | Precheck exits 0 on unrelayed ask, coverage unknown, scan failure or lock contention; non-zero only on a complete scan that found nothing; `--precheck-timeout 120` against the 90 s sweep budget, internal watchdog 110 s returning 0, at most 2 s lock wait; SIGKILL bypass documented with run history and stale health as the signal. |
| INV-005 | ADDRESSED | Raw bytes carried across 256 KiB chunks; exhaustion gives "could not determine". |
| INV-006 | ADDRESSED | Caps include observer requests; the spare funds only retries that fit; the higher counter is used. |
| INV-007 | ADDRESSED | Literal marker syntax pinned in contract and rendered prompt; fixtures for styled, quoted, unbalanced-fence and truncated cases; styled prose is documented non-coverage. |
| INV-008 | ADDRESSED | "Reply observed; no longer pending; never approved"; stay open by default; C1b ordered before the genuine answer. |
| INV-009 | ADDRESSED | Ask-specific sidecar lock; expired `relaying` becomes `uncertain`; resend with the same id, duplicate-possible. |
| INV-010 | UNVERIFIED gate (MEDIUM) | Arithmetic 5 + 2 + 3 = 10 with zero margin once the 60 s age gate is replaced by the stable-read rule; C0 and C5 measure; declare 15 and 20 before the suite if not shown. |
| INV-011 | ADDRESSED | Live capture in C1 or C2 of timeout and reply result shapes. |
| INV-012 | ADDRESSED | Relay outward only; never message the person-started source session. |
| INV-013 | ADDRESSED | Moved-on asks stay pending, reported at first sight and every 15 minutes. |
| INV-014 | UNVERIFIED gate (MEDIUM) | C0 resolves the served model and cost before admission; unknown cost or hidden alias stops the suite. |

Unaddressed HIGH invariants carried to the return contract: INV-002 and INV-003. Pipeline status: partial.
