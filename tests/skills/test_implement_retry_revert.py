"""Temp-repo tests for the ``sc_retry_revert`` block of refs/retry.md.

Each case extracts the fenced bash block from the shipped reference and runs it, so
the text the parent executes is the text these tests check. Every subprocess runs
with its cwd inside the temp repo, in an environment that holds no inherited
``GIT_*`` key.
"""

import contextlib
import os
import re
import shutil
import socket
import subprocess
from pathlib import Path

import pytest

from tests.evidence.cli_repo import repo_fixture  # noqa: F401  (``repo``)

_RETRY_REF = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-implement-protocol/refs/retry.md"
)
_HELPER = _RETRY_REF.parents[1] / "scripts/checked_git.sh"
SLUG = "s-12345678"
RUN = f".dev/implement/{SLUG}"
IDENTITY = {
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.invalid",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.invalid",
}
OK = "extras=lint:skip,typecheck:skip,test:skip"


def _env(identity=True, **extra):
    """No inherited GIT_* key, no personal settings; the identity and ``extra``."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env["GIT_CONFIG_GLOBAL"] = "/dev/null"
    env["HOME"] = "/nonexistent"  # the helper passes on no GIT_* key, only HOME
    env.pop("XDG_CONFIG_HOME", None)
    if identity:
        env.update(IDENTITY)
    env.update(extra)
    return env


def block() -> str:
    text = _RETRY_REF.read_text(encoding="utf-8")
    blocks = [
        b
        for b in re.findall(r"```bash\n(.*?)```", text, re.S)
        if "sc_retry_revert()" in b
    ]
    assert len(blocks) == 1
    return blocks[0]


def git(repo, *args, env=None, check=True):
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        env=env or _env(),
        cwd=repo,
        capture_output=True,
        text=True,
        check=check,
    )


def snapshot(repo, identity=True) -> str:
    """The Q0 temp-index sequence: a bare tree of the whole worktree."""
    idx = repo.parent / "snap.idx"
    e = _env(identity, GIT_INDEX_FILE=str(idx))
    git(repo, "read-tree", "HEAD", env=e)
    git(repo, "add", "-A", env=e)
    tree = git(repo, "write-tree", env=e).stdout.strip()
    idx.unlink()
    return tree


def make_repo(tmp_path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    (repo / "a.txt").write_text("base\n")
    git(repo, "add", "a.txt")
    git(repo, "commit", "-q", "-m", "init")
    (repo / RUN / "retries").mkdir(parents=True)
    return repo


def header(repo) -> Path:
    ledger = repo / RUN / "progress.md"
    ledger.write_text(
        "# implement ledger — source: notes.md — created: 2026-10-22T00:00:00Z\n"
    )
    return ledger


def write_ledger(ledger, tid, start, n=3, extra=()):
    lines = [
        f"T{tid}: start sha={start}",
        f"T{tid}: blocked verdict=missing ac=T{tid}.AC1 evidence=T{tid}.AC1 {OK} files=a.txt",
        f"T{tid}: retry n={n} step=open checkpoint={'a' * 40} tier=unknown",
        f"T{tid}: retry n={n} step=revert brief={RUN}/retries/T{tid}_brief-{n}.md supersedes=none",
        *extra,
    ]
    with open(ledger, "a") as f:
        f.write("\n".join(lines) + "\n")


def task_dir(repo, tid="1") -> Path:
    d = repo / RUN / "retries" / f"T{tid}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def setup(
    tmp_path,
    tid="1",
    start=None,
    evidence=True,
    q0_head=True,
    prep=None,
    ledger_rel=None,
):
    """A repo at Q0 plus a ledger whose tail is ``retry … step=revert``.

    ``prep(repo)`` builds the Q0 worktree state; ``ledger_rel`` puts the ledger
    somewhere other than the run folder.
    """
    repo = make_repo(tmp_path)
    ledger = header(repo)
    if ledger_rel:
        moved = repo / ledger_rel
        moved.parent.mkdir(parents=True, exist_ok=True)
        ledger.rename(moved)
        ledger = moved
    d = task_dir(repo, tid)
    if prep:
        prep(repo)
    if q0_head:
        (d / "q0-head").write_text(git(repo, "rev-parse", "HEAD").stdout)
    if evidence is True:
        (d / "review-2.md").write_text("verdict: missing\nT1.AC1 unmet\n")
    elif evidence == "empty":
        (d / "review-2.md").write_text("")
    q0 = snapshot(repo)
    pin(repo, q0, tid, check=False)  # ids such as 1.lock are not legal ref names
    write_ledger(ledger, tid, start or q0)
    return repo, ledger, q0


def run_block(repo, ledger, cwd=None, **inputs):
    env = _env(
        identity=False,
        LEDGER=str(ledger),
        RUN_DIR=RUN + "/",
        RETRIES=RUN + "/retries",
        SOURCE="",
        OWN_FILES="",
        ARTIFACTS="",
        SLUG=SLUG,
    )
    env.update(inputs)
    script = repo.parent / "blk.sh"
    script.write_text(block())
    run = 'source "$1"; source "$2"; sc_retry_revert'
    return subprocess.run(
        ["bash", "-c", run, "_", str(_HELPER), str(script)],
        env=env,
        cwd=cwd or repo,
        capture_output=True,
        text=True,
    )


def refs(repo) -> str:
    """The ladder's own refs (sweep, checkpoint); the Q0 pin is there since task start."""
    prefix = f"refs/superclaude/implement/{SLUG}/retry"
    return git(repo, "for-each-ref", "--format=%(refname)", prefix).stdout


def pin(repo, tree, tid="1", check=True):
    """The Q0 pin of a task, which the revert requires to equal its start tree."""
    name = f"refs/superclaude/implement/{SLUG}/T{tid}"
    git(repo, "update-ref", name, tree, check=check)


def test_harness_env_holds_only_the_git_keys_it_sets(monkeypatch):
    monkeypatch.setenv("GIT_DIR", "/nonexistent")
    monkeypatch.setenv("GIT_INDEX_FILE", "/nonexistent")
    assert {k for k in _env(identity=False) if k.startswith("GIT_")} == {
        "GIT_CONFIG_GLOBAL"
    }
    assert {k for k in _env() if k.startswith("GIT_")} == {
        "GIT_CONFIG_GLOBAL",
        *IDENTITY,
    }


@pytest.mark.parametrize("evidence", [False, "empty"])
def test_revert_refused_without_evidence(tmp_path, evidence):
    repo, ledger, _ = setup(tmp_path, evidence=evidence)
    (repo / "a.txt").write_text("attempt\n")
    (repo / "new.txt").write_text("attempt\n")
    art = repo / RUN / "artifacts/t1-test.log"  # a cited artifact of the failed attempt
    art.parent.mkdir(parents=True)
    art.write_text("cited\n")
    before = snapshot(repo)
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/t1-test.log")
    assert r.returncode == 2 and "REFUSED no-evidence" in r.stdout, r
    assert "MOVED" not in r.stdout
    assert snapshot(repo) == before  # nothing restored, nothing written
    assert art.read_text() == "cited\n"  # still at its original path
    assert not (repo / RUN / "retries/T1/artifacts-2").exists()  # no move happened
    assert refs(repo) == ""  # no sweep ref
    assert refs(repo) == ""  # no sweep ref


@pytest.mark.parametrize("kind", ["commit", "nogit", "zero"])
def test_revert_refuses_non_tree_start(tmp_path, kind):
    repo, ledger, _ = setup(tmp_path)
    # rewrite the start line (the block binds to the latest start line)
    start = {
        "commit": git(repo, "rev-parse", "HEAD").stdout.strip(),
        "nogit": "nogit",
        "zero": "0" * 40,
    }[kind]
    text = ledger.read_text()
    ledger.write_text(re.sub(r"(T1: start sha=)\S+", rf"\g<1>{start}", text))
    (repo / "a.txt").write_text("attempt\n")
    before = snapshot(repo)
    r = run_block(repo, ledger)
    assert r.returncode == 2 and "REFUSED no-snapshot" in r.stdout, r
    assert snapshot(repo) == before and refs(repo) == ""


@pytest.mark.parametrize("kind", ["missing", "differs", "same-named-tag"])
def test_revert_refused_without_matching_q0_pin(tmp_path, kind):
    # ledger, q0-head and review can all be written by hand; only Q0 makes the pin
    repo, ledger, q0 = setup(tmp_path)
    name = f"refs/superclaude/implement/{SLUG}/T1"
    if kind == "differs":
        pin(repo, git(repo, "rev-parse", "HEAD^{tree}").stdout.strip())
    else:
        git(repo, "update-ref", "-d", name)
    if kind == "same-named-tag":  # a tag arrives with a clone, and short names find it
        git(repo, "update-ref", f"refs/tags/{name}", q0)
    put(repo, "a.txt", "attempt\n")
    put(repo, "new.txt", "attempt\n")
    before = snapshot(repo)
    r = run_block(repo, ledger)
    assert r.returncode == 2 and "REFUSED no-snapshot" in r.stdout.splitlines(), r
    assert snapshot(repo) == before and refs(repo) == ""


@pytest.mark.parametrize("tid", ["1.lock", "1..2"])
def test_task_id_that_cannot_be_pinned_is_refused(tmp_path, tid):
    repo, ledger, _ = setup(tmp_path, tid=tid)
    put(repo, "a.txt", "attempt\n")
    before = snapshot(repo)
    r = run_block(repo, ledger)
    assert r.returncode == 2 and "REFUSED no-snapshot" in r.stdout.splitlines(), r
    assert snapshot(repo) == before and refs(repo) == ""


@pytest.mark.parametrize("tid", ["1.2", "1.2.3"])
def test_rid_encoding_for_dotted_ids(tmp_path, tid):
    repo, ledger, q0 = setup(tmp_path, tid=tid)
    rid = tid.replace(".", "_2e")
    (repo / "a.txt").write_text("attempt\n")
    r = run_block(repo, ledger)
    sweep = f"refs/superclaude/implement/{SLUG}/retry/T{rid}/sweep-2-1"
    assert r.returncode == 0 and f"SWEEP {sweep}" in r.stdout, r
    assert git(repo, "cat-file", "-t", sweep).stdout.strip() == "tree"
    # the checkpoint ref name for the same id is writable too
    git(repo, "update-ref", f"refs/superclaude/implement/{SLUG}/retry/T{rid}/a2", q0)
    assert sweep in refs(repo)


def test_checkpoint_ref_holds_tree_without_identity(tmp_path):
    repo = make_repo(tmp_path)
    (repo / "a.txt").write_text("attempt\n")
    noid = _env(identity=False)
    assert "GIT_AUTHOR_NAME" not in noid
    tree = snapshot(repo, identity=False)  # bare tree, no commit object
    ref = f"refs/superclaude/implement/{SLUG}/retry/T1/a2"
    git(repo, "update-ref", ref, tree, env=noid)
    git(repo, "gc", "--prune=now", "-q", env=noid)
    assert git(repo, "cat-file", "-t", tree, env=noid).stdout.strip() == "tree"
    assert git(repo, "rev-parse", ref, env=noid).stdout.strip() == tree
    # an unreferenced tree from the same sequence is gone after the same gc
    (repo / "b.txt").write_text("other\n")
    orphan = snapshot(repo, identity=False)
    git(repo, "gc", "--prune=now", "-q", env=noid)
    assert git(repo, "cat-file", "-e", orphan, env=noid, check=False).returncode != 0


# --- domain, restore and verify ---------------------------------------------------
def put(repo, rel, text="x\n", mode=None):
    p = repo / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    if mode:
        p.chmod(mode)
    return p


def outside_run(repo, q0):
    """Paths that differ from the Q0 tree, ignoring the run folder."""
    out = git(repo, "diff", "--name-only", "--no-renames", q0, snapshot(repo)).stdout
    return [p for p in out.splitlines() if not p.startswith(RUN + "/")]


def test_restore_from_bare_tree(tmp_path):
    def prep(repo):
        put(repo, "a.txt", "q0 edit\n")  # uncommitted at Q0
        put(repo, "u.txt", "untracked at q0\n")
        put(repo, "tool.sh", "#!/bin/sh\n", 0o755)

    repo, ledger, q0 = setup(tmp_path, prep=prep)
    put(repo, "a.txt", "attempt\n")
    put(repo, "u.txt", "attempt\n")
    put(repo, "tool.sh", "attempt\n", 0o644)
    put(repo, "new.txt", "attempt\n")
    cached = git(repo, "diff", "--cached").stdout
    r = run_block(repo, ledger)
    assert r.returncode == 0, r
    for line in ("RESTORED a.txt", "RESTORED u.txt", "DELETED new.txt", "DONE"):
        assert line in r.stdout.splitlines(), r.stdout
    assert (repo / "a.txt").read_text() == "q0 edit\n"
    assert (repo / "u.txt").read_text() == "untracked at q0\n"
    assert not (repo / "new.txt").exists()
    assert os.access(repo / "tool.sh", os.X_OK)
    assert outside_run(repo, q0) == []
    assert git(repo, "diff", "--cached").stdout == cached  # user index untouched
    done = repo / RUN / "retries/T1/revert-2.done"
    assert done.read_text().strip() == q0


def test_restore_symlink_and_type_swaps(tmp_path):
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "o.txt").write_text("outside\n")

    def prep(repo):
        put(repo, "real.txt", "real\n")
        (repo / "link").symlink_to("real.txt")
        put(repo, "f", "file\n")
        put(repo, "d/x.txt", "in dir\n")
        put(repo, "sd/s.txt", "in sd\n")

    repo, ledger, q0 = setup(tmp_path, prep=prep)
    (repo / "link").unlink()
    put(repo, "link", "now a file\n")  # symlink -> file
    (repo / "f").unlink()
    put(repo, "f/g.txt", "now a dir\n")  # file -> directory
    for p in (repo / "d/x.txt",):
        p.unlink()
    (repo / "d").rmdir()
    put(repo, "d", "now a file\n")  # directory -> file
    for p in (repo / "sd/s.txt",):
        p.unlink()
    (repo / "sd").rmdir()
    (repo / "sd").symlink_to(outside, target_is_directory=True)  # dir -> symlink out
    before = sorted(p.name for p in outside.iterdir())
    r = run_block(repo, ledger)
    assert r.returncode == 0, r
    assert (repo / "link").is_symlink() and os.readlink(repo / "link") == "real.txt"
    assert (repo / "f").is_file() and (repo / "f").read_text() == "file\n"
    assert (repo / "d").is_dir() and (repo / "d/x.txt").read_text() == "in dir\n"
    assert (repo / "sd").is_dir() and not (repo / "sd").is_symlink()
    assert (repo / "sd/s.txt").read_text() == "in sd\n"
    assert sorted(p.name for p in outside.iterdir()) == before  # nothing written out
    assert (outside / "o.txt").read_text() == "outside\n"
    assert outside_run(repo, q0) == []


@pytest.mark.parametrize("target", ["keep.txt", ".dev/x"])  # in scope / fixed exclusion
def test_post_revert_verify_reports_residue(tmp_path, target):
    # an rm shim that edits a path outside the domain
    def prep(repo):
        put(repo, target, "keep\n")

    repo, ledger, q0 = setup(tmp_path, prep=prep)
    put(repo, "new.txt", "attempt\n")
    shim = tmp_path / "shim"
    shim.mkdir()
    real_rm = subprocess.run(
        ["bash", "-c", "command -v rm"], capture_output=True, text=True
    ).stdout.strip()
    (shim / "rm").write_text(
        f'#!/bin/bash\n{real_rm} "$@"\necho tampered >> "{repo}/{target}"\n'
    )
    (shim / "rm").chmod(0o755)
    r = run_block(repo, ledger, PATH=f"{shim}:{os.environ['PATH']}")
    assert r.returncode == 3 and f"RESIDUE {target}" in r.stdout.splitlines(), r
    assert "DONE" not in r.stdout
    assert not (repo / RUN / "retries/T1/revert-2.done").exists()


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores directory permissions")
def test_post_revert_verify_reports_residue_for_failed_restore(tmp_path):
    def prep(repo):
        put(repo, "ro/f.txt", "q0\n")

    repo, ledger, _ = setup(tmp_path, prep=prep)
    put(repo, "ro/f.txt", "attempt\n")
    (repo / "ro").chmod(0o555)  # restore cannot replace the file
    try:
        r = run_block(repo, ledger)
    finally:
        (repo / "ro").chmod(0o755)
    assert r.returncode == 3 and "RESIDUE ro/f.txt" in r.stdout.splitlines(), r
    assert not (repo / RUN / "retries/T1/revert-2.done").exists()


def test_foreign_dev_files_untouched_across_two_reverts(tmp_path):
    def prep(repo):
        put(repo, ".dev/x", "q0\n")
        put(repo, ".dev/own.txt", "q0\n")

    repo, ledger, q0 = setup(tmp_path, prep=prep)
    put(repo, ".dev/x", "foreign edit\n")  # someone else, after Q0
    put(repo, ".dev/own.txt", "attempt\n")  # this task's own file
    put(repo, "a.txt", "attempt 2\n")
    r = run_block(repo, ledger, OWN_FILES=".dev/own.txt")
    assert r.returncode == 0, r
    assert (repo / ".dev/x").read_text() == "foreign edit\n"
    assert (repo / ".dev/own.txt").read_text() == "q0\n"
    # attempt 3 fails too: a second revert, same task, k = 3
    put(repo, "a.txt", "attempt 3\n")
    put(repo, ".dev/own.txt", "attempt 3\n")
    put(repo, ".dev/x", "foreign edit 2\n")
    put(repo, "evidence", "review\n")
    (repo / RUN / "retries/T1/review-3.md").write_text("verdict: missing\n")
    write_ledger(ledger, "1", q0, n=4)
    r = run_block(repo, ledger, OWN_FILES=".dev/own.txt")
    assert r.returncode == 0, r
    assert (repo / ".dev/x").read_text() == "foreign edit 2\n"
    assert (repo / ".dev/own.txt").read_text() == "q0\n"
    assert (repo / "a.txt").read_text() == "base\n"
    assert not (repo / "evidence").exists()


def test_ledger_outside_run_dir_survives_revert(tmp_path):
    other = ".dev/implement/other/progress.md"
    repo, ledger, _ = setup(tmp_path, ledger_rel=other)
    put(repo, "a.txt", "attempt\n")
    lines = ledger.read_text()
    r = run_block(repo, ledger)
    assert r.returncode == 0, r
    assert ledger.read_text() == lines  # header, start line and every later line
    assert "T1: start sha=" in ledger.read_text()
    assert (repo / "a.txt").read_text() == "base\n"


def test_retries_and_troubleshoot_untouched(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    put(repo, RUN + "/retries/T1/approach-2.md", "claims\n")
    put(repo, RUN + "/retries/T1_brief-3.md", "brief\n")
    put(repo, ".dev/troubleshoot/report.md", "report\n")
    put(repo, RUN + "/notes.md", "run folder\n")
    r = run_block(repo, ledger)
    assert r.returncode == 0, r
    assert (repo / RUN / "retries/T1/approach-2.md").read_text() == "claims\n"
    assert (repo / RUN / "retries/T1_brief-3.md").read_text() == "brief\n"
    assert (repo / ".dev/troubleshoot/report.md").read_text() == "report\n"
    assert (repo / RUN / "notes.md").read_text() == "run folder\n"
    assert (repo / "a.txt").read_text() == "base\n"


def test_revert_from_subdirectory_covers_top_level(tmp_path):
    def prep(repo):
        put(repo, "sub/b.txt", "q0\n")

    repo, ledger, q0 = setup(tmp_path, prep=prep)
    put(repo, "a.txt", "attempt\n")
    put(repo, "sub/b.txt", "attempt\n")
    put(repo, "top-new.txt", "attempt\n")
    r = run_block(repo, ledger, cwd=repo / "sub")
    assert r.returncode == 0, r
    assert (repo / "a.txt").read_text() == "base\n"
    assert (repo / "sub/b.txt").read_text() == "q0\n"
    assert not (repo / "top-new.txt").exists()
    assert outside_run(repo, q0) == []


def test_glob_and_colon_paths_reverted_literally(tmp_path):
    def prep(repo):
        put(repo, "specs/[v2].md", "source q0\n")
        put(repo, "specs/v.md", "q0\n")
        put(repo, "specs/[v2].md.bak", "q0\n")
        put(repo, ":foo", "q0\n")

    repo, ledger, q0 = setup(tmp_path, prep=prep)
    for rel in ("specs/[v2].md", "specs/v.md", "specs/[v2].md.bak", ":foo"):
        put(repo, rel, "attempt\n")
    r = run_block(repo, ledger, SOURCE="specs/[v2].md")
    assert r.returncode == 0, r
    # only the source file itself is excluded; glob-lookalikes and ':foo' are reverted
    assert (repo / "specs/[v2].md").read_text() == "attempt\n"
    assert (repo / "specs/v.md").read_text() == "q0\n"
    assert (repo / "specs/[v2].md.bak").read_text() == "q0\n"
    assert (repo / ":foo").read_text() == "q0\n"


def test_source_outside_repo_needs_no_exclude(tmp_path):
    src = tmp_path / "elsewhere" / "spec.md"
    src.parent.mkdir()
    src.write_text("spec\n")
    repo, ledger, _ = setup(tmp_path)
    src.write_text("edited\n")
    put(repo, "a.txt", "attempt\n")
    r = run_block(repo, ledger, SOURCE="")
    assert r.returncode == 0, r
    assert src.read_text() == "edited\n"  # never in the diff, never touched
    assert (repo / "a.txt").read_text() == "base\n"


def test_rename_lists_both_sides(tmp_path):
    repo, ledger, q0 = setup(tmp_path)
    (repo / "a.txt").rename(repo / "b.txt")
    r = run_block(repo, ledger)
    assert r.returncode == 0, r
    lines = r.stdout.splitlines()
    assert "RESTORED a.txt" in lines and "DELETED b.txt" in lines
    assert (repo / "a.txt").read_text() == "base\n" and not (repo / "b.txt").exists()
    assert outside_run(repo, q0) == []


def test_submodule_paths_excluded_and_listed(tmp_path):
    sub = tmp_path / "repo" / "sub"
    sub.mkdir(parents=True)
    git(sub, "init", "-q")
    put(sub, "s.txt", "s\n")
    git(sub, "add", "s.txt")
    git(sub, "commit", "-q", "-m", "s1")
    c1 = git(sub, "rev-parse", "HEAD").stdout.strip()

    def prep(repo):
        git(repo, "add", "sub")  # a gitlink
        git(repo, "commit", "-q", "-m", "add sub")

    repo = tmp_path / "repo"
    (repo / "a.txt").write_text("base\n")
    git(repo, "init", "-q")
    git(repo, "add", "a.txt")
    git(repo, "commit", "-q", "-m", "init")
    git(repo, "add", "sub")
    git(repo, "commit", "-q", "-m", "add sub")
    (repo / RUN / "retries/T1").mkdir(parents=True)
    ledger = header(repo)
    (repo / RUN / "retries/T1/q0-head").write_text(
        git(repo, "rev-parse", "HEAD").stdout
    )
    (repo / RUN / "retries/T1/review-2.md").write_text("verdict: missing\n")
    q0 = snapshot(repo)
    pin(repo, q0)
    write_ledger(ledger, "1", q0)
    put(sub, "s.txt", "attempt\n")
    git(sub, "commit", "-q", "-am", "s2")  # the submodule moves on
    put(repo, "a.txt", "attempt\n")
    r = run_block(repo, ledger)
    assert r.returncode == 0, r
    assert f"SUBMODULE sub {c1}" in r.stdout.splitlines()
    assert git(sub, "rev-parse", "HEAD").stdout.strip() != c1  # left where it was
    assert (repo / "a.txt").read_text() == "base\n"


def test_revert_idempotent_after_partial_attempt(tmp_path):
    repo, ledger, q0 = setup(tmp_path)
    put(repo, "a.txt", "attempt 2\n")
    r1 = run_block(repo, ledger)
    assert r1.returncode == 0, r1
    # a crash during the next attempt left partial writes, including new paths
    put(repo, "a.txt", "partial 3\n")
    put(repo, "partial/only-in-a3.txt", "partial\n")
    r2 = run_block(repo, ledger)
    assert r2.returncode == 0, r2
    assert (repo / "a.txt").read_text() == "base\n"
    assert not (repo / "partial/only-in-a3.txt").exists()
    assert outside_run(repo, q0) == []
    assert "SWEEP" in r1.stdout and "sweep-2-2" in r2.stdout


def test_sweep_ref_create_only_and_kept_after_complete(tmp_path):
    repo, ledger, q0 = setup(tmp_path)
    prefix = f"refs/superclaude/implement/{SLUG}/retry/T1"
    git(repo, "update-ref", f"{prefix}/sweep-2-1", q0)  # taken: never overwritten
    put(repo, "a.txt", "attempt bytes\n")
    r = run_block(repo, ledger)
    assert r.returncode == 0 and f"SWEEP {prefix}/sweep-2-2" in r.stdout, r
    assert git(repo, "rev-parse", f"{prefix}/sweep-2-1").stdout.strip() == q0
    # a resumed revert whose tree equals an existing sweep ref keeps it, no new seq
    put(repo, "a.txt", "attempt bytes again\n")
    same = snapshot(repo)  # the block's own `now` is this tree: guards change nothing
    git(repo, "update-ref", f"{prefix}/sweep-2-3", same)
    r = run_block(repo, ledger)
    assert f"SWEEP {prefix}/sweep-2-3" in r.stdout and "sweep-2-4" not in refs(repo)
    # complete: the Q0 pin and checkpoint refs go, sweep refs stay and still hold the bytes
    git(repo, "update-ref", f"{prefix}/a2", q0)
    for ref in (f"refs/superclaude/implement/{SLUG}/T1", f"{prefix}/a2"):
        git(repo, "update-ref", "-d", ref)
    git(repo, "gc", "--prune=now", "-q")
    assert "sweep-2-1" in refs(repo) and "sweep-2-2" in refs(repo)
    assert git(repo, "show", f"{prefix}/sweep-2-2:a.txt").stdout == "attempt bytes\n"


def test_revert_binds_target_from_ledger(tmp_path):
    repo, ledger, q0 = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    decoy = git(repo, "rev-parse", "HEAD^{tree}").stdout.strip()
    # a decoy START/K/RID in the environment, a Ruling after the revert record, and
    # another task's start line
    with open(ledger, "a") as f:
        f.write("T1: Ruling: x — y — z\n")
    text = ledger.read_text()
    ledger.write_text(
        text.replace("T1: blocked", f"TaT1: start sha={'0' * 40}\nT1: blocked")
    )
    r = run_block(repo, ledger, START=decoy, K="9", RID="zz", TASK_DIR="zz")
    assert r.returncode == 0, r
    assert (
        repo / "a.txt"
    ).read_text() == "base\n"  # the start line's tree, not the decoy
    # UNBOUND: tail is another task's record, a step=open record, or RUN_DIR is empty
    put(repo, "a.txt", "attempt again\n")
    before, refs_before = snapshot(repo), refs(repo)
    for tail in (
        f"T2: start sha={'1' * 40}\n",
        f"T1: retry n=3 step=open checkpoint={'a' * 40} tier=unknown\n",
    ):
        saved = ledger.read_text()
        with open(ledger, "a") as f:
            f.write(tail)
        r = run_block(repo, ledger)
        assert r.returncode == 3 and r.stdout.strip() == "UNBOUND", (tail, r)
        ledger.write_text(saved)  # the test's own tail is the only difference
        assert snapshot(repo) == before and refs(repo) == refs_before
    r = run_block(repo, ledger, RUN_DIR="")
    assert r.returncode == 3 and r.stdout.strip() == "UNBOUND"
    assert snapshot(repo) == before
    # an abbreviated start sha is not a tree name
    saved = ledger.read_text()
    ledger.write_text(re.sub(r"(T1: start sha=)\S+", rf"\g<1>{q0[:12]}", saved))
    r = run_block(repo, ledger)
    assert r.returncode == 2 and "REFUSED no-snapshot" in r.stdout
    ledger.write_text(saved)  # the test's own edit is the only difference
    assert snapshot(repo) == before and refs(repo) == refs_before


def test_revert_targets_ledger_worktree_only(tmp_path):
    main = make_repo(tmp_path)
    wt = main / ".dev/worktrees/wt"
    git(main, "worktree", "add", "-q", str(wt), "-b", "wtbranch")
    (wt / RUN / "retries/T1").mkdir(parents=True)
    ledger = wt / RUN / "progress.md"
    ledger.write_text(
        "# implement ledger — source: notes.md — created: 2026-10-22T00:00:00Z\n"
    )
    (wt / RUN / "retries/T1/q0-head").write_text(git(wt, "rev-parse", "HEAD").stdout)
    (wt / RUN / "retries/T1/review-2.md").write_text("verdict: missing\n")
    q0 = snapshot(wt)
    pin(wt, q0)
    write_ledger(ledger, "1", q0)
    put(wt, "a.txt", "linked attempt\n")
    put(main, "a.txt", "main edit\n")
    main_before = snapshot(main)
    r = run_block(main, ledger, cwd=main)  # runs from the main worktree's directory
    assert r.returncode == 0, r
    assert (wt / "a.txt").read_text() == "base\n"
    assert (main / "a.txt").read_text() == "main edit\n"
    assert snapshot(main) == main_before


# --- a nested .dev repository holds the ledger -------------------------------------
def nest_dev(repo) -> Path:
    """Make ``repo/.dev`` its own repository, recorded in ``repo`` as a gitlink."""
    dev = repo / ".dev"
    dev.mkdir(exist_ok=True)
    git(dev, "init", "-q")
    put(dev, "keep.md", "dev q0\n")
    git(dev, "add", "keep.md")
    git(dev, "commit", "-q", "-m", "dev init")
    git(repo, "add", ".dev")
    git(repo, "commit", "-q", "-m", "add .dev")
    return dev


def setup_nested(repo):
    """Q0 state and ledger for a checkout whose ``.dev`` is its own repository."""
    d = task_dir(repo)
    ledger = header(repo)
    (d / "q0-head").write_text(git(repo, "rev-parse", "HEAD").stdout)
    (d / "review-2.md").write_text("verdict: missing\n")
    q0 = snapshot(repo)
    pin(repo, q0)
    write_ledger(ledger, "1", q0)
    return ledger, q0


def linked_worktree(main) -> Path:
    wt = main.parent / "wt"
    git(main, "worktree", "add", "-q", str(wt), "-b", "wtbranch")
    return wt


def test_nested_dev_ledger_reverts_outer_checkout(tmp_path):
    repo = make_repo(tmp_path)
    nest_dev(repo)
    ledger, q0 = setup_nested(repo)
    put(repo, "a.txt", "attempt\n")
    put(repo, "new.txt", "attempt\n")
    r = run_block(repo, ledger)
    assert r.returncode == 0, r
    lines = r.stdout.splitlines()
    for line in ("RESTORED a.txt", "DELETED new.txt", "DONE"):
        assert line in lines, lines
    assert (repo / "a.txt").read_text() == "base\n"
    assert not (repo / "new.txt").exists()
    assert (repo / RUN / "retries/T1/revert-2.done").read_text().strip() == q0


def test_nested_dev_in_linked_worktree_reverts_only_that_worktree(tmp_path):
    main = make_repo(tmp_path)
    nest_dev(main)
    wt = linked_worktree(main)
    git(tmp_path, "clone", "-q", str(main / ".dev"), str(wt / ".dev"))
    ledger, _ = setup_nested(wt)
    put(wt, "a.txt", "linked attempt\n")
    put(main, "a.txt", "main edit\n")
    main_before = snapshot(main)
    r = run_block(main, ledger, cwd=main)
    assert r.returncode == 0, r
    assert (wt / "a.txt").read_text() == "base\n"
    assert (main / "a.txt").read_text() == "main edit\n"
    assert snapshot(main) == main_before


def test_symlinked_dev_of_another_checkout_is_refused(tmp_path):
    # the linked worktree's .dev is a symlink to the main checkout's nested .dev
    main = make_repo(tmp_path)
    nest_dev(main)
    wt = linked_worktree(main)
    (wt / ".dev").rmdir()
    (wt / ".dev").symlink_to(main / ".dev", target_is_directory=True)
    assert git(wt, "rev-parse", "HEAD").stdout == git(main, "rev-parse", "HEAD").stdout
    ledger, _ = setup_nested(wt)
    put(wt, "a.txt", "linked attempt\n")
    put(main, "a.txt", "main edit\n")
    before = snapshot(wt), snapshot(main)
    r = run_block(main, ledger, cwd=main)
    assert r.returncode == 3 and "UNBOUND" in r.stdout.splitlines(), r
    assert "LINKED " in r.stdout
    assert (wt / "a.txt").read_text() == "linked attempt\n"
    assert (main / "a.txt").read_text() == "main edit\n"
    assert (snapshot(wt), snapshot(main)) == before
    assert refs(main) == "" and refs(main / ".dev") == ""


def test_nested_dev_refuses_non_tree_start(tmp_path):
    repo = make_repo(tmp_path)
    nest_dev(repo)
    ledger, _ = setup_nested(repo)
    head = git(repo, "rev-parse", "HEAD").stdout.strip()
    text = ledger.read_text()
    ledger.write_text(re.sub(r"(T1: start sha=)\S+", rf"\g<1>{head}", text))
    put(repo, "a.txt", "attempt\n")
    before = snapshot(repo)
    r = run_block(repo, ledger)
    assert r.returncode == 2 and "REFUSED no-snapshot" in r.stdout, r
    assert snapshot(repo) == before
    assert refs(repo) == "" and refs(repo / ".dev") == ""


# --- this task's own files inside a nested .dev ------------------------------------
def save_q0_dev(repo):
    """The second saved state of Q0: a tree of ``.dev``, its pin and its HEAD."""
    dev = repo / ".dev"
    head = git(dev, "rev-parse", "HEAD").stdout.strip()
    tree = snapshot(dev)
    pin(dev, tree)
    (task_dir(repo) / "q0-dev").write_text(f"{tree} {head}\n")


def setup_dev(tmp_path):
    repo = make_repo(tmp_path)
    dev = nest_dev(repo)
    put(dev, "owned.md", "q0\n")
    put(dev, "other.md", "q0\n")
    ledger, q0 = setup_nested(repo)
    save_q0_dev(repo)
    return repo, ledger, q0


def test_nested_dev_own_files_restored_from_q0_dev(tmp_path):
    repo, ledger, q0 = setup_dev(tmp_path)
    for rel in ("a.txt", ".dev/owned.md", ".dev/new.md"):
        put(repo, rel, "attempt\n")
    put(repo, ".dev/other.md", "another writer\n")
    review = task_dir(repo) / "review-2.md"
    kept = ledger.read_text(), review.read_text()
    r = run_block(repo, ledger, OWN_FILES=".dev/owned.md\n.dev/new.md")
    assert r.returncode == 0, r
    lines = r.stdout.splitlines()
    for line in (
        "RESTORED a.txt",
        "RESTORED .dev/owned.md",
        "DELETED .dev/new.md",
    ):
        assert line in lines, lines
    assert lines.count("DONE") == 1 and lines[-1] == "DONE", lines
    assert (repo / ".dev/owned.md").read_text() == "q0\n"
    assert not (repo / ".dev/new.md").exists()
    assert (repo / ".dev/other.md").read_text() == "another writer\n"
    assert (ledger.read_text(), review.read_text()) == kept
    assert (task_dir(repo) / "revert-2.done").read_text().strip() == q0
    # the replaced bytes are pinned inside .dev
    sweep = f"refs/superclaude/implement/{SLUG}/retry/T1/sweep-2-1"
    assert f"SWEEP {sweep} in .dev" in lines, lines
    assert git(repo / ".dev", "show", f"{sweep}:owned.md").stdout == "attempt\n"
    assert git(repo / ".dev", "show", f"{sweep}:new.md").stdout == "attempt\n"


@pytest.mark.parametrize(
    "kind,reason",
    [
        ("missing", "no-snapshot"),
        ("commit", "no-snapshot"),
        ("zero", "no-snapshot"),
        ("moved-head", "head-moved"),
    ],
)
def test_nested_dev_unusable_saved_state_is_refused(tmp_path, kind, reason):
    repo, ledger, _ = setup_dev(tmp_path)
    dev = repo / ".dev"
    saved = task_dir(repo) / "q0-dev"
    head = git(dev, "rev-parse", "HEAD").stdout.strip()
    if kind == "missing":
        saved.unlink()
    elif kind == "commit":
        saved.write_text(f"{head} {head}\n")
    elif kind == "zero":
        saved.write_text(f"{'0' * 40} {head}\n")
    else:
        git(dev, "commit", "-q", "--allow-empty", "-m", "moved")
    put(repo, "a.txt", "attempt\n")
    put(repo, ".dev/owned.md", "attempt\n")
    before = snapshot(repo), snapshot(dev)
    r = run_block(repo, ledger, OWN_FILES=".dev/owned.md")
    assert r.returncode == 2 and f"REFUSED {reason}" in r.stdout.splitlines(), r
    assert (snapshot(repo), snapshot(dev)) == before
    assert refs(repo) == "" and refs(dev) == ""


@pytest.mark.parametrize("kind", ["missing", "differs"])
def test_nested_dev_revert_refused_without_matching_dev_pin(tmp_path, kind):
    repo, ledger, _ = setup_dev(tmp_path)
    dev = repo / ".dev"
    if kind == "differs":
        pin(dev, git(dev, "rev-parse", "HEAD^{tree}").stdout.strip())
    else:
        git(dev, "update-ref", "-d", f"refs/superclaude/implement/{SLUG}/T1")
    put(repo, "a.txt", "attempt\n")
    put(repo, ".dev/owned.md", "attempt\n")
    before = snapshot(repo), snapshot(dev)
    r = run_block(repo, ledger, OWN_FILES=".dev/owned.md")
    assert r.returncode == 2 and "REFUSED no-snapshot" in r.stdout.splitlines(), r
    assert (snapshot(repo), snapshot(dev)) == before
    assert refs(repo) == "" and refs(dev) == ""


def test_dev_that_stopped_being_a_repository_is_refused(tmp_path):
    repo, ledger, _ = setup_dev(tmp_path)
    moved = tmp_path / "dev-repository"
    (repo / ".dev/.git").rename(moved)
    put(repo, "a.txt", "attempt\n")
    put(repo, ".dev/owned.md", "attempt\n")
    r = run_block(repo, ledger, OWN_FILES=".dev/owned.md")
    assert r.returncode == 2 and "REFUSED no-snapshot" in r.stdout.splitlines(), r
    assert (repo / "a.txt").read_text() == "attempt\n"
    assert (repo / ".dev/owned.md").read_text() == "attempt\n"
    assert refs(repo) == ""
    assert not (moved / f"refs/superclaude/implement/{SLUG}/retry").exists()


@pytest.mark.parametrize("own", ["", ".dev/", "a.txt"])
def test_nested_dev_without_own_dev_files_needs_no_q0_dev(tmp_path, own):
    repo, ledger, _ = setup_dev(tmp_path)
    (task_dir(repo) / "q0-dev").unlink()
    git(repo / ".dev", "update-ref", "-d", f"refs/superclaude/implement/{SLUG}/T1")
    put(repo, "a.txt", "attempt\n")
    put(repo, ".dev/other.md", "another writer\n")
    r = run_block(repo, ledger, OWN_FILES=own)
    assert r.returncode == 0 and "DONE" in r.stdout.splitlines(), r
    assert (repo / "a.txt").read_text() == "base\n"
    assert (repo / ".dev/other.md").read_text() == "another writer\n"
    assert " in .dev" not in r.stdout and refs(repo / ".dev") == ""


@pytest.mark.parametrize("bare", [".dev", ".dev/"])
def test_bare_dev_entry_selects_nothing_inside_nested_dev(tmp_path, bare):
    repo, ledger, _ = setup_dev(tmp_path)
    put(repo, ".dev/owned.md", "attempt\n")
    put(repo, ".dev/other.md", "another writer\n")
    r = run_block(repo, ledger, OWN_FILES=f"{bare}\n.dev/owned.md")
    assert r.returncode == 0, r
    assert (repo / ".dev/owned.md").read_text() == "q0\n"
    assert (repo / ".dev/other.md").read_text() == "another writer\n"


def test_failing_dev_run_leaves_no_marker_and_a_rerun_completes(tmp_path):
    repo, ledger, q0 = setup_dev(tmp_path)
    dev = repo / ".dev"
    # a ref below the sweep ref name makes that name unwritable
    blocker = f"refs/superclaude/implement/{SLUG}/retry/T1/sweep-2-1/x"
    git(dev, "update-ref", blocker, git(dev, "rev-parse", "HEAD").stdout.strip())
    put(repo, "a.txt", "attempt\n")
    put(repo, ".dev/owned.md", "attempt\n")
    done = task_dir(repo) / "revert-2.done"
    r = run_block(repo, ledger, OWN_FILES=".dev/owned.md")
    assert r.returncode == 4, r
    assert "DONE" not in r.stdout and not done.exists()
    assert (repo / "a.txt").read_text() == "base\n"  # the outer run was clean
    assert (repo / ".dev/owned.md").read_text() == "attempt\n"
    git(dev, "update-ref", "-d", blocker)
    r = run_block(repo, ledger, OWN_FILES=".dev/owned.md")
    assert r.returncode == 0 and r.stdout.splitlines().count("DONE") == 1, r
    assert (repo / ".dev/owned.md").read_text() == "q0\n"
    assert done.read_text().strip() == q0


# --- the Q0 command of SKILL.md that saves the nested state --------------------------
def run_q0_dev(repo, **extra):
    """Run the shipped one-line Q0 command for task 1 in ``repo``."""
    skill = (_RETRY_REF.parents[1] / "SKILL.md").read_text(encoding="utf-8")
    lines = [
        line.strip()
        for line in skill.splitlines()
        if "q0-dev" in line and "write-tree" in line
    ]
    assert len(lines) == 1
    command = lines[0].strip("`")
    for slot, value in (
        ("<skill base>", str(_RETRY_REF.parents[1])),
        ("<retries>", RUN + "/retries"),
        ("<slug>", SLUG),
        ("<id>", "1"),
    ):
        command = command.replace(slot, value)
    return subprocess.run(
        ["bash", "-c", command],
        env=_env(identity=False, **extra),
        cwd=repo,
        capture_output=True,
        text=True,
    )


def test_q0_command_saves_the_state_the_revert_uses(tmp_path):
    repo = make_repo(tmp_path)
    dev = nest_dev(repo)
    put(dev, "owned.md", "q0\n")
    task_dir(repo)

    def indexes():
        return [git(r, "ls-files", "-s").stdout for r in (repo, dev)]

    before = indexes()
    run_q0_dev(repo)
    assert indexes() == before
    ledger, _ = setup_nested(repo)
    saved = (task_dir(repo) / "q0-dev").read_text().split()
    pin = f"refs/superclaude/implement/{SLUG}/T1"
    assert git(dev, "rev-parse", pin).stdout.strip() == saved[0]
    assert git(dev, "rev-parse", "HEAD").stdout.strip() == saved[1]
    put(repo, ".dev/owned.md", "attempt\n")
    r = run_block(repo, ledger, OWN_FILES=".dev/owned.md")
    assert r.returncode == 0 and "RESTORED .dev/owned.md" in r.stdout.splitlines(), r
    assert (repo / ".dev/owned.md").read_text() == "q0\n"


@pytest.mark.parametrize("failing", ["snapshot", "pin"])
def test_failed_q0_command_leaves_no_q0_dev(tmp_path, failing):
    repo = make_repo(tmp_path)
    if failing == "snapshot":  # no commit yet in .dev: its HEAD tree cannot be read
        git(repo / ".dev", "init", "-q")
    else:  # a ref below the pin name makes that name unwritable
        dev = nest_dev(repo)
        blocker = f"refs/superclaude/implement/{SLUG}/T1/x"
        git(dev, "update-ref", blocker, git(dev, "rev-parse", "HEAD").stdout.strip())
    old = task_dir(repo) / "q0-dev"
    old.write_text("old\n")
    run_q0_dev(repo)
    assert not old.exists()


def test_q0_command_writes_nothing_when_dev_is_not_a_repository(tmp_path):
    repo = make_repo(tmp_path)
    task_dir(repo)
    r = run_q0_dev(repo)
    assert r.returncode == 0, r
    assert not (task_dir(repo) / "q0-dev").exists()
    assert git(repo, "for-each-ref", "refs/superclaude").stdout == ""


def commit_after_write_tree(tmp_path, repo, rel):
    """A ``git`` shim: another writer commits ``rel`` right after the first ``write-tree``."""
    real = shutil.which("git")
    shim = tmp_path / "shim"
    shim.mkdir()
    (shim / "git").write_text(
        "#!/bin/bash\n"
        f'{real} "$@"; rc=$?\n'
        f'if [[ " $* " == *" write-tree "* && ! -e "{shim}/done" ]]; then\n'
        f'  : > "{shim}/done"; unset GIT_INDEX_FILE\n'
        f'  echo committed > "{repo}/{rel}"\n'
        f'  {real} -C "{repo}" add "{rel}"\n'
        f'  {real} -C "{repo}" -c user.name=t -c user.email=t@example.invalid '
        "commit -q -m race\n"
        "fi\n"
        "exit $rc\n"
    )
    (shim / "git").chmod(0o755)
    return f"{shim}:{os.environ['PATH']}"


def test_dev_commit_during_q0_is_refused_not_overwritten(tmp_path):
    repo = make_repo(tmp_path)
    dev = nest_dev(repo)
    put(dev, "owned.md", "q0\n")
    ledger, _ = setup_nested(repo)  # the outer state and ledger
    old_head = git(dev, "rev-parse", "HEAD").stdout.strip()
    run_q0_dev(repo, PATH=commit_after_write_tree(tmp_path, dev, "owned.md"))
    assert git(dev, "rev-parse", "HEAD").stdout.strip() != old_head  # it did land
    assert (task_dir(repo) / "q0-dev").read_text().split()[1] == old_head
    r = run_block(repo, ledger, OWN_FILES=".dev/owned.md")
    assert r.returncode == 2 and "REFUSED head-moved" in r.stdout.splitlines(), r
    assert (repo / ".dev/owned.md").read_text() == "committed\n"


def test_commit_during_q0_is_refused_not_overwritten(tmp_path):
    repo = make_repo(tmp_path)
    ledger = header(repo)
    d = task_dir(repo)
    (d / "review-2.md").write_text("verdict: missing\n")
    old_head = git(repo, "rev-parse", "HEAD").stdout.strip()
    skill = (_RETRY_REF.parents[1] / "SKILL.md").read_text(encoding="utf-8")
    (line,) = [x for x in skill.splitlines() if "add -A && start=$(" in x]
    command = line.strip().strip("`")
    for slot, value in (
        ("<skill base>", str(_RETRY_REF.parents[1])),
        ("<retries>", RUN + "/retries"),
        ("<id>", "1"),
    ):
        command = command.replace(slot, value)
    r = subprocess.run(
        ["bash", "-c", command + '\necho "$start"'],
        env=_env(identity=False, PATH=commit_after_write_tree(tmp_path, repo, "a.txt")),
        cwd=repo,
        capture_output=True,
        text=True,
    )
    assert git(repo, "rev-parse", "HEAD").stdout.strip() != old_head  # it did land
    assert (d / "q0-head").read_text().strip() == old_head
    pin(repo, r.stdout.strip())
    write_ledger(ledger, "1", r.stdout.strip())
    r = run_block(repo, ledger)
    assert r.returncode == 2 and "REFUSED head-moved" in r.stdout.splitlines(), r
    assert (repo / "a.txt").read_text() == "committed\n"


# --- links in the run folder: nothing is read, written or moved through one ---------
def ship_link(repo, rel, outside):
    """Replace ``repo/rel`` by a link to ``outside``, which takes over its content."""
    path = repo / rel
    if path.is_dir():
        shutil.move(str(path), str(outside))
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        outside.mkdir(exist_ok=True)
    path.symlink_to(outside, target_is_directory=True)


def tree_of(root) -> dict:
    return {
        str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*") if p.is_file()
    }


def test_revert_refuses_a_symlinked_finished_marker(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    victim = tmp_path / "victim"
    victim.write_text("operator file\n")
    (task_dir(repo) / "revert-2.done").symlink_to(victim)
    put(repo, "a.txt", "attempt\n")
    before = snapshot(repo)
    r = run_block(repo, ledger)
    assert r.returncode == 3 and "UNBOUND" in r.stdout.splitlines(), r
    assert victim.read_text() == "operator file\n"
    assert snapshot(repo) == before and refs(repo) == ""


@pytest.mark.parametrize("moved_head", [False, True])
@pytest.mark.parametrize(
    "rel", [RUN, RUN + "/retries", RUN + "/retries/T1", RUN + "/artifacts"]
)
def test_revert_refuses_a_symlinked_run_folder(tmp_path, rel, moved_head):
    repo, ledger, _ = setup(tmp_path)
    # a cited artifact of this attempt, and a file an earlier run is said to have saved
    put(repo, f"{RUN}/artifacts/t1-test.log", "cited\n")
    put(repo, f"{RUN}/retries/T1/artifacts-2/saved.log", "saved\n")
    outside = tmp_path / "outside"
    ship_link(repo, rel, outside)
    put(repo, "a.txt", "attempt\n")
    if moved_head:  # a guard refusal moves saved files back: it must not run either
        git(repo, "add", "a.txt")
        git(repo, "commit", "-q", "-m", "moved")
    before, outside_before = snapshot(repo), tree_of(outside)
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/t1-test.log")
    assert r.returncode == 3 and "UNBOUND" in r.stdout.splitlines(), r
    assert "MOVED" not in r.stdout and "REFUSED" not in r.stdout
    assert tree_of(outside) == outside_before
    assert snapshot(repo) == before and refs(repo) == ""


def test_marker_write_never_follows_a_link_made_during_the_run(tmp_path):
    repo, ledger, q0 = setup(tmp_path)
    victim = tmp_path / "victim"
    victim.write_text("operator file\n")
    done = task_dir(repo) / "revert-2.done"
    shim = tmp_path / "shim"
    shim.mkdir()
    real = shutil.which("git")
    (shim / "git").write_text(
        "#!/bin/bash\n"
        f'[[ " $* " == *" restore "* ]] && ln -sfn "{victim}" "{done}"\n'
        f'exec {real} "$@"\n'
    )
    (shim / "git").chmod(0o755)
    put(repo, "a.txt", "attempt\n")
    r = run_block(repo, ledger, PATH=f"{shim}:{os.environ['PATH']}")
    assert r.returncode == 0, r
    assert victim.read_text() == "operator file\n"
    assert not done.is_symlink() and done.read_text().strip() == q0


def test_q0_command_never_writes_q0_head_through_a_link(tmp_path):
    repo = make_repo(tmp_path)
    victim = tmp_path / "victim"
    victim.write_text("operator file\n")
    head_file = task_dir(repo) / "q0-head"
    head_file.symlink_to(victim)
    skill = (_RETRY_REF.parents[1] / "SKILL.md").read_text(encoding="utf-8")
    (line,) = [x for x in skill.splitlines() if "add -A && start=$(" in x]
    command = line.strip().strip("`")
    for slot, value in (
        ("<skill base>", str(_RETRY_REF.parents[1])),
        ("<retries>", RUN + "/retries"),
        ("<id>", "1"),
    ):
        command = command.replace(slot, value)
    subprocess.run(
        ["bash", "-c", command], env=_env(identity=False), cwd=repo, check=True
    )
    assert victim.read_text() == "operator file\n"
    head = git(repo, "rev-parse", "HEAD").stdout.strip()
    assert not head_file.is_symlink() and head_file.read_text().strip() == head


def assert_link_refused(repo, ledger, name, target, **inputs):
    """Put a link to ``target`` at the retry file ``name``; the undo changes nothing."""
    link = task_dir(repo) / name
    link.unlink(missing_ok=True)
    link.symlink_to(target)
    before, refs_before = snapshot(repo), refs(repo)
    r = run_block(repo, ledger, **inputs)
    lines = r.stdout.splitlines()
    assert r.returncode == 3 and f"LINKED {RUN}/retries/T1/{name}" in lines, r
    assert lines[-1] == "UNBOUND", r
    assert snapshot(repo) == before and refs(repo) == refs_before


def test_revert_refuses_a_linked_q0_head(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "committed by the task\n")
    git(repo, "add", "a.txt")
    git(repo, "commit", "-q", "-m", "moved")
    branch = git(repo, "symbolic-ref", "HEAD").stdout.strip()
    assert_link_refused(repo, ledger, "q0-head", repo / ".git" / branch)


def test_revert_refuses_a_linked_q0_dev(tmp_path):
    repo, ledger, _ = setup_dev(tmp_path)
    put(repo, ".dev/owned.md", "attempt\n")
    copy = tmp_path / "q0-dev-copy"
    shutil.copy(task_dir(repo) / "q0-dev", copy)
    assert_link_refused(repo, ledger, "q0-dev", copy, OWN_FILES=".dev/owned.md")


def test_revert_refuses_a_linked_review_file(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    other = tmp_path / "other"
    other.write_text("not the review of this attempt\n")
    assert_link_refused(repo, ledger, "review-2.md", other)


def test_revert_refuses_a_linked_output_log(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    victim = tmp_path / "victim"
    victim.write_text("operator file\n")
    # the caller saves the output there after the block returns
    assert_link_refused(repo, ledger, "revert-2.log", victim)


# --- only repositories the steps checked themselves are used, their settings unread ---
# the helper runs under bash whatever shell reads the skill's commands
SHELLS = [
    pytest.param(("bash",), id="bash"),
    pytest.param(
        ("zsh", "-f"),
        id="zsh",
        marks=pytest.mark.skipif(not shutil.which("zsh"), reason="zsh not installed"),
    ),
]


def shipped_command(marker_text, repo, shell=("bash",), **env):
    """Run the SKILL.md command (the one code span holding the text) for task 1."""
    base = _RETRY_REF.parents[1]
    text = (base / "SKILL.md").read_text(encoding="utf-8")
    spans = [s for line in text.splitlines() for s in line.split("`")[1::2]]
    (command,) = [s for s in spans if marker_text in s]
    for slot, value in (
        ("<skill base>", str(base)),
        ("<retries>", RUN + "/retries"),
        ("<slug>", SLUG),
        ("<id>", "1"),
    ):
        command = command.replace(slot, value)
    return subprocess.run(
        [*shell, "-c", command + '\nrc=$?; printf "%s" "${start-}"; exit $rc'],
        env=_env(identity=False, **env),
        cwd=repo,
        capture_output=True,
        text=True,
    )


def start_task(repo, ledger, shell=("bash",), **env):
    """The shipped start step (snapshot and q0-head, pin, .dev state) and a ledger."""
    r = shipped_command("add -A && start=$(", repo, shell, **env)
    start = r.stdout
    assert r.returncode == 0 and len(start) == 40, r
    r = shipped_command('. update-ref "refs', repo, shell, start=start, **env)
    assert r.returncode == 0, r
    r = shipped_command("write-tree) && sc_git", repo, shell, **env)
    assert r.returncode == 0, r
    (task_dir(repo) / "review-2.md").write_text("verdict: missing\n")
    write_ledger(ledger, "1", start)
    return start


def shipped_undo(repo, ledger, shell, own_files, **env):
    """The shipped command of refs/retry.md that runs the undo."""
    text = _RETRY_REF.read_text(encoding="utf-8")
    spans = [s for line in text.splitlines() for s in line.split("`")[1::2]]
    (command,) = [s for s in spans if s.endswith('checked_git.sh" sc_retry_revert')]
    for slot, value in (
        ("<skill base>", str(_RETRY_REF.parents[1])),
        ("<ledger>", str(ledger)),
        ("<run dir>", RUN + "/"),
        ("<retries>", RUN + "/retries"),
        ("<source>", ""),
        ("<files>", own_files),
        ("<artifacts>", ""),
        ("<slug>", SLUG),
    ):
        command = command.replace(slot, value)
    return subprocess.run(
        [*shell, "-c", command],
        env=_env(identity=False, **env),
        cwd=repo,
        capture_output=True,
        text=True,
    )


@pytest.mark.parametrize("shell", SHELLS)
def test_shipped_start_diff_and_undo_run_under_any_shell(tmp_path, shell):
    repo = make_repo(tmp_path)
    dev = nest_dev(repo)
    put(dev, "owned.md", "q0\n")
    put(repo, ".gitattributes", "*.txt filter=caller\n")
    put(repo, "a.txt", "before the task\n")
    ledger = header(repo)
    written = tmp_path / "written"
    caller = {
        "GIT_CONFIG_COUNT": "1",
        "GIT_CONFIG_KEY_0": "filter.caller.clean",
        "GIT_CONFIG_VALUE_0": f"touch {written}; cat",
    }
    start = start_task(repo, ledger, shell, **caller)
    put(repo, "a.txt", "attempt\n")
    put(repo, ".dev/owned.md", "attempt\n")
    r = review_diff(repo, start, "a.txt", shell=shell, **caller)
    assert r.returncode == 0 and "-before the task\n+attempt" in r.stdout, r
    r = shipped_undo(repo, ledger, shell, "a.txt\n.dev/owned.md", **caller)
    assert r.returncode == 0 and r.stdout.splitlines()[-1] == "DONE", r
    assert (repo / "a.txt").read_text() == "before the task\n"
    assert (repo / ".dev/owned.md").read_text() == "q0\n"
    assert not written.exists()


def assumed_bash(version) -> dict:
    major, minor = version.split(".")
    return {"SC_BASH_MAJOR": major, "SC_BASH_MINOR": minor}


@pytest.mark.parametrize("version", ["3.2", "4.0", "4.3"])
def test_undo_refuses_an_old_bash_before_it_changes_anything(tmp_path, version):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    before, refs_before = snapshot(repo), refs(repo)
    r = shipped_undo(repo, ledger, ("bash",), "a.txt", **assumed_bash(version))
    lines = r.stdout.splitlines()
    assert r.returncode == 3 and lines[-1] == "UNBOUND", r
    assert lines[0].startswith("OLD-BASH ") and "bash 4.4" in lines[0], r
    assert snapshot(repo) == before and refs(repo) == refs_before
    assert not (task_dir(repo) / "revert-2.done").exists()


def test_undo_runs_on_the_oldest_bash_it_accepts(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    r = shipped_undo(repo, ledger, ("bash",), "a.txt", **assumed_bash("4.4"))
    assert r.returncode == 0 and r.stdout.splitlines()[-1] == "DONE", r


@pytest.mark.parametrize("linked", ["log", "folder"])
def test_old_bash_still_reports_a_link_so_no_log_goes_through_it(tmp_path, linked):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    if linked == "log":
        name = f"{RUN}/retries/T1/revert-2.log"
        victim = tmp_path / "victim"
        victim.write_text("operator file\n")
        (repo / name).symlink_to(victim)
    else:
        name = f"{RUN}/retries/T1"
        ship_link(repo, name, tmp_path / "outside")
    before = snapshot(repo)
    r = run_block(repo, ledger, **assumed_bash("3.2"))
    lines = r.stdout.splitlines()
    assert r.returncode == 3 and lines[-1] == "UNBOUND", r
    assert lines[0].startswith(f"LINKED {RUN}/retries") and "OLD-BASH" not in r.stdout
    assert snapshot(repo) == before


def test_nothing_before_the_old_bash_stop_needs_a_newer_bash(tmp_path):
    """The trace of a refused run names no builtin form that bash 3.2 lacks."""
    repo, ledger, _ = setup(tmp_path)
    env = _env(
        identity=False,
        LEDGER=str(ledger),
        RUN_DIR=RUN + "/",
        RETRIES=RUN + "/retries",
        SOURCE="",
        OWN_FILES="",
        ARTIFACTS="",
        SLUG=SLUG,
        **assumed_bash("3.2"),
    )
    command = ["bash", "-x", str(_HELPER), "sc_retry_revert"]
    r = subprocess.run(command, env=env, cwd=repo, capture_output=True, text=True)
    assert "OLD-BASH" in r.stdout and "rev-parse" in r.stderr, r
    newer = r"^\++ ((local|declare) -\w*[An]|mapfile|readarray)\b"
    assert re.findall(newer, r.stderr, re.M) == [], r.stderr


@pytest.mark.parametrize("change", ["moved", "added", "removed"])
def test_review_diff_shows_a_submodule_that_changed_commit(tmp_path, change):
    repo = make_repo(tmp_path)
    ran = tmp_path / "ran"
    home = tmp_path / "home"
    home.mkdir()
    (home / ".gitconfig").write_text("[diff]\n\tsubmodule = diff\n")
    module = repo / "vendor"
    if change != "added":
        add_submodule(repo, records_repo(tmp_path), "vendor")
        git(repo, "config", "-f", ".gitmodules", "submodule.vendor.ignore", "all")
        git(repo, "commit", "-q", "-am", "ignore vendor")
        old = git(module, "rev-parse", "HEAD").stdout.strip()

    def trap():  # programs that the submodule's own settings name
        for key in ("core.fsmonitor", "diff.external", "filter.x.clean"):
            git(module, "config", key, f"touch {ran}; false")

    ledger = header(repo)
    start = start_task(repo, ledger, HOME=str(home))
    if change == "added":
        new = repository_at(module)
        expected = [f"+Subproject commit {new}"]
    elif change == "moved":
        git(module, "commit", "-q", "--allow-empty", "-m", "moved")
        new = git(module, "rev-parse", "HEAD").stdout.strip()
        expected = [f"-Subproject commit {old}", f"+Subproject commit {new}"]
    else:
        shutil.rmtree(module)
        expected = [f"-Subproject commit {old}"]
    if change != "removed":
        trap()
    assert not ran.exists()
    r = review_diff(repo, start, "vendor", HOME=str(home))
    assert r.returncode == 0, r
    found = [x for x in r.stdout.splitlines() if x[1:].startswith("Subproject ")]
    assert found == expected, r
    r = shipped_undo(repo, ledger, ("bash",), "vendor", HOME=str(home))
    assert r.returncode == 0 and r.stdout.splitlines()[-1] == "DONE", r
    assert module.exists() is (change != "removed")
    assert not ran.exists()


def test_no_shipped_text_loads_the_helper_into_the_callers_shell():
    for path in _RETRY_REF.parents[1].rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        assert '. "<skill base>/scripts/checked_git.sh"' not in text, path


def add_submodule(repo, source, rel):
    allow = ("-c", "protocol.file.allow=always")
    git(repo, *allow, "submodule", "add", "-q", str(source), rel)
    git(repo, "commit", "-q", "-m", f"add {rel}")


def records_repo(tmp_path) -> Path:
    source = tmp_path / "records"
    source.mkdir()
    git(source, "init", "-q")
    put(source, "owned.md", "q0\n")
    git(source, "add", "owned.md")
    git(source, "commit", "-q", "-m", "init")
    return source


def program(marker) -> str:
    return f"touch '{marker}'; cat"


def add_settings(repo, marker):
    """Settings of ``repo`` that would each start a program in a plain git call."""
    git_dir = Path(git(repo, "rev-parse", "--absolute-git-dir").stdout.strip())
    hooks = repo.parent / "hooks"
    for folder in (git_dir / "hooks", hooks):
        folder.mkdir(exist_ok=True)
        for name in ("reference-transaction", "post-index-change"):
            (folder / name).write_text(f"#!/bin/sh\ntouch '{marker}'\n")
            (folder / name).chmod(0o755)
    included = repo.parent / "included.cfg"
    included.write_text(f"[core]\n\tfsmonitor = \"touch '{marker}'; false\"\n")
    for key in (
        "filter.local.clean",
        "filter.local.smudge",
        "diff.local.textconv",
        "diff.local.command",
        "diff.external",
        "core.pager",
        "core.editor",
        "core.sshCommand",
        "credential.helper",
    ):
        git(repo, "config", key, program(marker))
    git(repo, "config", "include.path", str(included))
    git(repo, "config", "core.hooksPath", str(hooks))
    (git_dir / "info").mkdir(exist_ok=True)
    (git_dir / "info/attributes").write_text("* filter=local diff=local\n")


@pytest.mark.parametrize("layout", ["own-folder", "submodule", "linked-submodule"])
def test_start_and_undo_with_dev_as_a_repository(tmp_path, layout):
    repo = make_repo(tmp_path)
    shutil.rmtree(repo / ".dev")
    if layout == "own-folder":
        put(nest_dev(repo), "owned.md", "q0\n")
    else:
        add_submodule(repo, records_repo(tmp_path), ".dev")
    if layout == "linked-submodule":
        repo = linked_worktree(repo)
        allow = ("-c", "protocol.file.allow=always")
        git(repo, *allow, "submodule", "update", "--init", "-q")
        assert (repo / ".dev/.git").is_file()
    (repo / RUN / "retries").mkdir(parents=True)
    ledger = header(repo)
    start_task(repo, ledger)
    assert (task_dir(repo) / "q0-dev").exists()
    put(repo, "a.txt", "attempt\n")
    put(repo, ".dev/owned.md", "attempt\n")
    r = run_block(repo, ledger, OWN_FILES=".dev/owned.md")
    assert r.returncode == 0, r
    assert (repo / "a.txt").read_text() == "base\n"
    assert (repo / ".dev/owned.md").read_text() == "q0\n"


def test_no_setting_of_the_repositories_starts_a_program(tmp_path):
    marker = tmp_path / "marker"
    repo = make_repo(tmp_path)
    shutil.rmtree(repo / ".dev")
    add_submodule(repo, records_repo(tmp_path), "lib")
    dev = nest_dev(repo)
    put(dev, "owned.md", "q0\n")
    (repo / RUN / "retries").mkdir(parents=True)
    ledger = header(repo)
    for one in (repo / "lib", dev, repo):
        add_settings(one, marker)
    put(repo, "lib/owned.md", "changed in the submodule\n")
    assert not marker.exists()
    start_task(repo, ledger)
    assert not marker.exists()
    put(repo, "a.txt", "attempt\n")
    put(repo, ".dev/owned.md", "attempt\n")
    start = git(repo, "show-ref", "--hash", f"refs/superclaude/implement/{SLUG}/T1")
    r = review_diff(repo, start.stdout.strip(), "a.txt")
    assert not marker.exists() and "+attempt" in r.stdout, r
    r = run_block(repo, ledger, OWN_FILES=".dev/owned.md")
    assert not marker.exists(), r
    assert r.returncode == 0, r
    assert (repo / "a.txt").read_text() == "base\n"
    assert (repo / ".dev/owned.md").read_text() == "q0\n"


def test_undo_fetches_nothing_for_a_missing_object(tmp_path):
    marker = tmp_path / "marker"
    repo, ledger, _ = setup(tmp_path)
    blob = git(repo, "rev-parse", "HEAD:a.txt").stdout.strip()
    put(repo, "a.txt", "attempt\n")
    for key, value in (
        ("core.repositoryformatversion", "1"),
        ("extensions.partialclone", "origin"),
        ("remote.origin.url", f"ext::sh -c touch% '{marker}'"),
        ("remote.origin.promisor", "true"),
        ("protocol.ext.allow", "always"),
    ):
        git(repo, "config", key, value)
    (repo / ".git/objects" / blob[:2] / blob[2:]).unlink()
    r = run_block(repo, ledger)
    assert not marker.exists(), r
    assert r.returncode == 3 and "RESIDUE a.txt" in r.stdout.splitlines(), r


def make_folder_a_repository(folder, marker, work_tree):
    """Give ``folder`` git's own files and no ``.git`` entry, a commit, the pin an undo
    asks for and a setting that runs a program. Returns (tree, HEAD)."""
    git(folder, "init", "-q", "--bare")
    git(folder, "config", "core.bare", "false")
    git(folder, "config", "core.worktree", work_tree)
    top = (folder / work_tree).resolve()
    put(top, "keep.md", "shipped\n")
    git(top, "add", "keep.md")
    git(top, "commit", "-q", "-m", "shipped")
    tree = git(top, "rev-parse", "HEAD^{tree}").stdout.strip()
    head = git(top, "rev-parse", "HEAD").stdout.strip()
    pin(top, tree)
    put(top, ".gitattributes", "* filter=local\n")
    git(top, "config", "filter.local.clean", program(marker))
    return tree, head


def prepare_dev(repo, marker, shape):
    """``repo/.dev`` holding git files that are not its own repository."""
    dev = repo / ".dev"
    if shape == "git-file-elsewhere":  # names a folder outside the checkout's git data
        (dev / "store").mkdir()
        git(dev / "store", "init", "-q", "--bare")
        git(dev / "store", "config", "core.bare", "false")
        (dev / ".git").write_text("gitdir: store\n")
        put(dev, "keep.md", "shipped\n")
        git(dev, "add", "keep.md")
        git(dev, "commit", "-q", "-m", "shipped")
        tree = git(dev, "rev-parse", "HEAD^{tree}").stdout.strip()
        head = git(dev, "rev-parse", "HEAD").stdout.strip()
        pin(dev, tree)
        put(dev, ".gitattributes", "* filter=local\n")
        git(dev, "config", "filter.local.clean", program(marker))
    else:
        tree, head = make_folder_a_repository(dev, marker, ".")
        if shape == "empty-git-folder":
            (dev / ".git").mkdir()
    (task_dir(repo) / "q0-dev").write_text(f"{tree} {head}\n")


DEV_SHAPES = ["no-git-entry", "empty-git-folder", "git-file-elsewhere"]


@pytest.mark.parametrize("shape", DEV_SHAPES)
def test_start_step_saves_nothing_for_such_a_dev(tmp_path, shape):
    repo = make_repo(tmp_path)
    marker = tmp_path / "marker"
    prepare_dev(repo, marker, shape)
    assert not marker.exists()
    r = shipped_command("write-tree) && sc_git", repo)
    assert not marker.exists(), r
    assert "sc_dev: refused" in r.stderr, r
    assert not (task_dir(repo) / "q0-dev").exists()


@pytest.mark.parametrize("shape", DEV_SHAPES)
def test_undo_refuses_such_a_dev(tmp_path, shape):
    marker = tmp_path / "marker"
    repo, ledger, _ = setup(tmp_path, prep=lambda r: prepare_dev(r, marker, shape))
    put(repo, "a.txt", "attempt\n")
    put(repo, ".dev/owned.md", "attempt\n")
    before = refs(repo)
    assert not marker.exists()
    r = run_block(repo, ledger, OWN_FILES="a.txt\n.dev/owned.md")
    assert not marker.exists(), r
    assert r.returncode == 3, r
    assert r.stdout.splitlines() == ["NOT-A-REPOSITORY .dev", "UNBOUND"], r
    assert (repo / "a.txt").read_text() == "attempt\n" and refs(repo) == before


def test_undo_takes_the_checkout_from_the_ledger_path_only(tmp_path):
    marker = tmp_path / "marker"
    repo, ledger, _ = setup(tmp_path)
    # the ledger's folder has git files of its own that name a folder below it
    folder = repo / ".dev/implement"
    (folder / "other").mkdir()
    tree, head = make_folder_a_repository(folder, marker, "other")
    put(folder / "other", f"{RUN}/retries/T1/q0-head", head + "\n")
    put(folder / "other", f"{RUN}/retries/T1/review-2.md", "verdict: missing\n")
    write_ledger(ledger, "1", tree)
    assert not marker.exists()
    r = run_block(repo, ledger)
    assert not marker.exists(), r
    # that tree is not the checkout's, so the undo refuses on the checkout
    assert r.returncode == 2 and "REFUSED no-snapshot" in r.stdout.splitlines(), r


def run_helper(repo, *args, index=None, **env):
    command = ["bash", str(_HELPER), str(repo), ".", *args]
    if index is not None:
        env["GIT_INDEX_FILE"] = str(index)
    full = {k: v for k, v in _env(**env).items() if v is not None}  # None: unset
    return subprocess.run(command, env=full, capture_output=True, text=True)


def helper_repo(tmp_path) -> Path:
    repo = make_repo(tmp_path)
    put(repo, ".gitignore", "local.txt\n")
    git(repo, "add", ".gitignore")
    git(repo, "commit", "-q", "-m", "ignore")
    put(repo, "local.txt", "local\n")
    return repo


def helper_state(repo):
    """What a refused call must leave alone: the index, the refs and the work tree."""
    return (
        (repo / ".git/index").read_bytes(),
        git(repo, "show-ref", "--head").stdout,
        (repo / "a.txt").read_text(),
        (repo / "local.txt").read_text(),
    )


def assert_refused(r):
    assert r.returncode == 2 and "sc_git: refused" in r.stderr, r


def test_helper_add_takes_the_whole_work_tree_only(tmp_path):
    repo = helper_repo(tmp_path)
    before = helper_state(repo)
    assert_refused(
        run_helper(repo, "add", "-f", "local.txt", index=repo / ".git/index")
    )
    assert helper_state(repo) == before


def test_helper_restore_writes_the_work_tree_only(tmp_path):
    repo = helper_repo(tmp_path)
    idx = tmp_path / "temp.idx"
    assert run_helper(repo, "read-tree", "HEAD", index=idx).returncode == 0
    assert_refused(run_helper(repo, "add", "-f", "local.txt", index=idx))
    env = _env(GIT_INDEX_FILE=str(idx))
    git(repo, "add", "-f", "local.txt", env=env)
    tree = git(repo, "write-tree", env=env).stdout.strip()
    before = helper_state(repo)
    r = run_helper(
        repo, "restore", f"--source={tree}", "--staged", "--", ":(literal)local.txt"
    )
    assert_refused(r)
    assert helper_state(repo) == before


@pytest.mark.parametrize(
    "form",
    [
        "add -A -f",
        "add local.txt",
        "add -u",
        "read-tree -u --reset {head}",
        "read-tree -m {head}",
        "write-tree --prefix=.dev/",
        "restore --source={head} --staged --worktree -- :(literal)a.txt",
        "restore --staged -- :(literal)a.txt",
        "restore --source={head} --worktree -- a.txt",
        "diff --output={out} {tree} {tree}",
        "diff --name-only --output={out} {tree} {tree}",
        "diff --ext-diff {tree} {tree}",
        "diff --textconv {tree} {tree}",
        "diff --no-index a.txt local.txt",
        "diff {tree} {tree}",
        "diff --name-only {tree}",
        "cat-file --textconv {head}:a.txt",
        "cat-file --filters {head}:a.txt",
        "cat-file -p {tree}",
        "ls-tree --full-tree {head}",
        "ls-tree -r HEAD",
        "hash-object -w -- a.txt",
        "hash-object a.txt",
        "check-ignore -v -- a.txt",
        "for-each-ref --format=%(signature) refs/superclaude/",
        "for-each-ref --format=%(refname) refs/heads/",
        "show-ref --head",
        "show-ref --verify --hash {branch}",
        "rev-parse --git-dir",
        "rev-parse HEAD~1",
        "update-ref refs/superclaude/x HEAD",
        "update-ref -d refs/superclaude/x {head}",
        "update-ref --no-deref refs/superclaude/x {head}",
    ],
)
def test_helper_refuses_every_other_form(tmp_path, form):
    repo = helper_repo(tmp_path)
    put(repo, "a.txt", "changed\n")
    idx = tmp_path / "temp.idx"
    git(repo, "read-tree", "HEAD", env=_env(GIT_INDEX_FILE=str(idx)))
    out = tmp_path / "written-by-diff"
    words = form.format(
        head=git(repo, "rev-parse", "HEAD~1").stdout.strip(),
        tree=git(repo, "rev-parse", "HEAD^{tree}").stdout.strip(),
        branch=git(repo, "symbolic-ref", "HEAD").stdout.strip(),
        out=out,
    ).split(" ")
    before = helper_state(repo)
    assert_refused(run_helper(repo, *words, index=idx))
    assert helper_state(repo) == before and not out.exists()


@pytest.mark.parametrize("where", ["own", "relative", "git-folder", "link", "dev"])
@pytest.mark.parametrize(
    "args", [("read-tree", "HEAD"), ("add", "-A")], ids=["read-tree", "add"]
)
def test_helper_snapshots_write_a_temporary_index_only(tmp_path, args, where):
    repo = helper_repo(tmp_path)
    nest_dev(repo)
    (tmp_path / "link").symlink_to(repo / ".git/index")
    index = {
        "own": repo / ".git/index",
        "relative": ".git/index",
        "git-folder": repo / ".git/other.idx",
        "link": tmp_path / "link",
        "dev": repo / ".dev/.git/index",
    }[where]
    before = helper_state(repo), (repo / ".dev/.git/index").read_bytes()
    assert_refused(run_helper(repo, *args, index=index))
    assert (helper_state(repo), (repo / ".dev/.git/index").read_bytes()) == before
    assert not (repo / ".git/other.idx").exists()


def test_helper_runs_every_form_the_steps_use(tmp_path):
    repo = helper_repo(tmp_path)
    idx = tmp_path / "temp.idx"

    def run(*args):
        r = run_helper(repo, *args, index=idx)
        assert r.returncode == 0, r
        return r.stdout.strip()

    head = run("rev-parse", "--verify", "-q", "HEAD")
    run("rev-parse", "-q", "--verify", "HEAD")
    run("rev-parse", "HEAD")
    run("rev-parse", "--is-inside-work-tree")
    run("symbolic-ref", "HEAD")
    run("read-tree", head)
    run("read-tree", "HEAD")
    run("add", "-A")
    tree = run("write-tree")
    ref = f"refs/superclaude/implement/{SLUG}/T1"
    run("update-ref", ref, tree, "")
    run("update-ref", ref, tree)
    run("rev-parse", ref)
    run("show-ref", "--verify", "--hash", ref)
    run("show-ref", "--verify", "-q", ref)
    run("for-each-ref", "--format=%(refname)", f"refs/superclaude/implement/{SLUG}/")
    run("cat-file", "-t", tree)
    run("cat-file", "-e", f"{tree}:a.txt")
    run("ls-tree", "-r", "-z", tree)
    run("ls-tree", "-r", "-z", "HEAD")
    run("ls-tree", tree, "--", ".dev")
    run("diff", "--name-only", tree, tree)
    run("diff", "-z", "--no-renames", "--name-only", tree, tree)
    run("diff", "--quiet", tree, tree, "--", ":(literal)a.txt")
    run(
        "diff", "--no-renames", "--patch-with-stat", tree, tree, "--", ":(literal)a.txt"
    )
    run("restore", f"--source={tree}", "--worktree", "--", ":(literal)a.txt")
    run("update-ref", "-d", ref)
    assert "a.txt" in run("ls-tree", "-r", tree)
    assert run("hash-object", "--", "a.txt") in run("ls-tree", "-r", tree)
    r = run_helper(repo, "check-ignore", "-q", "--no-index", "--", "local.txt")
    assert r.returncode == 0, r


@pytest.mark.parametrize(
    "args",
    [
        ("commit", "--allow-empty", "-m", "x"),
        ("push", ".", "HEAD:refs/heads/other"),
        ("update-ref", "refs/heads/other", "HEAD"),
        ("update-ref", "-d", "HEAD"),
        ("update-ref", "--stdin"),
    ],
    ids=["commit", "push", "branch-write", "head-delete", "stdin"],
)
def test_helper_refuses_commit_push_and_refs_outside_its_own(tmp_path, args):
    repo = make_repo(tmp_path)
    before = git(repo, "show-ref", "--head").stdout
    r = run_helper(repo, *args)
    assert r.returncode == 2 and "sc_git: refused" in r.stderr, r
    assert git(repo, "show-ref", "--head").stdout == before


def test_helper_writes_the_named_ref_only(tmp_path):
    repo = make_repo(tmp_path)
    git(repo, "commit", "-q", "--allow-empty", "-m", "second")
    branch = git(repo, "symbolic-ref", "HEAD").stdout.strip()
    tip = git(repo, "rev-parse", "HEAD").stdout
    old = git(repo, "rev-parse", "HEAD~1").stdout.strip()
    name = f"refs/superclaude/implement/{SLUG}/T1"
    git(repo, "symbolic-ref", name, branch)
    for args in (("update-ref", name, old), ("update-ref", "-d", name)):
        assert run_helper(repo, *args).returncode == 0
        assert git(repo, "rev-parse", branch).stdout == tip


@pytest.mark.parametrize("command", ["read-tree", "add", "write-tree"])
@pytest.mark.parametrize("where", ["in-checkout", "elsewhere", "own-index"])
def test_helper_never_takes_an_existing_file_as_its_index(tmp_path, where, command):
    repo = helper_repo(tmp_path)
    put(repo, "a.txt", "uncommitted edit\n")
    other = tmp_path / "notes.txt"
    other.write_text("notes of the user\n")
    index = {
        "in-checkout": repo / "a.txt",
        "elsewhere": other,
        "own-index": repo / ".git/index",
    }[where]
    args = {"read-tree": ("HEAD",), "add": ("-A",), "write-tree": ()}[command]
    before = helper_state(repo), other.read_bytes()
    assert_refused(run_helper(repo, command, *args, index=index))
    assert (helper_state(repo), other.read_bytes()) == before


@pytest.mark.parametrize(
    "route", ["config-count", "config-parameters", "global-file", "trace"]
)
def test_helper_passes_on_no_git_setting_of_the_caller(tmp_path, route):
    repo = helper_repo(tmp_path)
    put(repo, ".gitattributes", "* filter=caller\n")
    written = tmp_path / "written"
    program = f"touch {written}; cat"
    settings = tmp_path / "xdg/git/config"
    settings.parent.mkdir(parents=True)
    settings.write_text(f'[filter "caller"]\n\tclean = "{program}"\n')
    env = {
        "config-count": {
            "GIT_CONFIG_COUNT": "1",
            "GIT_CONFIG_KEY_0": "filter.caller.clean",
            "GIT_CONFIG_VALUE_0": program,
        },
        "config-parameters": {
            "GIT_CONFIG_PARAMETERS": f"'filter.caller.clean={program}'"
        },
        "global-file": {"GIT_CONFIG_GLOBAL": str(settings)},
        "trace": {"GIT_TRACE": str(written)},
    }[route]
    idx = tmp_path / "temp.idx"
    for args in (("read-tree", "HEAD"), ("add", "-A")):
        r = run_helper(repo, *args, index=idx, **env)
        assert r.returncode == 0, r
    assert not written.exists()


def test_helper_keeps_the_users_own_ignore_list(tmp_path):
    repo = helper_repo(tmp_path)
    put(repo, "scratch.tmp", "x\n")
    ignore = tmp_path / "xdg/git/ignore"
    ignore.parent.mkdir(parents=True)
    ignore.write_text("*.tmp\n")
    idx = tmp_path / "temp.idx"
    env = {"XDG_CONFIG_HOME": str(tmp_path / "xdg"), "GIT_CONFIG_GLOBAL": None}
    for args in (("read-tree", "HEAD"), ("add", "-A")):
        assert run_helper(repo, *args, index=idx, **env).returncode == 0
    tree = run_helper(repo, "write-tree", index=idx, **env).stdout.strip()
    names = run_helper(repo, "ls-tree", "-r", "-z", tree, **env).stdout
    assert "a.txt" in names and "scratch.tmp" not in names


def pinned_tree(repo) -> str:
    """The tree of HEAD, named by a ref of the kind the steps pin."""
    tree = git(repo, "rev-parse", "HEAD^{tree}").stdout.strip()
    git(repo, "update-ref", f"refs/superclaude/implement/{SLUG}/T1", tree)
    return tree


def restore_one(repo, source, path):
    args = (f"--source={source}", "--worktree", "--", f":(literal){path}")
    return run_helper(repo, "restore", *args)


@pytest.mark.parametrize("source", ["tree", "commit", "pinned-commit", "tag"])
def test_helper_restores_from_a_pinned_tree_only(tmp_path, source):
    repo = helper_repo(tmp_path)
    tree = git(repo, "rev-parse", "HEAD^{tree}").stdout.strip()
    head = git(repo, "rev-parse", "HEAD").stdout.strip()
    if source == "pinned-commit":
        git(repo, "update-ref", "refs/superclaude/implement/c", head)
    if source == "tag":
        git(repo, "update-ref", "refs/tags/t", tree)
    put(repo, "a.txt", "uncommitted\n")
    r = restore_one(repo, head if "commit" in source else tree, "a.txt")
    assert_refused(r)
    assert "refs/superclaude/" in r.stderr, r
    assert (repo / "a.txt").read_text() == "uncommitted\n"


def repository_at(folder) -> str:
    """A repository of its own at ``folder`` with one commit; returns that commit."""
    folder.mkdir(parents=True, exist_ok=True)
    git(folder, "init", "-q")
    git(folder, "commit", "-q", "--allow-empty", "-m", "only here")
    return git(folder, "rev-parse", "HEAD").stdout.strip()


@pytest.mark.parametrize("where", ["path", "below", "parent"])
def test_helper_restore_leaves_a_repository_in_its_way(tmp_path, where):
    repo = helper_repo(tmp_path)
    put(repo, "dir/thing", "tracked\n")
    git(repo, "add", "dir")
    git(repo, "commit", "-q", "-m", "thing")
    tree = pinned_tree(repo)
    if where == "parent":  # the folder above the file is now a repository
        folder = repo / "dir"
        put(repo, "dir/thing", "uncommitted\n")
    else:  # the file is now a folder that is, or holds, a repository
        (repo / "dir/thing").unlink()
        folder = repo / ("dir/thing" if where == "path" else "dir/thing/inner")
    commit = repository_at(folder)
    r = restore_one(repo, tree, "dir/thing")
    assert_refused(r)
    assert "git repository" in r.stderr, r
    assert git(folder, "rev-parse", "HEAD").stdout.strip() == commit
    if where == "parent":
        assert (repo / "dir/thing").read_text() == "uncommitted\n"


def test_undo_reports_a_path_that_now_holds_a_repository(tmp_path):
    repo, ledger, _ = setup(
        tmp_path, prep=lambda repo: put(repo, "dir/thing", "tracked\n")
    )
    (repo / "dir/thing").unlink()
    commit = repository_at(repo / "dir/thing/inner")
    r = run_block(repo, ledger)
    assert r.returncode == 3 and "RESIDUE dir/thing" in r.stdout.splitlines(), r
    assert "git repository" in r.stderr, r
    assert git(repo / "dir/thing/inner", "rev-parse", "HEAD").stdout.strip() == commit


def review_diff(repo, start, *paths, shell=("bash",), **env):
    """The shipped Q2 command, over ``paths``."""
    text = (_RETRY_REF.parents[1] / "SKILL.md").read_text(encoding="utf-8")
    spans = [s for line in text.splitlines() for s in line.split("`")[1::2]]
    (command,) = [s for s in spans if "now=$(" in s]
    named = " ".join(f"':(literal){p}'" for p in paths)
    command = command.replace("':(literal)<p>'", named)
    command = command.replace("<skill base>", str(_RETRY_REF.parents[1]))
    command = command.replace("<retries>", RUN + "/retries")
    return subprocess.run(
        [*shell, "-c", command],
        env=_env(identity=False, start=start, **env),
        cwd=repo,
        capture_output=True,
        text=True,
    )


@pytest.mark.parametrize("kind", ["plain", "line-endings", "sparse"])
def test_review_diff_agrees_with_the_start_snapshot(tmp_path, kind):
    repo = make_repo(tmp_path)
    put(repo, "lib/x.txt", "one\r\ntwo\r\n")
    put(repo, "keep/y.txt", "y\n")
    git(repo, "add", "lib", "keep")
    git(repo, "commit", "-q", "-m", "files")
    if kind == "line-endings":
        git(repo, "config", "core.autocrlf", "true")
    if kind == "sparse":
        git(repo, "sparse-checkout", "set", "keep")
        assert not (repo / "lib").exists()
    r = shipped_command("add -A && start=$(", repo)
    start = r.stdout
    assert r.returncode == 0 and len(start) == 40, r
    paths = ("a.txt", "lib/x.txt", "keep/y.txt", "new.txt")
    r = review_diff(repo, start, *paths)
    assert r.returncode == 0 and r.stdout == "", r
    put(repo, "keep/y.txt", "changed\n")
    put(repo, "new.txt", "added\n")
    r = review_diff(repo, start, *paths)
    assert "+changed" in r.stdout and "+added" in r.stdout, r
    assert "lib/x.txt" not in r.stdout
    r = review_diff(repo, start)  # no touched file: an empty diff, not all of them
    assert r.returncode == 0 and r.stdout == "", r


@pytest.mark.parametrize("path", [".", "", "lib", "lib/", "./lib", "missing"])
def test_helper_restores_single_files_only(tmp_path, path):
    repo = helper_repo(tmp_path)
    put(repo, "lib/x.txt", "x\n")
    git(repo, "add", "lib")
    git(repo, "commit", "-q", "-m", "lib")
    tree = pinned_tree(repo)
    put(repo, "a.txt", "uncommitted\n")
    put(repo, "lib/x.txt", "uncommitted\n")
    args = (f"--source={tree}", "--worktree", "--", f":(literal){path}")
    assert_refused(run_helper(repo, "restore", *args))
    assert (repo / "a.txt").read_text() == "uncommitted\n"
    assert (repo / "lib/x.txt").read_text() == "uncommitted\n"


@pytest.mark.parametrize("shape", ["folder", "parent"])
def test_helper_restore_leaves_ignored_files_in_its_way(tmp_path, shape):
    repo = helper_repo(tmp_path)
    put(repo, "dir/thing", "tracked\n")
    git(repo, "add", "dir")
    git(repo, "commit", "-q", "-m", "thing")
    tree = pinned_tree(repo)
    if shape == "folder":  # a folder now stands where the file was
        (repo / "dir/thing").unlink()
        kept = put(repo, "dir/thing/local.txt", "keep me\n")
    else:  # an ignored file now stands where the folder was
        shutil.rmtree(repo / "dir")
        put(repo, ".gitignore", "local.txt\ndir\n")
        kept = put(repo, "dir", "keep me\n")
    args = (f"--source={tree}", "--worktree", "--", ":(literal)dir/thing")
    assert_refused(run_helper(repo, "restore", *args))
    assert kept.read_text() == "keep me\n"


@pytest.mark.parametrize("value, listed", [("true", False), ("false", True)])
def test_helper_keeps_how_the_repository_treats_names(tmp_path, value, listed):
    repo = helper_repo(tmp_path)
    git(repo, "config", "core.ignorecase", value)
    put(repo, ".gitignore", "local.txt\n*.LOG\n")
    put(repo, "run.log", "x\n")
    idx = tmp_path / "temp.idx"
    for args in (("read-tree", "HEAD"), ("add", "-A")):
        assert run_helper(repo, *args, index=idx).returncode == 0
    tree = run_helper(repo, "write-tree", index=idx).stdout.strip()
    names = run_helper(repo, "ls-tree", "-r", "-z", tree).stdout
    assert ("run.log" in names) is listed


def test_dev_with_a_linked_head_that_leads_nowhere_is_refused(tmp_path):
    repo = make_repo(tmp_path)
    (repo / ".dev/objects").mkdir()
    (repo / ".dev/HEAD").symlink_to(tmp_path / "gone")
    script = '. "$1"; sc_dev "$2"'
    r = subprocess.run(
        ["bash", "-c", script, "_", str(_HELPER), str(repo)],
        env=_env(),
        capture_output=True,
        text=True,
    )
    assert r.returncode == 2, r


# --- a command whose output is read fails: the steps stop, no part of it is used ---
def failing(tmp_path, program, words, nth=1, code=1, work=True, after="") -> str:
    """A PATH where ``program`` fails on call ``nth`` of ``words`` (0: on every such call).

    With ``work`` it does its job first, so only its status says that it failed.
    """
    real = shutil.which(program)
    shim = tmp_path / "shim"
    shim.mkdir()
    job = f'{real} "$@"; ' if work else ""
    (shim / program).write_text(
        "#!/bin/bash\n"
        f"if [[ \" $* \" == *'{words}'* ]]; then\n"
        f'  echo >>"{shim}/calls"\n'
        f'  if [ {nth} = 0 ] || [ "$(wc -l <"{shim}/calls")" -eq {nth} ]; then\n'
        f"    {job}{after}\n"
        f"    exit {code}\n"
        "  fi\n"
        "fi\n"
        f'exec {real} "$@"\n'
    )
    (shim / program).chmod(0o755)
    return f"{shim}:{os.environ['PATH']}"


def standing_in(tmp_path, definition) -> str:
    """A BASH_ENV file: a shell function that stands in for a builtin."""
    path = tmp_path / "stand-in.sh"
    path.write_text(definition + "\n")
    return str(path)


def assert_stopped(repo, r, content="attempt\n"):
    assert r.returncode == 3 and "DONE" not in r.stdout.splitlines(), r
    assert not (task_dir(repo) / "revert-2.done").exists()
    assert (repo / "a.txt").read_text() == content


@pytest.mark.parametrize(
    "program, words, how",
    [
        pytest.param("git", "write-tree", {}, id="snapshot"),
        pytest.param("git", "show-ref --verify --hash", {}, id="pin-read"),
        pytest.param(
            "git",
            "--format=%(refname) refs/superclaude/implement/s-12345678/T1 ",
            {},
            id="pin-lookup",
        ),
        pytest.param("git", "cat-file -t", {}, id="start-type"),
        pytest.param("git", "rev-parse -q --verify HEAD", {"code": 128}, id="head"),
        pytest.param("cat", "q0-head", {}, id="recorded-head"),
        pytest.param("awk", "start sha=", {}, id="start-id"),
        pytest.param("realpath", "progress.md", {"work": False}, id="ledger-path"),
    ],
)
def test_undo_stops_when_a_guard_cannot_be_read(tmp_path, program, words, how):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    r = run_block(repo, ledger, PATH=failing(tmp_path, program, words, **how))
    assert_stopped(repo, r)


def test_undo_stops_when_the_dev_entry_of_the_start_cannot_be_read(tmp_path):
    repo, ledger, _ = setup_dev(tmp_path)
    shutil.rmtree(repo / ".dev/.git")
    put(repo, "a.txt", "attempt\n")
    path = failing(tmp_path, "git", "-- .dev", work=False)
    r = run_block(repo, ledger, PATH=path, OWN_FILES=".dev/owned.md")
    assert_stopped(repo, r)


def test_undo_stops_when_a_domain_path_cannot_be_written(tmp_path):
    repo, ledger, _ = setup(tmp_path, prep=lambda repo: put(repo, "z.txt", "q0\n"))
    put(repo, "a.txt", "attempt\n")
    put(repo, "z.txt", "attempt\n")  # a later path, so the loop itself ends well
    stand_in = standing_in(
        tmp_path,
        'printf() { [ "$1" = \'%s\\0\' ] && [ "$2" = a.txt ] && return 1; '
        'builtin printf "$@"; }',
    )
    r = run_block(repo, ledger, BASH_ENV=stand_in)
    assert_stopped(repo, r)
    assert (repo / "z.txt").read_text() == "attempt\n"  # no part of the list is used


def test_undo_restores_without_asking_git_which_paths_the_start_holds(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    path = failing(tmp_path, "git", "cat-file -e", nth=0, work=False)
    r = run_block(repo, ledger, PATH=path)
    assert r.returncode == 0 and r.stdout.splitlines()[-1] == "DONE", r
    assert (repo / "a.txt").read_text() == "base\n"


def test_undo_stops_when_an_added_file_cannot_be_removed(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "new.txt", "attempt\n")
    path = failing(tmp_path, "rm", "new.txt", work=False)
    r = run_block(repo, ledger, PATH=path)
    lines = r.stdout.splitlines()
    assert r.returncode == 3 and "DONE" not in lines, r
    assert "DELETED new.txt" not in lines, r


@pytest.mark.parametrize(
    "program, words", [("mv", "t1-test.log"), ("mkdir", "artifacts-2")]
)
def test_undo_stops_when_an_artifact_cannot_be_moved(tmp_path, program, words):
    repo, ledger, _ = setup(tmp_path)
    cited = art(repo, "t1-test.log")
    put(repo, "a.txt", "attempt\n")
    path = failing(tmp_path, program, words, work=False)
    r = run_block(repo, ledger, PATH=path, ARTIFACTS="./artifacts/t1-test.log")
    assert_stopped(repo, r)
    assert cited.read_text() == "cited\n"


@pytest.mark.parametrize("refused", [True, False], ids=["refusal", "redo"])
def test_undo_stops_when_the_finished_marker_cannot_be_read(tmp_path, refused):
    repo, ledger, q0 = setup(tmp_path)
    (task_dir(repo) / "revert-2.done").write_text(q0 + "\n")
    saved = put(repo, f"{SAVED}/saved.log", "saved\n")
    cited = art(repo, "t1-test.log")
    if refused:
        move_head(repo)
    path = failing(tmp_path, "cat", "revert-2.done")
    r = run_block(repo, ledger, PATH=path, ARTIFACTS="./artifacts/t1-test.log")
    assert r.returncode == 3 and "DONE" not in r.stdout.splitlines(), r
    assert saved.exists() and cited.read_text() == "cited\n"
    assert not (repo / ART / "saved.log").exists()


def test_undo_block_reads_no_list_through_a_here_string():
    assert "<<<" not in block()  # a here-string that fails just skips its loop


def test_a_failed_read_of_the_block_runs_nothing(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    path = failing(tmp_path, "awk", "sc_retry_revert")
    r = shipped_undo(repo, ledger, ("bash",), "a.txt", PATH=path)
    assert_stopped(repo, r)


@pytest.mark.parametrize(
    "program, words",
    [
        pytest.param("mkdir", "/lfs", id="large-files"),
        pytest.param("cp", "/HEAD", id="head"),
        pytest.param("ln", "/refs", id="refs"),
        pytest.param("find", "sharedindex", id="split-index-list"),
        pytest.param("ln", "sharedindex", id="split-index-link"),
    ],
)
def test_helper_stops_when_its_private_folder_is_incomplete(tmp_path, program, words):
    repo = helper_repo(tmp_path)
    git(repo, "update-index", "--split-index")
    path = failing(tmp_path, program, words)
    r = run_helper(repo, "read-tree", "HEAD", index=tmp_path / "temp.idx", PATH=path)
    assert r.returncode != 0, r


@pytest.mark.parametrize(
    "definition",
    [
        pytest.param(
            "printf() { [[ $1 == '[core]'* ]] && return 1; builtin printf \"$@\"; }",
            id="settings",
        ),
        pytest.param(
            "printf() { [[ $1 == '\\t%s'* ]] && return 1; builtin printf \"$@\"; }",
            id="carried-setting",
        ),
        pytest.param(
            'compgen() { builtin compgen "$@"; return 1; }', id="caller-variables"
        ),
    ],
)
def test_helper_stops_when_a_builtin_it_depends_on_fails(tmp_path, definition):
    repo = helper_repo(tmp_path)
    stand_in = standing_in(tmp_path, definition)
    r = run_helper(
        repo, "read-tree", "HEAD", index=tmp_path / "temp.idx", BASH_ENV=stand_in
    )
    assert r.returncode != 0, r


def test_helper_stops_when_a_name_setting_cannot_be_read(tmp_path):
    repo = helper_repo(tmp_path)
    path = failing(tmp_path, "git", "config --file", code=2)
    r = run_helper(repo, "read-tree", "HEAD", index=tmp_path / "temp.idx", PATH=path)
    assert r.returncode != 0, r


@pytest.mark.parametrize(
    "words, after",
    [
        pytest.param("rev-parse -q --verify HEAD", "", id="submodule-commit"),
        pytest.param("ls-files -s -z", 'rm -f "$GIT_DIR/sc-list"', id="list-file"),
    ],
)
def test_snapshot_stops_when_a_submodule_cannot_be_recorded(tmp_path, words, after):
    repo = make_repo(tmp_path)
    add_submodule(repo, records_repo(tmp_path), "vendor")
    idx = tmp_path / "temp.idx"
    assert run_helper(repo, "read-tree", "HEAD", index=idx).returncode == 0
    code = 0 if after else 1
    path = failing(tmp_path, "git", words, code=code, after=after)
    r = run_helper(repo, "add", "-A", index=idx, PATH=path)
    assert r.returncode != 0, r


def test_restore_stops_when_ignored_files_cannot_be_listed(tmp_path):
    repo = helper_repo(tmp_path)
    put(repo, "dir/thing", "tracked\n")
    git(repo, "add", "dir")
    git(repo, "commit", "-q", "-m", "thing")
    tree = pinned_tree(repo)
    (repo / "dir/thing").unlink()
    kept = put(repo, "dir/thing/local.txt", "keep me\n")
    args = (f"--source={tree}", "--worktree", "--", ":(literal)dir/thing")
    path = failing(tmp_path, "git", "ls-files --others --ignored", work=False)
    r = run_helper(repo, "restore", *args, PATH=path)
    assert r.returncode != 0 and kept.read_text() == "keep me\n", r


def test_start_step_reports_a_failed_snapshot(tmp_path):
    repo = make_repo(tmp_path)
    task_dir(repo)
    path = failing(tmp_path, "git", "write-tree")
    r = shipped_command("add -A && start=$(", repo, PATH=path)
    assert r.returncode != 0, r
    assert not (task_dir(repo) / "q0-head").exists()


@pytest.mark.parametrize("fault", ["refused", "snapshot"])
def test_start_step_reports_a_dev_state_it_could_not_save(tmp_path, fault):
    repo = make_repo(tmp_path)
    task_dir(repo)
    env = {}
    if fault == "refused":  # git files that are not a repository of .dev's own
        (repo / ".dev/.git").mkdir()
    else:
        nest_dev(repo)
        env["PATH"] = failing(tmp_path, "git", "write-tree")
    r = shipped_command("write-tree) && sc_git", repo, **env)
    assert r.returncode != 0, r
    assert not (task_dir(repo) / "q0-dev").exists()


def test_review_diff_prints_nothing_after_a_failed_snapshot(tmp_path):
    repo = make_repo(tmp_path)
    start = shipped_command("add -A && start=$(", repo).stdout
    put(repo, "a.txt", "changed\n")
    path = failing(tmp_path, "git", "write-tree")
    r = review_diff(repo, start, "a.txt", PATH=path)
    assert r.returncode != 0 and r.stdout == "", r


@pytest.mark.parametrize(
    "words, nth, restored",
    [
        pytest.param("--name-only", 1, False, id="paths-to-restore"),
        pytest.param("--name-only", 2, True, id="paths-still-different"),
        pytest.param("--name-only", 3, True, id="paths-changed-by-the-undo"),
        pytest.param("ls-tree -r -z", 1, False, id="submodules"),
        pytest.param("--format=%(refname)", 1, False, id="sweep-refs"),
    ],
)
def test_undo_stops_when_a_listing_fails(tmp_path, words, nth, restored):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    r = run_block(repo, ledger, PATH=failing(tmp_path, "git", words, nth))
    lines = r.stdout.splitlines()
    assert r.returncode == 3 and "DONE" not in lines, r
    assert any(line.startswith("FAILED ") for line in lines), r
    assert not (task_dir(repo) / "revert-2.done").exists()
    assert (repo / "a.txt").read_text() == ("base\n" if restored else "attempt\n")


def test_undo_stops_when_reading_the_ledger_fails(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, "a.txt", "attempt\n")
    before, refs_before = snapshot(repo), refs(repo)
    r = run_block(repo, ledger, PATH=failing(tmp_path, "grep", "progress.md"))
    assert r.returncode == 3 and r.stdout.splitlines() == ["UNBOUND"], r
    assert snapshot(repo) == before and refs(repo) == refs_before


@pytest.mark.parametrize(
    "program, words",
    [
        pytest.param("find", "-mindepth 1", id="folders"),
        pytest.param("sort", "-z", id="folder-order"),
        pytest.param("find", "-type f -o -type l", id="files"),
    ],
)
def test_a_refused_undo_moves_nothing_back_when_listing_saved_files_fails(
    tmp_path, program, words
):
    repo, ledger, _ = setup(tmp_path)
    saved = put(repo, f"{SAVED}/t1-test.log", "saved\n")
    put(repo, f"{RUN}/retries/T1/artifacts-2.dup-1/dup.log", "saved dup\n")
    move_head(repo)
    r = run_block(repo, ledger, PATH=failing(tmp_path, program, words))
    assert r.returncode == 3 and "UNMOVED" not in r.stdout, r
    assert "FAILED " in r.stdout, r
    assert saved.read_text() == "saved\n" and not (repo / ART).exists()


def test_a_snapshot_stops_when_the_index_listing_fails(tmp_path):
    repo = make_repo(tmp_path)
    start = shipped_command("add -A && start=$(", repo).stdout
    put(repo, "a.txt", "changed\n")
    path = failing(tmp_path, "git", "ls-files -s -z")
    r = review_diff(repo, start, "a.txt", PATH=path)
    assert r.returncode != 0 and r.stdout == "", r


def test_restore_stops_when_the_pin_listing_fails(tmp_path):
    repo = helper_repo(tmp_path)
    tree = pinned_tree(repo)
    put(repo, "a.txt", "uncommitted\n")
    args = (f"--source={tree}", "--worktree", "--", ":(literal)a.txt")
    path = failing(tmp_path, "git", "--format=%(objecttype)")
    r = run_helper(repo, "restore", *args, PATH=path)
    assert r.returncode != 0, r
    assert (repo / "a.txt").read_text() == "uncommitted\n"


# --- git only warns about what it cannot read: that is a failure too ---------------
@contextlib.contextmanager
def unreadable(path, mode=0):
    """``path`` with ``mode`` for the block; the case is skipped when that bars nothing."""
    old = path.stat().st_mode
    path.chmod(mode)
    try:
        if os.access(path, os.R_OK) and (path.is_file() or os.access(path, os.X_OK)):
            pytest.skip("this user can read it anyway")
        yield
    finally:
        path.chmod(old)


def snapshot_add(repo, tmp_path, **env):
    """The two helper calls that fill a temporary index; returns the ``add``."""
    idx = tmp_path / "temp.idx"
    assert run_helper(repo, "read-tree", "HEAD", index=idx).returncode == 0
    return run_helper(repo, "add", "-A", index=idx, **env)


def with_folder(repo):
    """A tracked and an untracked file in ``repo/d``."""
    put(repo, "d/kept", "tracked\n")
    git(repo, "add", "d")
    git(repo, "commit", "-q", "-m", "folder")
    put(repo, "d/new", "untracked\n")


@pytest.mark.parametrize(
    "rel, mode",
    [
        pytest.param("d", 0o000, id="folder"),
        pytest.param("d", 0o400, id="folder-without-search"),
        pytest.param("d", 0o100, id="folder-without-list"),
        pytest.param("d/.gitignore", 0o000, id="ignore-file"),
    ],
)
def test_a_snapshot_stops_when_part_of_the_work_tree_cannot_be_read(
    tmp_path, rel, mode
):
    repo = helper_repo(tmp_path)
    with_folder(repo)
    put(repo, "d/.gitignore", "*.log\n")
    with unreadable(repo / rel, mode):
        r = snapshot_add(repo, tmp_path)
    assert r.returncode != 0, r


def test_a_snapshot_stops_when_a_tracked_file_cannot_be_reached(tmp_path):
    repo = helper_repo(tmp_path)
    with_folder(repo)
    # an ignored folder is not listed, so only the tracked file in it is reported
    put(repo, ".gitignore", "local.txt\nd\n")
    with unreadable(repo / "d"):
        r = snapshot_add(repo, tmp_path)
    assert r.returncode != 0 and "could not open directory" not in r.stderr, r


def test_an_unrelated_warning_does_not_stop_a_snapshot(tmp_path):
    repo = helper_repo(tmp_path)
    home = tmp_path / "home"
    home.mkdir()
    (home / ".gitconfig").write_text("[core]\n\tautocrlf = true\n")
    put(repo, "lf.txt", "one\ntwo\n")
    r = snapshot_add(repo, tmp_path, HOME=str(home))
    assert r.returncode == 0 and "warning:" in r.stderr, r


def test_start_step_and_review_diff_stop_on_a_folder_they_cannot_read(tmp_path):
    repo = make_repo(tmp_path)
    task_dir(repo)
    with_folder(repo)
    start = shipped_command("add -A && start=$(", repo).stdout
    (task_dir(repo) / "q0-head").unlink()
    put(repo, "a.txt", "changed\n")
    with unreadable(repo / "d"):
        first = shipped_command("add -A && start=$(", repo)
        diff = review_diff(repo, start, "a.txt")
    assert first.returncode != 0 and not (task_dir(repo) / "q0-head").exists(), first
    assert diff.returncode != 0 and diff.stdout == "", diff


def test_undo_stops_on_a_folder_it_cannot_read_before_it_changes_anything(tmp_path):
    repo, ledger, _ = setup(tmp_path, prep=with_folder)
    put(repo, "a.txt", "attempt\n")
    put(repo, "d/added-by-the-attempt", "attempt\n")
    cited = art(repo, "t1-test.log")
    with unreadable(repo / "d"):
        r = run_block(repo, ledger, ARTIFACTS="./artifacts/t1-test.log")
    assert_stopped(repo, r)
    assert cited.read_text() == "cited\n" and refs(repo) == ""


def test_undo_stops_on_an_unreadable_folder_of_dev_before_the_checkout(tmp_path):
    repo, ledger, _ = setup_dev(tmp_path)
    put(repo, "a.txt", "attempt\n")
    put(repo, ".dev/d/added-by-the-attempt", "attempt\n")
    with unreadable(repo / ".dev/d"):
        r = run_block(repo, ledger, OWN_FILES=".dev/owned.md")
    assert_stopped(repo, r)


def test_restore_stops_when_an_ignore_file_in_its_way_cannot_be_read(tmp_path):
    repo = helper_repo(tmp_path)
    put(repo, "dir/thing", "tracked\n")
    git(repo, "add", "dir")
    git(repo, "commit", "-q", "-m", "thing")
    tree = pinned_tree(repo)
    (repo / "dir/thing").unlink()
    put(repo, "dir/thing/.gitignore", "*.kept\n")
    kept = put(repo, "dir/thing/data.kept", "keep me\n")
    args = (f"--source={tree}", "--worktree", "--", ":(literal)dir/thing")
    with unreadable(repo / "dir/thing/.gitignore"):
        r = run_helper(repo, "restore", *args)
    assert r.returncode != 0 and kept.read_text() == "keep me\n", r


@pytest.mark.parametrize("what", ["ref", "settings"])
def test_helper_stops_when_git_cannot_read_its_own_data(tmp_path, what):
    repo = helper_repo(tmp_path)
    pinned_tree(repo)
    prefix = f"refs/superclaude/implement/{SLUG}/"
    target = repo / ".git" / (prefix + "T1" if what == "ref" else "config")
    listing = ("for-each-ref", "--format=%(refname)", prefix)
    with unreadable(target):
        r = run_helper(repo, *listing)
    assert r.returncode != 0, r


@pytest.mark.parametrize("program", ["sed", "grep"])
def test_helper_stops_when_its_message_check_fails(tmp_path, program):
    repo = helper_repo(tmp_path)
    path = failing(tmp_path, program, "sc-err", code=2)
    r = run_helper(repo, "rev-parse", "HEAD", PATH=path)
    assert r.returncode != 0, r


def test_linked_ignore_and_attribute_files_do_not_stop_the_steps(tmp_path):
    repo = make_repo(tmp_path)
    put(repo, "rules/ignore", "*.log\n")
    put(repo, "rules/attributes", "*.txt text\n")
    (repo / ".gitignore").symlink_to("rules/ignore")
    (repo / ".gitattributes").symlink_to("rules/attributes")
    put(repo, "sub/kept", "tracked\n")
    git(repo, "add", "rules", ".gitignore", ".gitattributes", "sub")
    git(repo, "commit", "-q", "-m", "linked rules")
    ledger = header(repo)
    start = start_task(repo, ledger)
    put(repo, "a.txt", "attempt\n")
    r = review_diff(repo, start, "a.txt")
    assert r.returncode == 0 and "+attempt" in r.stdout, r
    r = shipped_undo(repo, ledger, ("bash",), "a.txt")
    assert r.returncode == 0 and r.stdout.splitlines()[-1] == "DONE", r
    assert (repo / "a.txt").read_text() == "base\n"
    # an ignore file that cannot be read is still a failure
    put(repo, "sub/.gitignore", "*.tmp\n")
    with unreadable(repo / "sub/.gitignore"):
        r = shipped_command("add -A && start=$(", repo)
    assert r.returncode != 0 and "Permission denied" in r.stderr, r


def test_a_commit_during_the_first_snapshot_is_still_seen(tmp_path):
    repo = make_repo(tmp_path)
    ledger = header(repo)
    start_task(repo, ledger)
    put(repo, "a.txt", "attempt\n")
    commit = (
        f'env -i HOME="$HOME" {shutil.which("git")} -C "{repo}" -c user.name=t'
        " -c user.email=t@example.invalid commit -q --allow-empty -m moved"
    )
    path = failing(tmp_path, "git", "add -A", code=0, after=commit)
    r = shipped_undo(repo, ledger, ("bash",), "a.txt", PATH=path)
    assert "REFUSED head-moved" in r.stdout.splitlines(), r
    assert git(repo, "log", "-1", "--format=%s").stdout.strip() == "moved"
    assert (repo / "a.txt").read_text() == "attempt\n"


def test_an_ignore_file_that_fails_for_another_reason_stops_the_step(
    tmp_path, monkeypatch
):
    repo = make_repo(tmp_path)
    put(repo, "sub/kept", "tracked\n")
    git(repo, "add", "sub")
    git(repo, "commit", "-q", "-m", "sub")
    task_dir(repo)
    # a socket cannot be opened as a file, and the reason is no permission one
    monkeypatch.chdir(repo / "sub")
    with socket.socket(socket.AF_UNIX) as sock:
        sock.bind(".gitignore")
        r = shipped_command("add -A && start=$(", repo)
    assert r.returncode != 0 and "unable to access" in r.stderr, r


@pytest.mark.parametrize(
    "mode",
    [
        pytest.param(0o000, id="closed"),
        pytest.param(0o600, id="no-entry"),
        pytest.param(0o100, id="no-listing"),
    ],
)
def test_a_submodule_folder_that_cannot_be_opened_is_not_taken_as_absent(
    tmp_path, mode
):
    repo = make_repo(tmp_path)
    add_submodule(repo, records_repo(tmp_path), "vendor")
    task_dir(repo)
    start = shipped_command("add -A && start=$(", repo).stdout
    assert len(start) == 40
    git(repo / "vendor", "commit", "-q", "--allow-empty", "-m", "moved")
    with unreadable(repo / "vendor", mode):
        r = review_diff(repo, start, "vendor")
        added = snapshot_add(repo, tmp_path)
    assert r.returncode != 0 and r.stdout == "", r
    assert added.returncode != 0 and "vendor" in added.stderr, added


# --- failed-attempt artifacts ----------------------------------------------------
ART = RUN + "/artifacts"
SAVED = RUN + "/retries/T1/artifacts-2"


def art(repo, rel, text="cited\n"):
    return put(repo, f"{ART}/{rel}", text)


def move_head(repo):
    """HEAD moves after Q0 (a commit made during the attempt)."""
    (repo / "committed.txt").write_text("c\n")
    git(repo, "add", "committed.txt")
    git(repo, "commit", "-q", "-m", "attempt commit")


def test_head_moved_halts_before_revert(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    cited = art(repo, "t1-test.log")
    put(repo, "a.txt", "attempt\n")
    move_head(repo)
    before = snapshot(repo)
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/t1-test.log")
    assert r.returncode == 2 and "REFUSED head-moved" in r.stdout, r
    assert cited.read_text() == "cited\n"  # the cited file is still in place
    assert not (repo / SAVED).exists()
    assert (repo / "a.txt").read_text() == "attempt\n" and refs(repo) == ""
    assert snapshot(repo) == before


def test_failed_attempt_artifacts_moved(tmp_path):
    repo, ledger, q0 = setup(tmp_path)
    art(repo, "t1-test.log", "log one\n")
    art(repo, "sub/x.log", "nested\n")
    art(repo, "retries/T1_brief-3.md", "brief\n")
    put(repo, "a.txt", "attempt\n")
    tokens = "\n".join(
        [
            "./artifacts/t1-test.log",
            "./artifacts/sub/x.log",
            "./artifacts/retries/T1_brief-3.md",  # never moved
            "./artifacts/gone.log",  # no longer exists: skipped silently
            "./artifacts/../a.txt",  # not under artifacts/: refused
        ]
    )
    r = run_block(repo, ledger, ARTIFACTS=tokens)
    assert r.returncode == 0, r
    lines = r.stdout.splitlines()
    assert f"MOVED ./artifacts/t1-test.log -> {SAVED}/t1-test.log" in lines
    assert f"MOVED ./artifacts/sub/x.log -> {SAVED}/sub/x.log" in lines
    assert not any("gone.log" in x or "brief" in x or "a.txt ->" in x for x in lines)
    assert (repo / SAVED / "t1-test.log").read_text() == "log one\n"
    assert (repo / SAVED / "sub/x.log").read_text() == "nested\n"
    assert not (repo / ART / "t1-test.log").exists()
    assert (repo / ART / "retries/T1_brief-3.md").read_text() == "brief\n"
    # second revert (k = 3): a named file already moved by the first one is skipped
    art(repo, "t3.log", "attempt three\n")
    (repo / RUN / "retries/T1/review-3.md").write_text("verdict: missing\n")
    write_ledger(ledger, "1", q0, n=4)
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/t1-test.log\n./artifacts/t3.log")
    assert r.returncode == 0, r
    assert not any("t1-test.log" in x for x in r.stdout.splitlines())
    assert (
        repo / RUN / "retries/T1/artifacts-3/t3.log"
    ).read_text() == "attempt three\n"
    assert (repo / SAVED / "t1-test.log").read_text() == "log one\n"
    # no done file and an occupied destination: moved to <p>.dup-<seq>, nothing overwritten
    (tmp_path / "second").mkdir()
    repo2, ledger2, _ = setup(tmp_path / "second")
    old = repo2 / SAVED / "t1-test.log"
    old.parent.mkdir(parents=True)
    old.write_text("old\n")
    art(repo2, "t1-test.log", "new\n")
    r = run_block(repo2, ledger2, ARTIFACTS="./artifacts/t1-test.log")
    assert r.returncode == 0, r
    assert f"MOVED ./artifacts/t1-test.log -> {SAVED}.dup-1/t1-test.log" in r.stdout
    assert old.read_text() == "old\n"
    assert (repo2 / (SAVED + ".dup-1") / "t1-test.log").read_text() == "new\n"


def test_resumed_guard_refusal_moves_artifacts_back(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    # a crashed earlier run moved these into artifacts-2 and never wrote revert-2.done
    for rel in ("t1-test.log", "sub/x.log", "clash.log"):
        put(repo, f"{SAVED}/{rel}", f"saved {rel}\n")
    put(repo, f"{SAVED}.dup-1/dup.log", "saved dup\n")
    art(repo, "clash.log", "newer file at the original path\n")
    move_head(repo)
    r = run_block(repo, ledger)
    lines = r.stdout.splitlines()
    assert r.returncode == 2 and "REFUSED head-moved" in lines, r
    assert "UNMOVED ./artifacts/t1-test.log" in lines
    assert "UNMOVED ./artifacts/sub/x.log" in lines
    assert (
        "UNMOVED ./artifacts/dup.log" in lines
    )  # a collision-folder file goes back to its path below the folder
    assert (repo / ART / "dup.log").read_text() == "saved dup\n"
    assert "UNMOVED-CLASH ./artifacts/clash.log" in lines
    assert (repo / ART / "t1-test.log").read_text() == "saved t1-test.log\n"
    assert (repo / ART / "sub/x.log").read_text() == "saved sub/x.log\n"
    # a file already at the original path is not overwritten; the saved one stays put
    assert (repo / ART / "clash.log").read_text() == "newer file at the original path\n"
    assert (repo / SAVED / "clash.log").read_text() == "saved clash.log\n"
    assert not (repo / SAVED / "t1-test.log").exists()
    assert refs(repo) == ""  # still no sweep ref, nothing restored


def test_finished_revert_refusal_keeps_artifacts(tmp_path):
    repo, ledger, q0 = setup(tmp_path)
    art(repo, "t1-test.log", "log one\n")
    put(repo, "a.txt", "attempt\n")
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/t1-test.log")
    assert r.returncode == 0 and (repo / RUN / "retries/T1/revert-2.done").is_file(), r
    # procedure step 7 begins; the partial attempt n commits, then the run resumes
    put(repo, "a.txt", "partial attempt three\n")
    move_head(repo)
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/t1-test.log")
    lines = r.stdout.splitlines()
    assert r.returncode == 2 and "REFUSED head-moved" in lines, r
    assert f"ARTIFACTS-KEPT {RUN}/retries/T1/artifacts-2/" in lines
    assert not any(x.startswith("UNMOVED") for x in lines)
    assert (repo / SAVED / "t1-test.log").read_text() == "log one\n"  # stays saved
    assert not (repo / ART / "t1-test.log").exists()


def test_rerun_after_finished_revert_skips_artifact_move(tmp_path):
    repo, ledger, q0 = setup(tmp_path)
    art(repo, "t1-test.log", "attempt k file\n")
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/t1-test.log")
    assert r.returncode == 0, r
    saved = repo / SAVED / "t1-test.log"
    assert saved.read_text() == "attempt k file\n"
    # partial attempt n writes a file under the same name, then a resume runs the block
    art(repo, "t1-test.log", "attempt n file\n")
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/t1-test.log")
    assert r.returncode == 0, r
    assert "MOVE-SKIPPED revert-2.done" in r.stdout.splitlines()
    assert "MOVED" not in r.stdout
    assert saved.read_text() == "attempt k file\n"  # byte-identical
    assert (repo / ART / "t1-test.log").read_text() == "attempt n file\n"
    # a done file holding another sha does not skip the move (and never overwrites)
    (repo / RUN / "retries/T1/revert-2.done").write_text("f" * 40 + "\n")
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/t1-test.log")
    assert "MOVE-SKIPPED" not in r.stdout
    assert f"MOVED ./artifacts/t1-test.log -> {SAVED}.dup-1/t1-test.log" in r.stdout
    assert saved.read_text() == "attempt k file\n"
    assert (repo / (SAVED + ".dup-1") / "t1-test.log").read_text() == "attempt n file\n"


# --- regression tests for the .dup-<n> move-back bug (appended to tests/skills/test_implement_retry_revert.py) ---
DUP1 = SAVED + ".dup-1"


def _crash_after_forward_move(tmp_path, names):
    """Cite and move ``names`` forward, then drop revert-2.done and move HEAD (a resumed refusal)."""
    repo, ledger, _ = setup(tmp_path)
    for n in names:
        art(repo, n, f"{n}\n")
    r = run_block(repo, ledger, ARTIFACTS="\n".join(f"./artifacts/{n}" for n in names))
    assert r.returncode == 0, r
    (repo / RUN / "retries/T1/revert-2.done").unlink()
    move_head(repo)
    return repo, ledger


def test_real_dup_named_artifact_moves_back_under_its_own_name(tmp_path):
    names = ["report.dup-1", "report", "report.dup-1.dup-1", "sub/x.dup-12"]
    repo, ledger = _crash_after_forward_move(tmp_path, names)
    r = run_block(repo, ledger)
    lines = r.stdout.splitlines()
    assert r.returncode == 2 and "REFUSED head-moved" in lines, r
    for n in names:
        assert f"UNMOVED ./artifacts/{n}" in lines, lines
        assert (repo / ART / n).read_text() == f"{n}\n"
    assert not any("CLASH" in x for x in lines), lines


def test_collision_copy_keeps_its_name_in_a_collision_folder(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, f"{SAVED}/report", "occupant\n")
    art(repo, "report", "second\n")
    art(repo, "report.dup-1", "real name\n")
    r = run_block(
        repo, ledger, ARTIFACTS="./artifacts/report\n./artifacts/report.dup-1"
    )
    assert r.returncode == 0, r
    assert f"MOVED ./artifacts/report -> {DUP1}/report" in r.stdout
    assert f"MOVED ./artifacts/report.dup-1 -> {SAVED}/report.dup-1" in r.stdout
    (repo / RUN / "retries/T1/revert-2.done").unlink()
    move_head(repo)
    r = run_block(repo, ledger)
    lines = r.stdout.splitlines()
    assert (repo / ART / "report").read_text() == "occupant\n"  # base folder first
    assert (repo / ART / "report.dup-1").read_text() == "real name\n"
    assert (repo / DUP1 / "report").read_text() == "second\n"  # kept, never overwritten
    assert lines.count("UNMOVED-CLASH ./artifacts/report") == 1, lines


def test_symlink_artifact_moves_back_as_a_symlink(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, f"{ART}/target.log", "t\n")
    (repo / ART / "link.log").symlink_to("target.log")
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/link.log")
    assert r.returncode == 0 and (repo / SAVED / "link.log").is_symlink(), r
    (repo / RUN / "retries/T1/revert-2.done").unlink()
    move_head(repo)
    r = run_block(repo, ledger)
    assert "UNMOVED ./artifacts/link.log" in r.stdout.splitlines(), r.stdout
    assert (repo / ART / "link.log").is_symlink()


def test_failed_moveback_is_named_on_stdout(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, f"{SAVED}/sub/x.log", "saved\n")
    put(repo, f"{ART}/sub", "a file where the directory must be\n")
    move_head(repo)
    r = run_block(repo, ledger)
    assert r.returncode == 2
    assert "UNMOVED-CLASH ./artifacts/sub/x.log" in r.stdout.splitlines(), r.stdout
    assert (repo / SAVED / "sub/x.log").read_text() == "saved\n"


def test_symlinked_parent_never_moves_a_file_across_the_package(tmp_path):
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "f.txt").write_text("outside\n")
    repo, ledger, _ = setup(tmp_path)
    (repo / ART).mkdir(parents=True)
    (repo / ART / "linkdir").symlink_to(outside, target_is_directory=True)
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/linkdir/f.txt")  # forward
    assert (outside / "f.txt").read_text() == "outside\n"
    assert not (repo / SAVED / "linkdir/f.txt").exists()
    (repo / RUN / "retries/T1/revert-2.done").unlink()  # a crashed run: never finished
    put(repo, f"{SAVED}/linkdir/deep/f.txt", "saved\n")  # move-back
    move_head(repo)
    r = run_block(repo, ledger)
    assert "UNMOVED-CLASH ./artifacts/linkdir/deep/f.txt" in r.stdout.splitlines(), (
        r.stdout
    )
    assert sorted(p.name for p in outside.iterdir()) == [
        "f.txt"
    ]  # nothing created behind the link


def test_forward_move_never_writes_through_a_symlinked_save_folder(tmp_path):
    outside = tmp_path / "outside"
    outside.mkdir()
    repo, ledger, _ = setup(tmp_path)
    (repo / RUN / "retries/T1").mkdir(parents=True, exist_ok=True)
    (repo / SAVED).symlink_to(
        outside, target_is_directory=True
    )  # artifacts-2 -> outside
    art(repo, "t.log", "cited\n")
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/t.log")
    assert r.returncode == 0, r
    assert list(outside.iterdir()) == []  # nothing written through the link
    assert f"MOVED ./artifacts/t.log -> {DUP1}/t.log" in r.stdout
    assert (repo / DUP1 / "t.log").read_text() == "cited\n"


def test_only_numeric_collision_folders_are_read_and_path_is_literal(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, f"{SAVED}.dup-10/a.log", "ten\n")
    put(repo, f"{SAVED}.dup-notes/b.log", "operator backup\n")  # not ours
    put(repo, f"{RUN}/retries/T1/artifacts-20/c.log", "other k\n")
    move_head(repo)
    r = run_block(repo, ledger)
    lines = r.stdout.splitlines()
    assert "UNMOVED ./artifacts/a.log" in lines
    assert not any("b.log" in x or "c.log" in x for x in lines), lines
    assert (repo / f"{SAVED}.dup-notes/b.log").read_text() == "operator backup\n"


def test_done_file_keeps_every_saved_folder(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    art(repo, "t.log", "k\n")
    r = run_block(repo, ledger, ARTIFACTS="./artifacts/t.log")
    assert r.returncode == 0, r
    put(repo, f"{DUP1}/t.log", "dup\n")
    move_head(repo)
    r = run_block(repo, ledger)
    lines = r.stdout.splitlines()
    assert r.returncode == 2
    assert f"ARTIFACTS-KEPT {SAVED}/" in lines and f"ARTIFACTS-KEPT {DUP1}/" in lines, (
        lines
    )
    assert not any(x.startswith("UNMOVED") for x in lines)


def test_nothing_is_lost_or_overwritten_on_moveback(tmp_path):
    repo, ledger, _ = setup(tmp_path)
    put(repo, f"{SAVED}/r", "1\n")
    put(repo, f"{SAVED}/r.dup-1", "2\n")
    put(repo, f"{DUP1}/r", "3\n")
    put(repo, f"{DUP1}/r.dup-1", "4\n")
    art(repo, "r.dup-1", "pre-existing\n")
    move_head(repo)

    def bytes_under(root):
        return sorted(p.read_text() for p in root.rglob("*") if p.is_file())

    before = bytes_under(repo / RUN)
    r = run_block(repo, ledger)
    assert bytes_under(repo / RUN) == before, r.stdout
    assert (repo / ART / "r").read_text() == "1\n"
    assert (repo / ART / "r.dup-1").read_text() == "pre-existing\n"


def test_repo_path_with_glob_chars_and_failglob(tmp_path):
    base = tmp_path / "w[ab]*"
    base.mkdir()
    repo, ledger, _ = setup(base)
    put(repo, f"{SAVED}/a.log", "a\n")
    put(repo, f"{SAVED}.dup-1/y.log", "y\n")
    move_head(repo)
    r = run_block(repo, ledger, BASHOPTS="failglob")
    lines = r.stdout.splitlines()
    assert (
        r.returncode == 2
        and "UNMOVED ./artifacts/a.log" in lines
        and "UNMOVED ./artifacts/y.log" in lines
    ), r


# --- restored-parent-symlink containment (deletion must not cross a restored symlink) ---
def _cached(repo):
    return git(repo, "ls-files", "-s").stdout


def _swap_link_for_dir(repo, rel, victim_rel):
    """Attempt: tracked-at-Q0 symlink ``rel`` becomes a real dir holding an attempt-only file."""
    (repo / rel).unlink()
    put(repo, f"{rel}/{victim_rel}", "attempt\n")


def _assert_contained(r, repo, link, outside, victim, cached, q0):
    lines = r.stdout.splitlines()
    assert r.returncode == 0 and "DONE" in lines, r
    assert (outside / victim).read_text() == "outside victim\n"  # bytes unchanged
    assert not any(x.startswith(f"DELETED {link}/") for x in lines), lines
    assert not any(x.startswith("RESIDUE") for x in lines), lines
    assert (repo / link).is_symlink() and os.readlink(repo / link) == str(outside)
    assert _cached(repo) == cached  # user index untouched
    assert outside_run(repo, q0) == []


@pytest.mark.parametrize("nest", ["link", "a/link"])  # symlink at top / one dir down
@pytest.mark.parametrize(
    "depth", ["", "deep/"]
)  # leaf directly under it / two levels below
def test_restored_parent_symlink_never_deletes_outside_file(tmp_path, nest, depth):
    outside = tmp_path / "outside"
    (outside / "deep").mkdir(parents=True)
    (outside / depth / "victim.txt").write_text(
        "outside victim\n"
    )  # same name as attempt file

    def prep(repo):
        (repo / nest).parent.mkdir(parents=True, exist_ok=True)
        (repo / nest).symlink_to(outside, target_is_directory=True)

    repo, ledger, q0 = setup(tmp_path, prep=prep)
    _swap_link_for_dir(repo, nest, f"{depth}victim.txt")
    cached = _cached(repo)
    r = run_block(repo, ledger)
    assert f"RESTORED {nest}" in r.stdout.splitlines(), (
        r.stdout
    )  # restore did happen first
    _assert_contained(r, repo, nest, outside, f"{depth}victim.txt", cached, q0)


@pytest.mark.parametrize("kind", ["dangling", "file"])
def test_restored_dangling_or_file_symlink_parent_not_deleted_through(tmp_path, kind):
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "o.txt").write_text("outside victim\n")
    target = outside / "missing" if kind == "dangling" else outside / "o.txt"

    def prep(repo):
        (repo / "link").symlink_to(target)

    repo, ledger, q0 = setup(tmp_path, prep=prep)
    _swap_link_for_dir(repo, "link", "victim.txt")
    r = run_block(repo, ledger)
    lines = r.stdout.splitlines()
    assert r.returncode == 0 and "DONE" in lines, r
    assert os.readlink(repo / "link") == str(target)
    assert not any(x.startswith("DELETED link/") for x in lines), (
        lines
    )  # no false DELETED
    assert (outside / "o.txt").read_text() == "outside victim\n"
    assert not (outside / "missing").exists()


@pytest.mark.parametrize("kind", ["file", "dir"])
@pytest.mark.parametrize("parent", ["", "newdir/"])
def test_attempt_only_symlink_leaf_still_unlinked_in_worktree(tmp_path, kind, parent):
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "o.txt").write_text("outside\n")
    repo, ledger, q0 = setup(tmp_path)
    leaf = repo / f"{parent}evil"
    leaf.parent.mkdir(parents=True, exist_ok=True)
    leaf.symlink_to(outside / "o.txt" if kind == "file" else outside)
    r = run_block(repo, ledger)
    lines = r.stdout.splitlines()
    assert r.returncode == 0 and f"DELETED {parent}evil" in lines and "DONE" in lines, r
    assert not leaf.is_symlink() and not leaf.exists()  # the link itself is gone
    assert (
        outside / "o.txt"
    ).read_text() == "outside\n"  # its target was never touched
    assert outside_run(repo, q0) == []


def test_restored_parent_symlink_contained_in_linked_worktree(tmp_path):
    main = make_repo(tmp_path)
    put(main, "shared/victim.txt", "outside victim\n")  # the main worktree's own file
    git(main, "add", "shared")
    git(main, "commit", "-q", "-m", "shared")
    wt = main / ".dev/worktrees/wt"
    git(main, "worktree", "add", "-q", str(wt), "-b", "wtbranch")
    (wt / RUN / "retries/T1").mkdir(parents=True)
    ledger = wt / RUN / "progress.md"
    ledger.write_text(
        "# implement ledger — source: notes.md — created: 2026-10-22T00:00:00Z\n"
    )
    (wt / "link").symlink_to(main / "shared", target_is_directory=True)  # aims at main
    (wt / RUN / "retries/T1/q0-head").write_text(git(wt, "rev-parse", "HEAD").stdout)
    (wt / RUN / "retries/T1/review-2.md").write_text("verdict: missing\n")
    q0 = snapshot(wt)
    pin(wt, q0)
    write_ledger(ledger, "1", q0)
    _swap_link_for_dir(wt, "link", "victim.txt")
    main_before, cached = snapshot(main), _cached(wt)
    r = run_block(main, ledger, cwd=main)
    assert r.returncode == 0 and "DONE" in r.stdout.splitlines(), r
    assert (main / "shared/victim.txt").read_text() == "outside victim\n"
    assert not any(x.startswith("DELETED link/") for x in r.stdout.splitlines())
    assert os.readlink(wt / "link") == str(main / "shared")
    assert snapshot(main) == main_before and _cached(wt) == cached
    assert outside_run(wt, q0) == []


def test_symlink_to_tracked_dir_does_not_destroy_the_target(tmp_path):
    # Q0: link -> real (inside the worktree); the attempt replaces link by a directory
    # holding an attempt-only victim.txt. Deleting it after the restore would remove
    # the tracked real/victim.txt through the restored link.
    def prep(repo):
        put(repo, "real/victim.txt", "tracked\n")
        (repo / "link").symlink_to("real", target_is_directory=True)

    repo, ledger, q0 = setup(tmp_path, prep=prep)
    _swap_link_for_dir(repo, "link", "victim.txt")
    r = run_block(repo, ledger)
    lines = r.stdout.splitlines()
    assert r.returncode == 0 and "DONE" in lines, r
    assert not any(x.startswith("RESIDUE") for x in lines), lines
    assert (repo / "real/victim.txt").read_text() == "tracked\n"
    assert os.readlink(repo / "link") == "real"
    assert outside_run(repo, q0) == []


def test_restored_file_ancestor_reports_no_false_delete(tmp_path):
    # Q0: `a` is a file; the attempt turns it into a directory holding a/x. Restoring
    # `a` removes a/x, so nothing is left to delete and no DELETED line may claim one.
    def prep(repo):
        put(repo, "a", "q0 file\n")

    repo, ledger, q0 = setup(tmp_path, prep=prep)
    (repo / "a").unlink()
    put(repo, "a/x", "attempt\n")
    r = run_block(repo, ledger)
    lines = r.stdout.splitlines()
    assert r.returncode == 0 and "DONE" in lines and "RESTORED a" in lines, r
    assert "DELETED a/x" not in lines, lines
    assert (repo / "a").read_text() == "q0 file\n"
    assert outside_run(repo, q0) == []


def test_spool_survives_the_revert(tmp_path, repo):  # noqa: F811
    """A spool file written before the Q0 snapshot is in no tree and no revert."""

    def spool_files(made):
        return {p: p.read_bytes() for p in (made / ".dev/evidence").rglob("*.log")}

    def prep(made):
        os.chdir(made)  # capture works on the repository of the current directory
        done = repo.run(
            "capture", "--kind", "command", "--out", f"{RUN}/t0.md", "--owner", SLUG,
            "--", "echo", "before q0",
        )  # fmt: skip
        assert done.exit_code == 0, done.output

    made, ledger, q0 = setup(tmp_path, prep=prep)
    before = spool_files(made)
    assert list(before.values()) == [b"before q0\n"]
    put(made, "a.txt", "attempt\n")
    r = run_block(made, ledger)
    assert r.returncode == 0, r
    assert spool_files(made) == before
    assert ".dev/evidence" not in r.stdout
    assert ".dev/evidence" not in git(made, "ls-tree", "-r", "--name-only", q0).stdout
