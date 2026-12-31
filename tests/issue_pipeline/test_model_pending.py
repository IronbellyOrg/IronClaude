"""The intake of pending model names (issue 1708). All names are synthetic."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import cli as cli_mod
from superclaude.cli.issue_pipeline import model_pending as mp
from superclaude.cli.issue_watch.runner import SubprocessRunner

REPO = "IronbellyOrg/example-coder"
PARENT = "https://github.com/IronbellyOrg/IronClaude/issues/1455"

# Stands in for the Coder wrapper: copies state.json of the checkout to --out.
# "silent" exits 0 without the file; "slow:<text>" writes the file, then hangs.
WRAPPER = """
import json, sys, time
from pathlib import Path
args = dict(zip(sys.argv[2::2], sys.argv[3::2]))
repo = Path(args["--repo"])
state = (repo / "state.json").read_text()
if state == "fail":
    sys.exit(2)
if state == "silent":
    sys.exit(0)
if state.startswith("slow:"):
    Path(args["--out"]).write_text(state[5:])
    time.sleep(30)
    sys.exit(0)
Path(args["--out"]).write_text(state)
"""


def payload(*names: str, **changes) -> dict:
    rows = [{"candidate_id": f"gateway-model:{n}", "upstream_id": n} for n in names]
    return {
        "schema": "gateway-model-candidates/1",
        "result": "ok",
        "checked_at": "2027-01-05T00:00:00+00:00",
        "candidates": rows,
        "held": [{"upstream_id": "example-held-1"}],
        "parent": PARENT,
        **changes,
    }


class Recorder:
    """The real runner, keeping what was run."""

    def __init__(self) -> None:
        self.calls: list[list[str]] = []

    def run(self, argv, timeout, *, cwd=None):
        self.calls.append(list(argv))
        return SubprocessRunner().run(argv, timeout, cwd=cwd)


class Checkout:
    def __init__(self, tmp_path: Path, monkeypatch) -> None:
        for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
            monkeypatch.delenv(name, raising=False)
        self.tmp_path = tmp_path
        self.path = tmp_path / "coder"
        script = self.path / mp.WRAPPER
        script.parent.mkdir(parents=True)
        script.write_text(WRAPPER)
        for args in (
            ["init", "-q"],
            ["remote", "add", "origin", f"https://github.com/{REPO}.git"],
        ):
            subprocess.run(["git", "-C", str(self.path), *args], check=True)
        self.runner = Recorder()
        monkeypatch.setattr(cli_mod, "_make_runner", lambda: self.runner)
        self.put(payload("example-opus-2", "example-sonnet-2"))

    def put(self, data: dict | str) -> None:
        text = data if isinstance(data, str) else json.dumps(data)
        (self.path / "state.json").write_text(text)

    def run(self, *extra: str, repo: str = REPO) -> tuple[int, list[str]]:
        args = ["model-pending", "--coder-repo", repo]
        args += ["--coder-checkout", str(self.path), *extra]
        out = CliRunner().invoke(cli_mod.issue_pipeline_group, args)
        assert out.exception is None or isinstance(out.exception, SystemExit), out
        return out.exit_code, out.output.splitlines()


@pytest.fixture
def checkout(tmp_path, monkeypatch) -> Checkout:
    return Checkout(tmp_path, monkeypatch)


def test_only_a_typed_name_is_authorized(checkout):
    assert checkout.run("--once", "--name", "example-opus-2") == (
        0,
        ["authorized example-opus-2", "waiting example-sonnet-2"],
    )
    assert checkout.run("--once") == (
        0,
        ["waiting example-opus-2", "waiting example-sonnet-2"],
    )
    checkout.put(payload())
    assert checkout.run("--once", "--name", "example-held-1") == (0, ["pending-none"])
    for call in checkout.runner.calls:
        assert call[0] != "gh" and "push" not in call and "commit" not in call


@pytest.mark.parametrize(
    "state",
    [
        "fail",
        "not json",
        json.dumps(payload(schema="other/1")),
        json.dumps(payload(result="incomplete")),
        json.dumps(payload("two words")),
        json.dumps({"schema": "gateway-model-candidates/1", "result": "ok"}),
        # A candidate list that is not a list is bad input, not an empty catalog.
        json.dumps(payload(candidates={})),
        json.dumps(payload(candidates="")),
        json.dumps(payload(candidates="example-opus-2")),
        json.dumps(payload(candidates=None)),
        json.dumps(payload(candidates=["example-opus-2"])),
        "silent",
        # A good file from a wrapper that never ends: only the timeout refuses it.
        "slow:" + json.dumps(payload("example-opus-2")),
    ],
)
def test_a_read_that_cannot_be_trusted_names_nothing(checkout, monkeypatch, state):
    monkeypatch.setattr(mp, "TIMEOUT_S", 3)
    out = checkout.tmp_path / "named.json"
    checkout.put(state)
    once = ("--once", "--name", "example-opus-2", "--out", str(out))
    assert checkout.run(*once) == (2, ["pending-unreadable"])
    assert not out.exists()


def test_a_wrong_origin_or_missing_wrapper_is_unreadable(checkout):
    assert checkout.run("--once", repo="IronbellyOrg/other") == (
        2,
        ["pending-unreadable"],
    )
    (checkout.path / mp.WRAPPER).unlink()
    assert checkout.run("--once") == (2, ["pending-unreadable"])


def test_the_filtered_file_holds_only_the_typed_names(checkout):
    out = checkout.tmp_path / "named.json"
    one = ("--once", "--name", "example-opus-2", "--out", str(out))
    assert checkout.run(*one)[0] == 0
    data = json.loads(out.read_text())
    assert [r["upstream_id"] for r in data["candidates"]] == ["example-opus-2"]
    assert (data["held"], data["parent"], data["result"]) == ([], PARENT, "ok")
    both = checkout.tmp_path / "both.json"
    two = ("--name", "example-opus-2", "--name", "example-sonnet-2")
    assert checkout.run("--once", *two, "--out", str(both))[0] == 0
    assert len(json.loads(both.read_text())["candidates"]) == 2
    out = checkout.tmp_path / "gone.json"
    gone = ("--once", "--name", "example-gone-1", "--out", str(out))
    assert checkout.run(*gone) == (1, ["absent"])
    assert not out.exists()


@pytest.mark.parametrize(
    ("extra", "word"),
    [
        (("--out", "x.json", "--name", "a"), "out-needs-once-and-name"),
        (("--out", "x.json", "--once"), "out-needs-once-and-name"),
        (("--once", "--name", "a", "--out", "IN"), "out-in-checkout"),
        (("--once", "--name", "two words"), "bad-name"),
    ],
)
def test_refusals_come_before_any_read(checkout, extra, word):
    inside = checkout.path / "state.json"
    extra = tuple(str(inside) if a == "IN" else a for a in extra)
    code, out = checkout.run(*extra)
    assert (code, json.loads(out[0])) == (1, {"refused": word})
    assert inside.exists() and checkout.runner.calls == []


def test_a_short_interval_is_refused(checkout):
    assert checkout.run("--interval", "59")[0] == 2
    assert checkout.runner.calls == []


@pytest.mark.parametrize("state", [None, "fail"])
@pytest.mark.parametrize(
    "kind", ["link", "file", "pending-data", "folder", "no-parent"]
)
def test_out_never_touches_what_it_did_not_write(checkout, kind, state):
    victim = checkout.tmp_path / "victim.json"
    victim.write_text(json.dumps(payload("example-opus-2")))
    kept = victim.read_text()
    out = checkout.tmp_path / "named.json"
    if kind == "link":
        out.symlink_to(victim)
    elif kind == "file":
        out.write_text("keep me")
    elif kind == "pending-data":  # a saved, unfiltered candidate list
        out.write_text(kept)
    elif kind == "folder":
        out.mkdir()
    else:
        out = checkout.tmp_path / "absent/named.json"
    if state:
        checkout.put(state)
    code, lines = checkout.run("--once", "--name", "example-opus-2", "--out", str(out))
    assert (code, json.loads(lines[0])) == (1, {"refused": "unsafe-out"})
    assert victim.read_text() == kept
    assert out.is_symlink() == (kind == "link")
    if kind in ("file", "pending-data"):
        assert out.read_text() == ("keep me" if kind == "file" else kept)
    assert checkout.runner.calls == []


def test_the_output_is_owner_only(checkout):
    out = checkout.tmp_path / "named.json"
    one = ("--once", "--name", "example-opus-2", "--out", str(out))
    assert checkout.run(*one)[0] == 0
    assert out.stat().st_mode & 0o777 == 0o600
    first = out.read_text()
    code, lines = checkout.run(*one)  # its own earlier output is not replaced either
    assert (code, json.loads(lines[0])) == (1, {"refused": "unsafe-out"})
    assert out.read_text() == first


@pytest.mark.parametrize("kind", ["file", "link"])
def test_a_path_taken_during_the_read_is_left_alone(checkout, monkeypatch, kind):
    victim = checkout.tmp_path / "victim.json"
    victim.write_text("keep me")
    out = checkout.tmp_path / "named.json"
    real = mp.read

    def read(*args):
        out.symlink_to(victim) if kind == "link" else out.write_text("keep me")
        return real(*args)

    monkeypatch.setattr(mp, "read", read)
    code, lines = checkout.run("--once", "--name", "example-opus-2", "--out", str(out))
    assert (code, json.loads(lines[0])) == (1, {"refused": "unsafe-out"})
    assert (out.read_text(), victim.read_text()) == ("keep me", "keep me")
    assert out.is_symlink() == (kind == "link")


class Stop(Exception):
    pass


def watched(reads: list, named: set[str]) -> list[str]:
    """The lines one watch process prints over these reads."""
    printed: list[str] = []
    queue = list(reads)

    def reader() -> dict:
        item = queue.pop(0)
        if item is None:
            raise mp.Unreadable
        return item

    def sleep(seconds: float) -> None:
        if not queue:
            raise Stop

    with pytest.raises(Stop):
        mp.watch(reader, named, printed.append, 60, sleep)
    return printed


def test_the_watch_prints_only_changes_and_again_after_a_restart():
    one, two = payload("example-opus-2"), payload("example-opus-2", "example-x-1")
    reads = [one, one, two, two, None, None, payload()]
    assert watched(reads, {"example-opus-2"}) == [
        "authorized example-opus-2",
        "authorized example-opus-2",
        "waiting example-x-1",
        "pending-unreadable",
        "pending-none",
    ]
    assert watched([two], set()) == ["waiting example-opus-2", "waiting example-x-1"]
    assert watched([two], set()) == ["waiting example-opus-2", "waiting example-x-1"]
