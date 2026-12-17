---
topic: "issue 753 @.dev/issues/753/issue-summary.md"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: design
created: 2026-12-03T09:40:00+00:00
---

# Seed Brief: issue-753-always-accept-maintainers-and-admins

## Problem Statement

The owner's rule: every maintainer and admin of the repository can always approve issues for the issue watcher. Today the approver list is a local file written once by `issue_watch/generate.py` (fixed logins plus `permission=maintain` collaborators, first 100 ids, ids only), the launch account is removed from it, and nothing re-checks an actor's current repository permission. A new maintainer or admin needs a hand edit, and a demoted person keeps approving until someone edits the file. The fix must accept maintain or admin holders with no hand edit, drop demoted people within one watcher cycle, treat a failed or incomplete GitHub read as no approval, keep `approval_excluded_ids` as an overriding denial, and keep three consumers on one membership rule: the watcher approval check, the Implement re-arm mover check, and the plan-approval route in `issue_pipeline`.

## Known Context

- Single-source decision test today: "actor id in a frozenset", in `predicates.approval_of`, `predicates.implement_mover_check` and `issue_pipeline/stage_predicates._is_allowed_actor` (see `enrichment/codebase-context.md`).
- The set is loaded once per watcher process (`cycle.py` `self.approvers`), so even a regenerated file would not be seen within one cycle.
- `issue_pipeline/cli.py` has two readers of the file: one subtracts `approval_excluded_ids` (line 523), the other passes them separately (line 750).
- Warnings `approver_is_launch_account` (cli.py, first_run.py) may change meaning.
- Related: issue 900 (open) moves the list to a protected file; whichever lands first, the other follows the new store. Issue 722, R19/R33 and `docs/designs/issue-watcher-setup.md:772` rule on the shared owner and AI login.
- Effort estimate in the issue summary: 20 hours; accuracy check found the issue text current; nothing built.

## Constraints

- A failed, truncated, rate-limited or malformed GitHub read means no approval (fail closed).
- `approval_excluded_ids` always wins over any role.
- Plan-approval authority in `issue_pipeline` must not widen silently.
- Bounded and paginated reads; no unbounded API cost per cycle.
- Unattended run: outward actions are off; this stage produces requirements and design only, no code.

## Success Criteria

- A person promoted to maintain or admin can approve within one cycle with no file edit; a demoted person cannot after one cycle.
- One membership function is used by all three consumers; tests prove it.
- Fail-closed behavior is tested for read failure, partial page, and unknown role.
- The three open owner decisions are each resolved or carried as a clearly worded decision request.

## Open Questions

1. Launch account: today removed from the list; under "maintainers and admins always approve", is the launch account accepted when it holds maintain or admin, or does the exclusion stay (owner decision)?
2. Order against issue 900: land first and adapt, or follow its new protected store (owner decision).
3. Live read per approval versus a scheduled refresh once per cycle: cost, rate limits, staleness bound, and failure semantics (owner decision).
4. Which GitHub read supplies role evidence (collaborator permission endpoint per actor versus the collaborators list filtered by permission), and how org owners and team-derived access appear.
5. Does the fixed-login list and the file stay as an additional allow-list, or does the role rule replace it?
6. Whether `issue_pipeline` plan approval should accept the same set or keep a narrower one.

## Enrichment Context

Codebase scan (primary tier) is in `enrichment/codebase-context.md`. Research enrichment was not run: deep research is skipped under `--unattended`, and the topic names no external library; GitHub API facts are flagged for verification in the design stage.
