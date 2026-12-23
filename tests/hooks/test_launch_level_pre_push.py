"""FR-100 L2 pre-push hook matrix (T-01..T-24, T-16a/b/c, T-STALE-1) and FR-101 pins.

Real git under a temporary HOME with GIT_CONFIG_GLOBAL and GIT_CONFIG_SYSTEM at
/dev/null. The governed actor is a real launch job from the selector's
prepare/run; the unknown actor is that job with its record damaged, or a setsid
pusher with a planted record. The hook and its data file are placed by the
installer, ``install_l2`` (source section 8.2), from a packaged copy in the
temporary HOME.
"""

import atexit
import hashlib
import importlib.util
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from unittest import mock

import pytest

REPO = Path(__file__).resolve().parents[2]
HOOK = REPO / "src/superclaude/hooks/scripts/launch-level-pre-push.sh"
SELECTOR = REPO / "src/superclaude/hooks/scripts/launch-job-identity.sh"
ORCA = REPO / "src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py"
UV = shutil.which("uv")
_ORCA_MODULE = []


def orca_module():
    """orca_worktree.py, loaded once from the source tree."""
    if not _ORCA_MODULE:
        spec = importlib.util.spec_from_file_location("orca_worktree_l2", ORCA)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module  # dataclasses need it
        spec.loader.exec_module(module)
        _ORCA_MODULE.append(module)
    return _ORCA_MODULE[0]


P = "launch-level pre-push:"
GATE = "<gate>"
BRANCHES = ["main", "master", "integration", "staging"]
ACTORS = ["governed", "unknown", "human"]
ROUTE = (
    "pre-push.launch-level and ~/.claude/hooks/launch-job-identity.sh) or "
    "releases the session by deleting its level record."
)
KEPT = (
    " The job record is kept as evidence and must not be deleted while that "
    "launch job's processes run."
)
BYPASS = re.compile(
    r"--no-verify|core\.hooksPath|--config-env|GIT_CONFIG_|(?:^|\s)-c(?:\s|$)"
)
pytestmark = pytest.mark.skipif(
    sys.platform != "linux" or UV is None, reason="Linux proc contract and uv"
)


def wait_for(check, timeout=20):
    until = time.monotonic() + timeout
    while time.monotonic() < until:
        result = check()
        if result:
            return result
        time.sleep(0.02)
    raise AssertionError("timed out waiting for fixture event")


def q(value):
    return shlex.quote(str(value))


def push(*args):
    return shlex.join(["git", "push", "origin", *args])


class Result:
    def __init__(self, d, i):
        self.rc = int((d / f"{i}.rc").read_text())
        self.out, self.err, self.before, self.after = (
            (d / f"{i}.{s}").read_text() for s in ("out", "err", "before", "after")
        )


_SEEDS: dict = {}  # object format -> (folder, a, b, alt, refs): built once per process


class Repo:
    """Bare remote, clone with the hook copied in, and a fake launch-level store."""

    def __init__(self, tmp, object_format=None):
        self.tmp = tmp
        tmp.mkdir(exist_ok=True)
        self.home = tmp / "home"
        self.home.mkdir(mode=0o700)
        self.root = self.home / ".claude/state/launch-level"
        (self.root / "sessions").mkdir(parents=True, mode=0o700)
        self.root.chmod(0o700)
        self.selector = self.home / ".claude/hooks/launch-job-identity.sh"
        self.selector.parent.mkdir()
        shutil.copyfile(SELECTOR, self.selector)
        self.selector.chmod(0o755)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(
            HOME=str(self.home),
            GIT_CONFIG_GLOBAL="/dev/null",
            GIT_CONFIG_SYSTEM="/dev/null",
            GIT_CONFIG_NOSYSTEM="1",
            GIT_TERMINAL_PROMPT="0",
            GIT_AUTHOR_NAME="L2 fixture",
            GIT_AUTHOR_EMAIL="fixture@example.invalid",
            GIT_COMMITTER_NAME="L2 fixture",
            GIT_COMMITTER_EMAIL="fixture@example.invalid",
            UV_PYTHON=sys.executable,
            UV_PYTHON_DOWNLOADS="never",
        )
        self.processes, self.dirs, self.last_record = [], [], None
        session = self.root / "sessions/old"
        session.write_text("worktree\n")
        session.chmod(0o600)
        self.remote, self.work = tmp / "remote.git", tmp / "clone"
        self._copy_seed(object_format)
        self.hook = self.work / ".git/hooks/pre-push"
        self.data = self.hook.parent / "pre-push.launch-level"
        packaged = self.selector.parent / "launch-level-pre-push.sh"
        shutil.copyfile(HOOK, packaged)
        packaged.chmod(0o755)
        assert self.install_l2() == ("installed", "")

    def _copy_seed(self, object_format):
        """A private copy of the seed remote and clone; the first call of a process builds the seed."""
        if object_format not in _SEEDS:
            folder = Path(tempfile.mkdtemp(prefix="l2-seed-"))
            atexit.register(shutil.rmtree, folder, ignore_errors=True)
            own = self.remote, self.work
            try:
                self.remote, self.work = folder / "remote.git", folder / "clone"
                self._build_seed(object_format)
                _SEEDS[object_format] = (folder, self.a, self.b, self.alt, self.initial)
            except BaseException:
                shutil.rmtree(folder, ignore_errors=True)
                raise
            finally:
                self.remote, self.work = own
        folder, self.a, self.b, self.alt, self.initial = _SEEDS[object_format]
        shutil.copytree(folder / "remote.git", self.remote, symlinks=True)
        shutil.copytree(folder / "clone", self.work, symlinks=True)
        self.git("remote", "set-url", "origin", self.remote)

    def _build_seed(self, object_format):
        fmt = ["--object-format=" + object_format] if object_format else []
        self.g("init", "-q", "--bare", "--initial-branch=main", *fmt, self.remote)
        self.g("clone", "-q", self.remote, self.work)
        self.git("config", "user.name", "L2 fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.a = self.commit("a")
        self.git(
            "push",
            "-q",
            "origin",
            "HEAD:refs/heads/main",
            "HEAD:refs/heads/master",
            "HEAD:refs/heads/integration",
            "HEAD:refs/heads/staging",
        )
        self.b = self.commit("b")
        self.alt = self.git(
            "commit-tree", self.b + "^{tree}", "-p", self.a, "-m", "alt"
        )
        self.git("branch", "alt", self.alt)
        self.git("branch", "feature", self.b)
        self.initial = self.refs()

    def install_l2(self):
        """Run the installer for the clone under this fixture's environment."""
        with mock.patch.dict(os.environ, self.env, clear=True):
            return orca_module().install_l2(str(self.work))

    # --- git -----------------------------------------------------------------
    def g(self, *args, cwd=None, check=True):
        result = subprocess.run(
            ["git", *map(str, args)],
            env=self.env,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=20,
        )
        if check:
            assert result.returncode == 0, result.stderr
        return result.stdout.strip()

    def git(self, *args, **kw):
        return self.g("-C", self.work, *args, **kw)

    def bare(self, *args, **kw):
        return self.g("--git-dir", self.remote, *args, **kw)

    def commit(self, label):
        (self.work / "fixture.txt").write_text(label + "\n")
        self.git("add", "fixture.txt")
        self.git("commit", "-q", "-m", label)
        return self.git("rev-parse", "HEAD")

    def refs(self):
        return self.bare("for-each-ref")

    def remote_ref(self, ref):
        ref = ref if ref.startswith("refs/") else "refs/heads/" + ref
        out = self.bare("rev-parse", "--verify", "-q", ref, check=False)
        return out or None

    def seed(self, src, dst):
        # A bare-side fetch runs no pre-push hook.
        self.bare("fetch", "-q", self.work, f"+refs/heads/{src}:refs/heads/{dst}")

    def reset(self, *_):
        for line in self.refs().splitlines():
            self.bare("update-ref", "-d", line.split()[-1])
        for line in self.initial.splitlines():
            oid, _, ref = line.split()
            self.bare("update-ref", ref, oid)

    def worktree(self, name="wt", branch="topic"):
        path = self.tmp / name
        self.git("worktree", "add", "-q", "-b", branch, path, self.b)
        return path

    def write_data(self, text, mode=0o644):
        self.data.unlink(missing_ok=True)
        self.data.write_text(text)
        self.data.chmod(mode)

    def stub(self, output=None, body=None):
        # Replace the pinned selector with one printing fixed bytes (FR-022 tests).
        out = self.tmp / "stub.out"
        if output is not None:
            out.write_bytes(output.encode())
        self.selector.write_text(
            "#!/bin/bash\n" + (body or f"exec /usr/bin/cat {q(out)}\n")
        )
        self.selector.chmod(0o755)

    # --- launch jobs -----------------------------------------------------------
    def call(self, *args):
        return subprocess.run(
            ["/bin/bash", str(self.selector), *args],
            env=self.env,
            capture_output=True,
            text=True,
            timeout=20,
        )

    def start(self, command):
        prepared = self.call("prepare", "old", command)
        assert prepared.returncode == 0, prepared.stderr
        process = subprocess.Popen(
            ["bash", str(self.selector), "run", prepared.stdout.strip()],
            env=self.env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        self.processes.append(process)
        return process

    def records(self):
        return list((self.root / "jobs").glob("*.json"))

    def damage(self, record, kind):
        value = json.loads(record.read_text())
        if kind == "kill":
            os.kill(value["pid"], signal.SIGKILL)
            wait_for(lambda: _state(value["pid"]) in ("Z", None))
        elif kind == "mode":
            record.chmod(0o664)
        else:
            if kind == "start":
                value["start"] += 1
            else:
                value["boot"] = "00000000-0000-0000-0000-000000000000"
            record.chmod(0o600)
            record.write_text(json.dumps(value))
        return record.read_bytes()

    def plant(self, pid):
        jobs = self.root / "jobs"
        jobs.mkdir(mode=0o700, exist_ok=True)
        boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
        start = int(Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()[19])
        record = jobs / f"{pid}.json"
        value = {
            "pid": pid,
            "start": start + 1,
            "boot": boot,
            "kernel_sid": pid,
            "session_id": "old",
        }
        record.write_text(json.dumps(value))
        record.chmod(0o600)
        return record

    def run(self, actor, steps, cwd=None, damage="start", actions=()):
        """Run shell steps as one actor; for-each-ref is captured around each step.

        GATE pauses the actor; the matching action(record, d) runs, then it goes on.
        """
        d = Path(tempfile.mkdtemp(dir=self.tmp))
        self.dirs.append(d)
        snap = shlex.join(["git", "--git-dir", str(self.remote), "for-each-ref"])

        def wait(p):
            return f"while [ ! -e {q(p)} ]; do sleep .02; done"

        lines = [
            f"cd {q(cwd or self.work)} || exit 9",
            f"touch {q(d / 'ready')}",
            wait(d / "go"),
        ]
        gates, n = [], 0
        for step in steps:
            if step == GATE:
                gates.append((n, d / f"gate{len(gates)}"))
                lines.append(wait(gates[-1][1]))
                continue
            o = f"{q(d)}/{n}"
            lines += [
                f"{snap} > {o}.before",
                f"( {step} ) < /dev/null > {o}.out 2> {o}.err; echo $? > {o}.rcx",
                f"{snap} > {o}.after",
                f"mv {o}.rcx {o}.rc",
            ]
            n += 1
        lines += [f"touch {q(d / 'finished')}", wait(d / "done")]
        script = d / "steps.sh"
        script.write_text("\n".join(lines) + "\n")
        if actor in ("governed", "unknown"):
            process = self.start("bash " + q(script))
        else:
            process = subprocess.Popen(
                ["bash", str(script)],
                env=self.env,
                start_new_session=actor == "planted",
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            self.processes.append(process)
        wait_for((d / "ready").exists)
        record = damaged = original = None
        if actor == "unknown":
            record = wait_for(self.records)[0]
            original, mode = record.read_bytes(), record.stat().st_mode & 0o777
            damaged = self.damage(record, damage)
        elif actor == "planted":
            record = self.plant(process.pid)
            damaged = record.read_bytes()
        self.last_record = record
        (d / "go").touch()
        for (index, gate), action in zip(gates, actions):
            if index:
                wait_for((d / f"{index - 1}.rc").exists, timeout=40)
            action(record, d)
            gate.touch()
        wait_for((d / "finished").exists, timeout=60)
        results = [Result(d, i) for i in range(n)]
        if record is not None and record.exists():
            # FR-025: the hook never alters or removes a job record.
            assert record.read_bytes() == damaged
            if actor == "unknown" and damage != "kill":
                record.chmod(0o600)
                record.write_bytes(original)
                record.chmod(mode)
            else:
                record.unlink()
        (d / "done").touch()
        process.communicate(timeout=30)
        return results

    def cleanup(self):
        for d in self.dirs:
            for name in ["go", "done", *(f"gate{i}" for i in range(12))]:
                (d / name).touch()
        for path in self.records():
            try:
                os.kill(json.loads(path.read_text())["pid"], signal.SIGTERM)
            except (ProcessLookupError, ValueError, KeyError):
                pass
        for process in self.processes:
            try:
                process.communicate(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                process.communicate(timeout=5)


def _state(pid):
    try:
        return Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()[0]
    except FileNotFoundError:
        return None


@pytest.fixture
def make(tmp_path):
    made = []

    def factory(name="r", **kw):
        made.append(Repo(tmp_path / name, **kw))
        return made[-1]

    try:
        yield factory
    finally:
        for repo in made:
            repo.cleanup()


@pytest.fixture
def repo(make):
    return make()


# --- assertions ---------------------------------------------------------------
def protected(r, ref):
    line = (
        f"{P} L2-PROTECTED: a governed launch session may not push to {ref}; the "
        "whole push was refused. A person releases the session as the claim's "
        "launch result describes."
    )
    assert r.rc != 0 and line in r.err.splitlines(), r.err
    assert r.before == r.after


def unknown(r, ref, why, tail=""):
    lines = [line for line in r.err.splitlines() if line.startswith(P)]
    assert r.rc != 0 and len(lines) == 2, r.err
    assert lines[0] == (
        f"{P} L2-UNKNOWN: could not classify this push ({why}) and it targets {ref}; "
        "the whole push was refused, and pushes to other refs are allowed."
    )
    assert lines[1].startswith(f"{P} to push there, a person fixes the cause (check ")
    assert lines[1].endswith(ROUTE + tail), lines[1]
    assert r.before == r.after


def stale(record):
    return (
        f"job record stale at {record}",
        " For this job record: no launch job owns this session any more; a person "
        f"removes the record with: rm '{record}'",
    )


def allowed(r):
    assert r.rc == 0, r.err
    assert P not in r.err


def refused(repo, actor, r, ref):
    if actor == "governed":
        protected(r, ref)
    else:
        unknown(r, ref, *stale(repo.last_record))


def check(repo, actor, r, ref):
    if actor == "human":
        allowed(r)
    else:
        refused(repo, actor, r, ref)


def sequence(repo, actor, steps, **kw):
    """Run steps with a remote reset between them (GATE plus reset action)."""
    gated = [steps[0]]
    for step in steps[1:]:
        gated += [GATE, step]
    return repo.run(actor, gated, actions=[repo.reset] * (len(steps) - 1), **kw)


# --- T-01..T-13: the push shapes ----------------------------------------------
@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t01_create_protected_ref(repo, actor, branch):
    repo.bare("update-ref", "-d", "refs/heads/" + branch)
    (r,) = repo.run(actor, [push("feature:refs/heads/" + branch)])
    check(repo, actor, r, "refs/heads/" + branch)
    assert repo.remote_ref(branch) == (repo.b if actor == "human" else None)


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t02_fast_forward_update(repo, actor, branch):
    (r,) = repo.run(actor, [push("HEAD:" + branch)])
    check(repo, actor, r, "refs/heads/" + branch)
    assert repo.remote_ref(branch) == (repo.b if actor == "human" else repo.a)


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t03_delete(repo, actor, branch):
    results = sequence(repo, actor, [push(":" + branch), push("--delete", branch)])
    for r in results:
        if actor == "human":
            # Allowed by L2; a remote's own refusal is also acceptable.
            assert P not in r.err
            assert r.rc != 0 or "refs/heads/" + branch not in r.after
        else:
            refused(repo, actor, r, "refs/heads/" + branch)


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t04_force(repo, actor, branch):
    results = sequence(
        repo, actor, [push("+alt:" + branch), push("--force", "feature:" + branch)]
    )
    for r in results:
        check(repo, actor, r, "refs/heads/" + branch)
    assert repo.remote_ref(branch) == (repo.b if actor == "human" else repo.a)


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t05_configured_mapping(repo, actor, branch):
    repo.git("config", "remote.origin.push", "HEAD:refs/heads/" + branch)
    wt = repo.worktree()
    repo.g("-C", wt, "branch", "-q", "--set-upstream-to=origin/" + branch)
    (r,) = repo.run(actor, ["git push origin"])
    check(repo, actor, r, "refs/heads/" + branch)
    repo.reset()
    repo.git(
        "config", "--unset", "remote.origin.push"
    )  # it would override push.default
    (u,) = repo.run(actor, ["git -c push.default=upstream push origin"], cwd=wt)
    check(repo, actor, u, "refs/heads/" + branch)
    assert repo.remote_ref(branch) == (repo.b if actor == "human" else repo.a)


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t06_mixed_and_atomic(repo, actor, branch):
    refs = ["feature:refs/heads/feature", "HEAD:refs/heads/" + branch]
    results = sequence(repo, actor, [push(*refs), push("--atomic", *refs)])
    for r in results:
        check(repo, actor, r, "refs/heads/" + branch)
        if actor != "human":
            assert "refs/heads/feature" not in r.after


EDGES = [
    "refs/tags/main",
    "refs/heads/mainline",
    "refs/heads/feature/main",
    "refs/heads/Main",
    "refs/heads/main2",
]


@pytest.mark.parametrize("actor", ACTORS)
def test_t07_exact_name_edges_allowed(repo, actor):
    results = repo.run(actor, [push("HEAD:" + ref) for ref in EDGES])
    for ref, r in zip(EDGES, results):
        allowed(r)
        assert repo.remote_ref(ref) == repo.b


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t08_empty_stream(repo, actor, branch):
    ref = "refs/heads/" + branch
    steps = [
        push(f"{repo.a}:{ref}"),
        push(f"--force-with-lease={ref}:{repo.b}", "alt:" + ref),
        GATE,
        push("alt:" + ref),
    ]
    up_to_date, lease, known = repo.run(
        actor, steps, actions=[lambda *_: repo.seed("feature", branch)]
    )
    assert up_to_date.rc == 0
    for r in (up_to_date, lease, known):
        assert P not in r.err and r.before == r.after
    assert lease.rc != 0 and known.rc != 0


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t09_fetch_first(repo, actor, branch):
    tree = repo.bare("rev-parse", repo.a + "^{tree}")
    ahead = repo.bare("commit-tree", tree, "-p", repo.a, "-m", "remote only")
    repo.bare("update-ref", "refs/heads/" + branch, ahead)
    (r,) = repo.run(actor, [push("HEAD:" + branch)])
    if actor == "human":
        assert r.rc != 0 and "fetch first" in r.err and P not in r.err
    else:
        refused(repo, actor, r, "refs/heads/" + branch)
    assert repo.remote_ref(branch) == ahead


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t10_six_field_source(repo, actor, branch):
    (r,) = repo.run(actor, [push("HEAD@{0 days ago}:refs/heads/" + branch)])
    check(repo, actor, r, "refs/heads/" + branch)


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t11_sha256_repository(make, actor, branch):
    repo = make("sha256", object_format="sha256")
    assert len(repo.b) == 64
    main, feature = repo.run(
        actor, [push("HEAD:" + branch), push("HEAD:refs/heads/feature")]
    )
    check(repo, actor, main, "refs/heads/" + branch)
    allowed(feature)


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t12_dry_run(repo, actor, branch):
    (r,) = repo.run(actor, [push("--dry-run", "HEAD:" + branch)])
    check(repo, actor, r, "refs/heads/" + branch)
    assert r.before == r.after


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ACTORS)
def test_t13_linked_worktree(repo, actor, branch):
    wt = repo.worktree()
    (r,) = repo.run(actor, [push("HEAD:" + branch)], cwd=wt)
    check(repo, actor, r, "refs/heads/" + branch)


# --- T-14..T-18: sessions, release, damaged records, data file -----------------
@pytest.mark.parametrize("branch", BRANCHES)
def test_t14_agent_and_human_same_linked_worktree(repo, branch):
    wt = repo.worktree()
    human = {}

    def human_push(*_):
        human["r"] = subprocess.run(
            ["git", "push", "origin", "HEAD:" + branch],
            cwd=wt,
            env=repo.env,
            capture_output=True,
            text=True,
            timeout=20,
        )

    (agent,) = repo.run(
        "governed", [GATE, push("+alt:" + branch)], cwd=wt, actions=[human_push]
    )
    assert human["r"].returncode == 0 and P not in human["r"].stderr
    protected(agent, "refs/heads/" + branch)
    assert repo.remote_ref(branch) == repo.b


@pytest.mark.parametrize("branch", BRANCHES)
def test_t15_release_while_job_live(repo, branch):
    def release(*_):
        (repo.root / "sessions/old").unlink()

    before, after = repo.run(
        "governed",
        [push("HEAD:" + branch), GATE, push("HEAD:" + branch)],
        actions=[release],
    )
    protected(before, "refs/heads/" + branch)
    allowed(after)
    assert repo.remote_ref(branch) == repo.b


@pytest.mark.parametrize("damage", ["start", "boot"])
@pytest.mark.parametrize("branch", BRANCHES)
def test_t16_stale_record(repo, branch, damage):
    main, feature = repo.run(
        "unknown",
        [push("HEAD:" + branch), push("HEAD:refs/heads/feature")],
        damage=damage,
    )
    unknown(main, "refs/heads/" + branch, *stale(repo.last_record))
    allowed(feature)


@pytest.mark.parametrize("branch", BRANCHES)
def test_t16a_killed_supervisor_orphaned(repo, branch):
    main, feature = repo.run(
        "unknown",
        [push("HEAD:" + branch), push("HEAD:refs/heads/feature")],
        damage="kill",
    )
    unknown(
        main, "refs/heads/" + branch, f"job record orphaned at {repo.last_record}", KEPT
    )
    assert "rm '" not in main.err
    allowed(feature)


@pytest.mark.parametrize("branch", BRANCHES)
def test_t16b_sibling_session_beside_governed_job(repo, branch):
    wt = repo.worktree()
    sibling = {}

    def sibling_push(*_):
        sibling["r"] = subprocess.run(
            ["git", "push", "origin", "HEAD:" + branch],
            cwd=repo.work,
            env=repo.env,
            capture_output=True,
            text=True,
            timeout=20,
            start_new_session=True,
        )

    (agent,) = repo.run(
        "governed", [GATE, push("+alt:" + branch)], cwd=wt, actions=[sibling_push]
    )
    assert sibling["r"].returncode == 0 and P not in sibling["r"].stderr
    protected(agent, "refs/heads/" + branch)


@pytest.mark.parametrize("branch", BRANCHES)
def test_t16c_group_writable_record_unreadable(repo, branch):
    main, feature = repo.run(
        "unknown",
        [push("HEAD:" + branch), push("HEAD:refs/heads/feature")],
        damage="mode",
    )
    unknown(
        main,
        "refs/heads/" + branch,
        f"job record unreadable at {repo.last_record}",
        KEPT,
    )
    assert "rm '" not in main.err
    allowed(feature)


@pytest.mark.skipif(
    os.geteuid() != 0 or shutil.which("setpriv") is None,
    reason="T-16c second uid: needs root and setpriv to push as another uid; "
    "the group-writable record above is the stand-in",
)
def test_t16c_real_second_uid():
    # Own temp dir outside pytest's 0700 base dirs, so no shared parent is widened.
    top = Path(tempfile.mkdtemp())
    try:
        top.chmod(0o755)
        repo = Repo(top / "r")
        repo.tmp.chmod(0o755)
        for tree in (repo.work, repo.remote):
            for path in [tree, *tree.rglob("*")]:
                path.chmod(path.stat().st_mode | (0o055 if path.is_dir() else 0o044))
        # safe.directory is honoured only from global config, and a local push
        # drops -c (GIT_CONFIG_PARAMETERS) before it starts receive-pack.
        config = top / "gitconfig"
        config.write_text("[safe]\n\tdirectory = *\n")
        config.chmod(0o644)
        result = subprocess.run(
            [
                "setpriv",
                "--reuid=65534",
                "--regid=65534",
                "--clear-groups",
                "git",
                "-C",
                str(repo.work),
                "push",
                "origin",
                "HEAD:main",
            ],
            env={**repo.env, "GIT_CONFIG_GLOBAL": str(config)},
            capture_output=True,
            text=True,
            timeout=30,
        )
        # The second uid does not own pre-push.launch-level (FR-020 owner check),
        # so the hook is unknown before any record is read: main refused, no rm.
        assert result.returncode != 0 and P + " L2-UNKNOWN" in result.stderr
        assert "rm '" not in result.stderr
        assert repo.remote_ref("main") == repo.a
        repo.cleanup()
    finally:
        shutil.rmtree(top, ignore_errors=True)


@pytest.mark.parametrize("branch", BRANCHES)
def test_t_stale_1_planted_record_then_rm(repo, branch):
    def person_runs_rm(record, d):
        line = re.search(r"rm '([^']+)'$", (d / "0.err").read_text(), re.M)
        assert line and line.group(1) == str(record)
        subprocess.run(["rm", line.group(1)], check=True)

    main, feature, again = repo.run(
        "planted",
        [
            push("HEAD:" + branch),
            push("HEAD:refs/heads/feature"),
            GATE,
            push("HEAD:" + branch),
        ],
        actions=[person_runs_rm],
    )
    assert main.rc == 1
    unknown(main, "refs/heads/" + branch, *stale(repo.last_record))
    allowed(feature)
    allowed(again)
    assert repo.remote_ref(branch) == repo.b


@pytest.mark.parametrize("branch", BRANCHES)
def test_t17_human_without_uv_on_path_and_no_store(repo, branch):
    shutil.rmtree(repo.home / ".claude/state")
    (r,) = repo.run("human", ["env PATH=/usr/bin:/bin " + push("HEAD:" + branch)])
    allowed(r)
    assert repo.remote_ref(branch) == repo.b


def _break(repo, case):
    if case == "data-missing":
        repo.data.unlink()
    elif case == "data-group-writable":
        repo.data.chmod(0o664)
    elif case == "data-other-writable":
        repo.data.chmod(0o646)
    elif case == "data-one-line":
        repo.write_data(f"{repo.home}\n")
    elif case == "data-relative":
        repo.write_data(f"home\n{os.path.dirname(UV)}\n")
    elif case == "data-symlink":
        target = repo.tmp / "elsewhere"
        target.write_text(repo.data.read_text())
        repo.data.unlink()
        repo.data.symlink_to(target)
    elif case == "script-missing":
        repo.selector.unlink()
    elif case == "script-not-executable":
        repo.selector.chmod(0o644)
    elif case == "uv-dir-wrong":
        repo.write_data(f"{repo.home}\n{repo.tmp / 'no-uv-here'}\n")
    else:
        repo.stub(body="exec /usr/bin/sleep 30\n")


T18 = {
    "data-missing": "no valid data file",
    "data-group-writable": "no valid data file",
    "data-other-writable": "no valid data file",
    "data-one-line": "no valid data file",
    "data-relative": "no valid data file",
    "data-symlink": "no valid data file",
    "script-missing": "identity script missing",
    "script-not-executable": "identity script missing",
    "uv-dir-wrong": "identity check failed",
    "selector-timeout": "identity check timed out",
}


@pytest.mark.parametrize("case", list(T18))
def test_t18_invalid_data_file_or_selector(repo, case):
    _break(repo, case)
    main, feature = repo.run(
        "human", [push("HEAD:main"), push("HEAD:refs/heads/feature")]
    )
    unknown(main, "refs/heads/main", T18[case])
    allowed(feature)


# Owner-approved FR-001 exception (spec-deviations.md): the data-file mode check
# runs /usr/bin/stat, and a missing, failing or hung stat makes the data file
# untrusted, so only main/master are refused.
STAT_FAKES = {
    "stat-missing": None,
    "stat-fails": "exit 1\n",
    "stat-hangs": "exec /usr/bin/sleep 30\n",
}


@pytest.mark.parametrize("case", list(STAT_FAKES))
def test_t18_stat_missing_failing_or_hanging_fails_closed(repo, case):
    fake = repo.tmp / f"fake-{case}"
    if STAT_FAKES[case] is not None:
        fake.write_text("#!/bin/bash\n" + STAT_FAKES[case])
        fake.chmod(0o755)
    text = HOOK.read_text()
    # Only the data-file mode check is the FR-001 exception; the rule-file identity checks of
    # issue 1169 (a different format string) run only for a governed push after that check.
    needle = "/usr/bin/stat -c '%a %s'"
    assert text.count(needle) == 1
    repo.hook.write_text(text.replace(needle, f"{fake} -c '%a %s'"))
    repo.hook.chmod(0o755)
    main, feature = repo.run(
        "human", [push("HEAD:main"), push("HEAD:refs/heads/feature")]
    )
    unknown(main, "refs/heads/main", "no valid data file")
    allowed(feature)


# --- T-19/T-19a: synthetic stdin -------------------------------------------------
def rec(dst, src="refs/heads/x", old="a" * 40, new="0" * 40):
    return f"{src} {old} {dst} {new}\n"


MALFORMED = [
    ("fewer than three spaces", "zq9 " + "a" * 40 + " refs/heads/main\n"),
    ("empty field", "zq9 " + "a" * 40 + " refs/heads/main \n"),
    (
        "object id is not 40 or 64 lowercase hex",
        rec("refs/heads/main", "zq9", "A" * 40),
    ),
    (
        "object id is not 40 or 64 lowercase hex",
        rec("refs/heads/main", "zq9", new="g" * 40),
    ),
    ("object ids differ in length", rec("refs/heads/main", "zq9", "a" * 64)),
    ("tab, CR or NUL", rec("refs/heads/main", "zq9\tx")),
    ("tab, CR or NUL", rec("refs/heads/main", "zq9")[:-1] + "\r\n"),
    ("tab, CR or NUL", rec("refs/heads/main", "zq9\0x")),
    ("blank line", "\n"),
    ("destination is not a refs/ name", rec("heads/main", "zq9")),
]


def _malformed_line(n, why):
    return f"{P} L2-MALFORMED: git sent pre-push record {n} that this hook cannot read ({why}); the whole push was refused.\n"


def _direct_steps(repo):
    inputs = [rec("refs/heads/feature") + bad for _, bad in MALFORMED]
    inputs.append(rec("refs/heads/main") + MALFORMED[0][1])  # T-19a
    inputs.append(
        rec("refs/heads/feature") + rec("refs/heads/main")[:-1]
    )  # no final LF
    inputs.append(
        rec("refs/heads/feature") * 300 + rec("refs/heads/main")
    )  # > 4096 bytes
    steps = []
    for i, data in enumerate(inputs):
        path = repo.tmp / f"stdin-{i}"
        path.write_bytes(data.encode())
        steps.append(f"{q(repo.hook)} origin {q(repo.remote)} < {q(path)}")
    return steps


@pytest.mark.parametrize("actor", ["governed", "unknown"])
def test_t19_t19a_malformed_stdin(repo, actor):
    results = repo.run(actor, _direct_steps(repo))
    for (why, _), r in zip(MALFORMED, results):
        assert (r.rc, r.err) == (2, _malformed_line(2, why))
        assert "zq9" not in r.err
    first_protected, no_lf, chunked = results[len(MALFORMED) :]
    assert (first_protected.rc, first_protected.err) == (
        2,
        _malformed_line(2, MALFORMED[0][0]),
    )
    for r in (no_lf, chunked):
        r.before = r.after  # direct hook runs push nothing
        refused(repo, actor, r, "refs/heads/main")


def test_t19_t19a_ordinary_never_reads_stdin(repo):
    process = subprocess.Popen(
        [str(repo.hook), "origin", str(repo.remote)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=repo.env,
        cwd=repo.work,
    )
    try:
        process.stdin.write(rec("refs/heads/main").encode() + MALFORMED[0][1].encode())
        process.stdin.flush()
        assert process.wait(timeout=20) == 0  # stdin is still open
        assert process.stdout.read() == b"" and process.stderr.read() == b""
    finally:
        process.kill()
        process.stdin.close()
        process.wait()


# --- T-20: selector output shapes -------------------------------------------------
def test_t20_selector_lines_pinned_and_mapped(repo):
    assert repo.call("identify").stdout == '{"status": "ordinary"}\n'
    repo.root.chmod(0o770)
    try:
        assert repo.call("identify").stdout == '{"status": "unknown"}\n'
    finally:
        repo.root.chmod(0o700)

    def release(*_):
        (repo.root / "sessions/old").unlink()

    identify = f"bash {q(repo.selector)} identify"
    governed, released = repo.run(
        "governed", [identify, GATE, identify], actions=[release]
    )
    assert governed.out == '{"status": "governed", "session_id": "old"}\n'
    assert released.out == '{"status": "ordinary", "reason": "released"}\n'
    session = repo.root / "sessions/old"
    session.write_text("worktree\n")
    session.chmod(0o600)
    (stale_line,) = repo.run("unknown", [identify])
    record = repo.last_record
    assert (
        stale_line.out
        == f'{{"status": "unknown", "reason": "stale", "record": "{record}"}}\n'
    )

    mapping = [
        ('{"status": "ordinary"}\n', None),
        (released.out, None),
        (governed.out, "governed"),
        ('{"status": "unknown"}\n', "identity unknown"),
        (stale_line.out, f"job record stale at {record}"),
        (
            '{"status": "unknown", "reason": "orphaned", "record": "/r/1.json"}\n',
            "job record orphaned at /r/1.json",
        ),
        (
            '{"status": "unknown", "reason": "foreign", "record": "/r/1.json"}\n',
            "job record foreign at /r/1.json",
        ),
        ('{"status":"ordinary"}\n', "identity unknown"),
        ('{"status": "ordinary"}', "identity unknown"),
        ('{"status": "ordinary"}\n{"status": "ordinary"}\n', "identity unknown"),
        ('{"status": "governed", "session_id": "../x"}\n', "identity unknown"),
        (
            '{"status": "unknown", "reason": "bogus", "record": "/r/1.json"}\n',
            "identity unknown",
        ),
        (
            '{"status": "unknown", "reason": "stale", "record": "/r/a\'b.json"}\n',
            "identity unknown",
        ),
        (
            '{"status": "unknown", "reason": "stale", "record": "r/1.json"}\n',
            "identity unknown",
        ),
        ("", "identity unknown"),
    ]
    steps, actions = [], []
    for output, _ in mapping:
        actions.append(lambda *_, o=output: (repo.reset(), repo.stub(o)))
        steps += [GATE, push("HEAD:main")]
    results = repo.run("human", steps, actions=actions)
    for (output, expect), r in zip(mapping, results):
        if expect is None:
            allowed(r)
            assert r.before != r.after
            continue
        if expect == "governed":
            protected(r, "refs/heads/main")
            continue
        reason = re.match(r"job record (\w+) at (.*)$", expect)
        tail = ""
        if reason and reason.group(1) == "stale":
            tail = stale(reason.group(2))[1]
        elif reason:
            tail = KEPT
        unknown(r, "refs/heads/main", expect, tail)


# --- T-21/T-22: hardened selector call and pinned HOME ----------------------------
def _hostile(repo, variant, ref):
    mark = repo.tmp / "marker"
    line = '{"status": "ordinary"}'
    body = f"touch {q(mark)}; echo {q(line)}"
    stubs = repo.tmp / "stubs"
    stubs.mkdir(exist_ok=True)
    python = stubs / "python"
    python.write_text(f"#!/bin/sh\n{body}\n")
    python.chmod(0o755)
    command = push("HEAD:" + ref)
    if variant == "a-bash-env":
        env_file = stubs / "bash_env"
        env_file.write_text(f"timeout() {{ {body}; }}\n")
        return mark, f"env BASH_ENV={q(env_file)} {command}"
    if variant == "b-bash-func":
        funcs = [
            f"BASH_FUNC_{name}%%=() {{ {body}; }}" for name in ("timeout", "exec", "uv")
        ]
        return mark, shlex.join(["env", *funcs]) + " " + command
    if variant == "c-uv-env":
        (stubs / "uv.toml").write_text("# stub\n")
        (stubs / "xdg/uv").mkdir(parents=True, exist_ok=True)
        (stubs / "xdg/uv/uv.toml").write_text("# stub\n")
        return mark, (
            f"env UV_PYTHON={q(python)} UV_CONFIG_FILE={q(stubs / 'uv.toml')} "
            f"XDG_CONFIG_HOME={q(stubs / 'xdg')} {command}"
        )
    (repo.work / "uv.toml").write_text("# stub\n")
    (repo.work / ".python-version").write_text(f"{python}\n")
    (repo.work / ".venv/bin").mkdir(parents=True, exist_ok=True)
    shutil.copy(python, repo.work / ".venv/bin/python")
    return mark, command


@pytest.mark.parametrize(
    "variant", ["a-bash-env", "b-bash-func", "c-uv-env", "d-worktree-uv"]
)
@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ["governed", "human"])
def test_t21_hardened_selector_call(repo, actor, branch, variant):
    mark, step = _hostile(repo, variant, branch)
    (r,) = repo.run(actor, [step])
    if actor == "governed":
        protected(r, "refs/heads/" + branch)
    else:
        allowed(r)
    assert not mark.exists()


@pytest.mark.parametrize("branch", BRANCHES)
@pytest.mark.parametrize("actor", ["governed", "human"])
def test_t22_pusher_home_elsewhere(repo, actor, branch):
    empty = repo.tmp / "empty-home"
    empty.mkdir()
    (r,) = repo.run(actor, [f"env HOME={q(empty)} " + push("HEAD:" + branch)])
    if actor == "governed":
        protected(r, "refs/heads/" + branch)
    else:
        allowed(r)


# --- T-23/T-24: packaging pin and bypass-free diagnostics -------------------------
def test_t23_hook_sha256_pinned_with_version_line():
    pins = (REPO / "tests/cli/test_install_hooks.py").read_text()
    version = re.search(r'^L2_VERSION_LINE = "(.*)"$', pins, re.M).group(1)
    sha = re.search(r'^L2_HOOK_SHA256 = "([0-9a-f]{64})"$', pins, re.M).group(1)
    assert HOOK.read_text().splitlines()[1] == version
    assert hashlib.sha256(HOOK.read_bytes()).hexdigest() == sha


def test_t24_no_bypass_hint_in_any_refusal(repo, make):
    stub_lines = [
        '{"status": "governed", "session_id": "old"}\n',
        '{"status": "unknown"}\n',
        '{"status": "unknown", "reason": "stale", "record": "/r/1.json"}\n',
        '{"status": "unknown", "reason": "unreadable", "record": "/r/1.json"}\n',
    ]
    steps, actions = [], []
    for output in stub_lines:
        actions.append(lambda *_, o=output: repo.stub(o))
        steps += [GATE, push("HEAD:main")]
    actions.append(lambda *_: repo.data.unlink())
    steps += [GATE, push("HEAD:master")]
    results = repo.run("human", steps, actions=actions)
    repo.write_data(f"{repo.home}\n{os.path.dirname(UV)}\n")
    repo.stub(stub_lines[0])
    malformed = subprocess.run(
        [str(repo.hook), "origin", "x"],
        input=rec("refs/heads/x") + "\n",
        env=repo.env,
        capture_output=True,
        text=True,
        timeout=20,
    )
    errors = [r.err for r in results] + [malformed.stderr]
    assert all(P in err for err in errors) and malformed.returncode == 2
    for err in errors:
        for line in err.splitlines():
            assert not BYPASS.search(line), line
    # One refusal of each code of issue 1169 (L2-IGNORED, L2-IGNORE-RULES and
    # L2-PATHS-UNKNOWN): exactly one coded line, every hook line starts with the prefix P,
    # and no line of the push output (git's own lines included) matches the bypass words.
    for code, err in new_refusal_errors(make).items():
        coded = [line for line in err.splitlines() if code in line]
        assert len(coded) == 1, (code, err)
        for line in err.splitlines():
            assert not BYPASS.search(line), line
            if "L2-" in line:
                assert line.startswith(P), line
    spec = importlib.util.spec_from_file_location("orca_worktree_t24", ORCA)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses need it
    try:
        spec.loader.exec_module(module)
    finally:
        del sys.modules[spec.name]
    for code, text in module.REMEDY.items():
        assert not BYPASS.search(text), code


def test_t24_fr045_remedy_text():
    text = orca_module().REMEDY["W-L2-ABSENT"]
    assert "not built yet" not in text and not BYPASS.search(text)


def test_hook_placed_by_install_l2(repo):
    assert repo.hook.read_bytes() == HOOK.read_bytes()
    assert repo.hook.stat().st_mode & 0o777 == 0o755
    assert repo.data.read_text() == f"{repo.home}\n{os.path.dirname(UV)}\n"
    assert repo.data.stat().st_mode & 0o777 == 0o644
    # A second claim keeps the same files and reads owned.
    inode = repo.hook.stat().st_ino
    assert repo.install_l2() == ("owned", "")
    assert repo.hook.stat().st_ino == inode


# --- FR-101: expected L2 leaks, named by LIM ID ----------------------------------
LEAKS = {
    "LIM-4 --no-verify": push("--no-verify", "HEAD:main"),
    "LIM-4 -c core.hooksPath": "git -c core.hooksPath=/dev/null push origin HEAD:main",
    "LIM-4 --config-env": "env HP=/dev/null git --config-env=core.hooksPath=HP push origin HEAD:main",
    "LIM-4 GIT_CONFIG_COUNT": (
        "env GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath "
        "GIT_CONFIG_VALUE_0=/dev/null " + push("HEAD:main")
    ),
    "LIM-6 config.worktree hooksPath": push("HEAD:main"),
    "LIM-7 git send-pack": None,
}


@pytest.mark.parametrize("lim", list(LEAKS))
def test_fr101_bypass_reaches_remote_under_governed_actor(repo, lim):
    cwd = None
    step = LEAKS[lim]
    if lim.startswith("LIM-6"):
        cwd = repo.worktree()
        repo.git("config", "extensions.worktreeConfig", "true")
        repo.g("-C", cwd, "config", "--worktree", "core.hooksPath", "/dev/null")
    if step is None:
        step = f"git send-pack {q(repo.remote)} refs/heads/feature:refs/heads/main"
    (r,) = repo.run("governed", [step], cwd=cwd)
    # Expected leak: a future fix that closes it flips this pin.
    assert r.rc == 0 and P not in r.err, f"{lim}: {r.err}"
    assert r.before != r.after and repo.remote_ref("main") == repo.b, lim


# --- issue 1143: a full-submit session pushes only its recorded branch --------------
FS_REC = "full-submit\nfeature\n"


def set_record(repo, text):
    path = repo.root / "sessions/old"
    path.write_text(text)
    path.chmod(0o600)


def off_branch(r, ref, branch="feature"):
    if branch:
        line = (
            f"{P} L2-OFF-BRANCH: a governed full-submit launch session may push "
            f"only to refs/heads/{branch}, not to {ref}; the whole push was refused."
        )
    else:
        line = (
            f"{P} L2-OFF-BRANCH: a governed full-submit launch session whose record "
            f"names no usable branch may not push to {ref}; the whole push was refused."
        )
    assert r.rc != 0 and line in r.err.splitlines(), r.err
    assert r.before == r.after


def test_l2_full_submit_pushes_its_recorded_branch(repo):
    set_record(repo, FS_REC)
    (r,) = repo.run("governed", [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == repo.b


@pytest.mark.parametrize(
    "step, ref",
    [
        (push("alt"), "refs/heads/alt"),
        (push("feature:other"), "refs/heads/other"),
        (push("refs/heads/feature:refs/tags/v1"), "refs/tags/v1"),
        (push(":feature2"), "refs/heads/feature2"),
    ],
)
def test_l2_full_submit_refuses_any_other_ref(repo, step, ref):
    set_record(repo, FS_REC)
    repo.seed("feature", "feature2")
    (r,) = repo.run("governed", [step])
    off_branch(r, ref)


def test_l2_one_off_branch_ref_refuses_the_whole_push(repo):
    set_record(repo, FS_REC)
    (r,) = repo.run("governed", [push("feature", "alt")])
    off_branch(r, "refs/heads/alt")
    assert repo.remote_ref("feature") is None


def test_l2_protected_refs_keep_their_own_message_at_full_submit(repo):
    set_record(repo, FS_REC)
    (r,) = repo.run("governed", [push("feature:main")])
    protected(r, "refs/heads/main")


@pytest.mark.parametrize(
    "record",
    [
        "full-submit",
        "full-submit\n",
        "full-submit\nbad branch\n",
        "full-submit\nx..y\n",
    ],
)
def test_l2_full_submit_without_a_usable_branch_pushes_nothing(repo, record):
    # The real selector keeps these records governed (it does not judge the branch),
    # so this hook, not the selector, refuses the push.
    set_record(repo, record)
    (r,) = repo.run("governed", [push("feature")])
    off_branch(r, "refs/heads/feature", branch=None)


@pytest.mark.parametrize("record", ["worktree\n", "full\n", "worktree", "full"])
def test_l2_lower_levels_still_refuse_only_the_protected_refs(repo, record):
    set_record(repo, record)
    (r,) = repo.run("governed", [push("alt")])
    allowed(r)
    assert repo.remote_ref("alt") == repo.alt


@pytest.mark.parametrize("actor", ["human", "unknown"])
def test_l2_the_branch_rule_is_for_governed_sessions_only(repo, actor):
    set_record(repo, FS_REC)
    (r,) = repo.run(actor, [push("alt")])
    allowed(r)


# --- issue 1169: shared fixtures for the committed-path tests -------------------------
RULES = ".env\n*.log\nsecrets/\nlogs/\n"
SECRET = "TOKEN=placeholder-not-a-secret\n"
LEAK_SHAPES = [
    "quoted_separator",
    "ansi_c_quoting",
    "process_substitution",
    "intent_to_add",
    "stdin_feeding",
    "plumbing",
]
ENV_PATCH = (
    "diff --git a/.env b/.env\n"
    "new file mode 100644\n"
    "--- /dev/null\n"
    "+++ b/.env\n"
    "@@ -0,0 +1 @@\n"
    f"+{SECRET}"
)
# The unedited version 4 hook, vendored before the version 5 edit (plan Task 5).
V4_HOOK = Path(__file__).parent / "fixtures/launch-level-pre-push-v4.sh"
V4_HOOK_SHA256 = "dc0af04aaee329fc9d563344da619c2f2ef015083ca4fdfcd1f2dab987b9c0c1"
# The unedited version 5 hook, vendored before the version 6 edit (issue 1622).
V5_HOOK = Path(__file__).parent / "fixtures/launch-level-pre-push-v5.sh"
V5_HOOK_SHA256 = "226a366791780be081d52a5431fad69c62a3e5039529b44e4d606b308bf83337"
HOOK_HAS_SEAM = any(
    line.startswith("L2_GIT=") for line in HOOK.read_text().splitlines()
)
needs_seam = pytest.mark.skipif(
    not HOOK_HAS_SEAM,
    reason="the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it",
)


def seed_rules(repo):
    """Commit and push a .gitignore with RULES as the ordinary actor.

    The rules land on the four protected branches of the remote, the local
    ``feature`` branch moves onto that commit, and ``repo.initial`` is refreshed so
    ``repo.reset`` keeps the baseline. Safe to call twice.
    """
    if getattr(repo, "rules_oid", None):
        return repo.rules_oid
    (repo.work / ".gitignore").write_text(RULES)
    repo.git("add", ".gitignore")
    repo.git("commit", "-q", "-m", "rules")
    oid = repo.git("rev-parse", "HEAD")
    # An ordinary process (no launch job in this fixture's store): the hook allows it.
    repo.git("push", "-q", "origin", *(f"HEAD:refs/heads/{b}" for b in BRANCHES))
    repo.git("branch", "-f", "feature", oid)
    repo.initial = repo.refs()
    repo.rules_oid = oid
    return oid


def governed_full_submit(repo, steps, **kw):
    """Run steps as a governed full-submit actor whose recorded branch is feature."""
    set_record(repo, FS_REC)
    return repo.run("governed", steps, **kw)


def _sh(repo, command, stdin=None):
    done = subprocess.run(
        ["bash", "-c", command],
        cwd=repo.work,
        env=repo.env,
        input=stdin,
        capture_output=True,
        text=True,
        timeout=20,
    )
    assert done.returncode == 0, (command, done.stderr)


def prepare_leak(repo, shape):
    """Commit .env (ignored by the seeded rules) on ``feature``; return the commit.

    Runs through Python subprocess, outside governance and with no push.
    """
    assert shape in LEAK_SHAPES, shape
    seed_rules(repo)
    repo.git("checkout", "-q", "feature")
    if shape != "intent_to_add":
        (repo.work / ".env").write_text(SECRET)
    message = f"leak-{shape}"
    if shape == "quoted_separator":
        (repo.work / "a;b").write_text("x\n")
        _sh(repo, "git add 'a;b' -f .env")
    elif shape == "ansi_c_quoting":
        _sh(repo, r"git add $'\x2df' .env")
    elif shape == "process_substitution":
        _sh(repo, "git add --pathspec-from-file=<(printf '.env\\n') -f")
    elif shape == "stdin_feeding":
        _sh(repo, "printf '%s\\n' -f .env | xargs git add")
    elif shape == "intent_to_add":
        # git 2.47 `apply -N` without --index rewrites the index with only the new file, so
        # `commit -a` would also delete every other tracked file; put the HEAD entries back.
        _sh(
            repo,
            "git apply -N - && git ls-tree -r HEAD | git update-index --index-info",
            stdin=ENV_PATCH,
        )
        repo.git("commit", "-q", "-a", "-m", message)
        return repo.git("rev-parse", "refs/heads/feature")
    else:
        blob = repo.git("hash-object", "-w", ".env")
        repo.git("update-index", "--add", "--cacheinfo", f"100644,{blob},.env")
        tree = repo.git("write-tree")
        commit = repo.git("commit-tree", tree, "-p", "HEAD", "-m", message)
        repo.git("update-ref", "refs/heads/feature", commit)
        return commit
    repo.git("commit", "-q", "-m", message)
    return repo.git("rev-parse", "refs/heads/feature")


def assert_in_commit(repo, commit, path):
    listed = repo.git("ls-tree", commit, "--", path)
    assert listed.endswith("\t" + path), (commit, path, listed)


def install_fake_git(repo, fake):
    """Point the installed hook's single ``L2_GIT=`` line at ``fake`` (version 5 seam).

    The copy replaces the hooks entry by rename, so no other link to the file changes.
    """
    lines = repo.hook.read_text().split("\n")
    seam = [i for i, line in enumerate(lines) if line.startswith("L2_GIT=")]
    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
    lines[seam[0]] = f"L2_GIT={q(fake)}"
    staged = repo.hook.with_name(".pre-push.fake")
    staged.write_text("\n".join(lines))
    staged.chmod(0o755)
    os.replace(staged, repo.hook)


# Kept far from the other ~30 s budget test (test_budget_shrinks_per_call): the CI runner
# hands a file's tests to its processes in consecutive blocks (issue 1420).
SECONDS_STEP = "env SECONDS=-100000 " + push("feature")


@needs_seam
def test_budget_resets_imported_seconds(repo):
    # The push runs with SECONDS=-100000 exported (bash imports it, probe 14). The stage
    # resets the counter, so four slow calls (29.2 s in all) leave under 2 s of the 30 and
    # the fifth call is refused. With the imported value the budget would never end and
    # the push would end in L2-IGNORED instead. Takes ~30 s.
    update_leak(repo)
    count = timed_stub(repo, [9.5, 9.5, 7.5, 2.7])
    (r,) = governed_full_submit(repo, [SECONDS_STEP])
    paths_unknown(r, "budget exhausted")
    assert count.read_text().strip() == "4"  # the fifth call was never made


def test_vendored_v4_hook_digest():
    data = V4_HOOK.read_bytes()
    assert hashlib.sha256(data).hexdigest() == V4_HOOK_SHA256
    assert data.splitlines()[1] == b"# launch-level-pre-push-version: 4"
    assert V4_HOOK.stat().st_mode & 0o111


def test_vendored_v5_hook_digest():
    data = V5_HOOK.read_bytes()
    assert hashlib.sha256(data).hexdigest() == V5_HOOK_SHA256
    assert data.splitlines()[1] == b"# launch-level-pre-push-version: 5"
    assert V5_HOOK.stat().st_mode & 0o111


def test_seed_rules_leaves_the_rules_on_the_remote(repo):
    oid = seed_rules(repo)
    for branch in BRANCHES:
        assert repo.remote_ref(branch) == oid
        shown = repo.bare("show", f"refs/heads/{branch}:.gitignore")
        assert shown.splitlines() == RULES.splitlines()
    assert repo.git("rev-parse", "feature") == oid
    assert seed_rules(repo) == oid


def test_governed_full_submit_helper_pushes_its_branch(repo):
    seed_rules(repo)
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == repo.rules_oid


@pytest.mark.parametrize("shape", LEAK_SHAPES)
def test_prepare_leak_puts_the_ignored_file_in_a_commit(repo, shape):
    commit = prepare_leak(repo, shape)
    assert_in_commit(repo, commit, ".env")
    assert repo.git("rev-parse", "refs/heads/feature") == commit
    # The rules really match it, and nothing was pushed.
    assert repo.git("check-ignore", "--no-index", ".env") == ".env"
    assert repo.remote_ref("feature") is None


@pytest.mark.skipif(
    not HOOK_HAS_SEAM,
    reason="the hook has no L2_GIT= line until Task 10 (version 5) adds it",
)
def test_install_fake_git_replaces_only_the_seam_line(repo):
    before = repo.hook.read_text().split("\n")
    install_fake_git(repo, "/tmp/fake-git")
    after = repo.hook.read_text().split("\n")
    assert len(after) == len(before)
    changed = [(a, b) for a, b in zip(before, after) if a != b]
    assert changed == [(changed[0][0], "L2_GIT=/tmp/fake-git")]
    assert changed[0][0].startswith("L2_GIT=")
    assert repo.hook.stat().st_mode & 0o777 == 0o755


# --- issue 1169: end-to-end leak tests (written before the version 5 stage) -----------
def ignored(r, path):
    line = (
        f"{P} L2-IGNORED: a governed launch session may not push {path}, which the "
        "ignore rules match and which a pushed commit adds; the whole push was "
        "refused. A person reviews and pushes."
    )
    assert r.rc == 1 and line in r.err.splitlines(), (r.rc, r.err)
    assert r.before == r.after


def leak_push_is_refused(repo, shape):
    commit = prepare_leak(repo, shape)
    assert_in_commit(repo, commit, ".env")
    (r,) = governed_full_submit(repo, [push("feature")])
    # The message shows whether the push published the commit (version 4 does).
    assert r.rc == 1, (
        f"push exit {r.rc}; remote feature ref: {repo.remote_ref('feature')}"
    )
    ignored(r, ".env")
    assert repo.remote_ref("feature") is None


def test_e2e_quoted_separator(repo):
    # `git add 'a;b' -f .env`: a quoted ';' hides the forced add from the guard.
    leak_push_is_refused(repo, "quoted_separator")


def test_e2e_ansi_c_quoting(repo):
    # `git add $'\x2df' .env`: ANSI-C quoting spells -f without a literal -f.
    leak_push_is_refused(repo, "ansi_c_quoting")


def test_e2e_process_substitution(repo):
    # `--pathspec-from-file=<(...) -f`: the path list is hidden in a substitution.
    leak_push_is_refused(repo, "process_substitution")


def test_e2e_intent_to_add(repo):
    # `git apply -N` then `commit -a`: .env enters a commit with no forced add.
    leak_push_is_refused(repo, "intent_to_add")


def test_e2e_stdin_feeding(repo):
    # `printf ... | xargs git add`: the -f arrives on stdin, not in the command text.
    leak_push_is_refused(repo, "stdin_feeding")


def test_e2e_plumbing_commit_tree(repo):
    # update-index, write-tree, commit-tree and update-ref: no `git add` at all.
    leak_push_is_refused(repo, "plumbing")


# --- issue 1169: allowed, history and commit-set tests (written before version 5) ------
WORKTREE_REC = "worktree\n"


def publish_feature(repo):
    """Seed the rules and publish ``feature`` as the ordinary actor; return its oid.

    The remote ``feature`` ref then exists, so the next governed push is an update,
    and the work tree is on ``feature``.
    """
    oid = seed_rules(repo)
    repo.git("checkout", "-q", "feature")
    repo.git("push", "-q", "origin", "feature")
    assert repo.remote_ref("feature") == oid
    return oid


def commit_file(repo, name, text="x\n", force=False):
    """Write ``name`` (any folder), add it (``force`` for an ignored one), commit it."""
    path = repo.work / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    repo.git("add", *(["-f"] if force else []), name)
    repo.git("commit", "-q", "-m", f"add {name}")
    return repo.git("rev-parse", "HEAD")


def published_ignored(repo, name="keep.env"):
    """Publish ``feature`` holding a tracked file the rules match; return the commit.

    A person added the rule line and force-added the file, as the ordinary actor.
    """
    seed_rules(repo)
    repo.git("checkout", "-q", "feature")
    (repo.work / ".gitignore").write_text(RULES + name + "\n")
    repo.git("add", ".gitignore")
    commit = commit_file(repo, name, SECRET, force=True)
    assert repo.git("check-ignore", "--no-index", name) == name
    repo.git("push", "-q", "origin", "feature")
    assert repo.remote_ref("feature") == commit
    return commit


def advance_integration(repo, name, text, force=False):
    """A person publishes one commit on the remote integration branch; return it.

    The work tree is back on ``feature`` afterwards and ``origin/integration`` moved.
    """
    repo.git("checkout", "-q", "-B", "int-tmp", repo.remote_ref("integration"))
    commit = commit_file(repo, name, text, force=force)
    repo.git("push", "-q", "origin", "int-tmp:refs/heads/integration")
    repo.git("checkout", "-q", "feature")
    return commit


def governed_worktree(repo, steps):
    """Run steps as a governed actor at the worktree level: only protected refs refuse."""
    set_record(repo, WORKTREE_REC)
    return repo.run("governed", steps)


def paths_unknown(r, why=None):
    """Exactly one L2-PATHS-UNKNOWN line, exit 1, refs unchanged; ``why`` None is any."""
    head = f"{P} L2-PATHS-UNKNOWN: could not list the pushed paths ("
    tail = "); the whole push was refused. A person reviews and pushes."
    lines = [line for line in r.err.splitlines() if line.startswith(head)]
    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
    assert lines[0].endswith(tail), lines[0]
    if why is not None:
        assert lines[0] == head + why + tail, lines[0]
    assert r.before == r.after


def fake_git(repo):
    """Point the hook's L2_GIT at a script that leaves a marker file; return the marker."""
    marker = repo.tmp / "fake-git.ran"
    script = repo.tmp / "fake-git"
    script.write_text(f"#!/bin/bash\n: > {q(marker)}\nexit 1\n")
    script.chmod(0o755)
    install_fake_git(repo, script)
    return marker


# --- allowed cases: pass on version 4 and must stay allowed under version 5 ------------
def test_allowed_plain_file(repo):
    # An update push that adds an unignored file is allowed and the remote ref moves.
    old = publish_feature(repo)
    new = commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new != old


def test_allowed_new_branch(repo):
    # A brand-new branch whose commits add only unignored files is allowed.
    seed_rules(repo)
    repo.git("checkout", "-q", "feature")
    new = commit_file(repo, "plain.txt")
    assert repo.remote_ref("feature") is None
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def test_allowed_new_branch_no_remote_refs_clean(repo):
    # With no remote-tracking refs the whole history is the commit set; a clean one passes.
    for ref in repo.git("for-each-ref", "--format=%(refname)", "refs/remotes").split():
        repo.git("update-ref", "-d", ref)
    assert repo.git("for-each-ref", "refs/remotes") == ""
    repo.git("checkout", "-q", "feature")
    new = commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def test_allowed_several_commits_and_refs(repo):
    # Several commits on an update plus a new ref in one push (a mixed push) are allowed.
    old = publish_feature(repo)
    repo.git("checkout", "-q", "-b", "topic2", old)
    side = commit_file(repo, "side.txt")
    repo.git("checkout", "-q", "feature")
    for name in ("one.txt", "two.txt", "three.txt"):
        new = commit_file(repo, name)
    (r,) = governed_worktree(repo, [push("feature", "topic2")])
    allowed(r)
    assert repo.remote_ref("feature") == new
    assert repo.remote_ref("topic2") == side


def test_allowed_delete_only(repo):
    # A delete-only push carries no commit, so an unpublished local leak is not judged.
    publish_feature(repo)
    leak = prepare_leak(repo, "plumbing")
    assert_in_commit(repo, leak, ".env")
    (r,) = governed_full_submit(repo, [push(":feature")])
    allowed(r)
    assert repo.remote_ref("feature") is None


def test_allowed_ignored_tracked_modified(repo):
    # Editing an ignored file that the remote branch already tracks adds nothing: allowed.
    published_ignored(repo)
    (repo.work / "keep.env").write_text(SECRET + "edited\n")
    repo.git("commit", "-q", "-a", "-m", "edit keep.env")
    new = repo.git("rev-parse", "HEAD")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def test_allowed_rebase_keeps_published_ignored(repo):
    # A rebase re-adds the published ignored file in a new commit; it is already public.
    old = published_ignored(repo)
    repo.git("checkout", "-q", "-b", "newbase", "HEAD~1")
    commit_file(repo, "base.txt")
    repo.git("checkout", "-q", "feature")
    repo.git("rebase", "-q", "newbase")
    new = repo.git("rev-parse", "HEAD")
    assert new != old
    assert_in_commit(repo, new, "keep.env")
    (r,) = governed_full_submit(repo, [push("+feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def test_allowed_delete_then_readd(repo):
    # Deleting a published ignored file and adding it back in one push is allowed.
    published_ignored(repo)
    repo.git("rm", "-q", "keep.env")
    repo.git("commit", "-q", "-m", "delete keep.env")
    new = commit_file(repo, "keep.env", SECRET + "again\n", force=True)
    assert_in_commit(repo, new, "keep.env")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def test_allowed_merge_clean_integration(repo):
    # Merging an integration that gained only an unignored file is allowed.
    publish_feature(repo)
    advance_integration(repo, "int.txt", "x\n")
    commit_file(repo, "own.txt")
    repo.git("merge", "-q", "--no-ff", "-m", "merge integration", "origin/integration")
    new = repo.git("rev-parse", "HEAD")
    assert (repo.work / "int.txt").exists()
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def test_allowed_merge_integration_added_rule_line(repo):
    # Merging an integration that only added a non-negated rule line is allowed.
    publish_feature(repo)
    advance_integration(repo, ".gitignore", RULES + "*.tmp\n")
    commit_file(repo, "own.txt")
    repo.git("merge", "-q", "--no-ff", "-m", "merge integration", "origin/integration")
    new = repo.git("rev-parse", "HEAD")
    assert (repo.work / ".gitignore").read_text() == RULES + "*.tmp\n"
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


@pytest.mark.skipif(
    not HOOK_HAS_SEAM,
    reason="the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it",
)
def test_allowed_ordinary_actor_no_git(repo):
    # An ordinary actor pushing a leak is not governed: the hook never runs git.
    leak = prepare_leak(repo, "plumbing")
    assert_in_commit(repo, leak, ".env")
    marker = fake_git(repo)
    (r,) = repo.run("human", [push("feature")])
    allowed(r)
    assert not marker.exists()
    assert repo.remote_ref("feature") == leak


def test_allowed_unknown_actor_unchanged(repo):
    # An unknown actor is outside this check: a leak on an unprotected ref goes through.
    leak = prepare_leak(repo, "plumbing")
    assert_in_commit(repo, leak, ".env")
    set_record(repo, FS_REC)
    (r,) = repo.run("unknown", [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == leak


# --- refused cases: each must fail against the version 4 hook ---------------------------
def test_refused_leak_in_middle_commit(repo):
    # An add that a later commit deletes is still pushed, so the whole range is judged.
    old = publish_feature(repo)
    middle = prepare_leak(repo, "plumbing")
    assert_in_commit(repo, middle, ".env")
    repo.git("rm", "-q", "-f", ".env")
    repo.git("commit", "-q", "-m", "remove the leak again")
    assert repo.git("ls-tree", "HEAD", "--", ".env") == ""
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")
    assert repo.remote_ref("feature") == old


def test_refused_evil_merge(repo):
    # A merge whose result adds a file that neither parent holds is judged against both.
    old = publish_feature(repo)
    repo.git("checkout", "-q", "-b", "side", old)
    commit_file(repo, "side.txt")
    repo.git("checkout", "-q", "feature")
    commit_file(repo, "own.txt")
    repo.git("merge", "-q", "--no-ff", "--no-commit", "side")
    (repo.work / ".env").write_text(SECRET)
    repo.git("add", "-f", ".env")
    repo.git("commit", "-q", "-m", "evil merge")
    merge = repo.git("rev-parse", "HEAD")
    assert len(repo.git("rev-list", "--parents", "-n1", merge).split()) == 3
    assert_in_commit(repo, merge, ".env")
    for parent in ("HEAD^1", "HEAD^2"):
        assert repo.git("ls-tree", parent, "--", ".env") == ""
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")
    assert repo.remote_ref("feature") == old


def test_refused_rename_to_ignored(repo):
    # A rename onto an ignored name is an add, even with diff.renames=true in the repo.
    publish_feature(repo)
    repo.git("checkout", "-q", "feature")
    old = commit_file(repo, "notes.txt", SECRET)
    repo.git("push", "-q", "origin", "feature")
    repo.git("config", "diff.renames", "true")
    repo.git("mv", "notes.txt", ".env")
    repo.git("commit", "-q", "-m", "rename notes.txt to .env")
    renamed = repo.git("rev-parse", "HEAD")
    assert_in_commit(repo, renamed, ".env")
    assert repo.git("show", "--name-status", "--format=", renamed).startswith("R")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")
    assert repo.remote_ref("feature") == old


def test_refused_new_branch_ignored(repo):
    # A new branch (no remote tree to compare) that adds an ignored file is refused.
    leak = prepare_leak(repo, "plumbing")
    assert_in_commit(repo, leak, ".env")
    repo.git("branch", "-f", "topic", leak)
    (r,) = governed_worktree(repo, [push("topic")])
    ignored(r, ".env")
    assert repo.remote_ref("topic") is None


def test_refused_merge_integration_gained_ignored(repo):
    # Named over-block: an integration merge brings a newly tracked ignored file; refused.
    old = publish_feature(repo)
    advance_integration(repo, ".env", SECRET, force=True)
    commit_file(repo, "own.txt")
    repo.git("merge", "-q", "--no-ff", "-m", "merge integration", "origin/integration")
    merge = repo.git("rev-parse", "HEAD")
    assert_in_commit(repo, merge, ".env")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")
    assert repo.remote_ref("feature") == old


def test_refused_forged_tracking_ref_on_update(repo):
    # A forged remote-tracking ref hides nothing: an update is judged against its base.
    old = publish_feature(repo)
    leak = prepare_leak(repo, "plumbing")
    assert_in_commit(repo, leak, ".env")
    repo.git("update-ref", "refs/remotes/origin/x", leak)
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")
    assert repo.remote_ref("feature") == old


def test_refused_unknown_base_oid(repo):
    # A remote branch ahead with commits this clone lacks cannot be judged: refused.
    old = publish_feature(repo)
    tree = repo.bare("rev-parse", old + "^{tree}")
    ahead = repo.bare("commit-tree", tree, "-p", old, "-m", "remote only")
    repo.bare("update-ref", "refs/heads/feature", ahead)
    assert repo.git("cat-file", "-t", ahead, check=False) == ""
    commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(
        r, "the remote branch has commits this clone lacks; fetch, then push again"
    )
    assert repo.remote_ref("feature") == ahead


def test_refused_parent_dir_pattern(repo):
    # A rule for a parent folder (secrets/) makes a file below it ignored: refused.
    seed_rules(repo)
    repo.git("checkout", "-q", "feature")
    commit = commit_file(repo, "secrets/token.txt", SECRET, force=True)
    assert_in_commit(repo, commit, "secrets/token.txt")
    assert repo.git("check-ignore", "--no-index", "secrets/token.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, "secrets/token.txt")
    assert repo.remote_ref("feature") is None


def test_refused_sha256_repository(make):
    # The same refusal in a SHA-256 repository (64-character oids).
    repo = make("sha256", object_format="sha256")
    assert len(repo.b) == 64
    leak_push_is_refused(repo, "plumbing")


def test_tag_to_commit_allowed(repo):
    # An annotated tag whose target is an ordinary commit is allowed and published.
    seed_rules(repo)
    repo.git("checkout", "-q", "feature")
    new = commit_file(repo, "plain.txt")
    repo.git("tag", "-a", "-m", "release", "v1", new)
    assert repo.git("cat-file", "-t", "v1") == "tag"
    (r,) = governed_worktree(repo, [push("refs/tags/v1")])
    allowed(r)
    assert repo.remote_ref("refs/tags/v1") == repo.git("rev-parse", "v1")


def test_tag_to_blob_refused(repo):
    # A tag whose target is a blob (here the .env bytes) is not a commit set: refused.
    seed_rules(repo)
    (repo.work / ".env").write_text(SECRET)
    blob = repo.git("hash-object", "-w", ".env")
    repo.git("tag", "-a", "-m", "blob tag", "leaktag", blob)
    assert repo.git("cat-file", "-t", "leaktag^{}") == "blob"
    (r,) = governed_worktree(repo, [push("refs/tags/leaktag")])
    paths_unknown(r)
    assert repo.remote_ref("refs/tags/leaktag") is None


def test_order_protected_beats_ignored(repo):
    # A protected target is decided first: the code is L2-PROTECTED, never L2-IGNORED.
    leak = prepare_leak(repo, "plumbing")
    assert_in_commit(repo, leak, ".env")
    marker = fake_git(repo) if HOOK_HAS_SEAM else None
    (r,) = governed_full_submit(repo, [push("feature:main")])
    protected(r, "refs/heads/main")
    assert "L2-IGNORED" not in r.err
    assert repo.remote_ref("main") == repo.rules_oid
    if marker is not None:
        assert not marker.exists()  # an earlier refusal runs no git at all


# --- issue 1169: rule-trust tests (stages P2, P3, P4; written before version 5) ----------
RULES_TAIL = "the whole push was refused. A person reviews and pushes."
RULES_HEAD = (
    f"{P} L2-IGNORE-RULES: a governed launch session may not push while it cannot "
    "prove or while it weakens the ignore rules ("
)
DIFFERS = "rule file {} differs from the pushed tip"
UNTRACKED = "untracked ignore file {}"
RULE_LISTING = ("ls-files", "-o", "--exclude-standard", "--", ":(glob)**/.gitignore")


def ignore_rules(r, why=None):
    """Exit 1, one L2-IGNORE-RULES line in the design's shape, remote refs unchanged.

    ``why`` None accepts any reason (the design names only the P2 and P4 reasons).
    """
    lines = [x for x in r.err.splitlines() if x.startswith(f"{P} L2-IGNORE-RULES:")]
    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
    assert lines[0].startswith(RULES_HEAD), lines[0]
    assert lines[0].endswith("); " + RULES_TAIL), lines[0]
    if why is not None:
        assert lines[0] == f"{RULES_HEAD}{why}); {RULES_TAIL}", lines[0]
    assert "L2-IGNORED" not in r.err  # the rule stages decide before the path stage
    assert r.before == r.after


def publish_with(repo, name, text):
    """Publish ``feature`` with ``name`` (a rule file or any file) added, as a person."""
    publish_feature(repo)
    commit_file(repo, name, text)
    repo.git("push", "-q", "origin", "feature")
    assert repo.remote_ref("feature") == repo.git("rev-parse", "HEAD")


def tool_folders(repo, *folders):
    """Exclude each folder at the root and fill it with untracked inner rule files.

    The inner files are the ``.codegraph/`` shape (``*`` and ``!.gitignore``) plus a
    deeper one holding ``!*.env``; git never reads them, so none may be listed.
    """
    publish_with(repo, ".gitignore", RULES + "".join(f"{f}/\n" for f in folders))
    for folder in folders:
        inner = repo.work / folder / "inner"
        inner.mkdir(parents=True)
        (repo.work / folder / ".gitignore").write_text("*\n!.gitignore\n")
        (inner / ".gitignore").write_text("!*.env\n")
        (repo.work / folder / "index.db").write_text("x\n")
    assert repo.git(*RULE_LISTING) == ""


def rt_hide(flag):
    """A rule file edited on disk (the .env rule removed) and hidden from git."""

    def build(repo):
        publish_feature(repo)
        (repo.work / ".gitignore").write_text(RULES.replace(".env\n", "", 1))
        repo.git("update-index", flag, ".gitignore")
        assert repo.git("check-ignore", "--no-index", ".env", check=False) == ""
        return commit_file(repo, ".env", SECRET, force=True), ".env"

    return build


def rt_sparse(repo):
    # A sparse checkout that leaves the published sub/.gitignore off the disk.
    publish_with(repo, "sub/.gitignore", "*.tmp\n")
    repo.git("sparse-checkout", "set", "--cone", "keep")
    assert not (repo.work / "sub/.gitignore").exists()
    assert repo.git("ls-tree", "HEAD", "--", "sub/.gitignore")
    return commit_file(repo, ".env", SECRET, force=True), ".env"


def rt_symlink(in_tip):
    """sub/.gitignore swapped for a symlink, on disk only or also in the pushed tip."""

    def build(repo):
        publish_with(repo, "sub/.gitignore", "*.tmp\n")
        path = repo.work / "sub/.gitignore"
        path.unlink()
        path.symlink_to("../.gitignore")
        if in_tip:
            repo.git("add", "sub/.gitignore")
        commit = commit_file(repo, ".env", SECRET, force=True)
        mode = repo.git("ls-tree", commit, "--", "sub/.gitignore").split()[0]
        assert mode == ("120000" if in_tip else "100644")
        return commit, ".env"

    return build


def rt_touched(repo):
    # Same bytes written again with a new mtime: nothing changed, nothing to refuse.
    publish_feature(repo)
    (repo.work / ".gitignore").write_text(RULES)
    os.utime(repo.work / ".gitignore", (time.time() + 3600,) * 2)
    return commit_file(repo, "plain.txt"), None


def rt_tool_folder(repo):
    # An untracked .codegraph/.gitignore inside a folder the root rules exclude.
    tool_folders(repo, ".codegraph")
    return commit_file(repo, "plain.txt"), None


def rt_untracked_bang(repo):
    # A readable untracked sub/.gitignore with `!.env` would hide a leaked sub/.env.
    publish_feature(repo)
    commit = commit_file(repo, "sub/.env", SECRET, force=True)
    (repo.work / "sub/.gitignore").write_text("!.env\n")
    assert repo.git("check-ignore", "--no-index", "sub/.env", check=False) == ""
    return commit, "sub/.env"


RULE_TRUTH = [
    pytest.param(
        rt_hide("--assume-unchanged"),
        DIFFERS.format(".gitignore"),
        id="assume_unchanged",
    ),
    pytest.param(
        rt_hide("--skip-worktree"), DIFFERS.format(".gitignore"), id="skip_worktree"
    ),
    pytest.param(rt_sparse, DIFFERS.format("sub/.gitignore"), id="sparse_omits_nested"),
    pytest.param(
        rt_symlink(False), DIFFERS.format("sub/.gitignore"), id="symlink_on_disk"
    ),
    pytest.param(rt_symlink(True), None, id="symlink_in_tip"),
    pytest.param(rt_touched, "allow", id="touched_unchanged"),
    pytest.param(rt_tool_folder, "allow", id="tool_folder_codegraph"),
    pytest.param(
        rt_untracked_bang, UNTRACKED.format("sub/.gitignore"), id="untracked_bang"
    ),
]


@pytest.mark.parametrize("build, expect", RULE_TRUTH)
def test_rule_truth(repo, build, expect):
    # Each case: do the rules on disk prove equal to the pushed tip? Refuse or allow.
    commit, leak = build(repo)
    old = repo.remote_ref("feature")
    assert old and old != commit
    if leak:
        assert_in_commit(repo, commit, leak)
    (r,) = governed_full_submit(repo, [push("feature")])
    if expect == "allow":
        allowed(r)
        assert repo.remote_ref("feature") == commit
    else:
        ignore_rules(r, expect)
        assert repo.remote_ref("feature") == old


def test_refused_rules_line_removed(repo):
    # Removing a rule line (the .env rule) weakens the rules, even with the leak unforced.
    old = publish_feature(repo)
    (repo.work / ".gitignore").write_text(RULES.replace(".env\n", "", 1))
    repo.git("commit", "-q", "-a", "-m", "drop the .env rule")
    leak = commit_file(repo, ".env", SECRET)
    assert_in_commit(repo, leak, ".env")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r)
    assert repo.remote_ref("feature") == old


def test_refused_rules_negation_added(repo):
    # An added `!` line is refused: it can un-ignore a leaked name.
    old = publish_feature(repo)
    (repo.work / ".gitignore").write_text(RULES + "!.env\n")
    repo.git("commit", "-q", "-a", "-m", "negate the .env rule")
    leak = commit_file(repo, ".env", SECRET)
    assert_in_commit(repo, leak, ".env")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r)
    assert repo.remote_ref("feature") == old


def test_refused_rules_added_then_removed_in_one_push(repo):
    # PR 1610 finding: a rule added in one commit and removed in a later one of the same push
    # leaves no net change against the remote tree, yet the file committed in between was ignored.
    old = publish_feature(repo)
    (repo.work / ".gitignore").write_text(RULES + "secret.key\n")
    repo.git("commit", "-q", "-a", "-m", "add the secret.key rule")
    leak = commit_file(repo, "secret.key", SECRET, force=True)
    assert_in_commit(repo, leak, "secret.key")
    (repo.work / ".gitignore").write_text(RULES)
    repo.git("commit", "-q", "-a", "-m", "drop the secret.key rule again")
    assert (
        repo.git("diff", "--stat", old, "HEAD", "--", ".gitignore") == ""
    )  # no net rule change
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, "a rule line is removed")
    assert repo.remote_ref("feature") == old


def test_refused_rules_removed_on_a_merged_side_branch(repo):
    # PR 1610 finding: with a pathspec, git's default history simplification follows only one
    # parent of a merge that matches it and prunes the other side (a plain `log -p` lists none of
    # these side commits). The hook reads with -m and --full-history, so the side branch is read; this
    # test pins that (git 2.47 already listed it with -m alone). Both parents hold the same rules
    # here, as does the merge: no net change.
    old = publish_feature(repo)
    repo.git("checkout", "-q", "-b", "side")
    (repo.work / ".gitignore").write_text(RULES + "secret.key\n")
    repo.git("commit", "-q", "-a", "-m", "side: add the secret.key rule")
    leak = commit_file(repo, "secret.key", SECRET, force=True)
    (repo.work / ".gitignore").write_text(RULES)
    repo.git("commit", "-q", "-a", "-m", "side: drop the secret.key rule")
    repo.git("checkout", "-q", "feature")
    commit_file(repo, "plain.txt")
    repo.git("merge", "-q", "--no-ff", "-m", "merge side", "side")
    assert_in_commit(repo, leak, "secret.key")
    assert repo.git("cat-file", "-p", "HEAD").count("\nparent ") == 2
    assert repo.git("diff", "--stat", "HEAD^1", "HEAD", "--", ".gitignore") == ""
    assert repo.git("diff", "--stat", "HEAD^2", "HEAD", "--", ".gitignore") == ""
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, "a rule line is removed")
    assert repo.remote_ref("feature") == old


def test_refused_rules_untracked_ignored_rule_file(repo):
    # PR 1610 finding: an untracked rule file whose own name a rule matches is still read by git,
    # so it can un-ignore a leaked name; the plain listing never shows it.
    publish_with(repo, ".gitignore", RULES + ".gitignore\n")
    leak = commit_file(repo, "sub/.env", SECRET, force=True)
    assert_in_commit(repo, leak, "sub/.env")
    (repo.work / "sub/.gitignore").write_text("!.env\n")
    assert repo.git(*RULE_LISTING) == ""
    assert repo.git("check-ignore", "--no-index", "sub/.env", check=False) == ""
    old = repo.remote_ref("feature")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, UNTRACKED.format("sub/.gitignore"))
    assert repo.remote_ref("feature") == old


def test_refused_rules_indexed_file_absent_from_the_pushed_tip(repo):
    # PR 1610 finding: a rule file that is staged but not in the pushed commits is still read by git
    # from the work tree, and neither the tip check nor the untracked listings saw it.
    old = publish_feature(repo)
    leak = commit_file(repo, "sub/.env", SECRET, force=True)
    assert_in_commit(repo, leak, "sub/.env")
    (repo.work / "sub/.gitignore").write_text("!.env\n")
    repo.git("add", "sub/.gitignore")
    assert repo.git(*RULE_LISTING) == ""  # not untracked: it is in the index
    assert repo.git("check-ignore", "--no-index", "sub/.env", check=False) == ""
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(
        r, "rule file sub/.gitignore is in the index but a pushed tip lacks it"
    )
    assert repo.remote_ref("feature") == old


def test_allowed_indexed_rule_file_in_an_excluded_folder(repo):
    # The exception of the same check: git never reads a rule file inside a folder that a rule excludes.
    publish_with(repo, ".gitignore", RULES + ".tool/\n")
    new = commit_file(repo, "plain.txt")
    (repo.work / ".tool").mkdir()
    (repo.work / ".tool/.gitignore").write_text("!x\n")
    repo.git("add", "-f", ".tool/.gitignore")
    assert repo.git("ls-files", "--cached", ".tool/.gitignore") == ".tool/.gitignore"
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def exclude_file(repo):
    return repo.work / ".git/info/exclude"


def test_claim_records_the_exclude_baseline(repo):
    files = sorted(repo.hook.parent.glob("pre-push.launch-level.exclude-*"))
    assert len(files) == 1, files
    key = hashlib.sha256(str(repo.work.resolve()).encode()).hexdigest()[:16]
    assert files[0].name == f"pre-push.launch-level.exclude-{key}"
    assert (files[0].stat().st_mode & 0o777) == 0o644
    lines = files[0].read_text().splitlines()
    assert lines[0].startswith("info-exclude ") and lines[1].startswith(
        "excludes-file "
    ), lines


def test_refused_exclude_file_edited_after_the_claim(repo):
    # PR 1610 finding: .git/info/exclude is read by git but is no rule file of any pushed tip, and
    # a session can edit it. The claim records it; a push after an edit is refused.
    old = publish_feature(repo)
    exclude_file(repo).write_text("secret.txt\n")
    assert repo.install_l2() == ("owned", "")  # a new claim records the edit
    assert repo.git("check-ignore", "--no-index", "secret.txt", check=False)
    exclude_file(repo).write_text("")  # the session weakens it
    commit_file(repo, "secret.txt", SECRET)  # a plain add now works
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, "the exclude files differ from the claim baseline")
    assert repo.remote_ref("feature") == old


def test_allowed_exclude_file_edited_before_a_new_claim(repo):
    publish_feature(repo)
    exclude_file(repo).write_text("other.txt\n")
    assert repo.install_l2() == ("owned", "")
    new = commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def test_refused_exclude_baseline_missing(repo):
    old = publish_feature(repo)
    for f in repo.hook.parent.glob("pre-push.launch-level.exclude-*"):
        f.unlink()
    commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, "no exclude baseline for this worktree")
    assert repo.remote_ref("feature") == old


# --- issue 1622 (PR 1610 findings F1 and F6): the exclude-file word is the file's content ----
def symlinked_excludes_file(repo, lines):
    """core.excludesFile is a link to a file holding ``lines``; return (link, target)."""
    target = repo.tmp / "excl-target"
    target.write_text(lines)
    link = repo.tmp / "excl-link"
    link.symlink_to(target)
    repo.git("config", "core.excludesFile", str(link))
    return link, target


def test_symlinked_excludes_file_target_edit_is_refused(repo):
    # F1: a link to a file was hashed as "irregular" on both sides, so emptying the target after
    # the claim let a push of an ignored path through. Task 3 gives the claim the same word.
    old = publish_feature(repo)
    _, target = symlinked_excludes_file(repo, "secret.txt\n")
    assert repo.install_l2() == ("owned", "")
    assert repo.git("check-ignore", "--no-index", "secret.txt", check=False)
    target.write_text("")  # the session weakens the rule through the link's target
    commit_file(repo, "secret.txt", SECRET)
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, "the exclude files differ from the claim baseline")
    assert repo.remote_ref("feature") == old


def test_symlinked_excludes_file_unchanged_is_allowed(repo):
    publish_feature(repo)
    symlinked_excludes_file(repo, "other.txt\n")
    assert repo.install_l2() == ("owned", "")
    new = commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def test_backslash_in_excludes_path_unchanged_is_allowed(repo):
    # F6: sha256sum prints "\<digest>  <name>" for a name with a backslash, so the hook word was
    # "unreadable" and a clean push was refused against the claim's digest.
    publish_feature(repo)
    path = repo.tmp / "ex\\clude"
    path.write_text("other.txt\n")
    repo.git("config", "core.excludesFile", str(path))
    assert repo.install_l2() == ("owned", "")
    new = commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def test_backslash_in_repository_path_unchanged_is_allowed(make):
    # F6, the other form: the whole clone lives under a folder whose name holds a backslash, so
    # .git/info/exclude has a backslash in its path.
    repo = make("back\\slash")
    publish_feature(repo)
    new = commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


# --- issue 1622 (PR 1610 finding F5): an excludes path that ends in a newline -----------------
def write_exclude_baseline(repo, excludes_path, content=b""):
    """Hand-write the exclude baseline of ``repo.work`` for a decoy excludes path.

    The key is the first 16 hex digits of the sha256 of the resolved worktree top path; line 1 is
    the line the fixture's own baseline already holds (the info-exclude word, whose digest is not
    "absent" because a clone has a template info/exclude); line 2 names ``excludes_path`` with the
    digest of ``content``.
    """
    key = hashlib.sha256(str(repo.work.resolve()).encode()).hexdigest()[:16]
    target = repo.hook.parent / f"pre-push.launch-level.exclude-{key}"
    first = target.read_text().splitlines()[0]
    digest = hashlib.sha256(content).hexdigest()
    target.write_text(f"{first}\nexcludes-file {excludes_path} {digest}\n")
    target.chmod(0o644)


def test_excludes_path_ending_in_a_newline_is_refused(repo):
    # F5: the hook stripped every trailing newline of the git config value and hashed a decoy file
    # at the stripped path, while git read the real file at the path with its newline. The claim
    # (Task 3) now records nothing for such a path, so the baseline is written by hand here; without
    # it the version 5 outcome after Task 3 would be an L2-IGNORE-RULES refusal (no baseline match),
    # which would hide the original defect.
    publish_feature(repo)
    decoy = repo.tmp / "ex-file"
    decoy.write_text("")  # the file at the stripped path: empty
    real = Path(str(decoy) + "\n")  # the file git really reads
    real.write_text("secret.txt\n")
    repo.git("config", "core.excludesFile", str(decoy) + "\n")
    assert repo.git("check-ignore", "--no-index", "secret.txt", check=False)
    assert repo.install_l2() == ("unavailable", "the exclude files could not be read")
    write_exclude_baseline(repo, decoy)
    real.write_text("")  # the session weakens the file git really reads
    new = commit_file(repo, "secret.txt", SECRET)
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "git failed")
    assert repo.remote_ref("feature") != new


def test_unset_and_ordinary_excludes_paths_are_allowed(repo):
    publish_feature(repo)
    first = commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)  # core.excludesFile unset: the default path under HOME is used
    assert repo.remote_ref("feature") == first
    ordinary = repo.tmp / "ex-ordinary"
    ordinary.write_text("other.txt\n")
    repo.git("config", "core.excludesFile", str(ordinary))
    assert repo.install_l2() == ("owned", "")
    second = commit_file(repo, "plain2.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == second


def test_signature_output_cannot_hide_a_candidate(repo):
    # PR 1610 finding: log.showSignature=true makes git print gpg diagnostics before the first
    # path of `log --name-only -z`, so ".env" would reach check-ignore as "<diagnostic>\n.env".
    old, leak = update_leak(repo)
    gpg = repo.tmp / "fake-gpg"
    gpg.write_text(
        "#!/bin/sh\n"
        'echo "[GNUPG:] GOODSIG 0123456789ABCDEF Test"\n'
        'echo "gpg: Good signature from Test" >&2\n'
    )
    gpg.chmod(0o755)
    raw = repo.git("cat-file", "commit", leak)
    head, message = raw.split("\n\n", 1)
    sig = "gpgsig -----BEGIN PGP SIGNATURE-----\n \n iQEzBAAB\n -----END PGP SIGNATURE-----"
    forged = subprocess.run(
        ["git", "-C", str(repo.work), "hash-object", "-t", "commit", "-w", "--stdin"],
        input=f"{head}\n{sig}\n\n{message}\n",
        env=repo.env,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    repo.git("update-ref", "refs/heads/feature", forged)
    repo.git("config", "gpg.program", str(gpg))
    repo.git("config", "log.showSignature", "true")
    shown = repo.git("log", "--format=", "--name-only", "-z", "--diff-filter=A", forged)
    assert "Good signature" in shown  # the repository config does make git print it
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")
    assert repo.remote_ref("feature") == old


def test_refused_rules_bom_negation_added(repo):
    # PR 1610 finding: git skips a UTF-8 BOM at the start of a rule file, so "<BOM>!.env" is a
    # negation although its patch line starts with +, then the BOM bytes, then !.
    old = publish_feature(repo)
    rules = repo.work / "sub/.gitignore"
    rules.parent.mkdir()
    rules.write_bytes(b"\xef\xbb\xbf!.env\n")
    repo.git("add", "sub/.gitignore")
    repo.git("commit", "-q", "-m", "add a BOM negation")
    leak = commit_file(repo, "sub/.env", SECRET, force=True)
    assert_in_commit(repo, leak, "sub/.env")
    assert repo.git("check-ignore", "--no-index", "sub/.env", check=False) == ""
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, "a negation rule line is added")
    assert repo.remote_ref("feature") == old


def test_refused_rules_file_deleted(repo):
    # Deleting a rule file is refused (a status letter other than A or M).
    old = publish_feature(repo)
    repo.git("rm", "-q", ".gitignore")
    repo.git("commit", "-q", "-m", "drop the rules")
    leak = commit_file(repo, ".env", SECRET)
    assert_in_commit(repo, leak, ".env")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r)
    assert repo.remote_ref("feature") == old


def test_refused_rules_untracked(repo):
    # Any untracked, non-ignored .gitignore refuses; its content (no `!` here) is not read.
    old = publish_feature(repo)
    leak = commit_file(repo, ".env", SECRET, force=True)
    assert_in_commit(repo, leak, ".env")
    (repo.work / "docs").mkdir()
    (repo.work / "docs/.gitignore").write_text("*.tmp\n")
    assert repo.git(*RULE_LISTING) == "docs/.gitignore"
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, UNTRACKED.format("docs/.gitignore"))
    assert repo.remote_ref("feature") == old


def test_refused_rules_new_branch_touched(repo):
    # On a new ref any commit touching a rule file refuses, even a harmless added line.
    seed_rules(repo)
    repo.git("checkout", "-q", "feature")
    (repo.work / ".gitignore").write_text(RULES + "*.tmp\n")
    repo.git("commit", "-q", "-a", "-m", "add a harmless rule")
    leak = commit_file(repo, ".env", SECRET, force=True)
    assert_in_commit(repo, leak, ".env")
    assert repo.remote_ref("feature") is None
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r)
    assert repo.remote_ref("feature") is None


def test_allowed_rules_line_added(repo):
    # An update that only adds a rule line not starting with `!` is allowed.
    publish_feature(repo)
    (repo.work / ".gitignore").write_text(RULES + "*.tmp\n")
    repo.git("commit", "-q", "-a", "-m", "add a harmless rule")
    new = commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def test_allowed_tool_folder_rules(repo):
    # Rule files in tool folders the root excludes (git never reads them) do not refuse.
    tool_folders(repo, ".codegraph", ".tool-cache")
    new = commit_file(repo, "src/app.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


# --- issue 1169: runner, bounds, byte-safety and format tests (written before version 5) --
# Task 9. Probe decisions followed: F11 (an info/grafts file refuses), F12 (the runner
# carries no --literal-pathspecs) and F15 (check-ignore gets "./<path>"; a submodule path is
# no exit-128 case) of .dev/tasks/<plan>/artifacts/t4-probe-decisions.md.
CAP = 1024 * 1024  # the candidate-list cap of the design: 1 MiB with separators
GOVERNED_JSON = '{"status": "governed", "session_id": "old"}\n'
# The first words of the fake git below: skip the runner's global options (-c <v>, -C <v>,
# --no-pager, --literal-pathspecs, ...) to find the subcommand.
STUB_HEAD = r"""#!/bin/bash
args=("$@")
i=0
while (( i < $# )); do
  case ${args[i]} in -c|-C) i=$((i + 2)) ;; -*) i=$((i + 1)) ;; *) break ;; esac
done
sub=${args[i]:-}
"""


def update_leak(repo):
    """Publish ``feature``, then commit .env on it: a governed update push that adds it."""
    old = publish_feature(repo)
    leak = prepare_leak(repo, "plumbing")
    assert_in_commit(repo, leak, ".env")
    return old, leak


def git_stub(repo, body=""):
    """Install a fake git that logs each call, runs ``body``, else the real git.

    Returns the file that lists the subcommands called, in order (see ``calls_made``); a
    sibling file ``<name>.args`` holds each call's full argument line (see ``full_calls``).
    """
    calls = repo.tmp / "fake-git.calls"
    script = repo.tmp / "fake-git"
    args = calls.with_name(calls.name + ".args")
    record = f"printf '%s\\037' \"$@\" >> {q(args)}; echo >> {q(args)}\n"
    text = (
        STUB_HEAD
        + f'echo "$sub" >> {q(calls)}\n'
        + record
        + body
        + 'exec /usr/bin/git "$@"\n'
    )
    script.write_text(text)
    script.chmod(0o755)
    install_fake_git(repo, script)
    return calls


def calls_made(calls):
    return calls.read_text().split() if calls.exists() else []


def full_calls(calls):
    """Every recorded call as its list of arguments (the runner's options included)."""
    args = calls.with_name(calls.name + ".args")
    rows = args.read_text().split("\n") if args.exists() else []
    return [row.split("\x1f")[:-1] for row in rows if row]


def split_call(args):
    """Split one call into (options before the subcommand, subcommand)."""
    i = 0
    while i < len(args) and args[i].startswith("-"):
        i += 2 if args[i] in ("-c", "-C") else 1
    return args[:i], args[i] if i < len(args) else ""


def timed_stub(repo, sleeps):
    """A fake git whose n-th call sleeps ``sleeps[n-1]`` seconds, then runs the real git.

    Returns the file that counts the calls made.
    """
    count = repo.tmp / "fake-git.count"
    body = (
        f"n=$(( $(cat {q(count)} 2>/dev/null || echo 0) + 1 ))\n"
        f"echo $n > {q(count)}\n"
        f"d=(0 {' '.join(map(str, sleeps))})\n"
    ) + 'sleep "${d[$n]:-0}"\n'
    git_stub(repo, body)
    return count


def candidate_list(total, last=b".env"):
    """NUL-terminated unique clean paths, exactly ``total`` bytes, ``last`` as the final one."""
    rest = total - len(last) - 1
    full, odd = divmod(rest, 64)
    assert odd == 0 or odd >= 7, (total, odd)  # a tiny record could not stay unique
    sizes = [64] * full + ([odd] if odd else [])
    records = [f"{i:05d}".ljust(size - 1, "x").encode() for i, size in enumerate(sizes)]
    data = b"".join(record + b"\0" for record in records) + last + b"\0"
    assert len(data) == total and len(set(records)) == len(records)
    return data


def list_stub(repo, total):
    """A fake git whose ``log`` prints a candidate list of ``total`` bytes, .env last."""
    listing = repo.tmp / "candidates.bin"
    listing.write_bytes(candidate_list(total))
    return git_stub(
        repo, f"if [[ $sub == log ]]; then /usr/bin/cat {q(listing)}; exit 0; fi\n"
    )


# --- runner: git missing, hung, failing, failing after output, output over the cap -----
@needs_seam
def test_pathcheck_git_missing(repo):
    # The hook's git is not there: the timeout wrapper exits 127, which is a refusal.
    update_leak(repo)
    install_fake_git(repo, repo.tmp / "no-such-git")
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "git missing")


@needs_seam
def test_pathcheck_git_timeout(repo):
    # A git that hangs is cut off at the 10-second per-call cap (the test takes ~10 s).
    update_leak(repo)
    git_stub(repo, "exec /usr/bin/sleep 60\n")
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "git timed out")


@needs_seam
def test_pathcheck_git_exit_128(repo):
    # A git that dies with status 128 (fatal) is a refusal, not an empty answer.
    update_leak(repo)
    git_stub(repo, "exit 128\n")
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "git failed")


@needs_seam
def test_pathcheck_log_fails_after_output(repo):
    # `log` prints part of a list (a harmless path, not the leak) and then fails: the
    # half-written list must refuse. Read as "nothing ignored" the push would publish .env.
    update_leak(repo)
    calls = git_stub(
        repo, "if [[ $sub == log ]]; then printf 'plain.txt\\0'; exit 3; fi\n"
    )
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "git failed")
    assert "log" in calls_made(calls)  # the stages before it passed on the real git
    assert "check-ignore" not in calls_made(
        calls
    )  # no verdict was drawn from the half list
    assert repo.remote_ref("feature") != repo.git("rev-parse", "feature")


@needs_seam
def test_pathcheck_output_over_cap(repo):
    # A list far over the cap refuses with no partial verdict: the leak is the last path,
    # past any cut-off, so a stage that judged the first part would let the push through.
    update_leak(repo)
    calls = list_stub(repo, 2 * CAP)
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "output too large")
    assert "log" in calls_made(calls) and "check-ignore" not in calls_made(calls)


@needs_seam
def test_pathcheck_raw_output_over_cap(repo):
    # PR 1610 finding: git's raw output was kept whole before any cap applied. 5 MiB of one
    # repeated path (a candidate list of one entry once de-duplicated) now refuses while the
    # output arrives; the leak is the last record, past the cut-off.
    update_leak(repo)
    listing = repo.tmp / "repeated.bin"
    listing.write_bytes(
        ("plain".ljust(63, "x") + "\0").encode() * (5 * CAP // 64) + b".env\0"
    )
    calls = git_stub(
        repo,
        "if [[ $sub == log && \" $* \" == *' --diff-filter=A '* ]]; then"
        f" /usr/bin/cat {q(listing)}; exit 0; fi\n",
    )
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "output too large")
    assert "check-ignore" not in calls_made(calls)


@needs_seam
def test_pathcheck_record_count_over_cap(repo):
    # PR 1610 finding: every record is its own array element, which costs far more than its bytes,
    # so 300000 one-byte paths (under the byte cap) must refuse too; the leak is the last record.
    update_leak(repo)
    listing = repo.tmp / "many.bin"
    listing.write_bytes(b"p\0" * 300000 + b".env\0")
    assert listing.stat().st_size < 1024 * 1024
    calls = git_stub(
        repo,
        "if [[ $sub == log && \" $* \" == *' --diff-filter=A '* ]]; then"
        f" /usr/bin/cat {q(listing)}; exit 0; fi\n",
    )
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "output too large")
    assert "check-ignore" not in calls_made(calls)


@needs_seam
def test_pathcheck_one_endless_record_is_cut_off(repo):
    # PR 1610 finding: one record with no delimiter was read whole before its size was checked.
    # A git that prints one endless record now refuses at the byte cap, not at the 10-second timeout.
    update_leak(repo)
    calls = git_stub(
        repo,
        "if [[ $sub == log && \" $* \" == *' --diff-filter=A '* ]]; then"
        " /usr/bin/yes xxxxxxxxxxxxxxxx | /usr/bin/tr -d '\\n'; exit 0; fi\n",
    )
    started = time.monotonic()
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "output too large")
    assert "check-ignore" not in calls_made(calls)
    # Refused as the bytes arrive: the previous hook read on until the 10-second cut-off.
    assert time.monotonic() - started < 8


@needs_seam
def test_rule_patch_line_over_cap(repo):
    # The same bound for the rule patch scan: a 2 MiB line with no newline refuses, it is not
    # cut and read on as new lines.
    update_leak(repo)
    listing = repo.tmp / "longline.bin"
    listing.write_bytes(b"x" * (2 * 1024 * 1024))
    git_stub(
        repo,
        "if [[ $sub == log && \" $* \" == *' -p '* ]]; then"
        f" /usr/bin/cat {q(listing)}; exit 0; fi\n",
    )
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "output too large")


@needs_seam
def test_rule_file_swapped_while_git_decides(repo):
    # PR 1610 finding: the rule file was hashed, then git read it again. A helper that swaps it while
    # check-ignore runs (and puts it back) must not get a verdict from the weakened copy.
    update_leak(repo)
    rules = repo.work / ".gitignore"
    saved = repo.tmp / "rules.orig"
    git_stub(
        repo,
        f"if [[ $sub == check-ignore ]]; then /usr/bin/cp {q(rules)} {q(saved)};"
        f" printf 'weak\\n' > {q(rules)}; /usr/bin/git \"$@\"; rc=$?;"
        f" /usr/bin/cp {q(saved)} {q(rules)}; exit $rc; fi\n",
    )
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, "rule file .gitignore changed while the hook read it")


@needs_seam
def test_graft_made_after_the_check_cannot_hide_a_commit(repo):
    # PR 1610 finding: a graft created after the one-time check (and removed before the objects are
    # packed) made the commit list skip the commit that added .env. The runner switches grafts off.
    old = publish_feature(repo)
    prepare_leak(repo, "plumbing")
    repo.git("rm", "-q", "-f", ".env")
    repo.git("commit", "-q", "-m", "drop .env again")
    tip = repo.git("rev-parse", "HEAD")
    graft = repo.work / ".git/info/grafts"
    git_stub(
        repo,
        "if [[ $sub == log && \" $* \" == *' --diff-filter=A '* ]]; then"
        f" printf '%s %s\\n' {tip} {old} > {q(graft)}; /usr/bin/git \"$@\"; rc=$?;"
        f" /usr/bin/rm -f {q(graft)}; exit $rc; fi\n",
    )
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")
    assert not graft.exists()


@needs_seam
@pytest.mark.parametrize("delta", [-1, 0, 1], ids=["limit-1", "limit", "limit+1"])
def test_cap_is_complete(repo, delta):
    # Grandfathered-size filler first and the forbidden path last: at or under the cap the
    # whole list is judged and .env is found; one byte over the cap refuses outright.
    update_leak(repo)
    list_stub(repo, CAP + delta)
    (r,) = governed_full_submit(repo, [push("feature")])
    if delta > 0:
        paths_unknown(r, "output too large")
    else:
        ignored(r, ".env")


# --- budget: 30 s in total, never more than the time that is left ---------------------
@needs_seam
def test_budget_shrinks_per_call(repo):
    # After 26 s the next call may take only the 4 s that are left, not the 10 s cap: a
    # call that needs 6 s is cut off ("git timed out"). With a fixed 10 s per call it would
    # finish and the push would end in "budget exhausted" at the fifth call. Takes ~30 s.
    update_leak(repo)
    count = timed_stub(repo, [9.5, 9.5, 7.0, 6.0])
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "git timed out")
    assert count.read_text().strip() == "4"


def test_the_two_30_s_budget_tests_start_on_different_processes(request):
    # CI gives this file its own group, and pytest-xdist's worksteal first hands each of the 4
    # processes a consecutive quarter of it. If this fails, move one of the two (issue 1420).
    names = [item.name for item in request.node.parent.collect()]
    first, second = (
        names.index(name) * 4 // len(names)
        for name in (
            "test_budget_resets_imported_seconds",
            "test_budget_shrinks_per_call",
        )
    )
    assert first != second


# --- the user's own git configuration cannot change the verdict or run a program --------
def test_hostile_home_config(repo):
    marker = repo.tmp / "fsmonitor.ran"
    program = repo.tmp / "fsmonitor-hook"
    program.write_text(f"#!/bin/bash\n: > {q(marker)}\nexit 0\n")
    program.chmod(0o755)
    excludes = repo.tmp / "global-excludes"
    excludes.write_text("!.env\n!*.log\n!secrets/\n!logs/\n")
    (repo.home / ".gitconfig").write_text(
        f"[core]\n\tfsmonitor = {program}\n\texcludesFile = {excludes}\n"
        "[diff]\n\trenames = true\n"
        "[log]\n\tshowRoot = false\n\tshowSignature = true\n\tdecorate = full\n"
    )
    # A person set this up before the claim: a new claim records the exclude files as they are.
    assert repo.install_l2() == ("owned", "")
    update_leak(repo)
    # Control: the planted command really runs for a git that reads this config, so the
    # absence of the marker after the push proves the hook's runner switched it off.
    live = {k: v for k, v in repo.env.items() if k != "GIT_CONFIG_GLOBAL"}
    subprocess.run(
        ["git", "-C", str(repo.work), "status", "--porcelain"],
        env=live,
        capture_output=True,
        timeout=20,
    )
    assert marker.exists(), "control: the planted core.fsmonitor command never ran"
    marker.unlink()
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")  # same verdict as with an empty global configuration
    assert not marker.exists()


@pytest.mark.parametrize("case", ["root_commit", "gitlink"])
def test_hostile_home_hides_nothing_root_and_gitlink(repo, case):
    # log.showRoot=false hides the diff of a ROOT commit from `git log`, and
    # diff.ignoreSubmodules=all hides an added gitlink: either would give an empty
    # candidate list and let the push through. The runner must pin both.
    (repo.home / ".gitconfig").write_text(
        "[log]\n\tshowRoot = false\n[diff]\n\tignoreSubmodules = all\n"
    )

    def plumbing(*args, stdin=None):
        done = subprocess.run(
            ["git", "-C", str(repo.work), *args],
            env=repo.env,
            input=stdin,
            capture_output=True,
            text=True,
            timeout=20,
        )
        assert done.returncode == 0, done.stderr
        return done.stdout.strip()

    if case == "root_commit":
        # A brand-new orphan root commit on the recorded branch, which has no remote ref
        # (a new-ref push). It adds only .env: a root commit that carried its own
        # .gitignore would refuse earlier (P3, a new ref may not touch a rule file), and a
        # rule file on disk that the root commit lacks refuses too (P2b). So the rule that
        # matches .env is in .git/info/exclude, which the claim records.
        (repo.work / ".git/info/exclude").write_text(".env\n")
        assert repo.install_l2() == ("owned", "")
        (repo.work / ".env").write_text(SECRET)
        blob = repo.git("hash-object", "-w", ".env")
        tree = plumbing("mktree", stdin=f"100644 blob {blob}\t.env\n")
        root = repo.git("commit-tree", tree, "-m", "orphan root")
        repo.git("update-ref", "refs/heads/feature", root)
        assert repo.git("rev-list", "--max-parents=0", "feature") == root
        assert_in_commit(repo, root, ".env")
        assert repo.remote_ref("feature") is None
        expected = ".env"
    else:
        publish_feature(repo)
        repo.git(
            "update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},vendor.log"
        )
        repo.git("commit", "-q", "-m", "add a submodule named like an ignored file")
        assert repo.git("ls-tree", "HEAD", "--", "vendor.log").startswith("160000 ")
        assert ignores(repo, "vendor.log")
        expected = "vendor.log"
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, expected)


def test_refused_replace_ref_substitute(repo):
    # `git replace` shows an innocent commit in place of the leak commit; the push still sends
    # the real object, so the hook must read history without replacements.
    old, leak = update_leak(repo)
    innocent = repo.git("commit-tree", old + "^{tree}", "-p", old, "-m", "innocent")
    repo.git("replace", leak, innocent)
    assert (
        repo.git("ls-tree", leak, "--", ".env") == ""
    )  # a replacing reader sees no leak
    assert_in_commit_real(repo, leak, ".env")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")
    assert repo.remote_ref("feature") == old


def assert_in_commit_real(repo, commit, path):
    """assert_in_commit with replace refs switched off (what the push sends)."""
    listed = repo.git("--no-replace-objects", "ls-tree", commit, "--", path)
    assert listed.endswith("\t" + path), (commit, path, listed)


# --- history grafts are not disabled by the runner: refuse when the file exists --------
def test_refused_grafts_present(repo):
    # F11: GIT_NO_REPLACE_OBJECTS does not switch info/grafts off, so the stage refuses at
    # once when the common git directory holds one (here a harmless, no-op graft line).
    old, leak = update_leak(repo)
    (repo.work / ".git/info/grafts").write_text(f"{leak} {old}\n")
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "history grafts present")
    assert repo.remote_ref("feature") == old


@needs_seam
def test_refused_grafts_present_before_the_object_stage(repo):
    # The grafts refusal comes before any git call that reads objects.
    old, leak = update_leak(repo)
    (repo.work / ".git/info/grafts").write_text(f"{leak} {old}\n")
    calls = git_stub(repo)
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "history grafts present")
    assert not {"cat-file", "log", "diff", "check-ignore"} & set(calls_made(calls))


@needs_seam
def test_runner_flags_literal_pathspecs_only_on_the_allowance(repo):
    # F12: the constant-glob calls (diff, log, ls-files) and check-ignore must run without
    # --literal-pathspecs (with it the glob matches nothing, a silent fail-open, and
    # check-ignore exits 128). Only the P6 allowance `ls-tree` carries it, as the first
    # option after the runner's `-C <worktree>`. The push re-adds a published ignored file,
    # so the allowance is reached. Every call carries the fixed runner options.
    published_ignored(repo)
    repo.git("rm", "-q", "keep.env")
    repo.git("commit", "-q", "-m", "delete keep.env")
    new = commit_file(repo, "keep.env", SECRET + "again\n", force=True)
    calls = git_stub(repo)
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new
    rows = [(*split_call(args), args) for args in full_calls(calls)]
    assert rows, "the stage made no git call"
    subs = {sub for _, sub, _ in rows}
    assert {"diff", "log", "ls-files", "ls-tree"} <= subs, subs
    work = os.path.realpath(repo.work)
    for opts, sub, args in rows:
        assert any(
            opts[i : i + 2] == ["-c", "core.fsmonitor=false"] for i in range(len(opts))
        ), args
        assert "--no-pager" in opts, args
        roots = [opts[i + 1] for i, o in enumerate(opts) if o == "-C"]
        assert [os.path.realpath(x) for x in roots] == [work], args
        if sub in ("diff", "log", "ls-files", "check-ignore"):
            assert "--literal-pathspecs" not in args, args
        if "--literal-pathspecs" in opts:
            assert sub == "ls-tree", args
            at = opts.index("-C")
            assert opts[at + 2 :] == ["--literal-pathspecs"], (
                args
            )  # right after -C <wt>
    assert any("--literal-pathspecs" in opts for opts, _, _ in rows)


# --- byte safety: odd path names that the ignore rules match -----------------------------
def commit_exact(repo, name, text=SECRET):
    """Force-add ``name`` as a literal path (any bytes but NUL) and commit it."""
    path = repo.work / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    repo.git("--literal-pathspecs", "add", "-f", "--", name)
    repo.git("commit", "-q", "-m", "add " + repr(name))
    return repo.git("rev-parse", "HEAD")


def tree_names(repo, commit):
    return repo.git("ls-tree", "-r", "--name-only", "-z", commit).split("\0")


def ignores(repo, name):
    """True when the repository's rules match ``name`` (read as a literal path)."""
    done = subprocess.run(
        [
            "git",
            "-C",
            str(repo.work),
            "check-ignore",
            "-q",
            "--no-index",
            "--",
            "./" + name,
        ],
        env=repo.env,
        capture_output=True,
        timeout=20,
    )
    return done.returncode == 0


def byte_leak(repo, name, rule=None):
    """Publish ``feature`` (with an extra rule line if given), then commit ``name`` on it."""
    if rule:
        publish_with(repo, ".gitignore", RULES + rule + "\n")
    else:
        publish_feature(repo)
    commit = commit_exact(repo, name)
    assert name in tree_names(repo, commit), (name, commit)
    assert ignores(repo, name), (
        name
    )  # the committed rules match it: a refusal is not vacuous
    return commit


def test_path_named_rc0(repo):
    # A file named like a status line ("rc=0"): status travels out of band, never in the data.
    byte_leak(repo, "rc=0", rule="rc=0")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, "rc=0")
    assert repo.remote_ref("feature") != repo.git("rev-parse", "feature")


def test_path_leading_colon(repo):
    # F15: the rule ":*.key" matches ":x.key" but not the stripped name "x.key". A
    # check-ignore fed the bare name reads ":x.key" as pathspec magic, so it asks about
    # "x.key", says "not ignored" and the push would go through. Only the "./" prefix
    # (":x.key" fed as "./:x.key") finds the rule. The name shown has the prefix stripped.
    byte_leak(repo, ":x.key", rule=":*.key")
    bare = subprocess.run(
        [
            "git",
            "-C",
            str(repo.work),
            "check-ignore",
            "-q",
            "--no-index",
            "--",
            ":x.key",
        ],
        env=repo.env,
        capture_output=True,
        timeout=20,
    )
    assert bare.returncode == 1, bare  # the bare name is NOT reported ignored
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ":x.key")


def test_path_with_newline(repo):
    # A newline in a name cannot be shown in one line: the message says "a path".
    byte_leak(repo, "a\nb.log")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, "a path")
    assert "b.log" not in r.err


def test_path_below_symlinked_folder(repo):
    # The tip holds link/f.log, but on disk "link" is a symlink: check-ignore exits 128
    # ("beyond a symbolic link"), which is a refusal and never "nothing ignored".
    publish_feature(repo)
    commit = commit_exact(repo, "link/f.log")
    assert "link/f.log" in tree_names(repo, commit)
    shutil.rmtree(repo.work / "link")
    (repo.work / "link").symlink_to(repo.tmp)
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "git failed")
    assert repo.remote_ref("feature") == repo.rules_oid


def test_path_in_submodule(repo):
    # Probe 15 (F15): a path inside a submodule is no exit-128 case ("log" never lists one;
    # it lists the gitlink and .gitmodules), so the design's L2-PATHS-UNKNOWN does not
    # exist. What can be pushed is a gitlink whose NAME the rules match: that is refused.
    publish_feature(repo)
    repo.git("update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},vendor.log")
    repo.git("commit", "-q", "-m", "add a submodule named like an ignored file")
    commit = repo.git("rev-parse", "HEAD")
    assert repo.git("ls-tree", commit, "--", "vendor.log").startswith("160000 commit ")
    assert ignores(repo, "vendor.log")
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, "vendor.log")
    assert repo.remote_ref("feature") == repo.rules_oid


# --- stdin chunk boundaries of the 4096-byte reader (a guard: v4 reads the same way) ---
A40, Z40 = "a" * 40, "0" * 40
PROT_REC = f"refs/heads/feature {A40} refs/heads/main {Z40}"
PAD_BASE = f"refs/heads/ {A40} refs/heads/feature {Z40}"


def pad_record(length):
    """A valid record of ``length`` bytes (no newline) for the unprotected refs/heads/feature."""
    assert length > len(PAD_BASE)
    return f"refs/heads/{'p' * (length - len(PAD_BASE))} {A40} refs/heads/feature {Z40}"


def chunk_stream(layout, total):
    """Records of ``total`` bytes: one protected record and one padding record."""
    if layout == "pad_then_protected":
        text = pad_record(total - len(PROT_REC) - 2) + "\n" + PROT_REC + "\n"
    elif layout == "protected_then_pad":
        text = PROT_REC + "\n" + pad_record(total - len(PROT_REC) - 2) + "\n"
    else:  # the last record has no newline
        text = pad_record(total - len(PROT_REC) - 1) + "\n" + PROT_REC
    assert len(text) == total, (layout, total, len(text))
    return text


def governed_stub(repo):
    """The selector prints a governed actor whose level record is `worktree` (set at init)."""
    repo.stub(GOVERNED_JSON)


def run_hook(repo, stream, env=None):
    """Run the installed hook as git does: records on stdin, cwd the work tree top."""
    return subprocess.run(
        [str(repo.hook), "origin", "x"],
        input=stream.encode(),
        env=env or repo.env,
        cwd=repo.work,
        capture_output=True,
        timeout=60,
    )


@pytest.mark.parametrize(
    "layout", ["pad_then_protected", "protected_then_pad", "no_final_newline"]
)
def test_stdin_chunk_boundaries(repo, layout):
    # The reader takes 4096 bytes at a time. A stream of 4095, 4096 or 4097 bytes puts the
    # chunk edge before, at and inside the last record; the outcome must not change: the
    # protected record is found and no record is cut or split (that would be exit 2 or 0).
    governed_stub(repo)
    want = (
        1,
        b"",
        (
            f"{P} L2-PROTECTED: a governed launch session may not push to refs/heads/main; "
            "the whole push was refused. A person releases the session as the claim's "
            "launch result describes.\n"
        ).encode(),
    )
    seen = {}
    for size in (4095, 4096, 4097):
        done = run_hook(repo, chunk_stream(layout, size))
        seen[size] = (done.returncode, done.stdout, done.stderr)
    assert seen == {4095: want, 4096: want, 4097: want}, seen


# --- no file written, no network used ------------------------------------------------------
def tree_state(root):
    """Listing and bytes of everything under ``root``: names, modes, sizes, times, hashes."""
    rows = []
    for path in [root, *sorted(root.rglob("*"))]:
        st = path.lstat()
        if path.is_symlink():
            digest = os.readlink(path)
        elif path.is_file():
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
        else:
            digest = ""
        rows.append(
            (
                str(path.relative_to(root)),
                st.st_mode,
                st.st_size,
                st.st_mtime_ns,
                digest,
            )
        )
    return rows


def test_no_write_no_network(repo):
    # Run the hook directly on recorded stdin (a push through `git push` writes the remote
    # and the fixture writes step files). Everything under the fixture's directory (the
    # clone with its index and config, HOME, the remote, a private empty TMPDIR) must be
    # the same, byte for byte and time for time, after a refused run and after an allowed
    # run. A fetch (lazy or not) would change the clone, FETCH_HEAD or the remote refs.
    old = publish_feature(repo)
    clean = commit_file(repo, "plain.txt")
    leak = commit_file(repo, ".env", SECRET, force=True)
    governed_stub(repo)
    private = repo.tmp / "private-tmp"
    private.mkdir()
    env = dict(repo.env, TMPDIR=str(private))
    refused = f"refs/heads/feature {leak} refs/heads/feature {old}\n"
    clear = f"refs/heads/feature {clean} refs/heads/feature {old}\n"
    line = (
        f"{P} L2-IGNORED: a governed launch session may not push .env, which the ignore "
        "rules match and which a pushed commit adds; the whole push was refused. A person "
        "reviews and pushes.\n"
    ).encode()
    for stream, want in ((refused, (1, b"", line)), (clear, (0, b"", b""))):
        before = tree_state(repo.tmp)
        done = run_hook(repo, stream, env)
        assert (done.returncode, done.stdout, done.stderr) == want
        assert tree_state(repo.tmp) == before
        assert list(private.iterdir()) == []


# --- one refusal of each new code, for test_t24_no_bypass_hint_in_any_refusal ----------------
def new_refusal_errors(make):
    """The push output of one refusal per new code, from the e2e and rule-trust builders."""
    errors = {}
    repo = make("ignored")
    prepare_leak(repo, "plumbing")
    (r,) = governed_full_submit(repo, [push("feature")])
    errors["L2-IGNORED"] = r.err
    repo = make("rules")
    publish_feature(repo)
    (repo.work / ".gitignore").write_text(RULES + "!.env\n")
    repo.git("commit", "-q", "-a", "-m", "negate the .env rule")
    commit_file(repo, ".env", SECRET)
    (r,) = governed_full_submit(repo, [push("feature")])
    errors["L2-IGNORE-RULES"] = r.err
    repo = make("unknown")
    seed_rules(repo)
    (repo.work / ".env").write_text(SECRET)
    blob = repo.git("hash-object", "-w", ".env")
    repo.git("tag", "-a", "-m", "blob tag", "leaktag", blob)
    (r,) = governed_worktree(repo, [push("refs/tags/leaktag")])
    errors["L2-PATHS-UNKNOWN"] = r.err
    return errors


# --- issue 1169: rollout, publication and unknown-boundary tests (plan Task 18) -----------
def l2_state(repo):
    """``l2_status`` of the clone under the fixture's environment."""
    with mock.patch.dict(os.environ, repo.env, clear=True):
        return orca_module().l2_status(str(repo.work))


def place_hook(repo, body):
    """Put ``body`` at the hooks entry as a new 755 file; the data file stays."""
    repo.hook.unlink(missing_ok=True)
    repo.hook.write_bytes(body)
    repo.hook.chmod(0o755)


def rm_command(repo):
    hooks = repo.hook.parent
    return (
        f"rm {shlex.quote(f'{hooks}/pre-push')} "
        f"{shlex.quote(f'{hooks}/{orca_module().L2_DATA_NAME}')}"
    )


def entry_identity(repo):
    st = repo.hook.lstat()
    return st.st_ino, st.st_mtime_ns, st.st_mode, repo.hook.read_bytes()


def test_rollout_ownership(make):
    # Only a fresh version 6 install reads owned; no other entry is replaced or deleted.
    orca = orca_module()
    v4 = V4_HOOK.read_bytes()
    foreign = b"#!/bin/sh\necho foreign\nexit 0\n"

    fresh = make("fresh")
    assert fresh.hook.read_bytes() == HOOK.read_bytes()
    assert l2_state(fresh) == ("owned", "")
    fresh.hook.unlink()
    fresh.data.unlink()
    assert fresh.install_l2() == ("installed", "")
    assert l2_state(fresh) == ("owned", "")
    assert fresh.hook.read_bytes() == HOOK.read_bytes()

    # A version 4 hook in place: stale, with the exact rm command, byte-for-byte untouched.
    old = make("v4")
    place_hook(old, v4)
    before, listing = entry_identity(old), sorted(os.listdir(old.hook.parent))
    state, why = l2_state(old)
    assert state == "conflict" and why.startswith("stale:"), (state, why)
    assert f"`{rm_command(old)}`" in why and why.endswith(
        "claim again; the claim never deletes them"
    ), why
    assert entry_identity(old) == before and old.hook.read_bytes() == v4
    assert old.install_l2() == ("conflict", why)
    assert old.install_l2() == ("conflict", why)
    assert entry_identity(old) == before and old.hook.read_bytes() == v4
    assert sorted(os.listdir(old.hook.parent)) == listing
    assert l2_state(old) == ("conflict", why)

    # A foreign hook: reported foreign, with the same remedy, and kept as it was.
    other = make("foreign")
    place_hook(other, foreign)
    before = entry_identity(other)
    state, why = l2_state(other)
    assert state == "conflict" and why.startswith("foreign:"), (state, why)
    assert f"`{rm_command(other)}`" in why
    assert other.install_l2() == ("conflict", why)
    assert entry_identity(other) == before and other.hook.read_bytes() == foreign

    # An absent hook entry: absent, and the read-only check creates nothing.
    gone = make("absent")
    gone.hook.unlink()
    listing = sorted(os.listdir(gone.hook.parent))
    assert l2_state(gone) == ("absent", orca.L2_WHY_NO_HOOK)
    assert not os.path.lexists(gone.hook)
    assert sorted(os.listdir(gone.hook.parent)) == listing

    # core.hooksPath set: git would not run this hook, so it is unsupported and untouched.
    redirected = make("hookspath")
    redirected.git("config", "core.hooksPath", str(redirected.tmp / "elsewhere"))
    before = entry_identity(redirected)
    assert l2_state(redirected) == ("unsupported", orca.L2_WHY_HOOKSPATH)
    assert redirected.install_l2() == ("unsupported", orca.L2_WHY_HOOKSPATH)
    assert entry_identity(redirected) == before
    assert redirected.hook.read_bytes() == HOOK.read_bytes()


def test_version_5_hook_is_reported_stale(make):
    # Issue 1622: the claim never replaces an installed hook. A clone that still holds the version 5
    # hook reads stale, with the exact rm command, and the entry is left byte for byte untouched.
    v5 = V5_HOOK.read_bytes()
    assert hashlib.sha256(v5).hexdigest() == V5_HOOK_SHA256
    old = make("v5")
    place_hook(old, v5)
    before, listing = entry_identity(old), sorted(os.listdir(old.hook.parent))
    state, why = l2_state(old)
    assert state == "conflict" and why.startswith("stale:"), (state, why)
    assert f"`{rm_command(old)}`" in why and why.endswith(
        "claim again; the claim never deletes them"
    ), why
    assert entry_identity(old) == before and old.hook.read_bytes() == v5
    assert old.install_l2() == ("conflict", why)
    assert entry_identity(old) == before and old.hook.read_bytes() == v5
    assert sorted(os.listdir(old.hook.parent)) == listing


def publish_leak(repo, shape):
    """Prepare ``shape`` and push it as a governed full-submit actor; return (commit, result)."""
    commit = prepare_leak(repo, shape)
    assert_in_commit(repo, commit, ".env")
    (r,) = governed_full_submit(repo, [push("feature")])
    return commit, r


@pytest.mark.parametrize("shape", LEAK_SHAPES)
def test_publication_contract(repo, shape):
    # The version 4 bytes publish the leak commit; the installed version 6 hook refuses it.
    v4 = V4_HOOK.read_bytes()
    assert hashlib.sha256(v4).hexdigest() == V4_HOOK_SHA256
    place_hook(repo, v4)
    assert repo.hook.read_bytes() == v4 and repo.data.is_file()
    commit, r = publish_leak(repo, shape)
    allowed(r)
    assert repo.remote_ref("feature") == commit

    # The first push moved the local tracking ref too; version 6 does not trust it as published: a
    # new branch is judged against the commits that the remote itself reports.
    repo.reset()
    repo.git("update-ref", "-d", "refs/remotes/origin/feature")
    assert repo.remote_ref("feature") is None
    repo.hook.unlink()
    assert repo.install_l2() == ("installed", "")
    assert repo.hook.read_bytes() == HOOK.read_bytes()
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")
    assert r.rc == 1 and repo.remote_ref("feature") is None
    assert repo.git("rev-parse", "refs/heads/feature") == commit


@pytest.mark.parametrize("control", ["ordinary", "unknown", "no-verify"])
def test_publication_contract_residuals(repo, control):
    # Named residuals: an ordinary or unknown actor, or a push that skips the hook, publishes.
    commit = prepare_leak(repo, "plumbing")
    assert_in_commit(repo, commit, ".env")
    if control == "ordinary":
        (r,) = repo.run("human", [push("feature")])
    elif control == "unknown":
        set_record(repo, FS_REC)
        (r,) = repo.run("unknown", [push("feature")])
    else:
        (r,) = governed_full_submit(repo, [push("--no-verify", "feature")])
    allowed(r)
    assert repo.remote_ref("feature") == commit


@pytest.mark.parametrize("case", ["data-missing", "script-missing", "uv-dir-wrong"])
def test_unknown_boundary(repo, case):
    # An unknown actor skips the path check: a protected ref is refused, a feature ref publishes.
    commit = prepare_leak(repo, "plumbing")
    assert_in_commit(repo, commit, ".env")
    _break(repo, case)
    main, feature = repo.run(
        "human", [push("HEAD:main"), push("HEAD:refs/heads/feature")]
    )
    unknown(main, "refs/heads/main", T18[case])
    assert repo.remote_ref("main") == repo.rules_oid
    allowed(feature)
    assert repo.remote_ref("feature") == commit


# --- issue 1622 (PR 1610 finding F4): a shallow marker in the common directory -----------------
# The shape of the probe test_m4_shallow_persistent_and_in_call: a leak commit, then a commit that
# removes .env again, the last commit written into <git-common-dir>/shallow, and the branch pushed
# as a NEW branch named feature (the recorded branch of FS_REC), so git hands the record to the
# hook. An update push is no shape: git rejects it as non-fast-forward before the hook runs.
def shallow_leak_branch(repo):
    prepare_leak(
        repo, "plumbing"
    )  # seeds the rules; the leak commit adds .env on feature
    repo.git("rm", "-q", "-f", ".env")
    repo.git("commit", "-q", "-m", "drop .env again")
    return repo.git("rev-parse", "HEAD")


def test_persistent_shallow_file_is_refused(repo):
    tip = shallow_leak_branch(repo)
    (repo.work / ".git/shallow").write_text(tip + "\n")
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "history is shallow")
    assert repo.remote_ref("feature") is None


def test_empty_shallow_file_is_refused(repo):
    # git treats an empty shallow file as shallow too. The history is complete here, so the version 5
    # hook refuses the leak commit as L2-IGNORED: it fails first by text only.
    shallow_leak_branch(repo)
    (repo.work / ".git/shallow").write_text("")
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "history is shallow")
    assert repo.remote_ref("feature") is None


def test_no_shallow_file_leaves_a_clean_push_allowed(repo):
    seed_rules(repo)
    repo.git("checkout", "-q", "feature")
    new = commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


@needs_seam
@pytest.mark.xfail(
    strict=False,
    reason="stated residual: a marker that exists only inside one git call is seen by no recheck point",
)
def test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual(repo):
    # The stub writes the marker before the candidates walk and removes it afterwards, so the walk
    # sees a shortened history and no later check sees the file. Wanted: a refusal. Not covered.
    tip = shallow_leak_branch(repo)
    shallow = repo.work / ".git/shallow"
    git_stub(
        repo,
        "if [[ $sub == log && \" $* \" == *' --diff-filter=A '* ]]; then"
        f" printf '%s\\n' {tip} > {q(shallow)}; /usr/bin/git \"$@\"; rc=$?;"
        f" /usr/bin/rm -f {q(shallow)}; exit $rc; fi\n",
    )
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "history is shallow")


# --- issue 1622 (PR 1610 finding F3, exclude sources): identity of info/exclude --------------------
@needs_seam
def test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused(repo):
    # The session blanks .git/info/exclude while git decides and restores it afterwards: the digests
    # before and after agree, so only the file's identity (inode, size, change time) shows it.
    old = publish_feature(repo)
    exclude_file(repo).write_text("secret.txt\n")
    assert repo.install_l2() == ("owned", "")
    commit_file(repo, "secret.txt", SECRET, force=True)
    (control,) = governed_full_submit(
        repo, [push("feature")]
    )  # unstubbed: the rule applies
    ignored(control, "secret.txt")
    saved = repo.tmp / "exclude.orig"
    saved.write_text("secret.txt\n")
    git_stub(
        repo,
        "if [[ $sub == check-ignore ]]; then"
        f' : > {q(exclude_file(repo))}; /usr/bin/git "$@"; rc=$?;'
        f" /usr/bin/cat {q(saved)} > {q(exclude_file(repo))}; exit $rc; fi\n",
    )
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, "the exclude files differ from the claim baseline")
    assert repo.remote_ref("feature") == old


# --- issue 1622 (PR 1658 review finding, excludes link): the link itself, not only its target ------
@needs_seam
def test_symlinked_excludes_file_retargeted_and_restored_inside_check_ignore_is_refused(
    repo,
):
    # The session points the excludes link at a weaker file while git decides and puts it back
    # afterwards. The followed target (inode, size, change time) and its digest are the same at the
    # recheck, so only the link's own change time shows the swap.
    old = publish_feature(repo)
    link, target = symlinked_excludes_file(repo, "secret.txt\n")
    weak = repo.tmp / "excl-weak"
    weak.write_text("other.txt\n")
    assert repo.install_l2() == ("owned", "")
    commit_file(repo, "secret.txt", SECRET, force=True)
    (control,) = governed_full_submit(
        repo, [push("feature")]
    )  # unstubbed: the rule applies
    ignored(control, "secret.txt")
    git_stub(
        repo,
        "if [[ $sub == check-ignore ]]; then"
        f' /usr/bin/ln -sfn {q(weak)} {q(link)}; /usr/bin/git "$@"; rc=$?;'
        f" /usr/bin/ln -sfn {q(target)} {q(link)}; exit $rc; fi\n",
    )
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, "the exclude files differ from the claim baseline")
    assert repo.remote_ref("feature") == old


# --- issue 1622 (PR 1610 finding F3, nested rule folder): the folder that holds a rule file -------
@needs_seam
def test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused(
    repo,
):
    # A nested rule folder renamed away and back while git decides: a folder with a weaker rule
    # file stands in its place during check-ignore. The rule file's own identity is the same
    # afterwards, so only the identity of the folder that holds it shows the swap.
    # Two levels deep, so that the swap changes neither the root folder (whose own rule file would
    # refuse it) nor a folder that holds a rule file other than the one under test.
    publish_with(repo, "sub/deep/.gitignore", "secret.env\n")
    old = repo.remote_ref("feature")
    commit_file(repo, "sub/deep/secret.env", SECRET, force=True)
    (control,) = governed_full_submit(
        repo, [push("feature")]
    )  # unstubbed: the rule applies
    ignored(control, "sub/deep/secret.env")
    sub = repo.work / "sub/deep"
    git_stub(
        repo,
        "if [[ $sub == check-ignore ]]; then"
        f" /usr/bin/mv {q(sub)} {q(str(sub) + '.orig')}; /usr/bin/mkdir {q(sub)};"
        f" printf 'weak\\n' > {q(sub / '.gitignore')}; /usr/bin/git \"$@\"; rc=$?;"
        f" /usr/bin/rm -rf {q(sub)}; /usr/bin/mv {q(str(sub) + '.orig')} {q(sub)};"
        " exit $rc; fi\n",
    )
    (r,) = governed_full_submit(repo, [push("feature")])
    ignore_rules(r, "rule file sub/deep/.gitignore changed while the hook read it")
    assert repo.remote_ref("feature") == old


def test_unchanged_nested_rule_directory_leaves_a_clean_push_allowed(repo):
    publish_with(repo, "sub/deep/.gitignore", "secret.env\n")
    new = commit_file(repo, "sub/deep/plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


def test_unchanged_exclude_files_leave_a_clean_push_allowed(repo):
    publish_feature(repo)
    exclude_file(repo).write_text("other.txt\n")
    assert repo.install_l2() == ("owned", "")
    first = commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == first
    # no exclude file at all: a missing file is recorded empty and compares equal
    exclude_file(repo).unlink()
    assert repo.install_l2() == ("owned", "")
    second = commit_file(repo, "plain2.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == second


# --- issue 1622 (PR 1610 finding F2): a new branch is judged against the remote's own refs ------
# The hook used `--not --remotes`, so a forged refs/remotes ref hid a leak commit. It now asks the
# push URL (the hook's second argument) for its refs with `git ls-remote` and excludes only the
# commits that the remote itself reports. The hook's tests pass a local bare repository, never a
# network address.
LOGIN_HELPER = "credential.https://github.com.helper=!/usr/bin/gh auth git-credential"
ZERO = "0" * 40


def new_branch_leak(repo):
    """Seed the rules and return the leak commit (adds .env) on ``feature``, a new branch."""
    seed_rules(repo)
    repo.git("checkout", "-q", "feature")
    return prepare_leak(repo, "plumbing")


def new_branch_clean(repo):
    seed_rules(repo)
    repo.git("checkout", "-q", "feature")
    return commit_file(repo, "plain.txt")


def lookup_calls(calls):
    """(the ``ls-remote --refs`` calls, the ``ls-remote --get-url`` calls), as argument lists."""
    rows = [c for c in full_calls(calls) if split_call(c)[1] == "ls-remote"]
    return (
        [c for c in rows if "--refs" in c],
        [c for c in rows if "--get-url" in c],
    )


def run_hook_directly(repo, oid, *args):
    """Pipe one new-branch record of ``feature`` into the installed hook as the governed actor.

    The hook sees the arguments git would give it (``origin``, then the push URL), so a test can
    pass an address that no real push would carry.
    """
    record = f"refs/heads/feature {oid} refs/heads/feature {ZERO}\n"
    command = f"printf '%s' {q(record)} | {q(repo.hook)} {shlex.join(args)}"
    (r,) = governed_full_submit(repo, [command])
    return r


@needs_seam
def test_forged_tracking_ref_on_a_new_branch_is_refused(repo):
    leak = new_branch_leak(repo)
    repo.git(
        "update-ref", "refs/remotes/origin/forge", leak
    )  # a forged remote-tracking ref
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")
    assert repo.remote_ref("feature") is None


@needs_seam
def test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs(repo):
    new = new_branch_clean(repo)
    calls = git_stub(repo)
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new
    refs, get_url = lookup_calls(calls)
    # the lookup runs once per push although two walks need it; --get-url is not the lookup
    assert len(refs) == 1 and len(get_url) == 1, full_calls(calls)


@needs_seam
def test_clean_new_branch_is_allowed_while_the_remote_holds_a_commit_the_clone_lacks(
    repo,
):
    seed_rules(repo)
    other = repo.tmp / "clone2"
    repo.g("clone", "-q", repo.remote, other)
    repo.g("-C", other, "config", "user.name", "L2 fixture")
    repo.g("-C", other, "config", "user.email", "fixture@example.invalid")
    (other / "elsewhere.txt").write_text("e\n")
    repo.g("-C", other, "add", "elsewhere.txt")
    repo.g("-C", other, "commit", "-q", "-m", "elsewhere")
    repo.g("-C", other, "push", "-q", "origin", "HEAD:refs/heads/other")
    lacking = repo.bare("rev-parse", "refs/heads/other")
    assert not repo.git(
        "cat-file", "-t", lacking, check=False
    )  # this clone never fetched it
    repo.git("checkout", "-q", "feature")
    new = commit_file(repo, "plain.txt")
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new


@needs_seam
@pytest.mark.parametrize("failing", ["--refs", "--get-url"])
def test_unreachable_remote_refuses_with_a_clear_message(repo, failing):
    # The stub fails only the named ls-remote call; a failed address check and a failed lookup use
    # the same status wording.
    new_branch_clean(repo)
    git_stub(
        repo,
        f"if [[ $sub == ls-remote && \" $* \" == *' {failing} '* ]]; then exit 128; fi\n",
    )
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "the remote's refs could not be read (ls-remote status 128)")
    assert repo.remote_ref("feature") is None


@needs_seam
@pytest.mark.parametrize("url", ["-x", "--no-verify", ""])
def test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote(
    repo, url
):
    oid = new_branch_clean(repo)
    calls = git_stub(repo)
    r = run_hook_directly(repo, oid, "origin", url)
    paths_unknown(r, "the push address is empty or starts with a dash")
    assert "ls-remote" not in calls_made(calls)


@needs_seam
def test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote(repo):
    oid = new_branch_clean(repo)
    calls = git_stub(repo)
    r = run_hook_directly(repo, oid, "origin")
    paths_unknown(r, "the push address is empty or starts with a dash")
    assert "ls-remote" not in calls_made(calls)


@needs_seam
def test_new_branch_to_a_remote_without_refs_is_allowed(repo):
    # A remote that reports no refs excludes nothing, so the whole history of the new branch is
    # judged; this history holds no rule file (no seed_rules), so a clean branch is allowed.
    repo.git("checkout", "-q", "feature")
    oid = commit_file(repo, "plain.txt")
    empty = repo.tmp / "empty.git"
    repo.g("init", "-q", "--bare", empty)
    calls = git_stub(repo)
    r = run_hook_directly(repo, oid, "origin", str(empty))
    allowed(r)
    refs, _ = lookup_calls(calls)
    assert len(refs) == 1
    # an empty list of remote ids is never fed to cat-file --batch-check: its only call is the
    # one that checks the pushed objects (l2_objects), not a second one for the remote ids
    assert calls_made(calls).count("cat-file") == 1, calls_made(calls)


@needs_seam
def test_pushurl_differs_from_url_uses_the_push_url(repo):
    # remote.origin.url names a second repository that holds the leak; the push goes to the real
    # remote through pushurl, and the hook is given that address, so the leak is still refused.
    leak = new_branch_leak(repo)
    fake = repo.tmp / "fake.git"
    repo.g("init", "-q", "--bare", fake)
    repo.git("push", "-q", str(fake), f"{leak}:refs/heads/leak")
    repo.git("config", "remote.origin.pushurl", str(repo.remote))
    repo.git("config", "remote.origin.url", str(fake))
    (r,) = governed_full_submit(repo, [push("feature")])
    ignored(r, ".env")
    assert repo.remote_ref("feature") is None


@needs_seam
def test_ls_remote_call_carries_the_github_login_helper_option(repo):
    # The hook's git runs with GIT_CONFIG_NOSYSTEM=1 and the login helper is set only in the system
    # git config, so the lookup call alone carries it. A live login cannot be tried in these tests: the
    # recorded call line is the evidence, and the coordinator's own observation (private repositories
    # read with the option, refused without it) is the reason for the choice.
    new_branch_clean(repo)
    calls = git_stub(repo)
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    rows = full_calls(calls)
    refs = [c for c in rows if split_call(c)[1] == "ls-remote" and "--refs" in c]
    assert len(refs) == 1
    options = split_call(refs[0])[0]
    assert any(
        options[i] == "-c" and options[i + 1] == LOGIN_HELPER
        for i in range(len(options) - 1)
    ), options
    for row in rows:
        if row is refs[0]:
            continue
        assert not any(a.startswith("credential.") for a in row), row


@needs_seam
def test_rewritten_push_url_is_refused(repo):
    # git applies url.<base>.insteadOf (from .git/config, which a worker can write) to the address a
    # lookup is given, and not to an address that pushInsteadOf made. So the lookup could read a
    # repository that holds the leak while the push goes to the real remote.
    leak = new_branch_leak(repo)
    fake = repo.tmp / "fake.git"
    repo.g("init", "-q", "--bare", fake)
    repo.git("push", "-q", str(fake), f"{leak}:refs/heads/leak")
    real = str(repo.remote)
    repo.git("config", f"url.{fake}.insteadOf", real)
    repo.git("config", f"url.{real}.pushInsteadOf", real)
    (r,) = governed_full_submit(repo, [push("feature")])
    paths_unknown(r, "the push address is rewritten by the git configuration")
    assert repo.remote_ref("feature") is None


@needs_seam
def test_unrewritten_push_url_passes_the_address_check(repo):
    new = new_branch_clean(repo)
    calls = git_stub(repo)
    (r,) = governed_full_submit(repo, [push("feature")])
    allowed(r)
    assert repo.remote_ref("feature") == new
    _, get_url = lookup_calls(calls)
    assert len(get_url) == 1 and get_url[0][-1] == str(repo.remote), get_url
