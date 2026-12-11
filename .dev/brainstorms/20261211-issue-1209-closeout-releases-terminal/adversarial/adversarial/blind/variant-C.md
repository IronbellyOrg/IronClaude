# Spec: closeout releases the finished worker's terminal

## Decisions taken as given (owner decided; do not reopen)

Closeout owns release after a done closeout, not a later coordinator habit. Use only Orca `worker-release`, never `worker-stop`, `worker-abandon`, terminal close, or the unrelated launch-guard operation `release-worker`. Keep the terminal whenever another hand-back may still be sent. Already-gone terminals are safe outcomes. Change O9 and Terminal settlement together. These decisions and REQ-1209001 through REQ-1209005 are binding in /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/issues/1209/issue-summary.md:46-64.

The base already settles two items, ISSUE and TASK. Terminal accounting is not a third item. Existing task completion through an explicit Dispatch remains independent of the issue verdict; terminal release does not inherit that permission. The current task distinction is explicit in /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1183-1194.

Two observations remain implementation acceptance gates, not assumed facts: whether release changes Task state, and whether release removes the session lock. No live release was performed while writing this specification. The binding ordering condition is in /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/seed-brief.md:26-43.

## Functional requirements

**FR-1. Explicit script boundary.** Add `terminal` to the existing main dispatcher, currently at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1256-1265. Its interface shall be:

```text
settle.sh terminal <PR> [--dispatch ID] --issue-result LINE --task-result LINE --audit-result LINE --handback <clear|pending|unknown> [--retain-code CODE] --match M
```

These are new settle-script flags, not Orca flags. LINE is a quoted, single-line script receipt; audit also accepts `not_run`. Reject duplicate flags, missing values, unknown enums and multiline receipts with `SETTLE_FAIL usage`, exit 2, before external calls. Public closeout arguments remain unchanged.

**FR-2. Independent release eligibility.** The script shall validate supplied receipts and keep the terminal unless the issue is `settled how=closed_now`, or `already_final how=already_closed` with a done-note receipt (`note=posted` or `note=already_there`). A bare closed issue is insufficient. An escalated ISSUE or TASK, an invalid receipt, and a flagged or escalated audit prohibit release. A required closing-link audit that did not run prohibits release. TASK `none_found` also prohibits release because its Dispatch identity has not been established. An already failed Task does not prove a successful closeout and prohibits automatic release.

**FR-3. Hand-back evidence.** The caller supplies `--handback clear` only after checking its current run note: no remaining-sent round has an unread result, no HANDBACK STOPPED line awaits the person, no new hand-back is about to be sent, and this closeout has no remaining criteria. Otherwise use `pending`, or `unknown` when the note cannot be checked. The script never equates `issue.handback: none` alone with clearance: that field is also none on unclear outcomes. This distinction follows /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/refs/result.md:42-51. A person's keep instruction or an open terminal ask prohibits release; `--retain-code` conveys the applicable contract code. Missing clearance keeps, never guesses.

**FR-4. Read before Orca.** After argument validation, `--match differs` wins without external calls. Otherwise resolve origin and independently read the PR's `mergedAt` using the existing origin-qualified pattern. Empty means `not_merged`; a failed or malformed read means `pr_lookup_failed`. Neither calls Orca. Done receipts must not bypass this guard. Other negative gates may return before any worker lookup.

**FR-5. Exact identity.** Only the explicit Dispatch from the coordinator's adoption record can identify the release target. No title, issue-number, worktree-name or first-row fallback is permitted. Without it, report not applicable with `no_dispatch`. With it, use the bound Run and `orca orchestration worker-list --json`; consume later pages using `--cursor <page.nextCursor> --json`. Read the complete list before selecting, including rows sharing the handle. Zero matches, duplicate matches, incomplete pagination, wrong Run, shared active/newer handles, missing identity fields and an uncertain identity all keep the terminal. Never bind another Run or use remote observations to mutate a local terminal.

The current task lookup selects the first matching object in /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1204-1212; that shortcut must not authorize release. Require a settled Dispatch, `terminalState=reclaimable`, and `projection.nextAction.kind=release`. A released row is already gone; a retained row is kept.

**FR-6. Release and verify.** For one eligible identity, reread the worker list immediately before the mutation, then call exactly `orca orchestration worker-release --dispatch <ID> --json` once, then reread the worker list. Only a released readback reports released. An `already_released` receipt with released readback reports already gone. An absent row alone does not prove already gone. `retained`, `release_pending`, `release_unknown`, malformed JSON, transport failure and contradictory readback never report released. There is no retry loop and no `--retry-request` use in automatic closeout.

The installed release help permits the stated Dispatch and JSON flags and documents retained, pending, unknown and idempotent outcomes. Exit zero alone is not success. Capture real JSON during the acceptance probe before writing the parser; help does not establish response field names.

**FR-7. Order and Task integrity.** Run the issue and required audit before release eligibility is decided. Validate the two item receipts before release. Default order is issue, audit, task, terminal, check, result. Before implementation is accepted, perform one throwaway settled-worker release and record Task and Dispatch state before and after. If it changes Task state, the required production order is issue, audit, task preflight reads, terminal, final task settlement/readback, check, result; reuse the task lookup and validation before release but defer its completion write until afterwards. A failed preflight keeps the terminal. The resulting Task must remain completed. Pin the observed ordering in a regression test; do not ship an unverified default. Release and Task writes are not atomic: a failure after release must be reported accurately, not rewritten as a kept terminal.

**FR-8. Closed terminal receipt.** Every reached terminal step prints exactly one line, with fields in this order:

```text
TERMINAL <released|already_gone|kept|not_applicable> dispatch=<ID|none> terminal=<HANDLE|none> detail=<TOKEN> code=<CODE|none>
```

Values contain no whitespace; unsafe or unrepresentable identities are refused, not silently changed. Success details are `released`, `already_released`; not-applicable detail is `no_dispatch`. Kept details are exactly `not_done`, `unclear`, `item_escalated`, `handback_pending`, `handback_unknown`, `audit_pending`, `person_kept`, `person_declined`, `terminal_ask_open`, `merge_differs`, `not_merged`, `pr_lookup_failed`, `no_orca`, `no_orca_run`, `identity_uncertain`, `other_run`, `shared_handle`, `not_releasable`, `retained`, `release_pending`, `release_unknown`, `release_failed`, `readback_failed`. Put this table in the settle reference, separately from item escalation tokens. Exit 0 for known kept or not-applicable outcomes and confirmed releases; exit 1 for unknown/failed release or failed readback; exit 2 only for usage. A failed release never aborts result production.

Codes preserve the existing six-code vocabulary: `person-declined`, `person-kept`, `handback-open`, `not-releasable`, `release-failed`, `identity-uncertain`. Map pending/unknown hand-back and not-done to `handback-open`; identity failures to `identity-uncertain`; operation uncertainty/failure to `release-failed`; other keep gates to `not-releasable`. An exit-zero pending release is still locally kept, not Orca-confirmed retained.

## Answers to the seed brief's open questions

1. **Identity:** explicit Dispatch, followed by complete worker-list lookup; duplicate matches keep because terminal destruction must never depend on row order.
2. **Evidence and counting:** independently reread mergedAt, validate issue/audit receipts and require explicit run-note clearance; terminal is not an item because hand-back state cannot be inferred from issue closure alone.
3. **Task reset:** make the throwaway state comparison a mandatory ordering gate and move release before final Task settling if it flips state; this answers the unknown through observation rather than inventing Orca behavior.
4. **Placement:** a new `settle.sh terminal` subcommand; separating terminal policy prevents an explicit Dispatch's unconditional task completion from accidentally authorizing release.
5. **Reporting:** the four receipt outcomes and closed detail/code sets above; pending or unknown process state must not look like a closed terminal.
6. **Caller session:** coordinator/person session only, never the target worker; preserve the existing never-as-worker boundary so closing the terminal cannot interrupt its own result printing.

## Result block and check contract

Add `closeout.terminal` with five keys: `dispatch`, `handle`, `status`, `detail`, `code`. Copy the corresponding receipt fields; map `none` identities/codes to YAML null. Status is the four-value terminal enum. On a skill STOP, use status `kept`, detail `stopped`, the known Dispatch or null, null handle and `not-releasable`; `stopped` is a result-only detail because no terminal step ran. A usage stop still prints no block.

Add these keys to both the field reference and template, whose current task-to-escalations boundary is /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/templates/result.md:22-28. Keep one YAML block and no second summary.

`check` continues to receive exactly ISSUE and TASK. No TERMINAL line is required, counted, substituted or added to its escalation table. The existing loop is /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:131-160. Terminal status never changes `closeout.status` and adds no item escalation. Thus complete means both items settled, not that cleanup is safe; a complete block can visibly carry `release_unknown`. Document this explicitly alongside the existing item-only status rules in /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/refs/result.md:30-38.

## Contract and rule wording

Use this exact narrowed boundary in the skill, command and contract:

> Never stop, abandon or message a worker or its Dispatch. Release only the identified finished worker's terminal through `settle.sh terminal`, using Orca `worker-release`, after a done issue closeout, a merged pull request and confirmed absence of pending hand-back, under the owner's standing order of 2026-12-04. Every other closeout outcome keeps the terminal and reports why. Never use terminal close.

Change the Orca-location rule to: “Pass no Orca link flag; call Orca only inside `settle.sh task` or `settle.sh terminal`.” The old blanket rules are at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/commands/closeout.md:75-81.

Replace O9 with:

> 2026-12-04 (O9): closeout itself releases the identified finished worker's terminal on done with a merged pull request and no hand-back pending, without a separate terminal confirmation, and reports the identity and outcome. The coordinator records that result and does not release it again. The coordinator releases only a kept terminal before a hand-back round, after the old worker is final and only under the Terminal settlement safeguards. Neither path uses stop, abandon or terminal close.

In Terminal settlement, replace coordinator-owned done-path execution with consumption of closeout's terminal receipt. Keep its six codes, identity guards, person's latest keep order, S14 protection, complete-list requirement and readback requirement. Preserve exactly the definition of no pending hand-back: no remaining-sent round has an unread result and no HANDBACK STOPPED line awaits the person. For a kept terminal before a hand-back, release only after the old worker is final and before the new round starts. Align Not-done result so it never sends into the released old terminal. Remove automatic done-path coordinator retries; retained outcomes are reported, not silently retried. Reconcile Post-merge finish and Never wording with this ownership change, without loosening closeout/cleanup consent. Existing affected clauses are /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:456-463.

## Test plan

In /home/coder/workspaces/worktrees/IronClaude/issue-1209/tests/skills/test_closeout_protocol.py, extend the fake Orca with paginated accounting, release responses and state changes. Add:

- `test_terminal_releases_done_dispatch_and_reports_handle`: assert exact read/release/read order, one release, completed Task and exact receipt.
- `test_terminal_keeps_not_done`, `test_terminal_keeps_unclear_or_escalated_item`: assert zero release calls even when explicit Dispatch task completion succeeds.
- `test_terminal_keeps_pending_handback`: cover flagged audit, unread round, stopped hand-back, unknown clearance and closing-link audit not run.
- `test_terminal_keeps_unmerged_pr`: test OPEN and closed-without-merge; assert no Orca calls.
- `test_terminal_already_gone_is_idempotent`: released row and repeat receipt succeed without a second mutation; missing row alone does not.
- `test_terminal_without_orca_is_kept`, `test_terminal_release_unknown_is_reported`: distinguish unavailable surface from known absence; preserve item results and print the final block.
- `test_terminal_requires_unique_complete_identity`: target on later page, duplicate rows, failed next page, shared handle, other Run, active worker, retained and unsupervised Dispatch.
- `test_terminal_release_pending_is_not_released`, `test_terminal_readback_failure_never_claims_success`.
- `test_terminal_order_preserves_completed_task`: simulate the observed throwaway behavior and pin production order.
- `test_check_still_requires_only_two_items`, `test_terminal_result_does_not_change_item_status`.

Narrow both the static forbidden-command set and full-run write assertions; do not remove worker-stop, worker-abandon, send, worker-start or terminal-close bans. The current full-run prohibition is /home/coder/workspaces/worktrees/IronClaude/issue-1209/tests/skills/test_closeout_protocol.py:4192-4198.

In /home/coder/workspaces/worktrees/IronClaude/issue-1209/tests/commands/test_closeout_command.py, add `test_terminal_exception_matches_skill_and_keeps_worker_boundary`; retain exact public arguments, identical boundary bullets and plugin byte-copy tests. In /home/coder/workspaces/worktrees/IronClaude/issue-1209/tests/skills/test_worker_contract.py, add `test_o9_assigns_done_release_to_closeout` and `test_handback_releases_only_kept_final_worker`; revise wording pins without weakening closed-code or unrelated closure-clause tests.

Live acceptance must show a finished test worker's lock refusal before release and successful archive/retire checks afterwards, with their normal authorization. Preserve output and before/after Task/Dispatch evidence. Do not fake acceptance by deleting the lock.

## Risks and edge cases

Release is irreversible; stale receipts, wrong identity and hand-back races are primary safety risks. Recheck clearance immediately before invocation; unavailable evidence means kept. A release may finish after a pending response, so reruns read first. The output archive must remain readable. Multiple recorded Dispatches are processed individually by explicit ID, never by sweeping an issue title. External writes cannot provide an atomic guarantee against later Task failure; report actual terminal and Task states separately.

Archive rule 5 refuses unknown ignored paths in /home/coder/workspaces/worktrees/IronClaude/issue-1209/scripts/worktree_cleanup.py:2137-2158. A surviving lock is an acceptance failure, not permission to whitelist it. Other archive/retire guards may still refuse for unrelated reasons; isolate those from the lock criterion.

## Out of scope

No source edits during specification work. No new public closeout flags, worker launches, terminal-close fallback, automatic archive/delete, lock removal, ignored-state whitelist, new approval system, launch-guard release, or changes to unrelated worker duties. Implementation must update distributable source and plugin copies, synchronize development mirrors, and never stage generated hidden-directory primitives.
