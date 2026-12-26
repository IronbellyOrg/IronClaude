"""Issue 1740: a left-out file that a committed record under ``.dev/tasks`` names by SHA-256.

Real git, on throwaway repositories under ``tmp_path`` only.
"""

from __future__ import annotations

import hashlib
import os

import pytest

from .conftest import git_in
from .test_facts import write

BIG = ".dev/out/big.bin"
RECORD = ".dev/tasks/T1/artifacts/evidence.md"
DEV_REF = "refs/remotes/origin/integration"
PAYLOAD = hashlib.sha256(b"payload\n").hexdigest()


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def commit_record(folder, rel: str, text: str) -> None:
    write(folder / rel, text)
    git_in(folder, "add", "--", rel)
    git_in(folder, "commit", "-q", "-m", "record")


class Case:
    def __init__(self, wc, runner_cls, repo):
        self.wc, self.repo = wc, repo
        self.runner = runner_cls()
        self.wt = repo.add_worktree("wt")

    def check(self, left_out, saved=None):
        return self.wc.check_left_out_records(
            self.runner, str(self.wt), left_out, saved or {}
        )

    def searches(self):
        return [c for c in self.runner.commands if c.argv[:2] == ["git", "grep"]]

    def development_role(self, text="[roles]\ndevelopment = integration\n"):
        write(self.wt / ".github" / "branch-roles.conf", text)


@pytest.fixture
def case(wc, runner_cls, throwaway_repo):
    return Case(wc, runner_cls, throwaway_repo)


# -- named ----------------------------------------------------------------------------------


def test_a_file_named_by_a_record_in_head_is_returned_with_the_record(case):
    write(case.wt / BIG, "payload\n")
    write(case.wt / ".dev/out/other.bin", "something else\n")
    commit_record(case.wt, RECORD, f"| big.bin | {PAYLOAD} |\n")
    got = case.check([BIG, ".dev/out/other.bin"])
    assert got.named == ((BIG, f"HEAD:{RECORD}"),)
    assert got.unread == () and got.problem == "" and not got.clear
    assert set(got.seen) == {BIG, ".dev/out/other.bin"}
    st = os.lstat(case.wt / BIG)
    assert got.seen[BIG] == (st.st_size, st.st_mtime_ns, st.st_ino)
    assert len(case.searches()) == 1


def test_a_record_only_on_the_development_branch_names_the_file(case):
    write(case.wt / BIG, "payload\n")
    case.development_role()
    # the record is committed on another branch, which origin's integration ref points at
    other = case.repo.add_worktree("records")
    commit_record(other, RECORD, f"sha256 {PAYLOAD}\n")
    git_in(case.repo.main, "update-ref", DEV_REF, "records")
    got = case.check([BIG])
    assert got.named == ((BIG, f"{DEV_REF}:{RECORD}"),) and got.problem == ""
    assert case.searches()[0].argv[-3:] == [DEV_REF, "--", ".dev/tasks"]


def test_two_files_with_the_same_bytes_are_both_named(case):
    for rel in (BIG, ".dev/out/copy.bin"):
        write(case.wt / rel, "payload\n")
    commit_record(case.wt, RECORD, sha("payload\n") + "\n")
    assert [p for p, _r in case.check([BIG, ".dev/out/copy.bin"]).named] == [
        BIG,
        ".dev/out/copy.bin",
    ]


@pytest.mark.parametrize("form", ["upper", "binary", "settings"])
def test_an_upper_case_record_a_binary_record_and_user_settings_still_name_it(
    case, form
):
    write(case.wt / BIG, "payload\n")
    value = sha("payload\n")
    commit_record(case.wt, RECORD, (value.upper() if form == "upper" else value) + "\n")
    if form == "binary":
        # a repository-local attribute marks every record as binary
        write(case.repo.main / ".git" / "info" / "attributes", ".dev/tasks/** binary\n")
    if form == "settings":
        for key, val in (
            ("grep.lineNumber", "true"),
            ("grep.column", "true"),
            ("color.grep", "always"),
        ):
            git_in(case.wt, "config", key, val)
    assert case.check([BIG]).named == ((BIG, f"HEAD:{RECORD}"),)


# -- not named ------------------------------------------------------------------------------


def test_files_that_no_record_names_are_not_named(case):
    wc, wt = case.wc, case.wt
    write(wt / BIG, "payload\n")
    write(wt / ".dev/out/empty.bin", "")
    write(wt / ".dev/out/target.bin", "the target\n")
    (wt / ".dev/out/link.bin").symlink_to("target.bin")
    write(wt / ".dev/out/untracked.bin", "named by an untracked record\n")
    write(wt / ".dev/out/outside.bin", "named outside the records folder\n")
    write(wt / ".dev/out/saved.bin", "also in the saved copy\n")
    write(wt / ".dev/out/typed.bin", "its other digest\n")
    write(wt / ".dev/tasks/untracked.md", sha("named by an untracked record\n"))
    write(wt / "docs/sums.md", sha("named outside the records folder\n") + "\n")
    git_in(wt, "add", "--", "docs/sums.md")
    commit_record(
        wt,
        RECORD,
        "\n".join(
            [
                sha(""),
                sha("the target\n"),
                sha("also in the saved copy\n"),
                wc.digest_of(str(wt / ".dev/out/typed.bin")),
            ]
        )
        + "\n",
    )
    left = [
        BIG, ".dev/out/empty.bin", ".dev/out/link.bin", ".dev/out/untracked.bin",
        ".dev/out/outside.bin", ".dev/out/saved.bin", ".dev/out/typed.bin",
    ]  # fmt: skip
    saved = {".dev/evidence/me/saved.bin": wc.digest_of(str(wt / ".dev/out/saved.bin"))}
    got = case.check(left, saved)
    assert got.named == () and got.unread == () and got.problem == "" and got.clear
    assert set(got.seen) == set(left)
    # without the saved copy the same file is named
    assert [p for p, _r in case.check(left).named] == [".dev/out/saved.bin"]


def test_nothing_is_read_or_started_without_a_non_empty_regular_file(case, monkeypatch):
    wt = case.wt
    write(wt / ".dev/out/empty.bin", "")
    write(wt / ".dev/out/target.bin", "the target\n")
    (wt / ".dev/out/link.bin").symlink_to("target.bin")
    commit_record(wt, RECORD, sha("") + "\n" + sha("the target\n") + "\n")
    monkeypatch.setattr(
        case.wc, "_record_digests", lambda path: pytest.fail(f"read {path}")
    )
    assert case.check([]).clear
    assert case.check([".dev/out/empty.bin", ".dev/out/link.bin"]).clear
    assert case.runner.commands == []


# -- fail closed ----------------------------------------------------------------------------


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads a file of mode 000")
def test_a_file_that_cannot_be_read_is_unread(case):
    write(case.wt / BIG, "payload\n")
    write(case.wt / ".dev/out/locked.bin", "locked\n")
    os.chmod(case.wt / ".dev/out/locked.bin", 0)
    commit_record(case.wt, RECORD, sha("payload\n") + "\n")
    got = case.check([BIG, ".dev/out/locked.bin", ".dev/out/gone.bin"])
    assert got.unread == (".dev/out/gone.bin", ".dev/out/locked.bin")
    assert got.named == () and not got.clear and case.runner.commands == []


def test_a_file_that_changes_while_it_is_read_is_unread(case, monkeypatch):
    write(case.wt / BIG, "payload\n")
    commit_record(case.wt, RECORD, sha("payload\n") + "\n")
    digests = case.wc._record_digests

    def grows(path):
        out = digests(path)
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("more\n")
        return out

    monkeypatch.setattr(case.wc, "_record_digests", grows)
    got = case.check([BIG])
    assert got.unread == (BIG,) and got.named == () and not got.clear


def test_a_symlink_put_in_place_of_the_file_is_never_followed(case):
    write(case.wt / ".dev/out/target.bin", "payload\n")
    full = case.wt / BIG
    full.symlink_to("target.bin")
    with pytest.raises(OSError):
        case.wc._record_digests(str(full))


@pytest.mark.parametrize(
    "role",
    ["[roles\n", "[roles]\ndevelopment = two words\n", "[roles]\ndevelopment = -x\n"],
)
def test_a_development_role_that_cannot_be_read_is_a_problem(case, role):
    write(case.wt / BIG, "payload\n")
    case.development_role(role)
    got = case.check([BIG])
    assert "branch-roles.conf" in got.problem and not got.clear
    assert case.runner.commands == []


def test_a_development_branch_that_does_not_exist_is_a_problem(case):
    write(case.wt / BIG, "payload\n")
    commit_record(case.wt, RECORD, sha("payload\n") + "\n")
    case.development_role()
    got = case.check([BIG])
    assert got.problem.startswith("the search of the committed records failed")
    assert got.named == () and not got.clear


def answers(case, result):
    case.runner.replies["git"] = lambda argv, cwd: result if argv[1] == "grep" else None


def test_a_search_that_fails_or_cannot_be_parsed_is_a_problem(case):
    wc = case.wc
    write(case.wt / BIG, "payload\n")
    value = sha("payload\n")
    good = f"HEAD:{RECORD}\0{value}\n"
    for result in (
        wc.Result(2, "", "fatal: boom"),
        wc.Result(1, "", "warning: something"),  # no match, but git said something
        wc.Result(1, good, ""),
        wc.Result(0, "", ""),
        wc.Result(0, good, "warning: something"),
        wc.Result(0, "garbage\n", ""),
        wc.Result(0, good.rstrip("\n"), ""),  # cut short
        wc.Result(0, good + "\n", ""),
        wc.Result(0, f"HEAD:{RECORD}\0{value}:3\n", ""),
        wc.Result(0, f"HEAD:{RECORD}\0{'f' * 64}\n", ""),  # a checksum nobody asked for
        wc.Result(0, f"HEAD:docs/sums.md\0{value}\n", ""),  # outside the records
        wc.Result(0, f"refs/heads/main:{RECORD}\0{value}\n", ""),  # a ref not searched
    ):
        answers(case, result)
        got = case.check([BIG])
        assert got.problem and got.named == () and not got.clear, result
    # the same answers in the right shape are read
    answers(case, wc.Result(0, good + f"HEAD:{RECORD}\0{value.upper()}\n", ""))
    assert case.check([BIG]).named == ((BIG, f"HEAD:{RECORD}"),)
    answers(case, wc.Result(1, "", ""))
    assert case.check([BIG]).clear


def test_a_refused_search_and_too_much_output_are_a_problem(case, monkeypatch):
    wc = case.wc
    write(case.wt / BIG, "payload\n")

    def refuse(*_a, **_k):
        raise wc.OutputTooLarge("over the cap")

    monkeypatch.setattr(case.runner, "run", refuse)
    got = case.check([BIG])
    assert "refused (OutputTooLarge)" in got.problem and not got.clear


# -- batches --------------------------------------------------------------------------------


def test_1001_checksums_start_two_searches_and_the_second_batch_is_read(case):
    wc, wt = case.wc, case.wt
    assert wc.RECORD_GREP_BATCH == 1000
    texts = [f"file {i}\n" for i in range(1001)]
    for i, text in enumerate(texts):
        write(wt / ".dev" / "out" / f"f{i}.bin", text)
    last = max(texts, key=sha)  # the checksum that sorts last is alone in batch two
    commit_record(wt, RECORD, sha(last) + "\n")
    got = case.check([f".dev/out/f{i}.bin" for i in range(1001)])
    assert got.named == ((f".dev/out/f{texts.index(last)}.bin", f"HEAD:{RECORD}"),)
    assert [c.stdin_paths for c in case.searches()] == [1, 1]
