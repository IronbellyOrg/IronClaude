"""`scripts/dev_repo_migrate.py` on throwaway repositories only (issue 1442)."""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/dev_repo_migrate.py"
GUIDE = ROOT / "docs/developer-guide/dev-repository-migration.md"
URL = "https://github.com/acme/"


class Lab:
    """A project with a tracked `.dev`, its bare origin and an empty bare `project-dev`."""

    def __init__(self, tmp: Path, monkeypatch: pytest.MonkeyPatch):
        self.tmp = tmp
        remotes = tmp / "remotes"
        config = tmp / "gitconfig"
        config.write_text(
            "[user]\n\tname = t\n\temail = t@example.invalid\n[init]\n\tdefaultBranch = main\n"
            f'[protocol "file"]\n\tallow = always\n[url "{remotes}/"]\n\tinsteadOf = {URL}\n'
        )
        for name in [k for k in os.environ if k.startswith("GIT_")]:
            monkeypatch.delenv(name)
        monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(config))
        monkeypatch.setenv("GIT_CONFIG_SYSTEM", os.devnull)
        for bare in ("project.git", "project-dev.git"):
            git(tmp, "init", "-q", "--bare", str(remotes / bare))
        self.repo = tmp / "project"
        git(tmp, "init", "-q", str(self.repo))
        git(self.repo, "remote", "add", "origin", URL + "project.git")
        self.write(".dev/tasks/a.md", "a\n")
        self.write(".dev/tasks/b.md", "b\n")
        self.write("code.py", "pass\n")
        self.write(".gitignore", "*.secret\n")
        self.commit("start")
        git(self.repo, "push", "-q", "-u", "origin", "main")
        git(self.repo, "switch", "-q", "-c", "development")
        self.write(".dev/tasks/newer.md", "newer\n")
        self.commit("development work")
        git(self.repo, "push", "-q", "-u", "origin", "development")

    def write(self, path: str, content: str, root: Path | None = None) -> Path:
        target = (root or self.repo) / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content)
        return target

    def commit(self, message: str) -> None:
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", message)

    def feature_branch(self) -> None:
        git(self.repo, "switch", "-q", "-c", "feature", "development")
        self.write(".dev/tasks/feature.md", "feature\n")
        git(self.repo, "rm", "-q", ".dev/tasks/b.md")
        self.commit("feature records")
        git(self.repo, "switch", "-q", "development")

    def run(
        self, *args: str, base: str | None = "development"
    ) -> subprocess.CompletedProcess:
        base_args = ["--base", base] if base else []
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--repo", str(self.repo), *base_args, *args],
            capture_output=True,
            text=True,
        )

    def write_run(self, handling: str = "branch:*\tarchive\n", out: Path | None = None):
        rules = self.tmp / "handling.tsv"
        rules.write_text(handling)
        return self.run(
            "--write",
            "--handling",
            str(rules),
            "--out",
            str(out or self.tmp / "out"),
            "--dev-repo",
            "acme/project-dev",
        )


def git(where: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(where), *args], capture_output=True, text=True
    )
    assert done.returncode == 0, f"git {args}: {done.stderr}"
    return done.stdout.strip()


def shell(where: Path, script: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["bash", "-c", script], cwd=where, capture_output=True, text=True
    )


def snapshot(folder: Path) -> dict[str, str]:
    return {
        str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in folder.rglob("*")
        if p.is_file()
    }


def blocks(markdown: str, heading: str) -> list[str]:
    section = markdown.split(f"## {heading}", 1)[1].split("\n## ", 1)[0]
    return re.findall(r"```sh\n(.*?)```", section, re.S)


@pytest.fixture
def lab(tmp_path, monkeypatch):
    return Lab(tmp_path, monkeypatch)


def dirty(lab: Lab) -> list[str]:
    """Every kind of local `.dev` work, in two checkouts and two stashes."""
    lab.write(".dev/only-untracked.md", "u\n")
    git(lab.repo, "stash", "push", "-q", "--include-untracked")
    lab.write(".dev/only-staged.md", "s\n")
    git(lab.repo, "add", ".dev/only-staged.md")
    git(lab.repo, "stash", "push", "-q")
    lab.write(".dev/untracked.md", "u\n")
    lab.write(".dev/x.secret", "ignored\n")
    lab.write(".dev/staged.md", "s\n")
    git(lab.repo, "add", ".dev/staged.md")
    (lab.repo / ".dev/tasks/a.md").unlink()
    git(lab.repo, "update-index", "--skip-worktree", ".dev/tasks/newer.md")
    git(lab.tmp, "init", "-q", str(lab.repo / ".dev/nested"))
    lab.write(".dev/nested/file", "n\n")
    second = lab.tmp / "second"
    git(lab.repo, "worktree", "add", "-q", "--detach", str(second), "development")
    lab.write(".dev/in-second.md", "2\n", root=second)
    stashes = git(lab.repo, "log", "-g", "--format=%H", "refs/stash").split()
    return (
        [f"stash:{s}" for s in stashes]
        + [
            f"local:{lab.repo}:.dev/{name}"
            for name in (
                "untracked.md",
                "x.secret",
                "staged.md",
                "tasks/a.md",
                "tasks/newer.md",
                "nested/",
            )
        ]
        + [f"local:{second}:.dev/in-second.md"]
    )


def test_base_is_required_and_a_stale_default_branch_is_named(lab):
    assert lab.run(base=None).returncode != 0
    assert "changes .dev: origin/development" in lab.run(base="main").stdout
    out = lab.run().stdout
    commit = git(lab.repo, "rev-parse", "development")
    tree = git(lab.repo, "rev-parse", "development:.dev")
    assert f"base development\ncommit {commit}\n.dev tree {tree}\n" in out


def test_dry_run_lists_every_entry_and_changes_nothing(lab):
    lab.feature_branch()
    keys = dirty(lab)
    before = snapshot(lab.tmp)
    done = lab.run()
    assert done.returncode == 0, done.stderr
    for key in [*keys, "branch:feature"]:
        assert f"\n{key}\t" in done.stdout
    assert "Steps a person runs" in done.stdout
    assert snapshot(lab.tmp) == before


def test_write_refuses_uncommitted_work_even_with_handling(lab):
    keys = dirty(lab)
    done = lab.write_run("*\tfine\n")
    assert done.returncode == 1
    for key in keys:
        assert key in done.stderr
    assert not (lab.tmp / "out").exists()


@pytest.mark.parametrize(
    "setup, reason",
    [
        (
            lambda lab: git(lab.repo, "config", "extensions.partialclone", "origin"),
            "partial",
        ),
        (
            lambda lab: (
                lab.write(".dev/.github/workflows/x.yml", "on: push\n")
                and lab.commit("workflow")
            ),
            "workflow",
        ),
        (
            lambda lab: git(lab.repo, "config", "remote.origin.promisor", "true"),
            "partial",
        ),
        (
            lambda lab: lab.write(
                ".git/shallow", git(lab.repo, "rev-parse", "main") + "\n"
            ),
            "shallow",
        ),
        (
            lambda lab: (
                lab.write(".gitattributes", ".dev/** filter=lfs\n")
                and lab.commit("lfs")
            ),
            "LFS",
        ),
        (
            lambda lab: (
                git(lab.repo, "rm", "-rq", ".dev") and None or lab.commit("gone")
            ),
            "no tracked file",
        ),
        (
            lambda lab: (
                git(
                    lab.repo,
                    "update-index",
                    "--add",
                    "--cacheinfo",
                    f"160000,{git(lab.repo, 'rev-parse', 'main')},.dev/inner",
                )
                and None
                or git(lab.repo, "commit", "-qm", "inner")
            ),
            "submodule entry",
        ),
        (
            lambda lab: (
                git(lab.repo, "rm", "-rqf", ".dev")
                and None
                or git(
                    lab.repo,
                    "update-index",
                    "--add",
                    "--cacheinfo",
                    f"160000,{git(lab.repo, 'rev-parse', 'main')},.dev",
                )
                and None
                or git(lab.repo, "commit", "-qm", "sub")
            ),
            "already a submodule",
        ),
    ],
)
def test_refusals(lab, setup, reason):
    setup(lab)
    done = lab.run()
    assert done.returncode == 1 and reason in done.stderr, done.stderr


def test_refuses_a_folder_that_is_not_a_repository(lab):
    lab.repo = lab.tmp / "plain"
    lab.repo.mkdir()
    done = lab.run()
    assert done.returncode == 1 and "not a git repository" in done.stderr


def test_no_external_diff_or_textconv_program_runs(lab):
    lab.feature_branch()
    marker = lab.tmp / "ran"
    program = lab.write("program.sh", f"#!/bin/sh\ntouch {marker}\n", root=lab.tmp)
    program.chmod(0o755)
    git(lab.repo, "config", "diff.external", str(program))
    git(lab.repo, "config", "diff.t.textconv", str(program))
    lab.write(".git/info/attributes", "* diff=t\n")
    assert lab.write_run().returncode == 0
    assert not marker.exists()


def test_write_needs_handling_and_a_new_folder_outside_the_project(lab):
    lab.feature_branch()
    done = lab.write_run("# nothing\n")
    assert done.returncode == 1 and "branch:feature" in done.stderr
    assert not (lab.tmp / "out").exists()
    for out in (lab.repo / "out", lab.tmp / "remotes"):
        done = lab.write_run(out=out)
        assert done.returncode == 1 and "--out" in done.stderr
    assert not (lab.repo / "out").exists()


def test_write_builds_a_standalone_repository_and_leaves_the_project_alone(lab):
    lab.feature_branch()
    before = snapshot(lab.repo)
    done = lab.write_run()
    assert done.returncode == 0, done.stderr
    assert snapshot(lab.repo) == before
    base = set(git(lab.repo, "ls-tree", "-r", "development:.dev").splitlines())
    shutil.rmtree(lab.repo)
    new = lab.tmp / "out/dev-repo"
    git(new, "fsck", "--full")
    main = set(git(new, "ls-tree", "-r", "main").splitlines())
    assert base <= main
    assert {line.split("\t")[1] for line in main - base} == {
        ".gitignore",
        ".pre-commit-config.yaml",
        ".github/workflows/evidence-guard.yml",
    }
    ref = "refs/archive/old-branches"
    assert git(new, "show", f"{ref}:branches/feature/tasks/feature.md") == "feature"
    assert "deleted-on-branch\t.dev/tasks/b.md" in git(
        new, "show", f"{ref}:branches/INDEX.tsv"
    )


def test_printed_steps_move_and_undo(lab):
    assert lab.write_run().returncode == 0
    out = lab.tmp / "out"
    steps = (out / "next-steps.md").read_text()
    repo = lab.repo

    assert shell(repo, blocks(steps, "1. Check again")[0]).returncode == 0
    create = blocks(steps, "3. Create")[0].replace(
        "gh repo create acme/project-dev --private &&", ""
    )
    assert shell(repo, create).returncode == 0

    # the tree check stops the move once the base `.dev` has changed
    move = blocks(steps, "4. Stop tracking")[0]
    old = git(repo, "rev-parse", "development")
    lab.write(".dev/tasks/late.md", "late\n")
    lab.commit("late")
    assert shell(repo, move).returncode != 0
    assert git(repo, "branch", "--list", "dev-submodule") == ""
    git(repo, "reset", "-q", "--hard", old)

    # unrelated staged work stops the move commit
    lab.write("code.py", "changed\n")
    git(repo, "add", "code.py")
    assert shell(repo, move).returncode != 0
    assert git(repo, "branch", "--list", "dev-submodule") == ""
    git(repo, "reset", "-q", "--hard", old)

    # so does a local .gitmodules, which the move would commit
    lab.write(".gitmodules", "# draft\n")
    assert shell(repo, move).returncode != 0
    (repo / ".gitmodules").unlink()
    git(repo, "switch", "-q", "development")
    git(repo, "branch", "-q", "-D", "dev-submodule")

    second = lab.tmp / "second"
    git(repo, "worktree", "add", "-q", "-b", "other", str(second), "development")
    status, checkout = blocks(steps, "5. In each checkout")
    lab.write(".dev/new.md", "n\n", root=second)
    lab.write(".dev/i.secret", "i\n", root=second)
    seen = shell(second, status).stdout
    assert ".dev/new.md" in seen and ".dev/i.secret" in seen
    (second / ".dev/new.md").unlink()
    (second / ".dev/i.secret").unlink()

    done = shell(repo, move)
    assert done.returncode == 0, done.stderr
    assert (
        git(repo, "config", "-f", ".gitmodules", "submodule..dev.url")
        == "../project-dev.git"
    )
    lab.write(".dev/x.secret", "ignored\n")
    git(repo, "rm", "-q", "--cached", ".dev")  # the dropped submodule entry
    done = shell(repo, checkout)
    assert done.returncode == 0, done.stdout + done.stderr
    assert (repo / ".dev/.git").exists()
    assert git(repo, "ls-files", "-s", ".dev").startswith("160000 ")
    assert list((out / "dev-before").glob("*/.dev/x.secret"))
    git(repo, "push", "-q", "-u", "origin", "dev-submodule")

    clone = lab.tmp / "clone"
    git(lab.tmp, "clone", "-q", "-b", "dev-submodule", URL + "project.git", str(clone))
    git(clone, "submodule", "update", "--init", "--checkout", ".dev")
    assert (clone / ".dev/tasks/newer.md").read_text() == "newer\n"

    lab.write(".dev/tasks/private.md", "private\n")
    lab.write(".dev/x.secret", "ignored\n")
    aside, revert = blocks(steps, "Undo")
    assert shell(repo, aside).returncode == 0
    done = shell(repo, revert.replace("<move commit>", git(repo, "rev-parse", "HEAD")))
    assert done.returncode == 0, done.stderr
    assert (repo / ".dev/tasks/newer.md").read_text() == "newer\n"
    assert not (repo / ".dev/tasks/private.md").exists()
    assert not (repo / ".gitmodules").exists()
    assert list((out / "dev-undo").glob("*/.dev/x.secret"))
    assert list((out / "dev-undo").glob("*/.dev/tasks/private.md"))


def test_guide_clone_and_recovery_commands(lab):
    assert lab.write_run().returncode == 0
    steps = (lab.tmp / "out/next-steps.md").read_text()
    create = blocks(steps, "3. Create")[0].replace(
        "gh repo create acme/project-dev --private &&", ""
    )
    assert shell(lab.repo, create).returncode == 0
    assert shell(lab.repo, blocks(steps, "4. Stop tracking")[0]).returncode == 0
    git(lab.repo, "push", "-q", "-u", "origin", "dev-submodule")
    git(
        lab.tmp / "remotes/project.git",
        "symbolic-ref",
        "HEAD",
        "refs/heads/dev-submodule",
    )

    guide = GUIDE.read_text()

    def block(name: str) -> str:
        return re.search(rf"<!-- run:{name} -->\n\n```sh\n(.*?)```", guide, re.S).group(
            1
        )

    clone = lab.tmp / "clone"
    command = (
        block("clone")
        .replace("<project url>", URL + "project.git")
        .replace("<folder>", str(clone))
    )
    assert shell(lab.tmp, command).returncode == 0
    record = clone / ".dev/tasks/a.md"
    assert record.read_text() == "a\n"

    shutil.rmtree(clone / ".dev")
    assert shell(clone, block("missing")).returncode == 0
    assert record.read_text() == "a\n"

    git(clone, "submodule", "deinit", "-q", "-f", ".dev")
    assert shell(clone, block("fetch")).returncode == 0
    assert record.read_text() == "a\n"

    git(clone, "submodule", "deinit", "-q", "-f", ".dev")
    lab.write(".dev/mine.md", "mine\n", root=clone)
    lab.write(".dev/tasks/a.md", "edited\n", root=clone)
    done = shell(clone, block("holding"))
    assert done.returncode == 0, done.stderr
    assert (clone / ".dev/mine.md").read_text() == "mine\n"
    assert record.read_text() == "a\n" and "differ" in done.stdout


def test_guide_has_the_old_branch_steps_and_warnings():
    guide = GUIDE.read_text()
    assert "origin/integration" not in guide
    for wanted in (
        "git submodule deinit",
        "git worktree remove",
        "new and ignored",
        "git revert",
    ):
        assert wanted in guide
    for flag in re.findall(
        r"(?<![\w-])(--(?:repo|base|write|handling|out|dev-repo))\b", guide
    ):
        assert (
            flag
            in subprocess.run(
                [sys.executable, str(SCRIPT), "--help"], capture_output=True, text=True
            ).stdout
        )


def test_guide_old_branch_steps_push_the_branch_records(lab):
    git(lab.repo, "switch", "-q", "-c", "old-feature")
    lab.write(".dev/tasks/mine.md", "mine\n")
    lab.commit("records on an old branch")
    git(lab.repo, "switch", "-q", "development")
    assert lab.write_run("*\tby hand\n").returncode == 0
    steps = (lab.tmp / "out/next-steps.md").read_text()
    create = blocks(steps, "3. Create")[0].replace(
        "gh repo create acme/project-dev --private &&", ""
    )
    assert shell(lab.repo, create).returncode == 0
    assert shell(lab.repo, blocks(steps, "4. Stop tracking")[0]).returncode == 0
    git(lab.repo, "push", "-q", "-u", "origin", "dev-submodule")
    shutil.rmtree(lab.repo / ".dev")
    git(lab.repo, "switch", "-q", "old-feature")

    guide = GUIDE.read_text()
    script = "\n".join(
        re.search(rf"<!-- run:{name} -->\n\n```sh\n(.*?)```", guide, re.S).group(1)
        for name in ("old-branch", "old-fetch", "old-copy", "old-commit")
    ).replace("<development branch>", "dev-submodule")
    done = shell(lab.repo, script)
    assert done.returncode == 0, done.stdout + done.stderr
    dev = lab.tmp / "remotes/project-dev.git"
    assert git(dev, "show", "old-feature:tasks/mine.md") == "mine"


def test_guide_refuses_to_push_a_branch_workflow(lab):
    """Without the guard line the rest of the block would succeed, so only the guard stops it."""
    guide = GUIDE.read_text()
    block = re.search(r"<!-- run:old-commit -->\n\n```sh\n(.*?)```", guide, re.S).group(
        1
    )
    project = lab.tmp / "with-dev"
    dev = project / ".dev"
    git(lab.tmp, "init", "-q", str(project))
    git(project, "symbolic-ref", "HEAD", "refs/heads/old-feature")
    git(project, "commit", "-q", "--allow-empty", "-m", "start")
    git(lab.tmp, "init", "-q", str(dev))
    git(dev, "commit", "-q", "--allow-empty", "-m", "start")
    git(dev, "remote", "add", "origin", str(lab.tmp / "remotes/project-dev.git"))
    lab.write(".github/workflows/x.yml", "on: push\n", root=dev)
    lab.write("files.list", ".github/workflows/x.yml\0", root=lab.tmp)
    script = f'save="{lab.tmp}"\n{block}'

    assert shell(project, script).returncode != 0
    assert git(lab.tmp / "remotes/project-dev.git", "for-each-ref") == ""
    assert git(dev, "status", "--porcelain") == "?? .github/"

    unguarded = script.replace('! grep -qz "^\\.github/" "$save/files.list" &&\n', "")
    assert unguarded != script
    assert shell(project, unguarded).returncode == 0


def test_write_refuses_an_lfs_file_on_an_archived_branch(lab):
    git(lab.repo, "switch", "-q", "-c", "big")
    lab.write(".gitattributes", "*.bin filter=lfs\n")
    lab.write(".dev/tasks/big.bin", "pointer\n")
    lab.commit("lfs on a branch")
    git(lab.repo, "switch", "-q", "development")
    done = lab.write_run()
    assert done.returncode == 1 and "LFS" in done.stderr, done.stderr
    assert not (lab.tmp / "out").exists()


def test_write_refuses_an_lfs_pointer_whose_attribute_was_removed(lab):
    git(lab.repo, "switch", "-q", "-c", "big")
    lab.write(
        ".dev/tasks/big.bin",
        "version https://git-lfs.github.com/spec/v1\noid sha256:0\n",
    )
    lab.commit("a pointer with no attribute")
    git(lab.repo, "switch", "-q", "development")
    done = lab.write_run()
    assert done.returncode == 1 and "pointer" in done.stderr, done.stderr
    assert not (lab.tmp / "out").exists()


def test_refuses_an_lfs_pointer_in_the_base_tree(lab):
    lab.write(
        ".dev/tasks/big.bin",
        "version https://git-lfs.github.com/spec/v1\noid sha256:0\n",
    )
    lab.commit("a pointer with no attribute on the base")
    done = lab.run()
    assert done.returncode == 1 and "pointer" in done.stderr, done.stderr
