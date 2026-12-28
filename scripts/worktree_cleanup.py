#!/usr/bin/env python3
# Rules adapted from three files in https://github.com/Simple-With-Us/AI-Fleet-Coordinator
# (scripts/fleet_lanes/retire.py, docs/protocols/lane-map.md, scripts/disk-janitor.sh),
# Copyright 2026 Jay Wedgeworth, licensed under the Apache License, Version 2.0.
# Changed by IronClaude: the rules, the runner, the archive step and every command are
# rewritten for git worktrees of IronbellyOrg repos. See scripts/worktree_cleanup_PROVENANCE.md.
"""Remove git worktrees of our own repos once their work is finished, and nothing else.

A worktree is removed only when all nine rules hold: it is a linked worktree of one of
our repos, its own pull request is merged, nothing was added after that pull request,
every issue it relates to is closed, nothing unsaved is in it, nothing but its own Orca
terminals is using it, it has been idle for the idle floor, it is not pinned, and every
results file under its ``.dev/decide/shadow/`` is on the development branch on GitHub.
Untracked and ignored files under ``.dev/`` are first saved to the evidence repo and
checked against GitHub. Every step fails closed: if anything cannot be read or
completed, the worktree is kept and the reason is shown.

A worktree whose ``.dev/decisions`` folder holds a ``.jsonl`` file (the decision ledger, issue
989) is removed only after ``superclaude asks retire-copy`` (run by ``uv`` from this checkout)
has copied it to the Coordinator checkout and found the copy equal: once before the save, once
more right before the clear, with the ledger's lock held until the removal is over. The
``source_retired`` lines are written after the removal.

Verbs (list, retire and prune are dry runs unless --apply is given; archive saves to the
evidence repo with or without it, and never removes anything):
  list                 table of every worktree of every repo of ours, never removes
  archive <worktree>   only the save step: writes to the evidence repo, never removes
  retire <worktree>    remove one worktree whose work is safe
  prune                the same decision for every worktree

Environment (names only; credentials come from the environment and nowhere else):
  GH_TOKEN                     token for gh, for the landed check (it runs gh) and for the
                               push to the evidence repo; no other command gets it
  RUN_EVIDENCE_REPO            default IronbellyOrg/run-evidence
  RUN_EVIDENCE_DIR             local clone, default ~/workspaces/run-evidence
  WORKTREE_CLEANUP_IDLE_DAYS   idle floor in days, default 7

Usage:
  uv run --no-project python scripts/worktree_cleanup.py <verb> [--apply] [--out DIR]
"""

from __future__ import annotations

import argparse
import configparser
import copy
import dataclasses
import fnmatch
import functools
import hashlib
import json
import os
import re
import shlex
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any, NamedTuple

# --- constants -------------------------------------------------------------

IDLE_DAYS_DEFAULT = 7
EVIDENCE_REPO_DEFAULT = "IronbellyOrg/run-evidence"
EVIDENCE_DIR_DEFAULT = "~/workspaces/run-evidence"
DEFAULT_OUT = "~/.local/state/worktree-cleanup"

# GitHub refuses a file over 100 MB; ignored archives are split into parts of this size.
# A module constant so a test can lower it.
ARCHIVE_PART_BYTES = 85 * 1024 * 1024

# The most files a save counts per package (issue 1342, item 6). The evidence spool is counted
# by owner folder: each .dev/evidence/<owner>/ counts as one, is never dropped, and all its
# files travel inside the archive. A module constant so a test can lower it.
SAVE_MAX_FILES = 200
SPOOL_PREFIX = ".dev/evidence/"

# Whether a --skip path may be deleted at retire although a committed record names it by
# SHA-256 (issue 1740). False: a skipped file is protected like any other left-out file.
# A code setting only, not a command option.
SKIP_OVERRIDES_RECORD_CHECK = False

# Names under .dev/issues/<digits>/ that are never saved (gate output, deleted at retire).
NOT_SAVED_NAME_GLOBS = ("gate-*.log", "gate-*.txt")

OWNERS = ("ironbellyorg", "ironbellygroup")

# Second guard: infrastructure and port folders are never touched, even if git lists them.
NAME_GUARD_PREFIXES = ("orca-port-", "orca-recipe-", "orca-pristine-")
NAME_GUARD_EXACT = ("orca-old-patched",)

# Ignored names that are build output or generated copies, not local state (rule 5).
BUILD_OUTPUT_NAMES = frozenset(
    {
        "__pycache__",
        ".venv",
        ".codegraph",
        ".ruff_cache",
        ".pytest_cache",
        ".mypy_cache",
        "node_modules",
        "dist",
        "build",
        "uv.lock",
    }
)
BUILD_OUTPUT_PATHS = (
    (".serena", "cache"),
    (".cache", "uv"),
    (".claude", "agents"),
    (".claude", "commands"),
    (".claude", "hooks"),
    (".claude", "skills"),
    (".claude", "templates"),
)

# A `.git` under one of these is a package cache's own checkout, not a person's clone, so
# `walk_worktree` does not count it. Not all of BUILD_OUTPUT_PATHS: a clone under
# `.claude/skills/x/.git` may hold unpushed commits and still counts.
GENERATED_CHECKOUT_PATHS = ((".cache", "uv"),)

# What the issue claim writes to `.claude/settings.local.json` in a worker worktree
# (`prepare_worker_settings` in the sc-issue-protocol `orca_worktree.py`; a test keeps
# the two in step). A file that parses to exactly one of these is generated state.
CLAIM_SETTINGS_PATH = ".claude/settings.local.json"
CLAIM_SETTINGS_MAX_BYTES = 4096
CLAIM_ENV_KEY = "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"
CLAIM_SETTINGS: tuple[dict[str, Any], ...] = (
    {"promptSuggestionEnabled": False, "env": {CLAIM_ENV_KEY: "false"}},
)
# `make sync-dev` copies `src/superclaude/output-styles/NAME` to `.claude/output-styles/NAME`.
OUTPUT_STYLES_SOURCE = "src/superclaude/output-styles"
OUTPUT_STYLES_MAX_BYTES = 1024 * 1024
# A session's own lock file; it is generated only while the process it names is gone.
SESSION_LOCK_PATH = ".claude/scheduled_tasks.lock"
SESSION_LOCK_MAX_BYTES = 4096

# Folders that are only build or test output in one repo, anchored at the worktree top and
# keyed by the lowercase `owner/repo` of the origin remote (never by the checkout folder
# name). An unknown repo, an unreadable origin or a non-GitHub origin matches nothing, so
# the worktree is refused as before. Never list an environment file, `.claude/history`,
# `.claude/projects`, `.serena` (but its cache) or `.git` here; a test pins that.
# The IronOrca key was read from that checkout's origin
# (https://github.com/IronbellyOrg/IronOrca.git) on 2026-12-21.
GENERATED_FOLDERS_BY_REPO: dict[str, tuple[tuple[str, ...], ...]] = {
    "ironbellyorg/ironorca": (
        (".tmp", "vitest-zod-cache"),
        (".anti-slop-plugin",),
        (".cache", "typecheck"),
        ("out",),
    ),
}

EXIT_OK = 0
EXIT_USAGE = 64
EXIT_FAILED = 69

VERBS = ("list", "archive", "retire", "prune")

CREDENTIAL_HELPER = "credential.helper=!gh auth git-credential"

# Environment names that carry a credential. Only gh, the landed check (it runs gh) and
# the push to the evidence repo get them. The clone and the fetch of the evidence repo
# get none and rely on the stored login of the person running the script, which this
# script never reads.
TOKEN_NAMES = ("GH_TOKEN", "GITHUB_TOKEN")

LANDED_CHECK_RELATIVE = "skills/sc-closeout-protocol/scripts/branch-landed.sh"

# A branch the evidence clone may push: no colon, plus sign or star in it.
_BRANCH_RE = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._/-]*$")
_REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def default_landed_paths() -> tuple[str, ...]:
    """The three places the landed check is looked for, in the order Task 1 recorded."""
    checkout = Path(__file__).resolve().parents[1]
    return (
        os.path.expanduser("~/.claude/" + LANDED_CHECK_RELATIVE),
        str(checkout / ".claude" / LANDED_CHECK_RELATIVE),
        str(checkout / "src" / "superclaude" / LANDED_CHECK_RELATIVE),
    )


def own_checkout() -> str:
    """The checkout this script file sits in (found like ``default_landed_paths`` finds its files)."""
    return str(Path(__file__).resolve().parents[1])


# The decision ledger (issue 989): the one folder of a worktree whose files are copied to the
# Coordinator checkout before the worktree goes, and the lock its writers take.
LEDGER_DIR = os.path.join(".dev", "decisions")
LEDGER_LOCK = "decisions.lock"
# The wait of a ledger writer for the lock; ours too, for a writer that holds it.
LEDGER_LOCK_WAIT_S = 10.0
RETIRE_COPY_WORDS = ("--no-sync", "superclaude", "asks", "retire-copy")


def retire_copy_argv(worktree: str, annotate: bool = False) -> list[str]:
    """The one command that runs the ledger's retire copy: this checkout's own ``superclaude``,
    so an older installed one is never used."""
    argv = ["uv", "run", "--project", own_checkout(), *RETIRE_COPY_WORDS, worktree]
    return [*argv, "--annotate"] if annotate else argv


# --- the one runner --------------------------------------------------------


class RefusedCommand(Exception):
    """A command the allowlist does not name, or one of the always-banned shapes."""


@dataclass
class CommandRecord:
    argv: list[str]
    cwd: str | None
    stdin_paths: int = 0


@dataclass
class Result:
    returncode: int
    stdout: str = ""
    stderr: str = ""
    # Raw output of a binary run (see Runner.run); None for an ordinary text run.
    stdout_bytes: bytes | None = None


# The most raw output one saved read may return (a patch, a bundle, an object list).
SAVE_MAX_BYTES = 268435456
_READ_CHUNK = 65536  # a binary run reads its output in blocks of at most this size
_STDERR_KEEP = (
    65536  # a binary run keeps this much of the error output, drains the rest
)


class OutputTooLarge(RefusedCommand):
    """A binary run returned more than the cap, so its output is never used."""


def _feed(pipe: Any, data: bytes) -> None:
    """Write the input of a child in its own thread, so a large input cannot block the reader."""
    try:
        pipe.write(data)
    except OSError:
        pass
    finally:
        try:
            pipe.close()
        except OSError:
            pass


def _slurp(pipe: Any, sink: list[bytes]) -> None:
    """Drain the error output of a child, keeping only the first part of it."""
    kept = 0
    while True:
        block = pipe.read(_READ_CHUNK)
        if not block:
            return
        if kept < _STDERR_KEEP:
            sink.append(block[: _STDERR_KEEP - kept])
            kept += len(sink[-1])


def _plain(token: str) -> str:
    """A plain argument: never empty and never shaped like an option, a forced ref or a pathspec magic."""
    if not token or token[0] in "-+:":
        raise RefusedCommand(f"argument not accepted: {token!r}")
    return token


def _match(
    tail: list[str],
    flags: frozenset[str] = frozenset(),
    values: frozenset[str] = frozenset(),
    prefixes: tuple[str, ...] = (),
    allow_dashdash: bool = False,
) -> tuple[list[str], list[str]]:
    """Check ``tail`` against one exact option shape; return (arguments, paths after --).

    Every token that starts with ``-`` must be named in ``flags``, be one of the ``values``
    options (which takes the next token as its value), or start with one of ``prefixes``.
    There is no deny list: a bundled short option or a shortened long option is not named,
    so it is refused.
    """
    args: list[str] = []
    paths: list[str] = []
    i = 0
    while i < len(tail):
        tok = tail[i]
        if tok == "--":
            if not allow_dashdash:
                raise RefusedCommand("`--` is not accepted here")
            paths = tail[i + 1 :]
            if not paths or any(not p for p in paths):
                raise RefusedCommand("`--` must be followed by paths")
            break
        if tok in flags:
            pass
        elif tok in values:
            i += 1
            if i >= len(tail) or not tail[i] or tail[i].startswith("-"):
                raise RefusedCommand(f"{tok} needs a value")
        elif any(tok.startswith(p) for p in prefixes):
            pass
        elif tok.startswith("-"):
            raise RefusedCommand(f"option not on the allowlist: {tok}")
        else:
            args.append(_plain(tok))
        i += 1
    return args, paths


def _count(args: list[str], low: int, high: int | None, what: str) -> None:
    if len(args) < low or (high is not None and len(args) > high):
        raise RefusedCommand(f"{what} takes a different number of arguments")


# git read verbs: the exact options, the exact option prefixes, the least and most plain
# arguments, and whether ``-- <paths>`` is accepted. Nothing outside this table is a read verb.
_GitShape = tuple[frozenset[str], tuple[str, ...], int, int | None, bool]
_GIT_READ_SHAPES: dict[str, _GitShape] = {
    "status": (
        frozenset({"--porcelain", "-z", "--ignored", "--untracked-files=all"}),
        (),
        0,
        0,
        False,
    ),
    "rev-parse": (
        frozenset(
            {
                "--git-dir",
                "--git-common-dir",
                "--show-toplevel",
                "--verify",
                "--abbrev-ref",
            }
        ),
        (),
        0,
        None,
        False,
    ),
    "log": (frozenset({"-1"}), ("--format=",), 0, None, True),
    "ls-files": (
        frozenset({"-z", "--others", "--ignored", "--exclude-standard", "--cached"}),
        (),
        0,
        0,
        True,
    ),
    "ls-tree": (frozenset({"-r", "--name-only", "-z"}), (), 1, None, False),
    "merge-base": (frozenset({"--is-ancestor"}), (), 2, 2, False),
    "rev-list": (frozenset({"--count"}), (), 1, None, False),
    "diff": (frozenset({"--quiet"}), (), 0, None, True),
}


# Exact argument tails (after the verb) that run only in a folder registered with
# ``register_worktree``. Nothing outside this table and the read table above is a read of
# a worktree: a tail that is not listed here is refused or falls to the table above.
_DIFF_BASE = (
    "--no-ext-diff", "--no-textconv", "--no-color", "--src-prefix=a/", "--dst-prefix=b/"
)  # fmt: skip


def _with_cached(tail: tuple[str, ...]) -> tuple[str, ...]:
    return (*tail[:-1], "--cached", tail[-1])


_PATCH_TAIL = ("--binary", "--full-index", "--no-renames", *_DIFF_BASE, "HEAD")
_NAMES_TAIL = ("--name-only", "-z", "--no-renames", "HEAD")
_NUMSTAT_TAIL = ("--numstat", "-z", "--no-renames", "HEAD")
# Every path a local commit adds or changes (rev-list --objects names a blob once, so
# byte-identical files hide each other); a deletion is left out. ``--root`` lists the files
# of a root commit too, which ``log.showRoot=false`` would otherwise leave out.
_LOCAL_PATHS_TAIL = (
    "--format=", "--name-only", "-z", "--no-renames", "-m", "--root", "--diff-filter=d",
    "HEAD", "--not", "--remotes",
)  # fmt: skip
_WORKTREE_READ_TAILS: frozenset[tuple[str, tuple[str, ...]]] = frozenset(
    {
        ("diff", _PATCH_TAIL),
        ("diff", _with_cached(_PATCH_TAIL)),
        ("diff", _NAMES_TAIL),
        ("diff", _with_cached(_NAMES_TAIL)),
        ("diff", _NUMSTAT_TAIL),
        ("diff", _with_cached(_NUMSTAT_TAIL)),
        ("diff", ("--raw", "-z", "--no-renames", "--full-index", "--cached", "HEAD")),
        ("rev-list", ("--count", "HEAD", "--not", "--remotes")),
        ("rev-list", ("--objects", "HEAD", "--not", "--remotes")),
        ("log", _LOCAL_PATHS_TAIL),
        ("fetch", ("--prune", "origin")),
    }
)
# The same diffs with a .dev submodule left out: the .dev rules alone judge it.
_NO_DEV = ("--", ".", ":(exclude).dev")
_WORKTREE_READ_TAILS |= frozenset(
    (verb, (*tail, *_NO_DEV)) for verb, tail in _WORKTREE_READ_TAILS if verb == "diff"
)
# The one search of the committed records (issue 1740): these options, then HEAD, at most
# one branch of origin, then the records folder. ``-a`` reads every record as text and the
# three ``--no-`` options keep a user's git settings out of the output. The checksums come on
# standard input as one line (``RECORD_GREP_MAX_VALUES`` at most).
_RECORD_GREP_HEAD = (
    "-a", "-z", "-o", "-E", "--no-line-number", "--no-column", "--no-color", "-f", "-",
    "HEAD",
)  # fmt: skip
RECORDS_DIR = ".dev/tasks"
_RECORD_GREP_END = ("--", RECORDS_DIR)
RECORD_GREP_MAX_VALUES = 2000
_RECORD_VALUE_RE = re.compile(r"(?:[0-9a-f]{64}|[0-9A-F]{64})")
# The same, but each reads standard input: object ids for cat-file, a patch or a bundle
# for the others.
_CAT_FILE_TAIL = ("--batch",)
_APPLY_CHECK_TAILS = (("--check", "--reverse"), ("--check", "--reverse", "--cached"))
_APPLY_ROLLBACK_TAILS = (
    (),
    ("--reverse",),
    ("--cached",),
    ("--reverse", "--cached"),
)
# A bundle is written to, and verified from, a file in a private temporary folder
# (``register_tempdir``); the file path sits between the first word and the rest.
_BUNDLE_CREATE_REST = ("HEAD", "--not", "--remotes")
_RESTORE_HEAD = ("--staged", "--worktree", "--")
# Read shapes for a nested repository (a folder registered with ``register_nested``).
# Every path any commit of the history touched (rev-list --objects names a blob once).
_NESTED_PATHS_TAIL = (
    "--format=", "--name-only", "-z", "--no-renames", "-m", "--all", "--reflog",
)  # fmt: skip
_NESTED_READ_TAILS: frozenset[tuple[str, tuple[str, ...]]] = frozenset(
    {
        ("log", _NESTED_PATHS_TAIL),
        ("cat-file", ("--batch-all-objects", "--batch")),
        ("rev-list", ("--objects", "--all", "--reflog", "--indexed-objects")),
        ("ls-files", ("-z", "--cached")),  # every index path, names a shared blob hides
    }
)
SHADOW_DIR = ".dev/decide/shadow"  # the side-by-side results of Decide (issue 917)
_ORIGIN_REF_RE = re.compile(r"refs/remotes/origin/[A-Za-z0-9_][A-Za-z0-9._/-]*")
# Every content each results path has had, path by path (rev-list --objects names a blob once,
# so it cannot say under which name the content is there). ``--diff-merges=separate`` and
# ``--root`` keep what a merge or a first commit added, whatever the log settings say.
_SHADOW_LOG_HEAD = (
    "--raw", "-z", "--no-abbrev", "--no-renames", "--no-show-signature", "--root",
    "--diff-merges=separate", "--full-history", "--format=",
)  # fmt: skip
_OBJECT_ID_RE = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
# The results folder as seen from inside a .dev submodule.
SHADOW_IN_DEV = "decide/shadow"
# What may run on a worktree's own modules/.dev git folder (registered with
# ``register_module``), always as git --git-dir=<folder> -c core.worktree=. <verb> <tail>.
_DEV_UNPUSHED = ("--all", "--reflog", "HEAD", "--not", "--remotes=origin")
_DEV_PATHS_TAIL = (
    "--format=", "--name-only", "-z", "--no-renames", "-m", "--root", "--diff-filter=d",
    *_DEV_UNPUSHED,
)  # fmt: skip
_DEV_SAVED_REF = (
    "refs/wc-saved/"  # names a commit only the reflog reaches, for the bundle
)
_MODULE_TAILS: frozenset[tuple[str, tuple[str, ...]]] = frozenset(
    {
        ("fetch", ("--prune", "origin")),
        ("rev-list", _DEV_UNPUSHED),
        ("rev-list", ("--objects", *_DEV_UNPUSHED)),
        ("log", _DEV_PATHS_TAIL),
        ("diff-index", ("--cached", "--quiet", "HEAD")),
    }
)

_GH_VALUE_FLAGS = frozenset({"--repo", "--head", "--state", "--json", "--limit"})


@dataclass
class Runner:
    """The only way this script starts an outside program.

    ``check_allowed`` is a positive allowlist: a command is accepted only when it matches
    one complete argument shape, and everything else is refused before any process
    starts. Every command that passes is recorded (argument list and working folder), so
    a test can read the whole list.
    """

    evidence_dir: str | None = None
    commands: list[CommandRecord] = field(default_factory=list)
    # The three places branch-landed.sh may be run from (compared by real path).
    landed_paths: tuple[str, ...] = field(default_factory=default_landed_paths)
    # Paths saved and verified in the evidence repo, per worktree folder (real path).
    saved_paths: dict[str, set[str]] = field(default_factory=dict)
    # Paths left out of a verified save (over the limit, skipped or not saved), per worktree
    # folder (real path). git clean may take them; git restore and every other check may not.
    dropped_paths: dict[str, set[str]] = field(default_factory=dict)
    # Worktree selectors whose Orca terminals may be closed (every other rule passed
    # and the save is verified).
    close_authorized: set[str] = field(default_factory=set)
    # Real paths of the worktrees being handled, and of the nested folders that hold their
    # own .git. Kept apart from saved_paths: neither one lets git clean or git restore
    # touch a path (only saved_paths does that).
    worktrees: set[str] = field(default_factory=set)
    nested: set[str] = field(default_factory=set)
    # Real paths of the private temporary folders a bundle file may live in.
    tempdirs: set[str] = field(default_factory=set)
    # The modules/.dev git folders that may be read and bundled, the worktrees whose diffs
    # leave .dev out, and the (worktree, main checkout) pairs whose .dev checkout may be dropped.
    modules: set[str] = field(default_factory=set)
    dev_excluded: set[str] = field(default_factory=set)
    dev_drops: set[str] = field(default_factory=set)
    dev_inits: set[str] = field(default_factory=set)
    # The output cap of the binary run now in progress (None for a text run).
    _read_cap: int | None = field(default=None, init=False, repr=False)

    # -- authorization registered by the pipeline --------------------------------

    def register_saved(self, worktree: str, paths: list[str]) -> None:
        self.saved_paths.setdefault(os.path.realpath(worktree), set()).update(paths)

    def register_dropped(self, worktree: str, paths: Sequence[str]) -> None:
        """Let ``git clean`` take ``paths``: the dropped set a verified save built from its
        own candidates (``ArchiveResult.dropped``). A path that is also saved is refused."""
        real = os.path.realpath(worktree)
        both = sorted(set(paths) & self.saved_paths.get(real, set()))
        if both:
            raise RefusedCommand(f"a dropped path is also in the saved list: {both[0]}")
        self.dropped_paths.setdefault(real, set()).update(paths)

    def register_worktree(self, folder: str) -> None:
        self.worktrees.add(os.path.realpath(folder))

    def register_nested(self, folders: Sequence[str]) -> None:
        self.nested.update(os.path.realpath(f) for f in folders)

    def register_module(self, git_dir: str) -> str:
        """Allow the module reads on ``<git_dir>/modules/.dev`` only; returns that folder."""
        module = os.path.join(os.path.realpath(git_dir), "modules", ".dev")
        self.modules.add(module)
        return module

    def authorize_dev_drop(self, worktree: str, main_checkout: str) -> None:
        self.dev_drops.add(os.path.realpath(worktree))
        self.dev_inits.add(os.path.realpath(main_checkout))

    def register_tempdir(self, folder: str) -> None:
        self.tempdirs.add(os.path.realpath(folder))

    def unregister_tempdir(self, folder: str) -> None:
        self.tempdirs.discard(os.path.realpath(folder))

    def _check_bundle_file(self, path: str) -> None:
        """Refuse unless ``path`` is a plain child of a registered temporary folder."""
        ok = (
            os.path.isabs(path)
            and ".." not in path.split(os.sep)
            and os.path.dirname(os.path.realpath(path)) in self.tempdirs
        )
        if not ok:
            raise RefusedCommand(
                "a bundle file must be a plain child of a registered temporary folder"
            )

    def authorize_close(self, selector: str) -> None:
        self.close_authorized.add(selector)

    # -- the allowlist ---------------------------------------------------------

    def _in_evidence_dir(self, cwd: str | None) -> bool:
        if not self.evidence_dir or cwd is None:
            return False
        return os.path.realpath(cwd) == os.path.realpath(self.evidence_dir)

    def _is_landed_check(self, path: str) -> bool:
        real = os.path.realpath(path)
        return any(real == os.path.realpath(p) for p in self.landed_paths)

    def check_allowed(
        self,
        argv: list[str],
        cwd: str | None = None,
        stdin: bytes | None = None,
    ) -> None:
        if not argv:
            raise RefusedCommand("empty command")
        prog = os.path.basename(argv[0])
        if prog == "git":
            self._check_git(argv[1:], cwd, stdin)
        elif prog == "gh":
            self._check_gh(argv[1:])
        elif prog == "orca":
            self._check_orca(argv[1:])
        elif prog == "tar":
            if not (
                len(argv) == 3 and argv[1] == "-tzf" and argv[2] and argv[2][0] != "-"
            ):
                raise RefusedCommand("tar is allowed only as: tar -tzf <archive>")
        elif prog == "xargs":
            self._check_xargs(argv[1:], cwd, stdin)
        elif prog == "uv":
            self._check_uv(argv[1:])
        elif prog == "bash" and len(argv) == 3 and self._is_landed_check(argv[1]):
            self._check_landed_arg(argv[2])
        elif prog != "bash" and len(argv) == 2 and self._is_landed_check(argv[0]):
            self._check_landed_arg(argv[1])
        else:
            raise RefusedCommand(f"command not on the allowlist: {shlex.join(argv)}")

    @staticmethod
    def _check_landed_arg(arg: str) -> None:
        if not (arg.isascii() and arg.isdigit()):
            raise RefusedCommand("branch-landed.sh takes one pull request number")

    # git ----------------------------------------------------------------------

    def _check_git(
        self, args: list[str], cwd: str | None, stdin: bytes | None = None
    ) -> None:
        rest = list(args)
        if rest and rest[0].startswith("--git-dir="):
            self._check_git_module(rest, cwd, stdin)
            return
        helper = False
        while rest and rest[0] in ("-C", "-c"):
            flag = rest.pop(0)
            if not rest or not rest[0] or rest[0].startswith("-"):
                raise RefusedCommand("git option without a value")
            value = rest.pop(0)
            if flag == "-c":
                if value != CREDENTIAL_HELPER:
                    raise RefusedCommand(
                        f"git -c is allowed only for {CREDENTIAL_HELPER}"
                    )
                helper = True
            else:
                # git joins each -C onto the folder before it, so a relative value is
                # relative to the running folder (or to this process when there is none)
                cwd = os.path.normpath(os.path.join(cwd or os.getcwd(), value))
        if not rest or rest[0].startswith("-"):
            raise RefusedCommand("git needs a verb after -C and -c")
        verb, tail = rest[0], rest[1:]
        if helper and verb != "push":
            raise RefusedCommand(
                "the credential helper option is allowed only on the evidence push"
            )
        if self._check_git_save(verb, tail, cwd, stdin):
            return
        # the two reads of rule 9: the history of the results folder on a remote branch,
        # and the id of one results file (``hash-object`` without ``-w`` writes nothing)
        head = len(_SHADOW_LOG_HEAD)
        inside_dev = cwd is not None and os.path.basename(cwd) == ".dev"
        shadow = SHADOW_IN_DEV if inside_dev else SHADOW_DIR
        if verb == "submodule":
            real = os.path.realpath(cwd) if cwd is not None else ""
            if (tail == ["deinit", "-f", ".dev"] and real in self.dev_drops) or (
                tail == ["init", ".dev"] and real in self.dev_inits
            ):
                return
            raise RefusedCommand(
                "git submodule is allowed only as: deinit -f .dev in a worktree being "
                "removed, init .dev in its main checkout"
            )
        if (
            verb == "log"
            and tuple(tail[:head]) == _SHADOW_LOG_HEAD
            and len(tail) == head + 3
            and list(tail[head + 1 :]) == ["--", shadow]
            and (tail[head] == "--remotes" or _ORIGIN_REF_RE.fullmatch(tail[head]))
        ):
            return
        if (
            verb == "hash-object"
            and len(tail) == 2
            and tail[0] == "--"
            and tail[1].startswith(shadow + "/")
            and ".." not in tail[1].split("/")
        ):
            return
        if verb in _GIT_READ_SHAPES:
            flags, prefixes, low, high, dashdash = _GIT_READ_SHAPES[verb]
            plain, _paths = _match(
                tail, flags, prefixes=prefixes, allow_dashdash=dashdash
            )
            _count(plain, low, high, f"git {verb}")
        elif verb == "remote":
            if not (len(tail) == 2 and tail[0] == "get-url"):
                raise RefusedCommand(
                    "git remote is allowed only as: remote get-url <name>"
                )
            _plain(tail[1])
        elif verb == "config":
            if not (len(tail) == 2 and tail[0] == "--get"):
                raise RefusedCommand(
                    "git config is allowed only as: config --get <key>"
                )
            _plain(tail[1])
        elif verb == "worktree":
            self._check_git_worktree(tail)
        elif verb == "branch":
            self._check_git_branch(tail)
        elif verb in ("clone", "fetch", "add", "commit", "rebase", "push"):
            self._check_git_evidence(verb, tail, cwd)
        else:
            raise RefusedCommand(f"git {verb} is not on the allowlist")

    def _check_git_module(
        self, rest: list[str], cwd: str | None, stdin: bytes | None
    ) -> None:
        module = rest[0][len("--git-dir=") :]
        if not (
            module in self.modules
            and cwd == module
            and rest[1:3] == ["-c", "core.worktree=."]
            and len(rest) > 3
        ):
            raise RefusedCommand("git --git-dir runs only on a registered modules/.dev")
        verb, tail = rest[3], rest[4:]
        if (verb, tuple(tail)) in _MODULE_TAILS:
            return
        if verb == "cat-file" and tuple(tail) == _CAT_FILE_TAIL and stdin:
            self._check_object_ids(stdin)
            return
        if (
            verb == "update-ref"
            and len(tail) == 2
            and tail[0] == _DEV_SAVED_REF + tail[1]
            and _OBJECT_ID_RE.fullmatch(tail[1])
        ):
            return
        if verb == "bundle" and len(tail) >= 2:
            create = tail[0] == "create" and tuple(tail[2:]) == _DEV_UNPUSHED
            if create or (tail[0] in ("verify", "list-heads") and len(tail) == 2):
                self._check_bundle_file(tail[1])
                return
        raise RefusedCommand(f"git {verb} is not allowed on a modules/.dev folder")

    def _check_git_save(
        self, verb: str, tail: list[str], cwd: str | None, stdin: bytes | None
    ) -> bool:
        """The shapes of the reason save. True when one is accepted, False when the verb
        and tail are not one of them (the older tables then decide), RefusedCommand when
        the shape is named but its folder, input or paths are wrong."""
        real = os.path.realpath(cwd) if cwd is not None else None
        key = (verb, tuple(tail))
        in_worktree = real is not None and real in self.worktrees

        def need_worktree() -> None:
            if not in_worktree:
                raise RefusedCommand(
                    f"git {verb} {' '.join(tail)} runs only in a registered worktree"
                )

        def need_input() -> bytes:
            if not stdin:
                raise RefusedCommand(f"git {verb} needs its input on standard input")
            return stdin

        if key in _WORKTREE_READ_TAILS:
            need_worktree()
            return True
        nested = key in _NESTED_READ_TAILS
        if nested or (verb == "cat-file" and tuple(tail) == _CAT_FILE_TAIL):
            if nested and not (real is not None and real in self.nested):
                raise RefusedCommand(
                    f"git {verb} {' '.join(tail)} runs only in a registered nested folder"
                )
            if not nested:
                need_worktree()
                self._check_object_ids(need_input())
            elif (
                stdin
            ):  # --batch-all-objects reads no input; any input must still be ids
                self._check_object_ids(stdin)
            return True
        if verb == "cat-file":
            raise RefusedCommand("git cat-file is allowed only as: cat-file --batch")
        if verb == "apply":
            if tuple(tail) in _APPLY_CHECK_TAILS + _APPLY_ROLLBACK_TAILS:
                need_worktree()
                need_input()
                return True
            raise RefusedCommand(
                "git apply is allowed only with a patch on standard input and "
                "--check/--reverse/--cached, never a file argument"
            )
        if verb == "bundle":
            create = (
                len(tail) == 5
                and tail[0] == "create"
                and tuple(tail[2:]) == _BUNDLE_CREATE_REST
            )
            verify = len(tail) == 2 and tail[0] == "verify"
            if not (create or verify):
                raise RefusedCommand(
                    "git bundle is allowed only as: bundle create <file> HEAD --not "
                    "--remotes, bundle verify <file>"
                )
            need_worktree()
            self._check_bundle_file(tail[1])
            return True
        if verb == "restore":
            if tail == ["--staged", "--", ".dev"] and real in self.dev_drops:
                return True
            need_worktree()
            paths = tail[len(_RESTORE_HEAD) :]
            if tuple(tail[: len(_RESTORE_HEAD)]) != _RESTORE_HEAD or not paths:
                raise RefusedCommand(
                    "git restore is allowed only as: restore --staged --worktree -- <paths>"
                )
            allowed = self.saved_paths.get(real or "", set())
            outside = [p for p in paths if p not in allowed]
            if outside:
                raise RefusedCommand(
                    f"git restore refused for a path not in the saved list: {outside[0]}"
                )
            return True
        if verb == "grep":
            head = len(_RECORD_GREP_HEAD)
            refs = tail[head:-2]
            if not (
                len(tail) >= head + 2
                and tuple(tail[:head]) == _RECORD_GREP_HEAD
                and tuple(tail[-2:]) == _RECORD_GREP_END
                and len(refs) <= 1
                and all(_ORIGIN_REF_RE.fullmatch(r) for r in refs)
            ):
                raise RefusedCommand(
                    "git grep is allowed only as the search of the committed records: "
                    f"grep {' '.join(_RECORD_GREP_HEAD)} [refs/remotes/origin/<branch>] "
                    f"-- {RECORDS_DIR}"
                )
            need_worktree()
            self._check_record_values(need_input())
            return True
        return False

    @staticmethod
    def _check_record_values(data: bytes) -> None:
        """One line of SHA-256 values joined by ``|``: nothing else can be a pattern."""
        try:
            text = data.decode("ascii")
        except UnicodeDecodeError:
            text = ""
        values = text[:-1].split("|") if text.endswith("\n") else []
        if not (
            0 < len(values) <= RECORD_GREP_MAX_VALUES
            and all(_RECORD_VALUE_RE.fullmatch(v) for v in values)
        ):
            raise RefusedCommand(
                "git grep input must be one line of SHA-256 values joined by |, each all "
                f"lower case or all upper case, at most {RECORD_GREP_MAX_VALUES}"
            )

    @staticmethod
    def _check_object_ids(data: bytes) -> None:
        try:
            lines = data.decode("ascii").split("\n")
        except UnicodeDecodeError:
            raise RefusedCommand("git cat-file input is not object ids") from None
        if lines[-1] == "":
            lines.pop()
        if not lines or not all(_OBJECT_ID_RE.fullmatch(x) for x in lines):
            raise RefusedCommand("git cat-file input is not object ids")

    @staticmethod
    def _check_git_worktree(tail: list[str]) -> None:
        if tail in (["list"], ["list", "--porcelain"]):
            return
        if len(tail) == 2 and tail[0] == "remove":
            _plain(tail[1])
            return
        raise RefusedCommand(
            "git worktree is allowed only as: list [--porcelain], remove <path> "
            "(never --force, never prune)"
        )

    @staticmethod
    def _check_git_branch(tail: list[str]) -> None:
        if tail == ["--show-current"]:
            return
        if len(tail) == 2 and tail[0] in ("--list", "-d"):
            _plain(tail[1])
            return
        raise RefusedCommand(
            "git branch is allowed only as: --show-current, --list <name>, -d <name> "
            "(never -D)"
        )

    def _check_git_evidence(self, verb: str, tail: list[str], cwd: str | None) -> None:
        if verb == "clone":
            if not (len(tail) == 2 and self.evidence_dir):
                raise RefusedCommand(
                    "git clone is allowed only as: clone <url> <evidence folder>"
                )
            _plain(tail[0])
            if os.path.realpath(tail[1]) != os.path.realpath(self.evidence_dir):
                raise RefusedCommand(
                    "git clone is allowed only into the evidence folder"
                )
            return
        if not self._in_evidence_dir(cwd):
            raise RefusedCommand(f"git {verb} runs only inside the evidence clone")
        if verb == "fetch":
            if tail in (["origin"], ["--quiet", "origin"]):
                return
            raise RefusedCommand("git fetch is allowed only as: fetch [--quiet] origin")
        if verb == "add":
            if len(tail) < 2 or tail[0] != "--":
                raise RefusedCommand("git add is allowed only as: add -- <paths>")
            for p in tail[1:]:
                if not p or p[0] == ":" or ".." in p.split("/"):
                    raise RefusedCommand(f"git add path not accepted: {p!r}")
            return
        if verb == "commit":
            if len(tail) >= 2 and tail[:-2] in ([], ["--quiet"]) and tail[-2] == "-m":
                _plain(tail[-1])
                return
            raise RefusedCommand(
                "git commit is allowed only as: commit [--quiet] -m <message>"
            )
        if verb == "rebase":
            if tail in (["origin/main"], ["--abort"]):
                return
            raise RefusedCommand(
                "git rebase is allowed only as: rebase origin/main, or rebase --abort"
            )
        # push
        rest = tail[1:] if tail[:1] == ["--porcelain"] else tail
        if len(rest) == 2 and rest[0] == "origin":
            branch = rest[1]
            if _BRANCH_RE.match(branch) and ".." not in branch:
                return
        raise RefusedCommand(
            "git push is allowed only as: push [--porcelain] origin <branch>; it never "
            "deletes, forces or rewrites a ref"
        )

    # gh -----------------------------------------------------------------------

    @staticmethod
    def _check_gh(args: list[str]) -> None:
        if args[:2] == ["pr", "list"]:
            want = 0
        elif args[:2] in (["pr", "view"], ["issue", "view"]):
            want = 1
        else:
            raise RefusedCommand(f"gh {' '.join(args[:2])} is not on the allowlist")
        tail = args[2:]
        plain, _ = _match(tail, values=_GH_VALUE_FLAGS)
        _count(plain, want, want, "gh")
        if want and not (plain[0].isascii() and plain[0].isdigit()):
            raise RefusedCommand("gh view takes one number")
        repos = [tail[i + 1] for i, t in enumerate(tail[:-1]) if t == "--repo"]
        if len(repos) != 1 or not _REPO_RE.match(repos[0]):
            raise RefusedCommand("gh needs exactly one --repo <owner>/<repo>")
        if repos[0].split("/")[0].lower() not in OWNERS:
            raise RefusedCommand("gh may only name a repo of our own owners")

    # orca ---------------------------------------------------------------------

    def _check_orca(self, args: list[str]) -> None:
        head, tail = args[:2], args[2:]
        if head in (["repo", "list"], ["worktree", "list"], ["worktree", "ps"]):
            if tail in ([], ["--json"]):
                return
        elif head in (["reference", "list"], ["terminal", "list"]):
            if (
                len(tail) in (2, 3)
                and tail[0] == "--worktree"
                and _plain(tail[1])
                and tail[2:] in ([], ["--json"])
            ):
                return
        elif head == ["worktree", "rm"]:
            if len(tail) == 2 and tail[0] == "--worktree" and _plain(tail[1]):
                return
            raise RefusedCommand(
                "orca worktree rm is allowed only as: worktree rm --worktree <selector> "
                "(never --force)"
            )
        elif head == ["terminal", "close"]:
            if (
                len(tail) == 3
                and tail[0] == "--worktree"
                and tail[2] == "--all"
                and _plain(tail[1])
            ):
                if tail[1] in self.close_authorized:
                    return
                raise RefusedCommand(
                    "orca terminal close before every other rule passed and the save was verified"
                )
            raise RefusedCommand(
                "orca terminal close is allowed only as: terminal close --worktree <selector> --all"
            )
        raise RefusedCommand(f"orca {' '.join(args)} is not on the allowlist")

    # uv: the ledger's retire copy -----------------------------------------------

    @staticmethod
    def _check_uv(args: list[str]) -> None:
        """Only ``uv run --project <this checkout> --no-sync superclaude asks retire-copy
        <absolute worktree path> [--annotate]``, nothing broader."""
        shape = len(args) in (8, 9) and args[:2] == ["run", "--project"]
        shape = shape and tuple(args[3:7]) == RETIRE_COPY_WORDS
        shape = shape and (len(args) == 8 or args[8] == "--annotate")
        if not shape or os.path.realpath(args[2]) != os.path.realpath(own_checkout()):
            raise RefusedCommand(
                "uv is allowed only as: uv run --project <this checkout> --no-sync "
                "superclaude asks retire-copy <worktree> [--annotate]"
            )
        path = args[7]
        if not os.path.isabs(path) or ".." in path.split(os.sep):
            raise RefusedCommand("retire-copy takes an absolute worktree path")

    # xargs git clean ------------------------------------------------------------

    def _check_xargs(
        self, args: list[str], cwd: str | None, stdin: bytes | None
    ) -> None:
        if args != ["-0", "git", "clean", "-f", "-x", "--"]:
            raise RefusedCommand(
                "xargs is allowed only as: xargs -0 git clean -f -x --"
            )
        if cwd is None or stdin is None:
            raise RefusedCommand("git clean needs a worktree folder and a path list")
        real = os.path.realpath(cwd)
        allowed = self.saved_paths.get(real, set()) | self.dropped_paths.get(
            real, set()
        )
        paths = [p for p in stdin.decode("utf-8", "surrogateescape").split("\0") if p]
        if not paths:
            raise RefusedCommand("git clean with no paths")
        outside = [p for p in paths if p not in allowed]
        if outside:
            raise RefusedCommand(
                f"git clean refused for a path not in the saved or dropped list: {outside[0]}"
            )

    # -- running ---------------------------------------------------------------

    def run(
        self,
        argv: list[str],
        cwd: str | None = None,
        stdin: bytes | None = None,
        binary: bool = False,
        max_bytes: int | None = None,
    ) -> Result:
        """Run one allowlisted command.

        With ``binary`` the output comes back raw in ``Result.stdout_bytes`` (never decoded
        as text), read in blocks and stopped at ``max_bytes`` (default ``SAVE_MAX_BYTES``);
        more output than that raises ``OutputTooLarge``.
        """
        self.check_allowed(argv, cwd, stdin)
        n_paths = len([p for p in stdin.split(b"\0") if p]) if stdin else 0
        self.commands.append(CommandRecord(list(argv), cwd, n_paths))
        if not binary:
            return self._execute(argv, cwd, stdin)
        cap = SAVE_MAX_BYTES if max_bytes is None else max_bytes
        self._read_cap = cap
        try:
            res = self._execute(argv, cwd, stdin)
        finally:
            self._read_cap = None
        if res.stdout_bytes is None:  # a canned answer that carries text only
            res = dataclasses.replace(
                res, stdout_bytes=res.stdout.encode("utf-8", "surrogateescape")
            )
        if len(res.stdout_bytes) > cap:
            raise OutputTooLarge(
                f"output of git {self._git_verb(argv[1:])} is over the cap"
            )
        return res

    @staticmethod
    def _git_verb(args: list[str]) -> str:
        rest = list(args)
        if rest and rest[0].startswith("--git-dir="):
            del rest[:1]
        while rest and rest[0] in ("-C", "-c"):
            del rest[:2]
        return rest[0] if rest else ""

    def _needs_token(self, argv: list[str]) -> bool:
        """The token goes only to gh, the landed check (it runs gh) and the evidence push."""
        prog = os.path.basename(argv[0])
        if prog == "gh":
            return True
        if prog == "bash" and len(argv) > 1 and self._is_landed_check(argv[1]):
            return True
        if prog != "bash" and self._is_landed_check(argv[0]):
            return True
        return prog == "git" and self._git_verb(argv[1:]) == "push"

    def _env_for(self, argv: list[str]) -> dict[str, str]:
        env = dict(os.environ)
        env["GIT_TERMINAL_PROMPT"] = "0"
        # A read such as git status must not refresh the index of the worktree it reads.
        env["GIT_OPTIONAL_LOCKS"] = "0"
        env.pop("GIT_EXTERNAL_DIFF", None)
        if os.path.basename(argv[0]) == "xargs" or (
            os.path.basename(argv[0]) == "git"
            and self._git_verb(argv[1:]) in ("restore", "clean")
        ):
            env["GIT_LITERAL_PATHSPECS"] = "1"
        if not self._needs_token(argv):
            for name in TOKEN_NAMES:
                env.pop(name, None)
        return env

    def _execute(self, argv: list[str], cwd: str | None, stdin: bytes | None) -> Result:
        cap = self._read_cap
        if cap is not None:
            # A binary run: read the output in blocks and stop at the cap instead of
            # capturing everything first.
            try:
                child = subprocess.Popen(
                    argv,
                    cwd=cwd,
                    stdin=subprocess.PIPE if stdin is not None else subprocess.DEVNULL,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    env=self._env_for(argv),
                )
            except OSError as exc:
                return Result(127, "", f"{type(exc).__name__}: {exc}")
            err: list[bytes] = []
            threads = [threading.Thread(target=_slurp, args=(child.stderr, err))]
            if stdin is not None:
                threads.append(
                    threading.Thread(target=_feed, args=(child.stdin, stdin))
                )
            for t in threads:
                t.start()
            chunks: list[bytes] = []
            got = 0
            while got <= cap:
                block = child.stdout.read(min(_READ_CHUNK, cap + 1 - got))
                if not block:
                    break
                chunks.append(block)
                got += len(block)
            if got > cap:
                child.kill()
            child.stdout.close()
            code = child.wait()
            for t in threads:
                t.join()
            return Result(
                code,
                "",
                b"".join(err).decode("utf-8", "replace"),
                stdout_bytes=b"".join(chunks),
            )
        try:
            proc = subprocess.run(
                argv,
                cwd=cwd,
                input=stdin,
                capture_output=True,
                env=self._env_for(argv),
                check=False,
            )
        except OSError as exc:
            return Result(127, "", f"{type(exc).__name__}: {exc}")
        return Result(
            proc.returncode,
            proc.stdout.decode("utf-8", "replace"),
            proc.stderr.decode("utf-8", "replace"),
        )


# --- Orca facts (read only) --------------------------------------------------

ORCA_UNAVAILABLE = "Orca unavailable"


@dataclass(frozen=True)
class OrcaRepo:
    id: str
    path: str
    name: str


@dataclass(frozen=True)
class OrcaWorktree:
    """One row of ``orca worktree ps --json``.

    ``linked_pr_hint`` is Orca's own pull request record. It is only a hint: no rule reads
    it as proof of a merge (only gh decides rule 2).
    """

    worktree_id: str
    selector: str  # id:<worktree_id>, the form every Orca verb takes
    path: str
    branch: str
    repo: str
    last_activity_ms: float | None
    is_pinned: bool
    live_terminal_count: int
    linked_pr_hint: Mapping[str, Any] | None
    comment: str
    # Orca's linkedIssue as (repo or None, number); only a source of issue numbers for rule 4
    linked_issue: tuple[str | None, int] | None = None


@dataclass(frozen=True)
class OrcaReference:
    raw: Mapping[str, Any]


@dataclass(frozen=True)
class OrcaTerminal:
    handle: str
    worktree_id: str
    title: str


@dataclass(frozen=True)
class OrcaRead:
    """The outcome of one Orca read: its rows, or the reason Orca gave no facts."""

    ok: bool
    items: tuple[Any, ...] = ()
    reason: str = ""

    @property
    def unavailable(self) -> str | None:
        return None if self.ok else f"{ORCA_UNAVAILABLE}: {self.reason}"


def _unavailable(reason: str) -> OrcaRead:
    return OrcaRead(False, (), reason)


def _orca_rows(text: str, key: str) -> list[dict[str, Any]] | str:
    """The list under ``result.<key>`` of an Orca reply, or the reason it is not usable."""
    try:
        doc = json.loads(text)
    except (ValueError, TypeError):
        return "the reply is not JSON"
    if isinstance(doc, dict) and doc.get("ok") is False:
        return "Orca reported an error"
    body = doc.get("result") if isinstance(doc, dict) and "result" in doc else doc
    rows = body.get(key) if isinstance(body, dict) else body
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        return f"no {key} list in the reply"
    return rows


def _str(row: Mapping[str, Any], key: str) -> str | None:
    value = row.get(key)
    return value if isinstance(value, str) and value else None


def _repo_from_url(url: str) -> str | None:
    """owner/repo of a github.com issue or pull request URL."""
    found = re.search(r"github\.com/([\w.-]+/[\w.-]+)/(?:issues|pull)/\d+", url)
    return found.group(1) if found else None


def _issue_from_orca(value: Any) -> tuple[str | None, int] | None:
    """(repo or None, number) from Orca's linkedIssue; anything unreadable is None."""
    if not isinstance(value, dict):
        return None
    number = value.get("number")
    if isinstance(number, bool) or not isinstance(number, int) or number < 1:
        return None
    url = value.get("url")
    return (_repo_from_url(url) if isinstance(url, str) else None), number


def parse_orca_repos(text: str) -> OrcaRead:
    rows = _orca_rows(text, "repos")
    if isinstance(rows, str):
        return _unavailable(rows)
    repos = []
    for row in rows:
        rid, path = _str(row, "id"), _str(row, "path")
        if rid is None or path is None:
            return _unavailable("a repo row has no id or path")
        name = _str(row, "displayName") or _str(row, "name") or os.path.basename(path)
        repos.append(OrcaRepo(rid, path, name))
    return OrcaRead(True, tuple(repos))


def parse_orca_worktrees(text: str) -> OrcaRead:
    rows = _orca_rows(text, "worktrees")
    if isinstance(rows, str):
        return _unavailable(rows)
    worktrees = []
    for row in rows:
        wid, path = _str(row, "worktreeId"), _str(row, "path")
        pinned, live = row.get("isPinned"), row.get("liveTerminalCount")
        activity, pr = row.get("lastActivityAt"), row.get("linkedPR")
        comment = row.get("comment")
        if wid is None or path is None:
            return _unavailable("a worktree row has no worktreeId or path")
        if not isinstance(pinned, bool):
            return _unavailable("a worktree row has no isPinned flag")
        if isinstance(live, bool) or not isinstance(live, int) or live < 0:
            return _unavailable("a worktree row has no liveTerminalCount")
        if activity is not None and (
            isinstance(activity, bool) or not isinstance(activity, (int, float))
        ):
            return _unavailable("a worktree row has a bad lastActivityAt")
        if pr is not None and not isinstance(pr, dict):
            return _unavailable("a worktree row has a bad linkedPR")
        if comment is not None and not isinstance(comment, str):
            return _unavailable("a worktree row has a bad comment")
        worktrees.append(
            OrcaWorktree(
                worktree_id=wid,
                selector=f"id:{wid}",
                path=path,
                branch=_str(row, "branch") or "",
                repo=_str(row, "repo") or "",
                last_activity_ms=activity,
                is_pinned=pinned,
                live_terminal_count=live,
                linked_pr_hint=pr,
                comment=comment or "",
                linked_issue=_issue_from_orca(row.get("linkedIssue")),
            )
        )
    return OrcaRead(True, tuple(worktrees))


def parse_orca_references(text: str) -> OrcaRead:
    rows = _orca_rows(text, "references")
    if isinstance(rows, str):
        return _unavailable(rows)
    return OrcaRead(True, tuple(OrcaReference(dict(r)) for r in rows))


def parse_orca_terminals(text: str) -> OrcaRead:
    rows = _orca_rows(text, "terminals")
    if isinstance(rows, str):
        return _unavailable(rows)
    terminals = []
    for row in rows:
        handle = _str(row, "handle")
        if handle is None:
            return _unavailable("a terminal row has no handle")
        terminals.append(
            OrcaTerminal(
                handle=handle,
                worktree_id=_str(row, "worktreeId") or "",
                title=_str(row, "title") or "",
            )
        )
    return OrcaRead(True, tuple(terminals))


def _orca_read(runner: Runner, argv: list[str], parse: Any) -> OrcaRead:
    """Run one read verb and parse it; a failed run or a bad reply is "Orca unavailable"."""
    res = runner.run(argv)
    if res.returncode != 0:
        return _unavailable(f"the command exited with {res.returncode}")
    return parse(res.stdout)


def read_orca_repos(runner: Runner) -> OrcaRead:
    return _orca_read(runner, ["orca", "repo", "list", "--json"], parse_orca_repos)


def read_orca_worktrees(runner: Runner) -> OrcaRead:
    return _orca_read(
        runner, ["orca", "worktree", "ps", "--json"], parse_orca_worktrees
    )


def read_orca_references(runner: Runner, selector: str) -> OrcaRead:
    argv = ["orca", "reference", "list", "--worktree", selector, "--json"]
    return _orca_read(runner, argv, parse_orca_references)


def read_orca_terminals(runner: Runner, selector: str) -> OrcaRead:
    argv = ["orca", "terminal", "list", "--worktree", selector, "--json"]
    return _orca_read(runner, argv, parse_orca_terminals)


def repos_or_current(
    read: OrcaRead, current_repo: OrcaRepo
) -> tuple[list[OrcaRepo], str]:
    """The repos to scan: Orca's list, or the current checkout's repo alone when Orca gave none.

    "Gave none" covers both an Orca that could not be read and an Orca that answered
    with an empty list. The second value is the note the table prints when the
    fallback was used.
    """
    if read.ok and read.items:
        return list(read.items), ""
    reason = read.unavailable if not read.ok else "Orca lists no repos"
    return [current_repo], f"{reason}; scanning the current checkout's repo only"


# --- local facts: git, files and processes (read only) -----------------------

KEEP_FILE = ".worktree-keep"

# Files and folders in a worktree's own git folder that show an operation in progress.
GIT_OPERATION_MARKERS = (
    "MERGE_HEAD",
    "CHERRY_PICK_HEAD",
    "REVERT_HEAD",
    "BISECT_LOG",
    "rebase-merge",
    "rebase-apply",
    "index.lock",
)


@dataclass(frozen=True)
class GitWorktree:
    """One entry of ``git worktree list --porcelain``."""

    path: str
    repo_path: str  # the repo folder git was asked from
    head: str
    branch: str | None  # short branch name, None when detached
    detached: bool
    bare: bool
    locked: bool
    prunable: bool
    is_main: bool  # the first porcelain entry is the main checkout


def parse_worktree_porcelain(text: str, repo_path: str) -> list[GitWorktree]:
    entries: list[GitWorktree] = []
    blocks = [b for b in text.split("\n\n") if b.strip()]
    for index, block in enumerate(blocks):
        path = head = ""
        branch: str | None = None
        flags = {"detached": False, "bare": False, "locked": False, "prunable": False}
        for line in block.splitlines():
            key, _, value = line.partition(" ")
            if key == "worktree":
                path = value
            elif key == "HEAD":
                head = value
            elif key == "branch":
                branch = value.removeprefix("refs/heads/")
            elif key in flags:
                flags[key] = True
        if path:
            entries.append(
                GitWorktree(
                    path=path,
                    repo_path=repo_path,
                    head=head,
                    branch=branch,
                    is_main=index == 0,
                    **flags,
                )
            )
    return entries


@dataclass(frozen=True)
class Discovery:
    worktrees: tuple[GitWorktree, ...]
    failures: tuple[str, ...]


def discover_worktrees(runner: Runner, repos: Sequence[OrcaRepo]) -> Discovery:
    """Every worktree of every repo, found with git so worktrees Orca does not list are covered."""
    found: dict[str, GitWorktree] = {}
    failures: list[str] = []
    for repo in repos:
        res = runner.run(["git", "worktree", "list", "--porcelain"], cwd=repo.path)
        if res.returncode != 0:
            failures.append(f"git worktree list failed in {repo.path}")
            continue
        for entry in parse_worktree_porcelain(res.stdout, repo.path):
            found.setdefault(os.path.realpath(entry.path), entry)
    return Discovery(tuple(found.values()), tuple(failures))


def name_guard(path: str) -> bool:
    """Second guard: infrastructure and port folders, matched at the start of the folder name."""
    name = os.path.basename(path.rstrip("/"))
    return name.startswith(NAME_GUARD_PREFIXES) or name in NAME_GUARD_EXACT


@dataclass(frozen=True)
class OriginInfo:
    owner: str
    repo: str

    @property
    def is_ours(self) -> bool:
        return self.owner.lower() in OWNERS


# The host must be exactly github.com, and the path exactly owner/repo. A URL that only
# mentions github.com somewhere (a mirror path, a look-alike host) matches neither.
_GITHUB_URL_PATTERNS = (
    re.compile(
        r"^(?:https?|ssh|git)://(?:[^@/]+@)?github\.com(?::\d+)?/([^/]+)/([^/]+?)(?:\.git)?/?$",
        re.IGNORECASE,
    ),
    re.compile(
        r"^(?:[^@/]+@)?github\.com:([^/]+)/([^/]+?)(?:\.git)?/?$", re.IGNORECASE
    ),
)


def parse_origin(url: str) -> OriginInfo | None:
    """Owner and repo of a GitHub remote URL (https, ssh or scp style); None otherwise."""
    text = url.strip()
    for pattern in _GITHUB_URL_PATTERNS:
        match = pattern.match(text)
        if match:
            return OriginInfo(owner=match.group(1), repo=match.group(2))
    return None


@dataclass
class LocalState:
    """``git status --porcelain --ignored`` split into the groups rules 5 needs.

    The ``*_dev`` fields hold ``.dev`` paths and also ``.superclaude`` paths (both are
    saved state), except the generated ``.superclaude/.gitignore``.
    """

    changed_tracked: list[str] = field(default_factory=list)
    untracked_outside_dev: list[str] = field(default_factory=list)
    untracked_dev: list[str] = field(default_factory=list)
    ignored_build: list[str] = field(default_factory=list)
    ignored_generated: list[str] = field(default_factory=list)
    ignored_dev: list[str] = field(default_factory=list)
    ignored_unknown: list[str] = field(default_factory=list)


def _is_generated_copy(parts: tuple[str, ...]) -> bool:
    pairs = set(zip(parts, parts[1:]))
    return any(pair in pairs for pair in BUILD_OUTPUT_PATHS)


def classify_status(raw: str) -> LocalState:
    """Split the output of ``git status --porcelain -z --ignored --untracked-files=all``."""
    state = LocalState()
    items = raw.split("\0")
    i = 0
    while i < len(items):
        item = items[i]
        i += 1
        if len(item) < 4 or item[2] != " ":
            continue
        xy, path = item[:2], item[3:]
        if "R" in xy or "C" in xy:
            i += 1  # the next field is the original path of a rename or copy
        parts = PurePosixPath(path).parts
        if xy == "!!" and parts == (".superclaude", ".gitignore"):
            state.ignored_generated.append(path)
            continue
        under_dev = bool(parts) and parts[0] in (".dev", ".superclaude")
        if xy == "??":
            (state.untracked_dev if under_dev else state.untracked_outside_dev).append(
                path
            )
        elif xy == "!!":
            if under_dev:
                state.ignored_dev.append(path)
            elif any(p in BUILD_OUTPUT_NAMES for p in parts):
                state.ignored_build.append(path)
            elif _is_generated_copy(parts):
                state.ignored_generated.append(path)
            else:
                state.ignored_unknown.append(path)
        else:
            state.changed_tracked.append(path)
    return state


def _read_small_regular(path: str, limit: int) -> bytes | None:
    """The bytes of a regular, non-symlink file of at most ``limit`` bytes; None otherwise."""
    try:
        if not stat.S_ISREG(os.lstat(path).st_mode):
            return None
        with open(path, "rb") as handle:
            data = handle.read(limit + 1)
    except OSError:
        return None
    return data if len(data) <= limit else None


def _no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    keys = [k for k, _ in pairs]
    if len(set(keys)) != len(keys):
        raise ValueError("duplicate key")
    return dict(pairs)


def _reject_json_constant(name: str) -> None:
    raise ValueError(f"{name} is not valid JSON")


def _canonical_json(value: Any) -> str:
    # dumps writes False as false and 0 as 0, so a number never passes for a boolean
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def _is_claim_settings(data: bytes | None) -> bool:
    """True when the bytes are strict JSON equal to one entry of ``CLAIM_SETTINGS``."""
    if data is None:
        return False
    try:
        parsed = json.loads(
            data.decode("utf-8"),
            object_pairs_hook=_no_duplicate_keys,
            parse_constant=_reject_json_constant,
        )
        return _canonical_json(parsed) in {_canonical_json(c) for c in CLAIM_SETTINGS}
    except (ValueError, RecursionError):  # UnicodeDecodeError is a ValueError
        return False


def _is_dead_session_lock(worktree: str, rel: str, proc_root: str) -> bool:
    """True when the lock names a process that no longer exists (fail closed otherwise).

    ``proc_root`` counts only when it is a real process folder, shown by this process's own
    entry being in it; then "no such entry" for the lock's pid means the process is gone.
    """
    full = os.path.join(worktree, *PurePosixPath(rel).parts)
    try:
        if os.lstat(full).st_uid != os.getuid():
            return False
    except OSError:
        return False
    data = _read_small_regular(full, SESSION_LOCK_MAX_BYTES)
    if data is None:
        return False
    try:
        doc = json.loads(
            data.decode("utf-8"),
            object_pairs_hook=_no_duplicate_keys,
            parse_constant=_reject_json_constant,
        )
    except (ValueError, RecursionError):
        return False
    pid = doc.get("pid") if isinstance(doc, dict) else None
    if not isinstance(pid, int) or isinstance(pid, bool) or pid <= 0:
        return False
    try:
        os.stat(os.path.join(proc_root, str(os.getpid())))
    except OSError:
        return False
    try:
        os.stat(os.path.join(proc_root, str(pid)))
    except FileNotFoundError:
        return True
    except OSError:
        return False
    return False


def _is_generated_claude_file(worktree: str, rel: str, proc_root: str) -> bool:
    parts = PurePosixPath(rel).parts
    if rel == SESSION_LOCK_PATH:
        return _is_dead_session_lock(worktree, rel, proc_root)
    if rel == CLAIM_SETTINGS_PATH:
        return _is_claim_settings(
            _read_small_regular(
                os.path.join(worktree, *parts), CLAIM_SETTINGS_MAX_BYTES
            )
        )
    if len(parts) == 3 and parts[:2] == (".claude", "output-styles"):
        copy = _read_small_regular(
            os.path.join(worktree, *parts), OUTPUT_STYLES_MAX_BYTES
        )
        source = _read_small_regular(
            os.path.join(worktree, *OUTPUT_STYLES_SOURCE.split("/"), parts[2]),
            OUTPUT_STYLES_MAX_BYTES,
        )
        return copy is not None and copy == source
    return False


def _in_generated_folder(rel: str, origin: OriginInfo | None) -> bool:
    """True when ``rel`` lies in a folder the table lists for this repo and is no secret name."""
    if origin is None:
        return False
    entries = GENERATED_FOLDERS_BY_REPO.get(f"{origin.owner}/{origin.repo}".lower())
    if not entries or SECRET_NAME_RE.search(rel):
        return False
    parts = PurePosixPath(rel).parts
    return any(parts[: len(entry)] == entry for entry in entries)


def accept_generated_claude_state(
    worktree: str,
    state: LocalState,
    proc_root: str = "/proc",
    origin: OriginInfo | None = None,
) -> None:
    """Move the claim's settings file, the sync-dev output styles, a dead session's lock and
    the table's folders for this repo to ``ignored_generated``.

    Judged by content, so a person's own file of the same name stays in ``ignored_unknown``.
    A file that cannot be read or checked also stays there (fail closed).
    """
    keep: list[str] = []
    for path in state.ignored_unknown:
        if _is_generated_claude_file(worktree, path, proc_root) or _in_generated_folder(
            path, origin
        ):
            state.ignored_generated.append(path)
        else:
            keep.append(path)
    state.ignored_unknown[:] = keep


# The .dev state of a worktree (issue 1442): what a removal could lose there.
DEV_PLAIN = "not a submodule"
DEV_EMPTY = "not fetched, empty"
DEV_FILES = "holding files"
DEV_CLEAN = "fetched, clean"
DEV_UNSAVED = "unsaved work"
DEV_UNREADABLE = "unreadable"
DEV_ELSEWHERE = "fetched, at another commit"


@dataclass(frozen=True)
class DevState:
    state: str = DEV_PLAIN
    declared: bool = False  # HEAD records .dev as a submodule
    fetched: bool = False
    module: str = ""  # this worktree's own modules/.dev git folder, when it exists
    untracked: tuple[str, ...] = ()  # ".dev/..." files to save, not ignored
    ignored: tuple[str, ...] = ()
    unpushed: tuple[str, ...] = ()  # commits of the .dev repository on no remote ref
    blocked: str = ""  # why the work cannot be read or saved, so the worktree is kept


class _DevUnread(Exception):
    pass


def _module_argv(module: str, *tail: str) -> list[str]:
    return ["git", f"--git-dir={module}", "-c", "core.worktree=.", *tail]


def _dev_output(runner: Runner, argv: list[str], cwd: str) -> str:
    res = runner.run(argv, cwd=cwd)
    if res.returncode != 0:
        verb = argv[4] if argv[1].startswith("--git-dir=") else argv[1]
        raise _DevUnread(f"git {verb} failed")
    return res.stdout


def _plain_dev_files(folder: str) -> tuple[str, ...]:
    """Every file and link of an unfetched .dev folder, as ".dev/..." paths."""
    found: list[str] = []
    for dirpath, dirs, names in os.walk(folder, onerror=_raise):
        links = [d for d in dirs if os.path.islink(os.path.join(dirpath, d))]
        for name in (*names, *links):
            rel = os.path.relpath(os.path.join(dirpath, name), folder)
            found.append(".dev/" + rel.replace(os.sep, "/"))
    return tuple(sorted(found))


def _dev_status(raw: str) -> tuple[list[str], list[str], str]:
    """(files to save, ignored files, why they cannot all be saved) of the status inside .dev."""
    untracked: list[str] = []
    ignored: list[str] = []
    blocked = ""
    items = iter(raw.split("\0"))
    for item in items:
        if len(item) < 4 or item[2] != " ":
            continue
        xy, path = item[:2], item[3:]
        if "R" in xy or "C" in xy:
            next(items, "")
        if xy == "!!":
            if "__pycache__" not in PurePosixPath(path).parts:
                ignored.append(".dev/" + path)
        elif xy == "??":
            untracked.append(".dev/" + path)
        elif "U" in xy or "D" in xy or xy == "AA":
            blocked = f"an uncommitted deletion or conflict at {path}"
        elif xy[0] != " " and xy[1] != " ":
            blocked = f"{path} has a staged and a different unstaged version"
        else:
            untracked.append(".dev/" + path)
    return untracked, ignored, blocked


def read_dev_state(
    runner: Runner, worktree: str, git_dir: str | None, fetch: bool = False
) -> DevState:
    """The .dev state of one worktree. Every failed read is "unreadable", never an exception.

    ``fetch`` refreshes the remote refs of the .dev repository first, so a branch deleted
    there no longer counts as pushed (only a run with ``--apply`` passes it).
    """
    folder = os.path.join(worktree, ".dev")
    module = (
        os.path.join(os.path.realpath(git_dir), "modules", ".dev") if git_dir else ""
    )
    has_module = bool(module) and os.path.lexists(module)
    if not has_module and not os.path.isdir(folder):
        return DevState()
    declared = fetched = False
    untracked: list[str] = []
    ignored: list[str] = []
    unpushed: tuple[str, ...] = ()
    recorded = blocked = ""
    try:
        listed = _dev_output(runner, ["git", "ls-tree", "-z", "HEAD", ".dev"], worktree)
        if listed.startswith("160000 commit "):
            declared, recorded = True, listed.split()[2]
        if not declared and not has_module:
            return DevState()
        if declared:
            if os.path.islink(folder):
                raise _DevUnread(".dev is a link")
            if os.path.isdir(folder):
                top = _dev_output(
                    runner,
                    ["git", "-C", ".dev", "rev-parse", "--show-toplevel"],
                    worktree,
                ).strip()
                fetched = os.path.realpath(top) == os.path.realpath(folder)
        if fetched:
            own = _dev_output(
                runner, ["git", "-C", ".dev", "rev-parse", "--git-dir"], worktree
            ).strip()
            if not has_module or os.path.realpath(os.path.join(folder, own)) != module:
                raise _DevUnread("its git folder is not this worktree's modules/.dev")
        if has_module:
            if os.path.islink(module) or os.path.islink(os.path.dirname(module)):
                raise _DevUnread("modules/.dev is a link")
            for inner in ("modules", "worktrees"):
                path = os.path.join(module, inner)
                if os.path.isdir(path) and os.listdir(path):
                    raise _DevUnread(f"its git folder holds its own {inner}")
            runner.register_module(git_dir or "")
            if fetch:
                _dev_output(
                    runner, _module_argv(module, "fetch", "--prune", "origin"), module
                )
            unpushed = tuple(
                sorted(
                    _dev_output(
                        runner, _module_argv(module, "rev-list", *_DEV_UNPUSHED), module
                    ).split()
                )
            )
        if fetched:
            status = _dev_output(
                runner,
                [
                    "git",
                    "status",
                    "--porcelain",
                    "-z",
                    "--ignored",
                    "--untracked-files=all",
                ],
                folder,
            )
            untracked, ignored, blocked = _dev_status(status)
            head = _dev_output(runner, ["git", "rev-parse", "HEAD"], folder).strip()
        else:
            head = recorded
            if declared and os.path.isdir(folder):
                untracked = list(_plain_dev_files(folder))
            if has_module:
                argv = _module_argv(module, "diff-index", "--cached", "--quiet", "HEAD")
                if runner.run(argv, cwd=module).returncode != 0:
                    blocked = "staged changes are left in its git folder"
    except (_DevUnread, RefusedCommand, OSError) as exc:
        return DevState(
            DEV_UNREADABLE,
            declared,
            fetched,
            module if has_module else "",
            blocked=str(exc),
        )
    if blocked or unpushed or (fetched and (untracked or ignored)):
        state = DEV_FILES if untracked and not fetched else DEV_UNSAVED
    elif not declared:
        state = DEV_PLAIN
    elif not fetched:
        state = DEV_FILES if untracked else DEV_EMPTY
    else:
        state = DEV_CLEAN if head == recorded else DEV_ELSEWHERE
    return DevState(
        state, declared, fetched, module if has_module else "",
        tuple(untracked), tuple(ignored), unpushed, blocked,
    )  # fmt: skip


def apply_dev_state(runner: Runner, facts: WorktreeFacts, dev: DevState) -> None:
    """Put ``dev`` into the facts. For a submodule, git status says only ".dev changed" (or
    nothing), so its files are listed here and the entry itself is dropped."""
    facts.dev = dev
    if not dev.declared:
        return
    runner.dev_excluded.add(os.path.realpath(facts.worktree.path))
    state = facts.state
    if state is None or dev.state == DEV_UNREADABLE:
        return
    state.changed_tracked = [p for p in state.changed_tracked if p != ".dev"]
    for group, files in (
        (state.untracked_dev, dev.untracked),
        (state.ignored_dev, dev.ignored),
    ):
        group[:] = [p for p in group if not p.startswith(".dev/")] + list(files)


@dataclass
class WorktreeFacts:
    """Everything read about one worktree. A missing value is None; the reason is in failures."""

    worktree: GitWorktree
    present: bool = True
    head: str | None = None
    origin: OriginInfo | None = None
    # Why the origin could not be read (empty when it was read, or when git said the
    # remote does not exist, which is a real answer and not a failed read)
    origin_unread: str = ""
    git_dir: str | None = None
    state: LocalState | None = None
    last_commit_ts: float | None = None
    git_file_mtime: float | None = None  # newest of HEAD, index and logs/HEAD
    created_ts: float | None = None
    orca_activity_ts: float | None = None
    keep_file: bool = False
    operations: list[str] = field(default_factory=list)
    nested_checkouts: list[str] = field(default_factory=list)
    size_bytes: int | None = None
    failures: list[str] = field(default_factory=list)
    dev: DevState = field(default_factory=DevState)

    def newest_activity(self) -> float | None:
        known = [
            t
            for t in (self.git_file_mtime, self.last_commit_ts, self.orca_activity_ts)
            if t is not None
        ]
        return max(known) if known else None

    def idle_days(self, now: float) -> float | None:
        newest = self.newest_activity()
        return None if newest is None else max(now - newest, 0.0) / 86400

    def age_days(self, now: float) -> float | None:
        return (
            None if self.created_ts is None else max(now - self.created_ts, 0.0) / 86400
        )


def _mtime(path: str) -> float | None:
    try:
        return os.stat(path).st_mtime
    except OSError:
        return None


def walk_worktree(top: str) -> tuple[int, list[str], list[str]]:
    """Walk the folder read-only: (size in bytes, nested checkouts, read errors)."""
    size = 0
    nested: list[str] = []
    errors: list[str] = []

    def on_error(exc: OSError) -> None:
        errors.append(f"{exc.filename}: {exc.strerror}")

    for dirpath, dirnames, filenames in os.walk(
        top, followlinks=False, onerror=on_error
    ):
        at_top = dirpath == top
        if ".git" in dirnames:
            dirnames[:] = [d for d in dirnames if d != ".git"]  # never descend into one
            if not at_top:
                nested.append(os.path.relpath(os.path.join(dirpath, ".git"), top))
        if ".git" in filenames and not at_top:
            nested.append(os.path.relpath(os.path.join(dirpath, ".git"), top))
        for fname in filenames:
            try:
                size += os.lstat(os.path.join(dirpath, fname)).st_size
            except OSError as exc:
                errors.append(f"{exc.filename}: {exc.strerror}")

    def in_generated_checkout(rel: str) -> bool:
        parts = PurePosixPath(rel.replace(os.sep, "/")).parts
        return any(
            parts[i : i + len(pair)] == pair
            for pair in GENERATED_CHECKOUT_PATHS
            for i in range(len(parts) - len(pair) + 1)
        )

    nested = [rel for rel in nested if not in_generated_checkout(rel)]
    return size, nested, errors


# `git remote get-url <name>` exits 2 when the remote does not exist.
GIT_NO_SUCH_REMOTE = 2


def gather_facts(
    runner: Runner,
    wt: GitWorktree,
    orca: OrcaWorktree | None = None,
    proc_root: str = "/proc",
) -> WorktreeFacts:
    """Read the facts of one worktree. Every failed read is a note, never an exception."""
    facts = WorktreeFacts(worktree=wt)
    if orca is not None and orca.last_activity_ms is not None:
        facts.orca_activity_ts = orca.last_activity_ms / 1000
    if not os.path.isdir(wt.path):
        facts.present = False
        return facts

    def read(argv: list[str], what: str) -> str | None:
        res = runner.run(argv, cwd=wt.path)
        if res.returncode != 0:
            facts.failures.append(f"{what} failed")
            return None
        return res.stdout

    out = read(["git", "rev-parse", "HEAD"], "git rev-parse HEAD")
    facts.head = out.strip() if out is not None else None
    out = read(["git", "rev-parse", "--git-dir"], "git rev-parse --git-dir")
    if out is not None:
        facts.git_dir = os.path.normpath(os.path.join(wt.path, out.strip()))
    res = runner.run(["git", "remote", "get-url", "origin"], cwd=wt.path)
    if res.returncode == 0:
        facts.origin = parse_origin(res.stdout)
    elif res.returncode != GIT_NO_SUCH_REMOTE:
        # not "there is no origin" but "git could not say": unread, so exit 69, not a verdict
        facts.origin_unread = f"git remote get-url origin exited with {res.returncode}"
        facts.failures.append("git remote get-url origin failed")
    out = read(
        ["git", "status", "--porcelain", "-z", "--ignored", "--untracked-files=all"],
        "git status",
    )
    facts.state = classify_status(out) if out is not None else None
    if facts.state is not None:
        accept_generated_claude_state(wt.path, facts.state, proc_root, facts.origin)
    out = read(["git", "log", "-1", "--format=%ct"], "git log")
    if out is not None and out.strip().isdigit():
        facts.last_commit_ts = float(out.strip())
    elif out is not None:
        facts.failures.append("git log gave no commit time")
    if facts.git_dir is not None:
        times = [
            _mtime(os.path.join(facts.git_dir, name))
            for name in ("HEAD", "index", os.path.join("logs", "HEAD"))
        ]
        known = [t for t in times if t is not None]
        facts.git_file_mtime = max(known) if known else None
        facts.created_ts = _mtime(os.path.join(facts.git_dir, "gitdir")) or _mtime(
            os.path.join(wt.path, ".git")
        )
        facts.operations = [
            m
            for m in GIT_OPERATION_MARKERS
            if os.path.exists(os.path.join(facts.git_dir, m))
        ]
    apply_dev_state(runner, facts, read_dev_state(runner, wt.path, facts.git_dir))
    # removal also deletes what the .dev repository is in the middle of
    if facts.dev.module:
        facts.operations += [
            m
            for m in GIT_OPERATION_MARKERS
            if os.path.exists(os.path.join(facts.dev.module, m))
        ]
    facts.keep_file = os.path.exists(os.path.join(wt.path, KEEP_FILE))
    size, nested, errors = walk_worktree(wt.path)
    facts.size_bytes, facts.nested_checkouts = size, nested
    if errors:
        facts.failures.append(f"{len(errors)} folder entries could not be read")
    return facts


def is_own_folder(worktree_path: str, own_paths: Sequence[str] | None = None) -> bool:
    """True when the worktree holds this script or its working folder (compared by real path)."""
    own = (
        own_paths if own_paths is not None else (os.getcwd(), os.path.abspath(__file__))
    )
    top = os.path.realpath(worktree_path)
    return any(
        os.path.realpath(p) == top or os.path.realpath(p).startswith(top + os.sep)
        for p in own
    )


@dataclass(frozen=True)
class ProcScan:
    ok: bool
    cwds: tuple[
        tuple[int, str, str], ...
    ] = ()  # (pid, real working folder, command name)
    notes: tuple[str, ...] = ()
    failure: str = ""
    # own-user entries whose cwd was denied: (pid, command name, command line or None)
    unreadable: tuple[tuple[int, str, str | None], ...] = ()


# An unreadable entry of one of these commands is ignored when its command line is read
# and does not name the worktree; every other unreadable entry keeps the worktree.
OUTSIDE_HELPER_COMMANDS = frozenset({"chrome-sandbox"})
# Orca's own helper processes (for example /opt/Orca/orca-ide --type=zygote) are matched by
# their command line, not by a command name that changes with each Orca build.
ORCA_HELPER_DIR = "/opt/Orca/"


def _is_outside_helper(
    command: str, cmdline: str | None, worktree_paths: Sequence[str] = ()
) -> bool:
    """True when an unreadable entry is a helper that is not inside the worktree.

    A command line that was not read never qualifies. A command line that names one of
    ``worktree_paths`` never qualifies. Otherwise the entry qualifies when its command is
    a listed helper, or its first word (normalised, so ``/opt/Orca/../x`` is out) lies under
    ORCA_HELPER_DIR and a later word starts with ``--type=``.
    """
    if cmdline is None or any(p and p in cmdline for p in worktree_paths):
        return False
    if command in OUTSIDE_HELPER_COMMANDS:
        return True
    words = cmdline.split()
    return (
        bool(words)
        and os.path.normpath(words[0]).startswith(ORCA_HELPER_DIR)
        and any(w.startswith("--type=") for w in words[1:])
    )


def _read_comm_and_cmdline(entry: str) -> tuple[str, str | None]:
    try:
        with open(os.path.join(entry, "comm"), encoding="utf-8") as handle:
            command = handle.read().strip() or "?"
    except OSError:
        command = "?"
    try:
        with open(os.path.join(entry, "cmdline"), "rb") as handle:
            raw = handle.read()
    except OSError:
        return command, None
    text = raw.replace(b"\0", b" ").decode("utf-8", "replace").strip()
    return command, (text or None)


def scan_processes(
    proc_root: str = "/proc",
    my_uid: int | None = None,
    readlink: Callable[[str], str] = os.readlink,
    uid_of: Callable[[str], int] | None = None,
) -> ProcScan:
    """Read ``<proc_root>/<pid>/cwd`` for every process.

    An entry that exited meanwhile is ignored, another user's entry is noted and ignored,
    and any other error means the scan failed (which keeps every worktree).
    """
    my_uid = os.getuid() if my_uid is None else my_uid
    uid_of = uid_of or (lambda p: os.stat(p).st_uid)
    try:
        names = os.listdir(proc_root)
    except OSError as exc:
        return ProcScan(False, failure=f"cannot list {proc_root}: {exc.strerror}")
    cwds: list[tuple[int, str, str]] = []
    notes: list[str] = []
    unreadable: list[tuple[int, str, str | None]] = []
    for name in sorted(n for n in names if n.isdigit()):
        pid, entry = int(name), os.path.join(proc_root, name)
        try:
            target = readlink(os.path.join(entry, "cwd"))
        except (FileNotFoundError, ProcessLookupError):
            continue  # exited meanwhile
        except PermissionError:
            try:
                owner = uid_of(entry)
            except FileNotFoundError:
                continue
            except OSError as exc:
                return ProcScan(False, failure=f"pid {pid}: {exc.strerror}")
            if owner != my_uid:
                notes.append(f"pid {pid}: another user's process, ignored")
                continue
            command, cmdline = _read_comm_and_cmdline(entry)
            unreadable.append((pid, command, cmdline))
            if _is_outside_helper(command, cmdline):
                notes.append(
                    f"pid {pid}: unreadable {command} entry, ignored unless its command line names the worktree"
                )
            continue
        except OSError as exc:
            return ProcScan(False, failure=f"pid {pid}: {exc.strerror}")
        command, _ = _read_comm_and_cmdline(entry)
        cwds.append((pid, os.path.realpath(target), command))
    return ProcScan(True, tuple(cwds), tuple(notes), unreadable=tuple(unreadable))


def processes_inside(scan: ProcScan, worktree_path: str) -> list[tuple[int, str]]:
    """(pid, command) of every process that may be inside the worktree.

    An unreadable entry counts unless it is an outside helper (see _is_outside_helper) whose
    command line was read and does not name the worktree.
    """
    top = os.path.realpath(worktree_path)
    found = [
        (pid, command)
        for pid, cwd, command in scan.cwds
        if cwd == top or cwd.startswith(top + os.sep)
    ]
    for pid, command, cmdline in scan.unreadable:
        if _is_outside_helper(command, cmdline, (top, worktree_path)):
            continue
        found.append((pid, command))
    return found


# --- GitHub facts: own pull request, landed check, issues ---------------------

PR_JSON_FIELDS = "number,state,headRefOid,author,mergedAt,title,body,closingIssuesReferences,headRefName"
LANDED_TOKENS = ("MERGED", "OPEN", "CLOSED", "NONE", "UNKNOWN")
# The labels of the three lookup places of the landed check, in the order of Task 1.
LANDED_LABELS = ("installed copy", "checkout copy", "in-checkout fallback")


def _gh(runner: Runner, argv: list[str]) -> Result:
    """Run gh through the runner; a refused shape is a failed call, not a crash."""
    try:
        return runner.run(["gh", *argv])
    except RefusedCommand as exc:
        return Result(126, "", f"refused: {exc}")


def _first_line(text: str) -> str:
    lines = text.strip().splitlines()
    return lines[0][:160] if lines else ""


def _not_found(res: Result) -> bool:
    """gh says the number does not exist (as opposed to a failed or unreachable lookup)."""
    text = res.stderr.lower()
    return res.returncode != 0 and any(
        w in text
        for w in ("could not resolve", "not found", "no issue", "no pull request")
    )


@dataclass(frozen=True)
class IssueRef:
    repo: str | None  # owner/repo, None when the text did not say
    number: int


@dataclass(frozen=True)
class PullRequest:
    number: int
    state: str  # MERGED, OPEN or CLOSED
    head_oid: str
    author: str
    merged_at: str | None
    title: str
    body: str
    closing: tuple[IssueRef, ...]
    branch: str


@dataclass(frozen=True)
class PrLookup:
    ok: bool
    pr: PullRequest | None = None
    reason: str = ""


def _repo_of_closing_ref(row: Mapping[str, Any]) -> str | None:
    repo = row.get("repository")
    if not isinstance(repo, dict):
        return None
    full = repo.get("nameWithOwner")
    if isinstance(full, str) and "/" in full:
        return full
    owner, name = repo.get("owner"), repo.get("name")
    login = owner.get("login") if isinstance(owner, dict) else owner
    if isinstance(login, str) and isinstance(name, str):
        return f"{login}/{name}"
    return None


def parse_pull_requests(text: str) -> list[PullRequest] | None:
    """Rows of ``gh pr list --json ...``; None when the reply cannot be read."""
    try:
        rows = json.loads(text)
    except (ValueError, TypeError):
        return None
    if not isinstance(rows, list):
        return None
    found: list[PullRequest] = []
    for row in rows:
        if not isinstance(row, dict):
            return None
        number, state = row.get("number"), row.get("state")
        if isinstance(number, bool) or not isinstance(number, int):
            return None
        if not isinstance(state, str):
            return None
        author = row.get("author")
        login = author.get("login") if isinstance(author, dict) else None
        closing = tuple(
            IssueRef(_repo_of_closing_ref(c), c["number"])
            for c in (row.get("closingIssuesReferences") or [])
            if isinstance(c, dict) and isinstance(c.get("number"), int)
        )
        found.append(
            PullRequest(
                number=number,
                state=state.upper(),
                head_oid=str(row.get("headRefOid") or ""),
                author=login if isinstance(login, str) else "",
                merged_at=row.get("mergedAt") or None,
                title=str(row.get("title") or ""),
                body=str(row.get("body") or ""),
                closing=closing,
                branch=str(row.get("headRefName") or ""),
            )
        )
    return found


def find_pull_request(runner: Runner, repo_slug: str, branch: str | None) -> PrLookup:
    """The worktree's own pull request: the newest merged one, else the newest of any state."""
    if not branch:
        return PrLookup(True, None, "detached HEAD, so no branch to look up")
    res = _gh(
        runner,
        [
            "pr", "list", "--repo", repo_slug, "--head", branch, "--state", "all",
            "--limit", "30", "--json", PR_JSON_FIELDS,
        ],
    )  # fmt: skip
    if res.returncode != 0:
        return PrLookup(False, None, f"gh pr list failed: {_first_line(res.stderr)}")
    rows = parse_pull_requests(res.stdout)
    if rows is None:
        return PrLookup(False, None, "gh pr list gave an unreadable reply")
    if not rows:
        return PrLookup(True, None, "no pull request for the branch")
    merged = [r for r in rows if r.state == "MERGED"]
    if merged:
        return PrLookup(True, max(merged, key=lambda r: (r.merged_at or "", r.number)))
    return PrLookup(True, max(rows, key=lambda r: r.number))


@dataclass(frozen=True)
class Landed:
    token: str  # one of LANDED_TOKENS; only MERGED lets rule 2 pass
    via: str  # which lookup place answered
    reason: str = ""


def landed_check(
    runner: Runner,
    repo_slug: str,
    pr_number: int,
    main_checkout: str,
    which: Callable[[str], str | None] = shutil.which,
) -> Landed:
    """MERGED, OPEN, CLOSED, NONE or UNKNOWN for one pull request number.

    branch-landed.sh is looked for in the three places of Task 1 (it reads ``origin`` of
    the folder it runs in, so it runs in the repo's main checkout, and needs jq). When it
    is in none of them, ``gh pr view`` gives the same MERGED-or-not answer.
    """
    for path, label in zip(runner.landed_paths, LANDED_LABELS):
        if not os.path.isfile(path):
            continue
        if which("jq") is None:
            return Landed("UNKNOWN", label, "jq is not installed")
        try:
            res = runner.run(["bash", path, str(pr_number)], cwd=main_checkout)
        except RefusedCommand as exc:
            return Landed("UNKNOWN", label, f"refused: {exc}")
        # The real script prints one line: the token, then key=value fields (for example
        # "MERGED pr=301 by=... match=same url=..."), so the token is the first word.
        tokens = [
            words[0]
            for words in (ln.split() for ln in res.stdout.splitlines())
            if words and words[0] in LANDED_TOKENS
        ]
        if tokens:
            return Landed(tokens[-1], label)
        return Landed(
            "UNKNOWN", label, f"the landed check gave no answer (exit {res.returncode})"
        )
    res = _gh(
        runner,
        ["pr", "view", str(pr_number), "--repo", repo_slug, "--json", "state,mergedAt"],
    )
    why = "landed check said UNKNOWN"
    if res.returncode != 0:
        return Landed("UNKNOWN", "gh pr view", f"{why}: gh pr view failed")
    try:
        doc = json.loads(res.stdout)
    except (ValueError, TypeError):
        doc = None
    state = doc.get("state") if isinstance(doc, dict) else None
    if state == "MERGED" and doc.get("mergedAt"):
        return Landed("MERGED", "gh pr view")
    if state in ("OPEN", "CLOSED"):
        return Landed(state, "gh pr view")
    return Landed("UNKNOWN", "gh pr view", f"{why}: unreadable reply")


@dataclass(frozen=True)
class AfterPr:
    relation: str  # same, ancestor, ahead or unknown
    commits_after: int | None
    reason: str = ""


def commits_after_pr(
    runner: Runner, worktree_path: str, head: str | None, pr_head_oid: str
) -> AfterPr:
    """Rule 3 data: is HEAD the pull request's last commit (or an ancestor), and how far ahead."""
    if not head or not pr_head_oid:
        return AfterPr(
            "unknown", None, "HEAD or the pull request's last commit is not known"
        )
    if head == pr_head_oid:
        return AfterPr("same", 0)
    res = runner.run(
        ["git", "merge-base", "--is-ancestor", head, pr_head_oid], cwd=worktree_path
    )
    if res.returncode == 0:
        return AfterPr("ancestor", 0)
    if res.returncode != 1:
        return AfterPr(
            "unknown", None, "the pull request's last commit is not in this clone"
        )
    count = runner.run(
        ["git", "rev-list", "--count", f"{pr_head_oid}..{head}"], cwd=worktree_path
    )
    if count.returncode == 0 and count.stdout.strip().isdigit():
        return AfterPr("ahead", int(count.stdout.strip()))
    return AfterPr("ahead", None, "could not count the commits after the pull request")


@dataclass(frozen=True)
class Issue:
    repo: str
    number: int
    state: str  # OPEN or CLOSED
    sources: tuple[str, ...]


# Only these sources keep a worktree (rule 4); the others are shown but never count.
COUNTED_SOURCES = ("closing reference", "branch name", "folder name")


@dataclass(frozen=True)
class IssueFacts:
    issues: tuple[Issue, ...]
    failures: tuple[str, ...]
    notes: tuple[str, ...] = ()

    @property
    def open_issues(self) -> list[Issue]:
        return [
            i
            for i in self.issues
            if i.state != "CLOSED" and any(s in COUNTED_SOURCES for s in i.sources)
        ]

    @property
    def none_found(self) -> bool:
        return not self.issues and not self.failures


_REF_RE = re.compile(r"(?<![\w/.-])(?:([\w.-]+/[\w.-]+))?#(\d+)\b")
_NAME_NUMBER_RE = re.compile(r"(?<!\d)(\d{2,4})(?!\d)")


def refs_in_text(text: str) -> list[IssueRef]:
    """Every ``#N`` and ``owner/repo#N`` in a text."""
    return [IssueRef(m.group(1), int(m.group(2))) for m in _REF_RE.finditer(text or "")]


def numbers_in_name(name: str) -> list[int]:
    """Numbers of 2 to 4 digits in a branch or folder name."""
    return [int(n) for n in _NAME_NUMBER_RE.findall(name or "")]


def _lookup_issue(runner: Runner, repo: str, number: int) -> tuple[str | None, str]:
    """(state, outcome): outcome is found, missing or failed."""
    res = _gh(runner, ["issue", "view", str(number), "--repo", repo, "--json", "state"])
    if res.returncode != 0:
        return None, "missing" if _not_found(res) else "failed"
    try:
        state = json.loads(res.stdout).get("state")
    except (ValueError, TypeError, AttributeError):
        return None, "failed"
    return (state.upper(), "found") if isinstance(state, str) else (None, "failed")


def _is_pull_request(runner: Runner, repo: str, number: int) -> bool | None:
    res = _gh(runner, ["pr", "view", str(number), "--repo", repo, "--json", "state"])
    if res.returncode == 0:
        return True
    return False if _not_found(res) else None


def collect_issues(
    runner: Runner,
    repo_slug: str,
    pr: PullRequest | None,
    branch: str | None,
    folder: str,
    orca: OrcaWorktree | None = None,
    references: OrcaRead | None = None,
    also: PullRequest | None = None,
) -> IssueFacts:
    """Issues behind a worktree, from every place of rule 4; any failed lookup is recorded.

    ``also`` is a second pull request (the one a closed-pr<N> label names) read like ``pr``."""
    # (reference, source, is it known to be an issue already)
    wanted: list[tuple[IssueRef, str, bool]] = []
    for each in (pr, also):
        if each is None:
            continue
        wanted += [(ref, "closing reference", True) for ref in each.closing]
        wanted += [
            (r, "title or body", False)
            for r in refs_in_text(f"{each.title}\n{each.body}")
        ]
    for number in numbers_in_name(branch or ""):
        wanted.append((IssueRef(None, number), "branch name", False))
    for number in numbers_in_name(os.path.basename(folder.rstrip("/"))):
        wanted.append((IssueRef(None, number), "folder name", False))
    if orca is not None:
        wanted += [(r, "Orca card comment", False) for r in refs_in_text(orca.comment)]
        if orca.linked_issue is not None:
            repo, number = orca.linked_issue
            wanted.append((IssueRef(repo, number), "Orca linked issue", True))
    unread: list[str] = []
    if references is not None and not references.ok:
        # a source that could not be read keeps the worktree, like a failed lookup
        unread.append(f"issue lookup failed: {references.unavailable}")
    if references is not None and references.ok:
        for item in references.items:
            raw = item.raw
            kind, number, url = raw.get("kind"), raw.get("number"), raw.get("url")
            if (
                isinstance(kind, str)
                and "issue" in kind.lower()
                and isinstance(number, int)
                and not isinstance(number, bool)
            ):
                repo = _repo_from_url(url) if isinstance(url, str) else None
                wanted.append((IssueRef(repo, number), "Orca reference", True))

    sources: dict[tuple[str, int], list[str]] = {}
    known: dict[tuple[str, int], bool] = {}
    names: dict[tuple[str, int], str] = {}  # the spelling of the repo seen first
    for ref, source, is_issue in wanted:
        repo = ref.repo or repo_slug
        key = (repo.lower(), ref.number)
        names.setdefault(key, repo)
        sources.setdefault(key, [])
        if source not in sources[key]:
            sources[key].append(source)
        known[key] = known.get(key, False) or is_issue

    issues: list[Issue] = []
    failures: list[str] = list(unread)
    notes: list[str] = []

    def lookup_failed(key: tuple[str, int], label: str, where: list[str]) -> None:
        # a failed lookup of an issue that can never count is a note, shown as UNKNOWN
        if any(s in COUNTED_SOURCES for s in where):
            failures.append(f"issue lookup failed: {label}")
        else:
            notes.append(f"issue lookup failed: {label} (named only in {where[0]})")
            issues.append(Issue(names[key], key[1], "UNKNOWN", tuple(where)))

    for key, where in sources.items():
        repo, number = names[key], key[1]
        label = f"{repo}#{number}"
        if not known[key]:
            is_pr = _is_pull_request(runner, repo, number)
            if is_pr is None:
                lookup_failed(key, label, where)
                continue
            if is_pr:
                continue  # a pull request number is not an issue
        state, outcome = _lookup_issue(runner, repo, number)
        if outcome == "found" and state is not None:
            issues.append(Issue(repo, number, state, tuple(where)))
        elif outcome == "missing" and not known[key]:
            continue  # a number in a name or text that is no issue of that repo
        else:
            lookup_failed(key, label, where)
    return IssueFacts(tuple(issues), tuple(failures), tuple(notes))


# --- the nine rules and the table -----------------------------------------------

SAVE_NOT_NEEDED = "not needed"
SAVE_NEEDED = "needed"
SAVE_VERIFIED = "verified"
SAVE_FAILED_PREFIX = "failed: "
TERMINALS_NOTE = "its Orca terminals will be closed first"

TABLE_COLUMNS = (
    "repo",
    "folder",
    "branch",
    "in_orca",
    "pull_request",
    "issues",
    "idle_days",
    "size",
    "saved_copy",
    "decision",
    "reason",
)


@dataclass
class RuleInputs:
    """Every fact the nine rules read. Built by hand in tests; no process is started to decide."""

    facts: WorktreeFacts
    now: float
    idle_floor_days: int = IDLE_DAYS_DEFAULT
    orca: OrcaWorktree | None = None
    pr_lookup: PrLookup | None = None
    landed: Landed | None = None
    after: AfterPr | None = None
    issues: IssueFacts | None = None
    procs: ProcScan | None = None
    save_state: str = SAVE_NOT_NEEDED
    own_folder: bool = False
    # False when the Orca worktree list could not be read: pinned and terminal facts are unknown
    orca_known: bool = True
    # The --as label, when a person states why the worktree is finished (None: the normal
    # rules). The facts below are read by ``assess`` only when a reason is set.
    reason: str | None = None
    reason_pr: PullRequest | None = (
        None  # pull request N of closed-pr<N> / landed-pr<N>
    )
    reason_pr_failure: str = ""  # why pull request N could not be read ("" when it was)
    local_commits: int | None = None  # commits on no remote ref; None when not read
    local_failure: str = ""  # why the count could not be read
    fetched: bool = False  # the refs were fetched just before the count
    shadow: str = ""  # why rule 9 keeps the worktree ("" when it does not)


# Fixed starts of the two reasons of rule 9.
SHADOW_UNPUSHED = "shadow results not on GitHub"
SHADOW_UNREAD = "shadow results unread, so they may not be on GitHub"


# Fixed start of the keep reason when the local-only commit count could not be read.
LOCAL_UNREAD = "local commit count unread"

# Reasons that come from a fact that could not be read (a lookup failure, exit 69).
UNREAD_PREFIXES = (
    LOCAL_UNREAD,
    SHADOW_UNREAD,
    f".dev: {SHADOW_UNREAD}",
    f".dev: {DEV_UNREADABLE}",
    "origin lookup failed",
    "pull request lookup failed",
    "landed check said UNKNOWN",
    "issue lookup failed",
    "ignored local state: git status could not be read",
    "in use: the process scan failed",
    "in use: the folder or its git folder could not be read",
    "idle time unknown",
    "created time unknown",
    "Orca unavailable",
)


@dataclass(frozen=True)
class Decision:
    decision: str  # removable or kept
    rule: int | None  # the first rule that failed, 1 to 9
    reason: str
    note: str = ""
    saved_copy: str = "none needed"
    unread: bool = False  # the reason is a fact that could not be read, not a verdict


def _plural(n: int, word: str) -> str:
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def _has_dev_files(state: LocalState | None) -> bool:
    return bool(state and (state.untracked_dev or state.ignored_dev))


def _needs_save(facts: WorktreeFacts) -> bool:
    return _has_dev_files(facts.state) or bool(facts.dev.unpushed)


def saved_copy_cell(
    state: LocalState | None, save_state: str, forced: bool = False
) -> str:
    """``forced``: a stated reason makes the save needed even with no .dev file."""
    if not _has_dev_files(state) and not forced:
        return "none needed"
    if save_state == SAVE_VERIFIED:
        return "saved and checked"
    if save_state.startswith(SAVE_FAILED_PREFIX):
        return "failed"
    return "needed"


def _rule1(i: RuleInputs) -> str | None:
    wt, f = i.facts.worktree, i.facts
    if wt.is_main:
        return "main checkout"
    if not f.present:
        # checked before the origin: a missing folder leaves origin unread
        return "folder missing (reported only)"
    if f.origin_unread:
        return f"origin lookup failed: {f.origin_unread}"
    if f.origin is None or not f.origin.is_ours:
        return "not our repo"
    if i.own_folder:
        return "this is where the script runs"
    if wt.locked:
        return "locked"
    if name_guard(wt.path):
        return "on the name guard (infrastructure folder)"
    if (wt.detached or not wt.branch) and i.reason != "detached":
        return "detached HEAD"
    return None


def _rule2_reason(i: RuleInputs, label: str) -> str | None:
    """closed-pr<N> and landed-pr<N>: the label must agree with pull request N."""
    kind, _, digits = label.partition("-pr")
    number = int(digits)
    if i.reason_pr_failure:
        return f"pull request lookup failed: {i.reason_pr_failure}"
    pr = i.reason_pr
    if pr is None:
        return f"pull request #{number} not found (label {label})"
    branch = i.facts.worktree.branch
    if pr.branch != branch:
        return (
            f"pull request #{number} is on branch {pr.branch or '?'}, "
            f"not this worktree's branch (label {label})"
        )
    if pr.state == "OPEN":
        return f"pull request #{number} is open"
    if pr.state != ("CLOSED" if kind == "closed" else "MERGED"):
        what = "merged" if pr.state == "MERGED" else "closed, not merged"
        return f"pull request #{number} is {what}, which contradicts label {label}"
    return None


def _rule2(i: RuleInputs) -> str | None:
    if i.reason:
        return _rule2_reason(i, i.reason) if REASON_PR_RE.fullmatch(i.reason) else None
    lookup = i.pr_lookup
    if lookup is None or not lookup.ok:
        why = lookup.reason if lookup else "not looked up"
        return f"pull request lookup failed: {why}"
    pr = lookup.pr
    if pr is None:
        return "no pull request"
    if pr.state == "OPEN":
        return f"pull request #{pr.number} is open"
    if pr.state != "MERGED":
        return f"pull request #{pr.number} closed, not merged"
    token = i.landed.token if i.landed else "UNKNOWN"
    if token == "MERGED":
        return None
    if token == "OPEN":
        return f"pull request #{pr.number} is open"
    if token == "CLOSED":
        return f"pull request #{pr.number} closed, not merged"
    if token == "NONE":
        return "no pull request"
    return "landed check said UNKNOWN"


def _rule3(i: RuleInputs) -> str | None:
    if i.reason:
        # every commit on no remote ref is bundled by the save, so a count that was read
        # never keeps the worktree; a count that was not read does
        if i.local_commits is None:
            return f"{LOCAL_UNREAD}: {i.local_failure or 'not read'}"
        return None
    after = i.after
    if after is None or after.relation == "unknown":
        return "HEAD is not the pull request's head"
    if after.relation == "ahead":
        if after.commits_after is None:
            return "HEAD is not the pull request's head"
        return f"{_plural(after.commits_after, 'commit')} after the pull request"
    return None


def _rule4(i: RuleInputs) -> str | None:
    found = i.issues
    if found is None:
        return "issue lookup failed"
    if found.failures:
        return (
            found.failures[0]
            if found.failures[0].startswith("issue lookup failed")
            else "issue lookup failed"
        )
    opened = found.open_issues
    if opened:
        return f"issue #{opened[0].number} is open" + (
            f" (and {len(opened) - 1} more)" if len(opened) > 1 else ""
        )
    return None


def _rule5(i: RuleInputs) -> str | None:
    s = i.facts.state
    if s is None:
        return "ignored local state: git status could not be read"
    if i.facts.dev.blocked:  # first: an unread .dev also shows as a changed file
        return f".dev: {i.facts.dev.state}: {i.facts.dev.blocked}"
    if s.changed_tracked and not i.reason:  # under a reason they are saved as patches
        changed = _plural(len(s.changed_tracked), "changed tracked file")
        return f"{changed}; --as <label> saves them as a patch"
    if s.untracked_outside_dev and not i.reason:  # under a reason they are saved too
        return f"{_plural(len(s.untracked_outside_dev), 'untracked file')} outside .dev"
    if s.ignored_unknown:
        shown = ", ".join(s.ignored_unknown[:3])
        more = (
            f" and {len(s.ignored_unknown) - 3} more"
            if len(s.ignored_unknown) > 3
            else ""
        )
        return f"ignored local state: {shown}{more}"
    dev = i.facts.dev
    if _needs_save(i.facts):
        named = "" if dev.state == DEV_PLAIN else f".dev: {dev.state}: "
        if i.save_state.startswith(SAVE_FAILED_PREFIX):
            return (
                f"{named}saved copy failed: {i.save_state[len(SAVE_FAILED_PREFIX) :]}"
            )
        if i.save_state not in (SAVE_NEEDED, SAVE_VERIFIED):
            return f"{named}saved copy failed: no save state for the .dev files"
    return None


def _rule6(i: RuleInputs) -> tuple[str | None, str]:
    """(reason, note). A process inside is tolerated only while Orca terminals are open."""
    f = i.facts
    scan = i.procs
    if scan is None or not scan.ok:
        why = scan.failure if scan else "no scan"
        return f"in use: the process scan failed ({why}), so everything is kept", ""
    inside = processes_inside(scan, f.worktree.path)
    terminals = i.orca is not None and i.orca.live_terminal_count > 0
    if inside and not terminals:
        pid, name = inside[0]
        return f"in use: process {pid} ({name})", ""
    # the fetched .dev submodule is judged by the .dev rules (rule 5), not as a checkout
    own = os.path.join(".dev", ".git") if f.dev.fetched else None
    if any(n != own for n in f.nested_checkouts):
        return "holds another checkout", ""
    if f.operations:
        return "git operation in progress", ""
    if f.git_dir is None or any("could not be read" in x for x in f.failures):
        return "in use: the folder or its git folder could not be read in full", ""
    return None, (TERMINALS_NOTE if terminals else "")


def _rule7(i: RuleInputs) -> str | None:
    idle, age = i.facts.idle_days(i.now), i.facts.age_days(i.now)
    floor = i.idle_floor_days
    if idle is None:
        return f"idle time unknown (needs {floor})"
    if idle < floor:
        return f"idle {int(idle)} days (needs {floor})"
    if age is None:
        return f"created time unknown (needs {floor})"
    if age < floor:
        return f"created {int(age)} days ago (needs {floor})"
    return None


def _rule8(i: RuleInputs) -> str | None:
    if not i.orca_known:
        return "Orca unavailable, so whether it is pinned is unknown"
    if i.orca is not None and i.orca.is_pinned:
        return "pinned in Orca"
    if i.facts.keep_file:
        return "keep file present"
    return None


def _rule9(i: RuleInputs) -> str | None:
    return i.shadow or None


def _development_branch(worktree: str) -> str | None:
    """The development role in ``.github/branch-roles.conf``; "" when the repository names none;
    None when the file is there and cannot be read."""
    path = os.path.join(worktree, ".github", "branch-roles.conf")
    if not os.path.lexists(path):
        return ""
    parser = configparser.ConfigParser(interpolation=None, default_section="")
    try:
        with open(path, encoding="utf-8") as handle:
            parser.read_file(handle)
    except (OSError, ValueError, configparser.Error):
        return None
    value = parser.get("roles", "development", fallback="")
    # a spaced comment and quotes come off
    value = re.split(r"\s[#;]", value)[0].strip().strip('"')
    if value and not _ORIGIN_REF_RE.fullmatch(f"refs/remotes/origin/{value}"):
        return None
    return value


def read_shadow_state(
    runner: Runner, worktree: str, dev: DevState | None = None
) -> str:
    """ "" when every file under ``.dev/decide/shadow/`` has had, under its own name, the same
    content in a commit that the development branch on GitHub reaches (any remote-tracking branch where the repository names no
    development role), or there is no file; else the reason to keep the worktree. Anything that
    could not be read keeps it."""
    if not os.path.lexists(os.path.join(worktree, SHADOW_DIR)):
        return ""
    submodule = dev is not None and dev.declared
    named = ".dev: " if submodule else ""
    if (
        submodule and not dev.fetched
    ):  # plain files that no repository here can vouch for
        return named + SHADOW_UNPUSHED if dev.untracked else ""
    folder = os.path.join(worktree, ".dev") if submodule else worktree
    shadow = SHADOW_IN_DEV if submodule else SHADOW_DIR

    def read(*argv: str) -> str | None:
        res = runner.run(["git", *argv], cwd=folder)
        # a folder git cannot open is only a warning on standard error
        return res.stdout if res.returncode == 0 and not res.stderr.strip() else None

    # every file of the folder: tracked, untracked and ignored alike
    listed = read("ls-files", "-z", "--others", "--cached", "--", shadow)
    if listed is None:
        return named + SHADOW_UNREAD
    names = sorted({n for n in listed.split("\0") if n})
    if not names:
        return ""
    if not all(n.startswith(shadow + "/") for n in names):
        return named + SHADOW_UNREAD  # the folder itself is a link or a file
    if submodule:  # the .dev repository's default branch takes the development role
        head = read("rev-parse", "--abbrev-ref", "origin/HEAD")
        head = (head or "").strip()
        development = head[len("origin/") :] if head.startswith("origin/") else None
        if development == "HEAD":
            development = None
    else:
        development = _development_branch(worktree)
    if development is None:
        return named + SHADOW_UNREAD
    on = f"refs/remotes/origin/{development}" if development else "--remotes"
    history = read("log", *_SHADOW_LOG_HEAD, on, "--", shadow)
    if history is None:
        return named + SHADOW_UNREAD
    fields = iter(history.split("\0"))
    held = (
        set()
    )  # (path, object id): ":<modes> <old id> <new id> <status>", then the path
    for part in fields:
        record = part.lstrip("\n").split(" ")
        if record[0].startswith(":") and len(record) == 5:
            held.add((next(fields, ""), record[3]))
    for name in names:
        found = read("hash-object", "--", name)
        if found is None:
            return named + SHADOW_UNREAD
        if (name, found.strip()) not in held:
            return named + SHADOW_UNPUSHED
    return ""


def decide(i: RuleInputs) -> Decision:
    """The nine rules in order; the first that fails is the reason. Pure: starts no process."""
    forced = bool(i.reason) or bool(i.facts.dev.unpushed)
    cell = saved_copy_cell(i.facts.state, i.save_state, forced=forced)
    note = ""
    for number, rule in enumerate(
        (_rule1, _rule2, _rule3, _rule4, _rule5, _rule6, _rule7, _rule8, _rule9), 1
    ):
        if number == 6:
            reason, note = _rule6(i)
        else:
            reason = rule(i)
        if reason is not None:
            after_unknown = (
                number == 3
                and not i.reason
                and (
                    i.after is None
                    or i.after.relation == "unknown"
                    or i.after.commits_after is None
                )
            )
            unread = reason.startswith(UNREAD_PREFIXES) or after_unknown
            return Decision("kept", number, reason, "", cell, unread)
    if i.reason:
        note = f"as {i.reason}" + (f"; {note}" if note else "")
    return Decision("removable", None, "", note, cell)


def _size_text(size: int | None) -> str:
    if size is None:
        return "?"
    value = float(size)
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return f"{value:.0f} {unit}" if unit == "B" else f"{value:.1f} {unit}"
        value /= 1024
    return f"{size} B"


def table_row(i: RuleInputs, d: Decision, repo_name: str = "") -> dict[str, str]:
    f = i.facts
    pr = i.pr_lookup.pr if i.pr_lookup and i.pr_lookup.ok else None
    skipped = d.rule == 1 and i.pr_lookup is None  # rule 1 stops before any lookup
    if skipped:
        pr_cell = "n/a"
    elif i.pr_lookup is None or not i.pr_lookup.ok:
        pr_cell = "lookup failed"
    else:
        pr_cell = f"#{pr.number} {pr.state}" if pr else "none"
    if i.issues is None:
        issue_cell = "n/a" if skipped else "lookup failed"
    else:
        parts = [f"#{x.number} {x.state}" for x in i.issues.issues]
        parts += ["lookup failed"] * len(i.issues.failures)
        issue_cell = ", ".join(parts) if parts else "none found"
    idle = f.idle_days(i.now)
    reason = d.reason or d.note
    if i.reason and d.reason:  # a removable row already carries the label in its note
        reason = f"{d.reason} (as {i.reason})"
    return {
        "repo": repo_name or os.path.basename(f.worktree.repo_path.rstrip("/")),
        "folder": os.path.basename(f.worktree.path.rstrip("/")),
        "branch": f.worktree.branch or "(detached)",
        "in_orca": "yes" if i.orca is not None else "no",
        "pull_request": pr_cell,
        "issues": issue_cell,
        "idle_days": "?" if idle is None else f"{idle:.1f}",
        "size": _size_text(f.size_bytes),
        "saved_copy": d.saved_copy,
        "decision": d.decision,
        "reason": reason,
    }


def render_json(
    rows: Sequence[Mapping[str, str]],
    commands: Sequence[Mapping[str, Any]] | None = None,
    summary: Mapping[str, Any] | None = None,
) -> str:
    doc: dict[str, Any] = {
        "columns": list(TABLE_COLUMNS),
        "rows": [dict(r) for r in rows],
    }
    if commands is not None:
        doc["commands"] = [dict(c) for c in commands]
    if summary is not None:
        doc["summary"] = dict(summary)
    return json.dumps(doc, indent=2)


def render_markdown(rows: Sequence[Mapping[str, str]]) -> str:
    def cell(value: str) -> str:
        return str(value).replace("|", "/").replace("\n", " ")

    head = "| " + " | ".join(c.replace("_", " ") for c in TABLE_COLUMNS) + " |"
    rule = "|" + "|".join("---" for _ in TABLE_COLUMNS) + "|"
    body = ["| " + " | ".join(cell(r[c]) for c in TABLE_COLUMNS) + " |" for r in rows]
    return "\n".join([head, rule, *body]) + "\n"


# --- the .dev archive step (save before removing) ---------------------------------

EVIDENCE_BRANCH = "main"
PUSH_ATTEMPTS = 3
ARCHIVE_NAME = "ignored.tar.gz"
SAVED_PATHS_NAME = "saved-paths.txt"
MANIFEST_NAME = "MANIFEST.md"
GIT_EMBEDDED = (
    ".git-embedded"  # how a nested ``.git`` folder is named in the evidence repo
)

# Names that look like secrets; matched on the saved path, never on the content.
SECRET_NAME_RE = re.compile(
    r"(^|/)(\.env(\..*)?|\.netrc|id_(rsa|dsa|ecdsa|ed25519)|credentials(\.json)?"
    r"|secrets?(\.(json|ya?ml|env|txt))?|.*\.(pem|key|p12|pfx|keystore))$",
    re.IGNORECASE,
)
# What may stand before a token: no word character, or an escape that ends in one (``\n``,
# ``\x1b``, ``\u000a``, octal) or a terminal code (``ESC[31m``, ``ESC(B``).
_TOKEN_LEADS = (
    rb"![A-Za-z0-9_-]",
    rb"=\\[0efnrtv]",
    rb"=\\[0-7]{3}",
    rb"=\\x[0-9A-Fa-f]{2}",
    rb"=\\u[0-9A-Fa-f]{4}",
    rb"=\\U[0-9A-Fa-f]{8}",
    rb"=[0-9][ABCDGHJKhlm]",
    # A code with no digit needs its escape, raw or written out: ``[m`` alone is text.
    rb"=\x1b\[[ABCDGHJKhlm]",
    rb"=\\e\[[ABCDGHJKhlm]",
    rb"=\\033\[[ABCDGHJKhlm]",
    rb"=\\x1[Bb]\[[ABCDGHJKhlm]",
    rb"=\\u001[Bb]\[[ABCDGHJKhlm]",
    rb"=\x1b[0-9A-Za-z]",
    rb"=\x1b[()][0-9A-Z]",
)


def _token_start(prefix: bytes) -> bytes:
    """``prefix`` where a token may begin; the literal comes first, which is fast."""
    leads = b"|".join(rb"(?<" + lead + prefix + rb")" for lead in _TOKEN_LEADS)
    return prefix + rb"(?:" + leads + rb")"


# Token-shaped content. Only the file name is ever reported, never the matched text.
SECRET_CONTENT_RES = tuple(
    re.compile(p)
    for p in (
        _token_start(rb"gh") + rb"[pousr]_[A-Za-z0-9]{20,}",
        _token_start(rb"github_pat_") + rb"[A-Za-z0-9_]{20,}",
        _token_start(rb"sk-") + rb"(?:ant-)?[A-Za-z0-9_-]{20,}",
        _token_start(rb"AKIA") + rb"[0-9A-Z]{16}",
        rb"xox[abprs]-[A-Za-z0-9-]{10,}",
        rb"AIza[0-9A-Za-z_-]{35}",
        rb"-----BEGIN [A-Z ]*PRIVATE KEY-----",
        rb"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}",
    )
)
_AUTH_FAILURE_WORDS = (
    "could not read username",
    "authentication failed",
    "terminal prompts disabled",
    "invalid username or password",
    "no credentials",
)


@dataclass(frozen=True)
class ArchiveResult:
    ok: bool
    reason: str = ""  # begins "saved copy failed" when ok is false
    folder: str = (
        ""  # relative to the evidence clone; empty when there was nothing to save
    )
    files: int = 0
    saved_paths: frozenset[str] = (
        frozenset()
    )  # worktree-relative; what Task 11 registers
    verified: str = ""  # the VERIFIED line
    # SHA-256 of each saved path as it was when saved; the removal re-checks them
    digests: Mapping[str, str] = field(default_factory=dict)
    scratch: str = ""  # a partial folder left behind by a failed save, named in the log
    # a save under a reason (Task 9 reads these): SHA-256 of each non-empty patch by file
    # name, of the bundle file (empty when none), the union of the changed paths, and the
    # identities the folder was filed under
    patch_digests: Mapping[str, str] = field(default_factory=dict)
    bundle_digest: str = ""
    tracked_paths: tuple[str, ...] = ()
    tip: str = ""
    objects_digest: str = ""
    # worktree-relative files left out of the save (over the limit, skipped or not saved),
    # each a regular file or a symlink that passed dropped_path_ok. The save never reads or
    # scans them; check_left_out_records reads them afterwards, to see whether a committed
    # record names one by SHA-256
    dropped: frozenset[str] = frozenset()
    # files left out of the save that failed dropped_path_ok: never cleared, so the removal
    # keeps the worktree and names them
    left_in_place: frozenset[str] = frozenset()


def _fail(why: str, scratch: str = "") -> ArchiveResult:
    return ArchiveResult(False, f"saved copy failed: {why}", scratch=scratch)


def _sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def digest_of(path: str) -> str:
    """SHA-256 of the link target text for a symlink (never followed), else of the bytes.

    Each digest is made over a type prefix (``symlink\\0`` or ``file\\0``) and then the
    content, so a regular file never has the digest of a link, whatever its bytes are."""
    if os.path.islink(path):
        return _link_digest(os.fsencode(os.readlink(path)))
    digest = hashlib.sha256(b"file\0")
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def _link_digest(target: bytes) -> str:
    return hashlib.sha256(b"symlink\0" + target).hexdigest()


def _bytes_have_secret(data: bytes) -> bool:
    return any(rx.search(data) for rx in SECRET_CONTENT_RES)


# urls defaults to False: first_secret must stay token-only for the notes it scans.
def file_has_secret(path: str, *, urls: bool = False) -> bool:
    """True when the file holds token-shaped content (and, with ``urls``, a URL password).

    The match itself is never kept. A symlink is read by its link text only (it is never
    opened); a directory (a submodule pointer, a nested folder) and any other non-regular
    entry has no raw bytes to scan. A regular file goes through ``_scan_stream``.
    """
    if stat.S_ISLNK(os.lstat(path).st_mode):
        text = os.fsencode(os.readlink(path))
        return _bytes_have_secret(text) or (
            urls and _URL_CREDENTIAL_BYTES_RE.search(text) is not None
        )
    return _scan_stream(path, urls=urls)


def first_secret(
    worktree: str, rels: Sequence[str], *, urls: bool = False
) -> str | None:
    """The first saved path whose name or content looks like a secret, else None.

    With ``urls`` a URL that carries a password counts too (archive passes it for files
    outside .dev and .superclaude).
    """
    for rel in rels:
        # shortcut: saved .dev and .superclaude files get name and token checks only, no URL-password check, so a real password pasted into a note is copied to the evidence repo; pass urls=True for them too once the follow-up chooses between refusing, warning and a per-note allow marker.
        if SECRET_NAME_RE.search(rel) or file_has_secret(
            os.path.join(worktree, rel), urls=urls
        ):
            return rel
    return None


# scheme://user:password@host.example, the password being any non-empty text. Every part is bounded.
_URL_CREDENTIAL_PATTERN = (
    r"[A-Za-z][A-Za-z0-9+.-]{0,30}://[^/\s:@]{1,256}:[^/\s@]{1,256}@"
)
_URL_CREDENTIAL_RE = re.compile(_URL_CREDENTIAL_PATTERN)
_URL_CREDENTIAL_BYTES_RE = re.compile(_URL_CREDENTIAL_PATTERN.encode("ascii"))
# A documentation host (RFC 2606 and RFC 6761 names, loopback), its optional port, a
# character that ends the host, and no second "@" before the address part ends. A name may
# have up to 126 labels before its last one; a longer name is not exempt (the DNS limit is
# 253 characters, so this bound is a cap on the repeat, not an exact DNS length check).
_DOC_HOST_EXEMPTION = (
    r"(?!(?:localhost|127\.0\.0\.1|\[::1\]"
    r"|(?:[a-z0-9-]{1,63}\.){0,125}[a-z0-9-]{1,63}\.(?:example|invalid|test|localhost)"
    r"|(?:[a-z0-9-]{1,63}\.){0,125}example\.(?:com|net|org))"
    r"(?::\d{1,5})?(?![A-Za-z0-9._~%@:\\-])[^@/?#\s]{0,256}(?:[/?#\s]|$))"
)
# shortcut: a real password on a documentation host is saved when it sits on a context
# line, a removed line, a header tail or the HEAD side of a binary; narrow the host list
# if such a host ever carries real credentials. A documentation name with more than 126
# labels before the last one is not exempt, so it is refused (a false refusal).
_URL_CONTEXT_BYTES_RE = re.compile(
    (_URL_CREDENTIAL_PATTERN + _DOC_HOST_EXEMPTION).encode("ascii"), re.IGNORECASE
)
# A hunk-header tail cut by git inside URL userinfo (no "@" left to bound the host).
_URL_CUT_TAIL_RE = re.compile(
    rb"[A-Za-z][A-Za-z0-9+.-]{0,30}://[^/\s:@]{1,256}:[^/\s@]{1,256}\Z"
)
# shortcut: the length at which git cuts a hunk-header tail, measured on the git in use
# (test_git_cuts_a_hunk_header_tail_at_the_known_length); a git that cuts elsewhere
# leaves a cut password unrefused, and that test fails first.
_HUNK_TAIL_CUT = 80


def url_credential(text: str) -> bool:
    """True when the text holds a URL whose userinfo carries a password."""
    return _URL_CREDENTIAL_RE.search(text) is not None


# urls defaults to True: _scan_git_folder needs the URL checks.
def _scan_stream(path: str, *, urls: bool = True) -> bool:
    """True when a regular file holds a token shape (and, with ``urls``, a URL password).

    Read in 1 MiB blocks with a tail kept between them, so a match split across two blocks
    is still found. A file that is not regular (lstat) is never opened and gives False.
    """
    if not stat.S_ISREG(os.lstat(path).st_mode):
        return False
    keep = 1024  # shortcut: a JWT whose segments together run past 1 KiB, or a "-----BEGIN ... PRIVATE KEY-----" header longer than 1 KiB, split across a 1 MiB block edge is missed; bound those patterns or keep a longer tail if such tokens appear.
    tail = b""
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            data = tail + block
            if _bytes_have_secret(data) or (
                urls and _URL_CREDENTIAL_BYTES_RE.search(data)
            ):
                return True
            tail = data[-keep:]
    return False


def stored_name(rel: str) -> str:
    """The name a saved path has in the evidence repo: a ``.git`` folder cannot be held
    there, so every path part named ``.git`` is stored as ``.git-embedded``."""
    return "/".join(GIT_EMBEDDED if part == ".git" else part for part in rel.split("/"))


def _inside_top(path: str, top: str) -> bool:
    return path == top or path.startswith(top + os.sep)


def check_save_paths(worktree: str, rels: Sequence[str]) -> str | None:
    """Why a path cannot be saved safely (None when all can).

    A regular file is saved, and so is a symlink (the link itself is stored and is never
    followed) and a folder that holds its own ``.git`` (see ``expand_nested``). A device,
    socket or pipe, or any other folder, is refused.
    """
    top = os.path.realpath(worktree)
    for rel in rels:
        parts = PurePosixPath(rel).parts
        if (
            not rel
            or "\n" in rel
            or "\0" in rel
            or rel.startswith("/")
            or ".." in parts
        ):
            return f"unusable file name {rel!r}"
        full = os.path.join(worktree, rel)
        if os.path.islink(full):
            # only the place the link sits in must be inside; its target is never read
            if not _inside_top(os.path.realpath(os.path.dirname(full)), top):
                return f"{rel} is outside the worktree"
            continue
        if os.path.isdir(full) and os.path.lexists(os.path.join(full, ".git")):
            if not _inside_top(os.path.realpath(full), top):
                return f"{rel} is outside the worktree"
            continue
        if not os.path.isfile(full):
            return f"{rel} is not a regular file"
        if not os.path.realpath(full).startswith(top + os.sep):
            return f"{rel} is outside the worktree"
    return None


def _raise(exc: OSError) -> None:
    raise exc


def expand_nested(
    worktree: str, rels: Sequence[str], own: str = ""
) -> tuple[list[str], list[str]]:
    """List every nested git folder among ``rels`` file by file.

    Returns (the paths with each nested folder replaced by the files and symlinks under
    it, the real paths of every folder that holds its own ``.git``). Nothing is followed:
    a symlink is listed as itself. A path that is not a nested folder is kept as it is.
    """
    out: list[str] = []
    nested: list[str] = []
    for rel in rels:
        base = rel.rstrip("/")
        full = os.path.join(worktree, base)
        if (
            os.path.islink(full)
            or not os.path.isdir(full)
            or not os.path.lexists(os.path.join(full, ".git"))
        ):
            out.append(rel)
            # a path git listed on its own may still sit inside a nested git folder
            for parent in PurePosixPath(base).parents:
                if str(parent) not in (".", own) and os.path.lexists(
                    os.path.join(worktree, str(parent), ".git")
                ):
                    nested.append(os.path.realpath(os.path.join(worktree, str(parent))))
            continue
        for dirpath, dirs, names in os.walk(full, onerror=_raise):
            here = os.path.relpath(dirpath, worktree).replace(os.sep, "/")
            if os.path.lexists(os.path.join(dirpath, ".git")):
                nested.append(os.path.realpath(dirpath))
            out.extend(f"{here}/{n}" for n in sorted(names))
            for d in sorted(dirs):
                if os.path.islink(os.path.join(dirpath, d)):
                    out.append(f"{here}/{d}")
    return out, sorted(set(nested))


# --- the save limit (issue 1342, item 6): pure helpers, no file reads except lstat ------

_NOT_SAVED_PATH_RE = re.compile(r"\.dev/issues/[0-9]+/([^/]+)")
# Reports, results and summaries rank first when they are small.
_SUMMARY_SUFFIXES = (".md", ".txt", ".json", ".yaml", ".patch")
_SUMMARY_MAX_BYTES = 1024 * 1024
# Only paths under these folders may be dropped by the limit; anything else is always kept.
_DROPPABLE_TOPS = (".dev", ".superclaude")


def not_saved_name(path: str) -> bool:
    """True for ``.dev/issues/<digits>/<name>`` where the name matches NOT_SAVED_NAME_GLOBS."""
    m = _NOT_SAVED_PATH_RE.fullmatch(path)
    return m is not None and any(
        fnmatch.fnmatchcase(m.group(1), g) for g in NOT_SAVED_NAME_GLOBS
    )


def normalize_skips(values: Sequence[str]) -> list[str]:
    """Canonical posix form of each ``--skip`` value; ValueError (naming it) for a bad one."""
    out: list[str] = []
    for value in values:
        canon = PurePosixPath(value).as_posix().rstrip("/") if value else ""
        if (
            canon in ("", ".")
            or value.startswith("/")
            or ".." in PurePosixPath(value).parts
            or "\\" in value
            or "\0" in value
            or "\n" in value
        ):
            raise ValueError(f"unusable --skip value {value!r}")
        out.append(canon)
    return out


def skip_matches(path: str, skips: Sequence[str]) -> bool:
    """True when ``path`` is a skip or lies under one (whole path components only)."""
    return any(path == s or path.startswith(s + "/") for s in skips)


@dataclass(frozen=True)
class SaveUnit:
    """One thing the limit keeps or drops whole: a file, a nested git folder, or one spool
    owner folder.

    ``files`` is its weight (a nested git folder counts every file under it, its ``.git``
    files included; a spool owner folder counts 1) and ``size`` the sum of the lstat sizes.
    """

    path: str
    files: int = 1
    size: int = 0
    nested: bool = False


class SplitResult(NamedTuple):
    """The units kept, the units dropped, and ``overflow``: the file count of the units that
    can never be dropped when they alone exceed the limit (0 otherwise)."""

    kept: list[SaveUnit]
    dropped: list[SaveUnit]
    overflow: int = 0


def _rank(unit: SaveUnit) -> tuple[int, int, int, str]:
    summary = (
        not unit.nested
        and PurePosixPath(unit.path).suffix.lower() in _SUMMARY_SUFFIXES
        and unit.size < _SUMMARY_MAX_BYTES
    )
    return (
        0 if summary else 1,
        len(PurePosixPath(unit.path).parts),
        unit.size,
        unit.path,
    )


def _droppable(path: str) -> bool:
    """True when the limit may leave ``path`` out of the save."""
    return PurePosixPath(path).parts[0] in _DROPPABLE_TOPS and not path.startswith(
        SPOOL_PREFIX
    )


def split_for_limit(units: Sequence[SaveUnit], limit: int) -> SplitResult:
    """Keep at most ``limit`` files, critical evidence and summaries first.

    Order: class (small summaries first), shallower, smaller, name; a unit that does not fit
    is dropped whole and the next one is tried. Units outside ``.dev`` and ``.superclaude``,
    and units under ``.dev/evidence/``, are always kept and use up the limit first; if they
    alone exceed it nothing is dropped and ``overflow`` says how many files they count. A
    pure function of its arguments.
    """
    fixed: list[SaveUnit] = []
    free: list[SaveUnit] = []
    for u in units:
        (free if _droppable(u.path) else fixed).append(u)
    used = sum(u.files for u in fixed)
    if used > limit:
        return SplitResult(sorted(units, key=lambda u: u.path), [], used)
    kept, dropped = list(fixed), []
    for u in sorted(free, key=_rank):
        if used + u.files <= limit:
            kept.append(u)
            used += u.files
        else:
            dropped.append(u)
    return SplitResult(
        sorted(kept, key=lambda u: u.path), sorted(dropped, key=lambda u: u.path)
    )


def dropped_path_ok(worktree: str, rel: str) -> bool:
    """True when ``rel`` may be registered for ``git clean``: a regular file or a symlink.

    Same lexical checks as ``check_save_paths``, the real path of a regular file must be
    inside the worktree, and so must the folder a symlink sits in and the target it names
    (fail closed). A fifo, socket, device, plain folder or vanished path is not ok.
    """
    if (
        not rel
        or "\n" in rel
        or "\0" in rel
        or rel.startswith("/")
        or ".." in PurePosixPath(rel).parts
    ):
        return False
    full = os.path.join(worktree, rel)
    top = os.path.realpath(worktree)
    try:
        mode = os.lstat(full).st_mode
    except OSError:
        return False
    if stat.S_ISLNK(mode):
        return _inside_top(
            os.path.realpath(os.path.dirname(full)), top
        ) and _inside_top(os.path.realpath(full), top)
    return stat.S_ISREG(mode) and os.path.realpath(full).startswith(top + os.sep)


# Checksums per search of the committed records (each goes in lower and in upper case).
RECORD_GREP_BATCH = RECORD_GREP_MAX_VALUES // 2


@dataclass(frozen=True)
class RecordCheck:
    """What ``check_left_out_records`` found.

    ``named``: (left-out path, ``<ref>:<record path>``) for each file a committed record
    names, one record per file. ``unread``: left-out paths that could not be read or that
    changed while they were read. ``problem``: why the records could not be searched, or "".
    ``seen``: (size, modification time in ns, inode) of each left-out path when it was
    checked, for the comparison the removal makes before it clears anything.
    """

    named: tuple[tuple[str, str], ...] = ()
    unread: tuple[str, ...] = ()
    problem: str = ""
    seen: Mapping[str, tuple[int, int, int]] = field(default_factory=dict)

    @property
    def clear(self) -> bool:
        """True when nothing stands in the way of deleting the left-out files."""
        return not (self.named or self.unread or self.problem)


def _lstat_signature(path: str) -> tuple[int, tuple[int, int, int]]:
    """(mode, (size, modification time in ns, inode)) of ``path`` itself, never of a target."""
    st = os.lstat(path)
    return st.st_mode, (st.st_size, st.st_mtime_ns, st.st_ino)


def _record_digests(path: str) -> tuple[str, str]:
    """(plain SHA-256 of the bytes, the ``digest_of`` value) of a regular file, in one read.

    The file is opened without following a link and must still be a regular file."""
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as handle:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise OSError(f"not a regular file: {path}")
        plain, typed = hashlib.sha256(), hashlib.sha256(b"file\0")
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            plain.update(block)
            typed.update(block)
    return plain.hexdigest(), typed.hexdigest()


def check_left_out_records(
    runner: Runner,
    worktree: str,
    left_out: Iterable[str],
    saved_digests: Mapping[str, str],
) -> RecordCheck:
    """Find the left-out files that a committed record under ``.dev/tasks`` names by SHA-256.

    A record is a tracked file under ``.dev/tasks`` in the worktree's ``HEAD`` and, when
    ``.github/branch-roles.conf`` names a development role, in that branch of origin as it
    was last fetched (no fetch is made here). A file is named when its plain SHA-256, in
    lower or in upper case, is written in a record. Never a match: an empty file, a symlink
    (its target is a file of its own), and a file whose bytes equal a file the save kept
    (``saved_digests`` holds the ``digest_of`` values of the kept files).

    Fail closed: a file that cannot be read, or that changes while it is read, is in
    ``unread``; a role file that cannot be read, a missing branch, a failed or refused
    search and an answer that cannot be parsed give a ``problem``.

    Cost: each non-empty regular left-out file is read once, and one ``git grep`` runs per
    ``RECORD_GREP_BATCH`` (1000) checksums. Measured in the IronClaude checkout (637 MB of
    records, two branches): 4.6 s for 150 checksums and 6.1 s for 1000. With no such file
    left out nothing is read and no process starts.
    """
    seen: dict[str, tuple[int, int, int]] = {}
    unread: list[str] = []
    sums: dict[str, list[str]] = {}  # plain checksum -> the left-out paths that have it
    kept = set(saved_digests.values())
    for rel in sorted(left_out):
        full = os.path.join(worktree, rel)
        try:
            mode, before = _lstat_signature(full)
        except OSError:
            unread.append(rel)
            continue
        seen[rel] = before
        if not stat.S_ISREG(mode) or before[0] == 0:
            continue
        try:
            plain, typed = _record_digests(full)
            after = _lstat_signature(full)[1]
        except OSError:
            unread.append(rel)
            continue
        if after != before:
            unread.append(rel)
        elif typed not in kept:
            sums.setdefault(plain, []).append(rel)
    if unread or not sums:
        return RecordCheck(unread=tuple(unread), seen=seen)

    def stop(why: str) -> RecordCheck:
        return RecordCheck(problem=why, seen=seen)

    development = _development_branch(worktree)
    if development is None:
        return stop(
            "the development role in .github/branch-roles.conf could not be read"
        )
    refs = ["HEAD"] + ([f"refs/remotes/origin/{development}"] if development else [])
    argv = ["git", "grep", *_RECORD_GREP_HEAD, *refs[1:], *_RECORD_GREP_END]
    runner.register_worktree(worktree)
    wanted = sorted(sums)
    found: dict[str, str] = {}
    for at in range(0, len(wanted), RECORD_GREP_BATCH):
        batch = wanted[at : at + RECORD_GREP_BATCH]
        line = "|".join(v for s in batch for v in (s, s.upper())) + "\n"
        try:
            res = runner.run(
                argv, cwd=worktree, stdin=line.encode("ascii"), binary=True
            )
        except RefusedCommand as exc:
            return stop(
                f"the search of the committed records was refused ({type(exc).__name__})"
            )
        out = res.stdout_bytes or b""
        if res.returncode == 1 and not out and not res.stderr.strip():
            continue  # no record names a file of this batch
        if res.returncode != 0 or res.stderr.strip():
            return stop(
                "the search of the committed records failed: "
                + _refusal_text(res.stderr)
            )
        # each match: <ref>:<record path> NUL <checksum> newline
        asked = set(batch)
        for row in out.removesuffix(b"\n").split(b"\n"):
            name, sep, value = row.rpartition(b"\0")
            record = os.fsdecode(name)
            checksum = value.decode("ascii", "replace").lower()
            if (
                not sep
                or not out.endswith(b"\n")
                or checksum not in asked
                or not any(record.startswith(f"{r}:{RECORDS_DIR}/") for r in refs)
            ):
                return stop(
                    "the search of the committed records gave an answer that could "
                    "not be read"
                )
            found.setdefault(checksum, record)
    named = sorted((rel, found[s]) for s in found for rel in sums[s])
    return RecordCheck(named=tuple(named), seen=seen)


def _display(folder: str, worktree: str | None) -> str:
    if worktree is None:
        return folder
    return os.path.relpath(folder, os.path.realpath(worktree)).replace(os.sep, "/")


def _batch_objects(data: bytes) -> Iterator[tuple[str, bytes, int, int]]:
    """Frame the output of ``git cat-file --batch`` or ``--batch-all-objects --batch``.

    Yields (object id, object type, start, stop) per record, ``data[start:stop]`` being the
    object's bytes. Raises ValueError where the output cannot be read as a list of objects
    (a header that is not three parts with a numeric size, or an object not followed by a
    newline).
    """
    pos, size_all = 0, len(data)
    while pos < size_all:
        end = data.find(b"\n", pos)
        head = data[pos:end].split(b" ") if end >= 0 else []
        if len(head) != 3 or not head[2].isdigit():
            raise ValueError("an object header could not be read")
        start = end + 1
        stop = start + int(head[2])
        if stop >= size_all or data[stop] != 10:  # an object is followed by a newline
            raise ValueError("an object is not followed by a newline")
        yield head[0].decode("ascii", "replace"), head[1], start, stop
        pos = stop + 1


def _git_object_hit(data: bytes) -> tuple[str | None, bool, set[str]]:
    """Scan the output of ``git cat-file --batch-all-objects --batch``.

    Returns (the id of the first object with token-shaped bytes, whether the output could
    be read as a list of objects, the ids of the objects read). The matched text is never
    kept.
    """
    ids: set[str] = set()
    try:
        for oid, _type, start, stop in _batch_objects(data):
            ids.add(oid)
            if any(
                rx.search(data, start, stop)
                for rx in (*SECRET_CONTENT_RES, _URL_CREDENTIAL_BYTES_RE)
            ):
                return oid, True, ids
    except ValueError:
        return None, False, ids
    return None, True, ids


_LOOSE_OBJECT_RE = re.compile(r"^objects/([0-9a-f]{2})/([0-9a-f]{38}|[0-9a-f]{62})$")
_PACK_RE = re.compile(r"^objects/pack/(pack-[0-9a-f]+)\.pack$")


def _looks_like_git_data(path: str) -> bool:
    """True when the first bytes are a zlib header (a loose object) or ``PACK``."""
    with open(path, "rb") as handle:
        head = handle.read(4)
    if head == b"PACK":
        return True
    return (
        len(head) >= 2 and head[0] & 0x0F == 8 and ((head[0] << 8) | head[1]) % 31 == 0
    )


def _unread_git_data(gitdir: str, rel: str, ids: set[str]) -> bool:
    """True when a file under ``objects/`` holds compressed git data that git did not read.

    Only a loose object whose id ``cat-file`` listed, or a pack whose ``.idx`` is a regular
    file next to it, is read. This only ever refuses; it never lets a file skip a scan.
    shortcut: a valid pack that has its .idx could hide extra bytes the index never points
    to (closing that needs git verify-pack, which is not an allowed command), and a stray
    file compressed with gzip or another non-git format is scanned only as raw bytes, the
    same limit every top-level saved file already has. A loose file named by the id of an
    object cat-file listed is taken as that object without decoding it, so a hand-made file
    holding other bytes under that id is not scanned as git data (item 7 of issue 1168,
    accepted: it must be made on purpose).
    """
    if not _looks_like_git_data(os.path.join(gitdir, rel.replace("/", os.sep))):
        return False
    loose = _LOOSE_OBJECT_RE.match(rel)
    if loose and loose.group(1) + loose.group(2) in ids:
        return False
    pack = _PACK_RE.match(rel)
    if pack:
        idx = os.path.join(gitdir, "objects", "pack", pack.group(1) + ".idx")
        try:
            return not stat.S_ISREG(os.lstat(idx).st_mode)
        except FileNotFoundError:
            return True
    return True


def _secret_name_part(name: str) -> str | None:
    """The first part of a path that looks like a secret name, or None.

    The path is split on ``/`` and on a line break, so a reason that names the part is a
    single line. Every path the whole-path rule (``SECRET_NAME_RE``) refuses also has such a
    part; directory names are checked too, as ``rev-list --objects`` prints them.
    """
    for part in re.split(r"[/\n]", name):
        if part and SECRET_NAME_RE.search(part):
            return part
    return None


def _secret_tree_entry(data: bytes) -> str | None:
    """The first secret-named part of an entry of any tree object in ``cat-file`` output.

    ``data`` is the output of ``git cat-file --batch-all-objects --batch``. A tree body is
    ``mode SP name NUL id`` repeated; the id is 20 bytes (40 hex digits in the record
    header) or 32 bytes (64). Every entry is checked, directories and gitlinks included.
    Raises ValueError for a tree that cannot be read as that grammar (fail closed).
    """
    widths = {40: 20, 64: 32}
    for oid, kind, start, stop in _batch_objects(data):
        if kind != b"tree":
            continue
        width = widths.get(len(oid))
        if width is None:
            raise ValueError("a tree object has an id of an unknown width")
        pos = start
        while pos < stop:
            space = data.find(b" ", pos, stop)
            if space < 0:
                raise ValueError("a tree entry has no mode")
            mode = data[pos:space]
            if not 1 <= len(mode) <= 6 or any(c not in b"01234567" for c in mode):
                raise ValueError("a tree entry has a bad mode")
            nul = data.find(b"\0", space + 1, stop)
            if nul < 0:
                raise ValueError("a tree entry has no name end")
            entry = data[space + 1 : nul]
            if not entry or b"/" in entry:
                raise ValueError("a tree entry has a bad name")
            if nul + 1 + width > stop:
                raise ValueError("a tree entry has a truncated id")
            part = _secret_name_part(os.fsdecode(entry))
            if part:
                return part
            pos = nul + 1 + width
    return None


def scan_nested_repos(
    runner: Runner, folders: Sequence[str], worktree: str | None = None
) -> str | None:
    """Why the nested git folders cannot be saved safely (None when all can).

    Reads every object of each store (reachable or not), the path names in its history,
    and then every file of its ``.git``, ``objects/`` included, byte for byte. A reason
    names the folder, file or path only and never holds the matched text. Writes nothing.
    """
    runner.register_nested(folders)
    for folder in folders:
        name = _display(folder, worktree)
        gitdir = os.path.join(folder, ".git")
        if os.path.islink(gitdir) or not os.path.isdir(gitdir):
            return f"{name} has a .git that is not a folder of its own"
        if any(
            os.path.lexists(os.path.join(gitdir, sub))
            for sub in (
                "modules",
                "worktrees",
                os.path.join("objects", "info", "alternates"),
            )
        ):
            return f"{name} does not keep all its objects in its own .git"
        try:
            objects = runner.run(
                ["git", "cat-file", "--batch-all-objects", "--batch"],
                cwd=folder,
                binary=True,
            )
            listing = runner.run(
                [
                    "git",
                    "rev-list",
                    "--objects",
                    "--all",
                    "--reflog",
                    "--indexed-objects",
                ],
                cwd=folder,
                binary=True,
            )
            history = runner.run(
                ["git", "log", *_NESTED_PATHS_TAIL], cwd=folder, binary=True
            )
            index = runner.run(
                ["git", "ls-files", "-z", "--cached"], cwd=folder, binary=True
            )
        except RefusedCommand:
            return f"{name} could not be scanned (its git output is too large)"
        if (
            objects.returncode != 0
            or listing.returncode != 0
            or history.returncode != 0
            or index.returncode != 0
        ):
            return f"{name} could not be scanned (git failed)"
        oid, readable, ids = _git_object_hit(objects.stdout_bytes or b"")
        if not readable:
            return f"{name} could not be scanned (its object list could not be read)"
        if oid:
            return f"possible secret in a git object of {name} ({oid})"
        for line in (
            (listing.stdout_bytes or b"").decode("utf-8", "replace").split("\n")
        ):
            _oid, _, path = line.partition(" ")
            if path and SECRET_NAME_RE.search(path):
                return f"possible secret in {name}: a secret-named path in its history ({path})"
        for raw in (history.stdout_bytes or b"").split(b"\0"):
            path = os.fsdecode(raw)
            if path and SECRET_NAME_RE.search(path):
                return f"possible secret in {name}: a secret-named path in its history ({path})"
        try:  # every tree entry, reachable or not: the objects are copied with the folder
            part = _secret_tree_entry(objects.stdout_bytes or b"")
        except ValueError:
            return f"{name} could not be scanned (a tree object could not be read)"
        if part:
            return f"possible secret in {name}: a secret-named path in its history ({part})"
        for raw in (index.stdout_bytes or b"").split(b"\0"):  # -z: names verbatim
            part = _secret_name_part(os.fsdecode(raw)) if raw else None
            if part:
                return f"possible secret in {name}: a secret-named path in its index ({part})"
        problem = _scan_git_folder(gitdir, name, ids)
        if problem:
            return problem
    return None


def _scan_git_folder(gitdir: str, name: str, ids: set[str]) -> str | None:
    """Walk the whole ``.git`` (nothing is pruned) and scan every file's bytes."""
    try:
        for dirpath, dirs, names in os.walk(gitdir, onerror=_raise):
            here = os.path.relpath(dirpath, gitdir).replace(os.sep, "/")
            here = "" if here == "." else here + "/"
            for entry in [*sorted(dirs), *sorted(names)]:
                rel = here + entry
                full = os.path.join(dirpath, entry)
                in_objects = rel == "objects" or rel.startswith("objects/")
                mode = os.lstat(full).st_mode
                if stat.S_ISDIR(mode):
                    continue
                if stat.S_ISLNK(mode):
                    if in_objects:
                        return f"{name} has a link or special file in .git/objects"
                    text = os.fsencode(os.readlink(full))
                    if (
                        SECRET_NAME_RE.search(rel)
                        or _bytes_have_secret(text)
                        or _URL_CREDENTIAL_BYTES_RE.search(text)
                    ):
                        return f"possible secret in {name}/.git/{rel}"
                    continue
                if not stat.S_ISREG(mode):
                    if in_objects:
                        return f"{name} has a link or special file in .git/objects"
                    return f"{name} has a special file in .git ({rel})"
                if SECRET_NAME_RE.search(rel) or _scan_stream(full):
                    return f"possible secret in {name}/.git/{rel}"
                if in_objects and _unread_git_data(gitdir, rel, ids):
                    return f"{name} has git data in .git/objects that git did not read"
    except OSError as exc:
        return f"{name} could not be scanned ({type(exc).__name__})"
    return None


class _PartWriter:
    """A write-only stream that rolls over to a new part file every ``limit`` bytes.

    The parts are named ``<name>.part-001``, ``<name>.part-002`` and so on."""

    def __init__(self, folder: str, limit: int, name: str) -> None:
        self.folder, self.limit, self.name = folder, limit, name
        self.parts: list[str] = []
        self._handle: Any = None
        self._room = 0

    def write(self, data: bytes) -> int:
        view = memoryview(data)
        while len(view):
            if self._handle is None or self._room == 0:
                if self._handle is not None:
                    self._handle.close()
                path = os.path.join(
                    self.folder, f"{self.name}.part-{len(self.parts) + 1:03d}"
                )
                self.parts.append(path)
                self._handle, self._room = open(path, "xb"), self.limit
            chunk = view[: self._room]
            self._handle.write(chunk)
            self._room -= len(chunk)
            view = view[len(chunk) :]
        return len(data)

    def flush(self) -> None:
        if self._handle is not None:
            self._handle.flush()

    def close(self) -> None:
        if self._handle is not None:
            self._handle.close()
            self._handle = None


class _ChainReader:
    """Reads several part files back as one byte stream."""

    def __init__(self, parts: Sequence[str]) -> None:
        self._parts, self._handle = list(parts), None

    def read(self, size: int = -1) -> bytes:
        out = b""
        while size < 0 or len(out) < size:
            if self._handle is None:
                if not self._parts:
                    break
                self._handle = open(self._parts.pop(0), "rb")
            block = self._handle.read(-1 if size < 0 else size - len(out))
            if not block:
                self._handle.close()
                self._handle = None
                continue
            out += block
        return out


def archive_parts(folder: str, name: str = ARCHIVE_NAME) -> list[str]:
    """The files of one saved item of a folder, in joining order (one file, or numbered parts)."""
    single = os.path.join(folder, name)
    if os.path.isfile(single):
        return [single]
    return sorted(
        os.path.join(folder, n)
        for n in os.listdir(folder)
        if n.startswith(f"{name}.part-")
    )


def archive_members(parts: Sequence[str]) -> Iterator[tuple[str, str]]:
    """(path, sha256) of every regular file and symlink inside the archive, read back from
    its bytes (a symlink's digest is that of its link text behind a type prefix, as
    ``digest_of`` gives)."""
    with tarfile.open(fileobj=_ChainReader(parts), mode="r|gz") as tar:
        for member in tar:
            if member.issym():
                yield member.name, _link_digest(os.fsencode(member.linkname))
                continue
            if not member.isfile():
                continue
            digest, source = hashlib.sha256(b"file\0"), tar.extractfile(member)
            for block in iter(lambda: source.read(1 << 20), b""):
                digest.update(block)
            yield member.name, digest.hexdigest()


def _settle_parts(writer: _PartWriter) -> list[str]:
    """One part becomes the plain file; several stay numbered. Returns the files written."""
    if len(writer.parts) == 1:
        plain = os.path.join(writer.folder, writer.name)
        os.rename(writer.parts[0], plain)
        return [plain]
    return writer.parts


def _write_archive(folder: str, worktree: str, rels: Sequence[str]) -> list[str]:
    writer = _PartWriter(folder, ARCHIVE_PART_BYTES, ARCHIVE_NAME)
    try:
        with tarfile.open(fileobj=writer, mode="w|gz") as tar:
            for rel in rels:
                # a symlink is stored as a symlink (dereference stays off), never followed
                tar.add(
                    os.path.join(worktree, rel),
                    arcname=stored_name(rel),
                    recursive=False,
                )
    finally:
        writer.close()
    return _settle_parts(writer)


# --- unshared work: tracked edits and local-only commits (a save under a reason) ------------

TRACKED_PATCH_NAME = "tracked-changes.patch"
STAGED_PATCH_NAME = "tracked-changes-staged.patch"
TRACKED_PATHS_NAME = "tracked-paths.txt"
BUNDLE_NAME = "local-commits.bundle"
DEV_BUNDLE_NAME = "dev-commits.bundle"  # the unpushed commits of a .dev submodule
DEV_DIGEST_LINE = "- dev-objects-digest: "
NO_PATCH = (
    "none"  # what is recorded for a patch with nothing in it (no file is written)
)


@dataclass(frozen=True)
class UnsharedWork:
    """What phase 1 read, scanned and checked. Nothing of it is written yet."""

    working_patch: bytes  # git diff HEAD, empty when there is no tracked edit
    staged_patch: bytes  # git diff --cached HEAD, empty when nothing is staged
    paths: tuple[str, ...]  # union of both name lists (renames, deletions, staged-only)
    bundle: bytes  # empty when no commit is on no remote
    tip: str  # HEAD id when the objects were scanned
    objects_digest: str  # SHA-256 of the sorted object ids the bundle carries


@dataclass(frozen=True)
class UnsharedSaved:
    """What phase 2 wrote; Tasks 8 and 9 read it."""

    sums: Mapping[str, str]  # SHA-256 of each file (parts joined), by file name
    written: tuple[str, ...]  # every file or part written into the partial folder
    tip: str
    objects_digest: str
    paths: tuple[str, ...]
    working: str  # TRACKED_PATCH_NAME, or "none"
    staged: str  # STAGED_PATCH_NAME, or "none"
    bundle: str  # BUNDLE_NAME, or "none"


class _Refuse(Exception):
    """A phase 1 step that refuses the save; the text names a file or path, never a value."""


def _read(
    runner: Runner,
    worktree: str,
    args: Sequence[str],
    stdin: bytes | None = None,
    prefix: Sequence[str] = (),
) -> bytes:
    """Raw output of one allowlisted git read in the worktree; refuses on failure or size."""
    try:
        res = runner.run(
            ["git", *prefix, *args], cwd=worktree, stdin=stdin, binary=True
        )
    except OutputTooLarge:
        raise _Refuse(f"git {args[0]} gave more output than a save may hold") from None
    except RefusedCommand:
        raise _Refuse(f"git {args[0]} could not be run") from None
    if res.returncode != 0:
        raise _Refuse(f"git {args[0]} failed")
    return res.stdout_bytes or b""


def _read_tracked(
    runner: Runner, worktree: str
) -> tuple[bytes, bytes, tuple[str, ...]]:
    """(working-tree patch, staged patch, union of the changed paths), all raw."""
    patches, names = [], set()
    no_dev = _NO_DEV if os.path.realpath(worktree) in runner.dev_excluded else ()
    for tail in (_PATCH_TAIL, _with_cached(_PATCH_TAIL)):
        patches.append(_read(runner, worktree, ["diff", *tail, *no_dev]))
    for tail in (_NAMES_TAIL, _with_cached(_NAMES_TAIL)):
        names.update(
            os.fsdecode(n)
            for n in _read(runner, worktree, ["diff", *tail, *no_dev]).split(b"\0")
            if n
        )
    return patches[0], patches[1], tuple(sorted(names))


def _binary_paths(numstat: bytes) -> list[str]:
    """Paths git counts as binary (``-`` for both counts) in ``diff --numstat -z`` output."""
    out = []
    for rec in numstat.split(b"\0"):
        if not rec:
            continue
        parts = rec.split(b"\t", 2)
        if len(parts) != 3:
            raise _Refuse("git diff gave a change list that could not be read")
        if parts[0] == b"-" and parts[1] == b"-":
            out.append(os.fsdecode(parts[2]))
    return out


def _hunk_lines(patch: bytes) -> Iterator[tuple[bytes, bytes]]:
    """Walk a unified patch, yielding (kind, text) for every hunk line and header tail.

    kind is ``b"@"`` for a hunk header (text: what follows its second ``@@``, leading space
    kept, or ``b""``), and ``b"+"``, ``b" "`` or ``b"-"`` for an added, context or removed
    line inside a hunk (text: the line without that byte). File headers, ``index`` and mode
    lines, binary-patch blocks and the no-newline marker are skipped. Never raises; the patch
    itself is only read, so the bytes that are saved are never changed.
    """
    in_hunk = False
    for line in patch.split(b"\n"):
        if line.startswith(b"diff --git "):
            in_hunk = False
        elif line.startswith(b"@@"):
            in_hunk = True
            parts = line.split(b"@@", 2)
            yield b"@", parts[2] if len(parts) == 3 else b""
        elif in_hunk and line[:1] in (b"+", b" ", b"-"):
            yield line[:1], line[1:]


def _added_text(patch: bytes) -> bytes:
    """The text of every added line of a patch, joined by newlines.

    A line is added when it starts with ``+`` inside a hunk (after an ``@@`` line), so one
    whose own text starts with ``++`` counts; the ``+++ `` and ``--- `` file header lines
    come before the first ``@@`` of a file section and are skipped.
    """
    return b"\n".join(text for kind, text in _hunk_lines(patch) if kind == b"+")


def _object_hit(
    runner: Runner, worktree: str, ids: Sequence[str], prefix: Sequence[str] = ()
) -> str | None:
    """The id of the first listed object with token-shaped bytes; refuses an unreadable list.

    Reads each object raw through ``git cat-file --batch`` (the ids on standard input).
    """
    if not ids:
        return None
    data = _read(
        runner,
        worktree,
        ["cat-file", *_CAT_FILE_TAIL],
        ("\n".join(ids) + "\n").encode("ascii"),
        prefix,
    )
    hit, readable, seen = _git_object_hit(data)
    if hit:
        return hit
    if not readable or seen != set(ids):
        raise _Refuse("git objects could not be read back")
    return None


def _index_blob_ids(patch: bytes, side: int) -> dict[str, str]:
    """path -> blob id of one side, from the ``index <old>..<new>`` line of each file section.

    ``side`` is 0 for the old id and 1 for the new id. The patch is made with
    ``--full-index``, so the ids are complete (``diff --raw`` prints abbreviated ids even
    with that flag, and ``cat-file --batch`` is allowed full ids only); an all-zero id means
    the file is absent on that side. With ``--no-renames`` a section header is
    ``diff --git a/<path> b/<path>``; a header that does not have that shape (a quoted name)
    gives no entry, so the path is refused later rather than read wrongly.
    """
    out: dict[str, str] = {}
    path: str | None = None
    for line in patch.split(b"\n"):
        if line.startswith(b"diff --git "):
            rest = line[len(b"diff --git ") :]
            half = (len(rest) - 5) // 2
            same = (
                len(rest) % 2 == 1
                and rest == b"a/" + rest[2 : 2 + half] + b" b/" + rest[2 : 2 + half]
            )
            path = os.fsdecode(rest[2 : 2 + half]) if same else None
        elif path is not None and path not in out and line.startswith(b"index "):
            ids = line.split(b" ")[1].split(b"..")
            if len(ids) == 2:
                out[path] = ids[side].decode("ascii", "replace")
    return out


def _new_blob_ids(staged: bytes) -> dict[str, str]:
    """path -> new-side blob id of the staged patch (see ``_index_blob_ids``)."""
    return _index_blob_ids(staged, 1)


def _staged_binary_hit(
    runner: Runner, worktree: str, staged: bytes, binary: Sequence[str]
) -> str | None:
    """The first staged binary path whose index blob holds a token shape (a deletion is skipped)."""
    blob_of = _new_blob_ids(staged)
    ids: dict[str, str] = {}
    for path in binary:
        blob = blob_of.get(path, "")
        if not _OBJECT_ID_RE.fullmatch(blob):
            raise _Refuse(f"{path} could not be matched in the staged patch")
        if set(blob) <= {
            "0"
        }:  # a staged deletion: its name was checked, it is never read
            continue
        ids[blob] = path
    hit = _object_hit(runner, worktree, list(ids))
    return ids[hit] if hit else None


def _old_binary_hit(
    runner: Runner, worktree: str, sections: Sequence[tuple[str, bytes, Sequence[str]]]
) -> str | None:
    """The first changed binary path whose HEAD blob holds a URL password, or None.

    Each section is (patch name, patch, binary paths of that patch). The HEAD blob of a
    changed or deleted binary file is part of the saved ``--binary`` patch, so a password
    URL in it is saved too. A token shape there is accepted by design (the blob is already
    on the remote), so only a URL password is looked for. A documentation host does not count
    (``_URL_CONTEXT_BYTES_RE``). Refuses a path that has no complete old id in its patch, and
    a list of objects that could not be read back.
    """
    ids: dict[str, str] = {}
    for name, patch, binary in sections:
        blob_of = _index_blob_ids(patch, 0)
        for path in binary:
            blob = blob_of.get(path, "")
            if not _OBJECT_ID_RE.fullmatch(blob):
                raise _Refuse(f"{path} could not be matched in {name}")
            if set(blob) <= {"0"}:  # a new file: nothing at HEAD to read
                continue
            ids.setdefault(blob, path)
    if not ids:
        return None
    data = _read(
        runner,
        worktree,
        ["cat-file", *_CAT_FILE_TAIL],
        ("\n".join(ids) + "\n").encode("ascii"),
    )
    seen: set[str] = set()
    try:
        for oid, _type, start, stop in _batch_objects(data):
            if oid not in ids:  # git answered for an id that was not asked for
                raise _Refuse("git objects could not be read back")
            seen.add(oid)
            if _URL_CONTEXT_BYTES_RE.search(data, start, stop):
                return ids[oid]
    except ValueError:
        raise _Refuse("git objects could not be read back") from None
    if seen != set(ids):
        raise _Refuse("git objects could not be read back")
    return None


def _context_has_url_password(patch: bytes) -> bool:
    """True when the unchanged or removed text of a patch holds a URL password.

    Context lines, removed lines and hunk-header tails are the HEAD side of an edit, which is
    saved with the patch. A documentation host does not count (``_URL_CONTEXT_BYTES_RE``). A
    header tail that git cut inside the userinfo, so no ``@`` and no host is left, counts
    whatever its host. Added lines are not looked at: they keep the strict pattern.
    """
    texts, tails = [], []
    for kind, text in _hunk_lines(patch):
        if kind == b"+":
            continue
        texts.append(text)
        if kind == b"@":
            tails.append(text[1:] if text.startswith(b" ") else text)
    if _URL_CONTEXT_BYTES_RE.search(b"\n".join(texts)):
        return True
    return any(
        len(tail) >= _HUNK_TAIL_CUT and _URL_CUT_TAIL_RE.search(tail) for tail in tails
    )


def _scan_tracked(
    runner: Runner, worktree: str, working: bytes, staged: bytes, paths: Sequence[str]
) -> None:
    """Every scan of the tracked edits; refuses with a path or a patch name only."""
    for path in paths:  # deleted and renamed-away paths are checked by name too
        if "\n" in path:
            raise _Refuse("a changed path has a line break in its name")
        if SECRET_NAME_RE.search(path):
            raise _Refuse(f"possible secret in {path}")
    for name, patch in ((TRACKED_PATCH_NAME, working), (STAGED_PATCH_NAME, staged)):
        added = _added_text(patch)
        if _bytes_have_secret(added) or _URL_CREDENTIAL_BYTES_RE.search(added):
            raise _Refuse(f"possible secret in an added line of {name}")
        if _context_has_url_password(patch):
            raise _Refuse(f"possible secret in a context or removed line of {name}")
    no_dev = _NO_DEV if os.path.realpath(worktree) in runner.dev_excluded else ()
    binary_w = _binary_paths(_read(runner, worktree, ["diff", *_NUMSTAT_TAIL, *no_dev]))
    binary_s = _binary_paths(
        _read(runner, worktree, ["diff", *_with_cached(_NUMSTAT_TAIL), *no_dev])
    )
    for path in binary_w:
        # a path gone from the working tree is a deletion: its name is checked, it is never read
        # (its name was checked above; a file that vanishes before the read raises OSError and refuses)
        full = os.path.join(worktree, path)
        if os.path.lexists(full) and file_has_secret(full, urls=True):
            raise _Refuse(f"possible secret in {path}")
    if binary_s:
        hit = _staged_binary_hit(runner, worktree, staged, binary_s)
        if hit:
            raise _Refuse(f"possible secret in {hit}")
    old_hit = _old_binary_hit(
        runner,
        worktree,
        (
            (TRACKED_PATCH_NAME, working, binary_w),
            (STAGED_PATCH_NAME, staged, binary_s),
        ),
    )
    if old_hit:
        raise _Refuse(f"possible secret in the HEAD version of {old_hit}")


def _read_head(runner: Runner, worktree: str) -> str:
    head = (
        _read(runner, worktree, ["rev-parse", "HEAD"])
        .decode("ascii", "replace")
        .strip()
    )
    if not _OBJECT_ID_RE.fullmatch(head):
        raise _Refuse("the HEAD commit could not be read")
    return head


def _local_objects(runner: Runner, worktree: str) -> dict[str, str]:
    """object id -> path name ('' when none) of everything a bundle of the local commits holds."""
    out: dict[str, str] = {}
    listing = _read(
        runner, worktree, ["rev-list", "--objects", "HEAD", "--not", "--remotes"]
    )
    for line in listing.split(b"\n"):
        if line:
            oid, _, path = line.decode("utf-8", "surrogateescape").partition(" ")
            out.setdefault(oid, path)
    return out


def _remove_scratch(runner: Runner, folders: Sequence[str]) -> list[str]:
    """Remove each private temporary folder and the files in it; return the ones that stay.

    The only code of this script that deletes anything: the bundle file of one save and
    its folder (``os.unlink`` then ``os.rmdir``), made by ``_bundle_local_commits`` and
    removed by ``read_unshared_work`` in a finally block. Nothing outside those folders is
    touched, and a link in one is unlinked, never followed.
    """
    left: list[str] = []
    for folder in folders:
        try:
            for name in os.listdir(folder):
                os.unlink(os.path.join(folder, name))
            os.rmdir(folder)
        except FileNotFoundError:
            pass
        except OSError:
            left.append(folder)
        runner.unregister_tempdir(folder)
    return left


def _bundle_file_bytes(file: str) -> bytes:
    """The bytes of the bundle file, refused above ``SAVE_MAX_BYTES`` (checked before it is read)."""
    if os.stat(file).st_size > SAVE_MAX_BYTES:
        raise _Refuse("git bundle gave more output than a save may hold")
    with open(file, "rb") as fh:
        data = fh.read(SAVE_MAX_BYTES + 1)
    if len(data) > SAVE_MAX_BYTES:
        raise _Refuse("git bundle gave more output than a save may hold")
    return data


def _bundle_local_commits(
    runner: Runner, worktree: str, tip: str, scratch: list[str]
) -> tuple[bytes, str]:
    """(bundle bytes, objects digest) of the commits on no remote; (b'', digest of nothing) if none.

    The bundle is a file in a private temporary folder (mode 700, outside the evidence
    folder, registered with the runner). The folder is added to ``scratch`` the moment it
    exists, so ``read_unshared_work`` removes it whatever happens here.
    """
    try:
        count = int(
            _read(
                runner, worktree, ["rev-list", "--count", "HEAD", "--not", "--remotes"]
            ).strip()
        )
    except ValueError:
        raise _Refuse("the local commit count could not be read") from None
    if count == 0:
        return b"", hashlib.sha256(b"").hexdigest()
    objects = _local_objects(runner, worktree)
    names = _read(runner, worktree, ["log", *_LOCAL_PATHS_TAIL]).split(b"\0")
    for path in [*objects.values(), *(os.fsdecode(n) for n in names if n)]:
        if path and SECRET_NAME_RE.search(path):
            raise _Refuse(f"possible secret in {path} (in the local commits)")
    ids = sorted(objects)
    hit = _object_hit(runner, worktree, ids)
    if hit:
        where = objects[hit]
        raise _Refuse(
            f"possible secret in {where} (in the local commits)"
            if where
            else f"possible secret in a local commit object ({hit})"
        )
    folder = tempfile.mkdtemp(prefix="wc-bundle-")  # mode 700
    scratch.append(folder)
    runner.register_tempdir(folder)
    file = os.path.join(folder, BUNDLE_NAME)
    _read(runner, worktree, ["bundle", "create", file, *_BUNDLE_CREATE_REST])
    _read(runner, worktree, ["bundle", "verify", file])
    bundle = _bundle_file_bytes(file)
    if not bundle:
        raise _Refuse("git bundle gave no bytes")
    if (
        _read_head(runner, worktree) != tip
        or sorted(_local_objects(runner, worktree)) != ids
    ):
        raise _Refuse("a commit landed while the save was running")
    return bundle, hashlib.sha256("\n".join(ids).encode("ascii")).hexdigest()


def _bundle_dev_commits(runner: Runner, dev: DevState) -> tuple[bytes, str]:
    """(bundle, objects digest) of the .dev commits on no remote ref: every local ref, the
    detached head, the reflog and the stashes. Scanned, verified, and never partial."""
    module, prefix = dev.module, _module_argv(dev.module)[1:]
    runner.register_module(os.path.dirname(os.path.dirname(module)))
    ids = list(dev.unpushed)

    def read(*args: str) -> bytes:
        return _read(runner, module, args, prefix=prefix)

    listing = read("rev-list", "--objects", *_DEV_UNPUSHED)
    objects: dict[str, str] = {}
    for line in listing.split(b"\n"):
        if line:
            oid, _, path = line.decode("utf-8", "surrogateescape").partition(" ")
            objects.setdefault(oid, path)
    names = read("log", *_DEV_PATHS_TAIL).split(b"\0")
    for path in [*objects.values(), *(os.fsdecode(n) for n in names if n)]:
        if path and SECRET_NAME_RE.search(path):
            raise _Refuse(f"possible secret in {path} (in the .dev commits)")
    hit = _object_hit(runner, module, sorted(objects), prefix)
    if hit:
        raise _Refuse(f"possible secret in {objects[hit] or hit} (in the .dev commits)")
    for (
        oid
    ) in ids:  # a commit only the reflog reaches is left out unless a ref names it
        read("update-ref", _DEV_SAVED_REF + oid, oid)
    folder = tempfile.mkdtemp(prefix="wc-bundle-")  # mode 700
    try:
        runner.register_tempdir(folder)
        file = os.path.join(folder, DEV_BUNDLE_NAME)
        read("bundle", "create", file, *_DEV_UNPUSHED)
        read("bundle", "verify", file)
        heads = {
            line.split()[0]
            for line in read("bundle", "list-heads", file).split(b"\n")
            if line
        }
        if not {o.encode("ascii") for o in ids} <= heads:
            raise _Refuse("the .dev bundle does not name every unpushed commit")
        bundle = _bundle_file_bytes(file)
    finally:
        left = _remove_scratch(runner, [folder])
    if left:
        raise _Refuse(f"the temporary folder {left[0]} could not be removed")
    if set(read("rev-list", *_DEV_UNPUSHED).decode("ascii").split()) != set(ids):
        raise _Refuse("a commit landed in .dev while the save was running")
    return bundle, hashlib.sha256("\n".join(sorted(ids)).encode("ascii")).hexdigest()


def _read_unshared(runner: Runner, worktree: str, scratch: list[str]) -> UnsharedWork:
    if runner.run(["git", "fetch", "--prune", "origin"], cwd=worktree).returncode != 0:
        raise _Refuse("remote refs could not be refreshed")
    working, staged, paths = _read_tracked(runner, worktree)
    _scan_tracked(runner, worktree, working, staged, paths)
    checks = (
        (TRACKED_PATCH_NAME, working, _APPLY_CHECK_TAILS[0]),
        (STAGED_PATCH_NAME, staged, _APPLY_CHECK_TAILS[1]),
    )
    for (
        name,
        patch,
        tail,
    ) in checks:  # an empty patch is recorded as none and not checked
        if (
            patch
            and runner.run(
                ["git", "apply", *tail], cwd=worktree, stdin=patch
            ).returncode
            != 0
        ):
            raise _Refuse(f"{name} does not match the live edits")
    tip = _read_head(runner, worktree)
    bundle, digest = _bundle_local_commits(runner, worktree, tip, scratch)
    # every scan and check is done: nothing may have changed while they ran
    if (
        _read_tracked(runner, worktree) != (working, staged, paths)
        or _read_head(runner, worktree) != tip
    ):
        raise _Refuse("the worktree changed while it was being checked")
    return UnsharedWork(working, staged, paths, bundle, tip, digest)


def read_unshared_work(
    runner: Runner, facts: WorktreeFacts
) -> UnsharedWork | ArchiveResult:
    """Phase 1: read, scan and check the tracked edits and the local-only commits, in memory.

    Writes nothing. Returns the work, or a failed ``ArchiveResult`` ("saved copy failed: ...")
    that names a path only. Only a run with ``--apply`` reaches it: it refreshes the
    remote-tracking refs with ``git fetch --prune origin`` (the worktree must be registered
    with ``Runner.register_worktree``).
    """
    scratch: list[str] = []
    left: list[str] = []
    outcome: UnsharedWork | ArchiveResult
    try:
        try:
            outcome = _read_unshared(runner, facts.worktree.path, scratch)
        except _Refuse as why:
            outcome = _fail(str(why))
        except RefusedCommand:
            outcome = _fail("a git command was refused")
        except OSError as exc:
            outcome = _fail(f"a file could not be read ({type(exc).__name__})")
    finally:
        # the private bundle folder is gone before this returns, on every path
        left = _remove_scratch(runner, scratch)
        pending = sys.exc_info()[1]
        if left and pending is not None and hasattr(pending, "add_note"):
            pending.add_note(
                f"the temporary folder {', '.join(left)} could not be removed"
            )
    if left:  # reported by name; the original reason stays in front of it
        note = f"the temporary folder {', '.join(left)} could not be removed"
        if isinstance(outcome, ArchiveResult):
            return dataclasses.replace(outcome, reason=f"{outcome.reason}; {note}")
        return _fail(note)
    return outcome


def write_unshared_work(partial: str, work: UnsharedWork) -> UnsharedSaved:
    """Phase 2: write what phase 1 passed into the partial folder, as raw bytes.

    Each file goes through the part writer (split at ``ARCHIVE_PART_BYTES``). An empty patch
    gets no file and is recorded as ``none``; so does a missing bundle. Nothing is copied,
    deleted or truncated.
    """
    sums: dict[str, str] = {}
    written: list[str] = []

    def put(name: str, data: bytes) -> str:
        writer = _PartWriter(partial, ARCHIVE_PART_BYTES, name)
        try:
            writer.write(data)
        finally:
            writer.close()
        written.extend(_settle_parts(writer))
        sums[name] = hashlib.sha256(data).hexdigest()
        return name

    working = (
        put(TRACKED_PATCH_NAME, work.working_patch) if work.working_patch else NO_PATCH
    )
    staged = (
        put(STAGED_PATCH_NAME, work.staged_patch) if work.staged_patch else NO_PATCH
    )
    if work.paths:
        put(TRACKED_PATHS_NAME, b"".join(os.fsencode(p) + b"\n" for p in work.paths))
    bundle = put(BUNDLE_NAME, work.bundle) if work.bundle else NO_PATCH
    return UnsharedSaved(
        sums,
        tuple(written),
        work.tip,
        work.objects_digest,
        work.paths,
        working,
        staged,
        bundle,
    )


def _clean_name(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", text).strip(".-")


def _commit_date(facts: WorktreeFacts) -> str | None:
    """YYYY-MM-DD (UTC) of the last commit of the worktree, None when it is unknown."""
    if facts.last_commit_ts is None:
        return None
    return datetime.fromtimestamp(facts.last_commit_ts, timezone.utc).strftime(
        "%Y-%m-%d"
    )


def folder_name(
    pr: PullRequest | None,
    repo_slug: str,
    reason: str | None = None,
    facts: WorktreeFacts | None = None,
) -> tuple[str, str] | None:
    """(relative folder, subject) by the folder convention; None when a part is missing.

    Under a reason the folder is ``<repo>/<owner>/<last commit date>_<label>_<branch words>``
    (the words come from the worktree folder name for a detached head or the label
    ``detached``); the pull request is not used.
    """
    if reason is not None:
        if facts is None or facts.origin is None:
            return None
        owner, date = _clean_name(facts.origin.owner), _commit_date(facts)
        branch = facts.worktree.branch
        if reason == "detached" or not branch:
            branch = os.path.basename(facts.worktree.path.rstrip("/"))
        subject = _clean_name(branch.replace("/", "-"))
        if not owner or not date or not subject:
            return None
        repo = _clean_name(repo_slug.split("/")[-1])
        return f"{repo}/{owner}/{date}_{reason}_{subject}", subject
    if pr is None:
        return None
    author, merged = _clean_name(pr.author), (pr.merged_at or "")[:10]
    if not author or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", merged):
        return None
    branch = pr.branch
    first, _, rest = branch.partition("/")
    if rest and first.lower() == pr.author.lower():
        branch = rest
    subject = _clean_name(branch.replace("/", "-"))
    if not subject:
        return None
    repo = _clean_name(repo_slug.split("/")[-1])
    return f"{repo}/{author}/{merged}_pr{pr.number}_{subject}", subject


def evidence_url(evidence_repo: str) -> str:
    """The clone address: a path or full address is used as given, owner/name means GitHub."""
    if os.path.isabs(evidence_repo) or "://" in evidence_repo:
        return evidence_repo
    return f"https://github.com/{evidence_repo}.git"


def sync_evidence_clone(
    runner: Runner, evidence_dir: str, evidence_repo: str
) -> str | None:
    """Clone when missing, then fetch and fast-forward. Returns a failure reason or None."""
    if not os.path.isdir(os.path.join(evidence_dir, ".git")):
        if os.path.exists(evidence_dir) and os.listdir(evidence_dir):
            return "the evidence folder exists and is not a clone"
        parent = os.path.dirname(os.path.abspath(evidence_dir))
        os.makedirs(parent, exist_ok=True)
        res = runner.run(
            ["git", "clone", evidence_url(evidence_repo), evidence_dir], cwd=parent
        )
        if res.returncode != 0:
            return "the evidence repo could not be cloned"
    if (
        runner.run(["git", "fetch", "--quiet", "origin"], cwd=evidence_dir).returncode
        != 0
    ):
        return "the evidence repo could not be fetched"
    if runner.run(["git", "rebase", "origin/main"], cwd=evidence_dir).returncode != 0:
        runner.run(["git", "rebase", "--abort"], cwd=evidence_dir)
        return "the evidence clone could not be brought up to date"
    return None


def _walk_entries(top: str) -> Iterator[str]:
    """Every file and symlink under ``top``; a symlink to a folder counts as a file (as
    ``git ls-tree`` counts it) and is never followed."""
    for dirpath, dirs, names in os.walk(top):
        for name in names:
            yield os.path.join(dirpath, name)
        for name in dirs:
            if os.path.islink(os.path.join(dirpath, name)):
                yield os.path.join(dirpath, name)


def _folder_digests(clone: str, folder: str) -> dict[str, set[str]]:
    """path -> digests of what a saved folder holds (copied files and archive members)."""
    base, found = os.path.join(clone, folder), {}
    top = os.path.join(base, "files")
    for full in _walk_entries(top):
        found.setdefault(os.path.relpath(full, top).replace(os.sep, "/"), set()).add(
            digest_of(full)
        )
    parts = archive_parts(base)
    if parts:
        for name, digest in archive_members(parts):
            found.setdefault(name, set()).add(digest)
    return found


_IDENTITY_LINE_RE = re.compile(
    r"^- (tip|objects-digest|tracked-changes\.patch|tracked-changes-staged\.patch): (\S+)$"
)
_BUNDLE_ROW_RE = re.compile(r"^\| local-commits\.bundle \| ([0-9a-f]{64}) \|$")


def _folder_identity(clone: str, folder: str) -> dict[str, str] | None:
    """What a saved folder's MANIFEST.md records as its identity: ``tip``, ``objects-digest``,
    the two patch digests (``none`` for an empty patch) and the bundle digest. None when the
    manifest does not hold all four identity lines (a save without a reason). Compares
    identities only; the bundle bytes are never read."""
    found: dict[str, str] = {}
    with open(os.path.join(clone, folder, MANIFEST_NAME), encoding="utf-8") as handle:
        for line in handle.read().splitlines():
            hit = _IDENTITY_LINE_RE.match(line)
            if hit:
                found.setdefault(hit.group(1), hit.group(2))
            row = _BUNDLE_ROW_RE.match(line)
            if row:
                found["bundle"] = row.group(1)
    if (
        not {"tip", "objects-digest", TRACKED_PATCH_NAME, STAGED_PATCH_NAME}
        <= found.keys()
    ):
        return None
    return found


def _count_files(folder: str) -> int:
    return sum(1 for _entry in _walk_entries(folder))


def _verify_folder(runner: Runner, clone: str, folder: str) -> str | None:
    """Fetch, then the folder on origin/main must match the local one. None means verified."""
    if runner.run(["git", "fetch", "--quiet", "origin"], cwd=clone).returncode != 0:
        return "the evidence repo could not be fetched to check the copy"
    listed = runner.run(
        [
            "git",
            "ls-tree",
            "-r",
            "--name-only",
            "-z",
            f"origin/{EVIDENCE_BRANCH}",
            folder,
        ],
        cwd=clone,
    )
    remote = [n for n in listed.stdout.split("\0") if n]
    if listed.returncode != 0 or len(remote) != _count_files(
        os.path.join(clone, folder)
    ):
        return "the copy on origin/main has a different file count"
    same = runner.run(
        ["git", "diff", "--quiet", f"origin/{EVIDENCE_BRANCH}", "--", folder], cwd=clone
    )
    if same.returncode != 0:
        return "the copy differs from origin/main"
    return None


def _push(runner: Runner, clone: str) -> str | None:
    """fetch, rebase when origin moved, push; up to three tries. None means pushed."""
    for _ in range(PUSH_ATTEMPTS):
        if runner.run(["git", "fetch", "--quiet", "origin"], cwd=clone).returncode != 0:
            return "the evidence repo could not be fetched"
        if runner.run(["git", "rebase", "origin/main"], cwd=clone).returncode != 0:
            runner.run(["git", "rebase", "--abort"], cwd=clone)
            return "the evidence clone could not be rebased"
        res = runner.run(
            ["git", "-c", CREDENTIAL_HELPER, "push", "origin", EVIDENCE_BRANCH],
            cwd=clone,
        )
        if res.returncode == 0:
            return None
        if any(w in res.stderr.lower() for w in _AUTH_FAILURE_WORDS):
            return "no credentials in the environment"
    return "push refused"


ARCHIVE_SUBJECT_PREFIX = "archive("  # every evidence commit subject starts with this


def _publish_pending_commits(runner: Runner, clone: str) -> str | None:
    """Push evidence commits an earlier run made locally but could not push.

    Without this, a run whose push failed leaves its folder in the clone and every later
    run stops at "the copy on origin/main has a different file count". Returns a failure
    reason, or None when nothing was pending or the push worked. The copy is still
    checked against origin/main afterwards, so nothing is cleared on this push alone.
    """
    res = runner.run(
        ["git", "rev-list", "--count", f"origin/{EVIDENCE_BRANCH}..HEAD"], cwd=clone
    )
    try:
        ahead = int(res.stdout.strip()) if res.returncode == 0 else None
    except ValueError:
        ahead = None
    if ahead is None:
        return "the evidence clone could not be compared with origin/main"
    if not ahead:
        return None
    # Only commits this script made are published: every one carries its archive subject.
    subjects = runner.run(
        ["git", "log", "--format=%s", f"origin/{EVIDENCE_BRANCH}..HEAD"], cwd=clone
    )
    lines = [s for s in subjects.stdout.splitlines() if s]
    if subjects.returncode != 0 or len(lines) != ahead:
        return "the evidence clone could not be compared with origin/main"
    if not all(s.startswith(ARCHIVE_SUBJECT_PREFIX) for s in lines):
        return "the evidence clone holds a commit this script did not make"
    return _push(runner, clone)


def one_line(text: str) -> str:
    """``text`` on one line with no table pipe: every line break and run of spaces is one space."""
    return " ".join(text.split()).replace("|", "/")


DROPPED_GROUP_LINE = "- dropped group: "  # a MANIFEST line the reuse check reads back
# dropped paths a MANIFEST lists by name; beyond that only the count
MANIFEST_MAX_DROPPED = 200


def _manifest_groups(clone: str, folder: str) -> set[str]:
    """The dropped group names a saved folder's MANIFEST.md records (none in an older one)."""
    with open(os.path.join(clone, folder, MANIFEST_NAME), encoding="utf-8") as handle:
        return {
            line[len(DROPPED_GROUP_LINE) :]
            for line in handle.read().splitlines()
            if line.startswith(DROPPED_GROUP_LINE)
        }


def _manifest(
    facts: WorktreeFacts, pr: PullRequest | None, repo_slug: str, saved_at: str, count: int,
    sums: Mapping[str, str], reason: str | None = None, saved: UnsharedSaved | None = None,
    dropped: Sequence[str] = (), groups: Sequence[str] = (), skips: Sequence[str] = (),
    gate_logs: int = 0, dev_digest: str = "",
) -> str:  # fmt: skip
    rows = "\n".join(f"| {name} | {sums[name]} |" for name in sorted(sums))
    lines = [
        f"# Saved copy of {os.path.basename(facts.worktree.path)}\n",
        f"- source repo: {repo_slug}",
        f"- branch: {facts.worktree.branch or 'detached'}",
    ]
    if reason is not None:
        lines.append(f"- reason: {reason}")
    if pr is not None:
        lines.append(
            f"- pull request: [#{pr.number} {one_line(pr.title)}](https://github.com/{repo_slug}/pull/{pr.number})"
        )
        if reason is None or pr.merged_at:
            lines.append(f"- merge date: {(pr.merged_at or '')[:10]}")
    lines.append(f"- worktree head: {facts.head}")
    if pr is not None:
        lines.append(f"- pull request head: {pr.head_oid}")
    if saved is not None:
        lines += [
            f"- tip: {saved.tip}",
            f"- objects-digest: {saved.objects_digest}",
        ]
        for name, kept in (
            (TRACKED_PATCH_NAME, saved.working),
            (STAGED_PATCH_NAME, saved.staged),
        ):
            lines.append(f"- {name}: {sums[name] if kept != NO_PATCH else NO_PATCH}")
    if dev_digest:
        lines.append(f"{DEV_DIGEST_LINE}{dev_digest}")
    lines += [
        f"- worktree folder: {facts.worktree.path}",
        f"- saved at (UTC): {saved_at}",
        f"- files saved: {count}\n",
        f"## Checksums (SHA-256)\n\n| file | sha256 |\n|---|---|\n{rows}\n",
    ]
    # files left out of the save (deleted at retire): each item is written when it has a
    # value, so a skip whose files all stayed in place is still recorded
    if dropped or skips or gate_logs or groups:
        lines.append("## Not saved\n")
        if dropped:
            lines.append(f"- files not saved: {len(dropped)}")
        if gate_logs:
            lines.append(f"- not-saved gate logs: {gate_logs}")
        lines += [f"- skipped: {one_line(s)}" for s in skips]
        lines += [f"{DROPPED_GROUP_LINE}{one_line(g)}" for g in sorted(groups)]
        if len(dropped) <= MANIFEST_MAX_DROPPED:
            lines += [f"- dropped: {one_line(p)}" for p in sorted(dropped)]
        lines.append("")
    return "\n".join(lines)


def archive_worktree(
    runner: Runner,
    facts: WorktreeFacts,
    pr: PullRequest | None,
    evidence_dir: str,
    evidence_repo: str,
    now: datetime | None = None,
    log: Callable[[str], None] | None = None,
    reason: str | None = None,
    skip: Sequence[str] = (),
) -> ArchiveResult:
    """Save the untracked and ignored ``.dev`` files of a merged worktree and verify the copy.

    Reads and copies only: nothing inside the worktree is changed. Every failure reason
    begins "saved copy failed" and a failed save deletes nothing (its scratch folder stays
    and is named in the log).

    With ``reason`` (the --as label) no merged pull request is needed: the tracked edits
    are saved as patches and the commits on no remote ref as a bundle too (the worktree
    must be registered with ``Runner.register_worktree``), and an earlier folder is reused
    only when its manifest records the same tip, objects digest and patch digests.

    At most ``SAVE_MAX_FILES`` files are counted (``split_for_limit``; a spool owner folder
    counts as one). The rest, the ``skip`` paths (a person's --skip) and the not-saved gate
    logs form one dropped set (``ArchiveResult.dropped``): those files are never opened,
    hashed or scanned, and every check and scan runs on the kept files only. A file under
    ``.dev/evidence/`` is never in that set: a skip that matches one fails the save.
    """
    say = log or (lambda _m: None)
    if facts.dev.declared:
        runner.dev_excluded.add(os.path.realpath(facts.worktree.path))
    if reason is None and (pr is None or pr.state != "MERGED"):
        return _fail("no merged pull request")
    if facts.state is None or facts.origin is None or not facts.present:
        return _fail("the worktree facts could not be read")
    worktree, repo_slug = (
        facts.worktree.path,
        f"{facts.origin.owner}/{facts.origin.repo}",
    )
    # (1) the candidates; untracked files outside .dev are saved only under a reason
    untracked = sorted(
        {*facts.state.untracked_dev, *(facts.state.untracked_outside_dev if reason is not None else ())}
    )  # fmt: skip
    ignored = sorted(
        p
        for p in set(facts.state.ignored_dev)
        if "__pycache__" not in PurePosixPath(p).parts
        and not (
            PurePosixPath(p).parts[:1] == (".superclaude",)
            and {"node_modules", ".venv"} & set(PurePosixPath(p).parts)
        )
    )
    # (2) every skip must name candidates, before anything is listed, read or written
    try:
        skips = normalize_skips(skip)
    except ValueError as exc:
        return _fail(str(exc))
    bases = [p.rstrip("/") for p in untracked + ignored]
    spool = [p.rstrip("/") for p in untracked + ignored if p.startswith(SPOOL_PREFIX)]
    for s in skips:
        if any(skip_matches(b, [s]) or s.startswith(b + "/") for b in spool):
            return _fail(
                f"--skip {s} would leave out files under {SPOOL_PREFIX}, which are always saved"
            )
        inside = next((b for b in bases if s.startswith(b + "/")), None)
        if inside is not None:
            return _fail(
                f"--skip {s} lies inside {inside}, which is saved or left out whole; skip {inside} instead"
            )
        if not any(skip_matches(b, [s]) for b in bases):
            return _fail(f"--skip {s} matches no file to save")

    def size_of(rel: str) -> int:
        try:
            return os.lstat(os.path.join(worktree, rel)).st_size
        except OSError:
            return 0  # a vanished file weighs nothing and never refuses here

    # (3) each candidate is one unit: a file, or a nested git folder listed file by file
    # (its .git files included). A candidate whose own path fails the lexical and
    # containment checks is never walked. Rule (design A14, implementer note 6): a skipped
    # or dropped nested folder is expanded to its files, and each file must pass
    # dropped_path_ok before it joins the dropped set; a folder that cannot be listed is
    # never expanded, so it is never cleared.
    listed: dict[str, tuple[list[str], list[str], str, bool]] = {}
    leaving: list[str] = []  # not saved and skipped: dropped before the count
    units: list[SaveUnit] = []
    owners: dict[str, list[str]] = {}  # spool owner folder -> its status-listed paths
    pairs = [(p, False) for p in untracked] + [(p, True) for p in ignored]
    for rel, from_ignored in pairs:
        if rel in listed:
            continue
        files: list[str] = [rel]
        roots: list[str] = []
        error = ""
        if check_save_paths(worktree, [rel]) is None:
            try:
                own = ".dev" if facts.dev.declared else ""
                files, roots = expand_nested(worktree, [rel], own)
            except OSError as exc:
                error = type(exc).__name__
        listed[rel] = (files, roots, error, from_ignored)
        parts = PurePosixPath(rel).parts
        # below an owner folder, or an owner folder that is itself a nested git folder
        if rel.startswith(SPOOL_PREFIX) and (
            len(parts) > 3 or (len(parts) == 3 and rel.endswith("/"))
        ):
            owners.setdefault("/".join(parts[:3]), []).append(rel)
        elif not_saved_name(rel) or skip_matches(rel.rstrip("/"), skips):
            leaving.append(rel)
        else:
            units.append(
                SaveUnit(rel, len(files), sum(map(size_of, files)), files != [rel])
            )
    for owner, rels in owners.items():
        files = [f for rel in rels for f in listed[rel][0]]
        size = sum(map(size_of, files))
        units.append(SaveUnit(owner, 1, size))
        say(f"spool {owner}/: {_plural(len(files), 'file')}, {size} bytes")
    if owners:
        say(
            "spool backup: pending until this save is verified; a pending or failed backup "
            "blocks retire, and never blocks the commit of a valid summary"
        )

    def members(u: SaveUnit) -> list[str]:
        return owners.get(u.path, [u.path])

    def list_error(u: SaveUnit) -> str:
        return next((listed[p][2] for p in members(u) if listed[p][2]), "")

    # (4) the limit, by unit; a folder that cannot be listed counts as one file and ranks last
    split = split_for_limit([u for u in units if not list_error(u)], SAVE_MAX_FILES)
    if split.overflow:
        return _fail(
            f"{split.overflow} files that are always saved exceed the limit of "
            f"{SAVE_MAX_FILES}: files outside .dev, and the spool under {SPOOL_PREFIX}, "
            "which is counted by owner folder and travels inside the archive; a person "
            "passes --skip for the files outside .dev to leave out"
        )
    kept, limit_drops = list(split.kept), list(split.dropped)
    room = SAVE_MAX_FILES - sum(u.files for u in kept)
    for unit in (x for x in units if list_error(x)):
        if room >= 1 or not _droppable(unit.path):
            kept.append(unit)
            room -= 1
        else:
            limit_drops.append(unit)
    kept_paths = [p for u in kept for p in members(u)]
    untracked = sorted(
        {f for p in kept_paths if not listed[p][3] for f in listed[p][0]}
    )
    ignored = sorted(
        {f for p in kept_paths if listed[p][3] for f in listed[p][0]} - set(untracked)
    )
    # (5) one dropped set (R2:F4): the limit's drops, the skipped and the not-saved paths
    leave = {f for rel in leaving for f in listed[rel][0]} | {
        f for u in limit_drops for f in listed[u.path][0]
    }
    leave -= {*untracked, *ignored}
    dropped = frozenset(p for p in leave if dropped_path_ok(worktree, p))
    left = frozenset(leave - dropped)  # never cleared: the removal keeps the worktree
    # nothing kept but something dropped still writes a folder: its MANIFEST records the
    # deletion (design A16(b))
    if not kept and not dropped and reason is None and not facts.dev.unpushed:
        return ArchiveResult(
            True, verified="nothing to save", dropped=dropped, left_in_place=left
        )
    # the MANIFEST group of a dropped file: a nested unit's root, else its first three parts
    unit_of = {f: rel for rel in leaving for f in listed[rel][0]}
    unit_of.update({f: u.path for u in limit_drops for f in listed[u.path][0]})
    group_of = {
        f: unit_of[f].rstrip("/")
        if listed[unit_of[f]][0] != [unit_of[f]]
        else "/".join(PurePosixPath(f).parts[:3])
        for f in dropped
    }
    tail = f" dropped={len(dropped)} limit={SAVE_MAX_FILES}" if dropped else ""
    if dropped:
        say(f"left out of the save:{tail}")
    # (6) from here on only the kept files are checked, read and scanned
    problem = check_save_paths(worktree, kept_paths)
    if problem:
        return _fail(problem)
    unlisted = next((listed[p][2] for p in kept_paths if listed[p][2]), "")
    if unlisted:
        return _fail(f"a folder could not be listed ({unlisted})")
    problem = check_save_paths(worktree, untracked + ignored)
    if problem:
        return _fail(problem)
    stored = {p: stored_name(p) for p in untracked + ignored}
    if len(set(stored.values())) != len(stored):
        return _fail("two saved paths would have the same name in the saved copy")
    nested = sorted({r for p in kept_paths for r in listed[p][1]})
    top = os.path.realpath(worktree)
    scanned = tuple(_display(f, top) + "/.git/" for f in nested)
    # every scan runs before anything is written; the digests come first, so a file that
    # changes after them fails the digest check in the copy loop
    try:
        digests_now = {p: digest_of(os.path.join(worktree, p)) for p in stored}
        problem = scan_nested_repos(runner, nested, worktree)
        if problem:
            return _fail(problem)
        # files outside .dev and .superclaude (saved under --as) get the URL-password check too
        secret = next(
            (
                p
                for p in stored
                if not p.startswith(scanned)
                and first_secret(
                    worktree,
                    [p],
                    urls=PurePosixPath(p).parts[0] not in (".dev", ".superclaude"),
                )
            ),
            None,
        )
    except (OSError, ValueError) as exc:
        return _fail(f"a file could not be read ({type(exc).__name__})")
    if secret:
        return _fail(f"possible secret in {secret}")
    by_stored = {s: p for p, s in stored.items()}
    naming = folder_name(pr, repo_slug, reason, facts)
    if naming is None:
        if reason is not None:
            return _fail(
                "the worktree has no owner, last commit date or branch name to file it under"
            )
        return _fail(
            "the pull request has no author, merge date or branch name to file it under"
        )
    base, subject = naming
    work: UnsharedWork | None = None
    if reason is not None:
        # tracked edits and local-only commits: read, scanned and checked before anything is written
        read = read_unshared_work(runner, facts)
        if isinstance(read, ArchiveResult):
            return read
        work = read
    dev_bundle, dev_digest = b"", ""
    if facts.dev.unpushed:
        try:
            dev_bundle, dev_digest = _bundle_dev_commits(runner, facts.dev)
        except _Refuse as why:
            return _fail(str(why))
        except (RefusedCommand, OSError) as exc:
            return _fail(
                f"the .dev commits could not be bundled ({type(exc).__name__})"
            )
    problem = sync_evidence_clone(runner, evidence_dir, evidence_repo)
    if problem:
        return _fail(problem)
    problem = _publish_pending_commits(runner, evidence_dir)
    if problem:
        return _fail(problem)

    # what earlier saves of this pull request already hold, byte for byte
    candidates = [base, f"{base}-r2", f"{base}-r3"]
    existing = [c for c in candidates if os.path.isdir(os.path.join(evidence_dir, c))]
    held: dict[str, set[str]] = {}
    try:
        for folder in existing:
            for path, digests in _folder_digests(evidence_dir, folder).items():
                held.setdefault(path, set()).update(digests)
    except (OSError, tarfile.TarError, EOFError) as exc:
        return _fail(
            f"an earlier saved folder could not be read ({type(exc).__name__})"
        )
    # an earlier folder counts as covering a file only after it is verified on origin/main
    for folder in existing:
        why = _verify_folder(runner, evidence_dir, folder)
        if why:
            return _fail(why)

    def covered(p: str) -> bool:
        return digests_now[p] in held.get(stored[p], set())

    todo_untracked = [p for p in untracked if not covered(p)]
    todo_ignored = [p for p in ignored if not covered(p)]
    every = frozenset(untracked + ignored)
    patch_digests: dict[str, str] = {}
    if work is not None:
        for name, data in (
            (TRACKED_PATCH_NAME, work.working_patch),
            (STAGED_PATCH_NAME, work.staged_patch),
        ):
            if data:
                patch_digests[name] = hashlib.sha256(data).hexdigest()
    extra: dict[str, Any] = {}
    reused = existing[-1:] if reason is None else []
    if work is not None:
        live = {
            "tip": work.tip,
            "objects-digest": work.objects_digest,
            TRACKED_PATCH_NAME: patch_digests.get(TRACKED_PATCH_NAME, NO_PATCH),
            STAGED_PATCH_NAME: patch_digests.get(STAGED_PATCH_NAME, NO_PATCH),
        }
        try:
            # identities only: the bundle bytes differ from run to run and are not compared
            same = [
                (c, ident)
                for c in existing
                if (ident := _folder_identity(evidence_dir, c)) is not None
                and {k: ident[k] for k in live} == live
            ]
        except OSError as exc:
            return _fail(
                f"an earlier saved folder could not be read ({type(exc).__name__})"
            )
        reused = [same[-1][0]] if same else []
        extra = dict(
            patch_digests=patch_digests,
            bundle_digest=same[-1][1].get("bundle", "") if same else "",
            tracked_paths=work.paths, tip=work.tip, objects_digest=work.objects_digest,
        )  # fmt: skip
    if dev_digest:  # only a folder that holds these commits may stand in for them
        line = DEV_DIGEST_LINE + dev_digest
        try:
            reused = [
                c for c in reused
                if line in Path(evidence_dir, c, MANIFEST_NAME).read_text("utf-8").splitlines()
            ]  # fmt: skip
        except (OSError, ValueError) as exc:
            return _fail(
                f"an earlier saved folder could not be read ({type(exc).__name__})"
            )
    extra.update(dropped=dropped, left_in_place=left)
    free = [c for c in candidates if c not in existing]
    if reused and not todo_untracked and not todo_ignored:
        # a late drop: a dropped group no MANIFEST of this pull request names (design A11)
        late: list[str] = []
        if dropped:
            try:
                named = set().union(
                    *(_manifest_groups(evidence_dir, c) for c in existing)
                )
            except (OSError, ValueError) as exc:
                return _fail(
                    f"an earlier saved folder could not be read ({type(exc).__name__})"
                )
            late = sorted(f for f in dropped if one_line(group_of[f]) not in named)
        if not late or not free:
            n = _count_files(os.path.join(evidence_dir, reused[0]))
            line = f"VERIFIED {reused[0]} files={n}{tail}"
            # at the three-folder cap the last folder is reused and the log says so
            if late:
                say(
                    f"late drop: {_plural(len(late), 'file')} left out after the last save "
                    "named in no MANIFEST of this pull request, which already has three "
                    f"saved folders; {reused[0]} is reused"
                )
                line += f" late={len(late)}"
            return ArchiveResult(
                True, "", reused[0], n, every, line, digests_now, **extra
            )  # fmt: skip
    if not free:
        return _fail("this pull request already has three saved folders")
    folder = free[0]
    final = os.path.join(evidence_dir, folder)
    partial = os.path.join(
        os.path.dirname(final), f".{os.path.basename(final)}.partial-{os.getpid()}"
    )
    say(f"saving into {partial}")
    saved_at = (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        os.makedirs(partial)
        for rel in todo_untracked:
            source = os.path.join(worktree, rel)
            target = os.path.join(partial, "files", stored[rel])
            os.makedirs(os.path.dirname(target), exist_ok=True)
            if os.path.islink(source):  # the link is copied, never what it points at
                os.symlink(os.readlink(source), target)
            else:
                shutil.copy2(source, target)
            if digest_of(target) != digests_now[rel]:
                return _fail(f"{rel} changed after it was checked for secrets", partial)
        unshared: UnsharedSaved | None = None
        if work is not None:
            unshared = write_unshared_work(partial, work)
        # under a reason a folder with no ignored file gets no empty archive, and neither
        # does a folder that saves no file (it records dropped files only)
        parts = (
            _write_archive(partial, worktree, todo_ignored)
            if todo_ignored or (reason is None and todo_untracked)
            else []
        )
        members = list(archive_members(parts)) if parts else []
        in_archive = sorted(name for name, _digest in members)
        if in_archive != sorted(stored[p] for p in todo_ignored):
            return _fail(
                "the archive does not list the files it was made from", partial
            )
        for name, digest in members:
            if digest != digests_now[by_stored[name]]:
                return _fail(
                    f"{by_stored[name]} changed after it was checked for secrets",
                    partial,
                )
        if len(parts) == 1:
            listing = runner.run(["tar", "-tzf", parts[0]], cwd=partial)
            names = sorted(
                n for n in listing.stdout.split("\n") if n and not n.endswith("/")
            )
            if listing.returncode != 0 or names != in_archive:
                return _fail("tar could not read the archive back", partial)
        # saved-paths.txt keeps the original path, also where it is stored as .git-embedded
        saved = sorted(todo_untracked + [by_stored[n] for n in in_archive])
        sums = {os.path.basename(p): _sha256(p) for p in parts}
        if saved or reason is None:
            with open(
                os.path.join(partial, SAVED_PATHS_NAME), "w", encoding="utf-8"
            ) as handle:
                handle.write("".join(f"{p}\n" for p in saved))
            sums[SAVED_PATHS_NAME] = _sha256(os.path.join(partial, SAVED_PATHS_NAME))
        if unshared is not None:
            sums.update(unshared.sums)
        if dev_bundle:
            writer = _PartWriter(partial, ARCHIVE_PART_BYTES, DEV_BUNDLE_NAME)
            try:
                writer.write(dev_bundle)
            finally:
                writer.close()
            _settle_parts(writer)
            sums[DEV_BUNDLE_NAME] = hashlib.sha256(dev_bundle).hexdigest()
        with open(
            os.path.join(partial, MANIFEST_NAME), "w", encoding="utf-8"
        ) as handle:
            handle.write(
                _manifest(
                    facts, pr, repo_slug, saved_at, len(saved), sums, reason, unshared,
                    sorted(dropped), sorted(set(group_of.values())), skips,
                    sum(1 for f in dropped if not_saved_name(f)), dev_digest,
                )
            )  # fmt: skip
        os.makedirs(os.path.dirname(final), exist_ok=True)
        os.rename(partial, final)
    except (OSError, ValueError, tarfile.TarError) as exc:
        return _fail(f"copy failed ({type(exc).__name__})", partial)

    suffix = folder[len(base) :]
    if (
        reason is not None
    ):  # no pull request number or merge date: the label and the commit date
        date = _commit_date(facts) or ""
        message = f"{ARCHIVE_SUBJECT_PREFIX}{base.split('/')[0]}): {date} {reason} {subject}{suffix}"
    else:
        assert pr is not None
        date = (pr.merged_at or "")[:10]
        message = f"{ARCHIVE_SUBJECT_PREFIX}{base.split('/')[0]}): {date} pr{pr.number} {subject}{suffix}"
    if runner.run(["git", "add", "--", folder], cwd=evidence_dir).returncode != 0:
        return _fail("the saved folder could not be staged")
    if (
        runner.run(
            ["git", "commit", "--quiet", "-m", message], cwd=evidence_dir
        ).returncode
        != 0
    ):
        return _fail("the evidence commit failed")
    problem = _push(runner, evidence_dir)
    if problem:
        return _fail(problem)
    problem = _verify_folder(runner, evidence_dir, folder)
    if problem:
        return _fail(problem)
    n = _count_files(final)
    if unshared is not None:
        extra["bundle_digest"] = unshared.sums.get(BUNDLE_NAME, "")
    return ArchiveResult(
        True, "", folder, n, every, f"VERIFIED {folder} files={n}{tail}", digests_now,
        **extra,
    )  # fmt: skip


# --- the removal pipeline (steps 1 to 7 of "what a removal is") ------------------


@dataclass(frozen=True)
class RemovalResult:
    status: str  # removed, kept (a safe stop) or failed (a step went wrong; exit 69)
    reason: str = ""
    steps: tuple[str, ...] = ()  # what ran, in order, for the table and the log
    branch: str = ""  # branch removed, kept, or removed with the worktree
    verified: str = ""  # the VERIFIED line of the save, when there was one


def _refusal_text(text: str) -> str:
    for line in text.splitlines():
        if line.strip():
            return line.strip()[:200]
    return "no message"


def _inside(path: str, top: str) -> bool:
    real, base = os.path.realpath(path), os.path.realpath(top)
    return real == base or real.startswith(base + os.sep)


def _read_saved_item(folder: str, name: str) -> bytes:
    """One saved item of an evidence folder, its parts joined in memory ('' when absent)."""
    out = []
    for part in archive_parts(folder, name):
        with open(part, "rb") as handle:
            out.append(handle.read())
    return b"".join(out)


def _read_saved_edits(
    evidence_dir: str, saved: ArchiveResult
) -> tuple[bytes, bytes, tuple[str, ...]] | str:
    """(working patch, staged patch, paths) read back from the verified saved folder, or the
    problem text. Each patch must match the digest recorded when it was saved; an empty one
    has no file."""
    base = os.path.join(evidence_dir, saved.folder)
    try:
        patches = []
        for name in (TRACKED_PATCH_NAME, STAGED_PATCH_NAME):
            data, want = _read_saved_item(base, name), saved.patch_digests.get(name)
            if (hashlib.sha256(data).hexdigest() != want) if want else bool(data):
                return (
                    f"the saved copy of {name} could not be read back as it was saved"
                )
            patches.append(data)
        listed = _read_saved_item(base, TRACKED_PATHS_NAME)
    except OSError as exc:
        return f"the saved patches could not be read back ({type(exc).__name__})"
    paths = tuple(os.fsdecode(p) for p in listed.split(b"\n") if p)
    if paths != saved.tracked_paths:
        return f"the saved {TRACKED_PATHS_NAME} could not be read back as it was saved"
    return patches[0], patches[1], paths


def _put_edits_back(
    runner: Runner, path: str, working: bytes, staged: bytes
) -> str | None:
    """Re-apply the saved patches (the staged one with ``--cached``) unless the live edits
    already equal them. None when the edits are in place, else the problem text."""
    try:
        if _read_tracked(runner, path)[:2] == (working, staged):
            return None  # nothing was taken away
        for patch, tail in ((working, ()), (staged, ("--cached",))):
            if patch:
                done = runner.run(["git", "apply", *tail], cwd=path, stdin=patch)
                if done.returncode != 0:
                    return f"git apply failed: {_refusal_text(done.stderr)}"
        if _read_tracked(runner, path)[:2] != (working, staged):
            return "the edits put back could not be matched to the saved patches"
    except (_Refuse, RefusedCommand, OSError) as exc:
        return f"the edits could not be put back ({type(exc).__name__})"
    return None


def _shown(path: str) -> str:
    return path if path.isprintable() else repr(path)


def _record_stop(
    check: RecordCheck, say: Callable[[str], None], skips: Sequence[str] = ()
) -> tuple[str, str] | None:
    """(status, reason) when a record check stops a removal, None when it is clear.

    Files that could not be checked are a failure; a named file keeps the worktree, and
    every (file, record) pair goes to the log. ``skips`` is the run's normalized --skip
    list: only with ``SKIP_OVERRIDES_RECORD_CHECK`` does a named file under it stop
    counting (it is still logged)."""
    if check.problem or check.unread:
        why = check.problem or (
            f"{len(check.unread)} could not be read: "
            + ", ".join(_shown(p) for p in check.unread[:3])
        )
        return (
            "failed",
            "the files left out of the save could not be checked against the committed "
            f"records: {why}",
        )
    named = check.named
    if SKIP_OVERRIDES_RECORD_CHECK and skips:
        for path, record in named:
            if skip_matches(path, skips):
                say(
                    "left out by --skip, so the committed record that names it does "
                    f"not keep the worktree: {_shown(path)} (record {_shown(record)})"
                )
        named = tuple(pair for pair in named if not skip_matches(pair[0], skips))
    if not named:
        return None
    for path, record in named:
        say(
            f"left out of the save and named by a committed record: {_shown(path)} "
            f"(record {_shown(record)})"
        )
    path, record = named[0]
    more = len(named) - 1
    return (
        "kept",
        f"{_shown(path)} is left out of the save and the committed record "
        f"{_shown(record)} holds its SHA-256"
        + (f" ({more} more such file{'s' if more != 1 else ''})" if more else "")
        + f"; copy it into {SPOOL_PREFIX} (always saved) or delete it, then run again",
    )


def _archive_record_lines(
    runner: Runner, worktree: str, saved: ArchiveResult
) -> list[str]:
    """What the save-only archive action prints about left-out files a committed record
    names. It deletes nothing, so these lines only tell what ``retire`` will do."""
    try:
        check = check_left_out_records(runner, worktree, saved.dropped, saved.digests)
    except OSError as exc:
        check = RecordCheck(problem=type(exc).__name__)
    if check.problem or check.unread:
        return [
            "note: the files left out of the save could not be checked against the "
            "committed records; retire checks them again and keeps this worktree if it "
            "cannot"
        ]
    if not check.named:
        return []
    return [
        f"left out of the save and named by a committed record: {_shown(path)} "
        f"(record {_shown(record)})"
        for path, record in check.named
    ] + [
        "retire will keep this worktree until each of these files is copied into "
        f"{SPOOL_PREFIX} or deleted"
    ]


def _left_out_changed(
    worktree: str, rel: str, seen: Mapping[str, tuple[int, int, int]]
) -> bool:
    """True when ``rel`` is not the file the record check saw (size, time, inode) or cannot
    be read now. Known limit: a rewrite that restores all three is not seen."""
    try:
        return _lstat_signature(os.path.join(worktree, rel))[1] != seen.get(rel)
    except OSError:
        return True


def _count_local(runner: Runner, path: str) -> int | None:
    """Commits on no remote ref, read from the refs as they are now (no fetch)."""
    res = runner.run(
        ["git", "rev-list", "--count", "HEAD", "--not", "--remotes"], cwd=path
    )
    text = res.stdout.strip()
    return int(text) if res.returncode == 0 and text.isdigit() else None


def remove_worktree(
    runner: Runner,
    inp: RuleInputs,
    pr: PullRequest | None,
    evidence_dir: str,
    evidence_repo: str,
    proc_root: str = "/proc",
    log: Callable[[str], None] | None = None,
    reason: str | None = None,
    before_removal: Callable[[str, Mapping[str, str]], str | None] | None = None,
    skip: Sequence[str] = (),
) -> RemovalResult:
    """Remove one removable worktree, step by step; every step fails closed (apply only).

    Callers run this only under ``--apply``. A worktree that is not removable by the nine
    rules is refused here too, so a tracked edit or a commit after the pull request is never
    archived, never has terminals closed and is never cleared.

    ``before_removal(worktree path, save digests)`` is the one last check of a caller that has
    something to settle before the worktree goes (the decision ledger's final copy and compare). It
    runs right after the re-check, before the tracked edits are restored and before the clear, and
    returns None to go on or the reason to keep the worktree.

    ``reason`` is the --as label (``retire`` only; ``prune`` never passes one). With it no
    merged pull request is needed: the save always runs and holds the tracked edits as
    patches and the local-only commits as a bundle, the re-check compares HEAD, the changed
    paths and the local commit count with the save, and the tracked edits are restored
    (``git restore``) before the worktree is removed without ``--force``. They are put back
    from the saved patches when a later step fails.

    ``skip`` is a person's --skip list (``retire`` only; ``prune`` never passes one), handed
    to the save. With no save to run, any skip matches nothing and refuses before any step.

    A file the save left out is deleted with the saved files, unless a committed record under
    ``.dev/tasks`` holds its SHA-256 (issue 1740): right after the save, before any terminal
    is closed, ``check_left_out_records`` reads the left-out files, and a named file keeps the
    worktree (the reason and the log name the file and the record). Files that cannot be
    checked stop the removal as failed. A left-out file that changed while the terminals
    closed is checked again in the re-check.
    """
    say = log or (lambda _m: None)
    steps: list[str] = []
    facts, orca = inp.facts, inp.orca
    wt = facts.worktree
    if facts.dev.module:
        # read again with fresh remote refs: a deleted remote branch no longer holds work
        fresh = dataclasses.replace(facts, state=copy.deepcopy(facts.state))
        apply_dev_state(
            runner, fresh, read_dev_state(runner, wt.path, facts.git_dir, fetch=True)
        )
        inp, facts = dataclasses.replace(inp, facts=fresh), fresh
    if (reason is not None or _needs_save(facts)) and inp.save_state == SAVE_NOT_NEEDED:
        inp = dataclasses.replace(inp, save_state=SAVE_NEEDED)
    if reason is not None and inp.reason != reason:
        inp = dataclasses.replace(inp, reason=reason)
    first = decide(inp)
    if first.decision != "removable":
        return RemovalResult("failed" if first.unread else "kept", first.reason)
    main_checkout = wt.repo_path
    if _inside(main_checkout, wt.path):
        return RemovalResult(
            "failed", "the repo folder is inside the worktree; run from outside it"
        )

    # 1. save
    verified, digests = "", {}
    # cleared with the saved files, once no committed record names one of them
    dropped: frozenset[str] = frozenset()
    seen: Mapping[
        str, tuple[int, int, int]
    ] = {}  # each left-out path when it was checked
    saved: ArchiveResult | None = None
    local_before: int | None = None
    if reason is not None or _needs_save(facts):
        if (
            reason is not None
        ):  # the save reads the worktree with git, so it is registered
            runner.register_worktree(wt.path)
        saved = archive_worktree(
            runner, facts, pr, evidence_dir, evidence_repo, log=say, reason=reason,
            skip=skip,
        )  # fmt: skip
        if not saved.ok:
            return RemovalResult("failed", saved.reason, tuple(steps))
        # shortcut: the record check reads this repository's records only; search the .dev
        # repository too once left-out .dev files are common
        unchecked = [p for p in saved.dropped if p.startswith(".dev/")]
        if facts.dev.declared and unchecked:
            return RemovalResult(
                "kept",
                f".dev: {len(unchecked)} files left out of the save cannot be checked "
                "against committed records; copy or delete them, then run again",
                tuple(steps),
                verified=saved.verified,
            )
        # a left-out file that a committed record names is never deleted (issue 1740)
        records = check_left_out_records(runner, wt.path, saved.dropped, saved.digests)
        skips = normalize_skips(skip)
        stopped = _record_stop(records, say, skips)
        if stopped is not None:
            return RemovalResult(*stopped, tuple(steps), verified=saved.verified)
        seen = records.seen
        runner.register_saved(wt.path, sorted(saved.saved_paths))
        runner.register_dropped(wt.path, sorted(saved.dropped))
        verified, digests, dropped = saved.verified, saved.digests, saved.dropped
        steps.append(f"saved: {verified}")
        if (
            reason is not None
        ):  # what the re-check compares with, read once the save is done
            local_before = _count_local(runner, wt.path)
            if local_before is None:
                return RemovalResult(
                    "failed",
                    "re-check failed: the local commits could not be counted after the save",
                    tuple(steps),
                    verified=verified,
                )
    elif skip:
        # no save runs, so a skip names no file to save: refuse as the save would
        try:
            why = f"--skip {normalize_skips(skip)[0]} matches no file to save"
        except ValueError as exc:
            why = str(exc)
        return RemovalResult("failed", _fail(why).reason)

    # 2. close the Orca terminals, only now: every rule passed and the save is verified
    if orca is not None and orca.live_terminal_count > 0:
        runner.authorize_close(orca.selector)
        closed = runner.run(
            ["orca", "terminal", "close", "--worktree", orca.selector, "--all"]
        )
        if (
            closed.returncode != 0
            or "unverifiable" in (closed.stdout + closed.stderr).lower()
        ):
            return RemovalResult(
                "failed",
                "Orca terminal close not confirmed",
                tuple(steps),
                verified=verified,
            )
        steps.append("closed Orca terminals")

    # 3. check again: a terminal may have been working
    # A fact that cannot be read is a lookup failure (failed, exit 69); a fact that was read
    # and differs is a change (kept).
    again = gather_facts(runner, wt, orca, proc_root=proc_root)
    unreadable = ""
    if not again.present:
        unreadable = "the folder could not be read"
    elif again.state is None:
        unreadable = "git status could not be read"
    elif again.head is None:
        unreadable = "HEAD could not be read"
    else:
        for p in sorted(digests):
            saved_path = os.path.join(wt.path, p)
            if os.path.lexists(saved_path) and _safe_sha(saved_path) is None:
                unreadable = "a saved file could not be read"
                break
    if unreadable:
        return RemovalResult(
            "failed",
            f"re-check failed: {unreadable} after the terminals were closed",
            tuple(steps),
            verified=verified,
        )
    changed = (
        again.state != facts.state
        or again.dev != facts.dev
        or again.head != facts.head
        or any(
            p in digests and _safe_sha(os.path.join(wt.path, p)) != digests[p]
            for p in digests
        )
    )
    # a left-out file that is no longer what was checked is checked again: it is a change
    # only when a committed record names its new contents or it cannot be checked
    rewritten = [p for p in sorted(dropped) if _left_out_changed(wt.path, p, seen)]
    if rewritten:
        assert saved is not None
        if (
            _record_stop(
                check_left_out_records(runner, wt.path, rewritten, saved.digests),
                say,
                normalize_skips(skip),
            )
            is not None
        ):
            changed = True
    if reason is not None:
        # a new or moved commit, or a path changed since the save, is a change
        assert saved is not None
        try:
            paths_now = _read_tracked(runner, wt.path)[2]
            local_now = _count_local(runner, wt.path)
        except (_Refuse, RefusedCommand) as exc:
            return RemovalResult(
                "failed", f"re-check failed: {exc}", tuple(steps), verified=verified
            )
        if local_now is None:
            return RemovalResult(
                "failed",
                "re-check failed: the local commits could not be counted",
                tuple(steps),
                verified=verified,
            )
        moved = (
            again.head != saved.tip
            or paths_now != saved.tracked_paths
            or local_now != local_before
        )
        unchanged = not (changed or moved)
    else:
        assert pr is not None
        after = commits_after_pr(runner, wt.path, again.head, pr.head_oid)
        if after.relation == "unknown":
            return RemovalResult(
                "failed",
                f"re-check failed: {after.reason}",
                tuple(steps),
                verified=verified,
            )
        unchanged = not changed and after.relation in ("same", "ancestor")
    if not unchanged:
        return RemovalResult(
            "kept",
            "changed since the terminals were closed",
            tuple(steps),
            verified=verified,
        )
    scan = scan_processes(proc_root)
    if not scan.ok:
        return RemovalResult(
            "failed",
            f"in use: the process scan failed ({scan.failure})",
            tuple(steps),
            verified=verified,
        )
    if processes_inside(scan, wt.path):
        return RemovalResult(
            "kept",
            "a process is still inside after its Orca terminals were closed",
            tuple(steps),
            verified=verified,
        )
    steps.append("checked again")
    if before_removal is not None:
        refused = before_removal(wt.path, digests)
        if refused:
            return RemovalResult("kept", refused, tuple(steps), verified=verified)

    # restore the tracked edits, so the worktree can go without --force. Only the verified
    # saved copy is allowed to stand in for them: the live patches must equal it.
    held: tuple[bytes, bytes] | None = (
        None  # the saved patches, when they were taken away
    )
    if reason is not None:
        assert saved is not None
        read_back = _read_saved_edits(evidence_dir, saved)
        if isinstance(read_back, str):
            return RemovalResult("failed", read_back, tuple(steps), verified=verified)
        working, staged, saved_paths = read_back
        if (
            working or staged
        ):  # skipped only when there is no tracked edit and no staged change
            try:
                live = _read_tracked(runner, wt.path)[:2]
            except (_Refuse, RefusedCommand) as exc:
                return RemovalResult(
                    "failed", f"re-check failed: {exc}", tuple(steps), verified=verified
                )
            if live != (working, staged):
                return RemovalResult(
                    "kept",
                    "the tracked edits changed since they were saved",
                    tuple(steps),
                    verified=verified,
                )
            runner.register_saved(wt.path, list(saved_paths))
            held = (working, staged)
            restored = runner.run(
                ["git", "restore", *_RESTORE_HEAD, *saved_paths], cwd=wt.path
            )
            if restored.returncode != 0:
                where = f"{saved.folder}/{TRACKED_PATCH_NAME}"
                back = _put_edits_back(runner, wt.path, working, staged)
                return RemovalResult(
                    "failed",
                    f"restoring the tracked edits failed: {_refusal_text(restored.stderr)}; "
                    + (
                        "the edits are still in the worktree"
                        if back is None
                        else f"the edits could not be put back ({back}); saved patch {where}"
                    ),
                    tuple(steps),
                    verified=verified,
                )
            steps.append(f"restored {len(saved_paths)} tracked paths")

    dev_dropped = False

    def failed_after_restore(why: str) -> RemovalResult:
        """A step after the restore failed: the saved patches are re-applied, and the result
        names the saved folder and patch, which would otherwise be the only copy."""
        if dev_dropped and saved is not None:
            why += f"; the .dev checkout is already gone, its saved work is in {saved.folder}"
        if held is None:
            return RemovalResult("failed", why, tuple(steps), verified=verified)
        assert saved is not None
        names = ", ".join(
            f"{saved.folder}/{n}"
            for n in (TRACKED_PATCH_NAME, STAGED_PATCH_NAME)
            if n in saved.patch_digests
        )
        back = _put_edits_back(runner, wt.path, *held)
        outcome = (
            "the tracked edits were put back from the saved patches"
            if back is None
            else f"the tracked edits could NOT be put back ({back})"
        )
        return RemovalResult(
            "failed",
            f"{why}; {outcome}; saved patch: {names}",
            tuple(steps),
            verified=verified,
        )

    try:
        # a left-out file that failed dropped_path_ok is never cleared: keep the worktree
        left = sorted(saved.left_in_place) if saved is not None else []
        if left:
            return failed_after_restore(
                f"{len(left)} files could not be cleared: "
                + ", ".join(p if p.isprintable() else repr(p) for p in left[:3])
            )
        # 4. clear exactly the saved files and the files left out of the save
        paths = sorted(digests) + sorted(dropped)
        if facts.dev.declared:  # git clean cannot reach into a submodule
            paths = [p for p in paths if not p.startswith(".dev/")]
        if paths:
            stdin = b"".join(
                p.encode("utf-8", "surrogateescape") + b"\0" for p in paths
            )
            cleared = runner.run(
                ["xargs", "-0", "git", "clean", "-f", "-x", "--"],
                cwd=wt.path,
                stdin=stdin,
            )
            if cleared.returncode != 0:
                return failed_after_restore(
                    f"clearing the saved files failed: {_refusal_text(cleared.stderr)}"
                )
            steps.append(
                f"cleared {len(digests)} saved files"
                + (f" and {len(dropped)} files left out of the save" if dropped else "")
            )

        if (
            facts.dev.declared
        ):  # a staged .dev pointer makes git refuse the removal (t1 C21)
            runner.authorize_dev_drop(wt.path, main_checkout)
            unstaged = runner.run(
                ["git", "restore", "--staged", "--", ".dev"], cwd=wt.path
            )
            if unstaged.returncode != 0:
                return failed_after_restore(
                    f"unstaging .dev failed: {_refusal_text(unstaged.stderr)}"
                )
        if facts.dev.fetched or facts.dev.module:
            dev_dropped = True  # from here on a part of it may be gone
            problem = _drop_dev_checkout(runner, wt.path, main_checkout, facts.dev, say)
            if problem:
                return failed_after_restore(problem)
            steps.append("removed this worktree's .dev checkout")

        # 5. remove the worktree
        if orca is not None:
            removal = runner.run(
                ["orca", "worktree", "rm", "--worktree", orca.selector],
                cwd=main_checkout,
            )
        else:
            removal = runner.run(
                ["git", "worktree", "remove", wt.path], cwd=main_checkout
            )
        if removal.returncode != 0:
            why = _refusal_text(removal.stderr or removal.stdout)
            return failed_after_restore(f"removal refused: {why}")
    except (OSError, RefusedCommand) as exc:
        if held is None:
            raise  # nothing was taken from the worktree; the caller reports it
        return failed_after_restore(f"{type(exc).__name__} while removing")
    steps.append("removed the worktree")

    # 6. the local branch, with -d only
    branch_note = _remove_branch(runner, main_checkout, wt.branch)
    steps.append(f"branch: {branch_note}")

    # 7. read back
    problem = _read_back(runner, wt, orca, main_checkout)
    if problem:
        return RemovalResult("failed", problem, tuple(steps), branch_note, verified)
    steps.append("read back")
    return RemovalResult("removed", "", tuple(steps), branch_note, verified)


def _drop_dev_checkout(
    runner: Runner, worktree: str, main_checkout: str, dev: DevState,
    say: Callable[[str], None],
) -> str | None:  # fmt: skip
    """Drop this worktree's own .dev checkout and modules/.dev, so that git removes the
    worktree without force (t1 C08, C16). The caller has saved and re-checked everything.
    None when done, else why not."""
    if dev.fetched:
        runner.authorize_dev_drop(worktree, main_checkout)
        done = runner.run(["git", "submodule", "deinit", "-f", ".dev"], cwd=worktree)
        if done.returncode != 0:
            return f"git submodule deinit failed: {_refusal_text(done.stderr)}"
        # deinit also unregisters .dev for every other worktree (t1 C19)
        if (
            runner.run(
                ["git", "submodule", "init", ".dev"], cwd=main_checkout
            ).returncode
            != 0
        ):
            say(
                "run `git submodule init .dev` in the main checkout to register .dev again"
            )
    if not dev.module:
        return None
    git_dir = os.path.dirname(os.path.dirname(dev.module))
    modules = os.path.dirname(dev.module)
    if (
        os.path.basename(os.path.dirname(git_dir)) != "worktrees"
        or os.path.realpath(dev.module) != dev.module
    ):
        return f"{dev.module} is not a linked worktree's own .dev git folder"
    shutil.rmtree(dev.module)
    if not os.listdir(modules):
        os.rmdir(modules)
    return None


def _safe_sha(path: str) -> str | None:
    try:
        return digest_of(path)
    except OSError:
        return None


def _remove_branch(runner: Runner, main_checkout: str, branch: str | None) -> str:
    if not branch:
        return "none"
    listed = runner.run(["git", "branch", "--list", branch], cwd=main_checkout)
    if listed.returncode == 0 and not listed.stdout.strip():
        return "removed with the worktree"
    res = runner.run(["git", "branch", "-d", branch], cwd=main_checkout)
    if res.returncode == 0:
        return "removed"
    if "not fully merged" in res.stderr.lower():
        return "kept (not fully merged, as after a squash merge)"
    return f"kept ({_refusal_text(res.stderr)})"


def _read_back(
    runner: Runner, wt: GitWorktree, orca: OrcaWorktree | None, main_checkout: str
) -> str | None:
    """None when the folder is gone and neither git nor Orca lists the worktree."""
    if os.path.exists(wt.path):
        return "removed in git but the folder is still there"
    listed = runner.run(["git", "worktree", "list", "--porcelain"], cwd=main_checkout)
    if listed.returncode != 0:
        return "read back failed: git worktree list failed"
    gone = os.path.normpath(wt.path)
    if any(
        os.path.normpath(e.path) == gone
        for e in parse_worktree_porcelain(listed.stdout, main_checkout)
    ):
        return "removed but git still lists the worktree"
    seen = runner.run(["orca", "worktree", "list", "--json"], cwd=main_checkout)
    if seen.returncode != 0:
        return "read back failed: orca worktree list failed"
    # judged for every worktree, also one Orca did not list before the removal
    still = orca_lists(
        seen.stdout, wt.path, orca.worktree_id if orca is not None else ""
    )
    if still is None:
        return "read back failed: the orca worktree list could not be read"
    return "removed in git but still listed in Orca" if still else None


def orca_lists(text: str, path: str, worktree_id: str) -> bool | None:
    """Does an ``orca worktree list --json`` reply hold this worktree? None: unreadable.

    Paths and ids are compared for equality, never as text, so a sibling whose name starts
    with this one's is not mistaken for it.
    """
    try:
        doc = json.loads(text)
    except (ValueError, TypeError):
        return None
    if isinstance(doc, dict) and doc.get("ok") is False:
        return None  # an Orca error reply cannot be read as "not listed"
    wanted = {os.path.normpath(path), os.path.realpath(path)}
    stack: list[Any] = [doc]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            for key, value in node.items():
                if (
                    key in ("path", "worktreeId", "id")
                    and isinstance(value, str)
                    and value
                ):
                    if worktree_id and value == worktree_id:
                        return True
                    if os.path.normpath(value) in wanted:
                        return True
                stack.append(value)
        elif isinstance(node, list):
            stack.extend(node)
    return False


# --- command line ----------------------------------------------------------


def settings(env: Mapping[str, str]) -> dict[str, object]:
    raw = env.get("WORKTREE_CLEANUP_IDLE_DAYS", "")
    try:
        idle = int(raw) if raw else IDLE_DAYS_DEFAULT
    except ValueError:
        idle = IDLE_DAYS_DEFAULT
    return {
        "idle_days": max(idle, 0),
        "evidence_repo": env.get("RUN_EVIDENCE_REPO", EVIDENCE_REPO_DEFAULT),
        "evidence_dir": os.path.expanduser(
            env.get("RUN_EVIDENCE_DIR", EVIDENCE_DIR_DEFAULT)
        ),
    }


REASON_FIXED = ("oneoff", "abandoned", "cancelled", "detached")
REASON_PR_RE = re.compile(r"(closed|landed)-pr[0-9]+")


def parse_reason(text: str) -> str:
    """Return the --as label if it is one of the allowed ones, else raise a usage error."""
    if text in REASON_FIXED or REASON_PR_RE.fullmatch(text):
        return text
    raise argparse.ArgumentTypeError(
        f"invalid reason {text!r}: use one of {', '.join(REASON_FIXED)}, closed-pr<N>, landed-pr<N>"
    )


def parse_skip(text: str) -> str:
    """argparse ``type`` for --skip: the canonical path, or a usage error (exit 64)."""
    try:
        return normalize_skips([text])[0]
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from None


class UsageParser(argparse.ArgumentParser):
    """Every usage error exits with EXIT_USAGE (64) instead of argparse's status 2."""

    def error(self, message: str):
        self.print_usage(sys.stderr)
        self.exit(EXIT_USAGE, f"{self.prog}: error: {message}\n")


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = UsageParser(
        prog="worktree_cleanup",
        description=(
            "Remove git worktrees of our own repos once their work is finished. "
            "Nothing is removed unless --apply is given. archive is the one verb that "
            "writes without it: it saves to the evidence repo and removes nothing."
        ),
        epilog="Flags of every verb: --apply (really remove) and --out DIR (table files and locks).",
    )
    sub = parser.add_subparsers(
        dest="verb", required=True, metavar="{" + ",".join(VERBS) + "}"
    )
    sub.add_parser(
        "list", help="print the table of every worktree; never removes anything"
    )
    p_archive = sub.add_parser(
        "archive",
        help="save one worktree's .dev files to the evidence repo (writes there with or without --apply); never removes anything",
        description=(
            "Save the untracked and ignored .dev files of one merged worktree to the "
            "evidence repo and check the copy against GitHub; removes nothing. "
            "Without --as the worktree needs a merged pull request. With --as <label> a "
            "person states why a worktree with no merged pull request is finished: "
            "tracked edits are then saved as patches and commits on no remote branch "
            "as a bundle, and a worktree with a secret in them is refused."
        ),
    )
    p_archive.add_argument("worktree", help="worktree path or unique folder name")
    p_retire = sub.add_parser(
        "retire", help="remove one worktree whose work is safe (needs --apply)"
    )
    p_retire.add_argument("worktree", help="worktree path or unique folder name")
    for p in (p_archive, p_retire):
        p.add_argument(
            "--as",
            dest="reason",
            type=parse_reason,
            default=None,
            metavar="LABEL",
            help="why the worktree is finished without a merged pull request: "
            + ", ".join(REASON_FIXED)
            + ", closed-pr<N> or landed-pr<N>",
        )
        p.add_argument(
            "--skip",
            action="append",
            type=parse_skip,
            default=None,
            metavar="PATH",
            help="for a person only: leave this worktree-relative file or folder out of "
            "the save (it is deleted at retire unless a committed file under .dev/tasks/ "
            "holds its SHA-256: then the worktree is kept and the run names the file and "
            "the record; an empty file and a file whose contents are also in the saved "
            "copy do not count; copy it into .dev/evidence/ or delete it, then run "
            "again); repeat for more; a path that matches no file to save refuses",
        )
    sub.add_parser(
        "prune",
        help="run the same decision for every worktree (removes only with --apply)",
    )
    for p in sub.choices.values():
        p.add_argument(
            "--apply",
            action="store_true",
            help="actually remove; without it nothing is removed",
        )
        p.add_argument(
            "--out",
            type=Path,
            default=None,
            help=f"folder for the table files and locks (default {DEFAULT_OUT}); never inside a worktree",
        )
    return parser.parse_args(argv)


# --- the four verbs ------------------------------------------------------------


@dataclass
class Entry:
    """One worktree with everything its decision rests on."""

    inp: RuleInputs
    pr: PullRequest | None
    decision: Decision
    repo_name: str


@dataclass
class Found:
    worktrees: list[tuple[GitWorktree, OrcaWorktree | None]]
    notes: list[str]
    failures: list[str]
    orca_known: bool = True  # False when the Orca worktree list could not be read


def _current_repo(runner: Runner, cwd: str) -> OrcaRepo | None:
    """The main checkout of the repo the script was started in, or None."""
    res = runner.run(["git", "rev-parse", "--git-common-dir"], cwd=cwd)
    if res.returncode != 0 or not res.stdout.strip():
        return None
    common = os.path.normpath(os.path.join(cwd, res.stdout.strip()))
    top = os.path.dirname(common) if os.path.basename(common) == ".git" else common
    return OrcaRepo("current", top, os.path.basename(top))


def find_worktrees(runner: Runner, cwd: str) -> Found:
    """Every git worktree of every repo Orca knows (or the current repo when it knows none)."""
    notes: list[str] = []
    failures: list[str] = []
    repos_read = read_orca_repos(runner)
    if repos_read.ok and repos_read.items:
        repos = list(repos_read.items)
    else:
        current = _current_repo(runner, cwd)
        if current is None:
            why = repos_read.unavailable if not repos_read.ok else "Orca lists no repos"
            failures.append(f"{why}, and the current folder is not a git checkout")
            return Found([], notes, failures)
        repos, note = repos_or_current(repos_read, current)
        notes.append(note)
    listed = read_orca_worktrees(runner)
    by_path: dict[str, OrcaWorktree] = {}
    if listed.ok:
        by_path = {os.path.realpath(w.path): w for w in listed.items}
    else:
        notes.append(
            f"{listed.unavailable}; no worktree can be removed while Orca cannot be read"
        )
    found = discover_worktrees(runner, repos)
    failures.extend(found.failures)
    pairs = [(wt, by_path.get(os.path.realpath(wt.path))) for wt in found.worktrees]
    return Found(pairs, notes, failures, orca_known=listed.ok)


def _read_reason_pr(
    runner: Runner, repo_slug: str, label: str
) -> tuple[PullRequest | None, str]:
    """(pull request N, failure) for closed-pr<N> / landed-pr<N>; a number gh does not
    know is (None, "") so the rule can say so, any other failure is an unread fact."""
    number = label.partition("-pr")[2]
    res = _gh(
        runner,
        ["pr", "view", number, "--repo", repo_slug, "--json", PR_JSON_FIELDS],
    )
    if res.returncode != 0:
        if _not_found(res):
            return None, ""
        return None, f"gh pr view failed: {_first_line(res.stderr)}"
    try:
        doc = json.loads(res.stdout)
    except (ValueError, TypeError):
        doc = None
    rows = parse_pull_requests(json.dumps([doc])) if isinstance(doc, dict) else None
    if not rows:
        return None, "gh pr view gave an unreadable reply"
    return dataclasses.replace(rows[0], number=int(number)), ""


def _count_local_commits(
    runner: Runner, path: str, fetch: bool
) -> tuple[int | None, str]:
    """(commits on no remote ref, failure). The fetch updates local remote-tracking refs
    only; without ``fetch`` (a dry run) the count reads the refs fetched last time."""
    try:
        if fetch:
            done = runner.run(["git", "fetch", "--prune", "origin"], cwd=path)
            if done.returncode != 0:
                return None, f"git fetch failed: {_first_line(done.stderr)}"
        res = runner.run(
            ["git", "rev-list", "--count", "HEAD", "--not", "--remotes"], cwd=path
        )
    except RefusedCommand as exc:
        return None, f"refused: {exc}"
    text = res.stdout.strip()
    if res.returncode != 0 or not text.isdigit():
        return None, "git rev-list could not count them"
    return int(text), ""


def assess(
    runner: Runner,
    cfg: Mapping[str, object],
    wt: GitWorktree,
    orca: OrcaWorktree | None,
    scan: ProcScan,
    now: float,
    own_paths: Sequence[str],
    orca_known: bool = True,
    reason: str | None = None,
    fetch: bool = False,
    proc_root: str = "/proc",
) -> Entry:
    """Read every fact of one worktree and apply the nine rules.

    ``reason`` is the --as label; with it, pull request N of a closed-pr<N> or landed-pr<N>
    label is read, and the local-only commits are counted (after a ``git fetch --prune
    origin`` when ``fetch`` is true, else from the refs fetched last time).
    """
    facts = gather_facts(runner, wt, orca, proc_root=proc_root)
    inp = RuleInputs(
        facts=facts,
        now=now,
        idle_floor_days=int(cfg["idle_days"]),  # type: ignore[call-overload]
        orca=orca,
        procs=scan,
        own_folder=is_own_folder(wt.path, own_paths),
        orca_known=orca_known,
        reason=reason,
    )
    pr: PullRequest | None = None
    repo_name = os.path.basename(wt.repo_path.rstrip("/"))
    if _rule1(inp) is None and facts.origin is not None:
        slug = f"{facts.origin.owner}/{facts.origin.repo}"
        repo_name = facts.origin.repo
        lookup = find_pull_request(runner, slug, wt.branch)
        landed = after = None
        if lookup.ok and lookup.pr is not None:
            pr = lookup.pr
            if pr.state == "MERGED":
                landed = landed_check(runner, slug, pr.number, wt.repo_path)
                after = commits_after_pr(runner, wt.path, facts.head, pr.head_oid)
        refs = read_orca_references(runner, orca.selector) if orca else None
        reason_pr, pr_failure = None, ""
        if reason and REASON_PR_RE.fullmatch(reason):
            reason_pr, pr_failure = _read_reason_pr(runner, slug, reason)
        issues = collect_issues(
            runner, slug, pr, wt.branch, wt.path, orca, refs, also=reason_pr
        )
        if reason and not lookup.ok:
            # the own pull request could not be read, so its issues are unknown
            issues = dataclasses.replace(
                issues,
                failures=(*issues.failures, f"issue lookup failed: {lookup.reason}"),
            )
        inp = dataclasses.replace(
            inp, pr_lookup=lookup, landed=landed, after=after, issues=issues
        )
        if reason:
            count, count_failure = _count_local_commits(runner, wt.path, fetch)
            inp = dataclasses.replace(
                inp,
                reason_pr=reason_pr,
                reason_pr_failure=pr_failure,
                local_commits=count,
                local_failure=count_failure,
                fetched=fetch,
            )
        # read last: the fetch above drops remote-tracking branches deleted on GitHub
        inp = dataclasses.replace(
            inp, shadow=read_shadow_state(runner, wt.path, facts.dev)
        )
    # a stated reason saves tracked edits and local-only commits too, so the save is needed
    if reason or _needs_save(facts):
        inp = dataclasses.replace(inp, save_state=SAVE_NEEDED)
    return Entry(inp, pr, decide(inp), repo_name)


def _assess_all(
    runner: Runner,
    cfg: Mapping[str, object],
    found: Found,
    now: float,
    proc_root: str,
    cwd: str,
) -> list[Entry]:
    scan = scan_processes(proc_root)
    own = [cwd, os.path.abspath(__file__)]
    return [
        assess(
            runner, cfg, wt, orca, scan, now, own, found.orca_known, proc_root=proc_root
        )
        for wt, orca in found.worktrees
    ]


def resolve_selector(
    found: Found, selector: str
) -> tuple[tuple[GitWorktree, OrcaWorktree | None] | None, str]:
    """A worktree by path or by unique folder name: (match, problem)."""
    real = os.path.realpath(os.path.expanduser(selector))
    by_path = [p for p in found.worktrees if os.path.realpath(p[0].path) == real]
    if by_path:
        return by_path[0], ""
    named = [
        p
        for p in found.worktrees
        if os.path.basename(p[0].path.rstrip("/")) == selector
    ]
    if len(named) == 1:
        return named[0], ""
    if named:
        return None, f"{selector} matches {len(named)} worktrees; give the full path"
    # REPO/FOLDER: the repo folder's name and the worktree folder's name, case-sensitive
    parts = selector.rstrip("/").split("/")
    if len(parts) == 2 and all(parts):
        pair = [
            p
            for p in found.worktrees
            if os.path.basename(p[0].repo_path.rstrip("/")) == parts[0]
            and os.path.basename(p[0].path.rstrip("/")) == parts[1]
        ]
        if len(pair) == 1:
            return pair[0], ""
        if pair:
            return None, f"{selector} matches {len(pair)} worktrees; give the full path"
    return None, f"{selector} is not a git worktree of one of our repos"


class RepoLocks:
    """One lock file per repo in the output folder (flock, non-blocking). Files are never deleted."""

    def __init__(self, out: Path) -> None:
        self.out = out
        self._held: dict[str, Any] = {}
        self.error = ""  # why the last acquire failed, when it was not a held lock

    def acquire(self, repo_path: str) -> bool:
        import fcntl

        key = os.path.realpath(repo_path)
        if key in self._held:
            return True
        self.error = ""
        name = "lock-" + hashlib.sha256(key.encode()).hexdigest()[:12] + ".lock"
        try:
            self.out.mkdir(parents=True, exist_ok=True)
            handle = open(self.out / name, "a")
        except OSError as exc:
            self.error = (
                f"lock could not be taken: {exc.strerror or type(exc).__name__}"
            )
            return False
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            handle.close()
            return False
        self._held[key] = handle
        return True

    def release_all(self) -> None:
        for handle in self._held.values():
            handle.close()  # closing drops the lock; the file stays
        self._held.clear()


def _command_log(runner: Runner) -> list[dict[str, Any]]:
    return [
        {"argv": c.argv, "cwd": c.cwd, "stdin_paths": c.stdin_paths}
        for c in runner.commands
    ]


def _has_ledger(worktree: str) -> bool:
    """True when ``<worktree>/.dev/decisions`` holds a ``.jsonl`` file (the decision ledger)."""
    try:
        names = os.listdir(os.path.join(worktree, LEDGER_DIR))
    except OSError:
        return False
    return any(n.endswith(".jsonl") for n in names)


def _retire_copy(
    runner: Runner, worktree: str, cwd: str, annotate: bool = False
) -> str | None:
    """None when ``superclaude asks retire-copy`` exits 0, else why it did not. A missing ``uv``
    (exit 127), a refusal of the runner and every nonzero exit are the same answer: not proven."""
    try:
        res = runner.run(retire_copy_argv(worktree, annotate), cwd=cwd)
    except RefusedCommand as exc:
        return f"refused: {exc}"
    if res.returncode == 0:
        return None
    try:
        said = json.loads(res.stdout).get("reason")
    except (ValueError, TypeError, AttributeError):
        said = None
    return f"retire-copy exit {res.returncode}: {said or _first_line(res.stderr) or 'no reason given'}"


def _ledger_guard(
    runner: Runner,
    cwd: str,
    held: list[Any],
    worktree: str,
    digests: Mapping[str, str],
) -> str | None:
    """The final compare of the decision ledger, called by ``remove_worktree`` after its re-check.

    Runs the retire copy again (a line appended after the first call reaches the mirror), and then,
    with that process finished, takes an exclusive ``flock`` on the ledger's lock file, which every
    writer takes: a writer now waits ten seconds and gets ``lock_timeout``, so no line reaches a
    source before the removal. The locks go into ``held`` for the caller to release after the
    removal. Refuses (returns the reason) unless every ``.jsonl`` file of the folder was saved and is
    still what was saved. Standard library only; this script cannot import the package.
    """
    import fcntl

    why = _retire_copy(runner, worktree, cwd)
    if why:
        return f"ledger not copied: {why}"
    folder = os.path.join(worktree, LEDGER_DIR)
    lock_path = os.path.join(folder, LEDGER_LOCK)
    if os.path.lexists(lock_path):
        handle = open(lock_path, "a")
        held.append(handle)  # closed by the caller even when the lock is not taken
        deadline = time.monotonic() + LEDGER_LOCK_WAIT_S
        while True:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if time.monotonic() >= deadline:
                    return f"ledger lock {lock_path} is held by a writer"
                time.sleep(0.05)
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".jsonl"):
            continue
        rel = os.path.join(LEDGER_DIR, name)
        if rel not in digests:
            return f"{rel} was not in the saved copy"
        if _safe_sha(os.path.join(worktree, rel)) != digests[rel]:
            return f"{rel} changed after the save"
    return None


def _apply_removal(
    runner: Runner,
    cfg: Mapping[str, object],
    entry: Entry,
    locks: RepoLocks,
    proc_root: str,
    note: Callable[[str], None],
    reason: str | None = None,
    skip: Sequence[str] = (),
) -> tuple[str, str, str]:
    """(status, reason, saved copy cell) for one removable worktree under --apply.

    ``reason`` is the --as label of ``retire`` and ``skip`` its --skip list; ``prune``
    passes neither.

    A worktree whose ``.dev/decisions`` holds a ledger source first has it copied to its mirror
    in the Coordinator checkout (``superclaude asks retire-copy``); a nonzero exit fails the removal
    before the save. ``remove_worktree`` makes the final copy and compare (``_ledger_guard``) just
    before it clears anything, and the ``source_retired`` lines are written after a confirmed removal."""
    if entry.pr is None and reason is None:
        return "failed", "no merged pull request to remove it under", ""
    wt = entry.inp.facts.worktree
    if not locks.acquire(wt.repo_path):
        if locks.error:
            return "failed", locks.error, ""
        return "kept", "another run holds the lock", ""
    ledger = _has_ledger(wt.path)
    # the ledger locks, kept from the final compare to the end of the removal
    held: list[Any] = []
    if ledger:
        why = _retire_copy(runner, wt.path, wt.repo_path)
        if why:
            return "failed", f"ledger not copied: {why}", ""
    guard = (
        functools.partial(_ledger_guard, runner, wt.repo_path, held) if ledger else None
    )
    try:
        done = remove_worktree(
            runner, entry.inp, entry.pr, str(cfg["evidence_dir"]),
            str(cfg["evidence_repo"]), proc_root, note, reason, guard, skip=skip,
        )  # fmt: skip
    except (OSError, RefusedCommand) as exc:
        return "failed", f"{type(exc).__name__} while removing", ""
    finally:
        for handle in held:
            handle.close()  # closing drops the lock
    cell = "saved and checked" if done.verified else ""
    reason = done.reason or f"branch {done.branch}"
    if ledger and done.status == "removed":
        # the worktree is gone and cannot be put back, so a failed annotation is said, not undone
        why = _retire_copy(runner, wt.path, wt.repo_path, annotate=True)
        if why:
            reason += f"; source_retired lines not written ({why})"
    return done.status, reason, cell


def _summarize(
    rows: Sequence[Mapping[str, str]], entries: Sequence[Entry], applied: bool
) -> dict[str, Any]:
    removed = sum(1 for r in rows if r["decision"] == "removed")
    failed = sum(
        1
        for r, e in zip(rows, entries)
        if r["decision"] == "failed" or (r["decision"] == "kept" and e.decision.unread)
    )
    removable = sum(1 for r in rows if r["decision"] == "removable")
    kept = len(rows) - removed - failed - removable
    # removable by the rules, but kept at the removal step (the lock, a change, a process)
    skipped = sum(
        1
        for r, e in zip(rows, entries)
        if e.decision.decision == "removable" and r["decision"] == "kept"
    )
    groups: dict[str, list[str]] = {}
    for r, e in zip(rows, entries):
        if r["decision"] in ("kept", "removable") and e.decision.rule is not None:
            groups.setdefault(f"rule {e.decision.rule}", []).append(r["reason"])
    first = {
        name: (reasons[0], len(reasons)) for name, reasons in sorted(groups.items())
    }
    return {
        "removed": removed, "kept": kept + removable, "failed": failed,
        "removable": removable, "skipped": skipped, "dry_run": not applied,
        "first_reasons": first,
    }  # fmt: skip


def _summary_text(s: Mapping[str, Any]) -> str:
    lines = [f"summary: removed {s['removed']}, kept {s['kept']}, failed {s['failed']}"]
    if s["dry_run"] and s["removable"]:
        lines[0] += f" ({s['removable']} removable; dry run, nothing was removed)"
    if not s["removed"] and not s["removable"] and not s["skipped"]:
        lines.append("nothing more to do")
    for name, (reason, count) in s["first_reasons"].items():
        lines.append(
            f"  kept at {name}: {reason} ({count} worktree{'s' if count != 1 else ''})"
        )
    return "\n".join(lines)


def _coordinator_roots(env: Mapping[str, str]) -> tuple[Path, ...] | None:
    """The project folders of a coordinator session (WC-19), or None for any other session.

    A coordinator session's Orca worktree is ``.../worktrees/<project>/Coordinator``; its
    project is that worktree folder and the main checkout. The hook
    ``coordinator-project-guard.py`` uses the same rule but cannot see the removals run here.
    """
    ident = env.get("ORCA_WORKTREE_ID", "")
    path = (
        ident.split("::", 1)[1] if "::" in ident else env.get("CLAUDE_PROJECT_DIR", "")
    )
    worktree = Path(path)
    if worktree.name != "Coordinator" or worktree.parent.parent.name != "worktrees":
        return None
    roots = [worktree.parent.resolve()]
    try:
        first = (worktree / ".git").read_text().splitlines()[0]
        gitdir = (worktree / first.removeprefix("gitdir:").strip()).resolve()
        if gitdir.parent.name == "worktrees" and gitdir.parent.parent.name == ".git":
            roots.append(gitdir.parents[2])
    except (OSError, IndexError, UnicodeDecodeError):
        pass
    return tuple(roots)


def _foreign(cfg: Mapping[str, object], path: str) -> str | None:
    """Why a coordinator may not remove ``path``, or None when it may."""
    roots = cfg.get("coordinator_roots")
    if roots is None:
        return None
    real = Path(path).resolve()
    if any(real == root or root in real.parents for root in roots):
        return None
    return "WC-19 project scope: a coordinator removes only its own project's worktrees"


def _inside_any(path: Path, found: Found) -> bool:
    return any(_inside(str(path), wt.path) for wt, _orca in found.worktrees)


def _run_verb(
    args: argparse.Namespace,
    runner: Runner,
    cfg: Mapping[str, object],
    now: float,
    proc_root: str,
    cwd: str,
) -> int:
    out = Path(args.out) if args.out else Path(os.path.expanduser(DEFAULT_OUT))
    found = find_worktrees(runner, cwd)
    for note in found.notes:
        print(f"note: {note}")
    for why in found.failures:
        print(f"failed: {why}", file=sys.stderr)
    failures = len(found.failures)
    locks = RepoLocks(out)
    log = lambda m: print(f"log: {m}")  # noqa: E731
    # nothing is ever written inside a worktree: checked for every verb before any write
    if _inside_any(out.expanduser(), found):
        print("error: --out must not be inside a worktree", file=sys.stderr)
        return EXIT_USAGE
    try:
        if args.verb in ("archive", "retire"):
            return _one_worktree(
                args, runner, cfg, found, now, proc_root, cwd, locks, log
            )
        if args.verb == "prune":
            try:  # created before any removal starts, so a bad folder stops the run first
                out.mkdir(parents=True, exist_ok=True)
            except OSError as exc:
                print(f"error: --out cannot be used: {exc.strerror}", file=sys.stderr)
                return EXIT_FAILED
        entries = _assess_all(runner, cfg, found, now, proc_root, cwd)
        rows = []
        for entry in entries:
            row = table_row(entry.inp, entry.decision, entry.repo_name)
            if (
                args.verb == "prune"
                and args.apply
                and entry.decision.decision == "removable"
            ):
                refused = _foreign(cfg, entry.inp.facts.worktree.path)
                status, reason, cell = (
                    ("kept", refused, "")
                    if refused
                    else _apply_removal(runner, cfg, entry, locks, proc_root, log)
                )
                row["decision"], row["reason"] = status, reason
                row["saved_copy"] = cell or row["saved_copy"]
            rows.append(row)
        summary = _summarize(rows, entries, bool(args.apply and args.verb == "prune"))
        print(render_markdown(rows))
        print(_summary_text(summary))
        for row, entry in zip(rows, entries):
            print(f".dev: {row['repo']}/{row['folder']}: {entry.inp.facts.dev.state}")
        if args.verb == "prune":
            stamp = datetime.fromtimestamp(now, timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            try:
                (out / f"prune-{stamp}.md").write_text(
                    render_markdown(rows), encoding="utf-8"
                )
                (out / f"prune-{stamp}.json").write_text(
                    render_json(rows, _command_log(runner), summary), encoding="utf-8"
                )
            except OSError as exc:
                print(
                    f"error: the output files could not be written: {exc.strerror}",
                    file=sys.stderr,
                )
                return EXIT_FAILED
        return EXIT_FAILED if failures or summary["failed"] else EXIT_OK
    finally:
        locks.release_all()


def _one_worktree(
    args: argparse.Namespace,
    runner: Runner,
    cfg: Mapping[str, object],
    found: Found,
    now: float,
    proc_root: str,
    cwd: str,
    locks: RepoLocks,
    log: Callable[[str], None],
) -> int:
    match, problem = resolve_selector(found, args.worktree)
    if match is None:
        print(f"error: {problem}", file=sys.stderr)
        # a repo whose worktree list failed may hold it: a lookup failure, not a usage error
        return EXIT_FAILED if found.failures else EXIT_USAGE
    wt, orca = match
    if args.verb == "retire" and (refused := _foreign(cfg, wt.path)):
        print(f"error: {refused}", file=sys.stderr)
        return EXIT_USAGE
    if args.verb == "retire" and _inside(cwd, wt.path):
        print("error: run retire from outside the worktree", file=sys.stderr)
        return EXIT_USAGE
    runner.register_worktree(wt.path)  # so the lookups of assess are allowed
    if args.reason and not args.apply:
        print(
            "note: dry run, so no git fetch ran; the local commits were counted "
            "from the refs fetched last time"
        )
    scan = scan_processes(proc_root)
    entry = assess(
        runner,
        cfg,
        wt,
        orca,
        scan,
        now,
        [cwd, os.path.abspath(__file__)],
        found.orca_known,
        reason=args.reason,
        fetch=bool(args.apply),
        proc_root=proc_root,
    )
    row = table_row(entry.inp, entry.decision, entry.repo_name)
    d = entry.decision
    if args.verb == "archive":
        if d.rule is not None and d.rule < 6:
            print(render_markdown([row]))
            print(f"error: cannot archive: {d.reason}", file=sys.stderr)
            return EXIT_FAILED if d.unread else EXIT_USAGE
        if args.reason:
            # owner ruling: any process inside refuses, with or without a live Orca terminal;
            # rule 6's nested-checkout keep does not apply to a save
            if not scan.ok:
                print(render_markdown([row]))
                print(
                    f"error: cannot archive: in use: the process scan failed ({scan.failure})",
                    file=sys.stderr,
                )
                return EXIT_FAILED
            inside = processes_inside(scan, wt.path)
            if inside:
                print(render_markdown([row]))
                pid, command = inside[0]
                print(
                    f"error: cannot archive: in use: process {pid} ({command})",
                    file=sys.stderr,
                )
                return EXIT_USAGE
            if not args.apply:
                facts = entry.inp.facts
                slug = (
                    f"{facts.origin.owner}/{facts.origin.repo}" if facts.origin else ""
                )
                naming = folder_name(entry.pr, slug, args.reason, facts)
                print(render_markdown([row]))
                print(
                    "dry run: nothing was saved; add --apply to save into "
                    f"{naming[0] if naming else 'a folder named from the worktree'}"
                )
                return EXIT_OK
        if not locks.acquire(wt.repo_path):
            print(
                f"error: {locks.error or 'another run holds the lock'}", file=sys.stderr
            )
            return EXIT_FAILED
        try:
            saved = archive_worktree(
                runner, entry.inp.facts, entry.pr, str(cfg["evidence_dir"]),
                str(cfg["evidence_repo"]), log=log, reason=args.reason,
                skip=args.skip or (),
            )  # fmt: skip
        except (OSError, RefusedCommand) as exc:
            print(f"error: saved copy failed: {type(exc).__name__}", file=sys.stderr)
            return EXIT_FAILED
        if not saved.ok:
            print(f"error: {saved.reason}", file=sys.stderr)
            return EXIT_FAILED
        for line in _archive_record_lines(runner, wt.path, saved):
            print(line)
        print(saved.verified)
        return EXIT_OK
    # retire
    print(render_markdown([row]))
    if d.decision != "removable":
        print(f"error: not removable: {d.reason}", file=sys.stderr)
        return EXIT_FAILED if d.unread else EXIT_USAGE
    if not args.apply:
        print("dry run: nothing was removed; add --apply to remove it")
        return EXIT_OK
    status, why, _cell = _apply_removal(
        runner, cfg, entry, locks, proc_root, log, reason=args.reason,
        skip=args.skip or (),
    )  # fmt: skip
    print(f"{status}: {why}")
    if status == "removed":
        return EXIT_OK
    return EXIT_FAILED if status == "failed" else EXIT_USAGE


def main(
    argv: list[str] | None = None,
    runner: Runner | None = None,
    env: Mapping[str, str] | None = None,
    now: float | None = None,
    proc_root: str = "/proc",
    cwd: str | None = None,
) -> int:
    args = parse_args(argv)
    env = os.environ if env is None else env
    cfg = settings(env)
    cfg["coordinator_roots"] = _coordinator_roots(env)
    runner = runner or Runner(evidence_dir=str(cfg["evidence_dir"]))
    try:
        return _run_verb(
            args,
            runner,
            cfg,
            time.time() if now is None else now,
            proc_root,
            cwd or os.getcwd(),
        )
    except RefusedCommand as exc:
        print(f"internal error: a command was refused: {exc}", file=sys.stderr)
        return EXIT_FAILED


if __name__ == "__main__":
    sys.exit(main())
