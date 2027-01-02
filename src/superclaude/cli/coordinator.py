"""`superclaude coordinator`: checks the coordinator runs itself.

`plan-check` answers one question: may the build of a plan start under
standing order O1. It passes only the result of a plan review that was run in
the caller's own checkout, for the plan text as it stands. A result file that
lies in the plan's worktree, or anywhere outside the caller's checkout, never
passes, because the worker can write such a file.
"""

from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
from itertools import combinations
from pathlib import Path

import click
import yaml

from superclaude.cli.reflect.contract import derive_verdict
from superclaude.cli.reflect.models import Verdict

_HEX64 = re.compile(r"[0-9a-fA-F]{64}")
_CARD = re.compile(r"reviewer-([1-9][0-9]*)-card\.(?:yaml|md)")
_PERSON_FLAGS = (
    "needs_human_decision",
    "user_decision_required",
    "cannot_validate_without_user_input",
    "input_drift_detected",
    "blocked_by_low_confidence",
)


def _top(folder: Path) -> Path | None:
    """The git top level of `folder`, symbolic links resolved, or None."""
    done = subprocess.run(
        ["git", "-C", str(folder), "rev-parse", "--show-toplevel"],
        capture_output=True,
        check=False,
    )
    if done.returncode or not done.stdout.strip():
        return None
    # Bytes, not text: a path need not be valid UTF-8 or free of end spaces.
    return Path(os.fsdecode(done.stdout.removesuffix(b"\n"))).resolve()


def _beside(value: object, folder: Path) -> bool:
    """True when `value` is a path whose resolved parent is `folder`."""
    if not isinstance(value, str) or not value:
        return False
    return (folder / value).resolve().parent == folder


def _is_count(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def _two_reviewer_cards(folder: Path) -> bool:
    """True when two reviewer numbers left cards of differing content in `folder`."""
    cards: dict[str, set[bytes]] = {}
    for path in (folder / "reviewer-cards").glob("*"):
        match = _CARD.fullmatch(path.name)
        real = path.resolve()
        if match and real.is_file() and real.is_relative_to(folder):
            if text := real.read_bytes().strip():
                cards.setdefault(match[1], set()).add(text)
    return any(cards[a].isdisjoint(cards[b]) for a, b in combinations(cards, 2))


def _degraded(data: dict, folder: Path) -> bool:
    """True when the review found something for a person, or lost its own footing."""
    # A second tier counts only with its adversarial merge, and a one-tier
    # `partial` is what a review whose second tier failed looks like.
    tier, merge = data.get("tier_reached"), data.get("merge_method")
    # `True == 1`, so compare the type first.
    if type(tier) is not int:
        return True
    if tier == 2:
        if merge != "adversarial":
            return True
    elif tier != 1 or merge not in (None, "adversarial"):
        return True
    elif data.get("status") == "partial":
        return True
    # The reflect wrapper's own reading of a result. A plan review may stop at
    # one tier, runs on one vendor and has no verification stage, so none of
    # those counts against it. `partial` is judged above; it is set to `success`
    # here because the wrapper stops at it before it looks at anything else.
    probe = {**data, "status": "success", "verification_ran": None}
    # A merged review with two reviewers' cards counts although its model mix is
    # `degraded`. The cards do not prove two models ran. Only that one field is
    # taken out, so the wrapper still runs every check after it.
    if (
        tier == 2
        and data.get("t2_model_class_diversity") == "degraded"
        and _two_reviewer_cards(folder)
    ):
        del probe["t2_model_class_diversity"]
    result = derive_verdict(
        probe,
        expected_tier=1,
        allow_single_vendor=True,
        child_rc=0,
    )
    # "tier-mismatch" only says a second tier ran where one was enough.
    return result.verdict is not Verdict.PASS and result.reason != "tier-mismatch"


def _word(plan: str, review: str, plan_sha256: str | None) -> str:
    # The word of the step in progress: any error, foreseen or not, prints it.
    on_error = "plan-unreadable"
    try:
        plan_file = Path(plan).resolve()
        plan_bytes = plan_file.read_bytes()
        plan_tree = _top(plan_file.parent)
        if plan_tree is None:
            return "plan-unreadable"
        if plan_sha256 is None or not _HEX64.fullmatch(plan_sha256):
            return "plan-hash-invalid"
        recorded = plan_sha256.lower()

        on_error = "review-not-own-run"
        own_tree = _top(Path.cwd())
        if own_tree is None or own_tree == plan_tree:
            return "review-not-own-run"

        on_error = "review-unreadable"
        # Components, never a string prefix: /a/tree-2 is not inside /a/tree.
        result = Path(review).resolve()
        if result.is_relative_to(plan_tree):
            return "review-in-plan-worktree"
        if not result.exists():
            return "review-missing"
        if not result.is_relative_to(own_tree):
            return "review-not-own-run"
        data = yaml.safe_load(result.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return "review-unreadable"

        on_error = "review-not-own-run"
        # A result copied from another run's folder still names that run's files.
        folder = result.parent
        if not _beside(data.get("report_path"), folder):
            return "review-not-own-run"
        audit = data.get("audit_log_path")
        if audit is not None and not _beside(audit, folder):
            return "review-not-own-run"

        on_error = "review-broken"
        counts = data.get("finding_counts")
        blocking = counts.get("blocking") if isinstance(counts, dict) else None
        status = data.get("status")
        if (
            data.get("mode") != "pre"
            or status not in ("success", "partial")
            or data.get("evidence_validator_ran") is not True
            or not _is_count(blocking)
        ):
            return "review-broken"
        if blocking >= 1:
            return "review-not-pass"

        if hashlib.sha256(plan_bytes).hexdigest() != recorded:
            return "plan-changed"
        # A result must say which plan text it read; without that it proves
        # nothing about this plan.
        hashes = data.get("input_sha256")
        tasklist = hashes.get("tasklist") if isinstance(hashes, dict) else None
        if not isinstance(tasklist, str) or not _HEX64.fullmatch(tasklist):
            return "review-broken"
        if tasklist.lower() != recorded:
            return "plan-changed"
        # Checked here, not above, so a failed review still says it did not pass.
        if audit is None:
            return "review-broken"

        # Unknown is not no: only the boolean false clears a flag.
        if any(data.get(flag) is not False for flag in _PERSON_FLAGS):
            return "review-needs-person"
        dropped = data.get("citations_dropped")
        if status == "partial" and not (_is_count(dropped) and dropped == 0):
            return "review-needs-person"
        if _degraded(data, folder):
            return "review-needs-person"
        return "pass"
    except Exception:  # never a traceback, never a pass
        return on_error


@click.group("coordinator")
def coordinator_group() -> None:
    """Checks the coordinator runs itself."""


@coordinator_group.command("plan-check")
@click.option("--plan", required=True, help="The plan file whose build would start.")
@click.option(
    "--review",
    required=True,
    help="The return-contract.yaml of the plan review you ran yourself.",
)
@click.option(
    "--plan-sha256",
    default=None,
    help="The plan's sha256 as you recorded it before that review run.",
)
def plan_check(plan: str, review: str, plan_sha256: str | None) -> None:
    """May the build of this plan start under standing order O1?

    Run it from your own checkout, right after your own plan review. It prints
    one word and exits 0 only for `pass`; every other word exits 1.

    Limit: all sessions run under one user account, so the command makes a
    forged pass harder, not impossible.

    Limit: only the plan file's text is compared. Files the plan links to are
    not checked and can change after the review.
    """
    word = _word(plan, review, plan_sha256)
    click.echo(word)
    sys.exit(0 if word == "pass" else 1)
