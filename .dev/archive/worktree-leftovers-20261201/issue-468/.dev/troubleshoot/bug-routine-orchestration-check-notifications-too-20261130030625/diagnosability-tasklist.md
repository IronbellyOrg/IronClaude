# Diagnosability Tasklist
**Issue**: Routine orchestration check notifications are too frequent and noisy (issue 468)
**Verdict**: insufficient  **Complexity**: trivial  **failing_component**: src/superclaude/core/WORKER-CONTRACT.md (consumer) and the Orca pointer path (producer, outside this repo)  **Round**: 0 of 3 (not counted)  **re-run permitted**: unknown  **discriminator-required**: no  **capability-verdict**: n/a
**branch**: ironbelly/issue-468  **repro-venue-id**: coordinator-session-pointer-count

## Emitter search
emitters-found: 0 (mailbox-pointer-delivery.ts, mailbox-pointer-eligibility.ts, send-point-to-point.ts heartbeat path: no emit call that records a pointer)
already-read-files: 3
usable-capture-routes: 1
Candidate routes: (1) existing coordinator session transcripts (JSONL under the Claude project folders, and the TSV extracts in .dev/experiments/346-validation/phase1/scratch/) hold each pointer as a user turn "You have N orchestration message(s)"; counting those lines per hour needs no new run and no source edit. Eligible, artifact-file access only. (2) Orca production source: excluded (not an authorized edit site, and outside this repo). Sample count already taken: 3 pointer lines in 6 worker-session extracts (bmad 1, i339 2); those are worker sessions, not a coordinator, so they are NOT a baseline.

## Discriminator rows
core-rows=2, pack-rows=0, total-rows=2
- M1 (core). Claim: heartbeat-only pointers dominate the pointer count in a coordinator session. Observable: per-hour count of user turns matching `You have \d+ (new )?orchestration messages?` in one coordinator transcript, split by whether the next `orca orchestration check` result contained only heartbeat messages. Probe: read-only count over an existing transcript file (artifact-file). value-if-true: heartbeat-only batches are the majority; value-if-false: worker_done/question/status batches are the majority. Mapping: consistent / refuted / inconclusive (empty transcript = unobserved). Provenance: transcript path and session id, recorded by the person or coordinator. State: partially observed at Wave 5 (artifact-file counts, see tier1-observation.md "Captured coordinator-session counts"): in coordinator session 13857fc3 (2026-11-23 to 2026-11-26) 139 pointer prompts, 77 of them the held form, with no armed `check --wait` of any type in the session; the heartbeat-only share per pointer is NOT counted, so M1's true/false split is still pending. The paired discriminator (a pointer while an all-nine wait is continuously armed) is unobserved: only one transcript (2ef80283) has an armed all-nine wait and it shows 0 pointers over a single wait.

- M2 (core, added at Wave 5 from the Tier 2 root-cause card's falsification standard). Claim: Orca writes the pointer only for message types that no armed wait lists. Observable: for each pointer prompt in a coordinator transcript, whether an `orchestration check --wait` call listing `heartbeat` was running at that timestamp (tool-call start and end times). Probe: read-only comparison over an existing transcript (artifact-file). value-if-true (claim holds): no pointer prompt falls inside an armed all-nine wait interval; value-if-false (claim refuted): at least one pointer prompt falls inside an armed all-nine wait interval. Mapping: no overlap = consistent, one or more overlaps = refuted, no armed wait in the transcript = inconclusive (unobserved, not false). Provenance: transcript path and session id. State: pending; the only transcript with an armed all-nine wait (session 2ef80283, 2026-11-27) holds one wait and 0 pointers, which is consistent but covers a single wait of at most 5 minutes.

## Bracket
Not triggered.

## Fix candidate
None proposed by the audit (see REPORT.md for the diagnosis-level proposal).

## Hard Constraints
- INVOCATION SITES only; ADDITIVE only; each task is annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.`

## Implementation tasks
### Task 1: Record the baseline pointer rate from an existing coordinator transcript (task type 4, artifact capture)
- Invocation site: none in production source; a one-off read-only count over a saved coordinator transcript, run by the person or coordinator (see M1).
- Rationale: answers "when" (frequency) for the done-when baseline; the 50 percent target cannot be checked without it.
- Operational verification: the count and window are written to the coordinator run notes.
- Rollback: delete the note; nothing else was changed.

## Verification
M1 observed value and window length recorded next to the later post-change count.

## Rollback
Nothing to revert; no source or config was touched.

## Patch-round counter
identity: ironbelly/issue-468:coordinator-session-pointer-count; value: not incremented (discriminator-required: no); snapshot: none.
