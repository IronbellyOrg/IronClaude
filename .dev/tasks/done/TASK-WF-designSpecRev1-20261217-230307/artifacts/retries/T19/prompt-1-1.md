be98e661a0fe267d8122e4e12197005520c72393
Review one task for spec compliance.

Task brief: ## Task 19: Add the outstanding command and register the new subcommands

Depends on: Task 17, Task 18

Add the Click command `outstanding [--if-changed] [--json] [--all] [--with-decide]` to `src/superclaude/cli/asks/decision_commands.py` (created by Task 17) and register it on the existing `asks_group` (`src/superclaude/cli/asks/commands.py:72`; the existing commands `relay_command` line 95, `retire_net_command` line 139, `net_status_command` line 152 and the commands of Task 17 keep their exit codes). Exit codes (requirements section 8.1): `--if-changed` exits 0 only when it prints a changed nonempty list and then stores the fingerprint, prints exactly `outstanding: unchanged <first 8 hex>`, or prints exactly `outstanding: empty <first 8 hex>` for an empty list that became empty or is empty on the first run and stores it; every other outcome exits 3 with one line `outstanding: failed <reason token>` (`exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `state_write_failed`); exit 1 is never produced on purpose, and an uncaught exception or signal prints no sentinel. Without `--if-changed` the command prints the current list or `No outstanding decisions.`, never reads or writes the last-shown state, and exits 3 on damage after printing `ledger damaged: <n> unreadable lines in <path>` first. The two pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760) and the table in `docs/user-guide/cli-groups.md` (lines 133 to 137) get `outstanding` (the list is then relay, retire-net, net-status, repair, retire-copy, outstanding). Extend `tests/asks/test_decision_view.py` and `tests/engine/test_cli.py`.

Covers: REQ-989005

Acceptance criteria:
- `uv run pytest tests/asks tests/engine/test_cli.py -q` passes, including both updated command-list tests; check D runs: the empty-first, new, unchanged, answered-last and person-requested states print `outstanding: empty <8 hex>`, the list, `outstanding: unchanged <8 hex>`, `outstanding: empty <8 hex>` and the list; a fold patched to raise `RuntimeError`, a lock held past its timeout, a deleted `Coordinator.jsonl` and zero Coordinator checkouts each exit 3 with no sentinel.
- Automatic checks show only outstanding decisions on change or request: the changed list is printed once and the second identical run prints only the sentinel, with no table and no empty-decision notice outside the explicit request path.
- A process killed by a signal prints no sentinel (test with a subprocess).

AC ids (source order): T19.AC1; T19.AC2; T19.AC3
T19.AC1 = `uv run pytest tests/asks tests/engine/test_cli.py -q` passes, including both updated command-list tests; check D runs: the empty-first, new, unchanged, answered-last and person-requested states print `outstanding: empty <8 hex>`, the list, `outstanding: unchanged <8 hex>`, `outstanding: empty <8 hex>` and the list; a fold patched to raise `RuntimeError`, a lock held past its timeout, a deleted `Coordinator.jsonl` and zero Coordinator checkouts each exit 3 with no sentinel.
T19.AC2 = Automatic checks show only outstanding decisions on change or request: the changed list is printed once and the second identical run prints only the sentinel, with no table and no empty-decision notice outside the explicit request path.
T19.AC3 = A process killed by a signal prints no sentinel (test with a subprocess).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: be98e661a0fe267d8122e4e12197005520c72393
Diff against the start snapshot: diff --git a/docs/user-guide/cli-groups.md b/docs/user-guide/cli-groups.md
index fca0d810d..a253160e1 100644
--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -137,8 +137,9 @@ New since 6.1.0. Operator only. It relays the questions that worker terminals le
 | `net-status` | Says whether an old job is still listed, whether it is enabled, and when the last complete scan was. | none |
 | `repair` | Operator repair of a damaged decision-ledger source file (issue 989). Takes `SOURCE` (the `.dev/decisions/<worktree>.jsonl` file) and `EVIDENCE_DIR`. It keeps a private copy of the original bytes in `EVIDENCE_DIR`, rewrites the source to the lines before the first damaged one, puts the later valid lines back with their old event ids, and appends a `repaired` line. Nothing runs it automatically. | the two arguments only |
 | `retire-copy` | Copies a worktree's decision-ledger sources to their mirrors in the Coordinator checkout and says whether they are equal (issue 989). `scripts/worktree_cleanup.py` runs it before it removes a worktree, so a worktree whose source and mirror differ is never removed. Takes `WORKTREE` (an absolute path). | `--annotate` (after the removal: write one `source_retired` line per still-open ask of that worktree to `Coordinator.jsonl`, once each) |
+| `outstanding` | Prints the decisions the owner has not made yet (issue 989): one line per open question, oldest first, with its options, after a first line `scan: <time of the last complete scan> <coverage labels>`. With no option it always prints the current list, or `No outstanding decisions.`, and never reads or writes the last-shown state. | `--if-changed` (print the list only when it changed since the last time it was printed for this Coordinator checkout, else one line `outstanding: unchanged <8 hex>`; an empty list that just became empty, or is empty on the first run, prints `outstanding: empty <8 hex>`; it takes no other option), `--json` (print the `decisions-view/1` read model), `--all` (with `--json`: add answered and withdrawn entries), `--with-decide` (with `--json`: add the Decide results of open entries) |
 
-Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. When no Run can be chosen (none is bound and there are zero or several `COORD-<repo>` Runs, or the binding could not be read), `relay --check` prints the reason on standard error and exits `0`, and `relay --send` prints a JSON summary with `scan` set to `failed` and a `reason`, and exits `1`. The precheck gives its sweep child the smaller of 110 seconds and what is left of a 90 second budget (never less than 30 seconds); `--send` keeps 110 seconds. A scan closes only the ledger rows of the Claude project folders it could see, and an ask whose session was left out of ask coverage (a transcript that was cut, is idle past the window and joins no Orca worker) is resolved as `coverage_excluded`, which is not an answer. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. `repair` and `retire-copy` print one JSON object with a `status` and a `reason` token. `repair` exits `0` when it repaired the source, `2` when it refused and changed nothing (the source is not damaged or does not exist, holds a line of a newer format, or is a symlink; the exit code is the refusal's, not a usage error), and `3` when it failed (an evidence directory that cannot be written, a lock held past ten seconds, or an error after the source was replaced, in which case `changed` is `true` and `evidence_copy` names the file that holds the original bytes). `retire-copy` exits `0` when every source of the worktree equals its mirror (every byte through the source's last line feed; an unfinished last line is neither copied nor compared) or the worktree has no source, `2` when a source and its mirror differ, and `3` when it could not tell (no single Coordinator checkout, a busy lock, an I/O error). The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
+Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. When no Run can be chosen (none is bound and there are zero or several `COORD-<repo>` Runs, or the binding could not be read), `relay --check` prints the reason on standard error and exits `0`, and `relay --send` prints a JSON summary with `scan` set to `failed` and a `reason`, and exits `1`. The precheck gives its sweep child the smaller of 110 seconds and what is left of a 90 second budget (never less than 30 seconds); `--send` keeps 110 seconds. A scan closes only the ledger rows of the Claude project folders it could see, and an ask whose session was left out of ask coverage (a transcript that was cut, is idle past the window and joins no Orca worker) is resolved as `coverage_excluded`, which is not an answer. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. `repair` and `retire-copy` print one JSON object with a `status` and a `reason` token. `repair` exits `0` when it repaired the source, `2` when it refused and changed nothing (the source is not damaged or does not exist, holds a line of a newer format, or is a symlink; the exit code is the refusal's, not a usage error), and `3` when it failed (an evidence directory that cannot be written, a lock held past ten seconds, or an error after the source was replaced, in which case `changed` is `true` and `evidence_copy` names the file that holds the original bytes). `retire-copy` exits `0` when every source of the worktree equals its mirror (every byte through the source's last line feed; an unfinished last line is neither copied nor compared) or the worktree has no source, `2` when a source and its mirror differ, and `3` when it could not tell (no single Coordinator checkout, a busy lock, an I/O error). `outstanding --if-changed` exits `0` in three cases only: it printed a changed nonempty list (and then stored its fingerprint), it printed `outstanding: unchanged <8 hex>`, or it printed `outstanding: empty <8 hex>` (and stored it). Every other outcome exits `3` and prints one line `outstanding: failed <reason>`, where the reason is `exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source` (a registered source, or `Coordinator.jsonl`, absent or unreadable), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` or `state_write_failed` (a failed write of the stored fingerprint, also after the list was printed). A damaged source never advances the stored fingerprint. Without `--if-changed`, `outstanding` uses the same exit `3` on any failure; on damage it first prints `ledger damaged: <n> unreadable lines in <path>`, then the list built from the readable lines. Exit `1` is never produced on purpose, and a process killed by a signal prints no sentinel. The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
 
 ## `superclaude contract`
 
diff --git a/src/superclaude/cli/asks/commands.py b/src/superclaude/cli/asks/commands.py
index 1f05ed27b..77982836d 100644
--- a/src/superclaude/cli/asks/commands.py
+++ b/src/superclaude/cli/asks/commands.py
@@ -17,7 +17,11 @@ from superclaude.cli.sweep import probes
 
 from . import module as ask_module
 from . import net, relay, store
-from .decision_commands import repair_command, retire_copy_command
+from .decision_commands import (
+    outstanding_command,
+    repair_command,
+    retire_copy_command,
+)
 from .policy import ASK_CONTROL, checked_runner
 
 # The control-plane runner: checks the argv against ``ASK_CONTROL``, then calls ``orca_runner`` as
@@ -170,5 +174,6 @@ def net_status_command() -> None:
 
 
 # The decision ledger's commands (issue 989) live in ``decision_commands.py``.
+asks_group.add_command(outstanding_command)
 asks_group.add_command(repair_command)
 asks_group.add_command(retire_copy_command)
diff --git a/src/superclaude/cli/asks/decision_commands.py b/src/superclaude/cli/asks/decision_commands.py
index 64dcb0205..5d30abe02 100644
--- a/src/superclaude/cli/asks/decision_commands.py
+++ b/src/superclaude/cli/asks/decision_commands.py
@@ -2,21 +2,39 @@
 
 ``retire-copy`` is run by ``scripts/worktree_cleanup.py`` before a worktree is removed (and, with
 ``--annotate``, after it); ``repair`` is the operator repair of a damaged source. Both are thin
-wrappers: the work is in ``decision_store`` and its result maps to an exit code here. They are
-registered on ``asks_group`` by ``commands.py``.
+wrappers: the work is in ``decision_store`` and its result maps to an exit code here. ``outstanding``
+(requirements 8) reads every source, folds them and prints the list the owner still has to decide,
+only when it changed if ``--if-changed`` is given. They are registered on ``asks_group`` by
+``commands.py``.
 """
 
 from __future__ import annotations
 
 import json
+import os
 import sys
+from dataclasses import dataclass, field
+from datetime import datetime
 from pathlib import Path
+from typing import NoReturn
 
 import click
 
-from superclaude.cli.engine.state import LOCK_TIMEOUT_SECONDS
+from superclaude.cli.engine.clock import iso_utc, utc_now
+from superclaude.cli.engine.state import (
+    LOCK_TIMEOUT_SECONDS,
+    LockTimeout,
+    module_state_path,
+    read_module_state,
+    root_key,
+)
+from superclaude.cli.sweep import ledger as run_ledger
 
 from . import decision_store
+from . import decision_view as view_mod
+from .decision_fold import fold
+from .decision_record import MAX_EVENT_BYTES, Problem
+from .decision_store import COORDINATOR_SOURCE, FILE_LEVEL, Failure, ReadResult
 
 # Read when a command runs, so a test can shorten the wait for a busy lock.
 LOCK_TIMEOUT_S: float = LOCK_TIMEOUT_SECONDS
@@ -81,3 +99,286 @@ def repair_command(source: Path, evidence_dir: Path) -> None:
         changed=result.changed,
     )
     sys.exit({"repaired": 0, "refused": 2}.get(result.status, 3))
+
+
+# ---------------------------------------------------------------------- outstanding (requirements 8)
+
+_CHECKOUT_TOKENS = ("coordinator_checkout_missing", "coordinator_checkout_ambiguous")
+
+
+class _Failed(Exception):
+    """A read or a state write that cannot be trusted; ``reason`` is the token printed after
+    ``outstanding: failed`` (requirements 8.1)."""
+
+    def __init__(self, reason: str):
+        super().__init__(reason)
+        self.reason = reason
+
+
+@dataclass
+class _World:
+    """One read of the ledger: the fold input, where each file was read from, and the Coordinator
+    checkout root (the key of the last-shown state, requirements 8.3)."""
+
+    root: Path
+    pairs: list[tuple[str, ReadResult]] = field(default_factory=list)
+    where: dict[str, tuple[str, str]] = field(default_factory=dict)
+
+    def add(self, name: str, result: ReadResult, path: Path, read_from: str) -> None:
+        self.pairs.append((name, result))
+        self.where[name] = (str(path), read_from)
+
+
+def _first_line(path: Path) -> bytes | None:
+    """The first line of ``path`` (``b""`` for an empty file), or None when it cannot be opened."""
+    try:
+        with open(path, "rb") as handle:
+            return handle.readline(MAX_EVENT_BYTES + 2)
+    except OSError:
+        return None
+
+
+def _read_world(git_runner: decision_store.GitRunner, root: Path) -> _World:
+    """Read every source the way requirements 6.7 and 8.1 say; raise ``_Failed`` when none can be trusted.
+
+    A registered source is read live, else (when it cannot be opened) from its mirror (``read_from``
+    in the view). A source that is gone while its mirror exists, or ``Coordinator.jsonl`` absent or
+    unreadable (FR-018), carries a file-level ``missing_source`` problem. A mirror with no registered
+    source is a retired source and is read as complete history (6.7 step 5).
+    """
+    coordinator = decision_store.coordinator_checkout(git_runner, root)
+    if isinstance(coordinator, Failure):
+        # a failed git read is not one of the two checkout tokens: it is an exception of the lookup
+        raise _Failed(
+            coordinator.reason
+            if coordinator.reason in _CHECKOUT_TOKENS
+            else "exception"
+        )
+    registered = decision_store.registered_sources(git_runner, root)
+    if isinstance(registered, Failure):
+        raise _Failed("exception")
+    world = _World(coordinator.root)
+    taken: set[Path] = (
+        set()
+    )  # mirrors of a registered source: byte prefixes, already read
+    for source in registered:
+        if source.root == coordinator.root:
+            continue  # its ledger is Coordinator.jsonl, read below
+        result = decision_store.read_registered(source, coordinator)
+        live = _first_line(source.path)
+        mirrors = coordinator.mirrors_of(source.name)
+        # the mirror of this source has its first line; one with another first line is a retired
+        # worktree's (the name was reused) and is read below
+        taken.update(m for m in mirrors if live is None or _first_line(m) == live)
+        if mirrors and any(
+            p.reason.startswith("unreadable") for p in result.file_problems
+        ):
+            for mirror in (
+                mirrors
+            ):  # requirements 8.1: the live source when readable, else its mirror
+                world.add(
+                    mirror.name, decision_store.read_source(mirror), mirror, "mirror"
+                )
+            continue
+        world.add(f"{source.name}.jsonl", result, source.path, "source")
+    try:
+        found = sorted(coordinator.folder.iterdir())
+    except FileNotFoundError:
+        found = []
+    except OSError as exc:
+        raise _Failed("missing_source") from exc
+    for path in found:
+        if (
+            path in taken
+            or path == coordinator.source_path
+            or not path.name.endswith(".jsonl")
+            or ".diverged-"
+            in path.name  # the pre-repair copy of a mirror: damage kept as evidence
+            or not path.is_file()
+        ):
+            continue
+        name = (
+            path.name if path.name not in world.where else f"{path.stem}.retired.jsonl"
+        )
+        world.add(name, decision_store.read_source(path), path, "mirror")
+    own = coordinator.source_path
+    result = decision_store.read_source(own)
+    if not os.path.lexists(
+        own
+    ):  # FR-018: a registered source that is absent is missing evidence
+        result = ReadResult(problems=[Problem(str(own), FILE_LEVEL, "missing_source")])
+    world.add(f"{COORDINATOR_SOURCE}.jsonl", result, own, "source")
+    return world
+
+
+def _scan(coordinator_root: Path, cwd: Path) -> tuple[str | None, list[str]]:
+    """``scan_at`` and the coverage labels of the view (requirements 8.4, 8.8).
+
+    ``scan_at`` is the Run ledger's ``last_scan_at``: when ``asks relay`` last finished a complete
+    scan (the time ``net-status`` reports). ``cursor_behind`` comes from the asks module's engine
+    record (``reason_code``), looked up under the Coordinator checkout and the folder this command
+    runs in.
+    shortcut: the engine keeps one reason per tick and ``cursor_behind`` is last in its order, so the
+    label shows only when no other reason hides it; upgrade to a stored label if that is too coarse.
+    """
+    when = run_ledger.last_scan(run_ledger.ledger_path(None))
+    labels: list[str] = []
+    for root in (coordinator_root, cwd):
+        record, _ = read_module_state(module_state_path(root_key(root), "asks"))
+        if record is not None:
+            if record.reason_code == "cursor_behind":
+                labels.append("cursor_behind")
+            break
+    return (iso_utc(when) if when is not None else None), labels
+
+
+def _build(
+    git_runner: decision_store.GitRunner,
+    now: datetime,
+    *,
+    history: bool = False,
+    decided: bool = False,
+) -> tuple[dict, Path]:
+    """The ``decisions-view/1`` of this checkout's project and the Coordinator checkout root."""
+    cwd = Path.cwd()
+    world = _read_world(git_runner, cwd)
+    scan_at, labels = _scan(world.root, cwd)
+    view = view_mod.build_view(
+        fold(world.pairs),
+        now,
+        history=history,
+        decided=decided,
+        annotations=view_mod.annotations_of(world.pairs),
+        scan_at=scan_at,
+        labels=labels,
+        locations=world.where,
+    )
+    return view, world.root
+
+
+def _fail(reason: str) -> NoReturn:
+    click.echo(view_mod.failed_line(reason))
+    sys.exit(3)
+
+
+def _check_changed(git_runner: decision_store.GitRunner, now: datetime) -> None:
+    """``--if-changed`` (requirements 8.1): print once, then store; print only the sentinel when unchanged.
+
+    The view is built before the last-shown lock is taken, so two checks that overlap may print a
+    list twice; the lock keeps the stored value whole.
+    """
+    view, root = _build(git_runner, now)
+    reason = view_mod.failure_reason(view)
+    if (
+        reason is not None
+    ):  # a damaged, newer or missing source never advances the state (8.2)
+        raise _Failed(reason)
+    last = view_mod.LastShown(root)
+    with last.lock(LOCK_TIMEOUT_S):
+        try:
+            shown = last.read(now)
+        except OSError as exc:  # the rename of an invalid state file failed
+            raise _Failed("state_write_failed") from exc
+        state = view_mod.change_state(view, shown)
+        digest = view_mod.fingerprint(view)
+        if state == "unchanged":
+            click.echo(view_mod.unchanged_line(digest))
+            return
+        click.echo(
+            view_mod.render_outstanding(view)
+            if state == "list"
+            else view_mod.empty_line(digest)
+        )
+        try:
+            last.store(
+                view, now
+            )  # store-on-print (8.1): a failure here follows the printed list
+        except OSError as exc:
+            raise _Failed("state_write_failed") from exc
+
+
+def _damage_lines(view: dict) -> list[str]:
+    """One ``ledger damaged: <n> unreadable lines in <path>`` line per damaged source (8.1)."""
+    counts: dict[str, int] = {}
+    for problem in view["problems"]:
+        if problem["offset"] != FILE_LEVEL:
+            counts[problem["source"]] = counts.get(problem["source"], 0) + 1
+    return [view_mod.damaged_line(n, path) for path, n in sorted(counts.items())]
+
+
+@click.command("outstanding")
+@click.option(
+    "--if-changed",
+    "if_changed",
+    is_flag=True,
+    help="Change-only view: print the list when it changed, else one sentinel line.",
+)
+@click.option(
+    "--json", "as_json", is_flag=True, help="Print the decisions-view/1 read model."
+)
+@click.option(
+    "--all",
+    "history",
+    is_flag=True,
+    help="With --json: add answered and withdrawn entries (resolved history).",
+)
+@click.option(
+    "--with-decide",
+    "with_decide",
+    is_flag=True,
+    help="With --json: add the Decide results of open entries.",
+)
+def outstanding_command(
+    if_changed: bool, as_json: bool, history: bool, with_decide: bool
+) -> None:
+    """Print the decisions the owner still has to make (requirements 8).
+
+    Without options: the current list, or "No outstanding decisions."; it never reads or writes the
+    last-shown state. With --if-changed: exit 0 only after it printed a changed list (then it stores
+    the fingerprint), "outstanding: unchanged <8 hex>", or "outstanding: empty <8 hex>". Every other
+    outcome exits 3 and prints one line "outstanding: failed <reason>" (exception, lock_timeout,
+    damaged_source, newer_version, missing_source, coordinator_checkout_missing,
+    coordinator_checkout_ambiguous, state_write_failed); on damage the request path first prints
+    "ledger damaged: <n> unreadable lines in <path>", then the list. Exit 1 is never produced on
+    purpose, and a process killed by a signal prints no sentinel.
+    """
+    if if_changed:
+        if as_json or history or with_decide:
+            raise click.UsageError("--if-changed takes no other option")
+        try:
+            _check_changed(decision_store.default_git_runner, utc_now())
+        except _Failed as exc:
+            _fail(exc.reason)
+        except view_mod.ViewIncomplete as exc:
+            _fail(exc.reason)
+        except LockTimeout:
+            _fail("lock_timeout")
+        except (
+            Exception
+        ):  # a signal (BaseException) must still kill the process with no sentinel
+            _fail("exception")
+        return
+    try:
+        view, _ = _build(
+            decision_store.default_git_runner,
+            utc_now(),
+            history=history,
+            decided=with_decide,
+        )
+    except _Failed as exc:
+        _fail(exc.reason)
+    except LockTimeout:
+        _fail("lock_timeout")
+    except Exception:
+        _fail("exception")
+    reason = view_mod.failure_reason(view)
+    if as_json:
+        click.echo(json.dumps(view, indent=1))
+    else:
+        if reason == "damaged_source":
+            for line in _damage_lines(view):
+                click.echo(line)
+        elif reason is not None:
+            _fail(reason)
+        click.echo(view_mod.render_outstanding(view))
+    sys.exit(0 if reason is None else 3)
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 92cf45d9f..e7d0d6ddd 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -993,13 +993,14 @@ def test_the_retire_command_exits_1_when_the_job_cannot_be_removed(monkeypatch):
     assert result.exit_code == 1 and json.loads(result.output)["status"] == "failed"
 
 
-def test_the_asks_group_has_the_relay_retire_status_repair_and_retire_copy_commands_only():
+def test_the_asks_group_has_the_relay_retire_status_repair_retire_copy_and_outstanding_commands_only():
     assert set(commands.asks_group.commands) == {
         "relay",
         "retire-net",
         "net-status",
         "repair",
         "retire-copy",
+        "outstanding",
     }
 
 
@@ -1012,7 +1013,14 @@ def test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names()
     assert result.exit_code == 0, result.output
     block = result.output.split("Commands:", 1)[1]
     names = sorted(ln.split()[0] for ln in block.splitlines() if ln.startswith("  "))
-    assert names == ["net-status", "relay", "repair", "retire-copy", "retire-net"]
+    assert names == [
+        "net-status",
+        "outstanding",
+        "relay",
+        "repair",
+        "retire-copy",
+        "retire-net",
+    ]
 
 
 def test_net_status_reports_a_leftover_job_and_a_lapsed_scan():
diff --git a/tests/asks/test_decision_view.py b/tests/asks/test_decision_view.py
index 0963b3bce..c3dc6d41c 100644
--- a/tests/asks/test_decision_view.py
+++ b/tests/asks/test_decision_view.py
@@ -12,17 +12,27 @@ import builtins
 import hashlib
 import json
 import os
+import signal
 import stat
+import subprocess
+import sys
+import time
 from datetime import datetime, timezone
 from pathlib import Path
 
 import pytest
+from click.testing import CliRunner
 
+from superclaude.cli.asks import decision_commands as dc
+from superclaude.cli.asks import decision_store as ds
 from superclaude.cli.asks import decision_view as dv
+from superclaude.cli.asks.commands import asks_group
 from superclaude.cli.asks.decision_fold import fold
 from superclaude.cli.asks.decision_record import build_event_id
 from superclaude.cli.asks.decision_store import Source, read_source
+from superclaude.cli.engine import state as engine_state
 from superclaude.cli.engine.state import LockTimeout, root_key
+from tests.asks.test_decision_rollup import ORIGIN, FakeGit, porcelain
 from tests.asks.test_decision_store import (
     ASK,
     COORD,
@@ -917,3 +927,490 @@ def test_age_text_uses_one_short_unit():
         "1d",
         "4d",
     ]
+
+
+# ============================================== the outstanding command (Task 19, requirements 8)
+#
+# The real command, the real fold and real files under ``tmp_path``; only the git reads are a canned
+# ``FakeGit`` (the lookups of ``decision_store``), and the state home, the Run ledger and the working
+# folder are moved under ``tmp_path``. No test here builds a tool result, so none carries ``stand_in``.
+
+
+class Cmd:
+    """A main checkout, a Coordinator checkout and one worktree, and the command's environment."""
+
+    def __init__(self, tmp_path: Path, monkeypatch):
+        self.base = tmp_path / "repo"
+        self.main = self.base / "main"
+        self.coord = self.base / "Coordinator"
+        self.wt = self.base / "issue-989"
+        self.xdg = tmp_path / "xdg"
+        self.run_ledger = tmp_path / "run-ledger.json"
+        for folder in (self.main, self.coord, self.wt):
+            folder.mkdir(parents=True)
+        for writable in (self.main, self.coord, self.wt, self.xdg, self.run_ledger):
+            assert tmp_path.resolve() in writable.resolve().parents  # M-7
+        self.git = FakeGit(
+            porcelain(
+                (self.main, "master"),
+                (self.coord, "Coordinator"),
+                (self.wt, "ironbelly/issue-989"),
+            )
+        )
+        monkeypatch.setenv("XDG_STATE_HOME", str(self.xdg))
+        monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(self.run_ledger))
+        monkeypatch.setattr(ds, "default_git_runner", self.git)
+        monkeypatch.chdir(self.main)
+        self.coordinator()  # Coordinator.jsonl exists (an absent one is missing evidence)
+
+    @property
+    def folder(self) -> Path:
+        return self.wt / ".dev" / "decisions"
+
+    @property
+    def coord_folder(self) -> Path:
+        return self.coord / ".dev" / "decisions"
+
+    def ledger(self, *events: dict, name: str = "issue-989.jsonl") -> Path:
+        return write_source(self.folder, name, list(events))
+
+    def coordinator(self, *events: dict) -> Path:
+        self.coord_folder.mkdir(parents=True, exist_ok=True)
+        (self.coord_folder / "Coordinator.jsonl").touch()
+        return write_source(self.coord_folder, "Coordinator.jsonl", list(events))
+
+    def run(self, *args: str):
+        return CliRunner().invoke(asks_group, ["outstanding", *args])
+
+    @property
+    def last(self) -> dv.LastShown:
+        return dv.LastShown(self.coord, self.xdg)
+
+
+@pytest.fixture
+def cmd(tmp_path, monkeypatch) -> Cmd:
+    return Cmd(tmp_path, monkeypatch)
+
+
+EMPTY8 = hashlib.sha256(b"[]").hexdigest()[:8]
+ONE8 = expected_fingerprint([[ASK, hash_of(1), "open", []]])[:8]
+
+
+def assert_failed(result, token: str) -> None:
+    """Exit 3 and exactly one line, the failure sentinel, and no other sentinel."""
+    assert (result.exit_code, result.output) == (3, f"outstanding: failed {token}\n")
+
+
+def test_check_d_the_five_states_print_in_order(cmd):
+    first = cmd.run("--if-changed")  # empty on the first run
+    assert (first.exit_code, first.output) == (0, f"outstanding: empty {EMPTY8}\n")
+
+    cmd.ledger(ask_event(1))  # a new ask: the list, once
+    second = cmd.run("--if-changed")
+    lines = second.output.splitlines()
+    assert second.exit_code == 0 and lines[0] == "scan: unknown"
+    assert lines[1].startswith("q-000001 | issue-989 | ") and len(lines) == 2
+    assert "outstanding:" not in second.output
+
+    third = cmd.run("--if-changed")  # nothing changed: the sentinel only
+    assert (third.exit_code, third.output) == (
+        0,
+        f"outstanding: unchanged {ONE8}\n",
+    )
+
+    cmd.coordinator(close_event("answered", ASK, "rec1"))  # the last question closed
+    fourth = cmd.run("--if-changed")
+    assert (fourth.exit_code, fourth.output) == (0, f"outstanding: empty {EMPTY8}\n")
+
+    cmd.ledger(ask_event(2))  # a person asks: the list, and nothing is stored
+    held = cmd.last.path.read_bytes()
+    request = cmd.run()
+    assert request.exit_code == 0
+    assert request.output.startswith("scan: unknown\nq-000002 | issue-989 | ")
+    assert cmd.last.path.read_bytes() == held
+    assert cmd.last.read(NOW).fingerprint[:8] == EMPTY8  # still the empty value
+    assert cmd.run("--if-changed").output.startswith("scan: unknown\nq-000002")
+
+
+def test_the_second_identical_run_prints_only_the_sentinel_and_no_empty_notice(cmd):
+    cmd.ledger(ask_event(1), ask_event(2))
+    assert cmd.run("--if-changed").output.startswith("scan: unknown\n")
+    for _ in range(2):
+        again = cmd.run("--if-changed")
+        assert again.exit_code == 0
+        assert again.output.count("\n") == 1  # one line: no table, no list
+        assert again.output.startswith("outstanding: unchanged ")
+        assert "q-0000" not in again.output and "scan:" not in again.output
+
+    cmd.ledger(
+        close_event("answered", ASK, "r1"), close_event("answered", aid(2), "r2")
+    )
+    assert cmd.run("--if-changed").output == f"outstanding: empty {EMPTY8}\n"
+    for _ in range(
+        2
+    ):  # an empty list is never "No outstanding decisions." outside a request
+        assert cmd.run("--if-changed").output == f"outstanding: unchanged {EMPTY8}\n"
+    assert cmd.run().output == "No outstanding decisions.\n"  # the request path only
+
+
+def test_a_fold_that_raises_exits_3_with_the_exception_token(cmd, monkeypatch):
+    cmd.ledger(ask_event(1))
+
+    def boom(*args, **kwargs):
+        raise RuntimeError("boom")
+
+    monkeypatch.setattr(dc, "fold", boom)
+    assert_failed(cmd.run("--if-changed"), "exception")
+    assert not cmd.last.path.exists()  # nothing was stored
+
+
+def test_a_lock_held_past_its_timeout_exits_3_with_lock_timeout(cmd, monkeypatch):
+    cmd.ledger(ask_event(1))
+    monkeypatch.setattr(dc, "LOCK_TIMEOUT_S", 0.2)
+    with cmd.last.lock():
+        assert_failed(cmd.run("--if-changed"), "lock_timeout")
+    assert cmd.run("--if-changed").exit_code == 0  # free again
+
+
+def test_a_deleted_coordinator_source_exits_3_with_missing_source(cmd):
+    cmd.ledger(ask_event(1))
+    (cmd.coord_folder / "Coordinator.jsonl").unlink()
+    assert_failed(cmd.run("--if-changed"), "missing_source")
+    assert not cmd.last.path.exists()
+    assert_failed(cmd.run(), "missing_source")  # the request path fails alike
+
+
+def test_zero_or_two_coordinator_checkouts_exit_3(cmd):
+    cmd.ledger(ask_event(1))
+    cmd.git.listing = porcelain((cmd.main, "master"), (cmd.wt, "ironbelly/issue-989"))
+    assert_failed(cmd.run("--if-changed"), "coordinator_checkout_missing")
+
+    second = cmd.base / "Coordinator-2"
+    second.mkdir()
+    cmd.git.listing = porcelain(
+        (cmd.main, "master"), (cmd.coord, "Coordinator"), (second, "Coordinator")
+    )
+    assert_failed(cmd.run("--if-changed"), "coordinator_checkout_ambiguous")
+    assert not cmd.last.path.exists()
+
+
+def test_an_unreadable_worktree_list_exits_3_with_the_exception_token(cmd):
+    cmd.git.listing = 1  # ``git worktree list`` fails
+    assert_failed(cmd.run("--if-changed"), "exception")
+
+
+def test_a_damaged_source_exits_3_and_never_advances_the_stored_fingerprint(cmd):
+    cmd.ledger(ask_event(1))
+    assert cmd.run("--if-changed").output.startswith("scan:")
+    stored = cmd.last.path.read_bytes()
+
+    cmd.ledger(ask_event(2))
+    damage(cmd.folder / "issue-989.jsonl")
+    assert_failed(cmd.run("--if-changed"), "damaged_source")
+    assert cmd.last.path.read_bytes() == stored
+
+
+def test_a_source_of_a_newer_format_exits_3_with_newer_version(cmd):
+    cmd.ledger(ask_event(1))
+    newer(cmd.folder / "issue-989.jsonl")
+    assert_failed(cmd.run("--if-changed"), "newer_version")
+    assert not cmd.last.path.exists()
+
+
+def test_a_source_that_is_gone_while_its_mirror_exists_exits_3_with_missing_source(cmd):
+    path = cmd.ledger(ask_event(1))
+    cmd.coord_folder.mkdir(parents=True, exist_ok=True)
+    (cmd.coord_folder / "issue-989.jsonl").write_bytes(path.read_bytes())
+    path.unlink()
+    assert_failed(cmd.run("--if-changed"), "missing_source")
+
+
+def test_a_failed_state_write_after_the_list_was_printed_exits_3(cmd, monkeypatch):
+    cmd.ledger(ask_event(1))
+
+    def refuse(self, fingerprint_hex, now):
+        raise OSError("disk full")
+
+    monkeypatch.setattr(dv.LastShown, "write", refuse)
+    result = cmd.run("--if-changed")
+    lines = result.output.splitlines()
+    assert result.exit_code == 3
+    assert (
+        lines[0] == "scan: unknown"
+        and lines[-1] == "outstanding: failed state_write_failed"
+    )
+    assert not cmd.last.path.exists()  # so the next check shows the list again
+
+
+def test_a_failed_rename_of_an_invalid_state_file_exits_3_with_state_write_failed(
+    cmd, monkeypatch
+):
+    cmd.ledger(ask_event(1))
+    cmd.last.path.parent.mkdir(parents=True)
+    cmd.last.path.write_text("not json")
+
+    def refuse(self, target):
+        raise OSError("read only")
+
+    monkeypatch.setattr(Path, "rename", refuse)
+    assert_failed(cmd.run("--if-changed"), "state_write_failed")
+
+
+def test_an_invalid_state_file_is_a_first_run_never_unchanged(cmd):
+    cmd.ledger(ask_event(1))
+    cmd.last.path.parent.mkdir(parents=True)
+    cmd.last.path.write_text(
+        json.dumps({"v": 9, "root": str(cmd.coord), "fingerprint": "ab" * 32})
+    )
+    result = cmd.run("--if-changed")
+    assert result.exit_code == 0 and result.output.startswith("scan: unknown\nq-000001")
+    assert len(list(cmd.last.path.parent.glob("*.invalid-*"))) == 1
+
+
+# ------------------------------------------------------------------------- the request path
+
+
+def test_the_request_path_prints_the_list_or_the_empty_line_and_touches_no_state(
+    cmd, monkeypatch
+):
+    def never(*args, **kwargs):
+        raise AssertionError("the request path touched the last-shown state")
+
+    for name in ("read", "write", "store", "lock"):
+        monkeypatch.setattr(dv.LastShown, name, never)
+
+    empty = cmd.run()
+    assert (empty.exit_code, empty.output) == (0, "No outstanding decisions.\n")
+    cmd.ledger(ask_event(1, options=OPTIONS, question="Which branch?"))
+    listed = cmd.run()
+    assert listed.exit_code == 0
+    assert listed.output.splitlines()[2:] == [
+        "1. integration - the testing branch",
+        "2. master",
+    ]
+    assert not cmd.xdg.exists()  # not even the state folder was made
+
+
+def test_a_damaged_source_on_the_request_path_prints_the_damage_line_then_the_list(cmd):
+    path = cmd.ledger(ask_event(1))
+    damage(path)
+    result = cmd.run()
+    lines = result.output.splitlines()
+    assert result.exit_code == 3
+    assert lines[0] == f"ledger damaged: 1 unreadable lines in {path}"
+    assert lines[1] == "scan: unknown" and lines[2].startswith("q-000001 | ")
+    assert not any(line.startswith("outstanding:") for line in lines)
+
+
+def test_any_other_failure_on_the_request_path_prints_the_failed_line(cmd):
+    cmd.ledger(ask_event(1))
+    newer(cmd.folder / "issue-989.jsonl")
+    assert_failed(cmd.run(), "newer_version")
+
+
+def test_json_prints_the_read_model_and_all_and_with_decide_widen_it(cmd):
+    cmd.ledger(
+        ask_event(1),
+        ask_event(2),
+        close_event("answered", ASK, "rec1"),
+        decided(2, "quick"),
+    )
+    plain = json.loads(cmd.run("--json").output)
+    assert plain["schema"] == "decisions-view/1" and plain["complete"] is True
+    [open_item] = plain["items"]
+    assert open_item["ask_id"] == aid(2) and open_item["decided"] == []
+
+    full = json.loads(cmd.run("--json", "--all", "--with-decide").output)
+    by_id = {i["ask_id"]: i for i in full["items"]}
+    assert {a: i["status"] for a, i in by_id.items()} == {
+        ASK: "answered",
+        aid(2): "open",
+    }
+    assert [d["pipeline"] for d in by_id[aid(2)]["decided"]] == ["quick"]
+    sources = {s["name"]: s for s in full["sources"]}
+    assert sources["issue-989.jsonl"]["read_from"] == "source"
+    assert sources["issue-989.jsonl"]["path"] == str(cmd.folder / "issue-989.jsonl")
+    assert not cmd.last.path.exists()
+
+
+def test_json_of_a_damaged_ledger_is_still_the_model_and_exits_3(cmd):
+    damage(cmd.ledger(ask_event(1)))
+    result = cmd.run("--json")
+    assert result.exit_code == 3
+    view = json.loads(result.output)
+    assert view["complete"] is False and view["problems"]
+
+
+def test_if_changed_takes_no_other_option(cmd):
+    for other in ("--json", "--all", "--with-decide"):
+        result = cmd.run("--if-changed", other)
+        assert result.exit_code == 2 and "outstanding:" not in result.output
+
+
+# ---------------------------------------------------- what is read: mirrors, retired, scan time
+
+
+def test_a_mirror_of_a_registered_source_is_not_read_twice(cmd):
+    path = cmd.ledger(ask_event(1, question="Once?"))
+    cmd.coord_folder.mkdir(parents=True, exist_ok=True)
+    (cmd.coord_folder / "issue-989.jsonl").write_bytes(path.read_bytes())
+
+    view = json.loads(cmd.run("--json").output)
+    assert [s["name"] for s in view["sources"]] == [  # no second entry for the mirror
+        "Coordinator.jsonl",
+        "issue-989.jsonl",
+        "main.jsonl",
+    ]
+    assert [i["question"] for i in view["items"]] == ["Once?"]
+
+
+def test_a_source_that_cannot_be_opened_is_read_from_its_mirror(cmd):
+    path = cmd.ledger(ask_event(1, question="From the mirror?"))
+    cmd.coord_folder.mkdir(parents=True, exist_ok=True)
+    mirror = cmd.coord_folder / "issue-989.jsonl"
+    mirror.write_bytes(path.read_bytes())
+    path.unlink()
+    path.mkdir()  # a folder where the file was: not readable, not absent
+
+    result = cmd.run("--json")
+    view = json.loads(result.output)
+    assert result.exit_code == 0 and view["complete"] is True
+    [source] = [s for s in view["sources"] if s["name"] == "issue-989.jsonl"]
+    assert (source["read_from"], source["path"], source["status"]) == (
+        "mirror",
+        str(mirror),
+        "ok",
+    )
+    assert [i["question"] for i in view["items"]] == ["From the mirror?"]
+
+
+def test_a_mirror_without_a_registered_source_is_a_retired_source_read_as_history(cmd):
+    cmd.coord_folder.mkdir(parents=True, exist_ok=True)
+    retired_file = write_source(
+        cmd.coord_folder,
+        "issue-7.jsonl",
+        [ask_event(2, question="Left open?"), ask_event(3, question="Also open?")],
+    )
+    cmd.coordinator(retired(2, source="issue-7.jsonl"))
+
+    result = cmd.run()
+    lines = result.output.splitlines()
+    assert result.exit_code == 0
+    assert lines[1].startswith("q-000003 | ") and "Also open?" in lines[1]
+    assert lines[-1] == "1 open questions from retired worktrees"
+    assert "Left open?" not in result.output  # one counted line, not a row
+    view = json.loads(cmd.run("--json").output)
+    [source] = [s for s in view["sources"] if s["name"] == "issue-7.jsonl"]
+    assert (source["read_from"], source["path"]) == ("mirror", str(retired_file))
+    # a retire is not an answer: both asks stay open and in the fingerprint
+    assert len([i for i in view["items"] if i["status"] == "open"]) == 2
+
+
+def test_a_diverged_copy_of_a_mirror_is_not_read(cmd):
+    cmd.coord_folder.mkdir(parents=True, exist_ok=True)
+    stale = write_source(
+        cmd.coord_folder, "issue-7.diverged-20261218T090000Z.jsonl", []
+    )
+    stale.write_bytes(
+        b"{this is not json\n"
+    )  # the pre-repair bytes: damage kept as evidence
+    assert cmd.run("--if-changed").output == f"outstanding: empty {EMPTY8}\n"
+
+
+def test_the_scan_line_carries_the_last_complete_scan_and_the_cursor_behind_label(cmd):
+    cmd.run_ledger.write_text(
+        json.dumps(
+            {
+                "version": 1,
+                "generated_at": "2026-12-18T09:00:00Z",
+                "runs": [],
+                "last_scan_at": "2026-12-18T09:55:00Z",
+            }
+        )
+    )
+    cmd.ledger(ask_event(1))
+    assert cmd.run().output.splitlines()[0] == "scan: 2026-12-18T09:55:00Z"
+
+    key = root_key(cmd.coord)
+    record = engine_state.ModuleState(
+        module_id="asks",
+        root_key=key,
+        attempt_id="a1",
+        started_at="2026-12-18T09:50:00Z",
+        cycle_started_at="2026-12-18T09:50:00Z",
+        status="degraded",
+        finished_at="2026-12-18T09:51:00Z",
+        failure_count=1,
+        reason_code="cursor_behind",
+    )
+    engine_state.write_module_state(
+        engine_state.module_state_path(key, "asks", cmd.xdg), record
+    )
+    behind = cmd.run("--if-changed")
+    assert behind.output.splitlines()[0] == "scan: 2026-12-18T09:55:00Z cursor_behind"
+    # a label is printed and never fingerprinted
+    assert cmd.run("--if-changed").output == f"outstanding: unchanged {ONE8}\n"
+    assert json.loads(cmd.run("--json").output)["complete"] is False
+
+
+# ----------------------------------------------------------------- a signal prints no sentinel
+
+HOLD = r"""
+import sys, time
+from pathlib import Path
+from superclaude.cli.asks import decision_store, decision_view
+from superclaude.cli.main import main
+
+ready, listing, origin = sys.argv[1:4]
+
+
+def git(argv):
+    if argv[2:] == ["worktree", "list", "--porcelain"]:
+        return 0, listing
+    return 0, origin
+
+
+def hold(self, now):  # inside the last-shown lock, before anything is printed
+    Path(ready).write_text("ready")
+    time.sleep(60)
+
+
+decision_store.default_git_runner = git
+decision_view.LastShown.read = hold
+main(args=["asks", "outstanding", "--if-changed"])
+"""
+
+
+def test_a_process_killed_by_a_signal_prints_no_sentinel(cmd, tmp_path):
+    cmd.ledger(ask_event(1))
+    ready = tmp_path / "ready"
+    env = {
+        **os.environ,
+        "XDG_STATE_HOME": str(cmd.xdg),
+        "SUPERCLAUDE_RUN_LEDGER": str(cmd.run_ledger),
+    }
+    proc = subprocess.Popen(
+        [sys.executable, "-I", "-c", HOLD, str(ready), cmd.git.listing, ORIGIN],
+        cwd=cmd.main,
+        env=env,
+        stdout=subprocess.PIPE,
+        stderr=subprocess.PIPE,
+        text=True,
+    )
+    try:
+        deadline = time.monotonic() + 60
+        while not ready.exists():  # the process now holds the last-shown lock
+            assert proc.poll() is None, proc.communicate()
+            assert time.monotonic() < deadline, "the command never reached the lock"
+            time.sleep(0.05)
+        proc.send_signal(signal.SIGTERM)
+        out, err = proc.communicate(timeout=30)
+    finally:
+        if proc.poll() is None:
+            proc.kill()
+            proc.communicate()
+    assert proc.returncode == -signal.SIGTERM  # killed by the signal, not by an exit
+    assert "outstanding:" not in out + err and out == ""
+    assert not cmd.last.path.exists()  # nothing was stored
+    with cmd.last.lock(timeout=1):  # the dead process released the lock
+        pass
diff --git a/tests/engine/test_cli.py b/tests/engine/test_cli.py
index 53ace4dfc..402179ecd 100644
--- a/tests/engine/test_cli.py
+++ b/tests/engine/test_cli.py
@@ -518,6 +518,67 @@ def test_asks_relay_check_starts_no_worker_lock_or_state(where, monkeypatch):
     assert not (where.xdg / "superclaude" / "engine").exists()
 
 
+def test_asks_outstanding_is_listed_by_the_real_group_and_keeps_the_engine_untouched(
+    where, monkeypatch
+):
+    """Issue 989: ``superclaude asks outstanding`` is a command run at existing moments, not a tick
+    module: it starts no worker, takes no tick lock and writes no engine state; its only state is the
+    last-shown file under ``decisions-view``. (This file has no list of the asks commands; the two
+    command-list pins are in ``tests/asks/test_asks.py``.)"""
+    from superclaude.cli.asks import decision_store
+
+    coord = where.root.parent / "Coordinator"
+    (coord / ".dev" / "decisions").mkdir(parents=True)
+    (coord / ".dev" / "decisions" / "Coordinator.jsonl").touch()
+    for writable in (coord, where.xdg, where.ledger):
+        assert (
+            where.root.parent.resolve() in writable.resolve().parents
+        )  # under tmp_path
+    listing = "\n\n".join(
+        f"worktree {path}\nHEAD {'0' * 40}\nbranch refs/heads/{branch}"
+        for path, branch in ((where.root, "master"), (coord, "Coordinator"))
+    )
+
+    def git(argv):
+        if argv[2:] == ["worktree", "list", "--porcelain"]:
+            return 0, listing + "\n"
+        return 0, "https://github.com/IronbellyOrg/IronClaude.git\n"
+
+    monkeypatch.setattr(decision_store, "default_git_runner", git)
+    monkeypatch.chdir(where.root)
+    calls: list[str] = []
+
+    def record(name):
+        def inner(*args, **kw):
+            calls.append(name)
+            raise AssertionError(name)
+
+        return inner
+
+    monkeypatch.setattr(subprocess, "Popen", record("worker"))
+    monkeypatch.setattr(schedule, "tick_lock", record("lock"))
+    monkeypatch.setattr(worker, "run_tick", record("tick"))
+    monkeypatch.setattr(state, "write_module_state", record("state write"))
+
+    checks = [
+        CliRunner().invoke(main, ["asks", "outstanding", "--if-changed"])
+        for _ in range(2)
+    ]
+    request = CliRunner().invoke(main, ["asks", "outstanding"])
+
+    assert [(c.exit_code, c.output.split()[:2]) for c in checks] == [
+        (0, ["outstanding:", "empty"]),
+        (0, ["outstanding:", "unchanged"]),
+    ]
+    assert (request.exit_code, request.output) == (0, "No outstanding decisions.\n")
+    assert calls == []
+    assert not (where.xdg / "superclaude" / "engine").exists()
+    assert (where.xdg / "superclaude" / "decisions-view").is_dir()
+    assert (
+        where.ledger.read_bytes() == LEDGER_BYTES
+    )  # a read command never writes the Run ledger
+
+
 def test_a_module_that_always_degrades_gets_at_most_two_attempts_per_cycle(where):
     spec = fake_modules.spec_for("degraded")
     key = state.root_key(where.root)


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- src/superclaude/cli/asks/decision_commands.py gained outstanding_command and helpers (~line 214 builds scan_at and labels); it is registered at src/superclaude/cli/asks/commands.py:177. It calls decision_view (Task 18: build_view, fingerprint, failure_reason, change_state, annotations_of, LastShown.store, the sentinel line functions, render_outstanding). Task 21 adds `decided` to the same module; Task 20 adds `answer`; the Decide results are hidden unless --with-decide.
- Pins edited: tests/asks/test_asks.py (both command-list pins, ~996 and ~1016), docs/user-guide/cli-groups.md (new outstanding row at line 140 plus the exit-code paragraph), tests/engine/test_cli.py (one new test; that file has no list of asks commands).
- Requirements contract: merged-requirements.md section 8 (8.1 command and exit codes at ~line 508, 8.2 fingerprint, 8.3 last-shown state, 8.4 output format, 8.5 request path). The plan text of Task 19 is the acceptance contract.
- Implementer's choices and risks to judge (blocking only when an acceptance criterion or the stated requirements are not met): scan_at comes from the Run ledger's last_scan_at (run_ledger.last_scan(run_ledger.ledger_path(None)), the time net-status reports); the only label is cursor_behind, taken from the asks module's engine record reason_code under the Coordinator checkout (else the working directory), a marked shortcut because the engine keeps one reason per tick; a missing Coordinator.jsonl exits 3 missing_source, as requirements FR-018 and check I say literally, so a fresh system that never wrote that file gets `outstanding: failed missing_source` (the implementer asks for an owner decision before the coordinator runs --if-changed); a failed git read (worktree_list_failed, origin_unreadable) maps to token exception; a registered source is read live, else its mirror; a mirror with no registered source is read as retired history; mirrors named *.diverged-* are skipped; --if-changed combined with --json, --all or --with-decide is a usage error (exit 2); --all and --with-decide only affect --json output; on damage with --json only the JSON model is printed and the exit is 3; the view is built before the last-shown lock is taken, so overlapping checks may print the list twice (the lock keeps the stored value whole).
- Check in particular: --if-changed never exits 1 and never prints a sentinel on any failure path; BaseException (a signal) is not caught; the stored fingerprint is written only through LastShown.store and only after the list was printed; the request path (no --if-changed) never reads or writes the last-shown state.
- Evidence: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t19-test.log (874 passed in tests/asks plus tests/engine/test_cli.py; 1317 passed in tests/asks plus tests/engine; ruff check and format pass). The package gate runs after Task 21.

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
