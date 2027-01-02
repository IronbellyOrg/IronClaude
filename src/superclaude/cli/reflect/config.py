"""Reflect-wrapper input resolution -- ``resolve_config`` + FR-3/FR-4 derivation.

Turns CLI args + tasklist frontmatter + git state into a validated
``ReflectConfig``. Raises ``ValueError`` (caught by the command body, routed
to a ``blocked`` exit) on any unresolvable input or a preflight STOP.

Isolation guardrails:
- No imports from other CLI runner packages.
- Zero ``async def`` / ``await``.
- Imports nothing from ``commands.py`` / ``runner.py`` / ``contract.py``.

FR-3 input derivation, FR-4 pinned output dir + ``.claude`` STOP, G1 max_turns
default (Open Question OQ6), OQ1 base-branch default: the development role of
``.github/branch-roles.conf`` as committed on ``refs/remotes/origin/HEAD``, read at call time.
"""

from __future__ import annotations

import os
import subprocess
import tempfile
import threading
from pathlib import Path

from superclaude.cli.branch_roles import ROLES_FILE, roles
from superclaude.cli.dev_submodule import main_checkout
from superclaude.cli.pipeline.frontmatter import extract_frontmatter

from .models import ReflectConfig

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

# NFR-5: default subprocess timeout (ClaudeProcess default is 6300 -- override).
_DEFAULT_TIMEOUT_SECONDS = 3600

# A snapshot checkout or removal takes far longer than a ref lookup on a large tree.
_SNAPSHOT_GIT_TIMEOUT_SECONDS = 600

# G1 / OQ6: per-process turn ceiling sized for a Tier-2 reflect run
# (heterogeneous reviewers + adversarial merge + evidence-validator +
# promotion gate plausibly exceed the ClaudeProcess default of 100 top-level
# turns; 100 would truncate the common-path T2 audit into a fail-closed HALT,
# defeating "zero human intervention in the common path"). No user-facing
# ``--max-turns`` flag in v1 (keeps the spec Section 9 option set exact).
_DEFAULT_MAX_TURNS = 250

# FR-4 STOP: an ``--output`` resolving under any of these ``.claude`` subtrees
# is a reflect STOP condition -- reject before launch.
_CLAUDE_PROTECTED_SUBDIRS = frozenset({"skills", "agents", "commands"})

# Frontmatter key the builder/executor records the task-start commit under.
_FRONTMATTER_START_COMMIT_KEY = "start_commit"
_FRONTMATTER_SPEC_PATH_KEY = "spec_path"
_FRONTMATTER_EXECUTOR_MODEL_KEY = "executor_model_class"

# OQ2: env var consulted first for the anti-self-confirmation executor class.
_EXECUTOR_MODEL_ENV = "EXECUTOR_MODEL_CLASS"


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _git(cwd: Path, *args: str, timeout: int = 10) -> str:
    """Run ``git -C <cwd> <args>``; return stdout without trailing whitespace.

    Models the ``drift.py`` ``_git`` subprocess shape. Raises
    ``subprocess.SubprocessError`` (via ``check=True``) or ``OSError`` on
    failure so callers can route to a fail-closed fallback.
    """
    result = subprocess.run(
        ["git", "-C", str(cwd), *args],
        capture_output=True,
        check=True,
        text=True,
        timeout=timeout,
    )
    # Leading space is data: ``status --porcelain`` starts with a status column.
    return result.stdout.rstrip()


def git_bytes(cwd: Path, *args: str, limit: int | None = None) -> bytes:
    """``git -C <cwd> <args>`` as raw stdout: file names and contents need not be UTF-8.

    Raises like :func:`_git`. With ``limit``, at most ``limit + 1`` bytes are
    held: a longer result means the output was cut and git was stopped.
    """
    command = ["git", "-C", str(cwd), *args]
    if limit is None:
        return subprocess.run(
            command,
            capture_output=True,
            check=True,
            timeout=_SNAPSHOT_GIT_TIMEOUT_SECONDS,
        ).stdout
    with subprocess.Popen(
        command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL
    ) as process:
        timer = threading.Timer(_SNAPSHOT_GIT_TIMEOUT_SECONDS, process.kill)
        timer.start()
        try:
            data = process.stdout.read(limit + 1)
            if len(data) > limit:
                process.kill()
                return data
            if process.wait() != 0:
                raise subprocess.CalledProcessError(process.returncode, command)
        finally:
            timer.cancel()
    return data


def _development_branch(cwd: Path) -> str:
    """Read the development role from the remote's default branch, at call time.

    The roles file is read from ``refs/remotes/origin/HEAD``, never from the working
    tree: the branch being audited could set ``development = HEAD`` and make the
    default diff empty. A role named ``HEAD`` is refused as well. The ref is spelled
    in full because git resolves the short name ``origin/HEAD`` through ``refs/``,
    ``refs/tags/`` and ``refs/heads/`` before ``refs/remotes/``, so a local branch,
    tag or ref of that name would let the audited branch supply its own roles file.
    """
    try:
        text = _git(cwd, "show", f"refs/remotes/origin/HEAD:{ROLES_FILE}")
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError(
            f"{ROLES_FILE} cannot be read from origin/HEAD ({exc}); "
            "run git remote set-head origin --auto"
        ) from exc
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / ROLES_FILE
        target.parent.mkdir(parents=True)
        target.write_text(text + "\n", encoding="utf-8")
        branch = roles(Path(tmp), "development")["development"]
    if branch.casefold() == "head":
        raise ValueError("the development role is HEAD, the audited commit")
    return branch


def _refuse_option(ref: str, source: str) -> str:
    """Refuse a base that git would read as an option rather than a ref."""
    if ref.startswith("-"):
        raise ValueError(f"base-unresolved: {source} {ref!r} starts with '-'")
    return ref


def _resolve_base(
    cwd: Path,
    frontmatter: dict[str, str],
    base_branch: str | None = None,
    base_override: str | None = None,
) -> str:
    """Derive ``<BASE>`` per the FR-6 precedence chain.

    ``--base`` override -> frontmatter ``start_commit`` ->
    ``git merge-base HEAD <branch>`` -> else raise a ``ValueError`` whose
    message begins ``base-unresolved:`` and carries the ``--base`` /
    ``start_commit`` remediation. ``<branch>`` is the caller's ``base_branch``,
    else the development role of ``.github/branch-roles.conf`` as committed on
    ``origin/HEAD`` (no fallback). A base equal to HEAD stays valid: the
    audit then covers the uncommitted work of the working tree.

    The ``base_override`` value is stored VERBATIM as a SINGLE ref: no ``..``
    range parsing/splitting is performed (F3 de-range invariant, FR-6). The
    diff against this ref is the working-tree diff reflect computes downstream.
    """
    if base_override is not None and base_override.strip():
        return _refuse_option(base_override.strip(), "--base")
    start_commit = frontmatter.get(_FRONTMATTER_START_COMMIT_KEY, "").strip()
    if start_commit:
        return _refuse_option(start_commit, "frontmatter start_commit")
    try:
        branch = base_branch or _development_branch(cwd)
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        raise ValueError(
            f"base-unresolved: no development role ({exc}); "
            "pass --base <ref> or set frontmatter start_commit"
        ) from exc
    try:
        return _git(cwd, "merge-base", "HEAD", branch)
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError(
            f"base-unresolved: {branch!r} did not resolve; "
            "pass --base <ref> or set frontmatter start_commit"
        ) from exc


def trusted_review_base(cwd: Path, base: str, head: str = "HEAD") -> str | None:
    """``base``, unless it would skip commits the trusted branch does not have.

    A base read from the task file is chosen by whoever can edit that file, so it
    is kept only when it is at or before the fork point from the remote's
    development branch (else its default branch). ``None`` when neither remote
    ref can be read, so nothing bounds the base.
    """
    refs = ["refs/remotes/origin/HEAD"]
    try:
        refs.insert(0, f"refs/remotes/origin/{_development_branch(cwd)}")
    except ValueError:
        pass  # no roles file: the default branch bounds the base
    for ref in refs:
        try:
            floor = _git(cwd, "merge-base", head, ref)
        except (OSError, subprocess.SubprocessError):
            continue
        try:
            _git(cwd, "merge-base", "--is-ancestor", base, floor)
        except subprocess.CalledProcessError:
            return floor
        return base
    return None


def _audit_tree_dirty(git_cwd: Path, base: str) -> bool:
    """COR-5 (L2): True if tracked, repo-scope (vs ``<base>``) paths are dirty.

    The audit's file set is ``git diff --name-only <base> -- .`` from the repo
    root. The tree is "dirty for the audit" if any of those repo-relative paths
    also appears in ``git status --porcelain=v1`` as a TRACKED modification.
    Untracked (``??``) entries do NOT count (they are not part of the
    committed-ref diff a snapshot captures).

    Fail-closed: any git error -> ``True`` (treat as dirty so the L2 gate STOPs
    rather than snapshotting a tree that may omit the audit target). Reuses the
    ``_git`` primitive (``config.py``). Only called when ``--isolate-reviewers``
    is set; the default (flag-off) path never probes.
    """
    try:
        repo_root = Path(_git(git_cwd, "rev-parse", "--show-toplevel"))
        scope = {
            line.strip()
            for line in _git(
                repo_root, "diff", "--name-only", base, "--", "."
            ).splitlines()
            if line.strip()
        }
        if not scope:
            return False
        for line in _git(repo_root, "status", "--porcelain=v1").splitlines():
            if not line.strip():
                continue
            status_code = line[:2]
            path = line[3:].strip()
            # Untracked entries (??) do not make the audit tree dirty.
            if status_code == "??":
                continue
            # A ``.dev`` submodule entry changes whenever a record is saved; it is not code.
            if path == ".dev":
                continue
            # Rename entries "R  old -> new": the new path is the dirty one.
            if " -> " in path:
                path = path.split(" -> ", 1)[1].strip()
            if path in scope:
                return True
        return False
    except (OSError, subprocess.SubprocessError):
        return True


def tree_unchanged_since_head(config) -> bool:
    """True when nothing but the task file and the run's own output differs from HEAD.

    The task file is compared by digest in ``runner``. Only untracked files are
    excused under the output folder, and only when that folder is inside the
    repository and does not contain the task file. Any git error means changed.
    """
    cwd = main_checkout(config.tasklist_path.parent)
    try:
        root = Path(_git(cwd, "rev-parse", "--show-toplevel"))
        task = os.path.relpath(config.tasklist_path, cwd)
        skip = [f":(exclude,literal){task}"]
        if (root / ".dev" / ".git").exists():
            skip.append(f":(exclude,literal){os.path.relpath(root / '.dev', cwd)}")
        # ``--no-relative``: ``diff.relative`` would hide changes outside ``cwd``.
        if _git(cwd, "diff", "--no-relative", "--name-only", "HEAD", "--", ":/", *skip):
            return False
        out = config.output_dir
        if out.is_relative_to(root) and not cwd.is_relative_to(out):
            skip.append(f":(exclude,literal){os.path.relpath(out, cwd)}")
        return not _git(
            cwd, "ls-files", "--others", "--exclude-standard", "--", ":/", *skip
        )
    except (OSError, subprocess.SubprocessError):
        return False


def create_review_snapshot(config) -> tuple[Path | None, str | None]:
    """L2 (COR-2/A-2/A-3): create an isolated ``git worktree`` snapshot of the audit ref.

    Lives in ``config.py`` (the subprocess-owning module) so ``runner.py`` stays
    free of any raw ``subprocess`` import (NFR-1 thinness guard). Returns
    ``(snapshot_path, None)`` on success, or ``(None, stop_reason)`` on a
    precondition STOP. NEVER falls back to the live tree. Uses a REAL worktree
    checkout (NOT an archive), kept inside the repository so Grep and codegraph
    reach it (A-2).

    Lifecycle:
      1. PRE-CLEAN a leftover ``<output>/_review-snapshot`` via ``git worktree
         remove --force`` (crash recovery); failure -> STOP ``snapshot-precleanup-failed``.
      2. RE-RESOLVE HEAD immediately before ``worktree add`` and compare to the
         config-time ``config.head``; drift -> STOP ``head-moved-precondition``
         (the parallel-session HEAD-moved hazard, memory
         ``feedback_parallel_sessions_share_index``).
      3. ``git worktree add --detach <snapshot> <ref>``; any non-zero exit -> STOP
         with the captured stderr in the reason (memory
         ``reference_worktree_merge_head_path``: teardown uses ``git worktree
         remove``, never ``rm -rf`` / ``git stash``).
    """
    git_cwd = main_checkout(config.tasklist_path.parent)
    snapshot = config.output_dir / "_review-snapshot"
    # (1) Pre-clean a leftover snapshot from a crashed prior run.
    if snapshot.exists():
        try:
            _git(
                git_cwd,
                "worktree",
                "remove",
                "--force",
                str(snapshot),
                timeout=_SNAPSHOT_GIT_TIMEOUT_SECONDS,
            )
        except (OSError, subprocess.SubprocessError):
            return (None, "snapshot-precleanup-failed")
    # (2a) COR-1 base-resolves check: the committability predicate requires
    # `<base>` to resolve to a commit. If `<base>` does not name a commit, STOP
    # `no-committable-ref` BEFORE the worktree add rather than snapshot against an
    # unresolvable ref.
    try:
        _git(git_cwd, "rev-parse", "--verify", f"{config.base}^{{commit}}")
    except (OSError, subprocess.SubprocessError):
        return (None, "no-committable-ref")
    # (2b) Re-resolve HEAD and compare to the config-time value (parallel-session race).
    try:
        current_head = _git(git_cwd, "rev-parse", "HEAD")
    except (OSError, subprocess.SubprocessError):
        return (None, "no-committable-ref")
    if current_head != config.head:
        return (None, "head-moved-precondition")
    # (3) Real worktree checkout (NOT archive), kept inside the repository so Grep
    # and codegraph reach it.
    config.output_dir.mkdir(parents=True, exist_ok=True)
    try:
        _git(
            git_cwd,
            "worktree",
            "add",
            "--detach",
            str(snapshot),
            current_head,
            timeout=_SNAPSHOT_GIT_TIMEOUT_SECONDS,
        )
    except subprocess.CalledProcessError as exc:
        stderr = (exc.stderr or "").strip().replace("\n", " ")[:200]
        return (None, f"worktree-add-failed: {stderr}")
    except (OSError, subprocess.SubprocessError) as exc:
        return (None, f"worktree-add-failed: {exc}")
    return (snapshot, None)


def teardown_review_snapshot(config, snapshot: Path) -> None:
    """L2 teardown (A-3): remove the snapshot via ``git worktree remove --force``.

    NEVER ``rm -rf`` / ``git stash`` (memory ``reference_worktree_merge_head_path``:
    the snapshot's ``.git`` is a linked-worktree FILE; a filesystem delete orphans
    the ``.git/worktrees/<name>`` admin entry). Best-effort: a teardown failure is
    swallowed so the always-write sidecar still runs; the next run's pre-clean
    handles any leftover.
    """
    git_cwd = main_checkout(config.tasklist_path.parent)
    try:
        _git(
            git_cwd,
            "worktree",
            "remove",
            "--force",
            str(snapshot),
            timeout=_SNAPSHOT_GIT_TIMEOUT_SECONDS,
        )
    except (OSError, subprocess.SubprocessError):
        pass


def _is_under_claude_protected(path: Path) -> bool:
    """True if ``path`` is under ``.claude/{skills,agents,commands}`` (FR-4 STOP)."""
    parts = path.parts
    for i, part in enumerate(parts):
        if part == ".claude" and i + 1 < len(parts):
            if parts[i + 1] in _CLAUDE_PROTECTED_SUBDIRS:
                return True
    return False


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def resolve_config(
    tasklist_path: str | Path,
    *,
    depth: str,
    spec_path: str | Path | None = None,
    output_dir: str | Path | None = None,
    model: str,
    timeout: int | None = None,
    max_turns: int | None = None,
    promote: bool = False,
    allow_single_vendor: bool = False,
    tmux: bool = False,
    dry_run: bool = False,
    print_command: bool = False,
    resume: bool = False,
    base_branch: str | None = None,
    base_override: str | None = None,
    fix: bool = False,
    max_fix_iterations: int = 2,
    transport: str = "openai_compat",
    reviewers: int = 3,
    isolate_reviewers: bool = False,
    reachability: bool = True,
    tier2_fallback_enabled: bool = True,
) -> ReflectConfig:
    """Resolve CLI args + frontmatter + git state into a ``ReflectConfig``.

    Args:
        tasklist_path: Explicit path to the MDTM tasklist (no cwd guessing).
        depth: ``standard`` | ``deep`` (``quick`` is floored to ``standard``).
        spec_path: Explicit ``--spec`` override; else frontmatter ``spec_path``.
        output_dir: Explicit ``--output``; else ``<task-dir>/reflect/post/<short-sha>/`` (``HEAD[:12]``).
        model: Non-empty Claude model (empty would omit ``--model``).
        timeout: Subprocess timeout seconds (default 3600).
        max_turns: Per-process turn ceiling (G1; default 250, never None).
        promote / allow_single_vendor / tmux / dry_run / print_command /
        resume: wrapper-side flags threaded through to the runner.
        base_branch: base for ``git merge-base`` fallback (default: the development
            role of ``.github/branch-roles.conf`` on ``origin/HEAD``, read at call time).
        transport: Tier-2 worker transport (``openai_compat`` or ``stub``).
        reviewers: Tier-2 reviewer slots; ``1`` is preserved as the negative
            witness, otherwise values are clamped to ``[2,4]``.

    Returns:
        A fully-populated ``ReflectConfig``.

    Raises:
        ValueError: tasklist missing, base unresolved, ``--output`` under
            ``.claude/{skills,agents,commands}``, or empty model.
    """
    # -- Tasklist path --
    resolved_tasklist = Path(tasklist_path).resolve()
    if not resolved_tasklist.is_file():
        raise ValueError(f"tasklist not found: {resolved_tasklist}")

    # -- Model (non-empty required -- empty omits --model in ClaudeProcess) --
    resolved_model = (model or "").strip()
    if not resolved_model:
        raise ValueError("model must be non-empty (empty model omits --model)")

    # -- Frontmatter (scalar keys only) --
    frontmatter = (
        extract_frontmatter(resolved_tasklist.read_text(encoding="utf-8")) or {}
    )

    # -- git cwd: the tasklist's own directory (git -C discovers the repo root) --
    git_cwd = main_checkout(resolved_tasklist.parent)

    # -- <BASE> via FR-6 precedence chain (--base override first); <HEAD> via rev-parse --
    base = _resolve_base(git_cwd, frontmatter, base_branch, base_override=base_override)
    # Pin a ref name to its commit now, so moving it mid-run cannot change the diff.
    # A value that names no commit stays as typed and fails where it is read.
    try:
        base = _git(git_cwd, "rev-parse", "--verify", f"{base}^{{commit}}")
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        head = _git(git_cwd, "rev-parse", "HEAD")
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError("head-unresolved") from exc

    # -- Depth floor (O4/FR-3 -- POST never runs quick) --
    resolved_depth = "standard" if depth == "quick" else depth

    # -- L2 (COR-5): probe the audit tree's cleanliness ONLY when reviewer
    # isolation is opted in (`--isolate-reviewers`). The default (flag-off) path
    # never probes, preserving today's #153 dirty-tree-audit behavior byte-for-byte.
    resolved_audit_tree_dirty = (
        _audit_tree_dirty(git_cwd, base) if isolate_reviewers else False
    )

    # -- Tier-2 ensemble transport/reviewer plumbing (§5.1) --
    resolved_transport = (transport or "openai_compat").strip().lower()
    if resolved_transport not in {"openai_compat", "stub"}:
        raise ValueError(
            f"transport must be openai_compat or stub: {resolved_transport}"
        )
    raw_reviewers = int(reviewers)
    resolved_reviewers = 1 if raw_reviewers == 1 else max(2, min(4, raw_reviewers))

    # -- §7.2: the stub transport certifies on its own (vendor-distinct stub pool),
    # so the Tier-2 fallback ladder defaults OFF for stub. An explicit
    # tier2_fallback_enabled=False (from --no-tier2-fallback) still forces OFF. --
    resolved_fb_enabled = tier2_fallback_enabled and resolved_transport != "stub"

    # -- Spec path: explicit arg, else frontmatter, only when one existing file --
    resolved_spec: Path | None = None
    spec_candidate = spec_path or frontmatter.get(_FRONTMATTER_SPEC_PATH_KEY) or None
    if spec_candidate:
        candidate = Path(spec_candidate).resolve()
        if candidate.is_file():
            resolved_spec = candidate

    # -- Executor model: env first (OQ2), then frontmatter, else None --
    executor_model = (
        os.environ.get(_EXECUTOR_MODEL_ENV, "").strip()
        or frontmatter.get(_FRONTMATTER_EXECUTOR_MODEL_KEY, "").strip()
    )
    resolved_executor_model: str | None = executor_model or None

    # -- Output dir: default <task-dir>/reflect/post/<short-sha>/ (FR-4) --
    if output_dir:
        resolved_output = Path(output_dir).resolve()
    else:
        resolved_output = (
            resolved_tasklist.parent / "reflect" / "post" / head[:12]
        ).resolve()
    if _is_under_claude_protected(resolved_output):
        raise ValueError(
            f"--output must not be under .claude/{{skills,agents,commands}}: "
            f"{resolved_output}"
        )

    return ReflectConfig(
        tasklist_path=resolved_tasklist,
        base=base,
        head=head,
        spec_path=resolved_spec,
        depth=resolved_depth,
        executor_model=resolved_executor_model,
        output_dir=resolved_output,
        model=resolved_model,
        timeout_seconds=timeout or _DEFAULT_TIMEOUT_SECONDS,
        max_turns=max_turns or _DEFAULT_MAX_TURNS,
        promote=promote,
        allow_single_vendor=allow_single_vendor,
        tmux=tmux,
        dry_run=dry_run,
        print_command=print_command,
        resume=resume,
        base_override=base_override,
        fix=fix,
        max_fix_iterations=max_fix_iterations,
        transport=resolved_transport,
        reviewers=resolved_reviewers,
        isolate_reviewers=isolate_reviewers,
        audit_tree_dirty=resolved_audit_tree_dirty,
        reachability=reachability,
        tier2_fallback_enabled=resolved_fb_enabled,
    )
