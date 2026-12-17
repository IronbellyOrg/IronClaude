# Requirements specification: issue 816 (W8 three-bad-cycle alert, W6, W9 to W15)

Status: draft for adversarial comparison. Base: worktree `issue-816` at HEAD 2ca358630.
Every path, symbol and line below was re-read in this worktree on 2026-12-01.

## 1. Scope and split

The design goal is one audit-log reading layer with two seams: a byte-bounded tail reader that knows the
log format and rotation (owned by `audit.py`, next to the writer), and pure reducers over its output
(owned by `cycle.py`, next to `status_report` and `slo_numbers`). W8, W6 and later W12 are reducers; none
of them opens a file itself. New consumers add a reducer, not a reader.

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
| W11 one launch retry (FU-8) | Needs live test | FU-1 confirms the retry command | operation-id key paths are `[PROPOSAL, UNVERIFIED]` (launch.py:76) |
| W15 runbook rewrite | Needs live test | after the S17 live tests | steps must be captured, not invented |

Out of scope: any alert transport (mail, Slack, GitHub comment), a daemon, a scheduler, a new lock.

## 2. Functional requirements

**FR-1 Shared tail reader.** Add `audit.read_tail(state_dir, *, budget_bytes, min_cycle_lines)` returning
an `AuditTail` (section 4). It reads the last `budget_bytes` of `audit.jsonl`; when that slice holds fewer
than `min_cycle_lines` lines of kind `cycle` and budget remains, it also reads the tail of `audit.jsonl.1`
and places those lines before the current file's lines. It never reads `.2` to `.4` for W8. Lines are
returned oldest first, as dicts, the input shape `slo_numbers(lines, doc, now)` (cycle.py:1659) expects.

**FR-2 Line tolerance.** The reader skips, and counts in `AuditTail.skipped`: the first line of a slice that
starts mid-file, a final line without a trailing newline, bytes that do not decode as ASCII (the writer
encodes ASCII, audit.py:126-128), text that is not JSON, JSON that is not an object, and an object without
a string `kind`. Unknown `kind` values are returned, not skipped; reducers ignore what they do not know.

**FR-3 Rotation race.** The reader opens `audit.jsonl` before `audit.jsonl.1`. If a rotation runs between the
two opens, both handles can name the same file; the reader drops a `cycle` line whose `cycle_id` it has
already returned. A missing file is an empty file, never an error.

**FR-4 Cycle classification.** One table in `cycle.py`, `STREAK_CLASS`, maps a cycle line to `bad`, `good`
or `neutral`. Only lines with `kind == "cycle"` and an `int` `exit` are classified; all other kinds are
ignored. The table:

| Exit | Reasons (from `REASON_TABLE`, audit.py:26-110) | Class | Effect on streak |
|---|---|---|---|
| 0 | `cycle_complete` | good | resets to 0 |
| 0 | `disabled`, `disabled_mid_cycle`, `not_enabled` | neutral | unchanged (planned stop says nothing about health) |
| 1 | `cycle_crashed` | bad | +1 (see OQ-2) |
| 2 | `config_invalid`, `approvers_invalid`, `platform_unsupported`, `worktree_invalid`, `origin_mismatch`, `orca_not_found`, `account_id_mismatch` | bad | +1 (see OQ-2) |
| 3 | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed` | bad | +1 |
| 4 | `truncated`, `discovery_duplicate` | bad | +1 |
| 5 | `rate_limited`, `rate_limit_clamped` | bad | +1 |
| 6 | `store_invalid`, `store_missing`, `lock_missing`, `lock_invalid`, `state_dir_unwritable` | bad | +1 |
| 7 | resolved from entry reasons `prompt_invalid`, `revalidation_transient`, `spawn_error`, `launch_unknown` | bad | +1 |
| 75 | `lock_held` | neutral | unchanged (skipped overlap, not a result) |
| any other int | not in the table | bad | +1, fail loud on a writer newer than the reader |

The rule keys on `exit`, because `resolve_exit` (cycle.py:493-504) folds all conditions of a cycle into one
exit by precedence 2, 6, 7, 5, 3, 4; it reads `reason` only to split exit 0. Dry-run cycle lines are
classified like live ones (see OQ-3).

**FR-5 Streak rule.** Walk classified lines newest to oldest, skipping neutral ones. `count` is the number of
bad lines before the first good line. `alert` is `count >= STREAK_THRESHOLD` with `STREAK_THRESHOLD = 3`.
A cycle that did no work but ended `cycle_complete` is a good cycle; "no repos due" has no separate reason.

**FR-6 Window completeness.** `window_complete` is true when the walk reached a good line or counted
`STREAK_THRESHOLD` bad lines. When the visible lines end first (fresh install, budget spent, `.1` absent or
already cut), `window_complete` is false and the streak cannot raise the alert by itself. A log cut by
rotation therefore never invents an alert and never hides one that the visible lines prove.

**FR-7 Status fields and exit.** `status_report` gains one additive key, `cycle_streak`, an object with
`count` (int), `alert` (bool), `last_bad_reason` (closed-table token or null), `window_complete` (bool) and
`skipped_lines` (int). `healthy` keeps its current meaning (age at most `HEALTH_AGE_S` = 900,
cycle.py:45). `status` exits 1 (`_EXIT_UNHEALTHY`, cli.py:36) when `not healthy or cycle_streak.alert`;
exit 6 on `StoreError` and 2 on config error are unchanged. The text form prints one more line,
`bad cycles in a row: <count>` plus `(alert)` when set. When `audit` is None, as existing tests pass
(test_cli.py:1006, :1031), `cycle_streak` is `{count: 0, alert: false, last_bad_reason: null,
window_complete: false, skipped_lines: 0}`.

**FR-8 Unreadable log.** A `PermissionError` or other `OSError` on open or read sets `window_complete`
false and adds `"read_error": "audit_unreadable"` to `cycle_streak`; it does not change the exit code and
never raises out of `status_report`.

**FR-9 Alert sink.** The default sink is the exit code of `status`, consumed by the existing one-liner of
the runbook (issue-watcher-setup.md:550-552) from cron mail or any monitor that polls. The watcher writes no
marker file, posts nothing and adds no transport. A future sink is a wrapper around `status --json`, outside
the package.

**FR-10 W6 acceptance check.** Add a pure reducer `cycle.shadow_acceptance(lines, cron_lines)` returning a
verdict with the failing items. "Named reason" means every `cycle` line in the window carries a `reason`
that is a key of `audit.REASONS` (audit.py:112). It reads, through the FR-1 reader, the audit log of each
`state_dir` the check covers, and the cron log plus its `.1` file through `audit.read_jsonl_tail(path,
budget_bytes)`, whose JSON lines include the `stderr_fallback` cycle lines (audit.py:389) that never reach
`audit.jsonl`. Wording follows #814: no 24-hour shadow run, not a switch-on blocker.

## 3. Non-functional requirements

- **NFR-1 Read-only.** The reader opens files with `open(path, "rb")` only; it never creates, renames,
  truncates or touches a file, so no mtime changes (FR-021 holds). It never calls `rotate_if_needed`.
- **NFR-2 Lock-free.** No `flock`, no lock file read; `status` stays runnable while `once` holds the lock.
- **NFR-3 Bounded bytes.** Total bytes read per call is at most `budget_bytes`, split current file first.
  `STATUS_TAIL_BYTES = 256 KiB` for `status` (a constant in `audit.py`; it bounds three cycles of decision
  lines plus their cycle lines with wide margin; tune after FU-1 shows real line sizes). Memory is
  O(`budget_bytes`); the reader seeks to `size - remaining`, never reads the file head.
- **NFR-4 Torn-line tolerance.** No input byte sequence raises out of the reader except `OSError` on open,
  which FR-8 contains. Proven by a property test over random truncation points.
- **NFR-5 Determinism.** Reducers are pure functions of `(lines, now)`; no clock, no I/O, no globals beyond
  constant tables. This keeps W8, W6 and W12 unit-testable without a `state_dir`.
- **NFR-6 Import boundary.** `audit` keeps its empty rule in `tests/issue_watch/test_module_boundaries.py`
  (stdlib only, line 55); `cycle` already may import `audit` (lines 67-70). No new module, so no new rule
  and no change to design section 5.3.
- **NFR-7 Output hygiene.** `cycle_streak` carries only ints, bools and closed-table reason tokens, keeping
  the `status_report` promise "only typed scalars are returned, never issue text" (cycle.py:1580).

## 4. Module and interface sketch

```python
# audit.py  (format owner: writer, rotation constants and reader live together)
STATUS_TAIL_BYTES = 256 * 1024

@dataclass(frozen=True)
class AuditTail:
    lines: tuple[dict, ...]          # oldest first
    skipped: int                     # torn, non-ASCII, non-JSON, non-object, no kind
    files_read: tuple[str, ...]      # basenames, e.g. ("audit.jsonl.1", "audit.jsonl")
    exhausted: bool                  # budget spent or no older file left
    read_error: str | None           # "audit_unreadable" or None

def read_jsonl_tail(path: Path, budget_bytes: int) -> tuple[list[dict], int, int]:
    """One file: (lines oldest first, skipped, bytes_read). Generic; used for the cron log too."""

def read_tail(state_dir: Path, *, budget_bytes: int, min_cycle_lines: int) -> AuditTail:
    """audit.jsonl, then audit.jsonl.1 when needed (FR-1 to FR-3)."""

# cycle.py  (reducers next to status_report and slo_numbers)
STREAK_THRESHOLD = 3
StreakClass = Literal["bad", "good", "neutral"]
_NEUTRAL_EXIT0_REASONS = frozenset({"disabled", "disabled_mid_cycle", "not_enabled"})
_NEUTRAL_EXITS = frozenset({75})

def classify_cycle(line: dict) -> StreakClass | None: ...   # None: not a classifiable cycle line

@dataclass(frozen=True)
class CycleStreak:
    count: int; alert: bool; last_bad_reason: str | None
    window_complete: bool; skipped_lines: int; read_error: str | None = None
    def as_json(self) -> dict: ...

def cycle_streak(lines: Iterable[dict], *, skipped: int = 0) -> CycleStreak: ...
def shadow_acceptance(lines: Iterable[dict], cron_lines: Iterable[dict]) -> ShadowVerdict: ...
```

`status_report` calls `audit.read_tail(audit.state_dir, budget_bytes=STATUS_TAIL_BYTES,
min_cycle_lines=STREAK_THRESHOLD)` only when `audit` is not None, feeds `cycle_streak`, and adds
`cycle_streak.as_json()` to its return dict. `status_command` (cli.py:179-197) changes one line:
`sys.exit(0 if report["healthy"] and not report["cycle_streak"]["alert"] else _EXIT_UNHEALTHY)`.

Extension points, each needing no reader change: W12 calls `read_tail` with a 7-day budget and feeds
`slo_numbers`; a new exit code adds one row to the classification and fails the pin test until it does;
an external sink wraps `status --json`; a cron-log blind-spot check reuses `read_jsonl_tail`.

## 5. Documentation changes (same PR as the code)

- `docs/designs/issue-watcher.md:121` (verb table, `status` row): side-effect column stays "None"; exit
  column becomes "0 healthy, 1 unhealthy (age above 900 s, no qualifying cycle, or three bad cycles in a
  row), 2 config invalid, 6 store unreadable".
- `docs/designs/issue-watcher.md:733` (10.2): replace "and reads nothing else" with "and reads the tail of
  `audit.jsonl` (and `.1` when needed), at most 256 KiB, with plain `open(..., "rb")`". Add the
  `cycle_streak` row to the field table (lines 737-746) and the FR-4 classification table.
- `docs/designs/issue-watcher.md:406` already lists `status` as a reader of `audit.jsonl`; no change, but
  10.2 now agrees with it.
- `docs/designs/issue-watcher.md:863` (FU-4 row): "built: exit-code sink; transport left to the operator".
- `docs/designs/issue-watcher-setup.md:548-558` (section 12): state both rules, the classification of
  exits 0, 1, 2 and 75, the rotation blind spot, and that stderr-only cycles (crash before `state_dir`,
  exit 6 `state_dir_unwritable`) are invisible to the rule. Delete "that rule is not built".
- `docs/designs/issue-watcher-setup.md:672` (FU-4 row): mark built, keep "sink" as operator choice.
- Section 7 of the runbook (shadow rollout, line 186): the W6 check and its "named reason" definition.

## 6. Acceptance criteria

- **AC-1** Three `cycle` lines with exits 3, 5, 7 (newest last) make `status` exit 1 with
  `cycle_streak.count == 3`, `alert == true`, `last_bad_reason` the newest reason; `healthy` may be true.
- **AC-2** Appending one `cycle_complete` exit-0 line makes `status` exit 0 (given `healthy`), `count == 0`.
- **AC-3** Bad, `lock_held` 75, bad, `disabled` 0, bad gives `count == 3` and the alert (neutral lines skip).
- **AC-4** Bad, bad, `cycle_complete`, bad gives `count == 1`, no alert.
- **AC-5** Each exit 1 and 2 line counts as bad; an exit-99 line counts as bad; a `cycle` line with a
  string `exit` is ignored.
- **AC-6** Two bad lines at the end of `audit.jsonl` plus one bad line at the end of `audit.jsonl.1`
  raise the alert; the same with `.1` absent gives `count == 2`, `window_complete == false`, no alert.
- **AC-7** A `cycle` line present in both files with the same `cycle_id` is counted once.
- **AC-8** A torn first line, torn last line, non-ASCII bytes, `[]`, `"x"` and a line of NUL bytes are
  skipped and counted in `skipped_lines`; none raises.
- **AC-9** Against a 10 MiB `audit.jsonl`, the reader reads at most `STATUS_TAIL_BYTES` bytes (measured by
  a counting file wrapper) and the result is the same as against the file's last 256 KiB.
- **AC-10** After `status` runs, the mtimes and sizes of every file in `state_dir` are unchanged, and no
  file was created; `status` succeeds while another process holds the `once` lock.
- **AC-11** `status_report(store, None, now)` returns the FR-7 default `cycle_streak` and existing keys
  unchanged (existing tests at test_cli.py:1006 and :1031 pass untouched).
- **AC-12** An unreadable `audit.jsonl` (mode 000) gives `read_error == "audit_unreadable"`, no traceback,
  and an exit code decided by `healthy` alone.
- **AC-13** Every exit value of a `cycle`-kind entry in `audit.REASON_TABLE` has a class in the FR-4
  table (pin test; adding a cycle reason with a new exit fails it until classified).
- **AC-14** `slo_numbers(read_tail(...).lines, doc, now)` equals `slo_numbers` over the same lines parsed
  by hand (shape compatibility for W12).
- **AC-15** `shadow_acceptance` fails on a `cycle` line whose `reason` is not in `audit.REASONS` and on a
  stderr-fallback JSON line in the cron log; passes on a clean fixture.
- **AC-16** Design 10.2, issue-watcher.md:121 and runbook section 12 carry the FR-4 table and new exit wording.

## 7. Test plan (`uv run pytest tests/issue_watch/ -v`)

| File | New or changed | Covers |
|---|---|---|
| `tests/issue_watch/test_audit_reader.py` | new | FR-1 to FR-3, NFR-1, NFR-3, NFR-4: tail slicing, `.1` fallback, `cycle_id` de-duplication, torn and junk lines (parametrized), byte counting, missing files, mode-000 file, property test over random cut points of a real `cycle_line` stream |
| `tests/issue_watch/test_cycle_streak.py` | new | FR-4 to FR-6: one parametrized case per exit 0 (each reason), 1, 2, 3, 4, 5, 6, 7, 75, unknown; AC-3, AC-4, AC-6; the AC-13 pin against `REASON_TABLE` |
| `tests/issue_watch/test_cycle.py` | changed | FR-7, FR-8: `status_report` with `None` and with a real `AuditLog`; AC-10 mtime check |
| `tests/issue_watch/test_cli.py` | changed | AC-1, AC-2, AC-12 through the click runner: exit codes and `--json` keys, text line |
| `tests/issue_watch/test_slo_helper.py` | changed | AC-14 reader-to-`slo_numbers` shape |
| `tests/issue_watch/test_shadow_acceptance.py` | new | FR-10, AC-15, cron log with `.1` |
| `tests/issue_watch/test_module_boundaries.py` | unchanged | must still pass: proves NFR-6 |
| `tests/issue_watch/test_audit.py` | unchanged | `test_reasons_pin_65_names__ac14_fr020_nfr006` (line 226) must still pass: no reason added |

Fixtures build lines with `audit.cycle_line(...)` (audit.py:300) so the tests follow the writer's format.

## 8. Risks

| Id | Risk | Mitigation |
|---|---|---|
| R-1 | Stderr-only cycles (crash, early exit 2, exit 6 `state_dir_unwritable`) never reach `audit.jsonl` | Documented blind spot; age rule still fires after 900 s; W6 reads the cron log; later reducer can reuse `read_jsonl_tail` on it |
| R-2 | 256 KiB holds fewer than three cycles when a cycle writes many decision lines | `window_complete` false, never a false alert; budget is one constant; FU-1 numbers tune it |
| R-3 | Rotation between opens duplicates or drops lines | Open order plus `cycle_id` de-duplication (FR-3); a drop leaves `window_complete` false |
| R-4 | Counting exits 1 and 2 widens the issue's named set {3..7} | Owner question OQ-2; one table row each to flip |
| R-5 | Consumers parse `healthy` and miss the streak | Exit code is the contract (setup.md:550-552); `cycle_streak.alert` is explicit; documented in 10.2 |
| R-6 | Design and brief disagree on "Q2": design Q2 (issue-watcher.md:873) is the full-argv retry form (C20), not the alert sink | The sink is tracked as FU-4 "sink chosen" (issue-watcher.md:863), not Q2; record the answer under FU-4 |
| R-7 | PR #946 moved lines in `audit.py` and `cycle.py`; more PRs may follow | Re-read before editing; cite symbols, not lines, in code comments |

## 9. Open questions for the owner

- **OQ-1 Alert sink.** Exit code only, or also a marker file, GitHub comment or Slack post?
  Recommended: exit code only (FR-9). It needs no infrastructure, keeps `status` write-free, and any sink
  can wrap it later.
- **OQ-2 Exits 1 and 2.** Count as bad, reset, or neutral? Recommended: bad. Three crashes or three config
  failures in a row are as alert-worthy as three auth failures, and several exit-2 reasons
  (`orca_not_found`, `origin_mismatch`) do not stop `status` from loading its config.
- **OQ-3 Dry-run cycles.** Count shadow-run cycles? Recommended: yes; an exit 3 in a dry run is a real
  auth failure, and the shadow run is when it should be caught. (The health stamp excludes dry runs; the
  streak need not.)
- **OQ-4 Exit 75 and planned stops.** Neutral? Recommended: yes, both leave the counter unchanged.
- **OQ-5 Idle cycle.** Is a `cycle_complete` cycle with nothing due a good cycle? Recommended: yes.
- **OQ-6 Rotation window.** Read `.1` only, never `.2` to `.4`? Recommended: yes; with a 5 MiB rotation
  three cycles cannot span three files.
- **OQ-7 Packaging.** One PR for reader, W8 and W6, or two? Recommended: one PR for reader plus W8, a
  second for W6 that reuses it; W9 to W15 each get their own issue carrying the trigger in section 1.
- **OQ-8 W12.** In scope now? Recommended: no; build the `slo_numbers` caller after 7 days live, through
  `read_tail` with its own budget, so `status` keeps its 256 KiB bound.
- **OQ-9 W6 surface.** New verb or runbook snippet? Recommended: a snippet over the reducer, like the SLO one (setup.md:463).
