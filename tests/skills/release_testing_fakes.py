"""Shared test harness for the scripts of the sc-release-testing-protocol skill.

Not a test file (pytest does not collect it). The test files for ``promote.sh``,
``file-tests.sh`` and ``record.sh`` import from here:

* ``random_roles()`` picks arbitrary branch names for the development, staging and
  release roles, so no test file types the names a repository uses.
* ``FakeGh`` writes a fake ``gh`` executable. It records every call to a log file,
  answers from a per-test response table (a regular expression over the joined
  arguments), and can be told to fail.
* ``GIT_WRAPPER`` is a thin ``git`` that records every call and forwards it to the real
  git. It only injects three behaviours: the URL of ``origin`` (the real ``origin`` is a
  local bare repository), the answer of ``git --version`` and of ``git ls-remote``, and a
  failure of one named subcommand.
* ``ScratchRepo`` builds a real scratch repository in a pytest temporary directory: a
  bare ``origin``, a seed clone that makes commits, and a ``work`` clone the script runs
  in, with development, staging and release branches under the role names it was given.

Nothing here touches the network, a real GitHub repository or the operator's
``~/.claude``. ``GIT_CONFIG_GLOBAL=/dev/null``, ``GIT_CONFIG_NOSYSTEM=1`` and a fixed
author and committer are set for every git call.
"""

from __future__ import annotations

import json
import os
import re
import secrets
import shutil
import string
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

GIT = shutil.which("git")
BASH = shutil.which("bash")
JQ = shutil.which("jq")

REPO_SLUG = "acme/widgets"
FAKE_ORIGIN_URL = f"git@github.com:{REPO_SLUG}.git"
# The URL of the public upstream project. A static fixture string: the fake git answers it
# for ``git remote get-url origin`` and nothing ever contacts it.
UPSTREAM_ORIGIN_URL = "https://github.com/SuperClaude-Org/SuperClaude_Framework"

# ---------------------------------------------------------------------------
# Role names
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Roles:
    """The three branch names a fixture repository uses for the three roles."""

    development: str
    staging: str
    release: str

    def args(self) -> list[str]:
        return [
            "--development",
            self.development,
            "--staging",
            self.staging,
            "--release",
            self.release,
        ]


def _word(n: int = 6) -> str:
    return "".join(secrets.choice(string.ascii_lowercase) for _ in range(n))


def random_roles() -> Roles:
    """Random-looking role names; the staging one holds a slash on purpose."""
    return Roles(
        development=f"{_word()}{secrets.randbelow(90) + 10}",
        staging=f"{_word(4)}/{_word(5)}",
        release=_word(7),
    )


# ---------------------------------------------------------------------------
# The fake gh
# ---------------------------------------------------------------------------

FAKE_GH = r"""
import json
import os
import re
import subprocess
import sys

STATE = os.environ["FAKE_GH_STATE"]
CALLS = os.environ["FAKE_GH_CALLS"]
argv = sys.argv[1:]

with open(CALLS, encoding="utf-8") as fh:
    prior = [" ".join(json.loads(line)) for line in fh if line.strip()]
with open(CALLS, "a", encoding="utf-8") as fh:
    fh.write(json.dumps(argv) + "\n")

BODIES = os.environ.get("FAKE_GH_BODIES")
if BODIES and "--body-file" in argv:
    # the body file is a temporary file of the script: keep its text for the test
    path = argv[argv.index("--body-file") + 1]
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        text = None
    with open(BODIES, "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"argv": argv, "body": text}) + "\n")

with open(STATE, encoding="utf-8") as fh:
    state = json.load(fh)


def answer(resp):
    for cmd in resp.get("run", []):
        subprocess.run(cmd, check=True, capture_output=True, stdin=subprocess.DEVNULL)
    out = resp.get("stdout", "")
    if not isinstance(out, str):
        out = json.dumps(out)
    sys.stdout.write(out)
    sys.stderr.write(resp.get("stderr", ""))
    sys.exit(resp.get("code", 0))


if state.get("fail_all"):
    answer(state["fail_all"])

text = " ".join(argv)
for rule in reversed(state["rules"]):
    if rule.get("after") and not any(re.search(rule["after"], p) for p in prior):
        continue
    if re.search(rule["pattern"], text):
        i = min(rule["used"], len(rule["responses"]) - 1)
        rule["used"] += 1
        with open(STATE, "w", encoding="utf-8") as fh:
            json.dump(state, fh)
        answer(rule["responses"][i])

sys.stderr.write("fake gh: no response for: " + text + "\n")
sys.exit(1)
"""

GIT_WRAPPER = """#!/bin/bash
# Records every git call (arguments joined by the unit separator) and forwards it.
{ printf '%s\\037' "$@"; printf '\\n'; } >> "$FAKE_GIT_LOG"
# FAKE_ORIGIN_URL: the answer of 'git remote get-url origin' ('none' means no origin).
if [ "${1:-}" = "remote" ] && [ "${2:-}" = "get-url" ] && [ "${3:-}" = "origin" ] \\
    && [ -n "${FAKE_ORIGIN_URL:-}" ]; then
    if [ "$FAKE_ORIGIN_URL" = "none" ]; then
        exit 2
    fi
    printf '%s\\n' "$FAKE_ORIGIN_URL"
    exit 0
fi
# FAKE_GIT_VERSION: the line printed for 'git --version'.
if [ "${1:-}" = "--version" ] && [ -n "${FAKE_GIT_VERSION:-}" ]; then
    printf '%s\\n' "$FAKE_GIT_VERSION"
    exit 0
fi
# FAKE_GIT_LS_REMOTE: the text printed for any 'git ls-remote' call; FAIL exits 128.
if [ "${1:-}" = "ls-remote" ] && [ -n "${FAKE_GIT_LS_REMOTE+x}" ]; then
    if [ "$FAKE_GIT_LS_REMOTE" = "FAIL" ]; then
        echo "fatal: unable to access remote" >&2
        exit 128
    fi
    [ -z "$FAKE_GIT_LS_REMOTE" ] || printf '%s\\n' "$FAKE_GIT_LS_REMOTE"
    exit 0
fi
# FAKE_GIT_FAIL_SUBCOMMAND: a call whose first argument is this word fails with 128.
if [ -n "${FAKE_GIT_FAIL_SUBCOMMAND:-}" ] && [ "${1:-}" = "$FAKE_GIT_FAIL_SUBCOMMAND" ]; then
    echo "fatal: injected failure of git $1" >&2
    exit 128
fi
exec "$REAL_GIT" "$@"
"""


class FakeGh:
    """A fake ``gh`` executable with a per-test response table.

    ``on(pattern, ...)`` adds a rule: a regular expression searched in the call's
    arguments joined by one space. When several rules match, the one added last wins.
    ``on_seq`` answers a repeated call with a list of responses in order (the last one
    repeats). ``fail_all`` makes every call fail whatever the table says. A call no
    rule matches exits 1 with a message on stderr.
    """

    def __init__(self, bin_dir: Path, root: Path) -> None:
        self.bin_dir = bin_dir
        self.state_path = root / "gh-state.json"
        self.calls_path = root / "gh-calls.jsonl"
        self.bodies_path = root / "gh-bodies.jsonl"
        self.state: dict = {"rules": [], "fail_all": None}
        bin_dir.mkdir(parents=True, exist_ok=True)
        exe = bin_dir / "gh"
        exe.write_text(f"#!{sys.executable}\n{FAKE_GH}", encoding="utf-8")
        exe.chmod(0o755)
        self.calls_path.write_text("", encoding="utf-8")
        self._save()

    def _save(self) -> None:
        self.state_path.write_text(json.dumps(self.state), encoding="utf-8")

    def env(self) -> dict[str, str]:
        return {
            "FAKE_GH_STATE": str(self.state_path),
            "FAKE_GH_CALLS": str(self.calls_path),
            "FAKE_GH_BODIES": str(self.bodies_path),
        }

    def on(
        self,
        pattern: str,
        stdout: object = "",
        stderr: str = "",
        code: int = 0,
        after: str | None = None,
        run: list[list[str]] | None = None,
    ) -> None:
        """Add a rule. ``after``: the rule applies only once an earlier call matched this
        pattern. ``run``: commands (argument lists) the fake executes before it answers,
        so a fake ``gh pr merge`` can really move a branch of the scratch ``origin``."""
        resp = {"stdout": stdout, "stderr": stderr, "code": code, "run": run or []}
        self.on_seq(pattern, [resp], after=after)

    def on_seq(
        self, pattern: str, responses: list[dict], after: str | None = None
    ) -> None:
        self.state["rules"].append(
            {"pattern": pattern, "responses": responses, "used": 0, "after": after}
        )
        self._save()

    def fail(
        self, pattern: str, stderr: str = "fake gh failure", code: int = 1
    ) -> None:
        self.on(pattern, stderr=stderr, code=code)

    def fail_all(self, stderr: str = "fake gh failure", code: int = 1) -> None:
        self.state["fail_all"] = {"stdout": "", "stderr": stderr, "code": code}
        self._save()

    def calls(self) -> list[list[str]]:
        text = self.calls_path.read_text(encoding="utf-8")
        return [json.loads(line) for line in text.splitlines() if line.strip()]

    def bodies(self) -> list[dict]:
        """Every call that passed ``--body-file``: ``{"argv": [...], "body": <file text>}``."""
        if not self.bodies_path.exists():
            return []
        text = self.bodies_path.read_text(encoding="utf-8")
        return [json.loads(line) for line in text.splitlines() if line.strip()]


# ---------------------------------------------------------------------------
# The fake settings helper (issue_prepare.py) and the uv that runs it
# ---------------------------------------------------------------------------

FAKE_PREPARE = r"""
import json
import os
import sys

with open(os.environ["FAKE_PREPARE_CALLS"], "a", encoding="utf-8") as fh:
    fh.write(json.dumps([__file__, *sys.argv[1:]]) + "\n")
with open(os.environ["FAKE_PREPARE_STATE"], encoding="utf-8") as fh:
    reply = json.load(fh)
sys.stdout.write(reply["stdout"])
sys.stderr.write(reply["stderr"])
sys.exit(reply["code"])
"""

FAKE_UV = """#!/bin/bash
# Records the arguments and runs the python of the test run: only 'run --no-project python'
# is accepted, as the skills' scripts call their helpers.
{ printf '%s\\037' "$@"; printf '\\n'; } >> "$FAKE_UV_LOG"
if [ "${1:-}" != run ] || [ "${2:-}" != --no-project ] || [ "${3:-}" != python ]; then
    echo "fake uv: unexpected arguments" >&2
    exit 97
fi
shift 3
exec "$REAL_PYTHON" "$@"
"""

# A stub of scripts/release_prep.py for the scripts that call its `check --at` mode: it prints
# the line in FAKE_PREP_LINE, else a passing line that names the version of pyproject.toml at
# the commit, and fetches the tags first when FAKE_PREP_FETCH_TAGS is set. It fails when GH_TOKEN
# or GITHUB_TOKEN is in its environment. The scripts run the
# copy that the candidate commit holds, so the stub is committed in the base commit of the
# scratch repositories. The real checker has its own tests (tests/release_prep).
FAKE_PREP = r"""import os
import re
import subprocess
import sys

if sys.argv[1] == "propose":  # preflight.sh: the merged prep pull request
    print(f"RELEASE_PREP PREP_PR_MERGED version=6.2.0 pr={os.environ.get('FAKE_PREP_PR', '7')} next: ok")
    sys.exit(0)
if "--pr" in sys.argv and "--at" not in sys.argv:  # preflight.sh: the merge commit to test
    print(f"RELEASE_PREP PREP_MERGED version=6.2.0 pr=7 commit={os.environ['FAKE_PREP_COMMIT']} next: ok")
    sys.exit(0)
at = sys.argv[sys.argv.index("--at") + 1]
if os.environ.get("FAKE_PREP_FETCH_TAGS"):  # what the real checker does first
    subprocess.run(["git", "fetch", "origin", "--tags", "--quiet"], check=False)
text = subprocess.run(
    ["git", "show", at + ":pyproject.toml"], capture_output=True, text=True
).stdout
found = re.search(r'^version\s*=\s*"([^"]+)"', text, re.M)
version = found.group(1) if found else "0.0.0"
line = os.environ.get("FAKE_PREP_LINE") or (
    f"RELEASE_PREP CHECKED_OK version={version} commit={at} next: ok"
)
if os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN"):  # withheld by the scripts
    line = f"RELEASE_PREP CHECK_FAILED version={version} commit={at} leg=token_visible next: none"
print(line)
sys.exit(0 if " CHECKED_OK " in line else 1)
"""

PREPARE_COMPLETE = (
    "prepared: field Complexity Complex\n"
    "prepared: field Priority High\n"
    "prepared: Status Backlog\n"
    "prepared: Iteration current (Iteration 4)\n"
    "prepare: complete\n"
)


class FakePrepare:
    """A fake settings helper and a fake ``uv`` first on ``PATH``.

    The script finds the helper through ``RELEASE_TESTING_PREPARE_SCRIPT`` (``env()``);
    ``install_at`` also copies it where the script looks without that variable. The helper
    prints the reply set with ``reply`` and records ``[its own path, *arguments]`` in
    ``calls()``; the fake ``uv`` records its arguments in ``uv_calls()``.
    """

    def __init__(self, bin_dir: Path, root: Path) -> None:
        self.script = root / "fake_issue_prepare.py"
        self.script.write_text(FAKE_PREPARE, encoding="utf-8")
        self.state_path = root / "prepare-state.json"
        self.calls_path = root / "prepare-calls.jsonl"
        self.uv_log = root / "uv-calls.log"
        for path in (self.calls_path, self.uv_log):
            path.write_text("", encoding="utf-8")
        uv = bin_dir / "uv"
        uv.write_text(FAKE_UV, encoding="utf-8")
        uv.chmod(0o755)
        self.reply()

    def reply(
        self, stdout: str = PREPARE_COMPLETE, stderr: str = "", code: int = 0
    ) -> None:
        self.state_path.write_text(
            json.dumps({"stdout": stdout, "stderr": stderr, "code": code}),
            encoding="utf-8",
        )

    def env(self) -> dict[str, str]:
        return {
            "RELEASE_TESTING_PREPARE_SCRIPT": str(self.script),
            "FAKE_PREPARE_STATE": str(self.state_path),
            "FAKE_PREPARE_CALLS": str(self.calls_path),
            "FAKE_UV_LOG": str(self.uv_log),
            "REAL_PYTHON": sys.executable,
        }

    def install_at(self, path: Path) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(FAKE_PREPARE, encoding="utf-8")
        return path

    def calls(self) -> list[list[str]]:
        text = self.calls_path.read_text(encoding="utf-8")
        return [json.loads(line) for line in text.splitlines() if line.strip()]

    def uv_calls(self) -> list[list[str]]:
        text = self.uv_log.read_text(encoding="utf-8")
        calls = [
            [a for a in line.split("\x1f") if a != ""]
            for line in text.splitlines()
            if line
        ]
        # the calls of the settings helper only: the prep check of promote.sh also goes through uv
        return [c for c in calls if "scripts/release_prep.py" not in c]


# ---------------------------------------------------------------------------
# The scratch repository
# ---------------------------------------------------------------------------


@dataclass
class Result:
    stdout: str
    stderr: str
    code: int

    @property
    def lines(self) -> list[str]:
        return self.stdout.splitlines()

    @property
    def line(self) -> str:
        assert len(self.lines) == 1, f"expected one stdout line: {self.stdout!r}"
        return self.lines[0]


def version_files(
    version: str, unreleased: tuple[str, ...] = (), previous: str = "6.1.0"
) -> dict[str, str]:
    """The three files a version check reads, all saying ``version``."""
    entries = "".join(f"- {line}\n" for line in unreleased)
    return {
        "pyproject.toml": f'[project]\nname = "demo"\nversion = "{version}"\n',
        "src/superclaude/__init__.py": f'__version__ = "{version}"\n',
        "CHANGELOG.md": (
            "# Changelog\n\n## [Unreleased]\n\n"
            f"{entries}{chr(10) if entries else ''}"
            f"## [{version}] - 2026-12-01\n\n- the {version} change\n\n"
            f"## [{previous}] - 2026-11-18\n\n- the old change\n"
        ),
    }


class ScratchRepo:
    """A scratch git world: bare ``origin``, a ``seed`` clone, a ``work`` clone.

    Built state (the "ready" candidate): the release and staging branches sit on the
    base commit (version 6.1.0), the development branch holds one more commit, the
    candidate ``x`` (version 6.2.0, empty ``[Unreleased]``). ``work`` is a clone made
    after that, so it is already fetched. Tests change ``origin`` through ``commit``,
    ``push_branch``, ``delete_remote_branch`` and ``tag_origin`` and call ``fetch`` when
    the clone should see it. The fake ``gh`` answers that the staging branch exists.
    """

    def __init__(self, root: Path, roles: Roles | None = None) -> None:
        self.root = root
        self.roles = roles or random_roles()
        self.origin = root / "origin.git"
        self.seed = root / "seed"
        self.work = root / "work"
        self.bin_dir = root / "bin"
        self.home = root / "home"
        self.tmp = root / "tmp"
        self.git_log = root / "git-calls.log"
        for d in (self.home, self.tmp):
            d.mkdir(parents=True, exist_ok=True)
        self.git_log.write_text("", encoding="utf-8")
        self.gh = FakeGh(self.bin_dir, root)
        wrapper = self.bin_dir / "git"
        wrapper.write_text(GIT_WRAPPER, encoding="utf-8")
        wrapper.chmod(0o755)
        uv = self.bin_dir / "uv"
        uv.write_text(FAKE_UV, encoding="utf-8")
        uv.chmod(0o755)
        self.uv_log = root / "uv-calls.log"
        self.uv_log.write_text("", encoding="utf-8")
        self.extra_env: dict[str, str] = {}
        self._build()
        self.gh_staging_exists(True)

    # -- plumbing ---------------------------------------------------------

    def env(self, **extra: str) -> dict[str, str]:
        system_dirs = ["/usr/bin", "/bin"]
        for tool in ("git", "jq", "bash"):
            found = shutil.which(tool)
            if found and str(Path(found).parent) not in system_dirs:
                system_dirs.append(str(Path(found).parent))
        env = {
            "PATH": os.pathsep.join([str(self.bin_dir), *system_dirs]),
            "HOME": str(self.home),
            "TMPDIR": str(self.tmp),
            "LC_ALL": "C",
            "GIT_CONFIG_GLOBAL": "/dev/null",
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_AUTHOR_NAME": "Release Test",
            "GIT_AUTHOR_EMAIL": "release-test@example.com",
            "GIT_COMMITTER_NAME": "Release Test",
            "GIT_COMMITTER_EMAIL": "release-test@example.com",
            "GIT_TERMINAL_PROMPT": "0",
            "REAL_GIT": str(GIT),
            "FAKE_GIT_LOG": str(self.git_log),
            "FAKE_ORIGIN_URL": FAKE_ORIGIN_URL,
            # Canary values: no script may print them.
            "GH_TOKEN": "canary-gh-token-0001",
            "FAKE_UV_LOG": str(self.uv_log),
            "REAL_PYTHON": sys.executable,
            **self.gh.env(),
        }
        env.update(self.extra_env)
        env.update(extra)
        return env

    def git(self, cwd: Path, *args: str, check: bool = True) -> str:
        """The real git (no wrapper, no fake origin URL) for building and reading."""
        env = {k: v for k, v in self.env().items() if k != "FAKE_ORIGIN_URL"}
        res = subprocess.run(
            [str(GIT), *args],
            cwd=cwd,
            env=env,
            text=True,
            capture_output=True,
            timeout=60,
        )
        if check and res.returncode != 0:
            raise AssertionError(f"git {args} failed: {res.stderr}")
        return res.stdout.strip()

    def run(
        self,
        script: Path,
        *args: str,
        cwd: Path | None = None,
        env: dict[str, str] | None = None,
    ) -> Result:
        """Run ``script`` itself (its shebang and mode are part of the test)."""
        res = subprocess.run(
            [str(script), *args],
            cwd=cwd or self.work,
            env={**self.env(), **(env or {})},
            text=True,
            capture_output=True,
            stdin=subprocess.DEVNULL,
            timeout=120,
        )
        return Result(res.stdout, res.stderr, res.returncode)

    # -- building ---------------------------------------------------------

    def _write(self, files: dict[str, str | None]) -> None:
        for name, text in files.items():
            path = self.seed / name
            if text is None:
                path.unlink(missing_ok=True)
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")

    def _build(self) -> None:
        r = self.roles
        self.git(self.root, "init", "--bare", "-b", r.development, str(self.origin))
        self.git(self.root, "init", "-b", r.release, str(self.seed))
        self.git(self.seed, "remote", "add", "origin", str(self.origin))
        self._write(version_files("6.1.0", previous="6.0.0"))
        self._write({"scripts/release_prep.py": FAKE_PREP})
        self.git(self.seed, "add", "-A")
        self.git(self.seed, "commit", "-q", "-m", "base: version 6.1.0")
        self.base = self.git(self.seed, "rev-parse", "HEAD")
        self.git(self.seed, "branch", r.staging)
        self.git(self.seed, "checkout", "-q", "-b", r.development)
        self._write(version_files("6.2.0"))
        self.git(self.seed, "add", "-A")
        self.git(self.seed, "commit", "-q", "-m", "prep: version 6.2.0")
        self.x = self.git(self.seed, "rev-parse", "HEAD")
        self.git(self.seed, "push", "-q", "origin", r.release, r.staging, r.development)
        self.git(self.root, "clone", "-q", str(self.origin), str(self.work))

    def commit(
        self,
        branch: str,
        files: dict[str, str | None],
        message: str = "change",
        start: str | None = None,
    ) -> str:
        """Commit ``files`` (None deletes) on ``branch`` in the seed and push it.

        With ``start`` the branch is first (re)created at that commit.
        """
        if start is None:
            self.git(self.seed, "checkout", "-q", branch)
        else:
            self.git(self.seed, "checkout", "-q", "-B", branch, start)
        self._write(files)
        self.git(self.seed, "add", "-A")
        self.git(self.seed, "commit", "-q", "-m", message)
        self.git(self.seed, "push", "-q", "origin", branch)
        return self.git(self.seed, "rev-parse", "HEAD")

    def push_branch(self, name: str, sha: str) -> None:
        """Create or force a branch of ``origin`` at ``sha``."""
        self.git(self.seed, "push", "-q", "-f", "origin", f"{sha}:refs/heads/{name}")

    def delete_remote_branch(self, name: str) -> None:
        self.git(self.origin, "update-ref", "-d", f"refs/heads/{name}")

    def tag_origin(self, name: str, sha: str) -> None:
        self.git(self.origin, "tag", name, sha)

    def fetch(self) -> None:
        """Fetch ``origin`` into ``work`` (without tags), as a clone at rest would."""
        self.git(self.work, "fetch", "-q", "--no-tags", "origin")

    def make_merge(
        self,
        second: str | None = None,
        extra: dict[str, str | None] | None = None,
        message: str = "Merge pull request #7",
    ) -> str:
        """Build, but do not push, a merge commit on the tip of the staging branch.

        Its second parent is ``second`` (default the candidate ``x``); ``extra`` files are
        added to the merge, which makes its tree differ from the tree of ``second``.
        """
        self.git(self.seed, "fetch", "-q", "--no-tags", "origin")
        self.git(
            self.seed,
            "checkout",
            "-q",
            "-B",
            "tmp-merge",
            f"origin/{self.roles.staging}",
        )
        self.git(self.seed, "merge", "--no-ff", "--no-commit", "-q", second or self.x)
        self._write(extra or {})
        self.git(self.seed, "add", "-A")
        self.git(self.seed, "commit", "-q", "-m", message)
        sha = self.git(self.seed, "rev-parse", "HEAD")
        self.git(self.seed, "checkout", "-q", self.roles.development)
        return sha

    def land_commands(self, sha: str) -> list[list[str]]:
        """The command that moves the staging branch of ``origin`` to ``sha``."""
        return [
            [
                str(GIT),
                "-C",
                str(self.seed),
                "push",
                "-q",
                "origin",
                f"{sha}:refs/heads/{self.roles.staging}",
            ]
        ]

    def land(self, sha: str) -> None:
        """Move the staging branch of ``origin`` to ``sha`` now (a merge by hand)."""
        self.git(
            self.seed, "push", "-q", "origin", f"{sha}:refs/heads/{self.roles.staging}"
        )

    # -- reading ----------------------------------------------------------

    def local_refs(self) -> list[str]:
        """Every ref of ``work`` outside ``refs/remotes/``, with its object."""
        out = self.git(self.work, "for-each-ref", "--format=%(refname) %(objectname)")
        return [
            line for line in out.splitlines() if not line.startswith("refs/remotes/")
        ]

    def remote_refs(self) -> list[str]:
        out = self.git(self.origin, "for-each-ref", "--format=%(refname) %(objectname)")
        return out.splitlines()

    def git_calls(self) -> list[list[str]]:
        """Every call the git wrapper saw, as an argument list."""
        text = self.git_log.read_text(encoding="utf-8")
        return [
            [a for a in line.split("\x1f") if a != ""]
            for line in text.splitlines()
            if line
        ]

    # -- the fake gh ------------------------------------------------------

    def gh_staging_exists(self, exists: bool) -> None:
        """Answer the read of the staging branch ref: present, or HTTP 404."""
        path = re.escape(f"repos/{REPO_SLUG}/git/ref/heads/{self.roles.staging}")
        pattern = rf"api {path}(?: |$)"
        if exists:
            self.gh.on(pattern)
        else:
            self.gh.on(pattern, stderr="gh: Not Found (HTTP 404)", code=1)
