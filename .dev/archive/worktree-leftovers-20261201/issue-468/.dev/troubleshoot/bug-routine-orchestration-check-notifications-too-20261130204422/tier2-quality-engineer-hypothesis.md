# Hypothesis: A routine-check exemption is safe only if it is judged on the whole FIFO batch after the sweep, and the cheapest edit is one new style subsection plus one reworded sentence at pragmatic.md:22. That edit changes one existing pin and leaves the other style pins untouched.

**Agent**: quality-engineer (edge cases and test coverage), run as troubleshoot-analyst
**Tier**: 2
**Timestamp**: 2026-11-30 (date from the environment; no clock time supplied)
**Cause class**: Documented behaviour / contract gap (no rule for a heartbeat-only batch; the style demands a table on every reply)
**Claim class**: `mixed` (the edit set is `doc_contract`; "a coordinator following the prose stays silent safely" is `runtime_behavior`)
**Evidence class**: `source_static` (every cited line read by the worker). No executed reproducer.
**Verdict direction**: `AFFIRM` (Tier 1's target, with a narrowed edit set)
**Consistency with docs**: aligned. Follows doc-context.md restrictions 1, 2, 3 and 4. Two flags: line 22's "only exception" sentence has to change, and the owner memory "decision ledger only" is broader than this exemption.
runs-in=coordinator Claude session
runs-in=Orca main process

## Claim

A coordinator reply may skip the DONE / NEXT table only when ALL of the following hold, judged after the sweep that follows the wake. Each is a condition that, if false, forces the ordinary table.
- **Role.** An explicit coordinator assignment is in force, never inferred from message text (pragmatic.md:24).
- **Batch.** The whole delivered FIFO batch is heartbeat-only: every message's envelope `type` is exactly `heartbeat`; an unknown type or any of the eight other types fails the test. The contract replays the whole batch until `--ack` (WORKER-CONTRACT.md:106) and sends unknown types to S11 and shows them (:108).
- **Content.** No heartbeat body or token reports a failure, a block or a question. The envelope type is the classifier, but body text is still read as data.
- **Ack.** The run-notes line per message ID was written and `--ack` succeeded (:107). A replayed batch whose earlier ack failed is a failure and gets the table.
- **Sweep.** The post-wake sweep (:113) fired no trigger and took no action: no late heartbeat past deadline W for any worker, no L1 to L5 step.
- **Turn.** No owner chat turn, no other tool result needing an answer, and no `/sc:sweep` reply (which keeps its own exemption) in the same turn.

Heartbeats with an advanced progress token are routine: a token advance only resets the stall clock (:116), so it needs a run-notes line and nothing printed. This departs from the brief's listing of "changed token" and is flagged as an owner scope choice.

## Evidence

- `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/output-styles/pragmatic.md:22` - "EVERY response includes a DONE / NEXT table. The only exception is the sweep chat-summary exception defined in the four sub-bullets below." After a second exemption this sentence is false as written; the lines pinned at tests/commands/test_sweep_command.py:561-563 are wrong too.
- `/home/coder/workspaces/worktrees/IronClaude/issue-468/tests/commands/test_sweep_command.py:552-556` - `_style_rule()` runs from line 22 to "\n- When no decision genuinely belongs" and must be exactly 5 lines. A fifth sub-bullet inside lines 22-26 breaks it.
- `test_sweep_command.py:622-624` - the qualifier "Except for the sweep chat-summary exception above," must appear exactly 6 times; `:577-619` pins the six sites verbatim; `:627-632` pins counts (4 "non-exempt example", 4 "| Status | Result |", 2 "| NEXT | None. |"); `:635-637` bars "chat-summary" after "## Work discipline".
- `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md:106-111` - whole-batch replay, run-notes-before-ack, S11 for unknown types, "heartbeat updates the worker's heartbeat record and is never a stall proof"; line 113 puts the sweep after every wake.
- `/home/coder/workspaces/worktrees/IronClaude/issue-468/tests/skills/test_worker_contract.py:918-933` - the repo-setup gate; `_REPO_CODE_SPAN_RE` (:903-908) matches only code spans starting with a launcher or script name. A new bullet is safe if it uses prose and the word `heartbeat`. `:1012` and `:1241` run every `RULE_PHRASES` entry through a presence test and a removal test, so a new entry with ident `None` gets both for free.

## Proposed Fix

One fix, in the style, plus a one-line contract definition.
1. In pragmatic.md add a new `#### Routine orchestration checks` subsection after the "Status and wrap-ups" bullets and before "#### Response templates". It holds the six conditions. It has no example table and does not use the phrases "non-exempt example" or "chat-summary". It states the exemption is presentation-only and takes precedence over the six qualified sites.
2. Reword line 22 to "The only exceptions are the sweep chat-summary exception defined in the four sub-bullets below and the routine-check exemption defined under Routine orchestration checks." Keep the placement sentence verbatim.
3. Leave the six qualifier sites verbatim (avoids 7 parametrized tests and the count==6 pin). Cost: the six sites read as sweep-only, so the new section's precedence sentence has to carry the override.
4. After WORKER-CONTRACT.md:111, add a bullet defining "heartbeat-only batch" (every message in the delivered batch is type `heartbeat`, acked after its run-notes line). Do not touch :106-111.

Files (planning only): `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/output-styles/pragmatic.md`, `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md`, `/home/coder/workspaces/worktrees/IronClaude/issue-468/tests/commands/test_sweep_command.py` (only the :559-563 assertion), `/home/coder/workspaces/worktrees/IronClaude/issue-468/tests/skills/test_worker_contract.py` (one new `RULE_PHRASES` entry), and a new `/home/coder/workspaces/worktrees/IronClaude/issue-468/tests/commands/test_routine_check_exemption.py`. Then `make sync-dev` and `make verify-sync`.

Pins that break: only `test_sweep_command.py:559-568` (the "only exception is" substring). Pins that stay green, provided the placement and phrase limits above are kept: :552, :571, :577-625, :627-632, :635, tests/commands/test_pragmatic_plain_english.py (all headings and splits intact), and the worker-contract gates.

New test, wording only: the section exists and sits before "## Work discipline"; it names each of the six conditions; it names the whole batch, `type` exactly `heartbeat`, unknown type, question, decision_gate, failure, ack, sweep, owner turn and the assignment gate; line 22 names both exceptions; the contract's "heartbeat-only batch" phrase equals the style's phrase; a tmp_path mutation test (pattern of test_worker_contract.py:1241-1248) shows that removing any condition phrase fails the check.

A test cannot pin: no repo code runs the wait or composes batches; nothing proves the coordinator model stays silent, or that Orca batches heartbeats alone; nor the printed rate.

## Confidence

Self-reported: 0.55 (0.65 cap for `runtime_behavior` with static evidence; below it because the model-behaviour half is unobserved).
- Evidence grounding 1.0 (every citation read); Runtime check 0.5 (no executed reproducer, no test run); Symptom coverage 0.5 (printed tables only); Reproducibility fit 0.5 (O7 time-matched, not cause-matched); Fix directness 0.5 (effect on printed rate unobserved); Domain coherence 1.0 (follows the sweep-exception pattern, keeps all pins except one).

## Risks

- **Silent decision loss.** There is no ledger. A routine reply with no table drops the NEXT-row reminder of an earlier unanswered question or decision_gate. The owner memory "decision ledger only" (2026-11-09) wants outstanding decisions printed on automated checks. The exemption should state that an outstanding person-decision is not a routine check, or the owner must accept losing the reminder.
- **Body text.** A `heartbeat` whose body reports a failure or asks something has the routine type but decision content; only the "Content" condition guards this.
- **Subagent injection.** `src/superclaude/hooks/scripts/pragmatic-subagent.js:7` loads the whole installed style into subagents, so subagents also see the exemption; the role gate must stay explicit.
- **Stale sites.** The six qualified sites stay sweep-only, so a literal reading could still print a table in a routine wrap-up; the precedence sentence is the only mitigation.
- **Mixed batch.** A heartbeat plus a question is not routine; the whole batch gets the ordinary table.
- **Replay.** A replayed batch gets the same verdict; a growing replay is re-judged on the full batch.

## If I'm wrong, it's probably because...

The tables after heartbeat-only wakes are really answers to owner chat turns or to worker results in the same minute (O7's own caveat); then the exemption would rarely fire and the printed rate would not move.

## Falsification standard

# Discriminator: do the replies after heartbeat-only deliveries carry decision content?
Hypothesis A: the 10 replies after heartbeat-only deliveries are pure status, so skipping the table loses nothing.
Hypothesis B: some of those replies carry an outstanding question or approval request that the table repeats, so skipping it drops a reminder.
Observable that differs: `hb-only-reply-has-decision` (boolean), computed from the coordinator transcript f4243508-2d34-4861-b95b-8a2108d737b0.jsonl. True if any of the 10 replies listed in O7 contains an answer line ("Yes:" or "No:") or a question to the person.
Exact probe: read-only `jq` over that transcript, selecting the 10 replies by the O7 delivery times and testing their text blocks with the regex `Yes:|No:|\?`. A complete capture of all 10 reduces to true or false; a missing, empty or partial capture is unobserved. Not run by the worker.
Primitive under dispute, fetched verbatim: pragmatic.md:43 "Follow every question or approval request with one line per possible answer saying what that answer would do."
Reference-context value: n/a
Reference note (orchestrator repair of assertion A6): first_instrumented_run=true for this probe (first written in this run, never run; audit.log records the evidence).
Pre-registered outcome table:
| Probe result | A | B |
|---|---|---|
| true | refuted for those replies | consistent |
| false | consistent (compatibility only; 10 replies in one session) | refuted for those 10 replies |
Falsifier sentence: "If hb-only-reply-has-decision=true on the complete capture, A is false for those replies, and the exemption needs the outstanding-decision condition." If false, no further falsifier is established.

## Evidence classification

- **Claim class**: `mixed`. **Evidence class**: `source_static`. **Runtime check performed?**: no (worker may not run tests or commands; Orca batch composition is outside the repo). **Verdict**: AFFIRM, so no REFUTE coverage statement.

## Alternatives considered

- Edit all six qualified sites plus line 22: more consistent prose but breaks 7 or more tests (six parametrized sites and count==6); not worth it for the same behaviour.
- A fifth sub-bullet inside lines 22-26: rejected, breaks :552 and the parity checks with the sweep skill's four parts.
- A contract-only coalescing or re-arm bullet: cannot reach printed tables (O5: rate only fell from 0.55 to 0.49 per minute after arming).

## Grounding gaps

- tests/skills/test_review_severity_mapping.py and test_review_severity_rule.py were read by grep only; they read pragmatic.md for the S1-S5 bullets, far from the insertion point; treated as unaffected. UNVERIFIED.
- Docs sweep: grep of docs/ found nothing that pins "DONE / NEXT" besides user-guide/commands.md:616 and orchestrator-mode.md:1056 (the latter points at a design addendum, not opened). Neither is a test pin. doc-context.md missed `src/superclaude/hooks/scripts/pragmatic-subagent.js:7` and `src/superclaude/skills/sc-sweep-protocol/SKILL.md:33-35` (the skill mirrors the sweep exception; test_sweep_command.py:385 pins the "no general exemption" sentence in both files).
- The probe above and M1 stay unobserved; whether the model stays silent in practice is unobserved, and so is the effect on the printed rate.
- Diagnosability verdict partial (diagnosability-context.md); no log records why a reply printed a table.
