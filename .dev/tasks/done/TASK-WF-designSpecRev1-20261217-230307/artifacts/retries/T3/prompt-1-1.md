151fe95bf591e986c8498edb8e5d01d02e72b4df
Review one task for spec compliance.

Task brief: ## Task 3: Add the streaming reader and the registered-source and Coordinator lookups

Depends on: Task 2

In `src/superclaude/cli/asks/decision_store.py` add `read_source(path) -> ReadResult(events, problems, bytes_read)` (requirements section 6.5: stream lines, a bad line becomes a problem, a problem covered by a `torn_tail` flag at the same offset or inside a `repaired` range is acknowledged, never an empty result because of a problem; an unterminated final fragment that no flag covers is uncommitted bytes, not damage, review M-1), `registered_sources(git_runner)` and `coordinator_checkout(git_runner)` (requirements sections 6.1 and 6.2: sources come from `git worktree list`, never from keys in `asks.json`; the Coordinator checkout is the one registered checkout on branch `Coordinator` with the same canonical origin identity as `origin_repo_name` in `src/superclaude/cli/asks/relay.py:209`; zero or two matches return `coordinator_checkout_missing` or `coordinator_checkout_ambiguous`). Git reads need a new fixed read-only template: read `src/superclaude/cli/asks/policy.py` (Policy objects at lines 22 to 70, `checked_runner` at line 75), add the template `("-C", "<root>", "worktree", "list", "--porcelain")` with the `<root>` pattern `/[^\x00]*` as a new Policy (a tick runs in `/`, so the checkout is named with `-C`, `policy.py:24-26`; leave `ASK_ROOT_GIT` alone, a test keeps it equal to the watcher's template), include it in the `ASK_GIT` composition at `src/superclaude/cli/asks/module.py:216-218`, and update the engine pin tests (M-9): `tests/engine/test_callsite_static.py` (lines 101 to 111 pin the git literals of `asks/*.py` to two calls, so add the third with its reason), `tests/engine/test_callsite_inventory.py` (line 38 reads `ASK_READ_GIT`), `tests/engine/test_registry_modules.py` (lines 56 to 59 pin the git allowlist to `ASK_READ_GIT` plus `ASK_ROOT_GIT`), `tests/engine/test_allowlist_asks.py` and, if it pins the template list, `tests/engine/test_allowlist_isolation.py`. The git allowlist grows by exactly one read-only template. Create `tests/asks/test_decision_rollup.py` with the lookup and reader tests.

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py tests/engine/test_allowlist_asks.py tests/engine/test_allowlist_isolation.py tests/engine/test_callsite_static.py tests/engine/test_callsite_inventory.py tests/engine/test_registry_modules.py -v` passes: lookup with zero, one and two Coordinator checkouts, a branch mismatch and a wrong project each give the documented result; a malformed terminated line is a problem that makes the reader report damage, not an empty list.
- A source whose file was never created reads as an empty ledger; a source whose mirror exists but whose file is gone is reported as missing evidence, never as empty.
- The git allowlist contains exactly one new template, in the `-C <root>` form, and no wildcard; `uv run pytest tests/engine -q` still passes, including `tests/engine/test_registry_modules.py` (no new engine module).

AC ids (source order): T3.AC1; T3.AC2; T3.AC3
T3.AC1 = `uv run pytest tests/asks/test_decision_rollup.py tests/engine/test_allowlist_asks.py tests/engine/test_allowlist_isolation.py tests/engine/test_callsite_static.py tests/engine/test_callsite_inventory.py tests/engine/test_registry_modules.py -v` passes: lookup with zero, one and two Coordinator checkouts, a branch mismatch and a wrong project each give the documented result; a malformed terminated line is a problem that makes the reader report damage, not an empty list.
T3.AC2 = A source whose file was never created reads as an empty ledger; a source whose mirror exists but whose file is gone is reported as missing evidence, never as empty.
T3.AC3 = The git allowlist contains exactly one new template, in the `-C <root>` form, and no wildcard; `uv run pytest tests/engine -q` still passes, including `tests/engine/test_registry_modules.py` (no new engine module).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 151fe95bf591e986c8498edb8e5d01d02e72b4df
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_store.py b/src/superclaude/cli/asks/decision_store.py
index 4f16b0310..7886859d2 100644
--- a/src/superclaude/cli/asks/decision_store.py
+++ b/src/superclaude/cli/asks/decision_store.py
@@ -3,7 +3,9 @@
 ``append`` is the only function here that opens a source for writing. Under the source's
 ``decisions.lock`` it looks for the ``event_id``, refuses a source written by a newer format,
 repairs a torn tail, writes one UTF-8 line, and fsyncs before it reports success. It never
-rewrites a byte: a source only grows. Later tasks add the reader, the source lookups and the
+rewrites a byte: a source only grows. ``read_source`` streams a source and reports damage
+(requirements 6.5, 6.6); ``registered_sources`` and ``coordinator_checkout`` find the sources and
+the Coordinator checkout from ``git worktree list`` (requirements 6.1, 6.2). Later tasks add the
 mirror copies to this module.
 """
 
@@ -14,10 +16,13 @@ import hashlib
 import json
 import os
 import re
-from dataclasses import dataclass
+import subprocess
+from collections.abc import Callable
+from dataclasses import dataclass, field
 from pathlib import Path
 from typing import Any
 
+from superclaude.cli.engine.allowlist import Policy, check
 from superclaude.cli.engine.clock import iso_utc, utc_now
 from superclaude.cli.engine.state import (
     LOCK_TIMEOUT_SECONDS,
@@ -27,6 +32,7 @@ from superclaude.cli.engine.state import (
 )
 
 from .decision_record import (
+    MAX_EVENT_BYTES,
     MAX_SOURCE_BYTES,
     RECORD_VERSION,
     Problem,
@@ -34,8 +40,14 @@ from .decision_record import (
     evidence_ref,
     validate_line,
 )
+from .policy import ASK_ROOT_GIT, ASK_WORKTREE_GIT
+from .relay import repo_name_from_origin
 
 LOCK_NAME = "decisions.lock"
+DECISIONS_DIR = Path(".dev") / "decisions"
+COORDINATOR_BRANCH = "Coordinator"
+COORDINATOR_SOURCE = "Coordinator"
+GIT_TIMEOUT_S = 10.0
 _ENVELOPE = ("v", "event", "event_id", "ask_id", "at", "by")
 
 _MOUNTINFO = "/proc/self/mountinfo"
@@ -325,3 +337,310 @@ def append(
         return _refused("lock_timeout")
     except OSError as exc:
         return _refused("io_error", f"{type(exc).__name__}: {exc}")
+
+
+# ------------------------------------------------------------------- reading
+
+
+# A line is read with this limit: the event cap, its LF and one byte more. A longer line is
+# counted and dropped chunk by chunk, so a huge line never sits in memory.
+_READ_LIMIT = MAX_EVENT_BYTES + 2
+_SKIP_CHUNK = 65536
+FILE_LEVEL = -1  # the ``offset`` of a problem that belongs to the file, not to one line
+
+
+@dataclass
+class ReadResult:
+    """What one source holds: its valid events, its problems, and how far it was read.
+
+    ``offsets[i]`` is the byte offset of ``events[i]``. ``problems`` lists every problem;
+    ``covered`` holds the offsets of those a ``torn_tail`` flag or a ``repaired`` range
+    acknowledges. ``bytes_read`` ends after the last LF; ``fragment`` is the offset of an
+    unterminated final fragment (uncommitted bytes, not damage), or None.
+    """
+
+    events: list[dict] = field(default_factory=list)
+    problems: list[Problem] = field(default_factory=list)
+    bytes_read: int = 0
+    offsets: list[int] = field(default_factory=list)
+    covered: frozenset[int] = frozenset()
+    fragment: int | None = None
+
+    @property
+    def damage(self) -> list[Problem]:
+        """Unreadable lines no flag acknowledges (a higher ``v`` is not damage)."""
+        return [
+            p
+            for p in self.problems
+            if p.offset != FILE_LEVEL
+            and p.reason != "newer_version"
+            and p.offset not in self.covered
+        ]
+
+    @property
+    def skipped_newer(self) -> int:
+        return sum(1 for p in self.problems if p.reason == "newer_version")
+
+    @property
+    def file_problems(self) -> list[Problem]:
+        """Problems of the file as a whole: ``missing_source`` or ``unreadable:<error>``."""
+        return [p for p in self.problems if p.offset == FILE_LEVEL]
+
+
+def _next_line(handle) -> tuple[bytes | None, int, bool]:
+    """``(raw, size, terminated)`` of the next line; ``raw`` is None when it passes the cap."""
+    raw = handle.readline(_READ_LIMIT)
+    if len(raw) < _READ_LIMIT or raw.endswith(b"\n"):
+        return raw, len(raw), raw.endswith(b"\n")
+    size = len(raw)
+    while True:
+        more = handle.readline(_SKIP_CHUNK)
+        size += len(more)
+        if not more:
+            return None, size, False
+        if more.endswith(b"\n"):
+            return None, size, True
+
+
+def read_source(path: Path) -> ReadResult:
+    """Stream ``path`` and parse each line on its own (requirements 6.5, 6.6).
+
+    A bad line becomes a ``Problem``; the valid lines are still returned, so a problem never makes
+    the result empty. A file that was never created is an empty ledger. A final fragment without
+    LF is uncommitted bytes: it is neither an event nor a problem. A problem at the offset a
+    ``flagged torn_tail`` line names, or from a ``repaired`` event's ``valid_bytes`` up to that
+    event, is acknowledged (``covered``) and is not damage. Takes no lock: a concurrent append can
+    only show as a final fragment.
+    """
+    path = Path(path)
+    label = str(path)
+    out = ReadResult()
+    torn: set[int] = set()
+    repaired: list[tuple[int, int]] = []  # (valid_bytes, offset of the repaired line)
+    try:
+        handle = open(path, "rb")
+    except FileNotFoundError:
+        return out
+    except OSError as exc:
+        name = errno.errorcode.get(exc.errno or 0, "OSError")
+        out.problems.append(Problem(label, FILE_LEVEL, f"unreadable:{name}"))
+        return out
+    with handle:
+        offset = 0
+        while True:
+            raw, size, terminated = _next_line(handle)
+            if size == 0:
+                break
+            if not terminated:
+                out.fragment = offset
+                break
+            if raw is None:
+                out.problems.append(Problem(label, offset, "oversized"))
+            else:
+                checked = validate_line(raw, source=label, offset=offset)
+                if isinstance(checked, Problem):
+                    out.problems.append(checked)
+                else:
+                    out.events.append(checked)
+                    out.offsets.append(offset)
+                    if (
+                        checked["event"] == "flagged"
+                        and checked["reason"] == "torn_tail"
+                    ):
+                        torn.add(checked["offset"])
+                    elif checked["event"] == "repaired":
+                        repaired.append((checked["valid_bytes"], offset))
+            offset += size
+        out.bytes_read = offset
+    out.covered = frozenset(
+        p.offset
+        for p in out.problems
+        if p.offset in torn or any(low <= p.offset < high for low, high in repaired)
+    )
+    return out
+
+
+# ------------------------------------------------------------ source lookups
+
+GitRunner = Callable[
+    [list[str]], tuple[int, str]
+]  # argv after ``git`` -> (exit code, stdout)
+
+# What ``default_git_runner`` may run: the two ``-C <root>`` reads of the asks module.
+_GIT_READS = Policy(
+    (*ASK_WORKTREE_GIT.templates, *ASK_ROOT_GIT.templates),
+    ASK_WORKTREE_GIT.placeholders,
+)
+
+
+def default_git_runner(argv: list[str]) -> tuple[int, str]:
+    """Run ``git <argv>`` after the policy accepts it; a start failure is ``(-1, "")``.
+
+    A rejected argv raises ``ArgvRejected`` (an ``OSError``) before any process starts.
+    """
+    check(_GIT_READS, argv)
+    try:
+        proc = subprocess.run(
+            ("git", *argv),
+            capture_output=True,
+            encoding="utf-8",
+            errors="replace",
+            timeout=GIT_TIMEOUT_S,
+            check=False,
+        )
+    except (OSError, subprocess.SubprocessError):
+        return -1, ""
+    return proc.returncode, proc.stdout
+
+
+@dataclass(frozen=True)
+class Source:
+    """One registered checkout and the ledger file it holds (requirements 6.1)."""
+
+    name: str  # the worktree folder name
+    root: Path
+    branch: str | None = None
+
+    @property
+    def path(self) -> Path:
+        return self.root / DECISIONS_DIR / f"{self.name}.jsonl"
+
+
+@dataclass(frozen=True)
+class Checkout:
+    """The Coordinator checkout: where the roll-up mirrors live."""
+
+    root: Path
+
+    @property
+    def folder(self) -> Path:
+        return self.root / DECISIONS_DIR
+
+    @property
+    def source_path(self) -> Path:
+        return self.folder / f"{COORDINATOR_SOURCE}.jsonl"
+
+    def mirrors_of(self, name: str) -> list[Path]:
+        """The mirror files of a worktree name: ``<name>.jsonl`` and ``<name>.<8 hex>.jsonl``."""
+        pattern = re.compile(rf"{re.escape(name)}(\.[0-9a-f]{{8}})?\.jsonl")
+        try:
+            return sorted(
+                p
+                for p in self.folder.iterdir()
+                if pattern.fullmatch(p.name) and p.is_file()
+            )
+        except OSError:
+            return []
+
+
+@dataclass(frozen=True)
+class Failure:
+    """A lookup that found nothing usable, with its reason token."""
+
+    reason: str
+
+
+def _source(entry: dict[str, Any]) -> Source | None:
+    path = entry["path"]
+    if entry.get("bare") or not path.startswith("/"):
+        return None
+    root = Path(path)
+    return Source(root.name, root, entry.get("branch"))
+
+
+def _parse_worktrees(text: str) -> list[Source]:
+    # shortcut: no ``-z``, so a path with a newline or a quote is not decoded; add ``-z`` to the
+    # template if worktrees are ever named so.
+    found: list[Source | None] = []
+    entry: dict[str, Any] | None = None
+    for line in [*text.split("\n"), ""]:
+        if line.startswith("worktree "):
+            if entry is not None:
+                found.append(_source(entry))
+            entry = {"path": line[len("worktree ") :]}
+        elif entry is not None and line == "":
+            found.append(_source(entry))
+            entry = None
+        elif entry is not None:
+            key, _, value = line.partition(" ")
+            if key == "branch":
+                entry["branch"] = value.removeprefix("refs/heads/")
+            elif key == "bare":
+                entry["bare"] = True
+    return [s for s in found if s is not None]
+
+
+def _worktrees(git_runner: GitRunner, root: Path | str) -> list[Source] | Failure:
+    code, out = git_runner(
+        ["-C", str(Path(root).absolute()), "worktree", "list", "--porcelain"]
+    )
+    if code != 0:
+        return Failure("worktree_list_failed")
+    return _parse_worktrees(out)
+
+
+def registered_sources(
+    git_runner: GitRunner, root: Path | str
+) -> list[Source] | Failure:
+    """The registered checkouts of ``root``'s repository, from ``git worktree list`` (requirements 6.1).
+
+    Never from a key in ``asks.json``. A bare entry is left out. ``Failure("worktree_list_failed")``
+    when git cannot be read.
+    """
+    return _worktrees(git_runner, root)
+
+
+def _origin_name(git_runner: GitRunner, root: Path | str) -> str | None:
+    code, out = git_runner(
+        ["-C", str(Path(root).absolute()), "remote", "get-url", "origin"]
+    )
+    if code != 0:
+        return None
+    return repo_name_from_origin(out)[0]
+
+
+def coordinator_checkout(git_runner: GitRunner, root: Path | str) -> Checkout | Failure:
+    """The one registered checkout on branch ``Coordinator`` with the origin identity of ``root``.
+
+    The identity is the repository name of the ``origin`` remote, as ``relay.origin_repo_name``
+    reads it. Never taken from the engine's ``ctx.root``: ``root`` is any registered checkout of
+    the project. Zero matches give ``coordinator_checkout_missing``, two give
+    ``coordinator_checkout_ambiguous``, an unreadable origin of ``root`` ``origin_unreadable`` and
+    an unreadable list ``worktree_list_failed`` (requirements 6.2).
+    """
+    listed = _worktrees(git_runner, root)
+    if isinstance(listed, Failure):
+        return listed
+    candidates = [s for s in listed if s.branch == COORDINATOR_BRANCH]
+    if not candidates:
+        return Failure("coordinator_checkout_missing")
+    want = _origin_name(git_runner, root)
+    if want is None:
+        return Failure("origin_unreadable")
+    same = [c for c in candidates if _origin_name(git_runner, c.root) == want]
+    if not same:
+        return Failure("coordinator_checkout_missing")
+    if len(same) > 1:
+        return Failure("coordinator_checkout_ambiguous")
+    return Checkout(same[0].root)
+
+
+def read_registered(source: Source, coordinator: Checkout | None) -> ReadResult:
+    """Read a registered source; a source file that is gone but has a mirror is ``missing_source``.
+
+    A file never created is an empty ledger. A file gone while the Coordinator holds a mirror of it
+    is missing evidence (requirements 6.7 step 5): the result carries one file-level
+    ``missing_source`` problem and is never empty-and-clean. The Coordinator's own source has no
+    mirror.
+    """
+    if os.path.lexists(source.path):
+        return read_source(source.path)
+    if (
+        coordinator is not None
+        and coordinator.root != source.root
+        and coordinator.mirrors_of(source.name)
+    ):
+        return ReadResult(
+            problems=[Problem(str(source.path), FILE_LEVEL, "missing_source")]
+        )
+    return ReadResult()
diff --git a/src/superclaude/cli/asks/module.py b/src/superclaude/cli/asks/module.py
index f82e95e57..4788f961d 100644
--- a/src/superclaude/cli/asks/module.py
+++ b/src/superclaude/cli/asks/module.py
@@ -55,6 +55,7 @@ from .policy import (  # noqa: F401  (the policies are named here: they are this
     ASK_READ_ORCA,
     ASK_ROOT_GIT,
     ASK_SEND,
+    ASK_WORKTREE_GIT,
 )
 
 REASON_SCAN = "scan_failed"
@@ -209,12 +210,14 @@ def run_check(
 MODULE = AsksRelayModule()  # what the tick worker loads through ``SPEC.module``
 
 # The module's whole Orca allowlist: the Run lookup and the send. Its git allowlist: the origin read of
-# ``relay.origin_repo_name`` and the ``-C <root>`` read of the engine lookup. Data for the call-site tests.
+# ``relay.origin_repo_name``, the ``-C <root>`` read of the engine lookup and the ``-C <root> worktree
+# list --porcelain`` read of the decision ledger. Data for the call-site tests.
 ASK_ORCA = Policy(
     (*ASK_READ_ORCA.templates, *ASK_SEND.templates), ASK_SEND.placeholders
 )
 ASK_GIT = Policy(
-    (*ASK_READ_GIT.templates, *ASK_ROOT_GIT.templates), ASK_ROOT_GIT.placeholders
+    (*ASK_READ_GIT.templates, *ASK_ROOT_GIT.templates, *ASK_WORKTREE_GIT.templates),
+    ASK_ROOT_GIT.placeholders,
 )
 
 SPEC = ModuleSpec(
diff --git a/src/superclaude/cli/asks/policy.py b/src/superclaude/cli/asks/policy.py
index 5fcb1d9b1..aa5f1a2e2 100644
--- a/src/superclaude/cli/asks/policy.py
+++ b/src/superclaude/cli/asks/policy.py
@@ -29,6 +29,13 @@ ASK_ROOT_GIT = Policy(
     {"<root>": r"/[^\x00]*"},
 )
 
+# The registered checkouts of the decision ledger (issue 989, requirements 6.1 and 6.2): the one new
+# git read, ``decision_store.registered_sources``. The same ``-C <root>`` form, for the same reason.
+ASK_WORKTREE_GIT = Policy(
+    (("-C", "<root>", "worktree", "list", "--porcelain"),),
+    {"<root>": r"/[^\x00]*"},
+)
+
 # Control plane: the ``automations`` calls of ``net.retire_net`` and ``net.net_status``: the list and the
 # removal of one job by its id. Nothing creates the job any more (issue 1399). The removal carries no
 # ``--json``, so it is not the argv of the paid harness's own removal (which adds ``--json`` and uses
diff --git a/tests/asks/test_decision_rollup.py b/tests/asks/test_decision_rollup.py
new file mode 100644
index 000000000..b9633b23c
--- /dev/null
+++ b/tests/asks/test_decision_rollup.py
@@ -0,0 +1,528 @@
+"""The streaming reader and the source lookups of the decision ledger (issue 989, Task 3).
+
+Every test writes under ``tmp_path``; the ``root`` fixture asserts it (M-7). The git reads are
+made by a fake runner, except one test that runs the real runner on a throwaway repository.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import subprocess
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.asks import decision_store as ds
+from superclaude.cli.asks.decision_record import MAX_EVENT_BYTES, build_event_id
+from superclaude.cli.asks.decision_store import (
+    Checkout,
+    Failure,
+    ReadResult,
+    Source,
+    append,
+    coordinator_checkout,
+    read_registered,
+    read_source,
+    registered_sources,
+)
+from superclaude.cli.asks.policy import ASK_ROOT_GIT, ASK_WORKTREE_GIT
+from superclaude.cli.engine.allowlist import ArgvRejected, check
+from tests.asks.test_decision_append import AT, BY, asked
+
+ORIGIN = "https://github.com/IronbellyOrg/IronClaude.git\n"
+
+
+@pytest.fixture
+def root(tmp_path: Path) -> Path:
+    path = tmp_path / "worktrees"
+    path.mkdir()
+    assert (
+        tmp_path.resolve() in path.resolve().parents
+    )  # every writable root is temporary
+    return path
+
+
+def source_file(root: Path, name: str = "issue-989") -> Path:
+    return root / name / ".dev" / "decisions" / f"{name}.jsonl"
+
+
+def porcelain(*entries: tuple[Path, str | None]) -> str:
+    """``git worktree list --porcelain`` output; ``None`` is a detached head, ``bare`` a bare repo."""
+    blocks = []
+    for path, branch in entries:
+        lines = [f"worktree {path}"]
+        if branch == "bare":
+            lines.append("bare")
+        else:
+            lines.append("HEAD 0123456789abcdef0123456789abcdef01234567")
+            lines.append(
+                "detached" if branch is None else f"branch refs/heads/{branch}"
+            )
+        blocks.append("\n".join(lines))
+    return "\n\n".join(blocks) + "\n"
+
+
+class FakeGit:
+    """A git runner that answers the two reads of the lookups and keeps every argv it saw."""
+
+    def __init__(
+        self, listing: str | int, origins: dict[Path, str | int] | None = None
+    ):
+        self.listing = listing
+        self.origins = origins or {}
+        self.seen: list[list[str]] = []
+
+    def __call__(self, argv: list[str]) -> tuple[int, str]:
+        self.seen.append(list(argv))
+        assert argv[0] == "-C" and argv[1].startswith("/")
+        if argv[2:] == ["worktree", "list", "--porcelain"]:
+            return (1, "") if isinstance(self.listing, int) else (0, self.listing)
+        assert argv[2:] == ["remote", "get-url", "origin"]
+        answer = self.origins.get(Path(argv[1]), ORIGIN)
+        return (1, "") if isinstance(answer, int) else (0, answer)
+
+
+# ------------------------------------------------------------------ lookups
+
+
+def test_registered_sources_come_from_the_worktree_list_and_name_their_files(root):
+    main, a, b = root / "IronClaude", root / "issue-989", root / "issue-7"
+    git = FakeGit(
+        porcelain(
+            (main, "master"),
+            (a, "ironbelly/issue-989"),
+            (b, None),
+            (root / "bare.git", "bare"),
+        )
+    )
+
+    found = registered_sources(git, main)
+
+    assert [(s.name, s.root, s.branch) for s in found] == [
+        ("IronClaude", main, "master"),
+        ("issue-989", a, "ironbelly/issue-989"),
+        ("issue-7", b, None),
+    ]
+    assert found[1].path == a / ".dev" / "decisions" / "issue-989.jsonl"
+    # one read, exactly the template of the allowlist
+    assert git.seen == [["-C", str(main), "worktree", "list", "--porcelain"]]
+    check(ASK_WORKTREE_GIT, git.seen[0])
+
+
+def test_registered_sources_ignore_relative_paths_and_report_an_unreadable_list(root):
+    odd = "worktree relative/path\nHEAD 0123\nbranch refs/heads/x\n"
+    assert registered_sources(FakeGit(odd), root) == []
+    assert registered_sources(FakeGit(1), root) == Failure("worktree_list_failed")
+
+
+def test_sources_are_never_read_from_asks_json_keys(root):
+    state = root / "asks.json"
+    state.write_text(json.dumps({"asks": {"ask_x": {"worktree": str(root / "ghost")}}}))
+    found = registered_sources(FakeGit(porcelain((root / "one", "x"))), root)
+    assert [s.name for s in found] == ["one"]
+
+
+def test_one_coordinator_checkout_is_found(root):
+    main, coord = root / "IronClaude", root / "Coordinator"
+    git = FakeGit(
+        porcelain((main, "master"), (coord, "Coordinator"), (root / "w", "w"))
+    )
+
+    found = coordinator_checkout(git, main)
+
+    assert found == Checkout(coord)
+    assert found.source_path == coord / ".dev" / "decisions" / "Coordinator.jsonl"
+    for argv in git.seen:  # only the two allowed -C reads
+        assert argv[:2] == ["-C", argv[1]]
+        try:
+            check(ASK_WORKTREE_GIT, argv)
+        except ArgvRejected:
+            check(ASK_ROOT_GIT, argv)
+
+
+def test_no_coordinator_checkout_is_missing(root):
+    git = FakeGit(porcelain((root / "main", "master"), (root / "w", "issue-1")))
+    assert coordinator_checkout(git, root / "main") == Failure(
+        "coordinator_checkout_missing"
+    )
+
+
+@pytest.mark.parametrize("branch", ["coordinator", "ironbelly/Coordinator", None])
+def test_a_branch_mismatch_is_missing(root, branch):
+    git = FakeGit(porcelain((root / "main", "master"), (root / "Coordinator", branch)))
+    assert coordinator_checkout(git, root / "main") == Failure(
+        "coordinator_checkout_missing"
+    )
+
+
+def test_two_coordinator_checkouts_are_ambiguous(root):
+    git = FakeGit(
+        porcelain(
+            (root / "main", "master"),
+            (root / "Coordinator", "Coordinator"),
+            (root / "Coordinator-2", "Coordinator"),
+        )
+    )
+    assert coordinator_checkout(git, root / "main") == Failure(
+        "coordinator_checkout_ambiguous"
+    )
+
+
+def test_a_checkout_of_another_project_is_not_the_coordinator(root):
+    main, other, mine = root / "main", root / "other-Coordinator", root / "Coordinator"
+    other_origin = "https://github.com/IronbellyOrg/SomethingElse.git\n"
+    git = FakeGit(
+        porcelain((main, "master"), (other, "Coordinator")),
+        {other: other_origin},
+    )
+    assert coordinator_checkout(git, main) == Failure("coordinator_checkout_missing")
+    # with the right one beside it, the other project's checkout is ignored, not ambiguous
+    git = FakeGit(
+        porcelain((main, "master"), (other, "Coordinator"), (mine, "Coordinator")),
+        {other: other_origin},
+    )
+    assert coordinator_checkout(git, main) == Checkout(mine)
+
+
+def test_an_unreadable_origin_or_list_is_a_named_failure(root):
+    main, coord = root / "main", root / "Coordinator"
+    listing = porcelain((main, "master"), (coord, "Coordinator"))
+    assert coordinator_checkout(FakeGit(listing, {main: 1}), main) == Failure(
+        "origin_unreadable"
+    )
+    assert coordinator_checkout(FakeGit(listing, {coord: 1}), main) == Failure(
+        "coordinator_checkout_missing"
+    )
+    assert coordinator_checkout(FakeGit(1), main) == Failure("worktree_list_failed")
+
+
+def test_the_real_runner_reads_a_throwaway_repository(root):
+    repo, coord = root / "main", root / "Coordinator"
+    env = {
+        **os.environ,
+        "GIT_AUTHOR_NAME": "t",
+        "GIT_AUTHOR_EMAIL": "t@example.invalid",
+        "GIT_COMMITTER_NAME": "t",
+        "GIT_COMMITTER_EMAIL": "t@example.invalid",
+        "GIT_CONFIG_GLOBAL": os.devnull,
+        "GIT_CONFIG_SYSTEM": os.devnull,
+    }
+
+    def git(*args: str) -> None:
+        subprocess.run(
+            ["git", *args], cwd=repo, env=env, check=True, capture_output=True
+        )
+
+    repo.mkdir()
+    git("init", "-q", "-b", "master")
+    git("remote", "add", "origin", "https://github.com/IronbellyOrg/IronClaude.git")
+    git("commit", "-q", "--allow-empty", "-m", "start")
+    git("worktree", "add", "-q", "-b", "Coordinator", str(coord))
+
+    found = registered_sources(ds.default_git_runner, repo)
+    assert isinstance(found, list)
+    assert {s.name: s.branch for s in found} == {
+        "main": "master",
+        "Coordinator": "Coordinator",
+    }
+    assert coordinator_checkout(ds.default_git_runner, repo) == Checkout(
+        coord.resolve()
+    )
+
+
+def test_the_default_runner_refuses_an_argv_outside_the_allowlist_before_any_process(
+    monkeypatch,
+):
+    def fail(*args, **kw):
+        raise AssertionError("a process was started")
+
+    monkeypatch.setattr(ds.subprocess, "run", fail)
+    for argv in (
+        ["worktree", "list", "--porcelain"],  # no -C
+        ["-C", "relative", "worktree", "list", "--porcelain"],
+        ["-C", "/x", "worktree", "list"],
+        ["-C", "/x", "worktree", "add", "/y"],
+        ["-C", "/x", "worktree", "prune"],
+        ["-C", "/x", "status"],
+        ["-C", "/x", "worktree", "list", "--porcelain", "-z"],
+    ):
+        with pytest.raises(ArgvRejected):
+            ds.default_git_runner(argv)
+
+
+def test_the_default_runner_turns_a_start_failure_into_a_failed_read(monkeypatch):
+    def broken(*args, **kw):
+        raise FileNotFoundError("git")
+
+    monkeypatch.setattr(ds.subprocess, "run", broken)
+    assert ds.default_git_runner(["-C", "/x", "worktree", "list", "--porcelain"]) == (
+        -1,
+        "",
+    )
+
+
+# ------------------------------------------------------------------- reader
+
+
+def line(event: dict) -> bytes:
+    body = {"v": 1, "at": AT, "by": BY, **event}
+    return json.dumps(body, separators=(",", ":")).encode() + b"\n"
+
+
+def flagged_torn(offset: int) -> dict:
+    return {
+        "event": "flagged",
+        "event_id": build_event_id(
+            "flagged", reason="torn_tail", source="issue-989.jsonl", ref=offset
+        ),
+        "ask_id": None,
+        "reason": "torn_tail",
+        "candidates": [],
+        "words": None,
+        "evidence": None,
+        "offset": offset,
+    }
+
+
+def repaired(valid_bytes: int) -> dict:
+    return {
+        "event": "repaired",
+        "event_id": build_event_id("repaired", source="issue-989.jsonl", time=AT),
+        "ask_id": None,
+        "source": "issue-989.jsonl",
+        "evidence_copy": "/tmp/evidence-copy",
+        "valid_bytes": valid_bytes,
+    }
+
+
+def test_a_missing_file_is_an_empty_ledger(root):
+    got = read_source(source_file(root))
+    assert (got.events, got.problems, got.bytes_read, got.damage) == ([], [], 0, [])
+    assert got.fragment is None and got.file_problems == []
+
+
+def test_the_reader_returns_events_with_their_byte_offsets(root):
+    path = source_file(root)
+    first = append(path, asked(0), by=BY)
+    second = append(path, asked(1), by=BY)
+
+    got = read_source(path)
+
+    assert [e["event_id"] for e in got.events] == [
+        first.event["event_id"],
+        second.event["event_id"],
+    ]
+    assert got.offsets == [first.offset, second.offset]
+    assert got.bytes_read == path.stat().st_size
+    assert got.problems == [] and got.damage == [] and got.fragment is None
+
+
+def test_a_malformed_terminated_line_is_damage_and_never_an_empty_result(root):
+    path = source_file(root)
+    path.parent.mkdir(parents=True)
+    good = line(asked(0))
+    path.write_bytes(b"this is not json\n" + good + b'{"v":1,"event":"asked"}\n' + good)
+
+    got = read_source(path)
+
+    assert [p.reason for p in got.problems] == [
+        "not_json",
+        "missing_field:event_id",
+    ]
+    assert [p.offset for p in got.problems] == [
+        0,
+        len(b"this is not json\n") + len(good),
+    ]
+    assert (
+        got.problems == got.damage
+    )  # no flag covers either: the view fails with damaged_source
+    assert len(got.events) == 2  # the valid lines around the damage are still read
+    assert got.bytes_read == path.stat().st_size
+
+
+def test_a_first_line_that_is_malformed_stays_damage_even_if_alone(root):
+    path = source_file(root)
+    path.parent.mkdir(parents=True)
+    path.write_bytes(b"{\n")
+    got = read_source(path)
+    assert got.events == [] and [p.reason for p in got.damage] == ["not_json"]
+
+
+def test_a_final_fragment_without_lf_is_uncommitted_bytes_not_damage(root):
+    path = source_file(root)
+    path.parent.mkdir(parents=True)
+    good = line(asked(0))
+    path.write_bytes(good + b'{"v":1,"event":"ask')
+
+    got = read_source(path)
+
+    assert len(got.events) == 1
+    assert got.problems == [] and got.damage == []
+    assert got.fragment == len(good) and got.bytes_read == len(good)
+
+
+def test_a_one_line_file_with_only_a_fragment_is_a_tail_not_damage(root):
+    path = source_file(root)
+    path.parent.mkdir(parents=True)
+    path.write_bytes(b'{"v":1,"event":"ask')
+    got = read_source(path)
+    assert (got.events, got.problems, got.damage) == ([], [], [])
+    assert got.fragment == 0 and got.bytes_read == 0
+
+
+def test_a_fragment_that_a_torn_tail_flag_names_is_acknowledged(root):
+    path = source_file(root)
+    first = append(path, asked(0), by=BY)
+    fragment = path.stat().st_size
+    with open(path, "ab") as handle:
+        handle.write(b'{"v":1,"event":"ans')  # a crash in the middle of a line
+    append(path, asked(1), by=BY)  # writes LF, the flag, then its own event
+
+    got = read_source(path)
+
+    assert [p.offset for p in got.problems] == [
+        fragment
+    ]  # listed, so the view can show it
+    assert got.covered == {fragment}
+    assert got.damage == [] and got.fragment is None
+    flags = [e for e in got.events if e["event"] == "flagged"]
+    assert [(f["reason"], f["offset"]) for f in flags] == [("torn_tail", fragment)]
+    assert first.offset == 0 and len(got.events) == 3
+
+
+def test_a_torn_flag_at_another_offset_does_not_acknowledge_damage(root):
+    path = source_file(root)
+    path.parent.mkdir(parents=True)
+    bad = b"garbage\n"
+    path.write_bytes(bad + line(flagged_torn(3)))  # names an offset where no problem is
+    got = read_source(path)
+    assert [p.offset for p in got.damage] == [0]
+
+
+def test_a_repaired_range_acknowledges_the_problems_inside_it(root):
+    path = source_file(root)
+    path.parent.mkdir(parents=True)
+    good = line(asked(0))
+    bad = b"garbage\n"
+    inside = good + bad  # valid prefix, then a bad line, then the repair record
+    path.write_bytes(inside + line(repaired(len(good))))
+    got = read_source(path)
+    assert [p.offset for p in got.problems] == [len(good)]
+    assert got.damage == [] and got.covered == {len(good)}
+    # a problem before the validated prefix is not covered
+    path.write_bytes(bad + good + line(repaired(len(bad) + len(good))))
+    assert [p.offset for p in read_source(path).damage] == [0]
+    # nor is one after the repaired line
+    path.write_bytes(good + line(repaired(len(good))) + bad)
+    assert [p.offset for p in read_source(path).damage] == [
+        len(good) + len(line(repaired(len(good))))
+    ]
+
+
+def test_a_higher_version_is_skipped_and_counted_but_is_not_damage(root):
+    path = source_file(root)
+    path.parent.mkdir(parents=True)
+    newer = json.dumps({"v": 2, "event": "future", "anything": 1}).encode() + b"\n"
+    path.write_bytes(line(asked(0)) + newer)
+    got = read_source(path)
+    assert len(got.events) == 1
+    assert [p.reason for p in got.problems] == ["newer_version"]
+    assert got.skipped_newer == 1 and got.damage == []
+
+
+def test_a_line_past_the_event_cap_is_one_problem_and_the_reader_goes_on(root):
+    path = source_file(root)
+    path.parent.mkdir(parents=True)
+    good = line(asked(0))
+    huge = b'{"v":1,"pad":"' + b"x" * (3 * MAX_EVENT_BYTES) + b'"}\n'
+    path.write_bytes(good + huge + good)
+
+    got = read_source(path)
+
+    assert [(p.offset, p.reason) for p in got.problems] == [(len(good), "oversized")]
+    assert len(got.events) == 2 and got.bytes_read == path.stat().st_size
+
+
+def test_a_huge_final_fragment_is_a_tail_and_a_line_at_the_cap_is_a_problem_from_the_validator(
+    root,
+):
+    path = source_file(root)
+    path.parent.mkdir(parents=True)
+    good = line(asked(0))
+    path.write_bytes(good + b"y" * (2 * MAX_EVENT_BYTES))  # no LF at the end
+    got = read_source(path)
+    assert got.fragment == len(good) and got.problems == []
+    # exactly the cap plus one byte of content, then LF: refused by the format check
+    path.write_bytes(good + b"z" * (MAX_EVENT_BYTES + 1) + b"\n")
+    got = read_source(path)
+    assert [p.reason for p in got.problems] == ["oversized"]
+
+
+def test_bytes_that_are_not_utf8_are_a_problem_of_their_line(root):
+    path = source_file(root)
+    path.parent.mkdir(parents=True)
+    path.write_bytes(b"\xff\xfe\n" + line(asked(0)))
+    got = read_source(path)
+    assert [p.reason for p in got.problems] == ["not_utf8"] and len(got.events) == 1
+
+
+def test_an_unreadable_source_is_a_file_level_problem_not_an_empty_ledger(root):
+    path = source_file(root)
+    path.mkdir(parents=True)  # a folder where the file should be
+    got = read_source(path)
+    assert got.events == [] and got.damage == []
+    assert [p.reason for p in got.file_problems] == ["unreadable:EISDIR"]
+
+
+# --------------------------------------------------- mirrors and missing files
+
+
+def test_a_source_never_created_reads_as_an_empty_ledger(root):
+    coord = Checkout(root / "Coordinator")
+    src = Source("issue-989", root / "issue-989")
+    got = read_registered(src, coord)
+    assert isinstance(got, ReadResult)
+    assert (got.events, got.problems, got.damage) == ([], [], [])
+    assert read_registered(src, None).problems == []
+
+
+def test_a_source_that_exists_is_read_as_it_is(root):
+    src = Source("issue-989", root / "issue-989")
+    append(src.path, asked(0), by=BY)
+    assert len(read_registered(src, Checkout(root / "Coordinator")).events) == 1
+
+
+@pytest.mark.parametrize("mirror", ["issue-989.jsonl", "issue-989.0a1b2c3d.jsonl"])
+def test_a_mirror_without_its_source_is_missing_evidence_never_empty(root, mirror):
+    coord = Checkout(root / "Coordinator")
+    src = Source("issue-989", root / "issue-989")
+    coord.folder.mkdir(parents=True)
+    (coord.folder / mirror).write_bytes(line(asked(0)))
+
+    got = read_registered(src, coord)
+
+    assert got.events == []
+    assert [(p.reason, p.source) for p in got.problems] == [
+        ("missing_source", str(src.path))
+    ]
+    assert [p.reason for p in got.file_problems] == ["missing_source"]
+    assert got.damage == []  # it is not an unreadable line: its own exit reason applies
+
+
+def test_a_mirror_of_another_worktree_does_not_count(root):
+    coord = Checkout(root / "Coordinator")
+    coord.folder.mkdir(parents=True)
+    for name in ("issue-9890.jsonl", "issue-989.extra.jsonl", "xissue-989.jsonl"):
+        (coord.folder / name).write_bytes(b"")
+    assert (
+        read_registered(Source("issue-989", root / "issue-989"), coord).problems == []
+    )
+
+
+def test_the_coordinators_own_source_has_no_mirror(root):
+    coord = Checkout(root / "Coordinator")
+    coord.folder.mkdir(parents=True)
+    own = Source("Coordinator", coord.root)
+    assert own.path == coord.source_path
+    assert read_registered(own, coord).problems == []
diff --git a/tests/engine/test_allowlist_asks.py b/tests/engine/test_allowlist_asks.py
index be8749211..e16b6b1e8 100644
--- a/tests/engine/test_allowlist_asks.py
+++ b/tests/engine/test_allowlist_asks.py
@@ -20,6 +20,7 @@ GIT = ask_module.ASK_READ_GIT
 CONTROL = ask_module.ASK_CONTROL
 SEND = ask_module.ASK_SEND
 ROOT_GIT = ask_module.ASK_ROOT_GIT
+WORKTREE_GIT = ask_module.ASK_WORKTREE_GIT
 
 # the shape of the old ``automations create`` (issue 1399: nothing in the product builds it any more)
 OLD_CREATE = [
@@ -63,11 +64,16 @@ def test_a_rejection_is_caught_where_discover_project_run_catches_oserror(monkey
 def test_the_spec_carries_the_lookup_and_send_policies_and_their_checkers():
     allowlist = ask_module.SPEC.allowlist
     assert allowlist.orca == (*READ.templates, *SEND.templates)
-    assert allowlist.git == (*GIT.templates, *ROOT_GIT.templates)
+    assert allowlist.git == (
+        *GIT.templates,
+        *ROOT_GIT.templates,
+        *WORKTREE_GIT.templates,
+    )
     allowlist.check_orca(["orchestration", "run-list", "--json"])
     allowlist.check_orca(send_args("s", "b"))
     allowlist.check_git(["remote", "get-url", "origin"])
     allowlist.check_git(["-C", "/srv/checkout", "remote", "get-url", "origin"])
+    allowlist.check_git(["-C", "/srv/checkout", "worktree", "list", "--porcelain"])
     with pytest.raises(ArgvRejected):
         allowlist.check_orca(["orchestration", "run-current"])
     with pytest.raises(ArgvRejected):
@@ -78,6 +84,50 @@ def test_the_spec_carries_the_lookup_and_send_policies_and_their_checkers():
         allowlist.check_git(["-C", "relative/path", "remote", "get-url", "origin"])
 
 
+def test_the_git_allowlist_gained_exactly_one_read_only_template_in_the_root_form():
+    # the decision ledger (issue 989) lists the registered checkouts: one fixed template, no wildcard
+    assert WORKTREE_GIT.templates == (
+        ("-C", "<root>", "worktree", "list", "--porcelain"),
+    )
+    assert (
+        WORKTREE_GIT.placeholders == ROOT_GIT.placeholders == {"<root>": r"/[^\x00]*"}
+    )
+    allowed = ask_module.SPEC.allowlist.git
+    assert len(allowed) == len(GIT.templates) + len(ROOT_GIT.templates) + 1
+    assert all("*" not in token for template in allowed for token in template)
+    for argv in (
+        ["-C", "/srv/checkout", "worktree", "list", "--porcelain"],
+        ["-C", "/srv/a b/checkout", "worktree", "list", "--porcelain"],
+    ):
+        check(WORKTREE_GIT, argv)
+        ask_module.SPEC.allowlist.check_git(argv)
+
+
+@pytest.mark.parametrize(
+    "argv",
+    [
+        ["worktree", "list", "--porcelain"],  # not in the -C form
+        ["-C", "relative", "worktree", "list", "--porcelain"],
+        ["-C", "", "worktree", "list", "--porcelain"],
+        ["-C", "/srv/checkout", "worktree", "list"],
+        ["-C", "/srv/checkout", "worktree", "list", "--porcelain", "-z"],
+        ["-C", "/srv/checkout", "worktree", "list", "--porcelain", "--verbose"],
+        ["-C", "/srv/checkout", "--porcelain", "worktree", "list"],
+        ["-C", "/srv/checkout", "worktree", "add", "/srv/new"],
+        ["-C", "/srv/checkout", "worktree", "remove", "/srv/old"],
+        ["-C", "/srv/checkout", "worktree", "prune"],
+        ["-C", "/srv/checkout", "worktree", "lock", "/srv/old"],
+        ["-C", "/srv/checkout", "status"],
+        ["-C", "/srv/a\x00b", "worktree", "list", "--porcelain"],
+    ],
+)
+def test_the_worktree_read_refuses_every_other_shape(argv):
+    with pytest.raises(ArgvRejected):
+        check(WORKTREE_GIT, argv)
+    with pytest.raises(ArgvRejected):
+        ask_module.SPEC.allowlist.check_git(argv)
+
+
 def test_the_root_read_is_the_watchers_read_and_the_sender_name_is_one_literal(
     monkeypatch,
 ):
diff --git a/tests/engine/test_allowlist_isolation.py b/tests/engine/test_allowlist_isolation.py
index d0df89eaa..25a979f54 100644
--- a/tests/engine/test_allowlist_isolation.py
+++ b/tests/engine/test_allowlist_isolation.py
@@ -108,6 +108,17 @@ def test_every_sweep_git_argv_is_refused_by_the_ask_git_check():
             check(ask_module.ASK_READ_GIT, argv)
 
 
+def test_the_decision_ledger_worktree_read_is_not_a_sweep_read_and_no_sweep_read_is_its_vector():
+    argv = ["-C", "/srv/checkout", "worktree", "list", "--porcelain"]
+    assert sweep_git_refuses(argv)
+    check(ask_module.ASK_WORKTREE_GIT, argv)
+    for sweep_argv in probes.ALLOWED_GIT:
+        with pytest.raises(ArgvRejected):
+            check(ask_module.ASK_WORKTREE_GIT, sweep_argv)
+    with pytest.raises(ArgvRejected):
+        check(ask_module.ASK_READ_GIT, argv)
+
+
 def test_the_ask_read_argv_are_refused_by_the_sweep_checks():
     assert sweep_orca_refuses(("orchestration", "run-list", "--json"))
     assert sweep_git_refuses(("remote", "get-url", "origin"))
diff --git a/tests/engine/test_callsite_inventory.py b/tests/engine/test_callsite_inventory.py
index 39c6d970e..bbf56df1d 100644
--- a/tests/engine/test_callsite_inventory.py
+++ b/tests/engine/test_callsite_inventory.py
@@ -91,6 +91,14 @@ OTHER = {
         "subprocess.run",
         1,
     ),  # the shared, unchecked runner
+    (
+        "asks/decision_store.py",
+        "default_git_runner",
+        "subprocess.run",
+        1,
+    ),  # the decision ledger's git reads: its argv is a tuple built from a parameter, and the function
+    # checks it against ``ASK_WORKTREE_GIT`` plus ``ASK_ROOT_GIT`` before it starts the process
+    # (``test_the_decision_ledger_git_runner_checks_its_argv`` in test_callsite_static.py)
 }
 # The runner handed to a caller: the two ``net`` commands get the checked control-plane runner, and
 # ``sweep ledger`` keeps the unchecked one (its policy is checked by the static test only).
diff --git a/tests/engine/test_callsite_static.py b/tests/engine/test_callsite_static.py
index 60b7be6d0..7c8be7ad9 100644
--- a/tests/engine/test_callsite_static.py
+++ b/tests/engine/test_callsite_static.py
@@ -12,7 +12,7 @@ from __future__ import annotations
 import ast
 from pathlib import Path
 
-from .callsites import CLI, _consts, shape_ok, tokens
+from .callsites import CLI, STARTERS, _consts, shape_ok, tokens
 from .test_callsite_inventory import (
     CONTROL,
     GIT,
@@ -111,6 +111,49 @@ def test_the_git_call_is_seen_here_and_is_the_only_one():
     ]
 
 
+def test_the_decision_ledger_git_runner_checks_its_argv():
+    # The third git read of the asks package (issue 989, ``decision_store.default_git_runner``) is
+    # not a list literal: the runner is handed its argv, so the walker above cannot see it. This
+    # pins what it can see: one process start, in that function, after ``check`` of a policy that
+    # is built from exactly the worktree template and the root template.
+    path = CLI / "asks" / "decision_store.py"
+    tree = ast.parse(path.read_text(encoding="utf-8"))
+    runner = next(
+        n
+        for n in ast.walk(tree)
+        if isinstance(n, ast.FunctionDef) and n.name == "default_git_runner"
+    )
+    calls = [
+        (ast.unparse(c.func), c.lineno)
+        for c in ast.walk(runner)
+        if isinstance(c, ast.Call)
+    ]
+    starts = [line for name, line in calls if name == "subprocess.run"]
+    checks = [line for name, line in calls if name == "check"]
+    assert len(starts) == 1 and len(checks) == 1 and checks[0] < starts[0]
+    assert "_GIT_READS" in ast.unparse(
+        next(
+            c
+            for c in ast.walk(runner)
+            if isinstance(c, ast.Call) and ast.unparse(c.func) == "check"
+        )
+    )
+    policy = next(
+        n
+        for n in tree.body
+        if isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) == "_GIT_READS"
+    )
+    assert "ASK_WORKTREE_GIT.templates" in ast.unparse(policy)
+    assert "ASK_ROOT_GIT.templates" in ast.unparse(policy)
+    # no other process start in the file, and the file has no git argv literal of its own
+    assert [
+        ast.unparse(c.func)
+        for c in ast.walk(tree)
+        if isinstance(c, ast.Call) and ast.unparse(c.func) in STARTERS
+    ] == ["subprocess.run"]
+    assert argv_literals(path.read_text(encoding="utf-8")) == []
+
+
 def test_the_literals_are_found_at_all():
     # a floor, so a changed walker cannot pass with zero literals
     asks = sum(len(argv_literals(p.read_text(encoding="utf-8"))) for p in ASKS)
diff --git a/tests/engine/test_registry_modules.py b/tests/engine/test_registry_modules.py
index 5033b25e7..0e5136fec 100644
--- a/tests/engine/test_registry_modules.py
+++ b/tests/engine/test_registry_modules.py
@@ -53,9 +53,13 @@ def test_the_asks_spec_values():
         *ask_module.ASK_READ_ORCA.templates,
         *ask_module.ASK_SEND.templates,
     )
-    assert spec.allowlist.git == (
-        *ask_module.ASK_READ_GIT.templates,
-        *ask_module.ASK_ROOT_GIT.templates,
+    assert (
+        spec.allowlist.git
+        == (
+            *ask_module.ASK_READ_GIT.templates,
+            *ask_module.ASK_ROOT_GIT.templates,
+            *ask_module.ASK_WORKTREE_GIT.templates,  # the decision ledger's one added read (issue 989)
+        )
     )
 
 


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep, run state fresh, rows are leads): ASK_GIT is used at src/superclaude/cli/asks/module.py:231 and :233 (not changed by this task); the pin tests that read the git templates are tests/engine/test_allowlist_asks.py:19-23, test_allowlist_isolation.py:108-142, test_callsite_inventory.py:38, test_callsite_static.py:146-147 and test_registry_modules.py:59-61, all in the diff. No other dependent found.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
