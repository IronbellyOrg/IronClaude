# Fix 2 — Same narrowing, with an exact relay-command match and a guard so excluded rows never close a pending ask

Source card: tier2-quality-engineer-hypothesis.md

## Problem statement

Same diagnosis as Fix 1: the precheck (src/superclaude/cli/asks/relay.py:214) never exits 1 because relay-job transcripts and stale transcripts keep ask coverage incomplete (probes.py:947, :2270-2286; N4-N6, N9-N11). Additional concern: once coverage becomes complete, `store.observe` closes every pending ask it did not see as `reply_observed` (src/superclaude/cli/asks/store.py:135-145) — for a row that is merely excluded from coverage this would record an answer that never happened (against WORKER-CONTRACT.md:150, :157). A substring relay match also exempts sessions that run or mention the command in other forms (tests/paid/test_terminal_asks_real.py:285; tests/paid/harness.py:490; N12).

## Proposed change

1. `src/superclaude/cli/sweep/asks.py`: `is_relay_job(parsed)` true only when an assistant Bash tool_use command, trimmed, equals exactly `superclaude asks relay --send` (the job's literal form, net.py:23).
2. `src/superclaude/cli/sweep/probes.py:947`: add `and not is_relay_job(parsed)`.
3. `src/superclaude/cli/sweep/classify.py:1090`: `and not stale` for unjoined rows; record that the row was excluded (stale or relay job with a cut, reply-less tail).
4. `src/superclaude/cli/sweep/report.py:899-919`: emit `ask_coverage.excluded_rows` (sorted, sanitized); fix wording at :412, :902 (and models.py:242).
5. `src/superclaude/cli/asks/store.py:138-142`: `observe(..., keep: set[str])` and skip closing rows whose `row_id` is in `keep`; `relay.py:190-196` passes `payload["ask_coverage"].get("excluded_rows", [])`.
6. `src/superclaude/core/WORKER-CONTRACT.md:157`: one sentence on the exclusions (owner's go).
7. `TRANSCRIPT_TAIL` unchanged.

## Evidence

- N12: exact trimmed command matches 147/147 relay transcripts; this session's own Bash probe contains the substring (would be wrongly exempted by a substring match).
- E1 of the card: store.py:135-145 closes unseen in-scope pending rows on a complete scan; run_id None rows are in scope for every scan (:137).
- N11: the stuck 5aea13b8 ask is not detected now; with the guard its row closes only if its transcript row is not excluded (its tail has human replies, so it is not excluded).

## Risks

- Sweep JSON schema grows a key: tests/sweep/test_cli_contract.py:1051-1055 must add `"excluded_rows": [str]`.
- An undelivered ask on an excluded row keeps the precheck at 0 until delivered (contract behaviour under :157).
- Ledger `row_id` must equal the sanitized `unknown_rows`/`excluded_rows` id (assumed for uuid ids; unchecked).
- More files touched (store.py, relay.py, report.py schema).

## Test plan

- Existing: tests/sweep/test_asks.py:436-455; tests/asks/test_asks.py:173-187, :241-263; tests/sweep/test_probes_allowlist.py:1983.
- tests/sweep/test_cli_contract.py:1051-1055 updated for `excluded_rows`.
- New: a cut tail with `uv run --project X superclaude asks relay --send --run R` stays unknown.
- New: `observe(..., coverage_complete=True, keep={"transcript:S9"})` leaves the pending S9 ask pending.
- New: check() returns 1 when only excluded rows exist and nothing pending.

## Documented constraints to honor

- `src/superclaude/core/WORKER-CONTRACT.md:157` (precheck exit rule) — "... exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing."
- `src/superclaude/core/WORKER-CONTRACT.md:145` (S14 scope) — "It applies to every open worker terminal, with or without a Dispatch, including a session a person started."
- `src/superclaude/core/WORKER-CONTRACT.md:150` (answered) — "A marker ask stops being pending only when a later human user record ... appears"
- `src/superclaude/core/WORKER-CONTRACT.md:139` (cost) — "Costly probes (transcript tail, screen read) run only for workers a trigger fired for in this sweep."
- `src/superclaude/cli/sweep/probes.py:114` — tail size marked "proposed"; pinned by `tests/sweep/test_probes_allowlist.py:1983`.
- `src/superclaude/cli/sweep/probes.py:947` vs `src/superclaude/cli/sweep/models.py:242` — code says "no human reply", comment and 757 design say "no assistant record" (the code matches WORKER-CONTRACT.md:150).

Re-frame signals:
- The precheck exit rule is fixed by contract; the fix changes which sessions produce "coverage unknown", not the exit rule.
- No document includes or excludes the relay job's own sessions; excluding them needs the contract to say so (owner's go).
- The 256 KiB window is a proposed value with an unmerged 4 MiB change on issue 1142's branch under owner hold; the no-Run pending ask is issue 1263's scope.
