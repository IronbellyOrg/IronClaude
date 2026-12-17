# Diagnosability Tasklist
**Issue**: Routine orchestration check notifications are too frequent and noisy (issue 468)
**Verdict**: insufficient  **Complexity**: trivial  **failing_component**: src/superclaude/core/WORKER-CONTRACT.md (consumer) and the Orca pointer path (producer, outside this repo)  **Round**: 0 of 3 (not counted)  **re-run permitted**: unknown  **discriminator-required**: no  **capability-verdict**: n/a
**branch**: ironbelly/issue-468  **repro-venue-id**: coordinator-session-pointer-count

## Emitter search
emitters-found: 0 (the five Orca pointer-path files hold no emit call that records a pointer; branch A)
already-read-files: 5
usable-capture-routes: 2
Candidate routes: (1) saved coordinator transcripts under /home/coder/.claude/projects/*-Coordinator/*.jsonl hold each pointer as a user turn and each wait as a Bash tool call with timestamps; counting needs no run and no source edit (used this run). (2) Orca's own store, the `messages` table in orchestration.db (type, run_id, to_handle, created_at, delivered_at); read from a private copy, counts only (used this run). (3) Orca production source: excluded (not an authorized edit site; outside this repo).

## Discriminator rows
core-rows=2, pack-rows=0, total-rows=2
- M1 (core). Claim: heartbeat-only batches dominate the pointer count in a coordinator session. Observable: the heartbeat-only share of the batches behind each prompt. Probe: read-only count (artifact-file). value-if-true: heartbeat-only batches are the majority of prompts; value-if-false: batches holding worker_done, question, status or escalation are the majority. Mapping: consistent / refuted / inconclusive (empty or unreconstructable = unobserved). State: PARTLY OBSERVED, per-prompt share still unobserved. Observed: heartbeats are 4664 of 7498 stored messages (62%) and 3348 of 5748 (58%) in coordinator run mailboxes; for the days of the 139-prompt session (2026-11-23 to 2026-11-25) 297 heartbeat and 218 other messages (58%). Not reconstructible: batch composition per prompt (a prompt covers every unread message at that moment and `delivered_at` can be reset; Orca does not record pointer injections). Outcome so far: inconclusive for the per-prompt claim; heartbeats are the majority message type.
- M2 (core). Claim: Orca writes the pointer only for message types that no armed wait lists. Observable: for each pointer prompt in a coordinator transcript, whether an all-nine wait was armed. Probe: read-only comparison over transcripts (artifact-file). value-if-true (claim holds): no prompt appears under an armed all-nine wait; value-if-false (claim refuted): at least one prompt falls inside an armed all-nine wait interval. Mapping: no overlap = consistent, any overlap = refuted, no armed wait = inconclusive. State: OBSERVED, consistent: 360 armed all-nine waits (249 + 110 + 1, all with `run_in_background` true, `--timeout-ms 300000`) in 3 coordinator sessions produced 0 prompts; one session with no armed wait produced 139. Limits: heartbeat arrival during those waits is not confirmed (background-wait output is not in the transcripts; the database copy ends 2026-11-26T18:30, before most of the wait windows); the sessions are in different projects and dates; worker counts unknown.

## Bracket
Not triggered.

## Fix candidate
None proposed by the audit (see REPORT.md for the diagnosis-level proposal).

## Hard Constraints
- INVOCATION SITES only; ADDITIVE only; each task is annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.`

## Implementation tasks
### Task 1: Record the baseline pointer rate and heartbeat share in the coordinator run notes (task type 4, artifact capture)
- Invocation site: none in production source; a read-only count over saved transcripts and a read-only copy of Orca's store, run by the person or coordinator (M1, M2).
- Rationale: answers "when" (frequency) for the done-when baseline: baseline so far is 139 prompts in about 26 hours between the first (2026-11-23T22:45Z) and last (2026-11-25T01:01Z) prompt of one session whose whole window is about 66 hours (peak 44 in one hour), 0 under armed waits.
- Operational verification: counts, window and source files are written to the run notes.
- Rollback: delete the note; nothing else was changed.

## Verification
M1 and M2 observed values and windows recorded next to the later post-change count.

## Rollback
Nothing to revert; no source or config was touched.

## Patch-round counter
identity: ironbelly/issue-468:coordinator-session-pointer-count; value: not incremented (discriminator-required: no); snapshot: none.
