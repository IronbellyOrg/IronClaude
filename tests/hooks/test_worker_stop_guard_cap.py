"""The block cap, the reservation failures and a parallel race (issue 1305).

The script is run for real with ``bash``. ``HOME`` and ``PATH`` live in ``tmp_path``;
``PATH`` holds only links to the tools the script uses plus a fake ``orca`` that always
answers with one open dispatch row for the test handle. Each call runs one stop.
"""

from __future__ import annotations

import copy
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HOOK = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/hooks/scripts/worker-stop-guard.sh"
)
FIXTURE = json.loads(
    (Path(__file__).parent / "fixtures/worker_stop/orca-worker-list.json").read_text()
)
BASH = shutil.which("bash") or "bash"
OPEN = "term_00000000-0000-4000-8000-000000000001"
DISP = "ctx_aaaaaaaaaaaa"
PAYLOAD = {"session_id": "sess-1", "stop_hook_active": False, "hook_event_name": "Stop"}
ALL_TOOLS = ["cat", "stat", "mkdir", "rm", "jq", "timeout", "head"]

FAKE = """#!{python}
import json, os
print(json.dumps(json.load(open(os.environ["FAKE_PAGE"]))))
"""


def _page(disp: str) -> dict:
    page = copy.deepcopy(FIXTURE)
    row = page["result"]["workers"][0]
    row.update(
        agentTerminalHandle=OPEN,
        dispatchStatus="dispatched",
        taskId="task_aaaaaaaaaaaa",
        dispatchId=disp,
    )
    page["result"]["workers"] = [row]
    page["result"]["page"].update(hasMore=False, nextCursor=None)
    return page


def _state(home_root: Path) -> Path:
    return home_root / "home" / ".claude" / "state" / "worker-stop"


def _blocks(home_root: Path) -> Path:
    return _state(home_root) / "blocks"


def _env(home_root: Path, disp: str = DISP, var: str | None = "enforce") -> dict:
    """Make the test home (tools linked once, fake orca, page for ``disp``)."""
    home_root.mkdir(parents=True, exist_ok=True)
    (home_root / "home").mkdir(exist_ok=True)
    bindir = home_root / "bin"
    bindir.mkdir(exist_ok=True)
    for tool in ALL_TOOLS:
        link = bindir / tool
        if not link.exists():
            found = shutil.which(tool)
            assert found, tool
            link.symlink_to(found)
    fake = bindir / "orca"
    fake.write_text(FAKE.format(python=sys.executable))
    fake.chmod(0o755)
    page = home_root / f"page-{disp}.json"
    page.write_text(json.dumps(_page(disp)))
    env = {
        "HOME": str(home_root / "home"),
        "PATH": str(bindir),
        "ORCA_TERMINAL_HANDLE": OPEN,
        "FAKE_PAGE": str(page),
    }
    if var is not None:
        env["SUPERCLAUDE_WORKER_STOP_GUARD"] = var
    return env


def _stop(home_root: Path, env: dict | None = None, payload=PAYLOAD):
    """One stop; returns the completed process and the newest log row."""
    env = env or _env(home_root)
    done = subprocess.run(
        [BASH, str(HOOK)],
        input=json.dumps(payload).encode(),
        capture_output=True,
        env=env,
        timeout=20,
    )
    assert done.returncode == 0
    log = _state(home_root) / "decisions.jsonl"
    rows = (
        [json.loads(line) for line in log.read_text().splitlines()]
        if log.exists()
        else []
    )
    return done, (rows[-1] if rows else None)


def _block(done) -> dict:
    """The one printed block object; checks its shape."""
    (line,) = done.stdout.decode().splitlines()
    out = json.loads(line)
    assert set(out) == {"decision", "reason"}
    assert out["decision"] == "block" and out["reason"]
    assert "continue" not in out
    return out


def _slots(home_root: Path) -> list[str]:
    folder = _blocks(home_root)
    return sorted(p.name for p in folder.iterdir()) if folder.is_dir() else []


# --- the cap -------------------------------------------------------------------


def test_stops_one_and_two_block_and_take_slots_one_and_two(tmp_path):
    for n in (1, 2):
        done, row = _stop(tmp_path)
        _block(done)
        assert (row["decision"], row["blocks"], row["would_block"]) == (
            "block",
            n,
            True,
        )
        assert row["reason_code"] == "ok"
        assert _slots(tmp_path) == [f"{DISP}.{i}" for i in range(1, n + 1)]


def test_stop_three_prints_nothing_and_logs_cap_reached(tmp_path):
    for _ in range(2):
        _block(_stop(tmp_path)[0])
    done, row = _stop(tmp_path)
    assert done.stdout == b""
    assert (row["decision"], row["reason_code"]) == ("allow", "cap_reached")
    assert (row["blocks"], row["would_block"]) == (2, False)
    assert _slots(tmp_path) == [f"{DISP}.1", f"{DISP}.2"]


def test_log_mode_never_blocks_and_never_creates_the_blocks_folder(tmp_path):
    env = _env(tmp_path, var=None)
    for _ in range(3):
        done, row = _stop(tmp_path, env)
        assert done.stdout == b""
        assert (row["mode"], row["decision"], row["would_block"]) == (
            "log",
            "allow",
            True,
        )
    assert not _blocks(tmp_path).exists()


def test_a_different_dispatch_starts_again_at_one(tmp_path):
    for _ in range(3):
        _stop(tmp_path)
    done, row = _stop(tmp_path, _env(tmp_path, disp="ctx_cccccccccccc"))
    _block(done)
    assert row["blocks"] == 1
    assert _slots(tmp_path) == [f"{DISP}.1", f"{DISP}.2", "ctx_cccccccccccc.1"]


def test_a_stop_after_a_block_with_stop_hook_active_allows_and_uses_no_slot(tmp_path):
    _block(_stop(tmp_path)[0])
    done, _ = _stop(tmp_path, payload={**PAYLOAD, "stop_hook_active": True})
    assert done.stdout == b""
    assert _slots(tmp_path) == [f"{DISP}.1"]
    done, row = _stop(tmp_path)  # the cap is still 2: the second block is not spent
    _block(done)
    assert row["blocks"] == 2


# --- reservation failures allow -----------------------------------------------


def _assert_reserve_failed(done, row):
    assert done.stdout == b""
    assert (row["decision"], row["reason_code"]) == ("allow", "reserve_failed")
    assert (row["blocks"], row["would_block"]) == (None, False)


def test_blocks_path_that_is_a_regular_file_allows_with_reserve_failed(tmp_path):
    _env(tmp_path)
    _state(tmp_path).mkdir(parents=True)
    _blocks(tmp_path).write_text("not a folder\n")
    done, row = _stop(tmp_path)
    _assert_reserve_failed(done, row)
    assert _blocks(tmp_path).read_text() == "not a folder\n"


def test_blocks_path_that_is_a_symlink_allows_with_reserve_failed(tmp_path):
    _env(tmp_path)
    _state(tmp_path).mkdir(parents=True)
    victim = tmp_path / "victim"
    victim.mkdir()
    _blocks(tmp_path).symlink_to(victim)
    done, row = _stop(tmp_path)
    _assert_reserve_failed(done, row)
    assert list(victim.iterdir()) == []


@pytest.mark.parametrize("kind", ["file", "symlink"])
def test_a_file_or_symlink_in_slot_one_counts_as_taken(tmp_path, kind):
    _env(tmp_path)
    _blocks(tmp_path).mkdir(parents=True)
    victim = tmp_path / "victim"
    victim.mkdir()
    slot_one = _blocks(tmp_path) / f"{DISP}.1"
    if kind == "file":
        slot_one.write_text("taken\n")
    else:
        slot_one.symlink_to(victim)
    done, row = _stop(tmp_path)
    _block(done)
    assert row["blocks"] == 2
    done, row = _stop(tmp_path)
    assert done.stdout == b""
    assert (row["reason_code"], row["blocks"], row["would_block"]) == (
        "cap_reached",
        2,
        False,
    )
    assert list(victim.iterdir()) == []
    assert _slots(tmp_path) == [f"{DISP}.1", f"{DISP}.2"]


# --- the race and the modes ----------------------------------------------------


def test_six_parallel_stops_for_one_dispatch_block_exactly_twice(tmp_path):
    for rep in range(3):
        root = tmp_path / f"rep{rep}"  # a fresh home: the cap persists on disk
        env = _env(root, disp=f"ctx_{rep:012x}")
        procs = [
            subprocess.Popen(
                [BASH, str(HOOK)],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                env=env,
            )
            for _ in range(6)
        ]
        outputs = []
        for proc in procs:
            out, _ = proc.communicate(json.dumps(PAYLOAD).encode(), timeout=30)
            assert proc.returncode == 0
            outputs.append(out)
        printed = [out for out in outputs if out]
        assert len(printed) == 2
        for out in printed:
            line = out.decode().splitlines()
            assert len(line) == 1
            assert set(json.loads(line[0])) == {"decision", "reason"}
        assert len(_slots(root)) == 2
        rows = [
            json.loads(line)
            for line in (_state(root) / "decisions.jsonl").read_text().splitlines()
        ]
        assert len(rows) == 6
        assert sorted(r["decision"] for r in rows) == ["allow"] * 4 + ["block"] * 2


def test_state_folder_and_slot_folders_are_0700(tmp_path):
    for _ in range(2):
        _block(_stop(tmp_path)[0])
    assert (_state(tmp_path).stat().st_mode & 0o777) == 0o700
    assert (_blocks(tmp_path).stat().st_mode & 0o777) == 0o700
    for n in (1, 2):
        slot = _blocks(tmp_path) / f"{DISP}.{n}"
        assert (slot.stat().st_mode & 0o777) == 0o700
