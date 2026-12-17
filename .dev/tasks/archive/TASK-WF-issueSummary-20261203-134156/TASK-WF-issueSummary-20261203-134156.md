---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-134156
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Docs refresh for the issue watcher and coordinator (issue 774)

Source: ./source.md
Goal: The watcher and coordinator instructions, designs, user guides and historical records agree with the merged design and the recorded owner answers, with no executable behavior change, R38 intact and the delivered work of PRs 1125, 1130, 1131, 1133 and 1134 preserved.

## Constraints

- Documentation and docstring edits only. No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/` and the repo docs only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6 (the current HEAD). Re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker; a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md line 406 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

## Phase 1: Worker contract, routing guide and architecture summaries

## Task 1: Apply the restart rules to WORKER-CONTRACT.md

Edit `src/superclaude/core/WORKER-CONTRACT.md`: the L4 row at line 196, the explanation at line 199, the restart-budget bullet at line 201 and the Never bullet at line 442. State that a dead worker may be restarted on positive Orca proof of exit (WC-6 settlement and its failed-start protections stay), that there is no hourly limit, that the cap is five restarts per worker (replace "per lineage" counting for restarts; nudge caps at line 194 stay as they are), that a sleeping worker is not dead, and that a live worker that has stalled waits for a person. A missing heartbeat, an ended turn alone or a sleeping state is never proof of death. Change the Never bullet so it forbids relaunching a worker that is not proven dead, instead of forbidding every relaunch. Leave line 406 (restart of an ended stage after a Status move, a person decision) as written.

Acceptance criteria:
- Line 196 and the restart-budget bullet contain no "rolling 60 minutes" and no "2 per lineage" for restarts, and say five restarts per worker with no hourly limit.
- The L4 row and the Never bullet name positive Orca proof as the only trigger for restarting a dead worker, and say that sleeping is not dead and a stalled live worker goes to the person (L5).
- The text of lines 175 (PR 1131 ack check), 389, 406 and 430-434 (PR 1133 and 1134 rules, WC-21) is unchanged; `git diff` of the file shows hunks only in the L4 row, the budget bullet and the Never bullet.
- The existing pins in `tests/skills/test_worker_contract.py` still pass, or are updated in Task 16 to the new wording.

## Task 2: Qualify the outward-action summaries in WORKER-CONTRACT.md

Depends on: Task 1

Edit `src/superclaude/core/WORKER-CONTRACT.md`: the coordinator sentence at line 77 ("performs every outward action") and the default worker brief at line 463, which says the coordinator performs every outward action. Keep the ordinary-worker prohibition of outward actions in the brief, and add one sentence that distinguishes the governed Full Submit variant of lines 23-24 and 300-301: that agent may run its own scoped commit, push and pull request, never a merge, and the coordinator cannot reuse that go for its own push or merge, which still need the person's go. Do not touch lines 23-24 and 300-301 themselves.

Acceptance criteria:
- Line 77 and the brief at line 463 no longer claim without qualification that the coordinator performs every outward action, and they point to the Full Submit exception.
- The brief still forbids outward actions for an ordinary worker.
- Lines 23-24 and 300-301 are byte-for-byte unchanged.

## Task 3: Align HOW-WE-WORK.md, its plugin copy and the CLAUDE.md level table

Depends on: Task 2

Edit `src/superclaude/core/HOW-WE-WORK.md` lines 371, 374 and 377: keep the already correct origin wording at line 371, and qualify the outward-action and never-worker summaries (line 377 and any twin in the never-worker bullet) with the Full Submit exception and the person's go, using the same wording as Task 2. Copy the result byte-for-byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. Update the level-table copy in `src/superclaude/core/CLAUDE.md` only if the shared table text changed; do not alter other tables there. Then run `make sync-dev`.

Acceptance criteria:
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` reports no difference.
- `make verify-sync` passes and `git status --short` shows no path under `.claude/` staged.
- The tests that pin HOW-WE-WORK.md and the CLAUDE.md level table (under `tests/`, found with `grep -rl HOW-WE-WORK tests`) pass.

## Task 4: Correct the roles and the outward-action row in the orchestrator-mode user guide

Depends on: Task 2

Edit `docs/user-guide/orchestrator-mode.md`: line 11 (table row "You open it" and "outward actions are the coordinator's alone") and line 19 ("a session you opened"). Say the coordinator is opened by a person or started by a script (as WORKER-CONTRACT.md line 77 does), is never a session Orca started as a worker, and that outward actions stay with it except the narrow Full Submit exception, with the person's go still needed for its own push and merge.

Acceptance criteria:
- Lines 11 and 19 no longer say the person always opens the coordinator or that outward actions are the coordinator's alone.
- The wording matches Task 2 and adds no new permission.

## Task 5: Qualify the supervised-orchestration technical reference

Depends on: Task 2

Edit `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` at lines 219, 270, 320, 563, 701, 710-711, 1447 and the glossary entry near line 2179. For each current-state statement that says the coordinator performs every outward action, that a person opens the coordinator, or that the watcher always passes None, qualify it with the Full Submit exception, the person-or-script origin or the conditional None rule. Where a statement is a dated research quotation, label it as historical instead of changing it. Statements marked NORMATIVE are qualified, not dismissed.

Acceptance criteria:
- Every listed line is either corrected or carries an explicit historical date or label; `grep -n "performs every outward action" docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` finds no unqualified current statement.
- No [UNVERIFIED], CODE-VERIFIED or similar evidence tag is removed or changed.

## Phase 2: Watcher design documents and command documentation

## Task 6: Refresh docs/designs/issue-watcher.md

Edit `docs/designs/issue-watcher.md`: the status header at line 3 (replace "never run live; no schedule is installed" with the current state: live, with a minute schedule, noting that the polling schedule was read on one host), the five-minute cadence at lines 15 and 43 and wherever else it appears (grep for "five-minute" and "5 minutes"), the approval-label wording at lines 21 and 48 (the approval is the organization issue field `Approved`, represented inside the code by the default pseudo label), the person-opened role at line 138, the unconditional None flow at lines 836 and 879, and the loader-table claim that any approval key is rejected (the loader at `src/superclaude/cli/issue_watch/cycle.py:247-254` accepts the default pseudo label and rejects any other value). Do not change line 980 or the R37 history at line 1015.

Acceptance criteria:
- The header, cadence, approval-field, role, None-flow and loader-table statements are corrected and agree with `cycle.py:247-254` and `launch.py:176-210`.
- Lines 980 and 1015 are unchanged.
- No claim is added that was not read in code or in a merged design.

## Task 7: Qualify docs/designs/issue-pipeline-fu1.md

Edit `docs/designs/issue-pipeline-fu1.md` at lines 9, 12, 32, 62 and 138-139: qualify the None-only baseline and the approval-label descriptions as the state at the time of the first live test, or restate them for the current design (approval is the organization field; GitHub label and comment events are described as historical observations). Keep line 60 (APPROVER-RULE, approvers file only) and the recorded event observations as they are.

Acceptance criteria:
- Each listed line is corrected or explicitly dated as historical.
- Line 60 is unchanged and the recorded observations are still present.

## Task 8: Amend the unconditional None statements in sc-issue-claim-pipeline-flag.md

Edit `docs/designs/sc-issue-claim-pipeline-flag.md` at lines 21, 43, 45, 66, 78 and 87: each unconditional claim that the watcher always passes None becomes the conditional rule (the watcher selects the Pipeline and the Status; Ready carries no stage), or is dated as the earlier design. Keep the conditional None rules.

Acceptance criteria:
- `grep -n -i "always none\|always passes none\|only none" docs/designs/sc-issue-claim-pipeline-flag.md` finds no unqualified current statement.
- The text agrees with `src/superclaude/cli/issue_watch/launch.py:176-210`.

## Task 9: Amend the watcher-None statements in sc-issue-command.md and commands.md

Edit `docs/designs/sc-issue-command.md` lines 66 and 68, and `docs/user-guide/commands.md` line 330, in the same way as Task 8. Do not change line 44 of the issue-command design (the shared Full description, delivered by PR 1130).

Acceptance criteria:
- Lines 66 and 68 of `docs/designs/sc-issue-command.md` and line 330 of `docs/user-guide/commands.md` no longer say the watcher always uses None.
- Line 44 of `docs/designs/sc-issue-command.md` is unchanged.

## Phase 3: Python docstrings

## Task 10: Describe the approval as an organization issue field in the issue_pipeline docstrings

Edit the docstrings (no code) at `src/superclaude/cli/issue_pipeline/cli.py:538` and `src/superclaude/cli/issue_pipeline/stage_predicates.py` lines 1, 17 and 25. Explain that the approval is the organization issue field `Approved` and that the label-shaped value is only the internal representation, without describing a new event model. Do not edit line 267 of `cli.py` (obsolete reference in the issue).

Acceptance criteria:
- `git diff` of both files shows only docstring and comment lines changed.
- `uv run pytest tests/issue_pipeline -q` passes.

## Phase 4: Historical records and runbook note

## Task 11: Add supersession notes and the R38 clarification to requirements.md

Edit `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`: keep rows R9, R17, R19 and R25 (lines 40, 43, 45 and 51) and add the owner-selected one-line supersession note to each; at line 64 (R38 part D) state that the person's yes in chat counts as the typed go and that manual gates are not removed; keep R38's design boundary and make any Full Submit cross-reference one sentence. Check lines 105-106 for the pending approver and restart questions and mark them answered.

Acceptance criteria:
- Each of R9, R17, R19 and R25 still has its original text plus one supersession line.
- R38 still says the coordinator never merges, and the chat-yes sentence is present.

## Task 12: Replace the pending choices in E1-ryan.md

Edit `.dev/iterations/iteration-3/epics/E1-ryan.md` at lines 178, 223 and 388-389: replace the pending approver choice with "approvers file only"; at line 223 state that the coordinator asks the person first and runs closeout and cleanup only after a yes; at line 388 remove the hourly restart limit and the unanswered backlog-record choice and use the owner answer (positive Orca proof, five restarts per worker). Describe the overlap with issue 772 as delivered and split by PR 1130, not as an open owner question.

Acceptance criteria:
- None of the three places keeps "at most once an hour" or an open question that the owner has since answered.
- The edit changes only those lines.

## Task 13: Qualify the Coder handoff document

Edit `docs/designs/issue-watcher-zero-setup-coder-handoff.md` at line 13 (qualify "Nothing manual": the owner creates the organization field once, and the coordinator's asks to the person are by design) and line 23 (replace the old five-minute example with the minute schedule read as `* * * * *` on this host, stating that this was read on one host and that no schedule was edited).

Acceptance criteria:
- Line 13 no longer claims that nothing is manual without the qualification.
- Line 23 does not give five minutes as the current cadence, and the host scope of the observation is stated.

## Task 14: Record the accepted R19 risk in the setup runbook

Edit `docs/designs/issue-watcher-setup.md` only at lines 759 and 772 (replace "acceptance pending" with the owner's acceptance of R19 for now) and add one link to issue 717 item W15 where the contradiction between section 14.1 and section 17 is described (near lines 675 and 827-832). Do not rewrite any runbook step.

Acceptance criteria:
- `git diff docs/designs/issue-watcher-setup.md` shows changes only at the acceptance notes and the one link.
- The text still says retry testing remains partial.

## Phase 5: Claim message and text pins

## Task 15: Narrow the stops-after-implementation message in claim.md

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` line 191 so the message does not say that a Research or Debug chain stops after implementation (those are single-stage chains; Spec and Plan at Full can reach Implement, see `refs/chains.md:29-43`), and update the assertion that pins it at `tests/skills/test_issue_protocol.py` line 1039 to the new wording. Leave the tests at lines 2499-2536 unchanged. Run `make sync-dev` afterwards.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -q` passes.
- The tests at lines 2499-2536 are byte-for-byte unchanged.

## Task 16: Add text pins for the new wording

Depends on: Task 1, Task 2, Task 3, Task 6, Task 8, Task 9, Task 10

Add focused assertions in `tests/skills/test_worker_contract.py`, following the style of its existing text pins: the restart rule (five restarts per worker, no hourly limit, positive Orca proof, sleeping is not dead, a stalled live worker waits for a person, and no "rolling 60 minutes"), the Full Submit qualification in the default brief and in HOW-WE-WORK.md, and the byte-identity of the HOW-WE-WORK.md plugin copy if no test covers it yet. In `tests/skills/test_issue_protocol.py` or a new file `tests/docs/test_watcher_docs_wording.py`, add assertions that `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md` and `docs/user-guide/commands.md` hold no unqualified watcher-always-None sentence, and that `docs/designs/issue-watcher.md` no longer says "never run live".

Acceptance criteria:
- Each new assertion fails when the old sentence is put back (check by temporarily restoring one old phrase, then reverting it).
- `uv run pytest tests/skills tests/issue_pipeline tests/issue_watch -q` passes, then `make test`, `make lint` and `make verify-sync` pass; if the full suite has a failure that was already there on integration, it is named in the final report.
