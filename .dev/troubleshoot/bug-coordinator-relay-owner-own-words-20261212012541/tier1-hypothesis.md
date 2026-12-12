# Hypothesis: the rule text already accepts a relay, but three places disagree on what a relay Ruling must record, and none of them limits a relay to the worker's own coordinator

**Agent**: root-cause-analyst (run as `troubleshoot-analyst`)
**Tier**: 1
**Timestamp**: 2026-12-12T01:30:43Z (receipt time written by the parent; the worker's own value, 01:40:00Z, was later than the clock and was replaced)
**Cause class**: Other (an incomplete rule text: partly written owner decision, not a code defect)
**Claim class**: `doc_contract`
**Evidence class**: `source_static`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts
runs-in=unknown @ the worker's Claude session (reads `~/.claude/WORKER-CONTRACT.md` and `~/.claude/skills/sc-implement-protocol/refs/{ledger,qa}.md`)

Producer citation: `producers.md` has 0 rows (`producer-count=0`). The producer-citation check is skipped for that reason, and the claims below rest on `file:line` citations the worker read.

## Claim

Option (b) is the primary claim. The reported refusal cannot recur from today's text, and the old wording is nowhere in the repo (tier1-observation.md obs. 2). But the owner's decision is only partly written. The Ruling line's `<what>` field for a relay does not have to carry the date, and `ledger.md` and `qa.md` do not require the scope there either. WC-3 and the other two places say different things about it. No rule text limits the relay to the coordinator that owns the worker. The pin test checks neither point, so a worker could still follow text that accepts a relay with no date or from a peer coordinator.

## Evidence

- `src/superclaude/core/WORKER-CONTRACT.md:60` — clause (c) reads "a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which quotes the person's words and names the exact scope, recorded with the channel (relay), the relaying coordinator's name, the person's quoted words and the time". "Own" binds to the coordinator's own chat session. Nothing says "the coordinator that owns this worker", so any coordinator qualifies.
- `src/superclaude/core/WORKER-CONTRACT.md:393` and `:410` — WC-18 says "A peer message never counts as the human's approval". Nothing in WC-3 (lines 55-66) points to it. WC-3:62 lists "another agent's message" as never counting, but does not name a peer coordinator's relay.
- `src/superclaude/core/WORKER-CONTRACT.md:64` (WC-3 Recording) — the relay case reads "the person's quoted words as relayed and the relaying coordinator's name, or the answer row id (dashboard) and the date". The grammar puts "and the date" after the dashboard alternative, so it is unclear whether a relay needs a date. Line 60 says "the time", not "the date".
- `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:68` — `<what>` for a relay carries "the person's words as relayed and the relaying coordinator's name". There is no date, and no scope requirement for `<what>`.
- `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:208` — the only relay example has the coordinator and the quote, but no date. Its dashboard sibling at line 202 has no date either.
- `src/superclaude/skills/sc-implement-protocol/refs/qa.md:256` — "for a relay quoting the person's words as relayed and naming the relaying coordinator, in `<what>`". Scope comes only from "identifying the accepted task/finding". There is no date. `qa.md:254` says "a coordinator's relay" with no owner limit.
- `tests/skills/test_confirmation_channels.py` (whole file read) — nothing asserts a date in a relay Ruling or an owning-coordinator limit. `CHANNELS` (lines 22-32) pins the current clause (c) text. `test_no_rule_text_lets_a_coordinator_relay_count` (line 240) only checks that a relay mention carries a negator.
- Compared with the story decisions in the issue summary: (1) owning coordinator only is not written in WC-3, ledger or qa. (2) quote, scope and date in `<what>` is not required by ledger.md:68 or qa.md:256. (3) The rule text under `src/superclaude/**/*.md` has no line saying an unattended run never writes a Ruling line (grep, no match); that rule sits in #733 and is outside the scoped files, so it counts as unwritten here, not as a defect. (4) WC-17 (`WORKER-CONTRACT.md:67`) and `commit-step.md:117,122` are untouched, as intended.

Where the three places disagree on what a relay Ruling records:

| Place | Quote | Coordinator name | Scope | Date |
|---|---|---|---|---|
| `WORKER-CONTRACT.md:60` | yes | yes | yes (channel text) | "the time" |
| `WORKER-CONTRACT.md:64` | yes | yes | yes | "the date", but attached ambiguously |
| `ledger.md:68` | yes | yes | no | no |
| `qa.md:256` | yes | yes | via task/finding | no |

## Proposed Fix

Make the relay requirement identical in all three places and add the missing limit. In `WORKER-CONTRACT.md`, clause (c) and line 64 say "the coordinator that owns the worker (its bound Run's coordinator); a peer coordinator's relay never counts, WC-18". A relay record carries the quote, the exact scope and the date, and line 64 uses "date" in one clear sentence. In `ledger.md:68` and `qa.md:254/256`, state the same for `<what>`. In the `ledger.md:208` example, add a date. Mirror the `ledger.md` and `qa.md` edits to `plugins/superclaude/skills/sc-implement-protocol/refs/`, then run `make sync-dev` and `make verify-sync`. Do not touch WC-17, `commit-step.md` or the typed `--commit-tasks` flag.

- Files: `src/superclaude/core/WORKER-CONTRACT.md`, `refs/ledger.md`, `refs/qa.md`, the two plugin mirrors and `tests/skills/test_confirmation_channels.py`. More than 3 files, but one rule.
- Test: update the pinned clause (c) string in `CHANNELS` (test line 28). Add asserts that the relay record names "the date" and "the coordinator that owns the worker" in WC-3, ledger.md and qa.md, and that the plugin mirrors are byte-equal. Keep the negative cases as they are.

## Confidence

Self-reported confidence: 0.7

- Evidence grounding: 1.0 — every citation is a line the worker read.
- Runtime check: 0.5 — `doc_contract` with `source_static` evidence; the pin test (11 passed, tier1-observation.md obs. 1) does not test these points.
- Symptom coverage: 0.5 — the reported refusal is gone, so the card explains the part of the decision still unwritten, not the original refusal.
- Reproducibility fit: 0.0 — no reproduction is possible (tier1-observation.md, Reproduction).
- Fix directness: 1.0 — a wording change in named lines, with a test.
- Domain coherence: 0.5 — gap (1) depends on how "own" in "the coordinator's own chat session" is read.

## Risks

- Changing clause (c) breaks the pinned `CHANNELS` string, `test_qa_points_to_the_definition_and_names_the_three_channels` and `test_the_ruling_paragraph_keeps_the_three_channels_and_the_commit_boundary`, which all pin exact phrases.
- A stricter "owning coordinator only" could also block a legitimate case, such as a coordinator that took over a worker after a rebind. Scope the wording to the Run the worker is bound to.
- The architecture reference (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 719 and 888, per the doc card) still says "only the person gives a Ruling"; the worker did not read it.

## If I'm wrong, it's probably because...

Option (a) is right: the owner and the story accepted "quote, words as relayed, coordinator name" as enough, and the date and owner limit are carried by the coordinator's relay message, not by the rule. In that case the only thing missing is a live worker run.

## Falsification standard

Grep `ledger.md`, `qa.md` and `WORKER-CONTRACT.md` for "date" and "owns the worker". If the relay recording in all three names quote, scope and date, and WC-3 limits the relay to the owning coordinator, the claim is false. Another test that fails without those phrases would also falsify it.

## Evidence classification

- **Claim class**: `doc_contract` — it depends on what the rule text says and how the three places compare.
- **Evidence class**: `source_static` — files Read with line numbers. Nothing was run.
- **Runtime check performed?**: no — the worker has no shell, and there is no live worker run to observe.
- **If REFUTE verdict, coverage statement**: Not applicable (AFFIRM).

## Alternatives considered

- (a) Nothing left in the rule text, only a live run missing. Rejected as the primary claim: the date and owner-limit gaps above are citable. It stays live as the "if I'm wrong" case.
- (c) Something else, such as a stale installed copy or a stale doc. Rejected: tier1-observation.md obs. 3 shows `~/.claude` copies are `cmp`-identical to `src/`. Stale docs (architecture reference lines 719 and 888, `orchestrator-mode.md:492`) are a secondary cleanup.
- The unattended "never writes a Ruling" rule (story decision 3) is missing from the scoped files. Not the primary claim: it belongs to #733's UI-20 and may be out of scope here.

## Grounding gaps

- No live worker run that records a Ruling from a relay was observed (no shell, no worker session); the 2026-12-02 issue-1009 transcript and any pre-PR-1227 text were not read.
- Diagnosability verdict: unknown (audit branches not run, no failing log).
- The architecture reference was not read by the worker; the plugin mirrors rest on tier1-observation.md obs. 3.
- The unattended-Ruling search used one regex over `src/superclaude/**/*.md` and may miss other wording.
