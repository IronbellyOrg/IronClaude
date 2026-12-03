# Diff Analysis: issue 980 build decision record (three variants)

## Metadata
- Generated: 2026-12-02T19:20:00Z
- Variants compared: 3 (V1 = opus:architect, V2 = sonnet:analyzer, V3 = haiku:backend)
- Source brief: artifacts/brainstorm/seed-brief.md; evidence: artifacts/brainstorm/enrichment/transcript-evidence.md
- Total differences found: 38 (structural 4, content 14, contradictions 12, unique 8) plus 9 promoted shared assumptions
- Categories: structural (4), content (14), contradictions (12), unique (8), shared assumptions (12 surfaced, 9 promoted)
- Facts checked by the orchestrator against real files before the debate (see "Verified facts" at the end).

## Structural Differences

| # | Area | V1 (opus:architect) | V2 (sonnet:analyzer) | V3 (haiku:backend) | Severity |
|---|------|---------------------|----------------------|--------------------|----------|
| S-001 | Section order | 7 sections: options, mechanism and id, delivery, selection, job, suite, risks | 8 sections: root cause first, then the same six, then risks | 7 sections: options, mechanism and identity, limits, selections, M2, suite, risks | Low |
| S-002 | Tables | Options table, suite table with separate pass and fail columns | Numbered options list, suite table with pass and fail columns | Options table, suite table with one "pass evidence; failure" column | Low |
| S-003 | Root-cause section | None | Present (section 1), cites classify.py and WORKER-CONTRACT lines | None (short "observed" paragraph in section 2) | Medium |
| S-004 | Depth of the id and state design | Dedicated id format, ledger, answered rules, marker rule | Short id paragraph, no ledger, no storage design | Envelope fields, receipt store states, payload hash | Medium |

## Content Differences

| # | Topic | V1 approach | V2 approach | V3 approach | Severity |
|---|-------|-------------|-------------|-------------|----------|
| C-001 | Ask id format (a) | Structural: `ask1:<sid>:tu:<tool_use.id>` or `ask1:<sid>:rec:<assistant uuid>#<n>`; Dispatch side joins to the transcript through worker-show, tab map, and the Bash `ask` tool_use text | Hash: `ask-` + first 12 hex of sha256(session id + normalized marker text); selection `sel-<tool_use id>`; a bound worker repeats the marker line first in its ask body | Helper allocates an occurrence UUID `ask1/<sid>/n<uuid>` before either channel emits; written into the marker line as `[ask_id=<id>]` and into the Dispatch body; unmarked selection `ask1/<sid>/r<assistant uuid>.t<tool_use id>` | High |
| C-002 | Dispatch limit (b) | 5 min; when coordinator is mid-turn the poll limit applies | 2 min idle, 10 min mid-turn | 10 min (5 receive + 5 relay) | Medium |
| C-003 | Poll limit (b) | 10 min (5 cron + 1.5 sweep + 2 start + 0.5 send) | 10 min idle, 15 mid-turn; safety net reports by 20 | 10 min (5 + 1.5 + 0.5 + 3 publish); 15 mid-turn on each channel | Medium |
| C-004 | Claimed `/sc:issue --claim` sessions (decision 3) | `worker-start` bind gives the 5 min push limit; uncertain bind gives 10 min; launch-prompt waiting lines gain a marker | Said to be launched by `worktree create --agent`, not `worker-start`; no separate limit; launch prompt has no marker today | Governed claimed work: verify the real Run and Dispatch association before starting; no separate limit | Medium |
| C-005 | Pending-selection detection (c) | uuid filter; candidate = any assistant record with an AskUserQuestion tool_use; superseded and orphaned states; re-report every 15 min; tail not complete gives "could not determine" | Last assistant record has AskUserQuestion and no later tool_result; step back to a 2 MiB cap when the tail misses it | Retain until positive settlement across scans and restarts; bounded backward recovery; test large blobs and partial JSON | High |
| C-006 | What ends a plain marker ask (e) | Only a later `type: user` record that is not a `tool_result`; a later assistant record never counts | A later non-tool_result user record or a later assistant record | A correlated owner or coordinator response; a worker self-answer never settles; uncertain stays open | High |
| C-007 | Marker rule | Line starts with `DECISION NEEDED:` in a text block of an assistant record in the final turn with `stop_reason: end_turn`; tool_use input and tool_result text never count | Column 0 in the last assistant text block | `DECISION NEEDED: <question> [ask_id=<id>]` as the final line | Medium |
| C-008 | Re-arming job (d) | `orca automations create` with `--precheck "superclaude asks relay --check"`, `--fresh-session`, `--extra-agent-args` model, created by a new idempotent `superclaude asks install-net` after the owner's go | `orca automations create`, `--precheck` command "does not exist yet"; says `--help` does not state whether a failing precheck skips; coordinator creates it once | `orca-ide automations create`, no precheck on purpose, `path:` workspace selector, `--model sonnet`; plus a stale-scan indicator that does not depend on a coordinator turn | High |
| C-009 | Dedupe store | `$XDG_STATE_HOME/superclaude/asks.jsonl`, reuses `ledger.locked` and `write_atomic`; rows hold id, channel, first seen, relayed, answered | None; the report row is the only record | Locked atomic receipt store with states open, delivered, answered, cancelled; channel receipts; payload hash; persist before ack | Medium |
| C-010 | Where the detector lives | New pure `cli/sweep/asks.py` with a tuple of detectors; new `Rule("pending_ask")` right after `waiting_signal`; relay in a new `cli/asks/` package | New transcript read inside the sweep producing one "pending ask" row; report placement "not designed" | Parser, model, classifier and report extension; question evidence must come before `working`; delivery adapter outside the sweep probes | Medium |
| C-011 | Paid suite budget and stops | About 70 calls per case, 420 plus 140 retries = 560; about 19 USD; stop at 22 USD or 560 requests or any `opus` or unknown cost | Per-case caps 70/100/50/70/90/90 = 470, 130 spare; stop at 20 USD or 480 calls; pilot for precheck and model ids | 460 base + 140 reserve = 600; 25 USD including observer calls; reserve worst-case in-flight cost; stop on two failed cases; six passes required | Medium |
| C-012 | Case design differences | C3 grey suggestion or typed text; C4 pass within 5 min; harness runs the relay itself every 5 min | C3 typed text via `orca terminal send --text` with no Enter; C4 pass within 10 min | C3 three scans over 15 min; C5 visible relay within 15 min, queued-only fails; 94-minute answer tested with a fixture | Medium |
| C-013 | Delivery definition | Ledger "relayed" time | Coordinator relays to the owner channel | Owner-visible `[ASK-RELAY] <id>` containing the question; mailbox acceptance is not delivery | Medium |
| C-014 | Safety net health | WC-16 pass stays the fast path; nothing detects a missing job | Safety net re-reports unacknowledged asks by 20 min | Coordinator start and wakes check job existence and scan age; separate visible stale indicator or M2 fails acceptance | Medium |

## Contradictions

| # | Point of Conflict | V1 | V2 | V3 | Impact |
|---|-------------------|----|----|----|--------|
| X-001 | One id on both channels | Transcript structure ids, joined by tool_use text | Hash of marker text | Worker or helper writes an id into the marker line | High |
| X-002 | Dispatch delivery limit | 5 | 2 idle, 10 mid-turn | 10 | Medium |
| X-003 | Poll limit while the coordinator is mid-turn | Falls back to the 10 min poll limit | 15 | 15 on each channel | Medium |
| X-004 | What ends a plain marker ask | Human prompt only | Human prompt or any later assistant record | Correlated response; self-answer never | High |
| X-005 | Does a failing `--precheck` skip a run | Yes, "per the `--help` text" | "Not stated in `--help`" | No precheck used | High |
| X-006 | Pending selection test | Any assistant record with no matching result; superseded by a later assistant record, reported once | Only the last assistant record counts | Retained until positive settlement; later prose never settles | Medium |
| X-007 | Selection and the push channel | Selection keyed `tu:`; no push | Selection poll-only, `sel-` id | Selection id copied into question text; parser links marker and tool_use | Medium |
| X-008 | A `tool_result` with the same `tool_use_id` means answered | Yes, for `tu:` asks including a Bash `orca orchestration ask` | Yes | "An error or cancel result records cancellation, not approval" | High |
| X-009 | Who creates the automation and when | New `install-net` command after the owner's go in chat | The coordinator, once | Template only; "after resolving OBSERVER_PATH" | Medium |
| X-010 | Stop thresholds | 22 USD, 560 requests | 20 USD, 480 calls | 25 USD with in-flight reserve | Low |
| X-011 | C4 delivery limit | 5 min | 10 min | not stated | Low |
| X-012 | CLI executable | `orca` | `orca` | `orca-ide` | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V1 | Detector tuple extension point, `ask1:` version prefix, S5 suppression of the poll channel when a Dispatch has an open `question`, superseded and orphaned selection states | High |
| U-002 | V1 | Join from a Dispatch `question` to the transcript through worker-show, tab map and the Bash `ask` tool_use text, with `unjoined` fallback | High |
| U-003 | V1 | Idempotent `install-net` command and `--check` precheck so the paid agent starts only when something is unrelayed | High |
| U-004 | V2 | Root-cause analysis tied to `classify.py` rules (waiting_signal needs `agent_wait`; idle and person_active hide a waiting worker) | High |
| U-005 | V2 | Backward read in chunks up to a 2 MiB cap, and "could not determine", never "no ask" | High |
| U-006 | V2 | Gateway model alias risk: the "no opus" check can pass falsely if `message.model` is an alias; pilot to record real ids | Medium |
| U-007 | V3 | Receipt store semantics: persist before ack, a crash leaves delivery uncertain not answered, payload hash, worker self-answer cannot settle | High |
| U-008 | V3 | Visible stale-scan indicator independent of any coordinator turn; own-project-only polling; 94-minute fixture instead of a paid wait | High |

## Shared Assumptions

Agreement points scanned: all three choose transcript-marker polling as the floor; all reject the relay file, the `cap_reached` hook trigger and the screen watcher; all keep Dispatch as the push channel only where bound; all choose `orca automations create`; all read only `type: assistant` and `type: user` records; all use Haiku workers and Sonnet coordinators with no Opus; all agree no age cutoff exists for a pending selection.

| A-NNN | Assumption | Source agreement | Classification | Impact | Status |
|-------|------------|------------------|----------------|--------|--------|
| A-001 | The worker's turn end is observable in the transcript (a final assistant record with `stop_reason: end_turn`), so "minutes after the turn ends" is measurable; a hung or crashed turn has no such record | All delivery limits are "from the turn end" | UNSTATED | High | Promoted, L3 state |
| A-002 | A human prompt can be told apart from other `type: user` records that are not tool results (system reminder, hook output, automation prompt, wake prompt) | Every "what ends a marker ask" rule | STATED in V1 risk 3 only; V2 and V3 rely on it silently | High | Promoted for debate attention, L3 guard |
| A-003 | A session that is not a bound Dispatch worker (the automation agent, or the coordinator) may send an owner-visible message to the Run or the owner. WC-3 says a bound worker's `--to` is guarded | All three relay somewhere | STATED in V1 risk 6 only | High | Promoted, L2 interface |
| A-004 | `[ASK-RELAY]` or any relay output reaches a person who sees it; no dashboard exists yet (issue 718 not shipped) | Delivery definition | UNSTATED | Medium | Promoted |
| A-005 | Claude Code writes the assistant `tool_use` record to the jsonl before the answer exists, so a pending selection is visible on disk while it waits | The 94-minute case; all three polling designs | UNSTATED, supported by the evidence (record written 17:09:12Z, answer 18:43:55Z) | High | Promoted, L3 state |
| A-006 | The string `DECISION NEEDED:` appears in an assistant text block only when the worker means it. A worker that quotes the contract, prints a code block, or echoes it from a file would raise a false ask | The marker rule | UNSTATED in V2 and V3; V1 limits to text blocks | High | Promoted, L3 guard |
| A-007 | The polling channel and the coordinator pass run on the same host and user as the relay job, so a file ledger with a lock can dedupe across processes | The ledger or receipt store | UNSTATED | High | Promoted, L3 concurrency |
| A-008 | One coordinator owns the Run, and the automation's runs do not overlap (a run that takes over 5 minutes would overlap the next) | The 5-minute schedule | UNSTATED | Medium | Promoted, L3 concurrency |
| A-009 | The Orca `--timeout-ms` of `ask` (default 10 min, max 30) ends the Bash call with the question still pending; WC-3 resumes with the same message id | The Bash ask tool_use join and the `tool_result` rule | CONTRADICTED by `orca orchestration ask --help` ("Timeout leaves the question pending") | High | Promoted, L3 state |
| A-010 | Person-started sessions in this project can be enumerated by the sweep with a transcript path | Polling of every open session | STATED (V2 section 1, V3 project scope) | Medium | Not promoted |
| A-011 | A gateway alias in `message.model` does not hide an Opus model | "No opus" stop rule | STATED as a risk in V1 and V2 | Medium | Not promoted |
| A-012 | Contract and launch-prompt edits need the owner's go in chat | All three | STATED | Low | Not promoted |

## Summary
- Total structural differences: 4
- Total content differences: 14
- Total contradictions: 12
- Total unique contributions: 8
- Total shared assumptions surfaced: 12 (UNSTATED: 6 = A-001, A-004, A-005, A-006, A-007, A-008; CONTRADICTED: 1 = A-009; STATED in one variant only and promoted for attention: 2 = A-002, A-003; STATED and not promoted: 3 = A-010, A-011, A-012). Promoted diff points: 9
- Highest-severity items: C-001/X-001, C-005, C-006/X-004, C-008/X-005, X-008, A-002, A-003, A-006, A-007, A-009

## Verified facts (orchestrator checks against the real files and CLI, 2026-12-02)

1. `orca automations create --help`: "Use --precheck to run a command only before scheduled runs; exit code 0 continues, any other exit, error, or timeout skips the run." Skips show as `skipped_precheck`. `--precheck-timeout` defaults to 60 seconds. `--extra-agent-args` only for fresh runs, cannot combine with `--reuse-session`; "Only model, effort, and a few safe options are accepted". Run now and `orca automations run` bypass the precheck. V2's claim that the help does not state this is WRONG. V3's choice of no precheck is a design choice, not a help limit.
2. `orca orchestration ask --help`: `--timeout-ms` default 600000 (10 min), max 1800000; "Timeout leaves the question pending; resume with the original message ID". A Bash `ask` tool_result can therefore appear while the question is still open.
3. `orca automations list --json` returns `automations: []`; both `orca` (shim) and `orca-ide` exist on PATH.
4. WORKER-CONTRACT.md: WC-14 at line 66, WC-16 at line 324 ("at most once every 5 minutes", "Person-started sessions ... are never messaged", "Phase 1 adds this duty, not a scheduler"), `check --wait ... --timeout-ms 300000` at line 120, S4 at 141, S5 at 142, S13 at 150, WC-17 at line 61 (a plan approval wait is an intended, separate ask). `grep -rn "DECISION NEEDED" src/superclaude tests` finds nothing.
5. probes.py: `TRANSCRIPT_TAIL = 256 * 1024` at line 107, `Budget total_s=90.0` at line 169, `_tail_from_bytes` at 873 (keeps `sessionId` and timestamps only), `read_transcript_tail` at 952, `read_tab_map` at 985. `TranscriptTail` (models.py:167) has no text fields. `RULES` (classify.py:346): blocked_contract, orca_exit_proof, fenced, waiting_signal, working, finished, idle, person_active, fallback; `waiting_signal` needs `orca.agent_wait`.
6. `worker-stop-guard.sh` lives at src/superclaude/hooks/scripts/worker-stop-guard.sh; log-only; exits at line 29 when `ORCA_TERMINAL_HANDLE` is unset; writes `pending_ask: "unknown"` (line 239) and `ask_message_id: null` (line 245). `cap_reached` is absent from src/superclaude/cli/sweep.
7. launch-prompt.md: `Waiting for approval` at line 31, `Waiting for the coordinator` at line 64, neither with a marker.
