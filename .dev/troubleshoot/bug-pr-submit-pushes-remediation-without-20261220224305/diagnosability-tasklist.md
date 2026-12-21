# Diagnosability Tasklist

**Issue**: /sc:pr-submit pushes a remediation without checking that the pull request is still open (issue 1153)
**Verdict**: partial  **Complexity**: trivial  **failing_component**: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md  **Round**: 1 of 3  **re-run permitted**: unknown  **discriminator-required**: no  **capability-verdict**: n/a
**branch**: ironbelly/issue-1153  **repro-venue-id**: pr-submit wave 6 pre-push head guard, local scenario driver (no matrix job)

This tasklist is informational: complexity is trivial and the claim is a static defect, so nothing here gates the diagnosis. All rows are pending proposals; this worker executes none of them.

## Emitter search

emitters-found: 3 (`fsm.py:364`, `:371`, `:376`: the `push_decision`, `push_initiated` and `push_completed` payloads; none carries PR state)
already-read-files: 3 (`fsm.py`, `run_log.py`, `merge_guard.py`)
usable-capture-routes: 1
Candidate routes and exclusions:
- Production-source emit calls (`build_push_triad` payloads): excluded as an edit site for this tasklist (constraint 1). Adding a state field there belongs to the fix proposal, under `## Fix candidate`.
- Read-only PR-state read at the invocation site (the operator or session running the skill reads `state,headRefName,headRefOid` of the PR immediately before the push and prints `pr_state=<value>`): technically viable, needs no source edit. Execution is pending: `re-run permitted: unknown` (no live PR is in scope, and this worker takes no outward action). Never prints an expected value; a read error prints `pr_state=unobserved`.

## Discriminator rows

(none: `discriminator-required: no`; there is one claim and no observed value to split among producers; `producers.md` holds no rows.)
core-rows=0, pack-rows=0, total-rows=0

## Bracket

(not triggered)

## Fix candidate

Proposal only, subject to the existing `--fix` and confirmation gates; no diff is written here. See REPORT.md, Proposed Fix.

## Hard Constraints

- INVOCATION SITES only; ADDITIVE only; each task is annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.`

## Implementation tasks

### Task 1: Print the PR state next to the push decision at the invocation site (task type 5, fail-closed observed-value emission)

- Invocation site: the operator's command line that runs `/sc:pr-submit --monitor 3 --merge-guard off`, immediately before Wave 6 (no source file is edited).
- Current code: none; the only off-mode signal is `Remediation is unprotected: --merge-guard off.` (`SKILL.md:329`).
- Change: one read-only line `pr_state=<OPEN|MERGED|CLOSED|unobserved>` captured with the PR head fields; annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.`
- Linked measurement: none (no discriminator row); names the missing evidence "PR state at push time".
- Rationale: answers the missing Why of the 3-W's coverage.
- Verification: with a PR that is MERGED, the line reads `pr_state=MERGED`; with the read failing, `pr_state=unobserved`.
- Rollback: delete the line.

## Verification

Task 1 is pending. No measurement was executed by this run.

## Rollback

Task 1: remove the annotated line.

## Patch-round counter

Identity: `ironbelly/issue-1153` / `pr-submit wave 6 pre-push head guard, local scenario driver`. This run did not increment the counter (`discriminator-required: no`), so no entry was written to `.dev/troubleshoot/diagnosability-rounds.json` and no per-run snapshot exists. Round 1 of 3 is nominal.
