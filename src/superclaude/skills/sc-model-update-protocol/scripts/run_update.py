#!/usr/bin/env python3
"""Apply one model decision to IronClaude and Coder, and gate the two submissions.

Runs the two existing updaters; it decides nothing about models itself. It never
commits, pushes or calls the network. ``submit.json`` in the output folder is the
record of what may be submitted, IronClaude first.
"""

from __future__ import annotations

import argparse
import contextlib
import fcntl
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SCHEMA = "model-decisions/1"
LIST = "src/superclaude/skills/ccsession-tag/ccsession-models.json"
IC_UPDATER = "src/superclaude/skills/ccsession-tag/update_models.py"
CODER_UPDATER = ".github/scripts/central-defaults-update.py"
CODER_DEFAULTS = "templates/VSCode-AIDev02/image/aienv.d"
ROLES = ".github/branch-roles.conf"
PUBLIC_URL = (
    "https://github.com/IronbellyOrg/"  # the only links written into a repository
)
LINK = re.compile(re.escape(PUBLIC_URL) + r"(?!.*\.\.)[A-Za-z0-9_./#-]+")
RELEASE = "the first IronClaude release that includes "
SIDES = ("ic", "coder")  # IronClaude first
REPOS = {"ic": "IronClaude", "coder": "Coder"}
COMMAND = "/sc:pr-submit --monitor 3"
CANDIDATE = "gateway-model:"
MODEL_ID = re.compile(r"(?!.*\.\.)[A-Za-z0-9][A-Za-z0-9._:-]{0,127}")
# What an update issue's body must look like; its text is written by whoever can edit it.
MARKER = re.compile(r"<!-- sc:model-pair v1 side=ic candidate=(\S+) -->")
PAIR_HEADING = "## Acceptance criteria (model pair)"
SIBLING = re.compile(
    r"(?:- )?Sibling issue: (https://github\.com/IronbellyOrg/Coder/issues/[0-9]+)"
)


class Refused(Exception):
    def __init__(self, word: str, detail: str = "") -> None:
        super().__init__(word)
        self.word, self.detail = word, detail


def _run(argv: list[str], cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(argv, cwd=cwd, capture_output=True, text=True)


def _keep_errors(work: Path, done: subprocess.CompletedProcess) -> None:
    """Keep what a failed updater said; a crash writes no result to read.

    An earlier run's file is set aside, so ``updater.err`` is always this run's.
    """
    errors = work / "updater.err"
    _retire(errors)
    said = done.stderr or done.stdout
    if done.returncode and said:
        errors.write_text(said, encoding="utf-8")


def _git(repo: Path, *args: str) -> str:
    done = _run(["git", *args], repo)
    if done.returncode:
        raise Refused("git", f"{repo.name}: git {args[0]} failed")
    return done.stdout


def _read(path: Path, word: str) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise Refused(word, path.name) from None
    if not isinstance(data, dict):
        raise Refused(word, path.name)
    return data


def _write(path: Path, data: dict) -> None:
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    os.replace(temporary, path)


@contextlib.contextmanager
def _lock(path: Path):
    with path.open("a") as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise Refused("busy", "another update holds the lock") from None
        yield


def _is_candidate(value: object) -> bool:
    return (
        isinstance(value, str)
        and value.startswith(CANDIDATE)
        and MODEL_ID.fullmatch(value.removeprefix(CANDIDATE)) is not None
    )


def markers(issue_json: Path) -> dict:
    """The candidate ids and the Coder issue link of a saved update issue.

    A refusal names a line number at most, never a value of the body.
    """
    body = _read(issue_json, "bad_issue").get("body")
    if not isinstance(body, str):
        raise Refused("bad_issue", "no body")
    lines = body.replace("\r\n", "\n").split("\n")
    found = {}  # line index -> candidate id
    for index, line in enumerate(lines):
        if not line.startswith("<!-- sc:model-pair"):
            continue
        match = MARKER.fullmatch(line)
        if not match or not _is_candidate(match[1]):
            raise Refused("bad_marker", f"line {index + 1}")
        found[index] = match[1]
    if not found:
        raise Refused("no_marker")
    headings = [i for i, line in enumerate(lines) if line.rstrip() == PAIR_HEADING]
    if headings:  # the block's own markers sit directly on its heading
        block, above = set(), headings[0] - 1
        while above in found:
            block.add(found[above])
            above -= 1
        if len(headings) > 1 or not block or set(found.values()) - block:
            raise Refused("conflicting_markers")
    siblings = [
        line.rstrip()
        for line in lines
        if line.startswith(("Sibling issue:", "- Sibling issue:"))
    ]
    link = SIBLING.fullmatch(siblings[0]) if len(siblings) == 1 else None
    if not link:
        raise Refused("bad_sibling", "exactly one Coder sibling issue line is needed")
    return {"candidates": sorted(set(found.values())), "sibling": link[1]}


def select(decision: Path, candidates: list[str]) -> dict:
    """The record holding only ``candidates``; refuse unless each is safe to apply."""
    record = _read(decision, "bad_record")
    results = record.get("results")
    if record.get("schema") != SCHEMA or not isinstance(results, list):
        raise Refused("bad_record", "not a model-decisions/1 record")
    wanted = {c if c.startswith(CANDIDATE) else f"{CANDIDATE}{c}" for c in candidates}
    if not all(map(_is_candidate, wanted)):
        raise Refused("bad_candidate", "not a model id")
    chosen = [
        r for r in results if isinstance(r, dict) and r.get("candidate_id") in wanted
    ]
    missing = wanted - {r["candidate_id"] for r in chosen}
    if missing or len(chosen) != len(wanted):
        raise Refused(
            "unknown_candidate", ", ".join(sorted(missing)) or "duplicate result"
        )
    for result in chosen:
        name = result["candidate_id"]
        if result.get("action") not in ("add", "replace"):
            raise Refused(
                "held", f"{name}: {result.get('action')} ({result.get('reason')})"
            )
        seen = result.get("availability") or {}
        model = name.removeprefix("gateway-model:")
        ids = [
            result.get("upstream_id"),
            seen.get("requested_id"),
            seen.get("served_id"),
        ]
        if (
            seen.get("outcome") != "answered"
            or seen.get("matches_candidate") is not True
            or not model
            or ids != [model] * 3
        ):
            raise Refused("unverified", f"{name}: no matching answer")
    groups = {result["candidate_id"]: result.get("group") for result in chosen}
    for name, group in groups.items():  # tied candidates move together or not at all
        if (
            not isinstance(group, list)
            or not all(map(_is_candidate, group))
            or name not in group
            or not wanted.issuperset(group)
            or any(groups[member] != group for member in group)
        ):
            raise Refused("bad_group", f"{name}: its group is not wholly named")
    return {"schema": SCHEMA, "parent": record.get("parent"), "results": chosen}


def _patch_paths(repo: Path, patch: Path) -> set[str]:
    """Both sides of every entry, so that a rename counts its old name too."""
    return {
        line.split("\t", 2)[2]
        for flip in ([], ["--reverse"])
        for line in _git(repo, "apply", "--numstat", *flip, str(patch)).splitlines()
    }


def _applied(repo: Path, patch: Path) -> bool:
    return (
        _run(["git", "apply", "--reverse", "--check", str(patch)], repo).returncode == 0
    )


def _protected(repo: Path) -> set[str]:
    """The repository's own role branches and its remote's default branch."""
    found = set()
    if (repo / ROLES).is_file():
        listed = _run(
            ["git", "config", "-f", ROLES, "--get-regexp", r"^roles\."], repo
        ).stdout
        found = {line.split(None, 1)[1] for line in listed.splitlines() if " " in line}
    default = _run(
        ["git", "symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD"], repo
    ).stdout.strip()
    if default:
        found.add(default.removeprefix("origin/"))
    if not found:
        raise Refused(
            "branch_roles", f"{repo.name}: no {ROLES} and no origin default branch"
        )
    return found


def _branch(repo: Path) -> str:
    head = _run(["git", "symbolic-ref", "--short", "-q", "HEAD"], repo)
    branch = head.stdout.strip()
    if head.returncode or branch in _protected(repo):
        raise Refused("branch", f"{repo.name}: work on a feature branch")
    return branch


def _check_checkout(repo: Path, patches: list[Path]) -> str:
    """The feature branch of ``repo``; refuse protected branches and foreign changes."""
    branch = _branch(repo)
    dirty = _dirty(repo)
    ours: set[str] = set()
    for patch in patches:
        if patch.is_file() and patch.stat().st_size and _applied(repo, patch):
            ours |= _patch_paths(repo, patch) - _edited_beyond(repo, patch)
    if dirty - ours:
        raise Refused(
            "dirty",
            f"{repo.name}: uncommitted work: {', '.join(sorted(dirty - ours)[:5])}",
        )
    return branch


def _dirty(repo: Path) -> set[str]:
    """Changed and new files of ``repo``, outside ``.dev/``."""
    listed = _git(
        repo, "status", "--porcelain", "-z", "--no-renames", "--untracked-files=all"
    )
    return {
        entry[3:]
        for entry in listed.split("\0")
        if entry and not entry[3:].startswith(".dev/")
    }


def _edited_beyond(repo: Path, patch: Path) -> set[str]:
    """Changed files of ``patch`` that hold more than ``HEAD`` plus the patch."""
    names = sorted(_patch_paths(repo, patch) & _dirty(repo))
    if not names:
        return set()
    with tempfile.TemporaryDirectory() as folder:
        env = {  # a private index holding what the patch alone would give
            **os.environ,
            "GIT_INDEX_FILE": f"{folder}/index",
            "GIT_LITERAL_PATHSPECS": "1",
        }

        def private(*args: str) -> subprocess.CompletedProcess:
            return subprocess.run(
                ["git", *args], cwd=repo, env=env, capture_output=True, text=True
            )

        if private("read-tree", "HEAD").returncode:
            raise Refused("git", f"{repo.name}: git read-tree failed")
        if private("apply", "--cached", str(patch)).returncode:
            return set(names)  # the patch does not fit HEAD, so nothing is proven
        differs = private("diff", "--name-only", "--no-renames", "-z", "--", *names)
        new = private("ls-files", "--others", "-z", "--", *names)
    if differs.returncode or new.returncode:  # a failed comparison is not "clean"
        raise Refused("git", f"{repo.name}: cannot compare with the patch")
    return set(filter(None, (differs.stdout + new.stdout).split("\0")))


def _keep(source: Path, saved: Path) -> None:
    partial = saved.with_suffix(".partial")
    partial.write_bytes(source.read_bytes())
    os.replace(partial, saved)


def _aside(path: Path) -> Path:
    number = 1
    while (
        kept := path.with_name(f"{path.stem}.undone-{number}{path.suffix}")
    ).exists():
        number += 1
    return kept


def _retire(path: Path) -> None:
    """Set a patch or result aside; neither edit text nor evidence is thrown away."""
    if not path.is_file():
        return
    if not path.stat().st_size:
        path.unlink()
        return
    os.replace(path, _aside(path))


def _unfinished(result: dict, record: Path) -> list:
    """Why ``result`` is not a finished edit of exactly the selected candidates.

    Empty only when every candidate of ``record`` has one row, no other row exists,
    and each row is applied or already applied.
    """
    rows = result.get("records")
    if result.get("schema") != "model-update-result/1" or not isinstance(rows, list):
        return ["not an update result"]
    if not all(isinstance(row, dict) for row in rows):
        return ["not an update result"]
    wanted = sorted(r["candidate_id"] for r in _read(record, "bad_record")["results"])
    if sorted(str(row.get("candidate_id")) for row in rows) != wanted:
        return ["not the selected candidates"]
    found = [row.get("status") for row in rows]
    return [s for s in found if s not in ("applied", "already_applied")]


def _record(repo: Path, patch: Path, saved: Path, code: int | None) -> None:
    """Keep the updater's own patch. Only what it names is reversed or submitted.

    A changed file with no such patch may be a person's, so it is never guessed at.
    """
    if not patch.is_file():
        return
    if _run(["git", "apply", "--numstat", str(patch)], repo).returncode:
        return  # empty or unreadable
    # A killed updater may have cut its patch at a point that still parses.
    if (code is not None and code >= 0) or _applied(repo, patch):
        _keep(patch, saved)


def _undo(repos: dict[str, Path], out: Path, reason: str) -> None:
    """Reverse what this update recorded, and refuse loudly if anything is left."""
    for side in reversed(SIDES):
        patch = out / f"{side}.patch"
        if side == "ic" and not patch.is_file():
            patch = out / "ic" / "update.patch"
        if patch.is_file() and patch.stat().st_size and _applied(repos[side], patch):
            _run(["git", "apply", "--reverse", str(patch)], repos[side])
    left = [
        f"{repo.name}: {n}" for repo in repos.values() for n in sorted(_dirty(repo))
    ]
    if left:
        detail = f"after {reason}, still changed: {', '.join(left[:5])}"
        raise Refused("undo_incomplete", f"{detail}; the patches are kept in {out}")


def _restore_saved(repo: Path, saved: Path) -> bool:
    """True when an earlier run's patch is in place (applying it again if needed)."""
    if not saved.is_file():
        return False
    if (
        not _applied(repo, saved)
        and _run(["git", "apply", str(saved)], repo).returncode
    ):
        raise Refused(
            "saved_patch", f"{repo.name}: {saved.name} neither applies nor is applied"
        )
    return True


def _coder(
    args: argparse.Namespace, record: Path, paired: Path, out: Path
) -> tuple[int, dict]:
    argv = [sys.executable, str(args.coder / CODER_UPDATER)]
    argv += [
        "--decisions",
        str(record),
        "--defaults-dir",
        str(args.coder / CODER_DEFAULTS),
    ]
    argv += ["--base-models", str(args.base_models), "--paired-models", str(paired)]
    argv += [
        "--ironclaude-release",
        args.release,
        "--date",
        args.date,
        "--out",
        str(out),
    ]
    for link in args.link or []:
        argv += ["--link", link]
    if args.reorder_source:
        argv += ["--reorder-source", args.reorder_source]
    (out / "report.json").unlink(missing_ok=True)
    done = _run(argv, args.coder)
    report = (
        _read(out / "report.json", "coder_failed")
        if (out / "report.json").is_file()
        else {}
    )
    return done.returncode, report


def _update_ic(
    args: argparse.Namespace, record: Path, saved: Path, work: Path
) -> tuple[list, bool]:
    """Run the IronClaude updater and keep its patch.

    Returns the open required items and whether the updater asked for a person.
    """
    result_file, patch = work / "result.json", work / "update.patch"
    items_file = saved.with_name("ic-items.json")  # written only after acceptance
    if items_file.is_file() and _restore_saved(args.ic, saved):
        kept = _read(items_file, "saved_patch")
        return kept.get("items", []), bool(kept.get("needs_person"))
    code: int | None = 0  # an earlier run's edits are in place: judge what it left
    if not (saved.is_file() and _applied(args.ic, saved)):
        if patch.is_file() and patch.stat().st_size and _applied(args.ic, patch):
            _keep(patch, saved)  # stopped before the copy; do not rebuild it now
        else:
            for old in (saved, patch):
                _retire(old)
            _retire(result_file)
            items_file.unlink(missing_ok=True)
            argv = [sys.executable, str(args.ic / IC_UPDATER)]
            argv += ["--decisions", str(record), "--out", str(work)]
            argv += ["--repo", str(args.ic), "--date", args.date]
            if args.extras:
                argv += ["--extras", str(args.extras)]
            command = {"argv": argv, "extras_sha256": _file_digest(args.extras)}
            _write(saved.with_name("ic-command.json"), command)  # for ``recheck``
            code = None
            try:
                done = _run(argv, args.ic)
                code = done.returncode
                _keep_errors(work, done)
            finally:  # secure the edits before anything the updater wrote is judged
                _record(args.ic, patch, saved, code)
    if saved.is_file() and not _applied(args.ic, saved):
        raise Refused("ic_changed", f"{saved} does not match the checkout")
    result = _read(result_file, "ic_failed") if result_file.is_file() else {}
    wrong = _unfinished(result, record)
    if code or wrong or result.get("status") not in ("ready", "needs_person"):
        found = [p for p in (result_file, work / "updater.err") if p.is_file()]
        where = f"see {found[0]}" if found else "it wrote no result and no error output"
        raise Refused("ic_held", f"IronClaude updater exit {code} {wrong}; {where}")
    waiting = result["status"] == "needs_person"
    # Only these may be edited or staged. History and closed rows are never work.
    items = [
        item
        for item in (result.get("checklist", []) if waiting else [])
        if item.get("required") is True and item.get("open") is True
    ]
    extra = _dirty(args.ic) - (
        _patch_paths(args.ic, saved) if saved.is_file() else set()
    )
    if extra:  # whose edit this is cannot be told
        names = ", ".join(sorted(extra)[:5])
        raise Refused("unowned_changes", f"not in the updater's patch: {names}")
    if saved.is_file() or waiting:
        _write(items_file, {"items": items, "needs_person": waiting})
    return items, waiting


def _digest(record: dict) -> str:
    return hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()


def _file_digest(path: Path | None) -> str | None:
    if path is None or not path.is_file():
        return None
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _changed(repo: Path, base: str, name: str) -> bool:
    old = subprocess.run(
        ["git", "show", f"{base}:{name}"], cwd=repo, capture_output=True
    )
    # A file new since ``base`` has no old text; any other failure is not an answer.
    if old.returncode and _git(repo, "ls-tree", base, "--", name):
        raise Refused("git", f"{repo.name}: cannot read {name} at the start commit")
    path = repo / name
    return (old.stdout if old.returncode == 0 else None) != (
        path.read_bytes() if path.is_file() else None
    )


def _resume(args: argparse.Namespace, record: dict) -> dict:
    """Return a finished run's submit.json only when it still describes this request."""
    data = _read(args.out / "submit.json", "bad_submit")
    checkouts = {"ic": args.ic, "coder": args.coder}
    bound = data.get("binding", {})
    if bound.get("record_sha256") != _digest(record):
        raise Refused("stale_submit", "saved for another decision or candidate set")
    if bound.get("checkouts") != {side: str(path) for side, path in checkouts.items()}:
        raise Refused("stale_submit", "saved for other checkouts")
    for side, repo in checkouts.items():  # also the side with nothing to submit
        if _branch(repo) != bound["branches"][side]:
            raise Refused(
                "stale_submit", f"{repo.name}: not on {bound['branches'][side]}"
            )
    for entry in data["entries"]:
        repo, side = checkouts[entry["side"]], entry["side"]
        if entry["pr_url"]:
            continue
        base = bound["heads"][side]
        kept = _run(["git", "merge-base", "--is-ancestor", base, "HEAD"], repo)
        present = all(_changed(repo, base, name) for name in entry["files"])
        patch = args.out / f"{side}.patch"
        # An open item excuses its own file only, never the other patched files.
        items = {item.get("file") for item in entry["person_items"]}
        exact = bool(items) or not entry["files"] or _applied(repo, patch)
        if patch.is_file() and _edited_beyond(repo, patch) - items:
            exact = False
        if kept.returncode or not present or not exact:
            raise Refused("stale_submit", f"{repo.name}: the recorded changes differ")
    return data


def run(args: argparse.Namespace) -> dict:
    out = args.out
    done = out / "submit.json"
    selected = select(args.decision, args.candidate)
    if done.is_file():
        return _resume(args, selected)  # never re-run or undo finished work
    saved = {side: out / f"{side}.patch" for side in SIDES}
    ic_work, coder_work = out / "ic", out / "coder"
    checkouts = {"ic": args.ic, "coder": args.coder}
    request = {
        "record_sha256": _digest(selected),
        "checkouts": {side: str(path) for side, path in checkouts.items()},
    }
    # What an unfinished run left behind belongs to that request and no other.
    bound_file = out / "binding.json"
    bound = _read(bound_file, "bad_binding") if bound_file.is_file() else {}
    if bound and {key: bound.get(key) for key in request} != request:
        raise Refused("stale_submit", "an unfinished update used another request")
    if not bound and any(
        path.is_file() for path in [*saved.values(), ic_work / "update.patch"]
    ):
        raise Refused("stale_submit", "patches here belong to no recorded request")
    for folder in (ic_work, coder_work):
        folder.mkdir(exist_ok=True)
    branches = {
        "ic": _check_checkout(args.ic, [saved["ic"], ic_work / "update.patch"]),
        "coder": _check_checkout(args.coder, [saved["coder"]]),
    }
    if bound and bound["branches"] != branches:
        raise Refused("stale_submit", "an unfinished update used other branches")
    if not bound:
        heads = {
            side: _git(path, "rev-parse", "HEAD").strip()
            for side, path in checkouts.items()
        }
        bound = {**request, "branches": branches, "heads": heads}
        _write(bound_file, bound)
    record = out / "record.json"
    _write(record, selected)

    try:
        items, waiting = _update_ic(args, record, saved["ic"], ic_work)
        if not _restore_saved(args.coder, saved["coder"]):
            code, report = _coder(args, record, args.ic / LIST, coder_work)
            status = report.get("status")
            if code or status not in ("patched", "no_change"):
                reasons = ", ".join(
                    str(r.get("code")) for r in report.get("reasons", [])
                )
                raise Refused("coder_refused", reasons or f"exit {code}")
            if status == "patched":
                _keep(coder_work / "change.patch", saved["coder"])
                _git(args.coder, "apply", str(saved["coder"]))
        for side in SIDES:  # a whole file is submitted, so it must be all ours
            if saved[side].is_file():
                extra = sorted(_edited_beyond(checkouts[side], saved[side]))
                if extra:
                    detail = f"{REPOS[side]} also edited: {', '.join(extra[:5])}"
                    raise Refused("unowned_changes", detail)
    except Exception as error:  # an interrupt passes: a rerun resumes from the patches
        refused = isinstance(error, Refused)
        word = error.word if refused else "update_failed"
        _undo(checkouts, out, word)  # raises, and keeps every record, if not clean
        for patch in (*saved.values(), ic_work / "update.patch"):
            _retire(patch)
        (out / "ic-items.json").unlink(missing_ok=True)
        bound_file.unlink(missing_ok=True)
        if refused:
            raise
        raise Refused(word, f"{type(error).__name__}: {error}") from error

    entries = [
        {
            "side": side,
            "repo": f"IronbellyOrg/{REPOS[side]}",
            "checkout": str(checkouts[side]),
            "branch": branches[side],
            "command": COMMAND,
            "files": sorted(_patch_paths(checkouts[side], saved[side]))
            if saved[side].is_file()
            else [],
            "person_items": items if side == "ic" else [],
            "needs_recheck": waiting and side == "ic",
            "pr_url": None,
        }
        for side in SIDES
        # A request for a person is IronClaude work even when its patch is empty.
        if saved[side].is_file() or (side == "ic" and waiting)
    ]
    if entries and entries[0]["side"] == "coder":
        # Nothing to submit for IronClaude: the skill must see it released first.
        entries[0]["requires_released_ironclaude"] = True
    if not entries:
        bound_file.unlink()
        return {"status": "no_change", "entries": []}
    result = {"status": "ready_to_test", "binding": bound, "entries": entries}
    _write(done, result)
    return result


def next_submit(out: Path, unchanged: bool = True) -> dict:
    """The one submission allowed now: the first entry with no pull request recorded."""
    for entry in _read(out / "submit.json", "no_submit")["entries"]:
        if not entry["pr_url"]:
            if entry["needs_recheck"]:
                checked = entry.get("items_verified")
                if checked is None:
                    raise Refused("items_open", "finish the listed items, then recheck")
                repo = Path(entry["checkout"])
                if unchanged and any(
                    _file_digest(repo / name) != digest
                    for name, digest in checked.items()
                ):
                    raise Refused("items_open", "changed since the recheck; recheck")
            # The call may have succeeded without being recorded: look before calling.
            return {"done": False, "check_for_open_pull_request": True, **entry}
    return {"done": True}


def record_submit(out: Path, side: str, url: str) -> dict:
    # A review fix may have changed files by now; the gate ran before the submission.
    if next_submit(out, unchanged=False).get("side") != side:
        raise Refused("out_of_order", f"{side} is not the next submission")
    if not re.fullmatch(
        rf"https://github\.com/IronbellyOrg/{REPOS[side]}/pull/[0-9]+", url
    ):
        raise Refused("bad_url", f"not a pull request of IronbellyOrg/{REPOS[side]}")
    data = _read(out / "submit.json", "no_submit")
    for entry in data["entries"]:
        if entry["side"] == side:
            entry["pr_url"] = url
    _write(out / "submit.json", data)
    return next_submit(out)


def recheck(out: Path) -> dict:
    """Ask the IronClaude updater again. Only ``ready`` closes its open items.

    It reruns the identical command over the same output folder, and must change
    nothing in the checkout.
    """
    data = _read(out / "submit.json", "no_submit")
    entry = next((e for e in data["entries"] if e.get("needs_recheck")), None)
    if not entry:
        return {"status": "nothing_to_recheck"}
    entry.pop("items_verified", None)  # no earlier pass survives a new attempt
    _write(out / "submit.json", data)
    record = out / "record.json"
    if _digest(_read(record, "bad_record")) != data["binding"]["record_sha256"]:
        raise Refused("stale_submit", "the saved decision changed since the update")
    repo = Path(data["binding"]["checkouts"]["ic"])
    if _branch(repo) != entry["branch"]:
        raise Refused("stale_submit", f"{repo.name}: not on {entry['branch']}")
    saved = _read(out / "ic-command.json", "no_command")
    argv = saved.get("argv") or []
    expected = [str(repo / IC_UPDATER), "--decisions", str(record)]
    expected += ["--out", str(out / "ic"), "--repo", str(repo)]
    if argv[1 : len(expected) + 1] != expected:
        raise Refused("stale_command", "the saved updater command is for another run")
    extras = Path(argv[argv.index("--extras") + 1]) if "--extras" in argv else None
    if saved.get("extras_sha256") != _file_digest(extras):
        raise Refused("stale_extras", "the extras file changed since the update")

    def state() -> dict:
        return {name: _file_digest(repo / name) for name in _dirty(repo)}

    earlier = out / "ic" / "result.json"
    if earlier.is_file():
        _aside(earlier).write_bytes(earlier.read_bytes())
        os.utime(earlier, ns=(0, 0))  # the updater reads it; a new answer rewrites it
    listed = {item.get("file") for item in entry["person_items"]} - {None}
    extra = _dirty(repo) - set(entry["files"]) - listed
    if extra:  # it would be tested here but never staged
        names = ", ".join(sorted(extra)[:5])
        raise Refused("unowned_changes", f"changed but not listed: {names}")
    before = state()
    with _lock(
        repo / _git(repo, "rev-parse", "--git-dir").strip() / "model-update.lock"
    ):
        done = _run([sys.executable, *argv[1:]], repo)
    _keep_errors(out / "ic", done)
    if state() != before:
        raise Refused("recheck_changed", "the updater changed the checkout; inspect it")
    if earlier.is_file() and earlier.stat().st_mtime_ns == 0:
        detail = f"updater exit {done.returncode} and wrote no new result"
        raise Refused("items_open", detail)
    result = _read(earlier, "ic_failed")
    wrong = _unfinished(result, record)
    if done.returncode or wrong or result.get("status") != "ready":
        detail = (
            f"updater exit {done.returncode}, status {result.get('status')} {wrong}"
        )
        raise Refused("items_open", detail)
    entry["items_verified"] = {  # what was verified; a later change asks again
        name: _file_digest(repo / name) for name in sorted(listed | set(entry["files"]))
    }
    _write(out / "submit.json", data)
    return {"status": "verified", "items": entry["person_items"]}


def new_slots(args: argparse.Namespace) -> dict:
    """Ask the Coder updater which slot names an addition would take. Changes nothing."""
    selected = select(args.decision, args.candidate)
    work = args.out / "slots"
    work.mkdir(exist_ok=True)
    record = work / "record.json"  # never over the record of an unfinished run
    _write(record, selected)
    _, report = _coder(args, record, args.base_models, work)
    if not report.get("ironclaude_handoff"):
        raise Refused("no_slots", "the Coder updater named no new slot")
    return {"ironclaude_handoff": report["ironclaude_handoff"]}


def base_models(ic: Path, target: Path) -> dict:
    """The released model list, from the release role on origin, never the working copy."""
    role = _run(["git", "config", "-f", ROLES, "--get", "roles.release"], ic)
    release = role.stdout.strip()
    if role.returncode or not release:
        raise Refused("branch_roles", f"{ic.name}: no release role in {ROLES}")
    target.write_text(_git(ic, "show", f"origin/{release}:{LIST}"), encoding="utf-8")
    return {"base_models": str(target)}


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0], allow_abbrev=False
    )
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("run", "new-slots"):
        command = commands.add_parser(name, allow_abbrev=False)
        command.add_argument("--candidate", action="append", required=True)
        for option in ("--decision", "--coder", "--base-models", "--out"):
            command.add_argument(option, required=True, type=Path)
        command.add_argument("--ic", required=name == "run", type=Path)
        command.add_argument("--release", required=True)
        command.add_argument("--date", required=True)
        command.add_argument("--extras", type=Path)
        command.add_argument("--link", action="append")
        command.add_argument("--reorder-source")
    command = commands.add_parser("markers", allow_abbrev=False)
    command.add_argument("--issue-json", required=True, type=Path)
    command = commands.add_parser("base-models", allow_abbrev=False)
    command.add_argument("--ic", required=True, type=Path)
    command.add_argument("--out", required=True, type=Path)
    for name in ("recheck", "next-submit", "record-submit"):
        command = commands.add_parser(name, allow_abbrev=False)
        command.add_argument("--out", required=True, type=Path)
    command.add_argument("--side", required=True, choices=SIDES)
    command.add_argument("--url", required=True)
    return parser


def _check_public(args: argparse.Namespace) -> None:
    """Refuse text bound for a repository that could carry a private address."""
    if not args.release.startswith(RELEASE):
        raise Refused("private_link", f"--release must start with '{RELEASE.strip()}'")
    links = [*(args.link or []), *filter(None, [args.reorder_source])]
    named = args.release.removeprefix(RELEASE)
    ids = {c.removeprefix("gateway-model:") for c in args.candidate}
    words = [word for word in re.split(r"[,\s]+", named) if word]
    if not words or not ids.issuperset(words):  # not a list of the model ids
        links.append(named)
    if not all(LINK.fullmatch(url) for url in links):
        raise Refused("private_link", "only IronbellyOrg GitHub links")


def _dispatch(args: argparse.Namespace) -> dict:
    if args.action == "markers":
        return markers(args.issue_json)
    if args.action == "base-models":
        return base_models(args.ic.resolve(), args.out.resolve())
    args.out = args.out.resolve()
    for name in ("ic", "coder", "decision", "base_models", "extras"):
        if getattr(args, name, None):
            setattr(args, name, getattr(args, name).resolve())
    checkouts = [
        repo
        for repo in (getattr(args, "ic", None), getattr(args, "coder", None))
        if repo
    ]
    if args.action in ("run", "new-slots"):
        _check_public(args)
    if any(args.out.is_relative_to(repo) for repo in checkouts):
        raise Refused("out_inside_checkout", "the output folder holds private records")
    args.out.mkdir(parents=True, exist_ok=True, mode=0o700)
    with contextlib.ExitStack() as locks:
        locks.enter_context(_lock(args.out / ".lock"))
        if args.action == "recheck":
            return recheck(args.out)
        if args.action == "next-submit":
            return next_submit(args.out)
        if args.action == "record-submit":
            return record_submit(args.out, args.side, args.url)
        for repo in checkouts:
            git_dir = repo / _git(repo, "rev-parse", "--git-dir").strip()
            locks.enter_context(_lock(git_dir / "model-update.lock"))
        return run(args) if args.action == "run" else new_slots(args)


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        result = _dispatch(args)
    except Refused as refusal:
        print(json.dumps({"refused": refusal.word, "detail": refusal.detail}))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
