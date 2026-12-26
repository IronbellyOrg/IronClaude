"""The candidate list (`ftd/candidates.py`), on git repositories built in pytest's temporary folder."""

import json
import os
import subprocess
from pathlib import Path

import pytest
import sample
from ftd import candidates, casecheck, difflines

# The tests' own git calls: no inherited GIT_ variable, no setting of the user or of the machine.
ENV = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
ENV.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid")
ENV.update(GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.invalid")
A, GONE = "src/a.py", "c" * 40


def git(root, *arguments, env=ENV):
    return subprocess.run(["git", "-C", str(root), *arguments], env=env, capture_output=True, check=True).stdout


def lines(first, last):
    return "".join(f"line {number}\n" for number in range(first, last + 1))


BASE, GROWN = lines(1, 30), lines(1, 55)  # GROWN adds 25 lines to BASE


class Repo:
    """A made-up clone: commits as snapshots, and ledgers under .dev/tasks/done/."""

    def __init__(self, root):
        self.root = Path(root)
        self.root.mkdir(parents=True)
        git(self.root, "init", "-q")

    def commit(self, files):
        for path, data in files.items():
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            (self.root / path).write_bytes(data.encode() if isinstance(data, str) else data)
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "--allow-empty", "-m", "snapshot")
        return git(self.root, "rev-parse", "HEAD").decode().strip()

    def ledger(self, package, *rows):
        folder = self.root / ".dev/tasks/done" / package
        folder.mkdir(parents=True)
        (folder / "progress.md").write_text("# implement ledger\n" + "".join(row + "\n" for row in rows), encoding="utf-8")


def start(task, snapshot):
    return f"T{task}: start sha={snapshot}"


def done(task, files=A, status="complete", verdict="compliant"):
    extras = "extras=lint:pass,typecheck:skip,test:pass"
    return f"T{task}: {status} verdict={verdict} ac=T{task}.AC1 evidence=x:1 {extras} files={files}"


def task(repo, before=None, after=None, files=A, between=None, ids=None, last=True):
    """Task T1 of package pkg-a from one snapshot to the next and, with `last`, the start of T2."""
    after = after() if callable(after) else after
    a, b = repo.commit(before or {A: BASE}), repo.commit(after or {A: GROWN})
    a, b = ids(repo, a, b) if ids else (a, b)
    rows = [start(1, a), *([done(1, files)] if between is None else between)]
    repo.ledger("pkg-a", *rows, *([start(2, b)] if last else []))
    return a, b


def outcome(repo):
    """The candidate records of the clone and the diff text of the first one."""
    records, _ = candidates.build(repo.root)
    return records, candidates.diff_text(repo.root, records[0])


def tree(repo, snapshot):
    return git(repo.root, "rev-parse", snapshot + "^{tree}").decode().strip()


def test_first_pass_task_is_one_candidate_with_its_exact_record_and_a_readable_diff(tmp_path):
    repo = Repo(tmp_path / "clone")
    a, b = task(repo)
    records, text = outcome(repo)
    record = {"format": "ftd-candidate/1", "package": "pkg-a", "task": "T1", "start_snapshot": a, "end_snapshot": b}
    assert records == [{**record, "changed_lines": 25, "files": [A]}]
    assert casecheck.diff_rule(text)[0] == []


def with_secret():
    return {A: GROWN + f'x = "{sample.secret_value()}"\n'}  # built when the test runs: no file holds the value


SPREAD = "".join(f"line {n}\n" if n % 20 else f"LINE {n}\n" for n in range(1, 401))  # 20 lines changed, far apart
# name (the reason, then what is made up): the arguments of `task`
NO_CANDIDATE = {
    "repeated-start": {"between": [done(1), start(1, GONE), done(1)]},
    "last-task": {"last": False},
    "no-snapshot-id: a start line with sha=nogit": {"ids": lambda repo, a, b: ("nogit", b)},
    "not-first-pass: a blocked line before the complete": {"between": [done(1, status="blocked", verdict="missing"), done(1)]},
    "not-first-pass: a retry line": {"between": ["T1: retry n=3 step=review", done(1)]},
    "not-first-pass: a Ruling line": {"between": [done(1), "T1: Ruling: accept it — why — cost"]},
    "not-first-pass: an event line of another task": {"between": [done(1), done(9)]},
    "no-files": {"files": "./artifacts/t1-red.md,.dev/tasks/done/pkg-a/progress.md"},
    "snapshot-gone": {"ids": lambda repo, a, b: (a, GONE)},
    "binary-file": {"before": {A: BASE, "b.bin": b"\0\1"}, "after": {A: GROWN, "b.bin": b"\0\2"}, "files": A + ",b.bin"},
    "no-added-line: a change that only deletes lines": {"before": {A: GROWN}, "after": {A: BASE}},
    "size: 19 changed lines": {"after": {A: lines(1, 49)}},
    "size: 61 changed lines": {"after": {A: lines(1, 91)}},
    "no-code: only a file under a directory named tests": {
        "before": {"pkg/tests/t.py": BASE},
        "after": {"pkg/tests/t.py": GROWN},
        "files": "pkg/tests/t.py",
    },
    "no-code: only a .md file": {"before": {"docs/a.md": BASE}, "after": {"docs/a.md": GROWN}, "files": "docs/a.md"},
    "other-file-changed": {"after": {A: GROWN, "src/other.py": "x = 1\n"}},
    "diff-unreadable: a file name with a letter outside ASCII": {
        "before": {"src/né.py": BASE},
        "after": {"src/né.py": GROWN},
        "files": "src/né.py",
    },
    "diff-unreadable: a diff that is not valid UTF-8": {"after": {A: GROWN.encode().replace(b"line 40", b"caf\xe9 40")}},
    "case-size": {"before": {A: lines(1, 400)}, "after": {A: SPREAD}},
    "secret-scan": {"after": with_secret},
}


@pytest.mark.parametrize("name", sorted(NO_CANDIDATE))
def test_made_up_task_gets_its_reason_and_is_no_candidate(tmp_path, name):
    repo = Repo(tmp_path / "clone")
    task(repo, **NO_CANDIDATE[name])
    records, counts = candidates.build(repo.root)
    tally = dict(counts[4:])
    assert records == []
    assert tally[name.split(":")[0]] >= 1
    assert {reason for reason, number in tally.items() if number} <= {name.split(":")[0], "last-task"}
    assert sum(tally.values()) == dict(counts)["task-starts"]


# name: (the arguments of `task`, the files of the candidate record)
CANDIDATE = {
    "exactly 20 changed lines": ({"after": {A: lines(1, 50)}}, [A]),
    "exactly 60 changed lines": ({"after": {A: lines(1, 90)}}, [A]),
    "paths that start with ./ and .dev/tasks/ are dropped": ({"files": f"./artifacts/t1.md,.dev/tasks/x.md,{A}"}, [A]),
    "a path with a space": ({"before": {"src/b c.py": BASE}, "after": {"src/b c.py": GROWN}, "files": "src/b c.py"}, ["src/b c.py"]),
    "another changed file under .dev/": ({"after": {A: GROWN, ".dev/notes/n.md": "x\n"}}, [A]),
    "snapshots given as ids of file trees": ({"ids": lambda repo, a, b: (tree(repo, a), tree(repo, b))}, [A]),
}


@pytest.mark.parametrize("name", sorted(CANDIDATE))
def test_made_up_task_is_a_candidate(tmp_path, name):
    arguments, files = CANDIDATE[name]
    repo = Repo(tmp_path / "clone")
    a, b = task(repo, **arguments)
    records, text = outcome(repo)
    assert [(r["task"], r["start_snapshot"], r["end_snapshot"], r["files"]) for r in records] == [("T1", a, b, files)]
    assert files[0] in difflines.read_diff(text)[0]


@pytest.mark.parametrize("name", ["*.md", ":(glob)**/n.md"])
def test_a_listed_name_is_taken_literally_and_never_as_a_pattern_of_git(tmp_path, name):
    repo = Repo(tmp_path / "clone")
    task(repo, after={A: GROWN, ".dev/notes/n.md": "x\n"}, files=f"{A},{name}")
    records, text = outcome(repo)
    assert records[0]["changed_lines"] == 25 and "n.md" not in text


def test_records_come_sorted_by_package_and_task_and_the_counts_hold_every_reason(tmp_path):
    repo = Repo(tmp_path / "clone")
    a, b, c = (repo.commit({A: lines(1, last)}) for last in (30, 55, 80))
    repo.ledger("pkg-b", start(2, a), done(2), start(10, b), done(10), start(11, c))
    repo.ledger("pkg-a", start(1, a), done(1), start(2, b))
    records, counts = candidates.build(repo.root)
    assert [(r["package"], r["task"]) for r in records] == [("pkg-a", "T1"), ("pkg-b", "T10"), ("pkg-b", "T2")]
    assert [name for name, _ in counts] == ["ledgers", "task-starts", "candidates", "packages-with-candidate", *candidates.REASONS]
    assert len(candidates.REASONS) == 14
    numbers = dict(counts)
    assert [numbers[name] for name, _ in counts[:4]] == [2, 5, 3, 2]
    assert numbers["last-task"] == 2
    assert sum(number for _, number in counts[2:]) - numbers["packages-with-candidate"] == numbers["task-starts"]


def test_prefix_settings_of_the_clone_do_not_change_the_diff_text(tmp_path):
    repo = Repo(tmp_path / "clone")
    task(repo)
    before = outcome(repo)
    git(repo.root, "config", "diff.noprefix", "true")
    git(repo.root, "config", "diff.mnemonicPrefix", "true")
    assert outcome(repo) == before
    assert [line for line in before[1].split("\n") if line.startswith("+++ ")] == ["+++ b/" + A]
    assert A in difflines.read_diff(before[1])[0]


# name: (the file below the user's home folder, its text)
USER_FILES = {
    "a user settings file that makes git treat the file as binary": (".gitconfig", "[core]\n\tbigFileThreshold = 1\n"),
    "a per-user attributes file that marks the file -diff": (".config/git/attributes", "*.py -diff\n"),
}


@pytest.mark.parametrize("name", sorted(USER_FILES))
def test_file_of_the_user_changes_a_plain_git_call_and_not_the_program(tmp_path, monkeypatch, name):
    repo = Repo(tmp_path / "clone")
    a, b = task(repo)
    before = outcome(repo)
    path, text = USER_FILES[name]
    (tmp_path / "home" / path).parent.mkdir(parents=True)
    (tmp_path / "home" / path).write_text(text)
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.delenv("XDG_CONFIG_HOME", raising=False)
    plain = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}  # no switch-off
    assert git(repo.root, "diff", "--numstat", a, b).startswith(b"25\t0\t")
    assert git(repo.root, "diff", "--numstat", a, b, env=plain).startswith(b"-\t-\t")
    assert outcome(repo) == before


def test_inherited_diff_options_do_not_change_the_diff_text(tmp_path, monkeypatch):
    repo = Repo(tmp_path / "clone")
    a, b = task(repo)
    before = outcome(repo)
    assert "\n line 30\n" in before[1]  # the change has unchanged lines around it
    monkeypatch.setenv("GIT_DIFF_OPTS", "--unified=0")
    assert b"\n line 30\n" not in git(repo.root, "diff", a, b, env={**ENV, "GIT_DIFF_OPTS": "--unified=0"})
    assert outcome(repo) == before


def test_no_part_of_a_refused_secret_is_in_the_records_or_the_counts(tmp_path):
    repo = Repo(tmp_path / "clone")
    task(repo, after=with_secret)
    output, value = json.dumps(candidates.build(repo.root)), sample.secret_value()
    found = [start for start in range(len(value) - 6) if value[start : start + 7] in output]
    assert found == []


def test_only_the_candidate_module_starts_a_process():
    folder = Path(candidates.__file__).resolve().parent
    for path in (folder / "casecheck.py", folder / "formats.py", folder / "difflines.py", folder.parent / "prepare_cases.py"):
        source = path.read_text(encoding="utf-8")
        assert "import subprocess" not in source and "from subprocess" not in source, path.name
