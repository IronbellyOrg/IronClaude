"""Build the evaluation cases and answer keys, and freeze them.

``cases`` reads recorded sources (never changed) plus the hand-made cases under ``<out>/authored`` and writes
``cases/<id>/{case.json,input/}``, ``keys/<id>.json`` and ``cases.json`` with a sha256 per file.
``freeze`` records the hashes of those files and of the scorer, the run model, the seeded run order and the repeats.
"""

from __future__ import annotations

import hashlib
import json
import os
import random
import re
import shutil
import stat
import subprocess
import tarfile
import tempfile
from pathlib import Path, PurePosixPath

import click

from superclaude.cli.review import panel

CALLERS = ("spec-panel", "reflect")
RUN_MODEL = "claude-sonnet-5-6"
SEED = 1115
EXPERIMENT = "origin/346Claude-ab-experiment-artifacts:.dev/research/346-review-loop-experiments/p17"
SPEC_RECORDED_BEFORE = "2026-11-10T15:05:56Z"
PANEL = "eval-workspaces/tasklist-review-panel"
ARCHIVE = f"{PANEL}/tasklist-review-panel-rest.tgz"
PACKAGES = f"{PANEL}/20261114-recipe-ledger/config/packages.json"
REGRADE = "research/review-panel-unify/rp-10-gq1-results/ledger-regrade.json"
HELD_OUT = {  # case: (folder of plan and key, folder of the spec), both inside the archive
    "HO-2": (
        "20261116-holdout/author-out-batch1",
        "20261116-holdout/author-out-batch1",
    ),
    "HO-3": (
        "20261116-holdout/author-out-batch1",
        "20261116-holdout/author-out-batch1",
    ),
    "NP-1": ("20261117-confirm/confirm-gt", "20261117-confirm/author-out"),
    "NP-2": ("20261117-confirm/confirm-gt", "20261117-confirm/author-out"),
}
AUTHORED = (
    "SD-1",
    "SD-2",
    "SD-3",
    "CL-1",
    "CL-2",
    "post-small-diff-clean",
    "post-large-diff-mixed",
)
# (items, blocking) a key must hold; a source that gives another count stops the build.
COUNTS = {
    "SPEC-44": (44, 18),
    "HO-2": (10, 4),
    "HO-3": (12, 6),
    "NP-1": (8, 1),
    "NP-2": (9, 0),
    "CL-1": (0, 0),
    "CL-2": (0, 0),
    "post-small-diff-clean": (0, 0),
    "post-large-diff-mixed": (5, 3),
}
REPEATS = {
    "spec-panel": {"SD-1": 5, "SD-2": 5, "SD-3": 5, "SPEC-44": 6, "CL-1": 2},
    "reflect": {
        "SPEC-44": 6,
        **{c: 2 for c in ("HO-2", "HO-3", "NP-1", "NP-2", "CL-2")},
        "post-small-diff-clean": 2,
        "post-large-diff-mixed": 2,
    },
}
ANSWERS = ".dev/eval-workspaces/review-callers"
LABEL = re.compile(r"\b(regression|drift|necessary|authorized)\s*:", re.IGNORECASE)
# The named files the freeze hashes beside the cases and keys, relative to this package. The modules
# these import are not followed.
SCORER = (
    "score.py",
    "cases.py",
    "run.py",
    "bash_guard.py",
    "judge-prompt.md",
    "pass-rules.md",
    "../decide/eval/stats.py",
    "../decide/eval/evidence.py",
    "../data/review-tiers.default.json",
    "../data/review-default.json",
    "../data/review-panel.wonsol.json",
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _others_can_change(info: os.stat_result) -> str:
    """Why someone else than this user and root can change what `info` describes, or ""."""
    if info.st_uid not in (os.getuid(), 0):
        return f"it belongs to user {info.st_uid}"
    if stat.S_ISLNK(info.st_mode):
        return ""
    if info.st_mode & stat.S_IWOTH:
        return "anyone may write to it"
    if info.st_mode & stat.S_IWGRP and info.st_gid != os.getgid():
        return f"group {info.st_gid} may write to it"
    return ""


def _sticky(info: os.stat_result) -> bool:
    """A folder like /tmp: others may add entries, but not rename or remove what is not theirs."""
    return stat.S_ISDIR(info.st_mode) and bool(info.st_mode & stat.S_ISVTX)


def _levels(path: Path) -> list[Path]:
    """`path`, everything above it, and the same for the target of each link on the way."""
    pending, seen = [path], {}
    while pending:
        start = pending.pop()
        for level in (start, *start.parents):
            if level not in seen:
                seen[level] = None
                if level.is_symlink():
                    target = level.parent / os.readlink(level)
                    pending.append(Path(os.path.abspath(target)))
    return list(seen)


def private_folder(folder: Path, contents: bool = True) -> None:
    """Stop unless nobody else can change `folder`, a level above it or (`contents`) what it holds.

    As ssh asks of its files: what is checked afterwards then cannot be swapped before it is used.
    A sticky folder like /tmp is accepted above the named folder only, which is made there first.
    """
    # the folder that is used: links are followed before `..`, also links to what is missing
    named = Path(os.path.realpath(folder))

    def refuse(level: Path, why: str) -> None:
        raise click.ClickException(
            f"{folder} is not private: {level}: {why}; use a folder only you can write to"
        )

    def check(level: Path, info: os.stat_result, above: bool) -> None:
        why = _others_can_change(info)
        # a sticky folder above is fine; its owner still has to be this user or root
        if why and not (above and _sticky(info) and info.st_uid in (os.getuid(), 0)):
            refuse(level, why)

    # and the way there as typed, so that whose each link is gets looked at
    typed = Path(os.path.abspath(folder))
    levels = [
        level
        for level in dict.fromkeys([*_levels(typed), *_levels(named)])
        if os.path.lexists(level)
    ]
    for level in levels:
        check(level, level.lstat(), above=level != named)
    deepest = next(level for level in (named, *named.parents) if level.exists())
    if deepest != named and _others_can_change(deepest.stat()):
        # anyone could make the missing folder first: make it now, then look at whose it is
        named.mkdir(mode=0o700, parents=True, exist_ok=True)
        for level in (named, *named.parents):
            check(level, level.lstat(), above=level != named)
    if named.exists():
        check(named, named.stat(), above=False)
        if contents:
            for path in named.rglob("*"):
                check(path, path.lstat(), above=False)


def no_link(folder: Path, path: Path) -> Path:
    """`path`, below the folder a person named, refused when a link is at it or between the two.

    Every file this package reads or writes in such a folder goes through here, so a planted link
    leads neither a read nor a write out of it.
    """
    try:
        parts = path.relative_to(folder).parts
    except ValueError:
        raise click.ClickException(f"{path} is outside {folder}") from None
    level = folder
    for part in parts:
        level = level / part
        if part == ".." or level.is_symlink():
            raise click.ClickException(f"{level}: a symlink or `..` is refused")
    return path


def _read(folder: Path, path: Path) -> bytes:
    no_link(folder, path)
    try:
        return path.read_bytes()
    except OSError as exc:
        raise click.ClickException(f"cannot read {path}: {exc}") from exc


def _load(data: bytes | str, name: object):
    try:
        return json.loads(data)
    except ValueError as exc:
        raise click.ClickException(f"{name} is not valid JSON: {exc}") from exc


def _git(repo: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=False
    )
    if done.returncode or not done.stdout:
        raise click.ClickException(
            f"git {' '.join(args)} failed: {done.stderr.strip()}"
        )
    return done.stdout


def _members(archive: Path, folder: str) -> dict[str, bytes]:
    """The plain files directly under one case folder of the archive, by file name."""
    prefix = f".dev/{PANEL}/{folder}/"
    found: dict[str, bytes] = {}
    try:
        with tarfile.open(archive) as tar:
            for member in tar:
                if not member.name.startswith(prefix):
                    continue
                rest = PurePosixPath(member.name[len(prefix) :])
                if ".." in rest.parts or rest.is_absolute() or not member.isfile():
                    if member.isdir():
                        continue
                    raise click.ClickException(
                        f"{archive}: member {member.name!r} would leave its folder or is no plain file"
                    )
                if len(rest.parts) == 1:
                    found[rest.parts[0]] = tar.extractfile(member).read()
    except (OSError, tarfile.TarError) as exc:
        raise click.ClickException(f"cannot read {archive}: {exc}") from exc
    if not found:
        raise click.ClickException(f"{archive} has no {folder}")
    return found


def _item(
    ident: str, blocking: object, text: object, quote: object, where: object
) -> dict:
    if not (
        isinstance(blocking, bool) and isinstance(text, str) and isinstance(quote, str)
    ):
        raise click.ClickException(f"{where}: item {ident!r} has another shape")
    return {"id": ident, "blocking": blocking, "text": text, "quote": quote}


def _spec_44(dev: Path) -> dict:
    repo = dev.parent
    ledger = _load(
        _git(repo, "show", f"{EXPERIMENT}/ledger.json"), f"{EXPERIMENT}/ledger.json"
    )
    grades = _load(_read(dev, dev / REGRADE), dev / REGRADE)
    try:
        blocking = set(grades["set_B"])
        items = [
            _item(
                d["id"],
                d["id"] in blocking,
                f"{d['title']}. {d['what_goes_wrong']}",
                d["quote"],
                f"{EXPERIMENT}/ledger.json",
            )
            for d in ledger["defects"]
        ]
    except (KeyError, TypeError) as exc:
        raise click.ClickException(
            f"{EXPERIMENT}/ledger.json or {dev / REGRADE} has another shape: {exc!r}"
        ) from exc
    base = _git(
        repo, "rev-list", "-1", f"--before={SPEC_RECORDED_BEFORE}", "origin/integration"
    ).strip()
    return {
        "callers": list(CALLERS),
        "input": {
            "spec.md": _git(repo, "show", f"{EXPERIMENT}/spec-original.md").encode()
        },
        "args": {
            "spec-panel": {"spec": "spec.md"},
            "reflect": {"mode": "pre", "spec": "spec.md"},
        },
        "base": base,
        "masked_paths": [],
        "answer_sources": [
            ".dev/research/346-review-loop-experiments",
            ".dev/research/review-panel-unify",
            ANSWERS,
        ],
        "items": items,
    }


def _held_out(dev: Path, cid: str) -> dict:
    plan_dir, spec_dir = HELD_OUT[cid]
    plan_files = _members(no_link(dev, dev / ARCHIVE), f"{plan_dir}/{cid}")
    spec_files = (
        plan_files
        if spec_dir == plan_dir
        else _members(no_link(dev, dev / ARCHIVE), f"{spec_dir}/{cid}")
    )
    try:
        truth = _load(
            plan_files["ground-truth.json"],
            f"{dev / ARCHIVE} ({plan_dir}/{cid}/ground-truth.json)",
        )
        package = _load(_read(dev, dev / PACKAGES), dev / PACKAGES)["packages"][cid]
        items = [
            _item(
                i["id"],
                i["blocking_in_implement"],
                i["description"],
                i["plan_quote"],
                f"{dev / ARCHIVE} ({plan_dir}/{cid}/ground-truth.json)",
            )
            for i in truth["items"]
        ]
        return {
            "callers": ["reflect"],
            "input": {
                "plan.md": plan_files["candidate.md"],
                "source.md": spec_files["source.md"],
            },
            "args": {
                "reflect": {"mode": "pre", "spec": "source.md", "tasklist": "plan.md"}
            },
            "base": package["base"],
            "masked_paths": package["masked_paths"],
            "answer_sources": [
                f".dev/{PANEL}",
                str(PurePosixPath(package["candidate"]).parent),
                ANSWERS,
            ],
            "items": items,
        }
    except (KeyError, TypeError) as exc:
        raise click.ClickException(
            f"{dev / ARCHIVE} ({plan_dir}/{cid}) or {dev / PACKAGES} has another shape: {exc!r}"
        ) from exc


def _authored(out: Path, cid: str) -> dict:
    folder = out / "authored" / cid
    # a link would copy a file of this machine into the case, where the reviewer reads it
    for path in (out / "authored", folder, *sorted(folder.rglob("*"))):
        if path.is_symlink():
            raise click.ClickException(
                f"{path} is a symlink; a case holds plain files only"
            )
    spec = _load(_read(out, folder / "case.json"), folder / "case.json")
    key = _load(_read(out, folder / "key.json"), folder / "key.json")
    files = {
        p.relative_to(folder / "input").as_posix(): _read(out, p)
        for p in sorted((folder / "input").rglob("*"))
        if p.is_file()
    }
    if not files:
        raise click.ClickException(f"{folder / 'input'} has no files")
    try:
        return {
            "callers": key["callers"],
            "input": files,
            "args": spec["args"],
            "base": None,
            "masked_paths": [],
            "answer_sources": [ANSWERS, ".dev/eval-workspaces/sc-reflect/cases"],
            "items": [
                _item(
                    i["id"], i["blocking"], i["text"], i["quote"], folder / "key.json"
                )
                for i in key["items"]
            ],
        }
    except (KeyError, TypeError) as exc:
        raise click.ClickException(f"{folder} has another shape: {exc!r}") from exc


def _check_patches(cid: str, files: dict[str, bytes]) -> None:
    """A shipped diff is the change that made the shipped files: git must be able to undo it."""
    patches = [name for name in files if name.endswith((".patch", ".diff"))]
    if not patches:
        return
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp).resolve()
        for name, data in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_bytes(data)
        for name in patches:
            # inside a repository git would skip paths it does not track and report success
            done = subprocess.run(
                ["git", "apply", "--check", "-R", name],
                cwd=root,
                env={**os.environ, "GIT_CEILING_DIRECTORIES": str(root.parent)},
                capture_output=True,
                text=True,
                check=False,
            )
            if done.returncode:
                raise click.ClickException(
                    f"{cid}/{name} does not undo against the input files: {done.stderr.strip()}"
                )


def _check(cid: str, case: dict) -> None:
    total, blocking = len(case["items"]), sum(i["blocking"] for i in case["items"])
    if cid.startswith("SD-"):
        code = [n for n in case["input"] if n.endswith(".py")]
        in_code = sum(
            any(n in i["text"] + i["quote"] for n in code) for i in case["items"]
        )
        if total != 6 or blocking < 3 or in_code < 2:
            raise click.ClickException(
                f"{cid}: needs six items, at least three blocking and two naming the code"
            )
    elif (total, blocking) != COUNTS[cid]:
        raise click.ClickException(
            f"{cid}: {total} items ({blocking} blocking), expected {COUNTS[cid]}"
        )
    _check_patches(cid, case["input"])
    for name, data in case["input"].items():
        text = data.decode("utf-8", errors="replace")
        if LABEL.search(text):
            raise click.ClickException(f"{cid}/{name} names an answer class")
        if any(i["text"] in text for i in case["items"]):
            raise click.ClickException(f"{cid}/{name} holds the text of a key item")


def _json_bytes(data: object) -> bytes:
    return (
        json.dumps(data, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
    ).encode()


def build(dev: Path, out: Path) -> dict:
    """Write every case and key under out; nothing is written unless all of them build."""
    private_folder(out)
    # read, not written; its contents are a repository checkout and are not walked
    private_folder(dev, contents=False)
    dev = dev.resolve()
    built = {"SPEC-44": _spec_44(dev)}
    built.update({cid: _held_out(dev, cid) for cid in HELD_OUT})
    built.update({cid: _authored(out, cid) for cid in AUTHORED})
    for cid, case in built.items():
        _check(cid, case)

    files: dict[str, bytes] = {}
    for cid, case in built.items():
        for name, data in case["input"].items():
            files[f"cases/{cid}/input/{name}"] = data
        files[f"cases/{cid}/case.json"] = _json_bytes(
            {
                "case": cid,
                **{
                    k: case[k]
                    for k in (
                        "callers",
                        "args",
                        "base",
                        "masked_paths",
                        "answer_sources",
                    )
                },
            }
        )
        files[f"keys/{cid}.json"] = _json_bytes(
            {"case": cid, "callers": case["callers"], "items": case["items"]}
        )
    # all targets first: nothing is removed or written when one of them is a link
    for rel in ("cases", "keys", "cases.json", *files):
        no_link(out, out / rel)
    listing = {
        "schema": "review-callers-cases/1",
        "files": {rel: sha(data) for rel, data in sorted(files.items())},
    }
    out.mkdir(parents=True, exist_ok=True)
    # written in a folder of its own (mode 700) and renamed into place, so no byte goes through a
    # path that could become a link after the check above; a rename replaces a link, never follows it
    staging = Path(tempfile.mkdtemp(prefix=".cases-", dir=out))
    try:
        for rel, data in files.items():
            path = staging / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        (staging / "cases.json").write_bytes(_json_bytes(listing))
        for folder in ("cases", "keys"):
            if (out / folder).exists() or (out / folder).is_symlink():
                (out / folder).rename(staging / f"old-{folder}")
            (staging / folder).rename(out / folder)
        (staging / "cases.json").replace(out / "cases.json")
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    return listing


def _listed(root: Path) -> tuple[dict, str | None]:
    """(the file list of cases.json, what is wrong with it or None)."""
    try:
        files = json.loads(no_link(root, root / "cases.json").read_bytes())["files"]
        if not isinstance(files, dict):
            raise TypeError("files is not an object")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return {}, f"cases.json cannot be read: {exc!r}"
    wanted = {"SPEC-44", *HELD_OUT, *AUTHORED}
    for folder, suffix in (("cases/", "/case.json"), ("keys/", ".json")):
        got = {
            name[len(folder) : -len(suffix)]
            for name in files
            if name.startswith(folder) and name.endswith(suffix)
        }
        if got != wanted:
            return files, (
                f"cases.json does not list the {len(wanted)} cases under {folder}: "
                f"missing {sorted(wanted - got)}, other {sorted(got - wanted)}"
            )
    return files, None


def _hashes(root: Path, package: Path) -> tuple[dict[str, str], list[str]]:
    """(sha256 by name, names that could not be read) of everything a freeze covers."""
    names = {"cases.json": root / "cases.json"}
    for folder in ("cases", "keys"):
        for path in sorted(no_link(root, root / folder).rglob("*")):
            if no_link(root, path).is_file():
                names[path.relative_to(root).as_posix()] = path
    names.update({rel: root / rel for rel in _listed(root)[0]})
    names.update({f"code:{name}": package / name for name in SCORER})
    # an override tier file replaces the packaged one, so it is fixed too
    override = panel.find_path("tiers")
    if override:
        names["code:tier-override"] = override
    found, missing = {}, []
    for name, path in names.items():
        if not name.startswith("code:"):
            no_link(root, path)
        try:
            found[name] = sha(path.read_bytes())
        except OSError:
            missing.append(name)
    return found, missing


def run_order() -> list[dict]:
    order = [
        {"caller": caller, "case": cid, "rep": rep}
        for caller, cases in REPEATS.items()
        for cid, count in cases.items()
        for rep in range(1, count + 1)
    ]
    random.Random(SEED).shuffle(order)
    return order


def check_frozen(root: Path, package: Path | None = None) -> list[str]:
    """What differs from freeze.json, or cannot be hashed when nothing is frozen yet."""
    found, missing = _hashes(root, package or Path(__file__).parent)
    problems = [f"missing: {name}" for name in missing]
    bad = _listed(root)[1]
    if bad:
        problems.append(bad)
    freeze = no_link(root, root / "freeze.json")
    if not freeze.exists():
        return problems
    try:
        plan = json.loads(freeze.read_bytes())
        frozen = dict(plan["files"])
    except (OSError, ValueError, KeyError, TypeError):
        return [*problems, "unreadable: freeze.json"]
    for key, value in (
        ("order", run_order()),
        ("repeats", REPEATS),
        ("run_model", RUN_MODEL),
        ("seed", SEED),
    ):
        if plan.get(key) != value:
            problems.append(f"changed: freeze.json {key}")
    for name in sorted(set(frozen) | set(found)):
        if name not in found:
            if f"missing: {name}" not in problems:
                problems.append(f"missing: {name}")
        elif found[name] != frozen.get(name):
            problems.append(f"changed: {name}")
    return problems


def freeze(root: Path, package: Path | None = None) -> Path:
    private_folder(root)
    bad = _listed(root)[1]
    if bad:
        raise click.ClickException(f"cannot freeze: {bad}")
    found, missing = _hashes(root, package or Path(__file__).parent)
    if missing:
        raise click.ClickException(f"cannot freeze, missing: {', '.join(missing)}")
    path = no_link(root, root / "freeze.json")
    path.write_bytes(
        _json_bytes(
            {
                "schema": "review-callers-freeze/1",
                "files": found,
                "run_model": RUN_MODEL,
                "seed": SEED,
                "repeats": REPEATS,
                "order": run_order(),
            }
        )
    )
    return path
