"""Tests for ``scripts/release.sh`` of the sc-release-protocol skill.

The real script runs in a scratch git repository inside a pytest temporary directory. A
local bare repository is ``origin`` with three fixture branches (``trunk``, ``candidate``,
``prod``) and a fixture roles file. A fake ``gh`` comes first on ``PATH``: it logs every
call and answers from per-test JSON. A thin ``git`` wrapper logs every call, answers the
origin identity (``git remote get-url`` of ``origin``, with ``--push`` and ``--all``, and
``git remote -v``) with the fork URL, and forwards everything else to the real ``git``.
``HOME`` and ``TMPDIR`` are per-test folders; ``HOME`` holds fixture stubs of ``record.sh``
and ``poll-ci-checks.sh``. Nothing touches the network, GitHub or the operator's
``~/.claude``.

Tests whose names start with ``test_record_``, ``test_before_``, ``test_merge_`` or
``test_tag_`` steer the fixture stub of ``record.sh``. Every other test gets the whole skill
folder of the real ``record.sh`` of this checkout (sibling ``file-tests.sh`` and
``../templates/record.md`` included), so the real script is exercised in a normal run.
``RELEASE_TEST_RECORD_SH=<path>`` installs the folder holding that script instead.
"""

from __future__ import annotations

import atexit
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest
import yaml

from tests.skills.release_testing_fakes import FAKE_PREP, FAKE_UV

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-protocol"
RELEASE_SH = SKILL_DIR / "scripts" / "release.sh"
FORK = "IronbellyOrg/IronClaude"
FORK_URL = f"https://github.com/{FORK}.git"
UPSTREAM_URL = "https://github.com/SuperClaude-Org/SuperClaude_Framework.git"
GIT = shutil.which("git") or "/usr/bin/git"
BASH = shutil.which("bash") or "/bin/bash"
SUBCOMMANDS = ("state", "open", "before", "merge", "tag")
VERSION = "1.2.3"
STUB_SHA = "a" * 40
DEFAULT_RECORD_SH = (
    REPO_ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-release-testing-protocol"
    / "scripts"
    / "record.sh"
)
INSTALLED_RECORD = Path(".claude/skills/sc-release-testing-protocol/scripts/record.sh")
INSTALLED_POLL = Path(".claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh")

GIT_WRAPPER = """#!/bin/bash
# Logs every git call (arguments joined by the unit separator), answers the remote
# identity, and forwards the rest to the real git.
{ printf '%s\\037' "$@"; printf '\\n'; } >> "$FAKE_GIT_LOG"
if [ "${1:-}" = "remote" ] && [ "${2:-}" = "get-url" ]; then
    push=0
    all=0
    name=""
    for a in "${@:3}"; do
        case "$a" in --push) push=1 ;; --all) all=1 ;; *) name=$a ;; esac
    done
    if [ "$name" = origin ] && [ -n "${FAKE_ORIGIN_URL:-}" ]; then
        [ "$FAKE_ORIGIN_URL" = none ] && exit 2
        if [ "$push" = 1 ] && [ -n "${FAKE_ORIGIN_PUSH_URL:-}" ]; then
            printf '%s\\n' "$FAKE_ORIGIN_PUSH_URL"
            if [ "$all" = 1 ] && [ -n "${FAKE_ORIGIN_PUSH_EXTRA:-}" ]; then
                printf '%s\\n' "$FAKE_ORIGIN_PUSH_EXTRA"
            fi
        else
            printf '%s\\n' "$FAKE_ORIGIN_URL"
        fi
        exit 0
    fi
    if [ -n "${FAKE_SECOND_REMOTE:-}" ] && [ "$name" = "${FAKE_SECOND_REMOTE%%=*}" ]; then
        printf '%s\\n' "${FAKE_SECOND_REMOTE#*=}"
        exit 0
    fi
fi
if [ "${1:-}" = "remote" ] && [ "${2:-}" = "-v" ] && [ -n "${FAKE_ORIGIN_URL:-}" ]; then
    printf 'origin\\t%s (fetch)\\norigin\\t%s (push)\\n' "$FAKE_ORIGIN_URL" "${FAKE_ORIGIN_PUSH_URL:-$FAKE_ORIGIN_URL}"
    if [ -n "${FAKE_SECOND_REMOTE:-}" ]; then
        printf '%s\\t%s (fetch)\\n' "${FAKE_SECOND_REMOTE%%=*}" "${FAKE_SECOND_REMOTE#*=}"
    fi
    exit 0
fi
exec "$REAL_GIT" "$@"
"""

FAKE_GH = """
import json
import os
import subprocess
import sys

argv = sys.argv[1:]
with open(os.environ["FAKE_CALLS"], "a", encoding="utf-8") as fh:
    fh.write(json.dumps(argv) + "\\n")
with open(os.environ["FAKE_STATE"], encoding="utf-8") as fh:
    state = json.load(fh)


def reply(obj, code=0):
    print(obj if isinstance(obj, str) else json.dumps(obj))
    sys.exit(code)


if argv[:2] == ["auth", "status"]:
    sys.exit(0)
joined = " ".join(argv)
for answer in state.get("answers", []):
    if answer["match"] in joined:
        if "exec" in answer:
            # A side effect of the call (a merge made on the remote); "capture" prints its output.
            done = subprocess.run(answer["exec"], shell=True, capture_output=True, text=True)
            if done.returncode != 0:
                sys.stderr.write(done.stderr)
                reply("", done.returncode)
            if answer.get("capture"):
                reply(done.stdout.strip())
        out = answer.get("out", "")
        if "--limit" in argv and argv.index("--limit") + 1 < len(argv):
            # Like gh, print at most N items of a JSON list; any other answer is unchanged.
            try:
                items = json.loads(out) if isinstance(out, str) else out
            except ValueError:
                items = None
            if isinstance(items, list):
                out = items[: int(argv[argv.index("--limit") + 1])]
        reply(out, answer.get("code", 0))


def project(obj):
    # -q / --jq with a plain dotted path (".login", ".object.sha"): print the bare value.
    for flag in ("-q", "--jq"):
        if flag in argv and argv.index(flag) + 1 < len(argv):
            for key in argv[argv.index(flag) + 1].strip(".").split("."):
                obj = obj[key]
    return obj


if argv[:1] == ["api"]:
    path = next((a for a in argv[1:] if not a.startswith("-")), "")
    if path == "user":
        reply(project(state.get("user", {"login": "tester"})))
    if "/git/ref/heads/" in path:
        ref = state.get("refs", {}).get(path.split("/git/ref/heads/")[1])
        if ref is None:
            reply("", 1)
        reply(project(ref))
    if path.endswith("/comments"):
        reply(state.get("comments", {}).get(path.split("/")[-2], []))
if argv[:2] == ["issue", "list"]:
    reply(state.get("issues", []))
sys.stderr.write("fake gh: no answer for " + joined + "\\n")
sys.exit(2)
"""

STUB_RECORD = f"""#!/bin/bash
# Fixture stub of record.sh: logs its working folder and arguments, prints what the test says.
{{ printf 'pwd=%s\\n' "$PWD"; printf 'arg=%s\\n' "$@"; }} >> "$FAKE_RECORD_LOG"
if [ -n "${{FAKE_RECORD_OUT+x}}" ]; then
    printf '%s\\n' "$FAKE_RECORD_OUT"
else
    printf 'RECORD ok commit={STUB_SHA} version={VERSION} parent=1\\n'
fi
exit "${{FAKE_RECORD_EXIT:-0}}"
"""

SOURCE_TAGS_FILE = "SOURCE_TAGS = ({},)\nRETIRED = []\n"

STUB_POLL = """#!/bin/bash
# Fixture stub of poll-ci-checks.sh: logs its arguments, prints the line the test chose.
printf '%s\\n' "$*" >> "${FAKE_POLL_LOG:-/dev/null}"
[ -z "${FAKE_POLL_EXIT:-}" ] || exit "$FAKE_POLL_EXIT"
printf '%s\\n' "${FAKE_POLL_OUT:-}"
"""

WRITE_VERBS = {
    "push", "commit", "merge", "tag", "reset", "checkout", "switch", "rebase", "add", "rm",
    "mv", "clean", "stash", "cherry-pick", "revert", "fetch", "pull", "branch", "update-ref",
}  # fmt: skip


class Result:
    def __init__(self, stdout: str, stderr: str, code: int) -> None:
        self.stdout = stdout
        self.stderr = stderr
        self.code = code

    @property
    def lines(self) -> list[str]:
        return self.stdout.splitlines()


_SEED: dict = {}  # the seed folder and base commit, built once per process


class Scratch:
    """A scratch clone with a bare ``origin``, the fakes on ``PATH`` and a roles file."""

    def __init__(
        self, root: Path, record_sh: Path | None = None, use_stub: bool = False
    ) -> None:
        self.root = root
        self.origin = root / "origin.git"
        self.seed = root / "seed"
        self.work = root / "work"
        self.bin_dir = root / "bin"
        self.home = root / "home"
        self.tmp = root / "tmp"
        self.state_path = root / "gh-state.json"
        self.calls_path = root / "gh-calls.jsonl"
        self.git_log = root / "git-calls.log"
        self.record_log = root / "record-calls.log"
        self.uv_log = root / "uv-calls.log"
        self.extra_env: dict[str, str] = {}
        for d in (self.bin_dir, self.home, self.tmp):
            d.mkdir(parents=True, exist_ok=True)
        for path in (self.calls_path, self.git_log, self.record_log, self.uv_log):
            path.write_text("", encoding="utf-8")
        self._exec(self.bin_dir / "uv", FAKE_UV)
        self._exec(self.bin_dir / "gh", f"#!{sys.executable}\n{FAKE_GH}")
        self._exec(self.bin_dir / "git", GIT_WRAPPER)
        self.state: dict = {}
        self.save_state()
        if use_stub:
            record_sh = None
        elif record_sh is None:
            # The variable overrides; without it the checkout's own record.sh is used.
            record_sh = Path(
                os.environ.get("RELEASE_TEST_RECORD_SH") or DEFAULT_RECORD_SH
            )
        self.install_record(record_sh)
        self._exec(self.home / INSTALLED_POLL, STUB_POLL)
        self.write_pr_submit(
            self.home, "Options: --head --base --frozen-head --monitor\n"
        )
        self._make_repositories()

    @staticmethod
    def _exec(path: Path, text: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        path.chmod(0o755)

    @staticmethod
    def write_pr_submit(base: Path, text: str) -> None:
        """The ``pr-submit.md`` command copy that ``open`` reads for ``--frozen-head``."""
        path = base / ".claude/commands/sc/pr-submit.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def install_record(self, record_sh: Path | None, base: Path | None = None) -> None:
        """Install the stub, or the whole skill folder holding ``record_sh``."""
        target = (base or self.home) / INSTALLED_RECORD
        if record_sh is None:
            self._exec(target, STUB_RECORD)
            return
        skill = record_sh.resolve().parent.parent
        shutil.copytree(skill, target.parent.parent, dirs_exist_ok=True)

    def env(self, **extra: str) -> dict[str, str]:
        system_dirs = ["/usr/bin", "/bin"]
        for tool in (GIT, BASH, shutil.which("jq") or GIT):
            parent = str(Path(tool).parent)
            if parent not in system_dirs:
                system_dirs.append(parent)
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
            "REAL_GIT": GIT,
            "FAKE_GIT_LOG": str(self.git_log),
            "FAKE_ORIGIN_URL": FORK_URL,
            "FAKE_STATE": str(self.state_path),
            "FAKE_CALLS": str(self.calls_path),
            "FAKE_RECORD_LOG": str(self.record_log),
            "FAKE_POLL_LOG": str(self.root / "poll-calls.log"),
            "FAKE_UV_LOG": str(self.uv_log),
            "REAL_PYTHON": sys.executable,
            "GH_TOKEN": "canary-gh-token-0001",
        }
        env.update(self.extra_env)
        env.update(extra)
        return env

    def save_state(self) -> None:
        self.state_path.write_text(json.dumps(self.state), encoding="utf-8")

    def git(self, cwd: Path, *args: str) -> str:
        """Real git, never the wrapper, and never the fake origin answer."""
        env = {
            k: v for k, v in self.env().items() if k not in ("FAKE_ORIGIN_URL", "PATH")
        }
        env["PATH"] = "/usr/bin:/bin"
        res = subprocess.run(
            [GIT, *args], cwd=cwd, env=env, text=True, capture_output=True, timeout=60
        )
        assert res.returncode == 0, f"git {args} failed: {res.stderr}"
        return res.stdout

    def _make_repositories(self) -> None:
        """A private copy of the seed repositories; the first call of a process builds the seed."""
        if not _SEED:
            folder = Path(tempfile.mkdtemp(prefix="release-seed-"))
            atexit.register(shutil.rmtree, folder, ignore_errors=True)
            own = self.origin, self.seed, self.work
            try:
                self.origin, self.seed, self.work = (folder / p.name for p in own)
                self._build_repositories()
                _SEED.update(folder=folder, base_sha=self.base_sha)
            except BaseException:
                shutil.rmtree(folder, ignore_errors=True)
                raise
            finally:
                self.origin, self.seed, self.work = own
        for target in (self.origin, self.seed, self.work):
            shutil.copytree(_SEED["folder"] / target.name, target, symlinks=True)
        for clone in (self.seed, self.work):
            self.git(clone, "remote", "set-url", "origin", str(self.origin))
        self.base_sha = _SEED["base_sha"]

    def _build_repositories(self) -> None:
        self.git(self.root, "init", "-q", "--bare", "-b", "prod", str(self.origin))
        self.git(self.root, "clone", "-q", str(self.origin), str(self.seed))
        self.git(self.seed, "checkout", "-q", "-b", "prod")
        files = {
            "pyproject.toml": f'[project]\nname = "x"\nversion = "{VERSION}"\n',
            "CHANGELOG.md": f"# Changelog\n\n## [Unreleased]\n\n## [{VERSION}]\n- fixture\n",
            "src/superclaude/cli/install_retired_data.py": SOURCE_TAGS_FILE.format(
                '"v1.2.2"'
            ),
            f"docs/releases/v{VERSION}.md": f'---\ntitle: "Release v{VERSION} - Fixture release"\n---\n\n# {VERSION}\n\nFixture notes.\n',
            "scripts/release_prep.py": FAKE_PREP,
        }
        for name, text in files.items():
            path = self.seed / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        (self.seed / ".github").mkdir()
        self.git(
            self.seed,
            "config",
            "-f",
            ".github/branch-roles.conf",
            "roles.development",
            "trunk",
        )
        self.git(
            self.seed,
            "config",
            "-f",
            ".github/branch-roles.conf",
            "roles.staging",
            "candidate",
        )
        self.git(
            self.seed,
            "config",
            "-f",
            ".github/branch-roles.conf",
            "roles.release",
            "prod",
        )
        self.git(self.seed, "add", "-A")
        self.git(self.seed, "commit", "-q", "-m", "base")
        self.git(
            self.seed,
            "push",
            "-q",
            "origin",
            "prod:prod",
            "prod:candidate",
            "prod:trunk",
        )
        self.base_sha = self.git(self.seed, "rev-parse", "HEAD").strip()
        self.git(self.root, "clone", "-q", str(self.origin), str(self.work))
        self.git(self.work, "checkout", "-q", "trunk")

    def tag_base(self, *names: str) -> None:
        """Annotated tags on the base commit (each is listed twice by ls-remote, once peeled)."""
        for name in names:
            self.seed_tag(name, self.base_sha)

    # -- history builders: real commits in the bare origin, through the seed clone ---

    def _seed_on(self, branch: str) -> None:
        self.git(self.seed, "fetch", "-q", "origin")
        self.git(self.seed, "checkout", "-q", "-B", branch, f"origin/{branch}")

    def _seed_head(self, branch: str) -> str:
        self.git(self.seed, "push", "-q", "origin", branch)
        return self.git(self.seed, "rev-parse", "HEAD").strip()

    def seed_commit(
        self,
        branch: str,
        files: dict[str, str | None] | None = None,
        msg: str = "change",
    ) -> str:
        """Commit on ``branch`` of origin and return its sha. A file whose text is ``None``
        is deleted; no files make an empty commit."""
        self._seed_on(branch)
        for name, text in (files or {}).items():
            path = self.seed / name
            if text is None:
                path.unlink()
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        self.git(self.seed, "add", "-A")
        self.git(self.seed, "commit", "-q", "--allow-empty", "-m", msg)
        return self._seed_head(branch)

    def seed_commits(self, branch: str, count: int, msg: str = "filler") -> str:
        """``count`` empty commits on ``branch`` of origin, pushed once; returns the tip."""
        self._seed_on(branch)
        for number in range(count):
            self.git(
                self.seed, "commit", "-q", "--allow-empty", "-m", f"{msg} {number}"
            )
        return self._seed_head(branch)

    def seed_merge(
        self,
        into: str,
        other: str,
        how: str = "merge",
        files: dict[str, str] | None = None,
    ) -> str:
        """Bring ``other`` into ``into`` on origin: a two-parent merge, a squash, a
        cherry-pick (the one-parent shape of a rebase) or a merge that also changes files."""
        self._seed_on(into)
        if how == "squash":
            self.git(self.seed, "merge", "-q", "--squash", f"origin/{other}")
            self.git(self.seed, "commit", "-q", "-m", "squash")
        elif how == "rebase":
            self.git(self.seed, "cherry-pick", f"origin/{other}")
        elif how == "tree":
            self.git(
                self.seed, "merge", "-q", "--no-ff", "--no-commit", f"origin/{other}"
            )
            for name, text in (files or {}).items():
                (self.seed / name).write_text(text, encoding="utf-8")
            self.git(self.seed, "add", "-A")
            self.git(self.seed, "commit", "-q", "-m", "merge with an extra change")
        else:
            self.git(
                self.seed, "merge", "-q", "--no-ff", "-m", "merge", f"origin/{other}"
            )
        return self._seed_head(into)

    def seed_tag(self, name: str, commit: str, annotated: bool = True) -> None:
        if annotated:
            self.git(self.seed, "tag", "-a", name, commit, "-m", f"Release {name}")
        else:
            self.git(self.seed, "tag", name, commit)
        self.git(self.seed, "push", "-q", "origin", name)

    def set_prs(
        self, open_prs: list[dict] | None = None, merged_prs: list[dict] | None = None
    ) -> None:
        """What ``gh pr list`` prints: open pull requests and merged pull requests.
        An open row is from this repository unless it says otherwise."""
        open_prs = [{"isCrossRepository": False, **row} for row in open_prs or []]
        self.state["answers"] = [
            {"match": "--state open", "out": json.dumps(open_prs)},
            {"match": "--state merged", "out": json.dumps(merged_prs or [])},
        ]
        self.save_state()

    def merged_pr(self, number: int, head: str, merge: str, day: int = 1) -> dict:
        return {
            "number": number,
            "headRefOid": head,
            "mergeCommit": {"oid": merge},
            "mergedAt": f"2026-12-{day:02d}T10:00:00Z",
        }

    def fetch_work(self) -> None:
        self.git(self.work, "fetch", "-q", "origin")

    def call_shape(self, merge: str, commit: str) -> Result:
        """Source the script and call only its ``shape`` helper (REL is the release branch)."""
        self.fetch_work()
        res = subprocess.run(
            [
                BASH,
                "-c",
                'source "$1"; REL=prod; shape "$2" "$3"',
                "_",
                str(RELEASE_SH),
                merge,
                commit,
            ],
            cwd=self.work,
            env=self.env(),
            text=True,
            capture_output=True,
            timeout=60,
        )
        return Result(res.stdout, res.stderr, res.returncode)

    def release(
        self, *args: str, env: dict[str, str] | None = None, cwd: Path | None = None
    ) -> Result:
        res = subprocess.run(
            [BASH, str(RELEASE_SH), *args],
            cwd=cwd or self.work,
            env=env if env is not None else self.env(),
            text=True,
            capture_output=True,
            timeout=120,
        )
        return Result(res.stdout, res.stderr, res.returncode)

    def call_record(self, sha: str = STUB_SHA, **extra: str) -> dict[str, str]:
        """Source the script and call only its ``record`` helper; return what it set."""
        code = (
            'source "$1"; ROOT=$PWD; STG=candidate; record "$2"; rc=$?; '
            'printf "rc=%s\\nwhy=%s\\ncommit=%s\\nversion=%s\\nparent=%s\\n" '
            '"$rc" "$RC_WHY" "$RC_COMMIT" "$RC_VERSION" "$RC_PARENT"'
        )
        res = subprocess.run(
            [BASH, "-c", code, "_", str(RELEASE_SH), sha],
            cwd=self.work,
            env=self.env(**extra),
            text=True,
            capture_output=True,
            timeout=60,
        )
        assert res.returncode == 0, res.stderr
        return dict(line.split("=", 1) for line in res.stdout.splitlines())

    def seed_real_record(
        self, commit: str, version: str = VERSION, parent: int = 7
    ) -> None:
        """Make the fake gh answer the real record.sh: one candidate, one GO record."""
        stamp = "2026-12-01T10:00:00Z"
        block = "\n".join(
            [
                "scorecard: v1",
                f"commit: {commit}",
                f"version: {version}",
                "rows: 0",
                "coverage: 0/0",
                "passes: 1",
                "findings: 0",
                "follow_up: none",
                "waivers: none",
                "fixes: none",
                "verdict: PASS",
                "reasons: none",
                "owner_decision: GO",
                "decided_by: tester",
                f"decided_at: {stamp}",
            ]
        )
        body = (
            f"<!-- sc:release-testing record commit={commit} decision=GO -->\n\n"
            f"```\n{block}\n```\n"
        )
        self.state.update(
            user={"login": "tester"},
            issues=[
                {
                    "number": parent,
                    "title": f"[RELEASE TEST] candidate {version}",
                    "body": f"<!-- sc:release-testing candidate X={commit} -->\n",
                    "author": {"login": "tester"},
                }
            ],
            refs={"candidate": {"object": {"sha": commit}}},
            comments={
                str(parent): [
                    {
                        "user": {"login": "tester"},
                        "body": body,
                        "created_at": stamp,
                        "updated_at": stamp,
                    }
                ]
            },
        )
        self.save_state()

    def gh_calls(self) -> list[list[str]]:
        return [json.loads(x) for x in self.calls_path.read_text().splitlines() if x]

    def git_calls(self) -> list[list[str]]:
        return [
            x.rstrip("\x1f").split("\x1f")
            for x in self.git_log.read_text().splitlines()
            if x
        ]


@pytest.fixture
def scratch(request: pytest.FixtureRequest, tmp_path: Path) -> Scratch:
    # The record-contract tests steer the stub (FAKE_RECORD_*), so they always use it.
    name = request.node.name
    stub_prefixes = ("test_record_", "test_before_", "test_merge_", "test_tag_")
    return Scratch(tmp_path, use_stub=name.startswith(stub_prefixes))


def check_lines(res: Result) -> list[str]:
    return [x for x in res.lines if x.startswith("CHECK ")]


# -- the script file ----------------------------------------------------------


def test_release_sh_is_executable() -> None:
    assert os.access(RELEASE_SH, os.X_OK)


def test_release_sh_has_no_unnamed_gh_call_and_no_banned_flag() -> None:
    text = RELEASE_SH.read_text(encoding="utf-8")
    for flag in (
        "--admin",
        "--squash",
        "--rebase",
        "--auto",
        "--delete-branch",
        "--force",
    ):
        assert flag not in text, flag
    for number, line in enumerate(text.splitlines(), 1):
        code = line.strip()
        if code.startswith("#") or not re.search(r"(^|[\s;&|(`$])gh\s", code):
            continue
        if re.search(r"\bgh auth status\b", code):
            continue
        assert re.search(rf"{FORK}|\$\{{?REPO\}}?", code), f"line {number}: {line}"


# -- usage --------------------------------------------------------------------


@pytest.mark.parametrize(
    "args",
    [
        (),
        ("state",),
        ("nope", VERSION),
        ("state", "1.2"),
        ("state", f"v{VERSION}"),
        ("state", VERSION, "--bogus"),
        ("open", VERSION, "--kind", "other"),
    ],
)
def test_bad_arguments_print_the_usage_only(
    scratch: Scratch, args: tuple[str, ...]
) -> None:
    res = scratch.release(*args)
    assert res.code == 2
    assert len(res.lines) == 1 and res.lines[0].startswith("Usage: release.sh")
    assert not check_lines(res)
    assert scratch.gh_calls() == []


# -- origin -------------------------------------------------------------------


@pytest.mark.parametrize("sub", SUBCOMMANDS)
def test_upstream_parent_remote_stops_every_subcommand(
    scratch: Scratch, sub: str
) -> None:
    scratch.git(scratch.work, "remote", "add", "upstream", str(scratch.origin))
    env = scratch.env(FAKE_SECOND_REMOTE=f"upstream={UPSTREAM_URL}")
    res = scratch.release(sub, VERSION, env=env)
    assert res.code == 1
    assert res.lines[0].startswith("CHECK origin stop code=ORIGIN")
    assert "why=upstream_remote" in res.lines[0] and "remote=upstream" in res.lines[0]
    assert scratch.gh_calls() == []


@pytest.mark.parametrize("sub", SUBCOMMANDS)
def test_fork_remote_passes_origin(scratch: Scratch, sub: str) -> None:
    res = scratch.release(sub, VERSION)
    assert res.lines[0] == "CHECK origin pass"


def test_second_remote_that_is_not_the_parent_passes(scratch: Scratch) -> None:
    scratch.git(scratch.work, "remote", "add", "mirror", str(scratch.origin))
    env = scratch.env(FAKE_SECOND_REMOTE="mirror=https://github.com/someone/else.git")
    assert scratch.release("state", VERSION, env=env).lines[0] == "CHECK origin pass"


@pytest.mark.parametrize(
    "fetch,push,why",
    [
        (UPSTREAM_URL, FORK_URL, "fetch_url_not_fork"),
        (FORK_URL, UPSTREAM_URL, "push_url_not_fork"),
        (f"https://github.com/{FORK}-fork.git", FORK_URL, "fetch_url_not_fork"),
        (f"https://github.com/evil/{FORK}.git", FORK_URL, "fetch_url_not_fork"),
        (f"https://github.com/Other{FORK}.git", FORK_URL, "fetch_url_not_fork"),
        (FORK_URL, f"https://evil.example.com/{FORK}.git", "push_url_not_fork"),
        ("/some/local/path", FORK_URL, "fetch_url_not_fork"),
    ],
)
def test_wrong_origin_url_stops(
    scratch: Scratch, fetch: str, push: str, why: str
) -> None:
    env = scratch.env(FAKE_ORIGIN_URL=fetch, FAKE_ORIGIN_PUSH_URL=push)
    res = scratch.release("state", VERSION, env=env)
    assert res.code == 1
    assert res.lines == [f"CHECK origin stop code=ORIGIN why={why}"]


def test_a_second_push_url_of_origin_that_is_not_the_fork_stops(
    scratch: Scratch,
) -> None:
    # Review finding (pull request 1377): `git push origin` sends to every push URL.
    env = scratch.env(
        FAKE_ORIGIN_URL=FORK_URL,
        FAKE_ORIGIN_PUSH_URL=FORK_URL,
        FAKE_ORIGIN_PUSH_EXTRA="https://github.com/someone-else/private-copy.git",
    )
    res = scratch.release("state", VERSION, env=env)
    assert res.code == 1
    assert res.lines == ["CHECK origin stop code=ORIGIN why=push_url_not_fork"]
    env = scratch.env(
        FAKE_ORIGIN_URL=FORK_URL,
        FAKE_ORIGIN_PUSH_URL=FORK_URL,
        FAKE_ORIGIN_PUSH_EXTRA=FORK_URL,
    )
    assert scratch.release("state", VERSION, env=env).lines[0] == "CHECK origin pass"


@pytest.mark.parametrize(
    "url",
    [
        f"https://github.com/{FORK}",
        f"https://github.com/{FORK}.git",
        f"https://github.com/{FORK.upper()}.git",
        f"git@github.com:{FORK}.git",
        f"ssh://git@github.com/{FORK}.git",
        f"https://x-access-token:canary-url-secret@github.com/{FORK}.git",
    ],
)
def test_fork_url_forms_pass_and_no_url_is_printed(scratch: Scratch, url: str) -> None:
    res = scratch.release("state", VERSION, env=scratch.env(FAKE_ORIGIN_URL=url))
    assert res.lines[0] == "CHECK origin pass"
    assert "canary-url-secret" not in res.stdout + res.stderr


def test_no_origin_remote_stops(scratch: Scratch) -> None:
    res = scratch.release("state", VERSION, env=scratch.env(FAKE_ORIGIN_URL="none"))
    assert res.code == 1
    assert res.lines == ["CHECK origin stop code=ORIGIN why=no_origin"]


def test_origin_is_checked_before_roles(scratch: Scratch) -> None:
    (scratch.work / ".github/branch-roles.conf").unlink()
    res = scratch.release(
        "state", VERSION, env=scratch.env(FAKE_ORIGIN_URL=UPSTREAM_URL)
    )
    assert res.lines == ["CHECK origin stop code=ORIGIN why=fetch_url_not_fork"]


# -- roles --------------------------------------------------------------------


def test_missing_roles_file_stops_and_names_the_file(scratch: Scratch) -> None:
    (scratch.work / ".github/branch-roles.conf").unlink()
    res = scratch.release("state", VERSION)
    assert res.code == 1
    assert res.lines == [
        "CHECK origin pass",
        "CHECK roles stop code=ORIGIN why=roles_missing file=.github/branch-roles.conf",
    ]


@pytest.mark.parametrize("role", ["development", "staging", "release"])
def test_missing_role_value_stops(scratch: Scratch, role: str) -> None:
    scratch.git(
        scratch.work,
        "config",
        "-f",
        ".github/branch-roles.conf",
        "--unset",
        f"roles.{role}",
    )
    res = scratch.release("state", VERSION)
    assert res.code == 1
    assert res.lines[-1] == (
        f"CHECK roles stop code=ORIGIN why=role_missing role={role} file=.github/branch-roles.conf"
    )


def test_roles_are_read_from_the_file_and_no_branch_name_is_typed() -> None:
    code = "\n".join(
        x
        for x in RELEASE_SH.read_text(encoding="utf-8").splitlines()
        if not x.lstrip().startswith("#")
    )
    assert not re.search(r"\b(integration|master)\b|origin/staging", code)
    assert "git config -f" in code


# -- the record helper ----------------------------------------------------------


def test_record_good_line_reads_commit_version_and_parent_only(
    scratch: Scratch,
) -> None:
    out = scratch.call_record(
        FAKE_RECORD_OUT=f"noise\nRECORD ok parent=2 extra=zzz commit={'b' * 40} version=4.5.6\n"
    )
    assert out == {
        "rc": "0",
        "why": "",
        "commit": "b" * 40,
        "version": "4.5.6",
        "parent": "2",
    }


def test_record_runs_from_the_repo_root_with_staging_repo_and_head(
    scratch: Scratch,
) -> None:
    sha = "c" * 40
    scratch.call_record(sha)
    logged = scratch.record_log.read_text().splitlines()
    assert logged[0] == f"pwd={scratch.work.resolve()}"
    assert logged[1:] == [
        "arg=check",
        "arg=--staging",
        "arg=candidate",
        "arg=--repo",
        f"arg={FORK}",
        "arg=--head",
        f"arg={sha}",
    ]


def test_record_refuses_a_missing_script(scratch: Scratch) -> None:
    (scratch.home / INSTALLED_RECORD).unlink()
    out = scratch.call_record()
    assert out["rc"] == "1" and out["why"] == "missing_script" and out["commit"] == ""


def test_record_refuses_an_exit_other_than_zero(scratch: Scratch) -> None:
    out = scratch.call_record(FAKE_RECORD_EXIT="3")
    assert out["rc"] == "1" and out["commit"] == ""


def test_record_refuses_output_without_a_record_ok_line(scratch: Scratch) -> None:
    out = scratch.call_record(FAKE_RECORD_OUT="all is well")
    assert out["rc"] == "1" and out["why"] == "unreadable" and out["commit"] == ""


def test_record_refuses_an_ok_line_with_a_bad_commit(scratch: Scratch) -> None:
    out = scratch.call_record(
        FAKE_RECORD_OUT="RECORD ok commit=abc version=1.2.3 parent=1"
    )
    assert out["rc"] == "1" and out["commit"] == ""


def test_record_carries_a_refusal_reason(scratch: Scratch) -> None:
    out = scratch.call_record(
        FAKE_RECORD_OUT="RECORD refuse why=head_moved", FAKE_RECORD_EXIT="1"
    )
    assert out["rc"] == "1" and out["why"] == "head_moved"


def test_record_prefers_the_installed_copy_then_the_project_copy(
    scratch: Scratch,
) -> None:
    project = scratch.work / INSTALLED_RECORD
    scratch._exec(project, STUB_RECORD.replace(STUB_SHA, "d" * 40))
    assert scratch.call_record()["commit"] == STUB_SHA
    (scratch.home / INSTALLED_RECORD).unlink()
    assert scratch.call_record()["commit"] == "d" * 40


def test_real_record_script_reaches_record_ok_through_the_helper(
    scratch: Scratch,
) -> None:
    commit = "f" * 40
    scratch.seed_real_record(commit)
    out = scratch.call_record(commit)
    assert out == {
        "rc": "0",
        "why": "",
        "commit": commit,
        "version": VERSION,
        "parent": "7",
    }
    # A staging head that moved is a refusal, not an ok.
    scratch.state["refs"]["candidate"]["object"]["sha"] = "0" * 40
    scratch.save_state()
    assert scratch.call_record(commit)["rc"] == "1"


def test_release_test_record_sh_installs_the_whole_fixture_folder(
    tmp_path: Path,
) -> None:
    fixture = tmp_path / "fixture-skill"
    (fixture / "scripts").mkdir(parents=True)
    (fixture / "templates").mkdir()
    (fixture / "templates/record.md").write_text("template\n", encoding="utf-8")
    (fixture / "scripts/file-tests.sh").write_text("# sibling\n", encoding="utf-8")
    fixture_sha = "e" * 40
    (fixture / "scripts/record.sh").write_text(
        f"#!/bin/bash\nprintf 'RECORD ok commit={fixture_sha} version=7.8.9 parent=1\\n'\n",
        encoding="utf-8",
    )
    old = os.environ.get("RELEASE_TEST_RECORD_SH")
    os.environ["RELEASE_TEST_RECORD_SH"] = str(fixture / "scripts/record.sh")
    try:
        scratch = Scratch(tmp_path / "run")
    finally:
        if old is None:
            del os.environ["RELEASE_TEST_RECORD_SH"]
        else:
            os.environ["RELEASE_TEST_RECORD_SH"] = old
    installed = scratch.home / INSTALLED_RECORD
    assert (installed.parent / "file-tests.sh").is_file()
    assert (installed.parent.parent / "templates/record.md").is_file()
    out = scratch.call_record()
    assert out["commit"] == fixture_sha and out["version"] == "7.8.9"


# -- the harness itself ---------------------------------------------------------


def run_fake_gh(scratch: Scratch, *args: str) -> Result:
    res = subprocess.run(
        ["gh", *args],
        cwd=scratch.work,
        env=scratch.env(),
        text=True,
        capture_output=True,
        timeout=30,
    )
    return Result(res.stdout, res.stderr, res.returncode)


def test_harness_fake_gh_honors_limit_on_a_json_list(scratch: Scratch) -> None:
    scratch.state["answers"] = [
        {"match": "pr list", "out": json.dumps(list(range(60)))}
    ]
    scratch.save_state()
    cut = run_fake_gh(scratch, "pr", "list", "--limit", "50")
    assert json.loads(cut.stdout) == list(range(50))
    whole = run_fake_gh(scratch, "pr", "list")
    assert json.loads(whole.stdout) == list(range(60))
    # An answer that is not a JSON list is printed as written, whatever the limit.
    scratch.state["answers"] = [{"match": "pr list", "out": "plain text"}]
    scratch.save_state()
    assert run_fake_gh(scratch, "pr", "list", "--limit", "5").stdout == "plain text\n"


def test_harness_the_real_record_script_is_the_default_for_unprefixed_tests(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("RELEASE_TEST_RECORD_SH", raising=False)
    assert DEFAULT_RECORD_SH.is_file()
    plain = Scratch(tmp_path / "plain")
    installed = plain.home / INSTALLED_RECORD
    assert installed.read_bytes() == DEFAULT_RECORD_SH.read_bytes()
    stub = Scratch(tmp_path / "stub", use_stub=True)
    assert (stub.home / INSTALLED_RECORD).read_text(encoding="utf-8") == STUB_RECORD


def test_harness_seed_commits_makes_the_count_in_one_push(scratch: Scratch) -> None:
    before = int(scratch.git(scratch.seed, "rev-list", "--count", "origin/candidate"))
    tip = scratch.seed_commits("candidate", 7)
    scratch.git(scratch.seed, "fetch", "-q", "origin")
    after = int(scratch.git(scratch.seed, "rev-list", "--count", "origin/candidate"))
    assert after == before + 7
    assert scratch.git(scratch.seed, "rev-parse", "origin/candidate").strip() == tip


def test_harness_answers_the_origin_identity_against_the_fixture_clone(
    scratch: Scratch,
) -> None:
    def remote(*args: str) -> str:
        res = subprocess.run(
            ["git", "remote", *args],
            cwd=scratch.work,
            env=scratch.env(),
            text=True,
            capture_output=True,
            timeout=30,
        )
        return res.stdout.strip()

    url = remote("get-url", "origin")
    assert re.sub(r"^https://github\.com/|\.git$", "", url) == FORK
    assert remote("get-url", "--push", "origin") == FORK_URL
    assert remote("get-url", "--all", "origin") == FORK_URL
    assert FORK_URL in remote("-v")


# -- no writes ------------------------------------------------------------------


def test_origin_and_roles_checks_write_no_file_and_make_no_git_write(
    scratch: Scratch,
) -> None:
    def tree() -> list[tuple[str, int]]:
        return sorted(
            (str(p.relative_to(scratch.work)), p.stat().st_size)
            for p in scratch.work.rglob("*")
            if ".git" not in p.relative_to(scratch.work).parts and p.is_file()
        )

    # Without the roles file every subcommand stops right after the origin check.
    (scratch.work / ".github/branch-roles.conf").unlink()
    before = tree()
    for sub in SUBCOMMANDS:
        res = scratch.release(sub, VERSION)
        assert res.lines[-1].startswith(
            "CHECK roles stop code=ORIGIN why=roles_missing"
        )
    assert tree() == before
    assert scratch.git(scratch.work, "status", "--porcelain") == (
        " D .github/branch-roles.conf\n"
    )
    verbs = {call[0] for call in scratch.git_calls() if call}
    assert not (verbs & WRITE_VERBS), verbs & WRITE_VERBS
    assert scratch.gh_calls() == []


# -- shape ------------------------------------------------------------------------


def shape_case(scratch: Scratch, how: str) -> tuple[str, str]:
    """A release candidate commit on ``candidate`` and its arrival on ``prod``."""
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    if how == "first_parent":
        scratch.seed_commit("prod", None, "release gained a commit the candidate lacks")
    if how == "side":
        scratch.git(scratch.seed, "push", "-q", "origin", "origin/prod:refs/heads/side")
        return scratch.seed_merge("side", "candidate"), c
    if how == "tree":
        return scratch.seed_merge(
            "prod", "candidate", "tree", {"extra.txt": "extra\n"}
        ), c
    if how in ("squash", "rebase"):
        return scratch.seed_merge("prod", "candidate", how), c
    return scratch.seed_merge("prod", "candidate"), c


def test_shape_accepts_a_two_parent_merge_of_the_tested_commit(
    scratch: Scratch,
) -> None:
    m, c = shape_case(scratch, "good")
    res = scratch.call_shape(m, c)
    assert res.code == 0
    assert res.lines == [f"CHECK shape pass merge={m[:8]} second_parent={c[:8]}"]


@pytest.mark.parametrize(
    "how,why",
    [
        ("squash", "not_two_parents"),
        ("rebase", "not_two_parents"),
        ("tree", "tree_differs"),
        ("first_parent", "first_parent_not_ancestor"),
        ("side", "not_on_release"),
    ],
)
def test_shape_stops_on_a_wrong_merge(scratch: Scratch, how: str, why: str) -> None:
    m, c = shape_case(scratch, how)
    res = scratch.call_shape(m, c)
    assert res.code == 1
    assert res.lines[0].startswith(f"CHECK shape stop code=MERGE_SHAPE why={why} ")
    assert len(res.lines) == 1


def test_shape_stops_when_the_second_parent_is_another_commit(scratch: Scratch) -> None:
    m, c = shape_case(scratch, "good")
    other = scratch.seed_commit("candidate", {"later.txt": "later\n"}, "later")
    res = scratch.call_shape(m, other)
    assert res.lines[0].startswith(
        "CHECK shape stop code=MERGE_SHAPE why=second_parent_differs"
    )


# -- state ------------------------------------------------------------------------

READ_ONLY_GIT = WRITE_VERBS - {"fetch"}


def state_word(res: Result) -> str:
    line = next(x for x in res.lines if x.startswith("CHECK state "))
    return dict(w.split("=", 1) for w in line.split() if "=" in w)["word"]


def run_state(scratch: Scratch, *args: str) -> Result:
    """One ``state`` run with the call logs emptied first, so the checks see only this run."""
    scratch.git_log.write_text("", encoding="utf-8")
    scratch.calls_path.write_text("", encoding="utf-8")
    return scratch.release("state", VERSION, *args)


def assert_reads_only(scratch: Scratch) -> None:
    verbs = [call[0] for call in scratch.git_calls() if call]
    assert not (set(verbs) & READ_ONLY_GIT), set(verbs) & READ_ONLY_GIT
    assert all(call[:2] == ["pr", "list"] for call in scratch.gh_calls())
    # ORIGIN runs first: the remote reads come before the first fetch or ls-remote.
    assert verbs[0] == "rev-parse" and verbs[1] == "remote"
    after_roles = [v for v in verbs if v not in ("rev-parse", "remote", "config")]
    assert after_roles[0] == "fetch"


def test_state_no_pr(scratch: Scratch) -> None:
    scratch.set_prs()
    res = scratch.release("state", VERSION)
    assert res.code == 0 and res.lines == [
        "CHECK origin pass",
        "CHECK state pass word=NO_PR",
    ]
    assert_reads_only(scratch)
    assert [c[:2] for c in scratch.gh_calls()] == [["pr", "list"], ["pr", "list"]]


def test_state_pr_open(scratch: Scratch) -> None:
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    scratch.set_prs(open_prs=[{"number": 5, "headRefOid": c}])
    res = scratch.release("state", VERSION)
    assert res.code == 0
    assert (
        res.lines[-1] == f"CHECK state pass word=PR_OPEN pr=5 open_prs=1 head={c[:8]}"
    )
    assert_reads_only(scratch)
    assert len(scratch.gh_calls()) == 1


def test_state_merged_tagged_done_follow_the_steps(scratch: Scratch) -> None:
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    m = scratch.seed_merge("prod", "candidate")
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
    # A crash between the merge and the tag: the word is MERGED and the shape is checked.
    res = run_state(scratch)
    assert res.code == 0
    assert res.lines[-2:] == [
        f"CHECK state pass word=MERGED pr=5 merge={m[:8]} head={c[:8]}",
        f"CHECK shape pass merge={m[:8]} second_parent={c[:8]}",
    ]
    assert_reads_only(scratch)
    # The tag is made and pushed: TAGGED (its commit is not yet in the development branch).
    scratch.seed_tag(f"v{VERSION}", m)
    res = run_state(scratch)
    assert res.lines[-1] == f"CHECK state pass word=TAGGED tag_commit={m[:8]}"
    assert_reads_only(scratch)
    # The merge-back lands: DONE.
    scratch.seed_merge("trunk", "prod")
    res = run_state(scratch)
    assert res.lines[-2:] == [
        f"CHECK state pass word=DONE tag_commit={m[:8]}",
        f"CHECK shape pass merge={m[:8]} second_parent={c[:8]}",
    ]
    assert_reads_only(scratch)


def test_state_a_leftover_tag_on_an_ordinary_commit_is_no_pr(scratch: Scratch) -> None:
    # A rehearsal tag on a one-parent commit fits no tag word: `before` must see it (PREP).
    ordinary = scratch.seed_commit("prod", None, "an ordinary commit")
    scratch.seed_tag(f"v{VERSION}", ordinary, annotated=False)
    scratch.set_prs()
    res = run_state(scratch)
    assert res.code == 0
    assert res.lines[-1] == (
        f"CHECK state pass word=NO_PR stray_tag=v{VERSION} tag_commit={ordinary[:8]}"
    )
    assert_reads_only(scratch)


def test_state_a_tag_the_development_branch_already_holds_is_not_done_unless_it_is_the_release_merge(
    scratch: Scratch,
) -> None:
    # Review finding (pull request 1377): DONE skips waves 2 to 5, so a rehearsal tag on an
    # ordinary commit that development holds, or on some other merge, must never reach it.
    scratch.set_prs()
    ordinary = scratch.base_sha
    assert (
        scratch.git(
            scratch.seed, "merge-base", "--is-ancestor", ordinary, "origin/trunk"
        )
        == ""
    )
    scratch.seed_tag(f"v{VERSION}", ordinary, annotated=False)
    res = run_state(scratch)
    assert res.code == 0
    assert res.lines[-1] == (
        f"CHECK state pass word=NO_PR stray_tag=v{VERSION} tag_commit={ordinary[:8]}"
    )
    assert_reads_only(scratch)


def test_state_a_tag_on_an_older_release_merge_is_not_this_release(
    scratch: Scratch,
) -> None:
    # Review finding (pull request 1377, Codex Security): a tag named for this version on an
    # older, valid release merge must not report TAGGED or DONE.
    scratch.set_prs()
    scratch.seed_commit(
        "candidate",
        {"pyproject.toml": '[project]\nname = "x"\nversion = "1.2.2"\n'},
        "an older release",
    )
    older = scratch.seed_merge("prod", "candidate")
    scratch.seed_tag(f"v{VERSION}", older)
    res = scratch.release("state", VERSION)
    assert res.code == 1
    assert res.lines[-1] == (
        f"CHECK shape stop code=MERGE_SHAPE why=tag_version_differs tag=v{VERSION} "
        f"merge={older[:8]} pyproject=1.2.2"
    )
    assert "word=" not in res.stdout
    scratch.seed_merge("trunk", "prod")  # development holds it too: still not DONE
    res = scratch.release("state", VERSION)
    assert res.code == 1 and "word=DONE" not in res.stdout


def test_state_a_tag_on_another_merge_that_development_holds_stops_on_the_shape(
    scratch: Scratch,
) -> None:
    scratch.set_prs()
    scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    other = scratch.seed_merge(
        "trunk", "candidate"
    )  # a merge that is not a release merge
    scratch.seed_tag(f"v{VERSION}", other)
    res = scratch.release("state", VERSION)
    assert res.code == 1
    assert res.lines[-2] == f"CHECK state pass word=DONE tag_commit={other[:8]}"
    assert res.lines[-1].startswith(
        "CHECK shape stop code=MERGE_SHAPE why=not_on_release"
    )


def test_state_a_lightweight_remote_tag_on_the_release_merge_is_refused(
    scratch: Scratch,
) -> None:
    # Review M10: the tag is permanent, so a lightweight one is never TAGGED and never DONE.
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    m = scratch.seed_merge("prod", "candidate")
    scratch.seed_tag(f"v{VERSION}", m, annotated=False)
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
    res = run_state(scratch)
    assert res.code == 1
    assert res.lines[-1] == (
        f"CHECK shape stop code=MERGE_SHAPE why=remote_tag_not_annotated "
        f"tag=v{VERSION} merge={m[:8]}"
    )
    assert "word=" not in res.stdout
    scratch.seed_merge("trunk", "prod")  # development holds it: still no DONE word
    res = run_state(scratch)
    assert res.code == 1 and "remote_tag_not_annotated" in res.lines[-1]
    assert "word=" not in res.stdout
    assert_reads_only(scratch)


def test_state_with_a_squash_merge_prints_merged_and_stops_on_the_shape(
    scratch: Scratch,
) -> None:
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    m = scratch.seed_merge("prod", "candidate", "squash")
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
    res = scratch.release("state", VERSION)
    assert res.code == 1
    assert res.lines[-2].startswith("CHECK state pass word=MERGED pr=5")
    assert (
        res.lines[-1]
        == f"CHECK shape stop code=MERGE_SHAPE why=not_two_parents merge={m[:8]}"
    )


def test_six_older_merges_at_another_version_do_not_match_a_new_version(
    scratch: Scratch,
) -> None:
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    old = scratch.seed_commit(
        "prod", {"pyproject.toml": '[project]\nversion = "6.1.0"\n'}, "release 6.1.0"
    )
    merges = [old] + [
        scratch.seed_commit("prod", None, f"promotion {i}") for i in range(5)
    ]
    scratch.set_prs(
        merged_prs=[
            scratch.merged_pr(800 + i, c, m, i + 1) for i, m in enumerate(merges)
        ]
    )
    assert state_word(scratch.release("state", "6.2.0")) == "NO_PR"
    assert_reads_only(scratch)


def test_state_is_no_pr_when_staging_moved_after_the_merge(scratch: Scratch) -> None:
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    m = scratch.seed_merge("prod", "candidate")
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
    assert state_word(scratch.release("state", VERSION)) == "MERGED"
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "a fix after the merge")
    assert state_word(scratch.release("state", VERSION)) == "NO_PR"


def test_state_no_pr_names_the_untagged_merge_when_staging_moved(
    scratch: Scratch,
) -> None:
    # PR 1406 review (Codex P2, Augment medium): the skill must be able to see, from `state` alone,
    # that a declined tag left the release merge on the release branch.
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    m = scratch.seed_merge("prod", "candidate")
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "a fix after the merge")
    res = scratch.release("state", VERSION)
    assert f"CHECK state pass word=NO_PR untagged_merge={m[:8]} pr=5" in res.lines


def test_state_no_pr_without_a_merged_release_pull_request_has_no_key(
    scratch: Scratch,
) -> None:
    scratch.set_prs()
    assert scratch.release("state", VERSION).lines[-1] == "CHECK state pass word=NO_PR"


def test_before_skips_when_state_names_an_untagged_merge(scratch: Scratch) -> None:
    # The wave 1 `before` would stop RECORD head_moved after staging moved; the script skips it.
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    m = scratch.seed_merge("prod", "candidate")
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "a fix after the merge")
    res = scratch.release("before", VERSION)
    assert res.code == 0, res.stdout
    assert res.lines[-1] == f"CHECK before skip state=NO_PR untagged_merge={m[:8]}"
    assert scratch.record_log.read_text() == ""  # record.sh never called


def test_state_picks_the_newest_matching_merged_pull_request(scratch: Scratch) -> None:
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    m = scratch.seed_merge("prod", "candidate")
    older = scratch.seed_commit("trunk", None, "unrelated")
    scratch.set_prs(
        merged_prs=[scratch.merged_pr(3, c, older, 1), scratch.merged_pr(5, c, m, 2)]
    )
    res = scratch.release("state", VERSION)
    assert f"word=MERGED pr=5 merge={m[:8]}" in res.lines[-2]


def test_state_a_failed_gh_read_is_a_fail_not_a_word(scratch: Scratch) -> None:
    scratch.state["answers"] = [{"match": "--state open", "out": "", "code": 1}]
    scratch.save_state()
    res = scratch.release("state", VERSION)
    assert res.code == 1 and res.lines[-1] == "CHECK state fail why=gh_failed"


# -- before -----------------------------------------------------------------------

RELEASE_PREP_FIX = f"/sc:release-prep {VERSION}"


def record_line(commit: str, version: str = VERSION, parent: int = 7) -> str:
    return f"RECORD ok commit={commit} version={version} parent={parent}"


def run_before(
    scratch: Scratch,
    commit: str,
    *args: str,
    version: str = VERSION,
    record: str | None = None,
    record_exit: str = "0",
) -> Result:
    """One ``before`` run with the call logs emptied; the record stub prints ``record``
    (default: a good line for ``commit``)."""
    for path in (scratch.git_log, scratch.calls_path, scratch.record_log):
        path.write_text("", encoding="utf-8")
    out = record if record is not None else record_line(commit, version)
    env = scratch.env(FAKE_RECORD_OUT=out, FAKE_RECORD_EXIT=record_exit)
    return scratch.release("before", version, *args, env=env)


def ready(scratch: Scratch) -> str:
    """A candidate commit on staging that passes every check; returns its sha."""
    scratch.tag_base("v1.2.2")
    scratch.set_prs()
    return scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")


def checked_verbs(scratch: Scratch) -> set[str]:
    """The git verbs of a run, leaving out the private detached checkout of the record commit
    that each prep check makes and removes again (``prep_check``)."""

    # the script makes it under its TMPDIR, which the harness sets to a folder of the test
    folder = re.compile(
        re.escape(str(scratch.tmp)) + r"/release-prep\.[A-Za-z0-9]{8}/checkout"
    )

    def prep(call: list[str]) -> bool:
        if call[:3] == ["worktree", "add", "--detach"]:  # path, then the commit
            return len(call) == 5 and folder.fullmatch(call[3]) is not None
        return (
            call[:2] == ["worktree", "remove"]
            and len(call) == 3
            and folder.fullmatch(call[2]) is not None
        )

    return {c[0] for c in scratch.git_calls() if c and not prep(c)}


def assert_no_write_call(scratch: Scratch) -> None:
    verbs = checked_verbs(scratch)
    banned = verbs & (READ_ONLY_GIT | {"worktree"})
    assert not banned, banned
    assert all(call[:2] == ["pr", "list"] for call in scratch.gh_calls())


def test_before_passes_every_check_and_binds_the_record_to_the_staging_tip(
    scratch: Scratch,
) -> None:
    c = ready(scratch)
    res = run_before(scratch, c)
    assert res.code == 0
    assert res.lines == [
        "CHECK origin pass",
        "CHECK state pass word=NO_PR",
        f"CHECK record pass commit={c[:8]} version={VERSION} parent=7",
        f"CHECK ancestor pass release_tip={scratch.base_sha[:8]}",
        f"CHECK prep pass commit={c[:8]}",
        "CHECK staging_prs pass count=0",
    ]
    logged = scratch.record_log.read_text().splitlines()
    assert logged[logged.index("arg=--head") + 1] == f"arg={c}"
    assert logged[logged.index("arg=--staging") + 1] == "arg=candidate"
    assert_no_write_call(scratch)


def test_before_binds_the_record_to_the_open_pull_request_head(
    scratch: Scratch,
) -> None:
    c = ready(scratch)
    head = "d" * 40
    scratch.set_prs(open_prs=[{"number": 5, "headRefOid": head}])
    res = run_before(scratch, c)
    assert res.code == 0
    assert f"CHECK state pass word=PR_OPEN pr=5 open_prs=1 head={head[:8]}" in res.lines
    logged = scratch.record_log.read_text().splitlines()
    assert logged[logged.index("arg=--head") + 1] == f"arg={head}"
    assert res.lines[-1] == "CHECK staging_prs pass count=1"


@pytest.mark.parametrize(
    "why,kwargs",
    [
        ("not_go", {"record": "RECORD refuse why=not_go", "record_exit": "1"}),
        ("none", {"record": "RECORD refuse why=none", "record_exit": "1"}),
        ("head_moved", {"record": "RECORD refuse why=head_moved", "record_exit": "1"}),
        ("unreadable", {"record": "RECORD refuse why=unreadable", "record_exit": "1"}),
        ("version_differs", {"version_in_record": "9.9.9"}),
        ("missing_script", {"drop_script": True}),
    ],
)
def test_before_record_stops_with_no_write(
    scratch: Scratch, why: str, kwargs: dict
) -> None:
    c = ready(scratch)
    if kwargs.get("drop_script"):
        (scratch.home / INSTALLED_RECORD).unlink()
    record = kwargs.get("record")
    if "version_in_record" in kwargs:
        record = record_line(c, kwargs["version_in_record"])
    res = run_before(
        scratch,
        c,
        *kwargs.get("args", ()),
        record=record,
        record_exit=kwargs.get("record_exit", "0"),
    )
    assert res.code == 1
    stop = res.lines[-1]
    assert stop.startswith(f"CHECK record stop code=RECORD why={why}"), stop
    assert not any(x.startswith("CHECK record pass") for x in res.lines)
    if why == "none":
        assert "no open candidate for this login, or none at all" in stop
    assert_no_write_call(scratch)


def test_before_stops_when_the_release_branch_gained_a_commit(scratch: Scratch) -> None:
    c = ready(scratch)
    moved = scratch.seed_commit("prod", None, "release moved while the review waited")
    res = run_before(scratch, c)
    assert res.code == 1
    assert res.lines[-1] == (
        f"CHECK ancestor stop code=NOT_ANCESTOR why=release_tip_not_in_record "
        f"release_tip={moved[:8]} commit={c[:8]}"
    )
    assert_no_write_call(scratch)


def prep_case(
    scratch: Scratch, files: dict[str, str | None], tags: tuple[str, ...] = ("v1.2.2",)
):
    scratch.tag_base(*tags)
    scratch.set_prs()
    return scratch.seed_commit("candidate", files, "candidate")


def assert_prep_stop(res: Result, why: str, version: str = VERSION) -> None:
    assert res.code == 1
    stop = res.lines[-1]
    assert stop.startswith(f"CHECK prep stop code=PREP why={why}"), stop
    assert f"/sc:release-prep {version}" in stop
    assert not any(x.startswith("CHECK prep pass") for x in res.lines)


PREP_FAILED = (
    "RELEASE_PREP CHECK_FAILED version=1.2.3 leg=notes next: "
    "repair the notes leg and run check again"
)


def test_before_prep_stops_on_the_result_line_of_the_prep_checker(
    scratch: Scratch,
) -> None:
    c = prep_case(scratch, {"feature.txt": "feature\n"})
    scratch.extra_env["FAKE_PREP_LINE"] = PREP_FAILED
    res = run_before(scratch, c)
    assert_prep_stop(res, "notes")
    assert_no_write_call(scratch)
    uv = scratch.uv_log.read_text(encoding="utf-8")
    assert f"check\x1f{VERSION}\x1f--at\x1f{c}" in uv and "--skip-tag" not in uv


def test_before_runs_the_checker_of_the_record_commit_and_not_the_working_tree(
    scratch: Scratch,
) -> None:
    # A changed copy in the working tree must not run: it would forge a pass and leave a marker.
    c = ready(scratch)
    marker = scratch.root / "working-tree-checker-ran"
    forged = "RELEASE_PREP CHECKED_OK version=9.9.9 next: forged"
    (scratch.work / "scripts" / "release_prep.py").write_text(
        f"open({str(marker)!r}, 'w').close()\nprint({forged!r})\n", encoding="utf-8"
    )
    # and the checker gets no token variable of the operator
    scratch.extra_env.update(GH_TOKEN="t1", GITHUB_TOKEN="t2")
    res = run_before(scratch, c)
    assert res.code == 0, res.stdout
    assert f"CHECK prep pass commit={c[:8]}" in res.lines and not marker.exists()
    # the private checkout of the record commit is gone again
    assert len(scratch.git(scratch.work, "worktree", "list").splitlines()) == 1


@pytest.mark.parametrize("word", ["MERGED", "TAGGED", "DONE"])
def test_before_skips_after_the_merge(scratch: Scratch, word: str) -> None:
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    m = scratch.seed_merge("prod", "candidate")
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
    if word in ("TAGGED", "DONE"):
        scratch.seed_tag(f"v{VERSION}", m)
    if word == "DONE":
        scratch.seed_merge("trunk", "prod")
    res = run_before(scratch, c)
    assert res.code == 0
    assert res.lines[-1] == f"CHECK before skip state={word}"
    assert scratch.record_log.read_text() == ""
    assert_no_write_call(scratch)


def test_before_and_state_make_no_write_call_which_is_what_check_runs(
    scratch: Scratch,
) -> None:
    c = ready(scratch)

    def assert_no_write() -> None:
        calls = [" ".join(call) for call in scratch.gh_calls()]
        assert calls and not any(
            x.startswith(("pr merge", "pr create", "issue")) for x in calls
        )
        verbs = checked_verbs(scratch)
        assert not (verbs & {"tag", "push", "worktree", "commit", "merge"})
        assert all(call[:2] == ["pr", "list"] for call in scratch.gh_calls())

    # The standalone state run is checked on its own logs, then the before run on its own.
    for path in (scratch.git_log, scratch.calls_path):
        path.write_text("", encoding="utf-8")
    assert scratch.release("state", VERSION).code == 0
    assert_no_write()
    assert run_before(scratch, c).code == 0
    assert_no_write()


@pytest.mark.parametrize("sub", SUBCOMMANDS)
def test_every_subcommand_ends_in_a_check_line_and_never_a_shell_error(
    scratch: Scratch, sub: str
) -> None:
    extra = {
        "open": ("--kind", "release"),
    }.get(sub, ())
    res = scratch.release(sub, VERSION, *extra)
    assert len(check_lines(res)) >= 2, res.stdout
    assert "not found" not in res.stderr and res.code != 127


# -- open ---------------------------------------------------------------------------

OPEN_WRITES = {
    "commit",
    "merge",
    "tag",
    "push",
    "reset",
    "checkout",
    "switch",
    "rebase",
}


def folder_of(scratch: Scratch, kind: str) -> Path:
    return (scratch.tmp / f"ironclaude-release-{kind}-{VERSION}").resolve()


def run_open(
    scratch: Scratch, kind: str = "release", cwd: Path | None = None
) -> Result:
    for path in (scratch.git_log, scratch.calls_path):
        path.write_text("", encoding="utf-8")
    return scratch.release("open", VERSION, "--kind", kind, cwd=cwd)


def test_open_stops_when_the_caller_is_inside_the_checkout_it_would_remove(
    scratch: Scratch,
) -> None:
    # Review finding (pull request 1377): the rerun after pr-submit starts in the checkout, and
    # removing it left the caller's shell in a folder that no longer exists.
    scratch.set_prs()
    run_open(scratch)
    folder = folder_of(scratch, "release")
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    scratch.set_prs(open_prs=[{"number": 5, "headRefOid": c}])
    res = run_open(scratch, cwd=folder)
    assert res.code == 1
    assert res.lines[-1].startswith(
        f"CHECK open fail why=inside_checkout folder={folder}"
    )
    assert folder.is_dir() and str(folder) in worktree_heads(scratch)
    assert not any(call[:2] == ["worktree", "remove"] for call in scratch.git_calls())
    # From the project folder the same call removes it.
    res = run_open(scratch)
    assert res.code == 0 and res.lines[-1] == "CHECK open pass pr=5"
    assert not folder.exists()


def test_open_never_resets_a_local_branch_that_holds_unpublished_commits(
    scratch: Scratch,
) -> None:
    # Review finding (pull request 1377): `git worktree add -B` silently reset such a branch.
    scratch.set_prs()
    scratch.git(scratch.work, "fetch", "-q", "origin")
    scratch.git(scratch.work, "branch", "candidate", "origin/candidate")
    scratch.git(scratch.work, "switch", "-q", "candidate")
    (scratch.work / "mine.txt").write_text("unpublished\n", encoding="utf-8")
    scratch.git(scratch.work, "add", "mine.txt")
    scratch.git(
        scratch.work,
        "-c",
        "user.name=t",
        "-c",
        "user.email=t@example.invalid",
        "commit",
        "-q",
        "-m",
        "unpublished work",
    )
    mine = scratch.git(scratch.work, "rev-parse", "candidate").strip()
    scratch.git(scratch.work, "switch", "-q", "prod")
    res = run_open(scratch)
    assert res.code == 1
    assert res.lines[-1].startswith(
        "CHECK open fail why=local_branch_ahead head=candidate"
    )
    assert scratch.git(scratch.work, "rev-parse", "candidate").strip() == mine
    assert not folder_of(scratch, "release").exists()


def test_open_may_fast_forward_a_local_branch_that_is_behind_origin(
    scratch: Scratch,
) -> None:
    scratch.set_prs()
    scratch.git(scratch.work, "fetch", "-q", "origin")
    scratch.git(scratch.work, "branch", "candidate", "origin/candidate")
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "staging moved")
    res = run_open(scratch)
    assert res.code == 1 and "NEXT open_pr" in res.lines


def tagged_state(scratch: Scratch) -> tuple[str, str]:
    """A merged and tagged release whose merge commit is not yet on the development branch."""
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    m = scratch.seed_merge("prod", "candidate")
    scratch.seed_tag(f"v{VERSION}", m)
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
    return c, m


def assert_open_only_wrote_its_own_checkout(scratch: Scratch) -> None:
    verbs = {call[0] for call in scratch.git_calls() if call}
    assert not (verbs & OPEN_WRITES), verbs & OPEN_WRITES
    assert not any(
        call[:3] == ["worktree", "remove", "--force"] for call in scratch.git_calls()
    )
    assert not any(
        "--force" in call or "-f" in call
        for call in scratch.git_calls()
        if call[:1] == ["worktree"]
    )
    assert all(
        call[:2] == ["pr", "list"] for call in scratch.gh_calls()
    )  # no gh pr create


def worktree_heads(scratch: Scratch) -> str:
    return scratch.git(scratch.work, "worktree", "list", "--porcelain")


def test_open_release_with_no_pull_request_prints_the_two_commands(
    scratch: Scratch,
) -> None:
    scratch.set_prs()
    res = run_open(scratch)
    folder = folder_of(scratch, "release")
    assert res.code == 1
    i = res.lines.index("NEXT open_pr")
    assert res.lines[i + 1] == f"cd {folder}"
    cmd = res.lines[i + 2]
    assert cmd.startswith(
        "/sc:pr-submit --monitor 3 --frozen-head --head candidate --base prod "
    )
    assert f'--title "Release v{VERSION}"' in cmd
    assert cmd.endswith(f"--timeout 1800 --output-dir {folder}-log")
    # The checkout exists and holds the head branch at origin/<head>.
    tip = scratch.git(scratch.work, "rev-parse", "origin/candidate").strip()
    assert scratch.git(folder, "rev-parse", "HEAD").strip() == tip
    assert scratch.git(folder, "symbolic-ref", "--short", "HEAD").strip() == "candidate"
    assert_open_only_wrote_its_own_checkout(scratch)
    assert not any(
        call[:2] == ["worktree", "add"] and "-B" not in call
        for call in scratch.git_calls()
    )


def test_open_back_with_no_pull_request_uses_the_release_head_and_the_development_base(
    scratch: Scratch,
) -> None:
    tagged_state(scratch)
    res = run_open(scratch, "back")
    folder = folder_of(scratch, "back")
    assert res.code == 1
    cmd = res.lines[res.lines.index("NEXT open_pr") + 2]
    assert cmd.startswith(
        "/sc:pr-submit --monitor 3 --frozen-head --head prod --base trunk "
    )
    assert f"--output-dir {folder}-log" in cmd
    assert scratch.git(folder, "symbolic-ref", "--short", "HEAD").strip() == "prod"


def test_open_back_after_an_untagged_merge_prints_the_hand_off(
    scratch: Scratch,
) -> None:
    # Review B2: the merge is right and the owner wants no tag; the merge-back is still done.
    tag_ready(scratch)
    res = run_open(scratch, "back")
    folder = folder_of(scratch, "back")
    assert res.code == 1, res.stdout
    assert "CHECK state pass word=MERGED" in res.stdout
    i = res.lines.index("NEXT open_pr")
    assert res.lines[i + 1] == f"cd {folder}"
    cmd = res.lines[i + 2]
    assert cmd.startswith(
        "/sc:pr-submit --monitor 3 --frozen-head --head prod --base trunk "
    )
    assert "no tag was made" in cmd
    assert f'--title "Merge release v{VERSION} back into trunk"' in cmd
    assert scratch.git(folder, "symbolic-ref", "--short", "HEAD").strip() == "prod"


def test_open_back_in_tagged_keeps_the_tagged_body(scratch: Scratch) -> None:
    tagged_state(scratch)
    cmd = run_open(scratch, "back").lines[-1]
    assert "Bring the tagged release" in cmd and "no tag was made" not in cmd


def test_open_back_in_merged_skips_when_the_merge_back_is_already_done(
    scratch: Scratch,
) -> None:
    tag_ready(scratch)
    scratch.seed_merge("trunk", "prod")  # development holds the release branch
    res = run_open(scratch, "back")
    assert res.code == 0, res.stdout
    assert "CHECK state pass word=MERGED" in res.stdout
    assert res.lines[-1] == "CHECK open skip why=merge_back_done"
    assert "NEXT open_pr" not in res.stdout
    assert not folder_of(scratch, "back").exists()
    assert not any(call[:2] == ["worktree", "add"] for call in scratch.git_calls())


def test_open_back_after_an_untagged_merge_still_runs_when_staging_moved(
    scratch: Scratch,
) -> None:
    # PR 1406 review (Augment, medium): after a declined tag the owner may find staging moved, so
    # `state` prints NO_PR; the merge-back must still be prepared from the untagged release merge.
    c, m = tag_ready(scratch)
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "a fix after the merge")
    assert state_word(scratch.release("state", VERSION)) == "NO_PR"
    res = run_open(scratch, "back")
    assert res.code == 1, res.stdout
    assert "why=wrong_state" not in res.stdout
    assert f"CHECK open_merged_by_version pass pr=5 merge={m[:8]}" in res.stdout
    i = res.lines.index("NEXT open_pr")
    assert "--head prod --base trunk " in res.lines[i + 2]
    assert "no tag was made" in res.lines[i + 2]
    # The tag step must not follow it: with the staging tip moved nothing reads as MERGED.
    assert state_word(scratch.release("state", VERSION)) == "NO_PR"


def test_open_back_after_an_untagged_merge_with_staging_moved_and_back_done_is_wrong_state(
    scratch: Scratch,
) -> None:
    # PR 1406 review round 3 (Codex P2): once the merge-back is done the old merge is no longer an
    # outstanding recovery; a same-version fix-forward is a new run (procedure page, untagged row).
    tag_ready(scratch)
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "a fix after the merge")
    scratch.seed_merge("trunk", "prod")
    res = run_open(scratch, "back")
    assert res.code == 1, res.stdout
    assert "why=wrong_state state=NO_PR kind=back" in res.stdout
    assert "untagged_merge" not in res.stdout


def test_state_no_pr_has_no_untagged_key_once_the_merge_back_is_done(
    scratch: Scratch,
) -> None:
    tag_ready(scratch)
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "a fix after the merge")
    scratch.seed_merge("trunk", "prod")
    assert scratch.release("state", VERSION).lines[-1] == "CHECK state pass word=NO_PR"


def test_state_no_pr_keeps_the_untagged_key_while_the_release_tip_is_not_merged_back(
    scratch: Scratch,
) -> None:
    c, m = tag_ready(scratch)
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "a fix after the merge")
    scratch.seed_merge("trunk", "prod")
    scratch.seed_commit(
        "prod", {"extra.txt": "extra\n"}, "a commit past the release merge"
    )
    res = scratch.release("state", VERSION)
    assert f"CHECK state pass word=NO_PR untagged_merge={m[:8]} pr=5" in res.lines


def test_before_runs_its_gates_for_a_fix_forward_after_the_merge_back(
    scratch: Scratch,
) -> None:
    tag_ready(scratch)
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "the fix-forward")
    scratch.seed_merge("trunk", "prod")
    res = scratch.release("before", VERSION)
    assert "untagged_merge" not in res.stdout
    assert scratch.record_log.read_text() != ""  # the record check ran


def _open_release_pr(scratch: Scratch, c: str, m: str) -> None:
    """An open staging-to-release pull request beside the merged one; the merge-back's own open
    list (base trunk, head prod) stays empty, as it does on GitHub."""
    row = {
        "number": 6,
        "headRefOid": scratch.git(scratch.seed, "rev-parse", "candidate").strip(),
    }
    scratch.set_prs(open_prs=[row], merged_prs=[scratch.merged_pr(5, c, m)])
    scratch.state["answers"].insert(
        0, {"match": "--base trunk --head prod", "out": "[]"}
    )
    scratch.save_state()


def test_open_back_with_an_open_release_pull_request_and_an_untagged_merge_outstanding(
    scratch: Scratch,
) -> None:
    # PR 1406 review round 3 (Augment medium): an open staging-to-release pull request makes `state`
    # print PR_OPEN, which must not hide an untagged merge whose merge-back is still outstanding.
    c, m = tag_ready(scratch)
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "a fix after the merge")
    _open_release_pr(scratch, c, m)
    state = scratch.release("state", VERSION)
    assert state_word(state) == "PR_OPEN"
    # PR 1406 review round 4 (Codex P2): the PR_OPEN line names it too, so `before` can skip.
    line = next(x for x in state.lines if x.startswith("CHECK state pass word=PR_OPEN"))
    assert f"untagged_merge={m[:8]} untagged_pr=5" in line
    res = run_open(scratch, "back")
    assert res.code == 1, res.stdout
    assert f"CHECK open_merged_by_version pass pr=5 merge={m[:8]}" in res.stdout
    assert "NEXT open_pr" in res.lines


def test_before_skips_in_pr_open_when_state_names_an_untagged_merge(
    scratch: Scratch,
) -> None:
    # `before` would stop RECORD head_moved (the record check runs before the ancestor check).
    c, m = tag_ready(scratch)
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "a fix after the merge")
    _open_release_pr(scratch, c, m)
    res = scratch.release("before", VERSION)
    assert res.code == 0, res.stdout
    assert res.lines[-1] == f"CHECK before skip state=PR_OPEN untagged_merge={m[:8]}"
    assert scratch.record_log.read_text() == ""  # record.sh never called


def test_open_back_with_an_open_release_pull_request_and_the_merge_back_done(
    scratch: Scratch,
) -> None:
    c, m = tag_ready(scratch)
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "the fix-forward")
    scratch.seed_merge("trunk", "prod")
    _open_release_pr(scratch, c, m)
    state = scratch.release("state", VERSION)
    assert "untagged_merge" not in state.stdout and state_word(state) == "PR_OPEN"
    res = run_open(scratch, "back")
    assert "why=wrong_state state=PR_OPEN kind=back" in res.stdout
    assert "open_merged_by_version" not in res.stdout


def test_open_back_with_no_merged_release_pull_request_stays_wrong_state(
    scratch: Scratch,
) -> None:
    scratch.set_prs()
    res = run_open(scratch, "back")
    assert res.code == 1
    assert "why=wrong_state state=NO_PR kind=back" in res.stdout
    assert "open_merged_by_version" not in res.stdout


def test_open_back_with_a_stray_tag_and_moved_staging_stays_wrong_state(
    scratch: Scratch,
) -> None:
    # A tag of this name exists (a rehearsal on an ordinary commit): the by-version route is for
    # the untagged case only, so `state` word NO_PR with a tag present is never read as MERGED.
    c, m = tag_ready(scratch)
    scratch.seed_tag(f"v{VERSION}", c)
    scratch.seed_commit("candidate", {"late.txt": "late\n"}, "a fix after the merge")
    res = run_open(scratch, "back")
    assert "why=wrong_state state=NO_PR kind=back" in res.stdout
    assert "open_merged_by_version" not in res.stdout


def test_open_with_an_open_pull_request_reports_it_and_removes_its_checkout(
    scratch: Scratch,
) -> None:
    scratch.set_prs()
    run_open(scratch)
    folder = folder_of(scratch, "release")
    assert folder.is_dir() and str(folder) in worktree_heads(scratch)
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    scratch.set_prs(open_prs=[{"number": 5, "headRefOid": c}])
    res = run_open(scratch)
    assert res.code == 0
    assert res.lines[-1] == "CHECK open pass pr=5"
    assert not folder.exists() and str(folder) not in worktree_heads(scratch)
    assert any(call[:2] == ["worktree", "remove"] for call in scratch.git_calls())
    assert_open_only_wrote_its_own_checkout(scratch)


def test_open_back_with_an_open_pull_request_reports_it(scratch: Scratch) -> None:
    tagged_state(scratch)
    scratch.state["answers"] = [
        {
            "match": "--state open",
            "out": json.dumps([{"number": 9, "isCrossRepository": False}]),
        },
        {"match": "--state merged", "out": scratch.state["answers"][1]["out"]},
    ]
    scratch.save_state()
    res = run_open(scratch, "back")
    assert res.code == 0 and res.lines[-1] == "CHECK open pass pr=9"
    scratch.state["answers"][0]["out"] = json.dumps(
        [{"number": 9, "isCrossRepository": True}]
    )
    scratch.save_state()
    res = run_open(scratch, "back")
    assert res.lines[-1] != "CHECK open pass pr=9", res.stdout


@pytest.mark.parametrize(
    "kind,state",
    [
        ("release", "DONE"),
        ("release", "TAGGED"),
        ("release", "MERGED"),
        ("back", "NO_PR"),
        ("back", "PR_OPEN"),
    ],
)
def test_open_wrong_state(scratch: Scratch, kind: str, state: str) -> None:
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    m = scratch.seed_merge("prod", "candidate")
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
    if state == "PR_OPEN":
        scratch.set_prs(open_prs=[{"number": 5, "headRefOid": c}])
    if state in ("TAGGED", "DONE"):
        scratch.seed_tag(f"v{VERSION}", m)
    if state == "DONE":
        scratch.seed_merge("trunk", "prod")
    if state == "NO_PR":
        scratch.set_prs()
    res = run_open(scratch, kind)
    assert res.code == 1
    assert res.lines[-1] == f"CHECK open fail why=wrong_state state={state} kind={kind}"
    assert not folder_of(scratch, kind).exists()
    assert_open_only_wrote_its_own_checkout(scratch)


def test_open_without_the_frozen_head_flag_fails(scratch: Scratch) -> None:
    scratch.set_prs()
    scratch.write_pr_submit(
        scratch.home, "an older pr-submit with --head and --base only\n"
    )
    res = run_open(scratch)
    assert res.code == 1 and res.lines[-1] == "CHECK open fail why=frozen_head_missing"
    assert not folder_of(scratch, "release").exists()


def test_open_reads_the_frozen_head_flag_from_the_project_copy(
    scratch: Scratch,
) -> None:
    scratch.set_prs()
    (scratch.home / ".claude/commands/sc/pr-submit.md").unlink()
    assert run_open(scratch).lines[-1] == "CHECK open fail why=frozen_head_missing"
    scratch.write_pr_submit(scratch.work, "--frozen-head\n")
    assert run_open(scratch).lines[-3] == "NEXT open_pr"


def test_open_branch_checked_out_elsewhere(scratch: Scratch) -> None:
    scratch.set_prs()
    scratch.git(scratch.work, "checkout", "-q", "candidate")
    res = run_open(scratch)
    assert res.code == 1
    # The stop line names the checkout that holds the branch (here the main work tree).
    assert (
        res.lines[-1] == "CHECK open fail why=branch_checked_out_elsewhere "
        f"head=candidate folder={scratch.work.resolve()}"
    )
    assert not folder_of(scratch, "release").exists()


def leftover_back_checkout(
    scratch: Scratch, version: str = "1.2.2", name: str | None = None, parent=None
) -> Path:
    """A checkout of the release branch that an earlier run left behind (worktree add)."""
    scratch.fetch_work()
    base = (parent or scratch.tmp).resolve()
    folder = base / (name or f"ironclaude-release-back-{version}")
    folder.parent.mkdir(parents=True, exist_ok=True)
    scratch.git(scratch.work, "worktree", "add", "-q", str(folder), "prod")
    return folder


def test_open_back_removes_an_older_releases_own_clean_checkout_that_holds_the_branch(
    scratch: Scratch,
) -> None:
    # Issue 1431: the folder name carries the version, so a finished release's checkout was
    # never found by the next release and `open` stopped on the held branch.
    tagged_state(scratch)
    old = leftover_back_checkout(scratch)
    res = run_open(scratch, "back")
    assert res.code == 1, res.stdout
    assert "NEXT open_pr" in res.lines
    assert not old.exists() and str(old) not in worktree_heads(scratch)
    assert folder_of(scratch, "back").is_dir()
    assert any(call[:2] == ["worktree", "remove"] for call in scratch.git_calls())
    assert_open_only_wrote_its_own_checkout(scratch)


def test_open_back_keeps_and_names_an_older_dirty_checkout(scratch: Scratch) -> None:
    tagged_state(scratch)
    old = leftover_back_checkout(scratch)
    (old / "scratch-note.txt").write_text("uncommitted\n", encoding="utf-8")
    res = run_open(scratch, "back")
    assert res.code == 1
    assert res.lines[-1] == f"CHECK open fail why=checkout_failed folder={old}"
    assert (old / "scratch-note.txt").exists()  # never removed with --force
    assert_open_only_wrote_its_own_checkout(scratch)


def test_open_back_names_a_holder_that_is_not_its_own_and_removes_nothing(
    scratch: Scratch,
) -> None:
    tagged_state(scratch)
    foreign = leftover_back_checkout(scratch, name="held-by-someone-else")
    res = run_open(scratch, "back")
    assert res.code == 1
    assert res.lines[-1] == (
        f"CHECK open fail why=branch_checked_out_elsewhere head=prod folder={foreign}"
    )
    assert foreign.is_dir()
    assert not any(call[:2] == ["worktree", "remove"] for call in scratch.git_calls())
    assert_open_only_wrote_its_own_checkout(scratch)


def test_open_back_treats_a_prefixed_folder_outside_the_temp_root_as_not_its_own(
    scratch: Scratch,
) -> None:
    # The parent folder is half of the ownership rule: the prefix alone is not enough.
    tagged_state(scratch)
    elsewhere = leftover_back_checkout(
        scratch,
        parent=scratch.tmp / "other-place",
        name="ironclaude-release-back-1.2.2",
    )
    res = run_open(scratch, "back")
    assert res.code == 1
    assert res.lines[-1] == (
        f"CHECK open fail why=branch_checked_out_elsewhere head=prod folder={elsewhere}"
    )
    assert elsewhere.is_dir()
    assert not any(call[:2] == ["worktree", "remove"] for call in scratch.git_calls())
    assert_open_only_wrote_its_own_checkout(scratch)


def test_open_back_stops_while_the_caller_stands_in_the_older_checkout(
    scratch: Scratch,
) -> None:
    tagged_state(scratch)
    old = leftover_back_checkout(scratch)
    res = run_open(scratch, "back", cwd=old)
    assert res.code == 1
    assert res.lines[-1].startswith(f"CHECK open fail why=inside_checkout folder={old}")
    assert old.is_dir()
    assert not any(call[:2] == ["worktree", "remove"] for call in scratch.git_calls())
    assert_open_only_wrote_its_own_checkout(scratch)


def test_open_back_skip_removes_this_versions_own_leftover_checkout(
    scratch: Scratch,
) -> None:
    tag_ready(scratch)
    scratch.seed_merge("trunk", "prod")  # the merge-back is already done
    old = leftover_back_checkout(scratch, version=VERSION)
    assert old == folder_of(scratch, "back")
    res = run_open(scratch, "back")
    assert res.code == 0, res.stdout
    assert res.lines[-1] == "CHECK open skip why=merge_back_done"
    assert not old.exists() and str(old) not in worktree_heads(scratch)
    assert_open_only_wrote_its_own_checkout(scratch)


def test_open_checkout_failed_on_a_dirty_leftover(scratch: Scratch) -> None:
    scratch.set_prs()
    run_open(scratch)
    folder = folder_of(scratch, "release")
    (folder / "scratch-note.txt").write_text("uncommitted\n", encoding="utf-8")
    res = run_open(scratch)
    assert res.code == 1
    assert res.lines[-1] == f"CHECK open fail why=checkout_failed folder={folder}"
    assert (folder / "scratch-note.txt").exists()  # never removed with --force
    assert_open_only_wrote_its_own_checkout(scratch)


def test_open_replaces_a_leftover_checkout_that_is_behind_origin(
    scratch: Scratch,
) -> None:
    scratch.set_prs()
    run_open(scratch)
    folder = folder_of(scratch, "release")
    old = scratch.git(folder, "rev-parse", "HEAD").strip()
    new = scratch.seed_commit("candidate", {"late.txt": "late\n"}, "staging moved")
    res = run_open(scratch)
    assert res.code == 1 and "NEXT open_pr" in res.lines
    assert scratch.git(folder, "rev-parse", "HEAD").strip() == new != old
    assert any(call[:2] == ["worktree", "remove"] for call in scratch.git_calls())
    assert any(call[:2] == ["worktree", "add"] for call in scratch.git_calls())


def test_open_reuses_a_clean_current_leftover_checkout(scratch: Scratch) -> None:
    scratch.set_prs()
    run_open(scratch)
    res = run_open(scratch)
    assert res.code == 1 and "NEXT open_pr" in res.lines
    assert not any(
        call[:2] in (["worktree", "remove"], ["worktree", "add"])
        for call in scratch.git_calls()
    )


def test_open_needs_a_kind(scratch: Scratch) -> None:
    res = scratch.release("open", VERSION)
    assert res.code == 2 and res.lines[0] == "CHECK origin pass"
    assert res.lines[-1].startswith("Usage: release.sh")


# -- merge ---------------------------------------------------------------------------

PIN = ["pr", "merge", "5", "--repo", FORK, "--merge", "--match-head-commit"]


def poll_line(head: str, state: str = "clean", checks: list | None = None) -> str:
    rows = [{"name": "test", "state": "pass"}] if checks is None else checks
    return json.dumps({"pr": 5, "head_sha": head, "state": state, "checks": rows})


def pr_row(head: str, **kw: object) -> dict:
    row = {
        "number": 5,
        "headRefOid": head,
        "isDraft": False,
        "isCrossRepository": False,
        "reviewDecision": "APPROVED",
    }
    row.update(kw)
    return row


def merge_ready(
    scratch: Scratch,
    how: str = "merge",
    merge_code: int = 0,
    rows: list | None = None,
    files: dict[str, str | None] | None = None,
    tags: tuple[str, ...] = ("v1.2.2",),
    **kw: object,
) -> str:
    """An approved release pull request; the fake `gh pr merge` makes the merge on the remote."""
    scratch.tag_base(*tags)
    c = scratch.seed_commit(
        "candidate", {"feature.txt": "feature\n", **(files or {})}, "feature"
    )
    seed = scratch.seed
    git = f'"$REAL_GIT" -C {seed}'
    if how == "squash":
        make = f"{git} merge -q --squash origin/candidate && {git} commit -q -m squash"
    else:
        make = f"{git} merge -q --no-ff -m merge origin/candidate"
    merge_cmd = f"{git} fetch -q origin && {git} checkout -q -B prod origin/prod && {make} && {git} push -q origin prod"
    view = f"""printf '{{"mergeCommit":{{"oid":"%s"}}}}' "$({git} rev-parse HEAD)" """
    scratch.state["answers"] = [
        {
            "match": "--state open",
            "out": json.dumps(rows if rows is not None else [pr_row(c, **kw)]),
        },
        {"match": "--state merged", "out": "[]"},
        {"match": "pr merge", "exec": merge_cmd, "out": "", "code": merge_code},
        {"match": "pr view", "exec": view, "capture": True},
    ]
    scratch.save_state()
    return c


def run_merge(
    scratch: Scratch,
    c: str,
    *args: str,
    poll: str | None = None,
    record: str | None = None,
    poll_exit: str = "",
) -> Result:
    for path in (scratch.git_log, scratch.calls_path, scratch.record_log):
        path.write_text("", encoding="utf-8")
    env = scratch.env(
        FAKE_RECORD_OUT=record if record is not None else record_line(c),
        FAKE_POLL_OUT=poll if poll is not None else poll_line(c),
        FAKE_POLL_EXIT=poll_exit,
    )
    return scratch.release("merge", VERSION, *args, env=env)


def merge_calls(scratch: Scratch) -> list[list[str]]:
    return [call for call in scratch.gh_calls() if call[:2] == ["pr", "merge"]]


def test_merge_runs_the_one_pinned_command_in_order(scratch: Scratch) -> None:
    c = merge_ready(scratch)
    res = run_merge(scratch, c)
    assert res.code == 0, res.stdout
    assert [x.split(" ")[1] for x in check_lines(res)] == [
        "origin", "state", "record", "ancestor", "prep", "review", "checks", "merge", "shape",
    ]  # fmt: skip
    assert merge_calls(scratch) == [[*PIN, c]]
    assert res.lines[-1].startswith("CHECK shape pass merge=")
    poll_log = Path(scratch.env()["FAKE_POLL_LOG"]).read_text()
    assert f"--pr 5 --repo {FORK}" in poll_log


@pytest.mark.parametrize(
    "why,poll,poll_exit,drop",
    [
        ("missing_script", None, "", True),
        ("poll_failed", None, "3", False),
        ("poll_failed", "not json", "", False),
        ("none_listed", "EMPTY", "", False),
        ("pending", "polling", "", False),
        ("failed", "findings", "", False),
        ("head_differs", "OTHER", "", False),
    ],
)
def test_merge_checks_tokens_stop_with_no_merge_call(
    scratch: Scratch, why: str, poll: str | None, poll_exit: str, drop: bool
) -> None:
    c = merge_ready(scratch)
    if drop:
        (scratch.home / INSTALLED_POLL).unlink()
    line = {
        "EMPTY": poll_line(c, checks=[]),
        "polling": poll_line(c, "polling"),
        "findings": poll_line(c, "findings"),
        "OTHER": poll_line("9" * 40),
    }.get(poll or "", poll)
    res = run_merge(scratch, c, poll=line, poll_exit=poll_exit)
    assert res.code == 1
    assert res.lines[-1].startswith(f"CHECK checks stop code=CHECKS why={why}"), (
        res.stdout
    )
    assert merge_calls(scratch) == []


@pytest.mark.parametrize(
    "decision,why",
    [
        ("REVIEW_REQUIRED", "REVIEW_REQUIRED"),
        (None, "none"),
        ("CHANGES_REQUESTED", "CHANGES_REQUESTED"),
    ],
)
def test_merge_not_approved_stops_review(
    scratch: Scratch, decision: str | None, why: str
) -> None:
    c = merge_ready(scratch, reviewDecision=decision)
    res = run_merge(scratch, c)
    assert res.code == 1
    stop = res.lines[-1]
    assert stop.startswith(f"CHECK review stop code=REVIEW why={why} pr=5 head={c[:8]}")
    assert merge_calls(scratch) == []


@pytest.mark.parametrize(
    "case", ["two_prs", "draft", "cross_repo", "no_pr", "head_not_record"]
)
def test_merge_pr_select_stops(scratch: Scratch, case: str) -> None:
    c = merge_ready(scratch)
    rows = None
    if case == "two_prs":
        rows = [pr_row(c), pr_row(c, number=6)]
    elif case == "draft":
        rows = [pr_row(c, isDraft=True)]
    elif case == "cross_repo":
        rows = [pr_row(c, isCrossRepository=True)]
    elif case == "no_pr":
        rows = []
    if rows is not None:
        scratch.state["answers"][0]["out"] = json.dumps(rows)
        scratch.save_state()
    record = record_line("e" * 40) if case == "head_not_record" else None
    res = run_merge(scratch, c, record=record)
    assert res.code == 1
    assert res.lines[-1].startswith("CHECK select stop code=PR_SELECT"), res.stdout
    if case == "head_not_record":
        assert "why=head_not_record_commit" in res.lines[-1]
    assert merge_calls(scratch) == []


def test_merge_refuses_a_pull_request_of_another_repository_by_name(
    scratch: Scratch,
) -> None:
    # `state` does not count forks, so this refusal is reached only when the list the
    # merge step reads differs from the one `state` read.
    c = merge_ready(scratch)
    scratch.state["answers"].insert(
        0,
        {
            "match": "isDraft,isCrossRepository",
            "out": json.dumps([pr_row(c, isCrossRepository=True)]),
        },
    )
    scratch.save_state()
    res = run_merge(scratch, c)
    assert res.lines[-1] == "CHECK select stop code=PR_SELECT why=other_repository pr=5"
    assert merge_calls(scratch) == []


def test_merge_with_only_a_forked_pull_request_finds_none_open(
    scratch: Scratch,
) -> None:
    c = merge_ready(scratch)
    scratch.state["answers"][0]["out"] = json.dumps([pr_row(c, isCrossRepository=True)])
    scratch.save_state()
    res = run_merge(scratch, c)
    assert "why=no_open_pr" in res.lines[-1], res.stdout
    assert merge_calls(scratch) == []


def test_merge_record_stops_with_no_merge_call(scratch: Scratch) -> None:
    c = merge_ready(scratch)
    res = run_merge(scratch, c, record="RECORD refuse why=not_go")
    assert res.lines[-1].startswith("CHECK record stop code=RECORD why=not_go")
    assert merge_calls(scratch) == []


def test_merge_stops_when_the_release_branch_gained_a_commit(scratch: Scratch) -> None:
    c = merge_ready(scratch)
    scratch.seed_commit("prod", None, "release moved")
    res = run_merge(scratch, c)
    assert res.lines[-1].startswith("CHECK ancestor stop code=NOT_ANCESTOR")
    assert merge_calls(scratch) == []


def test_merge_a_squash_made_by_the_merge_call_stops_on_the_shape(
    scratch: Scratch,
) -> None:
    c = merge_ready(scratch, how="squash")
    res = run_merge(scratch, c)
    assert res.code == 1
    assert res.lines[-1].startswith(
        "CHECK shape stop code=MERGE_SHAPE why=not_two_parents"
    )
    assert len(merge_calls(scratch)) == 1


def test_merge_a_refused_merge_is_not_retried(scratch: Scratch) -> None:
    c = merge_ready(scratch, merge_code=1)
    res = run_merge(scratch, c)
    assert res.code == 1 and res.lines[-1] == "CHECK merge fail why=merge_refused pr=5"
    assert len(merge_calls(scratch)) == 1


def test_merge_rerun_after_the_merge_is_already_final_with_no_second_merge(
    scratch: Scratch,
) -> None:
    c = merge_ready(scratch)
    assert run_merge(scratch, c).code == 0
    m = scratch.git(scratch.seed, "rev-parse", "HEAD").strip()
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
    res = run_merge(scratch, c)
    assert res.code == 0 and res.lines[-1] == "CHECK already_final pass"
    assert merge_calls(scratch) == []
    # After the tag (TAGGED) and after the merge-back (DONE) the same answer, with the shape run
    # on the tag's commit.
    scratch.seed_tag(f"v{VERSION}", m)
    for word in ("TAGGED", "DONE"):
        if word == "DONE":
            scratch.seed_merge("trunk", "prod")
        res = run_merge(scratch, c)
        assert f"word={word}" in res.stdout
        assert res.code == 0 and res.lines[-2].startswith("CHECK shape pass merge=")
        assert res.lines[-1] == "CHECK already_final pass"
        assert merge_calls(scratch) == []


def test_merge_pinned_command_is_the_only_merge_form_in_the_script() -> None:
    lines = [
        x.strip()
        for x in RELEASE_SH.read_text(encoding="utf-8").splitlines()
        if "pr merge" in x and not x.strip().startswith("#")
    ]
    assert lines == [
        'gh pr merge "$1" --repo IronbellyOrg/IronClaude --merge --match-head-commit "$2" >/dev/null 2>&1 ||'
    ]


# -- tag -----------------------------------------------------------------------------

TITLE = "Fixture release"


def tag_ready(
    scratch: Scratch,
    how: str = "merge",
    files: dict[str, str | None] | None = None,
    tags: tuple[str, ...] = ("v1.2.2",),
) -> tuple[str, str]:
    """A release pull request merged on the remote by someone else; returns (head, merge)."""
    scratch.tag_base(*tags)
    c = scratch.seed_commit(
        "candidate", {"feature.txt": "feature\n", **(files or {})}, "feature"
    )
    m = scratch.seed_merge("prod", "candidate", how)
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
    return c, m


def run_tag(
    scratch: Scratch,
    c: str,
    *,
    record: str | None = None,
    poll: str | None = None,
    poll_exit: str = "",
    extra_env: dict[str, str] | None = None,
) -> Result:
    for path in (scratch.git_log, scratch.calls_path, scratch.record_log):
        path.write_text("", encoding="utf-8")
    env = scratch.env(
        FAKE_RECORD_OUT=record if record is not None else record_line(c),
        FAKE_POLL_OUT=poll if poll is not None else poll_line(c),
        FAKE_POLL_EXIT=poll_exit,
        **(extra_env or {}),
    )
    return scratch.release("tag", VERSION, env=env)


def git_verbs(scratch: Scratch) -> list[str]:
    return [call[0] for call in scratch.git_calls() if call]


def remote_peel(scratch: Scratch) -> str:
    out = scratch.git(scratch.seed, "ls-remote", "origin", f"refs/tags/v{VERSION}^{{}}")
    return out.split()[0] if out.strip() else ""


def test_tag_creates_compares_pushes_and_proves_in_that_order(scratch: Scratch) -> None:
    c, m = tag_ready(scratch)
    res = run_tag(scratch, c)
    assert res.code == 0, res.stdout
    assert res.lines[-1] == (
        f"CHECK tag pass name=v{VERSION} kind=annotated merge={m[:8]} peel={m[:8]} parent=7"
    )
    names = [x.split(" ")[1] for x in check_lines(res)]
    # `state` (MERGED) runs the shape once, `tag` runs it again on the merge commit it found.
    assert names == [
        "origin",
        "state",
        "shape",
        "record",
        "shape",
        "prep",
        "checks",
        "tag",
    ]
    assert "CHECK state pass word=MERGED" in res.stdout
    calls = scratch.git_calls()
    order = [
        next(i for i, x in enumerate(calls) if x[:2] == ["tag", "-a"]),
        next(i for i, x in enumerate(calls) if x[:2] == ["rev-parse", f"v{VERSION}^{{commit}}"]),
        next(i for i, x in enumerate(calls) if x[:3] == ["push", "origin", f"v{VERSION}"]),
        next(i for i, x in enumerate(calls) if x[:3] == ["ls-remote", "origin", f"refs/tags/v{VERSION}^{{}}"]),
        next(i for i, x in enumerate(calls) if x[:3] == ["cat-file", "-t", f"v{VERSION}"]),
    ]  # fmt: skip
    assert order == sorted(order)
    assert remote_peel(scratch) == m
    assert scratch.git(scratch.origin, "cat-file", "-t", f"v{VERSION}").strip() == "tag"
    message = scratch.git(scratch.work, "tag", "-n1", f"v{VERSION}")
    assert f"Release v{VERSION} - {TITLE} (parent issue #7)" in message
    assert scratch.git(scratch.work, "rev-parse", f"v{VERSION}^{{commit}}").strip() == m
    # Nothing but the one tag was pushed, and nothing was deleted, moved or forced.
    pushes = [call for call in scratch.git_calls() if call[:1] == ["push"]]
    assert pushes == [["push", "origin", f"v{VERSION}"]]
    assert not any(
        call[:2] in (["tag", "-d"], ["tag", "-f"]) for call in scratch.git_calls()
    )
    writes = [c for c in scratch.git_calls() if c[:1] in (["tag"], ["push"])]
    assert not any(
        x in call for call in writes for x in ("--force", "--delete", "-f", "-d")
    )


# `merge` and `tag` (in MERGED) read the prep checks too, but never the tag-absent leg.
def test_merge_prep_stops_before_the_merge_and_skips_the_tag_leg(
    scratch: Scratch,
) -> None:
    c = merge_ready(scratch)
    scratch.extra_env["FAKE_PREP_LINE"] = PREP_FAILED
    res = run_merge(scratch, c)
    assert_prep_stop(res, "notes")
    assert merge_calls(scratch) == []
    names = [x.split(" ")[1] for x in check_lines(res)]
    assert names[-2:] == ["ancestor", "prep"]
    assert "--skip-tag" in scratch.uv_log.read_text(encoding="utf-8")


def test_tag_prep_stops_before_any_tag_is_made(scratch: Scratch) -> None:
    c, _ = tag_ready(scratch)
    scratch.extra_env["FAKE_PREP_LINE"] = PREP_FAILED
    res = run_tag(scratch, c)
    assert_prep_stop(res, "notes")
    verbs = git_verbs(scratch)
    assert "tag" not in verbs and "push" not in verbs
    assert "--skip-tag" in scratch.uv_log.read_text(encoding="utf-8")


def test_tag_in_tagged_and_in_done_reads_no_prep(scratch: Scratch) -> None:
    c, m = tag_ready(scratch)
    assert run_tag(scratch, c).code == 0
    tagged = run_tag(
        scratch, c
    )  # the tag is on the remote and not in development: TAGGED
    assert tagged.code == 0, tagged.stdout
    assert "CHECK state pass word=TAGGED" in tagged.stdout
    assert not any(x.startswith("CHECK prep") for x in tagged.lines)
    assert not any("--tags" in call for call in scratch.git_calls())
    assert not any(
        call[:1] == ["show"] and "CHANGELOG.md" in " ".join(call)
        for call in scratch.git_calls()
    )
    scratch.seed_merge("trunk", "prod")
    done = run_tag(scratch, c)  # the tag is in development: DONE
    assert done.code == 0, done.stdout
    assert "CHECK state pass word=DONE" in done.stdout
    assert not any(x.startswith("CHECK prep") for x in done.lines)
    assert not any("--tags" in call for call in scratch.git_calls())


def test_tag_a_squash_stops_on_the_shape_with_no_tag_call(scratch: Scratch) -> None:
    c, _ = tag_ready(scratch, "squash")
    res = run_tag(scratch, c)
    assert res.code == 1
    assert "CHECK shape stop code=MERGE_SHAPE why=not_two_parents" in res.lines[-1]
    assert "tag" not in git_verbs(scratch) and "push" not in git_verbs(scratch)


def test_tag_a_rebase_stops_on_the_shape_with_no_tag_call(scratch: Scratch) -> None:
    c, _ = tag_ready(scratch, "rebase")
    res = run_tag(scratch, c)
    assert res.lines[-1].startswith("CHECK shape stop code=MERGE_SHAPE")
    assert "tag" not in git_verbs(scratch)


def test_tag_another_head_stops_on_the_record(scratch: Scratch) -> None:
    c, _ = tag_ready(scratch)
    # The real record.sh refuses a head it was not made for ...
    res = run_tag(scratch, c, record="RECORD refuse why=head_moved")
    assert res.lines[-1].startswith("CHECK record stop code=RECORD why=head_moved")
    # ... and a record for another commit is refused here.
    other = c[:8] + "0" * 32
    res = run_tag(scratch, c, record=record_line(other))
    assert res.lines[-1].startswith("CHECK record stop code=RECORD why=head_moved")
    assert "tag" not in git_verbs(scratch)
    assert remote_peel(scratch) == ""


@pytest.mark.parametrize(
    "why,poll,exit_code",
    [
        ("failed", "findings", ""),
        ("none_listed", "EMPTY", ""),
        ("pending", "polling", ""),
        ("head_differs", "OTHER", ""),
        ("poll_failed", None, "3"),
    ],
)
def test_tag_red_or_empty_checks_stop_with_no_tag_call(
    scratch: Scratch, why: str, poll: str | None, exit_code: str
) -> None:
    c, _ = tag_ready(scratch)
    line = {
        "findings": poll_line(c, "findings"),
        "EMPTY": poll_line(c, checks=[]),
        "polling": poll_line(c, "polling"),
        "OTHER": poll_line("9" * 40),
    }.get(poll or "", poll)
    res = run_tag(scratch, c, poll=line, poll_exit=exit_code)
    assert res.lines[-1].startswith(f"CHECK checks stop code=CHECKS why={why}"), (
        res.stdout
    )
    assert "tag" not in git_verbs(scratch) and "push" not in git_verbs(scratch)


def test_tag_a_tag_already_on_the_remote_still_needs_the_record_and_checks(
    scratch: Scratch,
) -> None:
    # A tag made by hand must not print already_final while the record or CI is bad (FINAL F1).
    c, m = tag_ready(scratch)
    scratch.seed_tag(f"v{VERSION}", m)
    res = run_tag(scratch, c, record="RECORD refuse why=head_moved")
    assert res.lines[-1].startswith("CHECK record stop code=RECORD why=head_moved")
    assert "already_final" not in res.stdout
    res = run_tag(scratch, c, poll=poll_line(c, "findings"))
    assert res.lines[-1].startswith("CHECK checks stop code=CHECKS why=failed")
    assert "already_final" not in res.stdout
    res = run_tag(scratch, c)
    assert res.code == 0
    # The hand-made tag message has no parent text and staging has not moved: the record's parent.
    assert res.lines[-1] == (
        f"CHECK already_final pass tag=v{VERSION} merge={m[:8]} parent=7"
    )


def test_tag_stops_with_pr_select_when_no_merged_pull_request_fits(
    scratch: Scratch,
) -> None:
    scratch.tag_base("v1.2.2")
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    scratch.set_prs()
    res = run_tag(scratch, c)
    assert (
        res.lines[-1] == "CHECK select stop code=PR_SELECT why=no_merged_pr state=NO_PR"
    )
    assert "tag" not in git_verbs(scratch)


def test_tag_a_record_for_an_older_head_stops_and_the_current_head_tags(
    scratch: Scratch,
) -> None:
    scratch.tag_base("v1.2.2")
    old = scratch.seed_commit("candidate", {"feature.txt": "one\n"}, "first candidate")
    m_old = scratch.seed_merge(
        "prod", "candidate"
    )  # an older untagged merge, same version
    scratch.seed_merge(
        "candidate", "prod"
    )  # the fix forward starts from the released commit
    new = scratch.seed_commit("candidate", {"feature.txt": "two\n"}, "fix forward")
    m_new = scratch.seed_merge("prod", "candidate")
    scratch.set_prs(
        merged_prs=[
            scratch.merged_pr(3, old, m_old, 1),
            scratch.merged_pr(5, new, m_new, 2),
        ]
    )
    res = run_tag(scratch, new, record=record_line(old))
    assert res.lines[-1].startswith("CHECK record stop code=RECORD why=head_moved")
    assert "tag" not in git_verbs(scratch)
    res = run_tag(scratch, new)
    assert res.code == 0, res.stdout
    assert remote_peel(scratch) == m_new


def test_tag_the_two_ways_of_finding_the_merge_must_agree(scratch: Scratch) -> None:
    scratch.tag_base("v1.2.2")
    old = scratch.seed_commit("candidate", {"feature.txt": "one\n"}, "first candidate")
    m_old = scratch.seed_merge("prod", "candidate")
    new = scratch.seed_commit("candidate", {"feature.txt": "two\n"}, "fix forward")
    scratch.seed_merge("prod", "candidate")
    # The pull request names the older merge commit, the walk finds the newer one.
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, new, m_old)])
    res = run_tag(scratch, new)
    assert res.lines[-1].startswith(
        "CHECK shape stop code=MERGE_SHAPE why=merge_commits_disagree"
    )
    assert "tag" not in git_verbs(scratch)
    assert old  # the older head is only there to make m_old a real two-parent merge


def test_tag_resumes_from_a_local_tag_that_was_not_pushed(scratch: Scratch) -> None:
    c, m = tag_ready(scratch)
    scratch.git(scratch.work, "fetch", "-q", "origin")
    scratch.git(
        scratch.work, "tag", "-a", f"v{VERSION}", m, "-m", "made before the crash"
    )
    res = run_tag(scratch, c)
    assert res.code == 0, res.stdout
    assert not any(
        call[:2] == ["tag", "-a"] for call in scratch.git_calls()
    )  # no second tag
    assert ["push", "origin", f"v{VERSION}"] in scratch.git_calls()
    assert remote_peel(scratch) == m


def test_tag_a_plain_local_tag_on_the_merge_is_refused_before_the_push(
    scratch: Scratch,
) -> None:
    c, m = tag_ready(scratch)
    scratch.git(scratch.work, "fetch", "-q", "origin")
    scratch.git(scratch.work, "tag", f"v{VERSION}", m)  # not annotated
    res = run_tag(scratch, c)
    assert res.code == 1
    assert "why=local_tag_not_annotated" in res.lines[-1]
    assert "push" not in git_verbs(scratch) and remote_peel(scratch) == ""


def test_tag_a_one_parent_tag_commit_the_trunk_holds_is_never_done(
    scratch: Scratch,
) -> None:
    c, _ = tag_ready(scratch)
    scratch.seed_tag(
        f"v{VERSION}", scratch.base_sha, annotated=False
    )  # in the trunk already
    res = run_tag(scratch, c)
    assert "word=NO_PR stray_tag" in res.stdout and "word=DONE" not in res.stdout
    assert res.code == 1
    assert res.lines[-1].startswith("CHECK select stop code=PR_SELECT why=no_merged_pr")
    assert "tag" not in git_verbs(scratch) and "push" not in git_verbs(scratch)


def test_tag_a_local_tag_with_another_peel_stops_and_deletes_nothing(
    scratch: Scratch,
) -> None:
    c, m = tag_ready(scratch)
    scratch.git(scratch.work, "fetch", "-q", "origin")
    scratch.git(
        scratch.work, "tag", f"v{VERSION}", c
    )  # points at the head, not the merge
    res = run_tag(scratch, c)
    assert res.code == 1
    assert res.lines[-1].startswith(
        "CHECK shape stop code=MERGE_SHAPE why=local_tag_elsewhere"
    )
    assert "never deletes or moves a tag" in res.lines[-1]
    assert git_verbs(scratch).count("tag") == 0 and "push" not in git_verbs(scratch)
    assert scratch.git(scratch.work, "rev-parse", f"v{VERSION}^{{commit}}").strip() == c
    assert remote_peel(scratch) == ""


def test_tag_a_rerun_after_the_tag_is_pushed_is_already_final(scratch: Scratch) -> None:
    c, m = tag_ready(scratch)
    assert run_tag(scratch, c).code == 0
    res = run_tag(scratch, c)  # TAGGED: the tag is on the remote, the merge-back is not
    assert res.code == 0
    assert res.lines[-1] == (
        f"CHECK already_final pass tag=v{VERSION} merge={m[:8]} parent=7"
    )
    assert "tag" not in git_verbs(scratch) and "push" not in git_verbs(scratch)
    scratch.seed_merge("trunk", "prod")  # DONE
    res = run_tag(scratch, c)
    assert res.code == 0 and res.lines[-1] == "CHECK already_final pass"
    assert "tag" not in git_verbs(scratch) and "push" not in git_verbs(scratch)


def move_staging(scratch: Scratch) -> str:
    return scratch.seed_commit(
        "candidate", {"later.txt": "later\n"}, "staging moved on"
    )


def test_tag_a_tagged_run_resumes_when_staging_moved(scratch: Scratch) -> None:
    # Review B3: after the tag is pushed, staging moved on; the rerun must still reach the end.
    c, m = tag_ready(scratch)
    assert run_tag(scratch, c).code == 0
    scratch.git(
        scratch.work, "tag", "-d", f"v{VERSION}"
    )  # the first run made it locally
    move_staging(scratch)
    state = scratch.release("state", VERSION)
    assert state.lines[-1] == f"CHECK state pass word=TAGGED tag_commit={m[:8]}"
    res = run_tag(scratch, c)
    assert res.code == 0, res.stdout
    assert (
        "CHECK tagged_resume pass staging_moved=yes record=not_rechecked" in res.lines
    )
    assert res.lines[-1] == (
        f"CHECK already_final pass tag=v{VERSION} merge={m[:8]} parent=7"
    )
    assert scratch.record_log.read_text() == ""  # record.sh never called
    assert not any(call[:2] == ["tag", "-a"] for call in scratch.git_calls())
    assert "push" not in git_verbs(scratch)
    assert scratch.git(scratch.work, "tag", "-l").strip() == ""
    assert remote_peel(scratch) == m


def test_tag_a_tagged_resume_reads_the_parent_from_the_end_of_the_tag_message(
    scratch: Scratch,
) -> None:
    notes = f'---\ntitle: "Release v{VERSION} - Fixture (parent issue #9)"\n---\n'
    # free text title that holds the same phrase
    c, m = tag_ready(scratch, files={f"docs/releases/v{VERSION}.md": notes})
    assert run_tag(scratch, c).code == 0
    scratch.git(scratch.work, "tag", "-d", f"v{VERSION}")
    # The stub record says parent=1 and the message says 7: the message wins.
    res = run_tag(scratch, c, record=record_line(c, parent=1))
    assert res.code == 0, res.stdout
    assert res.lines[-1] == (
        f"CHECK already_final pass tag=v{VERSION} merge={m[:8]} parent=7"
    )
    move_staging(scratch)
    res = run_tag(scratch, c)
    assert res.lines[-1].endswith("parent=7"), res.stdout
    assert scratch.record_log.read_text() == ""


def test_tag_a_tagged_resume_with_no_parent_text_needs_the_record(
    scratch: Scratch,
) -> None:
    c, m = tag_ready(scratch)
    scratch.seed_tag(
        f"v{VERSION}", m
    )  # a hand-made tag whose message has no parent text
    res = run_tag(scratch, c, record=record_line(c, parent=4))
    assert res.lines[-1].endswith("merge=" + m[:8] + " parent=4"), res.stdout
    move_staging(scratch)
    res = run_tag(scratch, c)
    assert res.code == 1
    assert res.lines[-1] == "CHECK tag fail why=tag_message_unreadable", res.stdout
    assert "already_final" not in res.stdout


def test_tag_a_tagged_resume_does_not_need_the_staging_branch(scratch: Scratch) -> None:
    c, m = tag_ready(scratch)
    assert run_tag(scratch, c).code == 0
    scratch.git(scratch.seed, "push", "-q", "origin", ":refs/heads/candidate")
    res = run_tag(scratch, c)
    assert res.code == 0, res.stdout
    assert "staging_missing" not in res.stdout
    assert "CHECK tagged_resume pass staging_moved=yes" in res.stdout
    assert res.lines[-1].startswith(f"CHECK already_final pass tag=v{VERSION}")


def test_tag_a_tagged_resume_still_needs_green_checks(
    scratch: Scratch,
) -> None:
    c, m = tag_ready(scratch)
    assert run_tag(scratch, c).code == 0
    move_staging(scratch)
    res = run_tag(scratch, c, poll=poll_line(c, "findings"))
    assert res.lines[-1].startswith("CHECK checks stop code=CHECKS why=failed")
    assert "already_final" not in res.stdout
    assert scratch.record_log.read_text() == ""


def test_tag_a_lightweight_remote_tag_is_refused_before_already_final(
    scratch: Scratch,
) -> None:
    c, m = tag_ready(scratch)
    scratch.seed_tag(f"v{VERSION}", m, annotated=False)
    res = run_tag(scratch, c)
    assert res.code == 1
    assert res.lines[-1].startswith(
        "CHECK shape stop code=MERGE_SHAPE why=remote_tag_not_annotated"
    )
    assert "already_final" not in res.stdout and "word=" not in res.stdout
    assert "tag" not in git_verbs(scratch) and "push" not in git_verbs(scratch)


def test_tag_a_tag_that_appears_between_the_reads_is_a_failed_read(
    scratch: Scratch,
) -> None:
    # SOURCE_TAGS already lists the new tag, so the prep read that follows the appearance passes.
    listed = SOURCE_TAGS_FILE.format(f'"v1.2.2", "v{VERSION}"')
    c, m = tag_ready(
        scratch, files={"src/superclaude/cli/install_retired_data.py": listed}
    )
    seed = scratch.seed
    git = f'"$REAL_GIT" -C {seed}'
    make = f"{git} tag -a v{VERSION} {m} -m made-meanwhile && {git} push -q origin v{VERSION}"
    merged = json.dumps([scratch.merged_pr(5, c, m)])
    scratch.state["answers"] = [
        {"match": "--state open", "out": "[]"},
        {
            "match": "--state merged",
            "exec": f"{make} >/dev/null 2>&1; printf '%s' '{merged}'",
            "capture": True,
        },
    ]
    scratch.save_state()
    res = run_tag(scratch, c)
    assert res.code == 1, res.stdout
    assert "CHECK state pass word=MERGED" in res.stdout
    assert res.lines[-1] == "CHECK tag fail why=tag_appeared"
    assert not any(call[:2] == ["tag", "-a"] for call in scratch.git_calls())
    assert "push" not in git_verbs(scratch)


def test_tag_a_remote_tag_on_a_side_merge_stops_on_the_shape(
    scratch: Scratch,
) -> None:
    c, m = tag_ready(scratch)
    # A tag on another two-parent merge, on a side line that never reached the release branch.
    scratch.git(
        scratch.seed, "push", "-q", "origin", f"{scratch.base_sha}:refs/heads/side"
    )
    scratch.seed_commit("side", {"side.txt": "side work\n"}, "side work")
    other = scratch.seed_merge("side", "candidate")
    scratch.seed_tag(f"v{VERSION}", other)
    res = run_tag(scratch, c)
    assert res.code == 1
    assert res.lines[-1].startswith("CHECK shape stop code=MERGE_SHAPE why=")
    assert "already_final" not in res.stdout
    assert "tag" not in git_verbs(scratch) and "push" not in git_verbs(scratch)
    assert remote_peel(scratch) == other


def test_tag_a_remote_tag_that_peels_to_another_merge_of_the_head_stops_on_the_shape(
    scratch: Scratch,
) -> None:
    # The tagged commit is a second merge of the same head, reached through a side merge: the
    # walk of the release branch finds the other merge, so the tag peels elsewhere.
    c, m = tag_ready(scratch)
    scratch.git(
        scratch.seed, "push", "-q", "origin", f"{scratch.base_sha}:refs/heads/side"
    )
    scratch._seed_on("side")  # a second merge of the same head, with its own message
    scratch.git(
        scratch.seed,
        "merge",
        "-q",
        "--no-ff",
        "-m",
        "a second merge of the head",
        "origin/candidate",
    )
    other = scratch._seed_head("side")
    scratch.seed_merge("prod", "side")
    scratch.seed_tag(f"v{VERSION}", other)
    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, other)])
    res = run_tag(scratch, c)
    assert res.code == 1, res.stdout
    assert res.lines[-1].startswith(
        "CHECK shape stop code=MERGE_SHAPE why=remote_tag_elsewhere"
    )
    assert "already_final" not in res.stdout
    assert "tag" not in git_verbs(scratch) and "push" not in git_verbs(scratch)
    assert remote_peel(scratch) == other


def test_tag_reads_its_title_from_the_notes_of_the_record_commit(
    scratch: Scratch,
) -> None:
    hostile = 'Fix "quotes" $(touch pwned) `x`'
    notes = f'---\ntitle: "Release v{VERSION} - {hostile}"\n---\n\nNotes.\n'
    c, _ = tag_ready(scratch, files={f"docs/releases/v{VERSION}.md": notes})
    assert run_tag(scratch, c).code == 0
    message = scratch.git(scratch.work, "tag", "-n1", f"v{VERSION}")
    assert f"Release v{VERSION} - {hostile} (parent issue #7)" in message
    assert not (scratch.work / "pwned").exists()


def test_tag_stops_prep_when_the_notes_hold_no_title(scratch: Scratch) -> None:
    c, _ = tag_ready(scratch, files={f"docs/releases/v{VERSION}.md": "no title here\n"})
    res = run_tag(scratch, c)
    assert res.lines[-1].startswith("CHECK prep stop code=PREP why=notes_title")
    assert "tag" not in git_verbs(scratch) and "push" not in git_verbs(scratch)


# -- list windows, the 200-commit walk, a missing jq and failed writes (review M5) ------------


def merged_rows(count: int, match_at: int, scratch: Scratch, c: str, m: str) -> list:
    """``count`` merged pull requests, newest first; only the one at ``match_at`` matches."""
    filler = {
        "headRefOid": "f" * 40,
        "mergeCommit": {"oid": "e" * 40},
        "mergedAt": "2026-12-01T10:00:00Z",
    }
    return [
        scratch.merged_pr(5, c, m, day=2)
        if i == match_at
        else {"number": 100 + i, **filler}
        for i in range(count)
    ]


@pytest.mark.parametrize("at,word", [(49, "MERGED"), (50, "NO_PR")])
def test_state_the_merged_list_is_read_through_a_window_of_the_newest_fifty(
    scratch: Scratch, at: int, word: str
) -> None:
    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
    m = scratch.seed_merge("prod", "candidate")
    scratch.set_prs(merged_prs=merged_rows(60, at, scratch, c, m))
    res = run_state(scratch)
    assert state_word(res) == word, res.stdout
    limits = [
        call[call.index("--limit") + 1]
        for call in scratch.gh_calls()
        if "merged" in call and "--limit" in call
    ]
    assert limits == ["50"]


def test_merge_more_than_one_open_pull_request_is_not_exactly_one(
    scratch: Scratch,
) -> None:
    rows = [pr_row("a" * 40, number=n) for n in (5, 6)]
    c = merge_ready(scratch, rows=rows)
    res = run_merge(scratch, c)
    assert (
        res.lines[-1]
        == "CHECK select stop code=PR_SELECT why=not_exactly_one open_prs=2"
    )
    assert merge_calls(scratch) == []


def test_merge_the_open_list_is_cut_at_fifty(scratch: Scratch) -> None:
    # shortcut: the count of open pull requests stops at the 50 of the window, so a stop
    # reports open_prs=50 for any longer list; the stop itself holds for every n other than 1.
    rows = [pr_row("a" * 40, number=n) for n in range(5, 65)]
    c = merge_ready(scratch, rows=rows)
    res = run_merge(scratch, c)
    assert (
        res.lines[-1]
        == "CHECK select stop code=PR_SELECT why=not_exactly_one open_prs=50"
    )


def test_state_the_open_list_of_open_is_read_through_a_window_of_twenty(
    scratch: Scratch,
) -> None:
    # shortcut: `open` reports the first of the newest 20 open pull requests of the pair; a
    # longer list is cut by gh itself, newest first, so the pull request it reports is near the
    # front. Upgrade if one head and base ever hold more than 20 open pull requests.
    scratch.set_prs(
        open_prs=[{"number": 7 + i, "headRefOid": "d" * 40} for i in range(25)]
    )
    res = run_open(scratch)
    assert res.code == 0 and res.lines[-1] == "CHECK open pass pr=7", res.stdout
    windows = [
        call[call.index("--limit") + 1]
        for call in scratch.gh_calls()
        if "number,isCrossRepository" in call and "--limit" in call and "--head" in call
    ]
    assert windows == ["20"]


def test_before_the_staging_count_is_read_through_a_window_of_one_hundred(
    scratch: Scratch,
) -> None:
    # shortcut: the count of open pull requests into staging is information only and stops at
    # the 100 of the window; it never decides anything.
    c = ready(scratch)
    rows = [{"number": n, "headRefOid": "d" * 40} for n in range(1, 121)]
    scratch.set_prs(open_prs=rows)
    res = run_before(scratch, c)
    assert res.code == 0, res.stdout
    assert res.lines[-1] == "CHECK staging_prs pass count=100"
    assert "open_prs=50" in res.stdout  # the state list has its own window of 50


@pytest.mark.parametrize(
    "later,found", [(198, True), (199, True), (200, False)], ids=["199", "200", "201"]
)
def test_tag_the_first_parent_walk_reads_the_newest_two_hundred_commits(
    scratch: Scratch, later: int, found: bool
) -> None:
    # The merge commit sits at first-parent position later + 1 of the release branch.
    c, m = tag_ready(scratch)
    scratch.seed_commits("prod", later)
    res = run_tag(scratch, c)
    if found:
        assert res.code == 0, res.stdout
        assert res.lines[-1].startswith(f"CHECK tag pass name=v{VERSION}")
        assert remote_peel(scratch) == m
    else:
        assert res.code == 1
        assert res.lines[-1].startswith(
            "CHECK shape stop code=MERGE_SHAPE why=merge_not_found_by_walk"
        )
        assert "tag" not in git_verbs(scratch) and "push" not in git_verbs(scratch)


def test_state_a_missing_jq_is_a_failed_read(scratch: Scratch) -> None:
    code = (
        'source "$1"; command() { if [ "${1:-}" = -v ] && [ "${2:-}" = jq ]; then return 1; fi; '
        'builtin command "$@"; }; cmd_state'
    )
    res = subprocess.run(
        [BASH, "-c", code, "_", str(RELEASE_SH)],
        cwd=scratch.work,
        env=scratch.env(),
        text=True,
        capture_output=True,
        timeout=60,
    )
    assert res.returncode == 1
    assert res.stdout.strip() == "CHECK state fail why=jq_missing"


def git_override(scratch: Scratch, body: str) -> dict[str, str]:
    """A git that runs ``body`` first (it may exit) and then the real git; for REAL_GIT."""
    path = scratch.root / "git-override"
    path.write_text(f'#!/bin/bash\n{body}\nexec "{GIT}" "$@"\n', encoding="utf-8")
    path.chmod(0o755)
    return {"REAL_GIT": str(path)}


def test_tag_a_refused_push_is_a_failed_write_with_no_remote_tag(
    scratch: Scratch,
) -> None:
    c, _ = tag_ready(scratch)
    hook = scratch.origin / "hooks" / "pre-receive"
    hook.write_text(
        '#!/bin/bash\nwhile read old new ref; do case "$ref" in refs/tags/*) exit 1;; esac; done\n',
        encoding="utf-8",
    )
    hook.chmod(0o755)
    res = run_tag(scratch, c)
    assert res.code == 1 and res.lines[-1] == "CHECK tag fail why=push_failed", (
        res.stdout
    )
    assert remote_peel(scratch) == ""
    assert git_verbs(scratch).count("push") == 1  # never retried


def test_tag_a_tag_that_cannot_be_created_is_a_failed_write(scratch: Scratch) -> None:
    c, _ = tag_ready(scratch)
    lock = scratch.work / ".git" / "refs" / "tags" / f"v{VERSION}.lock"
    lock.write_text("", encoding="utf-8")
    res = run_tag(scratch, c)
    assert res.code == 1 and res.lines[-1] == "CHECK tag fail why=tag_create_failed"
    assert "push" not in git_verbs(scratch) and remote_peel(scratch) == ""


def test_tag_a_failed_compare_stops_before_the_push(scratch: Scratch) -> None:
    c, _ = tag_ready(scratch)
    body = f'if [ "$1" = rev-parse ] && [ "$2" = "v{VERSION}^{{commit}}" ]; then exit 1; fi'
    res = run_tag(scratch, c, extra_env=git_override(scratch, body))
    assert res.code == 1 and res.lines[-1] == "CHECK tag fail why=tag_compare_failed"
    assert "push" not in git_verbs(scratch) and remote_peel(scratch) == ""


def test_tag_a_pushed_tag_that_is_not_annotated_is_a_failed_proof(
    scratch: Scratch,
) -> None:
    # The proof runs after the push, so the remote tag stays; the line says the proof failed.
    c, m = tag_ready(scratch)
    body = f'if [ "$1" = cat-file ] && [ "$2" = -t ] && [ "$3" = "v{VERSION}" ]; then echo commit; exit 0; fi'
    res = run_tag(scratch, c, extra_env=git_override(scratch, body))
    assert res.code == 1 and res.lines[-1] == "CHECK tag fail why=tag_not_annotated"
    assert remote_peel(scratch) == m


# -- wait ----------------------------------------------------------------------------

LANDED_STUB = """#!/bin/bash
# Fixture stub of branch-landed.sh: prints the next line of $FAKE_LANDED per read; the last repeats.
n=$(cat "$FAKE_LANDED.n" 2>/dev/null || echo 0)
echo $((n + 1)) > "$FAKE_LANDED.n"
sed -n "$((n + 1))p" "$FAKE_LANDED" | grep . || tail -n 1 "$FAKE_LANDED"
"""


@pytest.mark.parametrize(
    "reads,review,want",
    [
        (["OPEN pr=5 url=u", "MERGED pr=5 by=x"], None, "CHECK wait pass pr=5 ended=merged"),
        (["OPEN pr=5 url=u"], "APPROVED", "CHECK wait pass pr=5 ended=approved"),
        (["CLOSED pr=5 url=u"], None, "CHECK wait fail why=pr_closed pr=5"),
    ],
)  # fmt: skip
def test_wait_ends_on_a_merge_an_approval_or_a_closed_pull_request(
    scratch: Scratch, reads: list[str], review: str | None, want: str
) -> None:
    stub = scratch.home / ".claude/skills/sc-closeout-protocol/scripts/branch-landed.sh"
    scratch._exec(stub, LANDED_STUB)
    landed = scratch.root / "landed.txt"
    landed.write_text("\n".join(reads) + "\n", encoding="utf-8")
    scratch.state["answers"] = [
        {"match": "pr view", "out": json.dumps({"reviewDecision": review})}
    ]
    scratch.save_state()
    env = scratch.env(FAKE_LANDED=str(landed), RELEASE_WAIT_SECONDS="0")
    res = scratch.release("wait", VERSION, "--pr", "5", env=env)
    assert res.lines[-1] == want, res.stdout
    assert not any(call[:2] == ["pr", "merge"] for call in scratch.gh_calls())


def run_wait_with(scratch: Scratch, reads: list[str], view: dict, **env: str) -> Result:
    stub = scratch.home / ".claude/skills/sc-closeout-protocol/scripts/branch-landed.sh"
    scratch._exec(stub, LANDED_STUB)
    landed = scratch.root / "landed.txt"
    landed.write_text("\n".join(reads) + "\n", encoding="utf-8")
    scratch.state["answers"] = [{"match": "pr view", **view}]
    scratch.save_state()
    full = scratch.env(FAKE_LANDED=str(landed), **{"RELEASE_WAIT_SECONDS": "0", **env})
    return scratch.release("wait", VERSION, "--pr", "5", env=full)


NOT_APPROVED = {"out": json.dumps({"reviewDecision": None})}


@pytest.mark.parametrize(
    "reads,view,env,want",
    [
        (["something else"], NOT_APPROVED, {}, "why=wait_unreadable pr=5 reason=no_answer"),
        (["UNKNOWN reason=gh_failed"], NOT_APPROVED, {}, "why=wait_unreadable pr=5 reason=no_answer"),
        (["OPEN pr=5 url=u"], {"out": "", "code": 1}, {}, "why=wait_unreadable pr=5 reason=no_answer"),
        (["OPEN pr=5 url=u"], NOT_APPROVED, {"RELEASE_WAIT_MAX_SECONDS": "0"}, "why=wait_timeout pr=5"),
        (["OPEN pr=5 url=u"], NOT_APPROVED, {"RELEASE_WAIT_MAX_SECONDS": "1h"}, "why=wait_unreadable pr=5 reason=bad_setting"),
        (["OPEN pr=5 url=u"], NOT_APPROVED, {"RELEASE_WAIT_SECONDS": "soon"}, "why=wait_unreadable pr=5 reason=bad_setting"),
    ],
)  # fmt: skip
def test_wait_ends_when_it_cannot_go_on(
    scratch: Scratch, reads: list[str], view: dict, env: dict, want: str
) -> None:
    res = run_wait_with(scratch, reads, view, **env)
    assert res.code == 1 and res.lines[-1] == f"CHECK wait fail {want}", res.stdout


def test_wait_counts_only_unreadable_answers_in_a_row_and_takes_a_unit_pause(
    scratch: Scratch,
) -> None:
    bad = ["something else"] * 29
    reads = [*bad, "OPEN pr=5 url=u", *bad, "MERGED pr=5 by=x"]
    res = run_wait_with(
        scratch,
        reads,
        NOT_APPROVED,
        RELEASE_WAIT_SECONDS="0m",
        RELEASE_WAIT_MAX_SECONDS="090",  # ninety, not a bad octal number
    )
    assert res.lines[-1] == "CHECK wait pass pr=5 ended=merged", res.stdout


# -- publish -------------------------------------------------------------------------


def publish_ready(scratch: Scratch, create: str) -> tuple[str, Path]:
    """A tagged release (made by `tag`); the fake gh has no release until its create runs `create`."""
    c, m = tag_ready(scratch)
    assert run_tag(scratch, c).code == 0
    flag = scratch.root / "released"
    scratch.state["answers"] += [
        {
            "match": "release view",
            "exec": f'test -f {flag} && echo \'{{"url": "https://example.test/r"}}\'',
            "capture": True,
        },
        {"match": "release create", "exec": create.format(flag=flag)},
    ]
    scratch.save_state()
    return m, flag


def run_publish(scratch: Scratch) -> Result:
    return scratch.release("publish", VERSION, env=scratch.env())


def release_creates(scratch: Scratch) -> list[list[str]]:
    return [call for call in scratch.gh_calls() if call[:2] == ["release", "create"]]


def test_tag_publish_creates_the_release_with_the_tag_title_and_the_merge_notes(
    scratch: Scratch,
) -> None:
    copy = scratch.root / "notes-copy"
    m, _ = publish_ready(
        scratch, f"cp {scratch.tmp}/sc-release-notes.* {copy} && touch {{flag}}"
    )
    res = run_publish(scratch)
    assert res.lines[-1] == "CHECK publish pass url=https://example.test/r", res.stdout
    (create,) = release_creates(scratch)
    assert "--verify-tag" in create and create[create.index("--title") + 1] == (
        f"v{VERSION} - {TITLE}"
    )
    assert copy.read_text(encoding="utf-8") == scratch.git(
        scratch.work, "show", f"{m}:docs/releases/v{VERSION}.md"
    )
    assert not list(
        scratch.tmp.glob("sc-release-notes.*")
    )  # the private file is removed


def test_tag_publish_rerun_after_a_refused_create_finishes_and_never_creates_twice(
    scratch: Scratch,
) -> None:
    _, flag = publish_ready(scratch, "false")
    res = run_publish(scratch)
    assert res.code == 1 and res.lines[-1] == "CHECK publish fail why=release_failed"
    scratch.state["answers"][-1]["exec"] = f"touch {flag}"
    scratch.save_state()
    assert run_publish(scratch).code == 0
    res = run_publish(scratch)
    assert res.lines[-1] == "CHECK publish pass already=yes url=https://example.test/r"
    assert len(release_creates(scratch)) == 2  # the refused one and the one that worked


# -- back ----------------------------------------------------------------------------


def back_ready(scratch: Scratch, decision: str = "APPROVED", **kw: object) -> str:
    """A tagged release whose merge-back pull request (9) is open; returns its head,
    the tip of the release branch."""
    c, m = tag_ready(scratch)
    tagged = run_tag(scratch, c)
    assert tagged.code == 0, tagged.stdout
    row = {
        "number": 9,
        "headRefOid": m,
        "isDraft": False,
        "isCrossRepository": False,
        "reviewDecision": decision,
    }
    row.update(kw)
    scratch.set_prs(open_prs=[row], merged_prs=[scratch.merged_pr(5, c, m)])
    scratch.state["answers"].append({"match": "pr merge", "out": ""})
    scratch.save_state()
    return str(row["headRefOid"])


def run_back(scratch: Scratch) -> Result:
    rows = (
        json.loads(scratch.state["answers"][0]["out"])
        if scratch.state["answers"]
        else []
    )
    head = rows[0]["headRefOid"] if rows else "b" * 40
    env = scratch.env(FAKE_POLL_OUT=poll_line(head))
    return scratch.release("back", VERSION, env=env)


@pytest.mark.parametrize(
    "row,why",
    [
        ({"isCrossRepository": True}, "why=not_exactly_one open_prs=0"),
        ({"headRefOid": "b" * 40}, "why=head_not_release_tip pr=9"),
    ],
    ids=["fork", "other_head"],
)
def test_tag_back_refuses_a_fork_and_a_head_that_is_not_the_release_tip(
    scratch: Scratch, row: dict, why: str
) -> None:
    back_ready(scratch, **row)
    res = run_back(scratch)
    assert res.code == 1 and why in res.lines[-1], res.stdout
    assert not any(c[:2] == ["pr", "merge"] for c in scratch.gh_calls())


def test_a_refused_origin_says_where_the_script_works(scratch: Scratch) -> None:
    env = scratch.env(FAKE_ORIGIN_URL="https://github.com/someone/else.git")
    res = scratch.release("state", VERSION, env=env)
    assert res.lines[-1].startswith("CHECK origin stop code=ORIGIN"), res.stdout
    assert "works only in a checkout" in res.stderr


def test_tag_back_merges_an_approved_clean_merge_back_once_pinned_to_its_head(
    scratch: Scratch,
) -> None:
    head = back_ready(scratch)
    res = run_back(scratch)
    assert res.lines[-1] == f"CHECK back pass pr=9 head={head[:8]}", res.stdout
    merges = [c for c in scratch.gh_calls() if c[:2] == ["pr", "merge"]]
    assert merges == [
        [
            "pr",
            "merge",
            "9",
            "--repo",
            FORK,
            "--merge",
            "--match-head-commit",
            head,
        ]
    ]


def test_tag_back_waits_with_a_review_stop_when_nobody_approved(
    scratch: Scratch,
) -> None:
    back_ready(scratch, "REVIEW_REQUIRED")
    res = run_back(scratch)
    assert res.code == 1
    assert res.lines[-1].startswith(
        "CHECK review stop code=REVIEW why=REVIEW_REQUIRED pr=9"
    )
    assert not any(c[:2] == ["pr", "merge"] for c in scratch.gh_calls())


def test_tag_back_rerun_after_the_merge_landed_makes_no_second_merge(
    scratch: Scratch,
) -> None:
    back_ready(scratch)
    assert run_back(scratch).code == 0
    scratch.seed_merge(
        "trunk", "prod"
    )  # what the merge of pull request 9 did on the remote
    res = run_back(scratch)
    assert res.code == 0 and res.lines[-1] == "CHECK already_final pass"
    assert len([c for c in scratch.gh_calls() if c[:2] == ["pr", "merge"]]) == 1


# -- close ---------------------------------------------------------------------------

EVIDENCE_MARKER = f"<!-- sc:release evidence v{VERSION} -->"


def issue_json(state: str, posted: bool, poster: str = "tester") -> str:
    comments = (
        [
            {
                "author": {"login": poster},
                "authorAssociation": "MEMBER",
                "body": f"x\n{EVIDENCE_MARKER}\n",
            }
        ]
        if posted
        else []
    )
    return json.dumps(
        {"author": {"login": "tester"}, "state": state, "comments": comments}
    )


def close_ready(
    scratch: Scratch,
    state: str = "OPEN",
    rows: list | None = None,
    poster: str = "tester",
) -> Path:
    """A finished release (state DONE) whose parent issue is 7; the fake gh posts one comment."""
    c, _ = tag_ready(scratch)
    assert run_tag(scratch, c).code == 0
    back = scratch.seed_merge("trunk", "prod")
    # An older merge-back (its merge commit lacks this release) and a later one: only 9 is this release's.
    merged = [
        {"number": 12, "mergeCommit": {"oid": back}},
        {"number": 9, "mergeCommit": {"oid": back}},
        {"number": 4, "mergeCommit": {"oid": c}},
    ]
    flag = scratch.root / "commented"
    view = f"if [ -f {flag} ]; then printf '%s\\n' '{issue_json(state, True, poster)}'; else printf '%s\\n' '{issue_json(state, False)}'; fi"
    scratch.state["answers"] = [
        {"match": "--base trunk", "out": merged},
        *scratch.state["answers"],
        {"match": "release view", "out": {"url": "https://example.test/r"}},
        {"match": "issue view", "exec": view, "capture": True},
        {"match": "sub_issues", "out": rows if rows is not None else [{"number": 21, "state": "open"}, {"number": 22, "state": "closed"}]},
        {"match": "issue comment", "exec": f"cp {scratch.tmp}/sc-release-evidence.* {scratch.root}/body && touch {flag}"},
        {"match": "issue close", "out": ""},
    ]  # fmt: skip
    scratch.save_state()
    return flag


def issue_calls(scratch: Scratch, verb: str) -> list[list[str]]:
    return [c for c in scratch.gh_calls() if c[:2] == ["issue", verb]]


def test_tag_close_posts_the_evidence_once_reads_it_back_and_closes_rows_then_the_parent(
    scratch: Scratch,
) -> None:
    close_ready(scratch)
    res = scratch.release("close", VERSION, env=scratch.env())
    assert "CHECK close pass parent=7 rows_closed=1" in res.lines, res.stdout
    body = (scratch.root / "body").read_text(encoding="utf-8")
    assert body.rstrip().endswith(EVIDENCE_MARKER)
    assert (
        "status: complete" in body and "version: 1.2.3" in body and "parent: 7" in body
    )
    assert "staging_tip: null" in body
    assert "merge_back:\n    pr: 9\n" in body
    verbs = [
        c[1] + (" " + c[2] if c[1] == "close" else "")
        for c in scratch.gh_calls()
        if c[0] == "issue"
    ]
    assert verbs == ["view", "comment", "view", "close 21", "close 7"]
    row, parent = issue_calls(scratch, "close")
    assert row[row.index("--reason") + 1] == "not planned"
    assert parent[parent.index("--comment") + 1].endswith("/releases/tag/v1.2.3")


def test_tag_close_rerun_after_a_refused_parent_close_posts_nothing_again(
    scratch: Scratch,
) -> None:
    close_ready(scratch)
    scratch.state["answers"].insert(0, {"match": "issue close 7", "out": "", "code": 1})
    scratch.save_state()
    res = scratch.release("close", VERSION, env=scratch.env())
    assert (
        res.code == 1 and res.lines[-1] == "CHECK close fail why=close_failed issue=7"
    )
    scratch.state["answers"].pop(0)
    for answer in scratch.state["answers"]:
        if answer["match"] == "sub_issues":
            answer["out"] = []  # the row issue was closed by the first run
    scratch.save_state()
    res = scratch.release("close", VERSION, env=scratch.env())
    assert "CHECK close pass parent=7 rows_closed=0" in res.lines, res.stdout
    assert len(issue_calls(scratch, "comment")) == 1
    assert [c[2] for c in issue_calls(scratch, "close")] == ["21", "7", "7"]


def test_tag_close_does_nothing_for_a_closed_parent_with_no_open_row(
    scratch: Scratch,
) -> None:
    close_ready(scratch, state="CLOSED", rows=[])
    res = scratch.release("close", VERSION, env=scratch.env())
    assert "CHECK close pass parent=7 rows_closed=0" in res.lines, res.stdout
    assert not issue_calls(scratch, "comment") and not issue_calls(scratch, "close")


def test_tag_close_accepts_the_evidence_the_running_account_posted(
    scratch: Scratch,
) -> None:
    close_ready(scratch, poster="maintainer")  # the issue author is another account
    res = scratch.release("close", VERSION, env=scratch.env())
    assert "CHECK close pass parent=7 rows_closed=1" in res.lines, res.stdout
    assert len(issue_calls(scratch, "comment")) == 1


def test_tag_back_is_final_once_the_merge_back_landed_even_when_staging_moved_without_a_tag(
    scratch: Scratch,
) -> None:
    tag_ready(scratch)  # the release merge is on the release branch; no tag was made
    scratch.seed_merge("trunk", "prod")  # the owner merged the merge-back by hand
    scratch.seed_commit("candidate", None, "staging moved on")
    res = run_back(scratch)
    assert res.code == 0 and res.lines[-1] == "CHECK already_final pass", res.stdout
    assert not any(c[:2] == ["pr", "merge"] for c in scratch.gh_calls())


# -- the script pinned by text scans ---------------------------------------------------

PAGE = REPO_ROOT / "docs/developer-guide/release-procedure.md"
EIGHT_CODES = {
    "ORIGIN", "RECORD", "NOT_ANCESTOR", "PREP", "REVIEW", "CHECKS", "PR_SELECT", "MERGE_SHAPE",
}  # fmt: skip
CODE_OF_NAMES = {
    "origin": "ORIGIN", "roles": "ORIGIN", "record": "RECORD", "ancestor": "NOT_ANCESTOR",
    "prep": "PREP", "review": "REVIEW", "checks": "CHECKS", "select": "PR_SELECT",
    "shape": "MERGE_SHAPE",
}  # fmt: skip
BANNED_SCRIPT_TOKENS = (
    "--admin", "--auto", "--squash", "--rebase", "--delete-branch", "--force", "--delete",
    "tag -d", "tag -f", "gh pr create",
)  # fmt: skip


def code_lines(text: str) -> list[str]:
    """The non-comment lines of a shell script."""
    return [x for x in text.splitlines() if not x.strip().startswith("#")]


def script_check_names(text: str) -> dict[str, str]:
    """The check-name table of ``code_of``: check name -> stop code."""
    block = re.search(r"^code_of\(\) \{\n(.*?)\n\}", text, re.M | re.S)
    assert block, "code_of() not found in release.sh"
    table = {}
    for line in block.group(1).splitlines():
        found = re.match(r"\s*([a-z_| ]+)\) printf '([A-Z_]+)' ;;", line)
        if found and "*" not in line:
            for name in found.group(1).split("|"):
                table[name.strip()] = found.group(2)
    return table


def codes_missing_from_stub_tests(test_text: str) -> set[str]:
    """Codes of the eight that no test asserts as ``stop code=<CODE>``."""
    return EIGHT_CODES - set(re.findall(r"stop code=([A-Z_]+)", test_text))


def test_every_stop_code_has_a_seeded_case() -> None:
    script = RELEASE_SH.read_text(encoding="utf-8")
    table = script_check_names(script)
    assert table == CODE_OF_NAMES
    assert set(table.values()) == EIGHT_CODES
    # Every `stop <name>` the script makes uses a name of the table.
    used = set(
        re.findall(
            r"(?:\|\| |&& |^\s*)stop ([a-z_]+)", "\n".join(code_lines(script)), re.M
        )
    )
    assert used and used <= set(table), used - set(table)
    # Every code is asserted as `stop code=<CODE>` by some test in this file.
    # Only the text above this test counts: the literals below belong to the checker itself.
    own = (
        Path(__file__)
        .read_text(encoding="utf-8")
        .split("# -- the script pinned by text scans", 1)[0]
    )
    assert codes_missing_from_stub_tests(own) == set()
    # The check fails when a code is removed from the tests.
    assert codes_missing_from_stub_tests(
        own.replace("stop code=PR_SELECT", "stop code=X")
    ) == {"PR_SELECT"}


def raw_line_violations(text: str) -> list[str]:
    """Banned tokens on non-comment lines, and push or merge commands outside the two writers."""
    found = []
    holder = ""
    for line in text.splitlines():
        match = re.match(r"^([a-z_]+)\(\) \{", line)
        if match:
            holder = match.group(1)
        elif line.startswith("}"):
            holder = ""  # a function ended: top-level lines belong to no writer
        if line.strip().startswith("#"):
            continue
        found += [
            f"{tok}: {line.strip()}" for tok in BANNED_SCRIPT_TOKENS if tok in line
        ]
        if re.search(
            r"\bgit push\b|\bgit merge(?![-\w])|\bgh pr merge\b", line
        ) and holder not in (
            "do_merge",
            "do_tag",
        ):
            found.append(f"outside a writer ({holder}): {line.strip()}")
    return found


def test_raw_line_scan_passes_on_the_script_and_fails_on_a_squash() -> None:
    text = RELEASE_SH.read_text(encoding="utf-8")
    assert raw_line_violations(text) == []
    # A tripwire only: a flag built in a variable would pass it, the pinned command and the
    # server rules are the real guards.
    assert raw_line_violations(text + "\ngh pr merge 1 --repo X --squash\n")
    assert raw_line_violations(text.replace("--merge --match", "--squash --match"))
    assert raw_line_violations(text + "\ngit push origin main\n")


MERGE_WORDS = (
    "gh pr merge",
    "--repo IronbellyOrg/IronClaude",
    "--merge",
    "--match-head-commit",
)
PUSH_WORDS = ("git push origin",)


def fenced_lines(text: str) -> list[str]:
    inside = False
    lines = []
    for line in text.split("\n"):
        stripped = line.strip()
        if stripped.startswith("```"):
            inside = not inside
        elif inside:
            lines.append(stripped)
    return lines


def normalise(line: str) -> str:
    """Drop the <...> placeholders and the shell variables, collapse the spaces."""
    line = re.sub(r"<[^<>]*>", "", line)
    line = re.sub(r"\$\{[^}]*\}|\"?\$[A-Za-z0-9_@*#?]+\"?", "", line)
    return re.sub(r"\s+", " ", line).strip()


def in_order(words: tuple[str, ...], line: str) -> bool:
    at = 0
    for word in words:
        at = line.find(word, at)
        if at < 0:
            return False
        at += len(word)
    return True


def page_script_mismatches(page: str, script: str) -> list[str]:
    """Page segments that start a merge or a push, checked against the script's own lines."""
    segments = [
        normalise(seg)
        for line in fenced_lines(page)
        for seg in line.split("&&")
        if seg.strip().startswith(("gh pr merge", "git push origin"))
    ]
    merges = [x for x in segments if x.startswith("gh pr merge")]
    pushes = [x for x in segments if x.startswith("git push origin")]
    script_lines = [normalise(x) for x in code_lines(script)]
    problems = []
    if not merges:
        problems.append("the page holds no merge segment")
    if not pushes:
        problems.append("the page holds no push segment")
    for words, segs, start in (
        (MERGE_WORDS, merges, "gh pr merge"),
        (PUSH_WORDS, pushes, "git push origin"),
    ):
        for seg in segs:
            if not in_order(words, seg):
                problems.append(f"page segment lacks {words} in order: {seg}")
        if segs and not any(in_order(words, x) for x in script_lines if start in x):
            problems.append(f"no script line carries {words} in order")
    return problems


def test_page_lines_match_the_script() -> None:
    page = PAGE.read_text(encoding="utf-8")
    script = RELEASE_SH.read_text(encoding="utf-8")
    assert page_script_mismatches(page, script) == []
    # The page side is checked, not only the script side.
    broken = page.replace(" --match-head-commit <reviewed-head-sha>", "")
    assert broken != page and page_script_mismatches(broken, script)
    no_push = page.replace("git push origin", "git push upstream")
    assert page_script_mismatches(no_push, script) == ["the page holds no push segment"]
    assert page_script_mismatches("no fences here", script) == [
        "the page holds no merge segment",
        "the page holds no push segment",
    ]


def test_tag_the_only_writers_are_do_merge_and_do_tag() -> None:
    text = RELEASE_SH.read_text(encoding="utf-8")
    holders = {}
    current = ""
    for line in text.splitlines():
        match = re.match(r"^([a-z_]+)\(\) \{", line)
        if match:
            current = match.group(1)
        if line.strip().startswith("#"):
            continue
        for needle in ("gh pr merge", "git push", "git tag -a"):
            if needle in line:
                holders.setdefault(needle, set()).add(current)
    assert holders == {
        "gh pr merge": {"do_merge"},
        "git push": {"do_tag"},
        "git tag -a": {"do_tag"},
    }


# -- the result template -----------------------------------------------------------------

TEMPLATE = SKILL_DIR / "templates" / "result.md"
CODER_SENTENCE = (
    "Coder: the bump for this release pins <merge-sha> (tag vX.Y.Z); this skill reports it and "
    "does not touch or judge the Coder bump PR."
)
RESULT_KEYS = [
    "status", "stop", "version", "record", "record.parent", "record.commit", "staging_tip",
    "release_pr", "release_pr.number", "release_pr.head", "last_good_pin", "merge_commit",
    "merge_commit.sha", "merge_commit.first_parent", "merge_commit.second_parent", "shape",
    "tag", "tag.name", "tag.kind", "tag.peel", "release_url", "merge_back", "merge_back.pr",
    "merge_back.state", "coder", "next",
]  # fmt: skip


def result_block(text: str) -> dict:
    """The one fenced yaml block of a result template, parsed; it must be the last thing."""
    found = list(re.finditer(r"```yaml\n(.*?)\n```\n?", text, re.S))
    assert len(found) == 1, "one fenced yaml block"
    assert text[found[0].end() :].strip() == "", "the block is printed last"
    return yaml.safe_load(found[0].group(1))


def result_key_paths(text: str) -> list[str]:
    data = result_block(text)["release"]
    paths: list[str] = []
    for key, value in data.items():
        paths.append(key)
        if isinstance(value, dict):
            paths += [f"{key}.{sub}" for sub in value]
    return paths


def test_result_template_has_exactly_the_keys_with_next_last() -> None:
    text = TEMPLATE.read_text(encoding="utf-8")
    assert text.splitlines()[0].startswith("<!-- stub:")
    assert list(result_block(text)) == ["release"]
    assert result_key_paths(text) == RESULT_KEYS
    data = result_block(text)["release"]
    assert list(data)[-1] == "next" and data["next"] == "none"
    assert data["coder"] == CODER_SENTENCE
    assert "src/superclaude/" not in text


def flat_result_values(text: str) -> dict[str, object]:
    data = result_block(text)["release"]
    flat: dict[str, object] = {}
    for key, value in data.items():
        if isinstance(value, dict):
            flat.update({f"{key}.{sub}": inner for sub, inner in value.items()})
        else:
            flat[key] = value
    return flat


def test_result_template_sha_placeholders_say_40_for_the_merge_sha_and_8_for_the_rest() -> (
    None
):
    values = flat_result_values(TEMPLATE.read_text(encoding="utf-8"))
    assert "40 characters" in str(values["merge_commit.sha"])
    assert "first 8" not in str(values["merge_commit.sha"])
    for key in (
        "record.commit", "staging_tip", "release_pr.head", "last_good_pin",
        "merge_commit.first_parent", "merge_commit.second_parent", "tag.peel",
    ):  # fmt: skip
        assert "first 8 characters" in str(values[key]), key


def test_skill_names_one_source_for_every_result_key() -> None:
    section = skill_section("Result keys")
    lines = section.splitlines()
    for path in RESULT_KEYS:
        assert any(f"`{path}`" in line for line in lines), path
    assert "null, never guessed" in section
    assert "`git rev-parse <merge>`" in section and "40" in section
    # The check can fail: a key with no source line is found missing.
    assert not any("`a_new_key`" in line for line in lines)


def test_result_template_key_set_fails_when_a_key_is_added_or_removed_by_hand() -> None:
    text = TEMPLATE.read_text(encoding="utf-8")
    assert (
        result_key_paths(text.replace("  shape:", "  extra: x\n  shape:"))
        != RESULT_KEYS
    )
    assert (
        result_key_paths(
            text.replace("  release_url: <GitHub release URL or null>\n", "")
        )
        != RESULT_KEYS
    )
    assert result_key_paths(text.replace("    kind:", "    flavour:")) != RESULT_KEYS


# -- SKILL.md ------------------------------------------------------------------------------

SKILL = SKILL_DIR / "SKILL.md"
SKILL_BANNED = (
    "git add", "git commit", "git push", "git tag", "--admin", "--squash", "--rebase", "--auto",
    "--delete-branch", "make test", "uv build", "update.sh", "src/superclaude/",
    "gh release", "gh pr merge", "gh issue comment", "gh issue close",
)  # fmt: skip


def skill_text() -> str:
    return SKILL.read_text(encoding="utf-8")


def skill_frontmatter(text: str) -> dict:
    found = re.match(r"---\n(.*?)\n---\n", text, re.S)
    assert found, "SKILL.md opens with frontmatter"
    return yaml.safe_load(found.group(1))


def test_skill_folder_holds_the_skill_the_script_and_the_result_template() -> None:
    # No cap on the number of files or the length of SKILL.md: that was never a rule.
    for name in ("SKILL.md", "scripts/release.sh", "templates/result.md"):
        assert (SKILL_DIR / name).is_file(), name


def test_skill_frontmatter_has_name_description_and_allowed_tools() -> None:
    meta = skill_frontmatter(skill_text())
    assert meta["name"] == "sc:release-protocol"
    assert meta["description"].startswith("Behavioral protocol for /sc:release")
    assert meta["allowed-tools"].strip()
    # Waves 2 and 5 run /sc:pr-submit, which a skill can only invoke through Skill.
    assert "Skill" in [tool.strip() for tool in meta["allowed-tools"].split(",")]


def test_skill_stop_table_names_exactly_the_eight_codes() -> None:
    text = skill_text()
    table = text[text.index("## Stop codes") : text.index("## Return contract")]
    assert set(re.findall(r"^\| `([A-Z_]+)` \|", table, re.M)) == EIGHT_CODES
    assert len(re.findall(r"^\| `[A-Z_]+` \|", table, re.M)) == 8


def test_skill_names_both_cross_skill_scripts_by_installed_and_project_path() -> None:
    text = skill_text()
    for script in (
        "sc-release-testing-protocol/scripts/record.sh",
        "sc-pr-submit-protocol/scripts/poll-ci-checks.sh",
    ):
        assert f"~/.claude/skills/{script}" in text
        assert f".claude/skills/{script}" in text.replace(
            f"~/.claude/skills/{script}", ""
        )


def test_skill_scan_finds_none_of_the_banned_tokens_and_the_scan_can_fail() -> None:
    text = skill_text()
    assert [tok for tok in SKILL_BANNED if tok in text] == []
    assert [
        tok for tok in SKILL_BANNED if tok in text + "\ngit push origin main\n"
    ] == ["git push"]


def test_skill_never_as_worker_and_no_unattended_switch() -> None:
    text = skill_text()
    assert "run as a worker or with an unattended switch" in text
    assert "--unattended" not in text


def skill_section(name: str) -> str:
    """The text of one `## name` section of SKILL.md, up to the next `## ` heading."""
    text = skill_text()
    start = text.index(f"## {name}\n")
    nxt = text.find("\n## ", start + 1)
    return text[start : nxt if nxt != -1 else len(text)]


def script_fail_tokens() -> set[str]:
    text = RELEASE_SH.read_text(encoding="utf-8")
    return set(re.findall(r"\bfail\s+\S+\s+why=([a-z_]+)", text))


def test_skill_failed_reads_table_has_a_row_for_every_fail_token_of_the_script() -> (
    None
):
    tokens = script_fail_tokens()
    assert {
        "jq_missing",
        "push_failed",
        "tag_appeared",
        "tag_message_unreadable",
    } <= tokens
    section = skill_section("Failed reads")
    rows = [x for x in section.splitlines() if x.startswith("| ")]
    named = {t for row in rows for t in re.findall(r"`([a-z_]+)`", row.split("|")[1])}
    assert tokens - named == set(), tokens - named
    # The skill's own typed reads and writes and the stops of the later tasks have rows too.
    firsts = " ".join(row.split("|")[1] for row in rows)
    assert "gh auth status" in firsts


def test_skill_failed_reads_table_derives_its_tokens_from_the_script_and_can_fail() -> (
    None
):
    section = skill_section("Failed reads")
    with_new = script_fail_tokens() | {"a_brand_new_token"}
    rows = [x for x in section.splitlines() if x.startswith("| ")]
    named = {t for row in rows for t in re.findall(r"`([a-z_]+)`", row.split("|")[1])}
    assert with_new - named == {"a_brand_new_token"}
