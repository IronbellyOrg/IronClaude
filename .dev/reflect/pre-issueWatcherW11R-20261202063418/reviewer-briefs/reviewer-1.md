## T1 card excerpt

## Root cause / deviation section

1. The plan's task order is consistent with its dependencies: 1,2 -> 3; 4 -> 5, 8; 6 -> 7, 11; 3,5,6,7,8 -> 9; 5,6 -> 10; 9 -> 12; 10 -> 13. No cycle.
2. Parsed-unmapped IDs R-1 and T-11 (source.md): the plan implements R-1 in Tasks 2 and 3 without writing the label R-1; the matcher is exact-string, so this is a labelling gap, not a content gap. T-11 is named in the source only; the plan has no task text that carries the label.
3. Inferred rows INF-002 (D-2, one revalidation per cycle), INF-004 (D-4, launch_prompt in the entry), INF-005 (D-5, prompt equality), INF-007 (D-8, extracted helpers) sit just under the 0.6 containment limit. Tasks 4 and 9 state the behaviour in different words; no row looks absent in substance.
4. Tasks 3 and 7 both add rows to REASON_TABLE and edit the same pinned lists in tests/issue_watch/test_audit.py, and Task 7 does not depend on Task 3. Sequential execution makes this safe; each task must re-read the pinned lists before editing.
5. Task 1 requires a red run on unchanged code and saves it at ./artifacts/t1-red.log; Task 3 requires a green run at ./artifacts/t3-green.log. Both are checkable on disk.

Return one reflection card in your reply (the orchestrator saves it). Begin with a line `persona: analyzer`. List findings as `F<n> [Blocking|Medium|Note] <claim>` with a file:line citation each and the consequence (what changes if the text is corrected). Blocking only for Decision, Missing or Safety consequences, and say which. Audit only what is supplied here plus what you can Read, Grep or Glob under the worktree. A zero-finding result is valid if you state what you checked. End with `calibrated self-confidence: <0-1>`.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-02T06:28:44Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-819 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-819

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/source.md:130-180

````markdown
## 4. Behaviour

### 4.1 Gate

`launch.AUTO_RETRY_ALLOWED = False`, a module constant with the same docstring pattern as `GOVERNED_LEVELS_ALLOWED` (`launch.py:49-62`): no config key or environment variable is the switch; it is flipped only by a reviewed commit that also removes the skip from a coupling test (section 7.1). `_recover_unknown` returns at once when it is False. With the gate False the cycle, store and `status` behave as today apart from the schema number, the two new null-by-default keys (plus the migration stamp) and the new `retry_state` fields in `status` (requirement FR-10). One more difference: the first launch writes `launch_prompt` into the entry at every gate setting, because the binding must exist before anyone opens the gate.

### 4.2 The recovery pass

`Cycle._recover_unknown(self)` runs once per cycle, under the store lock, after `_discover`.

1. Return at once if `launch.AUTO_RETRY_ALLOWED` is False.
2. Build the work list from `self.doc.entries`: entries with `record.retry_due(e, now) is None` and `e.launch_cwd == str(cfg.worktree)` (and that directory exists), in ascending issue number. These tests read no GitHub data, so an ineligible entry costs nothing and never blocks another.
3. For each entry in the list, in order:
   1. Stop the pass if `self.halt` is set or `self.deadline.timeout_for(...)` is None.
   2. Marker read: `github.marker_comments` through `self._val` (a failed read raises `_Skip("marker_unreadable")`: defer and go to the next entry). A hit (`self._hit(markers, e.pending_at, None, rearmed)` as `cycle.py:1126`) calls `self._claim(c, None)` (T-10), writes a decision line `claimed`, and goes to the next entry. No replay, no store spend.
   3. This entry is the one revalidated this cycle (D-2). Build `c = _Cand(n, issue=None, entry=e, approval=<stored>)` (4.3), call `self._replay(c)`, and **stop the pass** whatever the result.
4. `_replay` runs the steps of 4.4. The cycle then continues to `_candidates`, which breaks at once if `self.halt` was set.

Entries counted as "examined" for the considered-time rotation (`self.examined`, `record.set_considered`, `record.py:833-840`) are not touched by the pass; that rotation is for discovered issues and prunes everything else.

### 4.3 What `_replay` needs that `_Cand` does not have

Two small type changes, both VERIFIED to be safe by reading the code:

- `_Cand.issue` (`cycle.py:548`) is `DiscoveredIssue`. An undiscovered issue has none. Change it to `DiscoveredIssue | None`. The only reader that needs a value is `_approve` (`cycle.py:954-974`, it reads `c.issue.labels`), and the pass never calls `_approve`.
- `_revalidate` compares the re-read approval with `c.approval.approval_event_id` and asserts `c.approval is not None` (`cycle.py:1214, 1226-1230`). The pass builds the stored approval as `predicates.ApprovalResult(approved=True, reason=None, approver_id=e.approver_id, approval_event_id=e.approval_event_id, approved_at=e.approved_at)` (`predicates.py:181-189`), so `_revalidate` checks that the approval the first launch used is still the live one; a newer approval makes `revalidation_failed`, which is a definite no.

`_revalidate` with `c.item` None skips its Status/Pipeline comparison (`cycle.py:1240-1244`), returns the live item and checks the Implement source rule against `c.seen_prior`; the pass sets `c.seen_prior = self.doc.seen_status.get(n)` as `_examine` does (`cycle.py:1097`).

### 4.4 `_replay(c)` step by step

Mirrors `_launch` (`cycle.py:1261-1369`) so a reader can check one against the other.

| Step | Action | On failure |
|---|---|---|
| 1 | dry run: record decision `retry_due`, set `self.would_launch = n`, write nothing, return (D-12 below) | none |
| 2 | `orca = self._find_orca_or_skip()` (the probe; `cycle.py:1271-1287`) | `budget_exhausted` skip: defer; `orca_not_found` stop, as `_launch` |
| 3 | `item = self._revalidate(c)` | `_Transient`: defer (no write). `_Skip("revalidation_failed")` or an owner or Project skip: definite no, go to step 3a |
| 3a | definite no: `T-14` with reason `retry_not_attempted`, save, decision line, return | none |
| 4 | `expected = launch.build_claim_prompt(n, item.status_name, item.pipeline_name)`; `ValueError` or `expected != e.launch_prompt`: definite no, step 3a with the skip reason `retry_stage_changed` | |
| 5 | ship gate: `not launch.GOVERNED_LEVELS_ALLOWED` and `item.pipeline_name` not in `(None, "None")`: skip `level_gated`, defer (the gate may be reopened) | |
| 6 | `self._origin_gate()`: store disabled (`_Stop("disabled_mid_cycle")`), `launch_allowed()` false (`_Skip("budget_exhausted")`), origin check (`_Stop("origin_mismatch")`); same text as `cycle.py:1300-1318` minus the day cap | as `_launch` |
| 7 | `T-14` with reason `retry_started`; `self._save()`; `c.marked = True` | a failed save raises `OSError` that the cycle already handles as `state_dir_unwritable` (`cycle.py:1382-1383`); no process started |
| 8 | if `not self.deadline.launch_allowed()` after the save: put the previous document back, save, `_Skip("budget_exhausted")` (the retry is not spent), as `cycle.py:1344-1350` | |
| 9 | `outcome = launcher.retry(orca, cfg.worktree, e.launch_prompt, e.operation_id, LAUNCH_TIMEOUT_S)` | |
| 10 | `T-15` from `outcome`; set `self.halt = True`; `launched` sets `self.launched_issue`, any other result sets `self.attempted_issue`; `self._cond(reason)` | |

D-12 (dry run): a dry run reaches step 1 only for an entry that passed the local filter and the marker read; it records one decision line with reason `retry_due` and sets `would_launch`, so the existing dry-run summary (`cycle.py:1465`, `cli.py:140-143`) shows it. It writes neither the store nor the shadow file, and adds nothing to `shadow_launches`, so `first_run` keeps passing (requirement FR-14, `first_run.py:272-306`).

The replay uses the first launch's 120-second timeout unclamped (`LAUNCH_TIMEOUT_S`, `cycle.py:40`). A replay that starts just before the 120-second cut-off may end near 240 seconds, before the final write; that is the same exposure the first launch has today and is accepted (requirements FR-7).

````

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/source.md:264-307

````markdown
### 4.9 Root cause and remediation of the Implement re-arm hazard

Owner answer OQ-IMPL, 2026-12-02: no separate defect issue; the root-cause debug and the remediation are part of W11. This section is the trace and the fix. Everything below was read in the code on 2026-12-02; nothing was run, so the first step of the work is a test that fails on today's code (4.9.3). The watcher ships disabled and has never run live (design line 3), so the defect has not hit a real issue.

**Symptom.** After an Implement launch ends `unknown`, and the session did start, the watcher can launch a second Implement session for the same issue. It needs no replay: today's code does it.

#### 4.9.1 Trace

1. A person moves the issue to Implement. `_launch` records `seen_status[n] = Implement` in the same save as `pending` (`cycle.py:1334-1342`).
2. The launch reply is lost, so the outcome is `unknown`. `_launch` then puts the earlier source Status back into `seen_status` (`cycle.py:1359-1361`, `record.restore_seen_status`, `record.py:803-815`). The reason in its docstring: `reset` keeps `seen_status`, and Implement is not a source Status, so a retry after `reset` would be refused as `implement_source_invalid`.
3. The session did start and posts its claim marker. `_examine` finds it and runs T-10, so the entry is `claimed` (`cycle.py:1117-1127`, `record.py:689-721`). Nothing sets `seen_status` back to Implement.
4. The next cycle takes the `claimed` branch of `_examine` (`cycle.py:1101-1116`). The live Status is Implement. `_implement_gate` passes, because `seen_prior` is a source Status (`predicates.py:337-355`: Backlog, Ready or In review). `_rearm` runs: no own-login advance marker is newer than `seen_prior[1]` (`cycle.py:1040-1045`), and `implement_mover_check` finds the newest Status event is the person's move to Implement and authorizes it (`predicates.py:371-382`). `record.rearm` removes the claimed entry (`record.py:758-776`).
5. `_examine` goes on with no entry, and `_launch` starts a second Implement session.

**Root cause.** The re-arm decision asks "is the live Status Implement, from a source Status, moved by an approver". It never asks "is this move newer than the launch it would repeat". The only thing that told the first move from a later one was `seen_status == Implement`, and step 2 removes that on purpose. A normal launch is safe only because the step 1 record survives; the `unknown` path breaks that invariant. A replay that ends in `claimed` (W11) takes the same road.

**Repairs considered.**

| Repair | Verdict |
|---|---|
| Put `seen_status` back to Implement at T-10 | Rejected. It needs to know the launch was an Implement launch (older entries lack the prompt), and it patches one road only |
| Skip Implement entries in the W11 pass (the first version of D-8) | Rejected. It leaves the hazard for the no-replay road (marker found, then `claimed`), which exists today |
| Never restore `seen_status` after `unknown` | Rejected. It re-creates the refused retry after `reset` that the restore was written to prevent |
| **A re-arm needs a move newer than the launch** | **Chosen (R-1).** It fixes the decision, not one data field; it needs no knowledge of which road led to `claimed` |

#### 4.9.2 Remediation R-1

- `predicates.py` gains `implement_move_newer(events: Iterable[StatusEvent], project_id: str, since: datetime) -> bool`. It uses the same rule as `implement_mover_check` (`predicates.py:371-390`): only Status events of the configured Project count, the newest by `created_at` decides. It returns True only when that newest event's `created_at` is later than `since`.
- `since` is `entry.pending_at`, or `entry.updated_at` when `pending_at` is null (an entry made by T-11, a claim marker with no launch behind it), plus the existing clock-skew allowance `SKEW_WARN_S` (`cycle.py:805-810`), because GitHub stamps the event and the watcher stamps `pending_at` on different clocks. The value of `SKEW_WARN_S` was not read for this document; the design stage reads it before use.
- `_rearm` (`cycle.py:1027-1062`) calls it after `implement_mover_check` and before `record.rearm`. A False result raises `_Skip("implement_move_not_newer")`. Because it runs before `record.rearm`, the store is unchanged by a refusal, which is the rule the comment at `cycle.py:1046-1049` states.
- `audit.REASON_TABLE` gains `implement_move_not_newer` as a skip with exit 0, beside `implement_mover_unauthorized` (`audit.py:88-92`).
- `restore_seen_status` stays as it is (step 2 is correct when no session ran).

What changes for a person: a person who moves a claimed issue to Implement again, after the launch, re-arms it as before. A person who wants a re-arm and whose last move to Implement is older than the launch must move the issue out of Implement and back in.

#### 4.9.3 How the root cause is proved, then fixed

1. Write the failing test first, on today's code: an Implement launch ends `unknown`; the marker appears; T-10 gives `claimed`; the next cycle sees the same Implement move. Expected after the fix: a skip `implement_move_not_newer`, no re-arm, no second launch. On today's code it must fail with a second launch. That failure is the proof of the root cause.
2. Write the passing-direction test: a person's later move to Implement still re-arms (the existing re-arm cases must still pass).
3. Write the W11 variant: a replay ends `launched`, then `claimed`, and no re-arm follows.
4. Make the change of 4.9.2.

**Open risks.** (i) Existing re-arm tests may place their Status events earlier than the entry's `pending_at`; their fixtures then need later event times. The number of such tests was not counted. (ii) Event times have whole-second resolution, so a re-arm move made within the skew allowance after a launch is refused until the person moves the issue out and back in. (iii) GitHub's ordering of events at the same second is not read here.

````

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/TASK-WF-issueWatcherW11R-20261202-062844.md:25-56

````markdown
## Phase 1: Prove and repair the Implement re-arm defect

## Task 1: Add the failing root-cause test for the Implement re-arm defect

In `tests/issue_watch/test_cycle.py`, add `test_implement_launch_unknown_then_claimed_is_not_rearmed_by_the_same_move`. It follows section 4.9.3, step 1, of ./source.md: an Implement launch ends `unknown` (the fake launcher returns an unknown outcome, and `_launch` puts the earlier source Status back into `seen_status`, `cycle.py:1359-1361`); the entry's claim marker then appears and a cycle records `claimed` (T-10); the next cycle sees the live Project Status still Implement, moved by an approver at a time before the entry's `pending_at`. Build the scenario from the helpers the existing re-arm cases in that file already use (find them with a search for `rearm` and `Implement` in `tests/issue_watch/test_cycle.py`). The test asserts the post-fix behaviour: a skip with reason `implement_move_not_newer`, the entry still `claimed`, no second launch call on the fake launcher. Run the test on the unchanged code and keep its output.

Acceptance criteria:
- `tests/issue_watch/test_cycle.py` contains the test named above, and it uses only the existing fakes (no real Orca, no network).
- On the code as it stands before Task 3, the test fails because a second launch is made; the run output is saved at `./artifacts/t1-red.log` and names the failing assertion. This failure is the proof of the root cause in ./source.md section 4.9.1.
- Every other test in `tests/issue_watch/test_cycle.py` has the same result as before the task was started.

## Task 2: Add `implement_move_newer` to the predicates

In `src/superclaude/cli/issue_watch/predicates.py`, add `implement_move_newer(events: Iterable[StatusEvent], project_id: str, since: datetime) -> bool` next to `implement_mover_check` (`predicates.py:371`). It uses the same event rule: only Status events of the configured Project count, and the newest by `created_at` decides, a later position in `events` winning a tie. It returns True only when that newest event's `created_at` is later than `since`; with no event for the Project it returns False. If it helps, factor the newest-event selection into a private helper that both functions call, without changing the result of `implement_mover_check` (its one production caller is `_rearm`, `cycle.py:1027`, and two tests call it at `tests/issue_watch/test_predicates.py:766` and `:770`). Add a matrix test in `tests/issue_watch/test_predicates.py` beside `test_implement_mover_check_matrix__i891`.

Acceptance criteria:
- `implement_move_newer` exists with the signature above and a docstring that states the rule.
- The new matrix test covers: no events, events for another Project only, newest event older than `since`, newest event equal to `since` (False), newest event later (True), and two events with the same `created_at` where the later position wins.
- `uv run pytest tests/issue_watch/test_predicates.py -q` passes, including the unchanged `implement_mover_check` tests.

## Task 3: Refuse a re-arm whose Implement move is not newer than the launch

Depends on: Task 1, Task 2

In `_rearm` (`src/superclaude/cli/issue_watch/cycle.py:1027-1062`), after the call to `implement_mover_check` and before `record.rearm`, require `predicates.implement_move_newer(status_events, cfg.project_id, since)` where `since` is the entry's `pending_at`, or its `updated_at` when `pending_at` is None, plus the clock-skew allowance `SKEW_WARN_S` (read its value in `cycle.py` first; it is used near line 809). When it returns False, raise `_Skip("implement_move_not_newer")`; because this happens before `record.rearm`, the store is unchanged by a refusal. Add `"implement_move_not_newer": ("skip", 0)` to `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py` beside the other `implement_*` skips (`audit.py:88-92`), and update the two pinned lists in `tests/issue_watch/test_audit.py` (near lines 85 and 154). Then update every existing re-arm test in `tests/issue_watch/test_cycle.py` whose Status event is dated at or before its entry's `pending_at`, so each one models a real later move. Add the passing-direction test: a later move to Implement still re-arms.

Acceptance criteria:
- The Task 1 test now passes; the run output is saved at `./artifacts/t3-green.log`.
- A new test shows a person's move to Implement made after the launch (later than `pending_at` plus the allowance) still re-arms the entry.
- In the refusal test, the bytes of `dispatch.json` are identical before and after the cycle, which is the rule stated in the comment at `cycle.py:1046-1049`.
- `uv run pytest tests/issue_watch/test_cycle.py tests/issue_watch/test_predicates.py tests/issue_watch/test_audit.py -q` passes.

````

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/TASK-WF-issueWatcherW11R-20261202-062844.md:117-130

````markdown
## Task 9: Add the recovery pass and the replay

Depends on: Task 3, Task 5, Task 6, Task 7, Task 8

In `src/superclaude/cli/issue_watch/cycle.py` add `_recover_unknown(self)` and `_replay(self, c)` exactly as the source's sections 4.2 to 4.4 and 4.7 specify, and call `_recover_unknown` in `_steps` after `_discover` and before `_candidates` (`cycle.py:758-772`). `_recover_unknown` returns at once when `launch.AUTO_RETRY_ALLOWED` is False; builds the work list from `self.doc.entries` with `record.retry_due(e, now) is None` and `e.launch_cwd == str(cfg.worktree)` (that directory existing), in ascending issue number; reads the claim marker for each entry through `github.marker_comments` and `self._val` (an unreadable marker defers that entry; a hit calls `self._claim(c, None)` and writes a `claimed` decision line); and stops after the first entry that reaches revalidation. `_replay` builds `_Cand(n, issue=None, entry=e, approval=<ApprovalResult from the stored approver_id, approval_event_id and approved_at>)` with `c.seen_prior = self.doc.seen_status.get(n)`, then runs the ten steps of the source's 4.4 table: dry-run report (`retry_due` decision, `would_launch` set, nothing written); `_find_orca_or_skip`; `_revalidate` (a transient read defers with no write; a definite no closes the allowance with T-14 reason `retry_not_attempted`); prompt equality, where `launch.build_claim_prompt(n, item.status_name, item.pipeline_name)` must equal the entry's `launch_prompt` (else T-14 `retry_not_attempted` with the skip reason `retry_stage_changed`) and `PROMPT_PATTERN` must match it; the ship gate (`level_gated`, deferred); `_origin_gate`; T-14 `retry_started` and `self._save()`; the second `launch_allowed()` check that restores the previous document without spending the retry; `launcher.retry(orca, cfg.worktree, e.launch_prompt, e.operation_id, LAUNCH_TIMEOUT_S)`; T-15 from the outcome, then `self.halt = True`, `launched_issue` or `attempted_issue`, and `self._cond(reason)`. Add the tests listed under Acceptance criteria to `tests/issue_watch/test_cycle.py`, `tests/issue_watch/test_crash_injection.py` and `tests/issue_watch/test_shadow_acceptance.py` (and `test_first_run.py` where the dry-run bytes are checked).

Acceptance criteria:
- With the gate False, a cycle behaves as before (`test_retry_gate_closed_is_today`: outputs equal today's apart from the schema number, the new keys and the new status fields); the tests that exercise the pass set the gate to True with `monkeypatch`.
- Named cases pass: `test_retry_first_lost_then_retry_launched`, `test_retry_also_lost`, `test_retry_refused_unknown_id`, `test_retry_skipped_marker_present`, `test_retry_write_ahead_crash`, `test_retry_never_reaches_failed_state` (no reply reaches `failed`, `abandoned` or T-4), `test_marker_read_failure_defers_unspent`, `test_retained_undiscovered_entry_requires_all_current_guards`, `test_one_replay_halts_all_dispatch`, `test_returned_recovery_text_is_never_executed`.
- Probe cases pass: a stale prompt slot gives `retry_no_prompt` with no replay; stage drift after approval closes the allowance with `retry_stage_changed`; two `unknown` entries, the first closed by a definite no and the second replayed in the next cycle; a clock step does not open a second replay; a malformed id never reaches Orca; and the source's section 4.9.3 step 3 variant: a replay ends `launched`, then `claimed`, and no re-arm follows.
- Crash cases (before the T-14 save, after it, during the replay, before the final save) show at most one replay across restarts.
- A dry run leaves the bytes of the store and the shadow file unchanged, prints "would retry", and adds nothing to `shadow_launches`; `test_first_run.py` still passes.
- `uv run pytest tests/issue_watch -q` passes.

````

### src/superclaude/cli/issue_watch/cycle.py:1027-1062

````python
    def _rearm(self, c: _Cand, e: Entry) -> None:
        """An approver's move to Implement re-arms a ``claimed`` entry (B1 to B4).

        Order of the checks: the coordinator's own move (advance marker), then the
        Status mover (``implement_mover_unauthorized``), then the re-arm itself.
        """
        d, cfg = self.deps, self.deps.config
        assert self.doc is not None and c.seen_prior is not None
        markers = self._val(
            github.advance_marker_comments(
                d.runner, self.budget, c.n, self._tf, repo=cfg.repo
            )
        )
        if predicates.advance_marker_newer(
            markers,  # type: ignore[arg-type]
            self.login or "",
            c.seen_prior[1],
        ):
            raise _Skip("implement_coordinator_move")
        # The shared login hides the coordinator's own moves from the actor, so the
        # advance marker above tells them apart; every other move must be an
        # approver's (issue 891 follow-up). This runs before ``record.rearm``, so a
        # refusal leaves the store as it was.
        status_events = self._val(
            github.status_events(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        why = predicates.implement_mover_check(
            status_events,  # type: ignore[arg-type]
            cfg.project_id,
            self.approvers,
        )
        if why is not None:
            raise _Skip(why)
        before = self.doc.rearmed.get(c.n)
        self._set(record.rearm(self.doc, c.n, self.now()))
        c.undo = (e, before)
````

## Coverage slice

| Requirement | Source line | Status | Tasks | Method |
|---|---|---|---|---|
| T-14 | 23 | covered | [5, 9, 12] | exact |
| T-15 | 23 | covered | [5, 9, 12] | exact |
| T-10 | 67 | covered | [1] | exact |
| T-4 | 82 | covered | [9] | exact |
| R-1 | 287 | UNMAPPED | [] | none |
| T-11 | 292 | UNMAPPED | [] | none |
| INF-002: How many entries the pass revalidates per cycle | At most one | 18 | UNMAPPED | [] | none |
| INF-004: Option a: a nullable `launch_prompt` in the entry, written in the `mar | 20 | UNMAPPED | [] | none |
| INF-005: After `_revalidate` returns the live Project item, rebuild the prompt  | 21 | UNMAPPED | [] | none |
| INF-007: re-arming a `claimed` entry needs a Project Status move newer than the | 24 | UNMAPPED | [] | none |
