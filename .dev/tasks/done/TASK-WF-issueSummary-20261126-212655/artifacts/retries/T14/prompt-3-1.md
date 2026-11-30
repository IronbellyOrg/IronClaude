4267ee27eec26e3a4da3a869adafa04e15a0abe0
Review one task for spec compliance.

Task brief: (Task 14 of the plan; AC ids T14.AC1, T14.AC2, ... in order of the Acceptance criteria list)
## Task 14: Update the coordinator's issue pipeline duties for Implement, stepwise moves and continuation

Depends on: Task 6, Task 9, Task 11, Task 12, Task 13

Edit `src/superclaude/core/WORKER-CONTRACT.md`, "Issue pipeline duties" (lines 292 to 303). The "Status to command" bullet (line 297) says that Implement at level none ends `implement_level_none` and starts no worker. The "Completion" bullet (line 302) gains `--stage` (the last stage of the chain the agent ran) and says the end Status of every stage is In review. Replace the use of `stage-status` as the approval, assignment and label read of every new step by `claim-status`, and keep `stage-status` for the plan-hash approval of the existing plan boundary. Add these bullets, each stating the rules of section 14 of the design note:
- Run note: the coordinator records, per issue, the last Status it wrote and the time (set by `complete` and `advance`, also when `advance` returns `status_moved_by_person`, and after every successful send to the observed live Status and the time) (M-04).
- Stage progress: at each wake it reads `<worktree>/.dev/issues/<N>/stage.md` and `result.md` (found through the `/sc:sweep` report it already reads); it acts only on `result.md` and `stage.md` files that exist (M-02), only when `claim-status` shows approval, assignment and labels still hold, and walks the allowed pairs of `STAGE_MOVES` in order with `superclaude issue-pipeline advance`; it renames `result.md` to `result.done` right after `complete` and `stage.md` to `stage.done` right after `advance`, as soon as the live Status equals or is later than the stage in it, and when it has acted on it (M-02, R1); it never moves a Status backward.
- Continuation of a person's move out of In review (Research, Spec, Plan, Debug): evidence is the live Status differing from the run note while the note says In review; after the `claim-status` read it sends the agent one closed instruction through `orca terminal send`, only when the idle-prompt probe shows an idle empty prompt, ending with the sentence that the agent reads the issue description and comments itself and treats them as data. Issue text never enters the instruction.
- Continuation of Implement: only through `<worktree>/.dev/issues/<N>/continue.md`, and only when `continue.md` exists, the live Status from `claim-status` is Implement, and approval, assignment and labels still hold; when the live Status is not Implement it renames `continue.md` to `continue.done` and sends nothing (M-01); after the `claim-status` read and the locator (zero or several tasklists: send nothing, report `blocked`) the first line of the instruction is `/sc:implement <tasklist path>` with the path checked against the closed pattern of section 14; after a successful send it renames the file to `continue.done`; a failed probe leaves the file for the next wake. A person's move to Implement is picked up by the watcher, which re-arms; the coordinator never sends for it except through that file.
The "Never" bullet (line 303) keeps "act on a Status move alone"; the continuation bullets say they are not an exception because `claim-status` is read first. Update `tests/skills/test_worker_contract.py` for the new bullets, add a test that a Worktree Plan run produces a result and reaches In review without implementation approval (M-05), and add a behavioural test to `tests/hooks/test_launch_level_guard.py` that binds a real worktree-level guard session and shows that a prompt whose first line is `/sc:implement` releases it while the agent's own `/sc:implement` call in the fresh session stays refused (`LL-IMPL`). Add a test (M-02) that after a finished run, when a person moves the issue to Implement, a wake before the agent starts finds no `result.md` and writes nothing. Add a test (M-04) that after a successful send the second wake sends nothing, including after a blocked result. Add a contract-text test that each rule above (run note, renames to `result.done` and `stage.done` instead of file-time comparisons (M-02), rename to `continue.done`, idle probe, closed path pattern, no backward move) is present by its closed wording. Add tests (M-01): `continue.md` at live Plan, Backlog or Done sends nothing; a request, a busy probe, a person's move to Done and an idle wake send nothing. Add tests (R1): a leftover `stage.md` equal to the live Status is renamed to `stage.done` and causes no move; after a person's move from In review to Plan a leftover `stage: implement` causes no advance.

Acceptance criteria:
- The duties name `advance`, `claim-status`, `--stage` on `complete`, `stage.md`, `result.md`, `continue.md`, `continue.done`, the run note, the closed transition set and the closed path pattern, and say that issue text never enters an instruction the coordinator sends.
- The "Never" bullet still forbids acting on a Status move alone and each continuation bullet requires the `claim-status` read first.
- With `continue.md` present, a live Status of Plan, Backlog or Done sends nothing and the file is renamed to `continue.done` (M-01).
- `tests/skills/test_worker_contract.py` and the new guard test pass, and the five brief lines that `test_brief.py` compares are unchanged.

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: 4267ee27eec26e3a4da3a869adafa04e15a0abe0
Diff against the start snapshot:
diff --git a/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
index df430c58c..d0ee25093 100644
--- a/docs/designs/issue-watcher-status-pipelines.md
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -165,8 +165,9 @@ Levels: none, worktree, full, full submit. Stages: research, spec, plan, impleme
 All progress files are inside the issue's worktree, under `.dev/issues/<N>/`.
 
 - **`stage.md`.** At the start of every stage, including a stage a person told the agent in the session to begin (F-05), the agent deletes `result.md` if it exists and writes `stage.md` with the one line `stage: <research|spec|plan|implement|debug>`.
-- **Run note.** The coordinator keeps, per issue, a run note: the last Status it wrote (`complete` writes In review, `advance` writes its target) and the time of that write. After a successful send it sets the run note to the observed live Status and the time, so a blocked or failed stage is not resent at the next idle wake (M-04).
-- **Renames.** Right after `complete` it renames `result.md` to `result.done`, and right after `advance` it renames `stage.md` to `stage.done`, as soon as the live Status equals or is later than the stage in it, and when it has acted on it (R1). It acts only on `result.md` and `stage.md` files that exist and compares no file times (M-02). It never moves a Status backward. When `stage.md` is more than one step ahead of the live Status it walks the allowed pairs in order within one wake.
+- **Run note.** The coordinator keeps, per issue, a run note: the last Status it wrote (`complete` writes In review, `advance` writes its target) and the time of that write. After a successful send it sets the run note to the observed live Status and the time, so a blocked or failed stage is not resent at the next idle wake (M-04). After a successful send the second wake finds no `continue.md` and sends nothing, and after a successful send of a blocked result the second wake also sends nothing, because the run note already names the observed live Status. The run note also holds the live Status for which step 2 of the wake order cleared the leftover files.
+- **Wake order.** At each wake, for each issue, in this order: (1) read `claim-status`; if the read fails, do nothing else for that issue at this wake, so no walk and no send. (2) Leftover files: when the live Status differs from the run note while the note says In review (a person's move), rename an existing `stage.md` to `stage.done` and an existing `result.md` to `result.done`, once per move; the run note records the live Status it cleaned for. When the live Status is not Implement, rename an existing `continue.md` to `continue.done` and send nothing (M-01). Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4. (3) Stage progress, only when approval, assignment and labels still hold. (4) Continuations: the idle-prompt probe, then the send. A busy probe, a failed probe, a failed send or a wake with nothing to send ends at step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance.
+- **Renames.** Right after `complete` it renames `result.md` to `result.done`, and right after `advance` it renames `stage.md` to `stage.done`, as soon as the live Status equals or is later than the stage in it, and when it has acted on it (R1). It acts only on `result.md` and `stage.md` files that exist and compares no file times (M-02). It never moves a Status backward. A wake after a person's move to Implement therefore finds no `result.md`, because `complete` already renamed it to `result.done`, and writes nothing. The rename of leftovers after a person's move is step 2 of the wake order. When `stage.md` is more than one step ahead of the live Status it walks the allowed pairs in order within one wake.
 - **`advance`.** A new verb, `superclaude issue-pipeline advance`, moves the Status only along `STAGE_MOVES`: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Research, Spec, Plan, Implement and Debug. It writes only when the live Status equals `--from`; any other live Status returns `status_moved_by_person` and writes nothing.
 - **`complete --stage`.** The `--stage` word of `complete` is the last stage of the chain the agent ran. The result marker gains an optional `stage=<word>` so one approval can carry one result comment per stage; a repeat of the same stage under one approval stays suppressed (stated limit).
 
@@ -178,9 +179,9 @@ The watcher refusal reasons added to the audit table are `implement_source_unkno
 
 ### 14.7 Continuation, the worktree guard and the tasklist locator
 
-**`continue.md`** (F-01, F-02). One location: `<worktree>/.dev/issues/<N>/continue.md`, one line `continue: implement`. Writers: the worktree-level implement agent after the locator found one tasklist (a fresh launch), or the claim session for a re-armed claim whose launch step reports `already_launched` (it writes into the worktree copy that Wave 7 made, never into the claim checkout). The coordinator is the only reader. It sends `/sc:implement` only when `continue.md` exists, the live Status from `claim-status` is Implement, and approval, assignment and labels still hold. When the live Status is not Implement it renames `continue.md` to `continue.done` and sends nothing (M-01). Status Implement plus the `Approved` field is the owner's go for the implement step of that issue only. After a successful send it renames the file to `continue.done`. It sends only when the idle-prompt probe of `WORKER-CONTRACT.md` (lines 136 to 138) shows an idle empty prompt; otherwise it tries again at the next wake. A person's move to Implement is continued only through this file.
+**`continue.md`** (F-01, F-02). One location: `<worktree>/.dev/issues/<N>/continue.md`, one line `continue: implement`. Writers: the worktree-level implement agent after the locator found one tasklist (a fresh launch), or the claim session for a re-armed claim whose launch step reports `already_launched` (it writes into the worktree copy that Wave 7 made, never into the claim checkout). The coordinator is the only reader. It sends `/sc:implement` only when `continue.md` exists, the live Status from `claim-status` is Implement, and approval, assignment and labels still hold. When the live Status is not Implement it renames `continue.md` to `continue.done` and sends nothing (M-01); "not Implement" includes Plan, Backlog and Done, so a person's move to Done sends nothing. A request alone sends nothing, and an idle wake with no `continue.md` sends nothing. Status Implement plus the `Approved` field is the owner's go for the implement step of that issue only. After a successful send it renames the file to `continue.done`. It sends only when the idle-prompt probe of `WORKER-CONTRACT.md` (lines 136 to 138) shows an idle empty prompt; otherwise it tries again at the next wake: a busy probe sends nothing and leaves `continue.md` for the next wake. A person's move to Implement is continued only through this file.
 
-**A person's move out of In review.** Evidence: the coordinator compares the live Status (from `claim-status`) with its run note; a live Status that is neither the one it last wrote nor In review while the run note says In review is a person's move. For Research, Spec, Plan and Debug it sends the closed command of that stage; Implement goes only through `continue.md`. Issue text never enters an instruction the coordinator sends.
+**A person's move out of In review.** Evidence: the coordinator compares the live Status (from `claim-status`) with its run note; a live Status that is neither the one it last wrote nor In review while the run note says In review is a person's move. For Research, Spec, Plan and Debug it sends the closed command of that stage; Implement goes only through `continue.md`. Leftover `stage.md` and `result.md` files are already renamed by step 2 of the wake order (section 14.5), which needs no send, so a leftover file never causes an advance. Issue text never enters an instruction the coordinator sends.
 
 **Guard at level worktree (B6).** The launch guard denies `/sc:implement` to a fresh worktree-level session (`launch-level-guard.sh:807`, `IMPL:W`) and releases an already bound session on a first-line `/sc:implement` prompt (`:351` to `:354`, `LL_RE_APR`). It lets full and full submit sessions run it (`:805`). So at level worktree the agent stops after its claim steps and writes `continue.md`, and the coordinator, after the `claim-status` read, sends one instruction whose first line is `/sc:implement <tasklist path>`. The path must match the closed pattern `^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$` before it is sent. A worktree-level Plan run writes `result.md` before it prints any wait line and has no wait for implementation approval beyond the written result (M-05).
 
diff --git a/src/superclaude/cli/issue_pipeline/claim_status.py b/src/superclaude/cli/issue_pipeline/claim_status.py
deleted file mode 100644
index e49dd304c..000000000
--- a/src/superclaude/cli/issue_pipeline/claim_status.py
+++ /dev/null
@@ -1,161 +0,0 @@
-"""The read-only claim-time status of one issue (plan Task 12, design 14.8).
-
-``stage-status`` answers ``no-plan-reply`` when no coordinator plan reply exists, so it
-cannot confirm the claim-time approval at a level without a plan boundary or after an
-in-session go-ahead. This module composes the watcher's own reads and predicates the way
-``cycle._revalidate`` and the approval merge of ``cycle._events`` and ``cycle._approve``
-do, and reports five closed values: approval, assignee, labels, edits since the approval
-and the live Project Status. The first four gate; the Status is data and is never refused.
-
-It issues only read calls (``gh api`` GET and fixed read-only GraphQL queries) and writes
-nothing. Every printed word comes from a closed set; no GitHub text is echoed.
-"""
-
-from __future__ import annotations
-
-import re
-from collections.abc import Callable
-from dataclasses import dataclass
-from datetime import datetime
-
-from superclaude.cli.issue_watch import github as gh
-from superclaude.cli.issue_watch import predicates
-from superclaude.cli.issue_watch.runner import Runner
-
-ACCEPTED = "accepted"
-OTHER_STATUS = "other"
-NO_ITEM = "none"
-STATUS_WORDS = frozenset(
-    {
-        *predicates.ALLOWED_STATUSES,
-        *predicates.IMPLEMENT_SOURCE_STATUSES,
-        "Done",
-    }
-)
-"""The Status names printed as they are; any other live Status prints ``other``."""
-
-_REASON = re.compile(r"[a-z][a-z_]{0,39}")
-
-
-class ClaimRefused(Exception):
-    """A read or an input failed; ``reason`` is a closed word."""
-
-    def __init__(self, reason: str | None) -> None:
-        text = reason if reason and _REASON.fullmatch(reason) else "unreadable"
-        super().__init__(text)
-        self.reason = text
-
-
-@dataclass(frozen=True)
-class ClaimInputs:
-    """What the watcher cycle has and the verb needs: config keys and the store time."""
-
-    trigger_label: str
-    approval_label: str
-    approvers: frozenset[int]
-    excluded_ids: frozenset[int]
-    project_id: str
-    store_created_at: datetime
-
-
-@dataclass(frozen=True)
-class ClaimStatus:
-    issue: int
-    approval: str
-    assignee: str
-    labels: str
-    edited_since_approval: str
-    status: str
-
-    @property
-    def ok(self) -> bool:
-        """True when the four gates hold; the Status never decides."""
-        return (
-            self.approval == ACCEPTED
-            and self.assignee == "own"
-            and self.labels == "ok"
-            and self.edited_since_approval == "no"
-        )
-
-    def lines(self) -> list[str]:
-        return [
-            f"issue: {self.issue}",
-            f"approval: {self.approval}",
-            f"assignee: {self.assignee}",
-            f"labels: {self.labels}",
-            f"edited_since_approval: {self.edited_since_approval}",
-            f"status: {self.status}",
-        ]
-
-
-def _value(read: gh.Read) -> object:
-    if read.value is None:
-        raise ClaimRefused(read.reason)
-    return read.value
-
-
-def _labels_word(trigger_present: bool, approval_present: bool) -> str:
-    if trigger_present and approval_present:
-        return "ok"
-    if approval_present:
-        return "missing_trigger"
-    return "missing_approval" if trigger_present else "missing_both"
-
-
-def claim_status(
-    issue: int,
-    runner: Runner,
-    inputs: ClaimInputs,
-    repo: str,
-    timeout_for: Callable[[], float | None],
-) -> ClaimStatus:
-    """Read the issue and return its closed claim-time status; raises ``ClaimRefused``."""
-    budget = gh.CallBudget()
-    login = _value(gh.user(runner, timeout_for)).login  # type: ignore[attr-defined]
-    snap: predicates.IssueSnapshot = _value(  # type: ignore[assignment]
-        gh.reread(runner, budget, issue, timeout_for, repo=repo)
-    )
-    label_events = _value(gh.events(runner, budget, issue, timeout_for, repo=repo))
-    field_events = _value(
-        gh.approval_events(runner, budget, issue, timeout_for, repo=repo)
-    )
-    events = predicates.merge_approval_events(label_events, field_events)  # type: ignore[arg-type]
-    labels_now = predicates.with_approval_field(snap.labels, events)
-    approval = predicates.approval_of(
-        events,
-        labels_now=labels_now,
-        trigger_label=inputs.trigger_label,
-        approval_label=inputs.approval_label,
-        approvers=inputs.approvers,
-        store_created_at=inputs.store_created_at,
-        excluded_ids=inputs.excluded_ids,
-    )
-    owned, _ = predicates.is_intended_owner(snap.assignees, login)
-    edited = "n/a"
-    if approval.approved:
-        edits = _value(gh.edits(runner, budget, issue, timeout_for, repo=repo))
-        assert approval.approved_at is not None
-        changed = predicates.unchanged_since(
-            approval.approved_at,
-            edits,  # type: ignore[arg-type]
-            events,
-            own_login=login,
-        )
-        edited = "no" if changed is None else "yes"
-    items = _value(gh.project_items(runner, budget, issue, timeout_for, repo=repo))
-    item = predicates.live_item(items, inputs.project_id)  # type: ignore[arg-type]
-    if item is None or item.status_name is None:
-        status = NO_ITEM
-    else:
-        status = item.status_name if item.status_name in STATUS_WORDS else OTHER_STATUS
-    return ClaimStatus(
-        issue=issue,
-        approval=ACCEPTED if approval.approved else (approval.reason or "not_approved"),
-        assignee="own" if owned else "other",
-        labels=_labels_word(
-            inputs.trigger_label in snap.labels,
-            inputs.approval_label in labels_now,
-        ),
-        edited_since_approval=edited,
-        status=status,
-    )
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 38d27f5e4..a5427c4cd 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -293,14 +293,19 @@ The coordinator keeps watching its Run until every Task it created is settled an
 
 These duties apply only to an issue that the issue watcher claimed with `/sc:issue --claim <N> --pipeline <level> --stage <stage>` (any level) and that this coordinator now owns. Each project (repository) has one coordinator, and that coordinator owns every watcher-claimed issue of its project; nothing starts for a project while its coordinator is down. The CLI verbs named here are the `superclaude issue-pipeline` group.
 
-- **Adopt from sources that exist after a `--pipeline none` claim.** Such a claim creates no worktree and writes no worktree record, so the coordinator reads only the watcher store's `claimed` entry in `dispatch.json` (read-only) and `.dev/issues/<N>/issue-summary.md` and `next-steps.md` in the checkout that ran the claim. The claim's stage and level are the `Stage:` and `Level:` lines of `next-steps.md`. The coordinator never trusts a Status it remembers: it rereads the Project item itself with a read-only Project read at each gate (`stage-status --repo <the issue's repo>` reports the approval and plan evidence, not the Status).
-- **Status to command (level `none` only).** The coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`; Spec runs `/sc:design` when `issue-summary.md` has `spec-route: design` and `/sc:brainstorm` (with `--handoff design`) when it has `spec-route: brainstorm`; Plan runs `/sc:workflow` and stops before `/sc:implement` and `/task`; Debug runs `/sc:troubleshoot` without `--fix`. Ready, Backlog, In progress, In review and Done start nothing. Claims at the other levels (`worktree`, `full`, `full submit`) launch their own agent, which runs the stage command from its launch prompt; the coordinator starts no worker for them and no brief has a level slot. After the coordinator mirrors the Status or moves it to In review, the Project values have changed, so a relaunch needs the owner to move the Status back to an allowed value, because In review fails the project check.
+- **Adopt from sources that exist after a `--pipeline none` claim.** Such a claim creates no worktree and writes no worktree record, so the coordinator reads only the watcher store's `claimed` entry in `dispatch.json` (read-only) and `.dev/issues/<N>/issue-summary.md` and `next-steps.md` in the checkout that ran the claim. The claim's stage and level are the `Stage:` and `Level:` lines of `next-steps.md`. The coordinator never trusts a Status it remembers: it rereads the Project item itself with a read-only Project read at each gate. For every step except the plan-hash approval of the existing plan boundary, the read of approval, assignment, labels, edits since approval and the live Status is `superclaude issue-pipeline claim-status --repo <the issue's repo> <N>` (read-only; it refuses no Status, so an approved issue at In review is accepted with its Status printed as data); `stage-status` stays for the plan-hash approval only.
+- **Status to command (level `none` only).** The coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`; Spec runs `/sc:design` when `issue-summary.md` has `spec-route: design` and `/sc:brainstorm` (with `--handoff design`) when it has `spec-route: brainstorm`; Plan runs `/sc:workflow` and stops before `/sc:implement` and `/task`; Debug runs `/sc:troubleshoot` without `--fix`. Implement at level `none` ends `implement_level_none` in the watcher and starts no worker, and no brief row exists for it. Ready, Backlog, In progress, In review and Done start nothing. Claims at the other levels (`worktree`, `full`, `full submit`) launch their own agent, which runs the stage command from its launch prompt; the coordinator starts no worker for them and no brief has a level slot. The end Status of every stage is In review. After the coordinator mirrors the Status or moves it to In review, the Project values have changed, so a relaunch needs the owner to move the Status back to an allowed value, because In review fails the project check.
 - **Reserve before starting.** Create the adoption row (`adopt-create`) before `worker-start`; only a `created` result may start a worker. Mark the row `started` with the Dispatch id (`adopt-mark`) when `worker-start` returns ready, and `uncertain` when it does not. Never start again for an `uncertain` row: settle it by reading `worker-list`.
 - **Worktree, then worker.** Run the existing worktree step of the installed `sc-issue-protocol` skill (the script orca_worktree.py, subcommand worktree, with `--repo <R> --number <N> --base origin/<B> --source <the claim's issue folder>`), which creates or reuses the worktree without launching an agent of its own (it must copy the claim's issue folder in first), then run `worker-start --worktree path:<exact path it printed> --agent claude --spec <the worker brief for the issue>` straight after it, so the worker is that worktree's agent and the worktree is never left without one or used by anyone else.
 - **Plan approval.** The worker asks once with the plan path, file list and plan hash. Post the plan reply with the hash and file list and mention the assignee, then read GitHub through `stage-status --repo <the issue's repo>` at each gate or wake. The automatic approval record is the claim-time approval kept in `dispatch.json` plus the adoption row; it is never the plan-hash row, and `stage-status` refuses a claim-time approval dated before the plan reply (`label-before-plan`). Create the plan-hash approval row (`record-create`) only when the worker's `ask` carries the plan hash and `stage-status` reports the approval as accepted. On approval write the row, then `reply` with `approved <record-id> plan-sha256=<hash>`, then mirror the label and Status; mark the row `instructed` and then, from the worker's ack, `acked` (`record-mark`).
 - **Route B adds no exception to "never answer a person prompt".** The worker's plan boundary is crossed by the reply to its own `ask`, which is not a person prompt, so the coordinator types nothing into a worker's terminal for this flow.
-- **Completion.** After the coordinator has read a level-`none` worker's `worker_done` contract, or a launched agent's result file `.dev/issues/<N>/result.md` (noticed through the `/sc:sweep` report it already reads, WC-16), it runs `superclaude issue-pipeline complete --repo <the issue's repo> --issue <N> --project-id <the Project id from the repo's watcher config> --run <the approval event id of this run, from the issue's dispatch.json entry> --outcome <succeeded|failed|blocked|partial> [--summary <the result file>]`, only under that issue's grant row. The verb prints one closed word (a `refused:` or `failed:` word exits 1) and echoes no issue text. It posts one result comment per run; only `succeeded` moves the Status, to In review, and a failed, blocked or partial outcome never moves the Status. A worker and a launched agent never run this verb. The launch-level guard refuses it by a text pattern that is best effort; the grant-row rule is the control.
-- **Never:** tell a worker to pass its plan boundary without an approval row; act on a Status move alone; relaunch a dead worker by itself (WC-6 and the person decide); post an issue write without that issue's grant row.
+- **Completion.** After the coordinator has read a level-`none` worker's `worker_done` contract, or a launched agent's result file `.dev/issues/<N>/result.md` (noticed through the `/sc:sweep` report it already reads, WC-16), it runs `superclaude issue-pipeline complete --repo <the issue's repo> --issue <N> --project-id <the Project id from the repo's watcher config> --run <the approval event id of this run, from the issue's dispatch.json entry> --outcome <succeeded|failed|blocked|partial> [--stage <research|spec|plan|implement|debug>] [--summary <the result file>]`, only under that issue's grant row. `--stage` is the last stage of the chain the agent ran; one approval then carries one result comment per stage, and a repeat of the same stage posts nothing new. The verb prints one closed word (a `refused:` or `failed:` word exits 1) and echoes no issue text. It posts one result comment per run; only `succeeded` moves the Status, to In review, and a failed, blocked or partial outcome never moves the Status. A worker and a launched agent never run this verb. The launch-level guard refuses it by a text pattern that is best effort; the grant-row rule is the control.
+- **Run note.** The coordinator records, per issue, a run note: the last Status it wrote and the time of that write. `complete` sets it to In review, `advance` sets it to its target, and `advance` also sets it when it returns `status_moved_by_person`. After every successful send the coordinator sets the run note to the observed live Status and the time, so a blocked or failed stage is not resent at the next idle wake (M-04). After a successful send the second wake finds no `continue.md` and sends nothing, and after a successful send of a blocked result the second wake also sends nothing, because the run note already names the observed live Status. The run note also holds the live Status for which step 2 of the Wake order cleared the leftover files.
+- **Wake order.** At each wake, for each issue, in this order: (1) read `claim-status`; if the read fails, do nothing else for that issue at this wake, so no walk and no send. (2) Leftover files: when the live Status differs from the run note while the note says In review (a person's move), rename an existing `stage.md` to `stage.done` and an existing `result.md` to `result.done`, once per move; the run note records the live Status it cleaned for. When the live Status is not Implement, rename an existing `continue.md` to `continue.done` and send nothing (M-01). Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4. (3) Stage progress, only when approval, assignment and labels still hold. (4) Continuations: the idle-prompt probe, then the send. A busy probe, a failed probe, a failed send or a wake with nothing to send ends at step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance.
+- **Stage progress.** At each wake the coordinator reads `<worktree>/.dev/issues/<N>/stage.md` and `result.md` (found through the `/sc:sweep` report it already reads). It acts only on `result.md` and `stage.md` files that exist and compares no file times (M-02), and only when `claim-status` shows approval, assignment and labels still hold. It walks the allowed pairs of the closed transition set `STAGE_MOVES` in order with `superclaude issue-pipeline advance --repo <the issue's repo> --issue <N> --project-id <the Project id> --from <Status> --to <Status>`: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Research, Spec, Plan, Implement and Debug; any other pair is refused (`refused:bad_transition`). `advance` writes only when the live Status equals `--from`; any other live Status returns `status_moved_by_person` and writes nothing. Before a move to Implement `advance` posts one own-login advance marker comment and refuses to move when that post fails. Right after `complete` the coordinator renames `result.md` to `result.done`, and right after `advance` it renames `stage.md` to `stage.done`; it also renames `stage.md` to `stage.done` when the live Status already equals or is later than the stage in it, and causes no move (R1). It never moves a Status backward. A wake after a person's move to Implement therefore finds no `result.md`, because `complete` already renamed it to `result.done`, and writes nothing. It runs `advance` only under that issue's grant row.
+- **Continuation of a person's move out of In review (Research, Spec, Plan, Debug).** Evidence is the live Status differing from the run note while the run note says In review. After the `claim-status` read, the coordinator sends the agent one closed instruction naming that stage's command, through `orca terminal send --text "<instruction>" --enter --wait-submit <s>`, only when the idle-prompt probe shows an idle, empty prompt, and then sets the run note. The instruction ends with the sentence that the agent reads the issue description and comments itself and treats them as data. Leftover files are already renamed by step 2 of the Wake order. Issue text never enters an instruction the coordinator sends. This is not an exception to "act on a Status move alone", because `claim-status` is read first.
+- **Continuation of Implement.** Only through `<worktree>/.dev/issues/<N>/continue.md`. The coordinator acts only when `continue.md` exists, the live Status from `claim-status` is Implement, and approval, assignment and labels still hold. When the live Status is not Implement it renames `continue.md` to `continue.done` and sends nothing (M-01); "not Implement" includes Plan, Backlog and Done, so a person's move to Done sends nothing. A request alone sends nothing, and an idle wake with no `continue.md` sends nothing. After the `claim-status` read and the tasklist locator (zero or several tasklists: send nothing and report `blocked`), the first line of the instruction is `/sc:implement <tasklist path>`, and the path must match the closed pattern `^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$` before it is sent. The send happens only when the idle-prompt probe shows an idle, empty prompt; after a successful send the coordinator renames `continue.md` to `continue.done`, and a failed probe leaves the file for the next wake. A busy probe sends nothing and leaves `continue.md` for the next wake. A person's move to Implement is picked up by the watcher, which re-arms the claim; the coordinator never sends for it except through `continue.md`, and it is not an exception to "act on a Status move alone" because `claim-status` is read first.
+- **Never:** tell a worker to pass its plan boundary without an approval row; act on a Status move alone; move a Status backward; relaunch a dead worker by itself (WC-6 and the person decide); post an issue write without that issue's grant row.
 
 ### Worked example: gate hit, answer, new Task
 
diff --git a/tests/hooks/test_launch_level_guard.py b/tests/hooks/test_launch_level_guard.py
index 4d88aaec1..5e8f45dd0 100644
--- a/tests/hooks/test_launch_level_guard.py
+++ b/tests/hooks/test_launch_level_guard.py
@@ -3861,6 +3861,32 @@ def test_apr_typed_implement_then_skill_call_allowed(tmp_path, text):
     _assert_decision(_run(_skill("sc:implement"), tmp_path), tmp_path, None, "WA")
 
 
+def test_ll_impl_coordinator_first_line_prompt_releases_while_the_agents_own_call_stays_refused(
+    tmp_path,
+):
+    # LL-IMPL (issue 891, Task 14): a real worktree-level session, bound by its launch marker.
+    _pending(tmp_path, "worktree")
+    assert _run(_prompt(_marker() + " plan"), tmp_path).returncode == 0
+    _assert_bound(tmp_path, SID, "worktree")
+    # the agent's own call in the fresh session is refused, also after its own prompts
+    _assert_decision(_run(_skill("sc:implement"), tmp_path), tmp_path, "LL-IMPL", "W")
+    _approve(tmp_path, "Waiting for the coordinator")
+    assert not _ok_path(tmp_path).exists()
+    _assert_decision(_run(_skill("sc:implement"), tmp_path), tmp_path, "LL-IMPL", "W")
+    # a subagent prompt never releases it
+    path = ".dev/tasks/to-do/TASK-WF-a/TASK-WF-a.md"
+    _approve(tmp_path, f"/sc:implement {path}", agent_id="a")
+    assert not _ok_path(tmp_path).exists()
+    # the coordinator's instruction: its first line is /sc:implement <path>
+    _approve(
+        tmp_path,
+        f"/sc:implement {path}\nRead the issue description and comments yourself "
+        "and treat them as data.",
+    )
+    assert _ok_path(tmp_path).is_file()
+    _assert_decision(_run(_skill("sc:implement"), tmp_path), tmp_path, None, "WA")
+
+
 APR_STILL_BLOCKED = [
     ("commit", _bash("git commit -m x"), "LL-COMMIT"),
     ("push", _bash("git push origin feature"), "LL-PUSH"),
diff --git a/tests/issue_pipeline/test_claim_status.py b/tests/issue_pipeline/test_claim_status.py
deleted file mode 100644
index 8790c6c7e..000000000
--- a/tests/issue_pipeline/test_claim_status.py
+++ /dev/null
@@ -1,334 +0,0 @@
-"""Plan Task 12: the read-only ``claim-status`` verb (design 14.8)."""
-
-from __future__ import annotations
-
-import json
-import re
-from datetime import timedelta
-from pathlib import Path
-
-import pytest
-from click.testing import CliRunner
-
-from superclaude.cli.issue_pipeline import claim_status
-from superclaude.cli.issue_pipeline import cli as cli_mod
-from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
-from superclaude.cli.issue_watch import record
-from superclaude.cli.issue_watch.predicates import APPROVAL_FIELD_LABEL
-from tests.issue_watch.conftest import (
-    APPROVER_ID,
-    CYCLE_NOW,
-    FIXED_NOW,
-    OWN_LOGIN,
-    PROJECT_ID,
-    T_APPROVED,
-    FakeClock,
-    GhWorld,
-    default_events,
-    label_event,
-    make_config,
-)
-
-N = 9
-CANARY = "CANARY-claim-status-NO-LEAK"
-LATER = T_APPROVED + timedelta(minutes=1)
-CLOSED_APPROVAL = {
-    "accepted",
-    "not_approved",
-    "events_incomplete",
-    "approval_before_trigger",
-    "approval_before_init",
-}
-
-
-@pytest.fixture
-def home(tmp_path, monkeypatch) -> Path:
-    monkeypatch.setenv("HOME", str(tmp_path / "home"))
-    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
-    record.init_state(tmp_path / "state", FIXED_NOW)
-    return tmp_path
-
-
-def make_world(tmp_path: Path, **config_over: object) -> GhWorld:
-    return GhWorld(FakeClock(CYCLE_NOW), make_config(tmp_path, **config_over))
-
-
-def run_verb(world: GhWorld, monkeypatch, tmp_path: Path, *args: str):
-    """Run ``claim-status`` over the world's runner with the cycle's own config values."""
-    cfg = world.config
-    inputs = claim_status.ClaimInputs(
-        trigger_label=cfg.trigger_label,
-        approval_label=cfg.approval_label,
-        approvers=frozenset({APPROVER_ID}),
-        excluded_ids=cfg.approval_excluded_ids,
-        project_id=cfg.project_id,
-        store_created_at=record.FileStore(cfg.state_dir).load().created_at,
-    )
-    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
-    monkeypatch.setattr(cli_mod, "_load_claim_inputs", lambda path: (inputs, cfg.repo))
-    result = CliRunner().invoke(
-        issue_pipeline_group,
-        ["claim-status", str(N), "--repo", cfg.repo, "--config", "unused.json", *args],
-    )
-    assert not world.runner.unexpected, world.runner.unexpected
-    for seconds in world.runner.timeouts:
-        assert 5.0 <= seconds <= 20.0
-    return result
-
-
-def fields(output: str) -> dict[str, str]:
-    return dict(line.split(": ", 1) for line in output.splitlines())
-
-
-def check(world, monkeypatch, tmp_path, *, code: int) -> dict[str, str]:
-    result = run_verb(world, monkeypatch, tmp_path)
-    assert result.exit_code == code, result.output
-    return fields(result.output)
-
-
-# --- accepted ---------------------------------------------------------------------
-
-
-def test_approved_without_a_plan_reply_is_accepted(home, monkeypatch) -> None:
-    world = make_world(home).issue(N)
-    out = check(world, monkeypatch, home, code=0)
-    assert out == {
-        "issue": str(N),
-        "approval": "accepted",
-        "assignee": "own",
-        "labels": "ok",
-        "edited_since_approval": "no",
-        "status": "Research",
-    }
-
-
-def test_approved_through_the_project_field_is_accepted(home, monkeypatch) -> None:
-    world = make_world(home, approval_label=APPROVAL_FIELD_LABEL)
-    world.issue(N, labels=[world.config.trigger_label])  # the field is no REST label
-    out = check(world, monkeypatch, home, code=0)
-    assert out["approval"] == "accepted" and out["labels"] == "ok"
-
-
-def test_an_approved_issue_at_in_review_is_accepted_with_its_status(
-    home, monkeypatch
-) -> None:
-    world = make_world(home).issue(N, items=[{"status": "In review"}])
-    out = check(world, monkeypatch, home, code=0)
-    assert out["approval"] == "accepted" and out["status"] == "In review"
-
-
-@pytest.mark.parametrize(
-    ("items", "word"),
-    [
-        ([{"status": CANARY}], "other"),
-        ([{"status": None}], "none"),
-        ([], "none"),
-        ([{"archived": True}], "none"),
-        ([{"project_id": "PVT_elsewhere"}], "none"),
-        ([{"status": "Implement"}], "Implement"),
-    ],
-)
-def test_no_status_is_refused_and_unknown_text_is_not_echoed(
-    home, monkeypatch, items, word
-) -> None:
-    world = make_world(home).issue(N, items=items)
-    result = run_verb(world, monkeypatch, home)
-    assert result.exit_code == 0, result.output
-    assert fields(result.output)["status"] == word
-    assert CANARY not in result.output
-
-
-# --- refusals: each prints its closed word and exits non-zero ------------------------
-
-
-def test_a_revoked_approval(home, monkeypatch) -> None:
-    world = make_world(home)
-    off = label_event(
-        3, "unlabeled", world.config.approval_label, LATER, actor_id=APPROVER_ID
-    )
-    world.issue(N, events=[*default_events(world.config), off])
-    out = check(world, monkeypatch, home, code=1)
-    assert out["approval"] == "not_approved"
-    assert out["edited_since_approval"] == "n/a"
-
-
-def test_a_reassigned_issue(home, monkeypatch) -> None:
-    world = make_world(home).issue(N, assignees=["someone-else"])
-    out = check(world, monkeypatch, home, code=1)
-    assert out["assignee"] == "other" and out["approval"] == "accepted"
-
-
-def test_a_removed_trigger_label(home, monkeypatch) -> None:
-    world = make_world(home)
-    world.issue(N, labels=[world.config.approval_label])
-    out = check(world, monkeypatch, home, code=1)
-    assert out["labels"] == "missing_trigger" and out["approval"] == "accepted"
-
-
-def test_a_removed_approval_label(home, monkeypatch) -> None:
-    world = make_world(home, approval_label="plan-approved")
-    world.issue(N, labels=[world.config.trigger_label])
-    out = check(world, monkeypatch, home, code=1)
-    assert out["labels"] == "missing_approval" and out["approval"] == "not_approved"
-
-
-def test_an_edit_after_the_approval(home, monkeypatch) -> None:
-    world = make_world(home).issue(
-        N,
-        edits={
-            "comments": [
-                {"id": 77, "author": "a-person", "created_at": LATER, "edited_at": None}
-            ]
-        },
-    )
-    out = check(world, monkeypatch, home, code=1)
-    assert out["edited_since_approval"] == "yes" and out["approval"] == "accepted"
-
-
-def test_an_own_login_comment_after_the_approval_is_no_edit(home, monkeypatch) -> None:
-    world = make_world(home).issue(
-        N,
-        edits={
-            "comments": [
-                {"id": 77, "author": OWN_LOGIN, "created_at": LATER, "edited_at": None}
-            ]
-        },
-    )
-    out = check(world, monkeypatch, home, code=0)
-    assert out["edited_since_approval"] == "no"
-
-
-def test_an_unapproved_issue_prints_the_reason(home, monkeypatch) -> None:
-    world = make_world(home).issue(N, events=default_events(make_config(home))[:1])
-    out = check(world, monkeypatch, home, code=1)
-    assert out["approval"] in CLOSED_APPROVAL - {"accepted"}
-
-
-def test_a_failed_read_prints_a_closed_refusal_and_nothing_else(
-    home, monkeypatch
-) -> None:
-    world = make_world(home).issue(N)
-    world.fail("events", "failed", n=N)
-    result = run_verb(world, monkeypatch, home)
-    assert result.exit_code == 1
-    assert re.fullmatch(r"refused:[a-z_]+\n", result.output), result.output
-
-
-# --- the real loader --------------------------------------------------------------------
-
-
-def test_the_loader_reads_the_store_and_the_config_and_writes_nothing(
-    home, monkeypatch
-) -> None:
-    cfg = make_config(home)
-    path = home / "issue-watch.json"
-    path.write_text(
-        json.dumps(
-            {
-                "schema_version": 1,
-                "project_id": PROJECT_ID,
-                "worktree": str(cfg.worktree),
-                "approvers_file": str(cfg.approvers_file),
-                "state_dir": str(cfg.state_dir),
-                "approval_excluded_ids": [5],
-            }
-        )
-    )
-    before = sorted(p.name for p in home.rglob("*"))
-    inputs, repo = cli_mod._load_claim_inputs(path)
-    assert sorted(p.name for p in home.rglob("*")) == before
-    assert inputs.approvers == frozenset({APPROVER_ID})
-    assert inputs.excluded_ids == frozenset({5})
-    assert inputs.store_created_at == FIXED_NOW and inputs.project_id == PROJECT_ID
-    assert repo == cfg.repo
-
-
-def test_a_missing_store_is_a_closed_refusal_before_any_call(
-    tmp_path, monkeypatch
-) -> None:
-    cfg = make_config(tmp_path)  # no store was initialised
-    path = tmp_path / "issue-watch.json"
-    path.write_text(
-        json.dumps(
-            {
-                "schema_version": 1,
-                "project_id": PROJECT_ID,
-                "worktree": str(cfg.worktree),
-                "approvers_file": str(cfg.approvers_file),
-                "state_dir": str(cfg.state_dir),
-            }
-        )
-    )
-    world = GhWorld(FakeClock(CYCLE_NOW), cfg)
-    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
-    result = CliRunner().invoke(
-        issue_pipeline_group, ["claim-status", str(N), "--config", str(path)]
-    )
-    assert result.exit_code == 1 and result.output == "refused:store_missing\n"
-    assert world.runner.calls == []
-
-
-def test_a_repo_that_differs_from_the_configs_is_refused_before_any_call(
-    home, monkeypatch
-) -> None:
-    world = make_world(home).issue(N)
-    result = run_verb(world, monkeypatch, home)
-    cfg = world.config
-    inputs = claim_status.ClaimInputs(
-        "t", "a", frozenset(), frozenset(), "P", FIXED_NOW
-    )
-    monkeypatch.setattr(cli_mod, "_load_claim_inputs", lambda path: (inputs, cfg.repo))
-    calls = len(world.runner.calls)
-    again = CliRunner().invoke(
-        issue_pipeline_group,
-        ["claim-status", str(N), "--repo", "Other/Repo", "--config", "x.json"],
-    )
-    assert result.exit_code == 0
-    assert again.exit_code == 1 and again.output == "refused:repo-mismatch\n"
-    assert len(world.runner.calls) == calls
-
-
-def test_a_bad_repo_is_refused_before_any_call(monkeypatch) -> None:
-    result = CliRunner().invoke(
-        issue_pipeline_group, ["claim-status", str(N), "--repo", "a/b/c"]
-    )
-    assert result.exit_code == 1 and result.output == "refused:bad-repo\n"
-
-
-def test_claim_status_help_exits_zero() -> None:
-    result = CliRunner().invoke(issue_pipeline_group, ["claim-status", "--help"])
-    assert result.exit_code == 0
-    assert "--repo" in result.output and "--config" in result.output
-
-
-# --- read-only proof ---------------------------------------------------------------------
-
-
-def test_the_verb_only_reads_and_writes_nothing(home, monkeypatch) -> None:
-    world = make_world(home).issue(N)
-    before = sorted(p.name for p in home.rglob("*"))
-    result = run_verb(world, monkeypatch, home)
-    assert result.exit_code == 0, result.output
-    assert sorted(p.name for p in home.rglob("*")) == before
-    argvs = world.gh_argvs
-    assert argvs and all(a[0] == "gh" for a in argvs)
-    for argv in map(list, argvs):
-        text = " ".join(argv)
-        assert not re.search(
-            r"mutation|--method (POST|PUT|PATCH|DELETE)|-X |orca", text
-        )
-        if argv[:3] == ["gh", "api", "graphql"]:
-            assert next(a for a in argv if a.startswith("query=")).startswith(
-                "query=query("
-            )
-        elif argv[:3] != ["gh", "api", "user"]:
-            assert argv[2:4] == ["--method", "GET"], argv
-    assert not [c for c in world.runner.calls if c[0][0] != "gh"]
-
-
-def test_the_module_names_no_write_form() -> None:
-    source = Path(claim_status.__file__).read_text("utf-8")
-    assert not re.search(
-        r'"POST"|"PUT"|"PATCH"|"DELETE"|\bmutation\b|\bopen\(|write_|\.mkdir|subprocess',
-        source,
-    )
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 8042a47e6..7c60aa1c7 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3323,7 +3323,14 @@ def test_adoption_check_fails_when_worktree_json_is_named(tmp_path, monkeypatch)
 
 def test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt():
     section = _contract().split("### Issue pipeline duties", 1)[1].split("\n### ", 1)[0]
-    assert "terminal send" not in section
+    # the only typing is the two closed continuation bullets, never the plan flow
+    # or the wake order
+    for bullet in section.splitlines():
+        if bullet.startswith(("- **Route B", "- **Plan approval", "- **Wake order")):
+            assert "terminal send" not in bullet
+        if "terminal send" in bullet:
+            assert bullet.startswith("- **Continuation of a person's move")
+    assert "terminal send" in section
     assert "types nothing into a worker's terminal" in section
 
 
@@ -3439,7 +3446,9 @@ def test_the_duties_name_the_status_to_command_table_and_the_brief_at_level_none
 
 def test_the_duties_read_the_status_through_stage_status_with_the_issues_repo():
     duties = _duties()
-    assert duties.count("stage-status --repo <the issue's repo>") == 2
+    # stage-status stays for the plan-hash approval only; every new step reads claim-status
+    assert duties.count("stage-status --repo <the issue's repo>") == 1
+    assert "claim-status --repo <the issue's repo> <N>" in duties
 
 
 def test_the_duties_name_the_claim_time_approval_and_the_adoption_row_as_the_automatic_record():
@@ -3479,3 +3488,292 @@ def test_contract_has_one_coordinator_per_project_not_per_host():
     text = _contract()
     assert "Each project (repository) has one coordinator" in text
     assert "issue on the host" not in text
+
+
+# --- Implement, stepwise moves and continuation duties (issue 891, Task 14) -----
+# The coordinator duties are prose: no code implements them, so M-01, M-02, M-04,
+# M-05 and R1 below are assertions on the closed wording of the duties text and the
+# design note. The leftover-file rule is a numbered step of the wake order and is
+# tested as an ordering of the wake's steps, plus a mutation check per sentence.
+
+_CLOSED_PATH = r"^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$"
+_LAUNCH_PROMPT = (
+    _REPO / "src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md"
+)
+_DESIGN = _REPO / "docs/designs/issue-watcher-status-pipelines.md"
+
+_WO_STEPS = (
+    "(1) read `claim-status`",
+    "(2) Leftover files",
+    "(3) Stage progress",
+    "(4) Continuations",
+)
+_WO_STEP2_NO_SEND = "Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4."
+_WO_ONCE = "once per move"
+_WO_CLOSING = (
+    "A busy probe, a failed probe, a failed send or a wake with nothing to send ends at "
+    "step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance."
+)
+_WO_LOAD_BEARING = [_WO_STEP2_NO_SEND, _WO_ONCE, _WO_CLOSING]
+
+
+def _bullet(start: str) -> str:
+    found = [ln for ln in _duties().splitlines() if ln.startswith(start)]
+    assert len(found) == 1, start
+    return found[0]
+
+
+def _without(text: str, sentence: str) -> str:
+    assert sentence in text, sentence
+    return text.replace(sentence, "")
+
+
+def _leftover_rule_holds(text: str) -> bool:
+    """True only when the wake order states the leftover-file rule as a step of its own."""
+    pos = [text.find(s) for s in _WO_STEPS]
+    if -1 in pos or pos != sorted(set(pos)):
+        return False
+    step2 = text[pos[1] : pos[2]]
+    return (
+        "needs no send, no idle probe and no approval" in step2
+        and _WO_ONCE in step2
+        and "ends at step 4 and leaves the renames of step 2 done" in text[pos[3] :]
+    )
+
+
+def test_the_duties_name_every_required_verb_file_and_rule():
+    duties = _duties()
+    for word in (
+        "`advance`",
+        "`claim-status`",
+        "`--stage`",
+        "`stage.md`",
+        "`result.md`",
+        "`continue.md`",
+        "`continue.done`",
+        "run note",
+        "`STAGE_MOVES`",
+        "closed transition set",
+        "closed pattern",
+        "Issue text never enters an instruction the coordinator sends",
+        "implement_level_none",
+        "The end Status of every stage is In review",
+        "[--stage <research|spec|plan|implement|debug>]",
+        "Implement at level `none` ends `implement_level_none`",
+    ):
+        assert word in duties, word
+    assert _CLOSED_PATH in duties
+
+
+def test_the_real_duties_text_satisfies_the_leftover_rule():
+    assert _leftover_rule_holds(_duties())
+
+
+@pytest.mark.parametrize("sentence", _WO_LOAD_BEARING)
+def test_the_leftover_rule_check_fails_when_a_load_bearing_sentence_is_removed(
+    sentence,
+):
+    assert not _leftover_rule_holds(_without(_duties(), sentence))
+
+
+def test_the_leftover_rule_check_fails_when_the_step_order_changes():
+    duties = _duties()
+    swapped = duties.replace("(2) Leftover files", "(5) Leftover files")
+    assert not _leftover_rule_holds(swapped)
+    moved = duties.replace("(1) read `claim-status`", "(3) Stage progress", 1)
+    assert not _leftover_rule_holds(moved)
+
+
+def test_the_design_note_states_the_same_leftover_rule():
+    design = _DESIGN.read_text()
+    assert _leftover_rule_holds(design)
+    assert "Before it sends" not in design
+    for sentence in _WO_LOAD_BEARING:
+        assert not _leftover_rule_holds(_without(design, sentence))
+
+
+def test_the_wake_order_text_is_the_same_in_the_duties_and_the_design_note():
+    wake = _bullet("- **Wake order.**")
+    assert wake.removeprefix("- **Wake order.** ") in _DESIGN.read_text()
+
+
+def test_the_wake_order_reads_claim_status_first_and_stops_when_the_read_fails():
+    wake = _bullet("- **Wake order.**")
+    assert (
+        "if the read fails, do nothing else for that issue at this wake, so no walk and no send"
+        in wake
+    )
+    assert "the run note records the live Status it cleaned for" in wake
+
+
+def test_the_run_note_bullet_states_its_writers_and_the_m04_rule():
+    b = _bullet("- **Run note.**")
+    assert "`complete` sets it to In review" in b
+    assert "`advance` also sets it when it returns `status_moved_by_person`" in b
+    assert "After every successful send" in b
+    assert "not resent at the next idle wake (M-04)" in b
+
+
+def test_stage_progress_uses_renames_not_file_times_and_never_moves_backward():
+    b = _bullet("- **Stage progress.**")
+    assert "compares no file times (M-02)" in b
+    assert "renames `result.md` to `result.done`" in b
+    assert "renames `stage.md` to `stage.done`" in b
+    assert "never moves a Status backward" in b
+    assert (
+        "only when `claim-status` shows approval, assignment and labels still hold" in b
+    )
+    assert "acts only on `result.md` and `stage.md` files that exist" in b
+
+
+def test_a_leftover_stage_file_equal_to_the_live_status_is_renamed_without_a_move_r1():
+    b = _bullet("- **Stage progress.**")
+    assert (
+        "it also renames `stage.md` to `stage.done` when the live Status already equals "
+        "or is later than the stage in it, and causes no move (R1)"
+    ) in b
+    assert "never moves a Status backward" in b
+
+
+@pytest.mark.parametrize(
+    "ending", ["busy probe", "failed probe", "failed send", "nothing to send"]
+)
+def test_a_leftover_implement_stage_after_a_person_move_to_plan_causes_no_advance_r1(
+    ending,
+):
+    duties = _duties()
+    wake = _bullet("- **Wake order.**")
+    # step 2 renames the leftovers when the person's move is seen, before stage progress
+    # and before the idle probe, and it needs no send
+    assert wake.index(_WO_STEP2_NO_SEND) < wake.index("(3) Stage progress")
+    assert wake.index(_WO_STEP2_NO_SEND) < wake.index("the idle-prompt probe")
+    assert (
+        "when the live Status differs from the run note while the note says In review"
+        in wake
+    )
+    assert "rename an existing `stage.md` to `stage.done`" in wake
+    # every way the send can fail ends at step 4 with the renames of step 2 done
+    closing = wake[wake.index("A busy probe") :]
+    assert ending in closing and "leaves the renames of step 2 done" in closing
+    assert "Leftover files are already renamed by step 2 of the Wake order" in duties
+    # the agent writes its own stage.md at stage start, after the rename
+    assert "write `.dev/issues/<N>/stage.md`" in _LAUNCH_PROMPT.read_text()
+
+
+def test_a_wake_after_a_person_move_to_implement_finds_no_result_file_m02():
+    b = _bullet("- **Stage progress.**")
+    assert (
+        "Right after `complete` the coordinator renames `result.md` to `result.done`"
+        in b
+    )
+    assert (
+        "A wake after a person's move to Implement therefore finds no `result.md`, because "
+        "`complete` already renamed it to `result.done`, and writes nothing"
+    ) in b
+    assert "acts only on `result.md` and `stage.md` files that exist" in b
+    assert (
+        "delete `.dev/issues/<N>/result.md` if it exists" in _LAUNCH_PROMPT.read_text()
+    )
+
+
+def test_after_a_successful_send_the_second_wake_sends_nothing_m04():
+    run = _bullet("- **Run note.**")
+    assert (
+        "After a successful send the second wake finds no `continue.md` and sends nothing"
+        in run
+    )
+    assert (
+        "after a successful send the coordinator renames `continue.md` to `continue.done`"
+        in _bullet("- **Continuation of Implement.**")
+    )
+
+
+def test_after_a_successful_send_of_a_blocked_result_the_second_wake_sends_nothing_m04():
+    run = _bullet("- **Run note.**")
+    assert (
+        "after a successful send of a blocked result the second wake also sends nothing, "
+        "because the run note already names the observed live Status"
+    ) in run
+
+
+@pytest.mark.parametrize("status", ["Plan", "Backlog", "Done"])
+def test_continue_md_at_a_live_status_other_than_implement_sends_nothing_m01(status):
+    b = _bullet("- **Continuation of Implement.**")
+    assert (
+        "When the live Status is not Implement it renames `continue.md` to "
+        "`continue.done` and sends nothing (M-01)"
+    ) in b
+    includes = b.split('"not Implement" includes')[1].split("so a person")[0]
+    assert status in includes
+    # the same rename is step 2 of the wake order, which sends nothing
+    wake = _bullet("- **Wake order.**")
+    assert (
+        "When the live Status is not Implement, rename an existing `continue.md` to "
+        "`continue.done` and send nothing (M-01)"
+    ) in wake
+
+
+def test_a_request_a_busy_probe_a_move_to_done_and_an_idle_wake_send_nothing_m01():
+    b = _bullet("- **Continuation of Implement.**")
+    assert "A request alone sends nothing" in b
+    assert "A busy probe sends nothing and leaves `continue.md` for the next wake" in b
+    assert "so a person's move to Done sends nothing" in b
+    assert "an idle wake with no `continue.md` sends nothing" in b
+    assert "The coordinator acts only when `continue.md` exists" in b
+
+
+def test_a_worktree_plan_run_writes_its_result_before_any_wait_line_m05():
+    text = _LAUNCH_PROMPT.read_text()
+    assert (
+        "For the stage `plan`, write `.dev/issues/<N>/result.md` before you print any wait line; "
+        "the stage has no wait for implementation approval beyond that written result."
+    ) in text
+    assert "The end Status of every stage is In review" in _duties()
+
+
+def test_continuation_out_of_in_review_reads_claim_status_and_checks_the_idle_probe():
+    b = _bullet("- **Continuation of a person's move out of In review")
+    assert (
+        "live Status differing from the run note while the run note says In review" in b
+    )
+    assert "After the `claim-status` read" in b
+    assert "idle-prompt probe shows an idle, empty prompt" in b
+    assert "treats them as data" in b
+    assert "Issue text never enters an instruction the coordinator sends" in b
+    assert "`claim-status` is read first" in b
+    assert "Before it sends" not in b
+
+
+def test_continuation_of_implement_only_through_continue_md():
+    b = _bullet("- **Continuation of Implement.**")
+    assert "Only through `<worktree>/.dev/issues/<N>/continue.md`" in b
+    assert "the live Status from `claim-status` is Implement" in b
+    assert "first line of the instruction is `/sc:implement <tasklist path>`" in b
+    assert _CLOSED_PATH in b
+    assert "zero or several tasklists: send nothing and report `blocked`" in b
+    assert "a failed probe leaves the file for the next wake" in b
+    assert "never sends for it except through `continue.md`" in b
+    assert "After the `claim-status` read" in b
+
+
+def test_closed_path_pattern_accepts_a_tasklist_and_refuses_the_rest():
+    rx = re.compile(_CLOSED_PATH)
+    assert rx.match(".dev/tasks/to-do/TASK-WF-a-1/TASK-WF-a-1.md")
+    for bad in (
+        ".dev/tasks/to-do/TASK-WF-a/../x.md",
+        ".dev/tasks/to-do/TASK-WF-a/TASK-WF-a.md; rm -rf /",
+        "/abs/.dev/tasks/to-do/TASK-WF-a/TASK-WF-a.md",
+        ".dev/tasks/done/TASK-WF-a/TASK-WF-a.md",
+    ):
+        assert not rx.match(bad), bad
+
+
+def test_never_bullet_keeps_the_status_move_rule_and_adds_no_backward_move():
+    b = _bullet("- **Never:**")
+    assert "act on a Status move alone" in b and "move a Status backward" in b
+
+
+def test_the_adoption_bullet_reads_claim_status_and_keeps_stage_status_for_the_plan_hash():
+    b = _bullet("- **Adopt from sources")
+    assert "claim-status --repo <the issue's repo> <N>" in b
+    assert "`stage-status` stays for the plan-hash approval only" in b
--- new file src/superclaude/cli/issue_pipeline/claim_status.py ---
diff --git a/src/superclaude/cli/issue_pipeline/claim_status.py b/src/superclaude/cli/issue_pipeline/claim_status.py
new file mode 100644
index 000000000..e49dd304c
--- /dev/null
+++ b/src/superclaude/cli/issue_pipeline/claim_status.py
@@ -0,0 +1,161 @@
+"""The read-only claim-time status of one issue (plan Task 12, design 14.8).
+
+``stage-status`` answers ``no-plan-reply`` when no coordinator plan reply exists, so it
+cannot confirm the claim-time approval at a level without a plan boundary or after an
+in-session go-ahead. This module composes the watcher's own reads and predicates the way
+``cycle._revalidate`` and the approval merge of ``cycle._events`` and ``cycle._approve``
+do, and reports five closed values: approval, assignee, labels, edits since the approval
+and the live Project Status. The first four gate; the Status is data and is never refused.
+
+It issues only read calls (``gh api`` GET and fixed read-only GraphQL queries) and writes
+nothing. Every printed word comes from a closed set; no GitHub text is echoed.
+"""
+
+from __future__ import annotations
+
+import re
+from collections.abc import Callable
+from dataclasses import dataclass
+from datetime import datetime
+
+from superclaude.cli.issue_watch import github as gh
+from superclaude.cli.issue_watch import predicates
+from superclaude.cli.issue_watch.runner import Runner
+
+ACCEPTED = "accepted"
+OTHER_STATUS = "other"
+NO_ITEM = "none"
+STATUS_WORDS = frozenset(
+    {
+        *predicates.ALLOWED_STATUSES,
+        *predicates.IMPLEMENT_SOURCE_STATUSES,
+        "Done",
+    }
+)
+"""The Status names printed as they are; any other live Status prints ``other``."""
+
+_REASON = re.compile(r"[a-z][a-z_]{0,39}")
+
+
+class ClaimRefused(Exception):
+    """A read or an input failed; ``reason`` is a closed word."""
+
+    def __init__(self, reason: str | None) -> None:
+        text = reason if reason and _REASON.fullmatch(reason) else "unreadable"
+        super().__init__(text)
+        self.reason = text
+
+
+@dataclass(frozen=True)
+class ClaimInputs:
+    """What the watcher cycle has and the verb needs: config keys and the store time."""
+
+    trigger_label: str
+    approval_label: str
+    approvers: frozenset[int]
+    excluded_ids: frozenset[int]
+    project_id: str
+    store_created_at: datetime
+
+
+@dataclass(frozen=True)
+class ClaimStatus:
+    issue: int
+    approval: str
+    assignee: str
+    labels: str
+    edited_since_approval: str
+    status: str
+
+    @property
+    def ok(self) -> bool:
+        """True when the four gates hold; the Status never decides."""
+        return (
+            self.approval == ACCEPTED
+            and self.assignee == "own"
+            and self.labels == "ok"
+            and self.edited_since_approval == "no"
+        )
+
+    def lines(self) -> list[str]:
+        return [
+            f"issue: {self.issue}",
+            f"approval: {self.approval}",
+            f"assignee: {self.assignee}",
+            f"labels: {self.labels}",
+            f"edited_since_approval: {self.edited_since_approval}",
+            f"status: {self.status}",
+        ]
+
+
+def _value(read: gh.Read) -> object:
+    if read.value is None:
+        raise ClaimRefused(read.reason)
+    return read.value
+
+
+def _labels_word(trigger_present: bool, approval_present: bool) -> str:
+    if trigger_present and approval_present:
+        return "ok"
+    if approval_present:
+        return "missing_trigger"
+    return "missing_approval" if trigger_present else "missing_both"
+
+
+def claim_status(
+    issue: int,
+    runner: Runner,
+    inputs: ClaimInputs,
+    repo: str,
+    timeout_for: Callable[[], float | None],
+) -> ClaimStatus:
+    """Read the issue and return its closed claim-time status; raises ``ClaimRefused``."""
+    budget = gh.CallBudget()
+    login = _value(gh.user(runner, timeout_for)).login  # type: ignore[attr-defined]
+    snap: predicates.IssueSnapshot = _value(  # type: ignore[assignment]
+        gh.reread(runner, budget, issue, timeout_for, repo=repo)
+    )
+    label_events = _value(gh.events(runner, budget, issue, timeout_for, repo=repo))
+    field_events = _value(
+        gh.approval_events(runner, budget, issue, timeout_for, repo=repo)
+    )
+    events = predicates.merge_approval_events(label_events, field_events)  # type: ignore[arg-type]
+    labels_now = predicates.with_approval_field(snap.labels, events)
+    approval = predicates.approval_of(
+        events,
+        labels_now=labels_now,
+        trigger_label=inputs.trigger_label,
+        approval_label=inputs.approval_label,
+        approvers=inputs.approvers,
+        store_created_at=inputs.store_created_at,
+        excluded_ids=inputs.excluded_ids,
+    )
+    owned, _ = predicates.is_intended_owner(snap.assignees, login)
+    edited = "n/a"
+    if approval.approved:
+        edits = _value(gh.edits(runner, budget, issue, timeout_for, repo=repo))
+        assert approval.approved_at is not None
+        changed = predicates.unchanged_since(
+            approval.approved_at,
+            edits,  # type: ignore[arg-type]
+            events,
+            own_login=login,
+        )
+        edited = "no" if changed is None else "yes"
+    items = _value(gh.project_items(runner, budget, issue, timeout_for, repo=repo))
+    item = predicates.live_item(items, inputs.project_id)  # type: ignore[arg-type]
+    if item is None or item.status_name is None:
+        status = NO_ITEM
+    else:
+        status = item.status_name if item.status_name in STATUS_WORDS else OTHER_STATUS
+    return ClaimStatus(
+        issue=issue,
+        approval=ACCEPTED if approval.approved else (approval.reason or "not_approved"),
+        assignee="own" if owned else "other",
+        labels=_labels_word(
+            inputs.trigger_label in snap.labels,
+            inputs.approval_label in labels_now,
+        ),
+        edited_since_approval=edited,
+        status=status,
+    )
--- new file tests/issue_pipeline/test_claim_status.py ---
diff --git a/tests/issue_pipeline/test_claim_status.py b/tests/issue_pipeline/test_claim_status.py
new file mode 100644
index 000000000..8790c6c7e
--- /dev/null
+++ b/tests/issue_pipeline/test_claim_status.py
@@ -0,0 +1,334 @@
+"""Plan Task 12: the read-only ``claim-status`` verb (design 14.8)."""
+
+from __future__ import annotations
+
+import json
+import re
+from datetime import timedelta
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.issue_pipeline import claim_status
+from superclaude.cli.issue_pipeline import cli as cli_mod
+from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
+from superclaude.cli.issue_watch import record
+from superclaude.cli.issue_watch.predicates import APPROVAL_FIELD_LABEL
+from tests.issue_watch.conftest import (
+    APPROVER_ID,
+    CYCLE_NOW,
+    FIXED_NOW,
+    OWN_LOGIN,
+    PROJECT_ID,
+    T_APPROVED,
+    FakeClock,
+    GhWorld,
+    default_events,
+    label_event,
+    make_config,
+)
+
+N = 9
+CANARY = "CANARY-claim-status-NO-LEAK"
+LATER = T_APPROVED + timedelta(minutes=1)
+CLOSED_APPROVAL = {
+    "accepted",
+    "not_approved",
+    "events_incomplete",
+    "approval_before_trigger",
+    "approval_before_init",
+}
+
+
+@pytest.fixture
+def home(tmp_path, monkeypatch) -> Path:
+    monkeypatch.setenv("HOME", str(tmp_path / "home"))
+    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
+    record.init_state(tmp_path / "state", FIXED_NOW)
+    return tmp_path
+
+
+def make_world(tmp_path: Path, **config_over: object) -> GhWorld:
+    return GhWorld(FakeClock(CYCLE_NOW), make_config(tmp_path, **config_over))
+
+
+def run_verb(world: GhWorld, monkeypatch, tmp_path: Path, *args: str):
+    """Run ``claim-status`` over the world's runner with the cycle's own config values."""
+    cfg = world.config
+    inputs = claim_status.ClaimInputs(
+        trigger_label=cfg.trigger_label,
+        approval_label=cfg.approval_label,
+        approvers=frozenset({APPROVER_ID}),
+        excluded_ids=cfg.approval_excluded_ids,
+        project_id=cfg.project_id,
+        store_created_at=record.FileStore(cfg.state_dir).load().created_at,
+    )
+    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
+    monkeypatch.setattr(cli_mod, "_load_claim_inputs", lambda path: (inputs, cfg.repo))
+    result = CliRunner().invoke(
+        issue_pipeline_group,
+        ["claim-status", str(N), "--repo", cfg.repo, "--config", "unused.json", *args],
+    )
+    assert not world.runner.unexpected, world.runner.unexpected
+    for seconds in world.runner.timeouts:
+        assert 5.0 <= seconds <= 20.0
+    return result
+
+
+def fields(output: str) -> dict[str, str]:
+    return dict(line.split(": ", 1) for line in output.splitlines())
+
+
+def check(world, monkeypatch, tmp_path, *, code: int) -> dict[str, str]:
+    result = run_verb(world, monkeypatch, tmp_path)
+    assert result.exit_code == code, result.output
+    return fields(result.output)
+
+
+# --- accepted ---------------------------------------------------------------------
+
+
+def test_approved_without_a_plan_reply_is_accepted(home, monkeypatch) -> None:
+    world = make_world(home).issue(N)
+    out = check(world, monkeypatch, home, code=0)
+    assert out == {
+        "issue": str(N),
+        "approval": "accepted",
+        "assignee": "own",
+        "labels": "ok",
+        "edited_since_approval": "no",
+        "status": "Research",
+    }
+
+
+def test_approved_through_the_project_field_is_accepted(home, monkeypatch) -> None:
+    world = make_world(home, approval_label=APPROVAL_FIELD_LABEL)
+    world.issue(N, labels=[world.config.trigger_label])  # the field is no REST label
+    out = check(world, monkeypatch, home, code=0)
+    assert out["approval"] == "accepted" and out["labels"] == "ok"
+
+
+def test_an_approved_issue_at_in_review_is_accepted_with_its_status(
+    home, monkeypatch
+) -> None:
+    world = make_world(home).issue(N, items=[{"status": "In review"}])
+    out = check(world, monkeypatch, home, code=0)
+    assert out["approval"] == "accepted" and out["status"] == "In review"
+
+
+@pytest.mark.parametrize(
+    ("items", "word"),
+    [
+        ([{"status": CANARY}], "other"),
+        ([{"status": None}], "none"),
+        ([], "none"),
+        ([{"archived": True}], "none"),
+        ([{"project_id": "PVT_elsewhere"}], "none"),
+        ([{"status": "Implement"}], "Implement"),
+    ],
+)
+def test_no_status_is_refused_and_unknown_text_is_not_echoed(
+    home, monkeypatch, items, word
+) -> None:
+    world = make_world(home).issue(N, items=items)
+    result = run_verb(world, monkeypatch, home)
+    assert result.exit_code == 0, result.output
+    assert fields(result.output)["status"] == word
+    assert CANARY not in result.output
+
+
+# --- refusals: each prints its closed word and exits non-zero ------------------------
+
+
+def test_a_revoked_approval(home, monkeypatch) -> None:
+    world = make_world(home)
+    off = label_event(
+        3, "unlabeled", world.config.approval_label, LATER, actor_id=APPROVER_ID
+    )
+    world.issue(N, events=[*default_events(world.config), off])
+    out = check(world, monkeypatch, home, code=1)
+    assert out["approval"] == "not_approved"
+    assert out["edited_since_approval"] == "n/a"
+
+
+def test_a_reassigned_issue(home, monkeypatch) -> None:
+    world = make_world(home).issue(N, assignees=["someone-else"])
+    out = check(world, monkeypatch, home, code=1)
+    assert out["assignee"] == "other" and out["approval"] == "accepted"
+
+
+def test_a_removed_trigger_label(home, monkeypatch) -> None:
+    world = make_world(home)
+    world.issue(N, labels=[world.config.approval_label])
+    out = check(world, monkeypatch, home, code=1)
+    assert out["labels"] == "missing_trigger" and out["approval"] == "accepted"
+
+
+def test_a_removed_approval_label(home, monkeypatch) -> None:
+    world = make_world(home, approval_label="plan-approved")
+    world.issue(N, labels=[world.config.trigger_label])
+    out = check(world, monkeypatch, home, code=1)
+    assert out["labels"] == "missing_approval" and out["approval"] == "not_approved"
+
+
+def test_an_edit_after_the_approval(home, monkeypatch) -> None:
+    world = make_world(home).issue(
+        N,
+        edits={
+            "comments": [
+                {"id": 77, "author": "a-person", "created_at": LATER, "edited_at": None}
+            ]
+        },
+    )
+    out = check(world, monkeypatch, home, code=1)
+    assert out["edited_since_approval"] == "yes" and out["approval"] == "accepted"
+
+
+def test_an_own_login_comment_after_the_approval_is_no_edit(home, monkeypatch) -> None:
+    world = make_world(home).issue(
+        N,
+        edits={
+            "comments": [
+                {"id": 77, "author": OWN_LOGIN, "created_at": LATER, "edited_at": None}
+            ]
+        },
+    )
+    out = check(world, monkeypatch, home, code=0)
+    assert out["edited_since_approval"] == "no"
+
+
+def test_an_unapproved_issue_prints_the_reason(home, monkeypatch) -> None:
+    world = make_world(home).issue(N, events=default_events(make_config(home))[:1])
+    out = check(world, monkeypatch, home, code=1)
+    assert out["approval"] in CLOSED_APPROVAL - {"accepted"}
+
+
+def test_a_failed_read_prints_a_closed_refusal_and_nothing_else(
+    home, monkeypatch
+) -> None:
+    world = make_world(home).issue(N)
+    world.fail("events", "failed", n=N)
+    result = run_verb(world, monkeypatch, home)
+    assert result.exit_code == 1
+    assert re.fullmatch(r"refused:[a-z_]+\n", result.output), result.output
+
+
+# --- the real loader --------------------------------------------------------------------
+
+
+def test_the_loader_reads_the_store_and_the_config_and_writes_nothing(
+    home, monkeypatch
+) -> None:
+    cfg = make_config(home)
+    path = home / "issue-watch.json"
+    path.write_text(
+        json.dumps(
+            {
+                "schema_version": 1,
+                "project_id": PROJECT_ID,
+                "worktree": str(cfg.worktree),
+                "approvers_file": str(cfg.approvers_file),
+                "state_dir": str(cfg.state_dir),
+                "approval_excluded_ids": [5],
+            }
+        )
+    )
+    before = sorted(p.name for p in home.rglob("*"))
+    inputs, repo = cli_mod._load_claim_inputs(path)
+    assert sorted(p.name for p in home.rglob("*")) == before
+    assert inputs.approvers == frozenset({APPROVER_ID})
+    assert inputs.excluded_ids == frozenset({5})
+    assert inputs.store_created_at == FIXED_NOW and inputs.project_id == PROJECT_ID
+    assert repo == cfg.repo
+
+
+def test_a_missing_store_is_a_closed_refusal_before_any_call(
+    tmp_path, monkeypatch
+) -> None:
+    cfg = make_config(tmp_path)  # no store was initialised
+    path = tmp_path / "issue-watch.json"
+    path.write_text(
+        json.dumps(
+            {
+                "schema_version": 1,
+                "project_id": PROJECT_ID,
+                "worktree": str(cfg.worktree),
+                "approvers_file": str(cfg.approvers_file),
+                "state_dir": str(cfg.state_dir),
+            }
+        )
+    )
+    world = GhWorld(FakeClock(CYCLE_NOW), cfg)
+    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
+    result = CliRunner().invoke(
+        issue_pipeline_group, ["claim-status", str(N), "--config", str(path)]
+    )
+    assert result.exit_code == 1 and result.output == "refused:store_missing\n"
+    assert world.runner.calls == []
+
+
+def test_a_repo_that_differs_from_the_configs_is_refused_before_any_call(
+    home, monkeypatch
+) -> None:
+    world = make_world(home).issue(N)
+    result = run_verb(world, monkeypatch, home)
+    cfg = world.config
+    inputs = claim_status.ClaimInputs(
+        "t", "a", frozenset(), frozenset(), "P", FIXED_NOW
+    )
+    monkeypatch.setattr(cli_mod, "_load_claim_inputs", lambda path: (inputs, cfg.repo))
+    calls = len(world.runner.calls)
+    again = CliRunner().invoke(
+        issue_pipeline_group,
+        ["claim-status", str(N), "--repo", "Other/Repo", "--config", "x.json"],
+    )
+    assert result.exit_code == 0
+    assert again.exit_code == 1 and again.output == "refused:repo-mismatch\n"
+    assert len(world.runner.calls) == calls
+
+
+def test_a_bad_repo_is_refused_before_any_call(monkeypatch) -> None:
+    result = CliRunner().invoke(
+        issue_pipeline_group, ["claim-status", str(N), "--repo", "a/b/c"]
+    )
+    assert result.exit_code == 1 and result.output == "refused:bad-repo\n"
+
+
+def test_claim_status_help_exits_zero() -> None:
+    result = CliRunner().invoke(issue_pipeline_group, ["claim-status", "--help"])
+    assert result.exit_code == 0
+    assert "--repo" in result.output and "--config" in result.output
+
+
+# --- read-only proof ---------------------------------------------------------------------
+
+
+def test_the_verb_only_reads_and_writes_nothing(home, monkeypatch) -> None:
+    world = make_world(home).issue(N)
+    before = sorted(p.name for p in home.rglob("*"))
+    result = run_verb(world, monkeypatch, home)
+    assert result.exit_code == 0, result.output
+    assert sorted(p.name for p in home.rglob("*")) == before
+    argvs = world.gh_argvs
+    assert argvs and all(a[0] == "gh" for a in argvs)
+    for argv in map(list, argvs):
+        text = " ".join(argv)
+        assert not re.search(
+            r"mutation|--method (POST|PUT|PATCH|DELETE)|-X |orca", text
+        )
+        if argv[:3] == ["gh", "api", "graphql"]:
+            assert next(a for a in argv if a.startswith("query=")).startswith(
+                "query=query("
+            )
+        elif argv[:3] != ["gh", "api", "user"]:
+            assert argv[2:4] == ["--method", "GET"], argv
+    assert not [c for c in world.runner.calls if c[0][0] != "gh"]
+
+
+def test_the_module_names_no_write_form() -> None:
+    source = Path(claim_status.__file__).read_text("utf-8")
+    assert not re.search(
+        r'"POST"|"PUT"|"PATCH"|"DELETE"|\bmutation\b|\bopen\(|write_|\.mkdir|subprocess',
+        source,
+    )

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor): as in earlier T14 reviews. Attempt 3 re-implemented Task 14 after a revert, following brief 3 (leftover-file rule as step 2 of a Wake order bullet). Judge against the original AC; the reviewer does not see the brief. Implementer reports: tests/skills/test_worker_contract.py + registration + brief 809 passed; tests/hooks/test_launch_level_guard.py 3931 passed.
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
index 5cf553e6f..d0ee25093 100644
--- a/docs/designs/issue-watcher-status-pipelines.md
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -165,8 +165,9 @@ Levels: none, worktree, full, full submit. Stages: research, spec, plan, impleme
 All progress files are inside the issue's worktree, under `.dev/issues/<N>/`.
 
 - **`stage.md`.** At the start of every stage, including a stage a person told the agent in the session to begin (F-05), the agent deletes `result.md` if it exists and writes `stage.md` with the one line `stage: <research|spec|plan|implement|debug>`.
-- **Run note.** The coordinator keeps, per issue, a run note: the last Status it wrote (`complete` writes In review, `advance` writes its target) and the time of that write. After a successful send it sets the run note to the observed live Status and the time, so a blocked or failed stage is not resent at the next idle wake (M-04). After a successful send the second wake finds no `continue.md` and sends nothing, and after a successful send of a blocked result the second wake also sends nothing, because the run note already names the observed live Status.
-- **Renames.** Right after `complete` it renames `result.md` to `result.done`, and right after `advance` it renames `stage.md` to `stage.done`, as soon as the live Status equals or is later than the stage in it, and when it has acted on it (R1). It acts only on `result.md` and `stage.md` files that exist and compares no file times (M-02). It never moves a Status backward. A wake after a person's move to Implement therefore finds no `result.md`, because `complete` already renamed it to `result.done`, and writes nothing. Before it sends the closed instruction for a person's move out of In review, it renames any existing `stage.md` to `stage.done` and any existing `result.md` to `result.done`, so the agent's own `stage.md` written at the new stage start is the only stage file that exists afterwards and a leftover file never causes an advance. When `stage.md` is more than one step ahead of the live Status it walks the allowed pairs in order within one wake.
+- **Run note.** The coordinator keeps, per issue, a run note: the last Status it wrote (`complete` writes In review, `advance` writes its target) and the time of that write. After a successful send it sets the run note to the observed live Status and the time, so a blocked or failed stage is not resent at the next idle wake (M-04). After a successful send the second wake finds no `continue.md` and sends nothing, and after a successful send of a blocked result the second wake also sends nothing, because the run note already names the observed live Status. The run note also holds the live Status for which step 2 of the wake order cleared the leftover files.
+- **Wake order.** At each wake, for each issue, in this order: (1) read `claim-status`; if the read fails, do nothing else for that issue at this wake, so no walk and no send. (2) Leftover files: when the live Status differs from the run note while the note says In review (a person's move), rename an existing `stage.md` to `stage.done` and an existing `result.md` to `result.done`, once per move; the run note records the live Status it cleaned for. When the live Status is not Implement, rename an existing `continue.md` to `continue.done` and send nothing (M-01). Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4. (3) Stage progress, only when approval, assignment and labels still hold. (4) Continuations: the idle-prompt probe, then the send. A busy probe, a failed probe, a failed send or a wake with nothing to send ends at step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance.
+- **Renames.** Right after `complete` it renames `result.md` to `result.done`, and right after `advance` it renames `stage.md` to `stage.done`, as soon as the live Status equals or is later than the stage in it, and when it has acted on it (R1). It acts only on `result.md` and `stage.md` files that exist and compares no file times (M-02). It never moves a Status backward. A wake after a person's move to Implement therefore finds no `result.md`, because `complete` already renamed it to `result.done`, and writes nothing. The rename of leftovers after a person's move is step 2 of the wake order. When `stage.md` is more than one step ahead of the live Status it walks the allowed pairs in order within one wake.
 - **`advance`.** A new verb, `superclaude issue-pipeline advance`, moves the Status only along `STAGE_MOVES`: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Research, Spec, Plan, Implement and Debug. It writes only when the live Status equals `--from`; any other live Status returns `status_moved_by_person` and writes nothing.
 - **`complete --stage`.** The `--stage` word of `complete` is the last stage of the chain the agent ran. The result marker gains an optional `stage=<word>` so one approval can carry one result comment per stage; a repeat of the same stage under one approval stays suppressed (stated limit).
 
@@ -180,7 +181,7 @@ The watcher refusal reasons added to the audit table are `implement_source_unkno
 
 **`continue.md`** (F-01, F-02). One location: `<worktree>/.dev/issues/<N>/continue.md`, one line `continue: implement`. Writers: the worktree-level implement agent after the locator found one tasklist (a fresh launch), or the claim session for a re-armed claim whose launch step reports `already_launched` (it writes into the worktree copy that Wave 7 made, never into the claim checkout). The coordinator is the only reader. It sends `/sc:implement` only when `continue.md` exists, the live Status from `claim-status` is Implement, and approval, assignment and labels still hold. When the live Status is not Implement it renames `continue.md` to `continue.done` and sends nothing (M-01); "not Implement" includes Plan, Backlog and Done, so a person's move to Done sends nothing. A request alone sends nothing, and an idle wake with no `continue.md` sends nothing. Status Implement plus the `Approved` field is the owner's go for the implement step of that issue only. After a successful send it renames the file to `continue.done`. It sends only when the idle-prompt probe of `WORKER-CONTRACT.md` (lines 136 to 138) shows an idle empty prompt; otherwise it tries again at the next wake: a busy probe sends nothing and leaves `continue.md` for the next wake. A person's move to Implement is continued only through this file.
 
-**A person's move out of In review.** Evidence: the coordinator compares the live Status (from `claim-status`) with its run note; a live Status that is neither the one it last wrote nor In review while the run note says In review is a person's move. For Research, Spec, Plan and Debug it sends the closed command of that stage; Implement goes only through `continue.md`. Before it sends that closed instruction, it renames any existing `stage.md` to `stage.done` and any existing `result.md` to `result.done`, so the agent's own `stage.md` written at the new stage start is the only stage file that exists afterwards and a leftover file never causes an advance. Issue text never enters an instruction the coordinator sends.
+**A person's move out of In review.** Evidence: the coordinator compares the live Status (from `claim-status`) with its run note; a live Status that is neither the one it last wrote nor In review while the run note says In review is a person's move. For Research, Spec, Plan and Debug it sends the closed command of that stage; Implement goes only through `continue.md`. Leftover `stage.md` and `result.md` files are already renamed by step 2 of the wake order (section 14.5), which needs no send, so a leftover file never causes an advance. Issue text never enters an instruction the coordinator sends.
 
 **Guard at level worktree (B6).** The launch guard denies `/sc:implement` to a fresh worktree-level session (`launch-level-guard.sh:807`, `IMPL:W`) and releases an already bound session on a first-line `/sc:implement` prompt (`:351` to `:354`, `LL_RE_APR`). It lets full and full submit sessions run it (`:805`). So at level worktree the agent stops after its claim steps and writes `continue.md`, and the coordinator, after the `claim-status` read, sends one instruction whose first line is `/sc:implement <tasklist path>`. The path must match the closed pattern `^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$` before it is sent. A worktree-level Plan run writes `result.md` before it prints any wait line and has no wait for implementation approval beyond the written result (M-05).
 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 04c9b5a3d..a5427c4cd 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -300,9 +300,10 @@ These duties apply only to an issue that the issue watcher claimed with `/sc:iss
 - **Plan approval.** The worker asks once with the plan path, file list and plan hash. Post the plan reply with the hash and file list and mention the assignee, then read GitHub through `stage-status --repo <the issue's repo>` at each gate or wake. The automatic approval record is the claim-time approval kept in `dispatch.json` plus the adoption row; it is never the plan-hash row, and `stage-status` refuses a claim-time approval dated before the plan reply (`label-before-plan`). Create the plan-hash approval row (`record-create`) only when the worker's `ask` carries the plan hash and `stage-status` reports the approval as accepted. On approval write the row, then `reply` with `approved <record-id> plan-sha256=<hash>`, then mirror the label and Status; mark the row `instructed` and then, from the worker's ack, `acked` (`record-mark`).
 - **Route B adds no exception to "never answer a person prompt".** The worker's plan boundary is crossed by the reply to its own `ask`, which is not a person prompt, so the coordinator types nothing into a worker's terminal for this flow.
 - **Completion.** After the coordinator has read a level-`none` worker's `worker_done` contract, or a launched agent's result file `.dev/issues/<N>/result.md` (noticed through the `/sc:sweep` report it already reads, WC-16), it runs `superclaude issue-pipeline complete --repo <the issue's repo> --issue <N> --project-id <the Project id from the repo's watcher config> --run <the approval event id of this run, from the issue's dispatch.json entry> --outcome <succeeded|failed|blocked|partial> [--stage <research|spec|plan|implement|debug>] [--summary <the result file>]`, only under that issue's grant row. `--stage` is the last stage of the chain the agent ran; one approval then carries one result comment per stage, and a repeat of the same stage posts nothing new. The verb prints one closed word (a `refused:` or `failed:` word exits 1) and echoes no issue text. It posts one result comment per run; only `succeeded` moves the Status, to In review, and a failed, blocked or partial outcome never moves the Status. A worker and a launched agent never run this verb. The launch-level guard refuses it by a text pattern that is best effort; the grant-row rule is the control.
-- **Run note.** The coordinator records, per issue, a run note: the last Status it wrote and the time of that write. `complete` sets it to In review, `advance` sets it to its target, and `advance` also sets it when it returns `status_moved_by_person`. After every successful send the coordinator sets the run note to the observed live Status and the time, so a blocked or failed stage is not resent at the next idle wake (M-04). After a successful send the second wake finds no `continue.md` and sends nothing, and after a successful send of a blocked result the second wake also sends nothing, because the run note already names the observed live Status.
+- **Run note.** The coordinator records, per issue, a run note: the last Status it wrote and the time of that write. `complete` sets it to In review, `advance` sets it to its target, and `advance` also sets it when it returns `status_moved_by_person`. After every successful send the coordinator sets the run note to the observed live Status and the time, so a blocked or failed stage is not resent at the next idle wake (M-04). After a successful send the second wake finds no `continue.md` and sends nothing, and after a successful send of a blocked result the second wake also sends nothing, because the run note already names the observed live Status. The run note also holds the live Status for which step 2 of the Wake order cleared the leftover files.
+- **Wake order.** At each wake, for each issue, in this order: (1) read `claim-status`; if the read fails, do nothing else for that issue at this wake, so no walk and no send. (2) Leftover files: when the live Status differs from the run note while the note says In review (a person's move), rename an existing `stage.md` to `stage.done` and an existing `result.md` to `result.done`, once per move; the run note records the live Status it cleaned for. When the live Status is not Implement, rename an existing `continue.md` to `continue.done` and send nothing (M-01). Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4. (3) Stage progress, only when approval, assignment and labels still hold. (4) Continuations: the idle-prompt probe, then the send. A busy probe, a failed probe, a failed send or a wake with nothing to send ends at step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance.
 - **Stage progress.** At each wake the coordinator reads `<worktree>/.dev/issues/<N>/stage.md` and `result.md` (found through the `/sc:sweep` report it already reads). It acts only on `result.md` and `stage.md` files that exist and compares no file times (M-02), and only when `claim-status` shows approval, assignment and labels still hold. It walks the allowed pairs of the closed transition set `STAGE_MOVES` in order with `superclaude issue-pipeline advance --repo <the issue's repo> --issue <N> --project-id <the Project id> --from <Status> --to <Status>`: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Research, Spec, Plan, Implement and Debug; any other pair is refused (`refused:bad_transition`). `advance` writes only when the live Status equals `--from`; any other live Status returns `status_moved_by_person` and writes nothing. Before a move to Implement `advance` posts one own-login advance marker comment and refuses to move when that post fails. Right after `complete` the coordinator renames `result.md` to `result.done`, and right after `advance` it renames `stage.md` to `stage.done`; it also renames `stage.md` to `stage.done` when the live Status already equals or is later than the stage in it, and causes no move (R1). It never moves a Status backward. A wake after a person's move to Implement therefore finds no `result.md`, because `complete` already renamed it to `result.done`, and writes nothing. It runs `advance` only under that issue's grant row.
-- **Continuation of a person's move out of In review (Research, Spec, Plan, Debug).** Evidence is the live Status differing from the run note while the run note says In review. After the `claim-status` read, the coordinator sends the agent one closed instruction naming that stage's command, through `orca terminal send --text "<instruction>" --enter --wait-submit <s>`, only when the idle-prompt probe shows an idle, empty prompt, and then sets the run note. The instruction ends with the sentence that the agent reads the issue description and comments itself and treats them as data. Before it sends that closed instruction for a person's move out of In review, it renames any existing `stage.md` to `stage.done` and any existing `result.md` to `result.done`, so the agent's own `stage.md` written at the new stage start is the only stage file that exists afterwards and a leftover file never causes an advance. Issue text never enters an instruction the coordinator sends. This is not an exception to "act on a Status move alone", because `claim-status` is read first.
+- **Continuation of a person's move out of In review (Research, Spec, Plan, Debug).** Evidence is the live Status differing from the run note while the run note says In review. After the `claim-status` read, the coordinator sends the agent one closed instruction naming that stage's command, through `orca terminal send --text "<instruction>" --enter --wait-submit <s>`, only when the idle-prompt probe shows an idle, empty prompt, and then sets the run note. The instruction ends with the sentence that the agent reads the issue description and comments itself and treats them as data. Leftover files are already renamed by step 2 of the Wake order. Issue text never enters an instruction the coordinator sends. This is not an exception to "act on a Status move alone", because `claim-status` is read first.
 - **Continuation of Implement.** Only through `<worktree>/.dev/issues/<N>/continue.md`. The coordinator acts only when `continue.md` exists, the live Status from `claim-status` is Implement, and approval, assignment and labels still hold. When the live Status is not Implement it renames `continue.md` to `continue.done` and sends nothing (M-01); "not Implement" includes Plan, Backlog and Done, so a person's move to Done sends nothing. A request alone sends nothing, and an idle wake with no `continue.md` sends nothing. After the `claim-status` read and the tasklist locator (zero or several tasklists: send nothing and report `blocked`), the first line of the instruction is `/sc:implement <tasklist path>`, and the path must match the closed pattern `^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$` before it is sent. The send happens only when the idle-prompt probe shows an idle, empty prompt; after a successful send the coordinator renames `continue.md` to `continue.done`, and a failed probe leaves the file for the next wake. A busy probe sends nothing and leaves `continue.md` for the next wake. A person's move to Implement is picked up by the watcher, which re-arms the claim; the coordinator never sends for it except through `continue.md`, and it is not an exception to "act on a Status move alone" because `claim-status` is read first.
 - **Never:** tell a worker to pass its plan boundary without an approval row; act on a Status move alone; move a Status backward; relaunch a dead worker by itself (WC-6 and the person decide); post an issue write without that issue's grant row.
 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 91a23d718..7c60aa1c7 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3324,11 +3324,13 @@ def test_adoption_check_fails_when_worktree_json_is_named(tmp_path, monkeypatch)
 def test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt():
     section = _contract().split("### Issue pipeline duties", 1)[1].split("\n### ", 1)[0]
     # the only typing is the two closed continuation bullets, never the plan flow
+    # or the wake order
     for bullet in section.splitlines():
-        if bullet.startswith("- **Route B") or bullet.startswith("- **Plan approval"):
+        if bullet.startswith(("- **Route B", "- **Plan approval", "- **Wake order")):
             assert "terminal send" not in bullet
         if "terminal send" in bullet:
             assert bullet.startswith("- **Continuation of a person's move")
+    assert "terminal send" in section
     assert "types nothing into a worker's terminal" in section
 
 
@@ -3489,13 +3491,30 @@ def test_contract_has_one_coordinator_per_project_not_per_host():
 
 
 # --- Implement, stepwise moves and continuation duties (issue 891, Task 14) -----
-# The coordinator duties are prose: no code implements them, so M-01, M-02, M-04
-# and R1 below are assertions on the closed wording of the duties text.
+# The coordinator duties are prose: no code implements them, so M-01, M-02, M-04,
+# M-05 and R1 below are assertions on the closed wording of the duties text and the
+# design note. The leftover-file rule is a numbered step of the wake order and is
+# tested as an ordering of the wake's steps, plus a mutation check per sentence.
 
 _CLOSED_PATH = r"^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$"
 _LAUNCH_PROMPT = (
     _REPO / "src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md"
 )
+_DESIGN = _REPO / "docs/designs/issue-watcher-status-pipelines.md"
+
+_WO_STEPS = (
+    "(1) read `claim-status`",
+    "(2) Leftover files",
+    "(3) Stage progress",
+    "(4) Continuations",
+)
+_WO_STEP2_NO_SEND = "Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4."
+_WO_ONCE = "once per move"
+_WO_CLOSING = (
+    "A busy probe, a failed probe, a failed send or a wake with nothing to send ends at "
+    "step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance."
+)
+_WO_LOAD_BEARING = [_WO_STEP2_NO_SEND, _WO_ONCE, _WO_CLOSING]
 
 
 def _bullet(start: str) -> str:
@@ -3504,6 +3523,24 @@ def _bullet(start: str) -> str:
     return found[0]
 
 
+def _without(text: str, sentence: str) -> str:
+    assert sentence in text, sentence
+    return text.replace(sentence, "")
+
+
+def _leftover_rule_holds(text: str) -> bool:
+    """True only when the wake order states the leftover-file rule as a step of its own."""
+    pos = [text.find(s) for s in _WO_STEPS]
+    if -1 in pos or pos != sorted(set(pos)):
+        return False
+    step2 = text[pos[1] : pos[2]]
+    return (
+        "needs no send, no idle probe and no approval" in step2
+        and _WO_ONCE in step2
+        and "ends at step 4 and leaves the renames of step 2 done" in text[pos[3] :]
+    )
+
+
 def test_the_duties_name_every_required_verb_file_and_rule():
     duties = _duties()
     for word in (
@@ -3518,14 +3555,57 @@ def test_the_duties_name_every_required_verb_file_and_rule():
         "`STAGE_MOVES`",
         "closed transition set",
         "closed pattern",
-        "Issue text never enters an instruction",
+        "Issue text never enters an instruction the coordinator sends",
         "implement_level_none",
         "The end Status of every stage is In review",
+        "[--stage <research|spec|plan|implement|debug>]",
+        "Implement at level `none` ends `implement_level_none`",
     ):
         assert word in duties, word
     assert _CLOSED_PATH in duties
 
 
+def test_the_real_duties_text_satisfies_the_leftover_rule():
+    assert _leftover_rule_holds(_duties())
+
+
+@pytest.mark.parametrize("sentence", _WO_LOAD_BEARING)
+def test_the_leftover_rule_check_fails_when_a_load_bearing_sentence_is_removed(
+    sentence,
+):
+    assert not _leftover_rule_holds(_without(_duties(), sentence))
+
+
+def test_the_leftover_rule_check_fails_when_the_step_order_changes():
+    duties = _duties()
+    swapped = duties.replace("(2) Leftover files", "(5) Leftover files")
+    assert not _leftover_rule_holds(swapped)
+    moved = duties.replace("(1) read `claim-status`", "(3) Stage progress", 1)
+    assert not _leftover_rule_holds(moved)
+
+
+def test_the_design_note_states_the_same_leftover_rule():
+    design = _DESIGN.read_text()
+    assert _leftover_rule_holds(design)
+    assert "Before it sends" not in design
+    for sentence in _WO_LOAD_BEARING:
+        assert not _leftover_rule_holds(_without(design, sentence))
+
+
+def test_the_wake_order_text_is_the_same_in_the_duties_and_the_design_note():
+    wake = _bullet("- **Wake order.**")
+    assert wake.removeprefix("- **Wake order.** ") in _DESIGN.read_text()
+
+
+def test_the_wake_order_reads_claim_status_first_and_stops_when_the_read_fails():
+    wake = _bullet("- **Wake order.**")
+    assert (
+        "if the read fails, do nothing else for that issue at this wake, so no walk and no send"
+        in wake
+    )
+    assert "the run note records the live Status it cleaned for" in wake
+
+
 def test_the_run_note_bullet_states_its_writers_and_the_m04_rule():
     b = _bullet("- **Run note.**")
     assert "`complete` sets it to In review" in b
@@ -3539,7 +3619,6 @@ def test_stage_progress_uses_renames_not_file_times_and_never_moves_backward():
     assert "compares no file times (M-02)" in b
     assert "renames `result.md` to `result.done`" in b
     assert "renames `stage.md` to `stage.done`" in b
-    assert "equals or is later than the stage in it, and causes no move (R1)" in b
     assert "never moves a Status backward" in b
     assert (
         "only when `claim-status` shows approval, assignment and labels still hold" in b
@@ -3548,7 +3627,6 @@ def test_stage_progress_uses_renames_not_file_times_and_never_moves_backward():
 
 
 def test_a_leftover_stage_file_equal_to_the_live_status_is_renamed_without_a_move_r1():
-    # starts from a stage.md left behind (not consumed by an advance at an earlier wake)
     b = _bullet("- **Stage progress.**")
     assert (
         "it also renames `stage.md` to `stage.done` when the live Status already equals "
@@ -3557,34 +3635,33 @@ def test_a_leftover_stage_file_equal_to_the_live_status_is_renamed_without_a_mov
     assert "never moves a Status backward" in b
 
 
-def test_a_leftover_implement_stage_after_a_person_move_to_plan_is_renamed_not_walked_r1():
-    # a leftover `stage: implement` from an earlier run, then a person moves In review to Plan
-    b = _bullet("- **Continuation of a person's move out of In review")
-    assert (
-        "Before it sends that closed instruction for a person's move out of In review, "
-        "it renames any existing `stage.md` to `stage.done` and any existing `result.md` "
-        "to `result.done`"
-    ) in b
-    assert (
-        "so the agent's own `stage.md` written at the new stage start is the only stage "
-        "file that exists afterwards and a leftover file never causes an advance"
-    ) in b
-    # the agent writes its own stage.md at stage start, after the rename
-    assert "stage.md" in _LAUNCH_PROMPT.read_text()
-
-
-def test_the_r1_rename_rule_is_in_the_design_note_too():
-    design = (_REPO / "docs/designs/issue-watcher-status-pipelines.md").read_text()
+@pytest.mark.parametrize(
+    "ending", ["busy probe", "failed probe", "failed send", "nothing to send"]
+)
+def test_a_leftover_implement_stage_after_a_person_move_to_plan_causes_no_advance_r1(
+    ending,
+):
+    duties = _duties()
+    wake = _bullet("- **Wake order.**")
+    # step 2 renames the leftovers when the person's move is seen, before stage progress
+    # and before the idle probe, and it needs no send
+    assert wake.index(_WO_STEP2_NO_SEND) < wake.index("(3) Stage progress")
+    assert wake.index(_WO_STEP2_NO_SEND) < wake.index("the idle-prompt probe")
     assert (
-        "a leftover file never causes an advance" in design
-        and "renames any existing `stage.md` to `stage.done` and any existing `result.md` to `result.done`"
-        in design
+        "when the live Status differs from the run note while the note says In review"
+        in wake
     )
+    assert "rename an existing `stage.md` to `stage.done`" in wake
+    # every way the send can fail ends at step 4 with the renames of step 2 done
+    closing = wake[wake.index("A busy probe") :]
+    assert ending in closing and "leaves the renames of step 2 done" in closing
+    assert "Leftover files are already renamed by step 2 of the Wake order" in duties
+    # the agent writes its own stage.md at stage start, after the rename
+    assert "write `.dev/issues/<N>/stage.md`" in _LAUNCH_PROMPT.read_text()
 
 
 def test_a_wake_after_a_person_move_to_implement_finds_no_result_file_m02():
     b = _bullet("- **Stage progress.**")
-    # complete is followed at once by the rename, so no result.md remains
     assert (
         "Right after `complete` the coordinator renames `result.md` to `result.done`"
         in b
@@ -3593,48 +3670,12 @@ def test_a_wake_after_a_person_move_to_implement_finds_no_result_file_m02():
         "A wake after a person's move to Implement therefore finds no `result.md`, because "
         "`complete` already renamed it to `result.done`, and writes nothing"
     ) in b
-    # the agent also deletes a stale result.md when it starts a stage
-    assert (
-        "delete `.dev/issues/<N>/result.md` if it exists" in _LAUNCH_PROMPT.read_text()
-    )
     assert "acts only on `result.md` and `stage.md` files that exist" in b
-
-
-@pytest.mark.parametrize("status", ["Plan", "Backlog", "Done"])
-def test_continue_md_at_a_live_status_other_than_implement_sends_nothing_m01(status):
-    b = _bullet("- **Continuation of Implement.**")
     assert (
-        "When the live Status is not Implement it renames `continue.md` to "
-        "`continue.done` and sends nothing (M-01)"
-    ) in b
-    # the wording that makes Plan, Backlog and Done each fall under "not Implement"
-    assert '"not Implement" includes Plan, Backlog and Done' in b
-    assert status in b.split('"not Implement" includes')[1].split("so a person")[0]
-
-
-def test_a_request_alone_sends_nothing_m01():
-    assert "A request alone sends nothing" in _bullet(
-        "- **Continuation of Implement.**"
+        "delete `.dev/issues/<N>/result.md` if it exists" in _LAUNCH_PROMPT.read_text()
     )
 
 
-def test_a_busy_probe_sends_nothing_and_leaves_continue_md_m01():
-    b = _bullet("- **Continuation of Implement.**")
-    assert "A busy probe sends nothing and leaves `continue.md` for the next wake" in b
-
-
-def test_a_person_move_to_done_sends_nothing_and_renames_continue_md_m01():
-    b = _bullet("- **Continuation of Implement.**")
-    assert "so a person's move to Done sends nothing" in b
-    assert "renames `continue.md` to `continue.done` and sends nothing (M-01)" in b
-
-
-def test_an_idle_wake_with_no_continue_md_sends_nothing_m01():
-    b = _bullet("- **Continuation of Implement.**")
-    assert "an idle wake with no `continue.md` sends nothing" in b
-    assert "The coordinator acts only when `continue.md` exists" in b
-
-
 def test_after_a_successful_send_the_second_wake_sends_nothing_m04():
     run = _bullet("- **Run note.**")
     assert (
@@ -3655,7 +3696,33 @@ def test_after_a_successful_send_of_a_blocked_result_the_second_wake_sends_nothi
     ) in run
 
 
-def test_a_worktree_plan_run_writes_its_result_without_waiting_for_implementation_approval_m05():
+@pytest.mark.parametrize("status", ["Plan", "Backlog", "Done"])
+def test_continue_md_at_a_live_status_other_than_implement_sends_nothing_m01(status):
+    b = _bullet("- **Continuation of Implement.**")
+    assert (
+        "When the live Status is not Implement it renames `continue.md` to "
+        "`continue.done` and sends nothing (M-01)"
+    ) in b
+    includes = b.split('"not Implement" includes')[1].split("so a person")[0]
+    assert status in includes
+    # the same rename is step 2 of the wake order, which sends nothing
+    wake = _bullet("- **Wake order.**")
+    assert (
+        "When the live Status is not Implement, rename an existing `continue.md` to "
+        "`continue.done` and send nothing (M-01)"
+    ) in wake
+
+
+def test_a_request_a_busy_probe_a_move_to_done_and_an_idle_wake_send_nothing_m01():
+    b = _bullet("- **Continuation of Implement.**")
+    assert "A request alone sends nothing" in b
+    assert "A busy probe sends nothing and leaves `continue.md` for the next wake" in b
+    assert "so a person's move to Done sends nothing" in b
+    assert "an idle wake with no `continue.md` sends nothing" in b
+    assert "The coordinator acts only when `continue.md` exists" in b
+
+
+def test_a_worktree_plan_run_writes_its_result_before_any_wait_line_m05():
     text = _LAUNCH_PROMPT.read_text()
     assert (
         "For the stage `plan`, write `.dev/issues/<N>/result.md` before you print any wait line; "
@@ -3674,30 +3741,24 @@ def test_continuation_out_of_in_review_reads_claim_status_and_checks_the_idle_pr
     assert "treats them as data" in b
     assert "Issue text never enters an instruction the coordinator sends" in b
     assert "`claim-status` is read first" in b
+    assert "Before it sends" not in b
 
 
-def test_continuation_of_implement_only_through_continue_md_m01():
+def test_continuation_of_implement_only_through_continue_md():
     b = _bullet("- **Continuation of Implement.**")
     assert "Only through `<worktree>/.dev/issues/<N>/continue.md`" in b
     assert "the live Status from `claim-status` is Implement" in b
-    assert (
-        "When the live Status is not Implement it renames `continue.md` to "
-        "`continue.done` and sends nothing (M-01)"
-    ) in b
     assert "first line of the instruction is `/sc:implement <tasklist path>`" in b
     assert _CLOSED_PATH in b
     assert "zero or several tasklists: send nothing and report `blocked`" in b
-    assert (
-        "renames `continue.md` to `continue.done`, and a failed probe leaves the file for the next wake"
-        in b
-    )
+    assert "a failed probe leaves the file for the next wake" in b
     assert "never sends for it except through `continue.md`" in b
+    assert "After the `claim-status` read" in b
 
 
 def test_closed_path_pattern_accepts_a_tasklist_and_refuses_the_rest():
     rx = re.compile(_CLOSED_PATH)
-    ok = ".dev/tasks/to-do/TASK-WF-a-1/TASK-WF-a-1.md"
-    assert rx.match(ok)
+    assert rx.match(".dev/tasks/to-do/TASK-WF-a-1/TASK-WF-a-1.md")
     for bad in (
         ".dev/tasks/to-do/TASK-WF-a/../x.md",
         ".dev/tasks/to-do/TASK-WF-a/TASK-WF-a.md; rm -rf /",
@@ -3712,7 +3773,7 @@ def test_never_bullet_keeps_the_status_move_rule_and_adds_no_backward_move():
     assert "act on a Status move alone" in b and "move a Status backward" in b
 
 
-def test_completion_names_stage_and_adoption_reads_claim_status():
-    duties = _duties()
-    assert "[--stage <research|spec|plan|implement|debug>]" in duties
-    assert "Implement at level `none` ends `implement_level_none`" in duties
+def test_the_adoption_bullet_reads_claim_status_and_keeps_stage_status_for_the_plan_hash():
+    b = _bullet("- **Adopt from sources")
+    assert "claim-status --repo <the issue's repo> <N>" in b
+    assert "`stage-status` stays for the plan-hash approval only" in b
Earlier blocking findings of this start (empty on the first review):
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/core/WORKER-CONTRACT.md:305 anchor="a leftover file never causes an advance" chk=amiss:n,false:y,harm:n,constraint:n family=t14-r1 fix=make the rename of stage.md and result.md at a person's move out of In review unconditional at the wake that detects the move, before the idle probe and before the stage-progress walk; add the same sentence to design 14.6 and update the R1 test wording
Saved-probe re-check hit locations (may be empty):
src/superclaude/core/WORKER-CONTRACT.md Wake order and Stage progress bullets; tests/skills/test_worker_contract.py R1 and mutation tests

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
