"""The .dev archive step (Task 9; Task 10 adds the remaining cases).

Everything runs in throwaway repositories under ``tmp_path`` with local bare remotes. No
test pushes to a network remote or reads a credential file. Token-shaped test strings are
built at run time from two pieces, so no secret-looking literal is committed.
"""

from __future__ import annotations

import dataclasses
import hashlib
import os
import re
import shutil
import stat
import subprocess
from pathlib import Path

import pytest

from .conftest import git_in
from .test_facts import facts_for, write

AUTHOR = "example-user"
MERGED = "2026-11-10T12:00:00Z"
BASE = "IronClaude/example-user/2026-11-10_pr700_topic"
UNSET = object()


def make_pr(wc, **change):
    base = dict(
        number=700, state="MERGED", head_oid="b" * 40, author=AUTHOR, merged_at=MERGED,
        title="Example title", body="", closing=(), branch=f"{AUTHOR}/topic",
    )  # fmt: skip
    base.update(change)
    return wc.PullRequest(**base)


class Case:
    """A throwaway worktree with .dev files, an evidence bare repo and a clone path."""

    def __init__(self, wc, runner_cls, repo, evidence_bare, tmp_path, replies=None):
        self.wc, self.bare = wc, evidence_bare
        self.clone = str(tmp_path / "evidence-clone")
        self.runner = runner_cls(evidence_dir=self.clone, replies=replies)
        self.path = repo.add_worktree("topic")
        write(self.path / ".dev" / "tasks" / "a b.md", "report\n")
        write(self.path / ".dev" / "local" / "run.log", "log line\n")
        write(self.path / ".dev" / "local" / "__pycache__" / "x.pyc", "skipped\n")
        self.repo, self.runner_cls = repo, runner_cls
        self.notes: list[str] = []

    def facts(self):
        _, facts = facts_for(self.wc, self.runner_cls, self.repo, self.path)
        return dataclasses.replace(
            facts, origin=self.wc.OriginInfo("IronbellyOrg", "IronClaude")
        )

    def run(self, pr=UNSET, facts=None):
        return self.wc.archive_worktree(
            self.runner, facts or self.facts(), make_pr(self.wc) if pr is UNSET else pr,
            self.clone, str(self.bare), log=self.notes.append,
        )  # fmt: skip

    def snapshot(self):
        """Every file of the worktree with its hash: unchanged means the step touched nothing."""
        seen = {}
        for dirpath, _dirs, names in os.walk(self.path):
            if ".git" in Path(dirpath).parts:
                continue
            for name in names:
                full = os.path.join(dirpath, name)
                seen[os.path.relpath(full, self.path)] = hashlib.sha256(
                    Path(full).read_bytes()
                ).hexdigest()
        return seen

    def remote_files(self, folder):
        out = git_in(self.bare, "ls-tree", "-r", "--name-only", "main", folder)
        return [n for n in out.splitlines() if n]


@pytest.fixture
def case(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
    return Case(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)


def tree_digest(folder: Path):
    return {
        str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(folder.rglob("*"))
        if p.is_file()
    }


# -- the saved folder ---------------------------------------------------------------------------


def test_the_folder_appears_with_every_part_and_is_verified(case):
    before = case.snapshot()
    result = case.run()
    assert result.ok, result.reason
    assert result.folder == BASE
    folder = Path(case.clone) / BASE
    assert {p.name for p in folder.iterdir()} == {
        "MANIFEST.md",
        "files",
        "ignored.tar.gz",
        "saved-paths.txt",
    }
    assert (folder / "files" / ".dev" / "tasks" / "a b.md").read_text() == "report\n"
    saved = (folder / "saved-paths.txt").read_text().splitlines()
    assert saved == [
        ".dev/local/run.log",
        ".dev/tasks/a b.md",
    ]  # the pycache file is not saved
    assert result.saved_paths == frozenset(saved)
    n = sum(1 for p in folder.rglob("*") if p.is_file())
    assert result.verified == f"VERIFIED {BASE} files={n}" and result.files == n
    assert len(case.remote_files(BASE)) == n  # the same files are on origin/main
    assert case.snapshot() == before  # the worktree is untouched
    manifest = (folder / "MANIFEST.md").read_text()
    for field in (
        "source repo: IronbellyOrg/IronClaude", "branch: topic",
        "[#700 Example title](https://github.com/IronbellyOrg/IronClaude/pull/700)",
        "merge date: 2026-11-10", f"worktree head: {case.facts().head}", f"pull request head: {'b' * 40}",
        f"worktree folder: {case.path}", "saved at (UTC): ", "files saved: 2",
        "ignored.tar.gz", "saved-paths.txt",
    ):  # fmt: skip
        assert field in manifest, field
    for name in ("ignored.tar.gz", "saved-paths.txt"):
        digest = hashlib.sha256((folder / name).read_bytes()).hexdigest()
        assert f"| {name} | {digest} |" in manifest


def test_ignored_superclaude_files_are_saved_but_not_its_build_output(wc, case):
    note = ".superclaude/memory/reflect/note.md"
    write(case.path / note, "reflect note\n")
    facts = case.facts()
    assert note in facts.state.untracked_dev  # real git status files it like .dev
    state = dataclasses.replace(
        facts.state,
        ignored_dev=[
            *facts.state.ignored_dev,
            ".superclaude/ignored-note.md",
            ".superclaude/node_modules/pkg/x.js",
            ".superclaude/.venv/lib/y.py",
        ],
    )
    for rel in (
        ".superclaude/ignored-note.md",
        ".superclaude/node_modules/pkg/x.js",
        ".superclaude/.venv/lib/y.py",
    ):
        write(case.path / rel, "x\n")
    result = case.run(facts=dataclasses.replace(facts, state=state))
    assert result.ok, result.reason
    saved = (Path(case.clone) / BASE / "saved-paths.txt").read_text().splitlines()
    assert note in saved and ".superclaude/ignored-note.md" in saved
    assert not any("node_modules" in p or ".venv" in p for p in saved)


def test_the_commit_message_follows_the_convention(case):
    assert case.run().ok
    subject = git_in(case.bare, "log", "-1", "--format=%s", "main").strip()
    assert subject == "archive(IronClaude): 2026-11-10 pr700 topic"


def test_the_step_refuses_without_a_merged_pull_request_and_with_nothing_to_save(
    wc, case
):
    for pr in (None, make_pr(wc, state="OPEN"), make_pr(wc, state="CLOSED")):
        result = case.run(pr=pr)
        assert (
            not result.ok
            and result.reason == "saved copy failed: no merged pull request"
        )
    assert not Path(case.clone).exists()
    empty = dataclasses.replace(case.facts(), state=wc.LocalState())
    result = case.run(facts=empty)
    assert result.ok and result.verified == "nothing to save" and result.folder == ""


def test_a_pull_request_without_an_author_or_merge_date_is_refused(wc, case):
    for change in ({"author": ""}, {"merged_at": None}, {"merged_at": "yesterday"}):
        result = case.run(pr=make_pr(wc, **change))
        assert result.reason.startswith(
            "saved copy failed: the pull request has no author"
        )


def test_the_branch_prefix_is_dropped_only_when_it_is_the_author(wc):
    pr = make_pr(wc, branch="example-user/docs-354-x/y")
    assert (
        wc.folder_name(pr, "IronbellyOrg/IronClaude")[0]
        == "IronClaude/example-user/2026-11-10_pr700_docs-354-x-y"
    )
    pr = make_pr(wc, branch="someone-else/docs-354")
    assert wc.folder_name(pr, "IronbellyOrg/IronClaude")[1] == "someone-else-docs-354"


# -- failures: each starts with "saved copy failed" and leaves the worktree alone --------------------


def _result(wc, code, out="", err=""):
    return wc.Result(code, out, err)


def test_a_push_refused_three_times_fails_with_push_refused(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    pushes = []

    def handler(argv, cwd):
        if "push" in argv:
            pushes.append(argv)
            return _result(wc, 1, "", "! [rejected] main -> main (fetch first)")
        return None

    c = Case(
        wc,
        runner_cls,
        throwaway_repo,
        evidence_bare,
        tmp_path,
        replies={"git": handler},
    )
    before = c.snapshot()
    result = c.run()
    assert not result.ok and result.reason == "saved copy failed: push refused"
    assert len(pushes) == 3
    assert pushes[0][:4] == ["git", "-c", wc.CREDENTIAL_HELPER, "push"]
    assert c.snapshot() == before
    assert c.remote_files(BASE) == []  # nothing reached the remote


def test_a_push_that_fails_to_authenticate_names_the_credentials(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    def handler(argv, cwd):
        if "push" in argv:
            return _result(
                wc,
                128,
                "",
                "fatal: could not read Username for 'https://x.invalid': terminal prompts disabled",
            )
        return None

    c = Case(
        wc,
        runner_cls,
        throwaway_repo,
        evidence_bare,
        tmp_path,
        replies={"git": handler},
    )
    result = c.run()
    assert result.reason == "saved copy failed: no credentials in the environment"


def test_a_refused_push_that_succeeds_on_the_second_try_after_a_rebase(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    seen = {"n": 0}

    def handler(argv, cwd):
        if "push" in argv:
            seen["n"] += 1
            if seen["n"] == 1:
                return _result(wc, 1, "", "! [rejected]")
        return None

    c = Case(
        wc,
        runner_cls,
        throwaway_repo,
        evidence_bare,
        tmp_path,
        replies={"git": handler},
    )
    result = c.run()
    assert result.ok and seen["n"] == 2
    assert len(c.remote_files(BASE)) == result.files


@pytest.mark.parametrize(
    "verb,answer,reason",
    [
        ("diff", (1, "", ""), "saved copy failed: the copy differs from origin/main"),
        (
            "ls-tree",
            (0, "one\0", ""),
            "saved copy failed: the copy on origin/main has a different file count",
        ),
    ],
)
def test_a_folder_that_differs_after_the_push_fails(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path, verb, answer, reason
):
    def handler(argv, cwd):
        return _result(wc, *answer) if verb in argv else None

    c = Case(
        wc,
        runner_cls,
        throwaway_repo,
        evidence_bare,
        tmp_path,
        replies={"git": handler},
    )
    before = c.snapshot()
    result = c.run()
    assert not result.ok and result.reason == reason
    assert c.snapshot() == before


def test_a_failed_copy_leaves_a_named_scratch_folder_and_the_worktree_untouched(
    wc, case, monkeypatch
):
    def broken(src, dst, **kw):
        raise OSError("disk full")

    monkeypatch.setattr(wc.shutil, "copy2", broken)
    before = case.snapshot()
    result = case.run()
    assert result.reason == "saved copy failed: copy failed (OSError)"
    assert result.scratch and Path(result.scratch).is_dir()
    assert result.scratch in " ".join(case.notes)  # the log names it
    assert not (Path(case.clone) / BASE).exists()
    assert case.snapshot() == before


def test_the_evidence_clone_that_cannot_be_made_is_a_failure(
    wc, runner_cls, throwaway_repo, tmp_path
):
    c = Case(wc, runner_cls, throwaway_repo, tmp_path / "no-such-repo.git", tmp_path)
    result = c.run()
    assert result.reason == "saved copy failed: the evidence repo could not be cloned"


# -- split archives, repeats and -r2 ----------------------------------------------------------------


def test_a_large_ignored_archive_is_split_into_parts_that_join_back(
    wc, case, monkeypatch
):
    monkeypatch.setattr(wc, "ARCHIVE_PART_BYTES", 2048)
    blob = os.urandom(
        10_000
    )  # does not compress, so the archive is larger than one part
    (case.path / ".dev" / "local" / "big.bin").write_bytes(blob)
    result = case.run()
    assert result.ok, result.reason
    folder = Path(case.clone) / result.folder
    parts = sorted(p for p in folder.iterdir() if ".part-" in p.name)
    assert len(parts) >= 5 and not (folder / "ignored.tar.gz").exists()
    assert all(p.stat().st_size <= 2048 for p in parts)
    joined = b"".join(p.read_bytes() for p in parts)
    import io
    import tarfile

    with tarfile.open(fileobj=io.BytesIO(joined), mode="r:gz") as tar:
        assert tar.extractfile(".dev/local/big.bin").read() == blob
    assert set(wc.archive_parts(str(folder))) == {str(p) for p in parts}
    manifest = (folder / "MANIFEST.md").read_text()
    assert all(
        f"| {p.name} | {hashlib.sha256(p.read_bytes()).hexdigest()} |" in manifest
        for p in parts
    )
    assert ".dev/local/big.bin" in (folder / "saved-paths.txt").read_text()


def test_a_repeat_run_verifies_and_a_run_with_new_files_writes_r2(wc, case):
    first = case.run()
    assert first.ok and first.folder == BASE
    before = tree_digest(Path(case.clone) / BASE)
    commits = git_in(case.bare, "rev-list", "--count", "main").strip()
    again = case.run()
    assert again.ok and again.folder == BASE and again.verified == first.verified
    assert (
        git_in(case.bare, "rev-list", "--count", "main").strip() == commits
    )  # nothing new pushed
    write(case.path / ".dev" / "tasks" / "later.md", "new\n")
    second = case.run()
    assert second.ok and second.folder == f"{BASE}-r2"
    assert (
        tree_digest(Path(case.clone) / BASE) == before
    )  # the first folder is byte-identical
    saved = (
        (Path(case.clone) / second.folder / "saved-paths.txt").read_text().splitlines()
    )
    assert saved == [".dev/tasks/later.md"]
    assert second.saved_paths == frozenset(
        {".dev/local/run.log", ".dev/tasks/a b.md", ".dev/tasks/later.md"}
    )
    assert (
        git_in(case.bare, "log", "-1", "--format=%s", "main")
        .strip()
        .endswith("topic-r2")
    )
    third = case.run()
    assert (
        third.ok and third.folder == f"{BASE}-r2"
    )  # covered by the two folders together


def test_a_file_changed_since_the_save_is_saved_again_not_assumed_covered(wc, case):
    assert case.run().ok
    write(case.path / ".dev" / "tasks" / "a b.md", "edited after the save\n")
    result = case.run()
    assert result.ok and result.folder == f"{BASE}-r2"
    assert (
        Path(case.clone) / result.folder / "files" / ".dev" / "tasks" / "a b.md"
    ).read_text() == "edited after the save\n"
    assert (
        Path(case.clone) / BASE / "files" / ".dev" / "tasks" / "a b.md"
    ).read_text() == "report\n"


def test_an_existing_folder_is_never_overwritten_and_three_is_the_limit(wc, case):
    assert case.run().ok
    for name in ("two", "three", "four"):
        write(case.path / ".dev" / "tasks" / f"{name}.md", name)
        result = case.run()
        if name == "four":
            assert (
                result.reason
                == "saved copy failed: this pull request already has three saved folders"
            )
        else:
            assert result.ok
    assert sorted(p.name for p in (Path(case.clone) / "IronClaude" / AUTHOR).iterdir() if not p.name.startswith(".")) == [
        "2026-11-10_pr700_topic", "2026-11-10_pr700_topic-r2", "2026-11-10_pr700_topic-r3",
    ]  # fmt: skip


# -- the names-only secret check -----------------------------------------------------------------------


def token_like(prefix="gh" + "p_"):
    return (
        prefix + "A1b2C3d4" * 4
    )  # assembled at run time; no literal token is committed


def assert_value_in_no_clone_file(secret: str, clone: str) -> int:
    """Read every file of the evidence clone, the git folder included; return how many."""
    seen = 0
    for p in Path(clone).rglob("*"):
        if p.is_file():
            seen += 1
            assert secret.encode() not in p.read_bytes(), p
    return seen


def test_a_token_shaped_string_stops_the_save_and_is_never_shown(wc, case, capsys):
    secret = token_like()
    (case.path / ".dev" / "local" / "notes.log").write_text(
        f"line\nkey = {secret}\n", encoding="utf-8"
    )
    before = case.snapshot()
    result = case.run()
    assert not result.ok
    assert result.reason == "saved copy failed: possible secret in .dev/local/notes.log"
    assert secret not in result.reason and secret not in " ".join(case.notes)
    out = capsys.readouterr()
    assert secret not in out.out and secret not in out.err
    assert case.snapshot() == before
    # the check runs before the evidence clone is touched, so it was never made
    assert not Path(case.clone).exists()
    assert case.remote_files(BASE) == []
    # with a clone that already holds a save, every file of it is clean too
    clean = case.path / ".dev" / "local" / "notes.log"
    clean.write_text("line\n", encoding="utf-8")
    assert case.run().ok
    clean.write_text(f"line\nkey = {secret}\n", encoding="utf-8")
    assert not case.run().ok
    assert assert_value_in_no_clone_file(secret, case.clone) > 4


def test_the_secret_check_finds_a_token_split_across_read_blocks(wc, tmp_path):
    secret = token_like()
    path = tmp_path / "f.log"
    path.write_bytes(
        b"x" * ((1 << 20) - 10) + b" " + secret.encode() + b" " + b"y" * 50
    )
    assert wc.file_has_secret(str(path)) is True
    clean = tmp_path / "clean.log"
    clean.write_bytes(b"x" * ((1 << 20) + 5000))
    assert wc.file_has_secret(str(clean)) is False


def test_file_has_secret_finds_a_token_longer_than_the_old_tail_across_a_block_edge(
    wc, tmp_path
):
    # a JWT whose first segment runs 500 bytes: the 1 MiB block edge falls 400 bytes in, so
    # its "eyJ" start is further back than the old 256-byte tail kept
    jwt = b"eyJ" + b"A" * 500 + b"." + b"B" * 20 + b"." + b"C" * 20
    path = tmp_path / "long.log"
    path.write_bytes(b"x" * ((1 << 20) - 400) + jwt + b" " + b"y" * 50)
    assert path.read_bytes().index(b"eyJ") == (1 << 20) - 400
    assert wc.file_has_secret(str(path)) is True
    assert wc._scan_stream(str(path)) is True


@pytest.mark.parametrize(
    "prefix", ["github" + "_pat_", "sk" + "-", "AKIA", "xox" + "b-"]
)
def test_other_token_shapes_are_found(wc, tmp_path, prefix):
    path = tmp_path / "f.txt"
    tail = (
        "A1B2C3D4E5F6G7H8J9K0L1M2N3O4P5Q6R7S8"
        if prefix != "AKIA"
        else "A1B2C3D4E5F6G7H8"
    )
    path.write_text(f"v = {prefix}{tail}\n", encoding="utf-8")
    assert wc.file_has_secret(str(path))


@pytest.mark.parametrize(
    "name",
    [
        ".dev/.env",
        ".dev/x/.env.local",
        ".dev/id_rsa",
        ".dev/k.pem",
        ".dev/a.key",
        ".dev/credentials.json",
        ".dev/secrets.yaml",
        ".dev/.netrc",
    ],
)
def test_secret_looking_file_names_stop_the_save(wc, case, name):
    write(case.path / name, "harmless\n")
    result = case.run(
        facts=dataclasses.replace(case.facts(), state=_with_ignored(wc, case, name))
    )
    assert result.reason == f"saved copy failed: possible secret in {name}"


def _with_ignored(wc, case, name):
    state = case.facts().state
    return dataclasses.replace(state, untracked_dev=[*state.untracked_dev, name])


def test_ordinary_file_names_and_text_do_not_trip_the_check(wc, tmp_path):
    for name in (
        ".dev/tasks/report.md",
        ".dev/keys-notes.md",
        ".dev/skeleton.txt",
        ".dev/environment.md",
    ):
        assert not wc.SECRET_NAME_RE.search(name), name
    path = tmp_path / "ok.md"
    path.write_text(
        "a branch called ghp_x and sk-short are not tokens\n", encoding="utf-8"
    )
    assert not wc.file_has_secret(str(path))


def test_regular_files_and_links_are_saved_but_not_devices_or_pipes(wc, case):
    link = case.path / ".dev" / "tasks" / "link.md"
    link.symlink_to(case.path / ".dev" / "tasks" / "a b.md")
    state = case.facts().state
    assert ".dev/tasks/link.md" in state.untracked_dev
    # a pipe is still refused, and it is never opened
    os.mkfifo(case.path / ".dev" / "tasks" / "pipe")
    piped = dataclasses.replace(
        state, untracked_dev=[*state.untracked_dev, ".dev/tasks/pipe"]
    )
    result = case.run(facts=dataclasses.replace(case.facts(), state=piped))
    assert result.reason == "saved copy failed: .dev/tasks/pipe is not a regular file"
    os.remove(case.path / ".dev" / "tasks" / "pipe")
    assert case.run().ok  # the link is saved
    bad = dataclasses.replace(case.facts().state, untracked_dev=[".dev/../README.md"])
    assert case.run(
        facts=dataclasses.replace(case.facts(), state=bad)
    ).reason.startswith("saved copy failed: unusable file name")


def test_an_earlier_folder_that_was_never_pushed_is_not_counted_as_covered(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    for failing, first_reason, again_reason in (
        ("add", "the saved folder could not be staged", "the copy on origin/main"),
        ("commit", "the evidence commit failed", "the evidence clone could not be brought"),
    ):  # fmt: skip

        def fails(argv, cwd, failing=failing):
            return _result(wc, 1, "", "refused") if failing in argv else None

        sub = tmp_path / failing
        sub.mkdir()
        c = Case(
            wc, runner_cls, throwaway_repo, evidence_bare, sub, replies={"git": fails}
        )
        first = c.run()
        assert first.reason == f"saved copy failed: {first_reason}"
        assert (Path(c.clone) / BASE).is_dir()  # renamed into place, never pushed
        c.runner = runner_cls(
            evidence_dir=c.clone
        )  # the next run has a working add and commit
        write(c.path / ".dev" / "tasks" / "new.md", "new\n")
        again = c.run()
        assert not again.ok and again.reason.startswith(
            f"saved copy failed: {again_reason}"
        )
        assert not (Path(c.clone) / f"{BASE}-r2").exists()
        assert c.remote_files(BASE) == []
        throwaway_repo = type(throwaway_repo)(
            tmp_path / f"repo-{failing}"
        )  # a fresh repo for the next pass


def test_a_commit_whose_push_failed_is_pushed_by_the_next_run_and_then_verified(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    def push_down(argv, cwd):
        if "push" in argv:
            return _result(wc, 1, "", "! [rejected] main -> main (fetch first)")
        return None

    c = Case(
        wc, runner_cls, throwaway_repo, evidence_bare, tmp_path,
        replies={"git": push_down},
    )  # fmt: skip
    first = c.run()
    assert first.reason == "saved copy failed: push refused"
    assert (Path(c.clone) / BASE).is_dir()  # committed in the clone, never pushed
    assert c.remote_files(BASE) == []
    # the next run has a working push: it publishes the pending commit, then verifies it
    c.runner = runner_cls(evidence_dir=c.clone)
    again = c.run()
    assert again.ok, again.reason
    assert again.verified.startswith(f"VERIFIED {BASE} files=")
    assert len(c.remote_files(BASE)) == again.files
    assert not (Path(c.clone) / f"{BASE}-r2").exists()  # no second folder was made


def test_a_pending_commit_whose_push_still_fails_stops_before_any_verification(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    def push_down(argv, cwd):
        if "push" in argv:
            return _result(wc, 1, "", "! [rejected]")
        return None

    c = Case(
        wc, runner_cls, throwaway_repo, evidence_bare, tmp_path,
        replies={"git": push_down},
    )  # fmt: skip
    assert c.run().reason == "saved copy failed: push refused"
    again = c.run()  # the push is still down
    assert not again.ok and again.reason == "saved copy failed: push refused"
    assert c.remote_files(BASE) == []


def test_a_pending_commit_that_this_script_did_not_make_is_never_pushed(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    def push_down(argv, cwd):
        if "push" in argv:
            return _result(wc, 1, "", "! [rejected]")
        return None

    c = Case(
        wc, runner_cls, throwaway_repo, evidence_bare, tmp_path,
        replies={"git": push_down},
    )  # fmt: skip
    assert c.run().reason == "saved copy failed: push refused"
    write(Path(c.clone) / "unrelated.txt", "not an archive\n")
    git_in(c.clone, "add", "unrelated.txt")
    git_in(c.clone, "commit", "-q", "-m", "wip: something else")
    c.runner = runner_cls(evidence_dir=c.clone)  # the push would work now
    again = c.run()
    assert not again.ok
    assert again.reason == (
        "saved copy failed: the evidence clone holds a commit this script did not make"
    )
    assert c.remote_files(BASE) == []
    on_remote = git_in(c.bare, "ls-tree", "-r", "--name-only", "main").split()
    assert on_remote == ["README.md"]  # only the seed file: nothing was published


def test_a_file_that_changes_after_the_secret_scan_is_not_saved(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    seen = {"done": False}
    holder = {}

    def edit_during_sync(argv, cwd):
        if "fetch" in argv and not seen["done"]:
            seen["done"] = True
            token = "sk" + "-" + "A1b2C3d4" * 4  # built at run time, never a literal
            (holder["case"].path / ".dev" / "tasks" / "a b.md").write_text(
                f"key={token}\n", encoding="utf-8"
            )
        return None

    c = Case(
        wc, runner_cls, throwaway_repo, evidence_bare, tmp_path,
        replies={"git": edit_during_sync},
    )  # fmt: skip
    holder["case"] = c
    result = c.run()
    assert not result.ok
    assert result.reason.endswith("changed after it was checked for secrets")
    assert c.remote_files(BASE) == []
    assert not (Path(c.clone) / BASE).exists()  # nothing was moved into place


def test_an_ignored_file_that_changes_after_the_secret_scan_is_not_saved(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    seen = {"done": False}
    holder = {}

    def edit_during_sync(argv, cwd):
        if "fetch" in argv and not seen["done"]:
            seen["done"] = True
            token = "sk" + "-" + "A1b2C3d4" * 4
            (holder["case"].path / ".dev" / "local" / "run.log").write_text(
                f"key={token}\n", encoding="utf-8"
            )
        return None

    c = Case(
        wc, runner_cls, throwaway_repo, evidence_bare, tmp_path,
        replies={"git": edit_during_sync},
    )  # fmt: skip
    holder["case"] = c
    result = c.run()
    assert not result.ok
    assert result.reason.endswith("changed after it was checked for secrets")
    assert c.remote_files(BASE) == []


@pytest.mark.skipif(os.geteuid() == 0, reason="root can read any file")
def test_an_unreadable_file_is_a_saved_copy_failed_result_not_an_exception(wc, case):
    secret_file = case.path / ".dev" / "local" / "locked.log"
    secret_file.write_text("x\n", encoding="utf-8")
    secret_file.chmod(0)
    try:
        result = case.run()
    finally:
        secret_file.chmod(0o644)
    assert not result.ok
    assert (
        result.reason == "saved copy failed: a file could not be read (PermissionError)"
    )
    assert not Path(case.clone).exists()


def test_a_file_name_that_cannot_be_written_is_a_saved_copy_failed_result(wc, case):
    odd = ".dev/tasks/" + "\udcff" + ".md"  # a name that is not valid UTF-8
    state = case.facts().state
    state = dataclasses.replace(state, untracked_dev=[*state.untracked_dev, odd])
    write_bytes = (
        case.path / ".dev" / "tasks" / (b"\xff.md".decode("utf-8", "surrogateescape"))
    )
    write_bytes.write_text("x\n", encoding="utf-8")
    result = case.run(facts=dataclasses.replace(case.facts(), state=state))
    assert not result.ok and result.reason.startswith("saved copy failed")


def test_ordinary_hyphenated_words_are_not_token_shaped(wc, tmp_path):
    path = tmp_path / "report.md"
    path.write_text(
        "disk-usage-report-for-the-workspace-today\n"
        "task-queue-length-summary-for-this-run\n"
        "mask-AKIA" + "0123456789ABCDEF\n"
        "my-ghp_" + "A1b2C3d4" * 4 + "\n",
        encoding="utf-8",
    )
    assert not wc.file_has_secret(str(path))
    real = tmp_path / "real.md"
    real.write_text(
        "key=sk" + "-" + "A1b2C3d4" * 4 + "\nid: AKIA" + "0123456789ABCDEF\n",
        encoding="utf-8",
    )
    assert wc.file_has_secret(str(real))


# -- Task 10: two clones pushing at the same time, the secret value in an existing clone ---------


def test_two_clones_pushing_different_folders_both_end_up_on_origin_main(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    from .conftest import ThrowawayRepo

    first_dir, second_dir = tmp_path / "one", tmp_path / "two"
    first_dir.mkdir()
    second_dir.mkdir()
    first = Case(wc, runner_cls, throwaway_repo, evidence_bare, first_dir)
    pushes = {"n": 0}

    def race(argv, cwd):
        """The second clone's first push loses: the first clone pushes in between."""
        if "push" in argv:
            pushes["n"] += 1
            if pushes["n"] == 1:
                assert first.run().ok  # origin/main moves under the second clone
                return _result(wc, 1, "", "! [rejected] main -> main (fetch first)")
        return None

    second = Case(
        wc,
        runner_cls,
        ThrowawayRepo(tmp_path / "repo2"),
        evidence_bare,
        second_dir,
        replies={"git": race},
    )
    result = second.run(pr=make_pr(wc, number=701))
    assert result.ok, result.reason
    assert (
        pushes["n"] == 2
    )  # refused once, then the retry after fetch and rebase went through
    folder_one, folder_two = BASE, "IronClaude/example-user/2026-11-10_pr701_topic"
    assert second.remote_files(folder_one) and second.remote_files(folder_two)
    assert result.folder == folder_two
    # a linear history: both archive commits are on main, the second on top of the first
    subjects = git_in(evidence_bare, "log", "--format=%s", "main").splitlines()
    assert subjects[:2] == [
        "archive(IronClaude): 2026-11-10 pr701 topic",
        "archive(IronClaude): 2026-11-10 pr700 topic",
    ]
    assert (
        git_in(evidence_bare, "rev-list", "--merges", "--count", "main").strip() == "0"
    )


def test_a_secret_stops_the_save_even_when_the_clone_already_exists(wc, case, capsys):
    assert case.run().ok  # the clone now exists and holds the first save
    secret = token_like()
    (case.path / ".dev" / "local" / "later.log").write_text(
        f"x {secret} y\n", encoding="utf-8"
    )
    result = case.run()
    assert result.reason == "saved copy failed: possible secret in .dev/local/later.log"
    out = capsys.readouterr()
    shown = [result.reason, " ".join(case.notes), out.out, out.err]
    assert all(secret not in text for text in shown)
    assert (
        assert_value_in_no_clone_file(secret, case.clone) > 4
    )  # every file, .git included
    assert case.remote_files(f"{BASE}-r2") == []


def test_no_test_here_pushes_to_a_network_remote_or_reads_a_credential_file():
    text = Path(__file__).read_text(encoding="utf-8")
    for needle in (
        "hosts" + ".yml",
        "git@" + "github",
        "push " + "https://",
        "~/." + "env",
        "gh auth " + "token",
    ):
        assert needle not in text, needle
    # every remote used by these tests is a local path made under tmp_path
    assert "evidence_bare" in text and "str(self.bare)" in text


def test_the_step_never_runs_a_command_the_runner_would_refuse(wc, case):
    assert case.run().ok
    verbs = {
        tuple(c.argv[:2]) if c.argv[0] != "git" else tuple(c.argv[1:2])
        for c in case.runner.commands
    }
    assert not any(
        "-D" in c.argv or "--force" in c.argv or "-f" in c.argv
        for c in case.runner.commands
    )
    assert ("add",) in verbs and ("commit",) in verbs and ("tar", "-tzf") in verbs


# -- Task 6: symlinks saved as symlinks, nested git folders saved as .git-embedded --------------------


def _spy_on_open(wc, monkeypatch):
    """Record every path the script opens, so a test can prove a link target never was."""
    import builtins

    opened: list[str] = []

    def spy(file, *args, **kwargs):
        if isinstance(file, (str, bytes, os.PathLike)):
            opened.append(os.path.realpath(os.fsdecode(file)))
        return builtins.open(file, *args, **kwargs)

    monkeypatch.setattr(wc, "open", spy, raising=False)
    return opened


def test_links_under_dev_are_saved_as_links_and_verified_without_opening_a_target(
    wc, case, tmp_path, monkeypatch
):
    import tarfile

    outside = tmp_path / "outside.txt"
    outside.write_text("outside\n", encoding="utf-8")
    outdir = tmp_path / "outdir"
    outdir.mkdir()
    (outdir / "inner.txt").write_text("inner\n", encoding="utf-8")
    tasks = case.path / ".dev" / "tasks"
    tasks.joinpath("to-file").symlink_to("a b.md")
    tasks.joinpath("to-outside").symlink_to(outside)
    tasks.joinpath("to-dir").symlink_to(outdir)
    tasks.joinpath("dangling").symlink_to("nowhere/at-all")
    ignored = case.path / ".dev" / "local"
    ignored.joinpath("ignored-link").symlink_to(outside)
    ignored.joinpath("ignored-dir-link").symlink_to(outdir)
    opened = _spy_on_open(wc, monkeypatch)
    result = case.run()
    assert result.ok, result.reason
    assert not {str(outside), str(outdir), str(outdir / "inner.txt")} & set(opened)
    folder = Path(case.clone) / result.folder
    for name, target in {
        "to-file": "a b.md", "to-outside": str(outside), "to-dir": str(outdir),
        "dangling": "nowhere/at-all",
    }.items():  # fmt: skip
        copy = folder / "files" / ".dev" / "tasks" / name
        assert copy.is_symlink() and os.readlink(copy) == target
    with tarfile.open(folder / "ignored.tar.gz") as tar:
        assert tar.getmember(".dev/local/ignored-link").issym()
        assert tar.getmember(".dev/local/ignored-dir-link").issym()
        assert not tar.getmember(".dev/local/ignored-dir-link").isdir()
    saved = (folder / "saved-paths.txt").read_text().splitlines()
    for rel in (
        ".dev/tasks/to-file", ".dev/tasks/to-outside", ".dev/tasks/to-dir",
        ".dev/tasks/dangling", ".dev/local/ignored-link", ".dev/local/ignored-dir-link",
    ):  # fmt: skip
        assert rel in saved
    assert result.saved_paths == frozenset(saved)
    # the file count includes every link, also the links to folders (ls-tree counts them)
    remote = case.remote_files(result.folder)
    assert f"{result.folder}/files/.dev/tasks/to-dir" in remote
    assert result.files == len(remote) == wc._count_files(str(folder))
    assert wc._verify_folder(case.runner, case.clone, result.folder) is None
    assert result.digests[".dev/tasks/to-dir"] == wc.digest_of(str(tasks / "to-dir"))
    # a second run finds every link already saved and writes no new folder
    again = case.run()
    assert again.ok and again.folder == result.folder


def test_a_dangling_link_does_not_break_the_next_save_of_the_same_folder(wc, case):
    (case.path / ".dev" / "tasks" / "dangling").symlink_to("nowhere")
    first = case.run()
    assert first.ok, first.reason
    write(case.path / ".dev" / "tasks" / "later.md", "later\n")
    second = case.run()
    assert second.ok and second.folder == f"{BASE}-r2"
    saved = (Path(case.clone) / second.folder / "saved-paths.txt").read_text()
    assert saved.splitlines() == [".dev/tasks/later.md"]  # the link was not saved twice


def test_a_link_replacing_a_saved_file_with_the_same_text_is_saved_again(wc, case):
    tasks = case.path / ".dev" / "tasks"
    write(tasks / "thing", "target")
    first = case.run()
    assert first.ok, first.reason
    (tasks / "thing").unlink()
    (tasks / "thing").symlink_to("target")  # same text, now a link
    second = case.run()
    assert second.ok and second.folder == f"{BASE}-r2", second.reason
    assert (Path(case.clone) / second.folder / "files/.dev/tasks/thing").is_symlink()


def test_digest_of_reads_a_link_by_its_text_and_a_file_by_its_bytes(wc, tmp_path):
    (tmp_path / "f.txt").write_bytes(b"abc")
    assert (
        wc.digest_of(str(tmp_path / "f.txt"))
        == hashlib.sha256(b"file\0abc").hexdigest()
    )
    link = tmp_path / "link"
    link.symlink_to("missing-target")
    assert wc.digest_of(str(link)) == link_digest(b"missing-target")
    link.unlink()
    link.symlink_to("other-target")
    assert wc.digest_of(str(link)) == link_digest(b"other-target")
    folder = tmp_path / "dir"
    folder.mkdir()
    (tmp_path / "dir-link").symlink_to(folder)
    assert wc.digest_of(str(tmp_path / "dir-link")) == link_digest(str(folder).encode())


def link_digest(target: bytes) -> str:
    return hashlib.sha256(b"symlink\0" + target).hexdigest()


def test_a_file_holding_the_link_prefix_and_text_never_covers_the_link(wc, tmp_path):
    (tmp_path / "file").write_bytes(b"symlink\0target")
    (tmp_path / "link").symlink_to("target")
    assert wc.digest_of(str(tmp_path / "link")) != wc.digest_of(str(tmp_path / "file"))
    top = tmp_path / "wt"
    top.mkdir()
    (top / "f").write_bytes(b"symlink\0target")
    out = tmp_path / "out"
    out.mkdir()
    parts = wc._write_archive(str(out), str(top), ["f"])
    ((_n, member),) = wc.archive_members(parts)
    assert member == wc.digest_of(str(top / "f"))  # the archive and the file agree


def test_a_link_never_has_the_digest_of_a_file_holding_its_text(wc, tmp_path):
    (tmp_path / "file").write_bytes(b"target")
    (tmp_path / "link").symlink_to("target")
    assert wc.digest_of(str(tmp_path / "link")) != wc.digest_of(str(tmp_path / "file"))
    top = tmp_path / "wt"
    top.mkdir()
    (top / "x").symlink_to("target")
    out = tmp_path / "out"
    out.mkdir()
    parts = wc._write_archive(str(out), str(top), ["x"])
    ((_name, member),) = wc.archive_members(parts)
    assert (
        member == wc.digest_of(str(top / "x")) != hashlib.sha256(b"target").hexdigest()
    )


def test_a_link_is_scanned_by_its_text_and_a_folder_is_skipped_without_raising(
    wc, tmp_path
):
    token_file = tmp_path / "token.txt"
    token_file.write_text(token_like(), encoding="utf-8")
    (tmp_path / "to-token").symlink_to(token_file)  # its target holds a token
    assert not wc.file_has_secret(str(tmp_path / "to-token"))  # never followed
    (tmp_path / "token-text").symlink_to("x/" + token_like() + "/y")
    assert wc.file_has_secret(str(tmp_path / "token-text"))
    (tmp_path / "dangling").symlink_to("nowhere")
    assert not wc.file_has_secret(str(tmp_path / "dangling"))
    (tmp_path / "sub").mkdir()
    assert wc.first_secret(str(tmp_path), ["sub", "to-token", "dangling"]) is None
    (tmp_path / ".env").mkdir()  # a folder is still checked by its name
    assert wc.first_secret(str(tmp_path), ["sub", ".env"]) == ".env"


def test_file_has_secret_checks_link_text_for_urls_only_when_asked(wc, tmp_path):
    url = b"https://u:hunter2pass@db.corp.internal/r"
    (tmp_path / "url-text").symlink_to(url.decode())  # the link text itself is the URL
    link = str(tmp_path / "url-text")
    assert wc.file_has_secret(link) is False
    assert wc.file_has_secret(link, urls=True) is True
    (tmp_path / "url.txt").write_bytes(url)  # a link whose target holds the URL
    (tmp_path / "to-url").symlink_to(tmp_path / "url.txt")
    assert (
        wc.file_has_secret(str(tmp_path / "to-url"), urls=True) is False
    )  # never opened
    assert (
        wc.file_has_secret(str(tmp_path / "url.txt")) is False
    )  # the default is token-only
    assert wc.file_has_secret(str(tmp_path / "url.txt"), urls=True) is True


def test_check_save_paths_takes_links_and_nested_folders_but_not_pipes_or_escapes(
    wc, case, tmp_path
):
    nested = case.path / ".dev" / "nested"
    nested.mkdir()
    git_in(nested, "init", "-q", "-b", "main")
    (case.path / ".dev" / "tasks" / "dangling").symlink_to("nowhere")
    (case.path / ".dev" / "tasks" / "up").symlink_to(tmp_path)
    ok = [".dev/tasks/dangling", ".dev/tasks/up", ".dev/nested", ".dev/nested/"]
    assert wc.check_save_paths(str(case.path), ok) is None
    os.mkfifo(case.path / ".dev" / "tasks" / "pipe")
    assert wc.check_save_paths(str(case.path), [".dev/tasks/pipe"]) == (
        ".dev/tasks/pipe is not a regular file"
    )
    (case.path / ".dev" / "plain-dir").mkdir()  # a folder without its own .git
    assert wc.check_save_paths(str(case.path), [".dev/plain-dir"]).endswith(
        "is not a regular file"
    )
    # a link whose own place is reached through a link to another folder is outside
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / "elsewhere" / "inner").symlink_to("x")
    (case.path / ".dev" / "escape").symlink_to(tmp_path / "elsewhere")
    assert wc.check_save_paths(str(case.path), [".dev/escape/inner"]) == (
        ".dev/escape/inner is outside the worktree"
    )


def test_a_socket_under_dev_is_refused_as_not_a_regular_file(wc, case, monkeypatch):
    import socket

    tasks = case.path / ".dev" / "tasks"
    monkeypatch.chdir(
        tasks
    )  # a socket path is limited to about 108 bytes: bind a short name
    sock = socket.socket(socket.AF_UNIX)
    try:
        sock.bind("s.sock")
        assert wc.check_save_paths(str(case.path), [".dev/tasks/s.sock"]) == (
            ".dev/tasks/s.sock is not a regular file"
        )
    finally:
        sock.close()


def test_an_archive_stores_a_link_as_a_link_and_a_nested_git_folder_as_git_embedded(
    wc, tmp_path
):
    import tarfile

    top = tmp_path / "wt"
    (top / "d" / ".git").mkdir(parents=True)
    (top / "d" / ".git" / "HEAD").write_text("ref\n", encoding="utf-8")
    (top / "d" / "link").symlink_to("../outside-target")
    out = tmp_path / "out"
    out.mkdir()
    parts = wc._write_archive(str(out), str(top), ["d/.git/HEAD", "d/link"])
    with tarfile.open(parts[0]) as tar:
        assert sorted(tar.getnames()) == ["d/.git-embedded/HEAD", "d/link"]
        assert tar.getmember("d/link").issym()
    members = dict(wc.archive_members(parts))
    assert members["d/link"] == link_digest(b"../outside-target")
    assert members["d/.git-embedded/HEAD"] == hashlib.sha256(b"file\0ref\n").hexdigest()


def test_a_symlink_to_a_folder_under_a_saved_folder_counts_as_a_file(wc, tmp_path):
    (tmp_path / "saved" / "sub").mkdir(parents=True)
    (tmp_path / "saved" / "real.txt").write_text("x", encoding="utf-8")
    (tmp_path / "saved" / "to-dir").symlink_to(tmp_path / "saved" / "sub")
    (tmp_path / "saved" / "dangling").symlink_to("nowhere")
    assert wc._count_files(str(tmp_path / "saved")) == 3


# nested git folders


def make_nested(case, where=".dev/nested"):
    folder = case.path / where
    folder.mkdir(parents=True)
    git_in(folder, "init", "-q", "-b", "main")
    write(folder / "a.txt", "hello\n")
    git_in(folder, "add", "-A")
    git_in(folder, "commit", "-q", "-m", "one")
    return folder


def scan(case, folder):
    return case.wc.scan_nested_repos(case.runner, [str(folder)], str(case.path))


def assert_names_only(reason, secret):
    assert reason and secret not in reason


def test_a_clean_nested_repository_passes_the_scan(case):
    assert scan(case, make_nested(case)) is None


def test_a_nested_folder_is_saved_as_git_embedded_and_verified_as_plain_files(wc, case):
    import tarfile

    make_nested(case)
    make_nested(case, ".dev/local/nested2")  # the same, under an ignored folder
    result = case.run()
    assert result.ok, result.reason
    folder = Path(case.clone) / result.folder
    nested = folder / "files" / ".dev" / "nested"
    assert (nested / ".git-embedded" / "HEAD").is_file() and not (
        nested / ".git"
    ).exists()
    remote = case.remote_files(result.folder)
    assert not any("/.git/" in n for n in remote)
    assert f"{result.folder}/files/.dev/nested/.git-embedded/HEAD" in remote
    assert f"{result.folder}/files/.dev/nested/a.txt" in remote
    modes = git_in(case.bare, "ls-tree", "-r", "main", result.folder)
    assert not any(line.startswith("160000") for line in modes.splitlines())
    saved = (folder / "saved-paths.txt").read_text().splitlines()
    assert ".dev/nested/.git/HEAD" in saved  # the original path is recorded
    assert ".dev/local/nested2/.git/HEAD" in saved
    assert not any(".git-embedded" in p for p in saved)
    with tarfile.open(folder / "ignored.tar.gz") as tar:
        assert ".dev/local/nested2/.git-embedded/HEAD" in tar.getnames()
    assert result.saved_paths == frozenset(saved)
    assert wc._verify_folder(case.runner, case.clone, result.folder) is None
    assert case.run().folder == result.folder  # a second run finds it all covered


def test_a_remote_url_with_a_plain_password_refuses_the_save_by_file_name(case, capsys):
    folder = make_nested(case)
    url = "https://someone:hunter2pass@example.invalid/r.git"
    git_in(folder, "remote", "add", "origin", url)
    reason = scan(case, folder)
    assert reason == "possible secret in .dev/nested/.git/config"
    result = case.run()
    assert result.reason == f"saved copy failed: {reason}"
    assert not Path(case.clone).exists()  # nothing was written
    assert "hunter2pass" not in " ".join(case.notes) + capsys.readouterr().out


def test_a_token_shaped_remote_credential_refuses_the_save_by_file_name(case):
    folder = make_nested(case)
    secret = token_like()
    git_in(
        folder, "remote", "add", "origin", f"https://x:{secret}@example.invalid/r.git"
    )
    reason = scan(case, folder)
    assert reason == "possible secret in .dev/nested/.git/config"
    assert_names_only(reason, secret)


def test_a_url_without_a_password_is_not_a_credential(wc):
    assert not wc.url_credential("url = https://example.invalid/r.git\n")
    assert not wc.url_credential("url = git@example.invalid:r.git\n")
    assert not wc.url_credential("url = https://user@example.invalid/r.git\n")
    assert wc.url_credential("url = https://user:pw@example.invalid/r.git\n")


def _commit_secret(folder, name="s.txt", branch=None):
    if branch:
        git_in(folder, "checkout", "-q", "-b", branch)
    write(folder / name, f"key = {token_like()}\n")
    git_in(folder, "add", name)
    git_in(folder, "commit", "-q", "-m", "secret")


def test_a_token_only_on_a_branch_that_is_not_checked_out_refuses_the_save(case):
    folder = make_nested(case)
    _commit_secret(folder, branch="other")
    git_in(folder, "checkout", "-q", "main")
    assert not (folder / "s.txt").exists()
    reason = scan(case, folder)
    assert reason.startswith("possible secret in a git object of .dev/nested (")
    assert_names_only(reason, token_like())


def test_a_token_only_in_a_plain_stash_refuses_the_save(case):
    folder = make_nested(case)
    write(folder / "a.txt", f"hello {token_like()}\n")
    git_in(folder, "stash")
    assert (folder / "a.txt").read_text() == "hello\n"
    reason = scan(case, folder)
    assert reason.startswith("possible secret in a git object of .dev/nested")
    assert_names_only(reason, token_like())


def test_a_token_only_in_an_unreachable_blob_refuses_the_save(case, tmp_path):
    folder = make_nested(case)
    loose = write(tmp_path / "loose.txt", f"{token_like()}\n")
    git_in(folder, "hash-object", "-w", str(loose))
    reason = scan(case, folder)
    assert reason.startswith("possible secret in a git object of .dev/nested")
    assert_names_only(reason, token_like())


def test_a_token_only_in_a_staged_blob_refuses_the_save(case):
    folder = make_nested(case)
    write(folder / "staged.txt", f"{token_like()}\n")
    git_in(folder, "add", "staged.txt")
    os.remove(folder / "staged.txt")
    reason = scan(case, folder)
    assert reason.startswith("possible secret in a git object of .dev/nested")
    assert_names_only(reason, token_like())


def test_a_token_only_in_a_deleted_file_of_an_old_commit_refuses_the_save(case):
    folder = make_nested(case)
    _commit_secret(folder)
    git_in(folder, "rm", "-q", "s.txt")
    git_in(folder, "commit", "-q", "-m", "remove it")
    reason = scan(case, folder)
    assert reason.startswith("possible secret in a git object of .dev/nested")
    assert_names_only(reason, token_like())


def test_a_secret_named_historical_file_equal_to_another_file_is_refused_by_name(case):
    folder = make_nested(case)
    same = "password = hunter2-not-a-known-token-shape\n"
    write(folder / "aaa.txt", same)
    write(folder / "secrets.json", same)
    git_in(folder, "add", "-A")
    git_in(folder, "commit", "-q", "-m", "both")
    git_in(folder, "rm", "-q", "secrets.json")
    git_in(folder, "commit", "-q", "-m", "drop")
    reason = scan(case, folder)
    assert reason == (
        "possible secret in .dev/nested: a secret-named path in its history (secrets.json)"
    )


def test_a_secret_named_file_in_the_history_refuses_the_save_by_name(case):
    folder = make_nested(case)
    write(folder / ".env", "NAME=placeholder\n")
    git_in(folder, "add", "-f", ".env")
    git_in(folder, "commit", "-q", "-m", "env")
    git_in(folder, "rm", "-q", ".env")
    git_in(folder, "commit", "-q", "-m", "drop")
    reason = scan(case, folder)
    assert reason == (
        "possible secret in .dev/nested: a secret-named path in its history (.env)"
    )


@pytest.mark.parametrize("kind", ["commit", "tree", "commit-packed"])
def test_a_secret_named_path_only_in_a_dangling_object_refuses_the_save_by_name(
    case, tmp_path, kind
):
    folder = make_nested(case)
    plain = write(tmp_path / "plain.txt", "plain\n")
    blob = git_in(folder, "hash-object", "-w", str(plain)).strip()
    git_in(folder, "update-index", "--add", "--cacheinfo", f"100644,{blob},keys/id_rsa")
    tree = git_in(folder, "write-tree").strip()
    if kind != "tree":
        git_in(folder, "commit-tree", tree, "-m", "dangling")  # no ref, no reflog entry
    git_in(folder, "update-index", "--force-remove", "keys/id_rsa")
    if kind == "commit-packed":
        git_in(folder, "repack", "-a", "-d", "--keep-unreachable", "-q")
    # the preconditions that make this the gap: no name check can see the path
    listing = raw_git(
        folder, "rev-list", "--objects", "--all", "--reflog", "--indexed-objects"
    )
    history = raw_git(
        folder, "log", "--format=", "--name-only", "-z", "--no-renames", "-m", "--all",
        "--reflog",
    )  # fmt: skip
    assert b"id_rsa" not in listing and b"id_rsa" not in history
    assert tree.encode() in raw_git(
        folder, "cat-file", "--batch-all-objects", "--batch-check"
    )
    reason = (
        "possible secret in .dev/nested: a secret-named path in its history (id_rsa)"
    )
    assert scan(case, folder) == reason
    result = case.run()
    assert not result.ok and result.reason == "saved copy failed: " + reason
    assert not Path(case.clone).exists()


_ID20 = bytes(range(20))
_ID32 = bytes(range(32))


def _object_record(body, hex_len=40, kind=b"tree"):
    """One ``cat-file --batch`` record: ``<oid> <type> <len>``, the body, a newline."""
    return b"%s %s %d\n" % (b"a" * hex_len, kind, len(body)) + body + b"\n"


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(
            _object_record(b"100644 a.txt\0" + _ID20 + b"40000 docs\0" + _ID20),
            None,
            id="sha1-tree",
        ),
        pytest.param(
            _object_record(
                b"100644 a.txt\0" + _ID32 + b"40000 docs\0" + _ID32, hex_len=64
            ),
            None,
            id="sha256-tree",
        ),
        pytest.param(_object_record(b""), None, id="empty-tree"),
        pytest.param(
            _object_record(b"40000 secrets\0" + _ID20), "secrets", id="directory-entry"
        ),
        pytest.param(
            _object_record(b"160000 id_rsa\0" + _ID20), "id_rsa", id="gitlink-entry"
        ),
        pytest.param(
            _object_record(b"100644 docs\n.env\0" + _ID20), ".env", id="newline-name"
        ),
        pytest.param(
            _object_record(b"040000 .env.d\0" + _ID20), ".env.d", id="zero-padded-mode"
        ),
        pytest.param(
            _object_record(b"100644 id_rsa\0" + _ID20, kind=b"blob"),
            None,
            id="blob-record-is-not-parsed",
        ),
    ],
)
def test_the_tree_entry_parser_reads_valid_trees(wc, data, expected):
    assert wc._secret_tree_entry(data) == expected


@pytest.mark.parametrize(
    "data",
    [
        pytest.param(_object_record(b"abcde"), id="junk-bytes"),
        pytest.param(_object_record(b"100644 x"), id="no-nul"),
        pytest.param(_object_record(b"10x644 x\0" + _ID20), id="mode-not-octal"),
        pytest.param(_object_record(b" x\0" + _ID20), id="empty-mode"),
        pytest.param(_object_record(b"1006440 x\0" + _ID20), id="mode-too-long"),
        pytest.param(_object_record(b"100644 \0" + _ID20), id="empty-name"),
        pytest.param(_object_record(b"100644 x\0" + _ID20[:10]), id="truncated-id"),
        pytest.param(
            _object_record(b"100644 x\0" + _ID20 + b"10"), id="trailing-bytes"
        ),
        pytest.param(
            _object_record(b"100644 x\0" + _ID20, hex_len=64),
            id="sha256-header-sha1-id",
        ),
        pytest.param(
            _object_record(b"100644 x\0" + _ID20, hex_len=50), id="unknown-id-width"
        ),
        pytest.param(_object_record(b"100644 a/b\0" + _ID20), id="name-holding-slash"),
    ],
)
def test_the_tree_entry_parser_refuses_unreadable_trees(wc, data):
    with pytest.raises(ValueError):
        wc._secret_tree_entry(data)


@pytest.mark.parametrize(
    "path",
    [
        ".env", "x/.env.local", "a/.env.d/x.txt", "secrets/readme.md", "k.pem", "a.pem/x",
        "dir/id_rsa", "ok/notes.md", "credentials/a", "docs/notes.md",
    ],
)  # fmt: skip
def test_the_per_part_name_rule_matches_the_full_path_rule(wc, path):
    parts = path.split("/")
    prefixes = ["/".join(parts[: i + 1]) for i in range(len(parts))]
    full = any(wc.SECRET_NAME_RE.search(prefix) for prefix in prefixes)
    assert full == (wc._secret_name_part(path) is not None)


def test_a_tree_object_that_cannot_be_parsed_refuses_the_save_with_the_exact_reason(
    case, monkeypatch
):
    def raise_value_error(data):
        raise ValueError("a tree object could not be read")

    folder = make_nested(case)
    monkeypatch.setattr(case.wc, "_secret_tree_entry", raise_value_error)
    assert scan(case, folder) == (
        ".dev/nested could not be scanned (a tree object could not be read)"
    )


def _index_only_path(case, name):
    """A nested repository whose index holds ``name`` sharing the blob of ``a.txt``."""
    folder = make_nested(case)
    blob = git_in(folder, "hash-object", "-w", str(folder / "a.txt")).strip()
    git_in(folder, "update-index", "--add", "--cacheinfo", f"100644,{blob},{name}")
    return folder  # no working file, no write-tree, no commit


@pytest.mark.parametrize(
    "name, part",
    [("secrets.json", "secrets.json"), ("secrets/a.txt", "secrets")],
)
def test_an_index_only_secret_named_path_sharing_a_blob_refuses_the_save_by_name(
    case, name, part
):
    folder = _index_only_path(case, name)
    index = raw_git(folder, "ls-files", "-z", "--cached")
    assert b"a.txt" in index and name.encode() in index
    listing = raw_git(
        folder, "rev-list", "--objects", "--all", "--reflog", "--indexed-objects"
    )
    history = raw_git(folder, "log", *case.wc._NESTED_PATHS_TAIL)
    assert name.encode() not in listing and name.encode() not in history
    reason = (
        f"possible secret in .dev/nested: a secret-named path in its index ({part})"
    )
    assert scan(case, folder) == reason
    result = case.run()
    assert not result.ok and not Path(case.clone).exists()


def test_an_index_name_holding_a_newline_refuses_with_a_single_line_reason(case):
    try:
        folder = _index_only_path(case, "docs\n.env")
    except subprocess.CalledProcessError as exc:  # a git that rejects such a path
        pytest.skip(f"update-index refused a newline in a path: {exc.returncode}")
    reason = scan(case, folder)
    assert reason is not None and "\n" not in reason
    assert reason.endswith("a secret-named path in its index (.env)")


def test_a_clean_index_only_path_sharing_a_blob_is_not_refused(case):
    folder = _index_only_path(case, "b.txt")
    assert b"b.txt" in raw_git(folder, "ls-files", "-z", "--cached")
    assert scan(case, folder) is None


@pytest.mark.parametrize("kind", ["gitfile", "modules", "worktrees", "alternates"])
def test_a_nested_git_folder_that_has_another_object_store_is_refused(case, kind):
    import shutil

    folder = make_nested(case)
    git = folder / ".git"
    if kind == "gitfile":
        shutil.rmtree(git)
        git.write_text("gitdir: /somewhere/else\n", encoding="utf-8")
    elif kind == "alternates":
        write(git / "objects" / "info" / "alternates", "/elsewhere/objects\n")
    else:
        (git / kind).mkdir()
    reason = scan(case, folder)
    assert reason and ".dev/nested" in reason and "/elsewhere" not in reason
    result = case.run()
    assert not result.ok and result.reason == f"saved copy failed: {reason}"
    assert not Path(case.clone).exists()


@pytest.mark.parametrize("kind", ["gc-clean", "commit-graph-and-midx"])
def test_a_clean_repository_after_gc_commit_graph_and_multi_pack_index_passes(
    case, kind
):
    folder = make_nested(case)
    assert scan(case, folder) is None  # loose objects
    git_in(folder, "gc", "-q")
    assert any((folder / ".git" / "objects" / "pack").glob("*.pack"))
    assert scan(case, folder) is None  # packed objects
    if kind == "commit-graph-and-midx":
        git_in(folder, "commit-graph", "write", "--reachable")
        git_in(folder, "multi-pack-index", "write")
        assert (folder / ".git" / "objects" / "info" / "commit-graph").is_file()
        assert (folder / ".git" / "objects" / "pack" / "multi-pack-index").is_file()
        assert scan(case, folder) is None


def test_plain_text_under_objects_that_holds_no_token_passes(case):
    folder = make_nested(case)
    write(folder / ".git" / "objects" / "stray.txt", "stray note\n")
    assert scan(case, folder) is None


@pytest.mark.parametrize(
    "rel",
    ["objects/info/commit-graphs/notes.txt", "objects/info/packs", "objects/stray.txt"],
)
def test_a_token_in_a_file_under_objects_that_cat_file_never_reads_refuses_the_save(
    case, rel
):
    folder = make_nested(case)
    secret = token_like()
    write(folder / ".git" / rel, f"note {secret}\n")
    reason = scan(case, folder)
    assert reason == f"possible secret in .dev/nested/.git/{rel}"
    assert_names_only(reason, secret)
    result = case.run()  # the whole save stops too, and writes nothing to the clone
    assert result.reason == f"saved copy failed: {reason}"
    assert not Path(case.clone).exists()


def test_a_password_url_in_a_file_under_objects_refuses_the_save(case):
    folder = make_nested(case)
    write(
        folder / ".git" / "objects" / "info" / "extra",
        "u = https://a:hunter2pass@x.invalid/r\n",
    )
    reason = scan(case, folder)
    assert reason == "possible secret in .dev/nested/.git/objects/info/extra"
    assert "hunter2pass" not in reason


def test_a_secret_named_file_under_objects_refuses_the_save_by_name(case):
    folder = make_nested(case)
    write(folder / ".git" / "objects" / "info" / "server.key", "plain\n")
    assert (
        scan(case, folder)
        == "possible secret in .dev/nested/.git/objects/info/server.key"
    )


def test_a_token_appended_to_a_real_pack_index_refuses_the_save(case):
    folder = make_nested(case)
    git_in(folder, "gc", "-q")
    pack_dir = folder / ".git" / "objects" / "pack"
    idx = next(pack_dir.glob("pack-*.idx"))
    pack = idx.with_suffix(".pack")
    secret = token_like()
    # the last 40 bytes of an index are the pack's checksum and its own; a token there
    # leaves git able to read the pack once the pack's last 20 bytes agree
    mark = (
        b" " + secret.encode() + b"000"
    )  # 40 bytes; the space keeps the token shape intact
    for path, data in (
        (idx, idx.read_bytes()[:-40] + mark),
        (pack, pack.read_bytes()[:-20] + mark[:20]),
    ):
        path.chmod(0o644)
        path.write_bytes(data)
    reason = scan(case, folder)
    assert reason == f"possible secret in .dev/nested/.git/objects/pack/{idx.name}"
    assert_names_only(reason, secret)


@pytest.mark.parametrize("what", ["link-to-file", "link-to-folder"])
def test_a_link_under_objects_refuses_the_save(case, what):
    folder = make_nested(case)
    objects = folder / ".git" / "objects"
    if what == "link-to-file":
        (objects / "info" / "link").symlink_to("../../HEAD")
    else:
        (objects / "linkdir").symlink_to("../refs")
    assert (
        scan(case, folder) == ".dev/nested has a link or special file in .git/objects"
    )


def test_a_pipe_under_objects_refuses_the_save_without_opening_it(case):
    folder = make_nested(case)
    os.mkfifo(folder / ".git" / "objects" / "info" / "pipe")
    assert (
        scan(case, folder) == ".dev/nested has a link or special file in .git/objects"
    )


def test_a_link_outside_objects_is_scanned_by_its_text_only(case, tmp_path):
    folder = make_nested(case)
    target = write(tmp_path / "elsewhere.txt", f"{token_like()}\n")
    (folder / ".git" / "note-link").symlink_to(target)  # its target holds a token
    assert scan(case, folder) is None  # the target is never opened
    (folder / ".git" / "text-link").symlink_to("x/" + token_like())
    assert scan(case, folder) == "possible secret in .dev/nested/.git/text-link"
    (folder / ".git" / "text-link").unlink()
    (folder / ".git" / "url-link").symlink_to("https://u:hunter2pass@x.invalid/r")
    assert scan(case, folder) == "possible secret in .dev/nested/.git/url-link"


def test_a_secret_named_link_in_a_nested_git_folder_refuses_the_save_by_name(
    case, tmp_path
):
    folder = make_nested(case)
    target = write(tmp_path / "plain.txt", "harmless\n")
    (folder / ".git" / "plain-link").symlink_to(target)  # a benign name and plain text
    assert scan(case, folder) is None
    (folder / ".git" / "id_rsa").symlink_to(target)  # the text holds no token shape
    assert scan(case, folder) == "possible secret in .dev/nested/.git/id_rsa"


UNREAD = ".dev/nested has git data in .git/objects that git did not read"


def _zlib_token():
    import zlib

    return zlib.compress(b"blob 40\0" + token_like().encode())


def test_a_pack_header_file_without_an_index_refuses_the_save(case):
    folder = make_nested(case)
    (folder / ".git" / "objects" / "pack" / "pack-abc123.pack").write_bytes(
        b"PACK\0\0\0\2" + b"\0" * 24
    )
    assert scan(case, folder) == UNREAD


def test_a_compressed_tmp_pack_file_refuses_the_save_though_a_raw_scan_sees_nothing(
    case,
):
    folder = make_nested(case)
    blob = _zlib_token()
    assert token_like().encode() not in blob
    (folder / ".git" / "objects" / "pack" / "tmp_pack_x").write_bytes(blob)
    reason = scan(case, folder)
    assert reason == UNREAD
    assert_names_only(reason, token_like())


def test_a_file_named_like_a_loose_object_that_cat_file_did_not_list_refuses_the_save(
    case,
):
    folder = make_nested(case)
    # 62 hex digits is a loose name of a sha256 store; this store is sha1, so git lists nothing
    name = "ab/" + "c" * 62
    (folder / ".git" / "objects" / "ab").mkdir(exist_ok=True)
    (folder / ".git" / "objects" / name).write_bytes(_zlib_token())
    assert scan(case, folder) == UNREAD


@pytest.mark.parametrize("failing", ["cat-file", "rev-list", "ls-files"])
def test_a_failing_scan_command_refuses_the_save(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path, failing
):
    def handler(argv, cwd):
        if failing in argv and (
            "--indexed-objects" in argv or "--batch" in argv or "--cached" in argv
        ):
            return _result(wc, 1, "", "boom")
        return None

    c = Case(
        wc,
        runner_cls,
        throwaway_repo,
        evidence_bare,
        tmp_path,
        replies={"git": handler},
    )
    make_nested(c)
    assert scan(c, c.path / ".dev" / "nested") == (
        ".dev/nested could not be scanned (git failed)"
    )
    assert not c.run().ok and not Path(c.clone).exists()


def test_a_scan_output_over_the_cap_refuses_the_save(wc, case, monkeypatch):
    folder = make_nested(case)
    assert scan(case, folder) is None
    monkeypatch.setattr(wc, "SAVE_MAX_BYTES", 10)
    reason = scan(case, folder)
    assert reason == ".dev/nested could not be scanned (its git output is too large)"
    result = case.run()
    assert not result.ok and not Path(case.clone).exists()


def test_an_object_list_that_cannot_be_read_refuses_the_save(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    def handler(argv, cwd):
        if "--batch-all-objects" in argv:
            return wc.Result(0, "", "", stdout_bytes=b"not an object list\n")
        return None

    c = Case(
        wc,
        runner_cls,
        throwaway_repo,
        evidence_bare,
        tmp_path,
        replies={"git": handler},
    )
    folder = make_nested(c)
    assert scan(c, folder) == (
        ".dev/nested could not be scanned (its object list could not be read)"
    )


def test_nested_scans_run_only_through_the_registered_nested_shapes(case):
    folder = make_nested(case)
    assert scan(case, folder) is None
    shapes = [tuple(c.argv) for c in case.runner.commands]
    assert ("git", "cat-file", "--batch-all-objects", "--batch") in shapes
    assert (
        "git", "rev-list", "--objects", "--all", "--reflog", "--indexed-objects",
    ) in shapes  # fmt: skip
    assert ("git", "ls-files", "-z", "--cached") in shapes
    assert os.path.realpath(folder) in case.runner.nested


def test_a_changed_path_that_is_a_folder_does_not_make_first_secret_raise(wc, case):
    make_nested(case)
    assert wc.first_secret(str(case.path), [".dev/nested", ".dev/nested/"]) is None


def test_a_token_split_across_two_blocks_of_a_nested_git_file_is_found(wc, tmp_path):
    secret = token_like()
    path = tmp_path / "f"
    path.write_bytes(b"x" * ((1 << 20) - 10) + b" " + secret.encode() + b" tail")
    assert wc._scan_stream(str(path)) is True
    url = tmp_path / "u"
    url.write_bytes(b"x" * ((1 << 20) - 20) + b"https://a:hunter2pass@h.invalid/r")
    assert wc._scan_stream(str(url)) is True
    clean = tmp_path / "clean"
    clean.write_bytes(b"x" * ((1 << 20) + 100))
    assert wc._scan_stream(str(clean)) is False
    os.mkfifo(tmp_path / "pipe")
    assert wc._scan_stream(str(tmp_path / "pipe")) is False  # never opened


def test_a_pipe_in_a_nested_git_folder_outside_objects_refuses_the_save(case):
    folder = make_nested(case)
    os.mkfifo(folder / ".git" / "pipe")
    assert scan(case, folder) == ".dev/nested has a special file in .git (pipe)"


@pytest.mark.skipif(os.geteuid() == 0, reason="root can read any file")
def test_an_unreadable_file_in_a_nested_git_folder_refuses_the_save_by_error_type(case):
    folder = make_nested(case)
    hidden = write(folder / ".git" / "objects" / "info" / "hidden", "plain\n")
    hidden.chmod(0)
    try:
        assert (
            scan(case, folder) == ".dev/nested could not be scanned (PermissionError)"
        )
    finally:
        hidden.chmod(0o600)


@pytest.mark.skipif(os.geteuid() == 0, reason="root can read any file")
def test_a_folder_in_a_nested_git_folder_that_cannot_be_listed_is_not_skipped(case):
    folder = make_nested(case)
    closed = folder / ".git" / "objects" / "closed"
    write(closed / "note", f"{token_like()}\n")
    closed.chmod(0)
    try:
        assert (
            scan(case, folder) == ".dev/nested could not be scanned (PermissionError)"
        )
    finally:
        closed.chmod(0o700)


@pytest.mark.skipif(os.geteuid() == 0, reason="root can read any file")
def test_an_unreadable_folder_in_a_nested_checkout_refuses_the_save_and_writes_nothing(
    case,
):
    folder = make_nested(case)
    closed = folder / "closed"
    write(closed / "note", "plain\n")
    closed.chmod(0)
    try:
        result = case.run()
    finally:
        closed.chmod(0o700)
    assert not result.ok
    assert "a folder could not be listed (PermissionError)" in result.reason
    assert not Path(case.clone).exists()
    assert case.remote_files(BASE) == []


def test_a_token_in_a_working_file_of_a_nested_folder_is_still_found_by_the_top_scan(
    case,
):
    make_nested(case)
    secret = token_like()
    write(case.path / ".dev" / "nested" / "new.txt", f"key = {secret}\n")
    result = case.run()
    assert result.reason == "saved copy failed: possible secret in .dev/nested/new.txt"
    assert secret not in result.reason and not Path(case.clone).exists()


def test_a_file_that_changes_while_the_nested_scan_runs_is_not_saved(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
):
    seen = {"done": False}
    holder = {}

    def edit_during_scan(argv, cwd):
        if "cat-file" in argv and not seen["done"]:
            seen["done"] = True
            (holder["case"].path / ".dev" / "tasks" / "a b.md").write_text(
                "changed during the scan\n", encoding="utf-8"
            )
        return None

    c = Case(
        wc, runner_cls, throwaway_repo, evidence_bare, tmp_path,
        replies={"git": edit_during_scan},
    )  # fmt: skip
    holder["case"] = c
    make_nested(c)
    result = c.run()
    assert not result.ok
    assert result.reason.endswith("changed after it was checked for secrets")
    assert c.remote_files(BASE) == []


# -- unshared work: tracked edits as patches, local-only commits as a bundle (Task 7) ---------------

PATCH_FLAGS = (
    "--binary", "--full-index", "--no-renames", "--no-ext-diff", "--no-textconv", "--no-color",
    "--src-prefix=a/", "--dst-prefix=b/",
)  # fmt: skip
TRACKED = "tracked-changes.patch"
STAGED = "tracked-changes-staged.patch"


def filler(seed: int, size: int = 12800) -> bytes:
    """Deterministic bytes that do not compress and hold no token shape."""
    out = b"".join(
        hashlib.sha256(f"{seed}-{i}".encode()).digest() for i in range(size // 32)
    )
    return b"\x00" + out


def raw_git(cwd, *args) -> bytes:
    env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1")
    return subprocess.run(
        ["git", *args], cwd=cwd, env=env, check=True, capture_output=True
    ).stdout


def prep(case):
    """Fixtures committed on main and pushed to a local bare origin, then the worktree is moved to them."""
    main, token = case.repo.main, token_like()
    files = {
        "tracked.txt": b"one\ntwo\nthree\n",
        "latin.txt": b"caf\xe9\nline2\nline3\n",
        "bin.dat": b"\x00\x01base",
        "bin2.dat": b"\x00\x02base",
        "big.dat": filler(1),
        "tokenbin.dat": b"\x00" + token.encode() + b"\x00",
        "tokenbin2.dat": b"\x00" + token.encode() + b"\x00",
        "fixture.txt": f"a\nkey = {token}\nb\nc\nd\ne\nf\ng\nh\n".encode(),
        ".env": b"NAME=placeholder\n",
    }
    for name, data in files.items():
        (main / name).write_bytes(data)
    git_in(main, "add", "-A")
    git_in(main, "add", "-f", ".env")
    git_in(main, "commit", "-q", "-m", "fixtures")
    case.origin = case.repo.use_local_bare_origin()
    git_in(case.path, "reset", "-q", "--hard", "main")
    git_in(
        case.path, "update-ref", "refs/remotes/origin/main", "HEAD"
    )  # a local commit now has a prerequisite
    case.runner.register_worktree(str(case.path))
    return case


def local_commit(case, rel="new.txt", data=b"local\n", force=False):
    (case.path / rel).write_bytes(data)
    git_in(case.path, "add", *(["-f"] if force else []), rel)
    git_in(case.path, "commit", "-q", "-m", f"local {rel}")


def read_work(case):
    return case.wc.read_unshared_work(case.runner, case.facts())


def refused(case, tmp_path, secret=None, untouched=True):
    """Run phase 1 expecting a refusal; the worktree and the partial folder stay untouched."""
    partial = tmp_path / "partial"
    partial.mkdir(exist_ok=True)
    before = case.snapshot()
    res = read_work(case)
    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
    assert res.reason.startswith("saved copy failed: ")
    assert secret is None or secret not in res.reason
    assert os.listdir(partial) == [] and (not untouched or case.snapshot() == before)
    return res.reason


def record_tempdirs(case):
    """The private folders the script registers, in order; the runner itself is otherwise unchanged."""
    seen: list[str] = []
    register = case.runner.register_tempdir

    def spy(folder):
        seen.append(folder)
        register(folder)

    case.runner.register_tempdir = spy
    return seen


def hook_git(case, fn):
    """Call ``fn(argv, cwd)`` before each git command and then run the command for real."""

    def handler(argv, cwd):
        fn(argv, cwd)

    case.runner.replies["git"] = handler


def test_a_staged_binary_rename_is_scanned_and_saved_not_refused(wc, case):
    prep(case)
    git_in(case.path, "mv", "bin.dat", "moved.dat")  # a pure rename of a binary file
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), work
    assert b"rename from" not in work.staged_patch
    assert (
        b"deleted file mode" in work.staged_patch and b"moved.dat" in work.staged_patch
    )


def test_a_staged_binary_rename_with_a_token_is_still_refused(wc, case, tmp_path):
    prep(case)
    git_in(case.path, "mv", "tokenbin.dat", "moved.dat")
    assert "moved.dat" in refused(case, tmp_path)


def test_tracked_staged_and_local_work_are_saved_as_the_raw_git_output(
    wc, case, tmp_path
):
    prep(case)
    w = case.path
    local_commit(case)
    (w / "latin.txt").write_bytes(
        b"caf\xe9\nline2 edited\nline3\n"
    )  # a non-UTF-8 text edit
    (w / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfour\n")
    git_in(w, "add", "tracked.txt")
    (w / "tracked.txt").write_bytes(
        b"one\ntwo\nthree\n"
    )  # staged only: the file equals HEAD again
    before = case.snapshot()
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork)
    assert case.snapshot() == before  # phase 1 writes nothing into the worktree
    assert work.working_patch == raw_git(w, "diff", *PATCH_FLAGS, "HEAD")
    assert work.staged_patch == raw_git(w, "diff", *PATCH_FLAGS, "--cached", "HEAD")
    assert b"caf\xe9" in work.working_patch and work.paths == (
        "latin.txt",
        "tracked.txt",
    )
    assert work.tip == git_in(w, "rev-parse", "HEAD").strip()
    partial = tmp_path / "partial"
    partial.mkdir()
    saved = wc.write_unshared_work(str(partial), work)
    assert sorted(os.listdir(partial)) == [
        "local-commits.bundle", "tracked-changes-staged.patch", "tracked-changes.patch", "tracked-paths.txt",
    ]  # fmt: skip
    assert (partial / TRACKED).read_bytes() == work.working_patch
    assert (partial / STAGED).read_bytes() == work.staged_patch
    assert (partial / "tracked-paths.txt").read_bytes() == b"latin.txt\ntracked.txt\n"
    assert (partial / "local-commits.bundle").read_bytes() == work.bundle
    verify = subprocess.run(
        ["git", "bundle", "verify", str(partial / "local-commits.bundle")],
        cwd=w,
        capture_output=True,
    )
    assert verify.returncode == 0
    assert saved.sums == {
        n: hashlib.sha256((partial / n).read_bytes()).hexdigest()
        for n in os.listdir(partial)
    }
    assert (saved.tip, saved.paths) == (work.tip, work.paths)
    assert (saved.working, saved.staged, saved.bundle) == (
        TRACKED,
        STAGED,
        "local-commits.bundle",
    )
    assert (
        saved.objects_digest == work.objects_digest != hashlib.sha256(b"").hexdigest()
    )


@pytest.mark.parametrize("mode", ["local-only", "unstaged-only", "staged-only"])
def test_an_empty_patch_is_recorded_as_none_with_no_file_and_no_check(
    wc, case, tmp_path, mode
):
    prep(case)
    w = case.path
    if mode == "local-only":
        local_commit(case)
    elif mode == "unstaged-only":
        (w / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfour\n")
    else:
        (w / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfour\n")
        git_in(w, "add", "tracked.txt")
        (w / "tracked.txt").write_bytes(b"one\ntwo\nthree\n")
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
    partial = tmp_path / "partial"
    partial.mkdir()
    saved = wc.write_unshared_work(str(partial), work)
    applies = [c.argv[2:] for c in case.runner.commands if c.argv[1] == "apply"]
    expected = {
        "local-only": ("none", "none", [], "local-commits.bundle"),
        "unstaged-only": (TRACKED, "none", [["--check", "--reverse"]], "none"),
        "staged-only": ("none", STAGED, [["--check", "--reverse", "--cached"]], "none"),
    }[mode]
    assert (saved.working, saved.staged, applies, saved.bundle) == expected
    names = set(os.listdir(partial))
    assert (TRACKED in names) == (saved.working != "none") and (STAGED in names) == (
        saved.staged != "none"
    )
    assert ("local-commits.bundle" in names) == (saved.bundle != "none")


@pytest.mark.parametrize("staged", [False, True])
def test_an_added_line_with_a_token_is_refused_before_anything_is_written(
    case, tmp_path, staged
):
    prep(case)
    secret, p = token_like(), case.path / "tracked.txt"
    p.write_text(f"one\ntwo\nthree\nkey = {secret}\n")
    if staged:
        git_in(case.path, "add", "tracked.txt")
        p.write_text("one\ntwo\nthree\n")
    reason = refused(case, tmp_path, secret)
    assert (
        reason
        == f"saved copy failed: possible secret in an added line of {STAGED if staged else TRACKED}"
    )


def test_an_edit_next_to_an_existing_token_fixture_is_not_refused(wc, case):
    prep(case)
    text = (case.path / "fixture.txt").read_text().replace("\nb\n", "\nb edited\n")
    (case.path / "fixture.txt").write_text(text)
    work = read_work(case)
    assert (
        isinstance(work, wc.UnsharedWork)
        and token_like().encode() in work.working_patch
    )  # as context


def test_an_added_line_that_starts_with_plus_plus_is_refused_and_headers_are_not_added_lines(
    wc, case, tmp_path
):
    prep(case)
    secret = token_like()
    (case.path / "tracked.txt").write_text(f"one\ntwo\nthree\n++{secret}\n")
    assert b"\n+++" + secret.encode() in raw_git(
        case.path, "diff", "HEAD"
    )  # it shows as +++
    reason = refused(case, tmp_path, secret)
    assert reason == f"saved copy failed: possible secret in an added line of {TRACKED}"
    patch = b"diff --git a/x b/x\n--- a/x\n+++ b/x\n@@ -1 +1,3 @@\n keep\n+real\n+++ not a header\n-gone\n--- also removed\n"
    assert wc._added_text(patch) == b"real\n++ not a header"
    assert wc._added_text(b"diff --git a/y b/y\n--- a/y\n+++ b/y\n") == b""


def test_a_token_shaped_file_name_in_a_patch_header_is_not_an_added_line(wc, case):
    prep(case)
    path = case.path / f"{token_like()}.txt"
    path.write_text("plain\nmore\n")
    git_in(
        case.path, "add", path.name
    )  # a new tracked file: its name is in every header of the patch
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork) and work.paths == (path.name,)


@pytest.mark.parametrize("where", ["working", "index"])
def test_a_binary_file_changed_between_the_two_reads_is_refused(case, tmp_path, where):
    prep(case)
    w, calls = case.path, {"n": 0}
    (w / "bin.dat").write_bytes(b"\x00\x01edited")

    def handler(argv, cwd):
        is_patch = (
            argv[1:2] == ["diff"]
            and "--binary" in argv
            and ("--cached" in argv) == (where == "index")
        )
        if is_patch:
            calls["n"] += 1
            if calls["n"] == 2:  # the second read of that patch
                if where == "working":
                    (w / "bin.dat").write_bytes(b"\x00\x01changed again")
                else:
                    git_in(w, "add", "bin.dat")
        return None

    case.runner.replies["git"] = handler
    reason = refused(
        case, tmp_path, untouched=False
    )  # the handler itself changes the worktree
    assert (
        reason == "saved copy failed: the worktree changed while it was being checked"
    )
    assert calls["n"] == 2


def test_deleted_binary_files_are_name_checked_and_their_head_blobs_scanned_for_urls_only(
    wc, case
):
    prep(case)
    os.remove(
        case.path / "tokenbin.dat"
    )  # a tracked binary whose old content holds a token shape
    git_in(case.path, "rm", "-q", "tokenbin2.dat")
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
    assert work.paths == ("tokenbin.dat", "tokenbin2.dat")
    read = [c.argv for c in case.runner.commands if c.argv[1] == "cat-file"]
    # the staged deletion has an all-zero new blob id and is never read; the one HEAD blob
    # both files share is read once (a token shape there is not refused, only a URL password)
    assert read == [["git", "cat-file", "--batch"]]


@pytest.mark.parametrize("how", ["working", "staged-restored"])
def test_a_token_in_a_changed_binary_file_is_refused_by_name(case, tmp_path, how):
    prep(case)
    secret, p = token_like(), case.path / "bin2.dat"
    original = p.read_bytes()
    p.write_bytes(original + b"\x00" + secret.encode() + b"\x00")
    if how == "staged-restored":
        git_in(case.path, "add", "bin2.dat")
        p.write_bytes(original)  # the working copy is the clean HEAD bytes again
    assert (
        refused(case, tmp_path, secret)
        == "saved copy failed: possible secret in bin2.dat"
    )


URL_BIN_TAIL = b"\x00https://user:hunter2pass@db.corp.internal/r\x00"
# the 1 MiB block edge falls inside the password, so a match needs more than the old
# 256 bytes of the first block
EDGE_BIN = (
    b"\x00"
    + b"x" * ((1 << 20) - 300)
    + b" https://"
    + b"u" * 200
    + b":"
    + b"p" * 200
    + b"@db.corp.internal/r\x00"
)


@pytest.mark.parametrize("how", ["working", "staged-restored"])
@pytest.mark.parametrize("place", ["in-block", "across-the-block-edge"])
def test_a_url_password_in_an_unstaged_binary_change_is_refused(
    case, tmp_path, place, how
):
    prep(case)
    path = case.path / "bin2.dat"
    original = path.read_bytes()
    changed = original + URL_BIN_TAIL if place == "in-block" else EDGE_BIN
    path.write_bytes(changed)
    if how == "staged-restored":
        git_in(case.path, "add", "bin2.dat")
        path.write_bytes(original)  # the working copy is the clean HEAD bytes again
    cached = ["--cached"] if how == "staged-restored" else []
    numstat = raw_git(
        case.path, "diff", "--numstat", "-z", "--no-renames", *cached, "HEAD"
    )
    assert numstat == b"-\t-\tbin2.dat\0"  # git counts it as binary
    reason = refused(case, tmp_path, "hunter2pass")
    assert reason == "saved copy failed: possible secret in bin2.dat"
    assert not Path(case.clone).exists()


def test_a_clean_unstaged_binary_change_is_saved(wc, case):
    prep(case)
    path = case.path / "bin2.dat"
    path.write_bytes(path.read_bytes() + b"\x00clean\x00")
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")


@pytest.mark.parametrize("how", ["edited", "staged-restored", "deleted"])
def test_a_tracked_env_file_is_refused_by_name_in_every_state(case, tmp_path, how):
    prep(case)
    p = case.path / ".env"
    if how == "edited":
        p.write_text("NAME=other\n")
    elif how == "staged-restored":
        p.write_text("NAME=other\n")
        git_in(case.path, "add", "-f", ".env")
        p.write_text("NAME=placeholder\n")
    else:
        os.remove(p)
    assert refused(case, tmp_path) == "saved copy failed: possible secret in .env"


def test_a_token_in_a_binary_file_committed_locally_is_refused_by_name(case, tmp_path):
    prep(case)
    secret = token_like()
    local_commit(
        case, "localbin.dat", b"\x00local " + secret.encode() + b"\x00"
    )  # not a blob already on the remote
    reason = refused(case, tmp_path, secret)
    assert (
        reason
        == "saved copy failed: possible secret in localbin.dat (in the local commits)"
    )


def test_a_token_typed_into_a_local_merge_commit_is_refused(case, tmp_path):
    prep(case)
    w, secret = case.path, token_like()
    git_in(w, "branch", "side")
    local_commit(case, "tracked.txt", b"one\ntwo\nthree\ntopic\n")
    git_in(w, "checkout", "-q", "side")
    local_commit(case, "tracked.txt", b"one\ntwo\nthree\nside\n")
    git_in(w, "checkout", "-q", "topic")
    git_in(w, "merge", "-q", "-s", "ours", "--no-commit", "side")
    (w / "tracked.txt").write_text(f"one\ntwo\nthree\nkey = {secret}\n")
    git_in(w, "add", "tracked.txt")
    git_in(w, "commit", "-q", "-m", "merge")
    reason = refused(case, tmp_path, secret)
    assert (
        reason
        == "saved copy failed: possible secret in tracked.txt (in the local commits)"
    )


def test_a_secret_named_file_added_in_a_local_commit_is_refused_by_name(case, tmp_path):
    prep(case)
    local_commit(case, ".env.prod", b"NAME=x\n", force=True)
    assert (
        refused(case, tmp_path)
        == "saved copy failed: possible secret in .env.prod (in the local commits)"
    )


URL_PASSWORD = b"url = https://user:hunter2pass@example.invalid/r\n"


def test_a_url_password_in_a_tracked_edit_is_refused(case, tmp_path):
    prep(case)
    (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\n" + URL_PASSWORD)
    assert refused(case, tmp_path) == (
        "saved copy failed: possible secret in an added line of tracked-changes.patch"
    )


def test_a_url_password_in_a_staged_edit_is_refused(case, tmp_path):
    prep(case)
    (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\n" + URL_PASSWORD)
    git_in(case.path, "add", "tracked.txt")
    (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\n")  # staged only
    assert refused(case, tmp_path).endswith(
        "an added line of tracked-changes-staged.patch"
    )


def test_a_url_password_in_a_local_commit_is_refused(case, tmp_path):
    prep(case)
    local_commit(case, "u.txt", URL_PASSWORD)
    assert refused(case, tmp_path) == (
        "saved copy failed: possible secret in u.txt (in the local commits)"
    )


CONTEXT_REASON = "saved copy failed: possible secret in a context or removed line of "
DB_URL_LINE = b"url = https://user:hunter2pass@db.corp.internal/r\n"


@pytest.mark.parametrize("staged", [False, True])
@pytest.mark.parametrize("line", ["context", "removed"])
def test_a_url_password_on_a_context_or_removed_line_is_refused(
    case, tmp_path, line, staged
):
    head = b"a\n" + DB_URL_LINE + b"b\n"
    (case.repo.main / "cfg.txt").write_bytes(head)  # committed and pushed by prep
    prep(case)
    path = case.path / "cfg.txt"
    path.write_bytes(
        b"a\n" + DB_URL_LINE + b"b edited\n" if line == "context" else b"a\nb\n"
    )
    if staged:
        git_in(case.path, "add", "cfg.txt")
        path.write_bytes(head)  # the working copy is the HEAD bytes again
    diff = raw_git(
        case.path, "diff", *PATCH_FLAGS, *(["--cached"] if staged else []), "HEAD"
    )
    holders = [ln for ln in diff.split(b"\n") if b"hunter2pass" in ln]
    assert holders and all(
        ln[:1] == (b" " if line == "context" else b"-") for ln in holders
    )
    reason = refused(case, tmp_path, "hunter2pass")
    assert reason == CONTEXT_REASON + (STAGED if staged else TRACKED)
    assert not Path(case.clone).exists()


def _header_tail_fixture(case, first_line):
    """``func.txt`` whose first line git picks as the function context of a later hunk."""
    pad = b"    pad\n" * 6
    (case.repo.main / "func.txt").write_bytes(first_line + pad + b"    last\n")
    prep(case)
    path = case.path / "func.txt"
    head = path.read_bytes()
    path.write_bytes(head.replace(b"    last\n", b"    last edited\n"))
    return path, head


def _header_tails(diff):
    return [ln.split(b"@@", 2)[2] for ln in diff.split(b"\n") if ln.startswith(b"@@")]


@pytest.mark.parametrize("staged", [False, True])
def test_a_url_password_in_a_hunk_header_tail_is_refused(case, tmp_path, staged):
    path, head = _header_tail_fixture(
        case, b"DATABASE_URL=postgres://app:hunter2pass@db.corp.internal/x\n"
    )
    if staged:
        git_in(case.path, "add", "func.txt")
        path.write_bytes(head)
    diff = raw_git(
        case.path, "diff", *PATCH_FLAGS, *(["--cached"] if staged else []), "HEAD"
    )
    holders = [ln for ln in diff.split(b"\n") if b"hunter2pass" in ln]
    assert holders and all(
        ln.startswith(b"@@") and b"hunter2pass" in ln.split(b"@@", 2)[2]
        for ln in holders
    )
    reason = refused(case, tmp_path, "hunter2pass")
    assert reason == CONTEXT_REASON + (STAGED if staged else TRACKED)


def _measured_header_tail_cut(tmp_path):
    """The longest function-context text this git keeps in a hunk header, measured."""
    probe = tmp_path / "probe"
    probe.mkdir()
    git_in(probe, "init", "-q")
    (probe / "long.txt").write_bytes(
        b"A" * 200 + b"\n" + b"    pad\n" * 6 + b"    last\n"
    )
    git_in(probe, "add", "long.txt")
    git_in(probe, "commit", "-q", "-m", "long")
    (probe / "long.txt").write_bytes(
        b"A" * 200 + b"\n" + b"    pad\n" * 6 + b"    last edited\n"
    )
    tails = _header_tails(raw_git(probe, "diff", "HEAD"))
    assert len(tails) == 1
    return len(tails[0]) - 1  # the tail starts with one space


def test_git_cuts_a_hunk_header_tail_at_the_known_length(wc, tmp_path):
    assert _measured_header_tail_cut(tmp_path) == wc._HUNK_TAIL_CUT


def test_a_hunk_header_tail_cut_inside_a_url_password_is_refused(case, tmp_path):
    wc = case.wc
    cut = _measured_header_tail_cut(tmp_path)
    path, _head = _header_tail_fixture(
        case,
        b"DATABASE_URL=postgres://app:" + b"p" * (cut + 10) + b"@db.corp.internal/x\n",
    )
    tails = _header_tails(raw_git(case.path, "diff", *PATCH_FLAGS, "HEAD"))
    assert len(tails) == 1 and len(tails[0]) == cut + 1
    assert b"://app:" in tails[0] and b"@" not in tails[0]
    assert refused(case, tmp_path) == CONTEXT_REASON + TRACKED
    assert cut == wc._HUNK_TAIL_CUT


def test_a_documentation_url_on_a_context_line_or_header_tail_is_not_refused(wc, case):
    pad = b"    pad\n"
    (case.repo.main / "doc.txt").write_bytes(
        b"DATABASE_URL=postgres://user:pass@localhost/db\n"
        + pad * 4
        + b"    https://u:pw@db.example.test/x\n"
        + pad
        + b"    last\n"
    )
    prep(case)
    path = case.path / "doc.txt"
    path.write_bytes(path.read_bytes().replace(b"    last\n", b"    last edited\n"))
    diff = raw_git(case.path, "diff", *PATCH_FLAGS, "HEAD")
    assert any(b"user:pass@localhost" in t for t in _header_tails(diff))
    assert any(
        ln.startswith(b" ") and b"u:pw@db.example.test" in ln
        for ln in diff.split(b"\n")
    )
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")


def test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused(
    case, tmp_path
):
    head = b"a\nurl = https://u:pw@localhost/ and https://u:hunter2pass@db.corp.internal/\nb\n"
    (case.repo.main / "cfg.txt").write_bytes(head)
    prep(case)
    (case.path / "cfg.txt").write_bytes(head.replace(b"b\n", b"b edited\n"))
    diff = raw_git(case.path, "diff", *PATCH_FLAGS, "HEAD")
    holders = [ln for ln in diff.split(b"\n") if b"hunter2pass" in ln]
    assert holders and all(ln[:1] == b" " for ln in holders)  # on a context line only
    assert refused(case, tmp_path, "hunter2pass") == CONTEXT_REASON + TRACKED


def _labels(count, tld=b"test"):
    return b"https://u:pw@" + b".".join([b"a"] * count) + b"." + tld + b"/x"


DOC_HOST_PROBES = [
    (b"https://u:pw@localhost:5432@evil.net/", True),
    (b'https://u:pw@localhost"@evil.net/', True),
    (b"https://u:pw@localhost\\@evil.net/", True),
    (b"https://u:pw@localhost)@evil.net/", True),
    (b'"postgres://u:pw@localhost"', False),
    (b"https://u:pw@localhost?x=1", False),
    (b"https://u:pw@localhost#frag", False),
    (b"(https://u:pw@db.example.test)", False),
    (b"postgres://u:pw@LOCALHOST/db", False),
    (b"postgres://u:pw@localhost:5432/db", False),
    (b"postgres://u:pw@[::1]:8080/", False),
    (b"postgres://user:pass@localhost", False),
    (b"https://u:pw@api.example.com/x", False),
    (b"scheme://user:password@host.example, the password", False),
    (b"https://u:pw@localhost.evil.net/", True),
    (b"https://u:pw@127.0.0.1.evil.net/", True),
    (b"https://u:pw@example.com.evil.net/", True),
    (b"https://u:pw@localhost@evil.net/", True),
    (b"a https://u:pw@localhost/ b https://u:pw@evil.net/", True),
    (b'{"a":"postgres://u:pw@localhost","b":"x@y.z/"}', True),  # accepted false refusal
    (b"https://u:pw@0.0.0.0/", True),  # accepted false refusal
    (b"https://u:pw@127.0.0.2/", True),  # accepted false refusal
    (b"https://u:pw@localhost./", True),  # accepted false refusal
    (b"https://u:pw@db.corp.internal/r", True),
    # review 1206, finding one: a long documentation name is exempt up to the cap
    (_labels(10), False),
    (_labels(126), False),
    (_labels(130), True),  # accepted false refusal: beyond the 126-label cap
]


@pytest.mark.parametrize("probe, refuses", DOC_HOST_PROBES)
def test_documentation_host_exemption_probes(wc, probe, refuses):
    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
    assert wc._URL_CREDENTIAL_BYTES_RE.search(probe)  # the strict pattern is unchanged


@pytest.mark.parametrize("where", ["added-line", "staged-binary", "nested-git-file"])
def test_a_documentation_host_password_still_refuses_outside_context_lines(
    case, tmp_path, where
):
    if where == "added-line":
        prep(case)
        (case.path / "tracked.txt").write_bytes(
            b"one\ntwo\nthree\nurl = https://user:hunter2pass@localhost/r\n"
        )
        assert refused(case, tmp_path, "hunter2pass") == (
            "saved copy failed: possible secret in an added line of " + TRACKED
        )
    elif where == "staged-binary":
        prep(case)
        p = case.path / "bin2.dat"
        original = p.read_bytes()
        p.write_bytes(original + b"\x00https://user:hunter2pass@localhost/r\x00")
        git_in(case.path, "add", "bin2.dat")
        p.write_bytes(original)
        assert refused(case, tmp_path, "hunter2pass") == (
            "saved copy failed: possible secret in bin2.dat"
        )
    else:
        folder = make_nested(case)
        git_in(
            folder,
            "remote",
            "add",
            "origin",
            "https://someone:hunter2pass@localhost/r.git",
        )
        assert scan(case, folder) == "possible secret in .dev/nested/.git/config"


HEAD_REASON = "saved copy failed: possible secret in the HEAD version of "
HEAD_URL_BIN = b"\x00\x01head https://user:hunter2pass@db.corp.internal/r\x00"
HEAD_DOC_BIN = b"\x00\x01head https://user:pw@localhost/r\x00"
CAT_FILE_BATCH = ["git", "cat-file", "--batch"]


def _cat_file_reads(case):
    return [c.argv for c in case.runner.commands if c.argv[1] == "cat-file"]


@pytest.mark.parametrize(
    "how", ["deleted-working", "deleted-staged", "modified-working"]
)
def test_a_url_password_in_the_head_version_of_a_changed_binary_is_refused(
    case, tmp_path, how
):
    (case.repo.main / "urlbin.dat").write_bytes(
        HEAD_URL_BIN
    )  # committed and pushed by prep
    prep(case)
    path = case.path / "urlbin.dat"
    if how == "deleted-working":
        os.remove(path)
    elif how == "deleted-staged":
        git_in(case.path, "rm", "-q", "urlbin.dat")
    else:
        path.write_bytes(b"\x00\x01clean edit\x00")
    cached = ["--cached"] if how == "deleted-staged" else []
    numstat = raw_git(
        case.path, "diff", "--numstat", "-z", "--no-renames", *cached, "HEAD"
    )
    assert numstat == b"-\t-\t" + b"urlbin.dat\0"  # git counts it as binary
    patch = raw_git(case.path, "diff", *PATCH_FLAGS, *cached, "HEAD")
    old_id = re.search(rb"^index ([0-9a-f]+)\.\.", patch, re.M).group(1).decode()
    assert old_id == git_in(case.path, "rev-parse", "HEAD:urlbin.dat").strip()
    assert b"hunter2pass" in raw_git(case.path, "show", "HEAD:urlbin.dat")
    assert (
        not path.exists() or b"hunter2pass" not in path.read_bytes()
    )  # only HEAD has it
    reason = refused(case, tmp_path, "hunter2pass")
    assert reason == HEAD_REASON + "urlbin.dat"
    assert not Path(case.clone).exists()


@pytest.mark.parametrize(
    "name, data", [("bin.dat", None), ("docbin.dat", HEAD_DOC_BIN)]
)
def test_a_deleted_binary_file_without_a_real_url_password_is_saved(
    wc, case, name, data
):
    if data is not None:
        (case.repo.main / name).write_bytes(data)  # a documentation host: not a secret
    prep(case)
    os.remove(case.path / name)
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
    assert work.paths == (name,)
    assert _cat_file_reads(case) == [CAT_FILE_BATCH]  # the one HEAD blob, read once


def test_a_staged_new_binary_only_is_saved_with_one_read_of_its_blob(wc, case):
    prep(case)
    (case.path / "fresh.dat").write_bytes(b"\x00\x03fresh")
    git_in(case.path, "add", "fresh.dat")  # old id all zeros in both patches
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
    assert work.paths == ("fresh.dat",)
    assert _cat_file_reads(case) == [
        CAT_FILE_BATCH
    ]  # the staged blob; no empty second read


def test_a_text_only_save_reads_no_object(wc, case):
    prep(case)
    (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfour\n")
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
    assert _cat_file_reads(case) == []


def test_old_binary_hit_refuses_what_it_cannot_match_or_read_back(wc, case):
    prep(case)
    runner, tree = case.runner, str(case.path)
    name = wc.TRACKED_PATCH_NAME
    none = (name, b"", ["x.dat"])  # no section for the path at all
    with pytest.raises(wc._Refuse, match=f"x.dat could not be matched in {name}"):
        wc._old_binary_hit(runner, tree, [none])
    zeros, ghost = "0" * 40, "1" * 40  # an object that is not in the repository
    patch = f"diff --git a/x.dat b/x.dat\nindex {ghost}..{zeros} 100644\n".encode()
    with pytest.raises(wc._Refuse, match="git objects could not be read back"):
        wc._old_binary_hit(runner, tree, [(name, patch, ["x.dat"])])
    assert (
        wc._old_binary_hit(runner, tree, [(name, b"", [])]) is None
    )  # nothing to read


def test_a_secret_named_file_whose_bytes_equal_another_committed_file_is_refused(
    case, tmp_path
):
    prep(case)
    same = b"password = hunter2-not-a-known-token-shape\n"
    local_commit(case, "aaa.txt", same)  # git lists the one blob under this name only
    local_commit(case, "secrets.json", same, force=True)
    assert (
        refused(case, tmp_path)
        == "saved copy failed: possible secret in secrets.json (in the local commits)"
    )


def _orphan_root_with_twin(case, twin):
    """A local root commit holding a.txt and ``twin`` (the same bytes), with log.showRoot off."""
    prep(case)
    w = case.path
    git_in(w, "checkout", "-q", "--orphan", "lonely")
    git_in(w, "rm", "-r", "-q", "--cached", ".")  # unstages; deletes no file
    (w / "a.txt").write_bytes(b"same\n")
    (w / twin).write_bytes(b"same\n")
    git_in(w, "add", "-f", "a.txt", twin)
    git_in(w, "commit", "-q", "-m", "root")
    git_in(w, "config", "log.showRoot", "false")


def test_a_secret_name_hidden_by_a_byte_identical_file_in_a_local_root_commit_is_refused(
    case, tmp_path
):
    _orphan_root_with_twin(case, "secrets.json")
    # the blob is listed once, under a.txt (it sorts first), and the old log tail prints no
    # path for a root commit under the setting, so neither read names secrets.json
    objects = raw_git(case.path, "rev-list", "--objects", "HEAD", "--not", "--remotes")
    old_log = raw_git(
        case.path, "log", "--format=", "--name-only", "-z", "--no-renames", "-m",
        "--diff-filter=d", "HEAD", "--not", "--remotes",
    )  # fmt: skip
    assert b"secrets.json" not in objects and b"secrets.json" not in old_log
    assert (
        refused(case, tmp_path)
        == "saved copy failed: possible secret in secrets.json (in the local commits)"
    )


def test_a_harmless_twin_in_a_local_root_commit_is_saved(wc, case):
    _orphan_root_with_twin(case, "b.txt")
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")


def test_a_commit_that_lands_before_the_bundle_is_checked_is_refused(
    wc, case, tmp_path
):
    prep(case)
    local_commit(case)
    seen = {"n": 0}

    def handler(argv, cwd):
        if argv[1:] == ["rev-parse", "HEAD"]:
            seen["n"] += 1
            if seen["n"] == 2:  # the second read of HEAD, after the bundle exists
                return wc.Result(0, "f" * 40 + "\n")
        return None

    case.runner.replies["git"] = handler
    folders = record_tempdirs(case)
    assert (
        refused(case, tmp_path)
        == "saved copy failed: a commit landed while the save was running"
    )
    assert seen["n"] == 2
    assert len(folders) == 1 and not os.path.exists(
        folders[0]
    )  # the bundle was made, then the folder removed


def test_an_object_list_that_changes_after_the_bundle_is_refused(wc, case, tmp_path):
    prep(case)
    local_commit(case)
    objects_argv = ["git", "rev-list", "--objects", "HEAD", "--not", "--remotes"]
    seen = {"n": 0, "fired": 0}

    def handler(argv, cwd):
        if argv == objects_argv:
            seen["n"] += 1
            if seen["n"] == 2:  # the re-read after the bundle exists
                seen["fired"] += 1
                real = raw_git(case.path, *objects_argv[1:])
                return wc.Result(0, "", "", stdout_bytes=real + b"f" * 40 + b"\n")
        return None

    case.runner.replies["git"] = handler
    assert (
        refused(case, tmp_path)
        == "saved copy failed: a commit landed while the save was running"
    )
    assert seen == {"n": 2, "fired": 1}  # the injected reply was the one that refused


def test_a_head_that_moves_after_every_check_is_refused(wc, case, tmp_path):
    prep(case)
    (case.path / "tracked.txt").write_bytes(
        b"one\ntwo\nthree\nfour\n"
    )  # no local commit
    seen = {"n": 0, "fired": 0}

    def handler(argv, cwd):
        if argv == ["git", "rev-parse", "HEAD"]:
            seen["n"] += 1
            if seen["n"] == 2:  # the final read, after every scan and check
                seen["fired"] += 1
                return wc.Result(0, "", "", stdout_bytes=b"f" * 40 + b"\n")
        return None

    case.runner.replies["git"] = handler
    assert (
        refused(case, tmp_path)
        == "saved copy failed: the worktree changed while it was being checked"
    )
    assert seen == {"n": 2, "fired": 1}


@pytest.mark.parametrize("failing", ["--numstat", "apply", "bundle"])
def test_a_failing_read_or_check_refuses_the_save(wc, case, tmp_path, failing):
    prep(case)
    local_commit(case)
    (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfour\n")

    def handler(argv, cwd):
        if failing in argv[1:] and not (failing == "bundle" and "verify" in argv):
            return wc.Result(1, "", "boom")
        return None

    case.runner.replies["git"] = handler
    reason = refused(case, tmp_path)
    assert (
        reason
        == {
            "--numstat": "saved copy failed: git diff failed",
            "apply": f"saved copy failed: {TRACKED} does not match the live edits",
            "bundle": "saved copy failed: git bundle failed",
        }[failing]
    )


def test_an_output_over_the_cap_refuses_the_save(wc, case, tmp_path, monkeypatch):
    prep(case)
    (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfour\n")
    monkeypatch.setattr(wc, "SAVE_MAX_BYTES", 5)
    assert (
        refused(case, tmp_path)
        == "saved copy failed: git diff gave more output than a save may hold"
    )


def test_a_failed_fetch_refuses_and_a_stale_remote_ref_is_bundled_after_a_good_one(
    wc, case, tmp_path
):
    prep(case)
    w = case.path
    local_commit(case)
    git_in(
        w, "push", "-q", "origin", "topic"
    )  # the remote-tracking ref origin/topic now holds the commit
    git_in(
        case.origin, "update-ref", "-d", "refs/heads/topic"
    )  # deleted on the remote; the ref stays local
    assert git_in(w, "rev-list", "--count", "HEAD", "--not", "--remotes").strip() == "0"
    case.runner.replies["git"] = lambda argv, cwd: (
        wc.Result(1, "", "boom") if argv[1:] == ["fetch", "--prune", "origin"] else None
    )
    assert (
        refused(case, tmp_path)
        == "saved copy failed: remote refs could not be refreshed"
    )
    case.runner.replies.pop("git")  # the next fetch is the real one
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork) and work.bundle
    (tmp_path / "stale.bundle").write_bytes(
        work.bundle
    )  # a test may use a file; the script never does
    check = subprocess.run(
        ["git", "bundle", "verify", str(tmp_path / "stale.bundle")],
        cwd=w,
        capture_output=True,
    )
    assert check.returncode == 0


def test_configured_external_diff_and_textconv_do_not_change_the_patch(wc, case):
    prep(case)
    w = case.path
    for key, value in {
        "diff.external": "/nonexistent/external-diff", "diff.noprefix": "true", "color.ui": "always",
        "diff.up.textconv": "/nonexistent/textconv",
    }.items():  # fmt: skip
        git_in(w, "config", key, value)
    (w / ".gitattributes").write_text("*.txt diff=up\n")
    (w / "tracked.txt").write_text("one\ntwo\nthree\nfour\n")
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
    assert (
        work.working_patch.startswith(b"diff --git a/tracked.txt b/tracked.txt")
        and b"\x1b[" not in work.working_patch
    )


def test_a_large_patch_and_a_large_bundle_are_saved_in_parts_that_join_back(
    wc, case, tmp_path, monkeypatch
):
    prep(case)
    local_commit(case, "lc.dat", filler(2))
    (case.path / "big.dat").write_bytes(filler(3))
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
    monkeypatch.setattr(wc, "ARCHIVE_PART_BYTES", 2048)
    partial = tmp_path / "partial"
    partial.mkdir()
    wc.write_unshared_work(str(partial), work)
    for name, data in (
        (TRACKED, work.working_patch),
        ("local-commits.bundle", work.bundle),
    ):
        parts = wc.archive_parts(str(partial), name)
        assert len(parts) >= 5 and not (partial / name).exists()
        assert all(Path(p).stat().st_size <= 2048 for p in parts)
        assert b"".join(Path(p).read_bytes() for p in parts) == data
    assert wc.archive_parts(str(partial)) == []  # the archive name is a different item


def test_the_part_writer_names_its_parts_by_the_given_name(wc, tmp_path):
    writer = wc._PartWriter(str(tmp_path), 4, "item.bin")
    writer.write(b"abcdefghij")
    writer.close()
    assert [Path(p).name for p in writer.parts] == [
        "item.bin.part-001",
        "item.bin.part-002",
        "item.bin.part-003",
    ]
    assert [Path(p).name for p in wc.archive_parts(str(tmp_path), "item.bin")] == [
        Path(p).name for p in writer.parts
    ]


# -- the private bundle folder: created, used and removed inside read_unshared_work ------------------


def test_the_bundle_has_prerequisites_is_verified_by_real_git_and_its_folder_is_private_and_gone(
    wc, case
):
    prep(case)
    base = git_in(case.path, "rev-parse", "HEAD").strip()
    local_commit(case)
    folders, seen = record_tempdirs(case), {}

    def at_verify(argv, cwd):
        if argv[1:3] == [
            "bundle",
            "verify",
        ]:  # the file exists here: git made it, git has not read it back yet
            seen["mode"] = stat.S_IMODE(os.stat(os.path.dirname(argv[3])).st_mode)
            seen["file"] = os.path.exists(argv[3])
            seen["registered"] = os.path.dirname(argv[3]) in case.runner.tempdirs

    hook_git(
        case, at_verify
    )  # observes only; every command, verify included, runs for real
    work = read_work(case)
    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
    assert ("-" + base).encode() in work.bundle[
        :512
    ]  # the bundle names a prerequisite commit
    assert len(folders) == 1 and seen == {
        "mode": 0o700,
        "file": True,
        "registered": True,
    }
    folder = os.path.realpath(folders[0])
    assert not os.path.commonpath(
        [folder, os.path.realpath(case.clone)]
    ) == os.path.realpath(case.clone)
    assert (
        not os.path.exists(folders[0]) and case.runner.tempdirs == set()
    )  # gone as soon as it returns
    shapes = [c.argv[1:3] for c in case.runner.commands if c.argv[1] == "bundle"]
    assert shapes == [["bundle", "create"], ["bundle", "verify"]]
    files = {c.argv[3] for c in case.runner.commands if c.argv[1] == "bundle"}
    assert len(files) == 1 and files == {
        os.path.join(folders[0], "local-commits.bundle")
    }


def test_a_failed_bundle_verify_refuses_and_removes_the_folder(wc, case, tmp_path):
    prep(case)
    local_commit(case)
    folders = record_tempdirs(case)

    def corrupt(argv, cwd):
        if argv[1:3] == [
            "bundle",
            "verify",
        ]:  # between create and verify; git verifies the damaged file
            with open(argv[3], "wb") as fh:  # no longer a bundle: git itself rejects it
                fh.write(b"not a bundle\n")

    hook_git(case, corrupt)
    assert refused(case, tmp_path) == "saved copy failed: git bundle failed"
    assert (
        len(folders) == 1
        and not os.path.exists(folders[0])
        and case.runner.tempdirs == set()
    )
    assert [c.argv[1:3] for c in case.runner.commands if c.argv[1] == "bundle"] == [
        ["bundle", "create"],
        ["bundle", "verify"],
    ]


def test_an_exception_in_the_save_still_removes_the_folder(wc, case):
    prep(case)
    local_commit(case)
    folders = record_tempdirs(case)

    def boom(argv, cwd):
        if argv[1:3] == ["bundle", "verify"]:
            raise RuntimeError("unexpected")

    hook_git(case, boom)
    with pytest.raises(RuntimeError):
        read_work(case)
    assert (
        len(folders) == 1
        and not os.path.exists(folders[0])
        and case.runner.tempdirs == set()
    )


def test_a_folder_that_cannot_be_removed_is_named_and_the_original_reason_stays(
    wc, case, tmp_path, monkeypatch
):
    prep(case)
    local_commit(case)
    folders = record_tempdirs(case)
    seen = {"n": 0}

    def land(argv, cwd):
        if argv[1:] == ["rev-parse", "HEAD"]:
            seen["n"] += 1
            if seen["n"] == 2:
                return wc.Result(0, "f" * 40 + "\n")
        return None

    case.runner.replies["git"] = land
    real_rmdir = os.rmdir

    def stuck(path, *a, **kw):
        if os.path.basename(path).startswith("wc-bundle-"):
            raise PermissionError("held")
        return real_rmdir(path, *a, **kw)

    monkeypatch.setattr(wc.os, "rmdir", stuck)
    try:
        reason = refused(case, tmp_path)
    finally:
        monkeypatch.undo()
        if folders:
            shutil.rmtree(folders[0], ignore_errors=True)
    assert reason == (
        "saved copy failed: a commit landed while the save was running; "
        f"the temporary folder {folders[0]} could not be removed"
    )
    assert case.runner.tempdirs == set()


def test_a_bundle_file_over_the_cap_is_refused_from_its_size_before_it_is_read(
    wc, tmp_path, monkeypatch
):
    big = tmp_path / "big.bundle"
    big.write_bytes(b"x" * 10)
    monkeypatch.setattr(wc, "SAVE_MAX_BYTES", 5)

    def no_open(*a, **kw):
        raise AssertionError("the file was opened")

    monkeypatch.setattr(wc, "open", no_open, raising=False)
    with pytest.raises(wc._Refuse, match="more output than a save may hold"):
        wc._bundle_file_bytes(str(big))
    monkeypatch.undo()
    assert wc._bundle_file_bytes(str(big)) == b"x" * 10


def test_no_commit_to_bundle_means_no_folder_is_made(wc, case):
    prep(case)
    (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfour\n")
    folders = record_tempdirs(case)
    assert isinstance(read_work(case), wc.UnsharedWork)
    assert folders == [] and not [
        c for c in case.runner.commands if c.argv[1] == "bundle"
    ]


# -- a save under a stated reason (--as): no merged pull request needed ------------------------------


def as_reason(case, reason="abandoned", pr=None, facts=None):
    return case.wc.archive_worktree(
        case.runner, facts or case.facts(), pr, case.clone, str(case.bare),
        log=case.notes.append, reason=reason,
    )  # fmt: skip


def remote_bytes(case, folder, name):
    return raw_git(case.bare, "show", f"main:{folder}/{name}")


def test_a_reason_saves_without_a_pull_request_and_the_manifest_records_the_identities(
    wc, case
):
    prep(case)
    local_commit(case)
    res = as_reason(case)
    assert res.ok, res.reason
    assert re.fullmatch(
        r"IronClaude/IronbellyOrg/\d{4}-\d\d-\d\d_abandoned_topic", res.folder
    )
    assert res.verified == f"VERIFIED {res.folder} files={res.files}"
    assert (
        len(case.remote_files(res.folder)) == res.files
    )  # the folder is on the evidence remote
    manifest = remote_bytes(case, res.folder, "MANIFEST.md").decode()
    assert "- reason: abandoned\n" in manifest
    assert f"- tip: {git_in(case.path, 'rev-parse', 'HEAD').strip()}\n" in manifest
    assert re.search(r"^- objects-digest: [0-9a-f]{64}$", manifest, re.M)
    assert (
        "- tracked-changes.patch: none\n" in manifest
        and "- tracked-changes-staged.patch: none\n" in manifest
    )
    assert "pull request" not in manifest and "merge date" not in manifest
    assert (
        res.tip == git_in(case.path, "rev-parse", "HEAD").strip()
        and len(res.objects_digest) == 64
    )


def test_without_a_reason_a_missing_or_open_pull_request_is_still_refused(wc, case):
    prep(case)
    assert case.run(pr=None).reason == "saved copy failed: no merged pull request"
    assert (
        case.run(pr=make_pr(wc, state="OPEN")).reason
        == "saved copy failed: no merged pull request"
    )
    assert not os.path.exists(case.clone)


def test_tracked_edits_and_local_commits_are_saved_with_no_dev_file(wc, case):
    prep(case)
    shutil.rmtree(case.path / ".dev")
    local_commit(case)
    (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfour\n")
    res = as_reason(case)
    assert res.ok, res.reason
    names = sorted(n.rsplit("/", 1)[1] for n in case.remote_files(res.folder))
    assert names == [
        "MANIFEST.md",
        "local-commits.bundle",
        "tracked-changes.patch",
        "tracked-paths.txt",
    ]
    assert remote_bytes(case, res.folder, TRACKED) == raw_git(
        case.path, "diff", *PATCH_FLAGS, "HEAD"
    )
    assert res.patch_digests == {
        TRACKED: hashlib.sha256(remote_bytes(case, res.folder, TRACKED)).hexdigest()
    }
    assert (
        res.bundle_digest
        == hashlib.sha256(
            remote_bytes(case, res.folder, "local-commits.bundle")
        ).hexdigest()
    )
    assert res.tracked_paths == ("tracked.txt",) and res.saved_paths == frozenset()


def test_the_commit_of_a_reason_save_has_no_pull_request_number_and_is_not_foreign(
    wc, case
):
    prep(case)
    (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfour\n")
    res = as_reason(
        case, "oneoff", pr=make_pr(wc)
    )  # a pull request that is given is not used for the name
    assert res.ok, res.reason
    subject = git_in(case.clone, "log", "-1", "--format=%s").strip()
    assert subject.startswith(wc.ARCHIVE_SUBJECT_PREFIX) and " oneoff topic" in subject
    assert (
        "pr700" not in subject
        and "2026-11-10" not in subject
        and "_pr700_" not in res.folder
    )
    assert remote_bytes(case, res.folder, TRACKED) == raw_git(
        case.path, "diff", *PATCH_FLAGS, "HEAD"
    )
    again = as_reason(case, "oneoff")  # the commit made above is not treated as foreign
    assert again.ok and again.folder == res.folder


@pytest.mark.parametrize("change", ["commit", "edit"])
def test_an_unchanged_state_reuses_the_folder_and_a_changed_one_writes_r2(
    wc, case, change
):
    prep(case)
    (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfour\n")
    first = as_reason(case)
    assert first.ok, first.reason
    heads = git_in(case.bare, "rev-list", "--count", "main").strip()
    second = as_reason(case)
    assert second.ok and second.folder == first.folder
    assert (
        git_in(case.bare, "rev-list", "--count", "main").strip() == heads
    )  # nothing new was written
    assert second.tip == first.tip and second.patch_digests == first.patch_digests
    if change == "commit":
        local_commit(case)
    else:
        (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfive\n")
    third = as_reason(case)
    assert third.ok and third.folder == first.folder + "-r2", third.reason
    assert len(case.remote_files(third.folder)) == third.files


def test_the_folder_name_of_a_reason_uses_branch_words_or_the_folder_name_for_detached(
    wc, case
):
    facts = case.facts()
    moved = dataclasses.replace(
        facts, worktree=dataclasses.replace(facts.worktree, branch="who/fix-it_now")
    )
    name = lambda reason, f: wc.folder_name(None, "IronbellyOrg/IronClaude", reason, f)  # noqa: E731
    base, subject = name("abandoned", moved)
    assert base.endswith("_abandoned_who-fix-it_now") and subject == "who-fix-it_now"
    assert name("detached", moved)[0].endswith(
        "_detached_topic"
    )  # the worktree folder is called topic
    assert name("closed-pr12", dataclasses.replace(facts, last_commit_ts=None)) is None
    assert name("abandoned", dataclasses.replace(facts, origin=None)) is None
    assert re.fullmatch(
        r"IronClaude/IronbellyOrg/\d{4}-\d\d-\d\d_closed-pr12_topic",
        name("closed-pr12", facts)[0],
    )


def test_a_secret_in_the_tracked_edits_stops_a_reason_save_before_the_clone_is_touched(
    wc, case
):
    prep(case)
    (case.path / "tracked.txt").write_text(f"one\ntwo\nthree\nkey = {token_like()}\n")
    res = as_reason(case)
    assert not res.ok and res.reason.startswith("saved copy failed: possible secret")
    assert token_like() not in res.reason and not os.path.exists(case.clone)


# -- .dev as a submodule (issue 1442) ------------------------------------------------------


def dev_case(wc, runner_cls, repo, evidence_bare, tmp_path):
    """A fetched .dev that holds nothing unsaved."""
    case = Case(wc, runner_cls, repo, evidence_bare, tmp_path)
    for rel in ("tasks/a b.md", "local/run.log", "local/__pycache__/x.pyc"):
        (case.path / ".dev" / rel).unlink()
    return case


def dev_commit(inner, name) -> str:
    write(inner / name, f"{name}\n")
    git_in(inner, "add", name)
    git_in(inner, "commit", "-q", "-m", name)
    return git_in(inner, "rev-parse", "HEAD").strip()


def only_on_a_branch(inner):
    git_in(inner, "checkout", "-q", "-b", "side")
    sha = dev_commit(inner, "side.md")
    git_in(inner, "checkout", "-q", "--detach", "origin/main")
    return sha


def only_detached(inner):
    git_in(inner, "checkout", "-q", "--detach")
    return dev_commit(inner, "detached.md")


def only_in_the_reflog(inner):
    sha = dev_commit(inner, "reflog.md")
    git_in(inner, "reset", "-q", "--hard", "HEAD~1")
    return sha


def only_in_an_older_stash(inner):
    write(inner / "tasks/a.md", "stashed\n")
    git_in(inner, "stash", "push", "-q")
    sha = git_in(inner, "rev-parse", "refs/stash").strip()
    write(inner / "tasks/a.md", "newer\n")
    git_in(inner, "stash", "push", "-q")
    return sha


@pytest.mark.parametrize(
    "work",
    [lambda inner: dev_commit(inner, "ahead.md"), only_on_a_branch, only_detached,
     only_in_the_reflog, only_in_an_older_stash],
    ids=["commit", "other-branch", "detached", "reflog", "stash"],
)  # fmt: skip
def test_unpushed_dev_work_is_bundled_and_restorable(
    wc, runner_cls, dev_repo, evidence_bare, tmp_path, work
):
    case = dev_case(wc, runner_cls, dev_repo, evidence_bare, tmp_path)
    sha = work(case.path / ".dev")
    facts = case.facts()
    assert facts.dev.state == wc.DEV_UNSAVED and sha in facts.dev.unpushed
    saved = case.run(facts=facts)
    assert saved.ok, saved.reason
    restored = tmp_path / "restored"
    git_in(tmp_path, "clone", "-q", str(dev_repo.root / "dev.git"), str(restored))
    bundle = Path(case.clone) / saved.folder / wc.DEV_BUNDLE_NAME
    git_in(restored, "fetch", "-q", str(bundle), "refs/*:refs/saved/*")
    assert git_in(restored, "cat-file", "-t", sha).strip() == "commit"


@pytest.mark.parametrize(
    "name", ["tasks/new.md", "new.log"], ids=["untracked", "ignored"]
)
def test_unsaved_dev_files_are_in_the_backup(
    wc, runner_cls, dev_repo, evidence_bare, tmp_path, name
):
    case = dev_case(wc, runner_cls, dev_repo, evidence_bare, tmp_path)
    write(case.path / ".dev" / name, "keep me\n")
    facts = case.facts()
    assert facts.dev.state == wc.DEV_UNSAVED and facts.state.changed_tracked == []
    saved = case.run(facts=facts)
    assert saved.ok, saved.reason
    assert f".dev/{name}" in saved.saved_paths


def test_an_unfetched_dev_that_holds_files_is_backed_up(
    wc, runner_cls, dev_repo, evidence_bare, tmp_path
):
    dev_repo.add_worktree = dev_repo.add_unfetched
    case = Case(wc, runner_cls, dev_repo, evidence_bare, tmp_path)
    facts = case.facts()
    assert facts.dev.state == wc.DEV_FILES
    saved = case.run(facts=facts)
    assert saved.ok, saved.reason
    assert {".dev/tasks/a b.md", ".dev/local/run.log"} <= saved.saved_paths


def test_a_dev_git_folder_that_cannot_be_read_is_unreadable(
    wc, runner_cls, dev_repo, evidence_bare, tmp_path
):
    case = dev_case(wc, runner_cls, dev_repo, evidence_bare, tmp_path)
    (case.path / ".dev/.git").write_text("gitdir: /nonexistent\n", encoding="utf-8")
    facts = case.facts()
    assert facts.dev.state == wc.DEV_UNREADABLE and facts.dev.blocked


def test_unpushed_work_is_found_after_a_deinit(
    wc, runner_cls, dev_repo, evidence_bare, tmp_path
):
    case = dev_case(wc, runner_cls, dev_repo, evidence_bare, tmp_path)
    sha = dev_commit(case.path / ".dev", "ahead.md")
    git_in(case.path, "submodule", "deinit", "-q", "-f", ".dev")
    facts = case.facts()
    assert (facts.dev.state, facts.dev.unpushed) == (wc.DEV_UNSAVED, (sha,))
    saved = case.run(facts=facts)
    assert saved.ok, saved.reason
    assert (Path(case.clone) / saved.folder / wc.DEV_BUNDLE_NAME).is_file()


def test_a_secret_in_an_unpushed_dev_commit_refuses_the_save(
    wc, runner_cls, dev_repo, evidence_bare, tmp_path
):
    case = dev_case(wc, runner_cls, dev_repo, evidence_bare, tmp_path)
    inner = case.path / ".dev"
    write(inner / "note.md", f"key = {token_like()}\n")
    git_in(inner, "add", "note.md")
    git_in(inner, "commit", "-q", "-m", "note")
    saved = case.run()
    assert not saved.ok and "possible secret" in saved.reason
