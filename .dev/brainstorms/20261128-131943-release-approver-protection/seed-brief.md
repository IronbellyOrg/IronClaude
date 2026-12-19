---
topic: "on the open choices (how release-worker is protected, and how approvers are decided) @.dev/issues/698/issue-summary.md"
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-11-28T13:20:00Z
---

# Seed Brief: release-worker protection and approver rule (issue 698)

## Problem Statement

The plan-approval package lets the coordinator hold a worker at plan-only level until a person approves. Two checks behind that rest on weak ground. (1) A worker is stopped from running `release-worker` only because the hook sees those words in the command text; a call built another way (split strings, getattr, importlib) writes the release file anyway, and `release-worker` itself never checks that an approval exists. (2) The approver rule accepts anyone who is an assignee when the check runs, so an old comment becomes a valid approval once its author is later assigned. The owner must pick how release is protected and how approvers are decided, and a test must pin each choice.

## Known Context

- Both defects confirmed still present on master e20e8cce6 (see `enrichment/codebase-context.md`; issue accuracy check in `.dev/issues/698/accuracy-check.md`).
- Four release options: (a) widen the text match, (b) `release-worker` refuses without an approval row, (c) the store is not writable by the worker account, (d) record the guard as a seatbelt only and say so in the docs.
- `complete.py` (result comment and Status move) is now guarded by the same text match, so a guard decision also covers `complete`.
- One GitHub login and one OS user run both coordinator and worker on this host (fu1 section 4, accepted limit); (b) and (c) cannot fully close the hole under one login unless the store is made unwritable for the worker account or approval comes from another account.
- Approver evidence already checked: author type User, comment after plan reply, never edited, plan hash and record id on the long form.

## Constraints

- Guard change needs both hook copies identical (`src/superclaude/hooks/scripts/` and `plugins/superclaude/hooks/scripts/`) and an independent review.
- Installed primitives never hardcode `src/superclaude/` paths; edits go in `src/superclaude/` then `make sync-dev`.
- No schema change that breaks existing approval rows or `approvers` file format without a migration note.
- A test must pin each chosen behavior; docs (`issue-pipeline-fu1.md`) must state the approver result.
- Scope: this issue only; no new coordination features.

## Success Criteria

- Release: the chosen option is recorded, implemented, and a test fails if the behavior is removed.
- Approvers: a comment by someone who is assigned only after commenting is not accepted (or the owner explicitly accepts and records the current rule), and a test pins it.
- Docs state what each guard and rule does and does not stop, including the same-login limit.

## Open Questions

- Which release option (a, b, c, d, or a combination such as b plus d) gives the best protection per unit of effort given the one-login limit?
- Approver rule: freeze the assignee set at plan time, require the approvers file only, require assignee at comment time (from timeline events), or keep the rule and document it?
- Does option (c) need OS-level work outside the repo (separate account, directory permissions), and who owns that?
- Should `release-worker` take the issue number and plan hash so it can check the approval row itself?
- What is the minimum test that pins each choice without needing a live GitHub?
