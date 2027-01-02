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


# --- the Orca program under either name (issue 1775, part 02) -----------------
#
# The guard asks ``orca`` first and ``orca-ide`` second, and the second only when
# the first is absent or did not show an open task for this terminal.

IDE = "orca-ide"
IDE_TASK = "task_cccccccccccc"
IDE_DISP = "ctx_dddddddddddd"

# Like FAKE, but each program name has its own behaviour file and call log, and a
# page answer can be delayed.
FAKE_TWO = """#!{python}
import json, os, signal, sys, time
name = os.path.basename(sys.argv[0])
base = os.environ["FAKE_DIR"]
cfg = json.load(open(os.path.join(base, name + ".cfg.json")))
logfile = os.path.join(base, name + ".log")
with open(logfile, "a") as log:
    log.write(json.dumps(sys.argv[1:]) + "\\n")
n = sum(1 for _ in open(logfile))
mode = cfg["mode"]
if mode == "pages":
    time.sleep(cfg.get("delay", 0))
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

IDE_OPEN = _pages(_page([_worker(OPEN, "dispatched", IDE_TASK, IDE_DISP)]))
OPEN_PAGE = _pages(_page([_worker(OPEN)]))
NO_ROW = _pages(_page([_worker(DONE, "completed")]))
CLOSED_ROW = _pages(_page([_worker(OPEN, "completed")]))
EXIT_3 = {"mode": "exit", "code": 3}
# Three pages without the handle, each saying there is more, each about 0.3 s late.
SLOW_THREE_PAGES = dict(
    _pages(
        *[
            _page([_worker(DONE, "completed")], more=True, cursor=f"c{i}")
            for i in range(1, 4)
        ]
    ),
    delay=0.3,
)


def _run_two(
    tmp_path: Path, orca=None, ide=None, *, var: str = "enforce", handle: str = OPEN
):
    """Run the hook once with a fake under ``orca``, under ``orca-ide`` or both.

    ``orca`` and ``ide`` are behaviours (``None`` leaves that name off the path).
    Returns the completed process, all log rows of the home folder, the calls each
    name received in this run, and the seconds the run took. The home folder is
    kept between runs on the same ``tmp_path``; the path folder and the call logs
    are made new each time.
    """
    home = tmp_path / "home"
    home.mkdir(parents=True, exist_ok=True)
    bindir = tmp_path / "bin"
    fakes = tmp_path / "fakes"
    for folder in (bindir, fakes):
        shutil.rmtree(folder, ignore_errors=True)
        folder.mkdir()
    for tool in ALL_TOOLS:
        found = shutil.which(tool)
        assert found, tool
        (bindir / tool).symlink_to(found)
    for name, cfg in (("orca", orca), (IDE, ide)):
        if cfg is None:
            continue
        fake = bindir / name
        fake.write_text(FAKE_TWO.format(python=sys.executable))
        fake.chmod(0o755)
        (fakes / f"{name}.cfg.json").write_text(json.dumps(cfg))
    env = {
        "HOME": str(home),
        "PATH": str(bindir),
        "FAKE_DIR": str(fakes),
        "ORCA_TERMINAL_HANDLE": handle,
        "SUPERCLAUDE_WORKER_STOP_GUARD": var,
    }
    start = time.monotonic()
    done = subprocess.run(
        [BASH, str(HOOK)],
        input=json.dumps(PAYLOAD).encode(),
        capture_output=True,
        env=env,
        timeout=20,
    )
    seconds = time.monotonic() - start
    calls = {}
    for name in ("orca", IDE):
        log = fakes / f"{name}.log"
        calls[name] = (
            [json.loads(line) for line in log.read_text().splitlines()]
            if log.exists()
            else []
        )
    rows_file = home / ".claude" / "state" / "worker-stop" / "decisions.jsonl"
    rows = (
        [json.loads(line) for line in rows_file.read_text().splitlines()]
        if rows_file.exists()
        else []
    )
    return done, rows, calls, seconds


def _blocked(done) -> bool:
    """True for exactly one printed block object, False for empty output."""
    assert done.returncode == 0
    lines = done.stdout.decode().splitlines()
    if not lines:
        return False
    assert len(lines) == 1
    out = json.loads(lines[0])
    assert set(out) == {"decision", "reason"} and out["decision"] == "block"
    return True


def test_only_orca_ide_with_an_open_task_blocks(tmp_path):
    done, rows, calls, _ = _run_two(tmp_path, ide=IDE_OPEN)
    assert _blocked(done)
    (row,) = rows
    assert row["signals"]["identity"] == "yes"
    assert row["identity_reason"] == "open_dispatch"
    assert row["orca_on_path"] == "yes"
    assert (row["task_id"], row["dispatch_id"]) == (IDE_TASK, IDE_DISP)
    assert calls[IDE] == [ARGS_FIRST]


@pytest.mark.parametrize(
    "orca",
    [EXIT_3, {"mode": "garbage"}, NO_ROW, CLOSED_ROW, SLOW_THREE_PAGES],
    ids=["exit_3", "not_json", "no_row", "closed_row", "three_slow_pages"],
)
def test_orca_ide_open_task_blocks_when_orca_does_not_show_it(tmp_path, orca):
    done, rows, calls, _ = _run_two(tmp_path, orca=orca, ide=IDE_OPEN)
    assert _blocked(done)
    (row,) = rows
    assert (row["signals"]["identity"], row["identity_reason"]) == (
        "yes",
        "open_dispatch",
    )
    assert (row["task_id"], row["dispatch_id"]) == (IDE_TASK, IDE_DISP)
    assert row["orca_exit"] == 0
    assert calls[IDE] == [ARGS_FIRST]
    if orca is SLOW_THREE_PAGES:
        assert len(calls["orca"]) == 3
    else:
        assert calls["orca"] == [ARGS_FIRST]


def test_orca_ending_with_status_124_still_lets_orca_ide_block(tmp_path):
    done, rows, calls, _ = _run_two(
        tmp_path, orca={"mode": "exit", "code": 124}, ide=IDE_OPEN
    )
    assert _blocked(done)
    (row,) = rows
    # the row carries the second program's result, not a timeout value
    assert (row["identity_reason"], row["orca_exit"]) == ("open_dispatch", 0)
    assert calls[IDE] == [ARGS_FIRST]


def test_only_orca_ide_failing_is_logged_and_allowed(tmp_path):
    done, rows, calls, _ = _run_two(tmp_path, ide=EXIT_3)
    assert not _blocked(done)
    (row,) = rows
    assert (row["identity_reason"], row["orca_exit"]) == ("orca_exit_nonzero", 3)
    assert row["signals"]["identity"] == "unknown"
    assert calls[IDE] == [ARGS_FIRST]


def test_neither_showing_an_open_task_keeps_the_result_of_orca(tmp_path):
    done, rows, calls, _ = _run_two(tmp_path, orca=EXIT_3, ide=NO_ROW)
    assert not _blocked(done)
    (row,) = rows
    assert (row["identity_reason"], row["orca_exit"]) == ("orca_exit_nonzero", 3)
    assert row["signals"]["identity"] == "unknown"
    assert calls["orca"] == [ARGS_FIRST]
    assert calls[IDE] == [ARGS_FIRST]


def test_only_orca_ide_in_log_mode_logs_would_block_and_prints_nothing(tmp_path):
    done, rows, _, _ = _run_two(tmp_path, ide=IDE_OPEN, var="log")
    assert done.returncode == 0 and done.stdout == b""
    (row,) = rows
    assert (row["mode"], row["would_block"], row["decision"]) == ("log", True, "allow")


def test_orca_on_path_is_yes_with_either_name_and_no_with_neither(tmp_path):
    _, rows, _, _ = _run_two(tmp_path / "ide", ide=NO_ROW)
    assert rows[0]["orca_on_path"] == "yes"
    _, rows, calls, _ = _run_two(tmp_path / "none")
    assert rows[0]["orca_on_path"] == "no"
    assert rows[0]["identity_reason"] == "tool_missing"
    assert calls == {"orca": [], IDE: []}


def test_a_hanging_orca_ide_never_hides_an_open_task_that_orca_shows(tmp_path):
    # orca answers after about 1.5 s; orca-ide would hang. orca is asked first, so the
    # stop is refused and orca-ide is never started.
    done, rows, calls, seconds = _run_two(
        tmp_path, orca=dict(OPEN_PAGE, delay=1.5), ide={"mode": "sleep"}
    )
    assert _blocked(done)
    (row,) = rows
    assert (row["task_id"], row["dispatch_id"]) == (
        "task_aaaaaaaaaaaa",
        "ctx_bbbbbbbbbbbb",
    )
    assert calls == {"orca": [ARGS_FIRST], IDE: []}
    assert seconds < 5


def _three_stops(tmp_path, runs):
    """Run three stops on one home folder; return (blocked, last row) per stop."""
    out = []
    for orca, ide in runs:
        done, rows, _, _ = _run_two(tmp_path, orca=orca, ide=ide)
        out.append((_blocked(done), rows[-1]))
    return out


def test_three_stops_share_the_limit_of_two_blocks_between_both_names(tmp_path):
    # Both names report the same dispatch. The first two stops are blocked through
    # orca-ide, so the third, which orca alone would have blocked, meets the limit.
    stops = _three_stops(
        tmp_path, [(EXIT_3, OPEN_PAGE), (EXIT_3, OPEN_PAGE), (OPEN_PAGE, OPEN_PAGE)]
    )
    assert [blocked for blocked, _ in stops] == [True, True, False]
    last = stops[2][1]
    assert (last["would_block"], last["reason_code"], last["blocks"]) == (
        False,
        "cap_reached",
        2,
    )
    assert last["dispatch_id"] == "ctx_bbbbbbbbbbbb"


def test_three_stops_with_orca_alone_block_only_the_third(tmp_path):
    stops = _three_stops(tmp_path, [(EXIT_3, None), (EXIT_3, None), (OPEN_PAGE, None)])
    assert [blocked for blocked, _ in stops] == [False, False, True]
    assert stops[2][1]["blocks"] == 1


# --- nothing refused with orca alone becomes allowed ---------------------------

OPEN_ON_PAGE_TWO = _pages(
    _page([_worker(DONE, "completed")], more=True, cursor="c2"), OPEN_PAGE["pages"][0]
)


def _same_fields(row):
    return {k: v for k, v in row.items() if k not in ("time", "elapsed_ms")}


@pytest.mark.parametrize(
    "orca, ide_calls",
    [(OPEN_PAGE, []), (OPEN_ON_PAGE_TWO, []), (CLOSED_ROW, [ARGS_FIRST])],
    ids=["open_page_one", "open_page_two", "closed_row"],
)
def test_the_orca_path_is_the_same_with_orca_ide_also_present(
    tmp_path, orca, ide_calls
):
    _, alone_rows, alone_calls, _ = _run_two(tmp_path / "alone", orca=orca)
    _, both_rows, both_calls, _ = _run_two(tmp_path / "both", orca=orca, ide=NO_ROW)
    assert both_calls["orca"] == alone_calls["orca"] != []
    assert len(alone_rows) == len(both_rows) == 1
    assert _same_fields(both_rows[0]) == _same_fields(alone_rows[0])
    # orca-ide is not started after an open row; after a closed row it is asked once
    assert both_calls[IDE] == ide_calls


@pytest.mark.parametrize(
    "ide",
    [
        {"mode": "sleep"},
        {"mode": "sleep_ignore_term"},
        EXIT_3,
        {"mode": "garbage"},
        None,
    ],
    ids=["sleeps", "ignores_term", "exit_3", "not_json", "absent"],
)
def test_an_open_task_from_orca_blocks_whatever_orca_ide_does(tmp_path, ide):
    done, rows, calls, seconds = _run_two(tmp_path, orca=OPEN_PAGE, ide=ide)
    assert _blocked(done)
    assert rows[0]["decision"] == "block"
    assert calls[IDE] == []
    assert seconds < 5


def test_a_sleeping_orca_leaves_orca_ide_under_one_second(tmp_path):
    # The written limit: orca uses up its time limit, so orca-ide may or may not
    # answer in what is left. Either outcome is accepted, but an allowed stop keeps
    # the first program's result, and orca alone is allowed as well (not worse).
    done, rows, _, seconds = _run_two(
        tmp_path / "both", orca={"mode": "sleep"}, ide=IDE_OPEN
    )
    assert done.returncode == 0 and seconds < 5
    (row,) = rows
    if not _blocked(done):
        assert (row["identity_reason"], row["orca_exit"]) == ("orca_timeout", 124)
    done, rows, _, seconds = _run_two(tmp_path / "alone", orca={"mode": "sleep"})
    assert not _blocked(done) and seconds < 5
    assert (rows[0]["identity_reason"], rows[0]["orca_exit"]) == ("orca_timeout", 124)


def test_an_orca_that_ignores_term_leaves_no_time_to_ask_orca_ide(tmp_path):
    # orca is killed 3 s after its start, under 1 s is left, so orca-ide is not asked.
    both = {"orca": {"mode": "sleep_ignore_term"}, "ide": IDE_OPEN}
    for name, kw in (("both", both), ("alone", {"orca": both["orca"]})):
        done, rows, calls, seconds = _run_two(tmp_path / name, **kw)
        assert not _blocked(done) and seconds < 5
        assert (rows[0]["identity_reason"], rows[0]["orca_exit"]) == (
            "orca_timeout",
            137,
        )
        assert calls[IDE] == []


def test_both_names_sleeping_end_inside_five_seconds_and_allow(tmp_path):
    done, rows, _, seconds = _run_two(
        tmp_path, orca={"mode": "sleep"}, ide={"mode": "sleep"}
    )
    assert not _blocked(done)
    assert seconds < 5
    assert rows[0]["identity_reason"] == "orca_timeout"


def test_script_states_the_limit_of_asking_orca_first():
    comments = [
        line for line in HOOK.read_text().splitlines() if line.lstrip().startswith("#")
    ]
    assert any("shortcut:" in line and "orca-ide" in line for line in comments)
    assert any("answers its pages slowly" in line for line in comments)
