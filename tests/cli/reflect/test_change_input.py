"""The change sent to the Tier-2 reviewers: complete, bounded, no secrets."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

from superclaude.cli.reflect import change_input
from superclaude.cli.reflect.change_input import (
    ReviewInputError,
    collect_review_input,
    is_secret,
)
from superclaude.cli.reflect.config import resolve_config

_SECRET = "hunter2-do-not-send"
_GUARD = (
    Path(__file__).parents[3] / "src/superclaude/hooks/scripts/estimate-agent-guard.sh"
)


class Repo:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.git("init", "-q")
        self.git("config", "user.email", "t@example.com")
        self.git("config", "user.name", "t")

    def git(self, *args: str) -> str:
        return subprocess.run(
            ["git", "-C", str(self.path), *args],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()

    def write(self, name: str, text: str = "x = 1\n") -> None:
        target = self.path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    def commit(self) -> str:
        self.git("add", "-A")
        self.git("commit", "-qm", "c", "--allow-empty")
        return self.git("rev-parse", "HEAD")

    def collect(
        self,
        *,
        task: str = "work/task.md",
        output: str | None = None,
        from_task_file: bool = False,
        isolate: bool = False,
        head: str | None = None,
    ):
        out = self.path / (output or "work/reflect/post/run")
        return collect_review_input(
            SimpleNamespace(
                tasklist_path=self.path / task,
                output_dir=out,
                base=self.base,
                base_override=None if from_task_file else self.base,
                isolate_reviewers=isolate,
                head=head or self.git("rev-parse", "HEAD"),
            )
        )


@pytest.fixture
def repo(tmp_path: Path) -> Repo:
    r = Repo(tmp_path)
    r.write("work/task.md", "task\n")
    r.write(".gitignore", "ignored.py\n")
    r.write("committed.py")
    r.write("edited.py")
    r.base = r.commit()
    return r


def test_holds_committed_uncommitted_and_new_changes(repo) -> None:
    repo.write("committed.py", "x = 'committed-change'\n")
    repo.commit()
    repo.write("edited.py", "x = 'uncommitted-change'\n")
    repo.write("src/new.py", "x = 'new-change'\n")  # outside the task folder
    repo.write("ignored.py", "x = 'ignored-change'\n")

    got = repo.collect()

    for wanted in ("committed-change", "uncommitted-change", "new-change"):
        assert wanted in got.text
    assert "ignored-change" not in got.text
    assert sorted(got.files) == ["committed.py", "edited.py", "src/new.py"]
    assert not got.incomplete


def test_every_guard_pattern_is_secret() -> None:
    block = _GUARD.read_text(encoding="utf-8").split("SECRET_GLOBS=(", 1)[1]
    patterns = re.findall(r"'([^']+)'", block.split("\n\n", 1)[0])

    assert len(patterns) > 30
    for pattern in patterns:
        assert is_secret(f"a/{pattern.replace('*', 'x')}"), pattern


@pytest.mark.parametrize(
    "name",
    [
        "prod.env",
        "id_ecdsa",
        "x.pfx",
        "Credentials.json",
        "clé.pem",
        "Secrets/a.py",
        "private/a.py",
        ".AWS/config",
        "home/.config/gh/hosts.yml",
    ],
)
def test_a_new_secret_file_is_left_out(repo, name) -> None:
    repo.write(name, _SECRET)

    got = repo.collect()

    assert _SECRET not in got.text
    assert (name, "secret by name") in got.left_out
    assert got.incomplete and not got.withheld


def test_an_example_file_is_sent(repo) -> None:
    repo.write(".env.example", "A=placeholder\n")

    assert "placeholder" in repo.collect().text


def _with_env(repo: Repo) -> None:
    repo.write(".env", f"KEY={_SECRET}\n")
    repo.write("other.txt", "other\n")
    repo.base = repo.commit()


def _edit(repo):
    repo.write(".env", f"KEY={_SECRET}-2\n")


def _git_mv(repo):
    repo.git("mv", ".env", "config.txt")


def _plain_mv(repo):
    (repo.path / ".env").rename(repo.path / "config.txt")


def _mv_over_tracked(repo):
    (repo.path / ".env").rename(repo.path / "other.txt")


def _mv_then_copy_example(repo):
    (repo.path / ".env").rename(repo.path / "old.txt")
    repo.write(".env", "KEY=\n")


def _committed_rename(repo):
    repo.git("mv", ".env", "config.txt")
    repo.commit()


@pytest.mark.parametrize(
    "change",
    [
        _edit,
        _git_mv,
        _plain_mv,
        _mv_over_tracked,
        _mv_then_copy_example,
        _committed_rename,
    ],
)
def test_an_altered_secret_file_withholds_everything(repo, change) -> None:
    _with_env(repo)
    repo.write("edited.py", "x = 'ordinary'\n")
    change(repo)

    got = repo.collect()

    assert got.text == ""
    assert got.withheld and got.incomplete


@pytest.mark.parametrize("commit_the_rename", [False, True])
def test_a_secret_added_after_the_base_then_renamed(repo, commit_the_rename) -> None:
    repo.write(".env", f"KEY={_SECRET}\n")  # sorts first among its commit's files
    repo.write("zzz.py")
    repo.commit()
    repo.git("mv", ".env", "config.txt")
    if commit_the_rename:
        repo.commit()

    got = repo.collect()

    assert got.text == ""
    assert got.withheld


def test_a_secret_folder_file_renamed_withholds_everything(repo) -> None:
    repo.write(".kube/config", _SECRET)
    repo.base = repo.commit()
    repo.git("mv", ".kube/config", "cluster.yaml")

    assert repo.collect().text == ""


def test_a_file_replaced_by_a_folder_holding_a_secret(repo) -> None:
    repo.write("config", "old\n")
    repo.base = repo.commit()
    (repo.path / "config").unlink()
    repo.write("config/.env", _SECRET)
    repo.git("add", "-A")

    got = repo.collect()

    assert _SECRET not in got.text


def test_a_submodule_is_left_out(repo, tmp_path_factory) -> None:
    inner = Repo(tmp_path_factory.mktemp("inner"))
    inner.write("a.txt")
    inner.commit()
    repo.git(
        "-c",
        "protocol.file.allow=always",
        "submodule",
        "add",
        "-q",
        str(inner.path),
        "sub",
    )
    repo.base = repo.commit()
    repo.git("config", "diff.submodule", "diff")
    repo.write("sub/.env", _SECRET)
    repo.write("sub/a.txt", "changed\n")

    got = repo.collect()

    assert _SECRET not in got.text
    assert ("sub", "submodule") in got.left_out


def test_a_link_sends_nothing_of_its_target(repo, tmp_path_factory) -> None:
    target = tmp_path_factory.mktemp("outside") / "plain.txt"
    target.write_text(_SECRET, encoding="utf-8")
    (repo.path / "link.txt").symlink_to(target)

    got = repo.collect()

    assert _SECRET not in got.text
    assert ("link.txt", "symbolic link") in got.left_out


@pytest.mark.parametrize("data", [b"\xff\xfe latin", b"a\0b"])
def test_an_undecodable_file_is_listed(repo, data) -> None:
    (repo.path / "blob.dat").write_bytes(data)

    got = repo.collect()

    assert [path for path, _ in got.left_out] == ["blob.dat"]


@pytest.mark.parametrize("state", ["untracked", "staged", "committed"])
def test_earlier_run_output_is_not_sent(repo, state) -> None:
    repo.write("work/reflect/post/old/answer.md", "earlier-run")
    if state == "staged":
        repo.git("add", "-A")
    if state == "committed":
        repo.commit()
    repo.write("edited.py", "x = 2\n")

    got = repo.collect()

    assert "earlier-run" not in got.text
    assert not got.incomplete


def test_output_folder_hides_no_tracked_change(repo) -> None:
    repo.write("edited.py", "x = 'kept'\n")
    repo.write("work/new.py", "x = 'kept-new'\n")

    assert "kept" in repo.collect(output="work").text
    assert "kept-new" in repo.collect(output="work").text
    repo.write("src/a.py", "x = 1\n")
    repo.base = repo.commit()
    repo.write("src/a.py", "x = 'tracked-under-output'\n")
    assert "tracked-under-output" in repo.collect(output="src").text


def test_input_over_the_cap_is_cut(repo, monkeypatch) -> None:
    monkeypatch.setattr(change_input, "MAX_CHARS", 40)
    repo.write("big.py", "x" * 100)

    got = repo.collect()

    assert got.cut and got.incomplete
    assert len(got.text) <= 40


def test_a_git_failure_is_an_error(repo) -> None:
    repo.base = "no-such-ref"

    with pytest.raises(ReviewInputError):
        repo.collect()


def _all_secret_names() -> list[str]:
    return [p.replace("*", "x") for p in change_input._SECRET_NAMES]


def test_no_untracked_secret_is_sent(repo) -> None:
    for name in _all_secret_names():
        repo.write(f"u/{name}", _SECRET)

    got = repo.collect()

    assert _SECRET not in got.text
    assert {f"u/{n}" for n in _all_secret_names()} <= {p for p, _ in got.left_out}


def test_no_tracked_secret_is_sent(repo) -> None:
    for name in _all_secret_names():
        repo.write(f"t/{name}", "old")
    repo.base = repo.commit()
    for name in _all_secret_names():
        repo.write(f"t/{name}", _SECRET)

    got = repo.collect()

    assert got.text == ""
    assert {f"t/{n}" for n in _all_secret_names()} <= {p for p, _ in got.left_out}


@pytest.mark.parametrize("flag", ["--assume-unchanged", "--skip-worktree"])
def test_a_change_git_was_told_to_ignore_still_withholds(repo, flag) -> None:
    _with_env(repo)
    repo.git("update-index", flag, ".env")
    _plain_mv(repo)

    got = repo.collect()

    assert got.text == ""
    assert got.withheld


def test_an_example_file_in_a_secret_folder_is_left_out(repo) -> None:
    repo.write("secrets/prod.example", _SECRET)

    assert _SECRET not in repo.collect().text


def test_a_secret_task_file_name_withholds_nothing(repo) -> None:
    repo.write("work/fix-secret-scan.md", "task\n")
    repo.base = repo.commit()
    repo.write("work/fix-secret-scan.md", "task done\n")
    repo.write("edited.py", "x = 'ordinary'\n")

    got = repo.collect(task="work/fix-secret-scan.md")

    assert "ordinary" in got.text
    assert not got.incomplete


def test_an_ignored_submodule_is_still_listed(repo, tmp_path_factory) -> None:
    inner = Repo(tmp_path_factory.mktemp("inner2"))
    inner.write("a.txt")
    inner.commit()
    repo.git(
        "-c",
        "protocol.file.allow=always",
        "submodule",
        "add",
        "-q",
        str(inner.path),
        "sub",
    )
    repo.base = repo.commit()
    repo.git("config", "diff.ignoreSubmodules", "all")
    repo.write("sub/a.txt", "changed\n")

    got = repo.collect()

    assert ("sub", "submodule") in got.left_out


def test_a_name_starting_with_a_newline_is_still_sent(repo) -> None:
    repo.write("\nfoo.py", "old")
    repo.base = repo.commit()
    repo.write("\nfoo.py", "newline-name-change")

    assert "newline-name-change" in repo.collect().text


@pytest.mark.parametrize("tracked", [False, True])
def test_a_huge_file_is_cut_without_being_held_whole(
    repo, monkeypatch, tracked
) -> None:
    monkeypatch.setattr(change_input, "MAX_CHARS", 100)
    if tracked:
        repo.write("big.py", "a")
        repo.base = repo.commit()
    repo.write("big.py", "x" * 100_000)
    held: list[int] = []
    real = change_input.git_bytes

    def _spy(*args, **kwargs):
        data = real(*args, **kwargs)
        held.append(len(data))
        return data

    def _no_whole_read(self):
        raise AssertionError("a file was read whole")

    monkeypatch.setattr(change_input, "git_bytes", _spy)
    monkeypatch.setattr(Path, "read_bytes", _no_whole_read)

    got = repo.collect()

    assert got.cut and got.incomplete
    assert max(held) < 10_000


def test_a_newline_name_in_history_is_not_read_as_another_file(repo) -> None:
    repo.write("\n.env.local", "ordinary")
    repo.commit()

    got = repo.collect()

    assert not got.withheld
    assert ".env.local" not in [p for p, _ in got.left_out]


@pytest.mark.parametrize("committed", [False, True])
def test_an_edited_ignore_file_sends_no_untracked_file(repo, committed) -> None:
    repo.write(".gitignore", "")  # stops ignoring ignored.py
    if committed:
        repo.commit()
    repo.write("ignored.py", "x = 'local-only'\n")

    got = repo.collect()

    assert "local-only" not in got.text
    assert "ignored.py" in [p for p, _ in got.left_out]
    assert got.incomplete


@pytest.mark.parametrize("flag", ["--assume-unchanged", "--skip-worktree"])
def test_an_edit_hidden_by_an_index_flag_is_incomplete(repo, flag) -> None:
    repo.git("update-index", flag, "edited.py")
    assert not repo.collect().incomplete

    repo.write("edited.py", "x = 'hidden-edit'\n")
    got = repo.collect()

    assert got.incomplete
    assert "edited.py" in [p for p, _ in got.left_out]


@pytest.mark.parametrize("state", ["untracked", "committed"])
@pytest.mark.parametrize(
    "name", ["work/reflect/backdoor.py", "work/reflect/post/x/backdoor.py"]
)
def test_code_in_a_reflect_folder_is_reviewed(repo, state, name) -> None:
    repo.write(name, "x = 'new-code'\n")
    if state == "committed":
        repo.commit()

    assert "new-code" in repo.collect().text


def _with_link(repo: Repo) -> Path:
    repo.write("one.txt")
    repo.write("two.txt")
    link = repo.path / "link"
    link.symlink_to("one.txt")
    repo.base = repo.commit()
    return link


def _retarget(link: Path) -> None:
    link.unlink()
    link.symlink_to("two.txt")


def _dangle(link: Path) -> None:
    link.unlink()
    link.symlink_to("nowhere")


def _to_file(link: Path) -> None:
    link.unlink()
    link.write_text("now a file", encoding="utf-8")


@pytest.mark.parametrize("flag", ["--assume-unchanged", "--skip-worktree"])
@pytest.mark.parametrize("change", [_retarget, _dangle, _to_file])
def test_a_hidden_link_edit_is_incomplete(repo, flag, change) -> None:
    link = _with_link(repo)
    repo.git("update-index", flag, "link")
    assert not repo.collect().incomplete
    change(link)

    got = repo.collect()

    assert got.incomplete
    assert "link" in [p for p, _ in got.left_out]


@pytest.mark.parametrize("flag", ["--assume-unchanged", "--skip-worktree"])
def test_a_file_hidden_behind_a_new_link_is_incomplete(repo, flag) -> None:
    repo.git("update-index", flag, "edited.py")
    (repo.path / "edited.py").unlink()
    (repo.path / "edited.py").symlink_to("committed.py")  # same content

    assert repo.collect().incomplete


def test_a_deletion_hidden_by_assume_unchanged_is_incomplete(repo) -> None:
    repo.git("update-index", "--assume-unchanged", "edited.py")
    (repo.path / "edited.py").unlink()

    assert repo.collect().incomplete


def test_an_absent_skip_worktree_file_is_a_sparse_checkout(repo) -> None:
    repo.git("update-index", "--skip-worktree", "edited.py")
    (repo.path / "edited.py").unlink()

    assert not repo.collect().incomplete


def test_a_link_checked_out_as_a_plain_file_is_not_an_edit(repo) -> None:
    link = _with_link(repo)
    repo.git("config", "core.symlinks", "false")
    repo.git("update-index", "--assume-unchanged", "link")
    link.unlink()
    link.write_text("one.txt", encoding="utf-8")

    assert not repo.collect().incomplete


def _trust(repo: Repo, commit: str) -> None:
    """Make ``commit`` the remote's default branch, which no checkout file can set."""
    repo.git("update-ref", "refs/remotes/origin/main", commit)
    repo.git("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/main")


def test_a_task_file_base_cannot_skip_commits_of_the_branch(repo) -> None:
    _trust(repo, repo.base)
    repo.write("backdoor.py", "x = 'backdoor'\n")
    repo.write(".gitignore", "")  # would expose ignored.py
    repo.base = repo.commit()  # what a hostile start_commit names
    repo.write("ignored.py", "x = 'local-only'\n")
    repo.write("edited.py", "x = 'benign'\n")

    got = repo.collect(from_task_file=True)

    assert "backdoor" in got.text
    assert "local-only" not in got.text


def test_a_task_file_base_older_than_the_trusted_branch_is_kept(repo) -> None:
    start = repo.base
    repo.write("committed.py", "x = 'task-work'\n")
    _trust(repo, repo.commit())
    repo.base = start

    assert "task-work" in repo.collect(from_task_file=True).text


def test_without_a_trusted_branch_a_task_file_base_sends_nothing(repo) -> None:
    repo.write("edited.py", "x = 'change'\n")

    got = repo.collect(from_task_file=True)

    assert got.text == ""
    assert got.withheld and got.incomplete


def test_isolation_sends_only_what_is_committed(repo) -> None:
    repo.write("committed.py", "x = 'in-snapshot'\n")
    repo.commit()
    repo.write("edited.py", "x = 'other-session-edit'\n")
    repo.write("session-notes.txt", "other-session-notes")

    got = repo.collect(isolate=True)

    assert "in-snapshot" in got.text
    assert "other-session" not in got.text
    assert "session-notes.txt" in [p for p, _ in got.left_out]
    assert got.incomplete


def test_isolation_reads_the_recorded_commit_when_head_moves(repo) -> None:
    repo.write("committed.py", "x = 'under-review'\n")
    start = repo.commit()
    repo.git("reset", "-q", "--hard", repo.base)  # another session, mid-run
    repo.write("edited.py", "x = 'harmless'\n")
    repo.commit()

    got = repo.collect(isolate=True, head=start)

    assert "under-review" in got.text
    assert "harmless" not in got.text
    assert got.files == ["committed.py"]
    assert not got.incomplete


def test_isolation_bounds_the_base_from_the_recorded_commit(repo) -> None:
    repo.write("committed.py", "x = 'already-on-trusted'\n")
    fork = repo.commit()
    _trust(repo, fork)
    repo.write("edited.py", "x = 'task-work'\n")
    start = repo.commit()
    repo.git("reset", "-q", "--hard", repo.base)  # older than the fork point
    repo.base = fork  # what the task file names

    got = repo.collect(from_task_file=True, isolate=True, head=start)

    assert got.base == fork
    assert "task-work" in got.text
    assert "already-on-trusted" not in got.text


def test_a_blank_base_override_does_not_trust_the_task_file(repo) -> None:
    _trust(repo, repo.base)
    repo.write("backdoor.py", "x = 'backdoor'\n")
    later = repo.commit()

    got = collect_review_input(
        SimpleNamespace(
            tasklist_path=repo.path / "work/task.md",
            output_dir=repo.path / "work/reflect/post/run",
            base=later,
            base_override=" ",
            isolate_reviewers=False,
        )
    )

    assert "backdoor" in got.text


def _stop_ignoring(ignore: Path) -> None:
    ignore.write_text("", encoding="utf-8")


@pytest.mark.parametrize(
    ("flag", "change"),
    [
        ("--assume-unchanged", _stop_ignoring),
        ("--skip-worktree", _stop_ignoring),
        ("--assume-unchanged", Path.unlink),
    ],
)
def test_a_hidden_ignore_edit_sends_no_untracked_file(repo, flag, change) -> None:
    repo.git("update-index", flag, ".gitignore")
    repo.write("ignored.py", "x = 'local-only'\n")
    change(repo.path / ".gitignore")

    got = repo.collect()

    assert "local-only" not in got.text
    assert "ignored.py" in [p for p, _ in got.left_out]
    assert got.incomplete


def test_the_development_branch_bounds_the_base_before_the_default(repo) -> None:
    repo.write(
        ".github/branch-roles.conf",
        "[roles]\nrelease = main\ndevelopment = dev\nstaging = stage\n",
    )
    default = repo.commit()
    repo.write("committed.py", "x = 'already-on-development'\n")
    development = repo.commit()
    repo.write("edited.py", "x = 'task-work'\n")
    repo.base = repo.commit()  # what the task file names
    _trust(repo, default)
    repo.git("update-ref", "refs/remotes/origin/dev", development)

    got = repo.collect(from_task_file=True)

    assert got.base == development
    assert "task-work" in got.text
    assert "already-on-development" not in got.text


@pytest.mark.parametrize("source", ["--base", "start_commit"])
def test_a_base_ref_moved_mid_run_does_not_change_the_review(repo, source) -> None:
    repo.git("branch", "audit-base", repo.base)
    repo.write("committed.py", "x = 'under-review'\n")
    repo.commit()
    _trust(repo, repo.git("rev-parse", "HEAD"))
    override = "audit-base" if source == "--base" else None
    if override is None:
        repo.write("work/task.md", '---\nstart_commit: "audit-base"\n---\n')
    config = resolve_config(
        str(repo.path / "work/task.md"),
        depth="standard",
        model="m",
        base_override=override,
        isolate_reviewers=True,
    )
    repo.git("branch", "-f", "audit-base", "HEAD")  # another session, mid-run

    got = collect_review_input(config)

    assert "under-review" in got.text
    assert config.base == repo.base
