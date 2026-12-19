# Decision record: issue 698, release-worker protection and the approver rule

Issue: https://github.com/IronbellyOrg/IronClaude/issues/698
Owner answer: "Yes to all" in chat on 2026-11-29 to the four decisions below, recorded on the issue at https://github.com/IronbellyOrg/IronClaude/issues/698#issuecomment-7248244633.
Sources: `.dev/brainstorms/20261128-131943-release-approver-protection/merged-requirements.md` (the debate, adversarial status partial) and `.dev/issues/698/design.md`.

## Decision 1: how `release-worker` is protected

The four options:

- (a) Widen the text match in `launch-level-guard.sh`. Not built. The match is on command text, so a command built from strings at run time still passes; widening only moves the line, adds over-matches, and needs two byte-identical hook copies plus an independent review.
- (b) `release()` refuses unless a live approval row exists for the issue and plan hash. Built. It makes the verb match its purpose and stops an early release by a coordinator mistake, a stale runbook, or a text-match miss that on its own writes the release file.
- (c) The launch-level store, the approvals directory and the approvers file are not writable by the worker's OS account. Not built here. It is the only real closure, and it is owner-run work outside this repository: the worker runs as a different OS user, and those paths are owned by the coordinator's user (mode 0700 and 0600), with the coordinator running the release command.
- (d) Record the guard as a seatbelt, not a control. Built, as docs: `docs/designs/issue-pipeline-fu1.md` section 4 and `docs/designs/issue-pipeline-guard-g2.md` say the guard is a seatbelt. `docs/user-guide/cli-groups.md` documents the new command form and its refusal words; it does not mention the seatbelt.

Chosen: (b) plus (d). The change closes the assignee shortcut and makes the command require a live approval row. It does not claim a worker can no longer release itself: a worker running as the same user can still create the `.ok` file or the rows directly. No lock is taken; the approval is sampled when the row is read.

## Decision 2: how approvers are decided

Chosen: the approvers file only. The assignee clause is removed from `_is_allowed_actor`; only a numeric account id in the approvers file approves, on the label channel and the comment channel. Reason: the assignee set was read when the check ran, so an old comment became valid once its author was later assigned.

Not chosen: freezing the assignee set at plan time (needs a schema change), reading the assignment at the time of the comment (needs a wider GitHub events read, and its fallback re-admits the shortcut under one login), and keeping the rule with a note in the docs.

## Decision 2a: excluded ids

The pipeline now subtracts `approval_excluded_ids` from the approvers set (`_load_stage_inputs`), as the watcher does. An id that is in the approvers file and excluded approves on neither channel.

## Decision 2b: a later option, not built

"Assigned at the time of approval": keep assignees working, but accept an assignee only if the assignment event predates the approval. What it would need:

- The events projection `EVENTS_JQ` in `src/superclaude/cli/issue_watch/github.py` (lines 57-60) widened. Today it keeps `id, event, label, actor_id, actor_login, actor_type, created_at` and drops who was assigned.
- A new field in the event parser and its type.
- A check of the GitHub call budget for the extra pages.
- Tests, including a rule for a login with no assignment history (the debate found that falling back to the current assignee re-admits the original shortcut).

No issue is filed for it automatically. Filing one is the owner's choice.

## What was checked and what was not

Checked: the unit tests of the changed modules and the launch-level guard chain test pass; the two new excluded-id tests fail when the subtraction is removed (`.dev/tasks/to-do/TASK-WF-design-20261129-040523/artifacts/t7-mutation.log`).

Not checked: the live host. Whether the owner's numeric account id is in the approvers file and not in `approval_excluded_ids` is unverified until the migration steps in `docs/designs/issue-pipeline-fu1.md` section 4 are run there.
