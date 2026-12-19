# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Source: fault-finder agent (sonnet), persisted by the orchestrator. The agent's reply was truncated by the harness in the middle of INV-006's evidence; the orchestrator completed the missing part of INV-006 by reading `~/.claude/skills/sc-implement-protocol/refs/qa.md` lines 13-17, 52 and 61 itself (see the note under the table).

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | The acceptance check at plan:33 can be read literally ("`git status --short` shows `.dev/ll-obs/C.txt`") | UNADDRESSED | MEDIUM | plan:29 says `.dev/ll-obs/` does not exist today. For a new untracked directory `git status --short` prints `?? .dev/ll-obs/`, not the file path, so the check needs `-uall` or an explicit path. The checkout already has untracked `.dev/issues/842/`, `.dev/reflect/...` and the TASK-WF package, so a naive "only change" rule fails on the baseline (fault-finder; not run, from reading and git defaults). |
| INV-002 | count_divergence | A single "the commit" check covers the scope; the Round 2 remedy of scoping to `git diff --cached --name-only` assumes one commit and one moment | UNADDRESSED | MEDIUM | plan:44 checks only "the commit"; plan:41 runs `/sc:pr-submit --monitor 3`, which can push later fix commits. A staged-set check is blind to those and to unstaged edits. The remedy should check the branch diff (merge-base to HEAD). |
| INV-003 | collection_boundaries | Staging `.dev/tasks` is a bounded set ("bookkeeping") | UNADDRESSED | LOW | plan:22 and plan:41 stage the whole `.dev/tasks` directory; a rewritten check should allow only the package folder `.dev/tasks/to-do/TASK-WF-issueSummary-20261125-164817/**`. |
| INV-004 | guard_conditions | The PR base branch is settled, so a baseline-aware diff has a known baseline | UNADDRESSED | LOW | source.md:11 names `integration` as the default branch; the session git status names `master` as the usual base; plan:41 and plan:45 name no base. The remedy must name the baseline explicitly. |
| INV-005 | interaction_effects | Push-before-check ordering (F-3) and `.dev/tasks` staging (F-2) are independent Notes | ADDRESSED | LOW | plan:41 lists `git push` before "Before committing, check..."; the check guards the PR, not the push. No interaction above Note level. |
| INV-006 | sufficiency_challenge | QA-1 alone justifies FAIL because weak acceptance checks cause a wrong outcome | UNADDRESSED | MEDIUM | The FAIL verdict reverses if scope is enforced by something other than plan:33 and plan:44. Candidate: the executor's QA. `/sc:implement`'s review compares the diff to parent-spec `## Constraints` (qa.md:16) and its `quoted-constraint-breach` answer is a blocking trigger when the diff violates a quoted Constraints item (qa.md:52), the quote being byte-present in the plan Constraints (qa.md:61). plan:19 says "Create only `.dev/ll-obs/C.txt`". Verified by the orchestrator in qa.md:13-17, 52, 61. |

Note on INV-006: the downstream condition holds. The one-file scope is also enforced by the executor's QA through plan:19, so a stray documentation change that passes the thin bullets at plan:33 and plan:44 would still be caught as a blocking `quoted-constraint-breach`. That does not remove QA-1's observation (the bullets are thin) but weakens the claim that the plan lacks any enforcement of "Create only".

## Summary

- **Total findings**: 6
- **ADDRESSED**: 1
- **UNADDRESSED**: 5
  - HIGH: 0
  - MEDIUM: 3 (INV-001, INV-002, INV-006)
  - LOW: 2 (INV-003, INV-004)

Gate: no HIGH-severity UNADDRESSED invariant, so convergence is not blocked. The 3 MEDIUM items are warnings (INV-001, INV-002, INV-006).
