# Issue 816: Audit-backed watcher health requirements

## 1. Scope and delivery gates

Observable behavior only. Defaults need the owner answers in section 9.
The delivery is a local log reader, health report and acceptance check: no daemon, scheduler, new delivery service, launch retry or store migration.

| Work item | Delivery class | Required outcome or release trigger |
|---|---|---|
| W6, merged from issue 814 | Build now | Shared reader and repeatable shadow-evidence acceptance check; no mandatory 24-hour wait or switch-on gate. |
| W8 / FU-4 | Build now | Three bad eligible cycles set the alert; a subsequent eligible exit 0 clears it. |
| W9 / FU-5 | Build later with trigger | Conditional reads only after measured live API-call pressure justifies them. |
| W10 / FU-6 | Needs live test | Record actual session permissions and inherited launch arguments before allowing a second approver. |
| W11 / FU-8 | Needs live test | Confirm retry identity and unknown-operation behavior; then specify one retry without a second session. |
| W12 / FU-10 | Build now; review later | Add bounded SLO reporting using the shared reader; owner reviews after seven live days. |
| W13 / FU-11 | Build later with trigger | Design pruning when the store exceeds 1 MiB; retain in-flight and deduplication protections. |
| W14 / FU-12 | Needs live test | Gather persistent local filesystem facts per host before replacing the existing network deny-list. |
| W15 | Needs live test | Rewrite the unified operational procedure after the relevant live captures; update W8 instructions now. |

Deferred rows are not acceptance criteria here. W6 must not enable the watcher or replace a live deployment gate. W10 evidence must not widen a permission bypass. W11 stays report-only until its live test.

## 2. Functional requirements

### FR-1. Shared audit evidence reader

One reader yields parsed dictionaries, oldest file then oldest line, for W6, W8 and W12. No second JSON parser.
It also frames bounded raw cron text for W6; cron is not JSON.
Output carries completeness, a skipped-line count and fixed diagnostic codes.
Paths come from the configured state directory, never from log text. Generations are the current log and rotations 1 through 4.
Append order is authoritative; do not sort by timestamp. A missing audit object on a direct status call is unavailable evidence, not an exception.

### FR-2. Eligible cycles and three-in-a-row rule

Only complete JSON objects with kind `cycle`, boolean `dry_run` and an integer `exit` qualify.
A boolean exit is invalid even though the implementation language treats booleans as integers.
The W8 sequence shall exclude dry-run cycles, decision lines, warnings and unknown kinds.
Only the single resolved exit on each cycle counts; entry reasons must not add extra failures.
The following table defines the proposed transition for every known cycle exit.

| Exit | Classification | Transition |
|---|---|---|
| 0 | Good, including disabled, not-enabled and idle/no-work cycles | Reset bad streak to zero. |
| 1 | Crash, outside W8's named failure set | Ignore for streak; neither increment nor clear. |
| 2 | Configuration failure, outside W8's named failure set | Ignore for streak; neither increment nor clear. |
| 3 | Shared-read/authentication failure | Increment bad streak. |
| 4 | Discovery failure/truncation | Increment bad streak. |
| 5 | Rate-limit failure | Increment bad streak. |
| 6 | Store/lock failure, when recorded in audit | Increment bad streak. |
| 7 | Launch-related cycle failure | Increment bad streak. |
| 75 | Overlapping invocation skipped | Ignore for streak; neither increment nor clear. |

An unknown integer exit is ignored and diagnosed, never success. The reported streak is capped at 3.
Three-in-a-row is consecutive eligible outcomes after the neutral exits are removed; there is no time window.
The same log bytes always give the same answer: no persistent counter exists.
A dry-run success cannot clear a live alert, and a dry-run failure cannot raise one.
Ignoring exits 1 and 2 does not call those failures safe; see the stderr and freshness limits.

### FR-3. Rotation and incomplete evidence

Read the current tail first, then rotation 1, until the streak is decidable or the byte budget ends.
A neutral exit does not count toward the three-outcome target.
Identify each file by identity so a rename mid-read is not counted twice; do not sort by time or cycle id.
A vanished generation or identity change that leaves the streak undecidable is incomplete evidence.
Any re-open spends the same byte and attempt budgets; do not retry without a bound.
A recent good cycle, or three recent bad cycles, is decisive without older history.
One or two bad cycles after all retained history is short history, not an alert.
A budget that hides the cycle needed to decide is incomplete history, not proven recovery.

### FR-4. Status contract and exit mapping

Preserve existing age, disabled, next-permitted, counts, day-cap, stale and retry fields.
Add these proposed JSON fields; all text output shall express the same diagnosis.

| Field | Type and meaning |
|---|---|
| `alert` | Boolean when decidable; null when the bad-cycle rule cannot be decided. |
| `consecutive_bad_cycles` | Integer 0..3, or null when evidence is incomplete. |
| `audit_evidence` | `complete`, `short`, `missing`, `limited` or `error`. |
| `audit_skipped_lines` | Non-negative integer within the bounded capture. |
| `health_reasons` | List of fixed codes, never raw log text. |
| `slo` | Four existing SLO measures, with null for unavailable numeric samples. |
| `slo_complete` | Boolean: retained evidence covers the requested seven-day interval without a read limit/error. |

`healthy` shall mean age is non-null and at most 900 seconds, with no alert or evidence read failure.
For missing or empty audit history, preserve age-only health; expose `audit_evidence` as missing or short.
For limited/error evidence with no decisive streak, return alert null, healthy false and exit 1.
Exit 1 shall also cover stale age and alert true; exit 0 requires healthy true.
Invalid configuration retains exit 2; an unreadable/invalid store retains exit 6 and takes precedence.
Missing audit history shall not be mistaken for a store failure or create an audit file.
`health_reasons` shall distinguish stale age, bad streak and incomplete audit evidence.
A new good cycle clears only the streak; it must not override stale age or a store failure.

### FR-5. Alert sink

The default sink is status text/JSON plus the existing non-zero exit. Cron mail or a polling monitor may consume it.
No marker file, Slack post, GitHub comment or new service is required.
Every check while unhealthy returns non-zero; deduplication belongs to the monitor, not the reader.
A stopped workspace cannot deliver a local check; do not promise otherwise.

### FR-6. W6 acceptance evidence

The checker takes two audit source paths and one cron-log path from its caller, plus each source's rotation 1.
Do not invent deployment filenames or merge two repositories into one W8 streak.
A named reason is a name in the closed reason table. A known failure reason is still a failure.
A pass needs the supplied would-launch and refusal expectations to match, with no unexplained failure and no incomplete evidence.
A missing source, empty selection, unknown reason or truncated coverage is inconclusive, not a pass.
Cron stderr fallbacks are reported apart from the audit streak. The report gives coverage and mismatch counts, never raw cron text.
No 24-hour minimum and no switch-on action.

### FR-7. W12 SLO integration

Feed the same oldest-first stream to the existing pure reducer. Keep its seven-day window, dry-run exclusions and empty-sample behavior. Partial history may show numbers only beside `slo_complete: false`. The seven-day review is an owner action after live days, not a test result.

## 3. Non-functional requirements

### NFR-1. Read-only and lock-free

- NFR-1.1. The reader shall open files read-only and create no files, including no new `audit.jsonl`; `status` keeps its documented no-mtime-change property.
- NFR-1.2. The health path shall take no lock: it shall not contend with a running cycle or an overlapping `status` check.
- NFR-1.3. No external calls (GitHub, Orca, git) and no subprocess shall be added to `status`.

### NFR-2. Bounded resource use

- NFR-2.1. Capture per source file shall be bounded to a byte tail (a suffix of the file, not the whole file). A large file must not be fully read when only the last cycles decide the streak. The default bound is 1 MiB per file (the rotation size is 5 MiB, and roughly 300 bytes per cycle line makes 1 MiB far more than three cycles need); the exact number is a proposal (OQ-6).
- NFR-2.2. A single physical line longer than the byte bound shall be skipped, counted as skipped, and never buffered whole.
- NFR-2.3. Open files, generation reads and rotation-race retries are each a small fixed cap. One status call does not poll or wait on the writer.

### NFR-3. Tolerant of torn and hostile lines

- NFR-3.1. A torn last line (a partial write caught mid-append) shall be skipped, counted, and never raise.
- NFR-3.2. Non-JSON text, a JSON array/scalar where an object is expected, and unknown kinds shall be skipped and counted.
- NFR-3.3. Log bytes shall be treated as untrusted input: no `eval`, no shell, no regex with unbounded backtracking on log content. A line that is large, non-ASCII or malformed is data, never instructions.
- NFR-3.4. No hostile log field shall be copied into output verbatim; the status report carries only fixed diagnostic codes and counts (an existing no-text discipline).
- NFR-3.5. Line count, not log cleanup: the reader shall never truncate, rotate or repair the log.

### NFR-4. Determinism and compatibility

- NFR-4.1. The same log bytes give the same report. No hidden state and no wall-clock decision in the reader. Python 3.10, no new dependency.
- NFR-4.2. Existing JSON field names and shapes stay. A reader error degrades only the new evidence fields, not age, counts, stale or retry.

## 4. Edge-case matrix

Status result means: exit code, plus the `alert` and `audit_evidence` values (streak where stated). "Healthy age" is assumed satisfied unless the row says otherwise.

| # | Input log shape (current file, then rotations) | Expected status result |
|---|---|---|
| E1 | Log absent or empty | alert null, streak null, `missing`, exit by age only (0 when the age is healthy); not a store error. |
| E2 | One cycle: exit 0 | alert false, streak 0, `short` (fewer than three eligible cycles exist), exit 0. |
| E3 | One cycle: exit 5 | alert false (streak 1 < 3), `short`, exit 0. |
| E4 | Two bad then one good (0) | streak 0, alert false, exit 0. |
| E5 | Exactly 3, 4, 5 in a row (live) | alert true, streak 3, `complete`, exit 1. |
| E6 | Torn last line after 3 bad lines | torn line skipped and counted; streak 3 from the intact lines, alert true, exit 1. |
| E7 | Torn line between three bad cycles (gap) | torn line skipped; the three intact bad lines remain consecutive in the eligible sequence, alert true, exit 1. |
| E8 | Unknown kind line (e.g. `entry`, `note`, or a future kind) between bad cycles | not counted, not a gap; streak unaffected; still alert on 3 bad, and reported in `audit_skipped_lines` if unknown. |
| E9 | Bad, exit 75, bad, exit 75, bad | 75 ignored (neither bad nor clear): streak 3, alert true, exit 1. |
| E10 | Bad, exit 1, bad, exit 2, bad | 1 and 2 ignored: streak 3, alert true, exit 1 (documented: crash/config failures are not W8's set). |
| E11 | Good cycle after two bad (0, 3, 5) | streak 0, alert false, exit 0. |
| E12 | Three bad, then a good cycle, then two bad | streak 2, alert false, exit 0. |
| E13 | Two bad in current file; rotation 1 holds one more bad as its last cycle | streak 3 across the boundary, alert true, exit 1. |
| E14 | Two bad in current file; rotation 1 missing or exhausted with no third eligible cycle | `short` history, streak 2, alert false, exit 0. |
| E15 | Rotation happens between two opens (identity changes) | one stable capture per file; if undecidable, `limited`, alert null, exit 1. |
| E16 | Dry-run cycles: three bad with `dry_run: true` | excluded from the streak; alert false (or null with `short`), exit 0. |
| E17 | Dry-run good after two live bad | dry run cannot clear: streak stays 2, alert false, exit 0. |
| E18 | `exit` is a boolean `true` in a line | line invalid, skipped and counted, not treated as exit 1; streak unaffected. |
| E19 | Exit outside the table (e.g. 99) | ignored and diagnosed, never good; streak unaffected. |
| E20 | A line with `dry_run: "false"` (string) | ineligible line, skipped and counted. |
| E21 | Huge line (single multi-MiB line) or non-ASCII payload | skipped by the byte bound / decode policy, counted; decision unchanged; no crash. |
| E22 | Empty log but a healthy store age | exit 0, `audit_evidence: missing`, `healthy` true; a status check must not be mistaken for a store failure. |
| E23 | Unreadable audit file (permission) while the store is fine | `error`, alert null, exit 1, store fields still emitted. |
| E24 | Audit present but store unreadable | exit 6 unchanged, audit fields not the report; the store error wins. |
| E25 | No stale age (never completed) plus three bad | exit 1 (both reasons); `health_reasons` lists both stale-age and bad-streak codes. |
| E26 | Exit 6 `state_dir_unwritable` cycle present in the audit | counts as bad (it is exit 6); note the stderr-fallback blind spot in section 8. |

Rows E1 and E22 must produce byte-identical reports, proving the missing-file path is not special-cased twice.

## 5. Documentation changes

Same change as the code; the design text is a contract.

1. `docs/designs/issue-watcher.md` section 10.2 (`status` output, around line 731): replace "reads `dispatch.json` ... and reads nothing else" with the audit-tail read, and add the new fields (`alert`, `consecutive_bad_cycles`, `audit_evidence`, `audit_skipped_lines`, `health_reasons`, `slo`, `slo_complete`) to the field table.
2. `docs/designs/issue-watcher.md` line 121 (command table, `status` row): exit codes become "0 healthy, 1 unhealthy or alert, 2 config, 6 store"; keep the "no mtime changes" note true by stating the read-only bounded tail read.
3. `docs/designs/issue-watcher.md` follow-up table (FU-4 row, 863-871): mark the three-bad-cycles rule built and the sink defaulted to the status exit (owner question Q2 at 873 stays open for any second sink).
4. `docs/designs/issue-watcher-setup.md` section 12 "Alerting" (line 546, FU-4 text at 558): state the three-in-a-row rule, the exit classification table, the rotation/short-history rule, and that `status` now reads a bounded tail of the audit log; keep the existing one-liner check (`superclaude issue-watch status > /dev/null || echo ...`) working unchanged.
5. `docs/designs/issue-watcher-setup.md` FU list (15.3, FU-4 row): change "When a sink is chosen" to reflect the default sink and any remaining owner decision.
6. `docs/designs/issue-watcher-setup.md` section 8.1: keep the manual grep review of the shadow run, but add that `status` now surfaces bad streaks itself (it does not replace the review).
7. The runbook must keep the promise that a planned stop (disabled/not-enabled) and dry runs do not raise the alert (they are exit 0 / excluded), consistent with the existing "planned stop raises the staleness alert" note at line 556.

## 6. Acceptance criteria

Each criterion is checkable under `uv run pytest tests/issue_watch/` with fakes and temp files only; no network, no Orca, no real `gh`.

| AC | Criterion |
|---|---|
| A1 | Three live bad cycles (3, 4, 5, 6, 7 in any combination) make `status` exit 1 with `alert: true` and `consecutive_bad_cycles: 3`; before the third it exits 0. |
| A2 | A live good cycle after any number of bad cycles resets the streak to 0 and returns exit 0 (when the age is healthy). |
| A3 | The exit table is total: exits 0, 1, 2, 3, 4, 5, 6, 7, 75 each have a defined, test-pinned classification (reset / increment / ignore), including the boolean-exit rejection. |
| A4 | Dry-run cycles are excluded both ways: three dry-run bad cycles do not alert; a dry-run good cycle does not clear a live alert. |
| A5 | A streak crosses into rotation 1 when the current tail cannot decide it. If rotation 1 is absent and only one or two bad cycles remain, evidence is `short`, alert is false, and the exit follows age. Never invent a third bad cycle. |
| A6 | The whole `status` surface stays read-only: no mtime changes, no `audit.jsonl` creation, no lock (the existing FR-021 test extended to the reader). |
| A7 | Byte-tail bounding is observable: a log larger than the bound is not fully read (a fixture proves the read size), and a huge single line is skipped and counted. |
| A8 | Torn, non-JSON, unknown-kind and wrong-type lines are skipped, counted in `audit_skipped_lines`, and never raise. |
| A9 | The JSON contract is additive: every pre-existing field name and shape is unchanged; new fields are present in both text and JSON forms. |
| A10 | Exit mapping: 0 healthy+no alert; 1 stale age, alert, or undecidable evidence; 2 config; 6 store (takes precedence over audit findings). |
| A11 | The W6 acceptance check passes on a synthetic matching pair of audit sources plus a cron log with its `.1`, and fails/inconclusive on each mismatch class (missing source, empty selection, unknown reason, truncated coverage). |
| A12 | The W6 check contains no 24-hour shadow-run prerequisite and no switch-on action. |
| A13 | `slo_numbers` is fed by the shared reader and produces the four numbers from a rotated multi-file fixture, with `slo_complete: false` when retention is partial. |
| A14 | Repeated `status` calls over unchanged logs produce identical reports (idempotent, no hidden state). |
| A15 | No hostile log text (titles, bodies, stderr strings planted in audit/cron files) appears in status output; only fixed codes and counts are printed. |

## 7. Test plan and regression surface

New files under `/home/coder/workspaces/worktrees/IronClaude/issue-816/tests/issue_watch/`:

| File | Covers |
|---|---|
| `test_audit_reader.py` | The shared reader as a unit: oldest-first order, rotation set (`.4` to current), torn/unknown/skip counting, byte-tail bound (A7), boolean exit and wrong-type rejection, idempotence, read-only/mtime invariants (A6), `dry_run` exclusion is data-only here. |
| `test_health_streak.py` | The three-in-a-row rule as a pure function over reader output: the full exit table (A3), all matrix rows E1-E26, alert/healthy composition, no-time-window property. |
| `test_status_alert.py` | CLI-level: `status --json` and text forms with seeded audit files; exit mapping A10; A9 additive contract; A4 dry-run both ways; E13/E14 rotation; A14 idempotence; A15 no hostile text. |
| `test_shadow_acceptance.py` | The W6 checker: synthetic dual audit sources plus cron log and cron `.1`; the pass and each inconclusive class (A11), no 24-hour or switch-on coupling (A12). |
| `test_slo_report.py` | W12: the reader feeding `slo_numbers` over rotated files, `slo_complete` semantics, existing reducer behavior unchanged (A13). |

Existing tests that could regress and must stay green:

| File | Regression risk |
|---|---|
| `test_cli.py` | Highest risk. `test_status_json_has_exactly_the_design_fields` (line 893) pins the exact field set; `test_status_exit_code_follows_the_age_of_the_last_completed_cycle` (line 1078) pins exit by age; `test_status_is_unhealthy_when_no_cycle_ever_completed` (line 1090); `test_status_exits_6_for_*` (line 1104-1129) pins store precedence; `test_status_leaves_every_mtime_unchanged_and_creates_no_audit_file__fr021` (line 1140) pins read-only. The field-set and exit tests must be updated in the same change, deliberately, not left failing; the FR-021 and exit-6 tests must pass unchanged. |
| `test_slo_helper.py` | Medium. It calls `slo_numbers` directly with hand-built lines; a change that alters the reducer's contract breaks it. The reader must yield the same shape this file already builds (dicts, oldest first), so no reducer change is needed; any change to the reducer is out of scope. |
| `test_cycle.py` | Medium. `test_resolve_exit_*` (lines 980-1032) pins one exit per cycle; `test_exit_for_reads_the_reason_table__df41` (line 1079) pins reason-to-exit mapping; `test_every_exit_appends_one_cycle_line_and_one_decision_per_issue__ac14_fr020` (line 2252) and `test_exit_and_kind_follow_reason_table__df41` (line 2299) pin the audit line shape. The streak rule must read exactly what these tests pin, not a re-derived mapping. `status_report` signature and behavior changes also live here (status_report is defined in `cycle.py`). |
| `test_audit.py` | Low-medium. `test_reasons_pin_65_names` (line 226) and `test_reason_table_kind_and_exit` (line 235) pin the reason table; the reader must not add reasons or change kinds. Rotation tests (lines 558-614) pin `.1` to `.4` naming; the reader must consume that exact naming. |

Gates: `uv run pytest tests/issue_watch/ -v`, then `make test`, `make lint`, `uv run ruff format --check src/ tests/`.

## 8. Risks and limits

| Risk | Why it matters | Mitigation |
|---|---|---|
| R-1. Exit-classification choices are defaults, not owner decisions | Exits 1, 2 and 75 are outside the issue's named set; the owner may want crashes (1) to alert. | Ship the table behind tests, list OQ-2/OQ-3, make each row a one-line change; the classification lives in one pure function. |
| R-2. Blind spot: cycles that never reach `audit.jsonl` | `stderr_fallback` writes crash (1), exit 2 before `state_dir` is known, and exit 6 `state_dir_unwritable` to stderr only, never the log; the rule cannot see them. Exit 6 from an unreadable store already exits 6 in `status`. | Document as a known limit (matrix row E26 partially covers the recorded case); do not fix here. The freshness check catches total silence. |
| R-3. False negative across rotation plus a torn line | Rotation can cut the window; a torn line can hide the decisive good cycle, producing a false alert or a missed one. | Decidability classes (`short`, `limited`) and null alert rather than a guess; read rotation 1 when needed; skip-and-count policy is deterministic. |
| R-4. Exit-code collision | A new alert exit must not collide with 2 (config) or 6 (store), and must stay distinct from the unhealthy-1 meaning. | Reuse exit 1 only; the reason list disambiguates stale-age vs alert vs undecidable. |
| R-5. Contract drift between design text and code | Design 10.2 and the exit table are a published contract; updating code only breaks the next reader's trust. | Both docs change in the same PR (section 5); the field-set test is updated deliberately. |
| R-6. The field-set pin makes additive changes look like breakage | `test_status_json_has_exactly_the_design_fields` asserts set equality; adding `alert` fails it. | Update that test in the same change; add a separate test pinning the new fields' names so later additions are also deliberate. |
| R-7. Consumers keying on exit 1 meaning "stale age only" | An existing monitor treats exit 1 as staleness; adding alert-on-exit-1 changes its meaning. | Document in the runbook that exit 1 now means "needs attention" with reasons in the report; the one-line cron check keeps working, only its meaning widens. |
| R-8. Performance on a big log | Reading the whole 5 MiB file per status call on a 5-minute cron is wasteful. | NFR-2 byte-tail bound; fixture proves the bound (A7). |
| R-9. Over-reading cron log text | The W6 checker reads operator cron text; copying it into output could leak issue titles or hostile text. | Fixed codes and counts only (A15, NFR-3.4). |
| R-10. Scope creep into W11 | The reader and the retry feature touch the same files; a builder may be tempted to add the retry. | Section 1 gates W11 on a live test; the acceptance criteria contain no retry behavior. |

## 9. Owner questions and recommended answers

| # | Question | Recommended answer |
|---|---|---|
| OQ-1 | Alert sink: status exit only, or also a marker file / GitHub comment / Slack? | Status exit only (Q2 at `issue-watcher.md:873` answered "default: no new infrastructure"). Cron mail or a polling monitor already covers delivery; add a second sink only when a real miss is observed. |
| OQ-2 | Do exits 1 (crash) and 2 (config) reset, count as bad, or leave the streak unchanged? | Leave unchanged (neutral). They are outside W8's named set {3,4,5,6,7}, and the existing age check plus a crashed process's own failure exit already surface them. Changing either to "bad" later is a one-line change with tests. |
| OQ-3 | Does exit 75 (`lock_held`, a skipped overlap) reset, count as bad, or pass through? | Pass through (neutral). It is not a result of the cycle; counting it bad would alert on a benign overlap, and resetting on it would hide real bad cycles. |
| OQ-4 | Is a cycle that did no work (no repos due, exit 0) a cycle for the rule? | Yes: it is an exit-0 cycle and resets the streak. The watcher being alive and completing is the signal the rule wants. |
| OQ-5 | Which history counts when the log rotated mid-run? | Current file plus rotation 1 is enough to decide a streak in all realistic cases; if that is still undecidable, report `short`/null alert rather than guessing. Do not require reading all five files for W8 (W12's seven-day numbers may read more, still bounded). |
| OQ-6 | What is the per-file byte-tail bound? | 1 MiB per file: far above the ~300 bytes a cycle line needs times three, far below the 5 MiB rotation size, so a status call is cheap. The number is a tunable constant, not a config knob. |
| OQ-7 | Do W8 and the W6 acceptance check ship as one change, and are W9-W15 split into separate issues? | Ship the reader + W8 + W6 check as one change (they share the reader and the docs); split W12 into the same change only because it is one call site. Split W9, W10, W11, W13, W14, W15 into their own issues with their triggers in the body. |
| OQ-8 | Is W12 in scope here? | In scope only as "the reader feeds `slo_numbers` and `status` exposes the four numbers with `slo_complete`". The seven-day review itself is an owner action after live days, not code. |
| OQ-9 | When evidence is undecidable, should status exit 1 or 0? | Exit 1 with `alert: null` only for `limited` or `error` (the rule cannot run). A fully read `short` or `missing` history with fewer than three bad cycles exits by age, usually 0. Do not treat "not enough cycles yet" as an alert. |
