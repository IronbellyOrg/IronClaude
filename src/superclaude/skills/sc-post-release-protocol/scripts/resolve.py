#!/usr/bin/env python3
"""Git and manifest helper of the sc-post-release-protocol skill (Python standard library only).

Every call prints exactly one line, `RESOLVE <subcommand> <WORD> key=value ...`, and exits 0 for
any decided outcome (2 for a usage error); the one exception is `drift`, which prints that summary
line and then one `RESOLVE drift PATH <A|M|D|R> <group> <path>` line per changed path outside `.dev/`. The run
reads the word and acts on it; it never re-derives by hand what this script decided.

  tag <version>        read-only: is the tag the published tag (local and origin, by commit)?
  lineage <version> [--refresh]
                       default branch (read live), fetch, and is the tag on that branch?
  anchor <version> --commit <ref>
                       is the commit a real commit, does it hold this version, and does it
                       contain the default branch tip (ANCHOR_OK, ANCHOR_BAD_REF,
                       ANCHOR_WRONG_VERSION, ANCHOR_VERSION_UNKNOWN); it fetches that one branch,
                       see Writes below
  baseline <version> [--output <dir>] [--also <dir>]... [--default-branch <name>]
                       the highest earlier release whose manifest is a usable baseline; a FOUND
                       line also carries `anchor_commit=` and `anchor_check=` when that manifest
                       stores a 40-hex anchor commit
  stub <version> --dir <output-dir> --templates <skill base>/templates [--anchor <sha>] [--since <sha>]
                       the two output files, `incomplete`, before any scanning starts; `--anchor`
                       makes an anchored (before-tag) run, `--since` records where the delta starts;
                       a tag-route stub beside a finished same-version manifest carries its anchor
  drift --manifest <path> --head <ref>
                       read-only: the paths that changed between the docs commit (the commit that
                       added the manifest) and the head, grouped record, workflows, install, docs
                       or code (DRIFT_OK with one PATH line each, or DRIFT_UNKNOWN with a reason)
  outdir <version> --dir <output-dir>
                       read-only, run before `audit.log` is opened: is the output folder, or the
                       `audit.log` in it, reached through a symlink (OK, or REFUSED output-symlink)
  finish <version> --dir <output-dir> --lineage <passed|failed|unverified>
                       mark the pair `complete`; a rerun's `.new` pair replaces the old pair; a pair
                       that dropped or changed the stored anchor on the tag route, or an anchored
                       pair whose anchor is not 40 hex, is refused (manifest-anchor-dropped,
                       manifest-anchor-invalid); a finished manifest with no `.new` pair is left
                       unchanged: DONE for the same lineage, else refused
                       (manifest-complete-other-lineage)

Writes: `tag`, `baseline`, `outdir` and `drift` write nothing (`drift` only reads, with `git rev-parse`,
`show`, `log`, `diff` and `merge-base`). `lineage` writes only remote-tracking refs and, when
the tag is not local yet, that one tag (fetched without force, so a tag is never moved or deleted).
`anchor` writes what its one fetch of the default branch brings in, as the first fetch of `lineage`
does: that branch's remote-tracking ref and any origin tag git follows automatically with it.
`stub` and `finish` write only the two output files (and their `.new` pair) in `--dir`, each through
a new randomly named temporary file, and refuse (`output-symlink`) a `--dir` reached through a
symlink or an output file that is one; a finished manifest is never overwritten, and nothing is
deleted.

Git is always called with an argument list, never through a shell, and with prompts off.
"""

import copy
import json
import os
import posixpath
import re
import shlex
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

MAX_SIMILAR = 10


def git(*args, cwd=None):
    """Run git; returns (exit code, stdout, stderr). Never raises on a non-zero exit."""
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    result = subprocess.run(
        ["git", *args], cwd=cwd, env=env, text=True, capture_output=True
    )
    return result.returncode, result.stdout, result.stderr


PATH_KEYS = ("path", "manifest", "report")


def emit(subcommand, word, **fields):
    parts = ["RESOLVE", subcommand, word]
    for key, value in fields.items():
        if key in PATH_KEYS:
            # A path keeps its spaces (shell-quoted when it needs it), so the run opens the real file.
            text = shlex.quote(str(value))
        else:
            text = str(value).strip().replace(" ", "_").replace("\n", "_") or "-"
        parts.append(f"{key}={text}")
    print(" ".join(parts))


def usage(message):
    print(f"usage error: {message}", file=sys.stderr)
    sys.exit(2)


# --- tag ---------------------------------------------------------------------------------------


def _local_commit(ref):
    """The commit a local tag points at (a tag object is peeled), or None."""
    code, out, _ = git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
    return out.strip() if code == 0 and out.strip() else None


def _origin_lookup(ref):
    """('unreachable', None) | ('answered', commit or None).

    `ls-remote` matches by the tail of a ref name, so a branch named `refs/tags/<version>` or any
    other ref that merely ENDS with the tag name is printed too. Only a printed ref that is exactly
    `<ref>` (the tag) or `<ref>^{}` (its peeled commit, printed for an annotated tag) counts.
    """
    code, out, _ = git("ls-remote", "--tags", "origin", ref, f"{ref}^{{}}")
    if code != 0:
        return "unreachable", None
    plain = peeled = None
    for line in out.splitlines():
        sha, _, name = line.partition("\t")
        if name == ref:
            plain = sha
        elif name == f"{ref}^{{}}":
            peeled = sha
    # An annotated tag prints the tag object and, peeled, its commit; a lightweight tag prints
    # the commit itself.
    return "answered", peeled or plain


def _similar(version):
    """Longer names that merely start with <version> (never the tag itself), local and origin."""
    names = set()
    code, out, _ = git(
        "for-each-ref", "--format=%(refname:strip=2)", f"refs/tags/{version}*"
    )
    if code == 0:
        names.update(out.split())
    code, out, _ = git("ls-remote", "--tags", "origin", f"refs/tags/{version}*")
    if code == 0:
        for line in out.splitlines():
            name = line.partition("\t")[2]
            if name.endswith("^{}"):
                name = name[:-3]
            if name.startswith(f"refs/tags/{version}"):
                names.add(name[len("refs/tags/") :])
    names.discard(version)
    return sorted(names)[:MAX_SIMILAR]


def tag_state(version):
    """(word, fields) for the exact tag name; shared by `tag` and `lineage`."""
    ref = f"refs/tags/{version}"
    if not version or git("check-ref-format", ref)[0] != 0:
        return "TAG_BAD_NAME", {"version": version or "-"}
    local = _local_commit(ref)
    state, origin = _origin_lookup(ref)
    fields = {
        "version": version,
        "local_commit": local or "-",
        "origin_commit": "unreachable" if state == "unreachable" else (origin or "-"),
    }
    if local and origin:
        word = "TAG_OK" if local == origin else "TAG_DIFFERS"
    elif local:
        word = "TAG_LOCAL_UNVERIFIED" if state == "unreachable" else "TAG_LOCAL_ONLY"
    elif origin:
        word = "TAG_ORIGIN_ONLY"
    elif state == "unreachable":
        word = "TAG_UNREACHABLE"
    else:
        word = "TAG_MISSING"
        similar = _similar(version)
        if similar:
            fields["similar"] = ",".join(similar)
    return word, fields


def cmd_tag(args):
    if len(args) != 1:
        usage("tag <version>")
    word, fields = tag_state(args[0])
    emit("tag", word, **fields)


# --- lineage -----------------------------------------------------------------------------------

# Tag words after which the run stops: lineage reports them and does nothing else (no fetch).
_STOP_WORDS = {
    "TAG_BAD_NAME",
    "TAG_MISSING",
    "TAG_LOCAL_ONLY",
    "TAG_UNREACHABLE",
    "TAG_DIFFERS",
}
MAX_BRANCHES = 10


def _default_branch():
    """(name, source): read live from origin, else the possibly stale local pointer."""
    code, out, _ = git("ls-remote", "--symref", "origin", "HEAD")
    if code == 0:
        for line in out.splitlines():
            if line.startswith("ref: refs/heads/"):
                return line[len("ref: refs/heads/") :].split("\t")[0], "live"
    code, out, _ = git("symbolic-ref", "--quiet", "refs/remotes/origin/HEAD")
    prefix = "refs/remotes/origin/"
    if code == 0 and out.strip().startswith(prefix):
        return out.strip()[len(prefix) :], "fallback"
    return None, "none"


def _first_line(text):
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return lines[0] if lines else "-"


def _branches_containing(commit):
    code, out, _ = git("branch", "-r", "--contains", commit)
    names = []
    if code == 0:
        names = [ln.strip() for ln in out.splitlines() if ln.strip() and "->" not in ln]
    return names


def cmd_lineage(args):
    refresh = "--refresh" in args
    rest = [a for a in args if a != "--refresh"]
    if len(rest) != 1:
        usage("lineage <version> [--refresh]")
    version = rest[0]
    word, fields = tag_state(version)
    if word in _STOP_WORDS:
        emit("lineage", word, **fields)
        return
    ref = f"refs/tags/{version}"
    branch, source = _default_branch()
    fetch_ok, fetch_error = True, "-"
    if branch:
        code, _, err = git(
            "fetch", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}"
        )
        if code != 0:
            fetch_ok, fetch_error = False, _first_line(err)
    else:
        fetch_ok = False
    if word == "TAG_ORIGIN_ONLY":
        # One tag, no force: a fetch never moves or deletes a tag (and there is no --tags).
        code, _, err = git("fetch", "origin", f"{ref}:{ref}")
        if code != 0:
            fetch_ok, fetch_error = False, _first_line(err)
    tag_commit = _local_commit(ref)
    if not tag_commit:
        # The tag is still not local after the fetch: the run stops on this reason.
        emit(
            "lineage",
            "UNVERIFIED",
            default_branch=branch or "-",
            source=source,
            fetch="ok" if fetch_ok else "failed",
            tag_commit="-",
            fetch_error=fetch_error,
            reason="tag-not-local",
        )
        return
    reason = None
    if not branch:
        reason = "no-default-branch"
    elif not fetch_ok:
        reason = "fetch-failed"
    elif source != "live":
        reason = "fallback-default-branch"
    code = 128
    if branch:
        code, _, _ = git(
            "merge-base", "--is-ancestor", tag_commit, f"refs/remotes/origin/{branch}"
        )
    out = {
        "default_branch": branch or "-",
        "source": source,
        "fetch": "ok" if fetch_ok else "failed",
        "tag_commit": tag_commit,
    }
    if not fetch_ok:
        out["fetch_error"] = fetch_error
    if reason is None and code == 0:
        result = "PASSED"
    elif reason is None and code == 1:
        result = "FAILED"
    else:
        result = "UNVERIFIED"
        out["reason"] = reason or "ancestry-check-failed"
    if result == "FAILED" or refresh:
        # The first fetch got only the default branch. Refresh every remote branch (explicit
        # mapping, so a single-branch clone is covered; --prune drops tracking refs of branches
        # deleted on origin; no --tags, because with --prune that would delete local tags).
        code, _, _ = git(
            "fetch", "origin", "--prune", "+refs/heads/*:refs/remotes/origin/*"
        )
        names = _branches_containing(tag_commit)
        out["refresh"] = "ok" if code == 0 else "failed"
        out["contains"] = ",".join(names[:MAX_BRANCHES]) or "none"
        out["truncated"] = "yes" if len(names) > MAX_BRANCHES else "no"
    emit("lineage", result, **out)


# --- anchor ------------------------------------------------------------------------------------

_ANCHOR_USAGE = "anchor <version> --commit <ref>"
_TOML_TABLES = ("project", "package", "tool.poetry")


def _toml_version(text):
    """The `version = "..."` of the first package table (project, package, tool.poetry), or None."""
    table = None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("["):
            table = stripped.strip("[]").strip()
        elif table in _TOML_TABLES:
            match = re.match(r"""^version\s*=\s*["']([^"']+)["']""", stripped)
            if match:
                return match.group(1)
    return None


def _version_at(commit):
    """The version the package metadata holds at `commit` (read with `git show`), or None."""
    for name in ("pyproject.toml", "package.json", "Cargo.toml"):
        code, text, _ = git("show", f"{commit}:{name}")
        if code != 0:
            continue
        if name == "package.json":
            try:
                data = json.loads(text)
            except ValueError:
                continue
            found = data.get("version") if isinstance(data, dict) else None
            found = found if isinstance(found, str) and found.strip() else None
        else:
            found = _toml_version(text)
        if found:
            return found
    return None


def cmd_anchor(args):
    version, opts = _parse(args, ("--commit",), _ANCHOR_USAGE)
    ref = opts["--commit"]
    # a value that starts with `-` would be read by git as an option, never as a ref
    commit = None if ref.startswith("-") else _local_commit(ref)
    if not commit:
        emit("anchor", "ANCHOR_BAD_REF", ref=ref)
        return
    found = _version_at(commit)
    wanted = version[1:] if version.startswith("v") else version
    if found is not None and found != wanted:
        emit("anchor", "ANCHOR_WRONG_VERSION", commit=commit, found=found)
        return
    branch, source = _default_branch()
    fetch_ok, fetch_error = bool(branch), "-"
    if branch:
        code, _, err = git(
            "fetch", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}"
        )
        if code != 0:
            fetch_ok, fetch_error = False, _first_line(err)
    reason = None
    if not branch:
        reason = "no-default-branch"
    elif not fetch_ok:
        reason = "fetch-failed"
    elif source != "live":
        reason = "fallback-default-branch"
    code = 128
    if branch:
        # "the anchor contains the default branch tip": the last release is in its history
        code, _, _ = git(
            "merge-base", "--is-ancestor", f"refs/remotes/origin/{branch}", commit
        )
    if reason is None and code == 0:
        lineage = "passed"
    elif reason is None and code == 1:
        lineage = "failed"
    else:
        lineage = "unverified"
        reason = reason or "ancestry-check-failed"
    out = {
        "commit": commit,
        "version": found or "-",
        "lineage": lineage,
        "default_branch": branch or "-",
        "source": source,
    }
    if reason:
        out["reason"] = reason
    if fetch_error != "-":
        out["fetch_error"] = fetch_error
    emit(
        "anchor",
        "ANCHOR_OK" if found else "ANCHOR_VERSION_UNKNOWN",
        **out,
    )


# --- baseline ----------------------------------------------------------------------------------

MANIFEST_NAME = "post-release-manifest.json"
_TAG_RE = re.compile(
    r"^v?(\d+(?:\.\d+)*)(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?(?:\+[0-9A-Za-z.-]+)?$"
)
_BASELINE_USAGE = (
    "baseline <version> [--output <dir>] [--also <dir>]... [--default-branch <name>]"
)


def _tag_key(tag):
    """Sort key of a version tag, or None when it does not parse (semver precedence).

    An optional leading `v`; dotted numbers compared as numbers with missing parts as zero; a
    prerelease sorts below the same release, and its dotted identifiers compare as semver says
    (numeric ones as numbers and below the others). Build metadata (`+...`) is ignored.
    """
    match = _TAG_RE.match(tag)
    if not match:
        return None
    numbers = [int(part) for part in match.group(1).split(".")]
    while numbers and numbers[-1] == 0:
        numbers.pop()
    pre = match.group(2)
    if pre is None:
        return (tuple(numbers), 1, ())
    ids = tuple(
        (0, int(item), "") if item.isdigit() else (1, 0, item)
        for item in pre.split(".")
    )
    return (tuple(numbers), 0, ids)


def _repo_root():
    code, out, _ = git("rev-parse", "--show-toplevel")
    return Path(out.strip() if code == 0 and out.strip() else os.getcwd()).resolve()


def _is_complete(data):
    """A finished manifest: status `complete`, or no status key and schema_version 1.

    Schema 1 had no status: it was written once, at the end of its run.
    """
    if "status" in data:
        return data["status"] == "complete"
    version = data.get("schema_version")
    return version == 1 and not isinstance(version, bool)


def _classify(path):
    """('ok', (order key, tag, generated_at)) or (the reason it is skipped, None)."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return "bad_json", None
    if not isinstance(data, dict):
        return "bad_json", None
    tag = data.get("tag")
    if not isinstance(tag, str) or not tag.strip():
        return "no_tag", None
    if not _is_complete(data):
        return "incomplete", None
    key = _tag_key(tag.strip())
    if key is None:
        return "unordered", None
    return "ok", (key, tag.strip(), str(data.get("generated_at") or ""))


_EARLIEST = datetime.min.replace(tzinfo=timezone.utc)


def _when(text):
    """Sort key of a manifest's `generated_at`: an ISO 8601 time orders as a point in time.

    A time with no zone counts as UTC. Text that is not a time orders below every real time, and
    among such texts as text, so a manifest with a readable time always wins.
    """
    raw = text.strip()
    if raw.endswith(("Z", "z")):  # Python 3.10 reads `+00:00`, not `Z`
        raw = raw[:-1] + "+00:00"
    try:
        moment = datetime.fromisoformat(raw)
        if moment.tzinfo is None:
            moment = moment.replace(tzinfo=timezone.utc)
        return (1, moment.astimezone(timezone.utc), "")
    except (ValueError, OverflowError):
        return (0, _EARLIEST, text.strip())


def _behind(branch):
    """Commits `refs/remotes/origin/<branch>` has that HEAD lacks, or 'unknown'."""
    if not branch:
        return "unknown"
    code, out, _ = git("rev-list", "--count", f"HEAD..refs/remotes/origin/{branch}")
    return out.strip() if code == 0 and out.strip().isdigit() else "unknown"


def cmd_baseline(args):
    version = output = branch = None
    also = []
    i = 0
    while i < len(args):
        arg = args[i]
        if arg in ("--output", "--also", "--default-branch"):
            if i + 1 >= len(args):
                usage(_BASELINE_USAGE)
            value = args[i + 1]
            i += 2
            if arg == "--also":
                also.append(value)
            elif arg == "--output":
                output = value
            else:
                branch = value
        elif arg.startswith("--") or version is not None:
            usage(_BASELINE_USAGE)
        else:
            version = arg
            i += 1
    if version is None:
        usage(_BASELINE_USAGE)
    root = _repo_root()
    places = [root / ".dev" / "releases", root / "docs" / "testing"]
    places += [Path(d) for d in also + ([output] if output else [])]
    found = {}
    for place in places:
        if place.is_dir():
            for path in place.rglob(MANIFEST_NAME):
                if path.is_file():
                    found[path.resolve()] = path.resolve()

    def shown(path):
        try:
            return path.relative_to(root).as_posix()
        except ValueError:
            return str(path)

    counts = {"incomplete": 0, "no_tag": 0, "bad_json": 0, "unordered": 0}
    candidates = []
    for path in sorted(found, key=shown):
        kind, info = _classify(path)
        if kind == "ok":
            candidates.append((path, info))
        else:
            counts[kind] += 1
    report = {f"skipped_{name}": number for name, number in counts.items()}
    report["behind"] = _behind(branch)
    limit = _tag_key(version)
    if limit is None:
        emit("baseline", "NONE", reason="bad-version", **report)
        return
    below = [(p, info) for p, info in candidates if info[0] < limit]
    if not below:
        reason = (
            "no-manifest"
            if not found
            else ("none-eligible" if not candidates else "none-below")
        )
        emit("baseline", "NONE", reason=reason, **report)
        return
    top = max(info[0] for _, info in below)
    group = [(p, info) for p, info in below if info[0] == top]
    # `below` is in path order and max keeps the first of equals: later generated_at (as a point
    # in time), then path.
    path, info = max(group, key=lambda item: _when(item[1][2]))
    # The manifest says which release is the baseline; only git knows whether its tag is in this
    # checkout and is the published tag, so judge it as `tag` judges the release tag (read-only).
    check, tag_fields = tag_state(info[1])
    commits = (
        {k: tag_fields[k] for k in ("local_commit", "origin_commit")}
        if check == "TAG_DIFFERS"
        else {}
    )
    # A manifest written by an anchored run stores the commit it scanned: say whether that object is
    # still here (a hand rebase or a squash can orphan it). A manifest without a 40-hex one prints
    # neither key and the diff base stays the tag.
    stored = (_read_manifest(path) or {}).get("anchor_commit")
    anchor = {}
    if isinstance(stored, str) and re.fullmatch(r"[0-9a-f]{40}", stored):
        present = git("cat-file", "-e", f"{stored}^{{commit}}")[0] == 0
        anchor = {
            "anchor_commit": stored,
            "anchor_check": "OBJECT_OK" if present else "OBJECT_MISSING",
        }
    emit(
        "baseline",
        "FOUND",
        tag=info[1],
        path=shown(path),
        ties=len(group),
        tag_check=check,
        **commits,
        **anchor,
        **report,
    )


# --- stub and finish ---------------------------------------------------------------------------

REPORT_NAME = "post-release-report.md"
AUDIT_NAME = "audit.log"
LINEAGE_VALUES = ("passed", "failed", "unverified")
_STUB_USAGE = (
    "stub <version> --dir <output-dir> --templates <skill base>/templates"
    " [--anchor <sha>] [--since <sha>]"
)
_FINISH_USAGE = (
    "finish <version> --dir <output-dir> --lineage <passed|failed|unverified>"
)
_SHA = re.compile(r"[0-9a-f]{40}")
_E2E_NOTE = (
    "install proof owned by release testing, rows U1 to U3 and A1 to A4, "
    "on the commit that holds these edits"
)


def _optional(args, names, usage_text):
    """(args without the optional `--flag value` pairs, {flag: value}).

    A repeat, a missing value, an empty value or a value that is itself a flag is a usage error. The
    strict `_parse` that follows still refuses every flag it does not list.
    """
    rest, values, i = [], {}, 0
    while i < len(args):
        if args[i] in names:
            if (
                i + 1 >= len(args)
                or args[i] in values
                or not args[i + 1]
                or args[i + 1].startswith("--")
            ):
                usage(usage_text)
            values[args[i]] = args[i + 1]
            i += 2
        else:
            rest.append(args[i])
            i += 1
    return rest, values


def _parse(args, flags, usage_text):
    """(the one positional, {flag: value}); every flag of `flags` is required, once."""
    values, positional = {}, []
    i = 0
    while i < len(args):
        arg = args[i]
        if arg in flags:
            if i + 1 >= len(args) or arg in values:
                usage(usage_text)
            values[arg] = args[i + 1]
            i += 2
        elif arg.startswith("--"):
            usage(usage_text)
        else:
            positional.append(arg)
            i += 1
    if len(positional) != 1 or set(values) != set(flags):
        usage(usage_text)
    return positional[0], values


def _read_manifest(path):
    """The manifest as a dict, or None when the file is missing or is not a JSON object."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _write_text(path, text):
    """Write through a new temporary file and os.replace, so a stop half way leaves no half file.

    The temporary file gets a random name and is created exclusively, so a symlink committed at a
    guessable name (`<name>.tmp`) is never followed; `os.replace` swaps a symlink at `path` itself
    without following it.
    """
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".", suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(name, 0o644)  # mkstemp makes the file private; these are shared documents
    os.replace(name, path)


def _symlinked(out):
    """True when any part of the output folder's path is a symlink, or an output file is one.

    The whole path is checked, inside the repository or outside it: a path that is not its own real
    path goes through a link. A person whose `/tmp` or home folder is a link passes the real path.
    """
    absolute = Path(os.path.abspath(out))
    if os.path.realpath(absolute) != str(absolute):
        return True
    names = (
        MANIFEST_NAME,
        REPORT_NAME,
        MANIFEST_NAME + ".new",
        REPORT_NAME + ".new",
        AUDIT_NAME,
    )
    return any((absolute / name).is_symlink() for name in names)


def _dump(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def _with_status(text, status):
    """The report text with its first line set to `Status: <status>`."""
    lines = text.splitlines(keepends=True)
    first = f"Status: {status}\n"
    if lines and lines[0].startswith("Status:"):
        lines[0] = first
    else:
        lines.insert(0, first + "\n")
    return "".join(lines)


def cmd_stub(args):
    args, optional = _optional(args, ("--anchor", "--since"), _STUB_USAGE)
    version, opts = _parse(args, ("--dir", "--templates"), _STUB_USAGE)
    anchor, since = optional.get("--anchor"), optional.get("--since")
    out, templates = Path(opts["--dir"]), Path(opts["--templates"])
    manifest_template = templates / MANIFEST_NAME
    report_template = templates / REPORT_NAME
    if not manifest_template.is_file() or not report_template.is_file():
        emit("stub", "REFUSED", reason="template-missing")
        return
    template = _read_manifest(manifest_template)
    if template is None:
        emit("stub", "REFUSED", reason="template-invalid")
        return
    if _symlinked(out):
        emit("stub", "REFUSED", reason="output-symlink")
        return
    mode, final, existing = "fresh", out / MANIFEST_NAME, None
    if final.exists():
        existing = _read_manifest(final)
        if existing is None or existing.get("version") != version:
            emit("stub", "REFUSED", reason="existing-manifest-not-replaceable")
            return
        if _is_complete(existing):
            mode = "beside"  # a finished manifest is never overwritten, only replaced by finish
        elif existing.get("status") != "incomplete":
            emit("stub", "REFUSED", reason="existing-manifest-not-replaceable")
            return
    suffix = ".new" if mode == "beside" else ""
    manifest = copy.deepcopy(template)
    manifest.update(version=version, tag=version, status="incomplete")
    manifest.update(lineage="unverified")
    # The carry rule: a tag-route run beside a finished same-version manifest keeps its stored anchor,
    # so a repair run after the tag never destroys it (`finish` refuses a pair that dropped it).
    carried = (existing or {}).get("anchor_commit") if mode == "beside" else None
    carried = carried if isinstance(carried, str) and carried else None
    stored = anchor or carried
    manifest.update(
        anchor_kind="commit" if anchor else "tag", anchor_commit=stored, since=since
    )
    if anchor:
        e2e = manifest["workstreams"]["C_install_deploy"]["e2e"]
        e2e.update(ran=False, result="not-applicable", note=_E2E_NOTE)
    report = report_template.read_text(encoding="utf-8")
    report = report.replace("`<anchor_commit>`", f"`{stored or 'none (tag route)'}`")
    report = report.replace("`<tag>`", f"`{'untagged' if anchor else version}`")
    report = report.replace("`<version>`", f"`{version}`")
    out.mkdir(parents=True, exist_ok=True)
    manifest_path, report_path = (
        out / (MANIFEST_NAME + suffix),
        out / (REPORT_NAME + suffix),
    )
    _write_text(manifest_path, _dump(manifest))
    _write_text(report_path, _with_status(report, "incomplete"))
    emit(
        "stub",
        "CREATED",
        version=version,
        tag=version,
        mode=mode,
        manifest=manifest_path,
        report=report_path,
    )


def cmd_finish(args):
    version, opts = _parse(args, ("--dir", "--lineage"), _FINISH_USAGE)
    lineage = opts["--lineage"]
    if lineage not in LINEAGE_VALUES:
        usage("--lineage must be one of passed|failed|unverified")
    out = Path(opts["--dir"])
    if _symlinked(out):
        emit("finish", "REFUSED", reason="output-symlink")
        return
    beside = (out / (MANIFEST_NAME + ".new")).exists()
    suffix = ".new" if beside else ""
    manifest_path, report_path = (
        out / (MANIFEST_NAME + suffix),
        out / (REPORT_NAME + suffix),
    )
    if not manifest_path.is_file():
        emit("finish", "REFUSED", reason="manifest-missing")
        return
    data = _read_manifest(manifest_path)
    tag = data.get("tag") if data else None
    if data is None or not isinstance(tag, str) or not tag.strip():
        emit("finish", "REFUSED", reason="manifest-invalid")
        return
    if data.get("version") != version:
        emit("finish", "REFUSED", reason="manifest-other-version")
        return
    # `baseline` orders releases by the manifest tag alone, so the tag must be this release's.
    if tag != version:
        emit("finish", "REFUSED", reason="manifest-other-tag")
        return
    anchor = data.get("anchor_commit")
    if data.get("anchor_kind") == "commit" and not (
        isinstance(anchor, str) and _SHA.fullmatch(anchor)
    ):
        emit("finish", "REFUSED", reason="manifest-anchor-invalid")
        return
    if beside and data.get("anchor_kind") != "commit":
        # A tag-route rerun carries the anchor of the finished manifest beside it unchanged: a pair
        # that lost it, or holds another value, would make the next release diff from somewhere else.
        old = _read_manifest(out / MANIFEST_NAME)
        stored = old.get("anchor_commit") if old and _is_complete(old) else None
        if stored and anchor != stored:
            emit("finish", "REFUSED", reason="manifest-anchor-dropped")
            return
    if not report_path.is_file():
        emit("finish", "REFUSED", reason="report-missing")
        return
    done = {
        "version": version,
        "lineage": lineage,
        "mode": "beside" if beside else "inplace",
        "manifest": out / MANIFEST_NAME,
        "report": out / REPORT_NAME,
    }
    # A finished manifest is never rewritten: a repeated finish only confirms it.
    if not beside and _is_complete(data):
        if data.get("lineage") != lineage:
            emit("finish", "REFUSED", reason="manifest-complete-other-lineage")
            return
        emit("finish", "DONE", **done)
        return
    data.update(status="complete", lineage=lineage)
    # The report first and the manifest last: the manifest is what makes this run a baseline.
    _write_text(
        report_path,
        _with_status(report_path.read_text(encoding="utf-8"), "complete"),
    )
    _write_text(manifest_path, _dump(data))
    if beside:
        os.replace(report_path, out / REPORT_NAME)
        os.replace(manifest_path, out / MANIFEST_NAME)
    emit("finish", "DONE", **done)


# --- drift -------------------------------------------------------------------------------------

_DRIFT_USAGE = "drift --manifest <path> --head <ref>"
_RECORD_FILES = ("post-release-report.md", "post-release-manifest.json", "audit.log")
_INSTALL_NAMES = (
    "Makefile",
    "pyproject.toml",
    "package.json",
    "Cargo.toml",
    "go.mod",
    "setup.py",
    "setup.cfg",
)
_INSTALL_PREFIXES = ("install", "setup", "Dockerfile", "docker-compose")
_INSTALL_FOLDERS = (
    "deploy/",
    "migrations/",
    "configs/",
    "systemd/",
    "charts/",
    "helm/",
    "db/",
)


def _drift_group(path, record_folder):
    """record, workflows, install, docs, code: tested in this order, so a script under `docs/`
    is `install` and is never hidden among the docs. A classification, not a limit."""
    folder, _, name = path.rpartition("/")
    if folder == record_folder and name.removesuffix(".new") in _RECORD_FILES:
        return "record"
    if path.startswith(".github/workflows/"):
        return "workflows"
    if (
        name.endswith((".sh", ".sql"))
        or name in _INSTALL_NAMES
        or name.startswith(_INSTALL_PREFIXES)
        or path.startswith(_INSTALL_FOLDERS)
    ):
        return "install"
    if name.endswith(".md") or path.startswith("docs/"):
        return "docs"
    return "code"


def _repo_relative(value, root):
    """The path as a repo-relative POSIX path, or None when it points outside the repository."""
    path = Path(value)
    if path.is_absolute():
        try:
            path = path.resolve().relative_to(root)
        except ValueError:
            return None
    text = posixpath.normpath(path.as_posix())
    return None if text in (".", "..") or text.startswith("../") else text


def _name_status(docs, head):
    """[(kind, [paths])] of `git diff --name-status -M <docs> <head>` without `.dev/`, or None when git fails."""
    # `.dev/` holds working records, not release changes, so it stays out of the list and the counts.
    code, out, _ = git(
        "diff", "--name-status", "-M", "-z", docs, head, "--", ":(top,exclude).dev"
    )
    if code != 0:
        return None
    tokens, entries, i = out.split("\0"), [], 0
    while i < len(tokens) and tokens[i]:
        kind = tokens[i][0]
        width = 2 if kind in "RC" else 1
        entries.append(("M" if kind == "T" else kind, tokens[i + 1 : i + 1 + width]))
        i += 1 + width
    return entries


def cmd_drift(args):
    values, i = {}, 0
    while i < len(args):
        flag = args[i]
        if (
            flag not in ("--manifest", "--head")
            or flag in values
            or i + 1 >= len(args)
            or not args[i + 1]
            or args[i + 1].startswith("--")
        ):
            usage(_DRIFT_USAGE)
        values[flag] = args[i + 1]
        i += 2
    if set(values) != {"--manifest", "--head"}:
        usage(_DRIFT_USAGE)

    def unknown(manifest, reason):
        emit("drift", "DRIFT_UNKNOWN", manifest=manifest, reason=reason)

    ref, manifest = values["--head"], _repo_relative(values["--manifest"], _repo_root())
    head = None if ref.startswith("-") else _local_commit(ref)
    if not head:
        return unknown("missing", "head-unreadable")
    code, text, _ = git("show", f"{head}:{manifest}") if manifest else (1, "", "")
    if code != 0:
        return unknown("missing", "manifest-missing")
    try:
        data = json.loads(text)
    except ValueError:
        data = None
    if not isinstance(data, dict):
        return unknown("invalid", "manifest-invalid")
    anchor = data.get("anchor_commit")
    if not (isinstance(anchor, str) and _SHA.fullmatch(anchor)):
        return unknown("invalid", "no-anchor")
    # The base is the docs commit, not the anchor: the sync's own edits are children of the anchor.
    code, out, _ = git(
        "log",
        "--no-merges",
        "--diff-filter=A",
        "--format=%H",
        "-1",
        head,
        "--",
        manifest,
    )
    docs = out.strip() if code == 0 else ""
    if not docs:
        return unknown("missing", "no-docs-commit")
    if git("merge-base", "--is-ancestor", anchor, head)[0] != 0:
        return unknown("invalid", "unrelated-history")
    entries = _name_status(docs, head)
    if entries is None:
        return unknown("missing", "head-unreadable")
    before = git("show", f"{docs}:{manifest}")[1]
    record_folder = posixpath.dirname(manifest)
    rows = [
        (kind, _drift_group(paths[-1], record_folder), paths) for kind, paths in entries
    ]
    counts = {g: sum(1 for _, group, _ in rows if group == g) for g in _GROUPS}
    emit(
        "drift",
        "DRIFT_OK",
        manifest="present" if before == text else "changed",
        anchor=anchor,
        docs_commit=docs,
        head=head,
        changed=len(rows),
        renamed=sum(1 for kind, _, _ in rows if kind == "R"),
        deleted=sum(1 for kind, _, _ in rows if kind == "D"),
        **counts,
    )
    for (
        kind,
        group,
        paths,
    ) in rows:  # never truncated; a rename prints both of its paths
        print(f"RESOLVE drift PATH {kind} {group} {' '.join(map(shlex.quote, paths))}")


_GROUPS = ("code", "install", "workflows", "docs", "record")

_OUTDIR_USAGE = "outdir <version> --dir <output-dir>"


def cmd_outdir(args):
    """Read-only: is the output folder, and the `audit.log` in it, free of symlinks?

    The run opens `audit.log` in append mode in Wave 0, before `stub` runs, so this check comes
    first; it writes nothing and creates nothing.
    """
    _version, opts = _parse(args, ("--dir",), _OUTDIR_USAGE)
    if _symlinked(Path(opts["--dir"])):
        emit("outdir", "REFUSED", reason="output-symlink")
        return
    emit("outdir", "OK")


COMMANDS = {
    "tag": cmd_tag,
    "lineage": cmd_lineage,
    "anchor": cmd_anchor,
    "baseline": cmd_baseline,
    "stub": cmd_stub,
    "finish": cmd_finish,
    "drift": cmd_drift,
    "outdir": cmd_outdir,
}


def entry(argv):
    if len(argv) < 2 or argv[1] not in COMMANDS:
        usage(f"one of: {', '.join(COMMANDS)}")
    COMMANDS[argv[1]](argv[2:])


if __name__ == "__main__":
    entry(sys.argv)
