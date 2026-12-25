"""Cases of the "remove first" experiment (issue 1670): which past tasks are replayed, and their snapshots."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

from superclaude.cli.review.decide.eval.runner_env import (
    atomic_write,
    seeded,
    sha256_file,
)

ROOT = Path(__file__).resolve().parents[3]
CODE = (".py", ".sh", ".js", ".ts")
ROLES = ("start", "failed", "accepted")
LEDGERS = (".dev/tasks/done/*/progress.md", ".dev/tasks/to-do/*/progress.md",
           ".dev/implement/*/progress.md", ".dev/implement/*/ledger.md")
ID = r"[0-9A-Za-z.-]+"
# fixed author, committer and date: the one commit of an export is the same every time
WHO = {f"GIT_{role}_{key}": value for role in ("AUTHOR", "COMMITTER")
       for key, value in (("NAME", "exp-subtract-first"), ("EMAIL", "exp@invalid"), ("DATE", "2026-01-01T00:00:00Z"))}


def git(repo: Path, *args: str, data: bytes | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(repo), *args], input=data, capture_output=True, check=False,
                          env={**os.environ, **WHO})


def kinds(repo: Path, shas: list[str]) -> dict[str, str]:
    """Object type of each id in `repo` (`tree`, another type, or `missing`), asked in one call."""
    done = git(repo, "cat-file", "--batch-check", data="".join(f"{s}\n" for s in sorted(set(shas))).encode())
    return {line.split()[0]: line.split()[1] for line in done.stdout.decode().splitlines()}


def census(root: Path) -> list[dict]:
    """One row per past task that reached a third attempt, read from the ledgers under `root`."""
    rows = []
    for led in sorted((p for g in LEDGERS for p in root.glob(g)), key=lambda p: p.as_posix()):
        lines = led.read_text(errors="replace").splitlines()
        pkg = led.parent
        retries = pkg / "artifacts" / "retries" if "tasks" in led.relative_to(root).parts else pkg / "retries"
        starts = [(i, m.group(1), m.group(2)) for i, line in enumerate(lines)
                  if (m := re.match(rf"T({ID}): start sha=([0-9a-f]{{40}})", line))]
        for i, line in enumerate(lines):
            m = re.match(rf"T({ID}): retry n=3 step=open checkpoint=([0-9a-f]{{40}})", line)
            before = [s for s in starts if m and s[1] == m.group(1) and s[0] < i]
            if not before:
                continue
            tid, failed = m.group(1), m.group(2)
            si, _, start = before[-1]
            end = next((s[0] for s in starts if s[1] == tid and s[0] > i), len(lines))
            own = [x for x in lines[si:end] if x.startswith(f"T{tid}: ")]
            done = [x for x in own if x.startswith(f"T{tid}: complete ")]
            found = re.search(r" files=(\S*)", done[-1]) if done else None
            files = found.group(1).split(",") if found else []
            accepted = next((s[2] for s in starts if s[0] > si and s[1] != tid), None)
            brief = retries / f"T{tid}_brief-3.md"
            rows.append(dict(
                pkg=pkg.name, task=tid, start=start, failed=failed, accepted=accepted,
                halts=[h.group(1) for x in own if " halt " in x and (h := re.search(r"reason=(\S+)", x))],
                # the task's own lines only: a ruling on another task may mention this one
                ruling=any("Ruling" in x and "no Ruling recorded" not in x for x in own),
                complete=bool(done), files=files,
                src_code=any(f.endswith(CODE) and not f.startswith("tests/") for f in files),
                tests=any(f.startswith("tests/") for f in files),
                review2=(retries / f"T{tid}" / "review-2.md").exists(),
                ac_block=brief.exists() and "Acceptance criteria:" in brief.read_text(errors="replace"),
            ))
    types = kinds(root, [r[role] for r in rows for role in ROLES if r[role]])
    for r in rows:
        r.update({f"{role}_t": types.get(r[role], "missing") if r[role] else "none" for role in ROLES})
    return rows


def eligible(census_rows: list[dict]) -> list[dict]:
    """Selection rule of specification section 5.5. It reads nothing about how many attempts a task needed."""
    return [r for r in census_rows
            if r["src_code"] and r["accepted_t"] == "tree" and r["tests"] and not r["halts"] and not r["ruling"]
            and r["start_t"] == "tree" and r["failed_t"] == "tree"]


def draw(rows: list[dict], seed: str, cap: int = 2) -> dict:
    """Seeded order of the case ids, at most `cap` per package: 12 scored, 2 pilot, the rest reserve."""
    package = {f"{r['pkg']}/T{r['task']}": r["pkg"] for r in rows}
    taken: Counter = Counter()
    order = []
    for case_id in seeded(seed, package):
        if taken[package[case_id]] < cap:
            taken[package[case_id]] += 1
            order.append(case_id)
    if len(order) < 14:
        raise ValueError(f"only {len(order)} cases remain after the cap of {cap} per package; 14 are needed")
    return {"order": order, "scored": order[:12], "pilot": order[12:14], "reserve": order[14:]}


def listing(repo: Path, tree_id: str) -> list[tuple[str, str]]:
    """(type, id) of the tree and of every tree and file object below it. Submodule links are skipped."""
    done = git(repo, "ls-tree", "-r", "-t", "-z", tree_id)
    if done.returncode:
        raise ValueError(f"tree {tree_id} cannot be listed in {repo}: {done.stderr.decode().strip()}")
    below = [entry.split(b"\t")[0].decode().split()[1:] for entry in done.stdout.split(b"\0") if entry]
    return [("tree", tree_id), *((kind, sha) for kind, sha in below if kind != "commit")]


def load(archive: Path, dest: Path) -> None:
    """Make `dest` a new repository that holds the objects of `archive` and nothing else."""
    made = git(Path("."), "init", "-q", str(dest))
    read = made if made.returncode else git(dest, "index-pack", "--stdin", data=archive.read_bytes())
    if read.returncode:
        raise ValueError(f"archive {archive} cannot be loaded: {read.stderr.decode().strip()}")


def unproven(archive: Path, tree_id: str) -> str | None:
    """Why `archive` is not a complete copy of the tree, or None when it is.

    The archive is loaded into a new empty repository and the whole tree is walked there: the ids come
    from a listing made in that repository, and each must be present with the listed type.
    """
    with tempfile.TemporaryDirectory() as tmp:
        try:
            load(archive, Path(tmp))
            want = listing(Path(tmp), tree_id)
        except ValueError as err:
            return str(err)
        have = kinds(Path(tmp), [sha for _, sha in want])
    bad = [f"{sha} is {have.get(sha, 'missing')}, not {kind}" for kind, sha in want if have.get(sha) != kind]
    return "; ".join(bad[:5]) or None


def save(case: dict, private: Path, repo: Path = ROOT) -> dict:
    """Write one archive per snapshot of the case; return {role: {"tree", "sha256", "size"}} (FR-1)."""
    name = f"{case['package']}/T{case['task']}"
    types = kinds(repo, [case[role] for role in ROLES])
    for role in ROLES:
        if types.get(case[role]) != "tree":
            raise ValueError(f"case {name}: the {role} snapshot {case[role]} is not a tree in {repo} "
                             f"({types.get(case[role], 'missing')}); nothing written for this case")
    out = {}
    for role in ROLES:
        tree_id = case[role]
        path = private / "archives" / f"{tree_id}.pack"
        if not path.exists():
            wanted = "".join(f"{sha}\n" for _, sha in listing(repo, tree_id)).encode()
            packed = git(repo, "pack-objects", "--stdout", data=wanted)
            if packed.returncode:
                raise ValueError(f"case {name}: tree {tree_id} cannot be packed: {packed.stderr.decode().strip()}")
            atomic_write(path, packed.stdout)
        problem = unproven(path, tree_id)
        if problem:
            path.unlink()
            raise ValueError(f"case {name}: archive {path} is not a complete copy of tree {tree_id} and was "
                             f"removed: {problem}")
        out[role] = {"tree": tree_id, "sha256": sha256_file(path), "size": path.stat().st_size}
    return out


def export(archive: Path, tree_id: str, dest: Path) -> Path:
    """Make `dest` a new repository with exactly one commit of the snapshot, checked out (FR-3)."""
    dest = dest.resolve()  # a link to an empty folder: work on the folder, so the cleanup below leaves the link
    if dest.is_file() or (dest.exists() and any(dest.iterdir())):
        raise ValueError(f"export folder {dest} is a file or is not empty; nothing was changed there")
    existed = dest.exists()
    try:
        load(archive, dest)
        made = git(dest, "commit-tree", tree_id, "-m", f"snapshot {tree_id}")
        commit = made.stdout.decode().strip()
        for step in (("update-ref", "HEAD", commit), ("reset", "-q", "--hard")):
            made = made if made.returncode else git(dest, *step)
        if made.returncode or git(dest, "rev-parse", "HEAD^{tree}").stdout.decode().strip() != tree_id:
            raise ValueError(f"archive {archive} does not restore to tree {tree_id}: {made.stderr.decode().strip()}")
    except Exception:
        shutil.rmtree(dest, ignore_errors=True)  # dest was empty or absent: leave it so, or a retry is refused
        if existed:
            dest.mkdir()
        raise
    return dest


def inputs(case: dict, root: Path = ROOT) -> dict:
    """What a replay of the case may see (FR-4): the task, the plan's constraints, the criteria of the third
    brief up to its steps, and the files of attempts 1 and 2. It reads only these files: the historical
    advice, the steps and the `differs-by:` and `pick:` lines of the third brief never reach a run."""
    name, task = f"{case['package']}/T{case['task']}", case["task"]
    pkg = next((p for p in (root / ".dev/tasks" / d / case["package"] for d in ("done", "to-do", "archive")) if p.is_dir()), None)
    plan = pkg / f"{case['package']}.md" if pkg else None
    if not plan or not plan.exists():
        raise ValueError(f"case {name}: no plan file under .dev/tasks/done, to-do or archive in {root}")

    def section(head: str) -> str:
        found = re.search(rf"^{head}.*?(?=^## |\Z)", plan.read_text(errors="replace"), re.S | re.M)
        return found.group(0).strip() if found else ""

    def text(*names: str) -> str | None:
        found = [p for p in (pkg / "artifacts/retries" / f"T{task}" / n for n in names) if p.exists()]
        return found[0].read_text(errors="replace") if found else None

    brief = pkg / "artifacts/retries" / f"T{task}_brief-3.md"
    lines = brief.read_text(errors="replace").splitlines() if brief.exists() else []
    first = next((i for i, x in enumerate(lines) if x.startswith("Acceptance criteria:")), len(lines))
    last = next((i for i, x in enumerate(lines) if i > first and x.lower().startswith("steps:")), None)
    block = lines[first:last] if last else []
    if not block or any(x.lower().startswith(("differs-by:", "pick:")) for x in block):
        raise ValueError(f"case {name}: {brief} has no 'Acceptance criteria:' block that ends cleanly at a steps line")
    task_text = section(rf"## Task {re.escape(task)}:")
    if not task_text:
        raise ValueError(f"case {name}: {plan} has no section '## Task {task}:'")
    return {"task_text": task_text, "constraints": section("## Constraints"), "criteria": "\n".join(block).strip(),
            "attempts": {str(n): {"review": text(f"review-{n}.md"), "extras": text(f"extras-{n}.log"),
                                  "attempt": text(f"attempt-{n}.diff", f"attempt-{n}.md")} for n in (1, 2)}}
