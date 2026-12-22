"""The transcript's real folder (issue 1238): the Claude project key is lossy, ``cwd`` is not.

The owned child ``worktrees/IronClaude/tools-issue-5`` and the foreign
``worktrees/IronClaude-tools/issue-5`` encode to one project key, so one Claude project folder can
hold the transcripts of both. The sweep reads each transcript's own ``cwd`` and keeps a transcript
only when that folder is inside the project scope.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

from superclaude.cli.sweep import probes
from superclaude.cli.sweep.models import TranscriptTail
from superclaude.cli.sweep.scope import project_scope

NOW = datetime(2026, 12, 21, 12, 0, tzinfo=timezone.utc)


def _layout(tmp_path: Path):
    top = tmp_path.resolve()
    main = top / "IronClaude"
    (main / ".git").mkdir(parents=True)
    owned = top / "worktrees" / "IronClaude" / "tools-issue-5"
    foreign = top / "worktrees" / "IronClaude-tools" / "issue-5"
    for folder in (owned, foreign):
        folder.mkdir(parents=True)
    assert probes._project_key(owned) == probes._project_key(foreign)
    return main, owned, foreign


def _lines(*records: dict) -> bytes:
    return b"".join(json.dumps(r).encode() + b"\n" for r in records)


def _tail(folder: Path, cwd: str | None, name: str) -> TranscriptTail:
    key = probes._project_key(folder)
    record = {"timestamp": "2026-12-21T11:00:00Z", "sessionId": name}
    if cwd is not None:
        record["cwd"] = cwd
    return probes._tail_from_bytes(
        Path("/projects") / key / f"{name}.jsonl", _lines(record), True, NOW
    )


def test_the_launch_folder_is_the_first_cwd_that_encodes_to_the_key(tmp_path):
    _main, owned, foreign = _layout(tmp_path)
    key = probes._project_key(owned)
    records = [
        {"type": "mode"},  # no cwd
        {"cwd": "/somewhere/else"},  # a later `cd`: its key is another one
        {"cwd": 5},  # not text
        {"cwd": "relative/dir"},  # not absolute
        {"cwd": str(foreign)},
        {"cwd": str(owned)},
    ]
    assert probes._launch_folder(records, key) == str(foreign)
    # a cwd that is present but not an absolute text path cannot be judged by the key
    assert probes._launch_folder(records[:4], key) == probes.UNUSABLE_CWD
    # no cwd at all, or only a later `cd`: nothing to compare, the key decides as before
    assert probes._launch_folder(records[:2], key) is None
    assert probes._launch_folder(["not a record", None], key) is None


def test_a_tail_carries_the_real_folder_of_its_transcript(tmp_path):
    _main, owned, foreign = _layout(tmp_path)
    assert _tail(owned, str(owned), "S1").launch_folder == str(owned)
    assert _tail(foreign, str(foreign), "S2").launch_folder == str(foreign)
    assert (
        _tail(owned, None, "S3").launch_folder is None
    )  # an older transcript: judged by key as before


def test_the_scope_guard_drops_the_foreign_transcript_and_keeps_the_owned_one(tmp_path):
    main, owned, foreign = _layout(tmp_path)
    scope = project_scope(main)
    transcripts = (
        _tail(owned, str(owned), "S1"),
        _tail(foreign, str(foreign), "S2"),
        _tail(owned, None, "S3"),  # no folder recorded: kept by key, as before
        _tail(
            owned, "relative/dir", "S4"
        ),  # a folder that is not usable: not provable, dropped
    )
    state = SimpleNamespace(admitted_dispatches={}, admitted_ready=frozenset())
    _obs, _contracts, kept, _tabs, _trees, removed = probes._scope_guard(
        scope, (owned,), state, [], (), transcripts, (), []
    )
    assert [t.session_id for t in kept] == ["S1", "S3"]
    assert removed == 2
