"""Issue 1775, part 08: the job identity hook reads its input early only when
standard input is of a known kind, waits for data and is open for reading; a
read that fails, or that stops early, is handed back to the Python code.

Ordered by the coordinator on 2026-12-26 after the reviews of the read step.
Every run uses a temporary home folder and made-up input.
"""

import json
import os
import socket
import struct
import subprocess
import sys
import time

import pytest

from tests.hooks.test_launch_job_identity import (
    _P08_BYTE_CASES,
    _P08_SAME_RESULT_CASES,
    SCRIPT,
    Harness,
    _p08_event,
    _p08_python_alone,
    _p08_run_socket,
    _p08_uv_stand_in,
    hook_event,
)

pytestmark = pytest.mark.skipif(sys.platform != "linux", reason="Linux proc contract")

_REFUSED = (
    2,
    b"",
    b"launch job: invalid invocation or unavailable private state\n",
)


@pytest.fixture
def job(tmp_path):
    harness = Harness(tmp_path)
    try:
        yield harness
    finally:
        harness.cleanup()


def _run(job, **options):
    return subprocess.run(
        ["/bin/bash", str(SCRIPT)],
        env=job.env,
        capture_output=True,
        timeout=60,
        **options,
    )


def test_p08_input_that_does_not_wait_is_left_to_python_which_blocks(job):
    # Nothing is written yet and the writing end stays open: the Python code
    # gets no data at once and refuses, as it did before part 08.
    read_end, write_end = os.pipe()
    os.set_blocking(read_end, False)
    try:
        result = _run(job, stdin=read_end)
    finally:
        os.close(read_end)
        os.close(write_end)
    assert (result.returncode, result.stdout, result.stderr) == _REFUSED


def test_p08_input_open_for_writing_only_is_left_to_python_which_blocks(job, tmp_path):
    # A read on such an input fails. The Python code refuses, as it did before
    # part 08; an early bash read would have passed on empty input instead.
    with (tmp_path / "sink").open("wb") as sink:
        result = _run(job, stdin=sink)
    assert (result.returncode, result.stdout, result.stderr) == _REFUSED


def test_p08_input_open_for_neither_reading_nor_writing_is_left_to_python(job):
    # Linux access mode 3 allows neither a read nor a write. The Python code
    # refuses, as it did before part 08.
    descriptor = os.open("/dev/null", 3)
    try:
        result = _run(job, stdin=descriptor)
    finally:
        os.close(descriptor)
    assert (result.returncode, result.stdout, result.stderr) == _REFUSED


def test_p08_input_whose_read_fails_at_once_is_left_to_python_which_blocks(job):
    # An unconnected network socket waits and is open for reading by its
    # flags, but every read fails. It is not of a kind bash reads, so the
    # Python code gets the input unread and refuses, as it did before part 08.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as unconnected:
        result = _run(job, stdin=unconnected.fileno())
    assert (result.returncode, result.stdout, result.stderr) == _REFUSED


def test_p08_folder_as_input_ends_as_before_part_08(job):
    # Python cannot start with a folder as standard input: status 1, and bash
    # adds no message of its own.
    descriptor = os.open("/", os.O_RDONLY)
    try:
        result = _run(job, stdin=descriptor)
    finally:
        os.close(descriptor)
    assert (result.returncode, result.stdout) == (1, b"")
    assert result.stderr.startswith(
        b"Fatal Python error: init_sys_streams: <stdin> is a directory"
    )


def test_p08_input_packed_with_session_id_costs_no_more_than_plain_input(job, tmp_path):
    # The hook has a time limit of 5 seconds, and a hook that runs out of time
    # does not stop the call. The check for "session_id once" must therefore not
    # get slower when the word is repeated: counting it by text replacement took
    # about 3.5 times as long as plain input of the same size. uv is a stand-in,
    # so only the bash part is timed; the best of three runs evens out a busy
    # machine.
    _p08_uv_stand_in(job, tmp_path, "marker")
    size = 1048000

    def best(raw):
        times = []
        for _ in range(3):
            start = time.perf_counter()
            result = _p08_run_socket(job, raw)
            times.append(time.perf_counter() - start)
            assert (result.returncode, result.stdout, result.stderr) == (0, b"", b"")
        return min(times)

    plain = best(b"x" * size)
    packed = best(b"session_id" * (size // 10))
    assert packed < 2.2 * plain, (packed, plain)


def test_p08_input_whose_flags_cannot_be_read_is_not_read_by_bash(job, tmp_path):
    # With standard input closed there is no flags line to read, so bash reads
    # nothing and starts uv directly. An early bash read would have failed and
    # printed "read error: 0: Bad file descriptor". The stand-in does not touch
    # its input: what a program finds on a closed input is not stable.
    folder = _p08_uv_stand_in(job, tmp_path, "marker")
    result = _run(job, preexec_fn=lambda: os.close(0))
    assert (result.returncode, result.stdout, result.stderr) == (0, b"", b"")
    assert (folder / "called").exists()


def _same(result):
    return (result.returncode, result.stdout, result.stderr)


_RESET_PAYLOADS = {
    "no-data": lambda: b"",
    "half-an-event": lambda: _p08_event()[:20],
    "whole-event-bound-session": lambda: _p08_event(),
    "whole-event-session-without-record": lambda: _p08_event(sid="ordinary"),
    "event-after-100-nul-bytes": lambda: b"\0" * 100 + _p08_event(),
}


@pytest.mark.parametrize("payload", list(_RESET_PAYLOADS))
def test_p08_local_socket_reset_by_the_other_end_still_blocks(job, payload):
    # The other end closes while it still holds unread data, so the read of
    # the hook's end fails after the payload. The Python code alone refuses a
    # failed read; a bash read that takes the failure for the end of the input
    # would end with status 0 here, also for a bound session.
    ours, theirs = socket.socketpair()
    try:
        ours.sendall(b"left unread")
        theirs.sendall(_RESET_PAYLOADS[payload]())
        theirs.close()
        result = _run(job, stdin=ours.fileno())
    finally:
        ours.close()
    assert _same(result) == _REFUSED


def test_p08_network_socket_reset_by_the_other_end_still_blocks(job):
    with socket.create_server(("127.0.0.1", 0)) as server:
        ours = socket.create_connection(server.getsockname())
        theirs, _ = server.accept()
    try:
        theirs.sendall(_p08_event()[:20])
        # Linger time 0 makes the close send a reset.
        theirs.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
        theirs.close()
        result = _run(job, stdin=ours.fileno())
    finally:
        ours.close()
    assert _same(result) == _REFUSED


def test_p08_local_packet_socket_gives_the_same_result_as_the_python_text_alone(job):
    # A packet socket is not of a kind bash reads: the Python code gets it
    # untouched, so the result is the one it gives for the same event.
    ours, theirs = socket.socketpair(socket.AF_UNIX, socket.SOCK_SEQPACKET)
    try:
        theirs.sendall(_p08_event())
        theirs.close()
        result = _run(job, stdin=ours.fileno())
    finally:
        ours.close()
    assert _same(result) == _same(_p08_python_alone(job, _p08_event()))


def test_p08_local_stream_socket_keeps_the_early_end_for_an_ordinary_session(
    job, tmp_path
):
    # A program started by Node gets a local stream socket as its input, so
    # this is the input of a real hook call: it must not start uv.
    folder = _p08_uv_stand_in(job, tmp_path, "marker")
    ours, theirs = socket.socketpair()
    try:
        theirs.sendall(_p08_event(sid="ordinary"))
        theirs.close()
        result = _run(job, stdin=ours.fileno())
    finally:
        ours.close()
    assert _same(result) == (0, b"", b"")
    assert not (folder / "called").exists()


def _utf16_event(size=None):
    """An event for the bound session in UTF-16; padded to size bytes if given."""
    if size is None:
        return json.dumps(hook_event("printf 'a varied command %s' 1775")).encode(
            "utf-16"
        )
    bare = len(json.dumps(hook_event(padding="")).encode("utf-16"))
    raw = json.dumps(hook_event(padding="x" * ((size - bare) // 2))).encode("utf-16")
    assert len(raw) == size
    return raw


_NUL_HEAVY_CASES = {
    "utf-16-event-with-a-varied-command": _utf16_event,
    "utf-16-event-of-1048576-bytes": lambda: _utf16_event(1048576),
    "utf-16-event-of-1048578-bytes": lambda: _utf16_event(1048578),
    "utf-32-event-of-about-1-mib": lambda: json.dumps(
        hook_event(padding="x" * 250000)
    ).encode("utf-32"),
    "1-mib-of-nul-bytes": lambda: b"\0" * (1 << 20),
    "65-nul-bytes-then-an-event": lambda: b"\0" * 65 + _p08_event(),
    "65-nul-bytes-then-an-ordinary-event": lambda: (
        b"\0" * 65 + _p08_event(sid="ordinary")
    ),
}


@pytest.mark.parametrize("case", list(_NUL_HEAVY_CASES))
def test_p08_input_full_of_nul_bytes_gives_the_same_result_as_the_python_text_alone(
    job, case
):
    # After 64 NUL bytes bash stops reading; the Python code gets the kept
    # bytes and reads the rest itself. Status and both outputs must be the ones
    # the Python code alone gives for the same bytes.
    raw = _NUL_HEAVY_CASES[case]()
    assert _same(_p08_run_socket(job, raw)) == _same(_p08_python_alone(job, raw))


def test_p08_input_full_of_nul_bytes_costs_no_more_than_plain_input(job, tmp_path):
    # Bash needs one read per NUL byte: a UTF-16 event of this size took more
    # than the 5 seconds a hook gets, and a hook that runs out of time does not
    # stop the call. uv is a stand-in, so only the bash part is timed; the
    # best of three runs evens out a busy machine.
    _p08_uv_stand_in(job, tmp_path, "marker")
    size = 1048000

    def best(raw):
        times = []
        for _ in range(3):
            start = time.perf_counter()
            result = _p08_run_socket(job, raw)
            times.append(time.perf_counter() - start)
            assert _same(result) == (0, b"", b"")
        return min(times)

    plain = best(b"x" * size)
    nul_heavy = best(_utf16_event(size))
    assert nul_heavy < 2.2 * plain, (nul_heavy, plain)


@pytest.mark.parametrize("source", ["local-socket", "ordinary-file"])
def test_p08_input_passed_on_partly_unread_reaches_python_whole(job, tmp_path, source):
    # The stand-in for uv runs the real program bash hands over: the lines bash
    # puts in front of the Python text, then the whole Python text. Between the
    # two it only adds a recorder around the read, so the bytes that the hook
    # code itself reads are checked: exactly the first 1048577 bytes sent.
    folder = tmp_path / "uv-join"
    folder.mkdir()
    recorder = (
        "import sys, types\n"
        "from pathlib import Path\n"
        "def _recorded(n, read=sys.stdin.buffer.read):\n"
        "    data = read(n)\n"
        f"    Path({str(folder / 'stdin')!r}).write_bytes(data)\n"
        "    return data\n"
        "sys.stdin = types.SimpleNamespace(buffer=types.SimpleNamespace(read=_recorded))\n"
    )
    stand_in = folder / "uv"
    stand_in.write_text(
        f"#!{sys.executable}\n"
        "import sys\n"
        "at = sys.argv.index('-c')\n"
        "front, text = sys.argv[at + 1].split('import ctypes', 1)\n"
        "assert front, 'bash put no lines in front of the Python text'\n"
        "sys.argv = ['-c'] + sys.argv[at + 2:]\n"
        f"exec(front + {recorder!r} + 'import ctypes' + text, {{'__name__': '__main__'}})\n"
    )
    stand_in.chmod(0o755)
    job.env["PATH"] = f"{folder}{os.pathsep}{job.env['PATH']}"
    raw = bytes(range(256)) * 4200
    assert len(raw) > (1 << 20) + 1
    if source == "local-socket":
        result = _p08_run_socket(job, raw)
    else:
        (tmp_path / "input").write_bytes(raw)
        with (tmp_path / "input").open("rb") as handle:
            result = _run(job, stdin=handle)
    assert _same(result) == (0, b"", b"")
    assert (folder / "stdin").read_bytes() == raw[: (1 << 20) + 1]


# The byte and same-result cases of the first part 08 tests run over a pipe,
# which is no longer read early; here they run over the two kinds of input
# that are.


def _run_kind(job, tmp_path, kind, raw):
    if kind == "local-socket":
        return _p08_run_socket(job, raw)
    (tmp_path / "event").write_bytes(raw)
    with (tmp_path / "event").open("rb") as handle:
        return _run(job, stdin=handle)


@pytest.mark.parametrize("kind", ["local-socket", "ordinary-file"])
@pytest.mark.parametrize("case", sorted(_P08_BYTE_CASES))
def test_p08_bytes_read_early_reach_python_unchanged(job, tmp_path, kind, case):
    raw = _P08_BYTE_CASES[case](job)
    folder = _p08_uv_stand_in(job, tmp_path, "record")
    result = _run_kind(job, tmp_path, kind, raw)
    assert (result.returncode, result.stdout) == (7, b"stand-in out\n")
    assert (folder / "calls").read_text() == "call\n"
    assert (folder / "stdin").read_bytes() == raw


@pytest.mark.parametrize("kind", ["local-socket", "ordinary-file"])
@pytest.mark.parametrize("case", sorted(_P08_SAME_RESULT_CASES))
def test_p08_input_read_early_gives_the_same_result_as_the_python_text_alone(
    job, tmp_path, kind, case
):
    raw = _P08_SAME_RESULT_CASES[case](job)
    before = set(job.root.rglob("*"))
    alone = _p08_python_alone(job, raw)
    assert _same(_run_kind(job, tmp_path, kind, raw)) == _same(alone)
    assert set(job.root.rglob("*")) == before


def test_p08_ordinary_file_keeps_the_early_end_for_an_ordinary_session(job, tmp_path):
    folder = _p08_uv_stand_in(job, tmp_path, "marker")
    result = _run_kind(job, tmp_path, "ordinary-file", _p08_event(sid="ordinary"))
    assert _same(result) == (0, b"", b"")
    assert not (folder / "called").exists()


def test_p08_without_jq_the_early_end_is_skipped_and_the_program_is_named(
    job, tmp_path
):
    # Without jq the event cannot be judged in bash. The hook keeps the outcome
    # it has for every input it cannot judge early: the Python code is started
    # and gets the bytes. One line on standard error names the missing program.
    folder = _p08_uv_stand_in(job, tmp_path, "record")
    job.env["PATH"] = str(folder)
    raw = _p08_event(sid="ordinary")
    result = _p08_run_socket(job, raw)
    assert (result.returncode, result.stdout) == (7, b"stand-in out\n")
    assert (folder / "stdin").read_bytes() == raw
    assert result.stderr == (
        b"launch job: jq not found; the early end is skipped and the Python code"
        b" decides\n"
    )


def test_p08_local_socket_with_an_urgent_byte_gives_the_python_result(job):
    # An urgent (out-of-band) byte sent in the middle of the event is left out
    # of the data both by a bash read and by the Python read.
    raw = _p08_event()
    ours, theirs = socket.socketpair()
    try:
        theirs.sendall(raw[:30])
        try:
            theirs.send(b"!", socket.MSG_OOB)
        except OSError:
            pytest.skip("no urgent data on local sockets with this kernel")
        theirs.sendall(raw[30:])
        theirs.close()
        result = _run(job, stdin=ours.fileno())
    finally:
        ours.close()
    assert _same(result) == _same(_p08_python_alone(job, raw))


def test_p08_local_socket_shut_down_in_mid_event_gives_the_python_result(job):
    # The writer stops sending after half an event but stays connected.
    raw = _p08_event()[:40]
    ours, theirs = socket.socketpair()
    try:
        theirs.sendall(raw)
        theirs.shutdown(socket.SHUT_WR)
        result = _run(job, stdin=ours.fileno())
    finally:
        ours.close()
        theirs.close()
    assert _same(result) == _same(_p08_python_alone(job, raw))
