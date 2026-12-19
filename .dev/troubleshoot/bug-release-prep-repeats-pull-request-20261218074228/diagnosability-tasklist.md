# Diagnosability Tasklist
**Issue**: Release prep repeats the pull request merge guard's gh pr ready command to the person when submission holds the draft
**Verdict**: partial  **Complexity**: trivial  **failing_component**: src/superclaude/skills/sc-release-prep-protocol/SKILL.md  **Round**: 0 of 3  **re-run permitted**: unknown  **discriminator-required**: no  **capability-verdict**: n/a
**branch**: clayphi/fix-1448-prep-no-relayed-command  **repro-venue-id**: nested claude -p run of /sc:release-prep on a scratch repository (stage 6 of issue 1374)

## Emitter search
emitter-search: n/a (no single-expression predicate; the datum is a quoted sentence in the captured stream, not a boolean or enum at a known file:line)
emitters-found: 0
already-read-files: 1 (stage6/run.jsonl)
usable-capture-routes: 1
Candidate route: the existing artifact `stage6/run.jsonl` (the nested run's `--output-format stream-json` stream, already saved by `stage6/run.sh`), read-only, bound to the run `claude -p "/sc:release-prep 6.5.0"`. Permission to run anything new is recorded as `re-run permitted: unknown`: nothing below is executed by this run; the parent only reads existing artifacts.

## Discriminator rows
core-rows=0, pack-rows=0, total-rows=0. Not required: `producers.md` has no enumerated producer rows (the datum is not categorical) and the datum is present in the captured failing-run output.

## Hard Constraints
- INVOCATION SITES only; ADDITIVE only; each task is annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.`

## Implementation tasks
### Task 1: Re-observe a held-draft run after the fix (task type 1, env/invocation only)
- Invocation site: `.dev/issues/1374/stage6/run.sh` (the saved invocation of `claude -p "/sc:release-prep <version>" --dangerously-skip-permissions` with the stream written to `run.jsonl`).
- Current code: the script already saves the stream; no edit is needed.
- Measurement it enables (informational, nothing is executed now): after the fix, a run on a repository where no reviewer answers and there is no CI should end with prep's closing sentences stating the draft hold in plain words and naming no command. Observable: the closing sentences in the new stream. Pending: a real run costs about 18 US dollars (`stage6-record.md:11`) and opens a pull request on a scratch repository, so it needs the owner's go; until then the claim "the fix stops the relay in a live run" stays `unobserved`.
- Rationale: answers the missing "Why" only by observation of the fixed text, not by inference.
- Operational verification: the new `run.jsonl` contains no `gh pr ready` string.
- Rollback: none needed (no edit).

## Verification
The text test added by the fix pins the written boundary; a live re-run (Task 1) is the only observation of model behaviour and is pending.

## Rollback
No instrumentation is added by this tasklist.

## Patch-round counter
Not incremented (discriminator-required: no). Authoritative store `<repo-root>/.dev/troubleshoot/diagnosability-rounds.json`: unchanged. Snapshot: round 0 of 3.
