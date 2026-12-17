# Diff Analysis: spec Comparison (blind labels)

Blind labels: Variant A = `variant-1-opus-architect.md`, Variant B = `variant-2-opus-analyzer.md`, Variant C = `variant-3-haiku-backend.md` (files keep their generator names on disk; advocates and judges see only A, B, C).

## Metadata

- Generated: 2026-12-04T05:35:00+00:00
- Variants compared: 3
- Total differences found: 31 diff points counted for convergence (S 4, C 15, X 8, A 4), plus 12 unique contributions (U)
- Categories: structural (4), content (15), contradictions (8), unique (12), shared assumptions (4)
- Code checks done by the orchestrator while building this file (read from `src/superclaude/cli/sweep/probes.py` and `commands.py`, origin/integration 55fb2a574): `Budget(shows=None)` is the default and sizes `worker-show` reads from the worker count, bounded only by the 90 s total (issue 766 comment); `ALLOWED_ORCA` has 12 templates and `ALLOWED_GIT` has 4 git read forms, none reads GitHub; `sweep.ledger` exports `locked` and `write_atomic`; `asks/net.py` has `STALE_AFTER_S = 600`.

Taxonomy tags (L1 surface, L2 structural, L3 state mechanics) are assigned per point by the signal-term rule; L3 wins over L2 over L1.

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Level | Severity |
|---|---|---|---|---|---|---|
| S-001 | Evidence handling in the document | Quotes sources inline in each decision | Separate evidence table E1 to E21, each claim tagged verified in code / measured / researched / UNVERIFIED | Labels new names PROPOSED, UNVERIFIED list at the end | L2 | Medium |
| S-002 | Where new code lives and how it grows | New package `coord_watch/` with `commands.py`, `state.py`, `fingerprint.py`, `notify.py`, `detectors/` and a `DETECTORS` tuple (detector interface) | No new package: the change check runs inside `asks relay --check` on the existing payload | New command family `coord-watch` (`bind`, `tick`, `status`, `recover`), internal layout not specified | L2 | High |
| S-003 | Contract and design-doc edit set | 6 edits: WC-16 replacement text, `[SWEEP-CHANGE]` clause, new "Change watcher" block, wait timeouts, drop implement-finished watcher, design-doc `## 8` with an identical-text test | 5 edits: wait timeouts, `[SWEEP-CHANGE]` clause, "The sweep" timeout rule, ask-net bullet, WC-16 replacement; design-doc `## 8` same text | One replacement paragraph plus "revise" four sub-headings; design-doc heading marked UNVERIFIED | L2 | Medium |
| S-004 | Which sections exist only in one variant | Detector table, rollout list of 8 owner-gated steps | Evidence table, "does NOT save" paragraph, contradictions section | Command exit-code table, state schema table, recovery rules | L1 | Low |

## Content Differences

| # | Topic | Variant A | Variant B | Variant C | Level | Severity |
|---|---|---|---|---|---|---|
| C-001 | Scheduler (Q1) | Hybrid: system cron runs new `coord-watch tick` every 5 min (`2-59/5`); ask net stays as sweep producer | Extend the ask net: its precheck runs the change check and sends the wake; cron with `--from` only as fallback if live check LC1 fails | System cron owns scheduling: one `coord-watch` job; replace the paid ask-net schedule after a verified handover | L2 | High |
| C-002 | State: input and baseline (Q2) | Input is `latest.json` when fresh (age at most 600 s, same root and Run); baseline is own file `coord-watch.json` under XDG state with sidecar lock | Input is the payload `run_sweep` already parsed; baseline is own file beside the ask store | Own project-keyed ledger reusing the ask store's atomic-write and lock pattern; reuse ask ids and receipts | L3 | Medium |
| C-003 | Wake sender identity (Q3) | Cron process sends with `--from <handle>` recorded by a new `set-run` | Precheck first tries without `--from` (as `orca_send` does); cron fallback adds `--from` | Always `--from <recorded handle>`, recorded by `bind`; generation counter on rebind | L3 | High |
| C-004 | Scope of the 2026-12-03 owner addition (Q4) | All of it in one issue: merged-PR and claim-without-worktree as detectors 2 and 3, ask-net deploy, drop implement-finished watcher; only the watcher's own terminal reads get a timeout, coordinator-side reads go to another issue | One issue, three phases: A change wake and contract, B merged-PR and claim checks (reserved change kinds), C terminal-read timeouts and drop watcher; no probe built early because neither allowlist permits a GitHub read | All of it: merged-PR, claim-without-worktree, bound every terminal read (10 s), retire watcher after handover; probe sources UNVERIFIED | L2 | High |
| C-005 | Cadence and health limit (Q5) | 5-min tick; health 55 min as approved 2026-11-24; detectors 2 and 3 at a stamp-gated 25 min; waits 3 min busy and 45 min idle, needs owner confirmation | 5-min tick on the ask-net schedule; health 15 min (UNVERIFIED until LC5); waits 3 and 45 min; drops the 25/55 values | 5-min collection; health 15 min; keeps the 10-min complete-ask-scan limit; waits: keep 5 min busy, propose 45 idle after a test | L2 | High |
| C-006 | One sweep per tick (Q7) | Ask net is the single producer; tick reads fresh `latest.json`, else runs its own sweep once and raises `net_lapsed` | Change check inside `check()`, no second sweep; `relay --send` keeps its own sweep and never runs the change check | One in-memory collection shared by ask extraction, fingerprint and owner probes; needs new collection/publication separation | L2 | High |
| C-007 | Unscanned sources and the read budget (Q6) | Complete / partial / could_not_read; partial carries baseline forward, new ids still wake; `blind` event after 3 partial ticks; raise `worker-show` budget (support UNVERIFIED) | Same three outcomes; trusts the sized budget (cites `Budget(shows=None)`); `watch_degraded` wake at the health limit | Freeze baseline on any gap; coverage-loss event wakes once; rollout fails its coverage gate if full coverage is not reached in budget; cites the old 50-read limit | L3 | Medium |
| C-008 | Hysteresis and first-time decisions | New decision id, new row, merged PR wake on first sight; class change or row disappearance after 2 snapshots; `decisions_delivered` set | Changed row hash counts after 2 consecutive complete ticks; vanished row rides the next wake; new decision wakes with no delay | New decisions and positive completion/merge facts immediate; absence-based clearing needs 2 complete observations | L3 | Low |
| C-009 | Wake marker, payload, event id | `[SWEEP-CHANGE] <event_id>`; `source: coord-watch`; id = 16 hex of SHA-256 over changes and `seq` | `[SWEEP-CHANGE] <event id>`; `source: sweep-change`; id = `<run>:<seq>:<fingerprint>` | `[COORD-WATCH]` prefix; `source: coord-watch`; id = SHA-256 of root, Run, epoch, sequence, kind, fingerprint; ask sections keep `[ASK-RELAY] <ask id>` lines | L3 | Medium |
| C-010 | Pending event semantics | One pending event; if more changes arrive it is replaced by one combined event with a new id | `seq` raised only after an accepted send; one wake per tick lists all changes | Ordered queue (cap 100) of immutable payloads persisted before sending; oldest retried first; ask events not stuck behind general backlog | L3 | High |
| C-011 | Precheck exit-code contract | Does not use the precheck (own skip code for overlap) | Exit code depends on asks only, so existing paid-agent behavior is unchanged; change result never alters it | Own exit codes 0 to 8 for `tick` and `status`; "do not connect directly to Orca `--precheck`" | L3 | Medium |
| C-012 | Health of the watcher | Coordinator runs `coord-watch status` beside `asks net-status` on every start, wake, timeout; each job raises an event when the other lapses | `last_tick_at` stamped; `asks net-status` flags it; coordinator runs the pass itself while the net is lapsed | Separate model-free local health reader every 5 min sends an operator alarm; whole-host failure needs an independent monitor | L2 | Medium |
| C-013 | Coordinator wait and timeout-driven pass | Keep the pass on timeouts; wait 180000 ms busy / 2700000 ms idle only if D5 confirmed | Pass after every wake; on a timeout only while a worker runs or the net is lapsed; waits 3 and 45 min | A wait timeout checks health but does not force another full sweep; remove unconditional duplicate report collection | L3 | High |
| C-014 | State file, lock and recovery rigor | `fcntl.flock` non-blocking, corrupt file renamed aside, first complete snapshot becomes the baseline silently except every current decision id wakes once | State fields listed; a refused send keeps the baseline; recovery rules not detailed | Missing state requires `bind`; invalid state returns 5 and is kept; explicit `recover` preserves a quarantine copy, new epoch, sends a full-state event; fsync file and directory | L3 | Medium |
| C-015 | What the design saves | Notes the 3-min busy wait raises turns an hour ("does not save tokens") in D5 and risks | Opening "what this design does NOT save": busy turns (~20/h), idle timeouts (~1.33/h, cold cache), paid sonnet run per ask, 14 to 20 s sweep per tick | Says to "report residual model-turn cost" | L2 | Medium |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact |
|---|---|---|---|---|---|
| X-001 | Primary scheduler | Separate system-cron job; precheck "overloads" the exit code and its sender is UNVERIFIED | Ask-net precheck is primary, cron is fallback | System cron is primary; an Orca automation precheck skips on any non-zero exit and starts an agent | High |
| X-002 | Fate of the paid ask-net automation | Keeps running unchanged as sweep producer | Extended with the change check | Disabled after handover so only one collector is active | High |
| X-003 | Health limit and cadence values from the 2026-11-24 owner approval | Applies 25-min detector cadence and 55-min health ("All approved") | Replaces them with 5-min tick and 15-min health | Replaces them: 25/55 cannot meet the 10-min S14 relay limit | High |
| X-004 | New report file on an unchanged tick | Accepts the ask net's report every 5 min; "no new report" holds for the watcher only | Reads the goal as "no new coordinator-facing output" | Requires quiet ticks to publish nothing; needs collection separated from publication (new work) | Medium |
| X-005 | New changes while one is pending | Replace the pending event with one combined event, never resend the old id | Combine in one wake per tick | Never edit a queued payload under its id; queue and retry in order | Medium |
| X-006 | Whether a wait timeout still runs the sweep pass | Yes, WC-16 pass continues on timeouts | Only while a worker runs or the net is lapsed | No: timeout checks health, does not force a sweep | High |
| X-007 | Fact: size of the `worker-show` budget | Raise the budget "as approved"; support in `probes.Budget` UNVERIFIED | Already sized from the worker count (cites `Budget(shows=None)`, issue 766); old 50 cap is stale | Treats the 50-read limit as present ("left about a third unscanned") | Medium |
| X-008 | May the precheck send the wake as a side effect | No: exit 1 each tick would overload "complete scan found nothing" | Yes: exit code stays asks-only, send is a side effect | n/a (rejects the precheck path) | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | A | Detector interface (`name`, `version`, `cadence_s`, `confirm_ticks`, `observe`) so a later check is one module and one test | Medium (extension scaffolding, YAGNI risk with only 3 detectors) |
| U-002 | A | Freshness test for `latest.json` (age, root, Run match) with own-sweep fallback and a `net_lapsed` event so each job watches the other | High |
| U-003 | A | Exact replacement text for three contract places and a test that the WC-16 text is identical in the contract and the design doc | High |
| U-004 | A | Rollout list of 8 owner-gated steps incl. crontab copy before and after, and a week-later turn count against M1 | Medium |
| U-005 | B | Evidence table with a status per claim, and the "does NOT save" paragraph with numbers | High |
| U-006 | B | Open-items list that names source contradictions (10 vs 11 min, report file vs `latest.json`, units 327k tokens vs 56k units, T0b wait types) | High |
| U-007 | B | Coordinator re-reads `latest.json` on a wake ("the message is a hint, the state is re-read"): level-triggered handling | High |
| U-008 | B | `watch_degraded` / `watch_recovered` events and a precheck exit-code table that keeps today's codes | Medium |
| U-009 | C | Persist the pending event before sending; epoch and generation; explicit recover; missing state requires bind (no silent empty baseline) | High |
| U-010 | C | Independent stale-alarm outside the watcher and the statement "no local process can prove itself alive while stopped" | High |
| U-011 | C | Bounds: 10 s per terminal read, 90 s collection, 120 s tick, 8 MiB state, bounded `recent_ticks` log instead of report files | Medium |
| U-012 | C | Urgent ask relay must not wait behind a general backlog; ask-store and checker-state updates are not one transaction; intermediate transitions between ticks cannot be guaranteed | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Classification | Status |
|---|---|---|---|---|---|
| A-001 | Wakes are rare enough that a change-only wake saves turns. No variant estimates the wake rate in a busy Run; the 2026-11-24 test saw new rows and dispatches within 90 s of each other in a 70-dispatch Run, and the approved 3-minute busy wait already costs about 20 turns an hour | All three build "wake only on change" and count savings only against empty ticks | High: if most ticks change, the checker adds a path without cutting turns | UNSTATED | Promoted |
| A-002 | `row_id` and `class` are stable identities across ticks (rows come from sessions, transcripts and Orca handles that can be renamed, restarted or recycled), and the "could not determine" class (99 of 100 rows in one Run, issue 766) is rare enough that class changes carry signal | All three key the fingerprint on `row_id`, `class`, `waiting_kind` | High | UNSTATED for churn of ids; STATED for the could-not-determine rate | Promoted |
| A-003 | A hand-installed crontab line or an Orca automation survives workspace restarts and image updates. The earlier brainstorm recorded a crontab "managed: rewritten on every boot" (UNVERIFIED now), and this repository's updates reach the host only through the workspace template | A (owner-gated crontab step), C (deployment prerequisites), B (net status only) | High: a watcher that disappears on reboot makes "silence" mean nothing | UNSTATED | Promoted |
| A-004 | Sweeps made by different callers (ask-net precheck, the coordinator's own `/sc:sweep`, a fallback sweep) are comparable: same window, scope, Run and budget, so a diff between two files is a change in the project and not in the caller | A reads `latest.json` written by any caller; B and C compare successive payloads | Medium | UNSTATED | Promoted |

## Summary

- Total structural differences: 4
- Total content differences: 15
- Total contradictions: 8
- Total unique contributions: 12
- Total shared assumptions surfaced: 4 (UNSTATED: 4, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: S-002, C-001, C-003, C-004, C-005, C-006, C-010, C-013, X-001, X-002, X-003, X-006, A-001, A-002, A-003
- Convergence denominator: 4 + 15 + 8 + 4 = 31 diff points
