"""Tests for the per-call proxy (Task 12). A stub server script, written here, stands in for the
gateway proxy: no real proxy, gateway or network connection is used."""

from __future__ import annotations

import os
import socket
import subprocess
import sys
import tempfile
import time

import pytest

from superclaude.cli.review.decide.eval import proxy

# The stub listens on GW_PROXY_PORT, writes the settings it was given to GW_PROXY_LOGFILE and,
# on SIGTERM, writes one late line to that log after a delay and only then exits.
STUB = """\
import os, signal, socket, sys, time
log = os.environ["GW_PROXY_LOGFILE"]
port = int(os.environ["GW_PROXY_PORT"])
srv = socket.socket()
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind(("127.0.0.1", port))
srv.listen(5)

def note(msg):
    with open(log, "a") as handle:
        handle.write(msg + "\\n")

note("STUB port=" + str(port) + " upstream=" + os.environ["GW_PROXY_UPSTREAM"]
     + " support=" + os.environ["CCSESSION_DIR"])

def on_term(*_):
    time.sleep(0.4)
    note("LATE stream-end line")
    os._exit(0)

signal.signal(signal.SIGTERM, on_term)
srv.settimeout(0.1)
while True:
    try:
        conn, _ = srv.accept()
        conn.close()
    except socket.timeout:
        pass
"""

DIES = "import sys\nsys.stderr.write('synthetic start failure\\n')\nsys.exit(3)\n"
UPSTREAM = (
    "http://127.0.0.1:9/cli"  # nothing listens there; the stub never connects to it
)


def free_base() -> int:
    """A base port such that base + 1 .. base + 3 are all free right now."""
    for _ in range(100):
        probe = socket.socket()
        probe.bind(("127.0.0.1", 0))
        first = probe.getsockname()[1]
        probe.close()
        held = []
        try:
            for port in (first, first + 1, first + 2):
                sock = socket.socket()
                sock.bind(("127.0.0.1", port))
                held.append(sock)
        except OSError:
            continue
        finally:
            for sock in held:
                sock.close()
        return first - 1
    raise RuntimeError("no free ports")


@pytest.fixture
def stub(tmp_path):
    path = tmp_path / "stub_proxy.py"
    path.write_text(STUB, encoding="utf-8")
    return path


@pytest.fixture(autouse=True)
def _no_proxy_left_running():
    yield
    proxy.stop()


def start(slot, stub, tmp_path, base, name=None, **over):
    kw = {
        "upstream": UPSTREAM,
        "logfile": tmp_path / (name or f"slot{slot}.log"),
        "script": stub,
        "base_port": base,
    }
    kw.update(over)
    return proxy.start(slot, **kw)


def test_start_gives_the_slot_port_a_new_log_file_and_the_explicit_upstream(
    stub, tmp_path
):
    base = free_base()
    url, logfile = start(2, stub, tmp_path, base)
    assert url == f"http://127.0.0.1:{base + 2}"
    assert logfile == tmp_path / "slot2.log" and logfile.is_file()
    line = logfile.read_text(encoding="utf-8").splitlines()[0]
    assert f"port={base + 2} " in line
    assert f"upstream={UPSTREAM} " in line
    # the support folder default: the packaged skill folder, which holds `models.py`
    assert f"support={proxy.PACKAGED_SUPPORT_DIR}" in line
    assert (proxy.PACKAGED_SUPPORT_DIR / "models.py").is_file()
    with socket.create_connection(("127.0.0.1", base + 2), timeout=2):
        pass
    proxy.stop(2)


def test_the_packaged_default_script_is_the_ccsession_proxy_source():
    assert proxy.PACKAGED_PROXY.name == "local-gateway-alias-proxy.py"
    assert proxy.PACKAGED_PROXY.is_file()


def test_stop_returns_only_after_the_process_exited_and_nothing_is_written_afterwards(
    stub, tmp_path
):
    base = free_base()
    _, logfile = start(1, stub, tmp_path, base)
    process = proxy.handle_of(1).process
    assert process.poll() is None
    proxy.stop(1)
    assert process.poll() is not None  # exited before stop returned
    text = logfile.read_text(encoding="utf-8")
    assert "LATE stream-end line" in text  # the late line landed before stop returned
    size = logfile.stat().st_size
    time.sleep(0.6)
    assert logfile.stat().st_size == size
    assert logfile.read_text(encoding="utf-8") == text
    with pytest.raises(proxy.ProxyError):
        proxy.handle_of(1)


def test_stop_refuses_while_the_calls_own_process_is_still_running(stub, tmp_path):
    base = free_base()
    start(1, stub, tmp_path, base)
    process = proxy.handle_of(1).process
    child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
    try:
        with pytest.raises(proxy.ProxyError, match="still running"):
            proxy.stop(1, child=child)
        assert process.poll() is None  # the proxy was left alone
    finally:
        child.kill()
        child.wait()
    proxy.stop(1, child=child)  # the child has exited now
    assert process.poll() is not None


def test_several_slots_run_side_by_side_with_their_own_ports_and_logs(stub, tmp_path):
    base = free_base()
    urls = {}
    for slot in (1, 2, 3):
        urls[slot] = start(slot, stub, tmp_path, base)
    assert [u for u, _ in urls.values()] == [
        f"http://127.0.0.1:{base + s}" for s in (1, 2, 3)
    ]
    assert len({str(log) for _, log in urls.values()}) == 3
    for slot, (_, log) in urls.items():
        assert f"port={base + slot} " in log.read_text(encoding="utf-8")
    processes = [proxy.handle_of(s).process for s in (1, 2, 3)]
    proxy.stop(2)
    assert processes[1].poll() is not None
    assert processes[0].poll() is None and processes[2].poll() is None
    proxy.stop()  # every slot left
    assert all(p.poll() is not None for p in processes)


@pytest.mark.parametrize("slot", [0, 4, -1, True, "1"])
def test_a_slot_outside_one_to_three_is_refused(slot, stub, tmp_path):
    with pytest.raises(proxy.ProxyError, match="slot must be"):
        start(slot, stub, tmp_path, free_base())


def test_one_proxy_per_slot(stub, tmp_path):
    base = free_base()
    start(1, stub, tmp_path, base)
    with pytest.raises(proxy.ProxyError, match="already"):
        start(1, stub, tmp_path, base, name="again.log")


def test_the_log_must_be_a_new_file(stub, tmp_path):
    existing = tmp_path / "old.log"
    existing.write_text("old\n", encoding="utf-8")
    with pytest.raises(proxy.ProxyError, match="new file"):
        start(1, stub, tmp_path, free_base(), name="old.log")
    assert existing.read_text(encoding="utf-8") == "old\n"


@pytest.mark.parametrize("upstream", ["", "gateway", None])
def test_an_explicit_upstream_is_required(upstream, stub, tmp_path):
    with pytest.raises(proxy.ProxyError, match="upstream"):
        start(1, stub, tmp_path, free_base(), upstream=upstream)
    with pytest.raises(TypeError):
        proxy.start(1, script=stub)  # no upstream given at all


def test_a_proxy_that_dies_at_start_raises_with_its_error_and_leaves_no_slot_taken(
    tmp_path,
):
    dies = tmp_path / "dies.py"
    dies.write_text(DIES, encoding="utf-8")
    with pytest.raises(proxy.ProxyError, match="synthetic start failure"):
        start(1, dies, tmp_path, free_base(), ready_timeout_s=5)
    with pytest.raises(proxy.ProxyError):
        proxy.handle_of(1)


def test_a_port_that_already_has_a_listener_is_refused_before_any_process_starts(
    stub, tmp_path
):
    base = free_base()
    squatter = socket.socket()
    squatter.bind(("127.0.0.1", base + 1))
    squatter.listen()
    try:
        with pytest.raises(proxy.ProxyError, match="already has a listener"):
            start(1, stub, tmp_path, base)
    finally:
        squatter.close()
    assert not (tmp_path / "slot1.log").exists()  # nothing was started or logged
    with pytest.raises(proxy.ProxyError):
        proxy.handle_of(1)


@pytest.mark.skipif(
    not os.path.exists("/proc/net/tcp"), reason="needs Linux /proc/net/tcp"
)
def test_a_listener_of_another_process_is_not_taken_for_the_proxy(tmp_path):
    squatter = socket.socket()
    squatter.bind(("127.0.0.1", 0))
    squatter.listen()
    port = squatter.getsockname()[1]
    other = subprocess.Popen(["sleep", "30"])  # noqa: S607 - fixed argv
    try:
        assert proxy._listener_is_ours(os.getpid(), port) is True
        assert proxy._listener_is_ours(other.pid, port) is False
        # a live process that does not own the listener never becomes "ready"
        assert proxy._ready(other, port, 0.5) is False
    finally:
        other.kill()
        other.wait()
        squatter.close()


def test_unknown_ownership_needs_the_proxys_own_listening_line(tmp_path, monkeypatch):
    """Where the socket owner cannot be read (not Linux), a connect is not enough: the proxy
    must have printed its "listening" line, which it does only after its own bind succeeded."""
    monkeypatch.setattr(proxy.os.path, "exists", lambda path: False)
    assert proxy._listener_is_ours(os.getpid(), 41101) is None
    squatter = socket.socket()
    squatter.bind(("127.0.0.1", 0))
    squatter.listen()
    port = squatter.getsockname()[1]
    other = subprocess.Popen(["sleep", "30"])  # noqa: S607 - fixed argv
    err = tmp_path / "proxy.log.stderr"
    try:
        assert (
            proxy._ready(other, port, 0.5) is False
        )  # connects, but nothing proves it
        err.write_text(f"[proxy] ERROR: port {port} is already in use\n")
        assert proxy._ready(other, port, 0.5, err) is False  # an error line is no proof
        err.write_text(f"[proxy] listening on http://127.0.0.1:{port}  ->  http://u\n")
        assert proxy._ready(other, port, 2.0, err) is True
        err.write_text(
            f"[proxy] listening on http://127.0.0.1:{port + 1}  ->  http://u\n"
        )
        assert proxy._ready(other, port, 0.5, err) is False  # a line for another port
    finally:
        other.kill()
        other.wait()
        squatter.close()


def test_no_slot_port_can_be_handed_to_an_outgoing_connection():
    """A connect to a free port in the outgoing range can connect to itself, and then the
    proxy cannot bind. Linux hands out 32768 and up unless set otherwise."""
    slots = range(1, proxy.MAX_SLOTS + 1)
    assert all(1024 < proxy.port_for(slot) < 32768 for slot in slots)


def test_a_missing_script_is_refused(tmp_path):
    with pytest.raises(proxy.ProxyError, match="not found"):
        start(1, tmp_path / "nope.py", tmp_path, free_base())


def test_the_default_log_is_a_fresh_file_when_none_is_given(
    stub, tmp_path, monkeypatch
):
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))
    _, first = proxy.start(1, upstream=UPSTREAM, script=stub, base_port=free_base())
    _, second = proxy.start(2, upstream=UPSTREAM, script=stub, base_port=free_base())
    assert first != second and first.parent != second.parent
    proxy.stop()
