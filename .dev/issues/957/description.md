# Description given to /sc:issue --create

# Plan approval by exception: approve the whole plan stage once and bind the final plan hash at the implement boundary, with automated scope checks

Owner directive of 2026-11-30 (issue 949 case): "We cannot stop and ask for approval at this step ... determine other automated ways of mitigating that risk without requiring a human to approve and therefore stopping the entire process."

## Problem

Rule WC-17 of the worker contract (`/home/coder/.claude/WORKER-CONTRACT.md`, repo copy `src/superclaude/core/WORKER-CONTRACT.md`) says that after a worker writes a plan it asks the coordinator once with the plan path, file list and plan hash, and continues only on an approval line that matches that exact hash. The brief's line says "follow rule WC-17 before any further step". So the worker also stops before its advisory review and its repair.

Seen on 2026-11-30 on issue 949: the first plan (hash 6af0d76a...) was approved. The independent review then failed it with 7 Blocking findings, the workflow rule regenerated it once, and the new plan has a different hash (bb1cc206...). The worker stopped and asked for a second approval before it would run the review of the new plan. The owner answered the same question twice for what is one plan stage. The stop costs a wake, a human decision and idle time, and a human gate in the middle of the plan stage cannot be skipped by an unattended pipeline.

## What the rule protects

A person approves exactly the plan that will be implemented, so a change after approval cannot add scope. That risk is real, but a human stop in the middle of the plan stage is not the only way to cover it, and the coordinator can check it automatically at the point where it matters: the start of `/sc:implement`.

## Proposed change

1. **One approval covers the plan stage as a whole** (write, advisory review, repair, contracts). It is recorded once, at the plan's first hash. The worker does not ask again when the review or repair changes the hash.
2. **Hash lineage is recorded, not asked about.** Each regenerated or repaired plan gets a record row that names its parent hash, the reason (review failure, repair) and the evidence. The chain from the approved hash to the final hash must be unbroken.
3. **The final hash is bound at the implement boundary by the coordinator**, with the automated checks below. A human is asked only when one of them fails (approval by exception).
4. **Automated checks, all must pass before `/sc:implement` starts:**
   - the final plan passed the mechanical gate;
   - the independent review (`/sc:reflect` Tier 2) shows zero Blocking findings after at most one repair pass;
   - scope: the files the final plan names are a subset of the approved plan's file set plus the design's allowed file list, with no new top-level directory;
   - size: the task count and total file count stay within a set bound of the approved plan (the bound is a design decision; assumption 25 percent);
   - forbidden actions: the plan schedules no push, merge, commit, outward action, `.claude/` staging or secret handling, and does not change the launch guard or the approval code unless the design names them;
   - caps: at most one regeneration and one repair pass;
   - lineage intact: every hash from the approved one to the final one has a record row with its parent.
5. **After-the-fact visibility, not a stop:** the coordinator writes a plan-diff summary (approved plan against final plan) to a file and mentions it in its next report to the owner.
6. **After implement:** the coordinator compares the changed files to the approved scope before opening a pull request through `/sc:pr-submit --monitor 3`.
7. **What still needs a person:** the first plan approval at the start of the plan stage, and any failed check above.

## Components affected (to be confirmed by the analysis pass)

- `src/superclaude/core/WORKER-CONTRACT.md`: WC-17 text and the coordinator's "Plan approval" duty.
- The worker brief template and builder: the `Plan approval:` line in `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `src/superclaude/cli/issue_pipeline/brief.py`.
- `src/superclaude/cli/issue_pipeline/` verbs `plan-hash`, `check-approval`, `record-create`, `record-mark`: a lineage field (parent hash, reason) and a scope-check verb.
- Tests: `tests/skills/test_worker_contract.py`, `tests/issue_pipeline/`.

## Acceptance criteria

- A plan stage whose review or repair changes the hash finishes without a second human approval, and the worker's `worker_done` reports the final directory, file list, hash and the list of changes.
- The coordinator refuses to start `/sc:implement` and asks a person when any automated check fails; a test per check.
- A broken lineage (a hash with no parent row) is refused.
- A repair that adds a file outside the approved set or the design's list is refused.
- The plan-diff summary exists for every plan whose hash changed.
- The first plan approval is still required.

## Risks

- It weakens the guarantee that a person approved the exact plan that is implemented. The automated checks replace that for changes inside the plan stage; a check with a hole lets scope through.
- The size bound and the "design's allowed file list" source need a precise definition.
- Lineage rows could be forged by whoever can write the approval store; the store already has this trust level.
- A false pass of the independent review lets a bad plan through; the implement step keeps its own gates (spec check per task, ledger, stop list).

## Related issues

- 949 (the case that exposed it; its plan stage is running under this directive now).
- 776 (a skill for the two human approvals, claim and plan).
- 772 (stage flow through the watcher), 770 (the watcher hands claims to the coordinator), 788 (worker start and records), 716 (coordinator umbrella).
