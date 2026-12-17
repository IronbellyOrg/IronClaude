# Owner decisions for issue 753

- Date: 2026-12-03
- Channel: chat, the owner's own message in this conversation (a person's confirmation, as the worker contract defines it). Recorded by the agent in that session; the owner wrote no file.
- Exact words: "1. No  2. Yes  3. Yes  4. Yes - file followup issue for stricter rule and config schema changes  5. No  6. Yes"
- Questions are those of `.dev/issues/753/worker-spec/merged-requirements.md` section 10, worded as yes or no in the chat reply that preceded this answer.

| # | Question (yes or no form) | Answer | Effect on the build |
|---|---|---|---|
| 1 (Q1) | Should the launch account approve through its admin role? | No | Default as designed: verdict row 4 denies it by role. The two opt-in forms stay (hand-list in the approvers file; optional key `approval_launch_account_allowed`, default false). |
| 2 (Q2) | Land issue 753 before issue 900? | Yes | 753 first. Issue 900 later changes only where the static ids are loaded from (`cycle.approver_policy`). |
| 3 (Q3) | Read roles once per cycle (and once per verb run)? | Yes | One snapshot per cycle, memory only, 2 calls normally (at most 10). |
| 4 (Q5) | Keep the approvers file as an extra allow-list beside the role rule? | Yes | Union plus the `check-config` report of ids without a role. The stricter rule and its config schema change are filed as issue 1138: https://github.com/IronbellyOrg/IronClaude/issues/1138 |
| 5 (D-1) | Re-check stored plan approvals when a worker is released? | **No** (the recommendation was yes) | Declined. Drop FR-021, the `actor_check` keyword of `release.release`, the `--config` and `--repo` options of `release-worker`, the reason `approval-actor-not-allowed`, test T-REL, and the release part of delivery phase 5. `release.py` is not touched. |
| 6 (D-2) | Allow an approvers file with no ids when `approver_roles` is `on`? | Yes | FR-022 as designed: `validate_approvers(allow_empty=...)`, generator may write a comment-only file, `check-config` warns when nobody can approve. |

## Accepted risk from answer 5

Finding INV-002 stays open. A plan approval row stored on disk by a person who is later demoted still releases the worker, because nothing re-checks the approver at release. The goal "demoted people lose approval within one cycle" therefore holds for the watcher approval check, the Implement re-arm check and the `stage-status` and `claim-status` verbs, but not for the release of a worker from a stored plan row.

## What was not edited

`merged-requirements.md` and `design-report.md` were not edited. They still describe FR-021 and D-1 as proposals. The build agent treats every FR-021 and D-1 item as declined, as this file says. Section 11 of the design already says what changes for D-1 "decline".

## Second answers, 2026-12-03 (via the coordinator, in chat)

Owner words, as relayed by the coordinator: "1) No follow-up issue for the answer-5 gap; it stays recorded in owner-decisions.md only. 2) Yes, run the read-only check now that the deployed watcher token can list collaborators, record the result in owner-decisions.md, and carry it into the plan."

- The answer-5 gap (finding INV-002: a stored plan approval row still releases a worker after its approver is demoted) is NOT filed as an issue. It stays recorded in this file only.
- The read-only collaborator-listing check was run once on 2026-12-03 and its result is below. The plan carries it (see the plan's Constraints). The source snapshot of the plan, `source.md`, is a byte-exact copy of the earlier joined file and still says "do not run the check"; this section supersedes that sentence.

## Collaborator-listing check, result (rollout gates U-1, U-2, U-3, U-4, U-7)

How it was run: two read-only GET calls of the list endpoint on `IronbellyOrg/IronClaude` (`permission=maintain`, then `permission=admin`, `affiliation=all`, `per_page=100`, page 1) plus one read of the rate-limit endpoint, with the `gh` credential of this host (token scopes `gist`, `project`, `read:org`, `repo`, `workflow`). Only counts and field names were printed; no login or id is recorded here. Nothing was written to GitHub.

Caveat on "the deployed watcher token": the check used this host's own `gh` credential. It is the credential the watcher uses on this host only if the watcher runs here under the same login; a watcher on another host or under another token is not covered. Not independently verified.

| Gate | Result on 2026-12-03 |
|---|---|
| U-3 token can list | Confirmed for this credential: both list reads succeeded (exit 0, no stderr). The authenticated account itself appears in both reads with `role_name` `admin`. |
| U-2 row keys | Confirmed on this repository: each row has `id`, `type`, `role_name`, `login` and other profile fields, and a `permissions` hash with the keys `admin`, `maintain`, `pull`, `push`, `triage`. `permissions.maintain` was present on every row, so the "optional key absent" case was not observed (the plan keeps handling it). `type` was `User` on all rows. |
| U-1 filter meaning | Observed "maintain and above" on this repository: the `permission=maintain` read returned 3 rows (1 `admin`, 2 `maintain`), and the admin read's single row was already in it. One sample only. The plan keeps both reads; dropping the admin read is a one-line later change if more evidence agrees. |
| U-4 personal repository | Not checked: `IronbellyOrg/IronClaude` is organization-owned (owner type `Organization`). Still UNVERIFIED. |
| U-7 rate limit | Core limit 5000 per hour, 4782 remaining at the time. At a one-minute cron the role read adds about 120 calls an hour, about 2.4 percent of the limit. |
| U-8, U-9 | Not applicable here: 3 holders, one page. Still UNVERIFIED for large rosters. |
| U-5, U-6 | Not checked (per-user endpoint not called; propagation delay not timed). |
