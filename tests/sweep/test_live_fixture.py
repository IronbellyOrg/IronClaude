"""The rows of the live sweep of 2026-12-23T05:32:38Z (issue 1599), run through the real code.

Worker records are parsed by ``parse_worker_show``, transcripts are written and read back, the join and
``classify_all`` are the real ones. No Orca call. ``fixtures/SOURCES.md`` says where the values come from.
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path

from superclaude.cli.sweep import probes
from superclaude.cli.sweep.classify import classify_all
from superclaude.cli.sweep.models import (
    SourceCoverage,
    SweepContext,
    SweepInput,
    TabMapEntry,
)

FIXTURE = Path(__file__).parent / "fixtures" / "live-20261223"
RUN = "run_live"
WINDOW = timedelta(hours=6)
SILENT = ("live but silent", "quiet")
WORKING = ("working", "advancing")
UNKNOWN = ("could not determine", "unknown")

# Dispatch ids of the fixture. ``ctx_fbc54b16e216`` was unsettled, the other nine were settled.
DISPATCHES = (
    "ctx_1a34e02ad310",
    "ctx_5030c27893af",
    "ctx_619c7b4324b1",
    "ctx_85a9c198ade7",
    "ctx_932c0a5c01b3",
    "ctx_addfe297e8ef",
    "ctx_ba5b603a7377",
    "ctx_d13c6c957047",
    "ctx_eb2b6f03ca61",
    "ctx_fbc54b16e216",
)
# The two sessions with no Orca row.
LOOSE = ("coordinator", "pane-moved")


def _stamp(when: datetime) -> str:
    return when.isoformat().replace("+00:00", "Z")


def _rows(folder: Path, shift: timedelta = timedelta()) -> dict[str, tuple[str, str]]:
    """``{row name: (class, progress)}`` for the fixture, every reply moved by ``-shift``."""
    shows = json.loads((FIXTURE / "worker-shows.json").read_text())
    times = json.loads((FIXTURE / "record-times.json").read_text())
    observed = datetime.fromisoformat(times["observed_at"].replace("Z", "+00:00"))
    observations = [probes.parse_worker_show(RUN, None, show) for show in shows]
    by_dispatch = {o.dispatch: o for o in observations}

    project = folder / "-home-user-workspaces"
    project.mkdir(parents=True, exist_ok=True)
    tails, tab_map, names = [], [], {}
    for entry in times["seconds_relative_to_observed_at"]:
        sid = entry["session"]
        first = observed + timedelta(seconds=entry["first_record_s"])
        reply = observed + timedelta(seconds=entry["last_assistant_s"]) - shift
        last = observed + timedelta(seconds=entry["last_record_s"]) - shift
        records = [("user", first), ("assistant", reply)]
        if last > reply:
            records.append(("system", last))
        path = project / f"{sid}.jsonl"
        path.write_text(
            "".join(
                json.dumps({"type": kind, "sessionId": sid, "timestamp": _stamp(at)})
                + "\n"
                for kind, at in records
            )
        )
        tails.append(probes.read_transcript_tail(path))
        orca = by_dispatch.get(entry["row"])
        if orca is None:
            names[f"transcript:{sid}"] = entry["row"]
            continue
        names[f"orca:{orca.dispatch}"] = orca.dispatch
        tab_map.append(
            TabMapEntry(
                file_name=orca.pane_key.replace(":", "+"),
                session_id=sid,
                launch_dir="/home/user/workspaces",
                terminal_handle=orca.session_join,
            )
        )

    inp = SweepInput(
        orca_rows=tuple(observations),
        contracts=(),
        transcripts=tuple(tails),
        tab_map=tuple(tab_map),
        worktrees=(),
        sources=(
            SourceCoverage(f"orca worker-list {RUN}", "read", None, None),
            SourceCoverage("ccsession orca-tabs", "read", None, None),
        ),
        orca_available=True,
        orca_binary="orca",
        orca_version=None,
        truncated=False,
        collected_start=observed,
        collected_end=observed + timedelta(seconds=46),
    )
    ctx = SweepContext(observed, WINDOW, observed - WINDOW, folder, (RUN,))
    result = classify_all(inp, ctx)
    return {
        names[c.row.row_id]: (c.classification.class_name, c.row.progress)
        for c in result.rows
    }


def test_every_replying_session_of_the_live_sweep_is_working(tmp_path):
    got = _rows(tmp_path)
    assert got == {name: WORKING for name in DISPATCHES + LOOSE}


def test_the_same_sessions_silent_for_an_hour_are_reported(tmp_path):
    got = _rows(tmp_path, shift=timedelta(hours=1))
    expected = {name: SILENT for name in DISPATCHES}
    expected.update({name: UNKNOWN for name in LOOSE})
    assert got == expected
