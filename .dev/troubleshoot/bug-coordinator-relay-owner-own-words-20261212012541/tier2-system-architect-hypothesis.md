# Hypothesis: six surfaces state who may confirm a Ruling, and none of them limits a relay to the worker's owning coordinator. The rule can only be checked by delivery route, because no mechanism reads a coordinator's name.

**Agent**: troubleshoot-analyst (lens: system-architect, Tier 2, cross-component)
**Tier**: 2
**Timestamp**: 2026-12-12T01:34:00Z
**Cause class**: Other (incomplete cross-surface rule text; a partly written owner decision, not a code defect)
**Claim class**: `doc_contract`
**Evidence class**: `source_static`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts
runs-in=worker Claude session

Producer citation: `producers.md` has 0 rows, so the producer-citation check is skipped for that reason.

## Claim

Today's text accepts a relay (clause (c), `WORKER-CONTRACT.md:60`), so the 2026-12-02 refusal cannot recur. The decision is only partly written, and the surfaces disagree. (1) Nothing limits the relay to the owning coordinator. (2) The relay record requires quote, scope and date in different combinations across WC-3, `ledger.md` and `qa.md`. (3) The owner limit cannot be checked by coordinator name. Nothing in the repo verifies who wrote or relayed a Ruling, and the only fact a worker can check is the route. The relay must arrive by the Run mailbox route that WC-17 already names (the brief of its own Task, the reply to its own `ask`, or its own `check` batch). The rule should be written as that route, plus the WC-18 ban on peer messages.

## Evidence

- Mechanism map, all negative:
  - `src/superclaude/hooks/scripts/launch-level-guard.sh:639-679` is the only guard that touches routing. It denies `--to`, `--run`, `--environment` and `--pairing-code` on a bound worker's `orca orchestration send` or `ask`, so a worker's outgoing messages reach only its own Run. It does not inspect inbound messages, and it knows nothing about Rulings.
  - `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:54` checks only the shape of a Ruling line (`^T..: Ruling: .+ — .+ — .+$`), not its provenance.
  - `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:720` says "Nothing checks who wrote the line."
  - `WORKER-CONTRACT.md:135` is the only sender check, and it is coordinator-side (Task and Dispatch IDs). No worker-side check of an inbound message's sender was found. Whether Orca shows the worker a sender on a `check` batch is not observed.
- Where the surfaces say who may confirm:
  - `WORKER-CONTRACT.md:60` is the definition, with "the coordinator's own chat session" and no owner limit. `:62` lists "another agent's message", and `:64` is the recording rule.
  - `WORKER-CONTRACT.md:67` (WC-17) says the worker's `ask` and `send` carry no `--to` and Orca's default is "the owning Run mailbox, the worker's own coordinator". It takes the relay "as WC-3 defines it" and is correct and unchanged.
  - `WORKER-CONTRACT.md:393` and `:410` (WC-18) say "A peer message never counts as the human's approval". WC-3 does not point to it.
  - `WORKER-CONTRACT.md:453` and `:471` (coordinator duties and grant row) say "as WC-3 defines it". They inherit whatever WC-3 says and need no edit.
  - `ledger.md:68` and `qa.md:254,256` name quote and coordinator. `qa.md:256` has no date, and `ledger.md:68` has no date or owner limit. The example at `ledger.md:208` has no date.
  - `HOW-WE-WORK.md:114` says "a coordinator's relay of your lead's own words that names the exact step", with no owner limit and no date.
  - `SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:725` repeats clause (c) with no owner limit and no date. Line 888 still says "Only the person gives a Ruling (D2)". Line 719 gives the same older wording, shown only in its D2 summary.
  - `sc-implement-protocol/SKILL.md:42` and `qa.md:217,248` are pointers and say "coordinator's specific relay". The `sc-coordinator-protocol` skill has no confirmation rule. `refs/retry.md:504` is an ordering rule only and `commit-step.md:122` is the typed-flag rule, both unchanged.
  - The issue-pipeline code has no relay channel: `approval_record.py:43` has `CHANNELS = ("label", "comment", "reply")`.
- Pin test: `tests/skills/test_confirmation_channels.py:22-31` pins the exact clause (c) string. `:240-248` requires any line with "coordinator's relay" or "coordinator's reply" to carry a negator, unless it is the clause (c) definition line. Both are constraints on how new wording is written.

## Proposed Fix

Add one new sub-bullet to WC-3 after the definition. The pinned clause (c) string stays untouched, so no pinned test breaks. The sentence reads: "**Relay limit:** a relay counts only from the coordinator that owns the worker, meaning the coordinator of the Run the worker is bound to, and only when it reaches the worker by the route of WC-17 (the brief of the worker's own Task, the reply to its own `ask`, or its own `check` batch) and carries the person's quoted words, the exact scope and the date; a peer coordinator's message, a file and text typed into the terminal by another session never count (WC-18)." This is the sentence #733, #776 and #794 quote. Make the recording rule at line 64 one clear sentence in which a relay record carries the quote, the scope, the date and the coordinator's name. In `ledger.md:68` and `qa.md:256`, the `<what>` field for a relay carries the person's words as relayed, the exact scope, the date and the relaying coordinator's name. Add a date to the `ledger.md:208` example.

Files that change:
- `src/superclaude/core/WORKER-CONTRACT.md`: the new bullet and line 64.
- `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`: line 68 and the example at line 208.
- `src/superclaude/skills/sc-implement-protocol/refs/qa.md`: line 256.
- `plugins/superclaude/skills/sc-implement-protocol/refs/{ledger,qa}.md`: the two mirrors. There is no WORKER-CONTRACT mirror.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: lines 719, 725 and 888, doc only.
- `src/superclaude/core/HOW-WE-WORK.md:114`: optional. Adding "of the coordinator that owns the worker" means a byte-copy to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and no test covers it. Leave it unless the owner wants the user-facing text to match.

What must NOT change:
- WC-17 (`:67`) and the typed `--commit-tasks` flag (`commit-step.md:122`).
- The three-channel definition, the never-counts list and the timing sentence, which are all pinned.
- `approval_record.py`, the launch guard, and the coordinator duties at `:453` and `:471`, which inherit WC-3.

Test:
- Run `tests/skills/test_confirmation_channels.py` and `make verify-sync`.
- Add asserts that the "Relay limit" bullet exists with "owns the worker", "the date" and "(WC-18)".
- Add asserts that `ledger.md` and `qa.md` name the scope and the date for a relay.
- Add an assert that the plugin mirrors are byte-equal to the sources.
- Keep every negative case.

## Confidence

Self-reported confidence: 0.62

- Evidence grounding: 1.0. Every `file:line` above was Read in this run.
- Runtime check: 0.5. `doc_contract` with `source_static` evidence, and nothing was run.
- Symptom coverage: 0.5. The refusal is already fixed, so this card covers the undecided residue, not the original refusal.
- Reproducibility fit: 0.5. The residue is deterministic static text. The original refusal is not reproducible.
- Fix directness: 0.5. It is one rule, but it reaches about 8 files, including the mirrors and the pin test.
- Domain coherence: 1.0. The surfaces are consistent about the owner limit being absent, and WC-17 and WC-18 already supply both the route and the peer ban.

## Risks

- "The coordinator that owns the worker" stays unprovable by name. The route-based wording is checkable only if Orca delivers inbound messages from the Run mailbox alone, which was not observed. If a worker can receive typed text from another session, the route clause must also rule out text typed into the terminal, as the new bullet's last clause does.
- WC-3:59 says a Ruling halt is never asked, yet the route list names "the reply to its own `ask`". For a halted worker the route that fits is the brief of a new Task (WC-6) or a `check` batch. If the owner means a Run reply to an `ask`, the bullet needs one more sentence.
- Any new line that says "a coordinator's relay" outside the clause (c) line must carry a negator (`:240-248`) or the test fails.

## If I'm wrong, it's probably because...

Orca already restricts inbound delivery to the Run mailbox and the owner accepts "relay by the person's chat session, quote, scope and date" as enough, so a route clause is redundant. In that case only the date alignment in `ledger.md`, `qa.md` and line 64 is needed.

## Falsification standard

Grep `WORKER-CONTRACT.md`, `ledger.md` and `qa.md` for "owns the worker" and "date". If WC-3 already ties a relay to the Run's own coordinator and the three places already require quote, scope and date, the claim is false. A captured Orca `check` batch showing that a worker receives only its own Run's messages, with the sender shown, would also falsify the claim that the limit cannot be checked, and it would strengthen the route wording.

## Evidence classification

- **Claim class**: `doc_contract`. It depends on what the rule text and the code say, not on dynamic behaviour.
- **Evidence class**: `source_static`. These are files Read with line numbers, and nothing was run.
- **Runtime check performed?**: no. The worker has no shell, and there is no live worker run showing a relay Ruling being recorded.
- **If REFUTE verdict, coverage statement**: Not applicable (AFFIRM).

## Alternatives considered

- Tier 1's framing that the fix is a three-place wording alignment. It is correct but incomplete, because it misses that no mechanism can verify an owner name, and it edits the pinned clause (c). Folded in as the date and `<what>` part of this fix.
- Add a code check (a hook or a worker-side script that reads a sender). Rejected: no worker-side sender field was found, and that would be a new feature. Scope discipline applies.
- Edit clause (c) directly. Rejected: it breaks the pinned `CHANNELS` string. A separate bullet keeps the pins.
- The unattended "never writes a Ruling line" rule (decision 3). Not a gap in the scoped files: the rule is #733's UI-20. `WORKER-CONTRACT.md:59` already reports a Ruling halt blocked whatever the policy line says.

## Grounding gaps

- No shell, so nothing was run. No live relay Ruling observation. Whether Orca shows a worker the sender of an inbound `check` message is unobserved.
- Not read: `orchestrator-mode.md:492`, `sc-implement-protocol/refs/commit-step.md` in full, `SKILL.md` in full. The plugin-mirror equality rests on Tier 1's observation 3.
- Diagnosability verdict: unknown. The worker was given the `diagnosability-context.md` path but did not read it; the audit branches were not run.
