# Summary: #775 [FEATURE] A comment on an approved issue should not silently cancel the approval

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/775
- Type: feature
- Complexity: complex
- Effort estimate: 6.74 hours
- spec-route: brainstorm — Complex, and how the approver is told is still undecided (design: Simple or Medium with a stated acceptance criterion; brainstorm: anything else, and always for Complex, which then hands off to `/sc:design`)

## In plain words

Background: when someone comments on an issue after it was approved, the issue watcher (the scheduled job that starts work on approved issues) no longer accepts the approval and tells nobody. Clay ruled on 2 December that this must not be silent.
What each answer does:
- Where the notice goes: a comment on the issue needs the owner's yes, because the watcher does not write to GitHub today; a message through the coordinator (the standing agent session that manages the workers) keeps the watcher read-only but only works while that session runs; a status line or local log alone was already ruled not enough.
- One-step re-approval: doing it now adds a command or skill that keeps the approver check; doing it later leaves the current clear-and-set-again steps.
- Comments from the watcher's own account: keeping them exempt lets the coordinator comment without cancelling approvals; removing the exemption would make its comments cancel them too.
- Only approvers' comments cancel: this waits for issue #722 (owner and AI helpers share one GitHub login).
Risks: a notice posted under the approver's own account may not notify them; the notice could repeat on every watcher run unless it is sent once per cancelled approval; naming the commenter would break the watcher's rule that text from GitHub never reaches its output; a new GitHub write weakens the watcher's read-only guarantee.

<!-- estimate:begin -->
## Effort breakdown (worker estimate, not measured)

- p1 | design | 1.5 hours |  | Settle the notice destination, recipient, write permission, repeat-notice limits and recovery wording; assume an issue comment rather than a local log or status-only notice
- p2 | code | 1.5 hours | src/superclaude/cli/issue_watch/github.py | Add the agreed cancellation-notice write with failure handling; assume narrowly permitted issue comments are approved
- p3 | code | 3 hours | src/superclaude/cli/issue_watch/cycle.py, src/superclaude/cli/issue_watch/audit.py, src/superclaude/cli/issue_watch/record.py | Connect cancelled approvals to the agreed notice, retain enough context to explain recovery and avoid repeated notices, and preserve dry-run behavior without changing approval eligibility
- p4 | tests | 3 hours | tests/issue_watch/test_github.py, tests/issue_watch/test_cycle.py, tests/issue_watch/test_audit.py, tests/issue_watch/test_record.py, tests/issue_watch/test_security_invariants.py | Check person-visible recovery wording, repeat cycles, fresh approvals, dry runs, failed writes and limits on the newly permitted write using fake responses
- p5 | docs | 1 hours | .github/ISSUE_TEMPLATE/feature_request.yml, .github/ISSUE_TEMPLATE/other.yml, docs/designs/issue-watcher-setup.md | Explain cancellation triggers, the own-login exception, the notice and manual re-approval; assume these two templates are the agreed template scope
- p6 | verification | 1 hours |  | Run the focused watcher and pipeline checks, full regression checks, lint and sync verification; verify the notice with fake responses rather than live GitHub writes
- Total: 11 hours

- Estimate basis: reference class Feature, complex (n=3, p50 6.74, range 4.05-6.74 h, snapshot 2026-11-30 bc5a7a4); allowance total_share 0; agent copy: project, identical to a vetted copy
- Estimate check: Total 11 hours is outside the class range 4.05-6.74 h (p25 to p75 of active hours at 900 s)
<!-- estimate:end -->

## What the issue asks for

Make it visible to the approver when a later comment cancels an approval, and say how to continue. Possibly make approving again a single step, and possibly let only approvers' comments cancel. The rule that a comment after approval cancels it stays. The runbook already explains the rule; the issue templates do not, and no notice or one-step re-approval exists yet.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_watch/predicates.py:426-448` | `unchanged_since`, the rule that cancels an approval |
| `src/superclaude/cli/issue_watch/cycle.py:1726-1752` | where the watcher skips the issue; also `:1914-1924` for retries |
| `src/superclaude/cli/issue_watch/audit.py:74` | the skip reason, exit code 0 |
| `src/superclaude/cli/issue_watch/cycle.py:2598` and `cli.py` | `status` output: counts skips by reason only |
| `src/superclaude/cli/issue_pipeline/claim_status.py:173` | second caller of the rule; reports whether the issue changed since approval |
| `docs/designs/issue-watcher-setup.md:360,575,894,1006` | runbook wording of the rule, the reason and the recovery steps |
| `.github/ISSUE_TEMPLATE/` | no approval wording today (option a) |
| `tests/issue_watch/test_security_invariants.py:1179-1198`, `test_no_text.py` | keep the watcher read-only and free of GitHub text |
| `tests/issue_watch/test_predicates.py`, `test_cycle.py`, `test_cli.py`, `test_audit.py` | tests to extend |
| Issues #722, #776, #928, #717 | shared login, approval skill, separate agent login, watcher backlog (all open) |

## Analysis

- `.dev/issues/775/analysis/analyze-issue_watch.md`

<!-- sc:issue:criteria v1 issue=775 body_sha256=4f1fc1d2fb2e839ab73d277c063ad1fb536572b3c4b1d72a232bc04c08dd0c7d items=5 items_sha256=4e4c2787bb9b34fcc410c5b206ab1ddfea1f836a0cd00b4b4120b0ad6a4c6769 -->
## Acceptance criteria (quoted from issue #775; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-775001: The owner records which options to take, their order, whether the own-login exemption stays, and who should be told where.
- REQ-775002: If (a) is chosen, the issue template text and runbook plainly describe what cancels approval and how to approve again. Behavior stays unchanged.
- REQ-775003: If (b) is chosen, an approver can see the skip and the recovery step in the agreed place without reading the local audit log. Any new GitHub write has the owner's agreement.
- REQ-775004: If (c) is chosen, an approver can give a fresh approval in one step without manually clearing and resetting the field.
- REQ-775005: If (d) is chosen, other commenters no longer cancel approval. Comments by the owner or approvers follow the agreed rule. Body and title edits still cancel approval.
<!-- /sc:issue:criteria -->

## Review findings the new plan must repair (added 2026-12-25 for the regenerated plan)

The first plan (package `TASK-WF-issueSummary-20261225-023038`) failed its review with six blocking findings. The review report is `.dev/reflect/pre-issue-775-20261225023414/REPORT.md`. This section is the worker's own text, not issue text.

### Blocking findings to fix

- M1 (Missing): the plan allowed the answer "issue comment plus coordinator message" but no task built the coordinator message. Fix: build it, or make every answer that includes the coordinator message stop for a plan revision before any notice work.
- M2 (Missing): the paragraph for the issue forms did not say how to approve again and did not say that comments from the watcher's own login do not cancel an approval.
- M3 (Decision): the cycle module was to import the new notice module although `tests/issue_watch/test_module_boundaries.py` lists the modules it may import, and that test was not run.
- M4 (Decision): the plan recorded the plain wording as chosen although no question let the owner decline it, and no question asked for the order of the parts. Fix: a new question, and a rule for what the wording task does when the wording is declined.
- M5 (Decision): a rate-limit reply to the new read or post was treated as a plain failure. Fix: record the hour's wait, keep the skip line of the cycle, make no further call.
- M6 (Safety): `tests/issue_watch/test_security_invariants.py` rejects every write in any command a watcher cycle runs, and `tests/issue_watch/test_no_text.py` has its own rules for commands. Fix: keep the cycle read-only and run the post outside the cycle, or say exactly how those checks treat the one write.

### Medium findings the new plan must not repeat

- M7: at the retry re-check the dispatch entry is closed for good, so a notice there is never tried again and approving again restarts nothing. Do not claim a retry there.
- M8: no check of the watcher's off switch before the post.
- M9: no full test, lint and sync run named.
- M10: an approval given again between the cycle's read and the post got a wrong notice, and a later cancellation of that new approval stayed silent, because the once-only rule compared dates.
- M11: the first live runs post on every approval that is already cancelled, and the owner was not told so.

### Notes worth taking in

- The two new audit reasons need a line kind ("warning" lines can carry an issue number).
- `.github/ISSUE_TEMPLATE/bug_report.yml` also produces issues that get approved; put the third form to the owner with the wording question.
- `docs/designs/issue-watcher.md` says the watcher makes no GitHub write and lists the allowed imports; both go stale.
- The notice can wait behind the daily launch limit; a post that can never succeed is tried again every run; two machines under one login can both post.

### Answers received since the first plan (2026-12-25, coordinator message msg_47f4152ee1cf)

- Q2 (approving again in one step): "Decide's answer (not an owner decision, high confidence): Later, with issue 776. In the notice, name the existing steps: clear Approved, wait a few seconds, set it to Yes."
- Q3 (comments from the watcher's own login): "Decide's answer (not an owner decision, high confidence): Keep exempt. Say in the guide that a comment from the watcher's login does not stop the work, and that clearing the Approved field does."
- "The first acceptance criterion of issue 775 says the owner records these choices: go on with Q2 and Q3 as answered, but leave that box open until he confirms them; I ask him."
- Q1 (where the approver is told): "this needs the owner himself, because it is a new GitHub write. Decide recommends Both (the issue comment and the coordinator message; moderate confidence, because GitHub may not notify a person of a comment made under their own account). Wait for the owner and build no GitHub write. Prepare the wording and the guide text. If he agrees, put the writer in its own small file: tests/issue_watch/test_security_invariants.py names the only files that may write to GitHub, and the watcher cycle must stay off that list."

## State on 2026-12-26 and the owner's answer (added for the plan revision; the worker's own text, not issue text)

### What is already done and merged

- The plain wording (Tasks 1 and 2 of package `TASK-WF-issueSummary-20261225-041024`) is merged to `integration` by pull request 1797 (commits `0683d0e4f` and `f27d78e63`): `docs/designs/issue-watcher-setup.md` lines 360, 575 and 894 and the three issue forms say what cancels an approval and how to approve again. A later review fix narrowed one sentence: clearing the `Approved` field keeps the watcher from launching work it has not launched yet; it does not stop a session that was already started (section 9). The new plan must not redo or contradict that text. It builds on it.
- The record of the answers is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041024/artifacts/t1-owner-decisions.md` (in the package the new plan replaces; the new plan must carry the record forward to its own `artifacts/` folder and add the owner's answer below).

### The owner's answer on where the approver is told (Q1)

Relayed by the coordinator on 2026-12-26 22:08 UTC, task record `task_8d10dc7b0435`:

- "The owner answered the notice question of issue 775 (a later comment or edit cancels an approval). Owner, in chat, 2026-12-26 22:03 UTC, verbatim: "B3 - both". My question offered: Issue comment / Coordinator message / Both / No notice yet, and named the effect that the first live runs post one notice on every issue whose approval is already cancelled, in every repository the watcher serves, and that a posted comment cannot be taken back."
- Coordinator's direction (not the owner's words): "So the approver is told both ways: the fixed notice comment on the issue and a message to the coordinator. Your plan builds only the comment so far: extend it with the coordinator message, keep the order you proposed (plain wording first in the guide and the three issue forms, then the notice; one-step re-approval later with issue 776), keep comments from the watcher's own login exempt".

So the new GitHub write (the fixed notice comment) has the owner's agreement, given to a question that stated the first-batch effect. Q2, Q3 and Q4 are still Decide's working answers plus the coordinator's direction above; the owner's own confirmation of them is not on record, so the first acceptance criterion (REQ-775001) is met for "who should be told where" only.

### What the revised plan must cover

1. Record the owner's answer, with the quote and date above, in the new package's `artifacts/` folder.
2. The fixed notice comment on the issue, as planned in Tasks 3 and 4 of the replaced package (read that plan: the design there passed four reviews and stays unless a point below changes it): a separate step after the cycle, outside the read-only cycle, once per cancelled approval by approval event id, fixed wording with no text from GitHub, never in a dry run, never while the watcher is switched off, a rate-limit reply records the hour's wait, every call inside the 240 s limit.
3. NEW: a message to the coordinator for the same cancelled approval. The coordinator is the standing agent session that manages the workers; it may not be running when the watcher runs. The watcher code (`src/superclaude/cli/issue_watch/`) has no channel to it today. The plan must find, in the code, the channel the coordinator already reads without a person (candidates to check, none assumed: the handoff discovery of `src/superclaude/cli/issue_pipeline/discover.py` and `cli.py`, the change feed of `src/superclaude/cli/coord_watch/changes.py`, the outstanding-asks store of `src/superclaude/cli/asks/`) and use one of them; it must not invent a new transport, start or message an agent session from the watcher, or add an entry for one project to the watcher (owner, 2026-12-23: "under no circumstances are we adding individual projects to this specific project"). Required behaviour: once per cancelled approval (the same event id key as the comment); fixed wording plus the issue number only, no text from GitHub; written by the step after the cycle, never by the cycle; never in a dry run; works when no coordinator is running (the message waits until one reads it); a failure of one notice (comment or message) does not stop the other and does not change the command's exit code or printed lines; the watcher's import rules (`tests/issue_watch/test_module_boundaries.py`) and read-only checks (`tests/issue_watch/test_security_invariants.py`, `test_no_text.py`) stay in force. If no existing channel fits, the plan stops with that finding as a question instead of building one.
4. Guide and design text for both notices and their limits (Task 5 of the replaced package), including the first-runs effect in every repository the watcher serves.
5. A full test, lint and sync run before the commit.

### Review findings on the replaced plan that the revision must repair

- Augment review of pull request 1797, Medium, verified by a read-only check: the notice step was to run only when the cycle's exit code is 0, so a cycle that finds a cancelled approval but ends nonzero for another issue (a failed launch, a rate limit, an unreadable project) sends no notice, and the plan's first-run timing, its list of limits and its tests did not say so. Decide which is right (send whenever the cycle returned a cancelled approval and the off switch and time allow, or keep the gate) and state the limit and test it either way.
- Open Medium points of the plan reviews (`.dev/reflect/pre-issue-775-20261225032113/REPORT.md` M8 to M11; `.dev/reflect/rereview-issue-775-3of4/rereview.md` N2, N3): the diff checks name no starting point; the per-issue failed line is not specified; four more texts go false when the watcher writes, two of them code headers; a notice on issues where approving again starts nothing; a notice after the approver has already cleared the field; no test of where the 240 s limit starts.
- Line numbers: the branch is behind `origin/integration` (291 commits on 2026-12-26; in the watcher only `launch.py` and one line of `docs/designs/issue-watcher.md` differ). Cite code by symbol name as well as line.

### Out of scope, unchanged

- One-step re-approval (waits for issue 776) and "only approvers' comments cancel" (waits for issue 722).
- Comments from the watcher's own login stay exempt.

## Review findings on the plan of 2026-12-26 22:12 that this plan must repair (added 2026-12-26 for the regenerated plan; the worker's own text, not issue text)

The plan that added the coordinator message (package `TASK-WF-issueSummary-20261226-221218`) failed its first review with four blocking findings. The review report is `.dev/reflect/pre-issue-775-20261226222351/REPORT.md`; read it for the evidence lines. The design of that plan stays (one module `issue_watch/notice.py`, a step after the cycle, a notes file `approval-cancelled.json` in the watcher state directory, a `report` row of `superclaude issue-pipeline pending-list`, a duty in `src/superclaude/core/WORKER-CONTRACT.md`) except where a point below changes it.

### Blocking findings to fix

- M1 (Decision): the listing hid a coordinator row whenever the stored record of a claimed issue held a different approval id. After a re-approval that is cancelled before the watcher restarts the issue, the stored record still holds the older approval (`_rearm` and `_undo_rearm` in `src/superclaude/cli/issue_watch/cycle.py`), so the newer cancelled approval was hidden. Fix: hide a row only when the store entry's approval id is greater than the note's id (ids are the approval times in whole seconds); an entry with no approval id never hides a row; add a test that an older stored id keeps the row. State one limit in the guide: when the cancelling comment is deleted the same approval can count again and be claimed, the ids are then equal and the row stays listed, so the coordinator's fixed sentence must not claim that the watcher will never start work on that approval.
- M2 (Decision): the coordinator's duty was placed in the contract section "Issue pipeline duties", whose opening sentence limits its duties to issues the watcher claimed, and the Wake order stops an issue whose `claim-status` read ends refused; a cancelled approval is usually on an issue never claimed, and `claim-status` ends refused for every cancelled approval. Fix: the duty text says in its own words that it also covers issues the watcher never claimed, that it is done from the `pending-list` rows before the per-issue steps, and that the result of the `claim-status` read does not stop it; the contract test checks both statements. The opening sentence of the section, whose fragments `tests/skills/test_worker_contract.py` pins, stays.
- M3 (Decision): coordinator rows were removed by the age of their first noting (14 days) and by count (500), against the plan's own check and the source that the row waits until it is read. Fix: one removal rule. Each row keeps its first time as `noted_at` and gains a last-seen time that is refreshed on every run that reports the same issue and event id, before any row is dropped. A row leaves when it was last seen more than 14 days ago, or when a newer cancelled event id of the same issue replaces it. `read_cancelled` also leaves out rows last seen more than 14 days ago. The 500 cap drops by oldest last-seen and is a stated limit. The last-seen time stays in the file and out of the listing row. An unparseable last-seen time drops the row. State two more limits: after the watcher was off or rate limited for more than 14 days a row returns with a new first time; the file is rewritten without a lock, so an update can be lost when runs overlap. No text of the new plan may say that a row is kept for 14 days from its first noting or that it waits until it is read without naming this rule.
- M4 (Decision): one sentence said that a failure of the notice step never changes the command's printed lines and that an escaped exception prints one more line. Fix: keep the one line and make every text agree. Unchanged are the lines on standard output (`cycle:`, `exit:` and the others `once` prints there) and the exit code. An exception that escapes the step prints exactly one line with the exception's class name on the error stream, as the command already does for a crashed cycle, because with an unwritable state directory that line is the only trace. This narrows the requirement above ("does not change the command's exit code or printed lines") to standard output on purpose; the plan records the narrowing and the worker reports it to the coordinator. The test asserts unchanged standard output and exactly that one error-stream line, on the output of the notice step only (the cycle may write its own fallback line to the error stream when the audit file cannot be written).

### Medium findings the new plan must not repeat

- M5: a rate limit met by the notice step is stored for one repository only and the sweep over all repositories does not learn of it. State it as a limit in the guide (the next repository's own run meets the limit and reports it; this was not tested).
- M6: `docs/designs/issue-watcher.md` line 31 lists "Writes to GitHub of any kind (NG-2)" as out of scope and was not named. Name it.
- M7: `build` in `src/superclaude/cli/issue_pipeline/discover.py` refuses the whole listing when the approvals folder or the worktrees root is missing or the store cannot be read, so such a project never shows a cancelled row. State it as a limit in the guide.
- M8: "once per issue and event id, recorded in the run note" rested on a run note that an unclaimed issue does not have, and where the run note is stored is not defined in code. The duty text must say what the coordinator does for an issue with no run note and state the limit that a lost note repeats the telling while the row is listed.
- M9: the step `send_due` was given neither the cycle id nor the host every audit line needs, and the plan said the own login is never written to the audit log although `login` is a required key of every audit line. Pass the cycle id and the host, and say what the `login` key holds on the new lines.

### Notes worth taking in

- The search of `docs/` for `worktree-too-large` finds nothing, so a check built on it passes with no edit. Drop that check.
- Where the store's lock is taken around the stored wait must be named (`set_next_permitted` is a pure function on a loaded store document).
- The cycle already creates its own 240 s deadline in `_Cycle.__init__`; passing one deadline in is a required change, not a condition.
- `discover.build` takes no clock; say where the current time comes from so the tests can set it.
- Two assumptions were not tested by anyone: that GitHub no longer returns a deleted comment, and that the next repository's run meets a rate limit on its first call.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261226-230000 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261226-230000/)
- Review report: .dev/reflect/pre-issue-775-20261226230709/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
