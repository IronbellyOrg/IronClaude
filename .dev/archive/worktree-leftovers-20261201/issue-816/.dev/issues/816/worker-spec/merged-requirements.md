---
adversarial_status: partial
convergence_score: 1.00
convergence_note: "debated points only (72 of 72 agreed under the 2-of-3 rule, coverage 0.90); the invariant-probe gate BLOCKED convergence"
unaddressed_invariants: [INV-001, INV-025]
unresolved_conflicts: [C-012, X-013, C-015, C-016, X-006]
source: seed-brief.md
topic: "issue 816"
handoff: design
---

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant A -->
<!-- Merge date: 2026-12-01 -->

<!-- Source: Base (original) -->
# Requirements specification: issue 816 (W8 three-bad-cycle alert, W6, W9 to W15)

<!-- Source: Base (original, modified) - status line gains "no code is written by this document" per Change #8 (Variant B, line 4) -->
Status: draft requirements; no code is written by this document. Base: worktree `issue-816` at HEAD 2ca358630.
Every path, symbol and line below was re-read in this worktree on 2026-12-01, except the items marked
UNVERIFIED or "debate evidence".

<!-- Source: Base (original, modified) - new block added at merge per the task brief; wording of the not-accepted-as-risk rule from the refactor plan -->
## Status of this document

- This is a requirements specification for design handoff.
- It was produced unattended (auto-approved merge plan). The auto-approval covers the merge plan only; it is not an owner answer to any open question.
- Two HIGH invariant findings were resolved only as requirements or owner questions, not accepted as risk: INV-001 (the alert is level-triggered, so an intermittent fault can be missed; FR-11, FR-12, OQ-I1) and INV-025 (zero-setup `run-all` keeps one config and one `state_dir` per repository; FR-13, FR-14, OQ-I2).
- No residual risk from the invariant probe is accepted silently. INV-019 and INV-027 (MEDIUM) have requirement text (FR-15, FR-16, FR-17) plus OQ-2 and OQ-I3; INV-008 and INV-022 (LOW) have requirement text (FR-18, FR-19) plus OQ-I4. The five dissent points are OQ-D1 to OQ-D5.
- Where the debate reached a 2-of-3 majority with a written dissent (C-012, X-013, C-015, C-016, X-006), the text keeps the majority form as the interim default and the owner question in section 9 states the competing options and the recommended answer. No product choice is settled silently.

<!-- Source: Variant B, Section 1.2 and header - merged per Change #8 -->
## Terms

- **W6, W8 to W15**: the numbered items of issue 816.
- **FU-n**: a follow-up row of the design's FU table (`docs/designs/issue-watcher.md:861-871`; FU-4 is at line 863).
- **SLO**: the four NFR-013 numbers returned by `slo_numbers` (`SloNumbers`, `cycle.py:1639`).
- **FR-021**: the design rule that `status` changes no file's mtime. It is a rule of the design document, not an FR of this specification (this specification numbers its own rules FR-1 and up). The W11 row writes it as FR-21.
- **S17**: the live-test stage named in the runbook. UNVERIFIED: no match for `S17` was found under `docs/designs/` on 2026-12-01; the name comes from debate evidence.

## 1. Scope and split

The design goal is one audit-log reading layer with two seams: a byte-bounded tail reader that knows the
log format and rotation (owned by `audit.py`, next to the writer), and pure reducers over its output
(owned by `cycle.py`, next to `status_report` and `slo_numbers`). W8, W6 and later W12 are reducers; none
of them opens a file itself. New consumers add a reducer, not a reader.

<!-- Source: Base (original, modified) - table kept; W11 row gains the no-second-session rule per Change #8 (Variant B, section 1.2 W11 row); W15 split into two rows per Change #23 (Variant B, section 1.2 rows W15) -->
| Item | Decision | Trigger or gate | Reason |
|---|---|---|---|
| Reader (shared) | Build now, first | none | W6, W8 and W12 all need it |
| W8 (FU-4) three-bad-cycle alert | Build now | none | exit-code sink needs no infrastructure |
| W6 (from #814) shadow-run acceptance check | Build now, same PR as the reader | none | second consumer proves the reader seam |
| W12 SLO caller (FU-10) | Build later | 7 days live | a 7-day window needs a larger byte budget than `status` should spend |
| W13 store size bound (FU-11) | Build later | `dispatch.json` above 1 MiB | no pruning code exists; `record.reset_entry` (record.py:741) is the only remover |
| W14 local-disk allow-list (FU-12) | Build later | per-host facts gathered | a deny-list already exists (`NETWORK_FS_TYPES`, cycle.py:50-52) |
| W9 ETag reads (FU-5) | Build later | call budget under pressure, with live numbers | no ETag code exists |
| W10 permission mode (FU-6) | Needs live test | live Orca session; before a second approver | behaviour of launched session unobserved |
| W11 one launch retry (FU-8) | Needs live test | FU-1 confirms the retry command | operation-id key paths are `[PROPOSAL, UNVERIFIED]` (launch.py:76); a retry must never create a second session (FR-21) |
| W15 part: runbook section 12 and the FU-4 rows | Build now, same change | none | the documentation changes of section 5 |
| W15 full runbook rewrite | Needs live test | after the S17 live tests | steps must be captured, not invented |

Out of scope: any alert transport (mail, Slack, GitHub comment), a daemon, a scheduler, a new lock.
Under zero-setup `run-all`, W8 is per configuration (FR-13); how the alert is obtained for N repositories is OQ-I2.

<!-- Source: Variant B, Section 1.1 - merged per Change #21 (softened) -->
### 1.1 What W8 adds

`status` already exits 1 when the last completed cycle is older than 900 s (`HEALTH_AGE_S`, verified `cycle.py:45`). At the 5-minute cadence that fires about when the third or fourth bad cycle ends (`900 + d3 - dG` seconds after the last good stamp, depending on run times). W8 adds the failure reason and an alert that does not depend on the cron cadence. The spec says `status` exits non-zero; it never says the owner is alerted, because nothing in the repository runs `status` on a schedule (INV-024).

<!-- Source: Variant B, Section 4 ("Do NOT build", "Order of work") - merged per Change #22 -->
### 1.2 Do not build, and order of work

Do not build:

- no daemon, scheduler, marker file, GitHub comment or chat sink;
- no new exit code and no new verb;
- no second reader and no copy of `slo_numbers` logic;
- no reading of `.2` to `.4` for W8;
- no change to `resolve_exit`, `REASON_TABLE` or `cycle_line`;
- no per-reason weighting or time window;
- no W12 caller.

Order of work: (1) reader and its tests; (2) rule and table tests; (3) `status_report` field and `cli.py` exit; (4) W6 reducer; (5) docs. Each step leaves `uv run pytest tests/issue_watch/ -v` green.

## 2. Functional requirements

<!-- Source: Variant B, Section 4 (reader as a method using self.path) and FR-5 (both files every call), Variant C, FR-3 - merged per Changes #1 and #9 -->
**FR-1 Shared tail reader.** Add the method `AuditLog.read_tail(self, *, budget_bytes: int =
STATUS_TAIL_BYTES) -> AuditTail` (section 4). Read the tail of `audit.jsonl` first, then the tail of
`audit.jsonl.1` with whatever is left of the one budget, on every call; never `.2` to `.4` for W8. Lines are
returned oldest first, as dicts, the input shape `slo_numbers(lines, doc, now)` (cycle.py:1659) expects.
The read is read-only: plain `open(path, "rb")`; a `FileNotFoundError` reads as an empty file; the reader never
calls `append` (it opens with `O_CREAT`) or `rotate_if_needed` (documented "call only with the lock held";
`def` at `audit.py:149`); the `AuditLog` constructor creates nothing.

<!-- Source: Base (original, modified) - eligibility and torn-line rules replaced per Change #14 (Variant C, FR-2, NFR-2.2, E18, E20; debate R2-A N1, N8; R2-B rows 4, 11); skipped_lines is a diagnostic per Change #34 (INV-008) -->
**FR-2 Line tolerance and eligibility.** A line is eligible for the streak only when it is a JSON object with
`kind == "cycle"`, `type(exit) is int` (a bool is rejected) and `dry_run is False`. The reader skips, and
counts in `AuditTail.skipped`, mid-file lines that do not parse: bytes that do not decode as ASCII (the
writer encodes ASCII, audit.py:126-128), text that is not JSON, JSON that is not an object, and an object
without a string `kind`. A final line without a trailing newline is skipped and not counted (it may be an
append in flight). The first line of a slice is dropped and counted (as in the base) only when the look-behind byte is not `\n`. A glued
line is never searched for an inner `{`. A single line longer than the budget is skipped without buffering
it. Unknown `kind` values are returned, not skipped; reducers ignore what they do not know.
`skipped_lines` is a diagnostic; it never changes the exit (INV-008, FR-18).

<!-- Source: Base (original, modified) - cycle_id de-duplication dropped per Change #10 (debate R2-A row 13 and N3; R2-B row 14); interim default is the majority form, dissent R2-C N3 is OQ-D1 -->
**FR-3 Rotation race.** The reader opens `audit.jsonl` before `audit.jsonl.1`, sizes each from its open handle,
and stays within one budget below `ROTATE_BYTES` (NFR-3). A missing file is an empty file. Interim default
(majority): no identity comparison. This default is pending OQ-D1; the recommended answer is one
`(st_dev, st_ino)` comparison of the two handles, and on a match the reader does not use `.1` and sets
`window_complete` false, with no reopen. If the owner accepts it, the edit is one sentence in FR-3 and one AC.
`cycle_id` cannot be the guard: decision lines and `stderr_fallback` lines carry none (INV-006).

<!-- Source: Base (original, modified) - default bad set and ALERT_EXITS constant per Change #11 (Variant C, FR-2 table; Variant B, FR-7 ALERT_EXITS); unknown-int row replaced per Change #12 (Variant C, FR-2; debate R2-B E1) -->
**FR-4 Cycle classification.** One table in `cycle.py`, `STREAK_CLASS`, maps a cycle line to `bad`, `good`
or `neutral`. Only lines eligible under FR-2 are classified; all other kinds are ignored. The default bad
set is the literal exits 3 to 7: one editable constant, `ALERT_EXITS = frozenset({3, 4, 5, 6, 7})`, sits
beside the reducer. The runbook says "meaning exit 3, 4, 5, 6 or 7" (verified `issue-watcher-setup.md:558`).
The table:

| Exit | Reasons (from `REASON_TABLE`, audit.py:26-110) | Class | Effect on streak |
|---|---|---|---|
| 0 | `cycle_complete` | good | resets to 0 |
| 0 | `disabled`, `disabled_mid_cycle`, `not_enabled` | neutral | unchanged (planned stop says nothing about health) |
| 1 | `cycle_crashed` | neutral | unchanged; unreachable in `audit.jsonl` because `cycle_crashed` is written to stderr only (verified `cli.py:130-136`) |
| 2 | `config_invalid`, `approvers_invalid`, `platform_unsupported`, `worktree_invalid`, `origin_mismatch`, `orca_not_found`, `account_id_mismatch` | neutral by default | unchanged; counts bad (+1) when the owner adds 2 to `ALERT_EXITS` (see OQ-2, FR-15) |
| 3 | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed` | bad | +1 |
| 4 | `truncated`, `discovery_duplicate` | bad | +1 |
| 5 | `rate_limited`, `rate_limit_clamped` | bad | +1 |
| 6 | `store_invalid`, `store_missing`, `lock_missing`, `lock_invalid`, `state_dir_unwritable` | bad | +1 |
| 7 | resolved from entry reasons `prompt_invalid`, `revalidation_transient`, `spawn_error`, `launch_unknown` | bad | +1 |
| 75 | `lock_held` | neutral | unchanged (skipped overlap, not a result) |
| any other int | not in the table | neutral | unchanged; counted in `unknown_exits` (a diagnostic inside `cycle_streak`), never good and never bad |

The rule keys on `exit`, because `resolve_exit` (cycle.py:493-504) folds all conditions of a cycle into one
exit by precedence 2, 6, 7, 5, 3, 4; it reads `reason` only to split exit 0 (see FR-15).

<!-- Source: Variant B, FR-6 and Variant C, FR-2 - merged per Change #13 -->
Only lines with `dry_run is False` are classified; a dry-run line neither raises nor clears the streak (see OQ-3).

<!-- Source: Base (original, modified) - count capped at 3 per Change #15 (Variant C, FR-2); no-time-window sentence per Change #29 (A-010, INV-011) -->
**FR-5 Streak rule.** Walk classified lines newest to oldest, skipping neutral ones. `count` is
`min(run, 3)`, where `run` is the number of bad lines before the first good line; the spec says "3 means 3 or
more", because an uncapped count depends on how much log the budget covered. `alert` is
`count >= STREAK_THRESHOLD` with `STREAK_THRESHOLD = 3`. A cycle that did no work but ended `cycle_complete`
is a good cycle; "no repos due" has no separate reason. There is no time window: three bad lines separated
only by neutral lines alert even if days apart; "in a row" means "with no completed cycle in between"; the age
rule is the only time guard. The alert is level-triggered (FR-11).

<!-- Source: Base (original, modified) - decided-window sentence per Change #9 (Variant C, FR-3 "A neutral exit does not count toward the three-outcome target") -->
**FR-6 Window completeness.** The window is decided when the walk, after skipping neutral lines, reaches a
good line or counts three bad lines; otherwise `window_complete` is false. When the visible lines end first
(fresh install, budget spent, `.1` absent or already cut), `window_complete` is false and the streak cannot
raise the alert by itself. A log cut by rotation therefore never invents an alert and never hides one that the
visible lines prove.

<!-- Source: Base (original, modified) - count range per Change #15, evidence field per Change #17 (Variant C, FR-4; debate R2-C on X-017), text line per Change #18 (Variant C, C-030 stance), exit precedence per Change #19 (Variant B; debate R2-B E5, E8; INV-005, INV-020) -->
**FR-7 Status fields and exit.** `status_report` gains one additive key, `cycle_streak`, an object with
`count` (int, 0..3), `alert` (bool, never null), `last_bad_reason` (closed-table token or null),
`window_complete` (bool), `skipped_lines` (int), `unknown_exits` (int, FR-4) and `evidence` (string, below).
`evidence` is a diagnostic with one of: `complete` (decided: a good line or three bad lines seen), `short` (all
retained history read, undecided), `limited` (budget spent, undecided), `missing` (no audit file), `error`
(read failed). `window_complete` stays and equals `evidence == "complete"`. `healthy` keeps its current
meaning (age at most `HEALTH_AGE_S` = 900, cycle.py:45). `status` exits 1 (`_EXIT_UNHEALTHY`, cli.py:36)
when `not healthy or cycle_streak.alert`; the one changed line is the exit line of `status_command` (the
`def` is at `cli.py:182`, the current exit line at `cli.py:197`). Exit 6 on `StoreError` and 2 on config
error are unchanged. The text form always prints `bad cycles in a row: <count>`, plus ` (alert)` when set and
` [evidence: <code>]` when the evidence is not `complete`. This line is mandatory because `_print_status`
(`cli.py:152`) prints `healthy: yes` while the exit can be 1 (INV-021). When `audit` is None, as existing
tests pass (test_cli.py:1006, :1031), `cycle_streak` is the default `{count: 0, alert: false,
last_bad_reason: null, window_complete: false, skipped_lines: 0, unknown_exits: 0, evidence: "missing"}`.
Exit precedence follows call order: `status_report` reads the audit tail after `_read_store_doc`
(`cycle.py:1585`), so a `StoreError` (exit 6) wins with no extra branch. The reader and the reducers contain
`RecursionError`, `UnicodeError`, `ValueError` and `OSError`; no exception other than `StoreError` leaves
`status_report`, because `status_command` catches only `StoreError` and any other traceback would exit 1,
the alert code.

<!-- Source: Base (original, modified) - interim default kept in the majority form, evidence and missing-versus-error rule per Change #20 (Base FR-8; Variant C, E23 as dissent) -->
**FR-8 Unreadable log.** A `PermissionError` or other `OSError` other than `FileNotFoundError` on open or read
sets `window_complete` false, sets `read_error = "audit_unreadable"` (a key of `cycle_streak`) and
`evidence = "error"`, and the exit is decided by `healthy` and `alert` alone; it never raises out of
`status_report`. `FileNotFoundError` is `missing`, never `error`. This default is pending OQ-D4. The
recommended answer is exit 1 on an actual read error (with `healthy` unchanged and `alert` false); if
accepted, the exit rule becomes `not healthy or alert or evidence == "error"` and AC-12 changes to expect
exit 1. The rationale for the recommendation is in OQ-D4.

**FR-9 Alert sink.** The default sink is the exit code of `status`, consumed by the existing one-liner of
the runbook (issue-watcher-setup.md:550-552) from cron mail or any monitor that polls. The watcher writes no
marker file, posts nothing and adds no transport. A future sink is a wrapper around `status --json`, outside
the package.

<!-- Source: Variant C, FR-5 - merged per Change #24 (sink caveats) -->
A check that runs inside the watched workspace is silent when that workspace is stopped; run the poller
elsewhere (verified `issue-watcher-setup.md:557`). Every check while unhealthy or alerting returns non-zero;
de-duplication belongs to the monitor. See FR-12 for the polling cadence a slow poller needs and FR-14 for
`run-all` deployments.

<!-- Source: Base (original, modified) - public JSON cron reader dropped per Change #4 (Variant C, FR-1, FR-6; cron is not JSON); ShadowVerdict and inconclusive classes per Change #5 (Variant C, FR-6, A11/A12; Variant B, D-6); #814 quotation per Changes #5 and #29 (A-013, X-025) -->
**FR-10 W6 acceptance check.** Add a pure reducer `cycle.shadow_acceptance(lines, cron_lines)` returning a
`ShadowVerdict` (section 4) with the failing items. "Named reason" means every `cycle` line in the window
carries a `reason` that is a key of `audit.REASONS` (audit.py:112).

- The cron log is mixed text, not JSON. There is no public JSON cron reader (no `read_jsonl_tail`). One
  private byte-tail helper in `audit.py` returns complete raw lines for a path and a budget;
  `AuditLog.read_tail` parses JSON on top of it for `audit.jsonl`. The W6 reducer receives raw cron lines,
  recognises only `stderr_fallback` JSON lines (`audit.py:389`), counts all other text, and never echoes it.
- Inputs are supplied by the caller: the `state_dir` of each audit source, one cron log path, and each
  source's `.1`; no file names are invented. The audit log of each `state_dir` is read through the FR-1
  reader; the cron log and its `.1` file are read through the private helper.
- A missing source, an empty selection, an unknown reason or truncated coverage gives `inconclusive`, never
  `pass`. Two repositories are never merged into one W8 streak. Output is counts and closed codes only. There
  is no 24-hour minimum and no switch-on action; wording follows #814: no 24-hour shadow run, not a switch-on
  blocker.
- The #814 comment that defines this wording is quoted or linked in the spec; none of the three drafts read
  it (A-013, X-025). UNVERIFIED until the comment is quoted or linked here.

<!-- Source: Base (original, modified) - new subsection holding the invariant gap-fill requirements per Changes #30, #31, #32, #33, #34 (invariant-probe.md INV-001, INV-025, INV-019, INV-027, INV-008, INV-022); the plan's requirement wording is kept and numbered FR-11 to FR-19 -->
### 2.1 Invariant gap-fill requirements

Each requirement below carries the invariant-probe ID it answers. A product choice stays an owner question
in section 9; nothing beyond the text of these requirements ships before the question is answered.

<!-- Source: Base (original, modified) - INV-001 (HIGH) requirement text per Change #30 -->
**FR-11 Level-triggered alert (INV-001-R1, HIGH).** `alert` is level-triggered. It is true only while the
newest decided run has three or more bad cycles. One `cycle_complete` clears it, as the issue requires
("exits clean after a later good cycle"). `status` stores no alert state. Finding: the streak is rebuilt from
the log on every call and keeps no state; with exits 3, 3, 3 then one `cycle_complete` (for example a flaky
`gh_timeout`), `alert` is true for about one cycle period and then false, and the age rule does not fire
because the good cycle re-stamps. Whether a cleared run stays visible is OQ-I1.

**FR-12 Poller cadence (INV-001-R2, HIGH).** To see every alert, the poller must run `status` at least once
per cycle period (the cron cadence, 5 minutes in the runbook). A slower poller can miss a run of three bad
cycles that one good cycle cleared. This sentence is carried by FR-9 and by runbook section 12.

<!-- Source: Base (original, modified) - INV-025 (HIGH) requirement text per Change #31 -->
**FR-13 One configuration per `status` call (INV-025-R1, HIGH).** W8 is per configuration. One `status` call
reads one config and that config's one `state_dir`; it never merges repositories (A-008). Finding
(re-verified): `cli.py:33` `_DEFAULT_CONFIG = "~/.config/superclaude/issue-watch.json"`; `generate.py:249`
`state_dir = base.state_dir.expanduser() / "issue-watch" / name` and `generate.py:258` writes it into each
repository's config; `run-all --config-dir` (`cli.py:439-445`, default `generate.DEFAULT_CONFIG_DIR`) "Holds
issue-watch-defaults.json and issue-watch.d/". A bare `status` therefore reads one stream or none, and exits 2
when the default config does not exist.

**FR-14 Per-repository check under `run-all` (INV-025-R2, HIGH).** Runbook section 12 says: "Under zero-setup
`run-all`, check each repository: run `superclaude issue-watch status --config <file>` for every
per-repository config that `run-all` generated under its `--config-dir`, and raise the alert when any call
exits non-zero. A bare `status` checks only `~/.config/superclaude/issue-watch.json` and exits 2 when that
file does not exist." The generated file pattern, confirmed against `generate.py` (`ensure_config`, lines
199-211): `<config dir>/issue-watch.d/<name>.json`, with a sibling `<name>-approvers.txt` that the loop must
not pass to `--config`; the default config dir is `~/.config/superclaude` (`generate.DEFAULT_CONFIG_DIR`,
`generate.py:41`; `SUBDIR = "issue-watch.d"`, `generate.py:43`). The runbook loop therefore iterates the
`*.json` files of `issue-watch.d/`. How the alert is obtained for N repositories is OQ-I2.

<!-- Source: Base (original, modified) - INV-019 (MEDIUM) requirement text per Change #32 -->
**FR-15 Exit 2 can mask a 3 or 4 failure (INV-019-R1, MEDIUM).** The rule keys on the one resolved exit
(A-005). `resolve_exit` (`def` at `cycle.py:493`) applies precedence 2, 6, 7, 5, 3, 4 and the cycle line
carries only the winner. Under the default, exit 2 is neutral; because exit 2 outranks 3 and 4, a cycle with
an auth or discovery failure that also hit an exit-2 stop (for example `origin_mismatch` or
`orca_not_found`) does not count. The rule never reads decision or entry lines to recover masked
conditions. Whether this ordering occurs on a real path was not enumerated. The owner decision is folded into
OQ-2; the recommended answer there is to count recorded exit 2 as bad.

**FR-16 Enumerate exit-2-after-3-or-4 paths (INV-019-R2, MEDIUM).** Implementation step 1 of the order of work
(section 1.2): list the code paths that raise exit 2 after a 3 or 4 condition in the same cycle, and record
the result in the spec.

<!-- Source: Base (original, modified) - INV-027 (MEDIUM) requirement text per Change #33 -->
**FR-17 Dispatcher-level non-runs (INV-027-R1, MEDIUM).** R-1 and runbook section 12 list the dispatcher-level
non-runs beside the `once`-level list of R-1, and say the age rule is the only guard for them. Under
`run-all` these write no cycle line: `account_rate_wait` (`dispatch.py:400-401`), `not_enabled`,
`config_unreadable`, `config_invalid` and precheck failures (`dispatch.py:447-463`), `loop_cap`
(`dispatch.py:470-471`), a killed child (`dispatch.py:486-493`), and a tick dropped by `flock -n`
(`issue-watcher-zero-setup-coder-handoff.md:23`). W8 stays at its last value and only the 900 s age rule can
fire, at a cadence the dispatcher does not guarantee. `run-all` itself already exits 1 when a child fails
(verified `cli.py:414-423`), so cron mail on `run-all` covers the killed-child case. Whether W8 also counts
dispatcher-level failures is OQ-I3.

<!-- Source: Base (original, modified) - INV-008 and INV-022 (LOW) requirement text per Change #34 -->
**FR-18 Damaged lines never change the exit (INV-008, LOW).** `skipped_lines` is a diagnostic; it never
changes the exit (FR-2). The runbook one-liner discards stdout, so damage that hides a bad cycle is invisible
to an exit-only consumer. Whether damage inside the decided window should change the exit is OQ-I4.

**FR-19 Second form of the runbook one-liner (INV-022, LOW).** The one-liner `superclaude issue-watch status >
/dev/null || echo "issue watcher needs attention"` (verified `issue-watcher-setup.md:551`) cannot tell a
stale stamp from a bad streak, or exit 2 and 6 from either. Runbook section 12 keeps that line and adds a
second form that passes the `status` text into the alert, for example `out=$(superclaude issue-watch status)
|| echo "issue watcher needs attention: $out"`. No product choice.

## 3. Non-functional requirements

- **NFR-1 Read-only.** The reader opens files with `open(path, "rb")` only; it never creates, renames,
  truncates or touches a file, so no mtime changes (FR-021 holds). It never calls `rotate_if_needed`.
- **NFR-2 Lock-free.** No `flock`, no lock file read; `status` stays runnable while `once` holds the lock.
<!-- Source: Base (original, modified) - unsourced claim replaced and race preconditions appended per Change #6 (debate R2-A N3, N8; R2-B row 2; R2-C N5; A-006) -->
- **NFR-3 Bounded bytes.** Total bytes read per call is at most `budget_bytes`, split current file first.
  `STATUS_TAIL_BYTES = 256 KiB` for `status` (a constant in `audit.py`). The 256 KiB budget is unmeasured
  (A-006); when it does not reach a decision, `window_complete` is false and the evidence code says why
  (FR-7); tune after FU-1 shows real line sizes. Memory is O(`budget_bytes`); the reader seeks to
  `size - remaining`, never reads the file head. File size comes from `os.fstat` on the open handle, never
  `os.stat(path)`. A pin test asserts `STATUS_TAIL_BYTES < audit.ROTATE_BYTES` (`ROTATE_BYTES = 5 * 1024 *
  1024`, verified `audit.py:114`). The one look-behind byte that decides whether the first line is partial is
  charged to the same budget. Bytes are counted across both handles. At most two successful opens and no retry
  loop.
<!-- Source: Base (original, modified) - containment rule appended per Change #19 (debate R2-B E5, E8; INV-005, INV-020) -->
- **NFR-4 Torn-line tolerance.** No input byte sequence raises out of the reader except `OSError` on open,
  which FR-8 contains. Proven by a property test over random truncation points. The reader and the reducers
  also contain `RecursionError`, `UnicodeError` and `ValueError` (FR-7), so that no exception other than
  `StoreError` leaves `status_report`.
- **NFR-5 Determinism.** Reducers are pure functions of `(lines, now)`; no clock, no I/O, no globals beyond
  constant tables. This keeps W8, W6 and W12 unit-testable without a `state_dir`.
- **NFR-6 Import boundary.** `audit` keeps its empty rule in `tests/issue_watch/test_module_boundaries.py`
  (stdlib only, line 55); `cycle` already may import `audit` (lines 67-70). No new module, so no new rule
  and no change to design section 5.3.
<!-- Source: Variant C, NFR-3.3, NFR-3.4, A15 - merged per Change #16 (appended to base NFR-7) -->
- **NFR-7 Output hygiene.** `cycle_streak` carries only ints, bools and closed-table reason tokens, keeping
  the `status_report` promise "only typed scalars are returned, never issue text" (cycle.py:1580).
  `last_bad_reason` is emitted only when it is a key of `audit.REASONS` (verified `audit.py:112`), else the
  fixed token `unknown_reason`. The evidence code (FR-7) is one of its five closed values. No `eval`, no
  shell, no regex with unbounded backtracking on log content.

## 4. Module and interface sketch

<!-- Source: Base (original, modified) - reader moved onto AuditLog per Change #1 (Variant B, section 4); public read_jsonl_tail replaced by a private raw-line helper per Change #4 (Variant C, FR-1, FR-6); ShadowVerdict added per Change #5 (Variant C, FR-6, A11/A12); evidence, unknown_exits and ALERT_EXITS per Changes #11, #12, #17 -->
```python
# audit.py  (format owner: writer, rotation constants and reader live together)
STATUS_TAIL_BYTES = 256 * 1024

@dataclass(frozen=True)
class AuditTail:
    lines: tuple[dict, ...]          # oldest first
    skipped: int                     # torn, non-ASCII, non-JSON, non-object, no kind
    files_read: tuple[str, ...]      # basenames, e.g. ("audit.jsonl.1", "audit.jsonl")
    exhausted: bool                  # True: budget spent (evidence "limited"); False: all retained history read ("short")
    read_error: str | None           # "audit_unreadable" or None

def _tail_raw_lines(path: Path, budget_bytes: int) -> tuple[list[bytes], int]:
    """Private. Complete raw lines of one file, oldest first, and bytes read (FR-2, NFR-3).
    The name is illustrative. No JSON parsing; the cron log is mixed text (FR-10)."""

class AuditLog:
    def read_tail(self, *, budget_bytes: int = STATUS_TAIL_BYTES) -> AuditTail:
        """audit.jsonl, then audit.jsonl.1 with the remaining budget, on every call (FR-1 to FR-3).
        Parses JSON on top of _tail_raw_lines."""

# cycle.py  (reducers next to status_report and slo_numbers)
STREAK_THRESHOLD = 3
ALERT_EXITS = frozenset({3, 4, 5, 6, 7})   # default bad set (FR-4); add 2 only on the owner's OQ-2 answer
StreakClass = Literal["bad", "good", "neutral"]
_NEUTRAL_EXIT0_REASONS = frozenset({"disabled", "disabled_mid_cycle", "not_enabled"})
_NEUTRAL_EXITS = frozenset({75})

def classify_cycle(line: dict) -> StreakClass | None: ...   # None: not a classifiable cycle line

@dataclass(frozen=True)
class CycleStreak:
    count: int                       # 0..3 (FR-5)
    alert: bool                      # never null
    last_bad_reason: str | None      # closed token or "unknown_reason" (NFR-7)
    window_complete: bool            # equals evidence == "complete"
    skipped_lines: int
    unknown_exits: int               # FR-4
    evidence: Literal["complete", "short", "limited", "missing", "error"]
    read_error: str | None = None
    def as_json(self) -> dict: ...

@dataclass(frozen=True)
class ShadowVerdict:
    result: Literal["pass", "fail", "inconclusive"]
    coverage: dict[str, int]
    mismatches: dict[str, int]
    codes: tuple[str, ...]

def cycle_streak(lines: Iterable[dict], *, skipped: int = 0) -> CycleStreak: ...
def shadow_acceptance(lines: Iterable[dict], cron_lines: Iterable[str]) -> ShadowVerdict: ...
```

`status_report` calls `audit.read_tail()` (the default argument avoids reaching the module constant through the
shadowed name) when `audit is not None`, feeds `cycle_streak`, and adds `cycle_streak.as_json()` to its return
dict. This is `AuditLog.read_tail(self, *, budget_bytes: int = STATUS_TAIL_BYTES) -> AuditTail`: in
`status_report` (`cycle.py:1562-1564`) the parameter `audit: audit.AuditLog | None` shadows the module, so
`audit.read_tail` resolves on the instance. `status_command` (the `def` is at `cli.py:182` and the exit line
at `cli.py:197`) changes one line:
`sys.exit(0 if report["healthy"] and not report["cycle_streak"]["alert"] else _EXIT_UNHEALTHY)`.

Extension points, each needing no reader change: W12 calls `read_tail` with a 7-day budget and feeds
`slo_numbers`; a new exit code adds one row to the classification and fails the pin test until it does;
an external sink wraps `status --json`; a cron-log blind-spot check reuses the private raw-line helper through
a reducer that receives raw cron lines (FR-10).

<!-- Source: Variant C, Section 4 (E1 to E26) - merged per Change #27, relabelled to the merged rules -->
## 4a. Edge-case matrix

Sequences are written oldest to newest. Results follow the merged rules FR-1 to FR-8; where a row and a rule
disagree, the rule wins.

"Exit" means the exit code of `status`; "by age" means `0 if healthy else 1` as today. `count` is the
`cycle_streak.count` of FR-5, `evidence` the code of FR-7.

| ID | Case (oldest to newest) | Result under the merged rules |
|---|---|---|
| E1 | Log absent or empty | `alert` false, `evidence` missing, exit by age; byte-identical reports with frozen inputs; not a store error |
| E2 | One exit-0 `cycle_complete` | count 0, `evidence` complete, exit 0 |
| E3 | One exit 5 | count 1, `evidence` short, no alert, exit by age |
| E4 | Bad, bad, then one good (exit 0 `cycle_complete`) | count 0, no alert, exit by age |
| E5 | Exits 3, 4, 5 (live) | count 3, alert, `evidence` complete, exit 1 |
| E6 | Three bad lines, then a torn final line without a newline | the torn line is skipped and not counted; count 3, alert, exit 1 |
| E7 | Bad, torn mid-file line, bad, bad | the torn line is skipped and counted in `skipped_lines`; the three intact bad lines stay consecutive; count 3, alert, exit 1 |
| E8 | Unknown `kind` line (`entry`, `note` or a future kind) between bad cycles | returned by the reader, ignored by the reducer: not counted, not a gap, not in `skipped_lines`; count unaffected |
| E9 | Bad, 75, bad, 75, bad | 75 is neutral; count 3, alert, exit 1 |
| E10 | Bad, exit 1, bad, exit 2, bad | under the default, exits 1 and 2 are neutral; count 3, alert, exit 1 |
| E11 | Bad, bad, completed-good | count 0, no alert |
| E12 | Bad, bad, bad, good, bad, bad | count 2, no alert, exit by age |
| E13 | `.1` ends with one bad cycle; the current file holds two bad cycles | count 3 across the boundary, alert, exit 1 |
| E14 | The current file holds two bad cycles; `.1` missing or already cut with no third eligible cycle | count 2, `evidence` short, `window_complete` false, no alert |
| E15 | A rotation happens between the two opens | never a window older than the current file's tail (FR-3); if OQ-D1 (b) is accepted and the two handles name one inode, `.1` is not used and `window_complete` is false |
| E16 | Three bad lines with `dry_run: true` | excluded: count 0, alert false, one answer only |
| E17 | Two live bad lines, then a dry-run good line | a dry run cannot clear: count 2, no alert |
| E18 | `exit` is the boolean `true` | line ineligible, skipped and counted; not read as exit 1 |
| E19 | Exit 99 (outside the table) | neutral, counted in `unknown_exits`; never good, never bad |
| E20 | `dry_run` is the string `"false"` | ineligible, skipped and counted |
| E21 | A single multi-MiB line, or a non-ASCII payload | skipped without buffering (or by the decode policy); decision unchanged; no crash |
| E22 | Empty log with a healthy store age | exit 0, `evidence` missing, `healthy` true; not mistaken for a store failure; byte-identical reports with frozen inputs |
| E23 | Unreadable audit file (permission) while the store is fine | per the interim default of FR-8: `read_error` `audit_unreadable`, `evidence` error, exit decided by `healthy` and `alert` alone; OQ-D4 recommends exit 1 |
| E24 | Audit present but store unreadable | exit 6 unchanged; the store error wins |
| E25 | Store never completed a cycle, plus three bad lines | exit 1; `healthy` false and `alert` true |
| E26 | A synthetic recorded exit 6 line | counts bad; the real `state_dir_unwritable` path is stderr only (R-1) |
| E27 | Exits 3, 4, 5, then `not_enabled` | count 3, alert: a planned stop cannot clear |
| E28 | `.1` ends with exits 4, 5; the current file holds 3, 75, 75 | neutral exits do not decide; count 3 and the alert (a count-based trigger would see 1) |

## 5. Documentation changes (same PR as the code)

- `docs/designs/issue-watcher.md:121` (verb table, `status` row): side-effect column stays "None"; exit
  column becomes "0 healthy, 1 unhealthy (age above 900 s, no qualifying cycle, or three bad cycles in a
  row), 2 config invalid, 6 store unreadable".
- `docs/designs/issue-watcher.md:733` (10.2): replace "and reads nothing else" with "and reads the tail of
  `audit.jsonl` (and `.1` with the remaining budget), at most 256 KiB, with plain `open(..., "rb")`". Add the
  `cycle_streak` row to the field table (lines 737-746) and the FR-4 classification table.
- `docs/designs/issue-watcher.md:406` already lists `status` as a reader of `audit.jsonl`; no change, but
  10.2 now agrees with it.
- `docs/designs/issue-watcher.md:863` (FU-4 row): "built: exit-code sink; transport left to the operator".
<!-- Source: Base (original, modified) - line citation corrected per Change #7; blind-spot inventory per Change #25 (Variant B, FR-10; debate R2-A N5, R2-B E9, R2-C N4; INV-003, INV-023); runbook text of FR-12, FR-14, FR-17, FR-19 per Changes #30, #31, #33, #34 -->
- `docs/designs/issue-watcher-setup.md` section 12 (heading at line 546; FU-4 text at 558): state both rules,
  the classification of exits 0, 1, 2 and 75 (exits 1 and 2 neutral by default), the rotation blind spot, and
  the cycles the rule cannot see. Delete "that rule is not built". The list of cycles the rule cannot see:
  - not in `audit.jsonl`: exit 1 `cycle_crashed`; exit 2 from loading the config; exit 6
    `state_dir_unwritable`; any `OSError` on rotate or append; a cycle killed mid-run (decision lines but no
    cycle line). The age rule is the only guard for these.
  - the store stamp is saved before the audit lines are appended (`cycle.py:1395-1400` before
    `1454-1459`), so audit-only append failures can leave the age fresh while audit evidence stops; FR-8 and
    OQ-D4 carry the consequence.
  - dispatcher-level non-runs (FR-17), each named with the guard that covers it.
  Section 12 also carries: the poller-cadence sentence of FR-12; the per-repository check of FR-14, with the
  sentence about the bare `status`; and the two forms of the one-liner of FR-19.
- `docs/designs/issue-watcher-setup.md:672` (FU-4 row): mark built, keep "sink" as operator choice.
- Section 7 of the runbook (shadow rollout, line 186): the W6 check and its "named reason" definition.
<!-- Source: Variant B, D-1, D-2, D-5 and Section 4 "Change" - merged per Change #26 (X-021 corrected: line 554, not 548) -->
- `docs/designs/issue-watcher.md:127`: the sentence "`status` exit 1 is this design's choice ... it lets the
  FU-4 alert run `status` directly" is rewritten to match the new exit rule (verified 2026-12-01).
- `docs/designs/issue-watcher.md` section 10.3 (heading at line 750): one sentence that the SLO helper's input
  comes from the shared reader.
- `docs/designs/issue-watcher-setup.md:554`: "`status` reads only the local store" becomes "reads only local
  files".
- The `status_report` docstring at `cycle.py:1578-1580` ("Reads `dispatch.json` and the `DISABLED` mtime and
  nothing else ... `audit` is accepted for the fixed signature and not read") is rewritten.
- The runbook exit-code list in section 10 that names `status` exits (`issue-watcher-setup.md:434`, verified
  2026-12-01: "It exits 0 when healthy, 1 when unhealthy (...), 2 ... and 6 ...") gains the three-bad-cycles
  condition for exit 1.

## 6. Acceptance criteria

- **AC-1** Three `cycle` lines with exits 3, 5, 7 (newest last) make `status` exit 1 with
  `cycle_streak.count == 3`, `alert == true`, `last_bad_reason` the newest reason; `healthy` may be true.
- **AC-2** Appending one `cycle_complete` exit-0 line makes `status` exit 0 (given `healthy`), `count == 0`.
- **AC-3** Bad, `lock_held` 75, bad, `disabled` 0, bad gives `count == 3` and the alert (neutral lines skip).
- **AC-4** Bad, bad, `cycle_complete`, bad gives `count == 1`, no alert.
<!-- Source: Base (original, modified) - AC-5 rewritten per Changes #11 and #12 (Variants C and B; debate R2-B E1) -->
- **AC-5** Exit 1 and exit 2 lines leave the count unchanged under the default; with 2 in `ALERT_EXITS` an
  exit-2 line counts bad. An exit-99 line is neutral and counted in `unknown_exits`; a `cycle` line with a
  string `exit` is ignored.
- **AC-6** Two bad lines at the end of `audit.jsonl` plus one bad line at the end of `audit.jsonl.1`
  raise the alert; the same with `.1` absent gives `count == 2`, `window_complete == false`, no alert.
<!-- Source: Base (original, modified) - AC-7 replaced per Change #10 (debate R2-A row 13, N3; R2-B row 14) -->
- **AC-7** A rotation between the two opens never yields a window older than the current file's tail (test
  with a scheduler-controlled fixture). If OQ-D1 (b) is accepted, one more AC: two handles with the same
  `(st_dev, st_ino)` leave `.1` unused and `window_complete` false.
<!-- Source: Base (original, modified) - AC-8 rewritten per Change #14 (Variant C, FR-2, NFR-2.2, E18, E20) -->
- **AC-8** A torn final line (no newline) is skipped and not counted; a torn first line of a slice (look-behind
  byte not `\n`), mid-file junk, non-ASCII bytes, `[]`, `"x"` and a line of NUL bytes are skipped and counted
  in `skipped_lines`; a bool `exit` and a string `dry_run` are skipped and counted; none raises.
- **AC-9** Against a 10 MiB `audit.jsonl`, the reader reads at most `STATUS_TAIL_BYTES` bytes (measured by
  a counting file wrapper) and the result is the same as against the file's last 256 KiB.
- **AC-10** After `status` runs, the mtimes and sizes of every file in `state_dir` are unchanged, and no
  file was created; `status` succeeds while another process holds the `once` lock.
<!-- Source: Variant C, Section 7 regression table and R-6 - merged per Change #2 (X-024) -->
- **AC-11** `status_report(store, None, now)` returns the default `cycle_streak`;
  `test_status_json_has_exactly_the_design_fields` (`test_cli.py:893`) is updated in the same change to add
  the one key `cycle_streak` to the set at line 901 and its default value to the dict at line 911; no other
  existing key or value changes. The `status_report(..., None, NOW)` calls at `test_cli.py:1006` and `:1031`
  stay valid.
<!-- Source: Base (original, modified) - AC-12 extended per Change #20 (pending OQ-D4) -->
- **AC-12** An unreadable `audit.jsonl` (mode 000) gives `read_error == "audit_unreadable"`,
  `evidence == "error"`, no traceback, and an exit code decided by `healthy` and `alert` alone. Pending
  OQ-D4: if the recommended answer is accepted, AC-12 expects exit 1. A missing file gives `evidence ==
  "missing"`, never `error`.
<!-- Source: Base (original, modified) - AC-13 pins every exit in REASON_TABLE per Change #12 (debate R2-B E1) -->
- **AC-13** Every exit value in `audit.REASON_TABLE` (`{0, 1, 2, 3, 4, 5, 6, 7, 75}`, per R2-B E1), including
  entry-kind exit 7 that reaches the cycle line through `_cycle_reason`, has a class in the FR-4 table (pin
  test; adding a reason with a new exit fails it until classified).
- **AC-14** `slo_numbers(read_tail(...).lines, doc, now)` equals `slo_numbers` over the same lines parsed
  by hand (shape compatibility for W12).
<!-- Source: Base (original, modified) - AC-15 extended with the inconclusive classes per Change #5 (Variant C, FR-6, A11/A12) -->
- **AC-15** `shadow_acceptance` fails on a `cycle` line whose `reason` is not in `audit.REASONS` and on a
  stderr-fallback JSON line in the cron log; passes on a clean fixture. It returns `inconclusive`, never
  `pass`, for a missing source, an empty selection, an unknown reason or truncated coverage; other cron text
  is counted and never echoed.
- **AC-16** Design 10.2, issue-watcher.md:121 and runbook section 12 carry the FR-4 table and new exit wording.
<!-- Source: Variant C, A15 - merged per Change #16 -->
- **AC-17** Titles, bodies and stderr strings planted in audit and cron files never appear in `status` text or
  JSON, nor in the W6 verdict.
<!-- Source: Variant B, E5 and E8 (debate R2-B) - merged per Change #19 -->
- **AC-18** A deeply nested JSON line and an injected `PermissionError` produce no traceback.
<!-- Source: Variants B and C - merged per Change #9 -->
- **AC-19** Current file 3, 75, 75 plus `.1` ending 4, 5 gives `count == 3` and the alert.
<!-- Source: Variants B and C - merged per Change #13 -->
- **AC-20** Three dry-run bad lines give no alert; a dry-run good line after two live bad lines leaves
  `count == 2`.
<!-- Source: Base (original, modified) - INV-001 acceptance per Change #30; applies under the recommended answer of OQ-I1 (b) -->
- **AC-21** Under the recommended answer of OQ-I1: exits 3, 3, 3 then `cycle_complete` give `alert` false,
  exit 0 (given `healthy`) and `recent_run_cycles_ago` 1; one more `cycle_complete` gives 2; a log with no
  visible run gives null. Until OQ-I1 is answered, only the text of FR-11 and FR-12 is required.
<!-- Source: Base (original, modified) - INV-025 acceptance per Change #31 -->
- **AC-22** Runbook section 12 contains the per-config check of FR-14 and the sentence about the bare
  `status`; a CLI test shows two configs with separate `state_dir`s give independent `cycle_streak` results.
<!-- Source: Base (original, modified) - INV-027 and INV-019 acceptance per Changes #33 and #32 -->
- **AC-23** Runbook section 12 names each dispatcher-level non-run kind of FR-17 and the guard that covers it.
  An exit-2 cycle line is neutral under the default and bad with 2 in `ALERT_EXITS` (AC-5).

## 7. Test plan (`uv run pytest tests/issue_watch/ -v`)

<!-- Source: Base (original, modified) - test-file layout, regression table and gates per Change #28 (Variant C, section 7 regression table and gates; Variant B preference for existing files); new files only at a new boundary -->
New files only at a new boundary: `test_audit_reader.py` (reader) and `test_shadow_acceptance.py` (W6).
Reducer tests go in `test_cycle.py`, CLI tests in `test_cli.py`.

| File | New or changed | Covers |
|---|---|---|
| `tests/issue_watch/test_audit_reader.py` | new | FR-1 to FR-3, NFR-1, NFR-3, NFR-4: tail slicing, `.1` read on every call, the AC-7 rotation fixture, torn and junk lines (parametrized), byte counting, missing files, mode-000 file, property test over random cut points of a real `cycle_line` stream, the `STATUS_TAIL_BYTES < ROTATE_BYTES` pin |
| `tests/issue_watch/test_cycle.py` | changed | FR-4 to FR-8 reducers: one parametrized case per exit 0 (each reason), 1, 2, 3, 4, 5, 6, 7, 75, unknown; AC-3, AC-4, AC-6, AC-19, AC-20; the AC-13 pin against `REASON_TABLE`; the E1 to E28 rows of section 4a as parametrized cases; `status_report` with `None` and with a real `AuditLog`; AC-10 mtime check |
| `tests/issue_watch/test_cli.py` | changed | AC-1, AC-2, AC-12, AC-18 through the click runner: exit codes and `--json` keys, text line; the FR-021 test at `test_cli.py:1140` extended so no `audit.jsonl` is created when absent and the read path calls no `append`, `rotate_if_needed` or lock; status while `once` holds the lock; frozen-time age boundaries 899, 900, 900.9, 901 s (debate R2-C N7); AC-22 two-config case |
| `tests/issue_watch/test_slo_helper.py` | changed | AC-14 reader-to-`slo_numbers` shape |
| `tests/issue_watch/test_shadow_acceptance.py` | new | FR-10, AC-15, AC-17, cron log with `.1` |
| `tests/issue_watch/test_module_boundaries.py` | unchanged | must still pass: proves NFR-6 |
| `tests/issue_watch/test_audit.py` | unchanged | `test_reasons_pin_65_names__ac14_fr020_nfr006` (line 226) must still pass: no reason added |

Regression surface (existing tests that must pass or be updated on purpose):

- `test_status_json_has_exactly_the_design_fields` (`test_cli.py:893`): updated on purpose (AC-11).
- `test_status_exit_code_follows_the_age_of_the_last_completed_cycle` (`test_cli.py:1079`; 1079, not 1078 as
  Variant C wrote, X-023).
- The exit-6 `status` tests in `test_cli.py`: `test_status_exits_6_for_a_missing_store` (1104),
  `test_status_exits_6_for_an_invalid_store` (1111) and `test_status_exits_6_for_an_unreadable_store` (1120).
- The 65-name reason pin in `test_audit.py` (line 226).

Keep the property test over random cut points and the counting file wrapper (AC-9).

Gates: `uv run pytest tests/issue_watch/ -v`, `make test`, `make lint`, `uv run ruff format --check src/ tests/`.

Fixtures build lines with `audit.cycle_line(...)` (audit.py:300) so the tests follow the writer's format.

## 8. Risks

<!-- Source: Base (original, modified) - R-1 inventory per Changes #25 and #33 (Variant B, FR-10; debate R2-A N5, R2-B E9, R2-C N4; INV-003, INV-023, INV-027); R-2 per Change #6; R-3 per Change #10; R-4 per Changes #11, #29, #32; R-5 per Change #24 (Variant C, R-7) -->
| Id | Risk | Mitigation |
|---|---|---|
| R-1 | Cycles the rule cannot see. Not in `audit.jsonl`: exit 1 `cycle_crashed`; exit 2 from loading the config; exit 6 `state_dir_unwritable`; any `OSError` on rotate or append; a cycle killed mid-run (decision lines but no cycle line). The store stamp is saved before the audit lines are appended (`cycle.py:1395-1400` before `1454-1459`), so audit-only append failures can leave the age fresh while audit evidence stops. Dispatcher-level non-runs write no cycle line either (FR-17) | The age rule is the only guard for these; documented blind spot; W6 reads the cron log; FR-8 and OQ-D4 carry the audit-append consequence; `run-all` itself exits 1 when a child fails (`cli.py:414-423`), which covers the killed-child case (OQ-I3) |
| R-2 | 256 KiB holds fewer than three cycles when a cycle writes many decision lines; the budget is unmeasured (A-006) | `window_complete` false and the evidence code says why, never a false alert; budget is one constant; FU-1 numbers tune it. Race rules: size from `os.fstat` on the open handle; `STATUS_TAIL_BYTES < ROTATE_BYTES` pin test; the look-behind byte is charged to the budget; bytes counted across both handles; at most two successful opens and no retry loop |
| R-3 | Rotation between opens | Open order, size from the open handle and one budget below `ROTATE_BYTES` (FR-3); a rotation after the first open leaves the old current file (at least 5 MiB) to absorb the whole budget; the residual descheduling case is OQ-D1 |
| R-4 | The default bad set is the literal exits 3 to 7 (exits 1 and 2 are neutral, narrower than a rule that also counts them); exits 4 and 5 can repeat in normal running (`truncated`, `rate_limit_clamped`) | Owner question OQ-2; one editable constant (`ALERT_EXITS`); re-tune the bad set after FU-1 |
| R-5 | Consumers parse `healthy` and miss the streak; exit 1 now means "needs attention" (stale age or three bad cycles) | Exit code is the contract (setup.md:550-552); `cycle_streak.alert` is explicit; the runbook says so, and the one-line check keeps working; documented in 10.2 |
| R-6 | Design and brief disagree on "Q2": design Q2 (issue-watcher.md:873) is the full-argv retry form (C20), not the alert sink | The sink is tracked as FU-4 "sink chosen" (issue-watcher.md:863), not Q2; record the answer under FU-4 |
| R-7 | PR #946 moved lines in `audit.py` and `cycle.py`; more PRs may follow | Re-read before editing; cite symbols, not lines, in code comments |

<!-- Source: Base (original) - section kept as the final section; subsections 9.2 and 9.3 added per Changes #30, #31, #33, #34 and #35 -->
## 9. Open questions for the owner

Nothing in this section is answered. The auto-approval of the merge plan is not an owner answer to any of
OQ-2, OQ-3, OQ-D1 to OQ-D5 or OQ-I1 to OQ-I4. Each question gives the competing options, the interim default
the text above carries, and the recommended answer.

### 9.1 Questions carried from the base (OQ-1 to OQ-9)

- **OQ-1 Alert sink.** Exit code only, or also a marker file, GitHub comment or Slack post?
  Recommended: exit code only (FR-9). It needs no infrastructure, keeps `status` write-free, and any sink
  can wrap it later.
<!-- Source: Base (original, modified) - OQ-2 per Changes #11 and #32 (default neutral, INV-019) -->
- **OQ-2 Exits 1 and 2.** Count as bad, reset, or neutral? Default until answered: neutral for both (debate
  consensus, FR-4; one editable constant, `ALERT_EXITS`). Exit 1 is unreachable in `audit.jsonl`
  (`cycle_crashed` goes to stderr only). Recommended: count recorded exit 2 as bad, that is, add 2 to
  `ALERT_EXITS`. A repeated config or setup stop deserves the alert; several exit-2 reasons
  (`orca_not_found`, `origin_mismatch`) do not stop `status` from loading its config; and exit 2 can mask a 3
  or 4 failure of the same cycle (INV-019, FR-15), which this closes.
<!-- Source: Base (original, modified) - OQ-3 per Change #13 (dry runs excluded in both directions) -->
- **OQ-3 Dry-run cycles.** Count shadow-run cycles? Default until answered: no (FR-4). Recommended answer:
  exclude in both directions, matching the health stamp, which a dry run never writes (design row 14,
  verified `issue-watcher.md:364`). A dry-run success cannot clear a live alert, and a dry-run failure cannot
  raise one.
- **OQ-4 Exit 75 and planned stops.** Neutral? Recommended: yes, both leave the counter unchanged.
- **OQ-5 Idle cycle.** Is a `cycle_complete` cycle with nothing due a good cycle? Recommended: yes.
- **OQ-6 Rotation window.** Read `.1` only, never `.2` to `.4`? Recommended: yes; with a 5 MiB rotation
  three cycles cannot span three files.
<!-- Source: Base (original, modified) - OQ-7 per Changes #3 (X-014) and #29 (A-011): W6 packaging contradiction removed -->
- **OQ-7 Issue split.** Reader, W8 and W6 ship as one change (section 1). W9 to W15 each get their own
  issue, carrying the trigger from section 1 and how that trigger is observed, since `status` exposes neither
  call counts nor store size (A-011). Recommended: yes; name, for each follow-up issue, how its trigger is
  observed.
- **OQ-8 W12.** In scope now? Recommended: no; build the `slo_numbers` caller after 7 days live, through
  `read_tail` with its own budget, so `status` keeps its 256 KiB bound.
<!-- Source: Base (original, modified) - OQ-9 citation corrected per Change #7(b) -->
- **OQ-9 W6 surface.** New verb or runbook snippet? Recommended: a snippet over the reducer, like the SLO
  snippet of runbook section 10 (its `print(cycle.slo_numbers(...))` line is 468).

<!-- Source: Base (original, modified) - owner questions from the invariant probe per Changes #30, #31, #33, #34 -->
### 9.2 Questions from the invariant probe (OQ-I1 to OQ-I4)

**OQ-I1 (INV-001, HIGH): how should a run that has already cleared stay visible to a slow poller?**
- (a) Document only (FR-11 and FR-12).
- (b) Add one stateless field `cycle_streak.recent_run_cycles_ago`: the number of classified cycles since the
  newest run of three or more bad cycles ended, within the visible window; null when none is visible.
  Computed from the same lines; no write, so FR-021 holds; exit unchanged.
- (c) Hold exit 1 for N classified cycles after a run ends (for example N = 12, about one hour at 5 minutes).
  This departs from the seed success criterion "exits clean after a later good cycle".
- (d) A writer-side latch: `once` records the run in the store and an operator command clears it. New state
  and a new verb; outside the no-new-infrastructure default.
- Interim default: (a); nothing ships beyond FR-11 and FR-12 until answered.
- **Recommended: (b)**, with FR-11 and FR-12. It keeps the issue's clear-on-good rule and the read-only
  `status`, and lets a JSON-reading monitor at any cadence see a recent run. Choose (c) only if the owner's
  monitor reads the exit code alone and polls less often than every 5 minutes. AC-21 applies under (b).

**OQ-I2 (INV-025, HIGH): how is the W8 alert obtained for N repositories?**
- (a) Runbook loop over the per-repository configs (FR-14), no code.
- (b) A new `status --config-dir <dir>` mode that checks every generated config and exits 1 when any is
  unhealthy or alerting, mirroring `run-all --config-dir`.
- (c) Declare multi-repository alerting out of scope for issue 816 and file it separately.
- Interim default: (a) as text only; the loop text ships with FR-14.
- **Recommended: (a) now, and file (b) as its own follow-up issue.** (a) makes zero-setup deployments
  observable inside the issue's scope with no new verb (section 1.2); (b) is a new CLI surface that deserves
  its own review. The current cron entry runs only `run-all` (INV-024), so without the loop no zero-setup
  deployment sees W8.

**OQ-I3 (INV-027, MEDIUM): should W8 also count dispatcher-level failures?**
- (a) No; document them (FR-17); the age rule and `run-all`'s own exit are the guards.
- (b) A later reducer over the dispatcher's evidence, through the same private tail helper (FR-10).
- Interim default: (a).
- **Recommended: (a)** for issue 816; file (b) only if the age rule proves too slow in live use.

**OQ-I4 (INV-008, LOW): should damage inside the decided window change the exit?**
- (a) No (FR-18).
- (b) Exit 1 when `skipped_lines > 0` inside the window.
- Interim default: (a).
- **Recommended: (a)**; (b) would turn a single torn append into an alert.

<!-- Source: Base (original, modified) - dissent points added per Change #35 (convergence.yaml dissent_points: C-012, X-013, C-015, C-016, X-006) -->
### 9.3 Dissent points (OQ-D1 to OQ-D5)

Each was agreed 2 of 3 with a written objection from the third advocate. The text above carries the majority
form as the interim default.

**OQ-D1 (C-012): does the reader need a file-identity check against a rotation between its two opens?**
- (a) No (majority, A and B, confidence 68): open the current file first, size from the open handle, keep one
  budget below `ROTATE_BYTES`; a rotation after the first open leaves the old current file (at least 5 MiB)
  to absorb the whole budget, so no budget is left for `.1` (R2-A N3).
- (b) Yes, one comparison (C): compare `(st_dev, st_ino)` of the two handles; on a match, skip `.1` and set
  `window_complete` false; no reopen loop. C's counterexample (R2-C N3): a reader paused after sizing a
  small current file while the writer grows it past 5 MiB and rotates then opens the same inode as `.1` and
  joins old and new lines into four apparent failures.
- Interim default: (a) (FR-3).
- **Recommended: (b).** The cost is one `fstat` comparison and no retry; it makes the window correct without
  assuming how long a reader can be paused. This differs from the interim default (a); accepting it adds one
  sentence to FR-3 and one AC (AC-7).

**OQ-D2 (X-013): what identifies a duplicate line across the two files?**
- (a) Nothing (majority): with (a) of OQ-D1 a duplicate cannot be read.
- (b) `cycle_id` de-duplication (base A's original FR-3): drops a repeated `cycle_id`; decision lines and
  `stderr_fallback` lines carry no `cycle_id`, so it guards only cycle lines.
- (c) File identity (C), as in OQ-D1 (b).
- Interim default: (a).
- **Recommended: (c)**, through OQ-D1 (b); never (b), because it cannot cover decision lines and A's own
  advocate dropped it (R2-A row 13).

**OQ-D3 (C-015): which conditions make `status` exit 1?**
- (a) `not healthy or alert`, with exit 2 (config) and exit 6 (store) unchanged and 6 taking precedence
  (majority, A and B, confidence 70).
- (b) C's original: also exit 1 for `limited` or `error` evidence.
- (c) C's narrowed form (R2-C): ordinary byte limits and short history never change the exit; only an actual
  audit read error adds exit 1 (decided in OQ-D4).
- Interim default: (a) (FR-7).
- **Recommended: (a) for `short`, `limited` and `missing` evidence** (all three advocates now agree a bounded
  or short window must not fail a healthy watcher), with the read-error case decided by OQ-D4.

**OQ-D4 (C-016): does an unreadable `audit.jsonl` change the exit when the store is fine and the stamp is fresh?**
- (a) No (majority, A and B, confidence 55 each): expose `read_error` and `evidence: error`; exit by
  `healthy` and `alert`. Their reason: the log is created with mode 0600 in the same `state_dir` as the
  store, so a user who cannot read it usually gets exit 6 first; at the 5-minute cadence the age rule also
  fires.
- (b) Yes (C, confidence 80): exit 1 with `healthy` unchanged and `alert` false, because "cannot check" is
  not "healthy" for a consumer that reads only the exit code.
- Interim default: (a) (FR-8, AC-12). INV-007 says the default must not ship without the owner's answer.
- **Recommended: (b), exit 1 on an actual read error (never on `FileNotFoundError`).** Evidence after the
  majority's argument: the store stamp is saved before the audit append (INV-003, R2-C N4), so a fresh age
  does not prove audit coverage; and when `status` runs as a different user than `once`, the store may be
  readable while the 0600 log is not, which turns the alert off silently for exactly that deployment
  (INV-007). The seed's purpose is an exit-code alert; a silent off is the worse failure. This differs from
  the interim default (a); accepting it changes the exit rule and AC-12 as stated in FR-8.

**OQ-D5 (X-006): how is the unreadable-log state exposed?**
- (a) `cycle_streak.read_error = "audit_unreadable"` (base A).
- (b) A flat `audit_readable: false` key (B).
- (c) `evidence: "error"` plus a `health_reasons` code list (C).
- Interim default: (a) plus `evidence: "error"` (FR-8).
- **Recommended: (a) plus `evidence: "error"` inside the one nested `cycle_streak` key** (FR-7). It keeps the
  single nested key agreed unanimously (C-013), and the closed token follows NFR-7. The exit consequence is
  OQ-D4's.

Also updated in this section by earlier changes: OQ-2, OQ-3 and OQ-7 above.

## Appendix A. Owner answers and accepted amendments (2026-12-01)

Source: the owner's chat answer of 2026-12-01 11:45, relayed by the coordinator ("ACCEPT THE DEFAULTS"). The relayed text was not found in `.dev/issues/816/owner-grant.md` when this appendix was written (that file held only the 08:10 grant). The body of this document above is unchanged; where it differs from this appendix, this appendix wins. The design that produced the amendments is `.dev/issues/816/worker-spec-design/design-report.md` (section 10).

### A.1 Owner answers

- **OQ-I1**: (a) document only. FR-11 and FR-12 stand as written; no `recent_run_cycles_ago` field; AC-21 does not apply.
- **OQ-I2**: (a) the runbook loop of FR-14, no new code and no `status --config-dir` mode. Option (b) is not part of issue 816.
- All other open questions (OQ-1 to OQ-9, OQ-I3, OQ-I4, OQ-D1 to OQ-D5) keep the interim default the text above carries: the owner said "accept the defaults". Where a recommended answer differs from the interim default, the interim default is what is accepted (OQ-D1 (a), OQ-D4 (a), OQ-2 neutral).

### A.2 Accepted amendments

| ID | Amendment | Applies to |
|---|---|---|
| A-1 | The cron log is read by the runbook snippet with plain stdlib text reading, not through the private raw-line helper; the helper stays private | FR-10 |
| A-2 | Add the classification row "exit 0 with any reason other than `cycle_complete`, `disabled`, `disabled_mid_cycle`, `not_enabled`: neutral", so a damaged or foreign exit-0 line can never clear an alert | FR-4 table |
| A-3 | Add "a decided window wins over a read error": three intact bad lines raise the alert even when the other file is unreadable; `read_error` is still reported | FR-8 |
| A-4 | Add `tests/issue_watch/test_cli.py:950` (`test_status_text_lists_stale_entries_and_the_retry_commands`, exact status text) to the regression surface; it changes by one inserted line, placed after the `day cap used` line so the `startswith` test at `:1090` keeps passing | Section 7 |
| A-5 | `shadow_acceptance(lines, cron_lines, *, complete=True)`: `cron_lines` may be `None` (verdict `inconclusive`, code `no_cron_log`), and the keyword `complete` is false when an audit source was truncated or unreadable (verdict `inconclusive`, code `truncated_coverage`) | FR-10 |
| A-6 | Record design constraint DC-1: the race argument needs a budget below `ROTATE_BYTES`; W12 will use a larger budget and then needs the `(st_dev, st_ino)` comparison or an equivalent guard first | NFR-3, OQ-D1 |
| A-7 | `cycle_id` is a required key of every `cycle`, `decision` and `warning` line the writer produces (`audit.py` `_COMMON`); only `stderr_fallback` lines lack it and they never reach `audit.jsonl`. The writer's line kinds are `cycle`, `decision` and `warning`; `entry` and `note` are reason kinds. Correct the premise of FR-3, OQ-D2 and edge case E8. The accepted default for OQ-D2 stays (a) | FR-3, OQ-D2, E8 |
| A-8 | The partial first line of a budget cut is dropped and not counted in `skipped_lines`; only damaged complete lines are counted. The cut stays visible through `evidence: limited` | FR-2, AC-8 |

### A.3 Consequences for the plan

- AC-21 (and the field `recent_run_cycles_ago`) are not built.
- Runbook section 12 carries the per-repository loop of FR-14 and the cadence sentence of FR-12.
- Reader tests assert that a budget cut adds nothing to `skipped`.
