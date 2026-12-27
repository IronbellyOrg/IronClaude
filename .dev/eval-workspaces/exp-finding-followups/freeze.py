"""Code export and freeze of the finding follow-ups experiment (issue 1674, part 7).

No model is started here. Git is called with argument lists; the code of the export is read from git objects, its
`issues/` folder is copied from the snapshot folder.
"""

import hashlib
import io
import json
import pathlib
import shutil
import subprocess
import tarfile

import notes

HIDDEN = (".dev/", ".claude/")
GATES = ("starter confirmed", "lib search", "known match", "helper runs", "replies parse", "served models",
         "no leak", "proof failures")
SCORED = ("rows/usage-1.json", "rows/usage-2.json")
# the one place that names the helpers; their models are in pass-rule.json, and a changed seat changes both
HELPERS = {"answer": "decide-seat-claude-sonnet-5-6", "reader-1": "decide-seat-gpt-6-1-sol",
           "reader-2": "decide-seat-qwen4-max"}


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _files(repo, commit, *specs):
    """The regular files of the commit that match the path specs, read from git objects: {path: bytes}."""
    done = subprocess.run(["git", "-C", str(repo), "archive", "--format=tar", commit, "--", *specs],
                          check=True, capture_output=True)
    with tarfile.open(fileobj=io.BytesIO(done.stdout)) as tar:
        return {each.name: tar.extractfile(each).read() for each in tar if each.isfile()}  # no link, no folder


def _shown(path):
    """May a cited `.dev/` file be exported? Never a notes file, a ledger or a review file."""
    pure = pathlib.PurePosixPath(path)
    return (pure.name not in ("notes.md", "progress.md") and "reflect" not in pure.parts[:-1]
            and "review" not in pure.name.lower())


def build_export(repo, pool, findings, issues_dir, out_dir):
    """Write the export the helpers read into a new `out_dir` outside the checkout: sorted (path, sha256)."""
    repo, out = pathlib.Path(repo).resolve(), pathlib.Path(out_dir).resolve()
    if out.is_relative_to(repo):
        raise ValueError(f"refused: {out} lies inside the checkout {repo}")
    if out.exists() or pathlib.Path(out_dir).is_symlink():  # a resolved path is never a link
        raise ValueError(f"refused: {out} already exists")
    tracked = set(notes._tree(str(repo), pool))
    cited = sorted({each["path"] for each in findings if each["path"].startswith(".dev/")
                    and _shown(each["path"]) and each["path"] in tracked})
    part = out.with_name(out.name + ".part")
    shutil.rmtree(part, ignore_errors=True)  # what an interrupted call left
    part.mkdir(parents=True)  # raises on what is still there, so a link is never written through
    try:
        files = _files(repo, pool, *(f":(exclude,top){each.rstrip('/')}" for each in HIDDEN))
        if cited:
            files.update(_files(repo, pool, *(f":(literal,top){each}" for each in cited)))
        files.update({f"issues/{each.name}": each.read_bytes() for each in sorted(pathlib.Path(issues_dir).iterdir())
                      if each.name == "index.tsv" or each.name.startswith("issue-")})
        for name, data in files.items():
            (part / name).parent.mkdir(parents=True, exist_ok=True)
            (part / name).write_bytes(data)
        part.rename(out)
    except BaseException:
        shutil.rmtree(part, ignore_errors=True)
        raise
    return sorted((name, _sha(data)) for name, data in files.items())


def export_text(export_list):
    """The export file list as the `freeze` step saves it and as its sha256 is taken."""
    return json.dumps(sorted(export_list)) + "\n"


def _hash(path):
    return _sha(path.read_bytes()) if path.is_file() else ""


def _frozen(folder):
    """The names of the frozen files below the experiment folder."""
    cases = folder / "cases.json"
    packages = json.loads(cases.read_text(encoding="utf-8"))["packages"] if cases.is_file() else []
    return ["PLAN.md", "pass-rule.json", "prompts/answer.md", "prompts/reader.md", "cases.json", "trial.json",
            *sorted(each.name for each in folder.glob("*.py")),
            *(f"local/packets/answer-{each['package']}.md" for each in packages if each["role"].startswith("stage")),
            "local/issues/snapshot.json"]


def _definition(repo, name):
    """The helper definition file that is loaded: the project copy first, else the one of the home folder."""
    part = pathlib.PurePosixPath(".claude", "agents", f"{name}.md")
    project = pathlib.Path(repo) / part
    return project if project.is_file() else pathlib.Path.home() / part


def refuse(folder, trial):
    """The two refusals that need no frozen file: a gate of the trial not met, then a scored call already made."""
    for gate in GATES:
        if (trial or {}).get("gates", {}).get(gate) is not True:
            raise ValueError(f"refused, gate not met: {gate}")
    for name in SCORED:
        if (pathlib.Path(folder) / "local" / name).exists():
            raise ValueError(f"refused, a scored call exists: {name}")


def make_freeze(folder, repo, export_list, trial, helpers):
    """The content of freeze.json; `helpers` is {role: helper name}. Writes nothing."""
    folder = pathlib.Path(folder)
    refuse(folder, trial)
    files = {name: _hash(folder / name) for name in _frozen(folder)}
    for name, digest in files.items():
        if not digest:
            raise ValueError(f"refused, missing frozen file: {name}")
    entries = notes._git(repo, "ls-tree", "HEAD").splitlines()
    kept = "".join(f"{line}\n" for line in entries if not line.endswith("\t.dev"))
    tree = subprocess.run(["git", "-C", str(repo), "mktree"], input=kept, check=True, capture_output=True, text=True)
    seats = {}
    for role, name in helpers.items():
        definition = _definition(repo, name)
        text = definition.read_text(encoding="utf-8")
        head = dict(line.split(": ", 1) for line in text.split("\n---", 1)[0].splitlines() if ": " in line)
        seats[role] = {"name": name, "definition_sha256": _hash(definition), "model": head.get("model", ""),
                       "effort": head.get("effort", ""), "served_model": trial["served_models"][role]}
    return {"files": files, "export_sha256": _sha(export_text(export_list).encode()),
            "commit": notes._git(repo, "rev-parse", "HEAD").strip(), "tree": tree.stdout.strip(), "helpers": seats}


def check(folder, repo, export_dir, served=None):
    """Empty text when the freeze still holds, else the first difference by name; the served model is looked at last."""
    folder, export_dir = pathlib.Path(folder), pathlib.Path(export_dir)
    freeze = json.loads((folder / "freeze.json").read_text(encoding="utf-8"))
    for name, digest in freeze["files"].items():
        if _hash(folder / name) != digest:
            return f"frozen file differs or is missing: {name}"
    changed = notes._git(repo, "diff", "--name-only", "--no-renames", freeze["tree"], "--", ":(top)",
                         ":(exclude,top).dev")
    if changed:
        return f"tracked file differs: {changed.splitlines()[0]}"
    now = sorted((path.relative_to(export_dir).as_posix(), _hash(path))
                 for path in export_dir.rglob("*") if path.is_file())
    if _sha(export_text(now).encode()) != freeze["export_sha256"]:
        saved = json.loads((folder / "local" / "export-list.json").read_text(encoding="utf-8"))
        differs = sorted({tuple(each) for each in saved} ^ set(now))
        return f"export file differs: {differs[0][0] if differs else 'the saved export list'}"
    for seat in freeze["helpers"].values():
        if _hash(_definition(repo, seat["name"])) != seat["definition_sha256"]:
            return f"helper definition differs: {seat['name']}"
    frozen = {seat["served_model"] for seat in freeze["helpers"].values()}
    return next((f"served model differs: {each}" for each in served or () if each not in frozen), "")


def void(folder):
    """Move every output of a run into the next free local/void-<n>/; the issue snapshot stays. Its name."""
    folder, number = pathlib.Path(folder), 1
    local = folder / "local"
    while (local / f"void-{number}").exists():
        number += 1
    into = local / f"void-{number}"
    into.mkdir(parents=True)
    outputs = [local / name for name in ("replies", "rows", "drafts", "packets", "export-list.json")]
    outputs += [*local.glob("result-*"), *(folder / name for name in ("freeze.json", "result.md", "result.json"))]
    for path in outputs:
        if path.exists():
            path.rename(into / path.name)
    return into.name


def voids(folder):
    """(name, mark) of every void folder in order: `scored` when it holds a usage file of stage 1 or 2."""
    found = sorted((pathlib.Path(folder) / "local").glob("void-*"), key=lambda path: int(path.name[5:]))
    return [(path.name, "scored" if any((path / name).exists() for name in SCORED) else "no scored call")
            for path in found]
