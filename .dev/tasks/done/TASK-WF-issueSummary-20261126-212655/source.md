# Summary: #891 [FEATURE] Add Implement Status to the trigger and claim pipeline and move issues through the pipeline

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/891
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex is always brainstorm: the work spans watcher, claim, coordinator and completion code, and the multi-step status transitions and the user-directed continuation need design choices first.

## What the issue asks for

Add Implement as a Project Status the issue watcher reacts to. An issue moved to Implement from Backlog, Ready or In Review, and approved, assigned and labelled, should run `/sc:implement` on its existing tasklist. The pipelines (Research, Spec, Plan, Implement, Full, Full + Submit, Worktree) should move the Status step by step and end in In Review. When a user moves a worktree issue out of In Review, the coordinator should instruct the worktree agent to continue. An in-session go-ahead from the user should update the Status to match. Approval, assignment, label safeguards and coordinator-only Project writes stay.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_watch/predicates.py` | `ALLOWED_STATUSES` (line 300) lists the four accepted Statuses |
| `src/superclaude/cli/issue_watch/launch.py` | `PROMPT_PATTERN` (line 33), `STAGE_OF_STATUS` (line 40) and the governed-level gate `GOVERNED_LEVELS_ALLOWED = False` (line 48) |
| `src/superclaude/commands/issue.md` | `--stage` and `--pipeline` flags (lines 43 to 45), only four stages |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | Next-steps rules (line 80) that forbid `/sc:implement`, and the plan boundary (line 82) |
| `src/superclaude/core/WORKER-CONTRACT.md` | Coordinator "Issue pipeline duties" (lines 294 to 303): approval mirroring and completion |
| `src/superclaude/cli/issue_pipeline/complete.py` | `END_STATUS` (line 55) sends every stage straight to In review; `complete()` at line 346 |
| `docs/designs/issue-watcher-status-pipelines.md` | Design of the pipelines; section 9 covers the completion update |
| `tests/issue_watch/test_predicates.py`, `test_launch.py`, `test_cycle.py`, `tests/issue_pipeline/test_complete.py` | Existing regression surfaces to extend |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

## Revision 1 (regenerate after a review of the first plan)

The first plan for this source was reviewed and graded FAIL with ten blocking findings. The second plan had to fix each of them, and not repeat four medium findings. Each finding was checked against the code by a second reader; line numbers are as read on 2026-11-26.

Blocking findings fixed by the second plan:

- B1. A re-armed Implement run never launches: `cycle._examine` (`src/superclaude/cli/issue_watch/cycle.py:1009-1010`, also `:972`) calls `_hit(markers, None, approval.approved_at)`, and the first run's own claim marker is newer than `approved_at` (`predicates.marker_in_window`, `predicates.py:339-344`).
- B2. The re-arm names no target state: `record.mark_pending` (`record.py:545-546`) accepts only no entry or `failed`, and a `failed` entry waits out a 10 minute backoff (`cycle.py:997-998`, `record.py:437`).
- B3. The re-arm must not let repeated runs exceed the day cap: `record.py:561`, `day_cap_count` (`record.py:699-703`), `reset_entry` (`record.py:706-720`), `DAY_CAP` (`cycle.py:36`).
- B4. The coordinator's own move from In review to Implement must not be taken by the watcher as a person's move and start a second run.
- B5. A re-armed Implement claim on an issue whose worktree already has a launch record launches no agent: `orca_worktree.py:1751-1764` returns `already_launched` before any launch.
- B6. At launch level worktree the guard refuses `/sc:implement` for a fresh session (`src/superclaude/hooks/scripts/launch-level-guard.sh:807`); release needs a first-line `/sc:implement` prompt in an already bound session (`:351-354`).
- B7. The Plan block of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (line 45) forbids `/sc:implement` for that stage, which contradicts a Full chain.
- B8. `result.md` is written last (`launch-prompt.md:54`), so the Implement step of a Full chain cannot find its tasklist through it.
- B9. The tasklist locator must work for an issue that comes from Backlog or Ready, and for a second Implement.
- B10. `stage-status` returns `no-plan-reply` when there is no coordinator plan reply (`src/superclaude/cli/issue_pipeline/stage_predicates.py:262-264`, `:276-279`).

## Revision 2 (regenerate after a review of the second plan)

The second plan was reviewed and graded FAIL with six blocking findings and eleven medium findings; nine of the ten earlier blockers were resolved in design. The third plan must fix the six blocking findings and not repeat the eleven medium ones. Each blocking finding was re-read against the code by an evidence validator.

Blocking findings to fix:

- F-01. A fresh worktree-level Implement (from Backlog or Ready) ends with the agent waiting and nothing wakes the coordinator: the agent prints a wait line (plan of revision 1, Task 9), the coordinator acts only on a person's move out of In review or on a continuation file written only on `already_launched`; the guard denies `/sc:implement` to a fresh worktree session (`launch-level-guard.sh:807`) and releases only on a later first-line `/sc:implement` prompt in a bound session (`:351-354`). The plan must name one fresh-launch handoff and the evidence that a person moved an issue out of In review (GitHub keeps no Status history).
- F-02. The continuation file is written in the claim checkout (`claim.md:126`, Wave 8) after Wave 7 copied the issue folder into the worktree (`claim.md:105`), but is read from the worktree, and nothing consumes, acknowledges or clears it, so it is never seen or is resent at every wake (`WORKER-CONTRACT.md:290`).
- F-03. A claim-time status check that refuses every Status outside the five acting ones refuses In review (`predicates.py:300`, `:311-313`), which is the starting state of the In review moves the plan allows; the in-session go-ahead from In review cannot be mirrored. The check must gate on approval, assignment and labels only and report the live Status as data.
- F-04. The watcher saves the re-arm and the Implement observation before the launch happens (`cycle.py:739` `_locked_body` always commits, `:856-857` a skip becomes only a skip line, `:1107-1113` `_fail` writes a failed entry), so after a transient skip or a failed launch the stored previous Status is already Implement and the retry is refused (`implement_source_invalid`): the person's approved move never launches.
- F-05. A stale `stage.md` walks a finished or person-moved issue back (In review to Implement or Plan), and a stale `result.md` (`launch-prompt.md:54`, `WORKER-CONTRACT.md:302`, `complete.py:403-411`, `:427`) completes a freshly re-armed Implement before it runs.
- F-06. The launch guard's TAMPER text pattern (`launch-level-guard.sh:455`, and the plugin copy) lists `complete` and the adopt, record and release forms but not the new Project-writing `advance` verb, so the text layer would not stop a launched agent from running it (the grant-row rule of `WORKER-CONTRACT.md:302` stays the control).

Medium findings the new plan must not repeat:

- A repeat Implement after a finished run: `/sc:implement` moves a finished package to `.dev/tasks/done/` (`HOW-WE-WORK.md:284`), so a locator that searches only the `to-do` folder ends blocked; the plan overclaims "a repeat Implement".
- The Task text says no extra Project read is added while the cycle adds one per claimed entry per cycle with no stated ceiling (`cycle.py:981-982`; `MAX_CANDIDATES = 10` at `cycle.py:34`, `CALL_CAP = 35` at `github.py:49`).
- A person's move to Implement is re-armed by the watcher and also matches "moves out of In review", so `/sc:implement` can be sent twice, possibly into a busy session (typed input only when a probe shows an idle empty prompt, `WORKER-CONTRACT.md:136-138`).
- A claim-time status verb composes too few reads: the cycle merges `github.approval_events` with `events` and uses `with_approval_field`; `approval_of` also needs the store `created_at` and `excluded_ids` (`cycle.py:882-903`, `:935-951`); `_load_stage_inputs` (`cli.py:266-276`) returns only label, approvers and repo.
- A locator that matches only the first line of `source.md` fails for the tier fallback summary, which begins with a "Handled by" line (`claim.md:56`).
- The dry run reloads the dispatch document and saves only considered issues and shadow launches (`cycle.py:1241-1256`), so a dry run on a store no real cycle has seen shows `implement_source_unknown`.
- A failed or duplicate package in the `to-do` folder makes a locator report several packages (`quality-gates.md:41`).
- The plan never says which `--stage` word the completion step takes for a chain (`complete.py:312` `_marker_present`).
- The acceptance criteria of the coordinator-duties task check contract text and one guard test only; they do not prove the trigger evidence, the stale-file rules, the continuation file's consumption or the stage-to-Status walk.
- The move table allows In review only to Spec, Plan and Implement while continuation also covers Research and Debug.
- At level none a second Implement for one issue has no way to get a new adoption row (`approval_record.py:235-253`).

## Revision 3

- Replaces package: TASK-WF-issueSummary-20261126-190906 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261126-190906/)
- Review report: .dev/reflect/pre-issueSummary-20261126191132/REPORT-owner-decisions.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-issueSummary-20261126-212135 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261126-212135/)
- Review report: .dev/reflect/pre-issueSummary-20261126191132/re-review-cycle-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
