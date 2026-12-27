"""Freeze every input of a study and verify it (SPEC.md FR-22 to FR-24 and FR-37).

The frozen set is the experiment's own inputs and code, the `superclaude` modules that code imports directly,
and a fixed list of files behind them. The freeze file holds one sha256 per file and one root hash. Every path
is written from the repository folder.
"""

import argparse
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from . import formats

FORMAT = "ftd-freeze/1"
FREEZE_FILE = "plan/freeze.json"
MARKERS = "markers"
# of the experiment folder: files that must exist, folders that must hold a file, and the code
REQUIRED = ("plan/analysis-plan.md", "plan/pass-rule.json", "plan/arms.json", "cases/case-list.jsonl", "wordlist.txt")
FOLDERS = ("cases/scored", "prompts")
CODE = "ftd"
_EVAL = "src/superclaude/cli/review/decide/eval/"
_SKILL = "src/superclaude/skills/ccsession-tag/"
FIXED = (
    *(f"{_EVAL}{name}.py" for name in ("runner_supervisor", "runner_env", "evidence", "proxy", "calls")),
    "src/superclaude/cli/pipeline/process.py",
    *(f"{_SKILL}{name}" for name in ("local-gateway-alias-proxy.py", "models.py", "ccsession-models.json")),
)
_STUDY = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


class Refused(ValueError):
    """A freeze or a start that must not happen; `path` is the file that is the reason."""

    def __init__(self, path, reason):
        super().__init__(f"{path}: {reason}")
        self.path = path


class BadInput(ValueError):
    """An input or output path a command refuses."""


def read_object(path, *keys):
    """A JSON object that holds each of `keys` as a text."""
    try:
        value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=formats._no_doubled_key)
    except (ValueError, RecursionError):
        raise BadInput(f"{path}: not a JSON file, or a key is written twice") from None
    if not isinstance(value, dict) or not all(isinstance(value.get(key), str) for key in keys):
        raise BadInput(f"{path}: needs an object with {', '.join(keys)}")
    return value


def plain_name(study, source):
    """A study name is one folder name under the results folder."""
    if study in ("", ".", "..") or Path(study).name != study:
        raise BadInput(f"{source}: the study is not a plain name")
    return study


def _result_text(path):
    """A result file as committed in `HEAD` when it lies in a git repository, else as it is on disk.

    Empty when there is no such file, or it is not committed.
    """
    path = Path(os.path.abspath(path))
    top = next((folder for folder in path.parents if (folder / ".git").exists()), None)
    if top is None:
        return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    name = path.relative_to(top).as_posix()
    try:
        head = subprocess.run(["git", "-C", str(top), "rev-parse", "--verify", "--quiet", "HEAD"], capture_output=True, check=False)
        if head.returncode == 1:  # no commit yet
            return ""
        if head.returncode:
            raise BadInput(f"{top}: git cannot read this repository")
        if not _git(top, "ls-tree", "--name-only", "HEAD", "--", name):
            return ""
        return _git(top, "cat-file", "blob", f"HEAD:{name}").decode("utf-8", "replace")
    except Refused as error:
        raise BadInput(str(error)) from None


def marker_outcome(path, results):
    """One marker with its outcome: the last line of its study's committed result file (FR-37)."""
    study = plain_name(read_object(path, "study")["study"], path)
    lines = _result_text(results / study / "result.md").splitlines()
    last = lines[-1] if lines else ""
    return {"study": study, "outcome": last if last in ("PASS", "FAIL") else "no result"}


def listing(experiment):
    """Every marker of the experiment with its outcome, in file-name order."""
    return [marker_outcome(path, experiment / "results") for path in sorted((experiment / MARKERS).glob("*.json"))]


def _relative(repo, path):
    return path.relative_to(repo).as_posix()


def _no_link(repo, name):
    """Refuse a path that is a link, or lies behind one, below the repository folder."""
    path = repo
    for part in name.split("/"):
        path = path / part
        if path.is_symlink():
            raise Refused(_relative(repo, path), "is a link")


def _walk(repo, folder):
    """Every file under a folder; a link, or a folder that cannot be read, anywhere in it is refused."""
    found = []
    if not folder.is_dir():
        return found
    _no_link(repo, _relative(repo, folder))

    def unreadable(error):  # without this, `os.walk` leaves the folder out and says nothing
        raise Refused(_relative(repo, Path(error.filename)), "cannot be read")

    for base, folders, files in os.walk(folder, onerror=unreadable):
        for name in (*folders, *files):
            if Path(base, name).is_symlink():
                raise Refused(_relative(repo, Path(base, name)), "is a link")
        found += [_relative(repo, Path(base, name)) for name in files]
    return found


def _module(repo, name):
    """The file of a module of this repository, or None."""
    path = repo.joinpath("src", *name.split("."))
    found = path / "__init__.py"
    if not found.is_file():  # a plain folder does not hide the module beside it
        found = path.with_name(f"{path.name}.py")
    return _relative(repo, found) if found.is_file() else None


def _imported(repo, source):
    """The `superclaude` files one Python file imports directly, with the `__init__.py` of their packages."""
    try:
        tree = ast.parse((repo / source).read_bytes())
    except (SyntaxError, ValueError):
        raise Refused(source, "cannot be parsed for its imports") from None
    names = []  # (module name, whether it must resolve to a file)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names += [(alias.name, True) for alias in node.names]
        elif isinstance(node, ast.ImportFrom) and not node.level:
            names.append((node.module, True))
            names += [(f"{node.module}.{alias.name}", False) for alias in node.names]
    found = set()
    for name, required in names:
        parts = name.split(".")
        if parts[0] != "superclaude":
            continue
        module = _module(repo, name)
        if module is None:
            if required:
                raise Refused(source, f"imports {name}, which is no file under src/")
            continue
        found.add(module)
        for count in range(1, len(parts)):
            package = f"src/{'/'.join(parts[:count])}/__init__.py"
            if (repo / package).is_file():
                found.add(package)
    return found


def frozen_set(repo, experiment):
    """The paths of the frozen set, sorted."""
    inputs = [_relative(repo, experiment / name) for name in REQUIRED]
    for name in FOLDERS:
        files = _walk(repo, experiment / name)
        if not files:
            raise Refused(_relative(repo, experiment / name), "holds no file")
        inputs += files
    code = [name for name in _walk(repo, experiment / CODE) if name.endswith(".py")]
    code += [_relative(repo, path) for path in experiment.glob("*.py")]
    found = {*inputs, *code, *FIXED}
    for name in found:
        _no_link(repo, name)
        if not (repo / name).is_file():
            raise Refused(name, "is missing")
    for name in code:
        found |= _imported(repo, name)
    for name in found:
        _no_link(repo, name)
    return sorted(found)


def _sha(repo, name):
    return hashlib.sha256((repo / name).read_bytes()).hexdigest()


def root_hash_of(files):
    """One hash over the path and hash of every file; the study name is not part of it."""
    lines = "".join(f"{name}\0{files[name]}\n" for name in sorted(files))
    return hashlib.sha256(lines.encode("utf-8")).hexdigest()


def _replace(path, data):
    """Write a file in one step, so that a failure leaves an older one as it is."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=path.parent, prefix=".freeze-")
    try:
        with os.fdopen(handle, "wb") as out:
            out.write(data)
        os.chmod(temporary, 0o644)
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def study_name(study):
    if not _STUDY.fullmatch(study):
        raise Refused(study, "a study name is letters, digits, dot, dash and underscore, first a letter or digit")
    return study


def write_freeze(repo, experiment, study):
    """Hash the frozen set into the freeze file and return the record."""
    study_name(study)
    files = {name: _sha(repo, name) for name in frozen_set(repo, experiment)}
    record = {"format": FORMAT, "study": study, "root_hash": root_hash_of(files), "files": files}
    path = experiment / FREEZE_FILE
    _no_link(repo, _relative(repo, path))
    _replace(path, (json.dumps(record, indent=1, sort_keys=True) + "\n").encode("utf-8"))
    return record


def _differing(repo, experiment, study, root_hash):
    """The first differing file, or None; the recorded files are compared before a new one is looked for."""
    freeze_file = _relative(repo, experiment / FREEZE_FILE)
    try:
        _no_link(repo, freeze_file)
        record = json.loads((repo / freeze_file).read_text(encoding="utf-8"), object_pairs_hook=formats._no_doubled_key)
        files = record["files"]
        if (record["format"], record["study"], record["root_hash"]) != (FORMAT, study, root_hash):
            return freeze_file
        if root_hash_of(files) != root_hash:
            return freeze_file
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError):
        return freeze_file
    for name in sorted(files):
        try:
            _no_link(repo, name)
            if _sha(repo, name) != files[name]:
                return name
        except Refused as error:
            return error.path
        except (OSError, ValueError):
            return name
    try:
        new = sorted(set(frozen_set(repo, experiment)) - set(files))
    except Refused as error:
        return error.path
    except OSError:
        return freeze_file
    return new[0] if new else None


def verify(repo, experiment, study, root_hash):
    """Compare every byte with the freeze; the study and root hash returned are the expected ones."""
    differing = _differing(repo, experiment, study, root_hash)
    return {"passed": differing is None, "first_differing_file": differing, "study": study, "root_hash": root_hash}


def _git(repo, *arguments):
    """The bytes a git command prints; a failing command, or no repository, refuses."""
    done = subprocess.run(["git", "-C", str(repo), *arguments], capture_output=True, check=False)
    if done.returncode:
        raise Refused(str(repo), f"git {arguments[0]} failed: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout


def _refuse_used(repo, experiment, study):
    """Refuse a study name that a marker, a launch record or a scored row already used."""
    marker = experiment / MARKERS / f"{study}.json"
    name = _relative(repo, marker)
    if marker.exists() or marker.is_symlink():
        raise Refused(name, "the study already has a marker")
    if _git(repo, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise Refused(name, "a shallow clone does not show every marker the study had")
    if _git(repo, "log", "--all", "--full-history", "--format=%H", "--", name).strip():
        raise Refused(name, "the study had a marker in an earlier commit")
    private = experiment / "private" / study
    if private.is_symlink() or private.is_file():
        raise Refused(_relative(repo, private), "the study has a launch record")
    for base, folders, records in os.walk(private):
        records += [folder for folder in folders if Path(base, folder).is_symlink()]
        if records:
            raise Refused(_relative(repo, Path(base, records[0])), "the study has a launch record")
    rows = experiment / "results" / study / "rows.jsonl"
    if rows.exists() or rows.is_symlink():
        try:
            scored = any(row["scored"] for row in formats.read_records(rows, "ftd-repeat-row/1"))
        except (OSError, ValueError, RecursionError):
            raise Refused(_relative(repo, rows), "cannot be read") from None
        if scored:
            raise Refused(_relative(repo, rows), "the study has a scored row")


def _write_marker(path, study, root_hash):
    """Create the marker in one step; a name that exists is never replaced."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=path.parent, prefix=".marker-")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            out.write(json.dumps({"study": study, "root_hash": root_hash}) + "\n")
        os.chmod(temporary, 0o644)
        os.link(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def freeze(repo, experiment, study):
    """Write the freeze file and the marker of a study name that was never used; return the record."""
    study_name(study)
    _refuse_used(repo, experiment, study)
    marker = experiment / MARKERS / f"{study}.json"
    _no_link(repo, _relative(repo, marker))
    path = experiment / FREEZE_FILE
    earlier = path.read_bytes() if path.is_file() else None
    record = write_freeze(repo, experiment, study)
    try:
        _write_marker(marker, study, record["root_hash"])
    except BaseException:
        if earlier is None:
            path.unlink()
        else:
            _replace(path, earlier)
        raise
    return record


def _marker_root_hash(repo, experiment, study):
    marker = experiment / MARKERS / f"{study}.json"
    name = _relative(repo, marker)
    _no_link(repo, name)
    try:
        value = read_object(marker, "study", "root_hash")
    except (OSError, BadInput):
        raise Refused(name, "is missing or is not a marker") from None
    if value["study"] != study:
        raise Refused(name, "is the marker of another study")
    return value["root_hash"]


def check_start(repo, experiment, study):
    """Refuse a scored run that has no committed freeze and marker, or whose files differ."""
    study_name(study)
    root_hash = _marker_root_hash(repo, experiment, study)
    for path in (experiment / MARKERS / f"{study}.json", experiment / FREEZE_FILE):
        name = _relative(repo, path)
        _no_link(repo, name)
        if not path.is_file() or _git(repo, "cat-file", "blob", f"HEAD:./{name}") != path.read_bytes():
            raise Refused(name, "differs from the last commit")
    result = verify(repo, experiment, study, root_hash)
    if not result["passed"]:
        raise Refused(result["first_differing_file"], "differs from the freeze")
    import superclaude  # loaded here: the check is about the package this process runs

    loaded = getattr(superclaude, "__file__", None)
    if not loaded or not Path(loaded).resolve().is_relative_to((repo / "src").resolve()):
        raise Refused(str(loaded), "the loaded superclaude package is not under src/ of this repository")
    return result


def _command(repo, experiment, given):
    """Run one command; return the exit code of a command that ran."""
    if given.command == "markers":
        for found in listing(experiment):
            print(f"{found['study']}: {found['outcome']}")
        return 0
    study = study_name(given.study)
    if given.command == "freeze":
        print(f"frozen: {study} {freeze(repo, experiment, study)['root_hash']}")
    elif given.command == "check-start":
        print(f"may start: {study} {check_start(repo, experiment, study)['root_hash']}")
    else:
        result = verify(repo, experiment, study, _marker_root_hash(repo, experiment, study))
        if not result["passed"]:
            print(f"differs: {result['first_differing_file']}", file=sys.stderr)
            return 1
        print(f"passed: {study} {result['root_hash']}")
    return 0


def main(arguments, repo=None, experiment=None):
    """Exit code 0: done or passed. 1: refused, or a file differs. 2: wrong usage or any error."""
    experiment = experiment or Path(__file__).resolve().parent.parent
    repo = repo or experiment.parents[2]  # <repo>/.dev/eval-workspaces/<experiment>
    parser = argparse.ArgumentParser(prog="freeze_study.py", description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("freeze", "verify", "check-start"):
        commands.add_parser(name).add_argument("--study", required=True)
    commands.add_parser("markers")
    try:
        given = parser.parse_args(arguments)
    except SystemExit as stop:
        return stop.code
    try:
        return _command(repo, experiment, given)
    except Refused as error:
        print(f"refused: {error}", file=sys.stderr)
        return 1
    except (BadInput, OSError) as error:
        print(f"bad input: {error}", file=sys.stderr)
    except Exception as error:  # a crash must not exit 1, the refusal code
        print(f"bad input: {type(error).__name__}", file=sys.stderr)
    return 2
