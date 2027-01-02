"""Tests for the read side of ``superclaude sweep`` (DESIGN section 11, ``test_probes_allowlist.py`` row).

Covers NFR-003, NFR-014, FR-021, FR-026, FR-020, NFR-007, GQ-109, M7, the SPEC section 11
failure modes and the FR-010 inputs that ``probes`` produces (the ``collect`` source rows,
``truncated`` and the path-B time fields).

Two kinds of fake are used, and neither starts a process (the autouse guard in
``conftest.py`` enforces that):

* ``fake_run`` stands in for ``subprocess.run``. The real ``_orca`` and ``_git`` run on top of
  it, so argv[0], the allowlist, the result classes and the byte limits are exercised end to
  end.
* ``patch_orca`` and ``patch_git`` (``conftest.py``) replace the two seams for the ``collect``
  cases that need exact control of what Orca returns.

Budget tests inject a fake clock; nothing here waits on a real one. The template list, the id
shapes, the FR-021 forbidden verbs, the limits and every reason string are written out as
literals taken from DESIGN, so a changed constant in ``probes.py`` fails here.
"""

from __future__ import annotations

import ast
import json
import os
import re
import shutil
import subprocess
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

from superclaude.cli.sweep import probes, report
from superclaude.cli.sweep.classify import NOTE_WINDOW_NOT_OBSERVABLE, classify_all
from superclaude.cli.sweep.models import WC4_KEYS, SourceCoverage, SweepContext
from superclaude.contracts import progress as progress_contract

REPO = Path(__file__).resolve().parents[2]
SWEEP_DIR = REPO / "src" / "superclaude" / "cli" / "sweep"
FIXTURES = Path(__file__).parent / "fixtures"

UTC = timezone.utc
NOW = datetime(2026, 11, 8, 12, 0, 0, tzinfo=UTC)
KIB = 1024
MIB = 1024 * 1024

RUN = "run_a4723d345399"  # the captured Run id (step 1.0a)
RUN1 = "run_000000000001"
RUN2 = "run_000000000002"
RUN3 = "run_000000000003"
DISPATCH = "ctx_4e3237d227c3"  # a captured Dispatch id

# DESIGN 7.3: the ten templates, token for token. ``<run>`` and ``<dispatch>`` are placeholders.
EXPECTED_TEMPLATES = (
    ("orchestration", "run-current"),
    ("orchestration", "worker-list", "--run", "<run>", "--json"),
    # Issue 766, owner ruling 2026-11-28: the two paging forms of the same read-only call.
    ("orchestration", "worker-list", "--run", "<run>", "--json", "--limit", "<limit>"),
    (
        "orchestration",
        "worker-list",
        "--run",
        "<run>",
        "--json",
        "--limit",
        "<limit>",
        "--cursor",
        "<cursor>",
    ),
    ("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json", "--full"),
    ("orchestration", "task-list", "--ready", "--run", "<run>", "--json"),
    ("orchestration", "task-list", "--run", "<run>", "--json"),
    ("worktree", "ps", "--json"),
    ("worktree", "list", "--json"),
    ("worktree", "current", "--json"),
    ("worktree", "ps", "--agent-wait"),
    ("worktree", "ps", "--agent-wait", "--json"),
    # Accepted by the coordinator 2026-12-27: proves a worker's terminal is not live.
    ("terminal", "list", "--json", "--limit", "10000"),
)
# The four templates DESIGN 7.3 marks "not called in Phase 1".
NOT_CALLED = (
    ("worktree", "list", "--json"),
    ("worktree", "current", "--json"),
    ("worktree", "ps", "--agent-wait"),
    ("worktree", "ps", "--agent-wait", "--json"),
)
# FR-021, DESIGN 7.3: the forbidden verbs live in this test and nowhere in ``probes.py``.
FORBIDDEN_VERBS = (
    "check",
    "ask",
    "reply",
    "send",
    "inbox",
    "open",
    "worker-start",
    "task-create",
    "task-update",
    "dispatch",
    "stop",
    "rm",
)
_ID_RES = {
    "<run>": re.compile(r"run_[0-9a-f]{12}"),
    "<dispatch>": re.compile(r"ctx_[0-9a-f]{12}"),
    "<limit>": re.compile(r"[1-9][0-9]?|100"),
    "<cursor>": re.compile(r"[!-,.-~][ -~]{0,2047}"),
}
GIT_STATUS = (
    "status",
    "--porcelain=v1",
    "-z",
    "--branch",
    "--untracked-files=all",
    "--ignore-submodules=all",
)
GIT_CONFIG_LIST = ("config", "--show-origin", "--list", "-z")
GIT_LS_FILES = ("ls-files", "-z")
GIT_CHECK_ATTR = ("check-attr", "--stdin", "-z", "filter")
GIT_FSMONITOR_OFF = ["-c", "core.fsmonitor=false"]  # after ``-C <path>`` (issue 547)

_VALUES = {
    "<run>": RUN,
    "<dispatch>": DISPATCH,
    "<limit>": "100",
    "<cursor>": "cur_1==",
}
CONCRETE_ARGV = tuple(
    tuple(_VALUES.get(tok, tok) for tok in template) for template in EXPECTED_TEMPLATES
)


def _is_template_argv(argv: tuple[str, ...]) -> bool:
    """True when ``argv`` equals one template token for token (placeholders by id shape)."""
    for template in EXPECTED_TEMPLATES:
        if len(template) == len(argv) and all(
            (_ID_RES[t].fullmatch(a) is not None) if t in _ID_RES else t == a
            for t, a in zip(template, argv)
        ):
            return True
    return False


# --- Orca argv builders ------------------------------------------------------------------


def wl(run: str) -> tuple[str, ...]:
    return ("orchestration", "worker-list", "--run", run, "--json")


def tl_ready(run: str) -> tuple[str, ...]:
    return ("orchestration", "task-list", "--ready", "--run", run, "--json")


def tl_all(run: str) -> tuple[str, ...]:
    return ("orchestration", "task-list", "--run", run, "--json")


def ws(dispatch: str) -> tuple[str, ...]:
    return ("orchestration", "worker-show", "--dispatch", dispatch, "--json", "--full")


PS = ("worktree", "ps", "--json")
RUN_CURRENT = ("orchestration", "run-current")


# --- Fakes -------------------------------------------------------------------------------


class FakeClock:
    """The fake ``Budget`` clock; time moves only when a test advances it."""

    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


class FakeRun:
    """Stands in for ``subprocess.run``; records every call and answers from canned replies.

    A reply is a ``(returncode, stdout, stderr)`` tuple, an exception instance (raised), or a
    callable ``(argv, kwargs) -> tuple`` (it may raise). Orca replies are keyed by the argv
    after the binary; every git call gets ``git``.
    """

    def __init__(self) -> None:
        self.calls: list[dict] = []
        self.orca: dict[tuple[str, ...], object] = {}
        self.git: object = (0, b"## main\0", b"")
        self.git_inspect: object = (
            0,
            b"",
            b"",
        )  # reply to config, ls-files, check-attr
        self.default: object = (1, b"", b"no canned reply")

    def reply(self, *args, code=0, out=b"", err=b"", raises=None) -> None:
        self.orca[tuple(args)] = raises if raises is not None else (code, out, err)

    def __call__(self, argv, **kwargs):
        self.calls.append({"argv": list(argv), "kwargs": kwargs})
        if argv[0] == "git":
            # The read-only inspections that precede status (issue 547) see an empty list.
            reply = self.git if argv[6] == "status" else self.git_inspect
        else:
            reply = self.orca.get(tuple(argv[1:]), self.default)
        if isinstance(reply, BaseException):
            raise reply
        if callable(reply):
            reply = reply(list(argv), kwargs)
        code, out, err = reply
        return SimpleNamespace(returncode=code, stdout=out, stderr=err)

    @property
    def orca_argv(self) -> list[tuple[str, ...]]:
        return [tuple(c["argv"][1:]) for c in self.calls if c["argv"][0] != "git"]

    @property
    def git_argv(self) -> list[list[str]]:
        """The status calls (the inspections before them are in ``git_inspect_argv``)."""
        return [
            c["argv"]
            for c in self.calls
            if c["argv"][0] == "git" and c["argv"][6] == "status"
        ]

    @property
    def git_inspect_argv(self) -> list[list[str]]:
        return [
            c["argv"]
            for c in self.calls
            if c["argv"][0] == "git" and c["argv"][6] != "status"
        ]


@pytest.fixture
def fake_run(monkeypatch) -> FakeRun:
    """Patch ``subprocess.run`` inside the test (after the autouse guard) and clear the env."""
    run = FakeRun()
    monkeypatch.setattr(probes.subprocess, "run", run)
    monkeypatch.delenv("ORCA_CLI_COMMAND", raising=False)
    return run


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()


@pytest.fixture(autouse=True)
def _no_orca_version_file(monkeypatch):
    """``collect`` reads Orca's package.json; a test must not depend on the host's copy."""
    monkeypatch.setattr(probes, "read_orca_version", lambda: None)


def _body(obj: object) -> bytes:
    return json.dumps(obj).encode("utf-8")


def _envelope(result: object) -> bytes:
    return _body({"id": "req-1", "ok": True, "result": result})


def _error_envelope(code: str, message: str) -> bytes:
    return _body(
        {"id": "req-1", "ok": False, "error": {"code": code, "message": message}}
    )


def _captured(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text("utf-8"))


def _apply(fake_run: FakeRun, args: tuple[str, ...], reply: object) -> None:
    """Install ``reply`` (a tuple, or a factory that makes the exception to raise)."""
    if callable(reply):
        fake_run.reply(*args, raises=reply())
    else:
        code, out, err = reply  # type: ignore[misc]
        fake_run.reply(*args, code=code, out=out, err=err)


_FIXTURE_W: list[Path] = []


@pytest.fixture(autouse=True)
def _fixture_worker_folder(tmp_path):
    """W of the fixture root (``tmp_path/root``): ``tmp_path/worktrees/root``."""
    _FIXTURE_W[:] = [tmp_path / "worktrees" / "root"]
    yield
    _FIXTURE_W.clear()


def _worker_id(path: Path | str | None = None) -> str:
    """A ``resource.worktreeId`` value: ``<repoId>::<absolute path>``, inside W by default."""
    return f"repo-1::{path if path is not None else _FIXTURE_W[0] / 'wt-w'}"


def _ctx(root: Path, runs: tuple[str, ...] = (RUN,)) -> SweepContext:
    window = timedelta(hours=6)
    return SweepContext(
        now=NOW,
        window=window,
        window_start=NOW - window,
        root=root,
        runs=tuple(runs),
        bound_runs=tuple(runs),
    )


def _collect(sweep_root, clock, runs: tuple[str, ...] = (RUN1,), **budget_kw):
    budget = probes.Budget(clock=clock, **budget_kw)
    return probes.collect(_ctx(sweep_root.root, runs), runs, sweep_root.root, budget)


# --- Canned Orca data for the patch_orca cases -------------------------------------------


def did(n: int) -> str:
    return f"ctx_{n:012x}"


def _rows(ids, status: str = "completed", path: Path | str | None = None) -> list[dict]:
    return [
        {
            "dispatchId": d,
            "taskId": f"task_{i}",
            "dispatchStatus": status,
            "resource": {"worktreeId": _worker_id(path)},
        }
        for i, d in enumerate(ids)
    ]


def _show_result(dispatch: str, run: str = RUN1, **dispatch_over) -> dict:
    dispatch_fields = {
        "id": dispatch,
        "runId": run,
        "status": "completed",
        "assigneeHandle": f"term_{dispatch}",
        "dispatchedAt": "2026-11-08 07:00:00",
        "completedAt": "2026-11-08T08:00:00Z",
    }
    dispatch_fields.update(dispatch_over)
    return {
        "dispatch": dispatch_fields,
        "projection": {"liveness": {"verdict": "exited"}},
        "terminal": {},
    }


def _stock_run(orca, run: str, rows: list[dict], *, tasks: list[dict] | None = None):
    """Canned ``worker-list``, both ``task-list`` calls and one ``worker-show`` per row id."""
    orca.respond(
        wl(run),
        {
            "workers": rows,
            "page": {"limit": 100, "total": len(rows), "hasMore": False},
        },
    )
    orca.respond(tl_ready(run), {"tasks": []})
    orca.respond(tl_all(run), {"tasks": tasks or []})
    for row in rows:
        dispatch = row["dispatchId"]
        orca.respond(ws(dispatch), _show_result(dispatch, run))


def _stock_ps(orca, paths=()) -> None:
    orca.respond(
        PS, {"worktrees": [{"path": str(p)} for p in paths], "truncated": False}
    )


def _spend(monkeypatch, fake, clock: FakeClock, seconds) -> None:
    """Wrap the Orca fake so every call uses fake-clock time (a number or ``(timeout, args)``)."""

    def run(*args, timeout):
        result = fake(*args, timeout=timeout)
        clock.advance(seconds(timeout, args) if callable(seconds) else seconds)
        return result

    monkeypatch.setattr(probes, "_orca", run)


def _stock_captured(fake_run: FakeRun, worktree_paths) -> list[str]:
    """Reply with the captured fixtures for ``RUN``; ``worktree ps`` lists ``worktree_paths``."""
    listing = _captured("captured-worker-list.json")
    for row in listing["result"][
        "workers"
    ]:  # the loaded JSON only, not the fixture file
        repo_id = row["resource"]["worktreeId"].split("::", 1)[0]
        row["resource"]["worktreeId"] = _worker_id(_FIXTURE_W[0] / "issue-504").replace(
            "repo-1", repo_id, 1
        )
    fake_run.reply(*wl(RUN), out=_body(listing))
    fake_run.reply(
        *tl_ready(RUN), out=_body(_captured("captured-task-list-ready.json"))
    )
    fake_run.reply(*tl_all(RUN), out=_body(_captured("captured-task-list.json")))
    for n in range(1, 6):
        show = _captured(f"captured-worker-show-{n}.json")
        fake_run.reply(*ws(show["result"]["dispatch"]["id"]), out=_body(show))
    ps = _captured("captured-worktree-ps.json")
    sample = ps["result"]["worktrees"][0]
    ps["result"]["worktrees"] = [dict(sample, path=str(p)) for p in worktree_paths]
    fake_run.reply(*PS, out=_body(ps))
    return [row["dispatchId"] for row in listing["result"]["workers"]]


# ===========================================================================================
# NFR-003, NFR-014, FR-021, GQ-109: the allowlists
# ===========================================================================================


def test_allowed_orca_is_exactly_the_thirteen_templates():
    # Ten of the original design plus the two worker-list paging forms (issue 766).
    assert probes.ALLOWED_ORCA == EXPECTED_TEMPLATES
    assert len(set(probes.ALLOWED_ORCA)) == 13
    assert [t for t in probes.ALLOWED_ORCA if "--cursor" in t or "--limit" in t] == [
        t
        for t in EXPECTED_TEMPLATES
        if t[1] == "worker-list" and len(t) > 5 or t[0] == "terminal"
    ]


def test_allowed_orca_names_eight_verbs():
    verbs = {
        t[1] if t[0] == "orchestration" else f"{t[0]} {t[1]}"
        for t in probes.ALLOWED_ORCA
    }
    assert verbs == {
        "run-current",
        "worker-list",
        "worker-show",
        "task-list",
        "worktree ps",
        "worktree list",
        "worktree current",
        "terminal list",
    }


def test_other_allowlist_constants_are_pinned():
    assert probes.ORCA_BINARY_DEFAULT == "orca-ide"
    assert probes.FORBIDDEN_TOKENS == frozenset({"--include-remote"})
    assert probes.ALLOWED_GIT == (
        GIT_STATUS,
        GIT_CONFIG_LIST,
        GIT_LS_FILES,
        GIT_CHECK_ATTR,
    )
    assert probes.RUN_ID_RE == r"run_[0-9a-f]{12}"
    assert probes.DISPATCH_ID_RE == r"ctx_[0-9a-f]{12}"


@pytest.mark.parametrize("argv", CONCRETE_ARGV, ids=lambda a: " ".join(a))
def test_every_template_is_accepted(argv):
    probes.check_orca_argv(argv)  # raises ValueError when refused


@pytest.mark.parametrize("flags", [(), ("--json",)], ids=["no-json", "json"])
def test_worktree_ps_agent_wait_templates_are_accepted(fake_run, flags):
    args = ("worktree", "ps", "--agent-wait", *flags)
    probes.check_orca_argv(args)
    fake_run.reply(*args, out=_envelope({"worktrees": []}))

    probes._orca(*args, timeout=5.0)

    assert fake_run.orca_argv == [
        args
    ]  # the allowlist let the call through to the process
    assert fake_run.calls[0]["argv"][0] == "orca-ide"


NEGATIVE_ARGV = {
    "check": ("orchestration", "check"),
    "inbox": ("orchestration", "inbox"),
    "worker-read": ("orchestration", "worker-read", "--dispatch", DISPATCH, "--json"),
    "gate-list": ("orchestration", "gate-list", "--run", RUN, "--json"),
    "extra-flag": (*wl(RUN), "--verbose"),
    "include-remote-last": ("worktree", "ps", "--json", "--include-remote"),
    "include-remote-first": ("--include-remote", "worktree", "ps", "--json"),
    "include-remote-with-agent-wait": (
        "worktree",
        "ps",
        "--agent-wait",
        "--include-remote",
    ),
    "include-remote-alone": ("--include-remote",),
    "run-list": ("orchestration", "run-list"),
    "run-list-json": ("orchestration", "run-list", "--json"),
    "run-current-with-json": ("orchestration", "run-current", "--json"),
    "flag-prefix": ("worktree", "ps", "--agent"),
    "worker-list-without-json": ("orchestration", "worker-list", "--run", RUN),
    "reordered-flags": ("orchestration", "worker-list", "--json", "--run", RUN),
    "verb-prefix-only": ("orchestration",),
    "empty": (),
    "run-id-uppercase": wl("run_A4723D345399"),
    "run-id-too-short": wl("run_a4723d34539"),
    "run-id-with-suffix": wl(RUN + "0"),
    "dispatch-id-as-run": wl(DISPATCH),
    "run-id-as-dispatch": ws(RUN),
    "dispatch-id-bad-shape": ws("ctx_xyz"),
    "non-string-token": ("orchestration", 5),
    # Issue 766: a limit or cursor outside the validated form, and every other new shape.
    "limit-zero": (*wl(RUN), "--limit", "0"),
    "limit-101": (*wl(RUN), "--limit", "101"),
    "limit-leading-zero": (*wl(RUN), "--limit", "05"),
    "limit-not-a-number": (*wl(RUN), "--limit", "all"),
    "limit-negative": (*wl(RUN), "--limit", "-1"),
    "limit-without-value": (*wl(RUN), "--limit"),
    "cursor-without-limit": (*wl(RUN), "--cursor", "abc"),
    "cursor-before-limit": (*wl(RUN), "--cursor", "abc", "--limit", "100"),
    "cursor-empty": (*wl(RUN), "--limit", "100", "--cursor", ""),
    "cursor-leading-dash": (*wl(RUN), "--limit", "100", "--cursor", "-x"),
    "cursor-option-like": (*wl(RUN), "--limit", "100", "--cursor", "--include-remote"),
    "cursor-nul-byte": (*wl(RUN), "--limit", "100", "--cursor", "a\x00b"),
    "cursor-newline": (*wl(RUN), "--limit", "100", "--cursor", "a\nb"),
    "cursor-non-ascii": (*wl(RUN), "--limit", "100", "--cursor", "café"),
    "cursor-over-2048": (*wl(RUN), "--limit", "100", "--cursor", "a" * 2049),
    "cursor-twice": (*wl(RUN), "--limit", "100", "--cursor", "a", "--cursor", "b"),
    "cursor-trailing-flag": (*wl(RUN), "--limit", "100", "--cursor", "a", "--json"),
    "limit-on-task-list": (*tl_all(RUN), "--limit", "100"),
    "cursor-on-worker-show": (*ws(DISPATCH), "--limit", "100", "--cursor", "a"),
}


@pytest.mark.parametrize("argv", NEGATIVE_ARGV.values(), ids=NEGATIVE_ARGV.keys())
def test_negative_argv_raises_value_error_before_a_subprocess(fake_run, argv):
    with pytest.raises(ValueError):
        probes.check_orca_argv(argv)
    with pytest.raises(ValueError):
        probes._orca(*argv, timeout=5.0)
    assert fake_run.calls == []  # no process was started for a refused argv


@pytest.mark.parametrize("argv", NEGATIVE_ARGV.values(), ids=NEGATIVE_ARGV.keys())
def test_recorded_argv_fake_refuses_the_same_negatives(patch_orca, argv):
    with pytest.raises(ValueError):
        probes._orca(*argv, timeout=5.0)
    assert (
        patch_orca.calls == []
    )  # the fake checks first and records only an allowed argv


@pytest.mark.parametrize("verb", FORBIDDEN_VERBS)
def test_fr021_forbidden_verbs_are_in_no_template_and_are_refused(fake_run, verb):
    assert all(verb not in template for template in probes.ALLOWED_ORCA)
    for group in ("orchestration", "worktree"):
        for argv in (
            (group, verb),
            (group, verb, "--json"),
            (group, verb, "--run", RUN, "--json"),
            (group, verb, "--dispatch", DISPATCH, "--json"),
        ):
            with pytest.raises(ValueError):
                probes._orca(*argv, timeout=5.0)
    assert fake_run.calls == []


def test_probes_source_holds_no_write_verb_even_as_a_string():
    tree = ast.parse((SWEEP_DIR / "probes.py").read_text("utf-8"))
    strings = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }
    # "dispatch" is also the name of the JSON object in a ``worker-show`` reply, which
    # ``parse_worker_show`` reads; it is a key there, never an argv token. "open" is the value of
    # ``gh pr list --state open`` in ``gh_pr_list_argv`` (issue 1347, Task 11): a gh word, never an Orca
    # verb (``test_fr021_forbidden_verbs_are_in_no_template_and_are_refused`` still pins the Orca templates).
    assert strings.isdisjoint(set(FORBIDDEN_VERBS) - {"dispatch", "open"})


GIT_NEGATIVE = {
    "rev-parse": ("rev-parse", "HEAD"),
    "rev-parse-bare": ("rev-parse",),
    "log": ("log",),
    "log-oneline": ("log", "--oneline"),
    "branch": ("branch",),
    "version": ("--version",),
    "stash": ("stash",),
    "stash-list": ("stash", "list"),
    "stash-push": ("stash", "push", "-u"),
    "stash-pop": ("stash", "pop"),
    "stash-drop": ("stash", "drop"),
    "stash-apply": ("stash", "apply"),
    "stash-show": ("stash", "show"),
    "status-short": ("status", "--short"),
    "status-extra-flag": (*GIT_STATUS, "--ignored"),
    "status-prefix": GIT_STATUS[:-1],
    "status-reordered": (GIT_STATUS[0], GIT_STATUS[2], GIT_STATUS[1], *GIT_STATUS[3:]),
    "empty": (),
}


@pytest.mark.parametrize("args", GIT_NEGATIVE.values(), ids=GIT_NEGATIVE.keys())
def test_git_negatives_raise_value_error_before_a_subprocess(fake_run, args):
    with pytest.raises(ValueError):
        probes.check_git_args(args)
    with pytest.raises(ValueError):
        probes._git(Path("/work/tree-a"), *args, timeout=5.0)
    assert fake_run.calls == []


def test_the_one_git_call_is_accepted(fake_run):
    probes.check_git_args(GIT_STATUS)

    probes._git(Path("/work/tree-a"), *GIT_STATUS, timeout=5.0)

    (argv,) = fake_run.git_argv
    assert argv == [
        "git",
        "--no-optional-locks",
        "-C",
        "/work/tree-a",
        *GIT_FSMONITOR_OFF,
        *GIT_STATUS,
    ]


@pytest.mark.parametrize(
    "template", [GIT_CONFIG_LIST, GIT_LS_FILES, GIT_CHECK_ATTR], ids=lambda t: t[0]
)
def test_the_three_inspection_calls_are_accepted_with_fsmonitor_off(fake_run, template):
    probes.check_git_args(template)

    probes._git(Path("/work/tree-a"), *template, timeout=5.0)

    (argv,) = fake_run.git_inspect_argv
    assert argv[:4] == ["git", "--no-optional-locks", "-C", "/work/tree-a"]
    assert argv[4:6] == GIT_FSMONITOR_OFF
    assert argv[6:] == list(template)


def test_git_passes_stdin_and_returns_bytes_when_asked(fake_run):
    fake_run.git_inspect = (0, b"a\0filter\0lfs\0", b"")

    out = probes._git(
        Path("/work/tree-a"), *GIT_CHECK_ATTR, timeout=5.0, stdin=b"a\0", binary=True
    )

    assert out == b"a\0filter\0lfs\0"
    assert fake_run.calls[-1]["kwargs"]["input"] == b"a\0"
    assert isinstance(
        probes._git(Path("/work/tree-a"), *GIT_CHECK_ATTR, timeout=5.0, stdin=b""),
        str,
    )


# ===========================================================================================
# NFR-003: argv[0] and the full-sweep recording
# ===========================================================================================


def test_orca_binary_default_is_orca_ide_never_bare_orca(fake_run):
    assert probes.orca_binary() == "orca-ide"
    assert probes.orca_binary() != "orca"


def test_orca_binary_is_orca_cli_command_when_set(fake_run, monkeypatch):
    monkeypatch.setenv("ORCA_CLI_COMMAND", "/opt/custom/orca-x")
    assert probes.orca_binary() == "/opt/custom/orca-x"


def test_argv0_is_orca_ide_by_default_then_orca_cli_command(fake_run, monkeypatch):
    fake_run.reply(*PS, out=_envelope({"worktrees": []}))

    probes._orca(*PS, timeout=5.0)
    monkeypatch.setenv("ORCA_CLI_COMMAND", "/opt/custom/orca-x")
    probes._orca(*PS, timeout=5.0)

    assert [c["argv"] for c in fake_run.calls] == [
        ["orca-ide", *PS],
        ["/opt/custom/orca-x", *PS],
    ]
    kwargs = fake_run.calls[0]["kwargs"]
    assert kwargs["timeout"] == 5.0
    assert kwargs["check"] is False
    assert kwargs["stdin"] is subprocess.DEVNULL


def test_full_sweep_records_only_template_argv(sweep_root, fake_run, clock):
    other = sweep_root.worktree("wt-a")
    _stock_captured(fake_run, [sweep_root.root, other])

    inp = _collect(sweep_root, clock, (RUN,))

    orca_argv = fake_run.orca_argv
    assert inp.orca_available is True
    assert orca_argv and all(_is_template_argv(a) for a in orca_argv)
    # worker-list, two task-list calls, terminal list, five worker-show calls and worktree ps.
    assert len(orca_argv) == 1 + 2 + 1 + 5 + 1
    assert {c["argv"][0] for c in fake_run.calls} == {"orca-ide", "git"}
    assert inp.orca_binary == "orca-ide"


@pytest.mark.parametrize("template", NOT_CALLED, ids=lambda t: " ".join(t))
def test_full_sweep_issues_zero_argv_for_the_not_called_templates(
    sweep_root, fake_run, clock, template
):
    _stock_captured(fake_run, [sweep_root.root])

    _collect(sweep_root, clock, (RUN,))

    assert [a for a in fake_run.orca_argv if a == template] == []
    assert [
        a
        for a in fake_run.orca_argv
        if a[:2] in (("worktree", "list"), ("worktree", "current"))
    ] == []
    assert [a for a in fake_run.orca_argv if "--agent-wait" in a] == []


def test_full_sweep_argv0_follows_orca_cli_command(
    sweep_root, fake_run, clock, monkeypatch
):
    monkeypatch.setenv("ORCA_CLI_COMMAND", "/opt/custom/orca-x")
    _stock_captured(fake_run, [sweep_root.root])

    inp = _collect(sweep_root, clock, (RUN,))

    argv0 = {c["argv"][0] for c in fake_run.calls if c["argv"][0] != "git"}
    assert argv0 == {"/opt/custom/orca-x"}
    assert inp.orca_binary == "/opt/custom/orca-x"
    assert all(_is_template_argv(a) for a in fake_run.orca_argv)


def test_full_sweep_runs_one_lock_free_git_status_per_worktree(
    sweep_root, fake_run, clock
):
    other = sweep_root.worktree("wt-a")
    _stock_captured(fake_run, [sweep_root.root, other])

    _collect(sweep_root, clock, (RUN,))

    paths = [str(sweep_root.root.resolve()), str(other.resolve())]
    assert [a[:4] for a in fake_run.git_argv] == [
        ["git", "--no-optional-locks", "-C", p] for p in paths
    ]
    assert all(a[4:6] == GIT_FSMONITOR_OFF for a in fake_run.git_argv)
    assert all(a[6:] == list(GIT_STATUS) for a in fake_run.git_argv)


# ===========================================================================================
# FR-026: result classes
# ===========================================================================================

ORCA_OK = (0, _envelope({"worktrees": []}), b"")

CLASS_CASES = [
    pytest.param(ORCA_OK, "ok", None, id="ok"),
    pytest.param(
        lambda: FileNotFoundError(2, "No such file or directory"),
        "unavailable",
        "binary not found: orca-ide",
        id="binary-not-found",
    ),
    pytest.param(
        lambda: subprocess.TimeoutExpired(["orca-ide"], 5.0),
        "unavailable",
        "timeout after 5 s",
        id="timeout",
    ),
    pytest.param(
        (1, _error_envelope("runtime_unavailable", "Orca is not running"), b""),
        "unavailable",
        "runtime_unavailable",
        id="marker-as-error-code",
    ),
    pytest.param(
        (1, b"", b"runtime_unavailable\nsecond line\n"),
        "unavailable",
        "runtime_unavailable",
        id="marker-as-first-stderr-line",
    ),
    pytest.param(
        (1, b"", b"boom\n"), "call_failed", "orca call failed (exit 1)", id="exit-1"
    ),
    pytest.param(
        (3, _error_envelope("run_not_found", "Run was not found."), b""),
        "call_failed",
        "orca call failed (exit 3)",
        id="exit-3-with-other-error-code",
    ),
    # The quoted-marker negative fixtures: the marker counts only as the error code or the
    # whole first stderr line.
    pytest.param(
        (1, b"", b'error: "runtime_unavailable" is only quoted here\n'),
        "call_failed",
        "orca call failed (exit 1)",
        id="quoted-marker-in-stderr-line",
    ),
    pytest.param(
        (1, b"", b"failed\nruntime_unavailable\n"),
        "call_failed",
        "orca call failed (exit 1)",
        id="marker-on-second-stderr-line",
    ),
    pytest.param(
        (1, _error_envelope("other_error", "runtime_unavailable"), b""),
        "call_failed",
        "orca call failed (exit 1)",
        id="marker-inside-error-message",
    ),
    pytest.param(
        (1, b"runtime_unavailable", b""),
        "call_failed",
        "orca call failed (exit 1)",
        id="marker-in-plain-stdout",
    ),
    pytest.param(
        (0, _envelope({"worktrees": [], "note": "runtime_unavailable"}), b""),
        "ok",
        None,
        id="marker-inside-an-ok-result",
    ),
    # A malformed body with exit 0.
    pytest.param(
        (0, b"not json at all", b""),
        "call_failed",
        "orca call failed (invalid response)",
        id="zero-exit-not-json",
    ),
    pytest.param(
        (0, b"", b""),
        "call_failed",
        "orca call failed (invalid response)",
        id="zero-exit-empty-body",
    ),
    pytest.param(
        (0, _body({"ok": True}), b""),
        "call_failed",
        "orca call failed (invalid response)",
        id="zero-exit-ok-without-result",
    ),
    pytest.param(
        (0, _body({"ok": False, "result": {}}), b""),
        "call_failed",
        "orca call failed (invalid response)",
        id="zero-exit-ok-false",
    ),
    pytest.param(
        (0, _body({"ok": True, "result": []}), b""),
        "call_failed",
        "orca call failed (invalid response)",
        id="zero-exit-result-is-a-list",
    ),
    pytest.param(
        (0, _body([1, 2]), b""),
        "call_failed",
        "orca call failed (invalid response)",
        id="zero-exit-body-is-a-list",
    ),
]


@pytest.mark.parametrize(("reply", "kind", "reason"), CLASS_CASES)
def test_orca_result_classes(fake_run, reply, kind, reason):
    _apply(fake_run, PS, reply)

    result = probes._orca(*PS, timeout=5.0)

    assert (result.kind, result.reason) == (kind, reason)
    if kind == "ok":
        assert isinstance(result.data, dict)
    else:
        assert result.data is None


def test_ok_data_is_the_envelope_result_object(fake_run):
    _apply(
        fake_run,
        PS,
        (0, _envelope({"worktrees": [], "note": "runtime_unavailable"}), b""),
    )

    result = probes._orca(*PS, timeout=5.0)

    assert result.data == {"worktrees": [], "note": "runtime_unavailable"}


def test_a_process_that_cannot_start_is_unavailable_with_the_binary_named(fake_run):
    _apply(fake_run, PS, lambda: PermissionError(13, "Permission denied"))

    result = probes._orca(*PS, timeout=5.0)

    assert result.kind == "unavailable"
    assert result.reason is not None
    assert result.reason.startswith("could not start orca-ide: ")


def test_empty_run_current_body_is_call_failed_invalid_response(fake_run):
    _apply(fake_run, RUN_CURRENT, (0, b"", b""))

    result = probes._orca(*RUN_CURRENT, timeout=5.0)

    assert (result.kind, result.data, result.reason) == (
        "call_failed",
        None,
        "orca call failed (invalid response)",
    )


def test_captured_no_binding_fixture_is_no_binding(fake_run, clock):
    # Step 1.0a row 3: the no-binding shape was captured (exit 0, one plain sentence). The
    # bound shape was not seen, so no test here pins how a bound ``run-current`` prints.
    captured = _captured("captured-run-current.json")
    assert captured["exit_code"] == 0
    assert captured["stdout"] == "No Run is bound to this terminal.\n"
    fake_run.reply(*RUN_CURRENT, out=captured["stdout"].encode("utf-8"))

    result = probes._orca(*RUN_CURRENT, timeout=5.0)
    assert (result.kind, result.data, result.reason) == (
        "no_binding",
        None,
        "no Run bound",
    )

    with pytest.raises(probes.BindingError) as exc:
        probes.bind_run(probes.Budget(clock=clock))
    assert str(exc.value) == "no Run bound: pass --run <id>"


FIRST_CALL_CAUSES = [
    pytest.param(
        lambda: FileNotFoundError(2, "No such file or directory"),
        "binary not found: orca-ide",
        id="binary-not-found",
    ),
    pytest.param(
        lambda: subprocess.TimeoutExpired(["orca-ide"], 10.0),
        "timeout after 10 s",
        id="timeout",
    ),
    pytest.param(
        (1, _error_envelope("runtime_unavailable", "Orca is not running"), b""),
        "runtime_unavailable",
        id="marker-as-error-code",
    ),
    pytest.param(
        (1, b"", b"runtime_unavailable\n"),
        "runtime_unavailable",
        id="marker-as-first-stderr-line",
    ),
    pytest.param((1, b"", b"boom\n"), "orca call failed (exit 1)", id="nonzero-exit"),
    pytest.param((0, b"", b""), "orca call failed (invalid response)", id="empty-body"),
    pytest.param(
        (0, b"  \n", b""), "orca call failed (invalid response)", id="blank-body"
    ),
    pytest.param(
        (0, f"{RUN1} and {RUN2}\n".encode(), b""),
        "orca call failed (invalid response)",
        id="two-run-ids",
    ),
]


@pytest.mark.parametrize(("reply", "reason"), FIRST_CALL_CAUSES)
def test_each_unavailable_cause_on_call_one_stops_the_binding(
    fake_run, clock, reply, reason
):
    _apply(fake_run, RUN_CURRENT, reply)
    budget = probes.Budget(clock=clock)

    with pytest.raises(probes.BindingError) as exc:
        probes.bind_run(budget)

    assert str(exc.value) == (
        f"Orca unavailable ({reason}); no Run binding could be established: "
        "pass --run <id>"
    )
    assert budget.orca_calls == 1
    assert fake_run.orca_argv == [RUN_CURRENT]


def test_nonzero_exit_is_unavailable_on_call_one_and_call_failed_later(fake_run, clock):
    _apply(fake_run, PS, (1, b"", b"boom\n"))
    budget = probes.Budget(clock=clock)

    first = probes._call(budget, *PS)
    later = probes._call(budget, *PS)

    assert (first.kind, first.reason) == ("unavailable", "orca call failed (exit 1)")
    assert (later.kind, later.reason) == ("call_failed", "orca call failed (exit 1)")


LIST_CALLS = [
    pytest.param(wl(RUN), "workers", id="worker-list"),
    pytest.param(tl_ready(RUN), "tasks", id="task-list-ready"),
    pytest.param(tl_all(RUN), "tasks", id="task-list"),
    pytest.param(PS, "worktrees", id="worktree-ps"),
]


@pytest.mark.parametrize(("argv", "key"), LIST_CALLS)
def test_empty_lists_are_accepted(patch_orca, clock, argv, key):
    patch_orca.respond(argv, {key: []})

    result = probes._call(probes.Budget(clock=clock), *argv)

    assert (result.kind, result.data, result.reason) == ("ok", {key: []}, None)


BAD_SHAPES = {
    "missing": lambda key: {},
    "null": lambda key: {key: None},
    "dict": lambda key: {key: {}},
    "string": lambda key: {key: "rows"},
}


@pytest.mark.parametrize("shape", BAD_SHAPES)
@pytest.mark.parametrize(("argv", "key"), LIST_CALLS)
def test_wrong_shape_list_reply_is_unavailable_on_call_one_and_call_failed_later(
    patch_orca, clock, argv, key, shape
):
    bad = BAD_SHAPES[shape](key)
    invalid = "orca call failed (invalid response)"

    patch_orca.respond(argv, bad)  # the first Orca call of a fresh budget
    first = probes._call(probes.Budget(clock=clock), *argv)
    assert (first.kind, first.data, first.reason) == ("unavailable", None, invalid)

    budget = probes.Budget(clock=clock)  # a later call: one good call came first
    patch_orca.respond(PS, {"worktrees": []})
    assert probes._call(budget, *PS).kind == "ok"
    patch_orca.respond(argv, bad)
    later = probes._call(budget, *argv)
    assert (later.kind, later.data, later.reason) == ("call_failed", None, invalid)


def test_worker_show_reply_has_no_list_key_and_is_accepted(patch_orca, clock):
    patch_orca.respond(ws(DISPATCH), {})

    result = probes._call(probes.Budget(clock=clock), *ws(DISPATCH))

    assert (result.kind, result.data) == ("ok", {})


def test_collect_continues_on_disk_sources_after_an_unavailable_first_call(
    sweep_root, patch_orca, patch_git, clock
):
    patch_orca.respond(
        wl(RUN1), kind="unavailable", reason="binary not found: orca-ide"
    )

    inp = _collect(sweep_root, clock)

    assert [c["args"] for c in patch_orca.calls] == [
        wl(RUN1)
    ]  # Orca reads stop at call one
    assert inp.orca_available is False
    rows = {s.name: s for s in inp.sources}
    assert rows[f"orca worker-list {RUN1}"].unscanned == "binary not found: orca-ide"
    for name in (
        f"orca task-list --ready {RUN1}",
        f"orca task-list {RUN1}",
        "orca worktree ps",
    ):
        assert rows[name].coverage == "unscanned"
        assert rows[name].unscanned == "orca unavailable"
    assert rows[f"git status {sweep_root.root.resolve()}"].coverage == "read"


@pytest.mark.parametrize(
    "failure",
    [
        pytest.param(((1, b"", b"boom\n"), "orca call failed (exit 1)"), id="exit-1"),
        pytest.param(
            ((0, b"<html>oops</html>", b""), "orca call failed (invalid response)"),
            id="malformed-zero-exit",
        ),
    ],
)
def test_a_middle_worker_show_failure_leaves_the_sweep_going(
    sweep_root, fake_run, clock, failure
):
    reply, reason = failure
    ids = _stock_captured(fake_run, [sweep_root.root])
    middle = ids[2]
    fake_run.reply(*ws(middle), code=reply[0], out=reply[1], err=reply[2])

    inp = _collect(sweep_root, clock, (RUN,))

    rows = {s.name: s for s in inp.sources}
    assert rows[f"orca worker-show {middle}"].coverage == "unscanned"
    assert rows[f"orca worker-show {middle}"].unscanned == reason
    assert all(
        rows[f"orca worker-show {d}"].coverage == "read" for d in ids if d != middle
    )
    assert inp.orca_available is True  # a failed show is call_failed, never unavailable
    assert PS in fake_run.orca_argv  # the later Orca reads still ran
    by_dispatch = {o.dispatch: o for o in inp.orca_rows}
    assert len(by_dispatch) == 5
    assert by_dispatch[middle].session_join is None
    assert all(
        o.session_join is not None for d, o in by_dispatch.items() if d != middle
    )


# --- Issue 1599: the live Orca 1.4.295 replies (captures of 2026-12-23) ----------------------

LIVE_DISPATCH = "ctx_ba5b603a7377"
LIVE_WORKTREE = "/home/coder/workspaces/worktrees/IronClaude/issue-1099"


def _live(name: str) -> dict:
    """A ``live-*.json`` capture with its worktree path moved under this test's worker folder."""
    text = (FIXTURES / name).read_text("utf-8")
    return json.loads(text.replace(LIVE_WORKTREE, str(_FIXTURE_W[0] / "issue-1099")))


def _stock_live(orca, show_replies: dict[tuple[str, ...], dict | None]) -> None:
    """The concise worker-list capture (one page), no tasks, and the given ``worker-show`` replies.

    A value of None answers that argv with a failed call.
    """
    listing = _live("live-worker-list-concise.json")["result"]
    listing.pop("nextCursor")  # one page: this test reads the show call, not the paging
    orca.respond(wl(RUN1), listing)
    orca.respond(tl_ready(RUN1), {"tasks": []})
    orca.respond(tl_all(RUN1), {"tasks": []})
    for argv, reply in show_replies.items():
        if reply is None:
            orca.respond(argv, kind="call_failed", reason="orca call failed (exit 1)")
        else:
            orca.respond(argv, reply)
    _stock_ps(orca)


def test_the_running_worker_is_read_from_the_full_show_reply_of_orca_1_4_295(
    sweep_root, patch_orca, patch_git, clock
):
    # Orca answers a plain worker-show with a concise record the sweep cannot read, and the
    # nested record only with --full (issue 1599 live check of 2026-12-23).
    _stock_live(
        patch_orca,
        {
            ws(LIVE_DISPATCH)[:-1]: _live("live-worker-show-concise.json")["result"],
            ws(LIVE_DISPATCH): _live("live-worker-show-full.json")["result"],
        },
    )

    inp = _collect(sweep_root, clock)

    obs = {o.dispatch: o for o in inp.orca_rows}[LIVE_DISPATCH]
    assert obs.dispatch_started == datetime(2026, 12, 22, 20, 20, 40, tzinfo=UTC)
    assert obs.dispatch_status == "dispatched"
    assert obs.liveness_verdict == "live"
    assert obs.outcome == "in_progress"
    assert obs.worktree_path == str(_FIXTURE_W[0] / "issue-1099")
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
    row = next(c for c in result.rows if c.row.id == LIVE_DISPATCH)
    assert row.row.lifecycle == "running"
    assert NOTE_WINDOW_NOT_OBSERVABLE not in row.classification.notes


def test_a_refused_full_flag_leaves_the_rows_unscanned_and_the_sweep_going(
    sweep_root, patch_orca, patch_git, clock
):
    # An Orca that refuses --full: the show reply is a failed call and nothing else answers it.
    _stock_live(patch_orca, {ws(LIVE_DISPATCH): None})

    inp = _collect(sweep_root, clock)

    rows = {s.name: s for s in inp.sources}
    show = rows[f"orca worker-show {LIVE_DISPATCH}"]
    assert show.coverage == "unscanned"
    assert show.unscanned  # a reason is recorded
    assert inp.orca_available is True  # a failed show is never an unavailable Orca
    assert PS in [c["args"] for c in patch_orca.calls]  # the later reads still ran
    obs = {o.dispatch: o for o in inp.orca_rows}[LIVE_DISPATCH]
    assert obs.dispatch_started is None  # could not determine


# ===========================================================================================
# FR-020, NFR-007: Budget
# ===========================================================================================


def test_call_timeout_is_the_smaller_of_per_call_and_the_time_left(clock):
    budget = probes.Budget(clock=clock)
    assert budget.call_timeout() == 10.0
    assert budget.cut() is False
    clock.advance(70)  # 20 s left
    assert budget.call_timeout() == 10.0
    assert budget.cut() is False
    clock.advance(10)  # 10 s left: not below the per-call limit
    assert budget.call_timeout() == 10.0
    assert budget.cut() is False
    clock.advance(5)  # 5 s left
    assert budget.call_timeout() == 5.0
    assert budget.cut() is True
    clock.advance(4.5)  # 0.5 s left: under 1 s
    assert budget.call_timeout() is None


def test_with_20_s_left_the_per_call_timeout_is_at_most_20_s(clock):
    budget = probes.Budget(per_call_s=30.0, clock=clock)
    clock.advance(70)

    timeout = budget.call_timeout()

    assert timeout == 20.0
    assert budget.cut() is True


def test_budget_reason_texts(clock):
    budget = probes.Budget(shows=50, clock=clock)
    assert budget.budget_reason() == "unscanned: time budget reached (90 s)"
    assert budget.show_cap_reason() == "show cap reached (50)"


def _drain(budget: probes.Budget, run: str) -> int:
    count = 0
    while budget.take_show(run):
        count += 1
    return count


def test_share_shows_splits_evenly_and_the_remainder_goes_to_the_first_run(clock):
    budget = probes.Budget(shows=50, clock=clock)  # an explicit cap, as before
    budget.share_shows(("a", "b", "c"))

    assert [_drain(budget, r) for r in ("a", "b", "c")] == [18, 16, 16]


def test_share_shows_hands_unneeded_shows_to_the_runs_that_need_more(clock):
    budget = probes.Budget(shows=50, clock=clock)
    budget.share_shows(("a", "b"), {"a": 10, "b": 60})

    assert [_drain(budget, r) for r in ("a", "b")] == [10, 40]


def test_take_show_stops_at_the_cap_without_a_share(clock):
    budget = probes.Budget(shows=50, clock=clock)

    assert _drain(budget, "a") == 50
    assert budget.take_show("b") is False


def test_a_sized_budget_allows_one_show_per_wanted_worker(clock):
    # Issue 766: with no explicit cap the allowance is the workers the Runs hold.
    budget = probes.Budget(clock=clock)
    budget.share_shows(("a", "b"), {"a": 101, "b": 250})

    assert budget.shows == 351
    assert [_drain(budget, r) for r in ("a", "b")] == [101, 250]
    assert budget.take_show("a") is False


def test_a_sized_budget_before_sizing_allows_every_show(clock):
    budget = probes.Budget(clock=clock)

    assert all(budget.take_show("a") for _ in range(500))


def test_begin_call_counts_calls_and_cut_together_across_threads(clock):
    # Issue 766: shows are read by several threads; the call count must not lose updates.
    import threading

    budget = probes.Budget(clock=clock)
    results: list = []

    def start() -> None:
        for _ in range(200):
            results.append(budget.begin_call())

    threads = [threading.Thread(target=start) for _ in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    assert budget.orca_calls == 1000
    assert sum(1 for r in results if r is not None and r[2]) == 1  # one first call
    assert all(r == (10.0, False, r[2]) for r in results)


def test_begin_call_is_none_once_the_budget_is_spent(clock):
    budget = probes.Budget(clock=clock)
    clock.advance(89.5)

    assert budget.begin_call() is None
    assert budget.orca_calls == 0


def test_budget_cut_timeout_is_call_failed_never_unavailable(patch_orca, clock):
    budget = probes.Budget(clock=clock)
    clock.advance(85)  # 5 s left, so the call's timeout is cut below 10 s
    patch_orca.respond(PS, kind="unavailable", reason="timeout after 5 s")

    result = probes._call(budget, *PS)

    assert (result.kind, result.reason) == (
        "call_failed",
        "unscanned: time budget reached (90 s)",
    )
    assert patch_orca.calls[0]["timeout"] == 5.0


def test_a_timeout_that_was_not_cut_is_unavailable(patch_orca, clock):
    patch_orca.respond(PS, kind="unavailable", reason="timeout after 10 s")

    result = probes._call(probes.Budget(clock=clock), *PS)

    assert (result.kind, result.reason) == ("unavailable", "timeout after 10 s")


def test_with_20_s_left_every_orca_timeout_is_at_most_20_s(
    sweep_root, patch_orca, patch_git, clock, monkeypatch
):
    _stock_run(patch_orca, RUN1, _rows([did(1), did(2)]))
    _stock_ps(patch_orca)
    # The first call uses 70 s of the 90 s, leaving 20 s.
    _spend(
        monkeypatch,
        patch_orca,
        clock,
        lambda timeout, args: 70.0 if len(patch_orca.calls) == 1 else 0.0,
    )

    _collect(sweep_root, clock, per_call_s=30.0)

    timeouts = [c["timeout"] for c in patch_orca.calls]
    assert timeouts[0] == 30.0
    assert all(t <= 20.0 for t in timeouts[1:])
    assert timeouts[1] == 20.0


def test_60_rows_give_60_worker_shows_and_bound_reached_0(
    sweep_root, patch_orca, patch_git, clock
):
    # Issue 766: the show allowance is sized from the workers, not fixed at 50.
    ids = [did(i) for i in range(60)]
    _stock_run(patch_orca, RUN1, _rows(ids))
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock)

    shows = [c["args"] for c in patch_orca.calls if c["args"][1] == "worker-show"]
    assert len(shows) == 60
    assert len(inp.orca_rows) == 60
    assert not [s for s in inp.sources if s.unscanned and "show cap" in s.unscanned]
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
    assert result.summary["bound_reached"] == 0


def test_an_explicit_show_cap_of_50_still_cuts_60_rows_to_50_shows(
    sweep_root, patch_orca, patch_git, clock
):
    ids = [did(i) for i in range(60)]
    _stock_run(patch_orca, RUN1, _rows(ids))
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock, shows=50)

    shows = [c["args"] for c in patch_orca.calls if c["args"][1] == "worker-show"]
    assert len(shows) == 50
    assert len(inp.orca_rows) == 60  # a row the cap cut keeps its identity
    cut = [s for s in inp.sources if s.unscanned == "show cap reached (50)"]
    assert len(cut) == 10
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
    assert result.summary["bound_reached"] == 10


def test_50_rows_give_50_worker_show_and_bound_reached_0(
    sweep_root, patch_orca, patch_git, clock
):
    ids = [did(i) for i in range(50)]
    _stock_run(patch_orca, RUN1, _rows(ids))
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock)

    shows = [c["args"] for c in patch_orca.calls if c["args"][1] == "worker-show"]
    assert len(shows) == 50
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
    assert result.summary["bound_reached"] == 0


def test_two_runs_of_40_rows_get_40_shows_each(
    sweep_root, patch_orca, patch_git, clock
):
    first = [did(i) for i in range(40)]
    second = [did(0x100 + i) for i in range(40)]
    _stock_run(patch_orca, RUN1, _rows(first))
    _stock_run(patch_orca, RUN2, _rows(second))
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock, (RUN1, RUN2))

    shown = [c["args"][3] for c in patch_orca.calls if c["args"][1] == "worker-show"]
    assert len([d for d in shown if d in first]) == 40
    assert len([d for d in shown if d in second]) == 40
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1, RUN2)))
    assert result.summary["bound_reached"] == 0


def test_two_runs_of_40_rows_get_25_shows_each_under_an_explicit_cap(
    sweep_root, patch_orca, patch_git, clock
):
    first = [did(i) for i in range(40)]
    second = [did(0x100 + i) for i in range(40)]
    _stock_run(patch_orca, RUN1, _rows(first))
    _stock_run(patch_orca, RUN2, _rows(second))
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock, (RUN1, RUN2), shows=50)

    shown = [c["args"][3] for c in patch_orca.calls if c["args"][1] == "worker-show"]
    assert len([d for d in shown if d in first]) == 25
    assert len([d for d in shown if d in second]) == 25
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1, RUN2)))
    assert result.summary["bound_reached"] == 30


@pytest.mark.parametrize("count", [101, 250])
def test_large_runs_get_one_worker_show_per_worker(
    sweep_root, patch_orca, patch_git, clock, count
):
    # Issue 766: with the pages followed, every worker of a 101 or 250 worker Run is shown.
    ids = [did(i) for i in range(count)]
    _stock_paged(patch_orca, RUN1, ids)
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock)

    shown = sorted(
        c["args"][3] for c in patch_orca.calls if c["args"][1] == "worker-show"
    )
    assert shown == sorted(ids)  # one show each, none twice
    assert len(inp.orca_rows) == count
    assert not [
        s for s in inp.sources if s.name.startswith("orca worker-show") and s.unscanned
    ]
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
    assert result.summary["bound_reached"] == 0


def test_sequential_and_parallel_shows_give_equal_rows(
    sweep_root, patch_orca, patch_git, clock, monkeypatch
):
    ids = [did(i) for i in range(101)]
    _stock_paged(patch_orca, RUN1, ids)
    _stock_ps(patch_orca)
    for i, dispatch in enumerate(ids):
        if i % 7 == 0:  # a failed show keeps its source row and its identity
            patch_orca.respond(
                ws(dispatch), kind="call_failed", reason="orca call failed (exit 1)"
            )
        elif i % 5 == 0:
            patch_orca.respond(
                ws(dispatch), _show_result(dispatch, RUN1, status="failed")
            )

    results = {}
    for threads in (1, 5):
        monkeypatch.setattr(probes, "SHOW_THREADS", threads)
        patch_orca.calls.clear()
        results[threads] = _collect(sweep_root, clock)

    one, many = results[1], results[5]
    assert one.orca_rows == many.orca_rows
    assert one.sources == many.sources  # same rows in the same order
    assert len(one.orca_rows) == 101
    assert any(s.unscanned == "orca call failed (exit 1)" for s in many.sources)


def test_worker_shows_run_in_parallel_and_the_budget_counts_stay_exact(
    sweep_root, patch_orca, patch_git, clock, monkeypatch
):
    import threading

    ids = [did(i) for i in range(20)]
    _stock_paged(patch_orca, RUN1, ids)
    _stock_ps(patch_orca)
    barrier = threading.Barrier(5, timeout=10)
    real = patch_orca

    def waiting(*args, timeout):
        if args[1] == "worker-show":
            barrier.wait()  # five shows must be in flight at once, or this breaks
        return real(*args, timeout=timeout)

    monkeypatch.setattr(probes, "_orca", waiting)
    monkeypatch.setattr(probes, "SHOW_THREADS", 5)
    budget = probes.Budget(clock=clock)

    inp = probes.collect(
        _ctx(sweep_root.root, (RUN1,)), (RUN1,), sweep_root.root, budget
    )

    shows = [c["args"] for c in patch_orca.calls if c["args"][1] == "worker-show"]
    assert len(shows) == 20 and len({a[3] for a in shows}) == 20
    assert budget.orca_calls == len(patch_orca.calls)  # no lost update under threads
    assert len(inp.orca_rows) == 20
    assert not [
        s for s in inp.sources if s.name.startswith("orca worker-show") and s.unscanned
    ]


def test_shows_the_time_budget_cuts_are_reported_unscanned_with_the_existing_reason(
    sweep_root, patch_orca, patch_git, clock, monkeypatch
):
    ids = [did(i) for i in range(30)]
    _stock_paged(patch_orca, RUN1, ids)
    _stock_ps(patch_orca)
    # Three list calls take 1 s each; then every show takes 40 s of the 90 s: 2 shows fit.
    _spend(
        monkeypatch,
        patch_orca,
        clock,
        lambda timeout, args: 40.0 if args[1] == "worker-show" else 1.0,
    )
    monkeypatch.setattr(probes, "SHOW_THREADS", 1)  # the fake clock is not thread safe

    inp = _collect(sweep_root, clock)

    read = [
        s
        for s in inp.sources
        if s.name.startswith("orca worker-show") and not s.unscanned
    ]
    cut = [
        s
        for s in inp.sources
        if s.name.startswith("orca worker-show")
        and s.unscanned == "time budget reached (90 s)"
    ]
    assert len(read) + len(cut) == 30 and len(read) >= 1 and len(cut) >= 1
    assert len(inp.orca_rows) == 30  # a row the time budget cut keeps its identity
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
    assert result.summary["bound_reached"] == len(cut)


def test_an_outage_seen_by_a_show_stops_the_shows_that_have_not_started(
    sweep_root, patch_orca, patch_git, clock, monkeypatch
):
    ids = [did(i) for i in range(10)]
    _stock_paged(patch_orca, RUN1, ids)
    _stock_ps(patch_orca)
    patch_orca.respond(ws(ids[2]), kind="unavailable", reason="runtime_unavailable")
    monkeypatch.setattr(probes, "SHOW_THREADS", 1)

    inp = _collect(sweep_root, clock)

    by_name = {s.name: s for s in inp.sources}
    assert by_name[f"orca worker-show {ids[1]}"].unscanned is None
    assert by_name[f"orca worker-show {ids[2]}"].unscanned == "runtime_unavailable"
    for later in ids[3:]:
        assert by_name[f"orca worker-show {later}"].unscanned == "orca unavailable"
    assert inp.orca_available is False


def test_full_timeout_fakes_finish_under_120_s_and_still_render(
    sweep_root, patch_orca, patch_git, clock, monkeypatch
):
    runs = (RUN1, RUN2, RUN3)
    for n, run in enumerate(runs, start=1):
        _stock_run(patch_orca, run, _rows([did(10 * n), did(10 * n + 1)]))
    _stock_ps(patch_orca)
    start = clock.now
    _spend(
        monkeypatch, patch_orca, clock, lambda timeout, args: timeout
    )  # every call takes its full timeout

    inp = _collect(sweep_root, clock, runs)

    elapsed = clock.now - start
    assert elapsed == 90.0
    assert (
        len(patch_orca.calls) == 9
    )  # nine list calls use the 90 s; nothing starts after
    assert inp.orca_available is True  # a budget cut is never an outage
    rows = {s.name: s for s in inp.sources}
    assert rows[f"orca worker-show {did(10)}"].unscanned == "time budget reached (90 s)"
    assert (
        rows[f"git status {sweep_root.root.resolve()}"].unscanned
        == "time budget reached (90 s)"
    )
    assert len(inp.orca_rows) == 6  # every row keeps its identity
    ctx = _ctx(sweep_root.root, runs)
    text = report.render(
        classify_all(inp, ctx), ctx
    )  # the sweep still renders its report (publication is not exercised here)
    assert "time budget reached" in text


def test_every_call_timing_out_still_collects_and_renders(sweep_root, fake_run, clock):
    def hang(argv, kwargs):
        clock.advance(kwargs["timeout"])  # the call uses its whole timeout
        raise subprocess.TimeoutExpired(argv, kwargs["timeout"])

    fake_run.default = hang
    fake_run.git = hang
    start = clock.now

    inp = _collect(sweep_root, clock)

    assert clock.now - start < 120
    assert inp.orca_available is False
    assert fake_run.orca_argv == [
        wl(RUN1)
    ]  # a timeout on call one is unavailable and stops Orca reads
    ctx = _ctx(sweep_root.root)
    assert report.render(classify_all(inp, ctx), ctx)


# ===========================================================================================
# FR-010 inputs: the collect source rows and truncated
# ===========================================================================================


def test_collect_worker_list_source_rows_and_truncated(
    sweep_root, patch_orca, patch_git, clock, monkeypatch
):
    # The row names start with the literal word ``orca``, not ``$ORCA_CLI_COMMAND``.
    monkeypatch.setenv("ORCA_CLI_COMMAND", "/opt/custom/orca-x")

    # R1 worker-list ok, R2 worker-list call_failed (it is not Orca call one).
    _stock_run(patch_orca, RUN1, [])
    _stock_run(patch_orca, RUN2, [])
    patch_orca.respond(wl(RUN2), kind="call_failed", reason="orca call failed (exit 1)")
    _stock_ps(patch_orca)
    inp = _collect(sweep_root, clock, (RUN1, RUN2))
    rows = {s.name: s for s in inp.sources}
    names = [s.name for s in inp.sources if s.name.startswith("orca worker-list")]
    assert names == [f"orca worker-list {RUN1}", f"orca worker-list {RUN2}"]
    assert rows[f"orca worker-list {RUN1}"].unscanned is None
    assert rows[f"orca worker-list {RUN2}"].unscanned == "orca call failed (exit 1)"
    assert inp.orca_available is True

    # A failed ``task-list --run R2`` marks ``orca task-list R2`` and not its worker-list row.
    patch_orca.calls.clear()
    _stock_run(patch_orca, RUN2, [])
    patch_orca.respond(
        tl_all(RUN2), kind="call_failed", reason="orca call failed (exit 1)"
    )
    inp = _collect(sweep_root, clock, (RUN1, RUN2))
    rows = {s.name: s for s in inp.sources}
    assert rows[f"orca task-list {RUN2}"].unscanned == "orca call failed (exit 1)"
    assert rows[f"orca worker-list {RUN2}"].unscanned is None
    assert rows[f"orca task-list {RUN1}"].unscanned is None

    # Issue 766: a full page is complete when the page says there is no more and its total
    # agrees (hasMore is followed, not guessed from the row count); a total above the rows
    # read is an unread worker and sets truncated with its own source row.
    for count, total, expected in (
        (100, 100, False),
        (99, 99, False),
        (100, 101, True),
    ):
        patch_orca.calls.clear()
        rows = _rows([did(i) for i in range(count)])
        _stock_run(patch_orca, RUN1, rows)
        patch_orca.respond(
            wl(RUN1),
            {
                "workers": rows,
                "page": {"limit": 100, "total": total, "hasMore": False},
            },
        )
        inp = _collect(sweep_root, clock)
        assert inp.truncated is expected, (count, total)
        gaps = [s for s in inp.sources if s.name == f"orca worker-list {RUN1} rows"]
        assert [g.unscanned for g in gaps] == (
            [f"{count} of {total} workers read"] if expected else []
        )


def test_worker_page_with_a_malformed_entry_is_reported_and_sets_truncated(
    sweep_root, patch_orca, patch_git, clock
):
    # Issue 547 (review thread on PR 539), revised for issue 766: a non-object entry is a
    # worker that could not be read; dropping it must not look like a complete list.
    good = _rows([did(i) for i in range(99)])
    _stock_run(patch_orca, RUN1, good)
    patch_orca.respond(
        wl(RUN1),
        {"workers": [*good, "not-an-object"], "page": {"limit": 100, "hasMore": False}},
    )

    inp = _collect(sweep_root, clock)

    assert inp.truncated is True
    row = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} rows")
    assert row.unscanned == "worker entries that were not objects were dropped: 1"


# --- Worker-list paging (issue 766, owner ruling 2026-11-28) -----------------------------


def wl_page(run: str, cursor: str, limit: str = "100") -> tuple[str, ...]:
    return (*wl(run), "--limit", limit, "--cursor", cursor)


def _stock_paged(orca, run: str, ids, *, size: int = 100, total: int | None = None):
    """Canned multi-page ``worker-list``: page k holds ``size`` rows and points to ``c<k+1>``."""
    rows = _rows(ids)
    chunks = [rows[i : i + size] for i in range(0, len(rows), size)] or [[]]
    count = len(rows) if total is None else total
    for k, chunk in enumerate(chunks):
        more = k + 1 < len(chunks)
        page: dict = {"limit": 100, "total": count, "hasMore": more}
        if more:
            page["nextCursor"] = f"c{k + 1}"
        orca.respond(
            wl(run) if k == 0 else wl_page(run, f"c{k}"),
            {"workers": chunk, "page": page},
        )
    orca.respond(tl_ready(run), {"tasks": []})
    orca.respond(tl_all(run), {"tasks": []})
    for row in rows:
        orca.respond(ws(row["dispatchId"]), _show_result(row["dispatchId"], run))
    return rows


def _list_calls(orca) -> list[tuple[str, ...]]:
    return [c["args"] for c in orca.calls if c["args"][1] == "worker-list"]


@pytest.mark.parametrize("count, pages", [(100, 1), (101, 2), (250, 3)])
def test_every_worker_page_is_followed_for_a_large_run(
    sweep_root, patch_orca, patch_git, clock, count, pages
):
    _stock_paged(patch_orca, RUN1, [did(i) for i in range(count)])
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock)

    assert len(inp.orca_rows) == count
    assert {o.dispatch for o in inp.orca_rows} == {did(i) for i in range(count)}
    assert inp.truncated is False
    calls = _list_calls(patch_orca)
    assert calls == [wl(RUN1)] + [wl_page(RUN1, f"c{k}") for k in range(1, pages)]
    read = [
        s.name for s in inp.sources if s.name.startswith(f"orca worker-list {RUN1}")
    ]
    assert read == [f"orca worker-list {RUN1}"] + [
        f"orca worker-list {RUN1} page {n}" for n in range(2, pages + 1)
    ]
    assert all(s.unscanned is None for s in inp.sources if s.name in read)


def test_several_runs_are_each_paged(sweep_root, patch_orca, patch_git, clock):
    first = [did(i) for i in range(150)]
    second = [did(0x1000 + i) for i in range(120)]
    _stock_paged(patch_orca, RUN1, first)
    _stock_paged(patch_orca, RUN2, second)
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock, (RUN1, RUN2))

    assert {o.dispatch for o in inp.orca_rows if o.run == RUN1} == set(first)
    assert {o.dispatch for o in inp.orca_rows if o.run == RUN2} == set(second)
    assert inp.truncated is False


def test_the_page_size_of_the_first_page_is_used_for_the_later_pages(
    sweep_root, patch_orca, patch_git, clock
):
    rows = _rows([did(i) for i in range(6)])
    _stock_run(patch_orca, RUN1, rows[:3])
    patch_orca.respond(
        wl(RUN1),
        {
            "workers": rows[:3],
            "page": {"limit": 50, "total": 6, "hasMore": True, "nextCursor": "c1"},
        },
    )
    patch_orca.respond(
        wl_page(RUN1, "c1", "50"),
        {"workers": rows[3:], "page": {"limit": 50, "total": 6, "hasMore": False}},
    )
    for row in rows:
        patch_orca.respond(ws(row["dispatchId"]), _show_result(row["dispatchId"]))

    inp = _collect(sweep_root, clock)

    assert len(inp.orca_rows) == 6 and inp.truncated is False
    assert _list_calls(patch_orca)[1] == wl_page(RUN1, "c1", "50")


def test_an_unusable_page_size_falls_back_to_100(
    sweep_root, patch_orca, patch_git, clock
):
    rows = _rows([did(i) for i in range(2)])
    _stock_run(patch_orca, RUN1, rows)
    patch_orca.respond(
        wl(RUN1),
        {
            "workers": rows[:1],
            "page": {"limit": 5000, "total": 2, "hasMore": True, "nextCursor": "c1"},
        },
    )
    patch_orca.respond(
        wl_page(RUN1, "c1"),
        {"workers": rows[1:], "page": {"limit": 100, "total": 2, "hasMore": False}},
    )

    inp = _collect(sweep_root, clock)

    assert len(inp.orca_rows) == 2 and inp.truncated is False


# --- Issue 1599: a concise worker-list reply has no ``page`` object -----------------------


def _live_list_page() -> dict:
    """The concise worker-list capture (3 rows, ``nextCursor``, no ``page``), every worktree moved
    under this test's worker folder so each row stays in the project scope."""
    result = _live("live-worker-list-concise.json")["result"]
    for row in result["workers"]:
        ident, path = row["workspace"].split("::", 1)
        row["workspace"] = f"{ident}::{_FIXTURE_W[0] / Path(path).name}"
    return result


def _stock_concise_pages(orca, second_cursor: str | None) -> list[str]:
    """Page 1 is the capture; page 2 holds two more rows and answers ``second_cursor``."""
    first = _live_list_page()
    cursor = first["nextCursor"]
    extra = [
        dict(first["workers"][-1], dispatchId=did(n), taskId=f"task_{n}")
        for n in (1, 2)
    ]
    second = {"workers": extra, "scope": first["scope"], "warnings": []}
    if second_cursor is not None:
        second["nextCursor"] = second_cursor
    ids = [w["dispatchId"] for w in (*first["workers"], *extra)]
    orca.respond(wl(RUN1), first)
    orca.respond(wl_page(RUN1, cursor), second)
    orca.respond(tl_ready(RUN1), {"tasks": []})
    orca.respond(tl_all(RUN1), {"tasks": []})
    for dispatch in ids:
        orca.respond(ws(dispatch), _show_result(dispatch, RUN1))
    _stock_ps(orca)
    return ids


def test_a_concise_worker_list_reply_is_followed_to_its_next_page(
    sweep_root, patch_orca, patch_git, clock
):
    # Orca 1.4.295 answered 100 of 128 Dispatches with ``result.nextCursor`` and no ``page``; the
    # sweep read that as one complete page and lost the other 28 without a trace.
    ids = _stock_concise_pages(patch_orca, None)
    cursor = _live_list_page()["nextCursor"]

    inp = _collect(sweep_root, clock)

    assert {o.dispatch for o in inp.orca_rows} == set(ids)
    assert _list_calls(patch_orca) == [wl(RUN1), wl_page(RUN1, cursor)]
    page_two = next(
        s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 2"
    )
    assert page_two.coverage == "read"
    assert not [
        s
        for s in inp.sources
        if s.name.startswith(f"orca worker-list {RUN1}") and s.unscanned
    ]
    assert inp.truncated is False


def test_a_concise_worker_list_page_that_repeats_the_cursor_ends_in_a_gap(
    sweep_root, patch_orca, patch_git, clock
):
    cursor = _live_list_page()["nextCursor"]
    _stock_concise_pages(patch_orca, cursor)

    inp = _collect(sweep_root, clock)

    assert inp.truncated is True
    gap = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 3")
    assert (gap.coverage, gap.unscanned) == ("unscanned", "page cursor repeated")
    assert len(inp.orca_rows) == 5  # both pages read stay


@pytest.mark.parametrize(
    "second, reason",
    [
        pytest.param(None, "page cursor missing", id="missing-cursor"),
        pytest.param("c1", "page cursor repeated", id="repeated-cursor"),
        pytest.param("-x", "page cursor refused", id="refused-cursor"),
        pytest.param("a" * 2049, "page cursor refused", id="oversized-cursor"),
    ],
)
def test_a_bad_cursor_ends_paging_with_a_reported_gap(
    sweep_root, patch_orca, patch_git, clock, second, reason
):
    # Page 2 must hand over a usable cursor; here it does not, or page 1 hands over a bad one.
    rows = _rows([did(i) for i in range(4)])
    _stock_run(patch_orca, RUN1, rows)
    bad_first = second if second in ("-x", "a" * 2049) else None
    first_page = {"limit": 100, "total": 4, "hasMore": True}
    if bad_first is not None:
        first_page["nextCursor"] = bad_first
    elif second is not None:
        first_page["nextCursor"] = "c1"
    patch_orca.respond(wl(RUN1), {"workers": rows[:2], "page": first_page})
    if second == "c1":
        patch_orca.respond(
            wl_page(RUN1, "c1"),
            {
                "workers": rows[2:3],
                "page": {"limit": 100, "total": 4, "hasMore": True, "nextCursor": "c1"},
            },
        )

    inp = _collect(sweep_root, clock)

    assert inp.truncated is True
    gap = [s for s in inp.sources if s.unscanned == reason]
    assert len(gap) == 1 and gap[0].coverage == "unscanned"
    assert gap[0].name.startswith(f"orca worker-list {RUN1} page ")
    assert inp.orca_available is True
    assert len(inp.orca_rows) == (3 if second == "c1" else 2)  # the pages read stay
    # a refused cursor never reaches a process: no call carries it
    assert all(second not in args for args in _list_calls(patch_orca) if second == "-x")


def test_a_failed_page_call_is_a_gap_not_a_silent_drop(
    sweep_root, patch_orca, patch_git, clock
):
    rows = _stock_paged(patch_orca, RUN1, [did(i) for i in range(150)])
    patch_orca.respond(
        wl_page(RUN1, "c1"), kind="call_failed", reason="orca call failed (exit 1)"
    )

    inp = _collect(sweep_root, clock)

    assert inp.truncated is True
    assert len(inp.orca_rows) == 100  # page one stays; page two was not read
    gap = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 2")
    assert (gap.coverage, gap.unscanned) == ("unscanned", "orca call failed (exit 1)")
    assert inp.orca_available is True
    assert len(rows) == 150


def test_an_outage_on_a_later_page_marks_orca_unavailable(
    sweep_root, patch_orca, patch_git, clock
):
    _stock_paged(patch_orca, RUN1, [did(i) for i in range(150)])
    patch_orca.respond(
        wl_page(RUN1, "c1"), kind="unavailable", reason="runtime_unavailable"
    )

    inp = _collect(sweep_root, clock)

    assert inp.orca_available is False and inp.truncated is True
    gap = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 2")
    assert gap.unscanned == "runtime_unavailable"


def test_the_page_cap_stops_paging_and_reports_the_rest(
    sweep_root, patch_orca, patch_git, clock
):
    # 60 pages of one row each: pages 1 to 50 are read, page 51 is the reported gap.
    _stock_paged(patch_orca, RUN1, [did(i) for i in range(60)], size=1)

    inp = _collect(sweep_root, clock)

    assert len(inp.orca_rows) == probes.WORKER_LIST_MAX_PAGES == 50
    assert inp.truncated is True
    assert len(_list_calls(patch_orca)) == 50
    gap = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 51")
    assert gap.unscanned == "more than 50 pages"


def test_a_worker_repeated_on_two_pages_is_one_row_after_classification(
    sweep_root, patch_orca, patch_git, clock
):
    rows = _rows([did(i) for i in range(3)])
    _stock_run(patch_orca, RUN1, rows)
    patch_orca.respond(
        wl(RUN1),
        {
            "workers": rows[:2],
            "page": {"limit": 100, "total": 3, "hasMore": True, "nextCursor": "c1"},
        },
    )
    patch_orca.respond(
        wl_page(RUN1, "c1"),
        {
            "workers": rows[1:],  # rows[1] repeats, unchanged
            "page": {"limit": 100, "total": 3, "hasMore": False},
        },
    )

    inp = _collect(sweep_root, clock)

    shows = [c["args"][3] for c in patch_orca.calls if c["args"][1] == "worker-show"]
    assert sorted(shows) == sorted({did(0), did(1), did(2)})  # one show per worker
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
    ids = [c.row.row_id for c in result.rows if c.row.row_id.startswith("orca:")]
    assert sorted(ids) == [f"orca:{did(i)}" for i in range(3)]
    assert all(
        "conflict: duplicate Dispatch rows disagree" not in c.classification.notes
        for c in result.rows
    )


def test_overlapping_pages_cannot_hide_an_unread_worker_behind_the_total(
    sweep_root, patch_orca, patch_git, clock
):
    # Review finding on PR 937: page 2 repeats worker 1, so four rows were read for a total
    # of 4 but only three distinct workers; the fourth is unread and must be reported.
    rows = _rows([did(i) for i in range(3)])
    _stock_run(patch_orca, RUN1, rows)
    patch_orca.respond(
        wl(RUN1),
        {
            "workers": rows[:2],
            "page": {"limit": 100, "total": 4, "hasMore": True, "nextCursor": "c1"},
        },
    )
    patch_orca.respond(
        wl_page(RUN1, "c1"),
        {
            "workers": rows[1:],  # rows[1] repeats
            "page": {"limit": 100, "total": 4, "hasMore": False},
        },
    )

    inp = _collect(sweep_root, clock)

    assert inp.truncated is True
    gap = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} rows")
    assert (gap.coverage, gap.unscanned) == ("unscanned", "3 of 4 workers read")


def test_rows_without_a_usable_dispatch_id_each_count_as_one_worker():
    rows = [{"dispatchId": "a"}, {"dispatchId": "a"}, {}, {"dispatchId": ""}, {"x": 1}]
    assert probes._distinct_workers(rows) == 4  # "a" once, three rows without an id


def test_a_timeout_budget_spent_before_a_later_page_is_a_gap(
    sweep_root, patch_orca, patch_git, clock, monkeypatch
):
    _stock_paged(patch_orca, RUN1, [did(i) for i in range(150)])
    _spend(
        monkeypatch,
        patch_orca,
        clock,
        lambda timeout, args: 89.5 if len(patch_orca.calls) == 1 else 0.0,
    )

    inp = _collect(sweep_root, clock)

    assert inp.truncated is True and inp.orca_available is True
    assert len(inp.orca_rows) == 100
    gap = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 2")
    assert gap.unscanned == "time budget reached (90 s)"
    assert [c["args"] for c in patch_orca.calls if c["args"][1] == "worker-list"] == [
        wl(RUN1)
    ]  # the later page was never started


def test_collect_worker_list_source_rows_budget_spent_before_r2(
    sweep_root, patch_orca, patch_git, clock, monkeypatch
):
    _stock_run(patch_orca, RUN1, [])
    _stock_run(patch_orca, RUN2, [])
    _stock_ps(patch_orca)
    # The last R1 call (``task-list --run R1``) uses the whole budget.
    _spend(
        monkeypatch,
        patch_orca,
        clock,
        lambda timeout, args: (
            90.0 if args[1] == "task-list" and "--ready" not in args else 0.0
        ),
    )

    inp = _collect(sweep_root, clock, (RUN1, RUN2))

    assert [c for c in patch_orca.calls if RUN2 in c["args"]] == []  # no argv for R2
    row = next(s for s in inp.sources if s.name == f"orca worker-list {RUN2}")
    assert row.coverage == "unscanned"
    assert f"unscanned: {row.unscanned}" == "unscanned: time budget reached (90 s)"
    assert inp.orca_available is True


@pytest.mark.parametrize("state", ["missing", "empty", "unreadable"])
def test_collect_worker_list_source_rows_orca_tabs(
    sweep_root, patch_orca, patch_git, clock, monkeypatch, state
):
    _stock_run(patch_orca, RUN1, [])
    _stock_ps(patch_orca)
    if state != "missing":
        sweep_root.tabs.mkdir(parents=True)
    if state == "unreadable":
        real_scandir = os.scandir

        def scandir(path="."):
            if str(path) == str(sweep_root.tabs):
                raise PermissionError(13, "Permission denied", str(path))
            return real_scandir(path)

        monkeypatch.setattr(probes.os, "scandir", scandir)

    inp = _collect(sweep_root, clock)

    row = next(s for s in inp.sources if s.name == "ccsession orca-tabs")
    if state == "unreadable":
        assert (row.coverage, row.unscanned) == (
            "unscanned",
            "tab map folder not readable",
        )
    else:  # a missing folder and an empty readable one are readable and empty
        assert (row.coverage, row.unscanned) == ("0 entries", None)


# ===========================================================================================
# FR-020: byte limits, the nine boundary fixtures
# ===========================================================================================

BOUNDARY = [
    pytest.param(-1, True, id="limit-minus-1"),
    pytest.param(0, True, id="at-the-limit"),
    pytest.param(1, False, id="limit-plus-1"),
]


def test_byte_limits_are_pinned():
    assert probes.CONTRACT_LIMIT == MIB
    assert probes.LEDGER_LIMIT == MIB
    assert probes.LEDGER_SPLIT == 512 * KIB
    assert probes.TRANSCRIPT_TAIL == 4 * MIB
    assert probes.TRANSCRIPT_CHUNK == MIB
    assert probes.TRANSCRIPT_SCAN_CAP == 32 * MIB
    assert probes.OUTPUT_LIMIT == 8 * MIB
    assert probes.GIT_LARGE_LIMIT == 64 * MIB
    assert probes.ATTR_BATCH_BYTES == MIB
    assert probes.ATTR_BATCH_PATHS == 20_000
    assert probes.WORKER_LIST_PAGE == 100


def _contract_bytes(size: int) -> bytes:
    head = b'worker_contract_version: "1"\nworker_status: "succeeded"\n'
    data = head + b"#" * (size - len(head) - 1) + b"\n"
    assert len(data) == size
    return data


@pytest.mark.parametrize(("delta", "readable"), BOUNDARY)
def test_contract_size_boundary(sweep_root, delta, readable):
    path = sweep_root.contract(text=_contract_bytes(MIB + delta))

    record = probes.read_contract(path, sweep_root.root)

    if readable:
        assert record is not None
        assert record.worker_status == "succeeded"
    else:
        assert record is None  # the limit is hit only when the size is over it


def _ledger_bytes(size: int, final: str) -> bytes:
    line = b"FINAL: all tasks complete\n"
    filler = b"x" * (size - len(line) - 1) + b"\n"
    data = line + filler if final == "start" else filler + line
    assert len(data) == size
    return data


@pytest.mark.parametrize(("delta", "found"), BOUNDARY)
def test_ledger_size_boundary(sweep_root, delta, found):
    # FINAL sits at the very start: found while the whole file is read, lost once only the
    # tail is searched (size over the limit).
    folder = sweep_root.package("pkg", ledger=_ledger_bytes(MIB + delta, "start"))

    assert probes.read_ledger(folder / "progress.md", sweep_root.root) is found


def test_ledger_over_the_limit_is_read_as_head_and_tail(sweep_root):
    folder = sweep_root.package("pkg", ledger=_ledger_bytes(MIB + 1, "end"))

    assert probes.read_ledger(folder / "progress.md", sweep_root.root) is True
    (record,) = probes.read_packages(sweep_root.root)
    assert record.has_final_line is True


def test_ledger_tail_drops_a_first_line_that_the_cut_split(sweep_root):
    size = MIB + 1
    cut = (
        size - 512 * KIB
    )  # the tail starts exactly at "FINAL: x", the end of a longer line
    head = b"a" * cut + b"FINAL: x\n"
    data = head + b"b" * (size - len(head) - 1) + b"\n"
    assert len(data) == size
    folder = sweep_root.package("pkg", ledger=data)

    assert probes.read_ledger(folder / "progress.md", sweep_root.root) is False


def test_a_contract_over_1_mib_is_unscanned_with_a_reason(
    sweep_root, patch_orca, patch_git, clock
):
    path = sweep_root.contract(text=_contract_bytes(MIB + 1))
    _stock_contract_run(patch_orca, path)

    inp = _collect(sweep_root, clock)

    row = next(s for s in inp.sources if s.name == f"contract {did(1)}")
    assert (row.coverage, row.unscanned) == ("unscanned", "over 1 MiB")
    assert inp.contracts == ()


def test_contract_mtime_and_source_age_come_from_the_file_time(
    sweep_root, patch_orca, patch_git, clock, monkeypatch
):
    # TST-F5 (SP-15): the Waiting (a) Age is computed from ``ContractRecord.mtime``, so the
    # file time read from disk and the age of the ``contract <dispatch>`` source row are
    # asserted from a real file whose time is set to exactly one hour before ``now``.
    path = sweep_root.contract()
    stamp = (NOW - timedelta(hours=1)).timestamp()
    os.utime(path, (stamp, stamp))
    monkeypatch.setattr(probes, "_utcnow", lambda: NOW)  # ``collect`` reads this clock
    _stock_contract_run(patch_orca, path)

    record = probes.read_contract(path, sweep_root.root)
    inp = _collect(sweep_root, clock)

    assert record is not None
    assert record.mtime == NOW - timedelta(hours=1)
    assert record.mtime.tzinfo is not None
    row = next(s for s in inp.sources if s.name == f"contract {did(1)}")
    assert (row.coverage, row.age_seconds) == ("read", 3600)
    (collected,) = inp.contracts
    assert collected.mtime == NOW - timedelta(hours=1)


def _record(ts: str, session: str = "s1", pad: int = 0) -> bytes:
    fields = {"type": "user", "timestamp": ts, "sessionId": session, "pad": "x" * pad}
    return (json.dumps(fields) + "\n").encode("utf-8")


def _transcript_bytes(size: int) -> bytes:
    """A transcript of exactly ``size`` bytes: record A at 07:00:00Z, then B at 08:00:00Z."""
    first = _record("2026-11-08T07:00:00Z")
    last = _record("2026-11-08T08:00:00Z")
    data = first + _record("2026-11-08T08:00:00Z", pad=size - len(first) - len(last))
    assert len(data) == size
    return data


@pytest.fixture
def cap_at_the_tail(monkeypatch):
    """Stop the backward read where the old 4 MiB window stopped, so a long file is still cut."""
    monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", probes.TRANSCRIPT_TAIL)


@pytest.mark.parametrize(("delta", "complete"), BOUNDARY)
def test_transcript_tail_boundary(sweep_root, cap_at_the_tail, delta, complete):
    path = sweep_root.transcript(raw=_transcript_bytes(probes.TRANSCRIPT_TAIL + delta))

    tail = probes.read_transcript_tail(path)

    assert tail.readable is True
    assert tail.tail_complete is complete
    assert tail.last_record_ts == datetime(2026, 11, 8, 8, 0, 0, tzinfo=UTC)
    expected_first = (
        7 if complete else 8
    )  # over the limit the first partial record is dropped
    assert tail.first_record_ts == datetime(
        2026, 11, 8, expected_first, 0, 0, tzinfo=UTC
    )


def test_a_file_just_over_the_tail_is_read_back_to_byte_0_within_the_cap(sweep_root):
    path = sweep_root.transcript(raw=_transcript_bytes(probes.TRANSCRIPT_TAIL + 1))

    tail = probes.read_transcript_tail(path)

    assert (
        tail.tail_complete is True
    )  # byte 0 was reached, so the first record is whole
    assert tail.first_record_ts == datetime(2026, 11, 8, 7, 0, 0, tzinfo=UTC)
    assert tail.start_ts is None


def _orca_stdout(size: int) -> tuple[bytes, bytes]:
    """A valid ok reply padded so that stdout plus a 10-byte stderr total ``size`` bytes."""
    body = _envelope({"worktrees": []})
    err = b"0123456789"
    return body + b" " * (size - len(err) - len(body)), err


@pytest.mark.parametrize(("delta", "ok"), BOUNDARY)
def test_subprocess_output_boundary_for_orca(fake_run, delta, ok):
    out, err = _orca_stdout(8 * MIB + delta)
    fake_run.reply(*PS, out=out, err=err)

    result = probes._orca(*PS, timeout=5.0)

    if ok:
        assert (result.kind, result.data) == ("ok", {"worktrees": []})
    else:
        assert (result.kind, result.data, result.reason) == (
            "call_failed",
            None,
            "output over 8 MiB",
        )


@pytest.mark.parametrize(("delta", "ok"), BOUNDARY)
def test_subprocess_output_boundary_for_git(fake_run, delta, ok):
    size = 8 * MIB + delta
    fake_run.git = (0, b"x" * (size - 10), b"0123456789")

    if ok:
        assert (
            len(probes._git(Path("/work/tree-a"), *GIT_STATUS, timeout=5.0))
            == size - 10
        )
    else:
        with pytest.raises(probes.GitCallFailed) as exc:
            probes._git(Path("/work/tree-a"), *GIT_STATUS, timeout=5.0)
        assert str(exc.value) == f"output over {8 * MIB} bytes"


@pytest.mark.parametrize(("delta", "ok"), BOUNDARY)
def test_subprocess_output_boundary_for_git_with_the_large_limit(fake_run, delta, ok):
    size = probes.GIT_LARGE_LIMIT + delta
    fake_run.git = (0, b"x" * (size - 10), b"0123456789")

    if ok:
        out = probes._git(
            Path("/work/tree-a"), *GIT_STATUS, timeout=5.0, limit=probes.GIT_LARGE_LIMIT
        )
        assert len(out) == size - 10
    else:
        with pytest.raises(probes.GitCallFailed) as exc:
            probes._git(
                Path("/work/tree-a"),
                *GIT_STATUS,
                timeout=5.0,
                limit=probes.GIT_LARGE_LIMIT,
            )
        assert str(exc.value) == f"output over {64 * MIB} bytes"


# ===========================================================================================
# SPEC section 11 failure modes (DESIGN 7.2 observation rules)
# ===========================================================================================


def _stock_contract_run(orca, contract: Path, run: str = RUN1) -> None:
    """One worker whose Task spec names ``contract``; its text is how collect finds the file."""
    _stock_run(
        orca,
        run,
        _rows([did(1)]),
        tasks=[{"id": "task_0", "spec": f"Write the contract to {contract}"}],
    )
    _stock_ps(orca)


@pytest.mark.parametrize("how", ["stat-fails", "git-fails"])
def test_worktree_removed_between_the_seams_is_unscanned_and_the_others_continue(
    sweep_root, patch_orca, patch_git, clock, monkeypatch, how
):
    gone = sweep_root.worktree("gone")
    keep = sweep_root.worktree("keep")
    _stock_run(patch_orca, RUN1, [])
    _stock_ps(patch_orca, [gone, keep])
    fake = patch_orca

    def removed_after_ps(*args, timeout):
        result = fake(*args, timeout=timeout)
        if args == PS and how == "stat-fails":
            shutil.rmtree(gone)  # gone after Orca named it, before git or stat reads it
        return result

    monkeypatch.setattr(probes, "_orca", removed_after_ps)
    if how == "git-fails":
        patch_git.respond(
            gone.resolve(), probes.GitCallFailed("git exited 128: not a repository")
        )

    inp = _collect(sweep_root, clock)

    rows = {s.name: s for s in inp.sources}
    gone_row = rows[f"git status {gone.resolve()}"]
    assert (gone_row.coverage, gone_row.unscanned) == (
        "unscanned",
        "worktree not readable",
    )
    for ok_path in (keep.resolve(), sweep_root.root.resolve()):
        assert rows[f"git status {ok_path}"].coverage == "read"
    states = {w.path: w for w in inp.worktrees}
    assert states[str(gone.resolve())].status_read is False
    assert states[str(keep.resolve())].status_read is True


def test_list_and_show_disagree_and_the_show_value_is_used():
    list_row = {
        "dispatchId": DISPATCH,
        "dispatchStatus": "dispatched",
        "terminalState": "live",
        "projection": {
            "parent": "ctx_aaaaaaaaaaaa",
            "resource": {"terminalState": "live"},
            "nextAction": {"kind": "wait"},
        },
    }
    show = {
        "dispatch": {"id": DISPATCH, "status": "completed"},
        "projection": {
            "parent": "ctx_bbbbbbbbbbbb",
            "resource": {"terminalState": "released"},
            "nextAction": {"kind": "none"},
        },
    }

    obs = probes.parse_worker_show(RUN, list_row, show)

    assert obs.status == "completed"
    assert obs.dispatch_status == "completed"
    assert obs.parent == "ctx_bbbbbbbbbbbb"
    assert obs.terminal_state == "released"
    assert obs.next_action == "none"


def test_a_list_row_with_no_show_keeps_the_show_only_fields_unknown():
    list_row = {"dispatchId": DISPATCH, "dispatchStatus": "dispatched"}

    obs = probes.parse_worker_show(RUN, list_row, None)

    assert obs.dispatch == DISPATCH
    assert obs.status is None and obs.dispatch_status is None
    assert obs.liveness_verdict is None
    assert obs.session_join is None
    assert obs.dispatch_started is None and obs.dispatch_ended is None
    assert obs.agent_wait_present is False


def test_a_captured_running_worker_reads_live_in_progress_and_a_null_agent_wait():
    result = _captured("captured-worker-show-running.json")["result"]

    obs = probes.parse_worker_show(RUN, {"dispatchId": "ctx_6c922cf310da"}, result)

    assert obs.liveness_verdict == "live"
    assert (
        obs.status == "dispatched"
    )  # dispatch.status; the word in_progress is outcome
    assert obs.outcome == "in_progress"
    assert obs.agent_wait_present is True
    assert obs.agent_wait is None
    assert obs.agent_wait_since is None


def test_a_captured_finished_worker_has_no_agent_wait_key():
    result = _captured("captured-worker-show-1.json")["result"]

    obs = probes.parse_worker_show(RUN, {"dispatchId": DISPATCH}, result)

    assert obs.agent_wait_present is False and obs.agent_wait is None


def test_agent_wait_is_read_from_observation_then_terminal():
    base = {"dispatch": {"id": DISPATCH}}
    from_terminal = {**base, "terminal": {"agentWait": None}}
    both = {
        **base,
        "observation": {"agentWait": "obs-value"},
        "terminal": {"agentWait": "term-value"},
    }
    # An observation block without the key falls through to the terminal block.
    fall_through = {
        **base,
        "observation": {"status": "live"},
        "terminal": {"agentWait": None},
    }

    for show, present, value in (
        (from_terminal, True, None),
        (both, True, "obs-value"),  # observation wins
        (fall_through, True, None),
        (base, False, None),  # neither block has the key
        ({**base, "observation": [], "terminal": "x"}, False, None),  # wrong shapes
        ({**base, "projection": {"agentWait": "x"}, "agentWait": "x"}, False, None),
    ):
        obs = probes.parse_worker_show(RUN, {"dispatchId": DISPATCH}, show)
        assert (obs.agent_wait_present, obs.agent_wait) == (present, value), show
        assert obs.agent_wait_since is None  # no captured field names a wait time


def test_a_null_observation_agent_wait_wins_over_a_non_null_terminal_one():
    # A live worker: the observation says "not waiting" (present, null), so the terminal
    # block's stale non-null value must not be read as a wait.
    result = _captured("captured-worker-show-running.json")["result"]
    show = {
        **result,
        "observation": {**result["observation"], "agentWait": None},
        "terminal": {**result.get("terminal", {}), "agentWait": "term-value"},
    }

    obs = probes.parse_worker_show(RUN, {"dispatchId": "ctx_6c922cf310da"}, show)

    assert obs.agent_wait_present is True
    assert obs.agent_wait is None


def test_a_non_null_agent_wait_is_kept_as_found():
    # What a waiting worker really shows was never captured (UNVERIFIED): this dict is a
    # made-up stand-in that only proves the value is passed through, not its meaning.
    wait = {"since": "2026-11-08T10:00:00Z", "kind": "question"}
    show = {"dispatch": {"id": DISPATCH}, "observation": {"agentWait": wait}}

    obs = probes.parse_worker_show(RUN, {"dispatchId": DISPATCH}, show)

    assert obs.agent_wait == wait and obs.agent_wait_present is True


def test_one_missing_and_one_extra_worker_show_key_raise_nothing():
    list_row = {"dispatchId": DISPATCH}
    result = _captured("captured-worker-show-1.json")["result"]
    base = probes.parse_worker_show(RUN, list_row, result)
    assert base.liveness_verdict == "exited"

    missing = json.loads(json.dumps(result))
    del missing["projection"]["liveness"]  # one missing key
    obs = probes.parse_worker_show(RUN, list_row, missing)
    assert obs.liveness_verdict is None
    assert obs == replace(
        base, liveness_verdict=None
    )  # every other field is read as before

    extra = json.loads(json.dumps(result))
    extra["brandNewKey"] = {"anything": [1, 2]}  # one extra key
    extra["dispatch"]["brandNewField"] = "x"
    assert probes.parse_worker_show(RUN, list_row, extra) == base


@pytest.mark.parametrize(
    "show", [{}, [], "text", 5, {"dispatch": "x"}, {"projection": []}]
)
def test_a_show_of_the_wrong_shape_raises_nothing(show):
    obs = probes.parse_worker_show(RUN, {"dispatchId": DISPATCH}, show)

    assert obs.dispatch == DISPATCH
    assert obs.status is None


def test_relative_report_dir_resolves_against_the_worker_worktree():
    # The WC-16 worked example names a relative folder.
    text = "run it with --report-dir .dev/tdd/auth-1/ and report back"
    named = probes.OrcaObservation(
        run=RUN1, dispatch=did(1), worktree_path="/w1", task_spec_text=text
    )
    assert probes._contract_candidates(named) == (
        Path("/w1/.dev/tdd/auth-1/return-contract.yaml"),
    )
    # With no worktree path a relative folder names nothing.
    unplaced = probes.OrcaObservation(run=RUN1, dispatch=did(1), task_spec_text=text)
    assert probes._contract_candidates(unplaced) == ()
    # An absolute folder is read as before.
    absolute = probes.OrcaObservation(
        run=RUN1,
        dispatch=did(1),
        worktree_path="/w1",
        task_spec_text="--report-dir /r/x/",
    )
    assert probes._contract_candidates(absolute) == (Path("/r/x/return-contract.yaml"),)


@pytest.mark.parametrize(
    "text, folder",
    [
        ('--report-dir "/tmp/my project/reports"', "/tmp/my project/reports"),
        ("--output-dir='/tmp/my project/r/'", "/tmp/my project/r"),
        ('--report-dir "rel dir/x"', "/w1/rel dir/x"),
        ("--report-dir /tmp/plain/", "/tmp/plain"),
    ],
)
def test_quoted_report_dir_is_taken_whole_with_its_spaces(text, folder):
    # A quoted path with spaces is one argument, not a path cut at the first space.
    obs = probes.OrcaObservation(
        run=RUN1, dispatch=did(1), worktree_path="/w1", task_spec_text=text
    )
    assert probes._contract_candidates(obs) == (Path(folder) / "return-contract.yaml",)


@pytest.mark.parametrize(
    "text, expected",
    [
        (
            'wrote "/tmp/my project/reports/return-contract.yaml" ok',
            ("/tmp/my project/reports/return-contract.yaml",),
        ),
        (
            "wrote '/tmp/my project/r/return-contract.yaml'",
            ("/tmp/my project/r/return-contract.yaml",),
        ),
        (  # a quoted and a bare path in one text: both, and no tail of the quoted one
            '"/a b/c/return-contract.yaml" and /d/e/return-contract.yaml',
            ("/a b/c/return-contract.yaml", "/d/e/return-contract.yaml"),
        ),
        ("see /tmp/plain/return-contract.yaml.", ("/tmp/plain/return-contract.yaml",)),
    ],
)
def test_quoted_contract_path_is_one_candidate_with_no_bogus_tail(text, expected):
    obs = probes.OrcaObservation(run=RUN1, dispatch=did(1), body_text=text)
    assert probes._contract_candidates(obs) == tuple(Path(p) for p in expected)


@pytest.mark.parametrize(
    "text, resolved",
    [
        (
            "the contract is .dev/issuecleanup/x/return-contract.yaml today",
            "/w1/.dev/issuecleanup/x/return-contract.yaml",
        ),
        (
            "see ./reports/run/return-contract.yaml",
            "/w1/reports/run/return-contract.yaml",
        ),
        ("reports/run/return-contract.yaml.", "/w1/reports/run/return-contract.yaml"),
        ("write 'a/b/return-contract.yaml' now", "/w1/a/b/return-contract.yaml"),
        (
            "see ../up/run/return-contract.yaml",
            None,
        ),  # a .. part never leaves the worktree
        ("see a/../../up/return-contract.yaml", None),
        ("see ~/home/run/return-contract.yaml", None),
        (
            '"rel dir/x/return-contract.yaml"',
            None,
        ),  # a quoted span with a space names nothing
        ("Write return-contract.yaml with the result", None),  # no folder: not a path
        ("see .dev/r/return-contract.yaml.bak", None),  # another file, not the contract
        ("see .dev/r/return-contract.yaml.template now", None),
        ("see /a/b/return-contract.yaml.bak", None),
        ("see .dev/r/return-contract.yaml..bak", None),
        ("see /a/b/return-contract.yaml..bak", None),
        ("see .dev/r/return-contract.yaml../child", None),
        (
            "see a+b/x/return-contract.yaml",
            None,
        ),  # an unsupported folder name: no suffix match
        (
            "see .dev/r/return-contract.yaml, then stop",
            "/w1/.dev/r/return-contract.yaml",
        ),
        ("see .dev/r/return-contract.yaml.", "/w1/.dev/r/return-contract.yaml"),
        ("path=.dev/r/return-contract.yaml", "/w1/.dev/r/return-contract.yaml"),
        ("[.dev/r/return-contract.yaml](x)", "/w1/.dev/r/return-contract.yaml"),
        ("see [`.dev/r/return-contract.yaml`]", "/w1/.dev/r/return-contract.yaml"),
        ("see [.dev/r/return-contract.yaml.bak]", None),
        (  # prose apostrophes are not a quoted span
            "Save the worker's result to .dev/r/return-contract.yaml so it's available",
            "/w1/.dev/r/return-contract.yaml",
        ),
    ],
)
def test_relative_prose_contract_path_resolves_against_the_worker_worktree(
    text, resolved
):
    # Issue 766: a relative token is never read as the false absolute tail
    # (/issuecleanup/...); it resolves against the worker's worktree, or names nothing.
    obs = probes.OrcaObservation(
        run=RUN1,
        dispatch=did(1),
        worktree_path="/w1",
        task_spec_text=text,
        body_text=text,
    )
    assert probes._contract_candidates(obs) == (
        () if resolved is None else (Path(resolved),)
    )
    # With no worktree path a relative path names nothing.
    unplaced = probes.OrcaObservation(
        run=RUN1, dispatch=did(1), task_spec_text=text, body_text=text
    )
    assert probes._contract_candidates(unplaced) == ()


def test_a_relative_worktree_path_resolves_nothing():
    obs = probes.OrcaObservation(
        run=RUN1,
        dispatch=did(1),
        worktree_path="w1",
        task_spec_text="see .dev/x/return-contract.yaml",
    )
    assert probes._contract_candidates(obs) == ()


def test_an_absolute_path_is_not_also_read_as_a_relative_one():
    obs = probes.OrcaObservation(
        run=RUN1,
        dispatch=did(1),
        worktree_path="/w1",
        task_spec_text="write /r/x/.dev/a/return-contract.yaml and /w1/.dev/b/return-contract.yaml",
    )
    assert probes._contract_candidates(obs) == (
        Path("/r/x/.dev/a/return-contract.yaml"),
        Path("/w1/.dev/b/return-contract.yaml"),
    )


@pytest.mark.parametrize(
    "text, expected",
    [
        ("--contract=/r/x/return-contract.yaml", ("/r/x/return-contract.yaml",)),
        ("(/r/x/return-contract.yaml)", ("/r/x/return-contract.yaml",)),
        ("path:/r/x/return-contract.yaml,", ("/r/x/return-contract.yaml",)),
        ("/r/x/return-contract.yaml", ("/r/x/return-contract.yaml",)),
        # a relative and an absolute path in one text, no worktree: only the absolute one
        (
            ".dev/a/return-contract.yaml and /r/b/return-contract.yaml",
            ("/r/b/return-contract.yaml",),
        ),
        # a repeated candidate is listed once
        (
            "/r/x/return-contract.yaml then /r/x/return-contract.yaml",
            ("/r/x/return-contract.yaml",),
        ),
    ],
)
def test_absolute_contract_path_after_punctuation_is_still_a_candidate(text, expected):
    obs = probes.OrcaObservation(run=RUN1, dispatch=did(1), body_text=text)
    assert probes._contract_candidates(obs) == tuple(Path(p) for p in expected)


NOW_T = datetime(2026, 11, 1, tzinfo=timezone.utc)


def _read(sweep_root, worktree, text):
    rows = [
        probes.OrcaObservation(
            run=RUN1, dispatch=did(1), worktree_path=worktree, task_spec_text=text
        )
    ]
    sources: list = []
    records = probes._read_contracts(rows, (sweep_root.root,), NOW_T, sources)
    return records, sources


def test_a_contract_in_a_removed_worktree_says_the_worktree_is_gone(
    sweep_root, tmp_path
):
    # Issue 766: the label tells the reader the contract is lost, not that a root check failed.
    gone = tmp_path / "removed-worktree"  # never created
    records, sources = _read(sweep_root, str(gone), "write .dev/x/return-contract.yaml")
    assert records == ()
    assert [(s.coverage, s.unscanned) for s in sources] == [
        ("unscanned", probes.WORKTREE_GONE_REASON)
    ]
    # An absolute path under the gone worktree gets the same label.
    obs = probes.OrcaObservation(
        run=RUN1,
        dispatch=did(1),
        worktree_path=str(gone),
        task_spec_text=f"write {gone}/.dev/y/return-contract.yaml",
    )
    out: list = []
    probes._read_contracts([obs], (sweep_root.root,), NOW_T, out)
    assert [s.unscanned for s in out] == [probes.WORKTREE_GONE_REASON]


def test_a_relative_contract_path_is_read_from_the_worker_worktree(sweep_root):
    # Issue 766: the file the brief names relatively is read where the worker wrote it.
    target = sweep_root.root / ".dev" / "reports" / "x" / "return-contract.yaml"
    target.parent.mkdir(parents=True)
    target.write_text(
        'worker_contract_version: "1"\nworker_status: "succeeded"\n', encoding="utf-8"
    )

    records, sources = _read(
        sweep_root, str(sweep_root.root), "write .dev/reports/x/return-contract.yaml"
    )

    assert [r.path for r in records] == [target]
    assert records[0].worker_status == "succeeded"
    assert [(s.name, s.coverage) for s in sources] == [(f"contract {did(1)}", "read")]


def test_a_relative_contract_that_is_not_written_yet_is_not_a_source(sweep_root):
    records, sources = _read(
        sweep_root, str(sweep_root.root), "write .dev/reports/x/return-contract.yaml"
    )
    assert records == ()
    assert sources == []


def test_a_relative_contract_in_a_worktree_outside_every_root_is_outside_root(
    sweep_root, tmp_path
):
    # The outside-root check still applies to the resolved path (a removed or foreign worktree).
    elsewhere = tmp_path / "elsewhere"
    target = elsewhere / ".dev" / "x" / "return-contract.yaml"
    target.parent.mkdir(parents=True)
    target.write_text('worker_contract_version: "1"\n', encoding="utf-8")

    records, sources = _read(
        sweep_root, str(elsewhere), "write .dev/x/return-contract.yaml"
    )

    assert records == ()
    assert [(s.coverage, s.unscanned) for s in sources] == [
        ("unscanned", "outside root")
    ]


def test_a_relative_contract_cannot_climb_out_of_its_worktree(sweep_root, tmp_path):
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "return-contract.yaml").write_text(
        'worker_contract_version: "1"\n', encoding="utf-8"
    )
    worktree = sweep_root.root / "wt"
    worktree.mkdir()
    relative_up = os.path.relpath(outside, worktree) + "/return-contract.yaml"

    records, sources = _read(sweep_root, str(worktree), f"write {relative_up}")

    assert records == () and sources == []  # a .. part is never taken


def test_a_relative_contract_that_is_a_symlink_out_is_outside_root(
    sweep_root, tmp_path
):
    outside = tmp_path / "o" / "return-contract.yaml"
    outside.parent.mkdir()
    outside.write_text('worker_contract_version: "1"\n', encoding="utf-8")
    link = sweep_root.root / ".dev" / "r" / "return-contract.yaml"
    link.parent.mkdir(parents=True)
    link.symlink_to(outside)

    records, sources = _read(
        sweep_root, str(sweep_root.root), "write .dev/r/return-contract.yaml"
    )

    assert records == ()
    assert [(s.coverage, s.unscanned) for s in sources] == [
        ("unscanned", "outside root")
    ]


def _show_with_worktree(dispatch: str, worktree: str, outcome: str = "succeeded"):
    show = _show_result(dispatch)
    show["worker"] = {"worktreeId": f"11111111-2222::{worktree}"}
    show["projection"]["outcome"] = outcome
    return show


def test_the_worker_worktree_comes_from_the_worker_when_the_terminal_has_none():
    # Issue 766: for a worker that already ended, terminal.worktreePath is empty and the
    # worktree is in worker.worktreeId ("<id>::<absolute path>").
    show = _show_with_worktree(DISPATCH, "/home/u/wt/Issuecleanup")
    obs = probes.parse_worker_show(RUN, {"dispatchId": DISPATCH}, show)
    assert obs.worktree_path == "/home/u/wt/Issuecleanup"
    # The terminal value still wins when it is there.
    show["terminal"] = {"worktreePath": "/home/u/wt/Other"}
    assert probes.parse_worker_show(RUN, {}, show).worktree_path == "/home/u/wt/Other"
    # An empty terminal path counts as absent.
    show["terminal"] = {"worktreePath": ""}
    assert (
        probes.parse_worker_show(RUN, {}, show).worktree_path
        == "/home/u/wt/Issuecleanup"
    )


@pytest.mark.parametrize(
    "worker",
    [
        None,
        {},
        {"worktreeId": "no-separator"},
        {"worktreeId": "id::relative/path"},
        {"worktreeId": "id::"},
        {"worktreeId": 5},
        {"worktreeId": "id::/a\x00b"},
    ],
)
def test_a_worker_worktree_id_without_an_absolute_path_gives_none(worker):
    show = _show_result(DISPATCH)
    if worker is not None:
        show["worker"] = worker
    assert probes.parse_worker_show(RUN, {}, show).worktree_path is None


def test_a_finished_worker_with_a_relative_contract_reaches_finished(
    sweep_root, patch_orca, patch_git, clock
):
    # The whole chain of issue 766: the brief names the contract relatively, the worker's
    # worktree comes from worker.worktreeId, the file is read and attached, the row is finished.
    target = sweep_root.root / ".dev" / "reports" / "x" / "return-contract.yaml"
    target.parent.mkdir(parents=True)
    target.write_text(
        'worker_contract_version: "1"\nworker_status: "succeeded"\n', encoding="utf-8"
    )
    _stock_run(
        patch_orca,
        RUN1,
        _rows([did(1)]),
        tasks=[
            {
                "id": "task_0",
                "spec": "Write .dev/reports/x/return-contract.yaml with it",
            }
        ],
    )
    patch_orca.respond(
        ws(did(1)), _show_with_worktree(did(1), str(sweep_root.root.resolve()))
    )
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock)

    assert [c.path for c in inp.contracts] == [target.resolve()] or [
        c.path for c in inp.contracts
    ] == [target]
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
    row = next(c for c in result.rows if c.row.row_id == f"orca:{did(1)}")
    assert row.classification.class_name == "finished"
    assert "parsed contract" in row.classification.evidence


def test_symlink_out_contract_is_outside_root(
    sweep_root, patch_orca, patch_git, clock, tmp_path
):
    outside = tmp_path / "outside" / "return-contract.yaml"
    outside.parent.mkdir()
    outside.write_text('worker_contract_version: "1"\n', encoding="utf-8")
    link = sweep_root.root / ".dev" / "reports" / "run" / "return-contract.yaml"
    link.parent.mkdir(parents=True)
    link.symlink_to(outside)
    assert probes.read_contract(link, sweep_root.root) is None
    _stock_contract_run(patch_orca, link)

    inp = _collect(sweep_root, clock)

    row = next(s for s in inp.sources if s.name == f"contract {did(1)}")
    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
    assert inp.contracts == ()


def test_symlink_out_ledger_is_outside_root(
    sweep_root, patch_orca, patch_git, clock, tmp_path
):
    outside = tmp_path / "outside-progress.md"
    outside.write_text("FINAL: all tasks complete\n", encoding="utf-8")
    folder = sweep_root.package("pkg", ledger=None)
    ledger = folder / "progress.md"
    ledger.symlink_to(outside)
    assert probes.read_ledger(ledger, sweep_root.root) is None
    _stock_run(patch_orca, RUN1, [])
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock)

    row = next(s for s in inp.sources if s.name == f"package ledger {ledger}")
    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")


def test_symlink_out_transcript_is_outside_root(
    sweep_root, patch_orca, patch_git, clock, tmp_path
):
    outside = tmp_path / "outside.jsonl"
    outside.write_bytes(_record("2026-11-08T07:00:00Z"))
    path = sweep_root.transcript(stamps=("2026-11-08T07:00:00Z",))
    path.unlink()
    path.symlink_to(outside)
    tail = probes.read_transcript_tail(path, path.parent)
    assert tail.readable is False
    _stock_run(patch_orca, RUN1, [])
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock)

    row = next(s for s in inp.sources if s.name == f"transcript {path}")
    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
    assert all(not t.readable for t in inp.transcripts)


def test_symlink_out_tab_map_entry_is_outside_root(
    sweep_root, patch_orca, patch_git, clock, tmp_path
):
    outside = tmp_path / "outside-entry"
    outside.write_text("session\n/work\nterm_handle\n", encoding="utf-8")
    sweep_root.tabs.mkdir(parents=True)
    (sweep_root.tabs / "tab1+leaf1").symlink_to(outside)
    assert probes.read_tab_map(sweep_root.state) == ()
    _stock_run(patch_orca, RUN1, [])
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock)

    row = next(s for s in inp.sources if s.name == "ccsession orca-tabs")
    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
    assert inp.tab_map == ()


def _change_on_read(monkeypatch, target: Path, change) -> list[int]:
    """Patch ``Path.read_bytes`` so ``change(n)`` rewrites ``target`` after its n-th read."""
    real = Path.read_bytes
    reads: list[int] = []

    def read_bytes(self):
        data = real(self)
        if self == target:
            reads.append(1)
            change(len(reads))
        return data

    monkeypatch.setattr(Path, "read_bytes", read_bytes)
    return reads


def test_a_contract_changed_between_two_reads_is_re_read_once(sweep_root, monkeypatch):
    path = sweep_root.contract(worker_status="running")
    settled = path.read_bytes().replace(b"running", b"succeeded")

    def change(n: int) -> None:
        if n == 1:
            path.write_bytes(settled)  # a second writer finishes the contract mid-read

    reads = _change_on_read(monkeypatch, path, change)

    record = probes.read_contract(path, sweep_root.root)

    assert len(reads) == 2  # one read and exactly one re-read
    assert record is not None
    assert record.worker_status == "succeeded"  # the re-read value, not the first read


def test_a_contract_that_changes_on_every_read_is_an_inconsistent_observation(
    sweep_root, patch_orca, patch_git, clock, monkeypatch
):
    path = sweep_root.contract(worker_status="running")

    def change(n: int) -> None:
        with open(path, "ab") as handle:
            handle.write(b"# edit %d\n" % n)

    reads = _change_on_read(monkeypatch, path, change)
    assert probes.read_contract(path, sweep_root.root) is None
    assert len(reads) == 2  # the re-read also saw a change, so there is no third read

    _stock_contract_run(patch_orca, path)
    inp = _collect(sweep_root, clock)

    row = next(s for s in inp.sources if s.name == f"contract {did(1)}")
    assert (row.coverage, row.unscanned) == (
        "unscanned",
        "conflict: inconsistent observation",
    )
    assert inp.contracts == ()


@pytest.mark.parametrize(
    "text, field, expected",
    [
        pytest.param(  # a trailing comment is not part of the value
            "worker_status: blocked  # waiting on owner\n",
            "worker_status",
            "blocked",
            id="trailing-comment",
        ),
        pytest.param(  # a plain scalar continued on an indented line is one value
            "blocked_question: first line\n  second line\n",
            "blocked_question",
            "first line second line",
            id="continued-plain-scalar",
        ),
        pytest.param(  # a quoted flow item may hold a comma
            'artifacts: [a.md, "b, c.md"]\nworker_status: succeeded\n',
            "artifacts",
            (Path("a.md"), Path("b, c.md")),
            id="quoted-flow-item-with-comma",
        ),
        pytest.param(  # a flow list followed by a comment still parses as a list
            "artifacts: [a.md, b.md]   # the outputs\n",
            "artifacts",
            (Path("a.md"), Path("b.md")),
            id="flow-list-with-comment",
        ),
        pytest.param(  # invalid YAML is a record with no fields, never an error
            "worker_status: [unclosed\n", "worker_status", None, id="invalid-yaml"
        ),
        pytest.param(  # a document that is not a mapping carries no fields
            "- worker_status\n- blocked\n", "worker_status", None, id="not-a-mapping"
        ),
        pytest.param(  # too deeply nested for the parser: still no error
            "[" * 5000, "worker_status", None, id="nested-too-deep"
        ),
        pytest.param(  # a scalar the loader rejects raises ValueError, not YAMLError
            "worker_status: blocked\nreason: 2026-13-45\n",
            "worker_status",
            None,
            id="rejected-date-scalar",
        ),
    ],
)
def test_contract_fields_are_read_by_yaml_safe_load(sweep_root, text, field, expected):
    path = sweep_root.contract(text=text)

    record = probes.read_contract(path, sweep_root.root)

    assert record is not None
    if field == "artifacts":
        assert record.artifacts == expected
    else:
        assert getattr(record, field) == expected


_FULL_WC4 = (
    "worker_contract_version: '1'\nworker_status: succeeded\ncommand: /sc:x --unattended\n"
    "report_path: report.md\nartifacts: []\nblocked_question:\nreason: ''\n"
)


@pytest.mark.parametrize(
    "text, expected",
    [
        pytest.param(  # empty and null values still count as present keys
            _FULL_WC4, tuple(sorted(WC4_KEYS)), id="all-seven-keys"
        ),
        pytest.param(
            _FULL_WC4.replace("reason: ''\n", ""),
            tuple(sorted(set(WC4_KEYS) - {"reason"})),
            id="one-key-missing",
        ),
        pytest.param(  # keys outside the seven are not recorded
            "worker_status: succeeded\nextra_key: 1\n",
            ("worker_status",),
            id="other-keys-ignored",
        ),
        pytest.param("worker_status: [unclosed\n", (), id="invalid-yaml"),
        pytest.param("- worker_status\n- blocked\n", (), id="not-a-mapping"),
    ],
)
def test_contract_records_which_wc4_keys_the_file_holds(text, expected):
    record = probes._contract_from_text(Path("return-contract.yaml"), text)

    assert record.keys_present == expected


@pytest.mark.parametrize("budget_spent", [False, True], ids=["budget-left", "spent"])
def test_a_changed_contract_is_re_read_only_while_the_budget_allows(
    sweep_root, patch_orca, patch_git, clock, monkeypatch, budget_spent
):
    # NFR-007 (DESIGN 7.2): one re-read of a changed input only while the budget allows;
    # with no budget left the row is a conflict after one read (FIN-F8).
    path = sweep_root.contract(worker_status="running")
    settled = path.read_bytes().replace(b"running", b"succeeded")

    def change(n: int) -> None:
        if n == 1:
            path.write_bytes(settled)  # a second writer finishes the contract mid-read
            if budget_spent:
                clock.advance(1000.0)  # the 90 s total is gone before the re-read

    reads = _change_on_read(monkeypatch, path, change)
    _stock_contract_run(patch_orca, path)

    inp = _collect(sweep_root, clock)

    row = next(s for s in inp.sources if s.name == f"contract {did(1)}")
    if budget_spent:
        assert len(reads) == 1  # no re-read
        assert (row.coverage, row.unscanned) == (
            "unscanned",
            "conflict: inconsistent observation",
        )
        assert inp.contracts == ()
    else:
        assert len(reads) == 2  # one read and one re-read
        assert (row.coverage, row.unscanned) == ("read", None)
        assert [c.worker_status for c in inp.contracts] == ["succeeded"]


def test_duplicate_dispatch_rows_with_two_states_give_one_conflict_row(
    sweep_root, patch_orca, patch_git, clock
):
    rows = [
        {
            "dispatchId": did(1),
            "taskId": "task_0",
            "dispatchStatus": "completed",
            "resource": {"worktreeId": _worker_id()},
        },
        {
            "dispatchId": did(1),
            "taskId": "task_0",
            "dispatchStatus": "dispatched",
            "resource": {"worktreeId": _worker_id()},
        },
    ]
    _stock_run(patch_orca, RUN1, rows)
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock)
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))

    assert [
        a for a in (c["args"] for c in patch_orca.calls) if a[1] == "worker-show"
    ] == []
    ids = [c.row.row_id for c in result.rows if c.row.row_id.startswith("orca:")]
    assert ids == [f"orca:{did(1)}"]
    merged = result.rows[0]
    assert merged.classification.class_name == "could not determine"
    assert merged.classification.rule == "fallback"
    assert "conflict: duplicate Dispatch rows disagree" in merged.classification.notes


# ===========================================================================================
# M7: parse_status and read_worktree
# ===========================================================================================

STATUS_HEADERS = [
    pytest.param("## main...origin/main [ahead 3]", 3, True, "ahead 3", id="ahead-3"),
    pytest.param(
        "## main...origin/main [ahead 2, behind 1]",
        2,
        True,
        "ahead 2",
        id="ahead-and-behind",
    ),
    pytest.param("## main...origin/main", 0, True, None, id="upstream-no-ahead"),
    pytest.param(
        "## main...origin/main [behind 2]", 0, True, None, id="upstream-behind-only"
    ),
    pytest.param("## main", None, False, "no upstream", id="no-upstream"),
    pytest.param(
        "## main...origin/main [gone]", None, None, "upstream gone", id="upstream-gone"
    ),
    pytest.param(
        "## HEAD (no branch)", None, None, "detached HEAD", id="detached-head"
    ),
    pytest.param(
        "## No commits yet on main", None, None, "no commits yet", id="no-commits-yet"
    ),
]


@pytest.mark.parametrize(("header", "ahead", "has_upstream", "note"), STATUS_HEADERS)
def test_parse_status_branch_header(header, ahead, has_upstream, note):
    parsed = probes.parse_status(header + "\0")

    assert parsed.branch_header == header[3:]
    assert (parsed.ahead, parsed.has_upstream, parsed.header_note) == (
        ahead,
        has_upstream,
        note,
    )
    assert parsed.entries == ()


UNPUSHED = {
    "ahead-3": True,
    "ahead-and-behind": True,
    "upstream-no-ahead": False,
    "upstream-behind-only": False,
    "no-upstream": None,
    "upstream-gone": None,
    "detached-head": None,
    "no-commits-yet": None,
}


@pytest.mark.parametrize(("header", "ahead", "has_upstream", "note"), STATUS_HEADERS)
def test_read_worktree_unpushed_follows_the_branch_header(
    sweep_root, patch_git, clock, request, header, ahead, has_upstream, note
):
    case = request.node.callspec.id
    patch_git.respond(sweep_root.root, header + "\0")

    state, row = probes.read_worktree(sweep_root.root, probes.Budget(clock=clock))

    assert row.coverage == "read"
    assert state.status_read is True
    assert state.upstream_note == note
    if case in UNPUSHED:
        assert state.unpushed is UNPUSHED[case]
    assert state.uncommitted is False


def test_parse_status_rename_pair_in_z_form():
    raw = (
        "## main\0R  new name.txt\0old name.txt\0 M other.py\0C  copy.txt\0source.txt\0"
    )

    parsed = probes.parse_status(raw)

    assert parsed.entries == (
        ("R ", "new name.txt"),
        ("R ", "old name.txt"),
        (" M", "other.py"),
        ("C ", "copy.txt"),
        ("C ", "source.txt"),
    )


def test_parse_status_untracked_path_under_dev_tasks():
    path = ".dev/tasks/to-do/pkg/progress.md"

    parsed = probes.parse_status(f"## main\0?? {path}\0")

    assert parsed.entries == (("??", path),)


def test_read_worktree_untracked_dev_tasks_path_is_unsaved_and_marks_the_package_active(
    sweep_root, patch_git, clock
):
    sweep_root.package("pkg", ledger="")
    path = ".dev/tasks/to-do/pkg/progress.md"
    patch_git.respond(sweep_root.root, f"## main...origin/main\0?? {path}\0")

    state, _ = probes.read_worktree(sweep_root.root, probes.Budget(clock=clock))

    assert state.dev_tasks_unsaved is True
    assert state.uncommitted is True
    assert state.changed_paths == (path,)
    (package,) = state.packages
    assert package.id == "pkg"
    assert package.active is True


# ===========================================================================================
# Issue 547: a worktree where a git filter could run is not read
# ===========================================================================================

LFS_CONFIG = b"file:/etc/gitconfig\0filter.lfs.clean\ngit-lfs clean -- %f\0"
SELECTED = b"a.txt\0filter\0lfs\0"
NOT_SELECTED = b"a.txt\0filter\0unspecified\0"


def _verbs(calls) -> list[str]:
    return [c["args"][0] for c in calls]


def test_no_filter_driver_means_status_runs_after_one_config_read(
    sweep_root, patch_git
):
    patch_git.respond_inspect(sweep_root.root, "config", b"file:/x\0core.bare\nfalse\0")

    _state, row = probes.read_worktree(sweep_root.root, probes.Budget())

    assert row.coverage == "read"
    assert _verbs(patch_git.precheck_calls) == ["config"]
    assert _verbs(patch_git.calls) == ["status"]


def test_driver_selected_by_no_tracked_path_still_reads_status(sweep_root, patch_git):
    root = sweep_root.root
    patch_git.respond_inspect(root, "config", LFS_CONFIG)
    patch_git.respond_inspect(root, "ls-files", b"a.txt\0")
    patch_git.respond_inspect(root, "check-attr", NOT_SELECTED)

    _state, row = probes.read_worktree(root, probes.Budget())

    assert row.coverage == "read"
    assert _verbs(patch_git.precheck_calls) == ["config", "ls-files", "check-attr"]
    assert _verbs(patch_git.calls) == ["status"]


def test_driver_selected_by_a_tracked_path_skips_status_and_is_unscanned(
    sweep_root, patch_git
):
    root = sweep_root.root
    patch_git.respond_inspect(root, "config", LFS_CONFIG)
    patch_git.respond_inspect(root, "ls-files", b"a.txt\0")
    patch_git.respond_inspect(root, "check-attr", SELECTED)

    state, row = probes.read_worktree(root, probes.Budget())

    assert patch_git.calls == []  # no status call was made
    assert row.coverage == "unscanned"
    assert row.unscanned == probes.FILTER_REASON == "git filter could run a program"
    assert state.status_read is False


def test_driver_name_keeps_its_case_when_matched_against_the_attribute(
    sweep_root, patch_git
):
    root = sweep_root.root
    config = b"file:/x\0filter.LFS.process\nsomething\0"
    patch_git.respond_inspect(root, "config", config)
    patch_git.respond_inspect(root, "ls-files", b"a.txt\0")
    patch_git.respond_inspect(root, "check-attr", b"a.txt\0filter\0LFS\0")

    _state, row = probes.read_worktree(root, probes.Budget())

    assert row.unscanned == probes.FILTER_REASON
    assert patch_git.calls == []


def test_a_later_empty_entry_removes_the_driver(sweep_root, patch_git):
    config = (
        b"file:/a\0filter.x.clean\ncmd\0file:/b\0filter.x.clean\n\0"
        b"file:/c\0filter.y.smudge\ncmd\0"  # smudge never runs during status
    )
    patch_git.respond_inspect(sweep_root.root, "config", config)

    _state, row = probes.read_worktree(sweep_root.root, probes.Budget())

    assert row.coverage == "read"
    assert _verbs(patch_git.precheck_calls) == ["config"]


@pytest.mark.parametrize(
    ("verb", "output"),
    [
        ("config", probes.GitCallFailed("git exited 128")),
        ("config", b"unpaired"),  # odd number of fields: unclear, refused
        ("ls-files", probes.GitCallFailed("git exited 128")),
        ("check-attr", probes.GitCallFailed("git exited 128")),
        ("check-attr", b"a.txt\0filter\0"),  # not a multiple of three: unclear
    ],
    ids=["config-fails", "config-odd", "ls-files-fails", "attr-fails", "attr-odd"],
)
def test_a_failed_or_unclear_inspection_is_refused_as_not_readable(
    sweep_root, patch_git, verb, output
):
    root = sweep_root.root
    patch_git.respond_inspect(root, "config", LFS_CONFIG)
    patch_git.respond_inspect(root, "ls-files", b"a.txt\0")
    patch_git.respond_inspect(root, verb, output)

    _state, row = probes.read_worktree(root, probes.Budget())

    assert row.coverage == "unscanned"
    assert row.unscanned == "worktree not readable"
    assert patch_git.calls == []


def test_tracked_paths_reach_check_attr_byte_for_byte(sweep_root, patch_git):
    root = sweep_root.root
    paths = b"\xff-not-utf8.txt\0b.txt\0"
    patch_git.respond_inspect(root, "config", LFS_CONFIG)
    patch_git.respond_inspect(root, "ls-files", paths)
    patch_git.respond_inspect(root, "check-attr", b"x\0filter\0unspecified\0" * 2)

    probes.read_worktree(root, probes.Budget())

    check_attr = patch_git.precheck_calls[-1]
    assert check_attr["args"][0] == "check-attr"
    assert check_attr["stdin"] == paths


# ===========================================================================================
# Issue 1443: a worktree whose git output is over 8 MiB is read in bounded pieces
# ===========================================================================================


def _large_paths(count: int, length: int = 100) -> list[bytes]:
    """``count`` distinct tracked paths of exactly ``length`` bytes, in sorted order."""
    out = []
    for n in range(count):
        head = b"d%07d/" % n
        out.append(head + b"x" * (length - len(head) - 4) + b".txt")
    return out


def _listing(paths: list[bytes]) -> bytes:
    """What ``git ls-files -z`` prints: every path followed by a NUL."""
    return b"".join(p + b"\0" for p in paths)


def _attr_reply(selected: bytes | None = None):
    """A ``check-attr`` answer built from the stdin of each call: one triple per path."""

    def reply(stdin: bytes) -> bytes:
        parts: list[bytes] = []
        for item in stdin.split(b"\0")[:-1]:
            parts += [item, b"filter", b"lfs" if item == selected else b"unspecified"]
        return b"\0".join(parts) + b"\0"

    return reply


def _read_large(sweep_root, patch_git, paths, attr=None, budget=None):
    root = sweep_root.root
    patch_git.respond_inspect(root, "config", LFS_CONFIG)
    patch_git.respond_inspect(root, "ls-files", _listing(paths))
    patch_git.respond_inspect(root, "check-attr", attr or _attr_reply())
    patch_git.respond(root, "## main\0")
    return probes.read_worktree(root, budget or probes.Budget())


def _attr_calls(patch_git) -> list[dict]:
    return [c for c in patch_git.precheck_calls if c["args"][0] == "check-attr"]


def test_large_worktree_with_many_paths_is_read_in_bounded_batches(
    sweep_root, patch_git
):
    paths = _large_paths(90_000)
    assert len(_listing(paths)) > probes.OUTPUT_LIMIT

    state, row = _read_large(sweep_root, patch_git, paths)

    assert (row.coverage, state.status_read) == ("read", True)
    attr = _attr_calls(patch_git)
    assert len(attr) > 1
    assert all(len(c["stdin"]) <= probes.ATTR_BATCH_BYTES for c in attr)
    assert all(c["stdin"].count(b"\0") <= probes.ATTR_BATCH_PATHS for c in attr)
    assert b"".join(c["stdin"] for c in attr) == _listing(paths)
    limits = {c["args"][0]: c["limit"] for c in patch_git.precheck_calls}
    assert limits["config"] == probes.OUTPUT_LIMIT
    assert limits["ls-files"] == probes.GIT_LARGE_LIMIT
    assert limits["check-attr"] == probes.OUTPUT_LIMIT
    (status,) = patch_git.calls
    assert status["limit"] == probes.GIT_LARGE_LIMIT


def _batch_sizes(sweep_root, patch_git, paths) -> list[int]:
    """Paths per ``check-attr`` call; the batches joined must equal the ``ls-files`` reply."""
    _state, row = _read_large(sweep_root, patch_git, paths)
    assert row.coverage == "read"
    attr = _attr_calls(patch_git)
    assert b"".join(c["stdin"] for c in attr) == _listing(paths)
    return [c["stdin"].count(b"\0") for c in attr]


@pytest.mark.parametrize(
    ("count", "sizes"), [(20_000, [20_000]), (20_001, [20_000, 1])]
)
def test_large_worktree_batch_edge_at_the_path_count(
    sweep_root, patch_git, count, sizes
):
    paths = [b"p%06d" % n for n in range(count)]

    assert _batch_sizes(sweep_root, patch_git, paths) == sizes


@pytest.mark.parametrize(
    ("last_len", "sizes"), [(1023, [1024]), (1024, [1023, 1])], ids=["at-limit", "over"]
)
def test_large_worktree_batch_edge_at_the_byte_limit(
    sweep_root, patch_git, last_len, sizes
):
    # 1023 paths of 1023 bytes (each sent with its NUL: 1024 bytes) leave room for exactly one more
    # path of 1023 bytes; a path of 1024 bytes starts the next batch. Every path holds a non-UTF-8 byte.
    first = [b"\xff%04d" % n + b"y" * 1018 for n in range(1023)]
    last = b"\xffzzzz" + b"y" * (last_len - 5)

    assert _batch_sizes(sweep_root, patch_git, [*first, last]) == sizes


def test_large_worktree_one_path_longer_than_the_byte_limit_is_its_own_batch(
    sweep_root, patch_git
):
    paths = [b"a.txt", b"L" * (probes.ATTR_BATCH_BYTES + 10), b"z.txt"]

    assert _batch_sizes(sweep_root, patch_git, paths) == [1, 1, 1]


def test_large_worktree_selection_in_the_last_batch_is_refused_before_status(
    sweep_root, patch_git
):
    paths = _large_paths(90_000)

    state, row = _read_large(
        sweep_root, patch_git, paths, attr=_attr_reply(selected=paths[-1])
    )

    assert (row.coverage, row.unscanned) == ("unscanned", probes.FILTER_REASON)
    assert (patch_git.calls, state.status_read) == ([], False)
    assert len(_attr_calls(patch_git)) > 1  # every batch was read


def test_large_worktree_selection_in_the_first_batch_stops_the_walk(
    sweep_root, patch_git
):
    paths = _large_paths(90_000)

    state, row = _read_large(
        sweep_root, patch_git, paths, attr=_attr_reply(selected=paths[0])
    )

    assert (row.coverage, row.unscanned) == ("unscanned", probes.FILTER_REASON)
    assert (patch_git.calls, state.status_read) == ([], False)
    assert len(_attr_calls(patch_git)) == 1  # the later batches were never read


def _second_batch_fails(stdin: bytes):
    if stdin.startswith(b"p020000"):
        return probes.GitCallFailed("git exited 128")
    return _attr_reply()(stdin)


def _one_triple_too_few(stdin: bytes) -> bytes:
    return b"\0".join(_attr_reply()(stdin).split(b"\0")[:-4]) + b"\0"


def _one_triple_too_many(stdin: bytes) -> bytes:
    return _attr_reply()(stdin) + b"x\0filter\0unspecified\0"


@pytest.mark.parametrize(
    "attr",
    [_second_batch_fails, _one_triple_too_few, _one_triple_too_many],
    ids=["second-batch-fails", "one-triple-too-few", "one-triple-too-many"],
)
def test_large_worktree_failed_or_malformed_batch_is_not_readable(
    sweep_root, patch_git, attr
):
    paths = [b"p%06d" % n for n in range(30_000)]  # two batches

    state, row = _read_large(sweep_root, patch_git, paths, attr=attr)

    assert (row.coverage, row.unscanned) == ("unscanned", "worktree not readable")
    assert (patch_git.calls, state.status_read) == ([], False)


def test_large_worktree_empty_tracked_path_is_not_readable(sweep_root, patch_git):
    root = sweep_root.root
    patch_git.respond_inspect(root, "config", LFS_CONFIG)
    patch_git.respond_inspect(root, "ls-files", b"a\0\0b\0")
    patch_git.respond_inspect(root, "check-attr", _attr_reply())

    state, row = probes.read_worktree(root, probes.Budget())

    assert (row.coverage, row.unscanned) == ("unscanned", "worktree not readable")
    assert (patch_git.calls, state.status_read) == ([], False)
    assert _attr_calls(patch_git) == []  # nothing was sent to check-attr


@pytest.mark.parametrize("total_s", [None, 5.0], ids=["default-budget", "cut-budget"])
def test_large_worktree_used_up_attribute_window_is_unscanned(
    sweep_root, patch_git, monkeypatch, total_s
):
    paths = [b"p%06d" % n for n in range(30_000)]  # two batches
    # deadline, first batch (time left), second batch (window used up)
    ticks = iter([0.0, 0.0, 1000.0])
    monkeypatch.setattr(probes, "time", SimpleNamespace(monotonic=lambda: next(ticks)))
    budget = probes.Budget() if total_s is None else probes.Budget(total_s=total_s)

    state, row = _read_large(sweep_root, patch_git, paths, budget=budget)

    expected = (
        "worktree not readable"
        if total_s is None
        else probes._unscanned(budget.budget_reason())
    )
    assert (row.coverage, row.unscanned) == ("unscanned", expected)
    assert (patch_git.calls, state.status_read) == ([], False)
    assert len(_attr_calls(patch_git)) == 1  # the second batch was never sent


def test_large_worktree_status_over_the_old_limit_is_read(sweep_root, patch_git):
    root = sweep_root.root
    paths = _large_paths(90_000)
    status = b"## main\0" + b"".join(b" M " + p + b"\0" for p in paths)
    assert len(status) > probes.OUTPUT_LIMIT
    patch_git.respond(root, status)

    state, row = probes.read_worktree(root, probes.Budget())

    assert (row.coverage, state.status_read) == ("read", True)
    assert len(state.changed_paths) == 90_000
    (call,) = patch_git.calls
    assert call["limit"] == probes.GIT_LARGE_LIMIT


# ===========================================================================================
# Issue 706 (T7): the branch name and the origin repository in each worktree record
# ===========================================================================================

BRANCH_CASES = [
    pytest.param("## main", "main", id="plain"),
    pytest.param(
        "## ironbelly/issue-706...origin/ironbelly/issue-706 [ahead 1]",
        "ironbelly/issue-706",
        id="ahead",
    ),
    pytest.param(
        "## ironbelly/issue-706...origin/ironbelly/issue-706 [gone]",
        "ironbelly/issue-706",
        id="gone",
    ),
    pytest.param("## main...origin/main", "main", id="upstream"),
    pytest.param("## No commits yet on main", "main", id="no-commits"),
    pytest.param("## HEAD (no branch)", None, id="detached"),
]


@pytest.mark.parametrize(("header", "branch"), BRANCH_CASES)
def test_status_branch_is_the_name_only(header, branch):
    assert probes.parse_status(header + "\0").branch == branch
    state = probes._worktree_state(Path("/w"), probes.parse_status(header + "\0"), ())
    assert state.branch == branch


def _config(url: bytes | None) -> bytes:
    out = b"file:/x\0core.bare\nfalse\0"
    if url is not None:
        out += b"file:.git/config\0remote.origin.url\n" + url + b"\0"
    return out


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        pytest.param(
            b"https://github.com/IronbellyOrg/IronClaude.git",
            "ironbellyorg/ironclaude",
            id="https",
        ),
        pytest.param(
            b"git@github.com:IronbellyOrg/IronClaude.git",
            "ironbellyorg/ironclaude",
            id="ssh",
        ),
        pytest.param(b"https://example.com/a/b.git", None, id="unrecognised"),
        pytest.param(b"/srv/git/repo", None, id="local-path"),
        pytest.param(None, None, id="no-origin"),
    ],
)
def test_origin_repo_from_config_bytes(sweep_root, patch_git, url, expected):
    patch_git.respond_inspect(sweep_root.root, "config", _config(url))
    patch_git.respond(sweep_root.root, "## main\0")

    state, row = probes.read_worktree(sweep_root.root, probes.Budget())

    assert row.coverage == "read"
    assert state.origin_repo == expected
    assert state.branch == "main"


def test_filter_blocked_worktree_has_no_branch_or_origin_repo(sweep_root, patch_git):
    root = sweep_root.root
    config = (
        LFS_CONFIG + b"file:.git/config\0remote.origin.url\nhttps://github.com/A/B\0"
    )
    patch_git.respond_inspect(root, "config", config)
    patch_git.respond_inspect(root, "ls-files", b"a.txt\0")
    patch_git.respond_inspect(root, "check-attr", SELECTED)

    state, _row = probes.read_worktree(root, probes.Budget())

    assert state.status_read is False
    assert state.branch is None
    assert state.origin_repo is None


def test_allowed_git_is_unchanged_by_issue_706():
    assert probes.ALLOWED_GIT == (
        (
            "status",
            "--porcelain=v1",
            "-z",
            "--branch",
            "--untracked-files=all",
            "--ignore-submodules=all",
        ),
        ("config", "--show-origin", "--list", "-z"),
        ("ls-files", "-z"),
        ("check-attr", "--stdin", "-z", "filter"),
    )


# ===========================================================================================
# R3-B1 (FR-010): the path-B time fields
# ===========================================================================================


def test_read_transcript_tail_sets_first_and_last_record_ts(sweep_root):
    path = sweep_root.transcript(
        stamps=(
            "2026-11-08T07:00:01Z",
            "2026-11-08T07:00:05Z",
            "2026-11-08T07:00:09Z",
        )
    )

    tail = probes.read_transcript_tail(path)

    assert tail.first_record_ts == datetime(2026, 11, 8, 7, 0, 1, tzinfo=UTC)
    assert tail.last_record_ts == datetime(2026, 11, 8, 7, 0, 9, tzinfo=UTC)
    assert tail.first_record_ts.tzinfo is not None
    assert tail.last_record_ts.tzinfo is not None
    assert tail.session_id == "session-0001"
    assert tail.tail_complete is True


def test_read_transcript_tail_first_record_ts_is_minimum(sweep_root):
    path = sweep_root.transcript(
        stamps=(
            "2026-11-08T07:00:05Z",
            "2026-11-08T07:00:01Z",
            "2026-11-08T07:00:09Z",
        )
    )

    tail = probes.read_transcript_tail(path)

    assert tail.first_record_ts == datetime(2026, 11, 8, 7, 0, 1, tzinfo=UTC)


def test_read_transcript_tail_first_record_ts_over_the_window(
    sweep_root, cap_at_the_tail
):
    # Record A (07:00:00Z) is 100 KiB and holds the byte where the read stops (the cap is the
    # old 4 MiB window), so it is dropped. The first complete record read is B at 08:00:00Z.
    raw = (
        _record("2026-11-08T07:00:00Z", pad=100 * KIB)
        + _record("2026-11-08T08:00:00Z")
        + _record("2026-11-08T08:00:30Z", pad=probes.TRANSCRIPT_TAIL - 100 * KIB)
    )
    assert len(raw) > probes.TRANSCRIPT_TAIL
    path = sweep_root.transcript(raw=raw)

    tail = probes.read_transcript_tail(path)

    assert tail.first_record_ts == datetime(2026, 11, 8, 8, 0, 0, tzinfo=UTC)
    assert tail.last_record_ts == datetime(2026, 11, 8, 8, 0, 30, tzinfo=UTC)
    assert tail.tail_complete is False


# --- The time budget bounds the transcript reads (issue 1142, review of PR 1259) ------------------


def _two_transcripts(sweep_root):
    first = sweep_root.transcript("a-session", ("2026-11-08T07:00:00Z",))
    second = sweep_root.transcript("b-session", ("2026-11-08T07:00:00Z",))
    return first, second


def test_a_spent_time_budget_skips_every_transcript_and_records_each_as_unscanned(
    sweep_root, clock
):
    first, second = _two_transcripts(sweep_root)
    budget = probes.Budget(clock=clock)
    clock.advance(95.0)  # past the 90 s total: no read may start
    sources: list = []

    tails = probes._read_transcripts((sweep_root.root,), sources, budget)

    assert tails == ()
    rows = {s.name: s for s in sources if s.name.startswith("transcript ")}
    assert set(rows) == {f"transcript {first}", f"transcript {second}"}
    for row in rows.values():
        assert row.coverage == "unscanned"
        assert row.unscanned == "time budget reached (90 s)"
        # the ask scan reads this prefix, so a skipped transcript makes it incomplete
        assert row.name.startswith(report.ASK_SOURCE_PREFIXES)


def test_the_budget_running_out_mid_loop_keeps_the_files_already_read(
    sweep_root, clock, monkeypatch
):
    first, second = _two_transcripts(sweep_root)
    budget = probes.Budget(clock=clock)
    real = probes._transcript

    def slow(path, root, budget=None, note=None):
        result = real(path, root, budget, note)
        clock.advance(100.0)  # the first read uses up the whole budget
        return result

    monkeypatch.setattr(probes, "_transcript", slow)
    sources: list = []

    tails = probes._read_transcripts((sweep_root.root,), sources, budget)

    assert [t.path for t in tails] == [first]
    skipped = [s for s in sources if s.name == f"transcript {second}"]
    assert [(s.coverage, s.unscanned) for s in skipped] == [
        ("unscanned", "time budget reached (90 s)")
    ]
    assert not any(s.name == f"transcript {first}" for s in sources)


@pytest.mark.parametrize(
    "with_budget", [True, False], ids=["budget-holds", "no-budget"]
)
def test_every_transcript_is_read_while_the_budget_holds_or_is_absent(
    sweep_root, clock, with_budget
):
    first, second = _two_transcripts(sweep_root)
    budget = probes.Budget(clock=clock) if with_budget else None
    clock.advance(10.0)
    sources: list = []

    tails = probes._read_transcripts((sweep_root.root,), sources, budget)

    assert {t.path for t in tails} == {first, second}
    assert not any(s.name.startswith("transcript ") for s in sources)


# --- A hit bound is a named outcome: the byte cap and the time budget (issue 1142) -----------


@pytest.fixture
def scan_limits(monkeypatch):
    """Tail window 64 KiB, chunk 16 KiB, scan cap 256 KiB: long files stay a few hundred KiB."""
    monkeypatch.setattr(probes, "TRANSCRIPT_TAIL", 64 * KIB)
    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", 16 * KIB)
    monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", 256 * KIB)


def _no_reply_records(count: int) -> bytes:
    """``count`` records of about 1 KB each, none of them a person's reply."""
    return b"".join(_record("2026-11-08T08:00:00Z", pad=1000) for _ in range(count))


def _ask_coverage(sources: list, rows: tuple = ()) -> dict:
    return report._ask_coverage(SimpleNamespace(rows=rows, sources=tuple(sources)))


def _cap_source(key: str, file_name: str) -> SourceCoverage:
    return SourceCoverage(
        f"claude project {key} {file_name}",
        "unscanned",
        None,
        f"scan cap: {probes.TRANSCRIPT_SCAN_CAP} bytes read without a person's reply",
    )


def _row(file_key: str, file_name: str, *, excluded: bool, unknown: bool = False):
    """The part of a classified row that ``report._ask_coverage`` reads."""
    path = Path("/home/u/.claude/projects") / file_key / file_name
    row = SimpleNamespace(
        row_id=f"transcript:{path.stem}",
        ask_coverage_unknown=unknown,
        ask_coverage_excluded=excluded,
        transcript_path=path,
    )
    return SimpleNamespace(row=row)


def _cap_rows(sources: list) -> list:
    return [s for s in sources if "scan cap" in (s.unscanned or "")]


def test_a_file_over_the_cap_with_no_reply_is_a_named_scan_cap_row(
    sweep_root, scan_limits
):
    from superclaude.cli.sweep.classify import _source_flags

    path = sweep_root.transcript(raw=_no_reply_records(300))  # over 256 KiB
    sources: list = []

    (tail,) = probes._read_transcripts((sweep_root.root,), sources, None)

    assert tail.ask_coverage_unknown is True
    (row,) = _cap_rows(sources)
    assert row.name.startswith("claude project ") and row.name.endswith(path.name)
    assert row.coverage == "unscanned"
    assert not any(s.name == f"transcript {path}" for s in sources)
    assert _source_flags(tuple(sources), None, path) == ()  # no unreadable note
    coverage = _ask_coverage(sources)
    assert coverage["complete"] is False
    assert coverage["unscanned_sources"] == [report.sanitize(row.name)]


@pytest.mark.parametrize(
    ("delta", "cap_row"), [(0, False), (1, True)], ids=["exactly-the-cap", "cap-plus-1"]
)
def test_the_scan_cap_boundary_and_the_bytes_read(
    sweep_root, scan_limits, reads, delta, cap_row
):
    sweep_root.transcript(raw=_transcript_bytes(256 * KIB + delta))
    sources: list = []

    (tail,) = probes._read_transcripts((sweep_root.root,), sources, None)

    assert bool(_cap_rows(sources)) is cap_row
    assert tail.tail_complete is (not cap_row)  # exactly the cap reaches byte 0
    assert sum(reads) == 256 * KIB  # the last chunk is clipped: never past the cap


def test_the_last_chunk_is_clipped_when_the_cap_is_not_a_whole_number_of_chunks(
    sweep_root, scan_limits, reads, monkeypatch
):
    monkeypatch.setattr(
        probes, "TRANSCRIPT_SCAN_CAP", 250 * KIB
    )  # 15 chunks and 10 KiB
    sweep_root.transcript(raw=_no_reply_records(300))  # over 256 KiB

    probes._read_transcripts((sweep_root.root,), [], None)

    assert sum(reads) == 250 * KIB
    assert reads[-1] == 10 * KIB


def test_the_cap_row_of_a_stale_excluded_transcript_does_not_count_against_completeness(
    scan_limits,
):
    """Codex review of PR 1304: the cap row of a transcript the stale rule left out of ask
    coverage (issue 1285) stays in Source coverage but no longer keeps `complete` False."""
    source = _cap_source("-home-u-repo", "old.jsonl")
    excluded = _row("-home-u-repo", "old.jsonl", excluded=True)

    coverage = _ask_coverage([source], rows=(excluded,))

    assert coverage["complete"] is True
    assert coverage["unscanned_sources"] == []
    assert coverage["excluded_rows"] == ["transcript:old"]
    assert source.unscanned is not None  # the diagnostic itself is still a source row


def test_the_cap_row_of_a_transcript_that_is_not_excluded_keeps_the_scan_incomplete(
    scan_limits,
):
    source = _cap_source("-home-u-repo", "live.jsonl")
    live = _row("-home-u-repo", "live.jsonl", excluded=False)
    other_excluded = _row("-home-u-repo", "old.jsonl", excluded=True)  # another file

    coverage = _ask_coverage([source], rows=(live, other_excluded))

    assert coverage["complete"] is False
    assert coverage["unscanned_sources"] == [report.sanitize(source.name)]


def test_the_cap_row_of_a_file_of_another_project_is_not_left_out_by_a_same_named_file(
    scan_limits,
):
    source = _cap_source("-home-u-other", "old.jsonl")
    excluded = _row("-home-u-repo", "old.jsonl", excluded=True)

    assert _ask_coverage([source], rows=(excluded,))["complete"] is False


def test_the_cap_row_of_an_unreadable_capped_file_with_no_row_keeps_the_scan_incomplete(
    scan_limits,
):
    """A last record larger than the cap leaves no readable record and no row to exclude."""
    source = _cap_source("-home-u-repo", "huge.jsonl")

    assert _ask_coverage([source])["complete"] is False


def test_a_last_record_larger_than_the_cap_leaves_no_record_and_a_cap_row(
    sweep_root, scan_limits
):
    raw = _record("2026-11-08T07:00:00Z") + _record(
        "2026-11-08T08:00:00Z", pad=270 * KIB
    )
    sweep_root.transcript(raw=raw)
    sources: list = []

    (tail,) = probes._read_transcripts((sweep_root.root,), sources, None)

    assert (tail.readable, tail.tail_complete) == (False, False)
    assert tail.ask_coverage_unknown is False  # no record: the flag cannot say it
    assert len(_cap_rows(sources)) == 1
    assert _ask_coverage(sources)["complete"] is False


def test_a_budget_spent_after_the_first_chunk_ends_the_read_with_the_budget_row(
    sweep_root, scan_limits, reads, clock, monkeypatch
):
    path = sweep_root.transcript(raw=_no_reply_records(300))
    budget = probes.Budget(clock=clock)

    def spend(
        records,
    ):  # runs after the first chunk: the budget is gone before the second
        clock.advance(100.0)
        return False

    monkeypatch.setattr(probes, "has_human_reply", spend)
    sources: list = []

    (tail,) = probes._read_transcripts((sweep_root.root,), sources, budget)

    assert reads == [16 * KIB]  # the file was read once, one chunk
    assert tail.readable is False
    (row,) = [s for s in sources if s.name == f"transcript {path}"]
    assert row.coverage == "unscanned"
    assert row.unscanned == probes._unscanned(budget.budget_reason())
    assert row.unscanned == "time budget reached (90 s)"  # the skipped-file row's text
    assert not _cap_rows(sources)
    assert _ask_coverage(sources)["complete"] is False


def test_a_file_that_changes_while_the_budget_is_spent_is_not_raised_out_and_read_twice_at_most(
    sweep_root, scan_limits, reads, clock, monkeypatch
):
    reply = {
        "type": "user",
        "uuid": "u-1",
        "sessionId": "s1",
        "timestamp": "2026-11-08T08:00:00Z",
        "message": {"role": "user", "content": [{"type": "text", "text": "Use A."}]},
    }
    raw = _no_reply_records(100) + (json.dumps(reply) + "\n").encode("utf-8")
    path = sweep_root.transcript(raw=raw)  # over 64 KiB, the reply in the last chunk
    budget = probes.Budget(clock=clock)
    keys: list = []

    def changing_key(
        _path,
    ):  # the file differs after the first read, and the budget is gone
        keys.append(1)
        if len(keys) == 2:
            clock.advance(100.0)
        return (len(keys), len(keys))

    monkeypatch.setattr(probes, "_stat_key", changing_key)

    tail, reason = probes._transcript(path, None, budget)

    assert reason == "time budget reached (90 s)"
    assert tail.readable is False
    assert 1 <= len(reads) <= 2  # one try in _stable, at most one re-read
    assert sum(reads) <= 2 * 256 * KIB


@pytest.mark.parametrize(
    ("records", "known"),
    [(100, True), (300, False)],
    ids=["under-the-cap", "over-the-cap"],
)
def test_a_command_message_start_is_no_reply_so_the_read_goes_to_the_cap(
    sweep_root, scan_limits, records, known
):
    """The only user record starts with `<command-message>`, which is no person's reply.

    A plain-text dispatch prompt does count as a reply
    (`test_a_plain_text_dispatch_prompt_counts_as_a_persons_reply` in `test_asks.py`), so the
    read stops at it; this one does not stop the read, so under the cap the read reaches
    byte 0 and is known, and over the cap it stays unknown with the cap row.
    """
    command = {
        "type": "user",
        "uuid": "u-cmd",
        "sessionId": "s1",
        "timestamp": "2026-11-08T07:00:00Z",
        "message": {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "<command-message>sc:implement</command-message>",
                }
            ],
        },
    }
    assert not probes.has_human_reply([command])
    # 20 records (about 22 KB) come first, so the command record is not in the byte-0 chunk:
    # a read that counted it as a reply would stop there and not reach byte 0
    raw = (
        _no_reply_records(20)
        + (json.dumps(command) + "\n").encode("utf-8")
        + _no_reply_records(records)
    )
    sweep_root.transcript(raw=raw)
    sources: list = []

    (tail,) = probes._read_transcripts((sweep_root.root,), sources, None)

    assert tail.tail_complete is known
    assert tail.ask_coverage_unknown is (not known)
    assert bool(_cap_rows(sources)) is (not known)


def test_a_file_that_changes_on_every_read_is_a_conflict_read_three_times_at_most(
    sweep_root, scan_limits, reads, monkeypatch
):
    """INV-001: two tries in `_stable` and one re-read give three reads, so 3 x the cap."""
    path = sweep_root.transcript(raw=_no_reply_records(300))  # over the 256 KiB cap
    keys: list = []

    def always_changing(_path):
        keys.append(1)
        return (len(keys), len(keys))

    monkeypatch.setattr(probes, "_stat_key", always_changing)

    tail, reason = probes._transcript(path, None, None)

    assert reason == "conflict: inconsistent observation"
    assert sum(reads) == 3 * 256 * KIB  # three full-cap reads, no more


def _cut_transcript() -> bytes:
    """A record with no timestamp, then A (07:00:00Z, 100 KiB); the tail starts at B (08:00:00Z)."""
    untimed = b'{"type":"custom-title","customTitle":"t","sessionId":"s1"}\n'
    return (
        untimed
        + _record("2026-11-08T07:00:00Z", pad=100 * KIB)
        + _record("2026-11-08T08:00:00Z")
        + _record("2026-11-08T08:00:30Z", pad=probes.TRANSCRIPT_TAIL - 100 * KIB)
    )


def test_read_transcript_tail_start_ts_is_the_first_timestamped_record_of_a_cut_file(
    sweep_root, cap_at_the_tail
):
    path = sweep_root.transcript(raw=_cut_transcript())

    tail = probes.read_transcript_tail(path)

    assert tail.tail_complete is False
    assert tail.first_record_ts == datetime(2026, 11, 8, 8, 0, 0, tzinfo=UTC)
    assert tail.start_ts == datetime(2026, 11, 8, 7, 0, 0, tzinfo=UTC)


def test_read_transcript_tail_start_ts_is_none_when_the_tail_is_complete(sweep_root):
    path = sweep_root.transcript(stamps=("2026-11-08T07:00:00Z",))

    assert probes.read_transcript_tail(path).start_ts is None


def test_read_transcript_tail_start_ts_is_none_when_the_first_record_is_over_the_head(
    sweep_root, cap_at_the_tail, monkeypatch
):
    monkeypatch.setattr(probes, "TRANSCRIPT_HEAD", 64 * KIB)
    path = sweep_root.transcript(raw=_cut_transcript())

    tail = probes.read_transcript_tail(path)

    assert tail.tail_complete is False
    assert tail.start_ts is None


def test_worker_show_reads_the_pane_key():
    show = {
        "dispatch": {
            "id": DISPATCH,
            "assigneeHandle": "term_x",
            "assigneePaneKey": "tab1:leaf1",
        }
    }

    obs = probes.parse_worker_show(RUN, {"dispatchId": DISPATCH}, show)

    assert (obs.session_join, obs.pane_key) == ("term_x", "tab1:leaf1")
    assert (
        probes.parse_worker_show(RUN, {"dispatchId": DISPATCH}, None).pane_key is None
    )


def test_collect_joins_a_worker_whose_worktree_is_gone_by_its_pane_key(
    sweep_root, patch_orca, patch_git, clock
):
    # Causes 1 and 2 of the sweep join: the worktree folder no longer exists (so it is not in
    # ``worktree ps``) and Orca gave the tab a new handle; only the pane key still matches.
    gone = _FIXTURE_W[0] / "wt-gone"
    _stock_run(patch_orca, RUN1, _rows([did(1)], path=gone))
    show = _show_result(
        did(1), RUN1, assigneeHandle="term_new", assigneePaneKey="tab1:leaf1"
    )
    show["worker"] = {"worktreeId": _worker_id(gone)}
    patch_orca.respond(ws(did(1)), show)
    _stock_ps(patch_orca)
    transcript = sweep_root.transcript(
        "sess-gone",
        stamps=("2026-11-08T07:30:00Z", "2026-11-08T07:45:00Z"),
        worktree=gone,
    )
    sweep_root.tab_entry("tab1+leaf1", "sess-gone", gone, "term_old")

    inp = _collect(sweep_root, clock)
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))

    assert [t.session_id for t in inp.transcripts] == ["sess-gone"]
    (worker,) = [c for c in result.rows if c.row.row_id == f"orca:{did(1)}"]
    assert worker.row.transcript_path == transcript
    assert worker.row.person_started is False


def test_collect_joins_every_scoped_worker_through_a_tab_map_that_holds_their_handles(
    sweep_root, patch_orca, patch_git, clock
):
    # Issue 1279: the tab map holds each scoped worker (session id, launch folder, the handle
    # ``worker-show`` gives) and the worktrees are gone, so only the worker's own folder leads
    # to its transcript. Made-up ids; counts are all that is checked.
    folders = [_FIXTURE_W[0] / "wt-gone-a", _FIXTURE_W[0] / "wt-gone-b"]
    ids = [did(1), did(2)]
    rows = [
        {
            "dispatchId": d,
            "taskId": f"task_{i}",
            "dispatchStatus": "completed",
            "resource": {"worktreeId": _worker_id(f)},
        }
        for i, (d, f) in enumerate(zip(ids, folders))
    ]
    _stock_run(patch_orca, RUN1, rows)
    transcripts = {}
    for i, (d, folder) in enumerate(zip(ids, folders)):
        show = _show_result(d, RUN1, assigneeHandle=f"term_tab_{i}")
        show["worker"] = {"worktreeId": _worker_id(folder)}
        patch_orca.respond(ws(d), show)
        transcripts[d] = sweep_root.transcript(
            f"sess-tab-{i}",
            stamps=("2026-11-08T07:30:00Z", "2026-11-08T07:45:00Z"),
            worktree=folder,
        )
        sweep_root.tab_entry(
            f"tab{i}+leaf{i}", f"sess-tab-{i}", folder, f"term_tab_{i}"
        )
    _stock_ps(patch_orca)

    inp = _collect(sweep_root, clock)
    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))

    assert len(inp.tab_map) == 2
    assert len(inp.transcripts) == 2
    joined = {
        c.row.row_id: c.row.transcript_path
        for c in result.rows
        if c.row.row_id.startswith("orca:")
    }
    assert joined == {f"orca:{d}": transcripts[d] for d in ids}


def test_worker_show_dispatch_times_sqlite_form():
    show = {
        "dispatch": {
            "id": DISPATCH,
            "dispatchedAt": "2026-11-08 07:00:00",
            "completedAt": None,
            "status": "dispatched",
        }
    }

    obs = probes.parse_worker_show(RUN, {"dispatchId": DISPATCH}, show)

    assert obs.dispatch_started == datetime(2026, 11, 8, 7, 0, 0, tzinfo=UTC)
    assert obs.dispatch_started.tzinfo is not None
    assert obs.dispatch_ended is None
    assert obs.dispatch_status == "dispatched"


def test_worker_show_dispatch_times_iso_z_form():
    show = {
        "dispatch": {
            "id": DISPATCH,
            "dispatchedAt": "2026-11-08T07:00:00.123Z",
            "completedAt": "2026-11-08T08:00:00Z",
            "status": "completed",
        }
    }

    obs = probes.parse_worker_show(RUN, {"dispatchId": DISPATCH}, show)

    assert obs.dispatch_started == datetime(2026, 11, 8, 7, 0, 0, 123000, tzinfo=UTC)
    assert obs.dispatch_ended == datetime(2026, 11, 8, 8, 0, 0, tzinfo=UTC)
    assert obs.dispatch_started.utcoffset() == timedelta(0)
    assert obs.dispatch_ended.utcoffset() == timedelta(0)


@pytest.mark.parametrize(
    "dispatch",
    [
        {"id": DISPATCH, "status": "dispatched"},
        {"id": DISPATCH, "dispatchedAt": "yesterday", "completedAt": "soon"},
    ],
    ids=["no-times", "bad-times"],
)
def test_worker_show_dispatch_times_missing_or_bad(dispatch):
    obs = probes.parse_worker_show(
        RUN, {"dispatchId": DISPATCH}, {"dispatch": dispatch}
    )

    assert obs.dispatch_started is None
    assert obs.dispatch_ended is None
    assert obs.dispatch == DISPATCH


# --- Issue 954, Task 1: the shared status helper and the shared kept-copy names -------------------


def test_contract_status_returns_the_stripped_status_of_a_usable_contract():
    assert probes.contract_status("worker_status: '  succeeded  '\n") == "succeeded"
    assert probes.contract_status("worker_status: blocked\nreason: x\n") == "blocked"


@pytest.mark.parametrize(
    "text",
    [
        "worker_status: [unclosed\n",  # invalid YAML
        "- worker_status: succeeded\n",  # a list document
        "just a scalar\n",  # a scalar document
        "reason: no status here\n",  # a missing key
        "worker_status: ''\n",  # an empty string
        "worker_status: 7\n",  # a non-string status
        "worker_status: '   '\n",  # blank after the strip
    ],
    ids=[
        "invalid-yaml",
        "list-document",
        "scalar-document",
        "missing-key",
        "empty-string",
        "non-string",
        "blank-string",
    ],
)
def test_contract_status_is_none_for_everything_else(text):
    assert probes.contract_status(text) is None


def test_kept_copy_names_are_shared_and_a_record_defaults_to_an_original():
    from superclaude.cli.sweep import models

    assert models.RUN_CONTRACTS_DIR == ".dev/run-contracts"
    assert models.RECEIPT_FILE == "receipt.yaml"
    assert models.RECEIPT_KEYS == (
        "dispatch_id",
        "run_id",
        "task_id",
        "source_path",
        "sha256",
        "source_mtime_ns",
        "kept_at",
        "admitted_status",
    )
    assert models.ContractRecord(Path("x"), "succeeded").kept_dispatch is None


# --- Issue 954, Task 5: the kept-copy fallback of ``_read_contracts`` -----------------------------------

KEPT_NS = 1_700_000_000_123_456_789


def _kept_world(sweep_root, tmp_path, name="gone"):
    """A removed worktree path (never created) and the brief text naming a contract inside it."""
    gone = tmp_path / name
    original = f"{gone}/.dev/y/return-contract.yaml"
    return gone, original, f"write {original}"


def _write_kept(
    sweep_root,
    original,
    *,
    dispatch=None,
    run=RUN1,
    copy_text="worker_status: succeeded\nreason: done\n",
    receipt=None,
    omit=(),
    folder_for=None,
):
    """Write ``.dev/run-contracts/<dispatch>/`` with a copy and a receipt that agree, then apply changes."""
    import hashlib

    import yaml

    dispatch = dispatch or did(1)
    folder = sweep_root.root / ".dev" / "run-contracts" / (folder_for or dispatch)
    folder.mkdir(parents=True)
    data = copy_text.encode("utf-8")
    (folder / "return-contract.yaml").write_bytes(data)
    body = {
        "dispatch_id": dispatch,
        "run_id": run,
        "task_id": None,
        "source_path": original,
        "sha256": hashlib.sha256(data).hexdigest(),
        "source_mtime_ns": KEPT_NS,
        "kept_at": "2026-10-31T00:00:00Z",
        "admitted_status": "succeeded",
    }
    body.update(receipt or {})
    for key in omit:
        body.pop(key)
    (folder / "receipt.yaml").write_text(
        yaml.safe_dump(body, sort_keys=False), encoding="utf-8"
    )
    return folder


# Task 6: a dispatch window that holds the receipt's ``kept_at`` of ``_write_kept``
# (2026-10-31T00:00:00Z), so an accepted copy carries the plain ``read (kept copy)`` text.
WINDOW = {
    "dispatch_started": datetime(2026, 10, 30, tzinfo=timezone.utc),
    "dispatch_ended": datetime(2026, 10, 30, 23, tzinfo=timezone.utc),
}


def _read_kept_rows(sweep_root, text, worktree, rows=None):
    obs = rows or [
        probes.OrcaObservation(
            run=RUN1,
            dispatch=did(1),
            worktree_path=str(worktree),
            task_spec_text=text,
            **WINDOW,
        )
    ]
    sources: list = []
    records = probes._read_contracts(
        obs, (sweep_root.root,), NOW_T, sources, root=sweep_root.root.resolve()
    )
    return records, sources


def test_a_valid_kept_copy_is_read_when_the_worktree_is_gone(sweep_root, tmp_path):
    gone, original, text = _kept_world(sweep_root, tmp_path)
    _write_kept(sweep_root, original)

    records, sources = _read_kept_rows(sweep_root, text, gone)

    assert len(records) == 1
    assert records[0].kept_dispatch == did(1)
    assert records[0].worker_status == "succeeded"
    assert records[0].mtime == datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(
        microseconds=KEPT_NS // 1000
    )
    assert [(s.name, s.coverage, s.unscanned) for s in sources] == [
        (f"contract {did(1)}", "read (kept copy)", None)
    ]


def test_without_a_root_the_kept_copy_is_never_looked_for(sweep_root, tmp_path):
    gone, original, text = _kept_world(sweep_root, tmp_path)
    _write_kept(sweep_root, original)
    obs = [
        probes.OrcaObservation(
            run=RUN1, dispatch=did(1), worktree_path=str(gone), task_spec_text=text
        )
    ]
    sources: list = []

    records = probes._read_contracts(obs, (sweep_root.root,), NOW_T, sources)

    assert records == ()
    assert [s.unscanned for s in sources] == [probes.WORKTREE_GONE_REASON]


def test_a_removed_worktree_under_an_allowed_root_still_gets_its_kept_copy(sweep_root):
    # Orca may place a worktree inside an allowed root. Its contract path is then not "outside
    # root"; removal must still be seen, or the kept copy is never looked for.
    gone = sweep_root.root / "nested-gone"
    original = f"{gone}/.dev/y/return-contract.yaml"
    _write_kept(sweep_root, original)

    records, sources = _read_kept_rows(sweep_root, f"write {original}", gone)

    assert [r.kept_dispatch for r in records] == [did(1)]
    assert [(s.name, s.coverage, s.unscanned) for s in sources] == [
        (f"contract {did(1)}", "read (kept copy)", None)
    ]


def test_a_removed_nested_worktree_with_no_kept_copy_adds_no_row(sweep_root):
    gone = sweep_root.root / "nested-gone"

    records, sources = _read_kept_rows(
        sweep_root, f"write {gone}/.dev/y/return-contract.yaml", gone
    )

    assert records == ()
    assert sources == []


def test_a_live_nested_worktree_without_a_contract_never_looks_for_a_kept_copy(
    sweep_root,
):
    # The worktree still exists and its contract is simply not written yet: not a source, and a
    # kept copy of that dispatch (stale or forged) must not be read.
    live = sweep_root.root / "nested-live"
    live.mkdir()
    original = f"{live}/.dev/y/return-contract.yaml"
    _write_kept(sweep_root, original)

    records, sources = _read_kept_rows(sweep_root, f"write {original}", live)

    assert records == ()
    assert sources == []


def test_no_kept_folder_leaves_the_worktree_gone_row_as_before(sweep_root, tmp_path):
    gone, original, text = _kept_world(sweep_root, tmp_path)

    records, sources = _read_kept_rows(sweep_root, text, gone)

    assert records == ()
    assert [(s.coverage, s.unscanned) for s in sources] == [
        ("unscanned", probes.WORKTREE_GONE_REASON)
    ]


REFUSALS = {
    "hash-mismatch": (
        {"receipt": {"sha256": "0" * 64}},
        "kept copy refused: hash mismatch",
    ),
    "wrong-dispatch": (
        {"receipt": {"dispatch_id": "ctx_00000000000f"}},
        "kept copy refused: dispatch id mismatch",
    ),
    "wrong-run": (
        {"run": "run_00000000000f"},
        "kept copy refused: run id mismatch",
    ),
    "source-not-named": (
        {"receipt": {"source_path": "/elsewhere/return-contract.yaml"}},
        "kept copy refused: source path not named in the brief",
    ),
    "invalid-yaml": (
        {"copy_text": "worker_status: [unclosed\n"},
        "kept copy refused: copy has no usable worker_status",
    ),
    "list-document": (
        {"copy_text": "- worker_status: succeeded\n"},
        "kept copy refused: copy has no usable worker_status",
    ),
    "missing-status": (
        {"copy_text": "reason: nothing\n"},
        "kept copy refused: copy has no usable worker_status",
    ),
    "status-differs": (
        {"receipt": {"admitted_status": "failed"}},
        "kept copy refused: status differs from admitted status",
    ),
    "kept-at-not-a-string": (
        {"receipt": {"kept_at": datetime(2026, 10, 31, tzinfo=timezone.utc)}},
        "kept copy refused: kept_at is not a time",
    ),
    "kept-at-garbage": (
        {"receipt": {"kept_at": "yesterday"}},
        "kept copy refused: kept_at is not a time",
    ),
    "receipt-missing-key": (
        {"omit": ("sha256",)},
        "kept copy refused: receipt not readable",
    ),
    "receipt-bad-type": (
        {"receipt": {"source_mtime_ns": "soon"}},
        "kept copy refused: receipt not readable",
    ),
    "oversize-copy": (
        {"copy_text": "worker_status: succeeded\n" + "#" * (1024 * 1024)},
        "kept copy refused: too large",
    ),
}


@pytest.mark.parametrize("case", list(REFUSALS), ids=list(REFUSALS))
def test_a_kept_copy_that_fails_a_check_is_refused_with_its_own_reason(
    sweep_root, tmp_path, case
):
    changes, reason = REFUSALS[case]
    gone, original, text = _kept_world(sweep_root, tmp_path)
    _write_kept(sweep_root, original, **changes)

    records, sources = _read_kept_rows(sweep_root, text, gone)

    assert records == ()
    assert [(s.coverage, s.unscanned) for s in sources] == [("unscanned", reason)]


def test_a_prior_dispatchs_copy_in_this_dispatchs_folder_is_refused(
    sweep_root, tmp_path
):
    gone, original, text = _kept_world(sweep_root, tmp_path)
    # The copy and receipt of dispatch 2, placed in the folder of dispatch 1.
    _write_kept(sweep_root, original, dispatch=did(2), folder_for=did(1))

    records, sources = _read_kept_rows(sweep_root, text, gone)

    assert records == ()
    assert [s.unscanned for s in sources] == ["kept copy refused: dispatch id mismatch"]


def test_a_symlinked_copy_a_symlinked_receipt_and_a_symlinked_folder_are_refused(
    sweep_root, tmp_path
):
    gone, original, text = _kept_world(sweep_root, tmp_path)
    folder = _write_kept(sweep_root, original)
    real = folder / "return-contract.yaml"
    moved = folder / "real-copy"
    real.rename(moved)
    real.symlink_to(moved)
    records, sources = _read_kept_rows(sweep_root, text, gone)
    assert records == ()
    assert [s.unscanned for s in sources] == ["kept copy refused: symlink"]

    real.unlink()
    moved.rename(real)
    receipt = folder / "receipt.yaml"
    receipt_real = folder / "receipt-real"
    receipt.rename(receipt_real)
    receipt.symlink_to(receipt_real)
    _, sources = _read_kept_rows(sweep_root, text, gone)
    assert [s.unscanned for s in sources] == ["kept copy refused: symlink"]

    receipt.unlink()
    receipt_real.rename(receipt)
    aside = folder.with_name("aside")
    folder.rename(aside)
    folder.symlink_to(aside, target_is_directory=True)
    _, sources = _read_kept_rows(sweep_root, text, gone)
    # The task text fixes the reason of a folder that is not a real directory inside the root.
    assert [s.unscanned for s in sources] == ["kept copy refused: outside root"]


def test_a_dispatch_id_that_is_not_an_id_never_looks_for_a_kept_folder(
    sweep_root, tmp_path
):
    gone, original, text = _kept_world(sweep_root, tmp_path)
    (sweep_root.root / ".dev" / "run-contracts").mkdir(parents=True)
    rows = [
        probes.OrcaObservation(
            run=RUN1, dispatch="", worktree_path=str(gone), task_spec_text=text
        )
    ]

    records, sources = _read_kept_rows(sweep_root, text, gone, rows)

    assert records == ()
    assert [(s.coverage, s.unscanned) for s in sources] == [
        ("unscanned", probes.WORKTREE_GONE_REASON)
    ]


def test_a_kept_folder_outside_the_root_is_refused(sweep_root, tmp_path):
    gone, original, text = _kept_world(sweep_root, tmp_path)
    outside = tmp_path / "outside"
    (outside / did(1)).mkdir(parents=True)
    (sweep_root.root / ".dev").mkdir()
    (sweep_root.root / ".dev" / "run-contracts").symlink_to(
        outside, target_is_directory=True
    )

    records, sources = _read_kept_rows(sweep_root, text, gone)

    assert records == ()
    assert [s.unscanned for s in sources] == ["kept copy refused: outside root"]


def test_a_read_that_changes_midway_is_a_refusal_not_an_exception(
    sweep_root, tmp_path, monkeypatch
):
    gone, original, text = _kept_world(sweep_root, tmp_path)
    _write_kept(sweep_root, original)

    def unstable(path, read, budget=None):
        raise probes.ReadFailed("conflict: inconsistent observation")

    monkeypatch.setattr(probes, "_stable", unstable)

    records, sources = _read_kept_rows(sweep_root, text, gone)

    assert records == ()
    assert [s.unscanned for s in sources] == ["kept copy refused: not readable"]


def test_an_accepted_copy_leaves_no_other_unscanned_row_for_its_dispatch(
    sweep_root, tmp_path
):
    gone, original, _ = _kept_world(sweep_root, tmp_path)
    _write_kept(sweep_root, original)
    # A second candidate path outside the root would add an "outside root" row of its own.
    text = f"write {original} and /elsewhere/.dev/z/return-contract.yaml"

    records, sources = _read_kept_rows(sweep_root, text, gone)

    assert len(records) == 1
    assert [(s.coverage, s.unscanned) for s in sources] == [("read (kept copy)", None)]


def test_a_refused_copy_leaves_exactly_one_row_for_its_dispatch(sweep_root, tmp_path):
    gone, original, _ = _kept_world(sweep_root, tmp_path)
    _write_kept(sweep_root, original, receipt={"sha256": "0" * 64})
    text = f"write {original} and /elsewhere/.dev/z/return-contract.yaml"

    records, sources = _read_kept_rows(sweep_root, text, gone)

    assert records == ()
    assert len(sources) == 1


def test_a_live_original_beside_a_kept_copy_wins(sweep_root, tmp_path):
    original = sweep_root.root / ".dev" / "y" / "return-contract.yaml"
    original.parent.mkdir(parents=True)
    original.write_text("worker_status: succeeded\n", encoding="utf-8")
    _write_kept(sweep_root, str(original))
    text = f"write {original}"

    records, sources = _read_kept_rows(sweep_root, text, sweep_root.root)

    assert [r.kept_dispatch for r in records] == [None]
    assert [(s.coverage, s.unscanned) for s in sources] == [("read", None)]


def test_two_runs_sharing_one_worktree_path_look_up_only_their_own_dispatch(
    sweep_root, tmp_path
):
    gone, original, text = _kept_world(sweep_root, tmp_path)
    _write_kept(sweep_root, original, dispatch=did(1))
    run2 = "run_000000000002"
    rows = [
        probes.OrcaObservation(
            run=RUN1,
            dispatch=did(1),
            worktree_path=str(gone),
            task_spec_text=text,
            **WINDOW,
        ),
        probes.OrcaObservation(
            run=run2, dispatch=did(2), worktree_path=str(gone), task_spec_text=text
        ),
    ]

    records, sources = _read_kept_rows(sweep_root, text, gone, rows)

    assert [r.kept_dispatch for r in records] == [did(1)]
    assert [(s.name, s.coverage, s.unscanned) for s in sources] == [
        (f"contract {did(1)}", "read (kept copy)", None),
        (f"contract {did(2)}", "unscanned", probes.WORKTREE_GONE_REASON),
    ]


def test_two_dispatches_with_copies_each_keep_their_own_record(sweep_root, tmp_path):
    gone, original, text = _kept_world(sweep_root, tmp_path)
    _write_kept(sweep_root, original, dispatch=did(1))
    _write_kept(sweep_root, original, dispatch=did(2), run="run_000000000002")
    rows = [
        probes.OrcaObservation(
            run=RUN1, dispatch=did(1), worktree_path=str(gone), task_spec_text=text
        ),
        probes.OrcaObservation(
            run="run_000000000002",
            dispatch=did(2),
            worktree_path=str(gone),
            task_spec_text=text,
        ),
    ]

    records, _ = _read_kept_rows(sweep_root, text, gone, rows)

    assert sorted(r.kept_dispatch for r in records) == [did(1), did(2)]


def test_keep_then_read_round_trip_with_the_real_writer(sweep_root, tmp_path):
    from click.testing import CliRunner

    from superclaude.cli.contract import contract_group

    gone, original, text = _kept_world(sweep_root, tmp_path)
    Path(original).parent.mkdir(parents=True)
    Path(original).write_text(
        "worker_status: succeeded\nreason: done\n", encoding="utf-8"
    )
    result = CliRunner().invoke(
        contract_group,
        [
            "keep",
            "--root",
            str(sweep_root.root),
            "--dispatch",
            did(1),
            "--run",
            RUN1,
            "--from",
            original,
        ],
    )
    assert result.exit_code == 0, result.output
    shutil.rmtree(gone)  # the worktree is removed

    # The writer stamps the real clock, so this row carries no dispatch times: the window check is
    # skipped and the row says so (Task 6). A fixed window could never hold a real-clock kept_at.
    rows = [
        probes.OrcaObservation(
            run=RUN1, dispatch=did(1), worktree_path=str(gone), task_spec_text=text
        )
    ]
    records, sources = _read_kept_rows(sweep_root, text, gone, rows)

    assert [r.kept_dispatch for r in records] == [did(1)]
    assert [(s.coverage, s.unscanned) for s in sources] == [
        ("read (kept copy; window check skipped: dispatch_ended absent)", None)
    ]


# --- Issue 954, Task 6: ``kept_at`` must fall in the dispatch window -----------------------------------

KEPT_AT = datetime(
    2026, 10, 31, tzinfo=timezone.utc
)  # the receipt's kept_at in _write_kept


def _window_read(sweep_root, tmp_path, **times):
    gone, original, text = _kept_world(sweep_root, tmp_path)
    shutil.rmtree(sweep_root.root / ".dev" / "run-contracts", ignore_errors=True)
    _write_kept(sweep_root, original)
    rows = [
        probes.OrcaObservation(
            run=RUN1,
            dispatch=did(1),
            worktree_path=str(gone),
            task_spec_text=text,
            **times,
        )
    ]
    return _read_kept_rows(sweep_root, text, gone, rows)


def _shown(sources):
    return [(s.coverage, s.unscanned) for s in sources]


def test_the_slack_is_the_owner_stated_24_hours():
    assert probes.KEPT_AT_SLACK == timedelta(hours=24)


def test_a_copy_inside_the_window_is_accepted_with_the_plain_label(
    sweep_root, tmp_path
):
    records, sources = _window_read(sweep_root, tmp_path, **WINDOW)

    assert len(records) == 1
    assert _shown(sources) == [("read (kept copy)", None)]


def test_a_copy_before_dispatch_started_is_refused(sweep_root, tmp_path):
    records, sources = _window_read(
        sweep_root,
        tmp_path,
        dispatch_started=KEPT_AT + timedelta(seconds=1),
        dispatch_ended=KEPT_AT + timedelta(hours=1),
    )

    assert records == ()
    assert _shown(sources) == [
        ("unscanned", "kept copy refused: kept_at outside the dispatch window")
    ]


def test_a_copy_after_dispatch_ended_plus_the_slack_is_refused_and_the_edge_is_inclusive(
    sweep_root, tmp_path
):
    ended = KEPT_AT - probes.KEPT_AT_SLACK  # kept_at is exactly ended + slack
    started = ended - timedelta(hours=1)
    records, sources = _window_read(
        sweep_root, tmp_path, dispatch_started=started, dispatch_ended=ended
    )
    assert len(records) == 1
    assert _shown(sources) == [("read (kept copy)", None)]

    one_second_later = ended - timedelta(seconds=1)
    records, sources = _window_read(
        sweep_root,
        tmp_path / "again",
        dispatch_started=started,
        dispatch_ended=one_second_later,
    )
    assert records == ()
    assert _shown(sources) == [
        ("unscanned", "kept copy refused: kept_at outside the dispatch window")
    ]


def test_a_row_with_no_dispatch_ended_is_accepted_with_the_exact_skip_text(
    sweep_root, tmp_path
):
    records, sources = _window_read(sweep_root, tmp_path)

    assert len(records) == 1
    assert _shown(sources) == [
        ("read (kept copy; window check skipped: dispatch_ended absent)", None)
    ]


def test_only_an_absent_end_skips_the_check_a_present_start_alone_does_not_refuse(
    sweep_root, tmp_path
):
    # The start is after kept_at, but with no end the whole check is skipped (the issue's rule).
    records, sources = _window_read(
        sweep_root, tmp_path, dispatch_started=KEPT_AT + timedelta(days=5)
    )

    assert len(records) == 1
    assert _shown(sources) == [
        ("read (kept copy; window check skipped: dispatch_ended absent)", None)
    ]


def test_a_row_with_an_end_and_no_start_checks_the_upper_bound_and_says_start_unknown(
    sweep_root, tmp_path
):
    inside = KEPT_AT - timedelta(hours=1)  # kept_at is before ended + slack
    records, sources = _window_read(sweep_root, tmp_path, dispatch_ended=inside)
    assert len(records) == 1
    assert _shown(sources) == [("read (kept copy; window start unknown)", None)]
    assert "dispatch_ended absent" not in sources[0].coverage

    too_early = KEPT_AT - probes.KEPT_AT_SLACK - timedelta(seconds=1)
    records, sources = _window_read(
        sweep_root, tmp_path / "again", dispatch_ended=too_early
    )
    assert records == ()
    assert _shown(sources) == [
        ("unscanned", "kept copy refused: kept_at outside the dispatch window")
    ]
    assert "dispatch_ended absent" not in str(sources)


def test_bind_run_fails_open_when_the_orca_argv_is_refused(
    fake_run, clock, monkeypatch
):
    # Issue 1324 item (b): the allowlist raises ValueError before any process starts. The ask path
    # catches only BindingError, so bind_run must turn the refusal into one that says "Orca
    # unavailable" (never "no Run bound", which lets the project lookup go on).
    monkeypatch.setattr(
        probes,
        "ALLOWED_ORCA",
        tuple(t for t in probes.ALLOWED_ORCA if tuple(t) != RUN_CURRENT),
    )
    with pytest.raises(probes.BindingError) as exc:
        probes.bind_run(probes.Budget(clock=clock))
    assert str(exc.value).startswith("Orca unavailable")
    assert not str(exc.value).startswith("no Run bound")
    assert fake_run.calls == []  # no process was started


# --- Concise worker-list rows: only a top-level ``workspace`` string (issue 1614) ---------

_OLD = {"resource": {"worktreeId": "r::/w/a"}}
_MID = {"projection": {"workspace": {"id": "p::/w/b"}}}
_NEW = {"workspace": "u::/w/c"}
_FIXTURE_ROW = _captured("captured-worker-list-concise.json")["result"]["workers"][0]


@pytest.mark.parametrize(
    ("row", "path"),
    [
        (_FIXTURE_ROW, "/home/user/workspaces/worktrees/IronClaude/issue-701"),
        (_OLD, "/w/a"),
        (_MID, "/w/b"),
        (_NEW, "/w/c"),
        ({**_OLD, **_MID, **_NEW}, "/w/a"),  # the first existing source wins
        ({**_MID, **_NEW}, "/w/b"),
        ({"workspace": 7}, None),
        ({"workspace": "no-separator"}, None),
        ({"workspace": "u::relative/path"}, None),
    ],
)
def test_list_row_path_reads_resource_then_projection_then_workspace(row, path):
    assert probes._list_row_path(row) == path


@pytest.mark.parametrize(
    ("path", "workspace", "trusted", "counted"),
    [
        (None, True, True, False),  # concise rows inside the project: the Run is tied
        (None, False, False, True),  # no readable path: counted, the Run never named
        ("/elsewhere/wt", True, False, False),  # valid paths outside: no trace
    ],
)
def test_ledger_run_with_concise_rows(
    sweep_root, patch_orca, patch_git, clock, path, workspace, trusted, counted
):
    has = {"workspace": _worker_id(path)} if workspace else {}
    rows = [{"dispatchId": did(n), "taskId": f"task_{n}", **has} for n in (1, 2)]
    _stock_run(patch_orca, RUN1, rows)
    _stock_ps(patch_orca)
    ctx = replace(
        _ctx(sweep_root.root, (RUN1,)), bound_runs=(), run_source="Run ledger"
    )

    inp = probes.collect(ctx, (RUN1,), sweep_root.root, probes.Budget(clock=clock))

    assert (RUN1 in (inp.trusted_runs or ())) is trusted
    pathless = [s.coverage for s in inp.sources if s.name == "orca worker rows"]
    assert pathless == (["2 without a worktree path"] if counted else [])
    assert trusted or not [s for s in inp.sources if RUN1 in s.name]


def test_cut_worker_page_of_an_unreadable_ledger_run_sets_truncated(
    sweep_root, patch_orca, patch_git, clock
):
    rows = [{"dispatchId": did(n), "taskId": f"task_{n}"} for n in (1, 2)]
    page = {"limit": 2, "total": 4, "hasMore": True, "nextCursor": "c1"}
    patch_orca.respond(wl(RUN1), {"workers": rows, "page": page})  # page 2 fails
    _stock_ps(patch_orca)
    ctx = replace(
        _ctx(sweep_root.root, (RUN1,)), bound_runs=(), run_source="Run ledger"
    )

    inp = probes.collect(ctx, (RUN1,), sweep_root.root, probes.Budget(clock=clock))

    assert inp.truncated is True
    assert RUN1 not in str([(s.name, s.coverage, s.unscanned) for s in inp.sources])


# --- Progress inputs (issue 1099, Task 6) -----------------------------------------------

PKG_ID = "TASK-WF-testPkg-20261223-000000"
PIN_SOURCE = "# Summary: source\n"


def _managed_package(sweep_root, ledger_body: str | None = ""):
    """A managed to-do package: plan, ``source.md``, contract and a pinned ledger."""
    import hashlib

    plan = (
        f"---\nschema: workflow-plan/1.2\nslug: {PKG_ID}\n---\n\n"
        "## Task 1: one\n\nbody\n\n## Task 2: two\n\nbody\n"
    )
    header = "# implement ledger — source: ./plan.md — created: 2026-12-23T00:00:00Z\n"
    pin = (
        f"PLAN: sha256={hashlib.sha256(plan.encode()).hexdigest()} "
        f"source_sha256={hashlib.sha256(PIN_SOURCE.encode()).hexdigest()}\n"
    )
    ledger = None if ledger_body is None else header + pin + ledger_body
    folder = sweep_root.package(PKG_ID, ledger=ledger)
    (folder / f"{PKG_ID}.md").write_text(plan, encoding="utf-8")
    (folder / "source.md").write_text(PIN_SOURCE, encoding="utf-8")
    (folder / "return-contract.yaml").write_text(
        f'contract_version: "1.1"\nslug: {PKG_ID}\nstatus: success\n', encoding="utf-8"
    )
    return folder


def _status(patch_git, sweep_root, branch="main", changed=()):
    body = f"## {branch}\0" + "".join(f"?? {p}\0" for p in changed)
    patch_git.respond(sweep_root.root, body)


def _stage_file(root: Path, kind: str) -> None:
    folder = root / ".dev" / "issues" / "7"
    folder.mkdir(parents=True)
    target = folder / "stage.md"
    if kind == "fifo":
        os.mkfifo(target)
    elif kind == "symlink":
        real = folder / "real.txt"
        real.write_text("stage: submit\n", encoding="utf-8")
        target.symlink_to(real)
    elif kind == "long":
        target.write_text("stage: submit\n" + "x" * 300, encoding="utf-8")
    elif kind == "bad-line":
        target.write_text("Stage: Submit\n", encoding="utf-8")
    elif kind == "submit":
        target.write_text("stage: submit\nsecond line is ignored\n", encoding="utf-8")


@pytest.mark.parametrize("kind", ["fifo", "symlink", "long", "bad-line", "submit"])
def test_the_stage_file_is_read_only_when_it_is_a_short_regular_file(
    sweep_root, patch_git, clock, kind
):
    _stage_file(sweep_root.root, kind)
    _status(patch_git, sweep_root, branch="issue-7")

    state, _row = probes.read_worktree(sweep_root.root, probes.Budget(clock=clock))

    facts = state.progress
    assert facts is not None
    if kind == "submit":
        assert (facts.stage_word, facts.reason) == ("submit", None)
        assert facts.active is False  # a stage file alone is finished-or-idle evidence
    else:
        assert (facts.stage_word, facts.reason) == (None, "stage-unreadable")


def test_a_worktree_with_no_stage_file_and_no_package_has_no_word_and_no_reason(
    sweep_root, patch_git, clock
):
    _status(patch_git, sweep_root, branch="issue-7")

    state, _row = probes.read_worktree(sweep_root.root, probes.Budget(clock=clock))

    assert state.progress.stage_word is None
    assert state.progress.reason == "no-evidence" and state.progress.active is None


def _bound_status(patch_git, sweep_root):
    _status(
        patch_git,
        sweep_root,
        changed=(f".dev/tasks/to-do/{PKG_ID}/progress.md",),
    )


def test_a_ledger_that_changes_during_the_pair_read_conflicts_after_one_retry(
    sweep_root, patch_git, clock, monkeypatch
):
    folder = _managed_package(sweep_root)
    _bound_status(patch_git, sweep_root)
    reads_of_ledger: list[int] = []
    real = probes._read_regular

    def churning(path, root, limit):
        data = real(path, root, limit)
        if path.name == "progress.md" and path.parent == folder:
            reads_of_ledger.append(1)
            with open(path, "a", encoding="utf-8") as handle:
                handle.write("# churn\n")
        return data

    monkeypatch.setattr(probes, "_read_regular", churning)

    state, _row = probes.read_worktree(sweep_root.root, probes.Budget(clock=clock))

    (package,) = state.progress.packages
    assert (package.state, package.tasks) == ("conflict", None)
    assert len(reads_of_ledger) == 2  # the first read and exactly one retry


def test_a_set_that_settles_on_the_retry_is_measured(
    sweep_root, patch_git, clock, monkeypatch
):
    folder = _managed_package(sweep_root)
    _bound_status(patch_git, sweep_root)
    real = probes._read_regular
    seen: list[int] = []

    def touch_once(path, root, limit):
        data = real(path, root, limit)
        if path.name == "progress.md" and path.parent == folder:
            seen.append(1)
            if len(seen) == 1:  # the file changes once, so the retry sees a stable set
                stamp = path.stat().st_mtime_ns + 5_000_000_000
                os.utime(path, ns=(stamp, stamp))
        return data

    monkeypatch.setattr(probes, "_read_regular", touch_once)

    state, _row = probes.read_worktree(sweep_root.root, probes.Budget(clock=clock))

    (package,) = state.progress.packages
    assert package.state == "ok" and package.tasks is not None
    assert (package.tasks.total, package.tasks.complete) == (2, 0)
    assert len(seen) == 2


FAILED_EXITS = ["not-readable", "budget-spent", "filter", "git-failed"]


@pytest.mark.parametrize("exit_name", FAILED_EXITS)
def test_each_failed_worktree_exit_gives_unknown_facts_and_starts_no_progress_read(
    sweep_root, patch_git, clock, monkeypatch, exit_name
):
    from superclaude.contracts import progress as progress_contract

    _managed_package(sweep_root)
    _stage_file(sweep_root.root, "submit")
    path = sweep_root.root
    budget = probes.Budget(clock=clock)
    expected = "unscanned-budget"
    if exit_name == "not-readable":
        path = sweep_root.root / "gone"
        expected = "worktree-not-readable"
    elif exit_name == "budget-spent":
        budget = probes.Budget(total_s=0.5, clock=clock)
    elif exit_name == "filter":
        monkeypatch.setattr(probes, "_filter_blocks_status", lambda p, t: (True, None))
        expected = "git-filter-blocked"
    _status(patch_git, sweep_root, branch="issue-7")
    if exit_name == "git-failed":
        patch_git.respond(sweep_root.root, probes.GitCallFailed("exit 128"))
        expected = "worktree-not-readable"
    opened: list[str] = []
    import builtins

    real_open = builtins.open

    def spy(file, *args, **kwargs):
        opened.append(str(file))
        return real_open(file, *args, **kwargs)

    monkeypatch.setattr(probes, "open", spy, raising=False)

    state, _row = probes.read_worktree(path, budget)

    facts = state.progress
    assert facts is not None
    assert (facts.active, facts.reason, facts.packages) == (None, expected, ())
    doc = progress_contract.build_document(
        [facts],
        producer={"name": "t", "version": "t"},
        project_key="p",
        observed_at="2026-12-23T00:00:00Z",
        generated_at="2026-12-23T00:00:01Z",
        discovered=1,
        unreadable=0,
    )
    assert doc["coverage"] == "partial" and doc["project"]["unknownWorktrees"] == 1
    assert not [
        p
        for p in opened
        if p.endswith(("source.md", "stage.md", "return-contract.yaml"))
    ]


# --- Binding and activity (issue 1099, Task 7) ------------------------------------------


def _linked_worktree(base: Path, name: str) -> Path:
    """A linked-worktree stand-in: ``.git`` is a file, not a folder."""
    root = base / name
    root.mkdir(parents=True)
    (root / ".git").write_text("gitdir: elsewhere\n", encoding="utf-8")
    return root


def _package_in(
    root: Path, package_id: str, *, summary: str | None = None, ledger_body: str = ""
) -> Path:
    """A managed package under ``root``; ``summary`` is the first line of ``source.md``."""
    import hashlib

    plan = (
        f"---\nschema: workflow-plan/1.2\nslug: {package_id}\n---\n\n"
        "## Task 1: one\n\nbody\n\n## Task 2: two\n\nbody\n"
    )
    source = (summary + "\n" if summary else "") + "# Source\n"
    folder = root / ".dev" / "tasks" / "to-do" / package_id
    folder.mkdir(parents=True)
    (folder / f"{package_id}.md").write_text(plan, encoding="utf-8")
    (folder / "source.md").write_text(source, encoding="utf-8")
    (folder / "return-contract.yaml").write_text(
        f'contract_version: "1.1"\nslug: {package_id}\nstatus: success\n',
        encoding="utf-8",
    )
    header = "# implement ledger — source: ./plan.md — created: 2026-12-23T00:00:00Z\n"
    pin = (
        f"PLAN: sha256={hashlib.sha256(plan.encode()).hexdigest()} "
        f"source_sha256={hashlib.sha256(source.encode()).hexdigest()}\n"
    )
    (folder / "progress.md").write_text(header + pin + ledger_body, encoding="utf-8")
    return folder


def _start(n: str) -> str:
    return f"T{n}: start sha={'0' * 40}\n"


def _done(n: str) -> str:
    return (
        f"T{n}: complete verdict=compliant ac=T{n}.AC1 evidence=a.py:1,T{n}.AC1@a.py:1 "
        "extras=lint:skip,typecheck:skip,test:skip files=a.py\n"
    )


def _read_state(patch_git, root: Path, branch: str, changed: tuple[str, ...], clock):
    body = f"## {branch}\0" + "".join(f"?? {p}\0" for p in changed)
    patch_git.respond(root, body)
    state, _row = probes.read_worktree(root, probes.Budget(clock=clock))
    return state


def test_three_worktrees_with_bound_packages_give_three_active_rows_and_a_finished_one_is_idle(
    tmp_path, patch_git, clock
):
    from superclaude.contracts import progress as progress_contract

    facts = []
    for i in range(3):
        root = _linked_worktree(tmp_path, f"wt{i}")
        _package_in(root, f"TASK-WF-pkg{i}-20261223-00000{i}")
        changed = (f".dev/tasks/to-do/TASK-WF-pkg{i}-20261223-00000{i}/progress.md",)
        facts.append(
            _read_state(patch_git, root, f"feature-{i}", changed, clock).progress
        )
    finished = _linked_worktree(tmp_path, "wt-done")
    stage = finished / ".dev" / "issues" / "9"
    stage.mkdir(parents=True)
    (stage / "stage.md").write_text("stage: implement\n", encoding="utf-8")
    idle = _read_state(patch_git, finished, "issue-9", (), clock).progress
    assert all(f.active is True and len(f.packages) == 1 for f in facts)
    assert (idle.active, idle.stage_word, idle.packages) == (False, "implement", ())
    doc = progress_contract.build_document(
        [*facts, idle],
        producer={"name": "t", "version": "t"},
        project_key="p",
        observed_at="2026-12-23T00:00:00Z",
        generated_at="2026-12-23T00:00:01Z",
        discovered=4,
        unreadable=0,
    )
    assert doc["project"]["activeWorktrees"] == 3
    assert doc["project"]["finishedOrIdleWorktrees"] == 1
    assert len(doc["worktrees"]) == 4


def test_three_worktrees_with_five_sessions_give_three_progress_rows(
    sweep_root, fake_run, clock
):
    from superclaude.contracts import progress as progress_contract

    others = [sweep_root.worktree("wt-a"), sweep_root.worktree("wt-b")]
    roots = [sweep_root.root, *others]
    changed_by_cwd = {}
    for i, root in enumerate(roots):
        package_id = f"TASK-WF-pkg{i}-20261223-00000{i}"
        _package_in(root, package_id)
        changed_by_cwd[str(root.resolve())] = (
            f".dev/tasks/to-do/{package_id}/progress.md"
        )
    fake_run.git = lambda argv, kwargs: (
        0,
        f"## feature\0?? {changed_by_cwd[argv[3]]}\0".encode(),
        b"",
    )
    _stock_captured(fake_run, roots)

    inp = _collect(sweep_root, clock, (RUN,))

    assert len(inp.orca_rows) == 5  # the five sessions of the captured Run
    facts = [w.progress for w in inp.worktrees]
    assert len(facts) == 3 and all(f.active is True for f in facts)
    doc = progress_contract.build_document(
        facts,
        producer={"name": "t", "version": "t"},
        project_key="p",
        observed_at="2026-12-23T00:00:00Z",
        generated_at="2026-12-23T00:00:01Z",
        discovered=3,
        unreadable=0,
    )
    assert len(doc["worktrees"]) == 3  # the sessions do not multiply the worktree rows
    assert doc["project"]["activeWorktrees"] == 3


def test_a_package_stopped_between_tasks_stays_bound_only_through_the_locator(
    tmp_path, patch_git, clock
):
    # Version-one limit (stated): a package that a commit-after-each-task run left clean (no
    # changed path in its folder) is bound only when the locator ties it to the branch's issue.
    tied_root = _linked_worktree(tmp_path, "tied")
    _package_in(
        tied_root,
        PKG_ID,
        summary="# Summary: #7 the issue",
        ledger_body=_start("1") + _done("1") + _start("2"),
    )
    tied = _read_state(patch_git, tied_root, "issue-7", (), clock).progress
    assert tied.active is True and len(tied.packages) == 1
    assert tied.packages[0].tasks is not None and tied.packages[0].tasks.open == 1

    bare_root = _linked_worktree(tmp_path, "bare")
    _package_in(bare_root, PKG_ID, ledger_body=_start("1") + _done("1") + _start("2"))
    bare = _read_state(patch_git, bare_root, "issue-7", (), clock).progress
    assert bare.packages == () and bare.active is None and bare.reason == "no-evidence"

    failed_root = _linked_worktree(tmp_path, "failed")
    folder = _package_in(failed_root, PKG_ID, summary="# Summary: #7 the issue")
    (folder / "return-contract.yaml").write_text("status: failed\n", encoding="utf-8")
    assert (
        _read_state(patch_git, failed_root, "issue-7", (), clock).progress.packages
        == ()
    )


def test_a_package_whose_ledger_ends_on_a_complete_with_a_task_open_stays_bound_only_through_the_locator(
    tmp_path, patch_git, clock
):
    # The complete-ended shape of the same version-one limit: the last ledger record is a
    # complete with task 2 still open; the locator keeps the package, no locator line drops it.
    tied_root = _linked_worktree(tmp_path, "tied-complete")
    _package_in(
        tied_root,
        PKG_ID,
        summary="# Summary: #7 the issue",
        ledger_body=_start("1") + _done("1"),
    )
    tied = _read_state(patch_git, tied_root, "issue-7", (), clock).progress
    assert tied.active is True and len(tied.packages) == 1
    assert tied.packages[0].tasks is not None and tied.packages[0].tasks.open == 1
    assert tied.packages[0].phase == "running"

    bare_root = _linked_worktree(tmp_path, "bare-complete")
    _package_in(bare_root, PKG_ID, ledger_body=_start("1") + _done("1"))
    bare = _read_state(patch_git, bare_root, "issue-7", (), clock).progress
    assert bare.packages == () and bare.active is None
    assert bare.reason == "no-evidence"


def test_two_packages_changed_in_one_worktree_give_two_package_facts_that_add(
    tmp_path, patch_git, clock
):
    from superclaude.contracts import progress as progress_contract

    root = _linked_worktree(tmp_path, "two")
    ids = ["TASK-WF-aaa-20261223-000001", "TASK-WF-bbb-20261223-000002"]
    for package_id in ids:
        _package_in(root, package_id)
    changed = tuple(f".dev/tasks/to-do/{i}/progress.md" for i in ids)
    facts = _read_state(patch_git, root, "feature", changed, clock).progress
    assert [p.package_key for p in facts.packages] == ids
    doc = progress_contract.build_document(
        [facts],
        producer={"name": "t", "version": "t"},
        project_key="p",
        observed_at="2026-12-23T00:00:00Z",
        generated_at="2026-12-23T00:00:01Z",
        discovered=1,
        unreadable=0,
    )
    assert doc["project"]["tasks"]["total"] == 4
    assert doc["worktrees"][0]["label"] == "two +2 pkgs"


def test_two_packages_naming_the_same_issue_leave_the_worktree_ambiguous(
    tmp_path, patch_git, clock
):
    root = _linked_worktree(tmp_path, "twice")
    _package_in(root, "TASK-WF-aaa-20261223-000001", summary="# Summary: #7 first")
    _package_in(root, "TASK-WF-bbb-20261223-000002", summary="# Summary: #7 second")
    facts = _read_state(patch_git, root, "issue-7", (), clock).progress
    assert facts.packages == () and facts.active is None


def test_the_main_checkout_is_labelled_and_a_linked_worktree_keeps_its_name(
    sweep_root, tmp_path, patch_git, clock
):
    main = _read_state(patch_git, sweep_root.root, "main", (), clock).progress
    assert main.label == "main checkout" and main.main_checkout is True
    linked = _linked_worktree(tmp_path, "linked-one")
    other = _read_state(patch_git, linked, "main", (), clock).progress
    assert (other.label, other.main_checkout) == ("linked-one", False)


def _many_packages(root: Path, count: int = 105):
    for i in range(count):
        summary = f"# Summary: #{1000 + i} issue {i}" if i % 3 == 0 else None
        _package_in(root, f"TASK-WF-p{i:03d}-20261223-000000", summary=summary)
    return probes.read_packages(root)


def test_the_memoized_locator_equals_the_unmemoized_one_and_a_changed_source_invalidates_it(
    tmp_path, monkeypatch
):
    root = _linked_worktree(tmp_path, "many")
    packages = _many_packages(root)
    plain = probes._locate(root, packages, None)
    memo: dict = {}
    calls: list[str] = []
    real = probes._locator_entry
    monkeypatch.setattr(
        probes,
        "_locator_entry",
        lambda r, package_id: (calls.append(package_id), real(r, package_id))[1],
    )
    assert probes._locate(root, packages, memo) == plain
    assert len(calls) == 105 and len(memo) == 105
    calls.clear()
    assert probes._locate(root, packages, memo) == plain
    assert calls == []  # every entry came from the memo
    source = (
        root / ".dev" / "tasks" / "to-do" / "TASK-WF-p001-20261223-000000" / "source.md"
    )
    source.write_text("# Summary: #5000 changed\n# Source\n", encoding="utf-8")
    assert probes._locate(root, packages, memo).get(5000) == [
        "TASK-WF-p001-20261223-000000"
    ]
    assert calls == ["TASK-WF-p001-20261223-000000"]  # a new size is a new key
    calls.clear()
    stamp = source.stat().st_mtime_ns + 7_000_000_000
    os.utime(source, ns=(stamp, stamp))
    probes._locate(root, packages, memo)
    assert calls == ["TASK-WF-p001-20261223-000000"]  # a new mtime is a new key too


# --- The new reads are bounded and never follow a link (issue 1099, Task 8) --------------


def test_the_progress_reads_are_bounded_regular_files_that_never_follow_a_link(
    tmp_path,
):
    from superclaude.contracts import progress as progress_contract

    root = tmp_path / "root"
    root.mkdir()
    assert probes.LOCATOR_READ_BYTES == 4096
    assert progress_contract.STAGE_FILE_BOUND_BYTES == 256
    big = root / "big.md"
    big.write_bytes(b"x" * 10_000)
    assert len(probes._read_head(big, root, probes.LOCATOR_READ_BYTES)) == 4096
    with pytest.raises(probes.ReadFailed):
        probes._read_regular(
            big, root, 4096
        )  # a bounded whole read refuses a longer file
    link = root / "link.md"
    link.symlink_to(big)
    fifo = root / "pipe.md"
    os.mkfifo(fifo)
    for refused in (link, fifo, root):
        with pytest.raises((probes.ReadFailed, OSError)):
            probes._read_head(refused, root, 4096)
    outside = tmp_path / "outside.md"
    outside.write_text("x\n", encoding="utf-8")
    with pytest.raises(probes.ReadFailed):
        probes._read_head(outside, root, 4096)  # not inside the worktree root
    with pytest.raises(FileNotFoundError):
        probes._read_head(root / "missing.md", root, 4096)


# --- The brainstorm milestones of the spec stage (issue 1099, Task 10) ---------------------


def _brainstorm(
    root: Path,
    name: str,
    *,
    seed: bool = False,
    merged: bool = False,
    contract: bool = False,
    enrichment: str | None = None,
) -> Path:
    """A brainstorm folder; ``enrichment`` is ``"file"``, ``"link"``, ``"empty"`` or None."""
    folder = root / ".dev" / "brainstorms" / name
    folder.mkdir(parents=True)
    for flag, file_name in (
        (seed, "seed-brief.md"),
        (merged, "merged-requirements.md"),
        (contract, "return-contract.yaml"),
    ):
        if flag:
            (folder / file_name).write_text("x\n", encoding="utf-8")
    if enrichment is not None:
        inner = folder / "enrichment"
        inner.mkdir()
        if enrichment == "file":
            (inner / "codebase-context.md").write_text("x\n", encoding="utf-8")
        elif enrichment == "link":
            (inner / "link.md").symlink_to(folder)
    return folder


FOUR = {"seed": True, "merged": True, "contract": True, "enrichment": "file"}
TWO = {"seed": True, "merged": True}  # no enrichment file
BRAIN = "20261223-issue-9-demo"


def _states(facts) -> dict[str, str]:
    return dict(facts.steps)


def test_a_folder_with_all_four_artifacts_gives_four_of_four(
    tmp_path, patch_git, clock
):
    root = _linked_worktree(tmp_path, "wt")
    _brainstorm(root, BRAIN, **FOUR)

    facts = _read_state(
        patch_git, root, "issue-9", (f".dev/brainstorms/{BRAIN}/seed-brief.md",), clock
    ).progress

    assert progress_contract.spec_milestones(dict(_present(facts))) == (4, 4)
    assert set(_states(facts).values()) == {"present"}


def _present(facts):
    return [(name, state == "present") for name, state in facts.steps]


def test_two_of_four_without_an_enrichment_file_reads_missing_and_is_active_stage_one(
    tmp_path, patch_git, clock
):
    root = _linked_worktree(tmp_path, "wt")
    _brainstorm(root, BRAIN, **TWO)

    facts = _read_state(
        patch_git, root, "issue-9", (f".dev/brainstorms/{BRAIN}/seed-brief.md",), clock
    ).progress

    assert progress_contract.spec_milestones(dict(_present(facts))) == (2, 4)
    assert _states(facts) == {
        "seed-brief": "present",
        "enrichment": "missing",
        "merged-requirements": "present",
        "return-contract": "absent",
    }
    assert (facts.stage_index, facts.basis, facts.active) == (
        1,
        "artifact-presence",
        True,
    )
    assert facts.packages == ()
    doc = progress_contract.build_document(
        [facts],
        producer={"name": "t", "version": "t"},
        project_key="p",
        observed_at="2026-12-23T00:00:00Z",
        generated_at="2026-12-23T00:00:01Z",
        discovered=1,
        unreadable=0,
    )
    assert doc["project"]["activeWorktrees"] == 1  # counted as active
    assert doc["project"]["finishedOrIdleWorktrees"] == 0
    assert (
        doc["project"]["tasks"]["total"] == 0
    )  # no package: the sums stay as they were
    assert progress_contract.validate_document(doc) == []


def test_a_finished_spec_run_without_a_package_is_finished_or_idle(
    tmp_path, patch_git, clock
):
    root = _linked_worktree(tmp_path, "wt")
    _brainstorm(root, BRAIN, **FOUR)

    facts = _read_state(
        patch_git,
        root,
        "issue-9",
        (f".dev/brainstorms/{BRAIN}/merged-requirements.md",),
        clock,
    ).progress

    assert (facts.active, facts.stage_index, facts.basis) == (
        False,
        1,
        "artifact-presence",
    )
    doc = progress_contract.build_document(
        [facts],
        producer={"name": "t", "version": "t"},
        project_key="p",
        observed_at="2026-12-23T00:00:00Z",
        generated_at="2026-12-23T00:00:01Z",
        discovered=1,
        unreadable=0,
    )
    assert doc["project"]["activeWorktrees"] == 0
    assert doc["project"]["finishedOrIdleWorktrees"] == 1


@pytest.mark.parametrize("kind", ["empty", "link"])
def test_an_enrichment_folder_without_a_regular_file_does_not_count(
    tmp_path, patch_git, clock, kind
):
    root = _linked_worktree(tmp_path, "wt")
    _brainstorm(root, BRAIN, seed=True, merged=True, enrichment=kind)

    facts = _read_state(
        patch_git, root, "issue-9", (f".dev/brainstorms/{BRAIN}/seed-brief.md",), clock
    ).progress

    assert _states(facts)["enrichment"] == "missing"


def test_two_folders_for_the_same_issue_number_are_unknown(tmp_path, patch_git, clock):
    root = _linked_worktree(tmp_path, "wt")
    _brainstorm(root, "20261201-issue-9-first", **FOUR)
    _brainstorm(root, "20261223-issue-9-second", **TWO)

    facts = _read_state(patch_git, root, "issue-9", (), clock).progress

    assert facts.steps == () and facts.stage_index is None
    assert facts.active is None  # ambiguous evidence: unknown, never the greatest name


def test_two_changed_folders_are_unknown_too(tmp_path, patch_git, clock):
    root = _linked_worktree(tmp_path, "wt")
    _brainstorm(root, "a-one", **TWO)
    _brainstorm(root, "b-two", **FOUR)

    facts = _read_state(
        patch_git,
        root,
        "main",
        (
            ".dev/brainstorms/a-one/seed-brief.md",
            ".dev/brainstorms/b-two/seed-brief.md",
        ),
        clock,
    ).progress

    assert facts.steps == () and facts.active is None


def test_one_name_match_binds_and_a_greater_name_for_another_issue_is_ignored(
    tmp_path, patch_git, clock
):
    root = _linked_worktree(tmp_path, "wt")
    _brainstorm(root, "20261201-issue-9-mine", **TWO)
    _brainstorm(root, "20269999-issue-19-greater", **FOUR)  # not issue 9: "issue-19-"

    facts = _read_state(patch_git, root, "issue-9", (), clock).progress

    assert progress_contract.spec_milestones(dict(_present(facts))) == (2, 4)
    assert facts.active is True


def test_no_matching_folder_and_no_other_evidence_is_no_evidence(
    tmp_path, patch_git, clock
):
    root = _linked_worktree(tmp_path, "wt")
    _brainstorm(root, "20261201-issue-5-other", **FOUR)

    facts = _read_state(patch_git, root, "issue-9", (), clock).progress

    assert (facts.active, facts.reason, facts.steps) == (None, "no-evidence", ())


def test_a_bound_package_decides_the_stage_before_a_spec_run(
    tmp_path, patch_git, clock
):
    root = _linked_worktree(tmp_path, "wt")
    _brainstorm(root, BRAIN, **TWO)
    _package_in(root, "TASK-WF-pkg-20261223-000001", ledger_body=_start("1"))

    facts = _read_state(
        patch_git,
        root,
        "issue-9",
        (".dev/tasks/to-do/TASK-WF-pkg-20261223-000001/progress.md",),
        clock,
    ).progress

    assert (facts.stage_index, facts.basis, facts.active) == (2, "ledger+plan", True)
    assert _states(facts)["enrichment"] == "missing"  # the milestones are still shown


# Issue 1599: the last reply of a session and the times of its helper logs.
def _lines(*records: tuple[str, str]) -> bytes:
    return "".join(
        json.dumps({"type": kind, "timestamp": ts, "sessionId": "s1"}) + "\n"
        for kind, ts in records
    ).encode("utf-8")


def _helper_log(path: Path, when: datetime, name: str = "agent-1.jsonl") -> Path:
    folder = path.parent / path.stem / "subagents"
    folder.mkdir(parents=True, exist_ok=True)
    log = folder / name
    log.write_text("not json: never opened")
    os.utime(log, (when.timestamp(), when.timestamp()))
    return log


def test_only_an_assistant_record_sets_the_last_reply_time(sweep_root):
    path = sweep_root.transcript(
        raw=_lines(
            ("assistant", "2026-11-08T07:00:00Z"),
            ("user", "2026-11-08T08:00:00Z"),
            ("queue-operation", "2026-11-08T08:00:01Z"),
            ("system", "2026-11-08T08:00:02Z"),
        )
    )

    tail = probes.read_transcript_tail(path)

    assert tail.last_reply_ts == datetime(2026, 11, 8, 7, 0, tzinfo=UTC)
    assert tail.last_record_ts == datetime(2026, 11, 8, 8, 0, 2, tzinfo=UTC)
    assert tail.helper_ts is None  # no helper folder


def test_a_transcript_with_no_assistant_record_has_no_last_reply_time(sweep_root):
    path = sweep_root.transcript(raw=_lines(("user", "2026-11-08T08:00:00Z")))

    assert probes.read_transcript_tail(path).last_reply_ts is None


def test_the_newest_helper_log_sets_the_helper_time(sweep_root):
    path = sweep_root.transcript(raw=_lines(("assistant", "2026-11-08T07:00:00Z")))
    newest = datetime(2026, 11, 8, 9, 0, tzinfo=UTC)
    _helper_log(path, datetime(2026, 11, 8, 8, 0, tzinfo=UTC))
    _helper_log(path, newest, "agent-2.jsonl")
    _helper_log(path, datetime(2026, 11, 8, 10, 0, tzinfo=UTC), "notes.txt")

    assert probes.read_transcript_tail(path).helper_ts == newest


@pytest.mark.parametrize("linked", ["session", "subagents", "log"])
def test_a_symlinked_helper_path_gives_no_helper_time(sweep_root, tmp_path, linked):
    path = sweep_root.transcript(raw=_lines(("assistant", "2026-11-08T07:00:00Z")))
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    real = _helper_log(elsewhere / path.name, datetime(2026, 11, 8, 9, 0, tzinfo=UTC))
    session = path.parent / path.stem
    link, target = {
        "session": (session, real.parent.parent),
        "subagents": (session / "subagents", real.parent),
        "log": (session / "subagents" / real.name, real),
    }[linked]
    link.parent.mkdir(parents=True, exist_ok=True)
    link.symlink_to(target)

    assert probes.read_transcript_tail(path).helper_ts is None


def test_an_unreadable_helper_folder_gives_no_helper_time(sweep_root, monkeypatch):
    path = sweep_root.transcript(raw=_lines(("assistant", "2026-11-08T07:00:00Z")))
    _helper_log(path, datetime(2026, 11, 8, 9, 0, tzinfo=UTC))

    def refuse(folder):
        raise PermissionError(folder)

    monkeypatch.setattr(probes.os, "scandir", refuse)

    tail = probes.read_transcript_tail(path)

    assert (tail.readable, tail.helper_ts) == (True, None)


@pytest.mark.parametrize(("extra", "listed"), [(0, True), (1, False)])
def test_a_helper_folder_over_the_entry_bound_gives_no_helper_time(
    sweep_root, monkeypatch, extra, listed
):
    monkeypatch.setattr(probes, "HELPER_LIST_MAX", 3)
    path = sweep_root.transcript(raw=_lines(("assistant", "2026-11-08T07:00:00Z")))
    newest = datetime(2026, 11, 8, 9, 0, tzinfo=UTC)
    for n in range(3 + extra):  # other files count too: the bound is on entries
        _helper_log(path, newest, f"agent-{n}.jsonl" if n == 0 else f"note-{n}.txt")

    tail = probes.read_transcript_tail(path)

    assert (tail.readable, tail.helper_ts) == (True, newest if listed else None)
    logs = probes._helper_logs(path, None)
    assert (logs is not None) is listed  # None clears the ended turn in ``_transcript``


def test_every_git_call_of_a_worktree_read_asks_the_budget(
    sweep_root, patch_git, monkeypatch
):
    asked = []
    budget = probes.Budget()
    real = budget.call_timeout
    monkeypatch.setattr(budget, "call_timeout", lambda: asked.append(1) or real())
    git = probes._git
    calls = []

    def counted(*args, **kw):
        calls.append(1)
        return git(*args, **kw)

    monkeypatch.setattr(probes, "_git", counted)

    _read_large(sweep_root, patch_git, [b"a.bin"], budget=budget)

    assert len(calls) >= 3 and len(asked) >= len(calls)
