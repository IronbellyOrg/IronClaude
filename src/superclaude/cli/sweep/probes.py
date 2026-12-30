"""Read side of ``superclaude sweep``: the only module that starts a subprocess.

It holds the two seams (``_git`` and ``_orca``), the argv allowlists, the time budget,
the readers for disk and git state, and ``collect``, which gathers one ``SweepInput``
(DESIGN sections 2.1, 7.1 and 7.3). Nothing here writes a file, takes a file lock or uses the
network (the only lock is the in-process one that keeps the call count exact when the
``worker-show`` reads run in threads): every ``open`` is a read, every subprocess is one allowlisted ``git status`` or
one allowlisted ``orca-ide`` read verb. The one exception to "no network" is ``gh_pr_list`` (issue 1347, stage 2):
the one allowlisted ``gh pr list`` read of the open pull request source (``pr_source``).
"""

from __future__ import annotations

import hashlib
import itertools
import json
import os
import re
import stat as stat_codes
import subprocess
import threading
import time
from collections.abc import Callable, Iterable, Iterator
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field, replace
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import BinaryIO

import yaml

# Moved to the engine, same object; follow-up FU-5 (section 11 of the issue 1210 design) removes this re-export.
from superclaude.cli.engine.allowlist import PR_LIST_LIMIT, check_gh, check_inbox_peek
from superclaude.cli.engine.clock import parse_time
from superclaude.contracts import progress as progress_contract

from . import cache as cache_mod
from .asks import detect_asks, has_human_reply
from .models import (
    BRIEF_CAP_REASON,
    BRIEF_SOURCE,
    CONTRACT_FILE,
    END_OF_PATH,
    HELPER_LIST_MAX,
    QUIET_AFTER_S,
    RECEIPT_FILE,
    RECEIPT_KEYS,
    REQUEST_GAP_MAX_S,
    RUN_CONTRACTS_DIR,
    SCAN_CAP_REASON,
    SHOW_CAP_REASON,
    TIME_BUDGET_REASON,
    WC4_KEYS,
    WORKER_START_MARK,
    ContractRecord,
    OrcaObservation,
    PackageRecord,
    RequestRun,
    SourceCoverage,
    StatusParse,
    SweepContext,
    SweepInput,
    TabMapEntry,
    TranscriptTail,
    WorktreeState,
    relative_contract_paths,
    report_folders,
    worker_running,
)
from .scope import ProjectScope, path_of_ident, project_scope

# --- Allowlist constants (DESIGN 7.3) ---------------------------------------------------

ORCA_BINARY_DEFAULT = "orca-ide"  # never bare "orca" (SPEC section 8, INV-017)

# Id shapes from the step 1.0a capture; matched with ``re.fullmatch``.
RUN_ID_RE = r"run_[0-9a-f]{12}"
DISPATCH_ID_RE = r"ctx_[0-9a-f]{12}"

ALLOWED_ORCA: tuple[tuple[str, ...], ...] = (
    ("orchestration", "run-current"),
    ("orchestration", "worker-list", "--run", "<run>", "--json"),
    # Paging (owner ruling 2026-11-28, issue 766): the same read-only call with a validated
    # page size and, for pages after the first, a validated opaque cursor.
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
    # ``--full``: since Orca 1.4.295 a plain show answers a concise record the sweep cannot read
    # (issue 1599, live check of 2026-12-23); only the full reply has the nested fields.
    ("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json", "--full"),
    ("orchestration", "task-list", "--ready", "--run", "<run>", "--json"),
    ("orchestration", "task-list", "--run", "<run>", "--json"),
    ("worktree", "ps", "--json"),
    ("worktree", "list", "--json"),  # pinned, not called in Phase 1
    ("worktree", "current", "--json"),  # pinned, not called in Phase 1
    ("worktree", "ps", "--agent-wait"),  # allowed by R5 (owner 2026-11-08), not called
    ("worktree", "ps", "--agent-wait", "--json"),  # allowed by R5, not called
    # The live terminals, so a saved worker reading is never used for one that is still open.
    ("terminal", "list", "--json", "--limit", "10000"),
)  # 13 templates, 8 verbs (NFR-014; two worker-list paging forms added for issue 766)

FORBIDDEN_TOKENS = frozenset({"--include-remote"})  # rejected in any position

# The allowed git calls; the seam prepends
# ``git --no-optional-locks -C <path> -c core.fsmonitor=false``. Index 0 is the status
# call (submodules are ignored: a submodule's own config could start a program, issue 547).
# Indexes 1 to 3 are the read-only inspections that decide whether a git filter could run.
ALLOWED_GIT: tuple[tuple[str, ...], ...] = (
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
# The only other git calls: a .dev submodule's own configuration read as text, run in its
# git folder before any status runs inside .dev (issue 1442). --file runs no program.
DEV_CONFIG_GIT: tuple[tuple[str, ...], ...] = (
    ("config", "--file", "config", "--list", "-z"),
    ("config", "--file", "config.worktree", "--list", "-z"),
)
CONFIG_LIST, LS_FILES, CHECK_ATTR = ALLOWED_GIT[1], ALLOWED_GIT[2], ALLOWED_GIT[3]

ORCA_VERSION_FILE = Path("/opt/Orca/resources/app.asar.unpacked/out/package.json")
# Byte limits; a limit is hit only when a size is over it.
OUTPUT_LIMIT = 8 * 1024 * 1024  # proposed (DESIGN 17 open item 19)
# The tracked-path list and the status output of one worktree can pass OUTPUT_LIMIT (issue 1443): about
# 700,000 tracked paths of 90 bytes fit. One check-attr call gets at most ATTR_BATCH_PATHS paths and
# ATTR_BATCH_BYTES bytes of paths, so its reply stays near 1.4 MiB, far below OUTPUT_LIMIT.
GIT_LARGE_LIMIT = 64 * 1024 * 1024  # proposed (issue 1443)
ATTR_BATCH_BYTES = 1 * 1024 * 1024  # proposed (issue 1443)
ATTR_BATCH_PATHS = 20_000  # proposed (issue 1443)
CONTRACT_LIMIT = LEDGER_LIMIT = 1024 * 1024  # proposed (DESIGN 17 open item 19)
LEDGER_SPLIT = 512 * 1024  # proposed (DESIGN 17 open item 19)
# A transcript up to 4 MiB is read whole (was 256 KiB, issue 1142): a current session starts with
# about 1 MB of fixed records, so a smaller window cut every short session and hid its human reply.
TRANSCRIPT_TAIL = 4 * 1024 * 1024  # proposed (DESIGN 17 open item 19)
# Issue 1264: helper logs read for request runs per session, the bytes read from the end of
# each, and the one row that says some were not read.
HELPER_RUN_LOGS = 20
HELPER_RUN_TAIL = 64 * 1024
HELPER_RUN_SOURCE = "helper logs"
HELPER_RUN_UNREAD = "not all helper logs in the window were read"
HELPER_RUN_UNLISTED = "listing failed"
# A larger transcript is read backward from its end in chunks of this size, stopping at the first
# chunk that holds a person's reply, at byte 0, or after TRANSCRIPT_SCAN_CAP bytes (issue 1142).
TRANSCRIPT_CHUNK = 1 * 1024 * 1024  # proposed, to be measured
TRANSCRIPT_SCAN_CAP = 32 * 1024 * 1024  # proposed, to be measured
# How far from byte 0 a cut transcript is read to find its first timestamped record (the
# session start the tail cannot give). A record that does not end inside it stops the search.
TRANSCRIPT_HEAD = 1024 * 1024
# Bounds on the Orca worker reads, all in one place (issue 590). The worker list is read in
# pages of ``WORKER_LIST_PAGE`` (100) workers, at most ``WORKER_LIST_MAX_PAGES`` (50) pages per
# Run; ``SHOW_THREADS`` (5) threads read the ``worker-show`` replies; ``Budget.__init__`` allows
# 90 seconds in total and 10 seconds per call. By default only that time budget bounds the
# shows. Every read that is skipped (page cap, an explicit show cap, time) is recorded as an
# unscanned source with its reason, never dropped silently.
WORKER_LIST_PAGE = 100  # page size from the 1.0a capture; also the largest ``--limit``
WORKER_LIST_MAX_PAGES = 50  # same page cap as the Run-list builder (ledger.py)
# Threads that read the ``worker-show`` replies (issue 766 measured 4.6 times faster at five
# threads with identical answers; a measurement, not a guarantee). 1 reads them one by one.
SHOW_THREADS = 5
# A worker-list cursor is opaque: printable ASCII, not empty, not starting with ``-``, at most
# 2048 bytes (the bound of ``cli/observe/adapter.py``). Stricter than that adapter (no
# non-ASCII): a cursor outside the form is refused and reported as an unread page.
CURSOR_RE = r"[!-,.-~][ -~]{0,2047}"
LIMIT_RE = r"[1-9][0-9]?|100"

_PLACEHOLDERS = {
    "<run>": RUN_ID_RE,
    "<dispatch>": DISPATCH_ID_RE,
    "<limit>": LIMIT_RE,
    "<cursor>": CURSOR_RE,
}
_MIB = 1024 * 1024
_NO_BINDING = "No Run is bound to this terminal."  # captured no-binding sentence


class GitCallFailed(Exception):
    """A git call exited non-zero, timed out, could not start or printed too much."""


class GhCallFailed(Exception):
    """The ``gh pr list`` call timed out, could not start, printed too much or exited non-zero."""


class InboxCallFailed(Exception):
    """The non-consuming inbox read timed out, could not start, printed too much or exited non-zero."""


class BindingError(Exception):
    """No Run could be bound; ``commands`` maps this to exit 2 with the message."""


class ReadFailed(Exception):
    """A disk reader could not use a file; the message is the ``unscanned`` reason."""


@dataclass(frozen=True)
class OrcaResult:
    kind: str  # "ok" | "no_binding" | "unavailable" | "call_failed"
    data: (
        object | None
    )  # for "ok": the envelope's ``result`` object (run-current: the Run id)
    reason: str | None


# --- Budget -----------------------------------------------------------------------------


class Budget:
    """Call, show and time limits for one sweep; passed into ``collect``, never global."""

    def __init__(
        self,
        shows: int | None = None,
        total_s: float = 90.0,
        per_call_s: float = 10.0,
        clock: Callable[[], float] = time.monotonic,
        reserve_s: float = 0.0,
    ) -> None:
        # ``reserve_s`` (issue 1699): with less than this left, the less important Orca calls
        # are not started, so the worktree and transcript reads keep time. 0 keeps none back.
        self.reserve_s = reserve_s
        # ``shows`` None (the default, issue 766) sizes the show allowance from the workers
        # the Runs hold (``share_shows``), so only the time budget bounds the shows; an int
        # is a hard cap that is split across the Runs as before.
        self._sized = shows is None
        self.shows = 0 if shows is None else shows
        self.total_s = total_s
        self.per_call_s = per_call_s
        self._clock = clock
        self._start = clock()
        self._shares: dict[str, int] = {}
        self._taken: dict[str, int] = {}
        self._cut = False
        # The tasklist-locator memo (issue 1099): (package id, size, mtime_ns of source.md) ->
        # (issue number, excluded), shared by every worktree read of this one sweep.
        self.locator_memo: dict[tuple[str, int, int], tuple[int | None, bool]] = {}
        # Orca calls started so far; the first call's failure means unavailable.
        self.orca_calls = 0
        # Parallel shows start their calls from several threads (``begin_call``).
        self._lock = threading.Lock()

    def share_shows(
        self, runs: tuple[str, ...], wanted: dict[str, int] | None = None
    ) -> None:
        """Split the show allowance across ``runs``; the remainder goes to the first.

        ``wanted`` (shows each Run needs, known once every ``worker-list`` is read) lets
        a Run that needs less than its share hand the rest to the Runs that still need
        shows, so ``worker-show`` is ``min(D, shows)`` (DESIGN 7.1 counts table). A sized
        budget (no explicit cap) allows exactly what the Runs want.
        """
        if self._sized and wanted is not None:
            self.shows = sum(wanted.get(run, 0) for run in runs)
        self._shares = {}
        if not runs:
            return
        base, rest = divmod(self.shows, len(runs))
        for i, run in enumerate(runs):
            self._shares[run] = base + (rest if i == 0 else 0)
        if wanted is None:
            return
        for run in runs:
            self._shares[run] = min(self._shares[run], wanted.get(run, 0))
        left = self.shows - sum(self._shares.values())
        for run in runs:
            extra = min(left, wanted.get(run, 0) - self._shares[run])
            if extra > 0:
                self._shares[run] += extra
                left -= extra

    def take_show(self, run: str) -> bool:
        """True and count one show for ``run``; False once its share is spent."""
        if self._sized and not self._shares:
            return (
                True  # no allowance was sized yet: only the time budget bounds a show
            )
        used = sum(self._taken.values())
        if used >= self.shows:
            return False
        if run in self._shares:
            allowed = self._shares[run] - self._taken.get(run, 0)
        else:
            allowed = self.shows - used
        if allowed <= 0:
            return False
        self._taken[run] = self._taken.get(run, 0) + 1
        return True

    def call_timeout(self) -> float | None:
        """``min(per_call_s, remaining)``, or None when under 1 s of the total is left."""
        remaining = self._remaining()
        if remaining < 1.0:
            return None
        self._cut = remaining < self.per_call_s
        return min(self.per_call_s, remaining)

    def begin_call(self) -> tuple[float, bool, bool] | None:
        """Start one Orca call under the lock: ``(timeout, cut, first)``, or None when spent.

        ``cut`` says this call's timeout was cut below ``per_call_s``; ``first`` says it is the
        very first Orca call. The call count and the cut flag change together, so calls
        started from several threads never see each other's values.
        """
        with self._lock:
            remaining = self._remaining()
            if remaining < 1.0:
                return None
            cut = remaining < self.per_call_s
            self._cut = cut
            first = self.orca_calls == 0
            self.orca_calls += 1
            return min(self.per_call_s, remaining), cut, first

    def _remaining(self) -> float:
        return self.total_s - (self._clock() - self._start)

    def left(self) -> float:
        """The seconds of the total still left; reads the clock and changes nothing."""
        return self._remaining()

    def spent(self) -> bool:
        """True when under 1 s of the total is left: no call gets a timeout and no re-read runs."""
        return self._remaining() < 1.0

    def reserved(self) -> bool:
        """True when only the reserve is left, so a call that can be skipped is not started."""
        return self.reserve_s > 0 and self._remaining() < self.reserve_s

    def cut(self) -> bool:
        """True when the last timeout handed out was cut below ``per_call_s``."""
        return self._cut

    def budget_reason(self) -> str:
        return f"unscanned: {TIME_BUDGET_REASON} ({self.total_s:g} s)"

    def show_cap_reason(self) -> str:
        return f"{SHOW_CAP_REASON} ({self.shows})"


# --- Seams ------------------------------------------------------------------------------


def orca_binary() -> str:
    """``$ORCA_CLI_COMMAND`` when set, else ``orca-ide`` (never bare ``orca``)."""
    return os.environ.get("ORCA_CLI_COMMAND") or ORCA_BINARY_DEFAULT


def _token_matches(template: str, token: str) -> bool:
    pattern = _PLACEHOLDERS.get(template)
    if pattern is None:
        return template == token
    return re.fullmatch(pattern, token) is not None


def check_orca_argv(args: tuple[str, ...]) -> None:
    """Raise ValueError unless ``args`` matches one ``ALLOWED_ORCA`` template exactly."""
    argv = tuple(args)
    if not all(isinstance(a, str) for a in argv):
        raise ValueError(f"orca arguments are not allowed: {argv!r}")
    if FORBIDDEN_TOKENS.intersection(argv):
        raise ValueError(f"orca arguments are not allowed: {argv!r}")
    for template in ALLOWED_ORCA:
        if len(template) == len(argv) and all(
            _token_matches(t, a) for t, a in zip(template, argv)
        ):
            return
    raise ValueError(f"orca arguments are not allowed: {argv!r}")


def check_git_args(args: tuple[str, ...]) -> None:
    """Raise ValueError unless ``args`` equals an ``ALLOWED_GIT`` or ``DEV_CONFIG_GIT``
    entry exactly."""
    if tuple(args) not in (*ALLOWED_GIT, *DEV_CONFIG_GIT):
        raise ValueError(f"git arguments are not allowed: {args!r}")


def _json_or_none(text: str) -> object | None:
    try:
        return json.loads(text)
    except ValueError:
        return None


def _run_current_result(text: str) -> OrcaResult:
    """Plain-text ``run-current``: the no-binding sentence, or exactly one Run id."""
    if not text.strip():
        return OrcaResult("call_failed", None, "orca call failed (invalid response)")
    if text.strip().startswith(_NO_BINDING):
        return OrcaResult("no_binding", None, "no Run bound")
    ids = set(re.findall(rf"\b{RUN_ID_RE}\b", text))
    if len(ids) == 1:
        return OrcaResult("ok", ids.pop(), None)
    return OrcaResult("call_failed", None, "orca call failed (invalid response)")


def _orca(*args: str, timeout: float) -> OrcaResult:
    """Run one allowlisted Orca read and classify the result once (SPEC section 8)."""
    check_orca_argv(tuple(args))  # ValueError before any process starts
    binary = orca_binary()
    # shortcut: subprocess.run buffers the whole output and the 8 MiB limit is checked after the
    # child exits; the 10 s timeout kills a runaway. Upgrade to Popen with a chunked read and a kill
    # at the limit only if a call is seen to exceed the limit (owner ruling 2026-11-12, D-01).
    try:
        proc = subprocess.run(
            [binary, *args],
            capture_output=True,
            timeout=timeout,
            check=False,
            stdin=subprocess.DEVNULL,
        )
    except subprocess.TimeoutExpired:
        return OrcaResult("unavailable", None, f"timeout after {timeout:g} s")
    except FileNotFoundError:
        return OrcaResult("unavailable", None, f"binary not found: {binary}")
    except OSError as exc:
        return OrcaResult("unavailable", None, f"could not start {binary}: {exc}")
    if len(proc.stdout) + len(proc.stderr) > OUTPUT_LIMIT:
        return OrcaResult(
            "call_failed", None, f"output over {OUTPUT_LIMIT // _MIB} MiB"
        )
    out = proc.stdout.decode("utf-8", "replace")
    err = proc.stderr.decode("utf-8", "replace").strip()
    parsed = _json_or_none(out)
    error = parsed.get("error") if isinstance(parsed, dict) else None
    code = error.get("code") if isinstance(error, dict) else None
    first_err = err.splitlines()[0].strip() if err else ""
    # The marker counts only as the error code or the whole first stderr line.
    if code == "runtime_unavailable" or first_err == "runtime_unavailable":
        return OrcaResult("unavailable", None, "runtime_unavailable")
    if proc.returncode != 0:
        return OrcaResult(
            "call_failed", None, f"orca call failed (exit {proc.returncode})"
        )
    if tuple(args) == ("orchestration", "run-current"):
        return _run_current_result(out)
    if (
        isinstance(parsed, dict)
        and parsed.get("ok") is True
        and isinstance(parsed.get("result"), dict)
    ):
        return OrcaResult("ok", parsed["result"], None)
    return OrcaResult("call_failed", None, "orca call failed (invalid response)")


def _git(
    cwd: Path,
    *args: str,
    timeout: float,
    stdin: bytes | None = None,
    binary: bool = False,
    limit: int = OUTPUT_LIMIT,
) -> str | bytes:
    """Run an allowed git call in ``cwd`` and return its stdout (text, or bytes if ``binary``).

    The argv always starts ``git --no-optional-locks -C <cwd> -c core.fsmonitor=false`` and
    the child runs with ``GIT_OPTIONAL_LOCKS=0``, so a caller cannot build a git argv
    without them. Fsmonitor is always off: a command named by repository configuration or
    by the inherited environment would otherwise run during status (issue 547). ``stdin``
    is fed to the child; ``binary`` keeps paths that are not valid UTF-8 intact. ``limit``
    bounds stdout plus stderr in bytes (default ``OUTPUT_LIMIT``); the tracked-path list and
    the status output of a large worktree pass ``GIT_LARGE_LIMIT`` (issue 1443).
    """
    check_git_args(args)
    argv = [
        "git",
        "--no-optional-locks",
        "-C",
        str(cwd),
        "-c",
        "core.fsmonitor=false",
        *args,
    ]
    env = {**os.environ, "GIT_OPTIONAL_LOCKS": "0"}
    extra = {} if stdin is None else {"input": stdin}
    # shortcut: run buffers all the output and ``limit`` is checked after the child exits; the 10 s call
    # timeout and ``limit`` bound the reply that is accepted, not the bytes held while reading. Upgrade to
    # Popen with a chunked read and a kill at the limit only when a call is seen to exceed GIT_LARGE_LIMIT
    # (issue 1443; same rule as ``_orca``, owner ruling 2026-11-12).
    try:
        proc = subprocess.run(
            argv, capture_output=True, timeout=timeout, check=False, env=env, **extra
        )
    except subprocess.TimeoutExpired as exc:
        raise GitCallFailed(f"timeout after {timeout:g} s") from exc
    except OSError as exc:
        raise GitCallFailed(f"could not start git: {exc}") from exc
    if len(proc.stdout) + len(proc.stderr) > limit:
        raise GitCallFailed(f"output over {limit} bytes")
    if proc.returncode != 0:
        detail = proc.stderr.decode("utf-8", "replace").strip().splitlines()
        raise GitCallFailed(
            f"git exited {proc.returncode}" + (f": {detail[0]}" if detail else "")
        )
    return proc.stdout if binary else proc.stdout.decode("utf-8", "replace")


def read_origin_repo(root: Path, timeout: float) -> str | None:
    """Lower-cased ``owner/name`` of the origin of ``root``, through the allowed config read.

    The sweep's allowed git calls hold no ``remote get-url``; the origin comes from the same
    ``config --show-origin --list -z`` bytes the filter check reads. None for any non-GitHub form;
    ``GitCallFailed`` when the config cannot be read.
    """
    return _origin_repo(_git(root, *CONFIG_LIST, timeout=timeout, binary=True))


def gh_pr_list_argv(repo: str) -> list[str]:
    """The one ``gh`` argv of the sweep: the open pull requests of ``repo``, read once (no page flag)."""
    return [
        "gh",
        "pr",
        "list",
        "--repo",
        repo,
        "--state",
        "open",
        "--json",
        "number,title,headRefName,isDraft",
        "--limit",
        str(PR_LIST_LIMIT),
    ]


def gh_pr_list(repo: str, timeout: float) -> str:
    """Run the one allowed ``gh pr list`` read for ``repo`` and return its stdout.

    ``ArgvRejected`` (an ``OSError``) before any process starts when the argv is outside the allowed
    template; ``GhCallFailed`` when the call times out, cannot start, prints too much or exits non-zero.
    """
    argv = gh_pr_list_argv(repo)
    check_gh(argv)
    try:
        proc = subprocess.run(
            argv,
            capture_output=True,
            timeout=timeout,
            check=False,
            stdin=subprocess.DEVNULL,
        )
    except subprocess.TimeoutExpired as exc:
        raise GhCallFailed(f"timeout after {timeout:g} s") from exc
    except FileNotFoundError as exc:
        raise GhCallFailed("could not start gh: not found") from exc
    except OSError as exc:
        raise GhCallFailed(f"could not start gh: {exc}") from exc
    if len(proc.stdout) + len(proc.stderr) > OUTPUT_LIMIT:
        raise GhCallFailed(f"output over {OUTPUT_LIMIT // _MIB} MiB")
    if proc.returncode != 0:
        lines = proc.stderr.decode("utf-8", "replace").strip().splitlines()
        raise GhCallFailed(
            f"gh exited {proc.returncode}" + (f": {lines[0][:200]}" if lines else "")
        )
    return proc.stdout.decode("utf-8", "replace")


def inbox_peek(argv: list[str], timeout: float) -> str:
    """Run the one allowed non-consuming inbox read ``argv`` (``inbox_source.inbox_peek_argv``) and return its stdout.

    The argv is built by the source (this file holds no Orca verb string, ``test_probes_source_holds_no_write_verb_even_as_a_string``)
    and checked here against ``ORCA_INBOX_PEEK``: ``ArgvRejected`` (an ``OSError``) before any process
    starts for anything but the peek template; ``InboxCallFailed`` when the call times out, cannot start,
    prints too much or exits non-zero.
    """
    check_inbox_peek(argv)
    binary = orca_binary()
    try:
        proc = subprocess.run(
            [binary, *argv],
            capture_output=True,
            timeout=timeout,
            check=False,
            stdin=subprocess.DEVNULL,
        )
    except subprocess.TimeoutExpired as exc:
        raise InboxCallFailed(f"timeout after {timeout:g} s") from exc
    except FileNotFoundError as exc:
        raise InboxCallFailed(f"could not start orca: not found: {binary}") from exc
    except OSError as exc:
        raise InboxCallFailed(f"could not start orca: {exc}") from exc
    if len(proc.stdout) + len(proc.stderr) > OUTPUT_LIMIT:
        raise InboxCallFailed(f"output over {OUTPUT_LIMIT // _MIB} MiB")
    if proc.returncode != 0:
        lines = proc.stderr.decode("utf-8", "replace").strip().splitlines()
        raise InboxCallFailed(
            f"orca exited {proc.returncode}" + (f": {lines[0][:200]}" if lines else "")
        )
    return proc.stdout.decode("utf-8", "replace")


# The result key that must hold a list in each captured list reply (steps 1.0a and 1.4).
_LIST_KEY = {
    ("orchestration", "worker-list"): "workers",
    ("orchestration", "task-list"): "tasks",
    ("worktree", "ps"): "worktrees",
}


def _call(budget: Budget, *args: str) -> OrcaResult:
    """One budgeted Orca call. A budget-cut timeout is ``call_failed``, never unavailable."""
    call = budget.begin_call()
    if call is None:
        return OrcaResult("call_failed", None, budget.budget_reason())
    timeout, cut, first = call
    result = _orca(*args, timeout=timeout)
    list_key = _LIST_KEY.get(tuple(args[:2]))
    if (
        result.kind == "ok"
        and list_key is not None
        and not isinstance(_get(result.data, list_key), list)
    ):
        # SPEC section 8: JSON without the captured list shape is an invalid response.
        result = OrcaResult("call_failed", None, "orca call failed (invalid response)")
    if (
        result.kind == "unavailable"
        and (result.reason or "").startswith("timeout")
        and cut
    ):
        return OrcaResult("call_failed", None, budget.budget_reason())
    if first and result.kind == "call_failed":
        # A nonzero exit or invalid response on the very first Orca call means unavailable.
        return OrcaResult("unavailable", None, result.reason)
    return result


def bind_run(budget: Budget) -> str:
    """``run-current``: the bound Run id, else ``BindingError`` (commands maps it to exit 2)."""
    try:
        result = _call(budget, "orchestration", "run-current")
    except ValueError:
        # The allowlist refused the argv before any process started (issue 1324 item b). The ask
        # path catches only BindingError, so a ValueError here would end `asks relay --check` with
        # exit 1; say "Orca unavailable" (never "no Run bound") so `_resolve_run` stops and the
        # check fails open.
        raise BindingError(
            "Orca unavailable (orca arguments are not allowed); "
            "no Run binding could be established: pass --run <id>"
        ) from None
    if result.kind == "ok" and isinstance(result.data, str):
        return result.data
    if result.kind == "no_binding":
        raise BindingError("no Run bound: pass --run <id>")
    raise BindingError(
        f"Orca unavailable ({result.reason}); no Run binding could be established: "
        "pass --run <id>"
    )


# --- Parsing helpers --------------------------------------------------------------------


def _get(obj: object, *path: str) -> object | None:
    """Nested dict lookup that returns None at the first missing step."""
    for key in path:
        if not isinstance(obj, dict):
            return None
        obj = obj.get(key)
    return obj


def _text(value: object) -> str | None:
    return value if isinstance(value, str) else None


def _first(*values: object) -> object | None:
    """The first value that is not None: the ``worker-show`` value wins over the list row."""
    return next((v for v in values if v is not None), None)


def _agent_wait(show: object | None) -> tuple[bool, object | None]:
    """(key present, value) of ``agentWait`` in ``observation``, else in ``terminal``.

    Captured 2026-11-16 (a running worker): the key is present with value null in both
    places. A non-null value was never captured, so its meaning is UNVERIFIED.
    """
    for place in ("observation", "terminal"):
        block = _get(show, place)
        if isinstance(block, dict) and "agentWait" in block:
            return True, block["agentWait"]
    return False, None


def _worker_worktree_path(show: object | None) -> str | None:
    """The worker's worktree path from ``worker.worktreeId`` (``<id>::<absolute path>``).

    ``terminal.worktreePath`` is empty once the worker's terminal has gone, so every worker
    that already ended had no worktree and its relative contract path could not be placed
    (issue 766). The value is only a path to join; ``_read_contracts`` still checks that the
    resolved file lies inside an allowed root.
    """
    return path_of_ident(_text(_get(show, "worker", "worktreeId")))


def _list_row_path(row: object) -> str | None:
    """The worktree path of a ``worker-list`` row: ``resource.worktreeId``, else ``projection.workspace.id``, else the top-level ``workspace`` string of a concise row."""
    return (
        path_of_ident(_text(_get(row, "resource", "worktreeId")))
        or path_of_ident(_text(_get(row, "projection", "workspace", "id")))
        or path_of_ident(_text(_get(row, "workspace")))
    )


def parse_worker_show(
    run: str, list_row: object, show: object | None
) -> OrcaObservation:
    """Build one observation from a ``worker-list`` row and its ``worker-show`` result.

    Never raises. The show value wins for every field both return. Fields that only the
    show returns stay None when there is no show, so such a row prints could not
    determine (WC-10) and counts toward ``bound_reached``.
    """
    dispatch = _text(_first(_get(list_row, "dispatchId"), _get(show, "dispatch", "id")))
    # ``agent_wait_since`` stays unset: no captured field names a wait time.
    wait_present, wait = _agent_wait(show)
    return OrcaObservation(
        dispatch=dispatch or "",
        run=run,
        session_join=_text(_get(show, "dispatch", "assigneeHandle")),
        pane_key=_text(_get(show, "dispatch", "assigneePaneKey")),
        dispatch_started=parse_time(_get(show, "dispatch", "dispatchedAt")),
        dispatch_ended=parse_time(_get(show, "dispatch", "completedAt")),
        dispatch_status=_text(_get(show, "dispatch", "status")),
        liveness_verdict=_text(_get(show, "projection", "liveness", "verdict")),
        status=_text(_get(show, "dispatch", "status")),
        outcome=_text(_get(show, "projection", "outcome")),
        agent_wait=wait,
        agent_wait_present=wait_present,
        parent=_text(
            _first(
                _get(show, "projection", "parent"),
                _get(list_row, "projection", "parent"),
            )
        ),
        # An empty terminal path counts as absent: an ended worker keeps its path only in worktreeId.
        worktree_path=_text(_get(show, "terminal", "worktreePath"))
        or _worker_worktree_path(show),
        terminal_state=_text(
            _first(
                _get(show, "projection", "resource", "terminalState"),
                _get(list_row, "terminalState"),
                _get(list_row, "projection", "resource", "terminalState"),
            )
        ),
        next_action=_text(
            _first(
                _get(show, "projection", "nextAction", "kind"),
                _get(list_row, "projection", "nextAction", "kind"),
            )
        ),
        task_id=_text(
            _first(_get(list_row, "taskId"), _get(show, "dispatch", "taskId"))
        ),
        listed_terminal=_text(_get(list_row, "terminal")),
        retry_of_dispatch=_text(_get(show, "dispatch", "retryOfDispatchId")),
    )


def parse_status(raw: str) -> StatusParse:
    """Parse ``git status --porcelain=v1 -z --branch`` output (NUL fields, rename pairs)."""
    fields = raw.split("\0")
    if fields and fields[-1] == "":
        fields.pop()
    header = ""
    if fields and fields[0].startswith("## "):
        header = fields.pop(0)[3:]
    entries: list[tuple[str, str]] = []
    i = 0
    while i < len(fields):
        field = fields[i]
        i += 1
        if len(field) < 4 or field[2] != " ":
            continue
        code, path = field[:2], field[3:]
        entries.append((code, path))
        if ("R" in code or "C" in code) and i < len(fields):
            entries.append((code, fields[i]))  # rename or copy: the old path as well
            i += 1
    ahead, has_upstream, note = _parse_header(header)
    return StatusParse(
        tuple(entries), header, ahead, has_upstream, note, _header_branch(header)
    )


def _header_branch(header: str) -> str | None:
    """The branch name only: before ``...`` and ``" ["``; None for a detached HEAD."""
    if header.startswith("HEAD (no branch)"):
        return None
    name = header.removeprefix("No commits yet on ")
    name = name.partition("...")[0].partition(" [")[0]
    return name or None


def _parse_header(header: str) -> tuple[int | None, bool | None, str | None]:
    """(ahead, has_upstream, note) from the branch header line (M7)."""
    if header.startswith("No commits yet"):
        return None, None, "no commits yet"
    if header.startswith("HEAD (no branch)"):
        return None, None, "detached HEAD"
    names, _, counts = header.partition(" [")
    if "..." not in names:
        return None, False, "no upstream"
    parts = [p.strip() for p in counts.rstrip("]").split(",")] if counts else []
    if "gone" in parts:
        return None, None, "upstream gone"
    ahead = 0
    for part in parts:
        match = re.fullmatch(r"ahead (\d+)", part)
        if match:
            ahead = int(match.group(1))
    return ahead, True, (f"ahead {ahead}" if ahead > 0 else None)


# --- Disk readers -----------------------------------------------------------------------


def _unscanned(reason: str | None) -> str | None:
    """The ``SourceCoverage.unscanned`` text: a reason without its ``unscanned:`` prefix."""
    if reason is None:
        return None
    return reason[len("unscanned: ") :] if reason.startswith("unscanned: ") else reason


def _inside(path: Path, root: Path) -> bool:
    """True when ``path`` re-resolved (symlinks followed) stays under ``root`` resolved."""
    try:
        return path.resolve().is_relative_to(root.resolve())
    except (OSError, RuntimeError, ValueError):
        return False


def _check_inside(path: Path, root: Path | None) -> None:
    if root is not None and not _inside(path, root):
        raise ReadFailed("outside root")


def _stat_key(path: Path) -> tuple[int, int]:
    st = os.stat(path)
    return st.st_size, st.st_mtime_ns


def _stable(
    path: Path, read: Callable[[], object], budget: Budget | None = None
) -> object:
    """Run ``read``; if the file changed meanwhile read once more while ``budget`` allows.

    A second change, or a change with no budget left (DESIGN 7.2, NFR-007), is a conflict.
    """
    for _ in range(2):
        before = _stat_key(path)
        result = read()
        if _stat_key(path) == before:
            return result
        if budget is not None and budget.spent():
            break
    raise ReadFailed("conflict: inconsistent observation")


def _ledger_has_final(path: Path) -> bool:
    size = os.stat(path).st_size
    with open(path, "rb") as handle:
        if size > LEDGER_LIMIT:
            # Over the limit: only the last LEDGER_SPLIT bytes are searched, and the first
            # (partial) line of that tail is dropped.
            handle.seek(size - LEDGER_SPLIT)
            data = handle.read(LEDGER_SPLIT)
            data = data.split(b"\n", 1)[1] if b"\n" in data else b""
        else:
            data = handle.read()
    text = data.decode("utf-8", "replace")
    return any(line.lstrip().startswith("FINAL:") for line in text.splitlines())


def _ledger(
    path: Path, root: Path | None, budget: Budget | None = None
) -> tuple[bool | None, str | None]:
    try:
        _check_inside(path, root)
        return bool(_stable(path, lambda: _ledger_has_final(path), budget)), None
    except ReadFailed as exc:
        return None, str(exc)
    except FileNotFoundError:
        return (
            False,
            None,
        )  # no ledger means no FINAL line, so the package is unfinished (GQ-105)
    except OSError:
        return None, "ledger not readable"


def read_ledger(path: Path, root: Path | None = None) -> bool | None:
    """True when a line starts with ``FINAL:`` (after optional blanks); None when unread."""
    return _ledger(path, root)[0]


def _marker(path: Path, root: Path) -> bool:
    """True when ``path`` exists and re-resolves inside ``root`` (an outside file is no marker)."""
    if not _inside(path, root):
        return False
    try:
        os.stat(path)
    except OSError:
        return False
    return True


def _packages(
    worktree: Path, budget: Budget | None = None
) -> tuple[tuple[PackageRecord, ...], tuple[SourceCoverage, ...]]:
    """Package records plus one unscanned row for each folder or ledger that was not read."""
    where: dict[str, dict[str, Path]] = {}
    rows: list[SourceCoverage] = []
    for location in ("to-do", "done"):
        folder = worktree / ".dev" / "tasks" / location
        if not _inside(folder, worktree):
            rows.append(
                SourceCoverage(
                    f"package folder {folder}", "unscanned", None, "outside root"
                )
            )
            continue
        try:
            with os.scandir(folder) as entries:
                names = sorted(e.name for e in entries if e.is_dir())
        except FileNotFoundError:
            continue  # no such folder: nothing to read
        except OSError:
            rows.append(
                SourceCoverage(
                    f"package folder {folder}",
                    "unscanned",
                    None,
                    "package folder not readable",
                )
            )
            continue
        for name in names:
            if not _inside(folder / name, worktree):
                rows.append(
                    SourceCoverage(
                        f"package {folder / name}", "unscanned", None, "outside root"
                    )
                )
                continue
            where.setdefault(name, {})[location] = folder / name
    records = []
    for name in sorted(where):
        places = where[name]
        location = "both" if len(places) == 2 else next(iter(places))
        marker = any(_marker(p / ".archiving", worktree) for p in places.values())
        final: bool | None = None
        if "to-do" in places:
            ledger = places["to-do"] / "progress.md"
            final, reason = _ledger(ledger, worktree, budget)
            if reason is not None:
                rows.append(
                    SourceCoverage(
                        f"package ledger {ledger}", "unscanned", None, reason
                    )
                )
        records.append(PackageRecord(name, location, final, marker, None, "unknown"))
    return tuple(records), tuple(rows)


def read_packages(worktree: Path) -> tuple[PackageRecord, ...]:
    """Package folders under ``<worktree>/.dev/tasks/{to-do,done}/``; fixed pattern only.

    ``active`` stays None (``read_worktree`` sets it from the one status call) and
    ``state`` is a placeholder that ``classify.package_state`` replaces.
    """
    return _packages(worktree)[0]


def _yaml_top(text: str) -> dict[str, object]:
    """The top-level mapping of a contract file; ``{}`` for invalid YAML or a non-mapping.

    ``yaml.safe_load`` is what ``cli/reflect/contract.py`` uses on the same file name. The
    caller has already bounded ``text`` to ``CONTRACT_LIMIT``; ``safe_load`` never builds an
    object from a tag, a document nested too deep for the parser is one more invalid file, and
    a scalar the loader rejects (``ValueError``, for example the date ``2026-13-45``) is too.
    """
    try:
        data = yaml.safe_load(text)
    except (yaml.YAMLError, RecursionError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def contract_status(text: str) -> str | None:
    """The stripped ``worker_status`` of a usable contract, else None.

    Usable means a real mapping whose ``worker_status`` is a non-empty string. Invalid YAML, a
    non-mapping, or a missing, empty or non-string status gives None. Never raises. The writer
    (``cli/contract.py``) and the kept-copy reader both use this one helper, so they cannot
    disagree about what a usable status is.
    """
    status = _yaml_top(text).get("worker_status")
    if not isinstance(status, str):
        return None
    return status.strip() or None


def _contract_from_text(
    path: Path, text: str, mtime: datetime | None = None
) -> ContractRecord:
    top = _yaml_top(text)

    def scalar(key: str) -> str | None:
        value = top.get(key)
        value = value.strip() if isinstance(value, str) else None
        return value or None

    artifacts = top.get("artifacts")
    report = scalar("report_path")
    return ContractRecord(
        path=path,
        worker_status=scalar("worker_status"),
        blocked_question=scalar("blocked_question"),
        reason=scalar("reason"),
        report_path=Path(report) if report else None,
        artifacts=tuple(Path(a) for a in artifacts if isinstance(a, str) and a)
        if isinstance(artifacts, list)
        else (),
        command=scalar("command"),
        mtime=mtime,
        # A key counts as present even when its value is empty or null; a file that is not
        # YAML or not a mapping holds none, so it is a parsed contract with every key missing.
        keys_present=tuple(sorted(k for k in top if k in WC4_KEYS)),
    )


def _contract(
    path: Path, root: Path | None, budget: Budget | None = None
) -> tuple[ContractRecord | None, str | None]:
    try:
        _check_inside(path, root)
        if os.stat(path).st_size > CONTRACT_LIMIT:
            return None, f"over {CONTRACT_LIMIT // _MIB} MiB"
        raw = _stable(path, lambda: path.read_bytes(), budget)
        # The file time of the bytes just read (SP-15 age); read once, here.
        mtime = datetime.fromtimestamp(os.stat(path).st_mtime, timezone.utc)
    except ReadFailed as exc:
        return None, str(exc)
    except (OSError, ValueError, OverflowError):
        return None, "contract not readable"
    assert isinstance(raw, bytes)
    return _contract_from_text(path, raw.decode("utf-8", "replace"), mtime), None


def read_contract(path: Path, root: Path | None = None) -> ContractRecord | None:
    """The parsed worker contract at ``path``; None when over 1 MiB, unreadable or escaping."""
    return _contract(path, root)[0]


def _head_start(handle: BinaryIO) -> datetime | None:
    """Time of the first timestamped record from byte 0, or None.

    Reads whole lines only and at most ``TRANSCRIPT_HEAD`` bytes; the first records of a Claude
    transcript (``last-prompt``, ``custom-title``) can carry no timestamp, so it reads on.
    """
    handle.seek(0)
    used = 0
    while used < TRANSCRIPT_HEAD:
        line = handle.readline(TRANSCRIPT_HEAD - used)
        if not line.endswith(b"\n"):
            return None  # a record cut by the limit, or the end of the file
        used += len(line)
        record = _json_or_none(line.decode("utf-8", "replace"))
        ts = parse_time(record.get("timestamp")) if isinstance(record, dict) else None
        if ts is not None:
            return ts
    return None


UNUSABLE_CWD = ""  # a transcript names a ``cwd`` that is not a usable absolute path


def _launch_folder(records: list[object], key: str) -> str | None:
    """The first ``cwd`` among ``records`` that is an absolute path encoding to ``key``.

    The project key is lossy, so two real folders can share one Claude project folder (issue 1238);
    a record's ``cwd`` is the real folder. A usable ``cwd`` that does not encode to ``key`` is a
    later ``cd`` of the session, not its launch folder, so it is skipped; with no ``cwd`` at all the
    result is None and the transcript is judged by its key as before. A ``cwd`` that is present but
    not an absolute text path is evidence the key alone cannot judge, so it gives ``UNUSABLE_CWD``
    (never relayed or kept) unless a usable one is found. shortcut: a session whose records show only
    a ``cd`` away from its launch folder gives None and is judged by key; no real layout shares a
    key that way, so this is not upgraded.
    """
    unusable = False
    for record in records:
        if not isinstance(record, dict) or "cwd" not in record:
            continue
        cwd = record["cwd"]
        if not (isinstance(cwd, str) and cwd.startswith("/") and "\x00" not in cwd):
            unusable = True
        elif _project_key(Path(cwd)) == key:
            return cwd
    return UNUSABLE_CWD if unusable else None


# A notification's own fields come before these; what follows is a job's output and may quote one.
_NOTICE_OUTPUT = re.compile(r"<(?:result|event)>")


class _Jobs:
    """What a session log started that may still wake the session (issue 1699)."""

    def __init__(self) -> None:
        self.pending: set[str] = set()
        self.wakes = False  # a wakeup, cron, fired task or worker-start was seen
        self._stops: dict[str, str] = {}  # TaskStop call id -> the task it stops
        self.named: set[str] = set()  # ids in helper results and job notices
        self.over: set[str] = set()  # ids this log saw end
        self.resumed: set[str] = set()  # resumed here and not ended here since

    def _end(self, task: str) -> None:
        self.pending.discard(task)
        self.resumed.discard(task)
        self.over.add(task)

    def feed(self, record: dict) -> None:
        kind = record.get("type")
        content = _get(record, "message", "content")
        blocks = (
            [b for b in content if isinstance(b, dict)]
            if isinstance(content, list)
            else []
        )
        if record.get("subtype") == "scheduled_task_fire":
            self.wakes = True
        elif kind == "assistant":
            for block in blocks:
                if block.get("type") == "tool_use":
                    self._call(block)
        elif kind == "user":
            for block in blocks:
                self._stopped(block)
                self._notice(block.get("text"))
            self._notice(content)
            self._started(record.get("toolUseResult"))
        elif kind == "queue-operation":
            self._notice(record.get("content"))
        elif kind == "attachment":
            if _get(record, "attachment", "type") == "queued_command":
                self._notice(_get(record, "attachment", "prompt"))

    def _call(self, block: dict) -> None:
        name, given = block.get("name"), block.get("input")
        given = given if isinstance(given, dict) else {}
        if name in ("ScheduleWakeup", "CronCreate"):
            self.wakes = True
        elif WORKER_START_MARK in str(given.get("command", "")):
            self.wakes = True
        elif name == "TaskStop":
            self._stops[str(block.get("id"))] = str(
                given.get("task_id") or given.get("shell_id")
            )

    def _stopped(self, block: dict) -> None:
        if block.get("type") != "tool_result":
            return
        task = self._stops.pop(str(block.get("tool_use_id")), None)
        if task is None:
            return
        if not block.get("is_error") or "not running" in str(block.get("content")):
            self._end(task)

    def _started(self, result: object) -> None:
        if not isinstance(result, dict):
            return
        for key in ("agentId", "agent_id", "resumedAgentId"):
            if result.get(key):
                self.named.add(str(result[key]))
        job = None
        if result.get("backgroundTaskId"):
            job = result["backgroundTaskId"]
        elif result.get("status") in ("async_launched", "teammate_spawned"):
            # shortcut: a team-member helper sends no end notice, so such a session is never
            # shown early; upgrade when team members report their end in the leader's log.
            job = (
                result.get("agentId") or result.get("agent_id") or result.get("taskId")
            )
        elif result.get("resumedAgentId"):
            job = result["resumedAgentId"]
            self.resumed.add(str(job))
        elif "taskId" in result and ("timeoutMs" in result or "persistent" in result):
            job = result["taskId"]  # a Monitor
        if job:
            self.pending.add(str(job))

    def _notice(self, text: object) -> None:
        if not isinstance(text, str) or not text.lstrip().startswith(
            "<task-notification>"
        ):
            return
        head = _NOTICE_OUTPUT.split(text, maxsplit=1)[0]
        task = re.search(r"<task-id>([^<]+)</task-id>", head)
        # an ordinary monitor event has no status and ends nothing
        if not task:
            return
        self.named.add(task.group(1))
        # the expiry words count only where the event starts, not where its output quotes them
        expired = text.startswith("<event>[Monitor expired after", len(head))
        if "<status>" in head or expired:
            self._end(task.group(1))


def _turn_end(records: Iterable[object]) -> tuple[datetime | None, _Jobs]:
    """(time of the assistant record that ended the last turn, the jobs of this log).

    The time is None when this log does not show an ended turn with nothing pending
    (issue 1699); ``_turn_end_confirmed`` adds what the helper logs show.
    """
    jobs = _Jobs()
    ended = None
    for record in records:
        if not isinstance(record, dict):
            continue
        jobs.feed(record)
        kind = record.get("type")
        if kind in ("user", "assistant") and not record.get("isSidechain"):
            ended = None
            if (
                kind == "assistant"
                and _get(record, "message", "stop_reason") == "end_turn"
            ):
                ended = parse_time(record.get("timestamp"))
        elif record.get("subtype") == "turn_duration":
            agents = record.get("pendingBackgroundAgentCount")
            if isinstance(agents, int) and agents > 0:
                ended = None
    return (None if jobs.pending or jobs.wakes else ended), jobs


def _log_records(
    path: Path, budget: Budget | None, size: int | None = None
) -> Iterator[dict]:
    """The records of a log, or of its first ``size`` bytes, line by line; no symlink is followed."""
    with open(path, "rb", opener=_nofollow_opener) as handle:
        info = os.fstat(handle.fileno())
        if not stat_codes.S_ISREG(info.st_mode):
            raise ReadFailed("not a regular file")
        left = info.st_size if size is None else size
        while left > 0:
            if budget is not None and budget.spent():
                raise _BudgetSpent
            line = handle.readline(left)
            if not line:
                return
            left -= len(line)
            record = _json_or_none(line.decode("utf-8", "replace"))
            if isinstance(record, dict):
                yield record


_TURN_UNKNOWN = object()  # the logs could not be checked: not the same as "still busy"


def _turn_end_confirmed(
    path: Path,
    size: int,
    tail_end: datetime,
    helpers: tuple[Path, ...],
    budget: Budget | None,
) -> datetime | None | object:
    """The ended turn checked against the whole log and the helper logs (issue 1699).

    A job a helper started is recorded in the helper's log but can report to this session.
    None when something is pending or the turn is too old to matter; ``_TURN_UNKNOWN`` when
    the budget ends or a log cannot be read.
    """
    if (_utcnow() - tail_end).total_seconds() >= QUIET_AFTER_S:
        return None
    try:
        ended, main = _turn_end(_log_records(path, budget, size))
        # a helper's own helper that no record of this log names counts as pending
        ids = {h.stem.removeprefix("agent-") for h in helpers}
        if ended is None or ids - main.named:
            return None
        pending: set[str] = set()
        over = set(main.over)
        for helper in helpers:
            jobs = _Jobs()
            for record in _log_records(helper, budget):
                jobs.feed(record)
            # a resume reuses an id, so an end in another log may be the earlier run's
            if jobs.wakes or jobs.resumed:
                return None
            pending |= jobs.pending
            over |= jobs.over
    except (_BudgetSpent, ReadFailed, OSError):
        return _TURN_UNKNOWN
    return None if pending - over else ended


class _RequestRunTracker:
    """The current run of request records of one log (issue 1264), fed record by record.

    A rule of its own: every ``assistant`` or ``user`` record ends the run, whatever it holds.
    Only ``type``, ``timestamp`` and ``isSidechain`` are read. In a session log a record with
    ``isSidechain`` true ends nothing; in a helper log every such record counts.
    """

    def __init__(self, helper: bool = False) -> None:
        self._helper = helper
        self._first: datetime | None = None
        self._newest: datetime | None = None
        self._count = 0

    def feed(self, record: dict) -> None:
        kind = record.get("type")
        if kind in ("assistant", "user"):
            if self._helper or record.get("isSidechain") is not True:
                self._first = self._newest = None
                self._count = 0
        elif kind == "api-request":
            ts = parse_time(record.get("timestamp"))
            if ts is None:
                return
            if (
                self._newest is None
                or (ts - self._newest).total_seconds() > REQUEST_GAP_MAX_S
            ):
                self._first, self._count = ts, 0
            self._newest = ts
            self._count += 1

    def run(self, log: str) -> RequestRun | None:
        if self._first is None or self._newest is None:
            return None
        return RequestRun(log, self._first, self._newest, self._count)


def _log_pieces(text: str) -> Iterator[tuple[str, object]]:
    """Each ``str.splitlines`` piece of ``text``; before the pieces of a cut record, that record.

    The ask scan keeps ``str.splitlines`` (INV-002, ``tests/sweep/test_transcript_backward.py``),
    which cuts a record at a raw U+2028, U+2029 or U+0085 so that no piece parses. The request
    run rule (issue 1264) reads such a record whole: only a newline ends a record.
    """
    for whole in text.split("\n"):
        pieces = whole.splitlines()
        if len(pieces) > 1:
            yield "", _json_or_none(whole)
        for piece in pieces:
            yield piece, None


def _tail_from_bytes(
    path: Path,
    data: bytes,
    complete: bool,
    mtime: datetime,
    start_ts: datetime | None = None,
) -> TranscriptTail:
    stamps: list[datetime] = []
    parsed: list[object] = []
    session_id: str | None = None
    last_ts: datetime | None = None
    reply_ts: datetime | None = None
    model_reply_ts: datetime | None = None  # issue 1264: a model's own reply only
    turn_times: list[datetime] = []  # assistant and user records outside side chains
    requests = _RequestRunTracker()

    def turn(record: dict) -> None:
        nonlocal model_reply_ts
        ts = parse_time(record.get("timestamp"))
        kind = record.get("type")
        if ts is None or kind not in ("assistant", "user"):
            return
        if record.get("isSidechain") is True:
            return
        turn_times.append(ts)
        message = record.get("message")
        if (
            kind == "assistant"
            and isinstance(message, dict)
            and message.get("model") != "<synthetic>"
        ):
            model_reply_ts = ts

    for line, cut_record in _log_pieces(data.decode("utf-8", "replace")):
        if isinstance(
            cut_record, dict
        ):  # a record cut at U+2028: its pieces never parse
            requests.feed(cut_record)
            turn(cut_record)
        if not line.strip():
            continue
        record = _json_or_none(line)
        if not isinstance(record, dict):
            continue  # a last line cut mid-object, or not an object
        parsed.append(record)
        requests.feed(record)
        turn(record)
        ts = parse_time(record.get("timestamp"))
        sid = record.get("sessionId")
        if ts is not None:
            stamps.append(ts)
        if ts is not None and isinstance(sid, str) and sid:
            session_id = sid  # a complete record: both fields
            last_ts = ts  # only a complete record sets the last time (a trailing
            # record without a timestamp must not blank it)
            if record.get("type") == "assistant":
                reply_ts = ts
    readable = session_id is not None
    # Open asks (issue 980): read from the records already parsed above, no extra read.
    asks = detect_asks(parsed, path.stem, parse_time) if readable else ()
    # A cut tail is known only when a person's reply is in it: a worker's own later messages
    # settle no ask, so an unsettled ask can sit before the cut (WORKER-CONTRACT.md S14).
    saw_reply = has_human_reply(parsed)
    run = requests.run(path.name) if readable else None
    log_complete = None
    if readable:
        log_complete = complete or (
            run is not None and any(t < run.first_ts for t in turn_times)
        )
    return TranscriptTail(
        path=path,
        session_id=session_id,
        readable=readable,
        last_record_ts=last_ts if readable else None,
        first_record_ts=min(stamps) if readable and stamps else None,
        tail_complete=complete,
        mtime=mtime,
        project_key=path.parent.name,
        launch_folder=_launch_folder(parsed, path.parent.name),
        asks=asks,
        ask_coverage_unknown=readable and not complete and not saw_reply,
        start_ts=start_ts if readable and not complete else None,
        last_reply_ts=reply_ts,
        # from the records read here only: ``_transcript`` confirms it against the whole log
        # and the helper logs
        turn_ended_ts=_turn_end(parsed)[0] if readable else None,
        request_run=run,
        model_reply_ts=model_reply_ts if readable else None,
        log_complete=log_complete,
    )


class _BudgetSpent(Exception):
    """The sweep's time budget ran out between two chunks of one transcript read."""


def _read_backward(
    handle: BinaryIO, size: int, budget: Budget | None = None
) -> tuple[bytes, bool]:
    """The end of a ``size``-byte transcript, read back in chunks to a person's reply.

    Goes back one ``TRANSCRIPT_CHUNK`` at a time and stops at the first chunk that holds a
    person's reply, at byte 0 (``complete`` True), or after ``TRANSCRIPT_SCAN_CAP`` bytes. The
    partial line at a chunk's start is carried into the next earlier chunk and never parsed
    alone, and the first partial line of the data returned is dropped, as a cut read always
    did. Lines are split with ``str.splitlines`` like ``_tail_from_bytes``, so both agree on
    every record. Only the new chunk's lines are parsed and asked about each time. A spent
    ``budget`` (when one is given) ends the read with ``_BudgetSpent`` before the next chunk.
    """
    wholes: list[bytes] = []  # whole lines of each chunk read, latest chunk first
    carry = b""  # the partial first line of the chunks read so far, with its newline
    pos, used = size, 0
    while pos > 0 and used < TRANSCRIPT_SCAN_CAP:
        if budget is not None and budget.spent():
            raise _BudgetSpent
        n = min(TRANSCRIPT_CHUNK, pos, TRANSCRIPT_SCAN_CAP - used)
        pos -= n
        used += n
        handle.seek(pos)
        block = handle.read(n)
        if pos == 0:  # byte 0 reached: the first line is whole
            wholes.append(block + carry)
            return b"".join(reversed(wholes)), True
        cut = block.find(b"\n")
        if cut < 0:  # one line spans the chunk: keep carrying it
            carry = block + carry
            continue
        whole = block[cut + 1 :] + carry
        carry = block[: cut + 1]
        wholes.append(whole)
        records = [
            r
            for line in whole.decode("utf-8", "replace").splitlines()
            if line.strip() and isinstance(r := _json_or_none(line), dict)
        ]
        if has_human_reply(records):
            break
    return b"".join(reversed(wholes)), False


# The search for a worker brief in an older session's log (issue 1264): its own time for all
# open Dispatches together, and how far back one log is read.
BRIEF_SEARCH_S = 10.0
BRIEF_SEARCH_CAP = 128 * 1024 * 1024


def _search_brief(
    path: Path, dispatch: str, started: datetime, out_of_time: Callable[[], bool]
) -> str:
    """Whether the brief of ``dispatch`` was put to this session at or after ``started``.

    ``found``, ``absent``, ``cap`` or ``time``; the log is read backward in chunks and the read
    stops at the first record older than ``started``. Raises ``OSError``.
    """
    needle = f"--dispatch-id {dispatch}"
    raw = needle.encode()
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with open(path, "rb", opener=lambda p, _: os.open(p, flags)) as handle:
        info = os.fstat(handle.fileno())
        if not stat_codes.S_ISREG(info.st_mode):
            raise OSError("not a regular file")
        pos, used, carry = info.st_size, 0, b""
        while pos > 0:
            if used >= BRIEF_SEARCH_CAP:
                return "cap"
            if out_of_time():
                return "time"
            n = min(TRANSCRIPT_CHUNK, pos, BRIEF_SEARCH_CAP - used)
            pos -= n
            used += n
            handle.seek(pos)
            lines = (handle.read(n) + carry).split(b"\n")
            carry = lines.pop(0) if pos else b""  # half a line unless byte 0 is here
            for line in lines:
                if raw in line and _is_brief(line, needle, started):
                    return "found"
            # the oldest record with a time ends the search when it is older
            for line in lines:
                record = _json_or_none(line.decode("utf-8", "replace"))
                if isinstance(record, dict):
                    at = parse_time(record.get("timestamp"))
                    if at is not None:
                        if at < started:
                            return "absent"
                        break
    return "absent"


def _is_brief(line: bytes, needle: str, started: datetime) -> bool:
    """A prompt put to the session itself: not a helper's, a meta or a compaction record."""
    record = _json_or_none(line.decode("utf-8", "replace"))
    if not isinstance(record, dict) or record.get("type") != "user":
        return False
    if any(record.get(k) for k in ("isMeta", "isCompactSummary", "isSidechain")):
        return False
    content = _get(record, "message", "content")
    at = parse_time(record.get("timestamp"))
    return (
        isinstance(content, str)
        and needle in content
        and at is not None
        and at >= started
    )


def _brief_proofs(
    orca_rows: list[OrcaObservation],
    transcripts: tuple[TranscriptTail, ...],
    tab_map: tuple[TabMapEntry, ...],
    sources: list[SourceCoverage],
    budget: Budget,
    scope: ProjectScope,
) -> tuple[tuple[str, str], ...]:
    """The (Dispatch id, session id) pairs shown by the brief in the log (issue 1264).

    Searched only for an open Dispatch whose pane names a session that started before it, the
    one case the join by pane refuses for that reason. Read on every scan, never from the cache.
    """
    deadline = time.monotonic() + min(BRIEF_SEARCH_S, budget.left())

    def out_of_time() -> bool:
        return time.monotonic() >= deadline or budget.spent()

    proofs: list[tuple[str, str]] = []
    seen: set[str] = set()
    for o in orca_rows:
        started = o.dispatch_started
        if (
            o.dispatch in seen
            or started is None
            or o.dispatch_ended is not None
            or o.dispatch_status not in ("pending", "dispatched")
            or not o.pane_key
        ):
            continue
        seen.add(o.dispatch)
        name = o.pane_key.replace(":", "+")
        for sid in sorted({e.session_id for e in tab_map if e.file_name == name}):
            for tail in (t for t in transcripts if t.session_id == sid):
                first = tail.first_record_ts if tail.tail_complete else tail.start_ts
                folder = tail.launch_folder
                if first is None or first.replace(microsecond=0) >= started:
                    continue
                if folder is not None and not scope.contains(folder):
                    continue
                try:
                    found = _search_brief(tail.path, o.dispatch, started, out_of_time)
                except OSError:
                    found = "read"
                if found == "found":
                    proofs.append((o.dispatch, sid))
                elif found != "absent":
                    reason = {
                        "cap": BRIEF_CAP_REASON,
                        "time": TIME_BUDGET_REASON,
                        "read": "log not readable",
                    }[found]
                    sources.append(
                        SourceCoverage(
                            BRIEF_SOURCE + o.dispatch, "unscanned", None, reason
                        )
                    )
    return tuple(dict.fromkeys(proofs))


def _entry_cap() -> Callable[[Iterable[os.DirEntry]], Iterator[os.DirEntry]]:
    """A pass-through for folder entries that fails past ``HELPER_LIST_MAX`` in all (issue 1264).

    One count per call of this function: a bound on the work of one listing. It is not a
    time limit, so the result is the same at every scan.
    """
    seen = 0

    def counted(scan: Iterable[os.DirEntry]) -> Iterator[os.DirEntry]:
        nonlocal seen
        for e in scan:
            seen += 1
            if seen > HELPER_LIST_MAX:
                raise ReadFailed("too many folder entries")
            yield e

    return counted


def _helper_mtime(path: Path, root: Path | None) -> datetime | None:
    """Newest modification time of the session's helper logs, or None (issue 1599).

    A session waiting on its helpers writes nothing to its own transcript. The logs are only
    ``stat``ed, not opened here, and no symlink is followed. None also when the folder holds
    more than ``HELPER_LIST_MAX`` entries: the session's own last reply then stands alone.
    """
    session = path.parent / path.stem
    folder = session / "subagents"
    try:
        if session.is_symlink() or folder.is_symlink():
            return None
        _check_inside(folder, root)
        with os.scandir(folder) as scan:
            times = [
                e.stat(follow_symlinks=False).st_mtime
                for e in _entry_cap()(scan)
                if e.name.endswith(".jsonl") and e.is_file(follow_symlinks=False)
            ]
        return datetime.fromtimestamp(max(times), timezone.utc) if times else None
    except (ReadFailed, OSError, ValueError, OverflowError):
        return None


def _helper_logs(path: Path, root: Path | None) -> tuple[Path, ...] | None:
    """The session's helper logs (``agent-<id>.jsonl``), listed and not opened here.

    None when the folder is there but cannot be listed safely, or holds more than
    ``HELPER_LIST_MAX`` entries (issue 1699).
    """
    session = path.parent / path.stem
    folder = session / "subagents"
    try:
        if session.is_symlink() or folder.is_symlink():
            return None
        _check_inside(folder, root)
        with os.scandir(folder) as scan:
            return tuple(
                folder / e.name
                for e in _entry_cap()(scan)
                if e.name.startswith("agent-") and e.name.endswith(".jsonl")
            )
    except FileNotFoundError:
        return ()
    except (ReadFailed, OSError, ValueError):
        return None


def _helper_run_logs(
    path: Path, root: Path | None, since: datetime
) -> list[tuple[float, Path]] | None:
    """The session's helper logs modified at or after ``since``, with their times (issue 1264).

    ``agent-*.jsonl`` directly in ``subagents/`` and in each ``subagents/workflows/<name>/``:
    one fixed level, listed and not opened here, no symlink followed. None when a folder is
    there but cannot be listed safely, or holds more than ``HELPER_LIST_MAX`` entries in all
    (a bound on the work of one listing; it is not a time limit, so the result is the same at
    every scan).
    """
    session = path.parent / path.stem
    folder = session / "subagents"
    found: list[tuple[float, Path]] = []
    counted = _entry_cap()  # one count for all the folders of this listing

    def scan_into(where: Path) -> None:
        with os.scandir(where) as scan:
            for e in counted(scan):
                if not (e.name.startswith("agent-") and e.name.endswith(".jsonl")):
                    continue
                try:
                    if not e.is_file(follow_symlinks=False):
                        continue
                    mtime = e.stat(follow_symlinks=False).st_mtime
                except FileNotFoundError:
                    continue  # removed during the scan: the other logs are still listed
                if mtime >= since.timestamp():
                    found.append((mtime, where / e.name))

    try:
        if session.is_symlink() or folder.is_symlink():
            return None
        _check_inside(folder, root)
        scan_into(folder)
        workflows = folder / "workflows"
        if workflows.is_symlink():
            return None
        if workflows.is_dir():
            with os.scandir(workflows) as scan:
                names = sorted(
                    e.name for e in counted(scan) if e.is_dir(follow_symlinks=False)
                )
            for name in names:
                try:
                    scan_into(workflows / name)
                except FileNotFoundError:
                    continue  # one workflow folder removed during the scan
    except FileNotFoundError:
        return found
    except (ReadFailed, OSError, ValueError, OverflowError):
        return None
    return found


def _helper_request_runs(
    path: Path,
    root: Path | None,
    since: datetime,
    budget: Budget | None,
    read: bool = True,
    saved: dict[str, RequestRun | None] | None = None,
) -> tuple[tuple[RequestRun, ...], int, bool, datetime | None]:
    """Request runs of the session's helper logs, the count not read, listing failed, and the
    newest write time over every listed log, read or not (issue 1264).

    Of the logs modified at or after ``since`` the ``HELPER_RUN_LOGS`` newest are read (ties by
    file name), each at most its last ``HELPER_RUN_TAIL`` bytes, until the budget is spent.
    ``read`` False (the session log itself was not read) lists and counts them, opening none.
    ``saved`` holds the run of each log read earlier, by its path below ``subagents/``; a log
    in it is not opened and each log read here is added.
    """
    saved = {} if saved is None else saved
    listed = _helper_run_logs(path, root, since)
    if listed is None:
        return (), 0, True, None
    newest = (
        datetime.fromtimestamp(max(m for m, _ in listed), timezone.utc)
        if listed
        else None
    )
    if not read:
        return (), len(listed), False, newest
    ordered = sorted(listed, key=lambda item: (-item[0], item[1].name))
    runs: list[RequestRun] = []
    unread = max(0, len(ordered) - HELPER_RUN_LOGS)
    for _, log in ordered[:HELPER_RUN_LOGS]:
        name = str(log.relative_to(path.parent / path.stem / "subagents"))
        if name in saved:
            if saved[name] is not None:
                runs.append(saved[name])
            continue
        if budget is not None and budget.spent():
            unread += 1
            continue
        try:
            with open(log, "rb", opener=_nofollow_opener) as handle:
                info = os.fstat(handle.fileno())
                if not stat_codes.S_ISREG(info.st_mode):
                    raise ReadFailed("not a regular file")
                cut = info.st_size > HELPER_RUN_TAIL
                if cut:
                    # one byte more: when it is a newline, the piece dropped below is empty
                    # and the record that starts exactly at the cut is kept
                    handle.seek(info.st_size - HELPER_RUN_TAIL - 1)
                data = handle.read(HELPER_RUN_TAIL + 1)
        except (ReadFailed, OSError):
            unread += 1
            continue
        lines = data.decode("utf-8", "replace").split("\n")
        tracker = _RequestRunTracker(helper=True)
        for line in lines[1:] if cut else lines:  # the piece before the cut: no record
            record = _json_or_none(line) if line.strip() else None
            if isinstance(record, dict):
                tracker.feed(record)
        run = saved[name] = tracker.run(log.name)
        if run is not None:
            runs.append(run)
    return tuple(runs), unread, False, newest


def _transcript(
    path: Path,
    root: Path | None,
    budget: Budget | None = None,
    note: dict | None = None,
) -> tuple[TranscriptTail, str | None]:
    """``note`` receives ``failed`` (the end of turn could not be checked, so nothing may be
    saved) and ``checked_end`` (the reply time a whole-log check started from)."""
    note = {} if note is None else note
    epoch = datetime.fromtimestamp(0, timezone.utc)

    def unreadable(mtime: datetime, reason: str) -> tuple[TranscriptTail, str]:
        return (
            TranscriptTail(
                path, None, False, None, None, False, mtime, path.parent.name
            ),
            reason,
        )

    try:
        _check_inside(path, root)
        mtime = datetime.fromtimestamp(os.stat(path).st_mtime, timezone.utc)
    except ReadFailed as exc:
        return unreadable(epoch, str(exc))
    except OSError:
        return unreadable(epoch, "transcript not readable")

    def read() -> tuple[bytes, bool, datetime | None, int]:
        size = os.stat(path).st_size
        with open(path, "rb") as handle:
            if size > TRANSCRIPT_TAIL:
                data, complete = _read_backward(handle, size, budget)
                # The session start a cut read cannot give; a read that reached byte 0 has it.
                start = None if complete else _head_start(handle)
                return data, complete, start, size
            return handle.read(), True, None, size

    def budget_stop() -> tuple[TranscriptTail, str]:
        # Only a given budget raises _BudgetSpent. The reason is the skipped-file row's text.
        assert budget is not None
        return unreadable(mtime, _unscanned(budget.budget_reason()) or "")

    try:
        result = _stable(path, read, budget)
        reason = None
    except _BudgetSpent:
        return budget_stop()
    except ReadFailed as exc:
        reason = str(exc)
        try:  # keep the last read so the row still has data; the reason forces could not determine
            result = read()
        except _BudgetSpent:  # never raised out of this branch
            return budget_stop()
        except OSError:
            return unreadable(mtime, "transcript not readable")
    except OSError:
        return unreadable(mtime, "transcript not readable")
    data, complete, start_ts, size = result  # type: ignore[misc]
    tail = _tail_from_bytes(path, data, complete, mtime, start_ts)
    if (
        reason is not None
    ):  # issue 1264: a read with an error is never "read completely"
        tail = replace(tail, log_complete=False)
    if tail.turn_ended_ts is not None:
        helpers = _helper_logs(path, root)
        if helpers is None:
            note["failed"] = True
            tail = replace(tail, turn_ended_ts=None)
        elif helpers or not complete:
            note["checked_end"] = tail.turn_ended_ts
            ended = _turn_end_confirmed(path, size, tail.turn_ended_ts, helpers, budget)
            if ended is _TURN_UNKNOWN:
                note["failed"] = True
                ended = None
            tail = replace(tail, turn_ended_ts=ended)
    return replace(tail, helper_ts=_helper_mtime(path, root)), reason


def read_transcript_tail(path: Path, root: Path | None = None) -> TranscriptTail:
    """The end of a transcript, first partial line dropped (DESIGN 7.1).

    A file up to ``TRANSCRIPT_TAIL`` (4 MiB) is read whole. A larger one is read backward from
    its end in ``TRANSCRIPT_CHUNK`` pieces until a person's reply, byte 0, or
    ``TRANSCRIPT_SCAN_CAP`` bytes; ``tail_complete`` is True only when byte 0 was reached.
    """
    return _transcript(path, root)[0]


def _tab_map(
    state_dir: Path, scope: ProjectScope | None = None
) -> tuple[tuple[TabMapEntry, ...], str | None]:
    # The tab files are still opened when a scope is given: a file name names no
    # project, so that is the one declared exception to "no foreign read". Only
    # entries whose launch folder is inside the project scope are kept.
    folder = state_dir / "ccsession" / "orca-tabs"
    try:
        with os.scandir(folder) as scan:
            names = sorted(e.name for e in scan if not e.name.startswith("."))
    except FileNotFoundError:
        return (), None  # a missing folder is readable and empty
    except OSError:
        return (), "tab map folder not readable"
    entries: list[TabMapEntry] = []
    problem: str | None = None
    for name in names:
        path = folder / name
        if not _inside(path, folder):
            problem = "outside root"
            continue
        try:
            if not path.is_file():
                continue
            lines = [s.strip() for s in path.read_text("utf-8", "replace").splitlines()]
        except OSError:
            problem = "tab map entry not readable"
            continue
        if len(lines) >= 3 and all(lines[:3]):
            if scope is not None and not scope.contains(lines[1]):
                continue
            entries.append(TabMapEntry(name, lines[0], lines[1], lines[2]))
    return tuple(entries), problem


def read_tab_map(state_dir: Path) -> tuple[TabMapEntry, ...]:
    """Entries of ``<state_dir>/ccsession/orca-tabs/``: pane key, session id, folder, handle."""
    return _tab_map(state_dir)[0]


def read_orca_version(path: Path = ORCA_VERSION_FILE) -> str | None:
    """The ``version`` field of Orca's ``package.json``; None when it cannot be read."""
    try:
        with open(path, "rb") as handle:
            data = handle.read(CONTRACT_LIMIT + 1)
    except OSError:
        return None
    if len(data) > CONTRACT_LIMIT:
        return None
    parsed = _json_or_none(data.decode("utf-8", "replace"))
    version = parsed.get("version") if isinstance(parsed, dict) else None
    return version if isinstance(version, str) and version else None


# --- Git reader -------------------------------------------------------------------------


def _worktree_state(
    path: Path,
    status: StatusParse | None,
    packages: tuple[PackageRecord, ...],
    origin_repo: str | None = None,
) -> WorktreeState:
    if status is None:
        return WorktreeState(
            path=str(path),
            status_read=False,
            uncommitted=None,
            unpushed=None,
            dev_tasks_unsaved=None,
            changed_paths=(),
            packages=packages,
            shared_package_ids=(),
            frozen=None,
        )
    changed = tuple(p for _, p in status.entries)
    unpushed: bool | None
    if status.ahead is not None and status.ahead > 0:
        unpushed = True
    elif status.has_upstream and status.ahead == 0:
        unpushed = False
    else:
        unpushed = None
    marked = tuple(
        replace(pkg, active=_package_active(pkg, changed)) for pkg in packages
    )
    return WorktreeState(
        path=str(path),
        status_read=True,
        uncommitted=bool(changed),
        unpushed=unpushed,
        dev_tasks_unsaved=any(p.startswith(".dev/tasks/") for p in changed),
        changed_paths=changed,
        packages=marked,
        shared_package_ids=(),
        frozen=None,  # set to True by classify_all from the rows' policy, never here
        upstream_note=status.header_note,
        branch=status.branch,
        origin_repo=origin_repo,
    )


def _package_active(pkg: PackageRecord, changed: tuple[str, ...]) -> bool:
    """GQ-101: active when the one status call lists a path inside the package folder."""
    places = ("to-do", "done") if pkg.location == "both" else (pkg.location,)
    prefixes = tuple(f".dev/tasks/{place}/{pkg.id}/" for place in places)
    return any(p.startswith(prefixes) for p in changed)


FILTER_REASON = "git filter could run a program"


def _filter_drivers(config: bytes) -> set[bytes]:
    """Filter driver names whose effective ``clean`` or ``process`` command is non-empty.

    ``config`` is ``git config --show-origin --list -z`` output: for each entry the origin,
    then ``key\\nvalue``. Anything else raises ``GitCallFailed`` (an unclear list is refused).
    """
    parts = config.split(b"\0")
    if parts and parts[-1] == b"":
        parts.pop()
    if len(parts) % 2:
        raise GitCallFailed("unreadable git configuration")
    effective: dict[bytes, bytes] = {}
    for entry in parts[1::2]:
        key, _, value = entry.partition(b"\n")
        effective[key] = value  # a later entry overrides an earlier one
    return {
        key[len(b"filter.") : key.rindex(b".")]
        for key, value in effective.items()
        if value
        and key.startswith(b"filter.")
        and key.endswith((b".clean", b".process"))
        and key.count(b".") >= 2
    }


_GITHUB_URL = re.compile(
    r"(?:https://(?:[^/@]+@)?github\.com/|git@github\.com:|ssh://git@github\.com/)"
    r"([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?"
)


def _origin_repo(config: bytes) -> str | None:
    """Lower-cased ``owner/name`` of ``remote.origin.url``; None for any other URL form.

    ``config`` is the ``git config --show-origin --list -z`` output ``_filter_drivers`` reads.
    """
    parts = config.split(b"\0")
    if parts and parts[-1] == b"":
        parts.pop()
    url = b""
    for entry in parts[1::2]:
        key, _, value = entry.partition(b"\n")
        if key == b"remote.origin.url":
            url = value  # a later entry overrides an earlier one
    match = _GITHUB_URL.fullmatch(url.decode("utf-8", "replace"))
    return f"{match[1]}/{match[2]}".lower() if match else None


def _filter_blocks_status(
    path: Path, fresh: Callable[[], float]
) -> tuple[bool, str | None]:
    """(blocked, origin_repo): blocked is True when a git filter with a command is selected
    by a tracked path of ``path``; origin_repo comes from the same config bytes.

    ``git status`` runs that command for a file it has to re-read. The calls only read:
    the config read, one list read of the tracked paths (bound ``GIT_LARGE_LIMIT``) and a
    batched attribute read (at most ``ATTR_BATCH_PATHS`` paths and ``ATTR_BATCH_BYTES``
    bytes of paths per call, so each reply stays far below ``OUTPUT_LIMIT``); each runs
    with fsmonitor off (``_git``). The walk stops at the first batch that holds a selected
    driver, each call asks ``fresh`` for its own timeout and the whole attribute walk
    also shares one window. A driver defined
    only in a submodule's own config is not seen here; ``--ignore-submodules=all`` on the
    status call closes it. Raises ``GitCallFailed`` when any call fails, times out or its
    output cannot be parsed (an empty tracked path, or a reply without exactly one
    path, attribute and value per path of its batch).
    """
    # shortcut: a filter named only in a submodule's own config is not seen here; the status
    # call's --ignore-submodules=all closes it. ``_dev_unsaved`` reads .dev on its own, after
    # inspecting that config; upgrade if another submodule's state is ever reported.
    config = _git(path, *CONFIG_LIST, timeout=fresh(), binary=True)
    drivers = _filter_drivers(config)
    origin = _origin_repo(config)
    if not drivers:
        return False, origin
    tracked = _git(path, *LS_FILES, timeout=fresh(), binary=True, limit=GIT_LARGE_LIMIT)
    if not tracked:
        return False, origin
    paths = tracked.split(b"\0")
    if paths[-1] == b"":  # ls-files -z ends every entry with a NUL
        paths.pop()
    if b"" in paths:
        raise GitCallFailed("unreadable tracked paths")
    window = fresh()
    deadline = time.monotonic() + window
    for batch in _attr_batches(paths):
        left = deadline - time.monotonic()
        if left <= 0:
            raise GitCallFailed(f"timeout after {window:g} s")
        stdin = b"\0".join(batch) + b"\0"
        attrs = _git(
            path, *CHECK_ATTR, timeout=min(left, fresh()), stdin=stdin, binary=True
        ).split(b"\0")
        if attrs and attrs[-1] == b"":
            attrs.pop()
        if len(attrs) != 3 * len(batch):  # path, attribute, value per path of the batch
            raise GitCallFailed("unreadable git attributes")
        if any(value in drivers for value in attrs[2::3]):
            return True, origin
    return False, origin


DEV_CONFIG_REASON = "the .dev configuration could run a program"
_DEV_IN_GITMODULES = re.compile(r"^\s*path\s*=\s*\.dev\s*$", re.MULTILINE)


def _dev_config_runs_programs(config: bytes) -> bool:
    """True for a monitor, any filter, or an include (``--file`` does not follow those)."""
    for entry in filter(None, config.split(b"\0")):
        key, separator, value = entry.partition(b"\n")
        if key == b"core.fsmonitor":
            if not separator or value.strip().lower() != b"false":
                return True
        elif key.startswith((b"filter.", b"include.", b"includeif.")):
            return True
    return False


def _dev_git_dir(dev: Path) -> Path | None:
    """The git folder ``dev/.git`` names, read as text; None when ``dev`` is not fetched."""
    dot_git = dev / ".git"
    try:
        if not os.path.lexists(dot_git):
            return None
        if dot_git.is_dir():
            return dot_git
        text = dot_git.read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError) as exc:
        raise GitCallFailed("unreadable .dev/.git") from exc
    if not text.startswith("gitdir: "):
        raise GitCallFailed("unreadable .dev/.git")
    git_dir = dev / text.removeprefix("gitdir: ")
    if not git_dir.is_dir() or os.path.lexists(git_dir / "commondir"):
        raise GitCallFailed("unreadable .dev git folder")
    return git_dir


def _dev_unsaved(
    path: Path, fresh: Callable[[], float]
) -> tuple[bool, tuple[str, ...]]:
    """(blocked, unsaved ".dev/..." paths) of a ``.dev`` submodule, which the status call of
    ``path`` leaves out (--ignore-submodules=all).

    Nothing that could start a program is read: a fetched .dev gets its configuration
    inspected as text first, and only then the guarded status call, which enters no
    submodule of its own. An unfetched .dev is plain files: every one is unsaved. Raises
    ``GitCallFailed`` when something cannot be read, so the worktree is never called clean.
    """
    dev = path / ".dev"
    try:
        modules = path / ".gitmodules"
        declared = modules.is_file() and bool(
            _DEV_IN_GITMODULES.search(modules.read_text(encoding="utf-8"))
        )
        if not dev.is_dir() or (dev.is_symlink() and not declared):
            return False, ()
        if dev.is_symlink():
            raise GitCallFailed(".dev is a link")
        git_dir = _dev_git_dir(dev)
        if git_dir is None:
            if not declared:  # a plain folder: the status call of ``path`` lists it
                return False, ()

            def stop(error: OSError) -> None:
                raise error

            return False, tuple(
                f".dev/{(Path(folder) / name).relative_to(dev).as_posix()}"
                for folder, _, names in os.walk(dev, onerror=stop)
                for name in names
            )
    except (OSError, UnicodeDecodeError) as exc:
        raise GitCallFailed("unreadable .dev") from exc
    for args in DEV_CONFIG_GIT:
        if args[2] == "config.worktree" and not os.path.lexists(git_dir / args[2]):
            continue
        if _dev_config_runs_programs(
            _git(git_dir, *args, timeout=fresh(), binary=True)
        ):
            return True, ()
    # a filter from the user's own settings that a .dev file selects
    if _filter_blocks_status(dev, fresh)[0]:
        return True, ()
    raw = _git(dev, *ALLOWED_GIT[0], timeout=fresh(), limit=GIT_LARGE_LIMIT)
    return False, tuple(f".dev/{p}" for _, p in parse_status(raw).entries)


def _attr_batches(paths: list[bytes]) -> Iterator[list[bytes]]:
    """Consecutive batches of ``paths``, each at most ``ATTR_BATCH_PATHS`` paths and
    ``ATTR_BATCH_BYTES`` bytes (every path counts its own bytes plus the NUL it is sent
    with). A path longer than the byte limit forms a batch of its own."""
    batch: list[bytes] = []
    size = 0
    for item in paths:
        cost = len(item) + 1
        if batch and (len(batch) >= ATTR_BATCH_PATHS or size + cost > ATTR_BATCH_BYTES):
            yield batch
            batch, size = [], 0
        batch.append(item)
        size += cost
    if batch:
        yield batch


# --- Progress inputs (issue 1099) -------------------------------------------------------

_ISSUE_IN_BRANCH = re.compile(r"issue-([0-9]+)")
_STAGE_LINE = re.compile(r"stage: [a-z][a-z-]{0,31}")


def _nofollow_opener(path: str, flags: int) -> int:
    """``open`` opener: never follow a symlink and never block on a FIFO."""
    return os.open(path, flags | os.O_NOFOLLOW | os.O_NONBLOCK)


def _read_regular(path: Path, root: Path, limit: int) -> bytes:
    """At most ``limit`` bytes of a regular file inside ``root``.

    Raises ``ReadFailed`` (outside the root, not a regular file, over the limit),
    ``FileNotFoundError`` or ``OSError`` (a symlink, a directory, no permission).
    """
    _check_inside(path, root)
    with open(path, "rb", opener=_nofollow_opener) as handle:
        if not stat_codes.S_ISREG(os.fstat(handle.fileno()).st_mode):
            raise ReadFailed("not a regular file")
        data = handle.read(limit + 1)
    if len(data) > limit:
        raise ReadFailed("over the byte limit")
    return data


def _stat_key_or_none(path: Path) -> tuple[int, int] | None:
    try:
        return _stat_key(path)
    except OSError:
        return None


def _stable_set(
    paths: list[Path], read: Callable[[], object], budget: Budget | None = None
) -> object:
    """``_stable`` for a set of paths: ``read`` runs again once when any file changed meanwhile.

    A second change, or a change with no budget left, is a conflict.
    """
    for _ in range(2):
        before = tuple(_stat_key_or_none(p) for p in paths)
        result = read()
        if tuple(_stat_key_or_none(p) for p in paths) == before:
            return result
        if budget is not None and budget.spent():
            break
    raise ReadFailed("conflict: inconsistent observation")


def _iso_utc(mtime_ns: int) -> str:
    moment = datetime.fromtimestamp(mtime_ns / 1e9, timezone.utc)
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


def _conflict_facts(package_key: str) -> "progress_contract.PackageFacts":
    return progress_contract.PackageFacts(
        package_key=package_key,
        plan_revision="",
        source_revision="",
        input_revision="",
        stage_index=None,
        phase="not-started",
        state="conflict",
        reason=None,
        tasks=None,
    )


def _measure_bound(
    root: Path, package_id: str, budget: Budget
) -> tuple["progress_contract.PackageFacts", int, str | None]:
    """The facts of one bound to-do package, its retry count and its ledger's change time.

    The plan, ``source.md``, the contract and the ledger are read as a set with one retry; a
    set that keeps changing is a conflict with no counts.
    """
    folder = root / ".dev" / "tasks" / "to-do" / package_id
    names = (f"{package_id}.md", "source.md", CONTRACT_FILE, "progress.md")
    paths = [folder / name for name in names]

    def read() -> list[tuple[str, bytes | None]]:
        out: list[tuple[str, bytes | None]] = []
        for path in paths:
            try:
                out.append(
                    (
                        "ok",
                        _read_regular(path, root, progress_contract.LEDGER_BOUND_BYTES),
                    )
                )
            except FileNotFoundError:
                out.append(("missing", None))
            except ReadFailed as exc:
                out.append(("over" if "limit" in str(exc) else "bad", None))
            except OSError:
                out.append(("bad", None))
        return out

    try:
        got = _stable_set(paths, read, budget)
    except ReadFailed:
        return _conflict_facts(package_id), 0, None
    (plan_s, plan_b), (src_s, src_b), (con_s, _con_b), (led_s, led_b) = got  # type: ignore[misc]
    plan_text = plan_b.decode("utf-8", "replace") if plan_b is not None else ""
    ledger_text: str | None = None
    ledger_failed: str | None = None
    if led_s == "ok" and led_b is not None:
        try:
            ledger_text = led_b.decode("utf-8")
        except UnicodeDecodeError:
            ledger_failed = "ledger-nonconforming"
    elif led_s == "over":
        ledger_failed = "ledger-over-bound"
    elif led_s == "bad":
        ledger_failed = "ledger-nonconforming"
    facts = progress_contract.measure_package(
        package_key=package_id,
        plan_text=plan_text,
        plan_sha=hashlib.sha256(plan_b or b"").hexdigest(),
        source_sha=hashlib.sha256(src_b or b"").hexdigest(),
        ledger_text=ledger_text,
        ledger_failed=ledger_failed,
        contract_present=con_s == "ok",
    )
    retries = 0
    if facts.state == "ok" and ledger_text is not None:
        retries = progress_contract.parse_ledger(ledger_text).retries
    changed_at = None
    key = _stat_key_or_none(paths[3])
    if key is not None:
        changed_at = _iso_utc(key[1])
    return facts, retries, changed_at


BRAINSTORM_LIST_LIMIT = (
    1000  # entries of one folder looked at, so a huge folder stays cheap
)
_BRAINSTORM_FILES = {
    "seed-brief": "seed-brief.md",
    "merged-requirements": "merged-requirements.md",
    "return-contract": CONTRACT_FILE,
}


def _brainstorm_changed(changed: tuple[str, ...]) -> set[str]:
    """Names of the brainstorm folders that a changed path lies inside."""
    names = set()
    for text in changed:
        parts = text.split("/")
        if (
            len(parts) >= 3
            and parts[0] == ".dev"
            and parts[1] == "brainstorms"
            and parts[2] not in ("", ".", "..")
        ):
            names.add(parts[2])
    return names


def _brainstorm_by_issue(root: Path, issue: int | None) -> set[str]:
    """Names of the brainstorm folders whose name holds ``issue-<N>-`` (``(^|-)issue-<N>-``)."""
    if issue is None:
        return set()
    pattern = re.compile(rf"(?:^|-)issue-{issue}-")
    try:
        with os.scandir(root / ".dev" / "brainstorms") as scan:
            return {
                e.name
                for e in scan
                if pattern.search(e.name) and e.is_dir(follow_symlinks=False)
            }
    except OSError:
        return set()  # no folder, or one that cannot be listed: no evidence from it


def _read_brainstorm(
    root: Path, issue: int | None, changed: tuple[str, ...]
) -> tuple[dict[str, bool] | None, bool]:
    """``(milestones present, ambiguous)`` of the one brainstorm folder bound to a worktree.

    The folder binds through the worktree's changed paths first, then through an explicit
    ``issue-<N>-`` part of a folder name; never through the greatest name. Several matches give
    ``ambiguous``; none give ``(None, False)``. Only names are read: a directory listing, plus
    a regular-file check on each artifact and on one file inside ``enrichment/``. No file is
    opened, so no content is read.
    """
    names = _brainstorm_changed(changed) or _brainstorm_by_issue(root, issue)
    if not names:
        return None, False
    if len(names) > 1:
        return None, True
    folder = root / ".dev" / "brainstorms" / next(iter(names))
    present = {name: False for name in progress_contract.SPEC_MILESTONES}
    try:
        _check_inside(folder, root)
        with os.scandir(folder) as scan:
            for count, entry in enumerate(scan):
                if count >= BRAINSTORM_LIST_LIMIT:
                    break
                for milestone, file_name in _BRAINSTORM_FILES.items():
                    if entry.name == file_name and entry.is_file(follow_symlinks=False):
                        present[milestone] = True
                if entry.name == "enrichment" and entry.is_dir(follow_symlinks=False):
                    with os.scandir(entry.path) as inner:
                        present["enrichment"] = any(
                            e.is_file(follow_symlinks=False)
                            for e in itertools.islice(inner, BRAINSTORM_LIST_LIMIT)
                        )
    except (ReadFailed, OSError):
        return None, True  # a folder that cannot be listed is unknown, not empty
    return present, False


def _read_stage(root: Path, issue: int | None) -> tuple[str | None, str | None]:
    """``(word, reason)`` of ``.dev/issues/<N>/stage.md``, else ``stage.done``.

    A file that is not a regular file inside the root, a link, over 256 bytes, or whose first
    line is not ``stage: <word>`` gives no word and the reason ``stage-unreadable``. No file at
    all gives neither.
    """
    if issue is None:
        return None, None
    folder = root / ".dev" / "issues" / str(issue)
    for name in ("stage.md", "stage.done"):
        try:
            data = _read_regular(
                folder / name, root, progress_contract.STAGE_FILE_BOUND_BYTES
            )
        except FileNotFoundError:
            continue
        except (ReadFailed, OSError):
            return None, "stage-unreadable"
        first = data.split(b"\n", 1)[0].decode("utf-8", "replace")
        if _STAGE_LINE.fullmatch(first):
            return first[len("stage: ") :], None
        return None, "stage-unreadable"
    return None, None


LOCATOR_READ_BYTES = (
    4096  # the locator's own reads: the head of source.md and of the contract
)
_SUMMARY_LINE = re.compile(r"# Summary: #([0-9]+) ")
_CONTRACT_EXCLUDED = re.compile(r"(?:status: failed|review_verdict: FAIL)\s*$")


def _read_head(path: Path, root: Path, limit: int) -> bytes:
    """The first ``limit`` bytes of a regular file inside ``root`` (a longer file is not an error)."""
    _check_inside(path, root)
    with open(path, "rb", opener=_nofollow_opener) as handle:
        if not stat_codes.S_ISREG(os.fstat(handle.fileno()).st_mode):
            raise ReadFailed("not a regular file")
        return handle.read(limit)


def _locator_entry(root: Path, package_id: str) -> tuple[int | None, bool]:
    """``(issue number, excluded)`` of one to-do package for the tasklist locator.

    The issue number is the one on a line starting ``# Summary: #<N> `` within the first five
    lines of ``source.md``; ``excluded`` is true when the contract says ``status: failed`` or
    ``review_verdict: FAIL``. Both reads are regular files only, at most 4096 bytes.
    """
    folder = root / ".dev" / "tasks" / "to-do" / package_id
    issue: int | None = None
    try:
        head = _read_head(folder / "source.md", root, LOCATOR_READ_BYTES)
        for line in head.decode("utf-8", "replace").splitlines()[:5]:
            found = _SUMMARY_LINE.match(line)
            if found:
                issue = int(found.group(1))
                break
    except (ReadFailed, OSError):
        return None, False
    excluded = False
    try:
        text = _read_head(folder / CONTRACT_FILE, root, LOCATOR_READ_BYTES)
        excluded = any(
            _CONTRACT_EXCLUDED.match(line)
            for line in text.decode("utf-8", "replace").splitlines()
        )
    except (ReadFailed, OSError):
        pass
    return issue, excluded


def _locate(
    root: Path,
    packages: tuple[PackageRecord, ...],
    memo: dict | None,
) -> dict[int, list[str]]:
    """Issue number -> the to-do packages whose ``source.md`` names it (the tasklist locator).

    ``memo`` is keyed by (package id, size, ``mtime_ns`` of ``source.md``) and shared by every
    worktree of one sweep, because ``.dev/tasks`` is tracked and each worktree lists the same
    folders; a changed size or modification time makes a new key. ``None`` reads every package.
    """
    found: dict[int, list[str]] = {}
    for record in packages:
        if record.location not in ("to-do", "both"):
            continue
        source = root / ".dev" / "tasks" / "to-do" / record.id / "source.md"
        stat_key = _stat_key_or_none(source)
        entry = None
        if memo is not None and stat_key is not None:
            entry = memo.get((record.id, *stat_key))
        if entry is None:
            entry = _locator_entry(root, record.id)
            if memo is not None and stat_key is not None:
                memo[(record.id, *stat_key)] = entry
        issue, excluded = entry
        if issue is not None and not excluded:
            found.setdefault(issue, []).append(record.id)
    return found


def _names(path: Path) -> tuple[str, str, bool]:
    """``(worktree key, label, main checkout)``: a checkout whose ``.git`` is a folder is the main one."""
    key = path.name or str(path)
    main = (path / ".git").is_dir()
    return key, "main checkout" if main else key, main


def read_progress_inputs(
    path: Path,
    packages: tuple[PackageRecord, ...],
    changed: tuple[str, ...],
    branch: str | None,
    budget: Budget,
) -> "progress_contract.WorktreeFacts":
    """The progress facts of one worktree whose ``git status`` was read (section 3.3).

    A package is bound when a changed path lies inside its folder or when the tasklist locator
    ties it to the issue number of the branch. Every read is bounded, inside the worktree root
    and read-only; no process and no git call is added. A worktree read after the budget is
    spent is unknown. Never raises.
    """
    key, label, main = _names(path)
    try:
        if budget.spent():
            return progress_contract.unknown_worktree(key, label, "unscanned-budget")
        match = _ISSUE_IN_BRANCH.search(branch or "")
        issue = int(match.group(1)) if match else None
        located: list[str] = []
        locator_ambiguous = False
        if issue is not None:
            memo = getattr(budget, "locator_memo", None)
            located = _locate(path, packages, memo).get(issue, [])
            locator_ambiguous = len(located) > 1
        facts: list[progress_contract.PackageFacts] = []
        retries = 0
        changed_at: str | None = None
        finished_evidence = False
        for record in packages:
            tied = len(located) == 1 and record.id in located
            if not (_package_active(record, changed) or tied):
                continue
            if record.location == "done":
                finished_evidence = True
                continue
            package, package_retries, package_changed = _measure_bound(
                path, record.id, budget
            )
            facts.append(package)
            retries += package_retries
            if package_changed is not None and (
                changed_at is None or package_changed > changed_at
            ):
                changed_at = package_changed
        word, stage_reason = _read_stage(path, issue)
        spec_present, spec_ambiguous = _read_brainstorm(path, issue, changed)
        spec = progress_contract.spec_milestones(spec_present)
        index, reason = progress_contract.stage_for(word, facts, spec)
        reason = stage_reason or reason
        unfinished = [
            f
            for f in facts
            if f.state == "ok" and f.phase not in ("complete", "archived")
        ]
        ambiguous = (
            locator_ambiguous or spec_ambiguous or any(f.state != "ok" for f in facts)
        )
        if unfinished or (spec is not None and spec[0] < spec[1]):
            active: bool | None = True
        elif ambiguous or stage_reason:
            active = None
        elif facts or finished_evidence or word is not None or spec is not None:
            active = False
        else:
            active, reason = None, "no-evidence"
        if facts:
            basis = "ledger+plan"
        elif spec is not None:
            basis = "artifact-presence"
        else:
            basis = "stage-file" if word else "none"
        return progress_contract.WorktreeFacts(
            worktree_key=key,
            label=label,
            active=active,
            stage_word=word,
            stage_index=index,
            basis=basis,
            retries=retries,
            last_change_at=changed_at,
            steps=progress_contract.spec_steps(spec_present),
            packages=tuple(facts),
            main_checkout=main,
            reason=reason,
        )
    except Exception:  # noqa: BLE001 - one worktree must never stop the sweep
        return progress_contract.unknown_worktree(key, label, "unread")


def _progress_reason(reason: str | None) -> str:
    """The closed worktree ``reason`` word for the ``unscanned`` text of a failed read."""
    if reason == "worktree not readable":
        return "worktree-not-readable"
    if reason in (FILTER_REASON, DEV_CONFIG_REASON):
        return "git-filter-blocked"
    return "unscanned-budget"


def _read_worktree(
    path: Path, budget: Budget
) -> tuple[WorktreeState, tuple[SourceCoverage, ...]]:
    """The state plus its git row and one row per unread package folder or ledger."""
    name = f"git status {path}"
    packages, package_rows = _packages(path, budget)
    try:
        os.stat(path)
    except OSError:
        state, row = _failed_worktree(path, packages, name, "worktree not readable")
        return state, (row, *package_rows)
    spent = False

    def fresh() -> float:  # one timeout per git call
        nonlocal spent
        timeout = budget.call_timeout()
        if timeout is None:
            spent = True
            raise GitCallFailed("timeout: time budget spent")
        return timeout

    try:
        blocked, origin_repo = _filter_blocks_status(path, fresh)
        if blocked:
            state, row = _failed_worktree(path, packages, name, FILTER_REASON)
            return state, (row, *package_rows)
        raw = _git(path, *ALLOWED_GIT[0], timeout=fresh(), limit=GIT_LARGE_LIMIT)
        blocked, dev_paths = _dev_unsaved(path, fresh)
        if blocked:
            state, row = _failed_worktree(path, packages, name, DEV_CONFIG_REASON)
            return state, (row, *package_rows)
    except GitCallFailed as exc:
        cut = spent or (str(exc).startswith("timeout") and budget.cut())
        reason = _unscanned(budget.budget_reason()) if cut else "worktree not readable"
        state, row = _failed_worktree(path, packages, name, reason)
        return state, (row, *package_rows)
    status = parse_status(raw)
    if dev_paths:
        entries = (*status.entries, *(("??", p) for p in dev_paths))
        status = replace(status, entries=entries)
    state = _worktree_state(path, status, packages, origin_repo)
    facts = read_progress_inputs(
        path, state.packages, state.changed_paths, state.branch, budget
    )
    state = replace(state, progress=facts)
    return state, (SourceCoverage(name, "read", None, None), *package_rows)


def read_worktree(path: Path, budget: Budget) -> tuple[WorktreeState, SourceCoverage]:
    """One ``git status`` for ``path`` plus its package folders; never raises."""
    state, rows = _read_worktree(path, budget)
    return state, rows[0]


def _failed_worktree(
    path: Path, packages: tuple[PackageRecord, ...], name: str, reason: str | None
) -> tuple[WorktreeState, SourceCoverage]:
    state = _worktree_state(path, None, packages)
    key, label, _main = _names(path)
    unknown = progress_contract.unknown_worktree(key, label, _progress_reason(reason))
    state = replace(state, progress=unknown)
    return state, SourceCoverage(name, "unscanned", None, reason)


# --- collect ----------------------------------------------------------------------------


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


def _age(now: datetime, mtime: datetime) -> int:
    return max(0, int((now - mtime).total_seconds()))


def _project_key(path: Path) -> str:
    """Claude Code's project folder name: every non-alphanumeric character becomes ``-``."""
    return re.sub(r"[^A-Za-z0-9]", "-", str(path))


def _task_body(task: dict) -> str | None:
    """The worker report ``body`` stored in a Task's ``result`` JSON, if any."""
    result = task.get("result")
    parsed = _json_or_none(result) if isinstance(result, str) else result
    return _text(parsed.get("body")) if isinstance(parsed, dict) else None


# The lookbehind keeps a relative token such as ``.dev/x/return-contract.yaml`` from yielding
# its tail ``/x/return-contract.yaml`` as a false absolute path (issue 766).
# A relative path is resolved against the worktree by ``relative_contract_paths``. The file
# name must end the token: ``return-contract.yaml.bak`` is another file.
_CONTRACT_PATH_RE = re.compile(
    rf"(?<![\w.~-])(/[^\s'\"`<>()]*/{re.escape(CONTRACT_FILE)})(?={END_OF_PATH})"
)
# A quoted full path may hold spaces; it is one value, read whole before the bare scan.
_QUOTED_CONTRACT_RE = re.compile(rf"([\"'])(/[^\"'\n]*/{re.escape(CONTRACT_FILE)})\1")


def _contract_candidates(obs: OrcaObservation) -> tuple[Path, ...]:
    """Contract files an Orca row's own text names: a full path or a report folder."""
    found: dict[str, None] = {}
    for text in (obs.task_spec_text, obs.body_text):
        if not text:
            continue
        for match in _QUOTED_CONTRACT_RE.finditer(text):
            found[match.group(2)] = None
        # Blank the quoted paths so a slash after a space is not read as a new path.
        for match in _CONTRACT_PATH_RE.finditer(_QUOTED_CONTRACT_RE.sub(" ", text)):
            found[match.group(1)] = None
        for folder in report_folders(text, obs.worktree_path):
            found[f"{folder}/{CONTRACT_FILE}"] = None
        for relative in relative_contract_paths(text, obs.worktree_path):
            found[relative] = None
    return tuple(Path(p) for p in found)


@dataclass
class _OrcaState:
    available: bool = True
    truncated: bool = False
    # Dispatch id of every admitted worker row -> the path of its admitted list row.
    admitted_dispatches: dict[str, str] = field(default_factory=dict)
    # Task ids of the workerless ready Tasks published for a bound Run.
    admitted_ready: set[str] = field(default_factory=set)
    # The Runs kept: named with --run, bound, tied, in input order.
    trusted_runs: list[str] = field(default_factory=list)


def _worker_page(data: object) -> tuple[list[dict], int]:
    """The object rows of one ``worker-list`` page and how many entries it held in all."""
    raw = _get(data, "workers")
    if not isinstance(raw, list):
        return [], 0
    return [w for w in raw if isinstance(w, dict)], len(raw)


def _distinct_workers(workers: list[dict]) -> int:
    """Workers read: distinct Dispatch ids; a row without a usable id counts once each."""
    ids = {
        w["dispatchId"]
        for w in workers
        if isinstance(w.get("dispatchId"), str) and w["dispatchId"]
    }
    return len(ids) + sum(
        1
        for w in workers
        if not (isinstance(w.get("dispatchId"), str) and w["dispatchId"])
    )


def _more_pages(data: object) -> tuple[bool, object | None]:
    """(more pages follow, the cursor to follow) for one ``worker-list`` reply.

    A reply with a ``page`` object says so in ``page.hasMore`` and ``page.nextCursor``. The
    concise reply of Orca 1.4.295 has no ``page`` object: a non-empty ``result.nextCursor``
    string then means more pages (issue 1599; it answered 100 of 128 Dispatches this way).
    """
    page = _get(data, "page")
    if page is not None:
        return _get(page, "hasMore") is True, _get(page, "nextCursor")
    cursor = _get(data, "nextCursor")
    return isinstance(cursor, str) and bool(cursor), cursor


def _all_worker_pages(
    run: str,
    first: object,
    budget: Budget,
    state: _OrcaState,
    sources: list[SourceCoverage],
    hold: Callable[[], bool],
) -> list[dict]:
    """Every worker row of a Run: the first page plus each page its cursor leads to.

    Pages are followed only while the reply says more follow (``page.hasMore``, or a
    ``result.nextCursor`` when there is no ``page`` object), at most ``WORKER_LIST_MAX_PAGES``
    in all, each through the budgeted, allowlisted call. Anything that leaves a worker
    unread (a missing, repeated or refused cursor, a failed or budget-cut call, a page cap,
    an entry that is not an object, or a ``page.total`` above the rows read) adds one
    unscanned source row and sets ``state.truncated``; no worker is dropped silently.
    """
    workers, entries = _worker_page(first)
    entries_read = entries
    page = _get(first, "page")
    limit = _get(page, "limit")
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 100:
        limit = WORKER_LIST_PAGE
    seen: set[str] = set()
    number = 1
    gap: tuple[str, str] | None = None
    more, cursor = _more_pages(first)
    while gap is None and more:
        number += 1
        name = f"orca worker-list {run} page {number}"
        if number > WORKER_LIST_MAX_PAGES:
            gap = (name, f"more than {WORKER_LIST_MAX_PAGES} pages")
        elif not isinstance(cursor, str) or not cursor:
            gap = (name, "page cursor missing")
        elif cursor in seen:
            gap = (name, "page cursor repeated")
        elif hold():
            gap = (name, _unscanned(budget.budget_reason()) or "")
        else:
            seen.add(cursor)
            try:
                result = _call(
                    budget,
                    "orchestration",
                    "worker-list",
                    "--run",
                    run,
                    "--json",
                    "--limit",
                    str(limit),
                    "--cursor",
                    cursor,
                )
            except ValueError:  # the cursor is outside the validated form
                gap = (name, "page cursor refused")
                continue
            if result.kind != "ok":
                gap = (name, _unscanned(result.reason) or "orca call failed")
                if result.kind == "unavailable":
                    state.available = False
                continue
            rows, entries = _worker_page(result.data)
            workers += rows
            entries_read += entries
            sources.append(SourceCoverage(name, "read", None, None))
            page = _get(result.data, "page")
            more, cursor = _more_pages(result.data)
    if gap is None:
        total = _get(page, "total")
        dropped = entries_read - len(workers)
        if dropped:
            gap = (
                f"orca worker-list {run} rows",
                f"worker entries that were not objects were dropped: {dropped}",
            )
        elif isinstance(total, int) and not isinstance(total, bool):
            distinct = _distinct_workers(workers)
            if total > distinct:  # a worker repeated across pages counts once
                gap = (
                    f"orca worker-list {run} rows",
                    f"{distinct} of {total} workers read",
                )
    if gap is not None:
        sources.append(SourceCoverage(gap[0], "unscanned", None, gap[1]))
        state.truncated = True
    return workers


def _orca_reads(
    runs: tuple[str, ...],
    budget: Budget,
    state: _OrcaState,
    sources: list[SourceCoverage],
    *,
    scope: ProjectScope,
    bound: frozenset[str] = frozenset(),
    from_ledger: bool = False,
    exempt: frozenset[str] = frozenset(),
    cache: "cache_mod.Cache | None" = None,
) -> list[OrcaObservation]:
    """worker-list and task-list (ready and all) for every Run, then worker-show.

    The shows start only after every ``worker-list`` is read. With the default
    ``Budget(shows=None)`` the show allowance is sized from the workers the Runs hold, so only
    the 90-second time budget bounds the shows; an explicit integer cap is split across the
    Runs by the rows each one really has. The bounds are listed above ``WORKER_LIST_PAGE``.

    Only a worker whose list row has a path inside the project scope is read. A Run is
    trusted when it is bound, named with ``--run`` (``from_ledger`` false) or tied (it holds
    an admitted worker); the source rows of an untrusted ledger Run are never committed.

    Once only the ``Budget`` reserve is left, a ledger Run outside ``exempt`` gets no further
    ``worker-list`` or ``task-list`` call; each skip is an unscanned source (issue 1699).
    """
    rows: list[OrcaObservation] = []
    fetched: list[tuple[str, list[dict], list[dict], dict[str, dict]]] = []
    hidden: dict[str, set] = {}
    pathless_total = 0
    ready_hidden = 0
    generic_failed = False
    generic_held = False

    def skip(name: str, sink: list[SourceCoverage]) -> None:
        sink.append(SourceCoverage(name, "unscanned", None, "orca unavailable"))

    def record(
        name: str, result: OrcaResult, sink: list[SourceCoverage], note: str = "read"
    ) -> bool:
        """Source row for one call; True when the call gave data."""
        if result.kind == "ok":
            sink.append(SourceCoverage(name, note, None, None))
            return True
        sink.append(SourceCoverage(name, "unscanned", None, _unscanned(result.reason)))
        if result.kind == "unavailable":
            state.available = False  # host state: committed whatever the Run
        return False

    def generic_row() -> None:
        nonlocal generic_failed
        if not generic_failed:
            generic_failed = True
            sources.append(
                SourceCoverage(
                    "orca worker-list (ledger Run)",
                    "call failed",
                    None,
                    "orca unavailable",
                )
            )

    over = _unscanned(budget.budget_reason())

    def held_row() -> None:
        """One unnamed row for ledger Runs the time budget left unread or read in part."""
        nonlocal generic_held
        state.truncated = True  # so no session is taken to have no Orca origin
        if not generic_held:
            generic_held = True
            sources.append(
                SourceCoverage("orca worker-list (ledger Run)", "unscanned", None, over)
            )

    for run in runs:
        list_name, task_name = f"orca worker-list {run}", f"orca task-list {run}"
        ready_name = f"orca task-list --ready {run}"
        ledger_run = from_ledger and run not in bound
        spare = ledger_run and run not in exempt

        def held(spare: bool = spare) -> bool:
            return spare and budget.reserved()

        if not state.available:
            if ledger_run:
                generic_row()  # tie unknown: nothing that names the Run is committed
                continue
            for name in (list_name, ready_name, task_name):
                skip(name, sources)
            state.trusted_runs.append(run)
            continue
        if held():
            held_row()  # not read, so its tie to the project is unknown
            continue
        buf: list[SourceCoverage] = []
        sub = _OrcaState(available=state.available)
        listing = _call(budget, "orchestration", "worker-list", "--run", run, "--json")
        workers: list[dict] = []
        listed = record(list_name, listing, buf)
        if listed:
            workers = _all_worker_pages(run, listing.data, budget, sub, buf, held)
            if not sub.available:
                state.available = False
        admitted = [
            w for w in workers if (p := _list_row_path(w)) and scope.contains(p)
        ]
        pathless = [w for w in workers if _list_row_path(w) is None]
        kept = {id(w) for w in admitted}
        removed = [w for w in workers if id(w) not in kept]
        tied = bool(admitted)
        if ledger_run and not tied:
            if not listed:
                generic_row()
            elif workers and len(pathless) == len(workers):
                pathless_total += len(pathless)  # counted, the Run is never named
                state.truncated = state.truncated or sub.truncated  # a cut page
            # a call of this Run was stopped by the time budget
            if any(s.unscanned == over for s in buf):
                held_row()
            continue  # no other row and no further call
        # The Run is trusted from here on: bound, named with --run, or tied.
        state.trusted_runs.append(run)
        state.truncated = state.truncated or sub.truncated
        sources.extend(buf)
        pathless_total += len(pathless)
        task_calls = tied or run in bound
        if not task_calls:
            if listed:
                sources.append(
                    SourceCoverage(
                        f"orca Run {run}", "not tied to this project", None, "not read"
                    )
                )
                reason = "not tied to this project"
            elif state.available:
                reason = _unscanned(listing.reason)
            else:
                reason = "orca unavailable"
            for name in (ready_name, task_name):
                sources.append(SourceCoverage(name, "unscanned", None, reason))
            continue
        if listed and workers and not tied and any(_list_row_path(w) for w in workers):
            sources.append(
                SourceCoverage(
                    f"orca Run {run}",
                    "bound Run not tied to this checkout",
                    None,
                    "no worker worktree is inside the project folders",
                )
            )
        for w in admitted:
            dispatch = w.get("dispatchId")
            path = _list_row_path(w)
            if isinstance(dispatch, str) and path is not None:
                state.admitted_dispatches.setdefault(dispatch, path)
        hidden[run] = {w.get("taskId") for w in removed}
        tasks_by_id: dict[str, dict] = {}
        ready_tasks: list[dict] = []
        if not state.available:
            skip(ready_name, sources)
        elif held():
            sources.append(SourceCoverage(ready_name, "unscanned", None, over))
        else:
            ready = _call(
                budget, "orchestration", "task-list", "--ready", "--run", run, "--json"
            )
            if record(ready_name, ready, sources):
                raw = _get(ready.data, "tasks")
                ready_tasks = (
                    [t for t in raw if isinstance(t, dict)]
                    if isinstance(raw, list)
                    else []
                )
        if not state.available:
            skip(task_name, sources)
        elif held():
            sources.append(SourceCoverage(task_name, "unscanned", None, over))
        else:
            every = _call(budget, "orchestration", "task-list", "--run", run, "--json")
            if record(task_name, every, sources):
                raw = _get(every.data, "tasks")
                for task in raw if isinstance(raw, list) else []:
                    if isinstance(task, dict) and isinstance(task.get("id"), str):
                        tasks_by_id[task["id"]] = task
        if run not in bound:
            known = {w.get("taskId") for w in workers}
            ready_hidden += sum(
                1
                for t in ready_tasks
                if isinstance(t.get("id"), str) and t["id"] not in known
            )
            ready_tasks = []
        fetched.append((run, admitted, ready_tasks, tasks_by_id))
    if pathless_total:
        sources.append(
            SourceCoverage(
                "orca worker rows",
                f"{pathless_total} without a worktree path",
                None,
                "not read: unknown ownership is foreign",
            )
        )
    if ready_hidden:
        sources.append(
            SourceCoverage(
                "orca ready Tasks",
                f"{ready_hidden} not shown",
                None,
                "Run is not the bound Run",
            )
        )
    budget.share_shows(runs, {run: _show_demand(w) for run, w, _, _ in fetched})
    shows = _read_shows(fetched, budget, state, cache)
    for run, workers, ready_tasks, tasks_by_id in fetched:
        rows.extend(
            _run_rows(
                run,
                workers,
                ready_tasks,
                tasks_by_id,
                shows,
                sources,
                hidden_task_ids=hidden.get(run, set()),
                state=state,
            )
        )
    return rows


def _show_demand(workers: list[dict]) -> int:
    """Shows a Run needs: one per valid Dispatch id whose duplicate rows all agree."""
    raws: dict[str, list[dict]] = {}
    for row in workers:
        dispatch = row.get("dispatchId")
        if isinstance(dispatch, str) and re.fullmatch(DISPATCH_ID_RE, dispatch):
            raws.setdefault(dispatch, []).append(row)
    return sum(1 for rs in raws.values() if all(r == rs[0] for r in rs))


def _run_rows(
    run: str,
    workers: list[dict],
    ready_tasks: list[dict],
    tasks_by_id: dict[str, dict],
    shows: dict[tuple[str, str], ShowRead],
    sources: list[SourceCoverage],
    hidden_task_ids: set | None = None,
    state: _OrcaState | None = None,
) -> list[OrcaObservation]:
    raws: dict[str, list[dict]] = {}
    for row in workers:
        raws.setdefault(str(row.get("dispatchId")), []).append(row)
    shown: set[str] = set()
    rows: list[OrcaObservation] = []
    for index, row in enumerate(workers):
        dispatch = row.get("dispatchId")
        if not isinstance(dispatch, str) or not re.fullmatch(DISPATCH_ID_RE, dispatch):
            # An id the allowlist would refuse is never put into an argv. A row whose id is
            # missing, not a string or empty is dropped (only this source row remains), so
            # the FR-010 guard cannot see it; whether real Orca emits such rows is unverified.
            name = f"orca worker-list {run} row {index}"
            sources.append(
                SourceCoverage(
                    name, "unscanned", None, "row without a valid Dispatch id"
                )
            )
            if isinstance(dispatch, str) and dispatch:
                rows.append(
                    _with_task(parse_worker_show(run, row, None), row, tasks_by_id)
                )
            continue
        disagree = any(r != raws[dispatch][0] for r in raws[dispatch])
        if disagree:
            # Duplicate rows that differ are kept apart; no show is used to pick one.
            obs = replace(
                parse_worker_show(run, row, None),
                dispatch_status=_text(row.get("dispatchStatus")),
            )
            rows.append(_with_task(obs, row, tasks_by_id))
            continue
        show, source_row = shows[(run, dispatch)]
        if dispatch not in shown:  # a repeated, agreeing row adds no second source row
            shown.add(dispatch)
            sources.append(source_row)
        rows.append(_with_task(parse_worker_show(run, row, show), row, tasks_by_id))
    known = {r.get("taskId") for r in workers} | (hidden_task_ids or set())
    for task in ready_tasks:
        task_id = task.get("id")
        if isinstance(task_id, str) and task_id not in known:
            if state is not None:
                state.admitted_ready.add(task_id)
            rows.append(
                OrcaObservation(
                    dispatch=task_id,
                    run=run,
                    status="ready",
                    task_spec_text=_text(task.get("spec")),
                )
            )
    return rows


ShowRead = tuple[object | None, SourceCoverage]

# The ``worker-show`` fields ``parse_worker_show`` reads: nothing else of a reply is saved.
_SHOW_FIELDS = (
    ("dispatch", "id"),
    ("dispatch", "assigneeHandle"),
    ("dispatch", "assigneePaneKey"),
    ("dispatch", "dispatchedAt"),
    ("dispatch", "completedAt"),
    ("dispatch", "status"),
    ("dispatch", "taskId"),
    ("dispatch", "retryOfDispatchId"),
    ("projection", "liveness", "verdict"),
    ("projection", "outcome"),
    ("projection", "parent"),
    ("projection", "resource", "terminalState"),
    ("projection", "nextAction", "kind"),
    ("observation", "agentWait"),
    ("terminal", "agentWait"),
    ("terminal", "worktreePath"),
    ("worker", "worktreeId"),
)


def _saved_show(show: object) -> dict:
    """The part of a ``worker-show`` reply that is kept; an absent field stays absent."""
    small: dict = {}
    for *parents, leaf in _SHOW_FIELDS:
        block = _get(show, *parents)
        if isinstance(block, dict) and leaf in block:
            target = small
            for key in parents:
                target = target.setdefault(key, {})
            target[leaf] = block[leaf]
    return small


def _live_terminals(budget: Budget) -> tuple[set[str], set[str]] | None:
    """(handles, pane keys) of the live local terminals, or None when that is not proven."""
    result = _call(budget, "terminal", "list", "--json", "--limit", "10000")
    if result.kind != "ok":
        return None
    rows = _get(result.data, "terminals")
    hosts = _get(result.data, "hostScope", "hostIds")
    if (
        not isinstance(rows, list)
        or not isinstance(hosts, list)
        or "local" not in hosts
        or _get(result.data, "truncated") is not False
        or _get(result.data, "totalCount") != len(rows)
    ):
        return None
    handles: set[str] = set()
    panes: set[str] = set()
    for row in rows:
        handle, tab, leaf = (_get(row, k) for k in ("handle", "tabId", "leafId"))
        if not all(isinstance(v, str) and v for v in (handle, tab, leaf)):
            return None
        handles.add(handle)
        panes.add(f"{tab}:{leaf}")
    return handles, panes


def _row_key(row: dict) -> str:
    return hashlib.sha256(json.dumps(row, sort_keys=True).encode()).hexdigest()


def _dead_terminal(row: dict, show: object, live: tuple[set[str], set[str]]) -> bool:
    """True when neither the worker's terminal handle nor its pane is live."""
    handle = row.get("terminal")
    pane = _get(show, "dispatch", "assigneePaneKey")
    assignee = _get(show, "dispatch", "assigneeHandle")
    return (
        row.get("host") == "local"
        and isinstance(handle, str)
        and bool(handle)
        and isinstance(pane, str)
        and bool(pane)
        and handle not in live[0]
        and (
            assignee is None or (isinstance(assignee, str) and assignee not in live[0])
        )
        and pane not in live[1]
    )


def _show_call(
    dispatch: str, budget: Budget, state: _OrcaState, running: bool = False
) -> ShowRead:
    """One ``worker-show`` call: the reply (or None) and its source row; safe to run in a thread."""
    name = f"orca worker-show {dispatch}"
    if not state.available:  # an outage seen by an earlier show stops the later ones
        return None, SourceCoverage(name, "unscanned", None, "orca unavailable")
    if not running and budget.reserved():
        reason = _unscanned(budget.budget_reason())
        return None, SourceCoverage(name, "unscanned", None, reason)
    result = _call(
        budget,
        "orchestration",
        "worker-show",
        "--dispatch",
        dispatch,
        "--json",
        "--full",
    )
    if result.kind == "ok":
        return result.data, SourceCoverage(name, "read", None, None)
    if result.kind == "unavailable":
        state.available = False
    return None, SourceCoverage(name, "unscanned", None, _unscanned(result.reason))


def _show_jobs(run: str, workers: list[dict]) -> list[str]:
    """The Dispatch ids of ``run`` that get a show, in worker order, each once.

    A valid id whose duplicate rows all agree; the same rule ``_show_demand`` counts.
    """
    raws: dict[str, list[dict]] = {}
    for row in workers:
        raws.setdefault(str(row.get("dispatchId")), []).append(row)
    jobs: dict[str, None] = {}
    for row in workers:
        dispatch = row.get("dispatchId")
        if (
            isinstance(dispatch, str)
            and re.fullmatch(DISPATCH_ID_RE, dispatch)
            and all(r == raws[dispatch][0] for r in raws[dispatch])
        ):
            jobs[dispatch] = None
    return list(jobs)


def _read_shows(
    fetched: list[tuple[str, list[dict], list[dict], dict[str, dict]]],
    budget: Budget,
    state: _OrcaState,
    cache: "cache_mod.Cache | None" = None,
) -> dict[tuple[str, str], ShowRead]:
    """Every ``worker-show`` of every Run, read by ``SHOW_THREADS`` threads.

    The show allowance is decided here, in worker order, before any call starts, so the
    allowance and the rows are the same whatever the thread count. The calls then run in
    parallel (``SHOW_THREADS`` of 1 runs them one by one) and each result keeps its own
    slot, so the rows come back in worker order. An outage seen by one show stops the
    shows that have not started; a call already running finishes. The shows of running
    workers start first, and only they start once the ``Budget`` reserve is reached.

    With a ``cache``, a finished worker whose list row has not changed and whose terminal is
    not live keeps its saved reading: no call, no allowance, whatever time is left.
    """
    done: dict[tuple[str, str], ShowRead] = {}
    todo: list[tuple[str, str]] = []
    running: set[tuple[str, str]] = set()
    rows: dict[tuple[str, str], dict] = {}
    live = None
    if cache is not None and state.available and any(w for _, w, _, _ in fetched):
        live = _live_terminals(budget)
    for run, workers, _, _ in fetched:
        for w in workers:
            rows.setdefault((run, str(w.get("dispatchId"))), w)
        running.update(
            (run, str(w.get("dispatchId"))) for w in workers if worker_running(w)
        )
        for dispatch in _show_jobs(run, workers):
            name = f"orca worker-show {dispatch}"
            if not state.available:
                done[(run, dispatch)] = (
                    None,
                    SourceCoverage(name, "unscanned", None, "orca unavailable"),
                )
                continue
            row = rows[(run, dispatch)]
            entry = None if live is None else cache.load("workers", dispatch)
            if (
                entry is not None
                and entry.get("row") == _row_key(row)
                and _dead_terminal(row, entry.get("show"), live)
            ):
                done[(run, dispatch)] = (
                    entry["show"],
                    SourceCoverage(name, "read", None, None),
                )
            elif not budget.take_show(run):
                done[(run, dispatch)] = (
                    None,
                    SourceCoverage(name, "unscanned", None, budget.show_cap_reason()),
                )
            else:
                todo.append((run, dispatch))
    todo.sort(key=lambda key: key not in running)  # stable: rows keep their own order

    def show(key: tuple[str, str]) -> ShowRead:
        read = _show_call(key[1], budget, state, key in running)
        data = read[0]
        if (
            live is not None
            and _get(data, "dispatch", "status") in ("completed", "failed")
            and parse_time(_get(data, "dispatch", "completedAt")) is not None
            and _dead_terminal(rows[key], data, live)
        ):
            cache.save(
                "workers",
                key[1],
                {"row": _row_key(rows[key]), "show": _saved_show(data)},
            )
        return read

    if SHOW_THREADS > 1 and len(todo) > 1:
        with ThreadPoolExecutor(max_workers=SHOW_THREADS) as pool:
            results = list(pool.map(show, todo))
    else:
        results = [show(key) for key in todo]
    done.update(zip(todo, results))
    return done


def _with_task(
    obs: OrcaObservation, row: dict, tasks_by_id: dict[str, dict]
) -> OrcaObservation:
    task = (
        tasks_by_id.get(row.get("taskId"))
        if isinstance(row.get("taskId"), str)
        else None
    )
    if task is None:
        return obs
    return replace(
        obs, task_spec_text=_text(task.get("spec")), body_text=_task_body(task)
    )


def _repo_ids(item: object) -> tuple[str | None, str | None]:
    """The non-empty ``repoId`` and ``repo`` strings of a ``worktree ps`` row."""
    ids = []
    for key in ("repoId", "repo"):
        value = _get(item, key)
        ids.append(value if isinstance(value, str) and value else None)
    return ids[0], ids[1]


def _worktree_paths(
    root: Path, result: OrcaResult | None, scope: ProjectScope
) -> tuple[tuple[Path, ...], tuple[SourceCoverage, ...]]:
    """The root, then each project path from ``worktree ps``, and the coverage rows.

    A listed path outside the scope is dropped without a trace. A path inside it is
    admitted when no reference row exists or its repo id or repo name matches the
    reference row's (the row of the root, else of the main checkout).
    """
    paths: dict[Path, None] = {root: None}
    rows: list[SourceCoverage] = []
    raw = _get(result.data, "worktrees") if result is not None else None
    listed: list[tuple[Path, object]] = []
    for item in raw if isinstance(raw, list) else []:
        text = _get(item, "path")
        if isinstance(text, str) and text:
            try:
                listed.append((Path(text).resolve(), item))
            except (OSError, RuntimeError):
                continue
    reference: tuple[str | None, str | None] = (None, None)
    for target in (scope.root, scope.main):
        if target is None:
            continue
        found = next((_repo_ids(i) for p, i in listed if p == target), None)
        if found is not None:
            # The first target that has a row decides; a row with neither id is "no reference".
            reference = found
            break
    has_reference = bool(reference[0] or reference[1])
    not_read = 0
    admitted_other = False
    for path, item in listed:
        if not scope.contains(path):
            continue
        repo_id, repo = _repo_ids(item)
        if (
            not has_reference
            or (repo_id is not None and repo_id == reference[0])
            or (repo is not None and repo == reference[1])
        ):
            if path != root:
                admitted_other = True
            paths[path] = None
        else:
            not_read += 1
    if not_read:
        rows.append(
            SourceCoverage(
                "project worktrees",
                f"{not_read} not read",
                None,
                "repo id and repo name differ from the root's",
            )
        )
    if admitted_other and not has_reference:
        rows.append(
            SourceCoverage(
                "project scope",
                "repo check not run",
                None,
                "root has no listing row",
            )
        )
    return tuple(paths), tuple(rows)


def collect(
    ctx: SweepContext, runs: tuple[str, ...], root: Path, budget: Budget
) -> SweepInput:
    """Gather every source into one ``SweepInput``; a failed source becomes an unscanned row."""
    started = _utcnow()
    runs = tuple(dict.fromkeys(runs))
    sources: list[SourceCoverage] = []
    version = read_orca_version()
    state = _OrcaState()
    scope = ctx.scope if ctx.scope is not None else project_scope(root)
    cache = cache_mod.open_cache(scope)
    orca_rows = _orca_reads(
        runs,
        budget,
        state,
        sources,
        scope=scope,
        bound=frozenset(ctx.bound_runs),
        from_ledger=ctx.run_source is not None,
        exempt=frozenset(ctx.reserve_exempt),
        cache=cache,
    )

    ps_result: OrcaResult | None = None
    if state.available:
        ps_result = _call(budget, "worktree", "ps", "--json")
        if ps_result.kind == "ok":
            cut = _get(ps_result.data, "truncated") is True
            sources.append(
                SourceCoverage(
                    "orca worktree ps",
                    "read",
                    None,
                    "worktree list truncated" if cut else None,
                )
            )
        else:
            sources.append(
                SourceCoverage(
                    "orca worktree ps", "unscanned", None, _unscanned(ps_result.reason)
                )
            )
            if ps_result.kind == "unavailable":
                state.available = False
            ps_result = None
    else:
        sources.append(
            SourceCoverage("orca worktree ps", "unscanned", None, "orca unavailable")
        )

    if not scope.known:
        sources.append(
            SourceCoverage(
                "project scope", "root only", None, f"identity unknown: {scope.reason}"
            )
        )
    if ps_result is not None and _get(ps_result.data, "truncated") is True:
        sources.append(
            SourceCoverage(
                "project scope",
                "listing truncated",
                None,
                "own worktrees may be missing",
            )
        )
    paths, path_rows = _worktree_paths(root.resolve(), ps_result, scope)
    sources.extend(path_rows)
    # An admitted worker's show answer may name a foreign folder; repair it now, because
    # a relative contract path is placed against it (the guard below stays as a backstop).
    orca_rows = [
        replace(o, worktree_path=state.admitted_dispatches[o.dispatch])
        if o.dispatch in state.admitted_dispatches
        and o.worktree_path is not None
        and not scope.contains(o.worktree_path)
        else o
        for o in orca_rows
    ]
    contracts = _read_contracts(
        orca_rows, paths, started, sources, budget, root=root.resolve()
    )
    # A worker's own folder is read too when its worktree is gone: it is not in ``paths`` (the
    # root plus ``worktree ps``), yet its transcript is the one the worker row must join.
    transcript_paths = tuple(
        dict.fromkeys((*paths, *_worker_folders(orca_rows, scope)))
    )
    transcripts = _read_transcripts(
        transcript_paths, sources, budget, since=ctx.window_start, cache=cache
    )
    if cache is not None and not budget.spent():
        cache.prune()
    # The tab map and the brief search come before the worktree reads, so those cannot use up
    # the time first (issue 1264).
    state_dir = Path(
        os.environ.get("XDG_STATE_HOME") or (Path.home() / ".local" / "state")
    )
    tab_map, problem = _tab_map(state_dir, scope)
    brief_proofs = _brief_proofs(
        orca_rows, transcripts, tab_map, sources, budget, scope
    )
    # Logs are read before these: the questions are in the logs, and git status on every
    # worktree can take most of the time budget. What is cut is reported unread.
    worktrees = []
    for path in paths:
        worktree, rows = _read_worktree(path, budget)
        worktrees.append(worktree)
        sources.extend(rows)
    sources.append(
        SourceCoverage(
            "ccsession orca-tabs",
            "unscanned" if problem else f"{len(tab_map)} entries",
            None,
            problem,
        )
    )
    sources.append(SourceCoverage("remote hosts", "unknown", None, None))

    orca_rows, contracts, transcripts, tab_map, worktrees, removed = _scope_guard(
        scope,
        paths,
        state,
        orca_rows,
        contracts,
        transcripts,
        tab_map,
        worktrees,
        transcript_paths,
    )
    if removed:
        sources.append(
            SourceCoverage(
                "scope guard",
                f"removed {removed} items",
                None,
                "outside the project scope",
            )
        )

    return SweepInput(
        orca_rows=tuple(orca_rows),
        contracts=contracts,
        transcripts=transcripts,
        tab_map=tab_map,
        worktrees=tuple(worktrees),
        sources=tuple(sources),
        orca_available=state.available,
        orca_binary=orca_binary(),
        orca_version=version,
        truncated=state.truncated,
        collected_start=started,
        collected_end=_utcnow(),
        trusted_runs=tuple(state.trusted_runs),
        brief_proofs=brief_proofs,
    )


def _worker_folders(
    orca_rows: list[OrcaObservation], scope: ProjectScope
) -> tuple[Path, ...]:
    """The in-scope worktree folder of each worker row, whether or not it still exists."""
    folders: list[Path] = []
    for o in orca_rows:
        if o.worktree_path is None or not scope.contains(o.worktree_path):
            continue
        try:
            folders.append(Path(o.worktree_path).resolve())
        except (OSError, RuntimeError):
            continue
    return tuple(folders)


def _scope_guard(
    scope: ProjectScope,
    paths: tuple[Path, ...],
    state: _OrcaState,
    orca_rows: list[OrcaObservation],
    contracts: tuple[ContractRecord, ...],
    transcripts: tuple[TranscriptTail, ...],
    tab_map: tuple[TabMapEntry, ...],
    worktrees: list[WorktreeState],
    transcript_paths: tuple[Path, ...] | None = None,
) -> tuple[
    list[OrcaObservation],
    tuple[ContractRecord, ...],
    tuple[TranscriptTail, ...],
    tuple[TabMapEntry, ...],
    list[WorktreeState],
    int,
]:
    """Drop anything still outside the project scope; returns the cleaned data and the removed count."""
    keys = {
        _project_key(p)
        for p in (paths if transcript_paths is None else transcript_paths)
    }
    kept_worktrees = [w for w in worktrees if scope.contains(w.path)]
    # The key is lossy: a transcript that names its real folder must also lie in the scope
    # (issue 1238), so `worktrees/<main>-tools/issue-5` is dropped beside `worktrees/<main>/tools-issue-5`.
    kept_transcripts = tuple(
        t
        for t in transcripts
        if t.project_key in keys
        and (
            t.launch_folder is None
            or (t.launch_folder != UNUSABLE_CWD and scope.contains(t.launch_folder))
        )
    )
    kept_contracts = tuple(
        c for c in contracts if any(_inside(c.path, p) for p in paths)
    )
    kept_tabs = tuple(e for e in tab_map if scope.contains(e.launch_dir))
    kept_obs: list[OrcaObservation] = []
    for obs in orca_rows:
        admitted_path = state.admitted_dispatches.get(obs.dispatch)
        if admitted_path is None and obs.dispatch not in state.admitted_ready:
            continue
        if (
            admitted_path is not None
            and obs.worktree_path is not None
            and not scope.contains(obs.worktree_path)
        ):
            obs = replace(obs, worktree_path=admitted_path)
        kept_obs.append(obs)
    removed = (
        (len(worktrees) - len(kept_worktrees))
        + (len(transcripts) - len(kept_transcripts))
        + (len(contracts) - len(kept_contracts))
        + (len(tab_map) - len(kept_tabs))
        + (len(orca_rows) - len(kept_obs))
    )
    return (
        kept_obs,
        kept_contracts,
        kept_transcripts,
        kept_tabs,
        kept_worktrees,
        removed,
    )


WORKTREE_GONE_REASON = "worktree removed: contract gone"


def _outside_reason(candidate: Path, obs: OrcaObservation) -> str:
    """Why a contract path lies outside the allowed roots: its worker's worktree is gone, or it is elsewhere."""
    if obs.worktree_path and _inside(candidate, Path(obs.worktree_path)):
        try:
            if not Path(obs.worktree_path).is_dir():
                return WORKTREE_GONE_REASON
        except OSError:
            pass
    return "outside root"


KEPT_REFUSED = "kept copy refused: "
KEPT_COVERAGE = "read (kept copy)"
KEPT_COVERAGE_NO_END = "read (kept copy; window check skipped: dispatch_ended absent)"
KEPT_COVERAGE_NO_START = "read (kept copy; window start unknown)"
# How long after Orca's ``dispatch_ended`` a coordinator may still keep a copy. The owner stated
# 24 hours on 2026-12-04; the evidence is ./artifacts/kept-at-slack.md of the plan package
# (not derived from fixtures: their times are worker report times, never coordinator admit times).
KEPT_AT_SLACK = timedelta(hours=24)


class _KeptRefused(Exception):
    """A kept copy failed a trust check; ``reason`` is a fixed phrase, never text from a file."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


def _kept_time(ns: int) -> datetime:
    """The original file's time (aware UTC) from the receipt's ``source_mtime_ns``."""
    return datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(
        microseconds=ns // 1000
    )


def _kept_file(path: Path, budget: Budget | None) -> bytes:
    """The bytes of one kept file: a regular file, not a symlink, within the size limit."""
    if os.path.islink(path):
        raise _KeptRefused("symlink")
    if not os.path.isfile(path):
        raise _KeptRefused("not a regular file")
    if os.stat(path).st_size > CONTRACT_LIMIT:
        raise _KeptRefused("too large")
    raw = _stable(path, lambda: path.read_bytes(), budget)
    assert isinstance(raw, bytes)
    return raw


def _kept_receipt(raw: bytes) -> dict[str, object]:
    """The receipt as a mapping with every key and the right types, else a refusal."""
    try:
        data = yaml.safe_load(raw.decode("utf-8"))
    except (yaml.YAMLError, RecursionError, ValueError):
        raise _KeptRefused("receipt not readable") from None
    if not isinstance(data, dict) or any(key not in data for key in RECEIPT_KEYS):
        raise _KeptRefused("receipt not readable")
    texts = ("dispatch_id", "run_id", "source_path", "sha256", "admitted_status")
    mtime_ns = data["source_mtime_ns"]
    if (
        any(not isinstance(data[key], str) for key in texts)
        or not isinstance(mtime_ns, int)
        or isinstance(mtime_ns, bool)
        or not (data["task_id"] is None or isinstance(data["task_id"], str))
    ):
        raise _KeptRefused("receipt not readable")
    if (
        parse_time(data["kept_at"]) is None
    ):  # also a YAML date or datetime, not a string
        raise _KeptRefused("kept_at is not a time")
    return data


def _window_coverage(obs: OrcaObservation, kept_at: datetime) -> str:
    """The coverage text of an accepted copy, or ``_KeptRefused`` when ``kept_at`` is outside the window.

    Only an absent ``dispatch_ended`` skips the check. With the end known and the start missing,
    the upper bound is still enforced.
    """
    ended, started = obs.dispatch_ended, obs.dispatch_started
    if ended is None:
        return KEPT_COVERAGE_NO_END
    if kept_at > ended + KEPT_AT_SLACK or (started is not None and kept_at < started):
        raise _KeptRefused("kept_at outside the dispatch window")
    return KEPT_COVERAGE if started is not None else KEPT_COVERAGE_NO_START


def _read_kept(
    obs: OrcaObservation, root: Path, budget: Budget | None = None
) -> tuple[ContractRecord, str]:
    """The kept copy of one dispatch as a ``ContractRecord`` plus its coverage text, or ``_KeptRefused``.

    Read-only. The dispatch id and the Run id come from Orca (``obs``); nothing inside the
    copy is an id. Every check below must hold, so a wrong, forged or stale copy never counts.
    """
    folder = root / RUN_CONTRACTS_DIR / obs.dispatch
    if os.path.islink(folder) or not os.path.isdir(folder) or not _inside(folder, root):
        raise _KeptRefused("outside root")
    copy_path = folder / CONTRACT_FILE
    copy_bytes = _kept_file(copy_path, budget)
    receipt = _kept_receipt(_kept_file(folder / RECEIPT_FILE, budget))
    if hashlib.sha256(copy_bytes).hexdigest() != receipt["sha256"]:
        raise _KeptRefused("hash mismatch")
    if receipt["dispatch_id"] != obs.dispatch:
        raise _KeptRefused("dispatch id mismatch")
    if receipt["run_id"] != obs.run:
        raise _KeptRefused("run id mismatch")
    named = {os.path.normpath(str(c)) for c in _contract_candidates(obs)}
    if os.path.normpath(str(receipt["source_path"])) not in named:
        raise _KeptRefused("source path not named in the brief")
    text = copy_bytes.decode("utf-8", "replace")
    status = contract_status(text)
    if status is None:
        raise _KeptRefused("copy has no usable worker_status")
    if status != receipt["admitted_status"]:
        raise _KeptRefused("status differs from admitted status")
    kept_at = parse_time(receipt["kept_at"])  # a time: _kept_receipt checked it
    assert kept_at is not None
    coverage = _window_coverage(obs, kept_at)
    record = _contract_from_text(
        copy_path, text, _kept_time(int(str(receipt["source_mtime_ns"])))
    )
    return replace(record, kept_dispatch=obs.dispatch), coverage


def _read_contracts(
    rows: list[OrcaObservation],
    paths: tuple[Path, ...],
    now: datetime,
    sources: list[SourceCoverage],
    budget: Budget | None = None,
    root: Path | None = None,
) -> tuple[ContractRecord, ...]:
    allowed = tuple(paths)
    loaded: dict[Path, tuple[ContractRecord | None, str | None]] = {}
    records: dict[Path, ContractRecord] = {}
    for obs in rows:
        name = f"contract {obs.dispatch}"
        # The rows of this dispatch are held back until the end: an accepted or refused kept
        # copy replaces them, because ``_source_flags`` would force could not determine on any
        # unscanned row that stays beside it.
        held: list[SourceCoverage] = []
        found = False
        gone = False
        for candidate in _contract_candidates(obs):
            try:
                if candidate not in loaded:
                    if not any(_inside(candidate, base) for base in allowed):
                        loaded[candidate] = (None, _outside_reason(candidate, obs))
                    elif not candidate.exists():
                        loaded[candidate] = (
                            None,
                            "absent",
                        )  # not written yet: not a source
                    else:
                        loaded[candidate] = _contract(candidate, None, budget)
                record, reason = loaded[candidate]
                if reason == "absent":
                    # Not a source, but a worktree that was removed under an allowed root still
                    # counts as gone, so its kept copy is looked for.
                    gone = (
                        gone or _outside_reason(candidate, obs) == WORKTREE_GONE_REASON
                    )
                    continue
                if record is not None and record.mtime is not None:
                    records[candidate] = record
                    found = True
                    held.append(
                        SourceCoverage(name, "read", _age(now, record.mtime), None)
                    )
                else:
                    gone = gone or reason == WORKTREE_GONE_REASON
                    held.append(
                        SourceCoverage(
                            name, "unscanned", None, reason or "contract not readable"
                        )
                    )
            except (OSError, ValueError, OverflowError):
                # A contract that vanished or turned unreadable mid-sweep is one row.
                held.append(
                    SourceCoverage(name, "unscanned", None, "contract not readable")
                )
        if not found and gone and root is not None:
            kept = _kept_outcome(obs, root, now, budget)
            if kept is not None:
                copy, row = kept
                if copy is not None:
                    records[copy.path] = copy
                sources.append(row)
                continue
        sources.extend(held)
    return tuple(records.values())


def _kept_outcome(
    obs: OrcaObservation, root: Path, now: datetime, budget: Budget | None
) -> tuple[ContractRecord | None, SourceCoverage] | None:
    """The kept-copy answer for one dispatch whose worktree is gone, or None when none was kept.

    An accepted copy gives its record and the one ``read (kept copy)`` row; a refused copy gives
    no record and the one ``unscanned`` row that names the refusal.
    """
    name = f"contract {obs.dispatch}"
    if re.fullmatch(DISPATCH_ID_RE, obs.dispatch) is None:
        return None  # no id, no folder to look for: the worktree-gone row stands (never join it into a path)
    if not os.path.lexists(root / RUN_CONTRACTS_DIR / obs.dispatch):
        return None  # nothing was kept: the worktree-gone row stands, as it always did
    try:
        record, coverage = _read_kept(obs, root, budget)
    except _KeptRefused as refused:
        return None, SourceCoverage(
            name, "unscanned", None, KEPT_REFUSED + refused.reason
        )
    except (ReadFailed, OSError, ValueError, OverflowError, TypeError):
        return None, SourceCoverage(
            name, "unscanned", None, KEPT_REFUSED + "not readable"
        )
    assert record.mtime is not None
    return record, SourceCoverage(name, coverage, _age(now, record.mtime), None)


def _log_signature(path: Path, root: Path) -> list | None:
    """Sizes and times of a session log and of every helper log, or None when in doubt."""
    session = path.parent / path.stem
    folder = session / "subagents"
    counted = _entry_cap()
    helpers: list[list] = []

    def scan(where: Path) -> list[str]:
        """Add the logs of ``where``; return the names of its folders."""
        folders = []
        with os.scandir(where) as entries:
            for e in counted(entries):
                if e.is_dir(follow_symlinks=False):
                    folders.append(e.name)
                elif e.name.endswith(".jsonl"):
                    st = e.stat(follow_symlinks=False)
                    name = str((where / e.name).relative_to(folder))
                    helpers.append([name, st.st_size, st.st_mtime_ns, st.st_ctime_ns])
        return folders

    try:
        _check_inside(path, root)
        main = os.stat(path)
        workflows = folder / "workflows"
        if session.is_symlink() or folder.is_symlink() or workflows.is_symlink():
            return None
        _check_inside(folder, root)
        if folder.exists():
            scan(folder)
            if workflows.is_dir():
                for name in scan(workflows):
                    scan(workflows / name)
    except (ReadFailed, OSError, ValueError):
        return None
    main_key = [main.st_size, main.st_mtime_ns, main.st_ino, main.st_ctime_ns]
    return [main_key, sorted(helpers)]


def _helpers_over_limit_only(
    path: Path, root: Path, since: datetime, unread: int
) -> bool:
    listed = _helper_run_logs(path, root, since)
    return listed is not None and unread == max(0, len(listed) - HELPER_RUN_LOGS)


def _in_scope_or_no_asks(scope: ProjectScope, tail: TranscriptTail) -> bool:
    """False for a log of another project that holds questions: its text is not kept."""
    folder = tail.launch_folder
    if not tail.asks or folder is None:
        return True
    return folder != UNUSABLE_CWD and scope.contains(folder)


def _saved_log(
    cache: "cache_mod.Cache", path: Path, signature: list
) -> tuple[TranscriptTail, dict, datetime | None] | None:
    """The saved reading of a log that has not changed: its result, helper runs and checked end."""
    entry = cache.load("logs", str(path))
    if entry is None or entry.get("signature") != signature:
        return None
    try:
        tail = cache_mod.decode(entry["tail"])
        runs = cache_mod.decode(entry["helpers"])
        checked_end = cache_mod.decode(entry["checked_end"])
    except (KeyError, TypeError, ValueError):
        return None
    if not isinstance(tail, TranscriptTail) or not isinstance(runs, dict):
        return None
    return tail, runs, checked_end


def _read_transcripts(
    paths: tuple[Path, ...],
    sources: list[SourceCoverage],
    budget: Budget | None = None,
    since: datetime | None = None,
    cache: "cache_mod.Cache | None" = None,
) -> tuple[TranscriptTail, ...]:
    """``since`` (the sweep's window start) turns on the helper log read of issue 1264.

    With a ``cache``, a log whose signature has not changed is not read again.
    """
    home = Path.home()
    tails: dict[Path, TranscriptTail] = {}
    helpers_unread, helpers_unlisted = 0, False
    for key in dict.fromkeys(_project_key(p) for p in paths):
        folder = home / ".claude" / "projects" / key
        name = f"claude project {key}"
        try:
            # A folder that is a symlink to another project's folder is never read.
            elsewhere = (
                folder.resolve() != (home / ".claude" / "projects").resolve() / key
            )
        except (OSError, RuntimeError):
            elsewhere = True
        if elsewhere:
            sources.append(
                SourceCoverage(
                    name, "unscanned", None, "project folder resolves elsewhere"
                )
            )
            continue
        try:
            with os.scandir(folder) as scan:
                files = sorted(
                    e.name for e in scan if e.name.endswith(".jsonl") and e.is_file()
                )
        except FileNotFoundError:
            sources.append(SourceCoverage(name, "no folder", None, None))
            continue
        except OSError:
            sources.append(
                SourceCoverage(name, "unscanned", None, "project folder not readable")
            )
            continue
        sources.append(SourceCoverage(name, f"{len(files)} files", None, None))
        for file_name in files:
            path = folder / file_name
            signature = None if cache is None else _log_signature(path, folder)
            hit = None if signature is None else _saved_log(cache, path, signature)
            if hit is None and budget is not None and budget.spent():
                # Issue 1142 (review of PR 1259): a 4 MiB window makes each read dear, so a spent
                # time budget stops the reads. The skipped file is an unscanned source, never
                # dropped silently, and it makes the ask scan incomplete (fails closed).
                sources.append(
                    SourceCoverage(
                        f"transcript {path}",
                        "unscanned",
                        None,
                        _unscanned(budget.budget_reason()),
                    )
                )
                if since is not None:  # its helper logs are counted, never dropped
                    _, unread, unlisted, _ = _helper_request_runs(
                        path, folder, since, budget, read=False
                    )
                    helpers_unread += unread
                    helpers_unlisted = helpers_unlisted or unlisted
                continue
            note: dict = {}
            if hit is None:
                tail, reason = _transcript(path, folder, budget, note)
                saved_runs: dict = {}
                checked_end = note.get("checked_end")
            else:
                tail, saved_runs, checked_end = hit
                reason = None
                # the age rule of ``_turn_end_confirmed``, which time alone can change
                if (
                    checked_end is not None
                    and (_utcnow() - checked_end).total_seconds() >= QUIET_AFTER_S
                ):
                    tail = replace(tail, turn_ended_ts=None)
            saved_tail, known = tail, len(saved_runs)
            unread, unlisted = 0, False
            if since is not None:
                runs, unread, unlisted, newest = _helper_request_runs(
                    path,
                    folder,
                    since,
                    budget,
                    read=tail.readable,
                    saved=saved_runs,
                )
                tail = replace(
                    tail,
                    helper_request_runs=runs,
                    helper_newest_ts=newest,
                    helpers_complete=not unlisted,
                )
                helpers_unread += unread
                helpers_unlisted = helpers_unlisted or unlisted
            # Over the count limit is the only expected "unread"; any other one saves nothing.
            missed = unread > 0 and not (
                since is not None
                and _helpers_over_limit_only(path, folder, since, unread)
            )
            if (
                signature is not None
                and (hit is None or len(saved_runs) != known)
                and reason is None
                and not note.get("failed")
                and not unlisted
                and not (tail.readable and missed)
                and _in_scope_or_no_asks(cache.scope, tail)
                and _log_signature(path, folder) == signature
            ):
                try:
                    cache.save(
                        "logs",
                        str(path),
                        {
                            "signature": signature,
                            "tail": cache_mod.encode(saved_tail),
                            "helpers": cache_mod.encode(saved_runs),
                            "checked_end": cache_mod.encode(checked_end),
                        },
                    )
                except (TypeError, RecursionError):
                    pass
            tails[path] = tail
            if reason is not None:  # only a problem gets its own row
                sources.append(
                    SourceCoverage(f"transcript {path}", "unscanned", None, reason)
                )
            elif not tail.tail_complete and (
                tail.ask_coverage_unknown or not tail.readable
            ):
                # Issue 1142: a file above TRANSCRIPT_TAIL read back to the byte cap with no
                # person's reply (or, when its last record is larger than the cap, with no
                # readable record at all) is a named outcome, never silent. The row is named
                # `claude project ...`, not `transcript ...`, so classify.py adds no unreadable
                # note, and report.ASK_SOURCE_PREFIXES still makes the ask scan incomplete.
                sources.append(
                    SourceCoverage(
                        f"{name} {file_name}",
                        "unscanned",
                        None,
                        f"{SCAN_CAP_REASON}: {TRANSCRIPT_SCAN_CAP} bytes read without a person's reply",
                    )
                )
    if helpers_unread or helpers_unlisted:
        # One row for the whole scan: the count is in ``coverage`` and the reason holds no
        # number, so the watcher's fingerprint (name and reason) does not change with the count.
        # It names no session and makes no row unread: a mark rests only on logs that were read,
        # so a skipped log can hide a mark but never make one false (``REQUEST_LOOP_LIMITS``).
        sources.append(
            SourceCoverage(
                HELPER_RUN_SOURCE,
                f"{helpers_unread} not read",
                None,
                HELPER_RUN_UNLISTED if helpers_unlisted else HELPER_RUN_UNREAD,
            )
        )
    return tuple(tails.values())
