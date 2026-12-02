"""The read-only claim-time status of one issue (plan Task 12, design 14.8).

``stage-status`` answers ``no-plan-reply`` when no coordinator plan reply exists, so it
cannot confirm the claim-time approval at a level without a plan boundary or after an
in-session go-ahead. This module composes the watcher's own reads and predicates the way
``cycle._revalidate`` and the approval merge of ``cycle._events`` and ``cycle._approve``
do, and reports six closed values: approval, assignee, labels, edits since the approval,
the issue state and the live Project Status. The first five gate; the Status is data and
is never refused.

It issues only read calls (``gh api`` GET and fixed read-only GraphQL queries) and writes
nothing. Every printed word comes from a closed set; no GitHub text is echoed.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime

from superclaude.cli.issue_watch import github as gh
from superclaude.cli.issue_watch import predicates
from superclaude.cli.issue_watch.runner import Runner

ACCEPTED = "accepted"
OTHER_STATUS = "other"
NO_ITEM = "none"
STATUS_WORDS = frozenset(
    {
        *predicates.ALLOWED_STATUSES,
        *predicates.IMPLEMENT_SOURCE_STATUSES,
        "In progress",  # where a Ready claim is once its worker began (issue 1057)
        "Done",
    }
)
"""The Status names printed as they are; any other live Status prints ``other``."""

_REASON = re.compile(r"[a-z][a-z_]{0,39}")


class ClaimRefused(Exception):
    """A read or an input failed; ``reason`` is a closed word."""

    def __init__(self, reason: str | None) -> None:
        text = reason if reason and _REASON.fullmatch(reason) else "unreadable"
        super().__init__(text)
        self.reason = text


@dataclass(frozen=True)
class ClaimInputs:
    """What the watcher cycle has and the verb needs: config keys and the store time."""

    trigger_label: str
    approval_label: str
    approvers: frozenset[int]
    excluded_ids: frozenset[int]
    project_id: str
    store_created_at: datetime


@dataclass(frozen=True)
class ClaimStatus:
    issue: int
    approval: str
    assignee: str
    labels: str
    edited_since_approval: str
    status: str
    state: str = "open"

    @property
    def ok(self) -> bool:
        """True when the five gates hold; the Status never decides."""
        return (
            self.approval == ACCEPTED
            and self.assignee == "own"
            and self.labels == "ok"
            and self.edited_since_approval == "no"
            and self.state == "open"
        )

    def lines(self) -> list[str]:
        return [
            f"issue: {self.issue}",
            f"approval: {self.approval}",
            f"assignee: {self.assignee}",
            f"labels: {self.labels}",
            f"edited_since_approval: {self.edited_since_approval}",
            f"state: {self.state}",
            f"status: {self.status}",
        ]


def _value(read: gh.Read) -> object:
    if read.value is None:
        raise ClaimRefused(read.reason)
    return read.value


def _labels_word(trigger_present: bool, approval_present: bool) -> str:
    if trigger_present and approval_present:
        return "ok"
    if approval_present:
        return "missing_trigger"
    return "missing_approval" if trigger_present else "missing_both"


def claim_status(
    issue: int,
    runner: Runner,
    inputs: ClaimInputs,
    repo: str,
    timeout_for: Callable[[], float | None],
) -> ClaimStatus:
    """Read the issue and return its closed claim-time status; raises ``ClaimRefused``."""
    budget = gh.CallBudget()
    login = _value(gh.user(runner, timeout_for)).login  # type: ignore[attr-defined]
    snap: predicates.IssueSnapshot = _value(  # type: ignore[assignment]
        gh.reread(runner, budget, issue, timeout_for, repo=repo)
    )
    label_events = _value(gh.events(runner, budget, issue, timeout_for, repo=repo))
    field_events = _value(
        gh.approval_events(runner, budget, issue, timeout_for, repo=repo)
    )
    events = predicates.merge_approval_events(label_events, field_events)  # type: ignore[arg-type]
    labels_now = predicates.with_approval_field(snap.labels, events)
    approval = predicates.approval_of(
        events,
        labels_now=labels_now,
        trigger_label=inputs.trigger_label,
        approval_label=inputs.approval_label,
        approvers=inputs.approvers,
        store_created_at=inputs.store_created_at,
        excluded_ids=inputs.excluded_ids,
    )
    owned, _ = predicates.is_intended_owner(snap.assignees, login)
    edited = "n/a"
    if approval.approved:
        edits = _value(gh.edits(runner, budget, issue, timeout_for, repo=repo))
        assert approval.approved_at is not None
        changed = predicates.unchanged_since(
            approval.approved_at,
            edits,  # type: ignore[arg-type]
            events,
            own_login=login,
        )
        edited = "no" if changed is None else "yes"
    items = _value(gh.project_items(runner, budget, issue, timeout_for, repo=repo))
    item = predicates.live_item(items, inputs.project_id)  # type: ignore[arg-type]
    if item is None or item.status_name is None:
        status = NO_ITEM
    else:
        status = item.status_name if item.status_name in STATUS_WORDS else OTHER_STATUS
    return ClaimStatus(
        issue=issue,
        approval=ACCEPTED if approval.approved else (approval.reason or "not_approved"),
        assignee="own" if owned else "other",
        labels=_labels_word(
            inputs.trigger_label in snap.labels,
            inputs.approval_label in labels_now,
        ),
        edited_since_approval=edited,
        status=status,
        state="open" if snap.state.lower() == "open" else "closed",
    )
