# Diagnosability Tasklist
**Issue**: Worker sessions pushed plan packages with review_verdict FAIL into pull requests 1129, 1132 and 1137
**Verdict**: partial  **Complexity**: trivial  **failing_component**: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py  **Round**: 0 of 3  **re-run permitted**: unknown  **discriminator-required**: no  **capability-verdict**: n/a
**branch**: ironbelly/issue-1147  **repro-venue-id**: worker session publish step (no re-run; transcripts only)

This tasklist is a proposal. Nothing in it was applied or run.

## Emitter search
emitters-found: 2 (remediate.py:104 stdout JSON for `route`; remediate.py:731 stdout JSON for `mark` and the other subcommands)
already-read-files: 2 (the two worker transcripts, read in full by digest)
usable-capture-routes: 1
Candidate routes: (a) the worker session transcripts, which already hold the stdout of every helper call with timestamps (existing artifact, read-only, provenance in tier1-observation.md); excluded: a new log line inside remediate.py (production source, never an authorized edit site for this tasklist). Execution permission: no new run is needed, so `re-run permitted` stays unknown and nothing waits on it.

## Discriminator rows
core-rows=0, pack-rows=0, total-rows=0. `discriminator-required: no`: producers.md has zero producer rows and the observed datum is present in the captured transcripts, so no probe pair is emitted.

## Bracket
Not triggered.

## Fix candidate
Proposal only, no authorization implied: the remediation proposal of issue 1147 adds a plan gate (`remediate.py gate`) and a durable `regenerations` count. Verification for it is in that proposal's test list.

## Hard Constraints
- INVOCATION SITES only; ADDITIVE only; each task is annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.`

## Implementation tasks
### Task 1: Keep the helper's printed result next to the package (invocation site, task type 4)
- Invocation site: the worker's own call to the helper in the Wave 4R steps (a shell command run by the agent, not remediate.py).
- Current code: the result is printed to the terminal only and survives solely in the session transcript.
- Change: append the printed JSON to `.dev/tasks/to-do/<id>/artifacts/route.log` with a timestamp from `date -u`, by adding `| tee -a <that file>` at the invocation. Annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.`
- Rationale: answers When and Why for later incidents without reading a 15 MB transcript.
- Rollback: remove the `tee` and the log file.

## Verification
Task 1: after one run of the Wave 4R steps, `artifacts/route.log` holds one timestamped line per `route` and `mark` call. No causal values are preregistered (there is no measurement row).

## Rollback
Per task as above.

## Patch-round counter
Not incremented: `discriminator-required: no`. The authoritative store `.dev/troubleshoot/diagnosability-rounds.json` was not read or written for this run.
