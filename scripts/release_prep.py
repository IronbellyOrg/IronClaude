#!/usr/bin/env python3
"""Read-only checks for /sc:release-prep: where a release prep stands, and whether it is done.

Two subcommands; ``check`` runs nine legs, the last one the scope of the index (or of the
merge commit). Both are read-only: the only write is ``git fetch origin``, no file is
written, gh runs only ``pr list`` and ``pr view`` with ``--repo``, and the one other command is
the retire-data generator with ``--check``, which writes nothing. The branch roles come
from ``.github/branch-roles.conf``, so this script types no branch name. Python 3.10,
standard library only (Python 3.10 has no TOML reader), so version lines are read by pattern;
the one other import is the sibling ``gen_retired_install_data`` (standard library as well).

``propose`` with no version picks one version by the rule of the release page and prints the
part raised and why: it reads the ``###`` headings under ``[Unreleased]`` at the development
tip, and the command, skill and agent names at the newest release tag and at that tip. The
names are read by the generator's own readers with ``git ls-tree`` (reads only, outside
``_run``). A heading under ``[Unreleased]`` that does not start with one of ``LABELS`` followed
by a colon is named, and no version is picked while one exists; ``check`` fails the same way.

Usage:
  uv run --no-project python scripts/release_prep.py propose [X.Y.Z] [--pr N]
  uv run --no-project python scripts/release_prep.py check X.Y.Z [--base REF [--docs] | --pr N]
  uv run --no-project python scripts/release_prep.py check [X.Y.Z] --at <commit> [--skip-tag]

Every call ends with one line, the only line a caller reads:
``RELEASE_PREP <WORD> [version=X.Y.Z] [base=<branch>] [pr=<n>] [commit=<40hex>]
[state=committed|synced] [token=<t>|leg=<l>] next: <text>``. Exit 0 for PROPOSED,
PREP_IN_PROGRESS, PREP_PR_OPEN, PREP_PR_MERGED, CHECKED_OK and PREP_MERGED; exit 1 for REFUSED
and CHECK_FAILED; exit 2 for a usage error.

``state=committed`` means HEAD holds the prep and the docs commit (title ``docs(release): sync
the docs of X.Y.Z``) does not exist yet; ``propose`` then prints a ``protect:`` line above its
last line, the paths and folders the docs update must leave as they are. ``state=synced`` means
the docs commit exists. With a version typed, the leftovers of an interrupted docs update
outside the protected folders are not dirty until the docs commit exists.

``check --at <commit>`` reads the files of that commit with ``git show`` and runs the seven legs
that need no base (not ``entries_kept`` and not ``scope``); with no version typed it reads it from
``pyproject.toml`` at the commit. ``--skip-tag`` also leaves out ``tag_absent``, for the callers
that must not refuse on a tag (the release script's merge and tag steps).

``check --docs`` is the check before the docs commit (it cannot be used with ``--pr``). It reads
the carried changelog lines at the branch point of HEAD, never at the moving development tip,
and its scope leg accepts staged task files and staged paths outside the protected folders; a
staged prep path or a staged path in a protected folder fails. After the merge, ``check --pr``
also accepts the paths that a commit of the pull request changed, the docs commit or a review
fix (the pull request's own commits are read between the two parents of the merge commit),
unless they are in a protected folder.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys

import gen_retired_install_data as gen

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
    "rev-list",
    "log",
    "status",
    "diff",
    "config",
    "remote",
)
GH_READS = (("pr", "list"), ("pr", "view"))
# The retire-data generator, run only with --check (it then writes no file); see _generator_form.
GENERATOR = "scripts/gen_retired_install_data.py"
# The two rules of branch_roles.py (BRANCH_NAME without its anchors, and _GIT_REJECTS) for a role
# name, copied because this script runs with no project environment and cannot import
# superclaude. tests/release_prep/test_parity.py keeps both copies in step.
_PLAIN_NAME = re.compile(r"[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}")
_GIT_REJECTS = re.compile(r"\.\.|//|[./]$|/\.|\.lock(?:/|$)")
_COMMIT = re.compile(r"[0-9a-f]{40}")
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
# The docs update of a release is committed apart, with this title (and the version after it).
DOCS_TITLE_PREFIX = "docs(release): sync the docs of "
# Folders the docs update must not change: product code, tests, CI, the plugin mirror, scripts, the
# shared install runner and the release-test step files, and the work-files folder.
PROTECTED_DIRS = (
    "src/",
    "tests/",
    ".github/",
    "plugins/",
    "scripts/",
    "docs/testing/release/",
    ".dev/",
)
# The five labels a heading under [Unreleased] starts with, and the number of headings that are
# not Fixed which make a release large enough to raise the first number on its own.
LABELS = ("Breaking", "New", "Changed", "Removed", "Fixed")
LARGE = 20
_LABELLED = re.compile(r"### (?:" + "|".join(LABELS) + r"):")
_PYPROJECT_VERSION = re.compile(r'^version\s*=\s*"([^"]+)"', re.M)
_HEADING_VERSION = re.compile(r"^## \[([0-9]+\.[0-9]+\.[0-9]+)\]", re.M)
_HEADING = re.compile(r"## \[([^\]]+)\]")
# shortcut: month and day are range-checked, not the length of the month (2026-02-30 passes);
# the script imports no date module, upgrade if a bad day of a short month ever slips by.
_DATE = r"[0-9]{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12][0-9]|3[01])"
_HEADING_DATE = re.compile(rf"## \[[^\]]+\] - ({_DATE})")
# A template placeholder in a notes page: X.Y.Z, YYYY-MM-DD, or a bracket that is not a link
# or a reference label: one that starts with a capital, or a lowercase one of two or more
# characters that does not follow a word character or a closing bracket (so a subscript
# like table[key], a checkbox [x] and a label [text][ref] pass).
_NOTES_TOKEN = re.compile(
    r"X\.Y\.Z|YYYY-MM-DD"
    r"|\[[A-Z][^\]\n]+\](?![(\[:])"
    r"|(?<![\w\]])\[[a-z][^\]\n]+\](?![(\[:])"
)


def _generator_form(argv: list[str]) -> bool:
    """Exactly: this interpreter, the generator, --check, one or more --tag vN.N.N, and
    optionally --ref <40 hex> last. --check makes the generator read only."""
    if argv[:3] != [sys.executable, GENERATOR, "--check"]:
        return False
    rest = argv[3:]
    if len(rest) > 2 and rest[-2] == "--ref":
        if not _COMMIT.fullmatch(rest[-1]):
            return False
        rest = rest[:-2]
    return (
        len(rest) >= 2
        and len(rest) % 2 == 0
        and all(
            rest[i] == "--tag" and _TAG.fullmatch(rest[i + 1])
            for i in range(0, len(rest), 2)
        )
    )


def _allowed(argv: list[str]) -> bool:
    if argv[0] == sys.executable:  # the one command that is neither git nor gh
        return _generator_form(argv)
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
    """The one place that runs git, gh or the generator (--check only). Tests replace it."""
    if not _allowed(argv):
        raise ValueError(f"not a read: {' '.join(argv[:3])}")
    # A name with a byte that is not UTF-8 (git -z prints names raw) must not crash a check:
    # the byte becomes U+FFFD, and the folder prefix of the name still reads as it is.
    done = subprocess.run(
        argv,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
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


def _bad_role(roles: dict[str, str]) -> str | None:
    """The first role whose name is not a plain branch name, or None."""
    for name, value in roles.items():
        if not _PLAIN_NAME.fullmatch(value) or _GIT_REJECTS.search(value):
            return name
    return None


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
    """Release tags (vN.N.N only), sorted by number; None when the listing failed or holds
    no release tag (an archive-only list is not a first release)."""
    code, out = _run(["git", "ls-remote", "--tags", "origin"])
    if code != 0 or not out.strip():
        return None
    found = set()
    for line in out.splitlines():
        ref = line.split("\t")[-1].strip().removeprefix("refs/tags/")
        match = _TAG.fullmatch(ref)  # drops v3.9, archive/... and peeled ^{} lines
        if match:
            found.add(tuple(int(part) for part in match.groups()))
    return sorted(found) or None


def _pending(dev: str, tags: list[tuple[int, ...]]) -> str | None:
    """The newest changelog version of the development ref when it has no release tag."""
    found = _HEADING_VERSION.search(_show(dev, "CHANGELOG.md") or "")
    return found.group(1) if found and _vt(found.group(1)) not in tags else None


def _git_failed(read: str, version: str | None, base: str) -> int:
    """An unknown state is a stop: a failed read must never pass as a clean one."""
    return refuse(
        "git_failed",
        f"{read} failed, so the state is unknown; check the repository and the network, "
        "then rerun",
        version=version,
        base=base,
    )


def _ancestor(older: str, newer: str) -> bool | None:
    """True or False from the ancestry read (exit 0 or 1); None when the read itself failed."""
    code = _run(["git", "merge-base", "--is-ancestor", older, newer])[0]
    return {0: True, 1: False}.get(code)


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
    bad = _bad_role(roles)
    if bad:
        return refuse(
            "no_role",
            f"roles.{bad} in {ROLE_FILE} is not a plain branch name; fix that role, then rerun",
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
    if _run(["git", "fetch", "origin", "--tags", "--quiet"])[0] != 0:
        return _git_failed("git fetch origin", version, roles["development"]), {}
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


def _sections(text: str | None) -> dict[str, list[str]]:
    """Every '## [x]' block in order: x -> its heading line, then its non-blank lines stripped."""
    found: dict[str, list[str]] = {}
    key = None
    for line in (text or "").splitlines():
        if line.startswith("## ["):
            match = _HEADING.match(line)
            key = match.group(1) if match else line
            found.setdefault(key, [line.rstrip()])
        elif key is not None and line.strip():
            found[key].append(line.strip())
    return found


def _heads(text: str | None, name: str) -> list[str]:
    """The ``###`` headings under '## [name]'."""
    return [line for line in _section(text, name) or [] if line.startswith("### ")]


def _unlabelled(heads: list[str]) -> list[str]:
    return [line for line in heads if not _LABELLED.match(line)]


def _shipped(ref: str) -> tuple[set[str], set[str], set[str]]:
    """The command, skill and agent names at a ref, from the generator's own readers."""
    return (
        gen._shipped_files(gen.REPO, gen.COMMANDS_DIR, gen.COMMAND_EXCLUDE, ref),
        gen._shipped_skills(gen.REPO, ref),
        gen._shipped_files(gen.REPO, gen.AGENTS_DIR, gen.AGENT_EXCLUDE, ref),
    )


def _names(label: str, names: set[str]) -> str:
    more = f" and {len(names) - 5} more" if len(names) > 5 else ""
    return f"{label} {', '.join(sorted(names)[:5])}{more}"


def _pick(
    newest: tuple[int, ...],
    then: tuple[set[str], set[str], set[str]],
    now: tuple[set[str], set[str], set[str]],
    heads: list[str],
) -> tuple[str, str, str]:
    """(version, part, reasons) by the rule of the release page. X: a command or a skill users
    type is gone (a skill folder whose name does not end in -protocol), a Breaking heading, or
    LARGE headings that are not Fixed. Y: anything else added or removed, or any heading that is
    not Fixed. Z: nothing else. Numbers are integers, so 6.9.0 is followed by 6.10.0."""
    cmd_gone, skill_gone, agent_gone = (a - b for a, b in zip(then, now))
    cmd_new, skill_new, agent_new = (b - a for a, b in zip(then, now))
    typed = {name for name in skill_gone if not name.endswith("-protocol")}
    counted = sum(1 for line in heads if not line.startswith("### Fixed"))
    breaking = sum(1 for line in heads if line.startswith("### Breaking:"))
    # Each row is (what raises the part, its reason). The last Y row has no text: any heading that
    # is not Fixed raises Y, and the count is printed with every reason below.
    checks = {
        "X": [
            (cmd_gone, _names("removed commands", cmd_gone)),
            (typed, _names("removed skills", typed)),
            (breaking, f"{breaking} Breaking heading(s)"),
            (counted >= LARGE, "a large release"),
        ],
        "Y": [
            (cmd_new, _names("added commands", cmd_new)),
            (skill_new, _names("added skills", skill_new)),
            (agent_new, _names("added agents", agent_new)),
            (agent_gone, _names("removed agents", agent_gone)),
            (skill_gone - typed, _names("removed protocol skills", skill_gone - typed)),
            (counted, ""),
        ],
    }
    part = next((key for key in ("X", "Y") if any(hit for hit, _ in checks[key])), "Z")
    why = [text for hit, text in checks.get(part, []) if hit and text] or [
        "no command, skill or agent added or removed"
    ]
    a, b, c = newest
    version = {"X": (a + 1, 0, 0), "Y": (a, b + 1, 0), "Z": (a, b, c + 1)}[part]
    why.append(f"{counted} headings that are not Fixed, {LARGE} make X")
    return ".".join(map(str, version)), part, "; ".join(why)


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
                f"PR {num} is merged and prep has nothing left to run for {version}; "
                "release testing checks its merge commit",
                version=version,
                base=base,
                pr=num,
            )
        # An open prep PR counts only into the development branch; the row --pr names
        # must be into it whatever its state.
        wrong = [
            row
            for row in rows
            if row.get("baseRefName") != base
            and (number is not None or row.get("state") == "OPEN")
        ]
        if wrong:
            return refuse(
                "open_prep_pr",
                f"PR {wrong[0]['number']} has base {wrong[0].get('baseRefName')} but prep "
                f"must go into {base}; close it and open the prep PR into {base}",
                version=version,
                base=base,
            )
        opened = [row for row in rows if row.get("state") == "OPEN"]
        if opened:
            num = opened[0]["number"]
            return emit(
                "PREP_PR_OPEN",
                f"merge PR {num} in GitHub (the Merge commit button); prep ends here and "
                "nothing is run again after the merge",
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


def _notes_path(version: str | None) -> str | None:
    """The one notes page of the requested version; with no version typed there is none."""
    return f"docs/releases/v{version}.md" if version else None


def _status_paths(status: str):
    """(untracked, path) for every path of a status listing; a rename gives both paths."""
    for line in status.splitlines():
        for path in (part.strip().strip('"') for part in line[3:].split(" -> ")):
            yield line[:2] == "??", path


def _nul_paths(listing: str) -> list[str]:
    """The paths of a ``-z`` listing: git does not quote or escape them, so a name with a
    non-ASCII character reaches the protected-folder test as it is."""
    return [path for path in listing.split("\0") if path]


def _docs_ok(path: str) -> bool:
    """True when the docs update may change the path: it is in none of the protected folders."""
    return not path.startswith(PROTECTED_DIRS)


def _dirty(status: str, version: str | None = None, resume: bool = False) -> str | None:
    """The first path with changes other than prep work, or None. Allowed: the four fixed
    prep paths, the notes page of the requested version, any path under .dev/tasks/ in any
    state (task packages are always staged), and untracked files under .dev/ (the
    work-files folder). With ``resume`` (HEAD holds the prep and the docs commit does not
    exist yet, so a docs update was interrupted) a path outside the protected folders passes
    too. Every other tracked change is dirty, and so is every untracked file outside .dev/."""
    for untracked, path in _status_paths(status):
        if path in PREP_PATHS or path == _notes_path(version):
            continue
        if (
            path == ".dev"
            or path.startswith(".dev/tasks/")
            or (untracked and path.startswith(".dev/"))
        ):
            continue
        if resume and _docs_ok(path):
            continue
        return path
    return None


def _head_holds_prep(version: str) -> bool:
    """True when HEAD holds the prep: the version in pyproject.toml, its changelog heading
    and its notes page."""
    pyproject = _PYPROJECT_VERSION.search(_show("HEAD", "pyproject.toml") or "")
    return bool(
        pyproject
        and pyproject.group(1) == version
        and f"## [{version}]" in (_show("HEAD", "CHANGELOG.md") or "")
        and _show("HEAD", _notes_path(version)) is not None
    )


def _committed(status: str, version: str) -> bool:
    """True when HEAD already holds the prep and no status line touches a prep path."""
    prep = {*PREP_PATHS, _notes_path(version)}
    if any(path in prep for _, path in _status_paths(status)):
        return False
    return _head_holds_prep(version)


def _docs_commit(base: str, version: str) -> bool | None:
    """True when a first-parent commit between the development ref and HEAD has the title of
    the docs commit of this version; None when the read failed. Only the commits not on the
    development tip count, so a docs commit of a dropped candidate can not make it true."""
    code, out = _run(
        ["git", "log", "--first-parent", "--format=%s", f"origin/{base}..HEAD"]
    )
    if code != 0:
        return None
    return DOCS_TITLE_PREFIX + version in (line.strip() for line in out.splitlines())


def _changelog_moved(dev: str) -> bool | None:
    """True when the development ref changed CHANGELOG.md since the branch point of HEAD (a
    new line would then sit under [Unreleased] after the merge); None when a read failed."""
    code, point = _run(["git", "merge-base", dev, "HEAD"])
    if code != 0 or not point.strip():
        return None
    code, out = _run(
        ["git", "diff", "--name-only", point.strip(), dev, "--", "CHANGELOG.md"]
    )
    if code != 0:
        return None
    return "CHANGELOG.md" in out.split()


def _tree_step(ctx: dict, version: str | None) -> tuple[int | None, str | None]:
    """The refusals about the working tree, in design order. Returns (exit code, version
    already in the tree); a code ends the call."""
    roles, base, tags = ctx["roles"], ctx["base"], ctx["tags"]
    dev, rel = f"origin/{base}", f"origin/{roles['release']}"
    fields = {"version": version, "base": base}
    code, head = _run(["git", "rev-parse", "--abbrev-ref", "HEAD"])
    if code != 0:
        return _git_failed("git rev-parse", version, base), None
    if head.strip() in roles.values():
        return refuse(
            "role_branch",
            f"HEAD is the {head.strip()} branch itself; make a prep branch from {dev} and "
            "run there",
            **fields,
        ), None
    merged_back = _ancestor(rel, dev)
    if merged_back is None:
        return _git_failed("the ancestry read", version, base), None
    if not merged_back:
        return refuse(
            "not_merged_back",
            f"the previous release is not merged back: merge {rel} into {dev} first",
            **fields,
        ), None
    pending = _pending(dev, tags)
    if pending:
        return refuse(
            "release_pending",
            f"release {pending} is in the changelog on {dev} but has no tag; run "
            f"/sc:release-prep {pending} (it prints the merge commit for "
            "/sc:release-testing --commit <sha>), or finish that release by other means "
            f"(/sc:release-testing, then /sc:release {pending}) or merge a revert PR, "
            "then rerun",
            **fields,
        ), None
    code, status = _run(["git", "status", "--porcelain"])
    if code != 0:
        return _git_failed("git status", version, base), None
    # Read once, before the dirty rule: whether HEAD holds the prep of the typed version and
    # whether its docs commit exists. A resume (prep held, no docs commit yet) lets the
    # leftovers of an interrupted docs update pass.
    holds = version is not None and _head_holds_prep(version)
    docs = _docs_commit(base, version) if holds else False
    if docs is None:
        return _git_failed("git log", version, base), None
    other = _dirty(status, version, resume=holds and not docs)
    if other:
        return refuse(
            "dirty",
            f"{other} has other changes; commit or stash them, then rerun",
            **fields,
        ), None
    from_dev = _ancestor(dev, "HEAD")
    if from_dev is None:
        return _git_failed("the ancestry read", version, base), None
    if not from_dev:
        if not holds:
            return refuse(
                "not_from_development",
                f"HEAD does not contain {dev}; make the prep branch from the development tip",
                **fields,
            ), None
        # HEAD holds the prep: development moving on is harmless unless it changed the
        # changelog, because a new line would then sit under [Unreleased] after the merge. Such
        # a line fails unreleased_empty, and entries_kept (read at the new branch point) owes it
        # in the release section, so the recovery moves it there.
        moved = _changelog_moved(dev)
        if moved is None:
            return _git_failed("the branch point read", version, base), None
        if moved:
            return refuse(
                "not_from_development",
                f"{dev} changed CHANGELOG.md after this branch was made; merge {dev} into "
                "the prep branch by hand (never a rebase), fix the changelog conflict so "
                f"the new lines are in the [{version}] section, not under [Unreleased], "
                "then run prep again",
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
    ctx["committed"] = in_tree is not None and _committed(status, in_tree)
    if ctx["committed"] and version is None:
        docs = _docs_commit(base, in_tree)  # a proposal run reads it only now
        if docs is None:
            return _git_failed("git log", version, base), None
    ctx["synced"] = bool(ctx["committed"] and docs)
    return None, in_tree


def _proposal(ctx: dict) -> int:
    """Pick the version by the rule and print it with its reasons, or refuse: a failed read is
    a stop, an empty [Unreleased] at the tip has nothing to release, and no version is picked
    while a heading under it has no label."""
    base, newest = ctx["base"], ctx["tags"][-1]
    dev, tag = f"origin/{base}", "v" + ".".join(map(str, newest))
    text = _show(dev, "CHANGELOG.md")
    if text is None:
        return _git_failed(f"the changelog read at {dev}", None, base)
    if not any(line.strip() for line in _section(text, "Unreleased") or []):
        return refuse(
            "no_entries",
            f"[Unreleased] in CHANGELOG.md at {dev} holds nothing to cut; merge a change first",
            base=base,
        )
    heads = _heads(text, "Unreleased")
    bad = _unlabelled(heads)
    for line in bad:
        print(f"  {line}")
    if bad:
        return refuse(
            "unlabelled_heading",
            f"{len(bad)} heading(s) under [Unreleased] at {dev} do not start with "
            f"{', '.join(f'{label}:' for label in LABELS)}; label them in a change to "
            "that branch, then rerun",
            base=base,
        )
    try:
        then, now = _shipped(tag), _shipped(dev)
    except subprocess.CalledProcessError:
        return _git_failed(
            f"the read of the shipped names at {tag} and {dev}", None, base
        )
    version, part, why = _pick(newest, then, now, heads)
    print(f"proposed {version} (part {part}): {why}")
    return emit(
        "PROPOSED",
        f"run /sc:release-prep {version} to start prep with it",
        version=version,
        base=base,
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
            "the tag list of origin could not be read (failed, empty, or holding no vN.N.N "
            "release tag); check the network and the origin remote, then rerun",
            version=version,
            base=ctx["base"],
        )
    if version is not None:
        newest = ".".join(map(str, tags[-1]))
        if _vt(version) < tags[-1]:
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
    # With no version typed, a changelog heading of the development branch that has no tag
    # is the version to look up: after the merge the owner may stand on that branch, and the
    # tree refusals (role_branch first) must not hide the merged prep PR.
    lookup = version or _pending(f"origin/{base}", tags)
    code = _pr_step(ctx, lookup, args.pr)
    if code is not None:
        return code
    code, in_tree = _tree_step(ctx, version)
    if code is not None:
        return code
    if in_tree is not None:
        state, text = (
            None,
            f"run check {in_tree} --base origin/{base} when the page's items are done",
        )
        if ctx["committed"]:
            state = "synced" if ctx["synced"] else "committed"
            text = (
                "the pull request comes next"
                if ctx["synced"]
                else "the docs update comes next"
            )
        if state == "committed":
            # The paths the docs update must leave as they are: the five prep paths, then the
            # folders of product code, tests, CI, mirror, scripts, release-test steps and work files.
            print(
                "protect: "
                + ",".join((*PREP_PATHS, _notes_path(in_tree), *PROTECTED_DIRS))
            )
        return emit(
            "PREP_IN_PROGRESS",
            text,
            version=in_tree,
            base=base,
            state=state,
        )
    if version is not None:
        return emit(
            "PROPOSED",
            f"start prep for {version}: run the page's prep items in order",
            version=version,
            base=base,
        )
    return _proposal(ctx)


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
    detail = f"{count} heading(s), {len(held)} line(s) of text"
    if count != 1 or not held:
        return False, detail
    # The heading is "## [X.Y.Z] - YYYY-MM-DD", and the date is not earlier than the date of
    # the next older section (ISO dates compare as text).
    sections = _sections(text)
    heading = sections[version][0]
    dated = _HEADING_DATE.fullmatch(heading)
    if not dated:
        return (
            False,
            detail + f"; the heading '{heading}' has no valid date (YYYY-MM-DD)",
        )
    names = list(sections)
    below = names[names.index(version) + 1 :]
    # an older heading without a date ends the comparison; it is not this prep's to judge
    before = _HEADING_DATE.fullmatch(sections[below[0]][0]) if below else None
    if before and dated.group(1) < before.group(1):
        return False, (
            detail + f"; dated {dated.group(1)}, earlier than [{below[0]}] dated "
            f"{before.group(1)}"
        )
    return True, detail + f"; dated {dated.group(1)}"


def _leg_entries_kept(ctx: dict) -> tuple[bool, str]:
    if ctx["point_failed"]:
        return False, "the branch point could not be read"
    before = _section(ctx["base_text"], "Unreleased")
    if before is None:
        return False, f"[Unreleased] could not be read at {ctx['label']}"
    bad = _unlabelled(_heads(ctx["base_text"], "Unreleased"))
    # A fix PR's base already holds the cut: its release section is the baseline too.
    before = before + (_section(ctx["base_text"], ctx["version"]) or [])
    text = ctx["get"]("CHANGELOG.md")
    # Counted, not a set: a line that appeared twice must still appear twice.
    owed: dict[str, int] = {}
    for line in before:
        line = line.strip()
        if line and "docs/releases/" not in line:
            owed[line] = owed.get(line, 0) + 1
    for line in _section(text, ctx["version"]) or []:
        if line.strip() in owed:
            owed[line.strip()] -= 1
    lost = [line for line, count in owed.items() for _ in range(max(count, 0))]
    detail = f"{len(lost)} entry line(s) of {ctx['label']} lost" + (
        f": {lost[0]}" if lost else ""
    )
    # Every older release section of the base is still there, line for line.
    old, new = _sections(ctx["base_text"]), _sections(text)
    older = [name for name in old if name not in ("Unreleased", ctx["version"])]
    broken = [
        f"older section [{name}] is "
        + ("missing" if name not in new else "changed (heading or lines)")
        for name in older
        if new.get(name) != old[name]
    ]
    if broken:
        detail += (
            "; " + broken[0] + (f" (and {len(broken) - 1} more)" if broken[1:] else "")
        )
    else:
        detail += f"; {len(older)} older section(s) kept unchanged"
    if bad:
        detail += "; unlabelled heading(s) under [Unreleased]: " + " | ".join(bad)
    return not lost and not broken and not bad, detail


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
    held = f"newest tag {newest}, SOURCE_TAGS holds {', '.join(names) or 'nothing'}"
    repair = (
        "; run scripts/gen_retired_install_data.py with --tag for the previous release tag "
        "and every older tag you still retire from, never edit the tuple or a hash by hand"
    )
    if newest not in names:
        return False, held + repair
    if not all(_TAG.fullmatch(name) for name in names):
        return False, held + "; a listed name is not a release tag" + repair
    # The whole file, not only the newest name: the generator's own comparison of the names
    # and hashes it would write. On the merge commit it reads that commit through git.
    command = [sys.executable, GENERATOR, "--check"]
    for name in names:
        command += ["--tag", name]
    if ctx["commit"]:
        command += ["--ref", ctx["commit"]]
    code = _run(command)[0]
    if code == 0:
        return True, held + "; the generator finds the file up to date"
    if code == 1:
        return False, held + "; the generated data is out of date" + repair
    return (
        False,
        held + f"; the generator could not run (exit {code}), so the data is not shown",
    )


def _leg_notes(ctx: dict) -> tuple[bool, str]:
    path = f"docs/releases/v{ctx['version']}.md"
    text = ctx["get"](path)
    if text is None:
        return False, f"{path} is missing"
    hits = [
        f"{no}: {line.strip()}"
        for no, line in enumerate(text.splitlines(), 1)
        if _NOTES_TOKEN.search(line)
    ]
    for hit in hits[:10]:
        print(f"  {path}:{hit}")
    return not hits, f"{len(hits)} line(s) of {path} hold a template token"


def _leg_scope(ctx: dict) -> tuple[bool, str]:
    """Every path in the index (or changed by the merge commit) is a prep path, the notes
    page of this version, or a task file (task packages are always staged).

    With ``--docs`` the index holds the docs commit, not the prep: a task file or a path
    outside the protected folders passes; a prep path fails (the docs commit must not change
    it) and so does a path in a protected folder. After the merge (``--pr``) a path that a
    commit of the pull request changed (the docs commit or a review fix) also passes, unless it
    is in a protected folder; a path no commit of the pull request changed fails as before."""
    paths, where = ctx["paths"], ctx["where"]
    if paths is None:
        return False, f"the paths {where} could not be read, so the scope is not shown"
    changed = ctx["pr_paths"]
    if changed is None:
        return (
            False,
            "the commits of the pull request could not be read, so the scope is not shown",
        )
    notes = _notes_path(ctx["version"])
    tasks = [path for path in paths if path == ".dev" or path.startswith(".dev/tasks/")]
    docs = []
    for path in paths:
        if path in tasks:
            continue
        prep = path in PREP_PATHS or path == notes
        if ctx["docs"]:
            if prep:
                return (
                    False,
                    f"{path} is {where} but the docs commit must not change it",
                )
            if not _docs_ok(path):
                return (
                    False,
                    f"{path} is {where} in a protected folder; the docs update must not "
                    "change it",
                )
            docs.append(path)
        elif prep:
            continue
        elif path in changed and _docs_ok(path):
            docs.append(path)
        elif path in changed:
            return (
                False,
                f"{path} is {where} and a commit of the pull request changed it, but it is "
                "in a protected folder",
            )
        else:
            return False, f"{path} is {where} but is not a prep path"
    if ctx["docs"]:
        detail = f"{len(docs)} docs path(s) {where}"
    else:
        detail = f"{len(paths) - len(tasks) - len(docs)} prep path(s) {where}"
        if docs:
            detail += f"; {len(docs)} docs path(s) {where}"
    if tasks and ctx["pr"] is None:
        commit = "docs" if ctx["docs"] else "prep"
        detail += f"; {len(tasks)} task path(s) are staged and must stay out of the {commit} commit"
    elif tasks:
        detail += f"; {len(tasks)} task path(s) also {where}"
    return True, detail


LEGS = [
    ("version_format", _leg_version_format),
    ("version_files", _leg_version_files),
    ("unreleased_empty", _leg_unreleased_empty),
    ("section_ok", _leg_section_ok),
    ("entries_kept", _leg_entries_kept),
    ("tag_absent", _leg_tag_absent),
    ("source_tags", _leg_source_tags),
    ("notes", _leg_notes),
    ("scope", _leg_scope),
]


def _pr_paths(commit: str) -> set[str] | None:
    """The paths the commits of a merged pull request changed (the empty set when it has
    none); None when a read failed. The pull request's own commits are the ones the merge
    brought in: the second parent, minus the first parent's history. A review fix is one of
    them, so a doc it edits counts like a doc the docs commit wrote."""
    code, listed = _run(
        ["git", "log", "--no-merges", "--format=%H%x09%s", f"{commit}^1..{commit}^2"]
    )
    if code != 0:
        return None
    found: set[str] = set()
    for line in listed.splitlines():
        sha, _, _subject = line.partition("\t")
        if not sha:
            continue
        code, names = _run(
            ["git", "diff", "--name-only", "-z", "--no-renames", f"{sha}^", sha]
        )
        if code != 0:
            return None
        found.update(_nul_paths(names))
    return found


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
    # A merge commit has two parents; a squash or a rebase merge has one, and the checks
    # below read the first parent as the base.
    code, parents = _run(["git", "rev-list", "--parents", "-n", "1", commit])
    if code != 0:
        return _git_failed("git rev-list", ctx["version"], ctx["base"]), None
    if len(parents.split()) != 3:
        return refuse(
            "gh_failed",
            f"PR {number} was not merged with a merge commit (it has one parent: a squash "
            "or rebase merge); the prep PR must be merged with the Merge commit button",
            **fields,
        ), None
    return None, commit


def _run_legs(ctx: dict, skip: tuple[str, ...] = ()) -> str | None:
    """Print one CHECK line per leg not in ``skip``; return the first failing leg, or None."""
    failed = None
    for name, leg in LEGS:
        if name in skip:
            continue
        ok, detail = leg(ctx)
        print(f"CHECK {name} {'pass' if ok else 'fail'} {detail}")
        failed = failed or (None if ok else name)
    return failed


def _check_commit(args: argparse.Namespace, ctx: dict) -> int:
    """check --at: the files of one commit through ``git show`` (the swap --pr makes), and the
    seven legs that need no base."""
    ctx["commit"] = args.at
    ctx["get"] = lambda path: _show(args.at, path)
    found = _PYPROJECT_VERSION.search(ctx["get"]("pyproject.toml") or "")
    version = args.version or (found.group(1) if found else None)
    fields = {"base": ctx["base"], "commit": args.at}
    if not version or not _VERSION.fullmatch(version):
        return emit(
            "CHECK_FAILED",
            "pyproject.toml has no N.N.N version at the commit; fix it, then run check again",
            **fields,
            leg="version_files",
        )
    ctx["version"] = version
    skip = ("entries_kept", "scope") + (("tag_absent",) if args.skip_tag else ())
    failed = _run_legs(ctx, skip)
    fields = {"version": version, **fields}
    if failed:
        return emit(
            "CHECK_FAILED",
            f"repair the {failed} leg and run check again",
            **fields,
            leg=failed,
        )
    return emit(
        "CHECKED_OK", "every leg that needs no base passed on the commit", **fields
    )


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
        docs=args.docs,
        pr_paths=set(),
        point_failed=False,
    )
    ctx["label"] = ctx["ref"]
    ctx["get"] = _read
    if args.at:
        return _check_commit(args, ctx)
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
        ctx["pr_paths"] = _pr_paths(ctx["commit"])
    if args.docs:
        # The docs update runs after the prep commit, while development may move on: the
        # carried lines are read at the branch point, never at the moving tip.
        code, point = _run(["git", "merge-base", f"origin/{ctx['base']}", "HEAD"])
        ctx["point_failed"] = code != 0 or not point.strip()
        ctx["label"] = "the branch point"
        ctx["ref"] = point.strip()
    ctx["base_text"] = (
        None if ctx["point_failed"] else _show(ctx["ref"], "CHANGELOG.md")
    )
    # The scope leg: the index before the commit, the paths the merge changed after it.
    if args.pr is not None:
        diff = [
            "git",
            "diff",
            "--name-only",
            "-z",
            "--no-renames",
            ctx["ref"],
            ctx["commit"],
        ]
        ctx["where"] = "changed by the merge"
    else:
        diff = ["git", "diff", "--cached", "--name-only", "-z", "--no-renames"]
        ctx["where"] = "staged"
    code, listed = _run(diff)
    ctx["paths"] = (
        _nul_paths(listed) if code == 0 else None
    )  # empty list: nothing changed
    ctx["pr"] = args.pr
    failed = _run_legs(ctx)
    fields = {"version": version, "base": ctx["base"], "pr": args.pr}
    if failed in ("tag_absent", "version_format") and args.pr is not None:
        # A fix PR can not change a tag: the version is released, or a newer release exists.
        if ctx["tags"] is None:
            text = (
                "the tag list of origin could not be read, so the tag legs are not shown; "
                "check the network and the origin remote, then run check again"
            )
        else:
            text = (
                f"{version} is already released or is not above the newest release tag, so "
                "no fix PR can help; start the next release with /sc:release-prep and no "
                "version"
            )
        return emit("CHECK_FAILED", text, **fields, leg=failed)
    if failed and args.pr is not None:
        return emit(
            "CHECK_FAILED",
            "fix on a fresh branch from the development tip, open the fix PR with "
            "/sc:pr-submit --monitor 3 and merge it; release testing checks the merged "
            "result again when run with --commit set to the merge commit of the fix PR",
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
            f"the merge commit {ctx['commit']} is the commit to test",
            **fields,
            commit=ctx["commit"],
        )
    return emit(
        "CHECKED_OK",
        "every leg passed; the page says what comes next",
        **fields,
    )


def _commit_arg(text: str) -> str:
    if not _COMMIT.fullmatch(text):
        raise argparse.ArgumentTypeError("needs a 40 character lowercase commit sha")
    return text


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
        "check",
        help="run the nine legs on the tree or on a merged prep PR, or seven on one commit",
    )
    check.add_argument("version", nargs="?", help="needed unless --at reads it")
    where = check.add_mutually_exclusive_group()
    where.add_argument("--base", help="the ref whose [Unreleased] entries must be kept")
    where.add_argument(
        "--pr", type=int, help="the merged prep PR; legs read its merge commit"
    )
    where.add_argument(
        "--at",
        type=_commit_arg,
        help="a 40 character commit; its files are read, and the two legs that need a base are left out",
    )
    check.add_argument(
        "--skip-tag",
        action="store_true",
        help="with --at, leave out the tag_absent leg",
    )
    check.add_argument(
        "--docs",
        action="store_true",
        help="the check before the docs commit: carried lines are read at the branch point, "
        "and the staged paths must be docs paths or task files",
    )
    args = parser.parse_args(argv)
    if args.cmd == "check" and args.docs and args.pr is not None:
        parser.error(
            "--docs reads the index before the docs commit, so it cannot be used with --pr"
        )
    if args.cmd == "check" and args.docs and args.at:
        parser.error("--docs reads the index, so it cannot be used with --at")
    if args.cmd == "check" and args.version is None and not args.at:
        parser.error("check needs a version unless --at is given")
    if args.cmd == "check" and args.skip_tag and not args.at:
        parser.error("--skip-tag needs --at")
    return cmd_propose(args) if args.cmd == "propose" else cmd_check(args)


if __name__ == "__main__":
    sys.exit(main())
