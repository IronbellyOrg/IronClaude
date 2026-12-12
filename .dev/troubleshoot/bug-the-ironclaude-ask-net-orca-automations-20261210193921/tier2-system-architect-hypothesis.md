# Hypothesis: the fix belongs in the sweep's coverage predicate (option A), because coverage reads transcript files while S14's scope is open worker terminals; relay-job and stale-file filters are the smallest local version of that scope; B, C and D each fail or belong elsewhere

**Agent**: system-architect (troubleshoot-analyst lens), persisted by parent on receipt
**Tier**: 2
**Timestamp**: 2026-12-10T20:20:00Z (as returned by the worker)
**Cause class**: Performance / resource
**Claim class**: mixed (runtime_behavior + doc_contract)
**Evidence class**: runtime_repro (N4, N6, N9, N10) + source_static
**Verdict direction**: AFFIRM
**consistency_with_docs**: aligned (code made to match WORKER-CONTRACT.md:145; :157 unchanged; report.py:902 wording corrected)
runs-in=src/superclaude/cli/asks/relay.py:214 @ Coder workspace container aidev02
producer: P2 src/superclaude/cli/asks/relay.py:214

## Claim

S14 covers "every open worker terminal" (WORKER-CONTRACT.md:145) but coverage is computed over every .jsonl in each project folder with no worker or open check (probes.py:2270-2286, :947), putting the ask-net job's own sessions (N9) and finished sessions (N10: 74 of 75 older than 6 h) in scope. The scope belongs in the sweep's coverage predicate, not in the window size (1142, held), Run discovery (1263) or a new Orca read (1210).

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | source_citation | src/superclaude/cli/sweep/probes.py:2283-2286, :947 | every file name read; coverage-unknown rule |
| E2 | source_citation | src/superclaude/cli/sweep/classify.py:1075, :1090 | `stale` computed but ignored by ask_coverage_unknown (unjoined rows; Orca rows at :1057) |
| E3 | executed_reproducer | N10 | after relay exclusion: 75 rows, 74 older than 6 h, 1 fresh live issue-1142 worker |
| E4 | source_citation | src/superclaude/cli/asks/relay.py:228, :236-241 | send() runs the same _scan; with no Run records "no single Run to send to" |

## Proposed Fix

Option A with two placement changes: (1) relay-job test in sweep/asks.py next to has_human_reply (asks.py:329), matching an assistant Bash tool_use running a new constant `RELAY_SEND = "superclaude asks relay --send"`; asks/net.py imports it to build PROMPT with the same text (net.py:22-25) so the installed automation need not be recreated; probes.py:947 adds `and not is_relay_job(parsed)`. (2) stale filter only for unjoined transcript rows: classify.py:1090 `tail.ask_coverage_unknown and not stale`; Orca-joined rows (:1057) stay strict. report.py:902 wording corrected; WORKER-CONTRACT.md:157 one sentence (owner's go); TRANSCRIPT_TAIL untouched. Tests: tests/sweep/test_asks.py (relay tail known; worker tail unknown); tests/sweep/test_classify.py (stale unjoined known; fresh unknown; stale Orca unknown); tests/asks (net.PROMPT contains RELAY_SEND); existing test_a_cut_tail_is_known_only_when_a_person_replied_in_it passes.
Rejected: B (session exit does nothing since coverage reads files; a stored marker needs a new state file — .dev/issues/1264/verify-1210.md:65); C (terminal list not among pinned ALLOWED_ORCA templates, probes.py:61-86; drops person-started sessions; belongs to 1210); D (1142 held; 16x read cost under a 110 s timeout, relay.py:28-30; 7 MB transcripts still cut).

## Confidence

Self-reported 0.72 (grounding 1.0, runtime 0.5, coverage 0.5, reproducibility 1.0, fix directness 0.5, coherence 1.0).

## Risks

- store.observe (store.py:135-145) will close pending rows a complete scan missed as reply_observed.
- A coordinator that runs `asks relay --send` by hand is excluded while the command sits in its tail.
- N10's live worker holding the gate is correct under :157; cost bounded to fresh workers with >256 KiB since the last human reply.
- M2 keeps the precheck at 0 until 1263 lands or the row resolves. (Parent: N11 shows the row would close on the next complete scan.)

## If I'm wrong it's probably because...

Some of the 75 rows come from other projects (host-wide coverage). (Parent: O15/N10 rows are IronClaude project folders; the sweep is project-scoped.)

## Falsification standard

Re-run N10 at 262144 with the stale filter added: expected unknown_rows only fresh non-relay rows (today 4f418ea7). Any fresh relay row or stale unjoined row left disproves completeness; a fresh foreign-project row proves the scope gap.

## Alternatives considered

B, C, D as above; changing :157 needs the owner.

## Grounding gaps

Per-row project of the 75 rows; whether stale rows are Orca-joined; whether --send can read its own session id; sweep cost after the fix.
