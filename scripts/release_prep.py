#!/usr/bin/env python3
"""Read-only checks for /sc:release-prep: where a release prep stands, and whether it is done.

Two subcommands. Both are read-only: the only write is ``git fetch origin``, no file is
written, and gh runs only ``pr list`` and ``pr view`` with ``--repo``. The branch roles come
from ``.github/branch-roles.conf``, so this script types no branch name. Python 3.10,
standard library only (Python 3.10 has no TOML reader), so version lines are read by pattern.

Usage:
  uv run --no-project python scripts/release_prep.py propose [X.Y.Z] [--pr N]
  uv run --no-project python scripts/release_prep.py check X.Y.Z [--base REF | --pr N]

Every call ends with one line, the only line a caller reads:
``RELEASE_PREP <WORD> [version=X.Y.Z] [base=<branch>] [pr=<n>] [commit=<40hex>]
[token=<t>|leg=<l>] next: <text>``. Exit 0 for PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN,
PREP_PR_MERGED, CHECKED_OK and PREP_MERGED; exit 1 for REFUSED and CHECK_FAILED; exit 2 for a
usage error.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys

ROLE_FILE = ".github/branch-roles.conf"
UPSTREAM = "superclaude-org/superclaude_framework"
OK_WORDS = (
    "PROPOSED",
    "PREP_IN_PROGRESS",
    "PREP_PR_OPEN",
    "PREP_PR_MERGED",
    "CHECKED_OK",
    "PREP_MERGED",
)
# The only git and gh verbs this script may run; _run refuses anything else.
GIT_READS = (
    "fetch",
    "show",
    "ls-remote",
    "ls-tree",
    "cat-file",
    "merge-base",
    "rev-parse",
    "log",
    "status",
    "diff",
    "config",
    "remote",
)
GH_READS = (("pr", "list"), ("pr", "view"))
_VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
_TAG = re.compile(r"v([0-9]+)\.([0-9]+)\.([0-9]+)")
_ORIGIN = re.compile(r"(?:^|[/@])github\.com[:/]([^/\s]+/[^/\s]+?)(?:\.git)?/?$")
TITLE_PREFIX = "chore(release): prepare "
PREP_PATHS = (
    "pyproject.toml",
    "src/superclaude/__init__.py",
    "CHANGELOG.md",
    "src/superclaude/cli/install_retired_data.py",
)
_NOTES_PATH = re.compile(r"docs/releases/v[0-9]+\.[0-9]+\.[0-9]+\.md")
_PYPROJECT_VERSION = re.compile(r'^version\s*=\s*"([^"]+)"', re.M)
_HEADING_VERSION = re.compile(r"^## \[([0-9]+\.[0-9]+\.[0-9]+)\]", re.M)


def _allowed(argv: list[str]) -> bool:
    if argv[0] == "git":
        verb = argv[1]
        if verb == "config":  # reads only: never a set or an unset
            return "--get" in argv and "-f" in argv
        if verb == "remote":
            return argv[1:3] == ["remote", "get-url"]
        if verb == "fetch":
            return argv[2:3] == ["origin"]
        return verb in GIT_READS
    return argv[0] == "gh" and tuple(argv[1:3]) in GH_READS and "--repo" in argv


def _run(argv: list[str]) -> tuple[int, str]:
    """The one place that runs git or gh. Tests replace it."""
    if not _allowed(argv):
        raise ValueError(f"not a read: {' '.join(argv[:3])}")
    done = subprocess.run(argv, capture_output=True, text=True, check=False)
    return done.returncode, done.stdout


def emit(word: str, text: str, **fields: object) -> int:
    """Print the one last line and return the exit code of its word."""
    parts = ["RELEASE_PREP", word]
    parts += [f"{key}={val}" for key, val in fields.items() if val not in (None, "")]
    print(" ".join(parts), "next:", text)
    return 0 if word in OK_WORDS else 1


def refuse(token: str, text: str, **fields: object) -> int:
    return emit("REFUSED", text, **fields, token=token)


def _role(name: str) -> str | None:
    code, out = _run(["git", "config", "-f", ROLE_FILE, "--get", f"roles.{name}"])
    return out.strip() if code == 0 and out.strip() else None


def _roles() -> dict[str, str] | None:
    found = {name: _role(name) for name in ("development", "staging", "release")}
    return found if all(found.values()) else None  # type: ignore[return-value]


def _origin() -> str | None:
    """owner/repo of origin, or None when it is not GitHub or is the upstream project."""
    code, out = _run(["git", "remote", "get-url", "origin"])
    found = _ORIGIN.search(out.strip()) if code == 0 else None
    if not found or found.group(1).lower() == UPSTREAM:
        return None
    return found.group(1)


def _vt(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def _tags() -> list[tuple[int, ...]] | None:
    """Release tags (vN.N.N only), sorted by number; None when the listing failed or is empty."""
    code, out = _run(["git", "ls-remote", "--tags", "origin"])
    if code != 0 or not out.strip():
        return None
    found = set()
    for line in out.splitlines():
        ref = line.split("\t")[-1].strip().removeprefix("refs/tags/")
        match = _TAG.fullmatch(ref)  # drops v3.9, archive/... and peeled ^{} lines
        if match:
            found.add(tuple(int(part) for part in match.groups()))
    return sorted(found)


def _context(version: str | None) -> tuple[int | None, dict]:
    """The refusals every call shares, in order: roles, origin, version shape."""
    roles = _roles()
    if roles is None:
        return refuse(
            "no_role",
            "the role file .github/branch-roles.conf is missing or lacks a role; run this "
            "from an IronClaude checkout",
            version=version,
        ), {}
    repo = _origin()
    if repo is None:
        return refuse(
            "origin",
            "origin must be your GitHub fork and not the upstream project; fix the origin remote",
            version=version,
            base=roles["development"],
        ), {}
    if version is not None and not _VERSION.fullmatch(version):
        return refuse(
            "bad_version",
            f"{version!r} is not N.N.N (no leading v); type a version such as 6.2.0",
            base=roles["development"],
        ), {}
    # Fetch only now: origin is proven not to be the upstream project (never fetch from it).
    _run(["git", "fetch", "origin", "--tags", "--quiet"])
    return None, {"roles": roles, "repo": repo, "base": roles["development"]}


def _read(path: str) -> str | None:
    """A file of the working tree, or None."""
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read()
    except OSError:
        return None


def _show(ref: str, path: str) -> str | None:
    code, out = _run(["git", "show", f"{ref}:{path}"])
    return out if code == 0 else None


def _section(text: str | None, name: str) -> list[str] | None:
    """The lines under '## [name]' up to the next '## [' heading, or None."""
    found = None
    for line in (text or "").splitlines():
        if line.startswith("## ["):
            if found is not None:
                break
            if line.startswith(f"## [{name}]"):
                found = []
        elif found is not None:
            found.append(line)
    return found


def _has_version(pyproject: str | None, changelog: str | None, version: str) -> bool:
    found = _PYPROJECT_VERSION.search(pyproject or "")
    return bool(found and found.group(1) == version) or f"## [{version}]" in (
        changelog or ""
    )


def _gh_json(sub: str, repo: str, *extra: str):
    code, out = _run(["gh", "pr", sub, "--repo", repo, *extra])
    if code != 0:
        return None
    try:
        return json.loads(out)
    except ValueError:
        return None


def _find_prep_pr(repo: str, version: str, number: int | None) -> list[dict] | None:
    """The prep PRs of this version (exact title, or the one --pr names); None when gh failed."""
    title = TITLE_PREFIX + version
    fields = ("--json", "number,title,state,mergeCommit,baseRefName")
    if number is not None:
        row = _gh_json("view", repo, str(number), *fields)
        return [row] if isinstance(row, dict) else None
    rows = _gh_json(
        "list", repo, "--state", "all", "--search", f'"{title}" in:title', *fields
    )
    if not isinstance(rows, list):
        return None
    return [row for row in rows if row.get("title") == title]


def _other_open(repo: str, version: str | None) -> list[dict] | None:
    rows = _gh_json(
        "list",
        repo,
        "--state",
        "open",
        "--search",
        f'"{TITLE_PREFIX.strip()}" in:title',
        "--json",
        "number,title",
    )
    if not isinstance(rows, list):
        return None
    own = TITLE_PREFIX + (version or "")
    return [
        row
        for row in rows
        if str(row.get("title", "")).startswith(TITLE_PREFIX)
        and row.get("title") != own
    ]


def _pr_step(ctx: dict, version: str | None, number: int | None) -> int | None:
    """Read the PR before any test of the tree: after the merge the branch is behind
    development, and a tree test first would refuse falsely. An int ends the call."""
    repo, base = ctx["repo"], ctx["base"]
    failed = "GitHub could not be read for the prep PR; run gh auth status, then rerun"
    if version is not None:
        rows = _find_prep_pr(repo, version, number)
        if rows is None:
            return refuse("gh_failed", failed, version=version, base=base)
        # Only a PR merged into the development branch counts as landed prep.
        merged = [
            row
            for row in rows
            if row.get("state") == "MERGED" and row.get("baseRefName") == base
        ]
        if len(merged) > 1:
            return refuse(
                "open_prep_pr",
                f"more than one merged PR has the title for {version}; pass --pr <n> to pin one",
                version=version,
                base=base,
            )
        if merged:
            num = merged[0]["number"]
            return emit(
                "PREP_PR_MERGED",
                f"run check {version} --pr {num} to read the merge commit",
                version=version,
                base=base,
                pr=num,
            )
        opened = [row for row in rows if row.get("state") == "OPEN"]
        if opened:
            num = opened[0]["number"]
            return emit(
                "PREP_PR_OPEN",
                f"merge PR {num} in GitHub (the Merge commit button), then run "
                f"/sc:release-prep {version}",
                version=version,
                base=base,
                pr=num,
            )
    others = _other_open(repo, version)
    if others is None:
        return refuse("gh_failed", failed, version=version, base=base)
    if others:
        return refuse(
            "open_prep_pr",
            f"PR {others[0]['number']} is an open prep PR for another version; merge or "
            "close it first",
            version=version,
            base=base,
        )
    return None


def _dirty(status: str) -> str | None:
    """The first path with changes other than prep work, or None. Allowed: the four fixed
    prep paths, a notes file, and untracked files under .dev/ (the work-files folder).
    Every other tracked change is dirty, and so is every untracked file outside .dev/."""
    for line in status.splitlines():
        untracked = line[:2] == "??"
        for path in (part.strip().strip('"') for part in line[3:].split(" -> ")):
            if path in PREP_PATHS or _NOTES_PATH.fullmatch(path):
                continue
            if untracked and path.startswith(".dev/"):
                continue
            return path
    return None


def _tree_step(ctx: dict, version: str | None) -> tuple[int | None, str | None]:
    """The refusals about the working tree, in design order. Returns (exit code, version
    already in the tree); a code ends the call."""
    roles, base, tags = ctx["roles"], ctx["base"], ctx["tags"]
    dev, rel = f"origin/{base}", f"origin/{roles['release']}"
    fields = {"version": version, "base": base}
    code, head = _run(["git", "rev-parse", "--abbrev-ref", "HEAD"])
    if code == 0 and head.strip() in roles.values():
        return refuse(
            "role_branch",
            f"HEAD is the {head.strip()} branch itself; make a prep branch from {dev} and "
            "run there",
            **fields,
        ), None
    if _run(["git", "merge-base", "--is-ancestor", rel, dev])[0] != 0:
        return refuse(
            "not_merged_back",
            f"the previous release is not merged back: merge {rel} into {dev} first",
            **fields,
        ), None
    pending = _HEADING_VERSION.search(_show(dev, "CHANGELOG.md") or "")
    if pending and _vt(pending.group(1)) not in tags:
        return refuse(
            "release_pending",
            f"release {pending.group(1)} is in the changelog on {dev} but has no tag; "
            f"finish it first (/sc:release-testing, then /sc:release {pending.group(1)}) "
            "or merge a revert PR, then rerun",
            **fields,
        ), None
    code, status = _run(["git", "status", "--porcelain"])
    other = _dirty(status) if code == 0 else None
    if other:
        return refuse(
            "dirty",
            f"{other} has other changes; commit or stash them, then rerun",
            **fields,
        ), None
    if _run(["git", "merge-base", "--is-ancestor", dev, "HEAD"])[0] != 0:
        return refuse(
            "not_from_development",
            f"HEAD does not contain {dev}; make the prep branch from the development tip",
            **fields,
        ), None
    pyproject, changelog = _read("pyproject.toml"), _read("CHANGELOG.md")
    current = _PYPROJECT_VERSION.search(pyproject or "")
    in_tree = None
    if version is not None and (
        _has_version(pyproject, changelog, version)
        or _has_version(
            _show("HEAD", "pyproject.toml"), _show("HEAD", "CHANGELOG.md"), version
        )
    ):
        in_tree = version
    elif version is None and current and tags and _vt(current.group(1)) > tags[-1]:
        in_tree = current.group(1)
    entries = any(line.strip() for line in _section(changelog, "Unreleased") or [])
    if not entries and in_tree is None:
        return refuse(
            "no_entries",
            "[Unreleased] in CHANGELOG.md holds nothing to cut; merge a change first",
            **fields,
        ), None
    return None, in_tree


def _facts(ctx: dict) -> None:
    """Print the facts for a proposal and the three candidates; it picks none."""
    pyproject, changelog = _read("pyproject.toml"), _read("CHANGELOG.md")
    current = _PYPROJECT_VERSION.search(pyproject or "")
    newest = ctx["tags"][-1] if ctx["tags"] else (0, 0, 0)
    heads = [
        line
        for line in _section(changelog, "Unreleased") or []
        if line.startswith("### ")
    ]
    breaking = sum(1 for line in heads if line.lower().startswith("### breaking"))
    new = sum(1 for line in heads if line.lower().startswith("### new"))
    print(f"current version: {current.group(1) if current else 'unknown'}")
    print(f"newest release tag: v{'.'.join(map(str, newest))}")
    print(f"[Unreleased] headings: {breaking} Breaking, {new} New, {len(heads)} in all")
    for line in heads[:20]:
        print(f"  {line}")
    major, minor, patch = newest
    print(
        f"candidates: {major}.{minor}.{patch + 1} (patch), "
        f"{major}.{minor + 1}.0 (minor), {major + 1}.0.0 (major)"
    )


def cmd_propose(args: argparse.Namespace) -> int:
    version = args.version
    if args.pr is not None and version is None:
        print("release_prep.py: --pr needs a version", file=sys.stderr)
        return 2
    code, ctx = _context(version)
    if code is not None:
        return code
    tags = ctx["tags"] = _tags()
    if tags is None:
        return refuse(
            "tag_list_failed",
            "the tag list of origin could not be read (empty or failed); check the network "
            "and the origin remote, then rerun",
            version=version,
            base=ctx["base"],
        )
    if version is not None:
        newest = ".".join(map(str, tags[-1])) if tags else "none"
        if tags and _vt(version) < tags[-1]:
            return refuse(
                "not_above",
                f"{version} is below the newest release tag v{newest}; choose a higher version",
                version=version,
                base=ctx["base"],
            )
        if _vt(version) in tags:
            return refuse(
                "tag_exists",
                f"tag v{version} already exists; start the next release with /sc:release-prep "
                "and no version to get a proposal",
                version=version,
                base=ctx["base"],
            )
    base = ctx["base"]
    code = _pr_step(ctx, version, args.pr)
    if code is not None:
        return code
    code, in_tree = _tree_step(ctx, version)
    if code is not None:
        return code
    if in_tree is not None:
        return emit(
            "PREP_IN_PROGRESS",
            f"continue prep for {in_tree}: finish the page's items, run check {in_tree} "
            f"--base origin/{base}, then stage, commit and open the PR",
            version=in_tree,
            base=base,
        )
    if version is not None:
        return emit(
            "PROPOSED",
            f"start prep for {version}: run the page's prep items in order",
            version=version,
            base=base,
        )
    _facts(ctx)
    return emit(
        "PROPOSED",
        "pick one of the candidate versions above and run /sc:release-prep X.Y.Z",
        base=base,
    )


def _leg_version_format(ctx: dict) -> tuple[bool, str]:
    tags = ctx["tags"]
    if not _VERSION.fullmatch(ctx["version"]):
        return False, "the version is not N.N.N"
    if tags is None:
        return False, "the tag list could not be read"
    # above every tag but its own: a version that is already tagged then fails tag_absent
    # on its own, and not here first
    others = [tag for tag in tags if tag != _vt(ctx["version"])]
    newest = others[-1] if others else (0, 0, 0)
    return (
        _vt(ctx["version"]) > newest,
        f"newest release tag other than v{ctx['version']} is v{'.'.join(map(str, newest))}",
    )


def _leg_version_files(ctx: dict) -> tuple[bool, str]:
    version, get = ctx["version"], ctx["get"]
    pyproject = _PYPROJECT_VERSION.search(get("pyproject.toml") or "")
    init = re.search(
        r'^__version__\s*=\s*"([^"]+)"', get("src/superclaude/__init__.py") or "", re.M
    )
    top = _HEADING_VERSION.search(get("CHANGELOG.md") or "")
    found = [
        pyproject and pyproject.group(1),
        init and init.group(1),
        top and top.group(1),
    ]
    return all(item == version for item in found), (
        f"pyproject.toml {found[0]}, __init__.py {found[1]}, newest changelog section {found[2]}"
    )


def _leg_unreleased_empty(ctx: dict) -> tuple[bool, str]:
    lines = _section(ctx["get"]("CHANGELOG.md"), "Unreleased")
    if lines is None:
        return False, "the [Unreleased] heading is missing"
    held = [line for line in lines if line.strip()]
    return not held, f"{len(held)} line(s) of text under [Unreleased]"


def _leg_section_ok(ctx: dict) -> tuple[bool, str]:
    text, version = ctx["get"]("CHANGELOG.md") or "", ctx["version"]
    count = len(re.findall(rf"^## \[{re.escape(version)}\]", text, re.M))
    held = [line for line in _section(text, version) or [] if line.strip()]
    return count == 1 and bool(held), f"{count} heading(s), {len(held)} line(s) of text"


def _leg_entries_kept(ctx: dict) -> tuple[bool, str]:
    before = _section(ctx["base_text"], "Unreleased")
    if before is None:
        return False, f"[Unreleased] could not be read at {ctx['label']}"
    # A fix PR's base already holds the cut: its release section is the baseline too.
    before = before + (_section(ctx["base_text"], ctx["version"]) or [])
    after = {
        line.strip()
        for line in _section(ctx["get"]("CHANGELOG.md"), ctx["version"]) or []
    }
    lost = [
        line.strip()
        for line in before
        if line.strip() and "docs/releases/" not in line and line.strip() not in after
    ]
    return not lost, f"{len(lost)} entry line(s) of {ctx['label']} lost" + (
        f": {lost[0]}" if lost else ""
    )


def _leg_tag_absent(ctx: dict) -> tuple[bool, str]:
    tags = ctx["tags"]
    if tags is None:
        return False, "the tag list could not be read, so absence is not shown"
    absent = _vt(ctx["version"]) not in tags
    return (
        absent,
        f"tag v{ctx['version']} {'is not' if absent else 'is'} in the list of {len(tags)}",
    )


def _leg_source_tags(ctx: dict) -> tuple[bool, str]:
    tags = ctx["tags"]
    if not tags:
        return False, "no release tag to look for"
    listed = re.search(
        r"SOURCE_TAGS\s*=\s*\(([^)]*)\)",
        ctx["get"]("src/superclaude/cli/install_retired_data.py") or "",
    )
    names = re.findall(r'"([^"]+)"', listed.group(1)) if listed else []
    newest = "v" + ".".join(map(str, tags[-1]))
    return (
        newest in names,
        f"newest tag {newest}, SOURCE_TAGS holds {', '.join(names) or 'nothing'}",
    )


def _leg_notes(ctx: dict) -> tuple[bool, str]:
    path = f"docs/releases/v{ctx['version']}.md"
    text = ctx["get"](path)
    if text is None:
        return False, f"{path} is missing"
    # A bracket that starts with a capital is a template placeholder, unless it is a link.
    token = re.compile(r"X\.Y\.Z|YYYY-MM-DD|\[[A-Z][^\]\n]+\](?![(\[:])")
    hits = [
        f"{no}: {line.strip()}"
        for no, line in enumerate(text.splitlines(), 1)
        if token.search(line)
    ]
    for hit in hits[:10]:
        print(f"  {path}:{hit}")
    return not hits, f"{len(hits)} line(s) of {path} hold a template token"


LEGS = [
    ("version_format", _leg_version_format),
    ("version_files", _leg_version_files),
    ("unreleased_empty", _leg_unreleased_empty),
    ("section_ok", _leg_section_ok),
    ("entries_kept", _leg_entries_kept),
    ("tag_absent", _leg_tag_absent),
    ("source_tags", _leg_source_tags),
    ("notes", _leg_notes),
]


def _merge_commit(ctx: dict, number: int) -> tuple[int | None, str | None]:
    """The merge commit of a merged prep PR, or a refusal code."""
    row = _gh_json(
        "view",
        ctx["repo"],
        str(number),
        "--json",
        "number,state,mergeCommit,baseRefName",
    )
    fields = {"version": ctx["version"], "base": ctx["base"], "pr": number}
    if not isinstance(row, dict):
        return refuse(
            "gh_failed",
            f"PR {number} could not be read; run gh auth status, then rerun",
            **fields,
        ), None
    if row.get("state") == "OPEN":
        return refuse(
            "open_prep_pr",
            f"PR {number} is not merged yet; merge it, then rerun",
            **fields,
        ), None
    commit = (row.get("mergeCommit") or {}).get("oid")
    if row.get("state") != "MERGED" or not commit:
        return refuse(
            "gh_failed", f"PR {number} was closed without a merge", **fields
        ), None
    if row.get("baseRefName") != ctx["base"]:
        return refuse(
            "gh_failed",
            f"PR {number} was merged into {row.get('baseRefName')}, not {ctx['base']}; "
            "prep has not landed on the development branch",
            **fields,
        ), None
    return None, commit


def cmd_check(args: argparse.Namespace) -> int:
    version = args.version
    code, ctx = _context(version)
    if code is not None:
        return code
    ctx.update(
        version=version,
        tags=_tags(),
        commit=None,
        ref=args.base or f"origin/{ctx['base']}",
    )
    ctx["label"] = ctx["ref"]
    ctx["get"] = _read
    if args.pr is not None:
        code, ctx["commit"] = _merge_commit(ctx, args.pr)
        if code is not None:
            return code
        # every leg reads the tree of the merge commit, because review fixes may have landed
        # after the early check; the base is the first parent of that commit
        ctx["get"] = lambda path: _show(ctx["commit"], path)
        ctx["ref"] = f"{ctx['commit']}^1"
        ctx["label"] = (
            "the first parent of the merge commit"  # the sha is shown on a pass only
        )
    ctx["base_text"] = _show(ctx["ref"], "CHANGELOG.md")
    failed = None
    for name, leg in LEGS:
        ok, detail = leg(ctx)
        print(f"CHECK {name} {'pass' if ok else 'fail'} {detail}")
        failed = failed or (None if ok else name)
    fields = {"version": version, "base": ctx["base"], "pr": args.pr}
    if failed and args.pr is not None:
        return emit(
            "CHECK_FAILED",
            "fix on a fresh branch from the development tip, open the fix PR with "
            f"/sc:pr-submit --monitor 3, merge it, then run /sc:release-prep {version} "
            "--pr <the fix PR number>",
            **fields,
            leg=failed,
        )
    if failed:
        return emit(
            "CHECK_FAILED",
            f"repair the {failed} leg and run check again",
            **fields,
            leg=failed,
        )
    if args.pr is not None:
        return emit(
            "PREP_MERGED",
            f"/sc:release-testing --commit {ctx['commit']}",
            **fields,
            commit=ctx["commit"],
        )
    return emit(
        "CHECKED_OK",
        "stage the five prep paths and commit them",
        **fields,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="release_prep.py", description=__doc__.split("\n\n")[0]
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    propose = sub.add_parser(
        "propose", help="where does prep stand; with no version, propose one"
    )
    propose.add_argument("version", nargs="?")
    propose.add_argument(
        "--pr", type=int, help="the prep PR number, when its title is not the fixed one"
    )
    check = sub.add_parser(
        "check", help="run the eight legs on the tree or on a merged prep PR"
    )
    check.add_argument("version")
    where = check.add_mutually_exclusive_group()
    where.add_argument("--base", help="the ref whose [Unreleased] entries must be kept")
    where.add_argument(
        "--pr", type=int, help="the merged prep PR; legs read its merge commit"
    )
    args = parser.parse_args(argv)
    return cmd_propose(args) if args.cmd == "propose" else cmd_check(args)


if __name__ == "__main__":
    sys.exit(main())
