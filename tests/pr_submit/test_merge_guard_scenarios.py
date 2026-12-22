"""Scenario tests for the merge guard (issue #375) over a real run log and a fake ``gh``.

A small driver plays the part of the protocol (``refs/merge-guard.md``): it reads the
PR with ``scripts/set-draft-state.sh`` against a fake ``gh`` on ``PATH``, decides with
the pure functions of ``superclaude.pr_submit.merge_guard``, appends the guard events
to a real ``RunLog`` in a temporary directory, mutates with the script and settles.
The fake ``gh`` is the only PR: its draft flag, timeline count, head and state are
files, and the driver moves them the way a real push or a person would.

Only ``FakeGh``, its constants and the ``fake_gh`` fixture are imported from
``test_set_draft_state.py``, never a ``test_*`` function (pytest would collect it
twice). No test calls GitHub.
"""

from __future__ import annotations

import json
import shutil
from datetime import datetime, timedelta, timezone

import pytest

from superclaude.pr_submit import DetectionContract
from superclaude.pr_submit import merge_guard as mg
from superclaude.pr_submit.ci import classify_checks
from superclaude.pr_submit.fsm import (
    pr_head_ok,
    pr_open_ok,
    push_idempotency_key,
    transition,
)
from superclaude.pr_submit.models import MonitorState
from superclaude.pr_submit.recovery import detect_crash_window, resolve_crash_window
from superclaude.pr_submit.reviewers import (
    codex_security_review,
    fresh_poll_evidence,
    pending_retriggers,
    retrigger_phrase,
)
from superclaude.pr_submit.run_log import RunLog
from tests.pr_submit.test_codex_security_review import HEAD as PROBE_HEAD
from tests.pr_submit.test_codex_security_review import REAL_RECEIPT, REAL_SUMMARY
from tests.pr_submit.test_set_draft_state import HEAD, REPO, FakeGh


@pytest.fixture
def fake_gh(tmp_path):
    for tool in ("bash", "jq"):
        if shutil.which(tool) is None:
            pytest.skip(f"{tool} is not on PATH")
    return FakeGh(tmp_path)


PR = 7
TARGET = "b" * 40
BRANCH = "feature"
A = mg.GuardAction


class Guarded:
    """One run of the guard protocol over the fake PR."""

    def __init__(
        self,
        tmp_path,
        gh,
        *,
        mode=mg.GuardMode.DRAFT,
        ordinal=3,
        name="run",
        is_draft=False,
        state="OPEN",
        reviewers=("augment",),
        timeout=1800,
        branch_present=True,
    ):
        self.gh = gh
        self.branch_present = (
            branch_present  # whether the head branch is still on origin
        )
        self.mode = mode
        self.ordinal = ordinal
        self.reviewers = tuple(reviewers)  # the CONFIGURED review streams
        self.timeout = timeout  # seconds: the absolute post-ready deadline
        self.last_ready = None  # the JSON answer of the last ready call
        self.script_calls = []  # the arguments of every set-draft-state.sh call
        self.log = RunLog(PR, tmp_path / name)
        self.run_id = "run-1"
        self.state = state
        self.head = HEAD
        self.transitions = 0
        self.auto_merge = False  # whether the fake PR has auto-merge armed
        self.sleeps = []  # backoff delays the driver would have slept, in seconds
        self.merge_seen = None  # the first merge_seen line of this run (issue 1593)
        self.last_exit_read = None  # the read of the latest exit report
        self.sync(is_draft=is_draft)  # every run starts from its own fake PR
        self.mark = len(gh.calls())

    # --- the fake PR ---------------------------------------------------------
    def sync(self, is_draft=None):
        self.gh.configure(
            state=self.state,
            is_draft=self.gh.is_draft() if is_draft is None else is_draft,
            head=self.head,
            auto_merge=self.auto_merge,
            transitions=self.transitions,
        )

    def calls(self):
        """The fake-``gh`` calls made since this run started."""
        return self.gh.calls()[self.mark :]

    def ready_calls(self):
        """The calls that mark the PR ready: ``pr ready`` without ``--undo``."""
        return [
            c for c in self.calls() if c.startswith("pr ready") and "--undo" not in c
        ]

    def person_toggles(self, to_draft: bool):
        """Someone else flips the draft state: the timeline gains an event."""
        self.transitions += 1
        self.sync(is_draft=to_draft)

    # --- reading -------------------------------------------------------------
    def script(self, *args):
        """Run ``set-draft-state.sh`` (``--expect-head`` and the rest pass straight through)."""
        self.script_calls.append(args)
        return self.gh.run("--pr", str(PR), "--repo", REPO, *args)

    @property
    def active(self):
        return self.mode == mg.GuardMode.DRAFT and self.ordinal >= 3

    def read(self):
        run = self.script("--read")
        if run.returncode != 0:
            return mg.GuardRead(ok=False)
        j = run.json
        read = mg.GuardRead(
            ok=j["ok"],
            state=j["state"],
            is_draft=j["isDraft"],
            head_sha=j["headRefOid"],
            auto_merge_armed=j["autoMergeRequest"],
            transitions=j["transitions"],
            complete=j["complete"],
        )
        # issue 1593: the first successful merged read of the run is kept for the exit report,
        # whichever step made it (the window, a checkpoint or the exit itself)
        if self.merge_seen is None and mg.merged_read(read):
            self.merge_seen = f"merge_seen: pr={PR} repo={REPO} state=MERGED"
        return read

    def live_read(self):
        """A read for the decision: inert settings never read the PR."""
        return self.read() if self.active else mg.GuardRead(ok=False)

    def events(self):
        return self.log.read_events()

    def types(self):
        return [e["event_type"] for e in self.events()]

    def guard(self):
        return mg.fold_draft_guard(self.events())

    def of_type(self, event_type):
        return [e for e in self.events() if e["event_type"] == event_type]

    # --- the run log ---------------------------------------------------------
    def append(self, event_type, **fields):
        return self.log.append(
            {"event_type": event_type, "run_id": self.run_id, **fields}
        )

    def key(self, cycle, to):
        earlier = [
            e
            for e in self.of_type("draft_guard_requested")
            if e["cycle_id"] == cycle and e["to"] == to
        ]
        return f"guard:{self.run_id}:{cycle}:{to}:a{len(earlier) + 1}"

    def request(
        self,
        cycle,
        to,
        first_read=None,
        *,
        purpose=None,
        expected_head=None,
        watermark=None,
        deadline=None,
        original_is_draft=None,
    ):
        """Append a request. Every keyword is optional and absent when not passed."""
        key = self.key(cycle, to)
        fields = {}
        if first_read is not None:
            fields = {
                "timeline_baseline": first_read.transitions,
                "original_is_draft": first_read.is_draft,
            }
        optional = {
            "purpose": purpose,
            "expected_head": expected_head,
            "watermark": watermark,
            "deadline": deadline,
            "original_is_draft": original_is_draft,
        }
        fields.update({k: v for k, v in optional.items() if v is not None})
        self.append(
            "draft_guard_requested",
            cycle_id=cycle,
            to=to,
            idempotency_key=key,
            **fields,
        )
        return key

    def settle(self, cycle, to, key, outcome, **fields):
        self.append(
            "draft_guard_settled",
            cycle_id=cycle,
            to=to,
            idempotency_key=key,
            outcome=outcome,
            **fields,
        )

    def mutate(
        self,
        cycle,
        to,
        *,
        attempts,
        first_read=None,
        between=None,
        settle=True,
        purpose=None,
        expected_head=None,
    ):
        """request -> script -> settle, retried up to ``attempts`` times."""
        for attempt in range(1, attempts + 1):
            key = self.request(
                cycle,
                to,
                first_read if attempt == 1 else None,
                purpose=purpose,
                expected_head=expected_head if attempt == 1 else None,
            )
            run = self.script("--to", to)
            ok = run.returncode == 0 and run.json["ok"]
            if ok:
                changed = run.json["changed"]
                if changed:
                    self.transitions += 1
                    self.sync()
                if settle:
                    self.settle(cycle, to, key, "confirmed", changed=changed)
                return True
            self.settle(cycle, to, key, "failed", changed=False)
            if between is not None and attempt == 1:
                between()
        return False

    # --- the protocol steps --------------------------------------------------
    def engage(self, cycle):
        guard = self.guard()
        read = self.live_read()
        d = mg.engage_decision(
            mode=self.mode, ordinal=self.ordinal, cycle_id=cycle, guard=guard, read=read
        )
        if d.action == A.ENGAGE:
            first = read if guard is None else None
            extra = {}
            if first is not None and cycle == mg.RUN_CYCLE:
                # The attach path of Wave 0 records the head the run starts from.
                extra = {"purpose": "attach", "expected_head": read.head_sha}
            if not self.mutate(cycle, "draft", attempts=1, first_read=first, **extra):
                self.append("terminal_halted", reason="draft_guard_unavailable")
        elif d.action == A.HALT_UNAVAILABLE:
            self.append("terminal_halted", reason="draft_guard_unavailable")
        elif d.action == A.HALT_PR_NOT_OPEN:
            self.append("terminal_halted", reason="pr_not_open")
        elif d.action == A.REBIND:
            self.settle(
                cycle, "draft", None, "confirmed", changed=False, cause=d.reason
            )
        elif d.action in (A.SKIP_ALREADY_DRAFT, A.SKIP_USER_OVERRIDE):
            self.settle(
                cycle,
                "draft",
                None,
                "skipped",
                cause=d.cause,
                original_is_draft=read.is_draft,
                timeline_baseline=read.transitions,
            )
        return d

    def edit(self, cycle):
        if "terminal_halted" not in self.types():
            self.append("fix_applied", cycle_id=cycle)

    def pre_push(self):
        """The Pre-push step: the PR must be OPEN before ``push_decision``."""
        if not self.active:
            return True
        read = self.read()
        if not read.ok or read.state != "OPEN":
            self.append("terminal_halted", reason="pr_not_open")
            return False
        return True

    def open_check(self):
        """The Wave 6 open check (issue 1153): the PR must be OPEN and its head branch on origin.

        It runs in every guard mode and at every ordinal that reaches the push, so it never
        reads ``self.active`` and never goes through ``self.script``: the state comes from the
        fake ``gh`` directly, and the printed branch line is built from HEAD and BRANCH.
        """
        view = self.gh.gh("pr", "view", str(PR), "--repo", REPO, "--json", "state")
        state = json.loads(view.stdout)["state"] if view.returncode == 0 else None
        refs = f"{HEAD}\trefs/heads/{BRANCH}\n" if self.branch_present else ""
        if pr_open_ok(state, BRANCH, refs):
            return True
        self.append(
            "terminal_halted",
            reason="pr_not_open",
            pr_state=state,
            remote_branch=bool(refs),
        )
        return False

    def exit_report(self):
        """The exit's one live read, and the ``merge_seen`` line of the run (issue 1593).

        Returns the line when a successful read of this run showed a merge (an earlier read of the
        window, or this exit read), else ``None``. A failed exit read does not erase an earlier
        verified merge; it stays in ``last_exit_read`` and is reported apart. It is a plain read:
        no event, no push, no draft or ready call.
        """
        self.last_exit_read = self.read()
        return self.merge_seen

    def push_start(self, cycle, target=TARGET):
        self.append("push_decision", cycle_id=cycle)
        key = push_idempotency_key(self.run_id, cycle, HEAD, BRANCH)
        self.append(
            "push_initiated",
            cycle_id=cycle,
            idempotency_key=key,
            pre_push_sha=HEAD,
            target_sha=target,
            target_branch=BRANCH,
            kind="fix",
        )
        return key

    def push_land(self, cycle, key, target=TARGET):
        self.head = target
        self.sync()
        self.append(
            "push_completed",
            cycle_id=cycle,
            idempotency_key=key,
            pre_push_sha=HEAD,
            target_sha=target,
            target_branch=BRANCH,
            kind="fix",
        )

    def push(self, cycle, target=TARGET):
        self.push_land(cycle, self.push_start(cycle, target), target)

    def rereview(self, cycle, reviewer="augment"):
        self.append("rereview_requested", cycle_id=cycle, reviewer=reviewer)

    def status(self):
        halts = [
            e
            for e in self.of_type("terminal_halted")
            if e.get("reason") == "draft_guard_unavailable"
        ]
        if halts:
            return "unavailable"
        return mg.guard_status(self.guard(), self.mode, self.ordinal)

    # --- resume --------------------------------------------------------------
    def resume_inputs(self):
        events = self.events()
        guard = mg.fold_draft_guard(events)
        return {
            "guard": guard,
            "pending": mg.pending_requests(events),
            "published": mg.held_cycle_published(events, guard),
        }

    def reconcile(self, decision):
        request = self.resume_inputs()["pending"][-1]
        cycle, to, key = request["cycle_id"], request["to"], request["idempotency_key"]
        if decision.reason == "resume_reconciled":
            self.settle(cycle, to, key, "confirmed", changed=True, cause=decision.cause)
        elif decision.reason == "not_applied":
            self.settle(cycle, to, key, "skipped", cause=decision.cause)

    def resume_dangling_push(self, remote_reachable, observed=None):
        """Crash recovery over the real run log: detect, resolve, return the branch."""
        dangling = detect_crash_window(self.log)
        assert dangling is not None
        branch, _state = resolve_crash_window(
            self.log,
            dangling,
            remote_reachable=remote_reachable,
            observed_remote_sha=observed,
        )
        return branch, dangling

    # --- the whole-run guard: create, checkpoint, final release, post-ready ---
    def create_draft(self):
        """Wave 0 after ``pr create --draft``: one read, then the owned-draft record."""
        read = self.read()
        readable = (
            read.ok
            and read.state == "OPEN"
            and read.is_draft is True
            and read.complete
            and isinstance(read.transitions, int)
        )
        if not readable:
            self.append("terminal_halted", reason="draft_guard_unavailable")
            return None
        key = self.request(
            mg.RUN_CYCLE,
            "draft",
            read,
            purpose=mg.PURPOSE_CREATED_DRAFT,
            expected_head=read.head_sha,
            original_is_draft=False,  # the PR did not exist before this run
        )
        self.settle(
            mg.RUN_CYCLE,
            "draft",
            key,
            "confirmed",
            changed=False,
            cause=mg.PURPOSE_CREATED_DRAFT,
        )
        return read

    def checkpoint(self):
        """A hold-never-release checkpoint: read, decide, act on the answer."""
        d = mg.checkpoint_decision(
            mode=self.mode,
            ordinal=self.ordinal,
            guard=self.guard(),
            read=self.live_read(),
        )
        if d.action == A.SKIP_USER_OVERRIDE:
            self.settle(mg.RUN_CYCLE, "draft", None, "skipped", cause=d.cause)
        elif d.action == A.HALT_PR_NOT_OPEN:
            self.append("terminal_halted", reason="pr_not_open")
        return d

    # The facts of FinalEvidence, built from the run log and one live read with the
    # rules of the design's section 6.4. A fact the driver cannot compute stays None.
    def _stream_events(self, events, reviewer, live_head):
        """Event positions of one stream; a review answers only for the live head."""

        def at(event_type, **match):
            return [
                i
                for i, e in enumerate(events)
                if e["event_type"] == event_type
                and all(e.get(k) == v for k, v in match.items())
            ]

        return {
            "starts": at("rereview_requested", reviewer=reviewer),
            "pushed": [
                i
                for i in at("rereview_requested", reviewer=reviewer)
                if events[i].get("cycle_id") != mg.RUN_CYCLE
            ],
            "done": [
                i
                for i in at("review_detected", reviewer=reviewer)
                if events[i].get("head_sha") == live_head
            ],
            "absent": at("reviewer_absent", reviewer=reviewer),
        }

    def _reviews_unanswered(self, events, live_head):
        count = 0
        for reviewer in self.reviewers:
            s = self._stream_events(events, reviewer, live_head)
            if not s["starts"]:
                continue
            last = s["starts"][-1]
            if s["done"] and s["done"][-1] > last:
                continue
            if s["absent"] and s["absent"][-1] > last:
                continue  # absent until activity newer than the absent record
            count += 1
        return count

    def _rereview_pending(self, events, live_head):
        for reviewer in self.reviewers:
            s = self._stream_events(events, reviewer, live_head)
            if not s["pushed"]:
                continue
            absent = s["absent"] and (not s["done"] or s["done"][-1] < s["absent"][-1])
            if absent:
                continue
            if not s["done"] or s["done"][-1] < s["pushed"][-1]:
                return True
        return False

    @staticmethod
    def _threads(events):
        verified = [e for e in events if e["event_type"] == "finding_verified"]
        fixed = {
            e.get("thread_id")
            for e in events
            if e["event_type"] == "route_decision" and e.get("route") == "fix"
        }
        resolved = {
            e.get("thread_id") for e in events if e["event_type"] == "thread_resolved"
        }
        blocking = sum(
            1
            for e in verified
            if e.get("thread_id") in fixed and e.get("thread_id") not in resolved
        )
        roots = {
            e.get("comment_id")
            for e in events
            if e["event_type"] in ("finding_verified", "finding_unverified")
            or (e["event_type"] == "route_decision" and e.get("route") == "report")
        }
        replied = {
            e.get("comment_id") for e in events if e["event_type"] == "reply_posted"
        }
        return blocking, len(roots - replied - {None})

    @staticmethod
    def _pushes_unconfirmed(events):
        settled = {
            e.get("idempotency_key")
            for e in events
            if e["event_type"] in ("push_completed", "push_aborted_or_not_landed")
        }
        return sum(
            1
            for e in events
            if e["event_type"] == "push_initiated"
            and e.get("idempotency_key") not in settled
        )

    @staticmethod
    def ci_proof(payload, wait_sha, live_head):
        """``(ci_green_sha, ci_vacuous)`` from a CI wait payload (section 6.4).

        The poll script's ``checks`` list is the required list (all checks when no
        check is required) and its state is ``clean`` with an empty list only when both
        reads parsed as empty arrays. A proof needs a dict payload, a non-empty
        ``head_sha`` equal to the wait SHA and the live head, and a list under
        ``checks``; anything else proves nothing.
        """
        if not isinstance(payload, dict):
            return None, False
        head = payload.get("head_sha")
        if not head or head != wait_sha or head != live_head:
            return None, False
        checks = payload.get("checks")
        if not isinstance(checks, list):
            return None, False
        if checks:
            clean = classify_checks(payload, wait_sha=wait_sha, expect_checks=True)
            return (head, False) if clean == "clean" else (None, False)
        return None, payload.get("state") == "clean"

    def evidence(
        self,
        *,
        read=None,
        ci_payload=None,
        wait_sha=None,
        **overrides,
    ):
        """``FinalEvidence`` from the run log; any field can be overridden by keyword.

        ``security_review`` is ``absent`` when Codex is not a configured stream and
        ``unobservable`` otherwise, because this harness holds no poll payload; a scenario
        overrides it with the result of ``codex_security_review`` over a payload it builds.
        """
        read = read if read is not None else self.read()
        events = self.events()
        live_head = read.head_sha
        wait = wait_sha if wait_sha is not None else live_head
        if ci_payload is None:
            ci_payload = {
                "pr": PR,
                "head_sha": live_head,
                "source": "ci",
                "state": "clean",
                "checks": [{"name": "unit", "state": "SUCCESS", "bucket": "pass"}],
            }
        green, vacuous = self.ci_proof(ci_payload, wait, live_head)
        blocking, unanswered = self._threads(events)
        detected = [
            e
            for e in events
            if e["event_type"] == "review_detected" and e.get("head_sha")
        ]
        facts = {
            "reviews_unanswered": self._reviews_unanswered(events, live_head),
            "rereview_pending": self._rereview_pending(events, live_head),
            "threads_blocking": blocking,
            "threads_unanswered": unanswered,
            "pushes_unconfirmed": self._pushes_unconfirmed(events),
            "security_review": (
                "unobservable" if "codex" in self.reviewers else "absent"
            ),
            "ci_green_sha": green,
            "ci_vacuous": vacuous,
            "final_head_reviewed": (
                all(e["head_sha"] == live_head for e in detected) if detected else None
            ),
            "unverified_medium_plus_count": sum(
                1
                for e in events
                if e["event_type"] == "finding_unverified"
                and e.get("severity") in ("Critical", "High", "Medium")
            ),
        }
        facts.update(overrides)
        return mg.FinalEvidence(**facts)

    def _ready_call(self, *, between=None, **evidence_overrides):
        """One ready request and call (a retry re-decides on fresh evidence first)."""
        watermark = datetime.now(timezone.utc)
        deadline = watermark + timedelta(seconds=self.timeout)
        for attempt in (1, 2):
            guard = self.guard()
            key = self.request(
                mg.RUN_CYCLE,
                "ready",
                purpose=mg.PURPOSE_FINAL,
                watermark=watermark.strftime("%Y-%m-%dT%H:%M:%SZ"),
                deadline=deadline.strftime("%Y-%m-%dT%H:%M:%SZ"),
            )
            run = self.script("--to", "ready", "--expect-head", guard["expected_head"])
            if run.returncode == 0 and run.json["ok"]:
                changed = run.json["changed"]
                if changed:
                    self.transitions += 1
                    self.sync()
                self.settle(mg.RUN_CYCLE, "ready", key, "confirmed", changed=changed)
                self.last_ready = run.json
                return True
            self.settle(mg.RUN_CYCLE, "ready", key, "failed", changed=False)
            self.last_ready = run.json
            if attempt == 1:
                if between is not None:
                    between()
                again = mg.final_release_decision(
                    mode=self.mode,
                    ordinal=self.ordinal,
                    guard=self.guard(),
                    read=self.live_read(),
                    evidence=self.evidence(**evidence_overrides),
                )
                if again.action != A.RELEASE:
                    return False
        self.append("terminal_halted", reason="draft_guard_release_failed")
        return False

    def final_release(self, *, between=None, **overrides):
        """The end-of-run decision and, on ``RELEASE``, the one ready call."""
        read = self.live_read()
        decision = mg.final_release_decision(
            mode=self.mode,
            ordinal=self.ordinal,
            guard=self.guard(),
            read=read,
            evidence=self.evidence(read=read, **overrides),
        )
        if decision.action == A.RELEASE:
            self._ready_call(between=between, **overrides)
        elif decision.action == A.SKIP_USER_OVERRIDE:
            self.settle(mg.RUN_CYCLE, "ready", None, "skipped", cause=decision.cause)
        elif decision.action == A.HALT_PR_NOT_OPEN:
            self.append("terminal_halted", reason="pr_not_open")
        return decision

    def post_ready(self, outcome):
        """A post-ready outcome: ``ENGAGE`` re-drafts the owned PR (retried once)."""
        decision = mg.post_ready_decision(
            guard=self.guard(), read=self.live_read(), outcome=outcome
        )
        if decision.action == A.ENGAGE:
            self.mutate(
                mg.RUN_CYCLE, "draft", attempts=2, purpose=mg.PURPOSE_POST_READY
            )
        elif decision.action == A.SKIP_USER_OVERRIDE:
            self.settle(mg.RUN_CYCLE, "draft", None, "skipped", cause=decision.cause)
        elif decision.action == A.HALT_PR_NOT_OPEN:
            self.append("terminal_halted", reason="pr_not_open")
        return decision

    # --- the window, the triggers, the dispositions and the exit -------------
    def window_outcome(self, *, findings=0, pending=False, rounds_left=True):
        """The post-ready outcome from a live read and the facts the window collected."""
        read = self.read()
        if not read.ok:
            return mg.post_ready_outcome(
                auto_merge_armed=None,
                head_moved=None,
                findings=findings,
                rounds_left=rounds_left,
                pending=pending,
            )
        return mg.post_ready_outcome(
            auto_merge_armed=read.auto_merge_armed,
            head_moved=read.head_sha != self.guard()["expected_head"],
            findings=findings,
            rounds_left=rounds_left,
            pending=pending,
        )

    def terminal(self, event_type, reason=None):
        fields = {} if reason is None else {"reason": reason}
        self.append(event_type, **fields)

    def finish_clean(self):
        """Send ``clean`` only for a finalized run: no failed ready call, no unanswered review."""
        guard = self.guard()
        evidence = self.evidence()
        clean = bool(
            guard
            and guard["phase"] == "released"
            and guard["release_cause"] == "final"
            and guard["failed_mutations"] == 0
            and evidence.reviews_unanswered == 0
            and evidence.rereview_pending is False
        )
        if clean:
            self.terminal("terminal_clean")
        return clean

    def last_terminal(self):
        """``(event_type, reason)`` of the last terminal event, or ``None``."""
        events = [e for e in self.events() if e["event_type"].startswith("terminal_")]
        return (events[-1]["event_type"], events[-1].get("reason")) if events else None

    # The skill's mapping of a window outcome that re-drafts to the run's exit
    # (design section 6.5); the decisions themselves are the core's.
    WINDOW_EXITS = {
        "findings_capped": ("terminal_max_rounds", None),
        "pending": ("terminal_timeout", "post_ready_window_timeout"),
        "head_moved": ("terminal_halted", "pr_head_mismatch"),
        "auto_merge_armed": ("terminal_halted", "auto_merge_armed"),
    }

    def window_exit(self, outcome):
        """Re-draft for an outcome that ends the run, then record the exit status."""
        decision = self.post_ready(outcome)
        if outcome == "clean":
            self.finish_clean()
        elif decision.action == A.ENGAGE and outcome in self.WINDOW_EXITS:
            self.terminal(*self.WINDOW_EXITS[outcome])
        return decision

    BACKOFF = (5, 10, 20)

    def window_unreadable(self, outcome="findings_fixable"):
        """The timeline cannot be read in the window: retry with backoff, then halt."""
        used = 0
        decision = self.post_ready(outcome)
        for delay in self.BACKOFF:
            if decision.reason != "timeline_unreadable" or used + delay > self.timeout:
                break
            self.sleeps.append(delay)  # recorded, never slept
            used += delay
            decision = self.post_ready(outcome)
        if decision.reason == "timeline_unreadable":
            self.terminal("terminal_halted", "timeline_unreadable")
            return "ready, not clean, not re-drafted: timeline_unreadable"
        return None

    def initial_triggers(self, cells=None):
        """Wave 1 triggers: one comment per configured stream whose cell is not ``no``.

        Returns ``(posted, blockers)``; a ``no`` stream posts nothing and is named.
        """
        cells = cells or {}
        if not self.active:
            return [], []
        posted, blockers = [], []
        todo = pending_retriggers(self.events(), mg.RUN_CYCLE, list(self.reviewers))
        for reviewer in todo:
            if cells.get(reviewer, "unknown") == "no":
                blockers.append(reviewer)
                continue
            body = retrigger_phrase(None, reviewer)
            self.gh.gh(
                "api",
                "--method",
                "POST",
                f"repos/{REPO}/issues/{PR}/comments",
                "-f",
                f"body={body}",
            )
            self.rereview(mg.RUN_CYCLE, reviewer)
            posted.append(reviewer)
        return posted, blockers

    def comment_posts(self):
        return [c for c in self.calls() if c.startswith("api --method POST")]

    def dispositions(self, findings):
        """Wave 8b: a reply for every finding root without one, then the resolves.

        ``findings`` are dicts with ``comment_id``, ``thread_id``, ``severity``,
        ``verified`` and ``fixed``. A verified Medium-or-higher finding that was not
        fixed is answered but its thread stays open.
        """
        posted = []
        for f in findings:
            if not self.log.check_idempotent("replied_comment_ids", f["comment_id"]):
                continue
            high = f["severity"] in ("Critical", "High", "Medium")
            if f["verified"] and f["fixed"]:
                text = f"fixed in {TARGET}"
            elif f["verified"] and not high:
                text = "not changed: Low/Nit, report-only"
            elif f["verified"]:
                text = "not changed: verified Medium or higher, left open"
            else:
                text = "not established: read the cited lines, no defect shown"
            self.gh.gh(
                "api",
                "--method",
                "POST",
                f"repos/{REPO}/pulls/{PR}/comments/{f['comment_id']}/replies",
                "-f",
                f"body={text}",
            )
            self.append("reply_posted", comment_id=f["comment_id"], body=text)
            posted.append((f["comment_id"], text))
            stays_open = f["verified"] and high and not f["fixed"]
            if not stays_open and self.log.check_idempotent(
                "resolved_thread_ids", f["thread_id"]
            ):
                self.append("thread_resolved", thread_id=f["thread_id"])
        return posted

    def resume_report(self):
        """A resume after a terminal event is read-only: one read, no mutation."""
        if self.last_terminal() is None:
            return None
        read = self.read()
        return {"state": read.state, "is_draft": read.is_draft, "head": read.head_sha}

    def resume_run(self, *, branch=None):
        """``--resume`` for the whole-run guard: no edit count, target or cycle id."""
        inputs = self.resume_inputs()
        return mg.resume_decision(
            mode=self.mode,
            ordinal=self.ordinal,
            guard=inputs["guard"],
            read=self.read(),
            pending=inputs["pending"],
            dangling_branch=branch,
            published=inputs["published"],
        )


# --- helpers shared by the assertions ---------------------------------------


def ready_calls(gh):
    """The calls that mark the PR ready: ``pr ready`` without ``--undo``."""
    return [c for c in gh.calls() if c.startswith("pr ready") and "--undo" not in c]


def assert_never_readied(gh):
    """No ``pr ready`` without ``--undo``: the PR is never made ready."""
    assert [c for c in ready_calls(gh) if "--undo" not in c] == []


def assert_scoped(calls):
    """Every fake-``gh`` call names the resolved repo: ``--repo`` or a ``repos/`` path."""
    assert calls
    for call in calls:
        assert f"--repo {REPO}" in call or f"repos/{REPO}/" in call, call


def engaged(tmp_path, gh, cycle=mg.RUN_CYCLE, name="run", **kw):
    """An attached PR the guard just made a draft (the attach path of Wave 0)."""
    run = Guarded(tmp_path, gh, name=name, **kw)
    assert run.engage(cycle).action == A.ENGAGE
    assert gh.is_draft() is True
    return run


def full_cycle(run, cycle="fix-1"):
    """Engage (once) -> edit -> push -> re-trigger of one fix cycle: it never releases."""
    run.engage(mg.RUN_CYCLE)
    run.edit(cycle)
    run.push(cycle)
    run.rereview(cycle)


# --- the twelve tests ---------------------------------------------------------


def test_guard_modes_ordinals_and_resume_authority(fake_gh, tmp_path):
    inert = [
        (mg.GuardMode.DRAFT, 0),
        (mg.GuardMode.DRAFT, 1),
        (mg.GuardMode.DRAFT, 2),
        (mg.GuardMode.OFF, 3),
    ]
    for index, (mode, ordinal) in enumerate(inert):
        run = Guarded(tmp_path, fake_gh, mode=mode, ordinal=ordinal, name=f"i{index}")
        d = run.engage(mg.RUN_CYCLE)
        assert d.action == A.NOOP and d.reason in ("mode_off", "ordinal")
        assert run.pre_push() is True
        assert run.events() == []
        assert mg.guard_status(run.guard(), mode, ordinal) == "off"
        # The end-of-run steps are inert as well: no read and no call.
        assert run.checkpoint().action == A.NOOP
        assert run.final_release().action == A.NOOP
        assert run.events() == []
        assert run.ready_calls() == []
    assert fake_gh.calls() == []  # no call at all, so no `pr ready`
    assert ready_calls(fake_gh) == []

    # A guard held by an earlier run is reported, not touched, below 3 and with off.
    held = engaged(tmp_path, fake_gh, name="held")
    before = len(fake_gh.calls())
    for mode, ordinal in inert:
        held.mode, held.ordinal = mode, ordinal
        d = held.resume_run()
        assert d.action == A.REPORT_HELD and d.reason == "held_report"
        assert mg.guard_status(held.guard(), mode, ordinal) == "held"
    held.mode, held.ordinal = mg.GuardMode.DRAFT, 3
    assert held.resume_run().action == A.NOOP
    assert fake_gh.is_draft() is True
    assert [c for c in fake_gh.calls()[before:] if c.startswith("pr ready")] == []

    # A settled guard is not reported as held; only the final decision settled it.
    held.push("fix-1")
    assert held.final_release().action == A.RELEASE
    held.mode = mg.GuardMode.OFF
    assert held.resume_run().action == A.NOOP
    assert held.status() == "released"


def test_attach_and_create_preserve_preexisting_draft(fake_gh, tmp_path):
    run = Guarded(tmp_path, fake_gh, is_draft=True)
    d = run.engage(mg.RUN_CYCLE)
    assert d.action == A.SKIP_ALREADY_DRAFT and d.cause == "already_draft"
    settled = run.of_type("draft_guard_settled")
    assert [(e["outcome"], e["cause"], e["original_is_draft"]) for e in settled] == [
        ("skipped", "already_draft", True)
    ]
    assert run.guard()["phase"] == "disabled"
    assert run.guard()["original_is_draft"] is True
    # Every later step is inert: the PR is never made ready, in this cycle or the next.
    run.edit("fix-1")
    run.push("fix-1")
    assert run.final_release().reason == "off"
    assert run.checkpoint().reason == "not_held"
    assert run.post_ready("findings_fixable").reason == "not_final"
    assert run.engage(mg.RUN_CYCLE).reason == "disabled"
    assert run.ready_calls() == []
    assert_never_readied(fake_gh)
    assert fake_gh.is_draft() is True
    assert run.status() == "off"

    # A PR this run created is the other case: the run owns its draft from the start.
    mine = created(tmp_path, fake_gh, name="mine")
    assert mine.guard()["original_is_draft"] is False
    assert mine.guard()["owned_draft"] is True and mine.guard()["run_owned"] is True
    assert mine.guard()["phase"] == "held" and mine.ready_calls() == []


def test_guard_engages_at_routed_finding_once_per_cycle(fake_gh, tmp_path):
    # The guard engages once, at create; a fix cycle makes only checkpoints.
    run = created(tmp_path, fake_gh)
    requests = run.of_type("draft_guard_requested")
    assert [(e["cycle_id"], e["to"], e["purpose"]) for e in requests] == [
        ("run", "draft", "created_draft")
    ]
    assert requests[0]["timeline_baseline"] == 0
    assert requests[0]["original_is_draft"] is False
    assert requests[0]["expected_head"] == HEAD

    cycle = mg.fix_cycle_id("fix", mg.next_cycle_number(run.events(), "fix"))
    assert cycle == "fix-1"
    assert run.checkpoint().reason == "held_ok"
    run.edit(cycle)
    run.push(cycle)
    assert run.checkpoint().reason == "held_ok"
    second = mg.fix_cycle_id("fix", mg.next_cycle_number(run.events(), "fix"))
    assert second == "fix-2"
    run.edit(second)
    run.push(second)
    assert run.checkpoint().reason == "held_ok"
    ci = mg.fix_cycle_id("ci", mg.next_cycle_number(run.events(), "ci"))
    assert ci == "ci-1"
    run.edit(ci)
    run.push(ci)
    assert run.checkpoint().reason == "held_ok"
    assert len(run.of_type("draft_guard_requested")) == 1

    # A guard held under `run` never rebinds: a cycle that reached the engage step
    # anyway gets already_held and logs nothing.
    for later in (cycle, second, ci):
        d = run.engage(later)
        assert (d.action, d.reason) == (A.NOOP, "already_held")
    assert len(run.of_type("draft_guard_requested")) == 1
    assert run.guard()["cycle_id"] == mg.RUN_CYCLE
    # A conflict cycle never engages, whatever the phase.
    for conflict in ("conflict-1", "sync-1"):
        d = run.engage(conflict)
        assert d.action == A.NOOP and d.reason == "conflict_cycle"
    assert run.ready_calls() == []
    assert run.guard()["phase"] == "held"
    assert fake_gh.is_draft() is True
    # A conflict cycle on a fresh run never engages and logs nothing.
    fresh = Guarded(tmp_path, fake_gh, name="fresh")
    assert fresh.engage("conflict-1").reason == "conflict_cycle"
    assert fresh.events() == []
    assert fresh.guard() is None and fresh.ready_calls() == []
    assert fresh.status() == "unavailable"


def test_acceptance_trace_event_order(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    run.edit("fix-1")
    run.push("fix-1")
    assert run.checkpoint().reason == "held_ok"
    run.rereview("fix-1")  # the re-trigger goes out while the PR is still a draft
    run.append("review_detected", reviewer="augment", head_sha=TARGET)
    assert run.final_release().action == A.RELEASE
    wanted = {
        "draft_guard_requested",
        "draft_guard_settled",
        "fix_applied",
        "push_completed",
        "rereview_requested",
    }
    trace = [
        (
            e["event_type"],
            e["to"] if e["event_type"] == "draft_guard_requested" else e.get("outcome"),
        )
        for e in RunLog(PR, tmp_path / "run").read_events()
        if e["event_type"] in wanted
    ]
    assert trace == [
        ("draft_guard_requested", "draft"),
        ("draft_guard_settled", "confirmed"),
        ("fix_applied", None),
        ("push_completed", None),
        ("rereview_requested", None),
        ("draft_guard_requested", "ready"),
        ("draft_guard_settled", "confirmed"),
    ]
    assert fake_gh.is_draft() is False
    assert run.status() == "released"


def test_guard_releases_only_after_publication_or_zero_edit_proof(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    # A zero-edit cycle is a checkpoint and nothing else: the PR stays a draft.
    assert run.checkpoint().reason == "held_ok"
    assert run.ready_calls() == [] and fake_gh.is_draft() is True
    assert run.guard()["phase"] == "held"
    # A confirmed push alone does not release either.
    run.edit("fix-1")
    run.push("fix-1")
    assert run.checkpoint().reason == "held_ok"
    assert run.ready_calls() == [] and fake_gh.is_draft() is True
    assert run.guard()["phase"] == "held"
    # Only the final decision releases, and it needs every push confirmed and the live
    # head to be the one the run pushed.
    key = run.push_start("fix-2")  # initiated, not landed
    d = run.final_release()
    assert (d.action, d.reason) == (A.HOLD, "push_unconfirmed")
    run.push_land("fix-2", key)
    run.head = "c" * 40  # someone pushed on top: the head is no longer the target
    run.sync()
    d = run.final_release()
    assert (d.action, d.reason) == (A.HOLD, "head_mismatch")
    assert fake_gh.is_draft() is True
    assert_never_readied(fake_gh)
    run.head = TARGET
    run.sync()
    d = run.final_release()
    assert (d.action, d.reason, d.cause) == (A.RELEASE, "final", "final")
    assert fake_gh.is_draft() is False
    assert run.guard()["phase"] == "released"
    assert run.types().count("push_completed") == 2

    # A run with no edit at all reaches the same decision and releases once.
    zero = created(tmp_path, fake_gh, name="zero")
    assert zero.ready_calls() == [] and fake_gh.is_draft() is True
    assert zero.final_release().action == A.RELEASE
    assert len(zero.ready_calls()) == 1
    assert "push_completed" not in zero.types()


def test_guard_holds_on_unpublished_or_uncertain_exits(fake_gh, tmp_path):
    def check(name, run, phases=("held",)):
        # The exit leaves the PR a draft the run owns, and the report says held.
        assert fake_gh.is_draft() is True, name
        assert run.status() == "held", name
        assert run.guard()["owned_draft"] is True, name
        assert run.guard()["phase"] in phases, name

    # Validation fails after engage, or the run halts before the push.
    run = engaged(tmp_path, fake_gh, name="validation")
    run.edit("fix-1")
    run.append("terminal_halted", reason="validation_failed")
    check("validation", run)
    assert run.ready_calls() == []

    # The push was rejected: push_initiated with no landing, then a halt.
    rejected = engaged(tmp_path, fake_gh, name="rejected")
    rejected.edit("fix-1")
    rejected.push_start("fix-1")
    rejected.append("terminal_halted", reason="push_rejected")
    check("rejected", rejected)
    assert rejected.ready_calls() == []

    # The push's landing is uncertain: the remote tip is unknown.
    ambiguous = engaged(tmp_path, fake_gh, name="ambiguous")
    ambiguous.edit("fix-1")
    ambiguous.push_start("fix-1")
    branch, _ = ambiguous.resume_dangling_push(None, observed="d" * 40)
    assert branch == "ambiguous"
    check("ambiguous", ambiguous)
    assert ambiguous.ready_calls() == []

    # The release could not be confirmed: the draft stays owned, the phase is its own.
    unconfirmed = engaged(tmp_path, fake_gh, name="unconfirmed")
    unconfirmed.edit("fix-1")
    unconfirmed.push("fix-1")
    fake_gh.flag("fail_ready")
    unconfirmed.final_release()
    fake_gh.flag("fail_ready", False)
    check("unconfirmed", unconfirmed, phases=("release_pending",))
    assert len(unconfirmed.ready_calls()) == 2  # the attempt and its one retry failed
    halt = unconfirmed.of_type("terminal_halted")[-1]
    assert halt["reason"] == "draft_guard_release_failed"
    assert unconfirmed.guard()["ready_calls"] == 0  # no ready call landed


def test_guard_engage_failure_blocks_edits(fake_gh, tmp_path):
    # The mutation fails: request, settled(failed), halt, no edit.
    fake_gh.flag("fail_ready")
    run = Guarded(tmp_path, fake_gh)
    run.engage(mg.RUN_CYCLE)
    run.edit("fix-1")
    types = run.types()
    assert types == [
        "draft_guard_requested",
        "draft_guard_settled",
        "terminal_halted",
    ]
    assert run.of_type("draft_guard_settled")[0]["outcome"] == "failed"
    assert run.of_type("terminal_halted")[0]["reason"] == "draft_guard_unavailable"
    assert "fix_applied" not in types
    assert fake_gh.is_draft() is False
    assert run.status() == "unavailable"
    assert run.ready_calls() == []

    # The read fails: no request exists, the halt reason still reports unavailable.
    fake_gh.flag("fail_ready", False)
    fake_gh.flag("fail_view")
    unread = Guarded(tmp_path, fake_gh, name="unread")
    d = unread.engage(mg.RUN_CYCLE)
    assert (d.action, d.reason) == (A.HALT_UNAVAILABLE, "read_failed")
    unread.edit("fix-1")
    assert unread.types() == ["terminal_halted"]
    assert unread.guard() is None
    assert mg.guard_status(unread.guard(), unread.mode, unread.ordinal) == "unavailable"
    assert unread.status() == "unavailable"
    assert unread.ready_calls() == []
    fake_gh.flag("fail_view", False)

    # The timeline is unreadable at engage: halt before any edit as well.
    fake_gh.flag("fail_timeline")
    blind = Guarded(tmp_path, fake_gh, name="blind")
    d = blind.engage(mg.RUN_CYCLE)
    assert (d.action, d.reason) == (A.HALT_UNAVAILABLE, "timeline_unreadable")
    blind.edit("fix-1")
    assert "fix_applied" not in blind.types()
    assert blind.status() == "unavailable"
    assert blind.ready_calls() == []
    assert fake_gh.is_draft() is False


def test_guard_release_failure_retries_once_and_reports(fake_gh, tmp_path):
    # Attempt 1 fails; before attempt 2 a person marks the PR ready: the script answers
    # changed false, which counts as confirmed once the final decision is run again.
    run = created(tmp_path, fake_gh)
    run.edit("fix-1")
    run.push("fix-1")
    fake_gh.flag("fail_ready")

    def person_readies():
        fake_gh.flag("fail_ready", False)
        run.person_toggles(False)

    d = run.final_release(between=person_readies)
    assert d.action == A.RELEASE
    keys = [e["idempotency_key"] for e in run.of_type("draft_guard_requested")]
    assert [k.rsplit(":", 1)[1] for k in keys if ":ready:" in k] == ["a1", "a2"]
    settles = run.of_type("draft_guard_settled")
    assert [(e["to"], e["outcome"]) for e in settles][1:] == [
        ("ready", "failed"),
        ("ready", "confirmed"),
    ]
    assert settles[-1]["changed"] is False
    guard = run.guard()
    assert guard["phase"] == "released" and guard["release_cause"] == "final"
    assert run.status() == "released"
    # A window that finds a fixable finding re-drafts the PR the run owns.
    d = run.post_ready("findings_fixable")
    assert (d.action, d.reason) == (A.ENGAGE, "post_ready_findings_fixable")
    assert fake_gh.is_draft() is True
    assert run.guard()["phase"] == "held" and run.status() == "held"

    # Both attempts fail: one retry only, the draft is still owned and reported held.
    fake_gh.flag("fail_ready", False)
    stuck = created(tmp_path, fake_gh, name="stuck")
    stuck.edit("fix-1")
    stuck.push("fix-1")
    fake_gh.flag("fail_ready")
    stuck.final_release()
    assert len(ready_requests(stuck)) == 2
    guard = stuck.guard()
    assert guard["phase"] == "release_pending" and guard["owned_draft"] is True
    assert guard["failed_mutations"] == 2
    assert stuck.status() == "held"
    assert stuck.guard()["ready_calls"] == 0
    assert fake_gh.is_draft() is True
    # A resume retries the release instead of engaging again.
    fake_gh.flag("fail_ready", False)
    d = stuck.resume_run()
    assert d.action == A.RETRY_RELEASE


def test_guard_external_toggle_and_roundtrip_disable(fake_gh, tmp_path):
    # A person marks the PR ready and then a draft again while it is held: the draft
    # flag looks as expected, but the timeline shows more transitions than the run made.
    run = engaged(tmp_path, fake_gh)
    run.edit("fix-1")
    run.person_toggles(False)
    run.person_toggles(True)
    assert fake_gh.is_draft() is True
    run.push("fix-1")
    d = run.final_release()
    assert (d.action, d.reason, d.cause) == (
        A.SKIP_USER_OVERRIDE,
        "user_override",
        "user_override",
    )
    assert run.guard()["phase"] == "disabled"
    assert run.guard()["disabled_cause"] == "user_override"
    assert run.status() == "user_override"
    # The run continues: the push stayed, and the guard makes no more draft calls.
    run.rereview("fix-1")
    assert run.types()[-2:] == ["draft_guard_settled", "rereview_requested"]
    assert run.engage(mg.RUN_CYCLE).reason == "disabled"
    assert run.final_release().reason == "off"
    assert run.ready_calls() == []
    assert fake_gh.is_draft() is True  # the person's state is left alone

    # A person readies the held PR once: the flag no longer matches the held phase.
    ready = engaged(tmp_path, fake_gh, name="ready")
    ready.person_toggles(False)
    d = ready.final_release()
    assert d.action == A.SKIP_USER_OVERRIDE
    assert ready.ready_calls() == []
    assert ready.status() == "user_override"
    assert ready.guard()["phase"] == "disabled"

    # Slack: a failed mutation of the run itself is not foreign.
    slack = engaged(tmp_path, fake_gh, name="slack")
    guard = dict(slack.guard(), failed_mutations=1)
    read = mg.GuardRead(
        ok=True,
        state="OPEN",
        is_draft=True,
        head_sha=HEAD,
        transitions=2,
        complete=True,
    )
    assert mg.classify_toggles(guard, read) == "ok"
    far = mg.GuardRead(
        ok=True,
        state="OPEN",
        is_draft=True,
        head_sha=HEAD,
        transitions=3,
        complete=True,
    )
    assert mg.classify_toggles(guard, far) == "foreign"
    assert slack.guard()["phase"] == "held" and slack.ready_calls() == []


def test_guard_missing_timeline_or_ambiguous_intent_never_readies(fake_gh, tmp_path):
    run = engaged(tmp_path, fake_gh)
    run.edit("fix-1")
    run.push("fix-1")
    # The timeline call fails: the read is incomplete, the guard holds.
    fake_gh.flag("fail_timeline")
    d = run.final_release()
    assert (d.action, d.reason) == (A.HOLD, "timeline_unreadable")
    fake_gh.flag("fail_timeline", False)
    # The timeline is shorter than the run's own transitions: events are missing.
    run.transitions = 0
    run.sync()
    d = run.final_release()
    assert (d.action, d.reason) == (A.HOLD, "timeline_unreadable")
    assert fake_gh.is_draft() is True
    assert run.ready_calls() == []
    assert run.guard()["phase"] == "held"

    # Resume with an unsettled ready request whose live state fits neither outcome.
    pending = engaged(tmp_path, fake_gh, name="pending")
    pending.push("fix-1")
    pending.request(mg.RUN_CYCLE, "ready", purpose="final")
    pending.person_toggles(True)  # an extra transition: observed is run_toggles + 1
    d = pending.resume_run()
    assert (d.action, d.reason) == (A.RECONCILE, "ambiguous")
    pending.reconcile(d)  # ambiguous: no settle and no mutation
    assert len(pending.of_type("draft_guard_settled")) == 1
    assert pending.guard()["phase"] == "release_pending"
    assert pending.status() == "held"
    assert pending.ready_calls() == []
    assert fake_gh.is_draft() is True


def test_guard_crash_boundaries_and_push_recovery_abc(fake_gh, tmp_path):
    # (a) Crash after request(draft), before the mutation: the live PR is not a draft.
    a = Guarded(tmp_path, fake_gh, name="a")
    a.request(mg.RUN_CYCLE, "draft", first_read=a.read())
    d = a.resume_run()
    assert (d.action, d.reason, d.cause) == (A.RECONCILE, "not_applied", "not_applied")
    a.reconcile(d)
    assert a.guard() is None  # the first record never took effect
    assert a.engage(mg.RUN_CYCLE).action == A.ENGAGE  # the next run engages normally
    assert a.guard()["phase"] == "held"
    assert len(a.of_type("draft_guard_requested")) == 2
    assert a.ready_calls() == []

    # (b) Crash after the mutation, before the settle: the live PR is a draft.
    fake_gh.configure()
    b = Guarded(tmp_path, fake_gh, name="b")
    b.request(mg.RUN_CYCLE, "draft", first_read=b.read())
    assert b.script("--to", "draft").json["changed"] is True
    b.transitions += 1
    b.sync()
    d = b.resume_run()
    assert (d.action, d.reason) == (A.RECONCILE, "resume_reconciled")
    b.reconcile(d)
    assert b.guard()["phase"] == "held" and b.guard()["run_toggles"] == 1
    assert b.engage(mg.RUN_CYCLE).reason == "already_held"
    assert b.ready_calls() == []
    assert b.guard()["phase"] == "held"

    # (c) A ready request settled not_applied stays HELD; the final decision, not the
    # resume, is what releases it afterwards.
    fake_gh.configure()
    c = engaged(tmp_path, fake_gh, name="c")
    c.edit("fix-1")
    c.push("fix-1")
    c.request(mg.RUN_CYCLE, "ready", purpose="final")  # crash before the mutation
    d = c.resume_run()
    assert (d.action, d.reason) == (A.RECONCILE, "not_applied")
    c.reconcile(d)
    assert c.guard()["phase"] == "held"
    assert c.ready_calls() == []
    d = c.resume_run()
    assert (d.action, d.reason) == (A.NOOP, "nothing_to_do")
    assert c.final_release().action == A.RELEASE
    assert c.guard()["phase"] == "released" and fake_gh.is_draft() is False

    # (d) A dangling push_initiated resolved by the real crash recovery, never by a
    # hand-written branch string. The answer of resume row 4 is not asserted.
    expected = {True: "landed", False: "not_landed", None: "ambiguous"}
    for index, (reachable, branch) in enumerate(expected.items()):
        fake_gh.configure()
        run = engaged(tmp_path, fake_gh, name=f"d{index}")
        run.edit("fix-1")
        run.push_start("fix-1")
        if reachable is True:
            run.head = TARGET  # the push landed on the remote and the PR head
            run.sync()
        dangling = detect_crash_window(run.log)
        assert dangling and dangling["target_sha"] == TARGET
        got, _ = run.resume_dangling_push(reachable, observed="e" * 40)
        assert got == branch
        d = run.resume_run(branch=got)
        if branch == "landed":
            # Recovery synthesized push_completed, which the final decision counts.
            assert "push_completed" in run.types()
            assert run.evidence().pushes_unconfirmed == 0
            assert fake_gh.is_draft() is True  # the resume itself never releases
            assert run.ready_calls() == []
            assert run.final_release().action == A.RELEASE
            assert fake_gh.is_draft() is False
            assert len(run.ready_calls()) == 1
        else:
            expected_answer = {
                "not_landed": (A.NOOP, "held_through_redrive"),
                "ambiguous": (A.HOLD, "ambiguous_remote_tip"),
            }[branch]
            assert (d.action, d.reason) == expected_answer, branch
            assert fake_gh.is_draft() is True
            assert run.ready_calls() == []
            assert run.guard()["phase"] == "held"

    # (e) Crash after a normal push_completed, before the final decision: no dangling
    # window, and the re-trigger already went out while the PR was a draft.
    fake_gh.configure()
    e = engaged(tmp_path, fake_gh, name="e")
    e.edit("fix-1")
    e.push("fix-1")
    assert detect_crash_window(e.log) is None
    assert e.evidence().pushes_unconfirmed == 0
    e.resume_run(branch=None)  # row 4's answer is not asserted here
    assert e.ready_calls() == []
    e.rereview("fix-1")
    d = e.final_release()  # the pending re-review is named, and no longer holds
    assert (d.action, d.reason) == (A.RELEASE, "final")
    assert d.notes == ("review_unanswered", "rereview_pending")
    types = e.types()
    assert types.index("rereview_requested") < max(
        i for i, t in enumerate(types) if t == "draft_guard_settled"
    )
    assert fake_gh.is_draft() is False

    # (f) Engage, crash, resume with the live draft true: held, never disabled.
    fake_gh.configure()
    f = engaged(tmp_path, fake_gh, name="f")
    assert f.read().is_draft is True
    assert f.engage(mg.RUN_CYCLE).reason == "already_held"  # not SKIP_ALREADY_DRAFT
    assert f.guard()["phase"] == "held"
    assert f.resume_run().action == A.NOOP
    f.edit("fix-1")
    f.push("fix-1")
    assert f.ready_calls() == []
    assert f.final_release().action == A.RELEASE
    assert f.guard()["phase"] == "released" and fake_gh.is_draft() is False


def test_guard_closed_merged_or_moved_head_forbids_mutation(fake_gh, tmp_path):
    # A PR merged while held: the next checkpoint halts, nothing is pushed.
    run = engaged(tmp_path, fake_gh)
    run.edit("fix-1")
    run.state = "MERGED"
    run.sync()
    assert run.pre_push() is False
    halt = run.of_type("terminal_halted")[0]
    assert halt["reason"] == "pr_not_open"
    index = run.events().index(halt)
    after = [e["event_type"] for e in run.events()[index + 1 :]]
    assert "push_initiated" not in after and "push_completed" not in after
    assert "push_decision" not in run.types()
    d = run.checkpoint()
    assert (d.action, d.reason) == (A.HALT_PR_NOT_OPEN, "pr_not_open")
    d = run.final_release()
    assert (d.action, d.reason) == (A.HALT_PR_NOT_OPEN, "pr_not_open")
    assert run.guard()["phase"] == "held"
    assert fake_gh.is_draft() is True
    assert run.ready_calls() == []

    # The Pre-push check applies whatever the phase is, a disabled guard included.
    disabled = Guarded(tmp_path, fake_gh, name="disabled", is_draft=True)
    disabled.engage(mg.RUN_CYCLE)
    assert disabled.guard()["phase"] == "disabled"
    disabled.state = "CLOSED"
    disabled.sync()
    assert disabled.pre_push() is False
    assert disabled.of_type("terminal_halted")[0]["reason"] == "pr_not_open"
    assert "push_initiated" not in disabled.types()
    assert disabled.ready_calls() == []
    assert disabled.status() == "off"

    # Engage on a closed PR halts too, and a moved head holds the release.
    closed = Guarded(tmp_path, fake_gh, name="closed", state="CLOSED")
    d = closed.engage(mg.RUN_CYCLE)
    assert (d.action, d.reason) == (A.HALT_PR_NOT_OPEN, "pr_not_open")
    assert closed.of_type("draft_guard_requested") == []
    assert closed.guard() is None and closed.ready_calls() == []
    assert closed.status() == "unavailable"

    fake_gh.configure()
    moved = engaged(tmp_path, fake_gh, name="moved")
    moved.edit("fix-1")
    moved.push("fix-1")
    moved.head = "f" * 40
    moved.sync()
    d = moved.final_release()
    assert (d.action, d.reason) == (A.HOLD, "head_mismatch")
    assert moved.ready_calls() == []
    assert moved.guard()["phase"] == "held"
    assert fake_gh.is_draft() is True


def test_guard_script_contract_scoping_and_legacy_fold(fake_gh, tmp_path):
    # Exit codes: 0 read, 1 for a PR that is not open, 2 usage, 127 missing tool.
    run = Guarded(tmp_path, fake_gh)
    assert run.script("--read").returncode == 0
    full_cycle(run)
    assert run.ready_calls() == []
    assert run.guard()["phase"] == "held"
    assert_scoped(fake_gh.calls())
    fake_gh.configure(state="MERGED")
    merged = run.script("--to", "ready")
    assert merged.returncode == 1 and merged.json["error"] == "not_open"
    assert fake_gh.run().returncode == 2
    assert fake_gh.run("--pr", "7", "--bogus").returncode == 2
    path = fake_gh.restricted_path(tmp_path, with_gh=False, with_jq=True)
    assert (
        fake_gh.run("--pr", "7", "--repo", REPO, "--read", path=path).returncode == 127
    )
    # The calls of the failing runs are scoped as well.
    assert_scoped(fake_gh.calls())

    # An old log, with no guard event, folds to draft_guard None.
    legacy = RunLog(PR, tmp_path / "legacy")
    for event_type in ("poll_result", "review_detected", "push_completed"):
        legacy.append({"event_type": event_type, "run_id": "old", "cycle_id": "c1"})
    assert legacy.rebuild_state()["draft_guard"] is None
    assert mg.fold_draft_guard(legacy.read_events()) is None
    assert mg.guard_status(None, mg.GuardMode.DRAFT, 3) == "unavailable"
    assert mg.guard_status(None, mg.GuardMode.DRAFT, 2) == "off"
    # A new log folds the same way through RunLog and through the pure fold.
    new = Guarded(tmp_path, fake_gh, name="new")
    fake_gh.configure()
    new.engage(mg.RUN_CYCLE)
    assert new.log.rebuild_state()["draft_guard"] == mg.fold_draft_guard(new.events())
    assert new.guard()["cycle_id"] == mg.RUN_CYCLE
    assert new.ready_calls() == []
    assert new.guard()["phase"] == "held"


def test_guard_rebinds_a_held_guard_to_the_next_cycle(fake_gh, tmp_path):
    """An old log: a guard held under a per-cycle id still rebinds to the next cycle."""
    second_target = "c" * 40

    def resume_answer(run):
        inputs = run.resume_inputs()
        return mg.resume_decision(
            mode=run.mode,
            ordinal=run.ordinal,
            guard=inputs["guard"],
            read=run.read(),
            pending=inputs["pending"],
            dangling_branch=None,
            published=inputs["published"],
        )

    # Cycle 1 pushes and the guard stays held (an old log has no per-cycle release any
    # more); cycle 2 engages and the held guard rebinds to it.
    run = engaged(tmp_path, fake_gh, cycle="fix-1")
    run.edit("fix-1")
    run.push("fix-1")
    d = run.engage("fix-2")
    assert (d.action, d.reason) == (A.REBIND, "cycle_rebound")
    assert run.guard()["cycle_id"] == "fix-2" and run.guard()["phase"] == "held"
    assert run.ready_calls() == []

    # Cycle 2's push completes, then a crash: resume gives the checkpoint answer and
    # never a release, so the PR stays a draft for the final release.
    run.edit("fix-2")
    run.push("fix-2", second_target)
    assert run.resume_inputs()["published"] is True
    d = resume_answer(run)
    assert (d.action, d.reason) == (A.NOOP, "held_ok")
    assert run.ready_calls() == []
    assert fake_gh.is_draft() is True

    # The variant where cycle 2's push never happened: the earlier push no longer counts as
    # publication, so the resume answer is the plain "nothing to do".
    other = engaged(tmp_path, fake_gh, cycle="fix-1", name="other")
    other.edit("fix-1")
    other.push("fix-1")
    assert other.engage("fix-2").action == A.REBIND
    other.edit("fix-2")  # edits applied, push not made
    assert other.resume_inputs()["published"] is False
    d = resume_answer(other)
    assert (d.action, d.reason) == (A.NOOP, "nothing_to_do")
    assert other.ready_calls() == []
    assert fake_gh.is_draft() is True
    assert other.guard()["phase"] == "held"

    # A guard held under `run` never rebinds: the same later cycle answers already_held.
    whole = created(tmp_path, fake_gh, name="whole")
    d = whole.engage("fix-2")
    assert (d.action, d.reason) == (A.NOOP, "already_held")
    assert whole.guard()["cycle_id"] == mg.RUN_CYCLE
    assert len(whole.of_type("draft_guard_requested")) == 1
    assert whole.ready_calls() == []
    assert whole.guard()["phase"] == "held"
    assert fake_gh.is_draft() is True


# --- the whole-run driver operations (smoke tests) -----------------------------


def created(tmp_path, gh, name="run", **kw):
    """A run on a PR that ``pr create --draft`` just made: draft, owned, held."""
    run = Guarded(tmp_path, gh, name=name, is_draft=True, **kw)
    assert run.create_draft() is not None
    return run


def mutations(run):
    """The calls that change the PR: every ``pr ready``, with or without ``--undo``."""
    return [c for c in run.calls() if c.startswith("pr ready")]


def ready_requests(run):
    return [e for e in run.of_type("draft_guard_requested") if e["to"] == "ready"]


def test_a_created_pr_folds_to_held_and_owned(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    guard = run.guard()
    assert guard["phase"] == "held"
    assert guard["owned_draft"] is True and guard["run_owned"] is True
    assert guard["original_is_draft"] is False
    assert guard["expected_head"] == HEAD
    assert guard["cycle_id"] == mg.RUN_CYCLE
    assert run.status() == "held"
    request = run.of_type("draft_guard_requested")[0]
    assert request["purpose"] == "created_draft"
    assert run.calls() and not any(c.startswith("pr ready") for c in run.calls())


def test_create_draft_halts_when_the_read_is_unusable(fake_gh, tmp_path):
    run = Guarded(tmp_path, fake_gh, is_draft=True)
    fake_gh.flag("fail_timeline")
    assert run.create_draft() is None
    assert run.of_type("draft_guard_requested") == []
    assert run.of_type("terminal_halted")[0]["reason"] == "draft_guard_unavailable"
    assert run.status() == "unavailable"


def test_a_checkpoint_on_a_held_draft_is_a_noop(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    d = run.checkpoint()
    assert (d.action, d.reason) == (A.NOOP, "held_ok")
    run.person_toggles(to_draft=False)
    d = run.checkpoint()
    assert d.action == A.SKIP_USER_OVERRIDE
    assert run.status() == "user_override"
    assert run.ready_calls() == []


def test_a_final_release_with_clean_evidence_makes_exactly_one_ready_call(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh)
    run.edit("fix-1")
    run.push("fix-1")
    run.rereview("fix-1")
    run.append("review_detected", reviewer="augment", head_sha=TARGET)
    d = run.final_release()
    assert (d.action, d.reason, d.cause) == (A.RELEASE, "final", "final")
    assert len(run.ready_calls()) == 1
    ready_scripts = [a for a in run.script_calls if a[:2] == ("--to", "ready")]
    assert ready_scripts == [("--to", "ready", "--expect-head", TARGET)]
    assert fake_gh.is_draft() is False
    guard = run.guard()
    assert guard["phase"] == "released" and guard["release_cause"] == "final"
    assert guard["ready_calls"] == 1 and guard["progress_since_ready"] is False
    request = ready_requests(run)[0]
    assert request["purpose"] == "final"
    assert request["watermark"] < request["deadline"]
    assert run.last_ready["head_matches"] is True
    assert run.status() == "released"


def test_a_re_draft_after_the_window_restores_the_held_phase(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    d = run.post_ready("findings_fixable")
    assert (d.action, d.reason, d.cause) == (
        A.ENGAGE,
        "post_ready_findings_fixable",
        "post_ready",
    )
    assert fake_gh.is_draft() is True
    guard = run.guard()
    assert guard["phase"] == "held" and guard["owned_draft"] is True
    assert guard["redraft_pending"] is False
    draft_requests = [
        e for e in run.of_type("draft_guard_requested") if e["to"] == "draft"
    ]
    assert [e["purpose"] for e in draft_requests] == ["created_draft", "post_ready"]
    assert draft_requests[1]["idempotency_key"].endswith(":draft:a2")


@pytest.mark.parametrize("failures", [1, 2])
def test_a_landed_redraft_whose_settle_failed_is_settled_by_the_next_decision(
    fake_gh, tmp_path, failures
):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    # The re-draft call landed on the PR, but each settle was recorded as failed.
    for _ in range(failures):
        key = run.request(mg.RUN_CYCLE, "draft", purpose=mg.PURPOSE_POST_READY)
        run.settle(mg.RUN_CYCLE, "draft", key, "failed", changed=False)
    run.transitions += 1
    run.sync(is_draft=True)
    before = run.guard()
    assert before["phase"] == "release_pending"
    assert before["redraft_pending"] is True and before["owned_draft"] is False
    assert run.status() == "unavailable"
    d = run.post_ready("findings_fixable")
    assert (d.action, d.reason) == (A.ENGAGE, "post_ready_findings_fixable")
    assert fake_gh.is_draft() is True
    after = run.guard()
    assert after["phase"] == "held" and after["owned_draft"] is True
    assert after["redraft_pending"] is False and after["failed_mutations"] == 0
    # The landed re-draft is counted exactly once, however many settles failed.
    assert after["run_toggles"] == before["run_toggles"] + 1
    assert run.status() == "held"
    # With progress made, the final decision is no longer stuck on ownership.
    assert run.final_release().reason == "redraft_without_progress"


def test_a_clean_window_confirms_a_landed_redraft_instead_of_sending_clean(
    fake_gh, tmp_path
):
    """PR 1320 finding: a resumed window that reads ``clean`` must still settle a re-draft
    that landed (its settle failed), or the guard stays unavailable and the next final
    release is blocked as ``ownership_unproven``."""
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    key = run.request(mg.RUN_CYCLE, "draft", purpose=mg.PURPOSE_POST_READY)
    run.settle(mg.RUN_CYCLE, "draft", key, "failed", changed=False)
    run.transitions += 1
    run.sync(is_draft=True)
    before = run.guard()
    assert before["redraft_pending"] is True and before["owned_draft"] is False
    assert run.window_outcome() == "clean"
    d = run.window_exit("clean")
    assert (d.action, d.reason, d.cause) == (A.ENGAGE, "post_ready_clean", "post_ready")
    assert fake_gh.is_draft() is True
    after = run.guard()
    assert after["phase"] == "held" and after["owned_draft"] is True
    assert after["redraft_pending"] is False
    assert run.status() == "held"
    # The PR is a draft, so the run never ends clean.
    assert run.last_terminal() is None
    # The settled guard is no longer blocked on ownership.
    assert run.final_release().reason != "ownership_unproven"


def _window_ci(run, checks):
    """The post-ready CI step (merge-guard ref, Post-ready window step 3): classify the poll
    of the final head; a failing check is one finding, a polling check is pending."""
    payload = {"pr": PR, "head_sha": run.guard()["expected_head"], "checks": checks}
    state = classify_checks(
        payload, wait_sha=run.guard()["expected_head"], expect_checks=True
    )
    return run.window_outcome(
        findings=1 if state == "findings" else 0, pending=state == "polling"
    )


@pytest.mark.parametrize(
    "check",
    [
        {"name": "unit", "state": "FAILURE", "bucket": "fail"},
        {"name": "unit", "state": "CANCELLED", "bucket": "cancel"},
        {"name": "deploy", "state": "ACTION_REQUIRED", "bucket": "skipping"},
    ],
)
def test_a_failing_ci_result_in_the_window_re_drafts_and_never_ends_clean(
    fake_gh, tmp_path, check
):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    assert fake_gh.is_draft() is False
    outcome = _window_ci(
        run, [{"name": "lint", "state": "SUCCESS", "bucket": "pass"}, check]
    )
    assert outcome == "findings_fixable"
    d = run.window_exit(outcome)
    assert (d.action, d.reason) == (A.ENGAGE, "post_ready_findings_fixable")
    assert fake_gh.is_draft() is True
    guard = run.guard()
    assert guard["phase"] == "held" and guard["owned_draft"] is True
    assert run.status() == "held"
    assert run.last_terminal() is None and not run.of_type("terminal_clean")
    # The fix cycle that follows must push before the guard may release again.
    assert run.final_release().reason == "redraft_without_progress"
    assert fake_gh.is_draft() is True


def test_a_pending_or_clean_ci_result_in_the_window_does_not_re_draft(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    passed = {"name": "unit", "state": "SUCCESS", "bucket": "pass"}
    assert _window_ci(run, [passed, {"name": "x", "bucket": "pending"}]) == "pending"
    assert _window_ci(run, [passed]) == "clean"
    before = mutations(run)
    d = run.window_exit("clean")
    assert (d.action, d.reason) == (A.NOOP, "clean")
    assert mutations(run) == before and fake_gh.is_draft() is False
    assert run.last_terminal() == ("terminal_clean", None)


def test_a_clean_window_without_a_pending_redraft_still_sends_clean(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    run.final_release()
    d = run.window_exit("clean")
    assert (d.action, d.reason) == (A.NOOP, "clean")
    assert run.last_terminal() == ("terminal_clean", None)


def test_a_resumed_pending_redraft_on_a_live_draft_does_not_loop(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    key = run.request(mg.RUN_CYCLE, "draft", purpose=mg.PURPOSE_POST_READY)
    run.settle(mg.RUN_CYCLE, "draft", key, "failed", changed=False)
    run.transitions += 1
    run.sync(is_draft=True)
    d = run.resume_run()
    assert (d.action, d.reason) == (A.POST_READY_WINDOW, "redraft_resume")
    run.post_ready("findings_fixable")
    d = run.resume_run()
    assert (d.action, d.reason) == (A.NOOP, "nothing_to_do")


@pytest.mark.parametrize("value", ["done", "ANSWERED", ""])
def test_an_unrecognized_security_review_makes_no_ready_call(fake_gh, tmp_path, value):
    run = created(tmp_path, fake_gh)
    d = run.final_release(security_review=value)
    assert (d.action, d.reason) == (A.HOLD, "security_review_unknown")
    assert run.ready_calls() == []
    assert fake_gh.is_draft() is True


def test_post_ready_clean_makes_no_call(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    run.final_release()
    before = mutations(run)
    d = run.post_ready("clean")
    assert (d.action, d.reason) == (A.NOOP, "clean")
    assert mutations(run) == before


def test_resume_of_a_created_and_settled_run_reports_no_mutation(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    before = len(run.calls())
    d = run.resume_run()
    assert (d.action, d.reason) == (A.NOOP, "nothing_to_do")
    assert not any(c.startswith("pr ready") for c in run.calls()[before:])


def test_a_created_draft_request_without_a_settle_reconciles(fake_gh, tmp_path):
    run = Guarded(tmp_path, fake_gh, is_draft=True)
    read = run.read()
    run.request(
        mg.RUN_CYCLE,
        "draft",
        read,
        purpose=mg.PURPOSE_CREATED_DRAFT,
        expected_head=read.head_sha,
        original_is_draft=False,
    )
    d = run.resume_run()
    assert (d.action, d.reason, d.cause) == (
        A.RECONCILE,
        "created_draft_confirmed",
        "created_draft",
    )
    request = run.resume_inputs()["pending"][-1]
    run.settle(
        request["cycle_id"],
        request["to"],
        request["idempotency_key"],
        "confirmed",
        changed=False,
        cause=d.cause,
    )
    assert run.guard()["phase"] == "held" and run.guard()["run_owned"] is True


def test_resume_of_a_finalized_run_opens_the_window_without_a_ready_call(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh)
    run.final_release()
    before = mutations(run)
    d = run.resume_run()
    assert (d.action, d.reason) == (A.POST_READY_WINDOW, "finalized_resume")
    assert mutations(run) == before


# --- Guarded.final_release over the required facts ------------------------------

REQUIRED_FIELDS = (
    "reviews_unanswered",
    "rereview_pending",
    "threads_blocking",
    "threads_unanswered",
    "pushes_unconfirmed",
    "security_review",
)


@pytest.mark.parametrize("field", REQUIRED_FIELDS)
def test_a_required_fact_of_none_makes_no_ready_call(fake_gh, tmp_path, field):
    run = created(tmp_path, fake_gh)
    d = run.final_release(**{field: None})
    assert (d.action, d.reason) == (A.HOLD, f"{field}_unknown")
    assert run.ready_calls() == []
    assert fake_gh.is_draft() is True
    assert ready_requests(run) == []


def test_a_missing_ci_proof_makes_no_ready_call(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    d = run.final_release(ci_green_sha=None, ci_vacuous=False)
    assert (d.action, d.reason) == (A.HOLD, "ci_green_sha_unknown")
    assert run.ready_calls() == []


@pytest.mark.parametrize(
    "field", ["final_head_reviewed", "unverified_medium_plus_count"]
)
def test_a_disclosure_field_of_none_still_makes_exactly_one_ready_call(
    fake_gh, tmp_path, field
):
    run = created(tmp_path, fake_gh)
    d = run.final_release(**{field: None})
    assert (d.action, d.reason) == (A.RELEASE, "final")
    assert len(run.ready_calls()) == 1


def test_a_failed_ready_call_is_retried_with_a_fresh_decision(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    fake_gh.fail_ready("API rate limit exceeded", times=1)
    d = run.final_release()
    assert d.action == A.RELEASE
    requests = ready_requests(run)
    assert len(requests) == 2
    assert [e["idempotency_key"][-3:] for e in requests] == [":a1", ":a2"]
    assert all(e["purpose"] == "final" and e["deadline"] for e in requests)
    assert requests[0]["watermark"] == requests[1]["watermark"]
    assert fake_gh.is_draft() is False
    assert run.guard()["phase"] == "released"


def test_a_second_failure_ends_halted_and_a_changed_decision_stops_the_retry(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh)
    fake_gh.fail_ready("HTTP 401: Bad credentials", times=2)
    run.final_release()
    assert len(ready_requests(run)) == 2
    assert run.of_type("terminal_halted")[-1]["reason"] == "draft_guard_release_failed"
    assert fake_gh.is_draft() is True

    other = created(tmp_path, fake_gh, name="other")
    fake_gh.fail_ready("API rate limit exceeded", times=1)
    # A push is initiated between the two attempts, so the fresh decision now holds.
    other.final_release(between=lambda: other.push_start("fix-1"))
    assert len(ready_requests(other)) == 1  # the retry was decided against
    assert other.of_type("terminal_halted") == []


def test_the_final_release_reports_a_moved_head(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    fake_gh.write("head_after_ready", TARGET)
    d = run.final_release()
    assert d.action == A.RELEASE
    assert run.last_ready["ok"] is True
    assert run.last_ready["head_matches"] is False


# --- Guarded.evidence corners ----------------------------------------------------


def test_a_ci_payload_for_another_head_proves_nothing_and_makes_no_ready_call(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh)
    payload = {"head_sha": TARGET, "state": "clean", "checks": [{"bucket": "pass"}]}
    evidence = run.evidence(ci_payload=payload)
    assert (evidence.ci_green_sha, evidence.ci_vacuous) == (None, False)
    d = run.final_release(ci_payload=payload)
    assert (d.action, d.reason) == (A.HOLD, "ci_green_sha_unknown")
    assert run.ready_calls() == []


def test_a_ci_payload_with_no_required_list_proves_nothing(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    for payload in (
        {"head_sha": HEAD, "state": "clean"},
        {"head_sha": HEAD, "state": "clean", "checks": None},
        {"head_sha": HEAD, "state": "polling", "checks": []},
        {"head_sha": "", "state": "clean", "checks": []},
        [],  # not a dict at all
    ):
        evidence = run.evidence(ci_payload=payload)
        assert (evidence.ci_green_sha, evidence.ci_vacuous) == (None, False), payload
        d = run.final_release(ci_payload=payload)
        assert (d.action, d.reason) == (A.HOLD, "ci_green_sha_unknown"), payload
    assert run.ready_calls() == []


def test_only_two_parsed_empty_lists_permit_ci_vacuous(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    payload = {"head_sha": HEAD, "state": "clean", "checks": []}
    evidence = run.evidence(ci_payload=payload)
    assert (evidence.ci_green_sha, evidence.ci_vacuous) == (None, True)
    d = run.final_release(ci_payload=payload)
    assert (d.action, d.reason) == (A.RELEASE, "final")
    assert len(run.ready_calls()) == 1


def test_evidence_follows_the_run_log(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh, reviewers=("augment", "codex"))
    base = run.evidence()
    assert (base.reviews_unanswered, base.rereview_pending) == (0, False)
    assert (base.threads_blocking, base.threads_unanswered) == (0, 0)
    assert base.pushes_unconfirmed == 0
    assert base.security_review == "unobservable"  # Codex is configured
    assert base.ci_green_sha == HEAD and base.ci_vacuous is False

    run.append("rereview_requested", cycle_id=mg.RUN_CYCLE, reviewer="augment")
    run.append("rereview_requested", cycle_id=mg.RUN_CYCLE, reviewer="codex")
    assert run.evidence().reviews_unanswered == 2
    assert run.evidence().rereview_pending is False  # initial triggers are not pushed
    run.append("review_detected", reviewer="augment", head_sha=HEAD)
    assert run.evidence().reviews_unanswered == 1
    run.append("reviewer_absent", reviewer="codex")
    assert run.evidence().reviews_unanswered == 0
    run.rereview("fix-1")
    assert run.evidence().rereview_pending is True
    run.append("review_detected", reviewer="augment", head_sha=HEAD)
    assert run.evidence().rereview_pending is False
    assert run.evidence().final_head_reviewed is True

    run.append("finding_verified", thread_id="t1", comment_id=11, severity="High")
    run.append("route_decision", thread_id="t1", comment_id=11, route="fix")
    run.append("finding_unverified", thread_id="t2", comment_id=12, severity="Medium")
    evidence = run.evidence()
    assert (evidence.threads_blocking, evidence.threads_unanswered) == (1, 2)
    assert evidence.unverified_medium_plus_count == 1
    run.append("reply_posted", comment_id=11)
    run.append("reply_posted", comment_id=12)
    run.append("thread_resolved", thread_id="t1")
    evidence = run.evidence()
    assert (evidence.threads_blocking, evidence.threads_unanswered) == (0, 0)

    run.push_start("fix-1")
    assert run.evidence().pushes_unconfirmed == 1


def test_security_review_is_absent_without_codex_and_unobservable_with_it(
    fake_gh, tmp_path
):
    plain = created(tmp_path, fake_gh, name="plain")
    assert plain.evidence().security_review == "absent"
    with_codex = created(
        tmp_path, fake_gh, name="codex", reviewers=("augment", "codex")
    )
    assert with_codex.evidence().security_review == "unobservable"
    d = with_codex.final_release()
    assert (d.action, d.reason) == (A.RELEASE, "final")
    assert d.notes == ("security_review_unobservable",)
    assert len(with_codex.ready_calls()) == 1
    # An explicit override still wins, so a scenario can model an answered security review.
    answered = created(
        tmp_path, fake_gh, name="answered", reviewers=("augment", "codex")
    )
    d = answered.final_release(security_review="answered")
    assert (d.action, d.reason, d.notes) == (A.RELEASE, "final", ())


# --- the security evidence read from a poll payload (issue 1047) ----------------------

CODEX_LOGIN = "chatgpt-codex-connector"
CODEX_CONTRACT = DetectionContract.load()


def real_summary(sha, status="completed"):
    """The real Codex summary comment of the probe PR, with its head (and status) swapped."""
    body = REAL_SUMMARY.replace(PROBE_HEAD, sha)
    return body.replace(
        '"repository":"IronbellyOrg/IronClaude","status":"completed"}',
        '"repository":"IronbellyOrg/IronClaude","status":"%s"}' % status,
    )


def codex_comment(body, login=CODEX_LOGIN):
    return {"author": {"login": login}, "body": body}


def security_of(run, *comments):
    """``security_review`` as the skill derives it: the marker of the live head in a poll."""
    head = run.live_read().head_sha
    payload = {"head_sha": head, "comments": list(comments)}
    return codex_security_review(payload, CODEX_CONTRACT, current_head_sha=head)


def codex_run(tmp_path, gh, name="codex"):
    return created(tmp_path, gh, name=name, reviewers=("augment", "codex"))


def test_a_completed_security_marker_of_the_live_head_releases(fake_gh, tmp_path):
    run = codex_run(tmp_path, fake_gh)
    security = security_of(run, codex_comment(real_summary(HEAD)))
    assert security == "answered"
    d = run.final_release(security_review=security)
    assert (d.action, d.reason, d.cause) == (A.RELEASE, "final", "final")
    assert len(run.ready_calls()) == 1


@pytest.mark.parametrize(
    "comments",
    [
        [],
        [(real_summary(TARGET), CODEX_LOGIN)],
        [(real_summary(HEAD, status="in_progress"), CODEX_LOGIN)],
        [(REAL_RECEIPT, CODEX_LOGIN)],
        [(real_summary(HEAD), "octocat")],
    ],
    ids=["no-marker", "other-commit", "incomplete", "receipt-only", "other-author"],
)
def test_missing_incomplete_or_other_commit_security_evidence_releases_and_names_it(
    fake_gh, tmp_path, comments
):
    run = codex_run(tmp_path, fake_gh)
    security = security_of(run, *(codex_comment(b, login) for b, login in comments))
    assert security == "unobservable"
    d = run.final_release(security_review=security)
    assert (d.action, d.reason) == (A.RELEASE, "final")
    assert d.notes == ("security_review_unobservable",)
    assert len(run.ready_calls()) == 1 and fake_gh.is_draft() is False


def test_answered_security_evidence_leaves_every_other_hold_in_force(fake_gh, tmp_path):
    run = codex_run(tmp_path, fake_gh)
    answered = security_of(run, codex_comment(real_summary(HEAD)))
    d = run.final_release(security_review=answered, threads_blocking=1)
    assert (d.action, d.reason) == (A.HOLD, "threads_blocking")
    assert run.ready_calls() == []
    # Someone pushed on top: the marker names the new live head, the guard expects the old.
    run.head = "c" * 40
    run.sync()
    moved = security_of(run, codex_comment(real_summary("c" * 40)))
    assert moved == "answered"
    d = run.final_release(security_review=moved)
    assert (d.action, d.reason) == (A.HOLD, "head_mismatch")
    assert run.ready_calls() == [] and fake_gh.is_draft() is True


def test_a_security_thread_posted_after_the_code_review_holds_an_answered_release(
    fake_gh, tmp_path
):
    """The Codex finding: the marker answers, but the same fresh poll holds a new open thread."""
    run = codex_run(tmp_path, fake_gh)
    head = run.live_read().head_sha
    poll = {
        "head_sha": head,
        "comments": [codex_comment(real_summary(HEAD))],
        "comments_ok": True,
        "reviews_ok": True,
        "threads_ok": True,
        "threads": [
            {
                "id": "t9",
                "isResolved": False,
                "comments": {
                    "nodes": [
                        {
                            "databaseId": 9,
                            "author": {"login": CODEX_LOGIN},
                            "body": "![P2 Badge](https://img.shields.io/badge/P2-yellow)",
                        }
                    ]
                },
            }
        ],
    }
    # The marker helper alone ignores threads: it answers although a thread is open.
    assert codex_security_review(poll, CODEX_CONTRACT, current_head_sha=head) == (
        "answered"
    )

    def evidence_of(snapshot, logged=0):
        """The two final-release values, taken from one call as the skill takes them."""
        security, unanswered = fresh_poll_evidence(
            snapshot,
            CODEX_CONTRACT,
            current_head_sha=head,
            logged_unanswered=logged,
            dispositioned_thread_ids=run.log.rebuild_state()["resolved_thread_ids"],
        )
        return {"security_review": security, "threads_unanswered": unanswered}

    held = evidence_of(poll)
    assert held == {"security_review": "answered", "threads_unanswered": 1}
    d = run.final_release(**held)
    assert (d.action, d.reason) == (A.HOLD, "threads_unanswered")
    assert run.ready_calls() == [] and fake_gh.is_draft() is True
    # An incomplete snapshot is unknown, so it holds too.
    unknown = evidence_of({**poll, "threads_ok": False})
    assert unknown["threads_unanswered"] is None
    d = run.final_release(**unknown)
    assert (d.action, d.reason) == (A.HOLD, "threads_unanswered_unknown")
    # The PR opener resolves the late thread: GitHub says resolved, the run log has no record.
    poll["threads"][0]["isResolved"] = True
    d = run.final_release(**evidence_of(poll))
    assert (d.action, d.reason) == (A.HOLD, "threads_unanswered")
    assert run.ready_calls() == [] and fake_gh.is_draft() is True
    # Once the run itself answers and resolves it, the same marker releases.
    run.append("reply_posted", comment_id=9)
    run.append("thread_resolved", thread_id="t9")
    d = run.final_release(**evidence_of(poll))
    assert (d.action, d.reason) == (A.RELEASE, "final")


def test_a_review_of_another_head_does_not_answer_a_stream(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    run.rereview("fix-1")
    run.append(
        "review_detected", reviewer="augment", head_sha=TARGET
    )  # not the live head
    evidence = run.evidence()
    assert evidence.reviews_unanswered == 1
    assert evidence.rereview_pending is True
    run.append("review_detected", reviewer="augment", head_sha=HEAD)
    evidence = run.evidence()
    assert (evidence.reviews_unanswered, evidence.rereview_pending) == (0, False)


# --- the whole-run scenarios (bound, crash, window, triggers, dispositions, exits) ---


def finding(run, n, severity="High", route="fix", verified=True):
    """A bot finding root with its thread and comment ids (the ids derive from n)."""
    kind = "finding_verified" if verified else "finding_unverified"
    run.append(kind, thread_id=f"t{n}", comment_id=100 + n, severity=severity)
    run.append("route_decision", thread_id=f"t{n}", comment_id=100 + n, route=route)


def fix_finding(run, n):
    """The fix push answered the finding: reply, then resolve its thread."""
    run.append("reply_posted", comment_id=100 + n)
    run.append("thread_resolved", thread_id=f"t{n}")


def draft_calls(run):
    return [c for c in run.calls() if c.startswith("pr ready") and "--undo" in c]


def test_ready_call_bound_on_the_auggie_fallback_path(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    finding(run, 1)
    d = run.final_release()
    assert (d.action, d.reason) == (A.HOLD, "threads_blocking")
    assert run.ready_calls() == []
    # The auggie fallback is one fix push; its finding is answered, so one release goes.
    run.edit("fix-1")
    run.push("fix-1")
    fix_finding(run, 1)
    assert run.final_release().action == A.RELEASE
    # The window's reviewer finds something again: the PR goes back to a draft.
    finding(run, 2)
    assert run.post_ready("findings_fixable").action == A.ENGAGE
    # The fallback pushes only once, so nothing can release the PR a second time.
    d = run.final_release()  # the progress rule is checked before the thread rule
    assert (d.action, d.reason) == (A.HOLD, "redraft_without_progress")
    fix_finding(run, 2)
    d = run.final_release()
    assert (d.action, d.reason) == (A.HOLD, "redraft_without_progress")
    pushes = run.log.rebuild_state()["push_count"]
    assert pushes == 1
    assert len(run.ready_calls()) == 1 <= 1 + pushes
    assert fake_gh.is_draft() is True
    assert run.guard()["phase"] == "held" and run.status() == "held"


def test_ready_call_bound_on_a_ci_fix_path(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE  # the first release needs no push
    finding(run, 0)
    assert run.post_ready("findings_fixable").action == A.ENGAGE
    for n in (
        1,
        2,
        3,
    ):  # every round is a CI fix push, then one release, then a finding
        run.edit(f"ci-{n}")
        run.push(f"ci-{n}")
        fix_finding(run, n - 1)
        assert run.final_release().action == A.RELEASE
        finding(run, n)
        assert run.post_ready("findings_fixable").action == A.ENGAGE
        assert fake_gh.is_draft() is True
    # Without a fourth CI push the PR cannot be released again.
    fix_finding(run, 3)
    d = run.final_release()
    assert (d.action, d.reason) == (A.HOLD, "redraft_without_progress")
    pushes = run.log.rebuild_state()["push_count"]
    assert pushes == 3
    assert len(run.ready_calls()) == 4 <= 1 + pushes
    assert fake_gh.is_draft() is True
    assert run.guard()["phase"] == "held" and run.status() == "held"


def test_a_lost_create_response_is_resolved_by_branch_lookup(fake_gh, tmp_path):
    run = Guarded(tmp_path, fake_gh, is_draft=False)
    # The create call went out and made the draft PR, but its response was lost.
    fake_gh.gh(
        "pr",
        "create",
        "--repo",
        REPO,
        "--draft",
        "--base",
        "integration",
        "--head",
        BRANCH,
        "--title",
        "t",
        "--body",
        "b",
    )
    fake_gh.write("list.json", json.dumps([{"number": PR, "isDraft": True}]))
    listing = fake_gh.gh(
        "pr", "list", "--repo", REPO, "--head", BRANCH, "--state", "all", "--json",
        "number,isDraft",
    )  # fmt: skip
    assert [pr["number"] for pr in json.loads(listing.stdout)] == [PR]
    # The run continues on the PR it found, as its creator: no second create.
    assert run.create_draft() is not None
    creates = [c for c in run.calls() if c.startswith("pr create")]
    lookups = [c for c in run.calls() if c.startswith("pr list") and BRANCH in c]
    assert len(creates) == 1 and len(lookups) == 1
    assert run.guard()["phase"] == "held" and run.guard()["run_owned"] is True


def test_a_draft_found_with_no_guard_record_is_human_owned_and_never_readied(
    fake_gh, tmp_path
):
    run = Guarded(tmp_path, fake_gh, is_draft=True)
    fake_gh.write("list.json", json.dumps([{"number": PR, "isDraft": True}]))
    found = json.loads(
        fake_gh.gh(
            "pr", "list", "--repo", REPO, "--head", BRANCH, "--state", "all"
        ).stdout
    )
    assert found and found[0]["isDraft"] is True and run.events() == []
    # No guard record in any log: attaching skips it and the run never marks it ready.
    d = run.engage(mg.RUN_CYCLE)
    assert (d.action, d.cause) == (A.SKIP_ALREADY_DRAFT, "already_draft")
    run.edit("fix-1")
    run.push("fix-1")
    assert run.final_release().reason == "off"
    assert run.checkpoint().reason == "not_held"
    assert run.post_ready("findings_fixable").reason == "not_final"
    assert run.ready_calls() == [] and draft_calls(run) == []
    assert fake_gh.is_draft() is True and run.status() == "off"


def test_a_crash_between_the_two_ownership_appends_reconciles_to_held_and_owned(
    fake_gh, tmp_path
):
    run = Guarded(tmp_path, fake_gh, is_draft=True)
    read = run.read()
    run.request(  # the request is written, the crash comes before the settle
        mg.RUN_CYCLE,
        "draft",
        read,
        purpose=mg.PURPOSE_CREATED_DRAFT,
        expected_head=read.head_sha,
        original_is_draft=False,
    )
    assert run.guard()["unsettled"] == 1
    d = run.resume_run()
    assert (d.action, d.reason) == (A.RECONCILE, "created_draft_confirmed")
    request = run.resume_inputs()["pending"][-1]
    run.settle(
        request["cycle_id"],
        request["to"],
        request["idempotency_key"],
        "confirmed",
        changed=False,
        cause=d.cause,
    )
    guard = run.guard()
    assert guard["phase"] == "held" and guard["unsettled"] == 0
    assert guard["owned_draft"] is True and guard["run_owned"] is True
    assert run.status() == "held"
    assert run.resume_run().action == A.NOOP
    assert run.final_release().action == A.RELEASE and len(run.ready_calls()) == 1


def test_the_window_with_an_unreadable_timeline_retries_then_halts_never_clean(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    fake_gh.flag("fail_timeline")
    report = run.window_unreadable()
    assert report == "ready, not clean, not re-drafted: timeline_unreadable"
    assert run.sleeps == [5, 10, 20] and sum(run.sleeps) <= run.timeout
    assert run.last_terminal() == ("terminal_halted", "timeline_unreadable")
    assert "terminal_clean" not in run.types()
    assert draft_calls(run) == []  # the re-draft is never called
    fake_gh.flag("fail_timeline", False)
    assert fake_gh.is_draft() is False and run.guard()["phase"] == "released"
    assert "terminal_clean" not in run.types()  # the halted window never reports clean

    # The backoff stays inside the persisted deadline: a short deadline stops it early.
    short = created(tmp_path, fake_gh, name="short", timeout=12)
    assert short.final_release().action == A.RELEASE
    fake_gh.flag("fail_timeline")
    assert short.window_unreadable().startswith("ready, not clean")
    assert short.sleeps == [5] and sum(short.sleeps) <= short.timeout
    assert short.last_terminal() == ("terminal_halted", "timeline_unreadable")
    assert draft_calls(short) == []
    fake_gh.flag("fail_timeline", False)


def test_a_window_finding_reenters_s2_classify_and_a_clean_window_sends_clean(
    fake_gh, tmp_path
):
    ctx = {"monitor_ordinal": 3, "round_counter": 1, "max_rounds": 4}
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    finding(run, 1)
    outcome = run.window_outcome(findings=1, rounds_left=ctx["round_counter"] < 4)
    assert outcome == "findings_fixable"
    assert run.post_ready(outcome).action == A.ENGAGE
    # The state machine never left S2_CLASSIFY: the window's findings enter its edge.
    assert transition(MonitorState.S2_CLASSIFY, "findings", ctx) == (
        MonitorState.S2B_VERIFY
    )
    capped = dict(ctx, round_counter=4)
    assert transition(MonitorState.S2_CLASSIFY, "findings", capped) == (
        MonitorState.HALT_MAX_ROUNDS
    )
    # A clean window sends `clean` and the run ends with the PR ready.
    clean = created(tmp_path, fake_gh, name="clean")
    assert clean.final_release().action == A.RELEASE
    assert clean.window_outcome() == "clean"
    assert transition(MonitorState.S2_CLASSIFY, "clean", ctx) == (
        MonitorState.TERMINAL_CLEAN
    )
    clean.window_exit("clean")
    assert clean.last_terminal() == ("terminal_clean", None)
    assert fake_gh.is_draft() is False and len(clean.ready_calls()) == 1


def test_no_reviewer_responding_ends_augment_no_response_with_the_draft_ready(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh, reviewers=("augment", "codex"))
    posted, blockers = run.initial_triggers({})
    assert (posted, blockers) == (["augment", "codex"], [])
    d = run.final_release()  # neither stream answered: named in the notes, no hold
    assert (d.action, d.reason) == (A.RELEASE, "final")
    assert d.notes == ("review_unanswered", "security_review_unobservable")
    run.terminal("terminal_augment_no_response")
    assert run.last_terminal() == ("terminal_augment_no_response", None)
    assert len(run.ready_calls()) == 1 and fake_gh.is_draft() is False
    assert run.guard()["phase"] == "released" and run.status() == "released"
    assert "terminal_clean" not in run.types()


def test_attach_to_a_ready_pr_engages_before_anything_else(fake_gh, tmp_path):
    run = Guarded(tmp_path, fake_gh, is_draft=False)
    d = run.engage(mg.RUN_CYCLE)
    assert d.action == A.ENGAGE
    # The engage is the first thing the run logs: the plan gate comes after it.
    assert run.types()[:2] == ["draft_guard_requested", "draft_guard_settled"]
    request = run.of_type("draft_guard_requested")[0]
    assert request["purpose"] == "attach" and request["original_is_draft"] is False
    assert request["expected_head"] == HEAD
    assert fake_gh.is_draft() is True and run.guard()["run_owned"] is True
    assert run.ready_calls() == []


@pytest.mark.parametrize(
    ("mode", "ordinal"), [("draft", 0), ("draft", 1), ("draft", 2), ("off", 3)]
)
def test_levels_0_to_2_and_guard_off_make_no_draft_calls_and_no_triggers(
    fake_gh, tmp_path, mode, ordinal
):
    run = Guarded(tmp_path, fake_gh, mode=mode, ordinal=ordinal, is_draft=False)
    assert run.engage(mg.RUN_CYCLE).action == A.NOOP
    assert run.initial_triggers() == ([], [])
    assert run.checkpoint().action == A.NOOP
    assert run.final_release().action == A.NOOP
    assert run.post_ready("findings_fixable").action == A.NOOP
    assert run.script_calls == []  # zero set-draft-state.sh calls, `--to` included
    assert run.comment_posts() == []  # zero initial trigger comments
    assert [c for c in run.calls() if c.startswith("pr ready")] == []
    assert run.calls() == [] and run.events() == []
    assert run.status() == "off"


def test_a_person_toggling_mid_run_stands_the_guard_down(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    run.person_toggles(to_draft=False)  # a person marks it ready
    d = run.checkpoint()
    assert d.action == A.SKIP_USER_OVERRIDE
    assert run.status() == "user_override"
    before = len(run.calls())
    assert run.checkpoint().reason == "not_held"
    assert run.final_release().reason == "off"
    assert run.post_ready("findings_fixable").reason == "not_final"
    assert run.ready_calls() == [] and draft_calls(run) == []
    assert not any(c.startswith("pr ready") for c in run.calls()[before:])
    assert fake_gh.is_draft() is False  # the person's choice is left as it is

    # A ready-then-draft round trip is recognised by the timeline count too.
    trip = created(tmp_path, fake_gh, name="trip")
    trip.person_toggles(to_draft=False)
    trip.person_toggles(to_draft=True)
    assert trip.checkpoint().action == A.SKIP_USER_OVERRIDE
    assert trip.ready_calls() == [] and draft_calls(trip) == []
    assert fake_gh.is_draft() is True


@pytest.mark.parametrize("state", ["MERGED", "CLOSED"])
def test_a_merge_or_close_halts_every_guard_step(fake_gh, tmp_path, state):
    run = created(tmp_path, fake_gh)
    run.state = state
    run.sync()
    assert run.checkpoint().action == A.HALT_PR_NOT_OPEN
    assert run.final_release().action == A.HALT_PR_NOT_OPEN
    assert [e["reason"] for e in run.of_type("terminal_halted")] == ["pr_not_open"] * 2
    assert run.ready_calls() == [] and draft_calls(run) == []
    assert run.resume_report()["state"] == state


def terminal_of(run):
    return run.last_terminal()


def test_exit_status_table_clean_after_the_window(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    run.window_exit(run.window_outcome())
    assert terminal_of(run) == ("terminal_clean", None)
    assert fake_gh.is_draft() is False  # ready


def test_exit_status_table_final_decision_holds(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    run.terminal("terminal_max_rounds")  # the status the run already had
    finding(run, 1)
    d = run.final_release()
    assert (d.action, d.reason) == (A.HOLD, "threads_blocking")
    assert terminal_of(run) == ("terminal_max_rounds", None)  # the blocker is named
    assert fake_gh.is_draft() is True and run.ready_calls() == []


def test_exit_status_table_ready_call_failed_twice(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    fake_gh.flag("fail_ready")
    run.final_release()
    assert terminal_of(run) == ("terminal_halted", "draft_guard_release_failed")
    assert run.resume_report()["is_draft"] is True  # the live state is reported
    assert "terminal_clean" not in run.types()
    assert run.finish_clean() is False
    fake_gh.flag("fail_ready", False)


def test_exit_status_table_redraft_without_progress(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    finding(run, 1)
    assert run.post_ready("findings_fixable").action == A.ENGAGE
    fix_finding(run, 1)  # answered, but nothing was pushed
    d = run.final_release()
    assert (d.action, d.reason) == (A.HOLD, "redraft_without_progress")
    run.terminal("terminal_halted", d.reason)
    assert terminal_of(run) == ("terminal_halted", "redraft_without_progress")
    assert fake_gh.is_draft() is True


def test_exit_status_table_window_findings_capped(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    outcome = run.window_outcome(findings=2, rounds_left=False)
    assert outcome == "findings_capped"
    run.window_exit(outcome)
    assert terminal_of(run) == ("terminal_max_rounds", None)
    assert fake_gh.is_draft() is True and run.guard()["phase"] == "held"


def test_exit_status_table_window_pending_at_the_deadline(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    outcome = run.window_outcome(pending=True)
    assert outcome == "pending"
    run.window_exit(outcome)
    assert terminal_of(run) == ("terminal_timeout", "post_ready_window_timeout")
    assert fake_gh.is_draft() is True


def test_exit_status_table_window_head_moved(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    run.head = "c" * 40  # someone pushed after the ready call
    run.sync()
    outcome = run.window_outcome()
    assert outcome == "head_moved"
    run.window_exit(outcome)
    assert terminal_of(run) == ("terminal_halted", "pr_head_mismatch")
    assert fake_gh.is_draft() is True


def test_exit_status_table_window_auto_merge_armed(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    run.auto_merge = True  # armed after the PR became ready
    run.sync()
    outcome = run.window_outcome()
    assert outcome == "auto_merge_armed"
    run.window_exit(outcome)
    assert terminal_of(run) == ("terminal_halted", "auto_merge_armed")
    assert fake_gh.is_draft() is True


def test_exit_status_table_timeline_unreadable_in_the_window(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    fake_gh.flag("fail_timeline")
    assert "not re-drafted" in run.window_unreadable()
    assert terminal_of(run) == ("terminal_halted", "timeline_unreadable")
    fake_gh.flag("fail_timeline", False)
    assert fake_gh.is_draft() is False  # ready, reported, not re-drafted


def test_exit_status_table_engage_unavailable(fake_gh, tmp_path):
    fake_gh.flag("fail_ready")
    run = Guarded(tmp_path, fake_gh, is_draft=False)
    run.engage(mg.RUN_CYCLE)
    assert terminal_of(run) == ("terminal_halted", "draft_guard_unavailable")
    assert fake_gh.is_draft() is False  # as found
    assert run.status() == "unavailable"
    fake_gh.flag("fail_ready", False)


def test_exit_status_table_pr_closed(fake_gh, tmp_path):
    run = Guarded(tmp_path, fake_gh, state="CLOSED")
    assert run.engage(mg.RUN_CYCLE).action == A.HALT_PR_NOT_OPEN
    assert terminal_of(run) == ("terminal_halted", "pr_not_open")
    assert run.resume_report()["state"] == "CLOSED"


def test_no_run_ends_clean_with_a_failed_ready_or_an_unanswered_review(
    fake_gh, tmp_path
):
    failed = created(tmp_path, fake_gh, name="failed")
    fake_gh.flag("fail_ready")
    failed.final_release()
    fake_gh.flag("fail_ready", False)
    assert failed.finish_clean() is False

    waiting = created(tmp_path, fake_gh, name="waiting")
    waiting.initial_triggers({})
    released = waiting.final_release()  # ready, with the missing review named
    assert (released.reason, released.notes) == ("final", ("review_unanswered",))
    assert waiting.finish_clean() is False

    unconfirmed = created(tmp_path, fake_gh, name="unconfirmed")
    unconfirmed.push_start("fix-1")  # initiated, never confirmed
    assert unconfirmed.final_release().reason == "push_unconfirmed"
    assert unconfirmed.finish_clean() is False

    for run in (failed, waiting, unconfirmed):
        assert "terminal_clean" not in run.types()


def test_resume_inside_the_window_keeps_the_persisted_deadline_and_never_readies(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    request = ready_requests(run)[0]
    watermark = datetime.strptime(request["watermark"], "%Y-%m-%dT%H:%M:%SZ")
    deadline = datetime.strptime(request["deadline"], "%Y-%m-%dT%H:%M:%SZ")
    assert (deadline - watermark).total_seconds() == run.timeout
    d = run.resume_run()
    assert (d.action, d.reason) == (A.POST_READY_WINDOW, "finalized_resume")
    # The window re-reads with the persisted pair and recomputes the outcome.
    assert run.of_type("draft_guard_requested")[-1]["deadline"] == request["deadline"]
    assert run.window_outcome() == "clean"
    assert len(run.ready_calls()) == 1  # still only the original call


def test_resume_after_a_terminal_event_is_read_only(fake_gh, tmp_path):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    run.window_exit(run.window_outcome())
    assert run.last_terminal() == ("terminal_clean", None)
    before = mutations(run)
    report = run.resume_report()
    assert report == {"state": "OPEN", "is_draft": False, "head": HEAD}
    assert mutations(run) == before


@pytest.mark.parametrize(("mode", "ordinal"), [("draft", 2), ("off", 3)])
def test_a_finalized_log_resumed_at_monitor_2_or_with_the_guard_off_makes_no_call(
    fake_gh, tmp_path, mode, ordinal
):
    run = created(tmp_path, fake_gh)
    assert run.final_release().action == A.RELEASE
    run.mode, run.ordinal = mode, ordinal
    before = mutations(run)
    d = run.resume_run()
    assert d.action in (A.NOOP, A.REPORT_HELD)
    assert d.action is not A.POST_READY_WINDOW
    assert mutations(run) == before and len(run.ready_calls()) == 1
    assert draft_calls(run) == []


def test_a_failed_final_ready_then_a_crash_then_changed_evidence_holds(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh)
    key = run.request(
        mg.RUN_CYCLE, "ready", purpose=mg.PURPOSE_FINAL, expected_head=None
    )
    fake_gh.flag("fail_ready")
    assert run.script("--to", "ready", "--expect-head", HEAD).json["ok"] is False
    run.settle(mg.RUN_CYCLE, "ready", key, "failed", changed=False)
    fake_gh.flag("fail_ready", False)
    # Crash here. The resume answers RETRY_RELEASE, which re-runs the final decision first.
    d = run.resume_run()
    assert (d.action, d.reason) == (A.RETRY_RELEASE, "release_pending")
    calls_before = len(run.ready_calls())
    run.push_start("fix-1")  # a push is initiated meanwhile and never confirmed
    again = run.final_release()
    assert (again.action, again.reason) == (A.HOLD, "push_unconfirmed")
    assert len(run.ready_calls()) == calls_before  # no further ready call
    assert fake_gh.is_draft() is True and run.status() == "held"


def test_initial_triggers_follow_the_probe_cells(fake_gh, tmp_path):
    both = ("augment", "codex")
    cases = [
        ({"augment": "yes", "codex": "yes"}, ["augment", "codex"], []),
        ({"augment": "unknown", "codex": "unknown"}, ["augment", "codex"], []),
        ({"augment": "no", "codex": "yes"}, ["codex"], ["augment"]),
        ({"augment": "no", "codex": "no"}, [], ["augment", "codex"]),
    ]
    for index, (cells, want_posted, want_blockers) in enumerate(cases):
        run = created(tmp_path, fake_gh, name=f"cells{index}", reviewers=both)
        posted, blockers = run.initial_triggers(cells)
        assert (posted, blockers) == (want_posted, want_blockers), cells
        assert len(run.comment_posts()) == len(want_posted)
        for reviewer in want_posted:
            assert any(
                retrigger_phrase(None, reviewer) in c for c in run.comment_posts()
            )
        # A recorded trigger of cycle `run` is not posted again on a second pass.
        again, _ = run.initial_triggers(cells)
        assert again == [] and len(run.comment_posts()) == len(want_posted)
        assert run.log.rebuild_state()["rereview_request_count"] == 0
        # A stream with no draft trigger no longer holds the run; the notes name it.
        if want_blockers:
            d = run.final_release(reviews_unanswered=len(want_blockers))
            assert (d.action, d.reason) == (A.RELEASE, "final")
            assert "review_unanswered" in d.notes
            assert len(run.ready_calls()) == 1


def test_disposition_replies_are_idempotent_and_leave_a_blocking_thread_open(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh)
    findings = [
        {"comment_id": 101, "thread_id": "t1", "severity": "Low", "verified": True, "fixed": False},
        {"comment_id": 102, "thread_id": "t2", "severity": "Nit", "verified": True, "fixed": False},
        {"comment_id": 103, "thread_id": "t3", "severity": "Medium", "verified": False, "fixed": False},
        {"comment_id": 104, "thread_id": "t4", "severity": "High", "verified": True, "fixed": True},
        {"comment_id": 105, "thread_id": "t5", "severity": "Medium", "verified": True, "fixed": False},
    ]  # fmt: skip
    finding(run, 1, severity="Low", route="report")
    finding(run, 2, severity="Nit", route="report")
    finding(run, 3, severity="Medium", verified=False, route="report")
    finding(run, 4)
    finding(run, 5, severity="Medium")
    assert run.evidence().threads_unanswered == 5
    posted = run.dispositions(findings)
    texts = dict(posted)
    assert texts[101] == texts[102] == "not changed: Low/Nit, report-only"
    assert texts[103].startswith("not established:")
    assert texts[104].startswith("fixed in")
    assert texts[105].startswith("not changed: verified Medium or higher")
    state = run.log.rebuild_state()
    assert set(state["resolved_thread_ids"]) == {"t1", "t2", "t3", "t4"}
    evidence = run.evidence()
    assert evidence.threads_unanswered == 0 and evidence.threads_blocking == 1
    # A second pass posts nothing new: the replied and resolved ids make it idempotent.
    posts = len(run.comment_posts())
    assert run.dispositions(findings) == []
    assert len(run.comment_posts()) == posts
    assert set(run.log.rebuild_state()["resolved_thread_ids"]) == {
        "t1",
        "t2",
        "t3",
        "t4",
    }
    # The blocking thread holds the final release.
    d = run.final_release()
    assert (d.action, d.reason) == (A.HOLD, "threads_blocking")


# --- The open check before every remediation push (issue 1153) ------------------

GUARD_MODES = (mg.GuardMode.DRAFT, mg.GuardMode.OFF)
PUSH_EVENTS = {"push_decision", "push_initiated", "push_completed"}


@pytest.mark.parametrize("mode", GUARD_MODES)
def test_a_merged_pr_with_a_deleted_branch_halts_before_the_push(
    fake_gh, tmp_path, mode
):
    """The head guard alone passes (GitHub still returns the head of a merged PR); the open
    check halts in the draft and the off mode alike, and writes no push record."""
    run = Guarded(tmp_path, fake_gh, mode=mode, state="MERGED", branch_present=False)
    run.edit("fix-1")
    assert pr_head_ok(BRANCH, HEAD, BRANCH, run.head, False) is True
    assert run.open_check() is False
    halts = run.of_type("terminal_halted")
    assert len(halts) == 1
    assert halts[0]["reason"] == "pr_not_open"
    assert halts[0]["pr_state"] == "MERGED"
    assert halts[0]["remote_branch"] is False
    assert not PUSH_EVENTS & set(run.types())
    if mode == mg.GuardMode.OFF:
        assert run.script_calls == []  # the check never goes through the guard script
    # Issue 1593: a verified MERGED read at the exit is reported as a merge; the halt is not.
    assert run.exit_report() == MERGE_SEEN
    assert mg.merged_read(run.last_exit_read) is True
    assert [h["reason"] for h in run.of_type("terminal_halted")] == ["pr_not_open"]


@pytest.mark.parametrize("mode", GUARD_MODES)
@pytest.mark.parametrize(
    "state, branch_present, passes",
    [
        ("OPEN", True, True),
        ("OPEN", False, False),
        ("CLOSED", True, False),
        ("MERGED", True, False),
        ("CLOSED", False, False),
    ],
)
def test_only_an_open_pr_with_its_branch_passes_the_open_check(
    fake_gh, tmp_path, mode, state, branch_present, passes
):
    run = Guarded(
        tmp_path, fake_gh, mode=mode, state=state, branch_present=branch_present
    )
    assert run.open_check() is passes
    halts = run.of_type("terminal_halted")
    if passes:
        assert halts == []
    else:
        assert [h["reason"] for h in halts] == ["pr_not_open"]
        assert halts[0]["pr_state"] == state
        assert halts[0]["remote_branch"] is branch_present
    assert not PUSH_EVENTS & set(run.types())


@pytest.mark.parametrize("mode", GUARD_MODES)
def test_a_failed_state_read_halts_the_open_check(fake_gh, tmp_path, mode):
    run = Guarded(tmp_path, fake_gh, mode=mode)
    fake_gh.flag("fail_view")
    assert run.open_check() is False
    halt = run.of_type("terminal_halted")[0]
    assert halt["reason"] == "pr_not_open"
    assert halt["pr_state"] is None
    assert halt["remote_branch"] is True
    fake_gh.flag("fail_view", False)
    assert run.open_check() is True  # the same PR passes once it can be read
    assert len(run.of_type("terminal_halted")) == 1


@pytest.mark.parametrize("mode", GUARD_MODES)
def test_a_crash_redrive_whose_pr_merged_after_push_start_halts(
    fake_gh, tmp_path, mode
):
    """Branch B: the push never landed, the PR was merged and its branch deleted since."""
    run = Guarded(tmp_path, fake_gh, mode=mode)
    run.edit("fix-1")
    run.push_start("fix-1")  # push_initiated is on disk and nothing landed
    run.state = "MERGED"
    run.branch_present = False
    run.sync()
    branch, _dangling = run.resume_dangling_push(remote_reachable=False)
    assert branch == "not_landed"  # the push would be re-driven
    assert run.open_check() is False
    assert "push_completed" not in run.types()
    halt = run.of_type("terminal_halted")[0]
    assert (halt["reason"], halt["pr_state"], halt["remote_branch"]) == (
        "pr_not_open",
        "MERGED",
        False,
    )


# --- The exit report names a merge only on a verified read (issue 1593) -----------

MERGE_SEEN = f"merge_seen: pr={PR} repo={REPO} state=MERGED"


def _merge(run, state="MERGED"):
    """The owner merges (or closes) the pull request: the fake PR changes state."""
    run.state = state
    run.sync()


def test_a_pr_merged_in_the_post_ready_window_halts_once_and_the_exit_reports_it(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh)
    run.final_release()
    assert run.exit_report() is None  # still open: no alert
    _merge(run)
    before = mutations(run)
    d = run.post_ready("clean")
    assert (d.action, d.reason) == (A.HALT_PR_NOT_OPEN, "pr_not_open")
    assert [h["reason"] for h in run.of_type("terminal_halted")] == ["pr_not_open"]
    assert mutations(run) == before  # no ready call and no re-draft after the halt
    assert not PUSH_EVENTS & set(run.types())
    assert run.exit_report() == MERGE_SEEN
    assert mg.merged_read(run.last_exit_read) is True


def test_a_closed_unreadable_or_branchless_open_pr_never_gets_a_merge_report(
    fake_gh, tmp_path
):
    closed = Guarded(tmp_path, fake_gh, name="closed", state="CLOSED")
    assert closed.exit_report() is None
    assert closed.last_exit_read.state == "CLOSED"
    fake_gh.configure()
    unreadable = Guarded(tmp_path, fake_gh, name="unreadable")
    fake_gh.flag("fail_view")
    assert unreadable.exit_report() is None
    assert unreadable.last_exit_read.ok is False
    fake_gh.flag("fail_view", False)
    # An open PR whose head branch is gone halts the open check but is no merge either.
    branchless = Guarded(tmp_path, fake_gh, name="branchless", branch_present=False)
    assert branchless.open_check() is False
    assert branchless.exit_report() is None
    for run in (closed, unreadable, branchless):
        assert not PUSH_EVENTS & set(run.types())
        assert run.ready_calls() == []


def test_a_merge_seen_in_the_window_is_reported_when_the_exit_read_fails(
    fake_gh, tmp_path
):
    # The window's live read sees MERGED; the exit's own read then fails.
    run = created(tmp_path, fake_gh)
    run.final_release()
    _merge(run)
    d = run.post_ready("clean")
    assert (d.action, d.reason) == (A.HALT_PR_NOT_OPEN, "pr_not_open")
    fake_gh.flag("fail_view")
    assert run.exit_report() == MERGE_SEEN  # the earlier verified merge is kept
    assert run.last_exit_read.ok is False  # the failed exit read is reported apart
    fake_gh.flag("fail_view", False)
    assert not PUSH_EVENTS & set(run.types())


def test_a_failed_exit_read_alone_never_reports_a_merge(fake_gh, tmp_path):
    # The window saw an open pull request; the exit read then fails: nothing was verified.
    run = created(tmp_path, fake_gh)
    run.final_release()
    run.window_outcome()  # a live read of the open pull request
    fake_gh.flag("fail_view")
    assert run.exit_report() is None
    assert run.last_exit_read.ok is False
    fake_gh.flag("fail_view", False)


def test_an_open_read_then_a_merged_read_reports_false_then_true(fake_gh, tmp_path):
    run = Guarded(tmp_path, fake_gh)
    assert run.exit_report() is None
    assert mg.merged_read(run.last_exit_read) is False
    _merge(run)
    assert run.exit_report() == MERGE_SEEN
    assert mg.merged_read(run.last_exit_read) is True


def test_a_resume_over_a_merged_halt_reports_again_and_changes_nothing(
    fake_gh, tmp_path
):
    run = created(tmp_path, fake_gh)
    run.final_release()
    _merge(run)
    run.post_ready("clean")
    logged = run.types()
    resumed = Guarded(tmp_path, fake_gh, name="run", state="MERGED")
    # Nothing survives a resume: the exit reads again and reports the merge once more.
    assert resumed.exit_report() == MERGE_SEEN
    assert resumed.types() == logged  # the report writes no event
    assert [c for c in resumed.calls() if c.startswith("pr ready")] == []
    assert not PUSH_EVENTS & set(resumed.types())
    assert [h["reason"] for h in resumed.of_type("terminal_halted")] == ["pr_not_open"]
