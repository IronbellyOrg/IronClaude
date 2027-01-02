"""``superclaude dev-archive``: plan, pack, list, read, search and restore weekly archives.

No subcommand writes or removes a file without ``--write``, apart from the list file
that ``plan --list-out`` names and the two files that ``clean --list-out`` and
``clean --hits-out`` name (the dry run of ``clean``). The rules themselves live in ``core.py``; those of the
clean-up pass live in ``clean.py``.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tarfile
import zipfile
from collections import Counter
from collections.abc import Iterator
from pathlib import Path, PurePosixPath

import click

from superclaude.cli.dev_archive import clean, core

OLD_INDEX = "INDEX.tsv"  # package -> .tgz, written before the weekly .zip parts existed
DEFAULT_FOLDER = ".dev/tasks/done"
DEFAULT_AGE = 30


def _root() -> Path:
    done = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        check=False,
    )
    if done.returncode:
        raise click.ClickException("not inside a git repository")
    root = Path(done.stdout.strip()).resolve()
    if root.name == ".dev":  # standing inside the .dev submodule: act on the repository
        above = core.git(root, "rev-parse", "--show-superproject-working-tree").strip()
        if above and Path(above).resolve() == root.parent:
            root = root.parent
    if core.unfetched_dev(root):
        raise click.ClickException(
            ".dev is a submodule that is not fetched; nothing was read or written. "
            "Run: git submodule update --init --checkout .dev"
        )
    return root


def _show(text: str) -> str:
    """A name as one printable line."""
    return "".join(
        c if c.isprintable() else c.encode("unicode_escape").decode() for c in text
    )


# ------------------------------------------------------------------ plan and pack


def _print_plan(result: core.Plan) -> None:
    click.echo(f"folder: {result.folder}   packing age: {result.age_days} days")
    click.echo("status\tweek\tfiles\tbytes\titem\treason")
    for item in result.items:
        cells = (
            item.status,
            item.week or "-",
            item.files,
            item.bytes,
            _show(item.path),
            item.reason or (f"in {item.part}" if item.part else "-"),
        )
        click.echo("\t".join(str(c) for c in cells))
    for path in result.not_folders:
        click.echo(f"left\t-\t-\t-\t{_show(path)}\tnot a folder")
    todo = [i for i in result.items if i.status == "pack"]
    done = [i for i in result.items if i.status == "packed"]
    click.echo("")
    click.echo("week\titems\tfiles\tbytes\tparts")
    parts = Counter(week for week, _items in core._groups(todo, core.PART_LIMIT))
    for week in sorted(parts):
        mine = [i for i in todo if i.week == week]
        cells = (
            week,
            len(mine),
            sum(i.files for i in mine),
            sum(i.bytes for i in mine),
            parts[week],
        )
        click.echo("\t".join(str(c) for c in cells))
    click.echo(
        f"total to pack: {len(todo)} items, {sum(i.files for i in todo)} files, "
        f"{sum(i.bytes for i in todo)} bytes of originals, {sum(parts.values())} parts"
    )
    if done:
        click.echo(
            f"already packed, originals still present: {len(done)} items, "
            f"{sum(i.files for i in done)} files, {sum(i.bytes for i in done)} bytes"
        )
    young = [i for i in result.items if i.status == "young"]
    click.echo(f"not old enough: {len(young)} items")
    skipped = [i for i in result.items if i.status == "skip"]
    click.echo(f"skipped: {len(skipped)} items")
    reasons = Counter(re.sub(r" \(.*\)$", "", i.reason) for i in skipped)
    for reason, count in sorted(reasons.items()):
        mine = [i for i in skipped if i.reason.startswith(reason)]
        click.echo(
            f"  {count}\t{reason}\t{sum(i.files for i in mine)} files\t"
            f"{sum(i.bytes for i in mine)} bytes"
        )


def _plan(folder: str, age_days: int, list_out: str | None) -> core.Plan:
    try:
        return core.plan(
            _root(), folder, age_days, list_out=Path(list_out) if list_out else None
        )
    except core.Refused as error:
        raise click.ClickException(str(error)) from error


@click.group("dev-archive", invoke_without_command=True)
@click.pass_context
def dev_archive_group(ctx: click.Context) -> None:
    """Pack old .dev data into weekly archives, and read it back.

    With no subcommand this is ``plan`` with its defaults: it changes nothing.
    """
    if ctx.invoked_subcommand is None:
        ctx.invoke(plan_command)


@dev_archive_group.command("plan")
@click.argument("folder", default=DEFAULT_FOLDER)
@click.option("--age-days", type=click.IntRange(min=0), default=DEFAULT_AGE)
@click.option("--list-out", help="Write the exact list of this dry run to this file.")
def plan_command(folder: str, age_days: int, list_out: str | None) -> None:
    """Show what a pack of FOLDER would do. Changes nothing but --list-out."""
    _print_plan(_plan(folder, age_days, list_out))
    if list_out:
        click.echo(f"list file: {list_out}  sha256={core.sha256_file(Path(list_out))}")


def _report(result: core.PackResult) -> None:
    for name, sha, size in result.parts:
        click.echo(f"part written: {name}  {size} bytes  sha256={sha}")
    for name in result.leftovers:
        click.echo(f"temporary part of an interrupted run deleted: {name}")
    for label, paths in (
        ("packed", result.packed),
        ("already packed, originals now removed", result.finished),
        ("not on the list", result.not_on_list),
        ("changed since the dry run", result.changed),
    ):
        click.echo(f"{label}: {len(paths)} items")
        for path in paths:
            click.echo(f"  {_show(path)}")
    click.echo(f"original files removed: {len(result.removed)}")


def _stage(
    root: Path, result: core.PackResult, no_stage_under: tuple[str, ...]
) -> None:
    staged, held, listing = core.stage(
        root, core.changed_paths(result), no_stage_under=no_stage_under
    )
    click.echo(f"staged: {len(staged)} exact paths, listed in {listing}")
    click.echo(f"left unstaged: {len(held)} paths")
    for path in held:
        click.echo(f"  {_show(path)}")


@dev_archive_group.command("pack")
@click.argument("folder")
@click.option("--age-days", type=click.IntRange(min=0), default=DEFAULT_AGE)
@click.option(
    "--write", is_flag=True, help="Write parts. Needs --list and --list-sha256."
)
@click.option("--list", "list_file", help="The list file of the dry run.")
@click.option("--list-sha256", help="The sha256 of that list file.")
@click.option(
    "--remove-originals", is_flag=True, help="With --write: remove what was packed."
)
@click.option(
    "--stage", "do_stage", is_flag=True, help="With --write: stage the exact paths."
)
@click.option(
    "--no-stage-under", multiple=True, help="Leave paths under this folder unstaged."
)
def pack_command(
    folder: str,
    age_days: int,
    write: bool,
    list_file: str | None,
    list_sha256: str | None,
    remove_originals: bool,
    do_stage: bool,
    no_stage_under: tuple[str, ...],
) -> None:
    """Pack the old items of FOLDER. Without --write this only shows the plan."""
    if not write:
        if remove_originals or do_stage:
            raise click.UsageError("--remove-originals and --stage need --write")
        _print_plan(_plan(folder, age_days, None))
        return
    if not list_file or not list_sha256:
        raise click.UsageError("--write needs --list <file> and --list-sha256 <hex>")
    root = _root()
    try:
        for name in no_stage_under:
            core.repo_relative(root, name)
        result = core.pack(
            root,
            folder,
            age_days,
            write=True,
            remove=remove_originals,
            list_file=Path(list_file),
            list_sha256=list_sha256,
        )
    except core.Refused as error:
        raise click.ClickException(str(error)) from error
    except core.PackError as error:
        click.echo(f"stopped: {error}", err=True)
        if error.result is not None:
            _report(error.result)
            if do_stage:
                _stage(root, error.result, no_stage_under)
        raise click.exceptions.Exit(1) from error
    _report(result)
    if do_stage:
        _stage(root, result, no_stage_under)


# ------------------------------------------------------------------ reading archives


def _archive(root: Path, name: str) -> Path:
    for path in (Path(name), core.archive_dir(root) / name):
        if path.is_file() and path.name.endswith((".zip", ".tgz")):
            return path
    raise click.ClickException(f"{name}: no such .zip or .tgz archive")


def _members(path: Path) -> list[str]:
    try:
        if path.name.endswith(".zip"):
            with zipfile.ZipFile(path) as archive:
                return [n for n in archive.namelist() if not n.endswith("/")]
        with tarfile.open(path, "r:gz") as tar:
            return [m.name for m in tar if m.isfile()]
    except (zipfile.BadZipFile, tarfile.TarError, OSError) as error:
        raise click.ClickException(f"{path.name}: {error}") from error


def _contents(
    path: Path, wanted: set[str] | None = None
) -> Iterator[tuple[str, bytes, bool]]:
    """(member name, bytes, executable) of the regular files of an archive, in memory."""
    try:
        if path.name.endswith(".zip"):
            with zipfile.ZipFile(path) as archive:
                for info in archive.infolist():
                    if info.is_dir() or (
                        wanted is not None and info.filename not in wanted
                    ):
                        continue
                    yield info.filename, archive.read(info), core._executable(info)
            return
        with tarfile.open(path, "r:gz") as tar:
            for member in tar:
                if not member.isfile() or (
                    wanted is not None and member.name not in wanted
                ):
                    continue
                handle = tar.extractfile(member)
                if handle is not None:
                    yield member.name, handle.read(), bool(member.mode & 0o100)
    except (zipfile.BadZipFile, tarfile.TarError, OSError, EOFError) as error:
        raise click.ClickException(f"{path.name}: {error}") from error


@dev_archive_group.command("list")
@click.argument("archive")
def list_command(archive: str) -> None:
    """Print the member names of ARCHIVE."""
    for name in _members(_archive(_root(), archive)):
        click.echo(name)


@dev_archive_group.command("read")
@click.argument("archive")
@click.argument("member")
def read_command(archive: str, member: str) -> None:
    """Write one MEMBER of ARCHIVE to standard output."""
    path = _archive(_root(), archive)
    out = sys.stdout.buffer  # the member's own bytes, not text
    if path.name.endswith(".zip"):  # a .zip gives one member without reading the rest
        try:
            with zipfile.ZipFile(path) as source, source.open(member) as handle:
                shutil.copyfileobj(handle, out, 1024 * 1024)
        except KeyError as error:
            raise click.ClickException(f"{path.name}: no member {member}") from error
        except (zipfile.BadZipFile, OSError, EOFError) as error:
            raise click.ClickException(f"{path.name}: {error}") from error
        return
    for _name, data, _executable in _contents(path, {member}):
        out.write(data)
        return
    raise click.ClickException(f"{path.name}: no member {member}")


@dev_archive_group.command("search")
@click.argument("pattern")
@click.argument("archives", nargs=-1)
def search_command(pattern: str, archives: tuple[str, ...]) -> None:
    """Print archive, member and line for each line that matches PATTERN.

    PATTERN is a regular expression. With no ARCHIVES, every archive is searched.
    """
    try:
        wanted = re.compile(pattern)
    except re.error as error:
        raise click.ClickException(f"{pattern}: {error}") from error
    root = _root()
    folder = core.archive_dir(root)
    paths = [_archive(root, name) for name in archives] or sorted(
        p for p in folder.glob("*") if p.name.endswith((".zip", ".tgz"))
    )
    hits = 0
    for path in paths:
        # shortcut: a member is read whole into memory, upgrade to reading by line
        # if an archive ever holds a text file too large for that
        for name, data, _executable in _contents(path):
            if b"\0" in data[:8192]:
                continue
            text = data.decode("utf-8", errors="replace")
            for number, line in enumerate(text.split("\n"), start=1):
                if wanted.search(line):
                    hits += 1
                    click.echo(f"{path.name}:{_show(name)}:{number}:{_show(line)}")
    if not hits:
        raise click.exceptions.Exit(1)


# ------------------------------------------------------------------ restore


def safe_target(base: Path, name: str) -> Path | None:
    """Where a member lands under ``base``, or None unless that is inside ``base``.

    The rule of ``safe_target`` in scripts/archive_format_bench.py: checked piece for
    piece, and no piece may end in a dot, space, tab or line end. A folder on the way
    that is a symbolic link is refused too, because it could lead out of ``base``.
    """
    parts = PurePosixPath(name).parts
    target = base.joinpath(*parts)
    try:
        rel = target.relative_to(base).parts
    except ValueError:
        return None
    ends_clean = all(p == p.rstrip(". \t\r\n") for p in parts)
    if not parts or rel != parts or not ends_clean or ".." in parts:
        return None
    for depth in range(1, len(parts)):
        if base.joinpath(*parts[:depth]).is_symlink():
            return None
    return target


def _lookup(root: Path, item: str) -> tuple[str, Path, str]:
    """(item path, archive, recorded sha256 or '') of ``item``, a path or a bare name."""
    found: dict[str, tuple[Path, str]] = {}
    folder = core.archive_dir(root)
    for path, row in core.index_rows(root).items():
        found[path] = (folder / row[1], row[2])
    old = folder / OLD_INDEX
    if old.is_file():
        for line in old.read_text(encoding="utf-8").split("\n")[1:]:
            cells = line.split("\t")
            if len(cells) == 2:
                found.setdefault(
                    f"{DEFAULT_FOLDER}/{cells[0]}", (folder / cells[1], "")
                )
    wanted = item.rstrip("/")
    names = [p for p in found if p == wanted] or [
        p for p in found if PurePosixPath(p).name == wanted
    ]
    if not names:
        raise click.ClickException(f"{item}: no index row names this item")
    if len(names) > 1:
        raise click.ClickException(
            f"{item}: more than one item has this name: {', '.join(sorted(names))}"
        )
    archive, sha = found[names[0]]
    if not archive.is_file():
        raise click.ClickException(f"{names[0]}: its archive {archive.name} is missing")
    return names[0], archive, sha


@dev_archive_group.command("restore")
@click.argument("item")
@click.option(
    "--write", is_flag=True, help="Recreate the files. Refuses when one exists."
)
def restore_command(item: str, write: bool) -> None:
    """Show the paths of ITEM that an archive holds; with --write, put them back."""
    root = _root()
    path, archive, sha = _lookup(root, item)
    names = [n for n in _members(archive) if n.startswith(path + "/")]
    if not names:
        raise click.ClickException(f"{path}: {archive.name} holds no member of it")
    click.echo(f"{path}: {len(names)} files in {archive.name}")
    for name in names:
        click.echo(f"  {_show(name)}")
    if not write:
        return
    if sha and core.sha256_file(archive) != sha:
        raise click.ClickException(
            f"{archive.name}: its sha256 is not the one the index row records"
        )
    targets = {}
    for name in names:
        # a crafted index must not reach .git or any code outside .dev
        parts = [p.lower() for p in PurePosixPath(name).parts]
        if parts[0] != ".dev" or ".git" in parts:
            raise click.ClickException(
                f"{_show(name)}: restore writes only below .dev/; nothing restored"
            )
        target = safe_target(root, name)
        if target is None:
            raise click.ClickException(
                f"{_show(name)}: this member would land outside the repository"
            )
        if target.exists() or target.is_symlink():
            raise click.ClickException(
                f"{_show(name)}: this path exists; nothing restored"
            )
        targets[name] = target
    restored = 0
    for name, data, executable in _contents(archive, set(names)):
        target = targets[name]
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as handle:  # never over an existing file
            handle.write(data)
        if executable:
            mode = target.stat().st_mode
            os.chmod(target, mode | ((mode & 0o444) >> 2))  # x wherever r is set
        restored += 1
    if restored != len(names):
        raise click.ClickException(
            f"{path}: {restored} of {len(names)} files restored; the archive changed"
        )
    click.echo(f"restored: {restored} files")


# ------------------------------------------------------------------ the clean-up pass


def _print_clean(result: clean.CleanPlan) -> None:
    click.echo(
        f"minimum age: {result.min_age_days} days   shared ref: {result.shared_ref}"
    )
    for path in result.not_a_record:
        click.echo(f"not a record: {_show(path)}")
    for name in dict.fromkeys(c.cls for c in result.candidates):
        mine = [c for c in result.candidates if c.cls == name]
        gone = [c for c in mine if not c.reason]
        kept = [c for c in mine if c.reason]
        click.echo("")
        click.echo(f"class {name}")
        click.echo("status\tbytes\tfile\treason")
        for item in gone:
            click.echo(f"delete\t{item.bytes}\t{_show(item.path)}\t-")
        for item in kept:
            click.echo(f"keep\t{item.bytes}\t{_show(item.path)}\t{_show(item.reason)}")
        click.echo(
            f"would be deleted: {len(gone)} files, {sum(c.bytes for c in gone)} bytes"
        )
        click.echo(f"kept: {len(kept)} files, {sum(c.bytes for c in kept)} bytes")
    counted = sum(1 for hit in result.hits if hit.counted)
    click.echo("")
    click.echo(
        f"hits of the reference search: {counted} counted, "
        f"{len(result.hits) - counted} ignored"
    )
    click.echo(f"archive members not searched (not text): {result.not_text}")


def _clean_write(
    class_name: str | None,
    min_age_days: int,
    shared_ref: str,
    not_a_record: tuple[str, ...],
    dry_run_file: str | None,
    list_file: str | None,
    list_sha256: str | None,
    do_stage: bool,
    no_stage_under: tuple[str, ...],
) -> None:
    if not class_name or not list_file or not list_sha256:
        raise click.UsageError(
            "--write needs one named --class, --list <file> and --list-sha256 <hex>"
        )
    if dry_run_file:
        raise click.UsageError("--list-out and --hits-out belong to the dry run")
    root = _root()
    try:
        for name in no_stage_under:
            core.repo_relative(root, name)
        result = clean.run_clean(
            root,
            class_name=class_name,
            list_file=Path(list_file),
            list_sha256=list_sha256,
            min_age_days=min_age_days,
            shared_ref=shared_ref,
            not_a_record=not_a_record,
        )
    except core.Refused as error:
        raise click.ClickException(str(error)) from error
    click.echo("status\tbytes\tfile\treason")
    for item in result.deleted:
        click.echo(f"deleted\t{item.bytes}\t{_show(item.path)}\t-")
    for path, why in result.left:
        click.echo(f"left\t-\t{_show(path)}\t{_show(why)}")
    total = sum(item.bytes for item in result.deleted)
    click.echo(f"deleted: {len(result.deleted)} files, {total} bytes")
    click.echo(f"left alone: {len(result.left)} files")
    for name in result.summaries:
        click.echo(f"summary file: {_show(name)}")
    if do_stage:
        staged, held, listing = core.stage(
            root, result.changed, no_stage_under=no_stage_under, label="clean"
        )
        click.echo(f"staged: {len(staged)} exact paths, listed in {listing}")
        click.echo(f"left unstaged: {len(held)} paths")
        for path in held:
            click.echo(f"  {_show(path)}")
    for line in result.errors:
        click.echo(f"error: {_show(line)}", err=True)
    if result.errors:
        raise click.exceptions.Exit(1)


@dev_archive_group.command("clean")
@click.option("--class", "class_name", help="Look at this class only.")
@click.option(
    "--min-age-days", type=click.IntRange(min=0), default=clean.DEFAULT_MIN_AGE
)
@click.option("--shared-ref", default=clean.DEFAULT_SHARED_REF, show_default=True)
@click.option(
    "--not-a-record",
    multiple=True,
    help="A hit in a record under this path is ignored and keeps nothing.",
)
@click.option("--list-out", help="Write the exact list of this dry run to this file.")
@click.option("--hits-out", help="Write every hit of the reference search here.")
@click.option(
    "--write",
    is_flag=True,
    help="Delete. Needs one --class, --list and --list-sha256.",
)
@click.option("--list", "list_file", help="The list file of the dry run.")
@click.option("--list-sha256", help="The sha256 of that list file.")
@click.option(
    "--stage", "do_stage", is_flag=True, help="With --write: stage the exact paths."
)
@click.option(
    "--no-stage-under", multiple=True, help="Leave paths under this folder unstaged."
)
def clean_command(
    class_name: str | None,
    min_age_days: int,
    shared_ref: str,
    not_a_record: tuple[str, ...],
    list_out: str | None,
    hits_out: str | None,
    write: bool,
    list_file: str | None,
    list_sha256: str | None,
    do_stage: bool,
    no_stage_under: tuple[str, ...],
) -> None:
    """Show which log files under .dev a clean-up would delete, and why the rest stay.

    Without --write it deletes nothing and writes nothing but --list-out and
    --hits-out. With --write it deletes the files of one class that the list of a
    dry run names, after a row for each was written to CLEANUP-SUMMARY.md.
    """
    if write:
        _clean_write(
            class_name,
            min_age_days,
            shared_ref,
            not_a_record,
            list_out or hits_out,
            list_file,
            list_sha256,
            do_stage,
            no_stage_under,
        )
        return
    if list_file or list_sha256 or do_stage or no_stage_under:
        raise click.UsageError(
            "--list, --list-sha256, --stage and --no-stage-under need --write"
        )
    try:
        result = clean.plan_clean(
            _root(),
            class_name=class_name,
            min_age_days=min_age_days,
            shared_ref=shared_ref,
            not_a_record=not_a_record,
            list_out=Path(list_out) if list_out else None,
            hits_out=Path(hits_out) if hits_out else None,
        )
    except core.Refused as error:
        raise click.ClickException(str(error)) from error
    _print_clean(result)
    if list_out:
        click.echo(f"list file: {list_out}  sha256={core.sha256_file(Path(list_out))}")
    if hits_out:
        click.echo(f"hits file: {hits_out}  sha256={core.sha256_file(Path(hits_out))}")
