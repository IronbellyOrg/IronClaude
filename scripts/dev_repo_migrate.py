#!/usr/bin/env python3
"""Prepare the move of a project's `.dev` folder into its own repository (issue 1442).

Without --write it only reads and prints. With --write it also builds the new repository
in --out. It never changes the project, never uses the network, and only prints the
commands that create, push or untrack. Guide: docs/developer-guide/dev-repository-migration.md
"""

from __future__ import annotations

import argparse
import fnmatch
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

TEMPLATES = (
    Path(__file__).resolve().parent.parent / "docs/developer-guide/dev-repository"
)
TEMPLATE_TARGETS = (
    ("gitignore", ".gitignore"),
    ("pre-commit-config.yaml", ".pre-commit-config.yaml"),
    ("evidence-guard.yml", ".github/workflows/evidence-guard.yml"),
)
GUIDE = TEMPLATES.parent / "dev-repository-migration.md"
ARCHIVE_REF = "refs/archive/old-branches"


class Refusal(Exception):
    pass


def git(
    where: Path, *args: str, data: bytes | None = None, ok=(0,), index=None
) -> bytes:
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR")
    }
    env.update(GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0")
    if index:
        env["GIT_INDEX_FILE"] = str(index)
    done = subprocess.run(
        [
            "git",
            "-C",
            str(where),
            "-c",
            "core.fsmonitor=false",
            "-c",
            "core.hooksPath=/dev/null",
            *args,
        ],
        input=data,
        env=env,
        capture_output=True,
    )
    if done.returncode not in ok:
        raise Refusal(
            f"git {' '.join(args)} failed: {done.stderr.decode(errors='replace').strip()}"
        )
    return done.stdout


def text(where: Path, *args: str, **kw) -> str:
    return git(where, *args, **kw).decode("utf-8", "surrogateescape").strip()


def records(raw: bytes) -> list[str]:
    return [r.decode("utf-8", "surrogateescape") for r in raw.split(b"\0") if r]


def changes(root: Path, old: str, new: str) -> list[tuple[str, str, str, str]]:
    """(status, mode, object id, path) for every `.dev` entry that differs."""
    fields = records(
        git(
            root,
            "diff-tree",
            "-r",
            "-z",
            "--raw",
            "--no-renames",
            "--no-abbrev",
            "--no-ext-diff",
            "--no-textconv",
            old,
            new,
            "--",
            ".dev",
        )
    )
    out = []
    for meta, path in zip(fields[0::2], fields[1::2]):
        _, mode, _, sha, status = meta.split()
        out.append((status, mode, sha, path))
    return out


def check_project(repo: Path) -> Path:
    try:
        root = Path(text(repo, "rev-parse", "--show-toplevel"))
    except (Refusal, OSError):
        raise Refusal(f"{repo} is not a git repository with a checkout") from None
    if text(root, "rev-parse", "--is-shallow-repository") == "true":
        raise Refusal("the clone is shallow; fetch the full history first")
    if git(
        root,
        "config",
        "--get-regexp",
        r"^(extensions\.partialclone|remote\..*\.promisor)$",
        ok=(0, 1),
    ):
        raise Refusal(
            "the clone is partial (files are fetched on demand); use a full clone"
        )
    return root


def refuse_pointers(root: Path, commit: str, blobs: dict[str, str]) -> None:
    """A pointer stays a pointer whatever the attributes say, so look at the content too."""
    ids = "".join(sha + "\n" for sha in blobs).encode()
    sizes = git(
        root, "cat-file", "--batch-check=%(objectname) %(objectsize)", data=ids
    ).split(b"\n")
    for line in sizes:
        if line and int(line.split()[1]) < 1024:
            sha = line.split()[0].decode()
            if git(root, "cat-file", "blob", sha).startswith(
                b"version https://git-lfs.github.com/spec/"
            ):
                raise Refusal(
                    f"{blobs[sha]} at {commit[:10]} is a large file storage (LFS) pointer"
                )


def refuse_lfs(root: Path, commit: str, paths: list[str]) -> None:
    """Only a pointer is stored for these, so a copy would lose the content."""
    data = "".join(p + "\0" for p in paths).encode("utf-8", "surrogateescape")
    attrs = records(
        git(
            root,
            "check-attr",
            "-z",
            "--stdin",
            f"--source={commit}",
            "filter",
            data=data,
        )
    )
    for path, value in zip(attrs[0::3], attrs[2::3]):
        if value == "lfs":
            raise Refusal(
                f"{path} at {commit[:10]} is stored with large file storage (LFS)"
            )


def check_base(root: Path, ref: str) -> tuple[str, str]:
    """The base commit and its `.dev` tree, or a refusal."""
    commit = text(
        root,
        "rev-parse",
        "--verify",
        "--quiet",
        "--end-of-options",
        f"{ref}^{{commit}}",
        ok=(0, 1),
    )
    if not commit:
        raise Refusal(f"--base {ref} does not name a commit")
    entry = text(root, "ls-tree", commit, "--", ".dev").split()
    if not entry:
        raise Refusal(f".dev has no tracked file at {ref}")
    if entry[0] == "160000":
        raise Refusal(f".dev is already a submodule at {ref}")
    if entry[1] != "tree":
        raise Refusal(f".dev is not a folder at {ref}")
    files = records(git(root, "ls-tree", "-r", "-z", f"{commit}:.dev"))
    if any(f.startswith("160000 ") for f in files):
        raise Refusal(".dev holds a submodule entry")
    for name in (f.split("\t", 1)[1] for f in files):
        if (
            name.split("/")[0].lower() == ".github"
        ):  # would be live at the new repository's root
            raise Refusal(
                f".dev/{name} would run as a workflow or setting in the new repository; remove it first"
            )
    refuse_lfs(root, commit, [".dev/" + f.split("\t", 1)[1] for f in files])
    refuse_pointers(
        root, commit, {f.split()[2]: ".dev/" + f.split("\t", 1)[1] for f in files}
    )
    return commit, entry[2]


def checkouts(root: Path) -> list[dict[str, str]]:
    found: list[dict[str, str]] = []
    for line in git(root, "worktree", "list", "--porcelain", "-z").split(b"\0"):
        key, _, value = line.decode("utf-8", "surrogateescape").partition(" ")
        if key == "worktree":
            found.append({"path": value})
        elif key:
            found[-1][key] = value
    return [c for c in found if "bare" not in c]


def local_entries(
    trees: list[dict[str, str]],
) -> tuple[list[tuple[str, str]], list[str]]:
    entries, gone = [], []
    for tree in trees:
        path = Path(tree["path"])
        if not path.is_dir():
            gone.append(str(path))
            continue
        status = records(
            git(
                path,
                "status",
                "--porcelain=v1",
                "-z",
                "--ignored=matching",
                "--untracked-files=all",
                "--ignore-submodules=none",
                "--no-renames",
                "--",
                ".dev",
            )
        )
        for line in status:
            entries.append((f"local:{path}:{line[3:]}", f"status {line[:2].strip()}"))
        for line in records(git(path, "ls-files", "-v", "-z", "--", ".dev")):
            if line[0].islower() or line[0] == "S":
                entries.append(
                    (
                        f"local:{path}:{line[2:]}",
                        "marked assume-unchanged or skip-worktree",
                    )
                )
    return entries, gone


def stash_entries(root: Path) -> list[tuple[str, str]]:
    if not git(root, "rev-parse", "--verify", "--quiet", "refs/stash", ok=(0, 1)):
        return []
    entries = []
    for line in text(
        root, "log", "-g", "--no-show-signature", "--format=%H %P", "refs/stash"
    ).splitlines():
        stash, *parents = line.split()
        touched = changes(root, parents[0], stash) or (
            len(parents) > 1 and changes(root, parents[0], parents[1])
        )
        if not touched and len(parents) > 2:
            touched = git(root, "ls-tree", "-r", "-z", parents[2], "--", ".dev")
        if touched:
            entries.append((f"stash:{stash}", "stash holding .dev work"))
    return entries


def refs(root: Path, *patterns: str) -> list[tuple[str, str]]:
    """(short name, commit) for every branch ref that is not a symbolic ref."""
    lines = text(
        root,
        "for-each-ref",
        "--format=%(refname)%09%(objectname)%09%(symref)",
        *patterns,
    )
    out = []
    for line in lines.splitlines():
        name, sha, symref = (line.split("\t") + [""])[:3]
        if not symref:
            out.append(
                (name.removeprefix("refs/heads/").removeprefix("refs/remotes/"), sha)
            )
    return out


def merge_base(root: Path, base: str, tip: str) -> str:
    return text(root, "merge-base", base, tip, ok=(0, 1))


def branch_entries(
    root: Path, base: str, trees: list[dict[str, str]]
) -> list[tuple[str, str, str]]:
    """(key, tip, what to diff from) for every branch or detached head with `.dev` changes."""
    heads = refs(root, "refs/heads", "refs/remotes")
    heads += [(t["HEAD"], t["HEAD"]) for t in trees if "detached" in t and "HEAD" in t]
    empty = text(root, "hash-object", "-t", "tree", "--stdin", data=b"")
    found = []
    for name, tip in heads:
        fork = merge_base(root, base, tip)
        if not fork:
            found.append((f"branch:{name}", tip, empty))
        elif fork != tip and changes(root, fork, tip):
            found.append((f"branch:{name}", tip, fork))
    return found


def read_handling(path: str | None) -> list[tuple[str, str]]:
    if not path:
        return []
    rules = []
    for number, line in enumerate(
        Path(path).read_text(encoding="utf-8").splitlines(), 1
    ):
        if not line.strip() or line.startswith("#"):
            continue
        pattern, tab, what = line.partition("\t")
        if not tab or not what.strip():
            raise Refusal(f"{path}:{number}: expected KEY-or-pattern<TAB>handling text")
        rules.append((pattern, what.strip()))
    return rules


def handling_for(rules: list[tuple[str, str]], key: str) -> str | None:
    return next(
        (
            what
            for pattern, what in rules
            if key == pattern or fnmatch.fnmatchcase(key, pattern)
        ),
        None,
    )


def submodule_url(root: Path, dev_repo: str) -> str:
    origin = text(root, "config", "--get", "remote.origin.url", ok=(0, 1))
    owner = re.search(r"github\.com[:/]([^/]+)/[^/]+/?$", origin)
    new_owner, name = dev_repo.split("/")
    if owner and owner.group(1).lower() == new_owner.lower():
        return f"../{name}.git"
    return f"https://github.com/{dev_repo}.git"


def next_steps(
    root: Path,
    base: str,
    tree: str,
    dev_repo: str,
    out: str,
    commit: str,
    archive: bool,
) -> str:
    q = shlex.quote
    r, o = q(str(root)), out if out.startswith("<") else q(out)
    url = (
        submodule_url(root, dev_repo)
        if "<" not in dev_repo
        else "<url of the new repository>"
    )
    new = o + "/dev-repo"
    push_archive = (
        f" &&\ngit -C {new} push origin {ARCHIVE_REF}:{ARCHIVE_REF}" if archive else ""
    )
    status = "git status --porcelain --ignored --untracked-files=all -- .dev"
    return f"""# Steps a person runs

Run each block only after the one before it succeeded. A block stops at its first failing command.

## 1. Check again

No `local:` or `stash:` entry may be listed.

```sh
git -C {r} fetch --all --prune &&
python3 {q(str(Path(__file__).resolve()))} --repo {r} --base {q(base)}
```

## 2. Review the copied files

Read `.gitignore`, `.pre-commit-config.yaml` and `.github/workflows/evidence-guard.yml` in `{new}`.
The guard runs `IronbellyOrg/IronClaude` at a pinned commit. Carry over every ignore rule for a `.dev` path from
the project's top-level ignore files. Commit what you change there.

## 3. Create, push and read back

```sh
gh repo create {dev_repo} --private &&
git -C {new} remote add origin https://github.com/{dev_repo}.git &&
git -C {new} push -u origin main{push_archive} &&
git -C {new} ls-remote origin
```

## 4. Stop tracking `.dev` and add the submodule

Both `.dev` tree ids must still be `{tree}` (the project's tree, not the new repository's, which
also holds the copied files). Nothing may be staged, `.gitmodules` may hold no local edit, and the
status check must show nothing.

```sh
cd {r} &&
git fetch --all --prune &&
git diff --cached --quiet &&
test "$(git rev-parse {q(base)}:.dev)" = {tree} &&
git switch -c dev-submodule {q(base)} &&
test "$(git rev-parse HEAD:.dev)" = {tree} &&
test -z "$({status})" &&
test -z "$(git status --porcelain --ignored --untracked-files=all -- .gitmodules)" &&
git rm -r --cached -q .dev &&
git config -f .gitmodules submodule..dev.path .dev &&
git config -f .gitmodules submodule..dev.url {q(url)} &&
git config -f .gitmodules submodule..dev.update none &&
git update-index --add --cacheinfo "160000,$(git -C {new} rev-parse HEAD),.dev" &&
git add .gitmodules &&
git commit -m "chore: move .dev into its own repository"
```

## 5. In each checkout

Before the checkout takes the move (merge, pull or switch), this must print nothing, staged new
files included. If it prints anything, stop.

```sh
{status}
```

A branch made before the move that changed `.dev` follows "A branch made before the move" in
`{GUIDE}` before it merges.

Once its branch holds the move, run this in the checkout. It keeps the old folder, restores a
dropped submodule entry, fetches, copies back only the files the new folder lacks, and lists the
rest for you to compare. Never copy a differing file over a newer one. A checkout on a branch
without the move keeps its folder until it has taken the move.

```sh
mkdir -p .dev {o}/dev-before &&
aside=$(mktemp -d {o}/dev-before/XXXXXX) &&
mv .dev "$aside/.dev" &&
mkdir .dev &&
{{ test "$(git ls-files -s .dev | cut -c1-6)" = 160000 || git reset -q HEAD -- .dev; }} &&
git submodule update --init --checkout .dev &&
{{ cp -an "$aside/.dev/." .dev/; diff -rq -x .git "$aside/.dev" .dev; echo "kept: $aside"; }}
```

## Undo

Before the push of `main` to the new repository (step 3; no checkout has changed yet): delete `{o}`.

After it: commit and push the `.dev` records in every checkout. Then, in each checkout that took
the move, move the whole folder aside and keep it:

```sh
mkdir -p {o}/dev-undo &&
aside=$(mktemp -d {o}/dev-undo/XXXXXX) &&
mv .dev "$aside/.dev" &&
echo "kept: $aside"
```

Revert every move commit (`git log --oneline -- .gitmodules` finds them) on the branch that holds
it, then let the other checkouts take the revert:

```sh
git revert --no-edit <move commit>
```

Compare with `diff -rq -x .git <kept folder>/.dev .dev`. Do not copy newer records into the code
checkout, where a public commit could pick them up: they stay in the new repository and in
`{o}/dev-undo/`. The new repository stays. Never use `git submodule deinit`: it deletes ignored
files without a warning.
"""


def build(
    root: Path, out: Path, base: str, tree: str, archived: list[tuple[str, str, str]]
) -> list[str]:
    """Build <out>/dev-repo; return the template paths the project already had."""
    new = out / "dev-repo"
    fmt = text(root, "rev-parse", "--show-object-format")
    out.mkdir(mode=0o700, parents=True)
    git(
        out,
        "init",
        "-q",
        "--template=",
        f"--object-format={fmt}",
        "-b",
        "main",
        str(new),
    )
    for key in ("user.name", "user.email"):
        value = text(root, "config", "--get", key, ok=(0, 1))
        if value:
            git(new, "config", key, value)
    objects = (
        Path(text(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        / "objects"
    )
    alternates = new / ".git/objects/info/alternates"
    alternates.parent.mkdir(parents=True, exist_ok=True)
    alternates.write_text(f"{objects}\n", encoding="utf-8", errors="surrogateescape")

    def add(entries: list[str], index=None) -> None:
        data = "".join(e + "\0" for e in entries).encode("utf-8", "surrogateescape")
        git(new, "update-index", "-z", "--add", "--index-info", data=data, index=index)

    git(new, "read-tree", tree)
    kept, added, templates = [], [], {}
    for name, target in TEMPLATE_TARGETS:
        if git(new, "ls-files", "--", target):
            kept.append(target)
            continue
        sha = text(new, "hash-object", "-w", "--no-filters", str(TEMPLATES / name))
        added.append(f"100644 {sha}\t{target}")
        templates[target] = sha
    add(added)
    commit = text(
        new,
        "commit-tree",
        text(new, "write-tree"),
        "-m",
        f"chore: import .dev at {base[:10]}",
    )
    git(new, "update-ref", "refs/heads/main", commit)

    if archived:
        files: dict[str, str] = {}
        rows = ["ref\ttip\taction\tpath\tcopied_to"]
        for key, tip, fork in archived:
            ref = key.removeprefix("branch:")
            for status, mode, sha, path in changes(root, fork, tip):
                if status == "D":
                    rows.append(f"{ref}\t{tip}\tdeleted-on-branch\t{path}\t")
                    continue
                if mode == "160000":
                    raise Refusal(f"{ref} adds a submodule entry at {path}")
                rel = path.removeprefix(".dev/")
                target, number = f"branches/{ref}/{rel}", 1
                while files.get(target, f"{mode} {sha}") != f"{mode} {sha}":
                    number += 1
                    target = f"branches/{ref}@{number}/{rel}"
                files[target] = f"{mode} {sha}"
                rows.append(f"{ref}\t{tip}\tcopied\t{path}\t{target}")
        listing = ("\n".join(rows) + "\n").encode("utf-8", "surrogateescape")
        files["branches/INDEX.tsv"] = "100644 " + text(
            new, "hash-object", "-w", "--stdin", data=listing
        )
        index = new / ".git/archive-index"
        add([f"{value}\t{name}" for name, value in files.items()], index=index)
        old = text(
            new,
            "commit-tree",
            text(new, "write-tree", index=index),
            "-m",
            "chore: .dev files from old branches",
        )
        git(new, "update-ref", ARCHIVE_REF, old)
        index.unlink()

    git(
        new, "repack", "-a", "-d", "-q"
    )  # copy the borrowed objects in, then stop borrowing
    alternates.unlink()
    git(new, "fsck", "--full")

    want = set(records(git(root, "ls-tree", "-r", "-z", tree)))
    have = set(records(git(new, "ls-tree", "-r", "-z", "main")))
    extra = {
        e for e in have - want if templates.get(e.split("\t", 1)[1]) != e.split()[2]
    }
    if want - have or extra:
        raise Refusal(
            f"comparison failed: {len(want - have)} missing or changed, {len(extra)} unexplained"
        )
    git(new, "checkout", "-q", "-f", "main")
    return kept


def inside(path: Path, folder: Path) -> bool:
    return path == folder or folder in path.parents


def run(args: argparse.Namespace) -> None:
    if args.dev_repo and not re.fullmatch(
        r"[A-Za-z0-9][A-Za-z0-9-]*/(?!\.\.?$)[A-Za-z0-9._-]+", args.dev_repo
    ):
        raise Refusal("--dev-repo must look like OWNER/NAME")
    if args.write and not (args.handling and args.out and args.dev_repo):
        raise Refusal("--write needs --handling, --out and --dev-repo")
    root = check_project(Path(args.repo))
    base, tree = check_base(root, args.base)
    rules = read_handling(args.handling)
    print(f"base {args.base}\ncommit {base}\n.dev tree {tree}")
    for name, tip in refs(root, "refs/remotes"):
        fork = merge_base(root, base, tip)
        if fork and fork != tip and changes(root, fork, tip):
            print(f"ahead of the base and changes .dev: {name}")

    trees = checkouts(root)
    local, gone = local_entries(trees)
    stashes = stash_entries(root)
    branches = branch_entries(root, base, trees)
    for path in gone:
        print(f"checkout folder is gone, not read: {path}")
    print("\n# entries")
    for key, what in local + stashes:
        print(f"{key}\t{what}")
    for key, tip, _ in branches:
        print(
            f"{key}\t{tip[:10]} changes .dev; handling: {handling_for(rules, key) or 'none'}"
        )

    count = len(records(git(root, "ls-tree", "-r", "-z", tree)))
    print(f"\ntracked files to copy: {count}")
    if not args.write:
        print(
            "\nWith --write the script builds <out>/dev-repo, compares it and writes <out>/next-steps.md."
        )
        print("Everything below is run by a person.\n")
        print(
            next_steps(
                root,
                args.base,
                tree,
                args.dev_repo or "<OWNER/NAME>",
                "<out>",
                base,
                True,
            )
        )
        return

    refused = [key for key, _ in local + stashes]
    if refused:
        raise Refusal(
            "uncommitted .dev work; commit it on a branch or move it out of the checkout:\n  "
            + "\n  ".join(refused)
        )
    unhandled = [key for key, _, _ in branches if not handling_for(rules, key)]
    if unhandled:
        raise Refusal("no recorded handling for:\n  " + "\n  ".join(unhandled))
    out = Path(args.out).resolve()
    if os.path.lexists(args.out) or out.exists():
        raise Refusal(f"--out {args.out} already exists")
    common = Path(text(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    if any(inside(out, Path(t["path"]).resolve()) for t in trees) or inside(
        out, common.resolve()
    ):
        raise Refusal(f"--out {args.out} is inside a checkout of the project")

    archived = [b for b in branches if handling_for(rules, b[0]) == "archive"]
    for _, tip, fork in archived:
        copied = {
            sha: path
            for status, _, sha, path in changes(root, fork, tip)
            if status != "D"
        }
        refuse_lfs(root, tip, list(copied.values()))
        refuse_pointers(root, tip, copied)
    for path in build(root, out, base, tree, archived):
        print(f"kept the project's own {path}")
    steps = next_steps(
        root, args.base, tree, args.dev_repo, str(out), base, bool(archived)
    )
    (out / "next-steps.md").write_text(
        steps, encoding="utf-8", errors="surrogateescape"
    )
    print(f"built and compared {out / 'dev-repo'}")
    print(
        f"stopped here: what follows creates, pushes or untracks, which a person runs: {out / 'next-steps.md'}"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--repo", default=".", help="the project (default: current folder)"
    )
    parser.add_argument(
        "--base", required=True, help="branch whose .dev is being moved"
    )
    parser.add_argument(
        "--dev-repo", metavar="OWNER/NAME", help="the new private repository"
    )
    parser.add_argument(
        "--handling", metavar="FILE", help="lines of KEY-or-pattern<TAB>handling"
    )
    parser.add_argument(
        "--write", action="store_true", help="build the new repository in --out"
    )
    parser.add_argument("--out", metavar="DIR", help="new folder outside the project")
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(errors="backslashreplace")
    try:
        run(args)
    except (Refusal, OSError) as error:
        print(f"refused: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
