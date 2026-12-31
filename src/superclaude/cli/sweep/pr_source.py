"""The open pull request source of the engine tick's sweep (issue 1347, stage 2, Task 11).

One read-only source: the open pull requests of the repository that the origin of the swept checkout
names, and only when that is one of ``models.watched_repos()``. Any other origin (or none) records the source as
unscanned and queries nothing. The process starts live in ``probes`` (the only module that starts
one): the origin through the allowed ``config --show-origin --list -z`` git read, the pull requests
through ``probes.gh_pr_list``, which checks its argv against the ``gh`` policy before the process starts.

The source reads once, with the limit ``PR_LIST_LIMIT`` (``gh pr list`` has no page flag). A failed call,
failed authentication, a rate limit, a timeout, malformed output, or a list of exactly the limit
(coverage unknown) records the source as unscanned with a reason, never as a pull request disappearing.
Only the number of a pull request is compared by the watcher; title and branch are display text.
"""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

from superclaude.cli.engine.allowlist import PR_LIST_LIMIT, ArgvRejected

from . import probes
from .models import PullRequest, SourceCoverage, watched_repos

# The payload source name the watcher counts as the pull-request source; it must equal
# ``coord_watch.observation.PR_SOURCE`` (that package imports this one, so the pin is a test).
SOURCE_NAME = "gh pr list"


def _unscanned(reason: str) -> tuple[tuple[PullRequest, ...], SourceCoverage]:
    return (), SourceCoverage(SOURCE_NAME, "unscanned", None, reason)


def _budget_reason(budget: probes.Budget) -> str:
    return probes._unscanned(budget.budget_reason()) or "time budget reached"


def _failed(
    exc: Exception, budget: probes.Budget
) -> tuple[tuple[PullRequest, ...], SourceCoverage]:
    """An unscanned source for a failed call; a timeout the budget cut is reported as the budget."""
    if str(exc).startswith("timeout") and budget.cut():
        return _unscanned(_budget_reason(budget))
    return _unscanned(str(exc))


def parse(text: str) -> tuple[PullRequest, ...] | None:
    """The pull requests of a ``gh pr list --json`` reply, sorted by number; None when malformed."""
    try:
        data = json.loads(text)
    except ValueError:
        return None
    if not isinstance(data, list):
        return None
    found: dict[int, PullRequest] = {}
    for item in data:
        if not isinstance(item, dict):
            return None
        number, title = item.get("number"), item.get("title")
        branch, draft = item.get("headRefName"), item.get("isDraft")
        if (
            not isinstance(number, int)
            or isinstance(number, bool)
            or number < 1
            or number in found
            or not isinstance(title, str)
            or not isinstance(branch, str)
            or not isinstance(draft, bool)
        ):
            return None
        found[number] = PullRequest(number, title, branch, draft)
    return tuple(found[n] for n in sorted(found))


def read(
    root: Path, budget: probes.Budget
) -> tuple[tuple[PullRequest, ...], SourceCoverage]:
    """The open pull requests and the coverage row of the source; never raises."""
    timeout = budget.call_timeout()
    if timeout is None:
        return _unscanned(_budget_reason(budget))
    try:
        origin = probes.read_origin_repo(root, timeout)
    except probes.GitCallFailed as exc:
        if str(exc).startswith("timeout") and budget.cut():
            return _unscanned(_budget_reason(budget))
        return _unscanned("origin not readable")
    if origin is None:
        return _unscanned("origin is empty or not a GitHub address")
    repos = watched_repos()
    if origin not in repos:
        return _unscanned(f"origin is not {' or '.join(sorted(repos))}")
    timeout = budget.call_timeout()
    if timeout is None:
        return _unscanned(_budget_reason(budget))
    try:
        text = probes.gh_pr_list(origin, timeout)
    except ArgvRejected as exc:
        return _unscanned(str(exc))
    except probes.GhCallFailed as exc:
        return _failed(exc, budget)
    pulls = parse(text)
    if pulls is None:
        return _unscanned("malformed gh output")
    if len(pulls) >= PR_LIST_LIMIT:
        return _unscanned(f"list is at the limit of {PR_LIST_LIMIT}: coverage unknown")
    pulls = tuple(replace(pull, repo=origin) for pull in pulls)
    return pulls, SourceCoverage(SOURCE_NAME, "read", None, None)
