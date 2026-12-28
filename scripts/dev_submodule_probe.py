#!/usr/bin/env python3
"""Observe how git behaves with a `.dev` submodule, in throwaway repositories (issue 1442).

Everything is built in one temporary directory that is removed on exit. Git's global
and system configuration are replaced, so the run sees no hooks or settings of the
machine. `--keep DIR` builds the three worktrees used for the `orca worktree rm`
observation in DIR (which must not exist) and leaves them there.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

CONFIG = """[user]
\tname = probe
\temail = probe@example.invalid
[init]
\tdefaultBranch = integration
[protocol "file"]
\tallow = always
"""


class Lab:
    """One parent repository whose second commit turns `.dev/` into a submodule."""

    def __init__(self, root: Path):
        self.root = root
        root.mkdir(parents=True)
        config = root / "gitconfig"
        config.write_text(CONFIG)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=str(config), GIT_CONFIG_SYSTEM=os.devnull)
        self.main = root / "main"
        self._build()

    def git(self, where: Path, *args: str, check: bool = True) -> str:
        done = subprocess.run(
            ["git", "-C", str(where), *args],
            env=self.env,
            capture_output=True,
            text=True,
        )
        if check and done.returncode:
            raise RuntimeError(f"git {args} in {where}: {done.stderr}")
        return done.stdout.strip()

    def run(self, where: Path, *cmd: str) -> int:
        """Print the command, exit code and output."""
        done = subprocess.run(
            list(cmd),
            cwd=where,
            env=self.env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        shown = where.relative_to(self.root)
        print(f"$ (cd {shown} && {' '.join(cmd)})".replace(str(self.root), "<tmp>"))
        print(f"exit {done.returncode}")
        if done.stdout.strip():
            print(done.stdout.rstrip().replace(str(self.root), "<tmp>"))
        return done.returncode

    def write(self, path: Path, text: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def commit(self, where: Path, message: str) -> None:
        self.git(where, "add", "-A")
        self.git(where, "commit", "-q", "-m", message)

    def _build(self) -> None:
        for bare in ("dev.git", "parent.git"):
            self.git(self.root, "init", "-q", "--bare", bare)
        seed = self.root / "seed"
        self.git(self.root, "clone", "-q", "dev.git", "seed")
        self.write(seed / "tasks/a.md", "task a\n")
        self.write(seed / "decide/shadow/r.json", "{}\n")
        self.write(seed / ".gitignore", "*.log\n")
        self.commit(seed, "dev content")
        self.git(seed, "push", "-q", "origin", "integration")

        self.git(self.root, "clone", "-q", "parent.git", "main")
        self.write(self.main / "code.py", "x = 1\n")
        self.write(self.main / ".dev/tasks/a.md", "task a\n")
        self.commit(self.main, "plain .dev folder")
        self.plain = self.git(self.main, "rev-parse", "HEAD")
        self.git(self.main, "rm", "-r", "-q", ".dev")
        self.git(
            self.main, "submodule", "add", "-q", str(self.root / "dev.git"), ".dev"
        )
        self.commit(self.main, ".dev becomes a submodule")
        self.git(self.main, "push", "-q", "origin", "integration")

    def worktree(self, name: str, fetch: bool = True) -> Path:
        path = self.root / name
        self.git(self.main, "worktree", "add", "-q", "-b", name, str(path))
        if fetch:
            self.git(path, "submodule", "update", "-q", "--init", ".dev")
        return path

    def modules(self, name: str) -> Path:
        return self.main / ".git/worktrees" / name / "modules/.dev"

    def unpushed(self, wt: Path) -> None:
        """A commit on the detached head, one on a local branch, and a stash."""
        dev = wt / ".dev"
        self.write(dev / "tasks/branch.md", "on a branch\n")
        self.git(dev, "checkout", "-q", "-b", "side")
        self.commit(dev, "only-on-side")
        self.git(dev, "checkout", "-q", "--detach", "origin/integration")
        self.write(dev / "tasks/detached.md", "detached\n")
        self.commit(dev, "only-detached")
        self.write(dev / "tasks/a.md", "stashed\n")
        self.git(dev, "stash", "push", "-q", "-m", "only-stash")

    def pushed_elsewhere(self, wt: Path) -> None:
        dev = wt / ".dev"
        self.write(dev / "tasks/pushed.md", "pushed\n")
        self.commit(dev, "pushed, not recorded")
        self.git(dev, "push", "-q", "origin", "HEAD:refs/heads/other")

    def delete(self, path: Path) -> None:
        print(f"$ rm -rf {path.relative_to(self.root)}")
        shutil.rmtree(path)

    def rmdir(self, path: Path) -> None:
        print(f"$ rmdir {path.relative_to(self.root)}")
        path.rmdir()

    def ls(self, path: Path) -> None:
        shown = str(path.relative_to(self.root))
        if not path.exists():
            print(f"ls {shown}: does not exist")
        else:
            names = sorted(p.name for p in path.iterdir())
            print(f"ls {shown}: {' '.join(names) if names else '(empty)'}")


# ---------------------------------------------------------------- cases


def new_worktree(lab: Lab) -> None:
    wt = lab.worktree("wt", fetch=False)
    lab.ls(wt / ".dev")
    lab.run(wt, "git", "submodule", "status")


def unfetched_plain_files(lab: Lab) -> None:
    wt = lab.worktree("wt", fetch=False)
    lab.write(wt / ".dev/tasks/new.md", "plain\n")
    lab.write(wt / ".dev/x.log", "plain\n")
    lab.run(wt, "git", "status", "--porcelain")
    lab.run(wt, "git", "status", "--porcelain", "--ignored")
    lab.run(wt, "git", "clean", "-ndx")
    lab.run(wt, "git", "worktree", "remove", str(wt))
    lab.ls(wt / ".dev/tasks")


def remove_unfetched_and_fetched(lab: Lab) -> None:
    empty = lab.worktree("empty", fetch=False)
    lab.run(lab.main, "git", "worktree", "remove", str(empty))
    full = lab.worktree("full")
    lab.run(full, "git", "-C", ".dev", "rev-parse", "--git-dir")
    lab.run(lab.main, "git", "worktree", "remove", str(full))


def check_ignore(lab: Lab) -> None:
    for name, fetch in (("fetched", True), ("unfetched", False)):
        wt = lab.worktree(name, fetch=fetch)
        lab.write(wt / ".dev/y.log", "l\n")
        lab.run(wt, "git", "check-ignore", "-v", ".dev/y.log")
        lab.run(wt, "git", "check-ignore", "-v", ".dev/tasks/a.md")
    lab.run(lab.root / "fetched/.dev", "git", "check-ignore", "-v", "y.log")


def update_over_plain_files(lab: Lab) -> None:
    for name, rel in (("newfile", "tasks/new.md"), ("samename", "tasks/a.md")):
        wt = lab.worktree(name, fetch=False)
        lab.write(wt / ".dev" / rel, "local\n")
        lab.run(wt, "git", "submodule", "update", "--init", ".dev")
        lab.ls(wt / ".dev/tasks")


def show_from_parent(lab: Lab) -> None:
    lab.run(lab.main, "git", "show", "HEAD:.dev/tasks/a.md")
    lab.run(lab.main, "git", "ls-tree", "HEAD", ".dev")


def merge_plain_change(lab: Lab) -> None:
    lab.git(lab.main, "worktree", "add", "-q", "-b", "old", "../old", lab.plain)
    old = lab.root / "old"
    lab.write(old / ".dev/tasks/a.md", "changed on the old branch\n")
    lab.commit(old, "change a tracked .dev file")
    lab.run(old, "git", "merge", "--no-edit", "integration")
    lab.run(old, "git", "status", "--porcelain")
    lab.ls(old / ".dev")


def take_commit_with_local_changes(lab: Lab) -> None:
    for name in ("modified", "staged"):
        lab.git(lab.main, "worktree", "add", "-q", "-b", name, f"../{name}", lab.plain)
        wt = lab.root / name
        lab.write(wt / ".dev/tasks/a.md", "local edit\n")
        if name == "staged":
            lab.git(wt, "add", ".dev/tasks/a.md")
        lab.run(wt, "git", "merge", "--ff-only", "integration")
        lab.run(wt, "git", "status", "--porcelain")


def removal_commands(lab: Lab) -> None:
    keeper = lab.worktree("keeper")
    candidates = {
        "deinit": ("git", "submodule", "deinit", ".dev"),
        "deinit-f": ("git", "submodule", "deinit", "-f", ".dev"),
        "rm-folder": ("rm", "-rf", ".dev"),
    }
    for name, cmd in candidates.items():
        print(f"-- candidate: {name}")
        wt = lab.worktree(name)
        lab.run(lab.main, "git", "config", "--get-regexp", "^submodule")
        lab.run(wt, *cmd)
        lab.run(lab.main, "git", "config", "--get-regexp", "^submodule")
        lab.ls(wt / ".dev")
        lab.ls(lab.modules(name))
        lab.run(lab.main, "git", "worktree", "remove", str(wt))
        lab.run(keeper, "git", "submodule", "status")


def clean_fetched(lab: Lab) -> None:
    wt = lab.worktree("wt")
    lab.write(wt / ".dev/tasks/new.md", "u\n")
    lab.write(wt / ".dev/z.log", "i\n")
    for flags in ("-ndx", "-fdx", "-ffdx"):
        lab.run(wt, "git", "clean", flags)
        lab.ls(wt / ".dev")
        lab.ls(wt / ".dev/tasks")


def toplevel(lab: Lab) -> None:
    for name, fetch in (("fetched", True), ("unfetched", False)):
        wt = lab.worktree(name, fetch=fetch)
        lab.run(wt, "git", "-C", ".dev", "rev-parse", "--show-toplevel")


def main_and_inside(lab: Lab) -> None:
    wt = lab.worktree("wt")
    lab.write(wt / ".dev/tasks/new.md", "needle\n")
    for where, path in ((wt, ".dev/tasks"), (wt / ".dev", "tasks")):
        lab.run(where, "git", "ls-files", "--", path)
        lab.run(where, "git", "log", "--oneline", "--", path)
        lab.run(where, "git", "grep", "task a", "--", path)
        lab.run(where, "git", "add", "--", path)
        lab.run(where, "git", "status", "--porcelain")


def stage_inside_only(lab: Lab) -> None:
    wt = lab.worktree("wt")
    lab.write(wt / ".dev/tasks/new.md", "n\n")
    lab.run(wt / ".dev", "git", "add", "--", "tasks/new.md")
    lab.run(wt / ".dev", "git", "status", "--porcelain")
    lab.run(wt, "git", "diff", "--cached", "--name-only")
    lab.run(wt, "git", "status", "--porcelain")


def status_states(lab: Lab) -> None:
    other = lab.worktree("elsewhere")
    lab.pushed_elsewhere(other)
    print("-- .dev at another commit than recorded, everything pushed")
    lab.run(other, "git", "status", "--porcelain")
    lab.run(other, "git", "submodule", "status")
    print("-- the moved pointer staged")
    lab.git(other, "add", ".dev")
    lab.run(other, "git", "status", "--porcelain")
    print("-- untracked file inside a fetched .dev")
    wt = lab.worktree("untracked")
    lab.write(wt / ".dev/tasks/new.md", "u\n")
    lab.run(wt, "git", "status", "--porcelain")
    lab.run(wt, "git", "status", "--porcelain", "--ignore-submodules=all")


def merge_base_read(lab: Lab) -> None:
    wt = lab.worktree("wt")
    base = lab.git(wt, "merge-base", "HEAD", "origin/integration")
    lab.run(wt, "git", "rev-parse", f"{base}:.dev")
    recorded = lab.git(wt, "rev-parse", f"{base}:.dev")
    lab.run(wt / ".dev", "git", "show", f"{recorded}:tasks/a.md")
    print("-- a recorded commit this checkout has never fetched")
    lab.run(wt / ".dev", "git", "cat-file", "-e", "0" * 39 + "1")


def removal_sequence(lab: Lab) -> None:
    keeper = lab.worktree("keeper")
    states = {
        "clean": lambda wt: None,
        "pushed-elsewhere": lab.pushed_elsewhere,
        "unpushed": lab.unpushed,
    }
    for name, prepare in states.items():
        print(f"-- state: {name}")
        wt = lab.worktree(name)
        prepare(wt)
        if lab.run(wt, "git", "submodule", "deinit", ".dev"):
            lab.run(wt, "git", "submodule", "deinit", "-f", ".dev")
        if lab.run(lab.main, "git", "worktree", "remove", str(wt)):
            print("remove that worktree's modules/.dev only")
            lab.delete(lab.modules(name))
            parent = lab.modules(name).parent
            if not any(parent.iterdir()):
                lab.rmdir(parent)
            lab.run(lab.main, "git", "worktree", "remove", str(wt))
        lab.run(keeper, "git", "submodule", "status")


def restore(lab: Lab, bundle: str, name: str, saved: dict[str, str]) -> None:
    """Clone anew, fetch the bundle, drop what no ref holds, then ask for each commit."""
    lab.run(lab.root, "git", "bundle", "list-heads", bundle)
    lab.run(lab.root, "git", "clone", "-q", "dev.git", name)
    fresh = lab.root / name
    lab.run(fresh, "git", "fetch", "-q", bundle, "refs/*:refs/saved/*")
    lab.run(fresh, "git", "reflog", "expire", "--expire=now", "--all")
    lab.run(fresh, "git", "gc", "-q", "--prune=now")
    for label, sha in saved.items():
        print(f"-- {label}")
        lab.run(fresh, "git", "cat-file", "-t", sha)


def bundle_after_deinit(lab: Lab) -> None:
    wt = lab.worktree("wt")
    lab.unpushed(wt)
    dev = wt / ".dev"
    detached = lab.git(dev, "rev-parse", "HEAD")
    reflog_only = []
    for number in (1, 2):
        lab.write(dev / f"tasks/gone{number}.md", "reset away\n")
        lab.commit(dev, f"only-reflog-{number}")
        reflog_only.append(lab.git(dev, "rev-parse", "HEAD"))
        lab.git(dev, "reset", "-q", "--hard", "HEAD~1")
    lab.write(dev / "tasks/a.md", "stashed again\n")
    lab.git(dev, "stash", "push", "-q", "-m", "newer-stash")
    saved = {
        "only-on-side": lab.git(dev, "rev-parse", "side"),
        "only-detached": detached,
        "only-reflog-1": reflog_only[0],
        "only-reflog-2": reflog_only[1],
        "older stash": lab.git(dev, "rev-parse", "stash@{1}"),
        "newer stash": lab.git(dev, "rev-parse", "stash@{0}"),
    }
    lab.run(wt, "git", "submodule", "deinit", "-f", ".dev")
    lab.ls(wt / ".dev")
    where = lab.modules("wt")
    gitdir = ("git", f"--git-dir={where}")
    lab.run(lab.root, *gitdir, "log", "--all", "--oneline")
    lab.run(lab.root, *gitdir, "log", "-g", "--all", "--format=%h %gs %s")
    lab.run(lab.root, *gitdir, "stash", "list")
    print("-- the same reads with the gone work tree overridden")
    over = (*gitdir, "-c", "core.worktree=.")
    lab.run(where, *over, "log", "--all", "--oneline")
    lab.run(where, *over, "stash", "list")
    scope = ("--all", "--reflog", "HEAD", "--not", "--remotes")
    print("-- bundle of the refs and reflog as they are")
    plain = str(lab.root / "plain.bundle")
    lab.run(where, *over, "bundle", "create", plain, *scope)
    restore(lab, plain, "restored-plain", saved)
    print("-- bundle after giving every such commit a temporary ref name")
    lab.run(where, *over, "rev-list", "--all", "--reflog", "--not", "--remotes")
    for sha in lab.git(
        where, *over[1:], "rev-list", "--all", "--reflog", "--not", "--remotes"
    ).split():
        lab.run(where, *over, "update-ref", f"refs/probe-saved/{sha}", sha)
    named = str(lab.root / "named.bundle")
    lab.run(where, *over, "bundle", "create", named, *scope)
    restore(lab, named, "restored-named", saved)


def remove_without_deinit(lab: Lab) -> None:
    keeper = lab.worktree("keeper")
    for name in ("gitdir-only", "folder-and-gitdir", "emptied-folder-and-gitdir"):
        print(f"-- drop: {name}")
        wt = lab.worktree(name)
        if name != "gitdir-only":
            lab.delete(wt / ".dev")
        if name == "emptied-folder-and-gitdir":
            print(f"$ mkdir {name}/.dev")
            (wt / ".dev").mkdir()
        lab.delete(lab.modules(name))
        lab.rmdir(lab.modules(name).parent)
        lab.run(wt, "git", "status", "--porcelain")
        lab.run(lab.main, "git", "worktree", "remove", str(wt))
        lab.run(lab.main, "git", "config", "--get-regexp", "^submodule")
        lab.run(keeper, "git", "submodule", "status")


def deinit_reaches_other_worktrees(lab: Lab) -> None:
    keeper = lab.worktree("keeper")
    lab.write(keeper / ".dev/tasks/k.md", "unsaved\n")
    other = lab.worktree("other")
    lab.git(other, "submodule", "deinit", "-q", ".dev")
    print("-- another worktree after that deinit")
    lab.run(keeper, "git", "submodule", "status")
    lab.run(keeper, "git", "status", "--porcelain")
    lab.run(keeper, "git", "-C", ".dev", "status", "--porcelain")
    print("-- registering again")
    lab.run(lab.main, "git", "submodule", "init", ".dev")
    lab.run(lab.main, "git", "config", "--get-regexp", "^submodule")
    lab.run(keeper, "git", "submodule", "status")


def module_reads(lab: Lab) -> None:
    """What the worktree cleanup script (part 02, task 2) reads from a deinited modules/.dev."""
    wt = lab.worktree("wt")
    dev = wt / ".dev"
    lab.write(dev / "tasks/gone.md", "gone\n")
    lab.commit(dev, "on a branch later deleted")
    lab.git(dev, "push", "-q", "origin", "HEAD:refs/heads/gone")
    lab.git(wt, "submodule", "deinit", "-q", "-f", ".dev")
    module = lab.modules("wt")
    prefix = ("git", f"--git-dir={module}", "-c", "core.worktree=.")
    staged = (*prefix, "diff-index", "--cached", "--quiet", "HEAD")
    unpushed = (*prefix, "rev-list", "--count", "--all", "--not", "--remotes=origin")
    lab.run(module, *staged)
    lab.run(module, *unpushed)
    lab.git(lab.root / "dev.git", "branch", "-q", "-D", "gone")
    print("-- the branch is deleted on the remote")
    lab.run(module, *unpushed)
    lab.run(module, *prefix, "fetch", "--prune", "origin")
    lab.run(module, *unpushed)
    print("-- a staged change left in the module's index")
    lab.run(module, *prefix, "update-index", "--force-remove", "tasks/a.md")
    lab.run(module, *staged)
    print("-- the parent diff with .dev left out")
    lab.write(wt / "code.py", "x = 2\n")
    lab.run(wt, "git", "diff", "--name-only", "HEAD", "--", ".", ":(exclude).dev")


def staged_pointer(lab: Lab) -> None:
    """A .dev commit pushed, then `git add .dev` in the parent without committing."""
    for name, unstage in (("kept-staged", False), ("unstaged", True)):
        print(f"-- {name}")
        wt = lab.worktree(name)
        lab.pushed_elsewhere(wt) if not unstage else lab.git(
            wt / ".dev", "checkout", "-q", "--detach", "origin/other"
        )
        lab.git(wt, "add", ".dev")
        if unstage:
            lab.run(wt, "git", "restore", "--staged", "--", ".dev")
        lab.run(wt, "git", "submodule", "deinit", "-f", ".dev")
        lab.delete(lab.modules(name))
        lab.rmdir(lab.modules(name).parent)
        lab.run(lab.main, "git", "worktree", "remove", str(wt))


def dev_default_branch_and_verify(lab: Lab) -> None:
    """The cleanup script reads origin/HEAD in .dev and verifies its bundle in modules/.dev."""
    wt = lab.worktree("wt")
    dev = wt / ".dev"
    lab.run(dev, "git", "rev-parse", "--abbrev-ref", "origin/HEAD")
    lab.write(dev / "tasks/v.md", "v\n")
    lab.commit(dev, "unpushed")
    lab.git(wt, "submodule", "deinit", "-q", "-f", ".dev")
    module = lab.modules("wt")
    prefix = ("git", f"--git-dir={module}", "-c", "core.worktree=.")
    file = str(lab.root / "c22.bundle")
    refs = ("--all", "--reflog", "HEAD", "--not", "--remotes=origin")
    lab.run(module, *prefix, "bundle", "create", file, *refs)
    lab.run(module, *prefix, "bundle", "verify", file)


CASES = (
    ("C01", "new worktree: is the submodule fetched", new_worktree),
    (
        "C02",
        "plain files in an unfetched .dev: status, clean, remove",
        unfetched_plain_files,
    ),
    (
        "C03",
        "unforced worktree remove, unfetched and fetched",
        remove_unfetched_and_fetched,
    ),
    ("C04", "check-ignore on a path inside .dev", check_ignore),
    (
        "C05",
        "submodule update when .dev already holds plain files",
        update_over_plain_files,
    ),
    ("C06", "git show HEAD:.dev/<file> in the parent", show_from_parent),
    (
        "C07",
        "merge: plain-folder change against the submodule commit",
        merge_plain_change,
    ),
    (
        "C08",
        "commands that drop one worktree's checkout, then remove",
        removal_commands,
    ),
    ("C09", "git clean with files inside a fetched submodule", clean_fetched),
    (
        "C10",
        "modified or staged .dev files take the submodule commit",
        take_commit_with_local_changes,
    ),
    ("C11", "rev-parse --show-toplevel inside .dev", toplevel),
    (
        "C12",
        "ls-files, log, grep, add from the parent and from inside",
        main_and_inside,
    ),
    ("C13", "staging exact paths inside .dev only", stage_inside_only),
    ("C14", "status for another commit, moved pointer, untracked", status_states),
    ("C15", "read the commit recorded at the merge base", merge_base_read),
    ("C16", "deinit, drop modules/.dev, remove, per state", removal_sequence),
    ("C17", "bundle unpushed work from modules/.dev after deinit", bundle_after_deinit),
    ("C18", "drop modules/.dev without deinit, then remove", remove_without_deinit),
    (
        "C19",
        "what one worktree's deinit does to the others",
        deinit_reaches_other_worktrees,
    ),
    (
        "C20",
        "reads from a deinited modules/.dev, and a diff without .dev",
        module_reads,
    ),
    ("C21", "a staged .dev pointer, then remove", staged_pointer),
    (
        "C22",
        "the .dev default branch, and bundle verify in modules/.dev",
        dev_default_branch_and_verify,
    ),
)


def keep(target: Path) -> None:
    lab = Lab(target)
    lab.worktree("fetched")
    wt = lab.worktree("deinited")
    lab.git(wt, "submodule", "deinit", "-q", "-f", ".dev")
    cleared = lab.worktree("cleared")
    lab.git(cleared, "submodule", "deinit", "-q", ".dev")
    shutil.rmtree(lab.modules("cleared"))
    lab.modules("cleared").parent.rmdir()
    lab.git(lab.main, "submodule", "init", "-q", ".dev")
    print(f"parent repository: {lab.main}")
    print(f"worktree with a fetched .dev: {target / 'fetched'}")
    print(f"worktree whose .dev checkout was dropped with deinit -f only: {wt}")
    print(f"worktree with the checkout and its modules/.dev removed: {cleared}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--keep", type=Path, help="build the orca fixtures here")
    args = parser.parse_args()
    if args.keep:
        keep(args.keep.resolve())
        return
    subprocess.run(["git", "--version"], check=True)
    with tempfile.TemporaryDirectory(prefix="dev-submodule-probe-") as tmp:
        print(f"TMPDIR {tmp}", flush=True)
        for number, title, case in CASES:
            print(f"\n=== {number}: {title}", flush=True)
            case(Lab(Path(tmp).resolve() / number))
            print(f"=== {number} done", flush=True)


if __name__ == "__main__":
    main()
