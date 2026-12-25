"""Behaviour tests for the state files and the context note of the freshness hooks.

Sub-issue 1820 of issue 1775. Every case starts the hook scripts with ``bash``,
a temporary ``HOME`` and made-up hook input; none touches the real home folder.
Where two processes must run in a fixed order, small stand-in programs on a
test-only program search path wait on a named pipe; no order is proved by a sleep.
"""

from __future__ import annotations

import fcntl
import json
import os
import select
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

import pytest

SCRIPTS = (
    Path(__file__).resolve().parents[2] / "src" / "superclaude" / "hooks" / "scripts"
)
PROMPT = "freshness-user-prompt.sh"
START = "freshness-session-start.sh"
PRE_EDIT = "freshness-pre-edit.sh"
POST_READ = "freshness-post-read.sh"
SUB_STOP = "freshness-subagent-stop.sh"
FLAG_CLEAR = "auggie-flag-clear.sh"
SIX = (PROMPT, START, PRE_EDIT, POST_READ, SUB_STOP, FLAG_CLEAR)

AUGGIE_TOOL = "mcp__auggie__codebase-retrieval"
LITELLM_TOOL = "mcp__litellm__augment_code-augment_code_search"
BASH = shutil.which("bash") or "bash"

# An unsafe id is empty or holds a character outside [A-Za-z0-9._-].
UNSAFE = pytest.mark.parametrize(
    "sid", ["a/b", "../../x", "a b", ""], ids=["slash", "dotdot", "space", "empty"]
)
SLASH_AND_SPACE = pytest.mark.parametrize("sid", ["a/b", "a b"], ids=["slash", "space"])
needs_flock = pytest.mark.skipif(
    shutil.which("flock") is None, reason="flock not installed"
)

# The counter folders each script writes for an id it may not use as a file name.
KEPT = {
    PROMPT: ("turns", "last-prompt-ts"),
    START: ("turns", "bg-agents", "tool-call-counter"),
    PRE_EDIT: ("tool-call-counter",),
    POST_READ: (),
    SUB_STOP: ("bg-agents",),
    FLAG_CLEAR: (),
}


# --------------------------------------------------------------------------- helpers


def _env(home: Path, path: str | None = None, extra: dict | None = None) -> dict:
    dropped = ("AUGGIE_FIRST_DISABLE", "AUGGIE_FIRST_THRESHOLD")
    env = {
        k: v
        for k, v in os.environ.items()
        if not k.startswith("GIT_") and k not in dropped
    }
    env["HOME"] = str(home)
    if path is not None:
        env["PATH"] = path
    env.update(extra or {})
    return env


def _home(base: Path) -> Path:
    home = base / "home"
    (home / ".claude" / "state").mkdir(parents=True, exist_ok=True)
    (home / ".claude" / "logs").mkdir(parents=True, exist_ok=True)
    return home


def _state(home: Path) -> Path:
    return home / ".claude" / "state"


def _payload(sid: str | None, **rest) -> dict:
    """Hook input; ``sid=None`` leaves the session id out."""
    data = dict(rest)
    if sid is not None:
        data["session_id"] = sid
    return data


def _run(
    script: str,
    payload: dict,
    home: Path,
    *,
    path: str | None = None,
    timeout: int = 20,
):
    """Run one hook to its end. Capturing the output also waits for its background work."""
    return subprocess.run(
        [BASH, str(SCRIPTS / script)],
        input=json.dumps(payload).encode(),
        capture_output=True,
        env=_env(home, path),
        cwd=str(home),
        timeout=timeout,
    )


def _context(result: subprocess.CompletedProcess) -> str:
    return json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]


def _existing(base: Path, name: str = "existing.md") -> Path:
    target = base / name
    target.write_text("seeded\n")
    return target


def _project(base: Path) -> Path:
    project = base / "proj"
    project.mkdir(exist_ok=True)
    return project


def _read(home: Path, sid: str | None, target: Path, **kw):
    payload = _payload(sid, tool_name="Read", tool_input={"file_path": str(target)})
    return _run(POST_READ, payload, home, **kw)


def _edit(home: Path, sid: str | None, target: Path):
    payload = _payload(sid, tool_name="Edit", tool_input={"file_path": str(target)})
    return _run(PRE_EDIT, payload, home)


def _register(home: Path, *servers: str) -> None:
    (home / ".claude.json").write_text(
        json.dumps({"mcpServers": {s: {} for s in servers}})
    )


def _list_project(home: Path, project: Path | str) -> None:
    (home / ".claude" / "auggie-projects.txt").write_text(f"{project}\n")


def _pending(home: Path, sid: str) -> Path:
    pending = _state(home) / "auggie-first-pending" / f"{sid}.txt"
    pending.parent.mkdir(parents=True, exist_ok=True)
    pending.write_text("x\n")
    return pending


def _records(home: Path) -> list[dict]:
    reads = _state(home) / "reads.jsonl"
    if not reads.exists():
        return []
    return [json.loads(line) for line in reads.read_text().splitlines() if line.strip()]


def _script_payload(
    script: str, sid: str | None, base: Path, source: str = "startup"
) -> dict:
    project = _project(base)
    target = _existing(base)
    extra = {
        PROMPT: {"cwd": str(project), "prompt": "hello"},
        START: {"cwd": str(project), "source": source},
        PRE_EDIT: {"tool_name": "Edit", "tool_input": {"file_path": str(target)}},
        POST_READ: {"tool_name": "Read", "tool_input": {"file_path": str(target)}},
        SUB_STOP: {},
        FLAG_CLEAR: {"tool_name": AUGGIE_TOOL},
    }[script]
    return _payload(sid, **extra)


def _named_from_id(paths, sid: str) -> list[str]:
    """Paths whose name comes from the id: its folders, or its last part plus .txt."""
    *folders, last = sid.split("/")
    return sorted(
        str(p) for p in paths if p.name.startswith(f"{last}.txt") or p.name in folders
    )


# ------------------------------------------------------------------ the server test


def test_litellm_only_prompt_prints_the_reminder(tmp_path: Path) -> None:
    home, project = _home(tmp_path), _project(tmp_path)
    _register(home, "litellm")
    _list_project(home, project)
    _pending(home, "sess-1")
    result = _run(PROMPT, _payload("sess-1", cwd=str(project)), home)
    assert "auggie_first_required=1" in _context(result)


def test_litellm_only_resume_creates_the_pending_file(tmp_path: Path) -> None:
    home, project = _home(tmp_path), _project(tmp_path)
    _register(home, "litellm")
    _list_project(home, project)
    _run(START, _payload("sess-1", cwd=str(project), source="resume"), home)
    assert (_state(home) / "auggie-first-pending" / "sess-1.txt").is_file()


def test_neither_server_registered_gives_no_reminder(tmp_path: Path) -> None:
    """Must pass before and after: no search server, no reminder and no pending file."""
    project = _project(tmp_path)

    home = _home(tmp_path / "prompt")
    _register(home, "some-other-server")
    _list_project(home, project)
    _pending(home, "sess-1")
    context = _context(_run(PROMPT, _payload("sess-1", cwd=str(project)), home))
    assert "auggie_first_required" not in context
    assert "auggie_project_not_indexed" not in context

    home = _home(tmp_path / "resume")
    _register(home, "some-other-server")
    _list_project(home, project)
    _run(START, _payload("sess-1", cwd=str(project), source="resume"), home)
    assert not (_state(home) / "auggie-first-pending" / "sess-1.txt").exists()


# ------------------------------------------------------------------ the warning text


def _warning(home: Path, project: str) -> str:
    """The "project not indexed" warning: litellm registered, project not listed, pending."""
    _register(home, "litellm")
    _pending(home, "sess-1")
    context = _context(_run(PROMPT, _payload("sess-1", cwd=project), home))
    lines = [
        line for line in context.splitlines() if "auggie_project_not_indexed=1" in line
    ]
    assert lines, f"no warning line in: {context!r}"
    return lines[0]


def test_warning_with_long_paths_names_both_tools(tmp_path: Path) -> None:
    home = _home(tmp_path / ("h" * 40))
    project = tmp_path / ("p" * 40)
    project.mkdir()
    assert len(str(home)) + len(str(project)) > 60
    warning = _warning(home, str(project))
    assert LITELLM_TOOL in warning
    assert AUGGIE_TOOL in warning
    assert "dismiss state" in warning


@pytest.fixture
def short_home():
    home = Path(tempfile.mkdtemp(prefix="h", dir="/tmp"))
    (home / ".claude" / "state").mkdir(parents=True)
    (home / ".claude" / "logs").mkdir()
    yield home
    shutil.rmtree(home, ignore_errors=True)


def test_warning_with_short_paths_names_both_tools(short_home: Path) -> None:
    project = "/p/q"  # made up; the hook only prints it
    assert len(str(short_home)) + len(project) <= 30
    warning = _warning(short_home, project)
    assert LITELLM_TOOL in warning
    assert AUGGIE_TOOL in warning
    assert "re-arm warning" in warning


# ------------------------------------------------------------------------- the count


def _git(repo: Path, home: Path, *args: str) -> None:
    identity = ["-c", "user.name=t", "-c", "user.email=t@example.invalid"]
    subprocess.run(
        ["git", *identity, "-c", "commit.gpgsign=false", *args],
        cwd=repo,
        env=_env(home),
        check=True,
        capture_output=True,
    )


def _repo(base: Path, home: Path) -> Path:
    repo = base / "repo"
    repo.mkdir()
    _git(repo, home, "init", "-q", "-b", "main")
    return repo


def test_count_ignores_an_m_inside_a_file_name(tmp_path: Path) -> None:
    home = _home(tmp_path)
    repo = _repo(tmp_path, home)
    (repo / "a M b").write_text("untracked\n")
    (repo / "x M y").write_text("added\n")
    _git(repo, home, "add", "x M y")
    context = _context(_run(PROMPT, _payload("sess-1", cwd=str(repo)), home))
    assert "dirty=0M/1U" in context


def test_count_reports_one_modified_file(tmp_path: Path) -> None:
    """Must pass before and after."""
    home = _home(tmp_path)
    repo = _repo(tmp_path, home)
    (repo / "tracked.txt").write_text("one\n")
    _git(repo, home, "add", "tracked.txt")
    _git(repo, home, "commit", "-q", "-m", "first")
    (repo / "tracked.txt").write_text("two\n")
    context = _context(_run(PROMPT, _payload("sess-1", cwd=str(repo)), home))
    assert "dirty=1M/0U" in context


# ------------------------------------------------------------------ the memory index


def _memory_index(base: Path, text: str) -> str:
    home, project = _home(base), _project(base)
    memory = home / ".claude" / "projects" / str(project).replace("/", "-") / "memory"
    memory.mkdir(parents=True)
    (memory / "note.md").write_text(text)
    payload = _payload("sess-1", cwd=str(project), source="startup")
    context = _context(_run(START, payload, home))
    values = [line.strip() for line in context.splitlines() if "memory_index=" in line]
    return values[0].removeprefix("memory_index=") if values else ""


@pytest.mark.parametrize(
    ("text", "shown"),
    [
        (
            "---\nname: n\ndescription: One line summary\n---\n\nBody text\n",
            "One line summary",
        ),
        (
            "---\nname: n\ndescription: >\n  First text line\n  second text line\n---\nBody\n",
            "First text line",
        ),
        ("---\nname: n\ntype: user\n---\n\nFirst body line\nmore\n", "First body line"),
        ("---\nname: n\n\nnever closed\n", "name: n"),
    ],
    ids=[
        "description",
        "description-over-lines",
        "no-description",
        "header-not-closed",
    ],
)
def test_memory_index_never_shows_the_header_line(
    tmp_path: Path, text: str, shown: str
) -> None:
    value = _memory_index(tmp_path, text)
    assert "---" not in value
    assert value == shown


def test_memory_index_without_header_shows_first_line(tmp_path: Path) -> None:
    """Must pass before and after."""
    assert (
        _memory_index(tmp_path, "Plain first line\nsecond line\n") == "Plain first line"
    )


# ------------------------------------------------------------------------ unsafe ids


@UNSAFE
def test_unsafe_id_read_then_edit_is_refused(tmp_path: Path, sid: str) -> None:
    home, target = _home(tmp_path), _existing(tmp_path)
    assert _read(home, sid, target).returncode == 0
    assert _edit(home, sid, target).returncode == 2


@pytest.mark.parametrize("script", SIX)
def test_dotdot_id_leaves_the_marker_and_the_home_alone(
    tmp_path: Path, script: str
) -> None:
    home = _home(tmp_path)
    claude, state = home / ".claude", _state(home)
    # state/<folder>/../../x.txt is this file; x.txt.lock is its neighbour.
    marker, lock = claude / "x.txt", claude / "x.txt.lock"
    marker.write_bytes(b"marker bytes\n")
    lock.write_bytes(b"lock bytes\n")
    if script == FLAG_CLEAR:
        (state / "auggie-first-pending").mkdir()
    if script == START:
        _register(home, "auggie")
    payload = _script_payload(script, "../../x", tmp_path, source="resume")
    before = {p for p in home.rglob("*") if not p.is_dir()}

    _run(script, payload, home)

    assert marker.exists() and marker.read_bytes() == b"marker bytes\n"
    assert lock.exists() and lock.read_bytes() == b"lock bytes\n"
    new = {p for p in home.rglob("*") if not p.is_dir()} - before
    allowed = (state, claude / "logs")
    assert (
        sorted(str(p) for p in new if not any(p.is_relative_to(a) for a in allowed))
        == []
    )


@SLASH_AND_SPACE
@pytest.mark.parametrize("script", SIX)
def test_unsafe_id_counters_use_the_unknown_files(
    tmp_path: Path, script: str, sid: str
) -> None:
    home = _home(tmp_path)
    state = _state(home)
    _run(script, _script_payload(script, sid, tmp_path), home)
    assert _named_from_id(state.rglob("*"), sid) == []
    for folder in KEPT[script]:
        assert (state / folder / "unknown.txt").is_file(), folder
    if script == POST_READ:
        # The recorder stops before any write: no counter and no record under any name.
        assert not (state / "tool-call-counter" / "unknown.txt").exists()
        assert _records(home) == []


@SLASH_AND_SPACE
def test_unsafe_id_prompt_prints_no_reminder(tmp_path: Path, sid: str) -> None:
    home, project = _home(tmp_path), _project(tmp_path)
    state = _state(home)
    _register(home, "auggie")
    _list_project(home, project)
    _pending(home, sid)  # placed by the test; only files the script creates are counted
    before = set(state.rglob("*"))
    context = _context(_run(PROMPT, _payload(sid, cwd=str(project)), home))
    assert "auggie_first_required" not in context
    assert "auggie_project_not_indexed" not in context
    assert _named_from_id(set(state.rglob("*")) - before, sid) == []


@pytest.mark.parametrize("sid", ["a/b", "a b", ""], ids=["slash", "space", "empty"])
def test_unsafe_id_resume_writes_no_pending_file(tmp_path: Path, sid: str) -> None:
    home, project = _home(tmp_path), _project(tmp_path)
    _register(home, "auggie")
    _list_project(home, project)
    result = _run(START, _payload(sid, cwd=str(project), source="resume"), home)
    assert "auggie_first_required" not in _context(result)
    pending = _state(home) / "auggie-first-pending"
    assert sorted(str(p) for p in pending.rglob("*")) == []


# ------------------------------------------- verdicts that are the same before and after


@pytest.mark.parametrize("sid", ["a.b", "sess-normal-1"], ids=["dot", "normal"])
def test_safe_id_verdicts_are_unchanged(tmp_path: Path, sid: str) -> None:
    home = _home(tmp_path)
    read_file, unread_file = _existing(tmp_path), _existing(tmp_path, "unread.md")
    assert _read(home, sid, read_file).returncode == 0
    assert _edit(home, sid, read_file).returncode == 0
    assert _edit(home, sid, unread_file).returncode == 2


def test_missing_id_uses_unknown_and_gets_no_reminder(tmp_path: Path) -> None:
    home, project, target = _home(tmp_path), _project(tmp_path), _existing(tmp_path)
    state = _state(home)
    _register(home, "auggie")
    _list_project(home, project)
    _pending(home, "unknown")
    context = _context(_run(PROMPT, _payload(None, cwd=str(project)), home))
    assert "auggie_first_required" not in context
    assert (state / "turns" / "unknown.txt").is_file()
    assert _read(home, None, target).returncode == 0
    assert _edit(home, None, target).returncode == 0
    assert (state / "tool-call-counter" / "unknown.txt").read_text().strip() == "2"


@UNSAFE
def test_read_stored_under_unknown_never_serves_an_unsafe_id(
    tmp_path: Path, sid: str
) -> None:
    """Guard of the raw id in the edit check."""
    home, target = _home(tmp_path), _existing(tmp_path)
    assert _read(home, None, target).returncode == 0
    assert [r["session_id"] for r in _records(home)] == ["unknown"]
    assert _edit(home, sid, target).returncode == 2


@UNSAFE
def test_unsafe_read_is_never_stored_under_unknown(tmp_path: Path, sid: str) -> None:
    """Guard of the recorder's early exit."""
    home, target = _home(tmp_path), _existing(tmp_path)
    assert _read(home, sid, target).returncode == 0
    assert _edit(home, None, target).returncode == 2
    assert [r for r in _records(home) if r.get("session_id") == "unknown"] == []


# ---------------------------------------------------------- the lock of reads.jsonl


def _line(sid: str, path: str, ts_unix: int, idx: int) -> str:
    record = {"ts": "2026-01-01T00:00:00+00:00", "ts_unix": ts_unix, "session_id": sid}
    return json.dumps({**record, "path": path, "tool_call_idx": idx})


def _big_reads(home: Path, expired: int = 0) -> Path:
    """More than 5000 lines: 5001 current ones of session "first", plus expired ones."""
    now = int(time.time())
    lines = [_line("first", f"/first/{n}", now, n) for n in range(5001)]
    lines += [_line("old", f"/old/{n}", now - 8 * 86400, n) for n in range(expired)]
    reads = _state(home) / "reads.jsonl"
    reads.write_text("\n".join(lines) + "\n")
    return reads


def _standin(folder: Path, name: str, body: str) -> str:
    folder.mkdir(exist_ok=True)
    program = folder / name
    program.write_text("#!/usr/bin/env bash\n" + body)
    program.chmod(0o755)
    return f"{folder}{os.pathsep}{os.environ['PATH']}"


def _spawn(
    script: str,
    payload: dict,
    home: Path,
    stdin_file: Path,
    *,
    path: str,
    extra: dict,
    stdout=subprocess.DEVNULL,
) -> subprocess.Popen:
    stdin_file.write_text(json.dumps(payload))
    with stdin_file.open("rb") as stdin:
        return subprocess.Popen(
            [BASH, str(SCRIPTS / script)],
            stdin=stdin,
            stdout=stdout,
            stderr=subprocess.DEVNULL,
            env=_env(home, path, extra),
            cwd=str(home),
        )


@needs_flock
def test_trim_and_append_overlap_keeps_both_lines(tmp_path: Path) -> None:
    home, target = _home(tmp_path), _existing(tmp_path)
    _big_reads(home)

    pipes = {
        name: tmp_path / name for name in ("mv-reached", "mv-release", "flock-reached")
    }
    for pipe in pipes.values():
        os.mkfifo(pipe)
    # Opened for reading and writing, so neither side ever blocks on the open itself.
    fds = {name: os.open(pipe, os.O_RDWR) for name, pipe in pipes.items()}
    extra = {
        "MV_REACHED": str(pipes["mv-reached"]),
        "MV_RELEASE": str(pipes["mv-release"]),
        "FLOCK_REACHED": str(pipes["flock-reached"]),
        "REAL_MV": shutil.which("mv") or "mv",
        "REAL_FLOCK": shutil.which("flock") or "flock",
    }
    # mv: say "reached", wait for the release, then run the real mv.
    mv_path = _standin(
        tmp_path / "bin-mv",
        "mv",
        'echo reached > "$MV_REACHED"\nread -r _ < "$MV_RELEASE"\nexec "$REAL_MV" "$@"\n',
    )
    # flock: say "reached" when the lock asked for is reads.jsonl.lock, then run the real flock.
    flock_path = _standin(
        tmp_path / "bin-flock",
        "flock",
        'for arg in "$@"; do\n'
        '    case "$arg" in\n'
        '        *[!0-9]*|"") target="$arg" ;;\n'
        '        *) target=$(readlink "/proc/$$/fd/$arg" 2>/dev/null || true) ;;\n'
        "    esac\n"
        '    case "$target" in */reads.jsonl.lock) echo reached > "$FLOCK_REACHED" ;; esac\n'
        "done\n"
        'exec "$REAL_FLOCK" "$@"\n',
    )

    trim = recorder = None
    try:
        # The trim reads reads.jsonl and then stops in the stand-in for mv.
        trim = _spawn(
            START,
            _payload("first", cwd=str(tmp_path), source="startup"),
            home,
            tmp_path / "trim.json",
            path=mv_path,
            extra=extra,
            stdout=subprocess.PIPE,
        )
        assert select.select([fds["mv-reached"]], [], [], 30)[0], (
            "the trim never reached mv"
        )

        # The recorder of a second session starts while the trim is held.
        recorder = _spawn(
            POST_READ,
            _payload("second", tool_name="Read", tool_input={"file_path": str(target)}),
            home,
            tmp_path / "recorder.json",
            path=flock_path,
            extra=extra,
        )
        # Release the trim once the recorder waits for reads.jsonl.lock, or has exited.
        deadline = time.monotonic() + 30
        while recorder.poll() is None:
            if select.select([fds["flock-reached"]], [], [], 0.05)[0]:
                break
            assert time.monotonic() < deadline, "the recorder neither waited nor exited"
        os.write(fds["mv-release"], b"go\n")

        trim.communicate(timeout=30)  # its output closes when the trim has ended
        recorder.wait(timeout=30)
    finally:
        os.write(fds["mv-release"], b"go\n")  # never leave a held trim behind
        for process in (trim, recorder):
            if process is not None and process.poll() is None:
                process.kill()
        for fd in fds.values():
            os.close(fd)

    records = _records(home)
    assert any(
        r["session_id"] == "second" and r["path"] == str(target) for r in records
    )
    assert any(r["path"] == "/first/0" for r in records)


@needs_flock
def test_trim_without_the_lock_never_rewrites(tmp_path: Path) -> None:
    home = _home(tmp_path)
    reads = _big_reads(home, expired=1)  # one line the trim would drop
    before = reads.read_bytes()
    lock_fd = os.open(f"{reads}.lock", os.O_CREAT | os.O_RDWR)
    try:
        fcntl.flock(lock_fd, fcntl.LOCK_EX)
        # 15 seconds: 10 above the 5 seconds the trim waits for the lock.
        payload = _payload("first", cwd=str(tmp_path), source="startup")
        _run(START, payload, home, timeout=15)
    finally:
        os.close(lock_fd)
    assert reads.read_bytes() == before
    assert sorted(p.name for p in reads.parent.glob("reads.jsonl.*")) == [
        "reads.jsonl.lock"
    ]


@needs_flock
def test_writer_appends_while_the_lock_is_held(tmp_path: Path) -> None:
    home, target = _home(tmp_path), _existing(tmp_path)
    lock_fd = os.open(str(_state(home) / "reads.jsonl.lock"), os.O_CREAT | os.O_RDWR)
    try:
        fcntl.flock(lock_fd, fcntl.LOCK_EX)
        started = time.monotonic()
        result = _read(home, "sess-1", target)
        elapsed = time.monotonic() - started
    finally:
        os.close(lock_fd)
    print(f"writer_run_seconds={elapsed:.3f}")  # shown with: pytest -rP
    assert result.returncode == 0
    assert [r["session_id"] for r in _records(home)] == ["sess-1"]


def _path_without_flock(base: Path) -> str:
    folder = base / "bin-noflock"
    folder.mkdir()
    names = "bash env cat jq date mkdir mktemp mv rm wc sed awk grep head tail cut paste tr sort find"
    for name in (names + " basename dirname touch readlink").split():
        real = shutil.which(name)
        if real:
            (folder / name).symlink_to(real)
    assert shutil.which("flock", path=str(folder)) is None
    return str(folder)


def test_without_flock_trim_shortens_and_writer_appends(tmp_path: Path) -> None:
    home, target = _home(tmp_path), _existing(tmp_path)
    _big_reads(home, expired=3)
    path = _path_without_flock(tmp_path)

    _run(START, _payload("first", cwd=str(tmp_path), source="startup"), home, path=path)
    records = _records(home)
    assert len(records) == 5001
    assert all(r["session_id"] == "first" for r in records)

    assert _read(home, "sess-1", target, path=path).returncode == 0
    assert _records(home)[-1]["session_id"] == "sess-1"
