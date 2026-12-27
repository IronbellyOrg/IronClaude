"""The change under review, as sent to the Tier-2 reviewers.

The reviewers are external models, so what leaves the machine is bounded here:
files whose name or folder marks them as secrets are never sent, and when such a
file was removed or altered no content is sent at all, because it may live on
under another name. A name filter cannot catch a secret written or copied into an
ordinary file.
"""

from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass, field
from fnmatch import fnmatchcase
from pathlib import Path

from .config import git_bytes, trusted_review_base
from .models import ReflectConfig

MAX_CHARS = 200_000

# ``SECRET_GLOBS`` of hooks/scripts/estimate-agent-guard.sh (a test keeps them in
# step), plus the last three.
_SECRET_NAMES = (
    ".env*", "*.pem", "*.key", ".npmrc", ".netrc", "_netrc", ".pypirc",
    ".git-credentials", ".htpasswd", "id_rsa*", "id_dsa*", "id_ecdsa*",
    "id_ed25519*", "*.p12", "*.pfx", "*.keystore", "*.jks", "*.secret",
    "*.secrets", ".dockercfg", "kubeconfig*", "*.kdbx", "*.tfstate",
    "*.tfstate.backup", "*.tfvars", "*.tfvars.json", ".vault-token", "*.env",
    ".pgpass", ".my.cnf", ".boto", ".s3cfg", "*.ovpn", "*.gpg", ".bash_history",
    "service-account*.json", "client_secret*.json", "auth.json",
    "*secret*", "*credential*", "*.tfstate.*",
)  # fmt: skip
_SECRET_DIRS = (
    ".docker", ".kube", ".aws", ".ssh", ".gnupg", ".azure", ".gcloud",
    ".terraform.d", ".cloudflared", ".password-store", ".config/gh",
    ".config/gcloud", "secrets", "private",
)  # fmt: skip

# What a reflect run writes under ``<task folder>/reflect/{pre,post}/``.
_OUTPUT_SUFFIXES = (".md", ".yaml", ".yml", ".json", ".jsonl", ".log", ".txt")

_SUBMODULE = "160000"
_LINK = "120000"


class ReviewInputError(RuntimeError):
    """The change could not be read; no reviewer may be launched."""


@dataclass
class ReviewInput:
    """What the reviewers get, and what they do not."""

    text: str = ""
    files: list[str] = field(default_factory=list)
    left_out: list[tuple[str, str]] = field(default_factory=list)
    cut: bool = False
    withheld: bool = False
    root: Path | None = None
    base: str = ""

    @property
    def incomplete(self) -> bool:
        return self.cut or self.withheld or bool(self.left_out)


def is_secret(path: str) -> bool:
    """True when the file name or a folder name marks ``path`` as a secret."""
    lowered = path.lower()
    folders, _, name = lowered.rpartition("/")
    if any(f"/{folder}/" in f"/{folders}/" for folder in _SECRET_DIRS):
        return True
    if name.endswith(".example"):
        return False
    return any(fnmatchcase(name, pattern) for pattern in _SECRET_NAMES)


def _names(data: bytes) -> list[str]:
    """Split NUL-separated git output into file names, byte for byte."""
    return [p.decode("utf-8", "surrogateescape") for p in data.split(b"\0") if p]


def _entries(data: bytes) -> dict[str, tuple[str, str]]:
    """``path -> (mode, object id)`` from ``ls-tree -z`` or ``ls-files -s -z``."""
    out: dict[str, tuple[str, str]] = {}
    for record in _names(data):
        meta, _, path = record.partition("\t")
        parts = meta.split()
        # ls-tree: mode type oid; ls-files -s: mode oid stage.
        out[path] = (parts[0], parts[2] if parts[1] in ("blob", "commit") else parts[1])
    return out


def _same_on_disk(root: Path, path: str, entry: tuple[str, str]) -> bool:
    """Compare the file itself: ``git diff`` skips assume-unchanged files."""
    mode, oid = entry
    full = root / path
    if mode == _SUBMODULE:
        return True
    if mode == _LINK:
        # A link's blob is its target. With core.symlinks off it is checked out
        # as a plain file holding that target.
        target = git_bytes(root, "cat-file", "blob", oid)
        if full.is_symlink():
            return os.fsencode(os.readlink(full)) == target
        plain = git_bytes(
            root, "config", "--default", "true", "--bool", "core.symlinks"
        ).strip()
        return plain == b"false" and full.is_file() and full.read_bytes() == target
    if full.is_symlink() or not full.is_file():
        return False
    return git_bytes(root, "hash-object", "--", path).strip().decode() == oid


def _printable(name: str) -> str:
    return name.encode("utf-8", "replace").decode("utf-8")


def collect_review_input(config: ReflectConfig) -> ReviewInput:
    """Read the change for the reviewers.

    That is the working tree against ``config.base``, or against the trusted fork
    point when ``--base`` was not given and ``config.base`` would hide commits.
    With reviewer isolation only committed content is read, from the commit
    recorded at the start of the run (``config.head``).
    """
    try:
        return _collect(config)
    except (OSError, subprocess.SubprocessError) as exc:
        raise ReviewInputError(f"cannot read the change under review: {exc}") from exc


def _collect(config: ReflectConfig) -> ReviewInput:
    task = Path(config.tasklist_path).resolve()
    top = git_bytes(task.parent, "rev-parse", "--show-toplevel")
    root = Path(os.fsdecode(top.rstrip(b"\n"))).resolve()
    base = config.base
    isolate = config.isolate_reviewers
    # Another session may move HEAD mid-run, so an isolated review never reads it.
    head = config.head if isolate else "HEAD"
    # A blank ``--base`` is ignored by ``_resolve_base``, so it is not trusted here.
    if not (config.base_override or "").strip():
        base = trusted_review_base(root, base, head)
        if base is None:
            return ReviewInput(
                root=root,
                base=config.base,
                withheld=True,
                left_out=[
                    ("(all)", "no remote branch bounds the base: pass --base <ref>")
                ],
            )
    # An isolated review must not read another session's uncommitted work.
    snapshot = [head] if isolate else []

    tracked = _names(
        git_bytes(
            root,
            "diff",
            "--name-only",
            "-z",
            "--no-relative",
            "--no-renames",
            "--ignore-submodules=none",
            base,
            *snapshot,
            "--",
            ":/",
        )  # fmt: skip
    )
    new = _names(
        git_bytes(root, "ls-files", "-z", "--others", "--exclude-standard", "--", ":/")
    )
    at_base = _entries(git_bytes(root, "ls-tree", "-r", "-z", "--full-tree", base))
    at_head = _entries(git_bytes(root, "ls-tree", "-r", "-z", "--full-tree", head))
    in_index = _entries(git_bytes(root, "ls-files", "-s", "-z", "--", ":/"))
    unstaged = set(
        _names(
            git_bytes(
                root, "diff", "--name-only", "-z", "--no-relative", "--no-renames"
            )
        )
    )
    # One ``diff-tree`` per commit: its output holds names only, byte for byte,
    # where ``log`` puts separator newlines in front of them.
    history: set[str] = set()
    for commit in git_bytes(root, "rev-list", f"{base}..{head}").split():
        history.update(
            _names(
                git_bytes(
                    root,
                    "diff-tree",
                    "-r",
                    "-m",
                    "--root",
                    "--no-commit-id",
                    "--no-renames",
                    "--ignore-submodules=none",
                    "--name-only",
                    "-z",
                    commit.decode(),
                )  # fmt: skip
            )
        )

    result = ReviewInput(root=root, base=base)
    task_rel = _relative(task, root)
    run_prefix = _relative(task.parent / "reflect", root)
    output = Path(config.output_dir).resolve()
    out_rel = _relative(output, root)
    if task.is_relative_to(output) or out_rel == ".":
        out_rel = None
    for path in {*at_base, *at_head, *in_index, *history}:
        # The task file and this tool's own output are never sent anyway.
        if path == task_rel or (
            path not in at_base and _is_run_output(path, run_prefix)
        ):
            continue
        if not is_secret(path):
            continue
        here = at_base.get(path)
        if (
            here is None
            or here != at_head.get(path)
            or here != in_index.get(path)
            or path in unstaged
            or not _same_on_disk(root, path, here)
        ):
            result.withheld = True
            result.left_out.append(
                (_printable(path), "secret file removed or altered: nothing is sent")
            )

    # ``diff`` says nothing about edits to a file flagged assume-unchanged (a
    # lowercase tag) or skip-worktree (``S``), so compare those files themselves.
    # An absent skip-worktree file is a sparse checkout, not an edit.
    hidden: list[str] = []
    for record in _names(git_bytes(root, "ls-files", "-v", "-z", "--", ":/")):
        tag, path = record[0], record[2:]
        if not (tag.islower() or tag == "S") or path == task_rel or is_secret(path):
            continue
        if tag in ("S", "s") and not os.path.lexists(root / path):
            continue
        if not _same_on_disk(root, path, in_index[path]):
            hidden.append(path)
            result.left_out.append(
                (_printable(path), "edit hidden from git by an index flag")
            )

    skipped: list[str] = []
    candidates: list[tuple[str, bool]] = []
    # The change under review must not decide which local files leave the machine:
    # when it edits an ignore file, no untracked file is sent.
    ignore_edited = any(
        path.rpartition("/")[2].lower() == ".gitignore"
        for path in (*tracked, *new, *hidden)
    )
    for path, is_new in [(p, False) for p in tracked] + [(p, True) for p in new]:
        if (
            path == task_rel
            or (path not in at_base and _is_run_output(path, run_prefix))
            or (is_new and out_rel and _under(path, out_rel))
        ):
            skipped.append(path)
            continue
        if is_new and isolate:
            skipped.append(path)
            result.left_out.append(
                (_printable(path), "untracked, so not in the isolated snapshot")
            )
            continue
        if is_new and ignore_edited:
            skipped.append(path)
            result.left_out.append(
                (_printable(path), "untracked, and the change edits an ignore file")
            )
            continue
        candidates.append((path, is_new))

    allowed: list[tuple[str, bool]] = []
    for path, is_new in candidates:
        result.files.append(path)
        modes = {entry[0] for entry in (at_base.get(path), in_index.get(path)) if entry}
        reason = None
        if is_secret(path):
            reason = "secret by name"
        elif _SUBMODULE in modes:
            reason = "submodule"
        elif _LINK in modes or (root / path).is_symlink():
            reason = "symbolic link"
        if reason is None:
            allowed.append((path, is_new))
        else:
            skipped.append(path)
            result.left_out.append((_printable(path), reason))
    if result.withheld:
        return result

    # A literal pathspec also matches a folder of that name, so exclude by name too.
    excludes = [f":(exclude,literal){path}" for path in skipped]
    size = 0
    chunks: list[str] = []
    most = MAX_CHARS * 4  # no text of MAX_CHARS characters is longer in UTF-8
    for path, is_new in allowed:
        if is_new:
            if (root / path).resolve() != root / path:
                result.left_out.append((_printable(path), "symbolic link"))
                continue
            try:
                with (root / path).open("rb") as handle:
                    data = handle.read(most + 1)
            except OSError:
                result.left_out.append((_printable(path), "unreadable"))
                continue
        else:
            data = git_bytes(
                root, "diff", "--no-relative", "--no-renames",
                "--ignore-submodules=none", "--no-ext-diff", "--no-textconv",
                "--no-color", "--submodule=short", base, *snapshot, "--",
                f":(literal){path}", *excludes, limit=most,
            )  # fmt: skip
        if len(data) > most:
            result.cut = True
            break
        if b"\0" in data or (not is_new and b"\nBinary files " in data):
            result.left_out.append((_printable(path), "binary"))
            continue
        try:
            chunk = data.decode("utf-8")
        except UnicodeDecodeError:
            result.left_out.append((_printable(path), "not UTF-8"))
            continue
        if is_new:
            chunk = f"new file: {_printable(path)}\n{chunk}"
        chunk = chunk.rstrip("\n") + "\n"
        if size + len(chunk) > MAX_CHARS:
            chunks.append(chunk[: MAX_CHARS - size])
            result.cut = True
            break
        chunks.append(chunk)
        size += len(chunk)
    result.text = "".join(chunks)
    return result


def _relative(path: Path, root: Path) -> str | None:
    """``path`` relative to ``root`` in git's spelling, or ``None`` when outside."""
    if not path.is_relative_to(root):
        return None
    return path.relative_to(root).as_posix()


def _is_run_output(path: str, run_prefix: str | None) -> bool:
    """An earlier run's report or log. Code in a ``reflect`` folder is reviewed."""
    if not run_prefix:
        return False
    inside = any(_under(path, f"{run_prefix}/{mode}") for mode in ("pre", "post"))
    name = path.rpartition("/")[2]
    return inside and (name.endswith(_OUTPUT_SUFFIXES) or name == ".reflect-exitcode")


def _under(path: str, folder: str) -> bool:
    return path.startswith(f"{folder}/")
