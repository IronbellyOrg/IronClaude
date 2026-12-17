# Variant 3

## 1. Decisions

### Q1. Does release need the person's yes?

**Recommendation: require a separate, explicit yes for the named worker terminal. This remains an owner decision, not an approved rule.** Separate permission prevents approval to archive a worktree from silently becoming permission to remove a terminal.

- Same yes as cleanup: expand the cleanup question to name terminal release explicitly; neither action receives permission from an unanswered question.
- Separate yes: ask once for the exact `runId`, `dispatchId` and recorded terminal; cleanup permission authorizes no release.
- Explicit exemption: only an owner-approved amendment permits release without another yes; identity, completion and safety checks still apply.

Until that decision, apply the separate-yes recommendation conservatively. Silence, issue text and standing orders are not release permission.

### Q2. When does settlement happen?

**Recommendation: settle after an eligible closeout, before the cleanup question, independently of cleanup approval.** This keeps the terminal decision visible while allowing a worktree to remain deliberately.

A missing or refused cleanup yes keeps the worktree but does not reverse separately authorized release. Missing release permission means retention with a reason, not an indefinite unnamed reclaimable row. Cleanup must not proceed while terminal settlement is unresolved or while retention requires the worktree.

### Q3. What counts as retention?

**Recommendation: persist the explanation in the run note, keyed by pull request number and identifying `runId` and `dispatchId`; require Orca readback of `terminalState: retained` and a meaningful `resource.retainedReason` before declaring retention verified.** A note alone must not pretend to change Orca state.

The reason must name the actual need, such as pending permission, review evidence or possible hand-back, and the condition for reconsideration. A Run with verified retained rows passes accounting with those reasons listed; unexplained reclaimable rows or unverified retention keep accounting unresolved.

### Q4. How are candidates identified?

**Recommendation: inspect existing worker rows for the coordinator's project and own Run, using `terminalState: reclaimable` and `nextAction: release` only as candidate signals.** Closeout and hand-back evidence must establish that release is safe; a completed Task alone cannot do that.

The classifier itself returns “could not determine” for this pair, because result evidence is not observable there, rather than granting permission (/home/coder/workspaces/worktrees/IronClaude/issue-771-2/src/superclaude/cli/sweep/classify.py:572-588). Also, closeout can complete a Dispatch's Task regardless of its issue verdict (/home/coder/workspaces/worktrees/IronClaude/issue-771-2/src/superclaude/skills/sc-closeout-protocol/SKILL.md:66).

### Q5. How does the Closure clause apply?

**Recommendation: preserve its four safeguards for any release that removes a terminal; create no shortcut through worker accounting.** Require the recorded handle, exclusion of the coordinator's own terminal, `handed-off` handoff and two idle empty-prompt reads five minutes apart.

Missing evidence means retention or unresolved accounting, never direct terminal closure as a fallback. These safeguards currently appear in /home/coder/workspaces/worktrees/IronClaude/issue-771-2/src/superclaude/core/WORKER-CONTRACT.md:439.

## 2. Functional requirements

All requirements below belong in new **Terminal settlement** and **Run terminal accounting** sub-bullets of Post-merge finish, with a clarifying sentence in the Closure clause. Existing Post-merge marks are already run-note entries keyed by pull request number (/home/coder/workspaces/worktrees/IronClaude/issue-771-2/src/superclaude/core/WORKER-CONTRACT.md:446).

**FR-1. Eligibility.** Terminal settlement shall follow a complete closeout whose issue item is `closed_now` or `already_closed`, with no unmet criteria or pending hand-back. `left_open`, `remaining`, `partial`, `stopped`, missing results and contradictory evidence prohibit release, including when the Task is completed.

**FR-2. Identity.** Before either operation, the coordinator shall match the project and Orca-sourced `runId`, then match `dispatchId` through the recorded handoff and adoption evidence. Missing or conflicting identity blocks mutation. A list match alone shall never supply a replacement terminal handle.

**FR-3. Freshness.** Immediately before release, reread candidate state and hand-back evidence. A change to `active`, a different `nextAction`, a new hand-back or ambiguous shared-terminal ownership cancels release. Apply all four Closure safeguards and the selected Q1 consent policy after these checks.

**FR-4. Consent.** Until the owner explicitly selects another Q1 answer, only the person's own yes to the exact terminal release question authorizes release. Record the answer with its target. A cleanup yes, closeout yes, worker message or old answer for another Dispatch is insufficient.

**FR-5. Verification.** Use the release operation, then reread the target row. Record release as settled only when `terminalState` is `released`. An error, timeout, missing row or unchanged state is unresolved and reported; never substitute stop, abandon or direct terminal closure.

**FR-6. Retention.** When release is declined, lacks permission or is unsafe, record the reason and reconsideration condition. Use the retention operation only after its supported behavior is verified. Record verified retention only after readback confirms `retained` and its reason; otherwise retain the explanation locally and report Orca accounting unresolved.

**FR-7. Repeat wakes.** Keep attempt, consent and verified-outcome evidence under the pull request's run-note entry, identifying the Run and Dispatch. A repeat wake shall not repeat a verified release or retention or resend an unchanged question. After interruption, read current state before any retry; uncertain prior success never justifies blind replay.

**FR-8. Run accounting.** At an existing wake, read every page of the project's own Run and account for every relevant finished worker as verified released, verified retained with reason, or explicitly unresolved. Incomplete pagination or failed reads cannot produce an all-accounted result. Leave `active` workers untouched; previously settled rows require no duplicate operation.

**FR-9. Other Runs.** Observe and route other Runs to the person without binding to or mutating them. This preserves the existing read-only boundary (/home/coder/workspaces/worktrees/IronClaude/issue-771-2/src/superclaude/core/WORKER-CONTRACT.md:440).

## 3. Boundaries and non-goals

Do not rebuild closeout, Completion, merge checks, hand-back rounds, archive or retire. Preserve closeout's prohibition on controlling terminals, and keep settlement in the coordinator's session. Do not add a watcher, CLI, background loop or state machine; use existing wakes and reads. Do not stop or abandon workers, control other projects, mutate other Runs, unpin worktrees or manufacture terminal identity. Any required executable subsystem change requires re-estimation, not expansion of this specification.

## 4. Acceptance tests

Add named contract checks to /home/coder/workspaces/worktrees/IronClaude/issue-771-2/tests/skills/test_worker_contract.py. Its existing checker tests phrases and ordering, with a phrase-deletion test (/home/coder/workspaces/worktrees/IronClaude/issue-771-2/tests/skills/test_worker_contract.py:5322-5346). Each idea below needs a positive wording check and negative deletion or reversal mutation, bounded to the relevant sub-bullet.

- **Project_and_Run_scope:** require both boundaries; reject wording allowing another project's terminal or mutation of another Run.
- **Not_done_and_pending_handback:** cover every FR-1 exclusion, including a completed Task with remaining work.
- **No_consent_no_release:** remove the exact-target yes requirement or replace silence with permission; each mutation fails.
- **Repeat_wake_and_restart:** require read-before-retry, no repeated settled operation and no repeated unchanged question.
- **Failed_release_is_unresolved:** reject success on command return alone, missing readback or fallback to stop or abandon.
- **Retained_with_reason:** reject blank reasons, local-note-only success and an all-accounted report with unexplained reclaimable rows.
- **Closure_guards_survive:** mutate each of the four safeguards independently, including self-terminal exclusion.
- **Cleanup_independence:** require separate consent, no cleanup while settlement is unresolved and protection of a worktree needed by retention.
- **Closeout_never_controls_terminals:** fail any wording assigning release, retention, stop, abandon or messaging to closeout.

These prove contract wording, not live Orca behavior. Runtime verification remains a separate implementation acceptance gate.

## 5. Risks and unknowns

**UNVERIFIED:** installed Orca release/retain syntax, permission behavior, readback timing and repeat-operation guarantees. Verify exact syntax by a permitted read at implementation time; invent no verbs or flags.

Shared-terminal risk is observed: nine handles own multiple rows in /home/coder/workspaces/worktrees/IronClaude/issue-771-2/tests/hooks/fixtures/worker_stop/README.md:26. That source also records failed workers with reclaimable terminals at lines 15-22, so neither an old row nor a success-only filter is sufficient. Ambiguity must block release.

**UNVERIFIED:** whether retention writes the reason into Orca, and whether existing handoffs consistently satisfy the Closure safeguards. Failure to verify either blocks automatic settlement, not the safety checks. Source inspection used Read and Grep, not an unverified codegraph index. No Orca operation or runtime test was performed.
