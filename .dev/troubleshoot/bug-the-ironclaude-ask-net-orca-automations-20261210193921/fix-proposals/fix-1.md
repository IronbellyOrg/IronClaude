# Fix 1 — Narrow "ask coverage unknown" to sessions S14 actually covers (relay-job exclusion via shared constant + stale filter)

Source cards: tier1-hypothesis.md (root-cause-analyst), tier2-system-architect-hypothesis.md, tier2-root-cause-analyst-hypothesis.md

## Problem statement

The ironclaude-ask-net precheck (`superclaude asks relay --check`, src/superclaude/cli/asks/relay.py:214) never exits 1 because the sweep's ask coverage is never complete. Every transcript larger than the 256 KiB tail with no human reply in the tail is "coverage unknown" (src/superclaude/cli/sweep/probes.py:947), and every .jsonl in the project folder is read with no age limit (probes.py:2270-2286). The job's own relay sessions (~800 KB each, prompt outside the tail) therefore re-open the gate forever (self-feeding), and finished sessions days old keep it open too. Evidence: tier1-observation.md N4-N6, N9-N11.

## Proposed change

1. `src/superclaude/cli/sweep/asks.py`: add constant `RELAY_SEND = "superclaude asks relay --send"` and `is_relay_job(parsed)` — true when an assistant `tool_use` named `Bash` has a command containing `RELAY_SEND`.
2. `src/superclaude/cli/asks/net.py`: build `PROMPT` from `RELAY_SEND` (same text), so code and job prompt share one constant; the installed automation does not need recreating.
3. `src/superclaude/cli/sweep/probes.py:947`: `ask_coverage_unknown=readable and not complete and not saw_reply and not is_relay_job(parsed)`.
4. `src/superclaude/cli/sweep/classify.py:1090`: `ask_coverage_unknown=tail.ask_coverage_unknown and not stale` (unjoined transcript rows only; Orca-joined rows at :1057 stay strict).
5. Wording: `models.py:242`, `report.py:412`, `report.py:902` → "no human reply in it".
6. `src/superclaude/core/WORKER-CONTRACT.md:157`: one sentence — ask coverage excludes the ask-net job's own sessions and transcripts idle past the sweep window (owner's go).
7. `TRANSCRIPT_TAIL` (probes.py:114) unchanged.

## Evidence

- N9: the relay command sits inside the 256 KiB tail in 147/147 relay transcripts.
- N10: after relay exclusion, 75 rows remain, 74 older than 6 h; the 1 fresh row is a live worker (correct under S14).
- N11: the stuck no-Run ask is no longer detected, so the next complete scan closes its ledger row (store.py:135-145).

## Risks

- A complete scan closes pending rows not seen (store.py:135-145) as `reply_observed`, including any never-answered ask that scrolled out of an excluded tail.
- Substring match also exempts sessions that only mention the command (N12: this troubleshooting session's own probe would match).
- A live long worker with no human reply in its tail still holds the gate open (by design).

## Test plan

- tests/sweep/test_asks.py: cut relay-job tail → known; cut worker tail → unknown.
- tests/sweep/test_classify.py: stale unjoined row → known; fresh → unknown; stale Orca-joined → unknown.
- tests/asks/test_asks.py: check() returns 1 when only relay/stale rows were unknown and nothing pending; a no-Run row absent from a complete scan → 1 in the same call; net.PROMPT contains RELAY_SEND.
- Existing: test_a_cut_tail_is_known_only_when_a_person_replied_in_it; tests/sweep/test_probes_allowlist.py:1983; tests/asks/test_asks.py:241-263.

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
