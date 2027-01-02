"""Crash-window recovery for the ``sc:pr-submit`` core (spec §12.1 / INV-007).

On ``--resume``, state is reconstructed from the authoritative JSONL. If the latest
event for an idempotency key is ``push_initiated`` with no matching ``push_completed``
(the crash window), the monitor MUST NOT create another commit or push until it
queries the remote for ``target_sha`` and branches three ways:

- **A (reachable)** → append ``push_completed{recovered:true}``, then resume at
  ``S5A_RETRIGGER_REVIEW`` when no ``rereview_requested`` event is yet attributable to
  the landed push's cycle (the crash fell between push and re-trigger, so the re-trigger
  comment still needs posting — V1.1 / OQ-1), else ``S5_AWAITING_REREVIEW`` (the re-trigger
  already went out — avoid a double-post, INV-R1);
- **B (not reachable)** → append ``push_aborted_or_not_landed{recovered:true}``,
  re-drive the push for the SAME cycle **without recomputing the fix**;
- **C (ambiguous tip)** → ``HALT_HUMAN`` with the original fields + observed remote SHA.

A record with ``final_fix`` (the one final Medium fix) differs: landed resumes at
``S6_REPLYING``, and an ambiguous tip is treated as not landed, with no halt.

Core purity: the LIVE remote query is performed by the SKILL/script; this module
DECIDES the branch from data, consuming the remote-reachability result as an input.
It contains no shell or version-control command tokens.

Push kinds (issue #305): a push record may carry ``kind`` (``fix``, ``merge``,
``sync`` or ``ci``; absent means ``fix``) and ``base_sha``. The recovery events copy
both only when present, so a legacy record yields byte-equal events.
``resolve_crash_window_plan`` runs the unchanged three-way resolution and maps its
result through ``conflicts.crash_resume_plan``: ``fix``, ``merge`` and absent keep
today's states, while ``sync`` and ``ci`` re-enter the Wave 8 CI wait and never
resume into ``S4_PUSHING``, ``S5A_RETRIGGER_REVIEW`` or ``S5_AWAITING_REREVIEW``.
For a conflict cycle that is still open, Branch A, Branch C and every halt
directive close it once with ``sync_concluded{recovered: true}``; Branch B leaves
the close to the SKILL after the re-driven push.
"""

from __future__ import annotations

from .conflicts import ResumePlan, crash_resume_plan, is_conflict_cycle
from .models import (
    BRANCH_AMBIGUOUS,
    BRANCH_LANDED,
    BRANCH_NOT_LANDED,
    EventType,
    MonitorState,
)
from .run_log import RunLog

# Branch outcomes.
BRANCH_A_LANDED = BRANCH_LANDED
BRANCH_B_NOT_LANDED = BRANCH_NOT_LANDED
BRANCH_C_AMBIGUOUS = BRANCH_AMBIGUOUS


def resume(run_log_path) -> dict:
    """Reconstruct state from a run-log path's JSONL (the NFR-6 authority rule).

    ``run_log_path`` is a run-log file, or a folder holding exactly one
    ``monitor-run-<PR>.jsonl``. A path that does not exist raises
    ``FileNotFoundError``; nothing is created on disk.
    """
    from pathlib import Path

    path = Path(run_log_path)
    if not path.exists():
        raise FileNotFoundError(f"no run log at {path}")
    if path.is_dir():
        logs = sorted(path.glob("monitor-run-*.jsonl"))
        if len(logs) != 1:
            raise ValueError(f"expected one run log in {path}, found {len(logs)}")
        path = logs[0]
    output_dir = path.parent
    # Recover the PR number from the filename ``monitor-run-<PR>.jsonl`` when present.
    pr_number = 0
    if path.name.startswith("monitor-run-") and path.name.endswith(".jsonl"):
        try:
            pr_number = int(path.name[len("monitor-run-") : -len(".jsonl")])
        except ValueError:
            pr_number = 0
    rl = RunLog(pr_number, output_dir)
    return rl.rebuild_state()


def detect_crash_window(run_log: RunLog) -> dict | None:
    """Return the dangling ``push_initiated`` event (no matching ``push_completed``), or None.

    Matches on ``idempotency_key``: a ``push_initiated`` whose key has no later
    ``push_completed`` (or ``push_aborted_or_not_landed``) is the crash window.
    A later ``push_initiated`` reopens a finalized key when its ``kind`` is
    ``fix``, ``ci`` or absent (a re-driven push that may have crashed again);
    ``sync`` and ``merge`` keys stay finalized, so those re-drives are not retried.
    """
    initiated: dict[str, dict] = {}
    finalized: set[str] = set()
    for ev in run_log.read_events():
        key = ev.get("idempotency_key")
        if not key:
            continue
        et = ev.get("event_type")
        if et == EventType.PUSH_INITIATED.value:
            initiated[key] = ev
            if ev.get("kind") in (None, "fix", "ci"):
                finalized.discard(key)
        elif et in (
            EventType.PUSH_COMPLETED.value,
            EventType.PUSH_ABORTED_OR_NOT_LANDED.value,
        ):
            finalized.add(key)
    for key, ev in initiated.items():
        if key not in finalized:
            return ev
    return None


def resolve_crash_window(
    run_log: RunLog,
    dangling: dict,
    *,
    remote_reachable: bool | None,
    observed_remote_sha: str | None = None,
) -> tuple[str, MonitorState]:
    """Resolve a crash window from the LIVE remote-reachability result (INV-007 3-way).

    ``remote_reachable`` is the result of the SKILL's live remote query (NOT computed
    here): ``True`` = the ``target_sha`` is reachable from the remote branch tip
    (Branch A); ``False`` = the remote still lacks the commit (Branch B); ``None`` =
    the tip moved to an unrelated SHA, ambiguous (Branch C). Returns
    ``(branch, resume_state)`` and appends the appropriate recovery event.
    """
    common = {
        k: dangling[k]
        for k in (
            "run_id",
            "cycle_id",
            "idempotency_key",
            "pre_push_sha",
            "target_sha",
            "target_branch",
            "target_remote",
            "kind",
            "base_sha",
            "final_fix",
        )
        if k in dangling
    }
    final_fix = bool(dangling.get("final_fix"))
    if final_fix and remote_reachable is None:
        # The final fix never halts on a moved tip: it re-enters as not landed, and the
        # pre-push head guard refuses the push, so replies and the CI wait still finish.
        remote_reachable = False

    if remote_reachable is True:
        # Branch A: the push landed — synthesize the missing completion.
        run_log.append(
            {
                "event_type": EventType.PUSH_COMPLETED.value,
                "recovered": True,
                **common,
            }
        )
        # OQ-1 (V1.1 / FR-8): a push does NOT auto-trigger an Augment re-review — the
        # S5a re-trigger comment must be posted first. If NO re-trigger comment is yet
        # attributable to THIS landed push's cycle (no ``rereview_requested`` event for
        # the dangling cycle_id), the crash happened BETWEEN the push and the re-trigger
        # post, so resume at ``S5A_RETRIGGER_REVIEW`` to POST the re-trigger (otherwise
        # the monitor would wait forever at S5 for a re-review the App was never asked
        # for, burning the timeout budget). If the re-trigger WAS already emitted for
        # this cycle, resume at ``S5_AWAITING_REREVIEW`` (avoid a double-post — INV-R1).
        # Attribution requires a KNOWN cycle_id that matches. When the dangling
        # push carries no cycle_id we CANNOT attribute a prior re-trigger to it, so
        # fail safe to "not emitted" → resume at S5A_RETRIGGER_REVIEW and (re)post the
        # re-trigger. Treating an unknown cycle_id as "already emitted" (the prior
        # ``cycle_id is None or ...`` short-circuit) could strand the monitor at S5
        # waiting for a re-review that was never requested. A possibly-duplicate
        # re-trigger comment is benign; a forever-wait is not.
        if final_fix:
            # No re-review is ever requested for the final fix: reply and resolve.
            return BRANCH_A_LANDED, MonitorState.S6_REPLYING
        cycle_id = dangling.get("cycle_id")
        retrigger_emitted = cycle_id is not None and any(
            ev.get("event_type") == EventType.REREVIEW_REQUESTED.value
            and ev.get("cycle_id") == cycle_id
            for ev in run_log.read_events()
        )
        resume_state = (
            MonitorState.S5_AWAITING_REREVIEW
            if retrigger_emitted
            else MonitorState.S5A_RETRIGGER_REVIEW
        )
        return BRANCH_A_LANDED, resume_state

    if remote_reachable is False:
        # Branch B: not landed — re-drive the push for the SAME cycle WITHOUT
        # recomputing the fix (the worktree edit is preserved; idempotent on fix_key).
        run_log.append(
            {
                "event_type": EventType.PUSH_ABORTED_OR_NOT_LANDED.value,
                "recovered": True,
                **common,
            }
        )
        return BRANCH_B_NOT_LANDED, MonitorState.S4_PUSHING

    # Branch C: ambiguous tip — HALT for a human with the original fields + observed SHA.
    run_log.append(
        {
            "event_type": EventType.TERMINAL_HALTED.value,
            "recovered": True,
            "reason": "ambiguous_remote_tip",
            "observed_remote_sha": observed_remote_sha,
            **common,
        }
    )
    return BRANCH_C_AMBIGUOUS, MonitorState.HALT_HUMAN


def resolve_crash_window_plan(
    run_log: RunLog,
    dangling: dict,
    *,
    remote_reachable: bool | None,
    observed_remote_sha: str | None = None,
) -> ResumePlan:
    """Kind-aware resume: run the unchanged three-way resolution, then map its
    result through conflicts.crash_resume_plan (fix/merge/absent keep today's
    state; sync/ci re-enter the Wave 8 CI wait, never S4/S5a/S5)."""
    branch, state = resolve_crash_window(
        run_log,
        dangling,
        remote_reachable=remote_reachable,
        observed_remote_sha=observed_remote_sha,
    )
    plan = crash_resume_plan(dangling, branch, state)
    cycle_id = dangling.get("cycle_id")
    open_cycle = run_log.rebuild_state()["open_conflict_cycle"]
    if (
        is_conflict_cycle(cycle_id)
        and open_cycle is not None
        and open_cycle.get("cycle_id") == cycle_id
    ):
        if plan.directive == "halt":
            outcome, reason, merge_sha = "halted", plan.reason, None
        elif branch == BRANCH_A_LANDED:
            outcome, reason, merge_sha = "pushed", None, dangling.get("target_sha")
        else:
            outcome = None  # Branch B: the SKILL closes the cycle after the re-drive
        if outcome is not None:
            run_log.append(
                {
                    "event_type": EventType.SYNC_CONCLUDED.value,
                    "cycle_id": cycle_id,
                    "outcome": outcome,
                    "merge_sha": merge_sha,
                    "record_path": None,
                    "dropped": [],
                    "reason": reason,
                    "recovered": True,
                }
            )
    return plan
