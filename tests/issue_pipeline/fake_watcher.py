"""A fake watcher config and store for tests that write a ``ready`` handoff (issue 985).

``handoff-create --outcome ready`` asks the watcher's store whether the watcher launched
the claim; with no such proof it writes ``blocked``, ``manual-claim``.
"""

from __future__ import annotations

import json
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path

from superclaude.cli.issue_watch import record

# Later than every claim start time the tests use.
LATER = datetime(2026, 12, 5, 0, 0, 0, tzinfo=timezone.utc)
# The claim start time the tests use: the watcher launched that claim just then.
LAUNCHED = datetime(2026, 12, 1, 0, 0, 0, tzinfo=timezone.utc)


def watcher_entry(n: int, **fields: object) -> record.Entry:
    """A claim the watcher launched and saw claimed; ``fields`` replaces any part."""
    entry = record.Entry(
        issue=n,
        state="claimed",
        attempts=0,
        launches=1,
        operation_id=None,
        approver_id=7,
        approval_event_id=1000 + n,
        approved_at=LATER,
        launch_cwd=None,
        launch_login="bot",
        launch_account_id=5,
        consumed_at=LATER,
        pending_at=LAUNCHED,
        created_at=LATER,
        updated_at=LATER,
        lease_expires_at=None,
        last_reason="claimed",
    )
    return replace(entry, **fields)


def put_watcher(
    home: Path, repo: str, *entries: record.Entry, name: str = "issue-watch.json"
) -> Path:
    """Write ``<home>/.config/superclaude/<name>`` and its store; return the state folder.

    The caller points ``HOME`` at ``home``.
    """
    state = home / "watcher-state"
    state.mkdir(mode=0o700, parents=True, exist_ok=True)
    config = home / ".config" / "superclaude" / name
    config.parent.mkdir(parents=True, exist_ok=True)
    config.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "project_id": "PVT_test",
                "worktree": str(home / "watcher-worktree"),
                "approvers_file": str(home / "no-such-approvers-file"),
                "state_dir": str(state),
                "repo": repo,
            }
        )
    )
    doc = record.StoreDoc(
        schema_version=record.SCHEMA_VERSION,
        created_at=LATER,
        next_permitted_at=None,
        last_completed_cycle_at=None,
        considered={},
        consumed_log=(),
        entries={e.issue: e for e in entries},
        seen_status={},
        rearmed={},
    )
    try:
        record.init_state(state, LATER).save(doc)
    except record.StateExists:
        record.FileStore(state).save(doc)  # a test that changes what the watcher knows
    return state
