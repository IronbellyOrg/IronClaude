"""Record-level tests T-D1..T-D5 for the L2 pre-push hook (issue #441).

Spec FR-003, FR-004, FR-006, FR-009/FR-010, FR-022 and source section 10.1.
The hook runs directly (as git runs it) from a temporary hooks directory, with
a stub identity selector that prints fixed bytes, so each case pins one actor
and one record stream without a git repository.
"""

import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
HOOK = REPO / "src/superclaude/hooks/scripts/launch-level-pre-push.sh"
SELECTOR = REPO / "src/superclaude/hooks/scripts/launch-job-identity.sh"
P = "launch-level pre-push:"
A = "a" * 40
Z = "0" * 40
ORDINARY = '{"status": "ordinary"}\n'
RELEASED = '{"status": "ordinary", "reason": "released"}\n'
GOVERNED = '{"status": "governed", "session_id": "old"}\n'
UNKNOWN = '{"status": "unknown"}\n'
PROTECTED = f"refs/heads/feature {A} refs/heads/main {Z}\n"
OTHER = f"refs/heads/feature {A} refs/heads/feature {Z}\n"


def refused_governed(ref):
    return (
        f"{P} L2-PROTECTED: a governed launch session may not push to {ref}; the "
        "whole push was refused. A person releases the session as the claim's "
        "launch result describes.\n"
    )


def refused_unknown(ref, why="identity unknown"):
    return (
        f"{P} L2-UNKNOWN: could not classify this push ({why}) and it targets "
        f"{ref}; the whole push was refused, and pushes to other refs are allowed."
    )


def malformed(n, check):
    return (
        f"{P} L2-MALFORMED: git sent pre-push record {n} that this hook cannot "
        f"read ({check}); the whole push was refused.\n"
    )


class Hook:
    """A hooks directory holding the hook, its data file and a stub selector."""

    def __init__(self, tmp):
        self.tmp = tmp
        self.home = tmp / "home"
        self.uvdir = tmp / "uv"
        self.uvdir.mkdir()
        hooks = self.home / ".claude/hooks"
        hooks.mkdir(parents=True)
        # The level record of the governed session the stub selector names: a governed
        # session whose record is missing or unreadable now fails closed (issue 1143).
        sessions = self.home / ".claude/state/launch-level/sessions"
        sessions.mkdir(parents=True)
        (sessions / "old").write_text("worktree\n")
        (sessions / "old").chmod(0o600)
        self.out = tmp / "selector-out"
        self.selector = hooks / "launch-job-identity.sh"
        self.selector.write_text(f"#!/bin/sh\nexec /bin/cat '{self.out}'\n")
        self.selector.chmod(0o755)
        self.dir = tmp / "git-hooks"
        self.dir.mkdir()
        self.path = self.dir / "pre-push"
        shutil.copyfile(HOOK, self.path)
        self.path.chmod(0o755)
        data = self.dir / "pre-push.launch-level"
        data.write_text(f"{self.home}\n{self.uvdir}\n")
        data.chmod(0o600)
        self.actor(ORDINARY)

    def actor(self, line):
        self.out.write_bytes(line.encode())

    def run(self, records, args=("origin", "https://example.invalid/r.git"), cwd=None):
        return subprocess.run(
            [str(self.path), *args],
            input=records.encode(),
            capture_output=True,
            cwd=cwd or self.tmp,
            timeout=20,
        )

    def real_other(self):
        """Issue 1169: a real repository with one commit of a plain file, built once.

        Returns (records, repo): a push record that creates refs/heads/feature at that
        commit, and the directory to run the hook from. A governed push now runs the
        path stage, which lists the pushed paths with git, so the synthetic id A (and a
        directory that is not a repository) is refused L2-PATHS-UNKNOWN.
        """
        repo = self.tmp / "repo"
        if not repo.exists():
            env = {
                "HOME": str(self.tmp / "build-home"),
                "PATH": os.environ["PATH"],
                "GIT_CONFIG_GLOBAL": "/dev/null",
                "GIT_CONFIG_SYSTEM": "/dev/null",
                "GIT_CONFIG_NOSYSTEM": "1",
                "GIT_AUTHOR_NAME": "t",
                "GIT_AUTHOR_EMAIL": "t@example.invalid",
                "GIT_AUTHOR_DATE": "2026-01-01T00:00:00Z",
                "GIT_COMMITTER_NAME": "t",
                "GIT_COMMITTER_EMAIL": "t@example.invalid",
                "GIT_COMMITTER_DATE": "2026-01-01T00:00:00Z",
            }
            (self.tmp / "build-home").mkdir()
            repo.mkdir()
            (repo / "a.txt").write_text("a\n")
            for cmd in (
                ["init", "-q", "--template="],
                ["add", "a.txt"],
                ["commit", "-q", "-m", "x"],
            ):
                subprocess.run(
                    ["/usr/bin/git", *cmd],
                    cwd=repo,
                    env=env,
                    check=True,
                    capture_output=True,
                )
        oid = subprocess.run(
            ["/usr/bin/git", "rev-parse", "HEAD"],
            cwd=repo,
            env={"PATH": os.environ["PATH"], "GIT_CONFIG_GLOBAL": "/dev/null"},
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
        # The claim's record of the exclude files for this worktree (the repository has no
        # .git/info/exclude and the pinned HOME has no global excludes file).
        key = hashlib.sha256(str(repo.resolve()).encode()).hexdigest()[:16]
        baseline = self.dir / f"pre-push.launch-level.exclude-{key}"
        baseline.write_text(
            "info-exclude absent\n"
            f"excludes-file {self.home}/.config/git/ignore absent\n"
        )
        baseline.chmod(0o644)
        return f"refs/heads/feature {oid} refs/heads/feature {Z}\n", repo

    def bare_remote(self):
        """Issue 1622: a real, empty bare repository, as the push URL of a new-branch stream.

        A governed push of a new branch asks the push URL (the hook's second argument) for its
        refs with git ls-remote, so a test that streams one passes this path instead of the
        default address of ``run``, which no test may resolve (it is a network name).
        """
        path = self.tmp / "remote.git"
        if not path.exists():
            subprocess.run(
                ["/usr/bin/git", "init", "-q", "--bare", str(path)],
                check=True,
                capture_output=True,
                env={"PATH": os.environ["PATH"], "GIT_CONFIG_GLOBAL": "/dev/null"},
            )
        return str(path)


@pytest.fixture
def hook(tmp_path):
    return Hook(tmp_path)


def outcome(result):
    return result.returncode, result.stdout.decode(), result.stderr.decode()


@pytest.mark.parametrize("gone", ["missing", "empty", "symlink"])
def test_governed_session_with_an_unusable_record_pushes_nothing(hook, gone):
    # The selector named the session governed, but its record cannot be used now: fail
    # closed (issue 1143), every ref refused, not only the protected ones.
    hook.actor(GOVERNED)
    record = hook.home / ".claude/state/launch-level/sessions/old"
    record.unlink()
    if gone == "empty":
        record.write_text("")
    elif gone == "symlink":
        record.symlink_to(hook.out)
    result = hook.run(OTHER.rstrip("\n"))
    assert result.returncode == 1
    assert "L2-OFF-BRANCH" in result.stderr.decode()


# --- T-D1: selector bytes map to ordinary, governed and unknown --------------
def test_td1_real_identify_bytes_are_ordinary(tmp_path):
    home = tmp_path / "fresh"
    home.mkdir(mode=0o700)
    env = {
        "HOME": str(home),
        "PATH": os.environ["PATH"],
        "UV_PYTHON": sys.executable,
        "UV_PYTHON_DOWNLOADS": "never",
    }
    result = subprocess.run(
        ["/bin/bash", str(SELECTOR), "identify"],
        env=env,
        capture_output=True,
        text=True,
        timeout=20,
    )
    assert (result.returncode, result.stdout) == (0, ORDINARY)


@pytest.mark.parametrize(
    "line, expected",
    [
        (ORDINARY, (0, "", "")),
        (RELEASED, (0, "", "")),
        (GOVERNED, (1, "", refused_governed("refs/heads/main"))),
    ],
)
def test_td1_actor_mapping(hook, line, expected):
    hook.actor(line)
    assert outcome(hook.run(PROTECTED)) == expected
    # Issue 1169 (t1-baseline.md, test_td1_actor_mapping row GOVERNED): a governed push now
    # runs the path stage, which refuses the synthetic id A with L2-PATHS-UNKNOWN. The push of
    # a real commit to a non-protected ref is still allowed for every actor.
    # Issue 1622: that stream is a new branch, so its push URL (the second argument) is asked for
    # its refs; the path of a local bare repository stands in for the default network address.
    records, repo = hook.real_other()
    args = ("origin", hook.bare_remote())
    assert outcome(hook.run(records, args, cwd=repo)) == (0, "", "")


@pytest.mark.parametrize("line", [UNKNOWN, '{"status":"ordinary"}\n', ORDINARY * 2, ""])
def test_td1_unknown_mapping(hook, line):
    hook.actor(line)
    code, out, err = outcome(hook.run(PROTECTED))
    assert (code, out) == (1, "")
    assert err.splitlines()[0] == refused_unknown("refs/heads/main")
    assert outcome(hook.run(OTHER)) == (0, "", "")


# --- T-D2: malformed records refuse the whole push ----------------------------
HEX = "object id is not 40 or 64 lowercase hex"
MALFORMED = [
    (f"refs/heads/x {A} refs/heads/main\n", "fewer than three spaces"),
    (f"refs/heads/x {'g' * 40} refs/heads/main {Z}\n", HEX),
    (f"refs/heads/x {A} refs/heads/main {'A' * 40}\n", HEX),
    (f"refs/heads/x {A}  {Z}\n", "empty field"),
    (f"refs/heads/x {A} refs/heads/main {Z}\r\n", "tab, CR or NUL"),
]
THREE = MALFORMED[0][0]


@pytest.mark.parametrize("actor", [GOVERNED, UNKNOWN])
@pytest.mark.parametrize("record, check", MALFORMED)
def test_td2_malformed_record(hook, actor, record, check):
    hook.actor(actor)
    assert outcome(hook.run(record)) == (2, "", malformed(1, check))
    # A malformed record after a valid unprotected one still refuses the push.
    assert outcome(hook.run(OTHER + record)) == (2, "", malformed(2, check))


# --- T-D3: ordinary exits without reading stdin -------------------------------
def test_td3_ordinary_does_not_read_stdin(hook):
    proc = subprocess.Popen(
        [str(hook.path), "origin", "url"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=hook.tmp,
    )
    try:
        # stdin stays open and empty: a hook that read it would block here.
        assert proc.wait(timeout=15) == 0
        assert proc.stdout.read() == b"" and proc.stderr.read() == b""
    finally:
        proc.kill()
        proc.wait()
        for stream in (proc.stdin, proc.stdout, proc.stderr):
            stream.close()
    # A malformed stream is never read either.
    assert outcome(hook.run(THREE)) == (0, "", "")


# --- T-D4: a final line without LF is still parsed ----------------------------
def test_td4_final_line_without_newline(hook):
    hook.actor(GOVERNED)
    assert outcome(hook.run(PROTECTED.rstrip("\n"))) == (
        1,
        "",
        refused_governed("refs/heads/main"),
    )
    # Issue 1169 (t1-baseline.md, test_td4_final_line_without_newline row): the governed push
    # of the synthetic id A now meets the path stage and is refused L2-PATHS-UNKNOWN, so the
    # unterminated final line is parsed here from a real commit, which is allowed.
    # Issue 1622: a new-branch stream, so the second argument is the push URL (a local bare repository).
    records, repo = hook.real_other()
    args = ("origin", hook.bare_remote())
    assert outcome(hook.run(records.rstrip("\n"), args, cwd=repo)) == (0, "", "")
    last = THREE.rstrip("\n")
    expected = (2, "", malformed(2, "fewer than three spaces"))
    assert outcome(hook.run(OTHER + last)) == expected


# Issue 1169 (t1-baseline.md inventory, the governed OTHER rows): the path stage cannot judge a
# synthetic object id from a folder that is not a repository, so a governed push is refused and
# an ordinary or unknown actor is not (they never reach the stage).
def test_governed_synthetic_object_is_refused_by_the_path_stage(hook):
    hook.actor(GOVERNED)
    assert outcome(hook.run(OTHER)) == (
        1,
        "",
        f"{P} L2-PATHS-UNKNOWN: could not list the pushed paths (git failed); the whole push "
        "was refused. A person reviews and pushes.\n",
    )
    for actor in (ORDINARY, UNKNOWN):
        hook.actor(actor)
        assert outcome(hook.run(OTHER)) == (0, "", "")


# --- T-D5: the hook writes no file --------------------------------------------
def listing(root):
    rows = []
    for p in [root, *root.rglob("*")]:
        st = p.lstat()
        rows.append((str(p.relative_to(root)), st.st_mode, st.st_size, st.st_mtime_ns))
    return sorted(rows)


def test_td5_hook_writes_no_file(hook):
    for actor in (ORDINARY, GOVERNED, UNKNOWN):
        hook.actor(actor)
        before = listing(hook.tmp)
        for records in (PROTECTED, OTHER, THREE, ""):
            hook.run(records)
        assert listing(hook.tmp) == before


# --- FR-009/FR-010: arguments are ignored for updates, including option-like names ---------
URL_ARGS = [("--force", "-x"), ("-o", "--no-verify"), ("--", "--delete"), ()]


@pytest.mark.parametrize("args", URL_ARGS)
def test_option_named_remote_and_args_are_ignored_for_updates(hook, args):
    # Issue 1622: the arguments are ignored for every record but a new branch, whose second argument
    # is the push URL (the test below). The rows here are not new-branch records: a push to a
    # protected ref, a malformed stream, and an ordinary actor.
    for actor, records, expected in [
        (ORDINARY, PROTECTED, (0, "", "")),
        (GOVERNED, PROTECTED, (1, "", refused_governed("refs/heads/main"))),
        (UNKNOWN, THREE, (2, "", malformed(1, "fewer than three spaces"))),
    ]:
        hook.actor(actor)
        assert outcome(hook.run(records, args)) == expected


def test_new_branch_record_reads_the_push_url_argument(hook):
    # A new-branch record no longer ignores its arguments: the second one is the push URL. An empty
    # one or one that starts with a dash is refused for every one of the four argument tuples above
    # (the empty tuple included); a real local bare repository is allowed. (Issue 1169 row
    # (GOVERNED, OTHER): this was the third row of the old test; the stream is a real commit.)
    other, repo = hook.real_other()
    hook.actor(GOVERNED)
    why = "the push address is empty or starts with a dash"
    refused = (
        1,
        "",
        f"{P} L2-PATHS-UNKNOWN: could not list the pushed paths ({why}); the whole push was "
        "refused. A person reviews and pushes.\n",
    )
    for args in URL_ARGS:
        assert outcome(hook.run(other, args, cwd=repo)) == refused, args
    assert outcome(hook.run(other, ("origin", hook.bare_remote()), cwd=repo)) == (
        0,
        "",
        "",
    )
