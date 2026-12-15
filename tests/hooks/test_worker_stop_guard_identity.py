"""Tests for the worker Stop guard's one-source identity (issue 950, R-1 to R-4).

The script is run for real with ``bash``. ``PATH`` holds only links to the tools it
needs plus a fake ``orca`` (a small Python script that logs its arguments and plays
one canned behaviour), so no network and no real Orca is involved.
"""

from __future__ import annotations

import copy
import json
import shutil
import subprocess
import sys
import time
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
DONE = "term_00000000-0000-4000-8000-000000000002"
FAILED = "term_00000000-0000-4000-8000-000000000003"
NOBODY = "term_00000000-0000-4000-8000-0000000000ff"
PAYLOAD = {"session_id": "sess-1", "stop_hook_active": False, "hook_event_name": "Stop"}
ARGS_FIRST = ["orchestration", "worker-list", "--limit", "20", "--json"]
ALL_TOOLS = ["cat", "stat", "mkdir", "rm", "jq", "timeout", "head"]

FAKE = """#!{python}
import json, os, signal, sys, time
cfg = json.load(open(os.environ["FAKE_CFG"]))
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(json.dumps(sys.argv[1:]) + "\\n")
n = sum(1 for _ in open(os.environ["FAKE_LOG"]))
mode = cfg["mode"]
if mode == "pages":
    pages = cfg["pages"]
    print(json.dumps(pages[min(n, len(pages)) - 1]))
elif mode == "exit":
    sys.exit(cfg["code"])
elif mode == "garbage":
    print("this is not json")
elif mode == "sleep":
    time.sleep(30)
elif mode == "sleep_ignore_term":
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    time.sleep(30)
"""


def _worker(
    handle, status="dispatched", task="task_aaaaaaaaaaaa", disp="ctx_bbbbbbbbbbbb"
):
    row = copy.deepcopy(FIXTURE["result"]["workers"][0])
    row.update(
        agentTerminalHandle=handle, dispatchStatus=status, taskId=task, dispatchId=disp
    )
    return row


def _page(workers, more=False, cursor=None):
    page = copy.deepcopy(FIXTURE)
    page["result"]["workers"] = workers
    page["result"]["page"].update(hasMore=more, nextCursor=cursor)
    return page


def _run_raw(
    tmp_path: Path,
    cfg=None,
    *,
    handle: str | None = OPEN,
    payload=PAYLOAD,
    tools=ALL_TOOLS,
    orca: bool = True,
    mode_file: str | None = None,
    var: str | None = None,
):
    """Run the hook once; return the completed process, log rows, orca calls, seconds."""
    home = tmp_path / "home"
    home.mkdir(parents=True, exist_ok=True)
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    for tool in tools:
        found = shutil.which(tool)
        assert found, tool
        (bindir / tool).symlink_to(found)
    log = tmp_path / "orca.log"
    if orca:
        fake = bindir / "orca"
        fake.write_text(FAKE.format(python=sys.executable))
        fake.chmod(0o755)
    cfgfile = tmp_path / "cfg.json"
    cfgfile.write_text(json.dumps(cfg or {"mode": "pages", "pages": [FIXTURE]}))
    state = home / ".claude" / "state" / "worker-stop"
    if mode_file is not None:
        state.mkdir(parents=True, exist_ok=True)
        (state / "mode").write_text(mode_file + "\n")
    env = {
        "HOME": str(home),
        "PATH": str(bindir),
        "FAKE_CFG": str(cfgfile),
        "FAKE_LOG": str(log),
    }
    if handle is not None:
        env["ORCA_TERMINAL_HANDLE"] = handle
    if var is not None:
        env["SUPERCLAUDE_WORKER_STOP_GUARD"] = var
    stdin = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
    start = time.monotonic()
    done = subprocess.run(
        [BASH, str(HOOK)], input=stdin, capture_output=True, env=env, timeout=20
    )
    seconds = time.monotonic() - start
    calls = (
        [json.loads(line) for line in log.read_text().splitlines()]
        if log.exists()
        else []
    )
    rows_file = state / "decisions.jsonl"
    rows = (
        [json.loads(line) for line in rows_file.read_text().splitlines()]
        if rows_file.exists()
        else []
    )
    return done, rows, calls, seconds


def _run(tmp_path: Path, cfg=None, **kw):
    """Run the hook once and require exit 0 with empty stdout (every allow case)."""
    done, rows, calls, seconds = _run_raw(tmp_path, cfg, **kw)
    assert done.returncode == 0
    assert done.stdout == b""
    return rows, calls, seconds


def _one(tmp_path, cfg=None, **kw):
    rows, calls, seconds = _run(tmp_path, cfg, **kw)
    assert len(rows) == 1
    return rows[0], calls, seconds


def _pages(*pages):
    return {"mode": "pages", "pages": list(pages)}


# --- the worker decision ----------------------------------------------------


def test_open_row_for_the_handle_is_a_worker(tmp_path):
    row, calls, _ = _one(tmp_path)
    assert row["signals"]["identity"] == "yes"
    assert (row["task_id"], row["dispatch_id"]) == (
        "task_aaaaaaaaaaaa",
        "ctx_bbbbbbbbbbbb",
    )
    assert row["identity_reason"] == "open_dispatch"
    assert row["orca_exit"] == 0
    assert row["reason_code"] == "ok" and row["decision"] == "allow"
    assert calls == [ARGS_FIRST]


def test_open_row_logs_would_block_true_in_log_mode(tmp_path):
    row, _, _ = _one(tmp_path)
    assert row["would_block"] is True
    assert (row["mode"], row["decision"], row["blocks"]) == ("log", "allow", None)


@pytest.mark.parametrize(
    "case", ["closed", "failed", "no_row", "orca_failure", "orca_missing"]
)
def test_would_block_is_null_when_identity_is_not_yes(tmp_path, case):
    kw = {
        "closed": {"handle": DONE},
        "failed": {"handle": FAILED},
        "no_row": {"handle": NOBODY},
        "orca_failure": {"cfg": {"mode": "exit", "code": 3}},
        "orca_missing": {
            "tools": [t for t in ALL_TOOLS if t != "orca"],
            "orca": False,
        },
    }[case]
    cfg = kw.pop("cfg", None)
    row, _, _ = _one(tmp_path, cfg, **kw)
    assert "would_block" in row
    assert row["would_block"] is None
    assert row["decision"] == "allow"


@pytest.mark.parametrize("handle", [DONE, FAILED])
def test_closed_row_is_not_a_worker(tmp_path, handle):
    row, _, _ = _one(tmp_path, handle=handle)
    assert row["signals"]["identity"] == "unknown"
    assert (row["task_id"], row["dispatch_id"]) == (None, None)
    assert row["identity_reason"] == "row_not_open"
    assert row["reason_code"] == "ok"


def test_handle_with_no_row_is_unknown_and_other_open_rows_are_ignored(tmp_path):
    row, calls, _ = _one(
        tmp_path, _pages(_page(FIXTURE["result"]["workers"])), handle=NOBODY
    )
    assert row["signals"]["identity"] == "unknown"
    assert row["identity_reason"] == "no_row"
    assert len(calls) == 1


def test_the_newest_row_for_a_handle_decides(tmp_path):
    closed_then_open = _page([_worker(OPEN, "completed"), _worker(OPEN, "dispatched")])
    open_then_closed = _page([_worker(OPEN, "dispatched"), _worker(OPEN, "completed")])
    row, _, _ = _one(tmp_path / "a", _pages(closed_then_open))
    assert (row["signals"]["identity"], row["identity_reason"]) == (
        "unknown",
        "row_not_open",
    )
    row, _, _ = _one(tmp_path / "b", _pages(open_then_closed))
    assert (row["signals"]["identity"], row["identity_reason"]) == (
        "yes",
        "open_dispatch",
    )


def test_handle_found_on_page_two_carries_the_cursor(tmp_path):
    page1 = _page([_worker(DONE, "completed")], more=True, cursor="c2")
    page2 = _page([_worker(OPEN)])
    row, calls, _ = _one(tmp_path, _pages(page1, page2))
    assert row["signals"]["identity"] == "yes"
    assert calls == [ARGS_FIRST, ARGS_FIRST + ["--cursor", "c2"]]


def test_a_fourth_page_is_never_requested(tmp_path):
    pages = [
        _page([_worker(DONE, "completed")], more=True, cursor=f"c{i}") for i in range(6)
    ]
    row, calls, _ = _one(tmp_path, _pages(*pages))
    assert row["identity_reason"] == "no_row"
    assert len(calls) == 3


# --- uncertainty means unknown and allow ------------------------------------


@pytest.mark.parametrize("missing", ["orca", "timeout", "head"])
def test_a_missing_tool_makes_no_call(tmp_path, missing):
    tools = [t for t in ALL_TOOLS if t != missing]
    row, calls, _ = _one(tmp_path, tools=tools, orca=missing != "orca")
    assert row["identity_reason"] == "tool_missing"
    assert row["signals"]["identity"] == "unknown"
    assert row["orca_exit"] is None
    assert calls == []


def test_orca_exit_status_is_logged(tmp_path):
    row, _, _ = _one(tmp_path, {"mode": "exit", "code": 3})
    assert (row["identity_reason"], row["orca_exit"]) == ("orca_exit_nonzero", 3)
    assert row["signals"]["identity"] == "unknown"


def test_garbage_output_is_not_accepted(tmp_path):
    row, _, _ = _one(tmp_path, {"mode": "garbage"})
    assert (row["identity_reason"], row["orca_exit"]) == ("orca_json_bad", 0)


def test_ok_false_and_missing_workers_are_not_accepted(tmp_path):
    bad_ok = dict(FIXTURE, ok=False)
    no_workers = {"ok": True, "result": {"page": {"hasMore": False}}}
    for name, page in (("a", bad_ok), ("b", no_workers)):
        row, _, _ = _one(tmp_path / name, _pages(page))
        assert row["identity_reason"] == "orca_json_bad"


@pytest.mark.parametrize(
    "task, disp",
    [
        ("task_xyz", "ctx_bbbbbbbbbbbb"),
        ("task_aaaaaaaaaaaa", "ctx_BBBBBBBBBBBB"),
        ("", ""),
    ],
)
def test_a_matching_row_with_a_bad_id_is_not_accepted(tmp_path, task, disp):
    page = _page([_worker(OPEN, "dispatched", task, disp)])
    row, _, _ = _one(tmp_path, _pages(page))
    assert row["identity_reason"] == "orca_json_bad"
    assert (row["task_id"], row["dispatch_id"]) == (None, None)


def test_a_slow_orca_ends_inside_five_seconds(tmp_path):
    row, _, seconds = _one(tmp_path, {"mode": "sleep"})
    assert (row["identity_reason"], row["orca_exit"]) == ("orca_timeout", 124)
    assert seconds < 5


def test_an_orca_that_ignores_term_is_killed_inside_five_seconds(tmp_path):
    row, _, seconds = _one(tmp_path, {"mode": "sleep_ignore_term"})
    assert (row["identity_reason"], row["orca_exit"]) == ("orca_timeout", 137)
    assert seconds < 5


# --- cases that make no Orca call -------------------------------------------


def test_no_handle_writes_nothing_and_calls_nothing(tmp_path):
    rows, calls, _ = _run(tmp_path, handle=None)
    assert rows == [] and calls == []


def test_mode_off_stop_hook_active_and_agent_id_call_nothing(tmp_path):
    rows, calls, _ = _run(tmp_path / "off", mode_file="off")
    assert rows == [] and calls == []
    rows, calls, _ = _run(
        tmp_path / "active", payload=dict(PAYLOAD, stop_hook_active=True)
    )
    assert rows == [] and calls == []
    rows, calls, _ = _run(tmp_path / "agent", payload=dict(PAYLOAD, agent_id="sub-1"))
    assert rows == [] and calls == []


def test_without_jq_nothing_is_called(tmp_path):
    tools = [t for t in ALL_TOOLS if t != "jq"]
    rows, calls, _ = _run(tmp_path, tools=tools)
    assert len(rows) == 1 and rows[0]["reason_code"] == "jq_missing"
    assert calls == []


def test_a_malformed_payload_keeps_its_w1_reason_and_calls_nothing(tmp_path):
    row, calls, _ = _one(tmp_path, payload=b"not json")
    assert row["reason_code"] == "payload_malformed"
    assert row["identity_reason"] == "not_checked"
    assert calls == []


# --- enforce prints one block, log never does, no transcript -------------------


def _slot(tmp_path: Path, n: int, disp: str = "ctx_bbbbbbbbbbbb") -> Path:
    state = tmp_path / "home" / ".claude" / "state" / "worker-stop"
    return state / "blocks" / f"{disp}.{n}"


def test_enforce_mode_with_an_open_row_prints_one_block_object(tmp_path):
    done, rows, _, _ = _run_raw(tmp_path, var="enforce")
    assert done.returncode == 0
    lines = done.stdout.decode().splitlines()
    assert len(lines) == 1
    out = json.loads(lines[0])
    assert set(out) == {"decision", "reason"}
    assert out["decision"] == "block" and out["reason"]
    (row,) = rows
    assert (
        row["mode"],
        row["decision"],
        row["blocks"],
        row["would_block"],
        row["reason_code"],
    ) == ("enforce", "block", 1, True, "ok")
    assert row["signals"]["identity"] == "yes"
    assert _slot(tmp_path, 1).is_dir()


def test_block_reason_text_is_pinned(tmp_path):
    done, _, _, _ = _run_raw(tmp_path, var="enforce")
    reason = json.loads(done.stdout)["reason"]
    assert "Your Orca task is still open and you have not reported." in reason
    # the fixed "yes" for exactly two low-risk step kinds
    assert "the answer is yes, carry on, for exactly these steps" in reason
    assert (
        "writing or updating your own report, notes or result files inside your "
        "worktree" in reason
    )
    assert (
        "read-only checks (reading files, git status, git log, running tests)" in reason
    )
    # everything else goes to ask, with the listed examples
    assert "use ask and wait for the answer from the coordinator" in reason
    for example in (
        "commits",
        "pushes",
        "deletes",
        "installs",
        "writes outside your worktree",
        "anything sent to an outside service",
    ):
        assert example in reason
    assert reason.index("yes, carry on") < reason.index("use ask and wait")
    # the way on and the two closing sentences
    assert (
        "Run the next Command: line, or send worker_done when you are finished."
        in reason
    )
    assert "If worker_done was already sent, answer with one line and stop." in reason
    assert "--resume option of the ask command and the message id" in reason
    # never a word about a permission prompt or a merge, and no Orca verb text
    lowered = reason.lower()
    for forbidden in ("permission", "approve", "merge", "orca orchestration"):
        assert forbidden not in lowered


def test_log_mode_with_an_open_row_never_creates_the_blocks_folder(tmp_path):
    row, _, _ = _one(tmp_path)
    assert (row["mode"], row["would_block"], row["blocks"]) == ("log", True, None)
    assert not _slot(tmp_path, 1).parent.exists()


def test_a_transcript_with_a_preamble_changes_nothing(tmp_path):
    transcript = tmp_path / "t.jsonl"
    transcript.write_text(
        json.dumps(
            {
                "type": "user",
                "message": {
                    "role": "user",
                    "content": (
                        "Your task ID is: task_aaaaaaaaaaaa --dispatch-id ctx_bbbbbbbbbbbb"
                    ),
                },
            }
        )
        + "\n"
    )
    payload = dict(PAYLOAD, transcript_path=str(transcript))
    row, calls, _ = _one(tmp_path, handle=NOBODY, payload=payload)
    assert row["signals"]["identity"] == "unknown"
    assert (row["task_id"], row["dispatch_id"]) == (None, None)
    assert row["identity_reason"] == "no_row"
    assert all(call[:2] == ["orchestration", "worker-list"] for call in calls)


def test_script_text_has_no_transcript_reading():
    text = HOOK.read_text()
    assert "transcript_path" not in text
    assert "launch-level" not in text
