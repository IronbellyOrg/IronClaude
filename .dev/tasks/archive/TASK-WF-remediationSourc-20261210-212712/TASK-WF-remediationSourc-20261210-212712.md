---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261210-212712
version: "1"
priority: Medium
created_date: "2026-12-10"
---

# Let the ask-net precheck exit 1: exclude relay-job and stale sessions from ask coverage

Source: ./source.md
Goal: `superclaude asks relay --check` exits 1 when a complete scan finds nothing to relay, because the ask-net job's own relay sessions and stale unjoined transcripts no longer make ask coverage "unknown", and an excluded session's unseen ask closes as `coverage_excluded`, never as answered.

## Constraints

- Follow the merged design in `.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md`; its "Amendment" section overrides the parts above it (stale exclusion is `and not stale` for unjoined rows, with no tab-map condition).
- The precheck exit rule stays as written in `src/superclaude/core/WORKER-CONTRACT.md:157` (fail open on an error, unknown coverage or a pending ask); this plan changes which sessions count as "coverage unknown", not the rule.
- `TRANSCRIPT_TAIL` in `src/superclaude/cli/sweep/probes.py` stays 256 KiB (issue 1142's change is on owner hold); `tests/sweep/test_probes_allowlist.py:1983` must keep passing unchanged.
- Rows joined to an Orca dispatch (`classify.py:1057`) are never excluded as stale.
- Run discovery for fresh unbound relay sessions belongs to issue 1263; do not change `single_run` or `send`'s no-Run behaviour.
- `net.PROMPT` must stay byte-identical to today's text so the installed Orca automation needs no recreation.
- Python runs through UV only (`uv run pytest ...`, `uv run ruff check ...`).
- Edit `src/superclaude/` only; never stage `.claude/` paths.

## Phase 1: Shared relay command and data fields

## Task 1: Add the "excluded" fields to the sweep data model

In `src/superclaude/cli/sweep/models.py` add a defaulted boolean field `ask_coverage_excluded: bool = False` after `ask_coverage_unknown` on `TranscriptTail` (class at :228, field at :244) and on `SessionRow` (class at :256, field at :281). It means: this tail or row would have been "ask coverage unknown" but is left out of coverage by rule (the job's own relay session, or a stale unjoined transcript). Fix the comment at :242-243 so it says the tail is cut and holds no human reply (matching the code at `probes.py:947` and `WORKER-CONTRACT.md:150`), not "no assistant record".

Acceptance criteria:
- `TranscriptTail(...)` and `SessionRow(...)` built without the new argument still work, and the field defaults to False; every existing constructor call in `src/superclaude/cli/sweep/` and `tests/sweep/` is untouched.
- The comment above `ask_coverage_unknown` in `TranscriptTail` says "no human reply".
- `uv run pytest tests/sweep -q` passes.

## Task 2: One shared relay-command constant and an exact relay-job matcher

In `src/superclaude/cli/sweep/asks.py` add the module constant `RELAY_SEND = "superclaude asks relay --send"` and a function `is_relay_job(parsed: list[object]) -> bool` beside `has_human_reply` (:329). It returns True only when some usable assistant record in `parsed` holds a `tool_use` block named `Bash` whose `input.command`, after `.strip()`, equals `RELAY_SEND` exactly (reuse the record and block walking style of the Bash ask detector around :295-310). In `src/superclaude/cli/asks/net.py` import `RELAY_SEND` and build `PROMPT` (:22-25) from it so the resulting string is unchanged.

Acceptance criteria:
- New tests in `tests/sweep/test_asks.py`: a record list with an assistant Bash tool_use whose command is `superclaude asks relay --send` (also with surrounding whitespace) gives True; `uv run --project X superclaude asks relay --send --run R`, a user record holding the text, and a command that only mentions the string inside a longer line give False.
- New test in `tests/asks/test_asks.py`: `net.PROMPT == "Run: superclaude asks relay --send. Report its output. Change nothing else: never answer, type into, restart or close a worker."`.
- `net.create_args(...)` output is unchanged (existing tests in `tests/asks/test_asks.py` pass).

## Phase 2: Narrow ask coverage in the sweep

## Task 3: Exclude the relay job's own transcripts in the tail reader

Depends on: Task 1, Task 2

In `_tail_from_bytes` in `src/superclaude/cli/sweep/probes.py` (:909-948) compute `cut_unknown = readable and not complete and not saw_reply` and `relay = cut_unknown and is_relay_job(parsed)`; pass `ask_coverage_unknown=cut_unknown and not relay` and `ask_coverage_excluded=relay` to `TranscriptTail`. Import `is_relay_job` from the sweep `asks` module the file already imports from. Callers `_transcript` (:951-994), `read_transcript_tail` and `_read_transcripts` need no change.

Acceptance criteria:
- New tests in `tests/sweep/test_asks.py` built the way `test_a_cut_tail_is_known_only_when_a_person_replied_in_it` (:436-455) builds its cut file, with the large filler records written before the relay and worker records (F1: `_tail`'s `pad` argument appends after the records and would cut the Bash tool_use out of the tail, so do not use it): a cut tail whose only Bash command is exactly `RELAY_SEND` and with no human reply has `ask_coverage_unknown` False and `ask_coverage_excluded` True; the same tail with `uv run --project X superclaude asks relay --send --run R` has `ask_coverage_unknown` True and `ask_coverage_excluded` False; a cut worker tail with no human reply stays unknown.
- `test_a_cut_tail_is_known_only_when_a_person_replied_in_it` (`tests/sweep/test_asks.py:436`) still passes unchanged.
- `uv run pytest tests/sweep/test_asks.py tests/sweep/test_probes_allowlist.py -q` passes.

## Task 4: Exclude stale unjoined transcripts in the classifier

Depends on: Task 3

In `classify_all` in `src/superclaude/cli/sweep/classify.py`: for unjoined transcript rows (loop at :1068-1093, `stale` at :1075) set `ask_coverage_unknown=tail.ask_coverage_unknown and not stale` and `ask_coverage_excluded=tail.ask_coverage_excluded or (tail.ask_coverage_unknown and stale)`. For Orca-joined rows (:1056-1059) keep `ask_coverage_unknown` as today and pass `ask_coverage_excluded=tail.ask_coverage_excluded if tail is not None else False`. Add a one-line comment naming the accepted narrow risk: an unanswered question buried more than 256 KiB before an idle unjoined session's end is no longer covered once the session is older than the sweep window.

Acceptance criteria:
- New tests in `tests/sweep/test_classify.py` (reuse `_tail_result` at :1672 or the window setup at :141): a stale unjoined row with an unknown tail is not unknown and is excluded, with or without a tab-map entry for its session; a fresh unjoined row with an unknown tail stays unknown and not excluded; a stale Orca-joined row with an unknown tail stays unknown and not excluded; a relay-job tail (excluded at the tail) yields an excluded row on both row kinds.
- The production caller `run` in `src/superclaude/cli/sweep/commands.py` (call at :587) is unchanged, and the existing `classify_all` tests in `tests/sweep/test_classify.py`, `tests/sweep/test_report.py`, `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_terminal_ask.py` pass.

## Task 5: Report excluded rows in the sweep JSON and fix the coverage wording

Depends on: Task 4

In `src/superclaude/cli/sweep/report.py`: `_ask_coverage` (:899-919) adds `"excluded_rows"`: sorted, `sanitize`d row ids of rows with `ask_coverage_excluded`, built the same way as `unknown_rows`; `complete` stays `not unknown and not unscanned` (excluded rows never make it False). Update its docstring (:900-906) and the report line at :411-413 to say "no human reply" instead of "no assistant record", keeping the exact prefix `Ask coverage unknown` that `relay.COVERAGE_MARK` (`src/superclaude/cli/asks/relay.py:31`) matches.

Acceptance criteria:
- `tests/sweep/test_cli_contract.py` (:1051-1055) adds `"excluded_rows": [str]` to the `ask_coverage` shape and passes.
- The three exact-dict tests in `tests/sweep/test_report.py` (:770-774, :783-787, :797-801) add `"excluded_rows": []` to their expected `ask_coverage` dicts (F2).
- New test in `tests/sweep/test_report.py` near the `ask_coverage` tests (:768-810): a result with one excluded row and no unknown rows gives `complete: True` and `excluded_rows` with that row id; ids pass through `sanitize`.
- The report text still starts the coverage line with `Ask coverage unknown` (`tests/sweep/test_report.py:759` passes).
- `uv run pytest tests/sweep -q` passes.

## Phase 3: Ask ledger and precheck

## Task 6: Close an excluded session's unseen ask as `coverage_excluded`

In `observe` in `src/superclaude/cli/asks/store.py` (:85-147) add a keyword parameter `excluded: frozenset[str] | set[str] = frozenset()` after `run_id`. In the complete-scan loop (:135-145), an unseen, in-scope, pending row gets `resolution: "coverage_excluded"` (with `resolved_at`) instead of `reply_observed` when it matches `excluded`: its `row_id` is in the set, or its `ask_id` has the form `ask1:<sid>:...` and `transcript:<sid>` is in the set (so an ask first stored under an `orca:<dispatch>` row id is still matched by session). Return such ids in a new `"excluded"` list of the result dict; `"resolved"` keeps listing only `reply_observed` closings. Add `coverage_excluded` ("left out of ask coverage by rule; no longer tracked by the ask net, not settled and not a reply") to the module docstring (:13-14) and the function docstring (:92-98).

Acceptance criteria:
- New tests in `tests/asks/test_asks.py`: `observe(..., coverage_complete=True, excluded={"transcript:S9"})` closes the unseen pending `ask1:S9:...` row as `coverage_excluded` and `pending_relays` no longer lists it; on the same scan an unseen pending row of another session closes as `reply_observed`; a row stored with `row_id` `orca:D1` and `ask_id` `ask1:S9:...` is matched through the session; with `coverage_complete=False` nothing closes; a `coverage_excluded` row seen again becomes `pending` (existing reopen rule).
- Every existing positional `observe` caller (`tests/asks/test_asks.py` :161-229, :493, :610, :629; `tests/paid/test_terminal_asks_real.py:649`; `src/superclaude/cli/asks/relay.py:190`) works unchanged, and `test_a_missing_ask_is_resolved_only_by_a_complete_scan` (:173) still passes.
- `uv run pytest tests/asks -q` passes.

## Task 7: Pass excluded rows from the sweep to the ledger in the relay

Depends on: Task 5, Task 6

In `src/superclaude/cli/asks/relay.py` add a helper `excluded_rows(payload: dict) -> frozenset[str]` beside `coverage_unknown` (:63) that returns the string items of `payload["ask_coverage"]["excluded_rows"]`, and an empty set when the key is missing, `ask_coverage` is not a dict, or `excluded_rows` is not a list (mirroring :70-73, never raising). `_scan` (:182-197) passes `excluded=excluded_rows(payload)` to `store.observe`. `check` (:200-216) and `send` keep their logic.

Acceptance criteria:
- New tests in `tests/asks/test_asks.py` with a fake `sweep`: `check()` returns 1 when the payload has `ask_coverage` `{"complete": True, "unknown_rows": [], "excluded_rows": ["transcript:S9"], "unscanned_sources": []}`, no asks, and a pending ledger row of S9 (that row ends `coverage_excluded`); `check()` returns 1 in the same call when a pending row with `run_id` None is absent from a complete scan; payloads with `excluded_rows` missing, `None`, a string, or `ask_coverage` not a dict never raise and give the same result as an empty set.
- Existing `check` tests (`tests/asks/test_asks.py:241`, :253, :272, :629) and `send` tests pass, and `relay_command` in `src/superclaude/cli/asks/commands.py` (:55, :57) is unchanged.
- `uv run pytest tests/asks tests/sweep -q` and `uv run ruff check src/superclaude/cli/asks src/superclaude/cli/sweep` pass.

## Phase 4: Contract wording

## Task 8: Qualify the worker contract for excluded sessions (owner's go required)

Depends on: Task 7

Stop and ask the owner for a go in chat before this edit; if the go is not given, leave the file unchanged and record the task as blocked on the owner's go. With the go, edit `src/superclaude/core/WORKER-CONTRACT.md`: at :150 add one sentence that a `coverage_excluded` ask is no longer tracked by the ask net, not settled and not a reply; at :157 add one sentence that ask coverage leaves out the ask-net job's own relay sessions (matched by the exact `superclaude asks relay --send` command) and unjoined transcripts idle past the sweep window, and that such a session's unseen ask is closed as `coverage_excluded`. The exit rule sentence itself stays word for word.

Acceptance criteria:
- The two sentences are present at the end of the bullets at :150 and :157, and the existing sentence "exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing" is unchanged.
- The owner's go is quoted (time and words) in this package's progress ledger.
- Tests that read the contract (`tests/sweep/test_asks.py`, `tests/sweep/test_report.py`) pass with `uv run pytest tests/sweep -q`.
