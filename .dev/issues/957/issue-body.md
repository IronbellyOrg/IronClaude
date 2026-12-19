<!-- /sc:issue feature template (simple). Filled from the supplied description and a standard /sc:analyze pass, without --depth. -->

## Feature Summary

Approve the whole plan stage once, let advisory review and repair finish without another human approval, and have the coordinator bind the final plan hash immediately before `/sc:implement`. Automated scope, size, safety and lineage checks replace repeated approval stops; any failed check still goes to a person.

## Problem Statement

Owner directive of 2026-11-30, from the issue #949 case: "We cannot stop and ask for approval at this step ... determine other automated ways of mitigating that risk without requiring a human to approve and therefore stopping the entire process."

Rule WC-17 of the worker contract (installed at `/home/coder/.claude/WORKER-CONTRACT.md`; source location listed below) says that after a worker writes a plan it asks the coordinator once with the plan path, file list and plan hash, and continues only on an approval line that matches that exact hash. The brief says "follow rule WC-17 ... before any further step". Thus the worker also stops before its advisory review and repair.

Reported on 2026-11-30 on issue #949: the first plan (hash `6af0d76a...`) was approved. The independent review then failed it with **7 Blocking findings**, the workflow rule regenerated it **once**, and the new plan had a different hash (`bb1cc206...`). The worker stopped and asked for a second approval before it would run the review of the new plan. The owner answered the same question twice for what is one plan stage. The stop costs a wake, a human decision and idle time, and a human gate in the middle of the plan stage cannot be skipped by an unattended pipeline.

## User Story

As the owner overseeing coordinator-run work, I want one approval to cover writing, reviewing and repairing a plan within checked limits, so that the pipeline does not stop for repeated approvals while still refusing unsafe or out-of-scope implementation.

## Proposed Solution

**What the rule protects:** a person approves exactly the plan that will be implemented, so a change after approval cannot add scope. That risk is real, but a human stop in the middle of the plan stage is not the only way to cover it. The coordinator can check it automatically at the point where it matters: the start of `/sc:implement`.

1. **One approval covers the plan stage as a whole** (write, advisory review, repair, contracts). It is recorded once, at the plan's first hash. The worker does not ask again when review or repair changes the hash.
2. **Hash lineage is recorded, not asked about.** Each regenerated or repaired plan gets a record row that names its parent hash, the reason (review failure, repair) and the evidence. The chain from the approved hash to the final hash must be unbroken.
3. **The final hash is bound at the implement boundary by the coordinator**, with the automated checks below. A human is asked only when one of them fails (approval by exception).
4. **Automated checks all pass before `/sc:implement` starts**, as specified in the subsection below.
5. **After-the-fact visibility, not a stop:** the coordinator writes a plan-diff summary (approved plan against final plan) to a file and mentions it in its next report to the owner.
6. **After implement:** the coordinator compares the changed files to the approved scope before opening a pull request through `/sc:pr-submit --monitor 3`.
7. **What still needs a person:** the first plan approval at the start of the plan stage, and any failed check below.

### Automated checks before implement starts

All checks must pass:

- **Mechanical gate:** the final plan passed the mechanical gate.
- **Independent review:** `/sc:reflect` Tier 2 shows zero Blocking findings after at most **one repair pass**.
- **Scope:** the files the final plan names are a subset of the approved plan's file set plus the design's allowed file list, with **no new top-level directory**.
- **Size:** the task count and total file count stay within a set bound of the approved plan. The bound is a design decision. **Assumption: 25 percent**, retained from the description as a proposed value, not an established limit.
- **Forbidden actions:** the plan schedules no push, merge, commit, outward action, `.claude/` staging or secret handling, and does not change the launch guard or approval code unless the design names them.
- **Caps:** at most **one regeneration and one repair pass**.
- **Lineage intact:** every hash from the approved one to the final one has a record row with its parent; the initial approved hash is the root of that chain.

### Risks

- This weakens the guarantee that a person approved the exact plan implemented. Automated checks replace that guarantee for changes inside the plan stage; a check with a hole lets scope through.
- The size bound and the source of the "design's allowed file list" need precise definitions.
- Whoever can write the approval store could forge lineage rows; the store already has this trust level.
- A false pass of the independent review lets a bad plan through; the implement step keeps its own gates (spec check per task, ledger, stop list).

## Acceptance Criteria

- [ ] A plan stage whose review or repair changes the hash finishes without a second human approval, and the worker's `worker_done` reports the final directory, file list, hash and list of changes.
- [ ] The coordinator refuses to start `/sc:implement` and asks a person when any automated check fails; there is a test per check.
- [ ] A broken lineage (a non-root hash with no parent row) is refused.
- [ ] A repair that adds a file outside the approved set or the design's list is refused.
- [ ] The plan-diff summary exists for every plan whose hash changed.
- [ ] The first plan approval is still required.

## Out of Scope

**What still needs a person:** the first plan approval at the start of the plan stage, and any failed automated check. This does not remove claim approval or make a coordinator's own words count as a person's approval.

Do not change the launch guard or approval code through an approved plan-stage revision unless the design names those files. Implementing this feature itself necessarily changes approval code, so its design must name that code explicitly.

No new authority to push, merge, commit, stage `.claude/`, handle secrets or perform outward actions is granted. Existing implement gates, Ruling and freeze rules, worker/coordinator ownership, and PR submission through `/sc:pr-submit --monitor 3` remain in force. This issue does not implement the broader two-approval skill, watcher stage redesign, separate approver identity or dashboard approval channel.

## Components Affected (from `/sc:analyze`)

Standard static pass across the requested contract, issue-pipeline package and tests. Paths below identify this checkout's source of truth, not generated `.claude/` mirrors.

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:65` — WC-17: hash, worker ask, exact-hash reply check, acknowledgement and refusal. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:306` — the coordinator's **Plan approval** duty: accepted evidence, record creation and instructed/acked transitions. Both must distinguish stage approval from final-hash binding.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:12` — the current "before any further step" line. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:28` — the Plan command stops at workflow, not implement. Keep that separation.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/brief.py:31-46` and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/brief.py:52-80` — fixed-template loading and closed-set brief construction; preserve validation and the absence of issue-text interpolation.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/cli.py:62-94` — `plan-hash` and `check-approval`; `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/cli.py:135-159` — `record-create`; `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/cli.py:180-198` — `record-mark`. Add a **proposed scope-check verb** here; its interface is not implemented today.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/plan_hash.py:39-90` — validates named plan artifacts and hashes their names, lengths and bytes. This artifact list is not itself a list of source files the plan will change; the scope check must distinguish the two.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/approval_line.py:43-62` — recomputes the exact hash and rejects a bare word or wrong issue. It checks the reply text, not the approval store; stage authorization and lineage must not be inferred from this check alone.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/approval_record.py:137-203` — exact-key row validation currently has no lineage fields; `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/approval_record.py:313-371` — locked creation and evidence deduplication; `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/approval_record.py:389-416` — forward state transitions and revocation. Extend these deliberately without losing locking, durable writes, revocation or replay protection.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-workflow-protocol/SKILL.md:81-109` — mechanical gate, advisory review, remediation and final placed-package contract. Review failure or absence can still reach contract writing today, so a workflow success alone is not proof that the proposed implement-boundary checks passed. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:43-57` and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:76-91` — replacement packages, evidence, one-regeneration limit and currently up to two repair cycles. The proposed one-repair approval envelope is stricter, not a description of today's global workflow cap; preserve package evidence and enforce that envelope at admission.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_worker_contract.py:423-451` — static pins for coordinator approval duties and WC-17. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_brief.py:21-29`, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_brief.py:209-225` and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_brief.py:279-288` — exact brief text, no implement/outward command and WC-17 pointer.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_approval_line.py:67-102`, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_plan_hash.py:26-116` and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_approval_record.py:79-145` — exact-hash checking, safe artifact hashing, deduplication, distinct hash rows, transitions and revocation. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_approval_concurrency.py:60-78` and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_approval_crash.py:34-88` — concurrency and interrupted-write regression coverage.
- Boundary dependency to preserve, not automatically edit: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/release.py:38-66` releases a worktree-level session separately; `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/launch-level-guard.sh:445-455` reserves approval-store writes and release for the coordinator while permitting worker hash/reply checks. New lineage writes must retain that ownership.

Codegraph: index_state=fresh, checked_at=2026-11-30T21:05:04Z; degraded: graph:unlisted. Readiness was checked through CLI version 1.6.2; MCP lookup tools and Augment/auggie were unavailable, so discovery, scan and dependency analysis used Glob, Grep and Read. No source was changed and no tests were run during drafting.

## Related Issues/PRs

- [#949](https://github.com/IronbellyOrg/IronClaude/issues/949) — the reported case that exposed repeated plan approval; its title concerns second coordinators on worktree/full claims, not this approval change. The supplied description says its plan stage is running under the directive now.
- [#776](https://github.com/IronbellyOrg/IronClaude/issues/776) — closest neighbour: a skill for the two human approvals, claim and plan, including Research/Spec/Debug behaviour. This issue instead changes the scope of one plan approval and binds the final hash after automated checks; it does not build that broader skill.
- [#775](https://github.com/IronbellyOrg/IronClaude/issues/775) — preserving approval when an issue receives a comment; related approval continuity, not plan-version lineage.
- [#777](https://github.com/IronbellyOrg/IronClaude/issues/777) — mapping manual watcher/coordinator pieces and deciding what to automate.
- [#761](https://github.com/IronbellyOrg/IronClaude/issues/761) — checking potential gaps in watcher/coordinator work.
- [#773](https://github.com/IronbellyOrg/IronClaude/issues/773) — preparing watcher inputs through `/sc:issue` except approval; this retains the initial approval.
- [#722](https://github.com/IronbellyOrg/IronClaude/issues/722) — telling the owner and helpers apart when approving under a shared GitHub login; identity remains separate from hash lineage.
- [#793](https://github.com/IronbellyOrg/IronClaude/issues/793) — coordinator playbook for unsticking workers and answering questions; failed-check escalation is a related case.
- [#733](https://github.com/IronbellyOrg/IronClaude/issues/733) — unattended `/sc:implement`; the final-hash check belongs before that boundary.
- [#789](https://github.com/IronbellyOrg/IronClaude/issues/789) — issue-body hash at handoff and rereads on status passes; a different hash/freshness safeguard.
- [#770](https://github.com/IronbellyOrg/IronClaude/issues/770) — watcher claim handoff and results returning to the coordinator.
- [#772](https://github.com/IronbellyOrg/IronClaude/issues/772) — watcher stage flow, Pipeline Full and a build step; relevant stage boundary context.
- [#788](https://github.com/IronbellyOrg/IronClaude/issues/788) — worker start, Task/Dispatch records, worktree checks and uncertain outcomes; relevant dispatch/record ownership.
- [#716](https://github.com/IronbellyOrg/IronClaude/issues/716) — coordinator next-release umbrella for features not covered by the current plan.

The overlap check (scout searches `plan approval`, `plan hash`, `WC-17`) found no issue that covers approving the plan stage once and binding the final hash at the implement boundary; matches are related, not confirmed duplicates. Each search hit its 10-result limit, so this is not an exhaustive duplicate exclusion.

## Priority

Medium: the Priority rule's planned-feature trigger applies, with degraded behaviour that has a workaround (repeat exact-hash approval); the existing gate enforces its current rule rather than failing without a workaround.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:design` to define the approval envelope and evidence format, `/sc:workflow` at standard depth with no implement handoff to produce a checked plan, `/sc:implement` on that plan only after its required approval and boundary checks, then `/sc:pr-submit --monitor 3` after changed-file scope comparison and the existing outward-action authorization. These are future execution steps, not actions authorized by filing this issue.

Steps, in order:

- Step 1: Define the stage root, parent-hash evidence, final-hash binding, task/file counting, allowed-file-list source and failure/escalation result in the design. Use the existing plan-hash helper and approval-record locking, not an alternative approval store. **Assumption: 25 percent is the starting size-bound proposal, subject to an explicit design decision; rounding and empty-baseline handling must be defined before implementation.**
- Step 2: Update WC-17 and the coordinator Plan approval duty, plus the brief template and builder's tests, to approve once at the first hash and permit the rest of the plan stage without another ask. Keep the initial evidence check, own-ask reply/ack, coordinator-only record writes and the stop before implement.
- Step 3: Extend approval-record validation and the `record-create`/`record-mark` plumbing for lineage and final binding. Keep human approval evidence distinguishable from coordinator-recorded revision/check evidence. Define how existing exact-key rows remain readable or are explicitly migrated; preserve deduplication, revocation, locking and interrupted-write safety.
- Step 4: Add the proposed scope-check operation in the issue-pipeline package and wire its result into the coordinator's implement-admission duty. Read the final package's mechanical-gate, review and remediation evidence; enforce all seven checks and record the approved-to-final diff summary. Recompute the final artifact hash at admission so later edits cannot silently reuse a binding. **Assumption: missing or unparseable scope/check evidence fails closed and asks a person rather than counting as a pass.**
- Step 5: Connect revision/package evidence from workflow's remediation and final contract to the hash chain without editing archived plans. Enforce the issue's one-regeneration/one-repair envelope even though general workflow currently allows two repair cycles. **Assumption: machine-checkable task/file inventories and the design's allowed-file list will be explicit inputs defined by Step 1; their exact format is not established by this draft.**
- Step 6: Add the boundary and regression tests below. After implementation, make the coordinator compare actual changed files with admitted scope before PR submission. Preserve implement's own gates and existing release/launch-guard restrictions; change those dependencies only if the design explicitly requires it.

## Test plan

- Tests to add or change:
  - Update the WC-17/coordinator-duty pins in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_worker_contract.py` and the golden brief and approval-pointer checks in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_brief.py`.
  - Extend `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_approval_record.py` for the approved root, parent/reason/evidence rows, final binding, existing-row handling, revocation and replay. Keep the concurrency and crash suites covering the extended writes.
  - Keep `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_plan_hash.py` and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/test_approval_line.py` proving deterministic named-artifact hashing, traversal/symlink refusal, wrong-issue rejection, bare-word rejection and detection of a byte changed after binding.
  - Add scope-check and coordinator-admission cases under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_pipeline/`: one failed case per automated check (mechanical gate, review, scope, size, forbidden action, caps, lineage), plus a successful unchanged plan and a successful changed-hash plan stage with only the first human approval. Verify final directory/file list/hash/change-list reporting and the diff-summary file.
  - Cover a missing parent, an unauthorized file, a new top-level directory, the design-allowed file case, each prohibited action/protected-code change, both cap overruns, and size-limit boundary cases using the bound/rounding rules chosen in the design. A failed or missing independent review must not pass merely because workflow produced a contract.
  - Verify no implement dispatch on refusal and no PR submission when actual changed files exceed admitted scope. **Assumption: a local fake coordinator/dispatch harness is sufficient for automated boundary tests; supplement it with a controlled manual run if the actual dispatch integration cannot be exercised locally.**
- Regression gate: from the repository root run `uv run pytest tests/skills/test_worker_contract.py tests/issue_pipeline/ -v`, then the full `uv run pytest`, `make lint` and `make verify-sync`. Refresh generated development copies with `make sync-dev` when required for sync validation; never stage those mirrors. These commands are a future test plan, not claimed results.
- How a reviewer verifies: inspect the initial human-evidence row, complete parent-hash chain, gate/review results, final binding and approved-to-final diff summary from a changed-hash fixture. Confirm that review/repair completes without a second human question, that the final hash matches the exact admitted artifacts, and that every failed-check fixture refuses implementation and records the question for a person. Verify the changed-file comparison before the existing PR submission route. The targeted and full regression commands must pass; this drafting pass did not execute them.

<!-- sc:issue:create template=issue-feature-simple -->
