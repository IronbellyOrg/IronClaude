import hashlib
import subprocess
from pathlib import Path

import collect
import pytest

ROOT = Path(__file__).resolve().parent.parent


class Runner:
    def __init__(self, stdout="{}", returncode=0):
        self.calls, self.stdout, self.returncode = [], stdout, returncode

    def __call__(self, argv, **kwargs):
        self.calls.append(argv)
        assert not kwargs.get("shell")
        return subprocess.CompletedProcess(argv, self.returncode, self.stdout, "boom")


QUERY = "query($number: Int!) { viewer { login } }"
HIDDEN_IN_STRING = 'query=query Q { a(x: "#") { id } } mutation M { b }'
HIDDEN_AFTER_RETURN = "query=query Q { a } #\r mutation M { b }"


@pytest.mark.parametrize(
    "args",
    [
        ["api", "graphql", "-f", "query=mutation { addStar { id } }"],
        ["api", "graphql", "-f", "query= # x\n mutation { addStar { id } }"],
        ["api", "graphql", "-f", "query=query { a } mutation M { b }"],
        ["api", "graphql", "-f", "query=subscription { a }"],
        ["api", "graphql", "-F", "query=@file.graphql"],
        ["api", "graphql", "-f", f"query={QUERY}", "-f", f"query={QUERY}"],
        ["api", "graphql", "-f", f"query={QUERY}", "--method", "DELETE"],
        ["api", "graphql"],
        ["api", "graphql", "-f", HIDDEN_IN_STRING, "-f", "operationName=M"],
        ["api", "graphql", "-f", HIDDEN_AFTER_RETURN],
        ["api", "graphql", "-f", f"query={QUERY}", "-f", "operationName=M"],
        ["api", "-X", "POST", "repos/o/r/issues"],
        ["api", "--method", "DELETE", "repos/o/r/issues/1"],
        ["api", "repos/o/r/issues", "-f", "title=x"],
        ["api", "repos/o/r/issues", "-F", "n=1"],
        ["api", "repos/o/r/issues", "--field", "title=x"],
        ["api", "repos/o/r/issues", "--input", "body.json"],
        ["api", "-X", "GET", "repos/o/r/issues", "-ftitle=x"],
        ["api", "graphql", "--hostname", "example.org"],
        ["api", "--input=body.json"],
        ["pr", "merge", "1"],
        [],
    ],
)
def test_anything_that_could_write_is_refused_before_the_runner(args):
    runner = Runner()
    with pytest.raises(collect.Refused):
        collect.send(args, run=runner)
    assert runner.calls == []


@pytest.mark.parametrize(
    "args",
    [
        ["api", "graphql", "-f", f"query={QUERY}", "-F", "number=1"],
        ["api", "repos/o/r/pulls/1"],
        ["api", "-X", "GET", "repos/o/r/pulls/1"],
    ],
)
def test_reads_are_sent_to_gh(args):
    runner = Runner(stdout='{"data": {}}')
    assert collect.send(args, run=runner) == {"data": {}}
    assert runner.calls == [["gh", *args]]


@pytest.mark.parametrize(
    "stdout, returncode",
    [
        ('{"data": {}}', 1),
        ('{"data": {}, "errors": [{"message": "partial"}]}', 0),
        ('{"data": {', 0),
        ("", 0),
    ],
)
def test_a_failed_or_partial_reply_raises(stdout, returncode):
    with pytest.raises(collect.ReadFailed):
        collect.send(["api", "repos/o/r"], run=Runner(stdout, returncode))


def test_saved_replies_carry_their_sha256(tmp_path):
    collect.save(tmp_path, "pr-1.json", {"number": 1})
    collect.save(tmp_path, "pr-2.json", {"number": 2})
    sums = (tmp_path / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    for line, name in zip(sums, ["pr-1.json", "pr-2.json"], strict=True):
        assert (
            line
            == f"{hashlib.sha256((tmp_path / name).read_bytes()).hexdigest()}  {name}"
        )


def test_saving_a_name_again_replaces_its_hash_line(tmp_path):
    collect.save(tmp_path, "pr-1.json", {"number": 1})
    collect.save(tmp_path, "pr-1.json", {"number": 2})
    sums = (tmp_path / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    digest = hashlib.sha256((tmp_path / "pr-1.json").read_bytes()).hexdigest()
    assert sums == [f"{digest}  pr-1.json"]


def test_raw_replies_are_ignored_by_git():
    done = subprocess.run(
        ["git", "check-ignore", "-q", "raw/pr-1.json"], cwd=ROOT, check=False
    )
    assert done.returncode == 0
