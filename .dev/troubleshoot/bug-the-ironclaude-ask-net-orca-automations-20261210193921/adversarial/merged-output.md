<!-- Merged output: sc:adversarial Step 5 (merge-executor) -->
<!-- Base: Variant 2 (Fix 2), variant-2-original.md -->
<!-- Incorporated: Variant 1 (Fix 1), variant-1-original.md -->
<!-- Refactoring plan: refactor-plan.md (5 planned changes, applied in plan order) -->
<!-- Debate evidence: debate-transcript.md, base-selection.md -->
<!-- Merge date: 2026-12-10T20:07Z -->

<!-- Source: Base (Variant 2) title, modified by Change 1 and Change 2 -->
# Fix 2 (merged) — Same narrowing, with an exact match on a shared relay-command constant, and excluded rows closed as `coverage_excluded`, never as a reply

<!-- Source: Base (Variant 2) source-card line + Variant 1 source-card line -->
Source cards: tier2-quality-engineer-hypothesis.md (base); tier1-hypothesis.md (root-cause-analyst), tier2-system-architect-hypothesis.md, tier2-root-cause-analyst-hypothesis.md (incorporated)

<!-- Source: Base (Variant 2), unchanged -->
## Problem statement

Same diagnosis as Fix 1: the precheck (src/superclaude/cli/asks/relay.py:214) never exits 1 because relay-job transcripts and stale transcripts keep ask coverage incomplete (probes.py:947, :2270-2286; N4-N6, N9-N11). Additional concern: once coverage becomes complete, `store.observe` closes every pending ask it did not see as `reply_observed` (src/superclaude/cli/asks/store.py:135-145) — for a row that is merely excluded from coverage this would record an answer that never happened (against WORKER-CONTRACT.md:150, :157). A substring relay match also exempts sessions that run or mention the command in other forms (tests/paid/test_terminal_asks_real.py:285; tests/paid/harness.py:490; N12).

<!-- Source: Base (Variant 2); item 1 replaced by Change 1 (Variant 1 items 1-2, U-001); item 3 modified by Change 3 (A-001, Variant 1 refinement); item 5 replaced by Change 2 (debate C-002/X-001 concessions); item 6 modified by Change 5 -->
## Proposed change

1. `src/superclaude/cli/sweep/asks.py`: add constant `RELAY_SEND = "superclaude asks relay --send"` and `is_relay_job(parsed)`, true only when an assistant Bash tool_use command, trimmed, equals exactly `RELAY_SEND` (the job's literal form, net.py:23). `src/superclaude/cli/asks/net.py` imports `RELAY_SEND` and builds `PROMPT` from it with unchanged text, so the matcher and the job prompt share one constant; the installed automation does not need recreating.
2. `src/superclaude/cli/sweep/probes.py:947`: add `and not is_relay_job(parsed)`.
3. `src/superclaude/cli/sweep/classify.py:1090`: `ask_coverage_unknown=tail.ask_coverage_unknown and not (stale and not entries)` — the stale exclusion applies only to unjoined rows with no tab-map entry (`entries` is computed at classify.py:1071), so an open idle terminal stays strict; Orca-joined rows (:1057) stay strict. Record that the row was excluded (stale without a tab-map entry, or relay job with a cut, reply-less tail). The plan must verify that `inp.tab_map` lists open tabs.
4. `src/superclaude/cli/sweep/report.py:899-919`: emit `ask_coverage.excluded_rows` (sorted, sanitized); fix wording at :412, :902 (and models.py:242).
5. `src/superclaude/cli/asks/store.py:138-142`: `observe(..., excluded: set[str])`. On a complete scan, an unseen pending in-scope row whose `row_id` is in `excluded` gets `resolution: "coverage_excluded"` (not `reply_observed`), so it leaves `pending_relays` (store.py:77) without claiming a reply; rows not in `excluded` keep today's `reply_observed` rule (tests/asks/test_asks.py:173-187 unchanged). `relay.py:190-196` passes `payload["ask_coverage"].get("excluded_rows", [])`. The plan must check every consumer that enumerates resolutions and make it accept `coverage_excluded`.
6. `src/superclaude/core/WORKER-CONTRACT.md:157`: one sentence stating which sessions ask coverage excludes (the ask-net job's own sessions, matched by the exact `RELAY_SEND` command, and unjoined transcripts idle past the sweep window with no tab-map entry) and that an excluded row's unseen ask is closed as `coverage_excluded`, never as a reply (owner's go).
7. `TRANSCRIPT_TAIL` unchanged.

<!-- Source: Base (Variant 2); N11 bullet modified as a consequence of Change 2 -->
## Evidence

- N12: exact trimmed command matches 147/147 relay transcripts; this session's own Bash probe contains the substring (would be wrongly exempted by a substring match).
- E1 of the card: store.py:135-145 closes unseen in-scope pending rows on a complete scan; run_id None rows are in scope for every scan (:137).
- N11: the stuck 5aea13b8 ask is not detected now; its transcript row is not excluded (its tail has human replies), so the next complete scan closes its ledger row under the unchanged `reply_observed` rule; only rows in `excluded_rows` are closed as `coverage_excluded`.

<!-- Source: Base (Variant 2); keep-guard risk replaced by Change 2 risk; Change 3 risk added -->
## Risks

- Sweep JSON schema grows a key: tests/sweep/test_cli_contract.py:1051-1055 must add `"excluded_rows": [str]`.
- New ledger resolution value `coverage_excluded`: any consumer that enumerates resolutions must accept it (to be checked by the plan). Rollback leaves such rows inert as `coverage_excluded`.
- The stale exclusion depends on `inp.tab_map` listing open tabs (assumption to verify); if it does not, an open idle terminal could be excluded against WORKER-CONTRACT.md:145.
- Ledger `row_id` must equal the sanitized `unknown_rows`/`excluded_rows` id (assumed for uuid ids; unchecked).
- More files touched (store.py, relay.py, report.py schema, net.py).

<!-- Source: Base (Variant 2); keep-guard test replaced by Change 2 tests; Variant 1 tests appended by Change 4 -->
## Test plan

- Existing: tests/sweep/test_asks.py:436-455; tests/asks/test_asks.py:173-187, :241-263; tests/sweep/test_probes_allowlist.py:1983; test_a_cut_tail_is_known_only_when_a_person_replied_in_it.
- tests/sweep/test_cli_contract.py:1051-1055 updated for `excluded_rows`.
- New: a cut tail with `uv run --project X superclaude asks relay --send --run R` stays unknown.
- New (tests/sweep/test_asks.py, from Variant 1): cut relay-job tail (exact `RELAY_SEND` command) → known; cut worker tail → unknown.
- New (tests/sweep/test_classify.py, from Variant 1): stale unjoined row with no tab-map entry → known; fresh unjoined row → unknown; stale Orca-joined row → unknown; stale unjoined row with a tab-map entry → unknown.
- New: `observe(..., coverage_complete=True, excluded={"transcript:S9"})` closes the unseen pending S9 ask with `resolution: "coverage_excluded"`, and it leaves `pending_relays`.
- New: on the same complete scan, an unseen pending row not in `excluded` closes with `resolution: "reply_observed"`.
- New: check() returns 1 when only excluded rows exist and nothing pending.
- New (tests/asks/test_asks.py, from Variant 1): a no-Run row absent from a complete scan → check() returns 1 in the same call.
- New (tests/asks/test_asks.py, from Variant 1): `net.PROMPT` contains `RELAY_SEND`.

<!-- Source: Parent amendment after self-review (self-review.md R1-R8) and measurement N14, 2026-12-10T20:16Z -->
## Amendment (supersedes the matching parts above)

1. **Change 3 replaced (N14).** Tab-map files are never removed (1128 files back to 2026-11-03), and 30 of the 75 stale unknown rows have one, so "stale and not entries" would keep the gate open. Use Fix 1's form for unjoined rows: `ask_coverage_unknown=tail.ask_coverage_unknown and not stale` (classify.py:1090); Orca-joined rows (:1057) stay strict. Accept A-001 as a stated, narrow risk (an S14 ask ends the last turn, so it is normally inside the tail and still detected); the contract sentence names it. Making "open terminal" reliable (tab-file cleanup or an Orca terminal read) is a follow-up for issue 1210's sweep engine, not this fix. Test: stale unjoined row → known (with or without a tab entry); fresh unjoined → unknown; stale Orca-joined → unknown.
2. **Read `excluded_rows` defensively (R3, R2).** In relay.py, treat a missing, non-dict `ask_coverage` or a non-list `excluded_rows` as an empty set, mirroring relay.py:70-73, so check() can never raise past relay.py:215 and exit 1. `observe` takes `excluded` as a keyword with an empty default so existing positional callers (tests/asks/test_asks.py:163, 175, 176, 181, 192, 193, 204, 225, 495; tests/paid/test_terminal_asks_real.py:692) keep working.
3. **Match excluded asks by session, not only row_id (R4).** An ask first stored as `orca:<dispatch>` keeps that row_id (store.py:115, :127-134); match exclusion on the session id embedded in `ask_id` (`ask1:<sid>:...`) as well, so it is not closed as `reply_observed` by mistake.
4. **Pin the prompt (R1).** Test `net.PROMPT` equals today's full string (net.py:22-25), not only that it contains `RELAY_SEND`.
5. **Docs and fields (R6, R7).** Add `coverage_excluded` to store.py:13-14 and :94-97; add a defaulted "excluded" field to TranscriptTail (models.py:228, :244) and SessionRow (:256, :281); keep the `Ask coverage unknown` prefix at report.py:412 (relay.COVERAGE_MARK relay.py:31; tests/sweep/test_report.py:759).
6. **Contract wording (R8).** The owner-approved change qualifies WORKER-CONTRACT.md:150 as well as :157: `coverage_excluded` means "no longer tracked by the ask net, not settled", and stale exclusion covers unjoined transcripts idle past the sweep window.

<!-- Source: Base (Variant 2), verbatim -->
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
