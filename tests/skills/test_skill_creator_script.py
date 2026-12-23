"""Rehearsals of ``scripts/creator.sh`` (group G14 of the creator's design, part 1).

The harness builds a temporary test repository under ``tmp_path`` the way the
release-testing ``ScratchRepo`` does (``tests/skills/release_testing_fakes.py``): a local
bare ``origin`` that holds the development, staging and release branches, a work clone on
a feature branch, the IronClaude markers, a copy of the real ``.github/branch-roles.conf``,
a copy of the shared protected-branch helper (``vcs.py`` and its siblings, under the
repository's project ``.claude/skills/sc-git-protocol/scripts/``), a copy of the creator
folder and a ``.gitignore`` that holds ``.dev/skill-creator/``. ``HOME`` is an empty
temporary folder, so every copy the script looks for is the one in the temporary
repository. First on ``PATH``: the fake ``gh`` and the git wrapper of the release-testing
harness, and a fake ``uv`` that forwards the call form ``run --no-project python
<path>/vcs.py ...`` to the real Python (so a refusal of a listed branch comes from the
copied shared list) and answers the plan gate and ``archive_workspace.py --print-state``
from a case table.

Stand-ins write exactly the proof files each callee's own files document: brainstorm's
contract and ``merged-requirements.md``, design's contract and spec, workflow's contract
and package, implement's ledger (with real whole-tree start snapshots taken through a
private temporary index, as implement's first step does), and pr-submit's run logs. The
harness plays the session: it runs each verb and acts on the printed line as the refs say.

Nothing here touches the repository tree, the network or a real GitHub repository. The
fake ``gh`` records every call, and every test fixture checks that it shows no write call
other than the ``pr create`` of the pr-submit stand-in.

To rehearse a changed copy of the script (mutation evidence), set
``SKC_CREATOR_SCRIPT`` to its path; the harness copies it over ``scripts/creator.sh`` of
the temporary repository. The checkout is never edited.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import NamedTuple

import pytest

from tests.skills.release_testing_fakes import (
    BASH,
    FAKE_ORIGIN_URL,
    GIT,
    GIT_WRAPPER,
    REPO_SLUG,
    FakeGh,
    Result,
)
from tests.skills.skill_checks import check_tests, check_waves
from tests.skills.test_skill_creator_protocol import build_sample, sample_checks

pytestmark = pytest.mark.skipif(
    GIT is None or BASH is None, reason="git and bash are needed to run the script"
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILLS_SRC = REPO_ROOT / "src" / "superclaude" / "skills"
CREATOR_DIR = SKILLS_SRC / "sc-skill-creator-protocol"
# Mutation evidence: a changed copy of the script, kept outside the checkout.
SCRIPT_UNDER_TEST = os.environ.get("SKC_CREATOR_SCRIPT")

NAME = "sample"
DESC = "make a sample skill"
PKG_ID = "TASK-WF-sample-20261201-000000"
OTHER_PKG = "TASK-WF-other-20261101-000000"
PR_NUMBER = 7
FEATURE = "feature/sample"
DIGEST = "d" * 64
START_FILES = {
    "notes.md": "notes of the person\n",
    "notes2.md": "more notes\n",
    "src/foo.py": "print(1)\n",
    "src/bar.py": "print(2)\n",
    "CHANGELOG.md": "# Changelog\n\n- the first entry\n",
}
# The files each stand-in task writes; the first task edits a file the repository holds
# (a registration file), the others create the new command and the new skill folder. The
# third task is only built by the tests that stop or are cut off before it; its second file
# is a root-level file the plan names (a planned target with no slash in its name).
BUILD_TASKS = {
    "1": ["src/superclaude/commands/sample.md", "src/foo.py"],
    "2": [
        "src/superclaude/skills/sc-sample-protocol/SKILL.md",
        "src/superclaude/skills/sc-sample-protocol/refs/work.md",
    ],
    "3": ["src/superclaude/skills/sc-sample-protocol/refs/extra.md", "CHANGELOG.md"],
}
PRODUCT_FILES = [f for files in BUILD_TASKS.values() for f in files]

# ---------------------------------------------------------------------------
# The fake uv
# ---------------------------------------------------------------------------

FAKE_UV_PY = r"""
import json
import os
import sys

argv = sys.argv[1:]
with open(os.environ["FAKE_UV_LOG"], "a", encoding="utf-8") as fh:
    fh.write("".join(a + "\x1f" for a in argv) + "\n")
with open(os.environ["FAKE_UV_STATE"], encoding="utf-8") as fh:
    state = json.load(fh)


def answer(reply):
    sys.stdout.write(reply["stdout"])
    sys.exit(reply["code"])


# the call form of the shared git helper: the real Python runs the copied helper
if argv[:3] == ["run", "--no-project", "python"] and len(argv) > 3:
    name = os.path.basename(argv[3])
    if name == "vcs.py":
        os.execv(sys.executable, [sys.executable, *argv[3:]])
    if name == "archive_workspace.py" and "--print-state" in argv:
        answer(state["print_state"])
# the plan gate script of the workflow skill
if argv[:2] == ["run", "--no-project"] and len(argv) > 3:
    if os.path.basename(argv[2]) == "remediate.py" and argv[3] == "gate":
        answer(state["gate"])
sys.stderr.write("fake uv: unexpected arguments: " + " ".join(argv) + "\n")
sys.exit(97)
"""

GATE_OK = {
    "code": 0,
    "stdout": json.dumps(
        {"status": "ok", "base": "x", "packages": [], "refusals": [], "unreviewed": []}
    )
    + "\n",
}
GATE_REFUSED = {
    "code": 1,
    "stdout": json.dumps(
        {
            "status": "refused",
            "base": "x",
            "packages": [],
            "refusals": [{"package": "P1", "code": "E-PLAN-GATE", "message": "m"}],
            "unreviewed": [],
        }
    )
    + "\n",
}

# ---------------------------------------------------------------------------
# Stand-in texts
# ---------------------------------------------------------------------------

INTAKE_TEXT = """Status: complete

# Intake for a new IronClaude skill

## Proposed name and shape

- Name: sample

## Complexity

Sum: 6
Rating: Medium
Brainstorm depth: standard
Workflow depth: standard
"""

SPEC_TOPICS = [
    "In plain words",
    "Name",
    "Command",
    "Files of the new skill",
    "Waves",
    "Nesting",
    "Error handling",
    "Will Do",
    "Tests",
    "Registration",
    "Verify",
    "Evaluation",
    "Template use",
    "Open items",
    "Shape",
]


def spec_text() -> str:
    """A spec that holds the fifteen topics, ten registration lines, the four starters in
    ``Template use`` with an added row, and the line ``Shape: pair``."""
    out = ["# Design spec: sample", ""]
    for topic in SPEC_TOPICS:
        out += [f"## {topic}", ""]
        if topic == "Registration":
            out += [f"- registration file {i} needed for the sample" for i in range(10)]
        elif topic == "Template use":
            out += [
                "| Starter | Decision | Reason |",
                "|---|---|---|",
                "| command.md | Kept | the command shape fits |",
                "| skill-body.md | Changed | the waves differ |",
                "| ref.md | Kept | one ref per wave |",
                "| test_skill.py | Dropped | a script test replaces it |",
                "| new script | Added | ADD-01, a need no starter covers |",
            ]
        elif topic == "Shape":
            out += ["Shape: pair"]
        else:
            out += [f"The {topic} of the sample."]
        out += [""]
    return "\n".join(out)


def package_plan(pkg: str) -> str:
    targets = "\n".join(f"- `{p}`" for p in PRODUCT_FILES)
    return f"# Plan {pkg}\n\nThe build changes these files:\n\n{targets}\n"


def complete_line(task: str, files: list[str]) -> str:
    return (
        f"T{task}: complete verdict=compliant ac=T{task}.AC1 evidence={files[0]}:1 "
        f"extras=lint:skip,typecheck:skip,test:pass files={','.join(files)}"
    )


# ---------------------------------------------------------------------------
# Plain helpers
# ---------------------------------------------------------------------------


def _env_base(home: Path) -> dict[str, str]:
    return {
        "HOME": str(home),
        "LC_ALL": "C",
        "PYTHONDONTWRITEBYTECODE": "1",  # the copied helper must leave no cache file
        "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "Creator Test",
        "GIT_AUTHOR_EMAIL": "creator-test@example.com",
        "GIT_COMMITTER_NAME": "Creator Test",
        "GIT_COMMITTER_EMAIL": "creator-test@example.com",
        "GIT_TERMINAL_PROMPT": "0",
    }


def _system_path() -> list[str]:
    dirs = ["/usr/bin", "/bin"]
    for tool in ("git", "bash"):
        found = shutil.which(tool)
        if found and str(Path(found).parent) not in dirs:
            dirs.append(str(Path(found).parent))
    return dirs


def real_git(
    cwd: Path, *args: str, check: bool = True, home: Path | None = None
) -> str:
    """The real git (no wrapper) for building and reading."""
    env = {**_env_base(home or cwd), "PATH": os.pathsep.join(_system_path())}
    res = subprocess.run(
        [str(GIT), *args],
        cwd=cwd,
        env=env,
        text=True,
        capture_output=True,
        stdin=subprocess.DEVNULL,
        timeout=60,
    )
    if check and res.returncode != 0:
        raise AssertionError(f"git {args} failed: {res.stderr}")
    return res.stdout.rstrip("\n")


def role_of(work: Path, role: str) -> str:
    """The branch name a role of the copied roles file holds."""
    return real_git(
        work, "config", "-f", ".github/branch-roles.conf", "--get", f"roles.{role}"
    )


def put(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def tree_digest(root: Path) -> str:
    """One digest of every file under ``root`` (names and bytes), for 'nothing changed'."""
    h = hashlib.sha256()
    for p in sorted(root.rglob("*")) if root.exists() else []:
        if p.is_file() or p.is_symlink():
            h.update(str(p.relative_to(root)).encode())
            h.update(p.read_bytes() if p.is_file() else b"link")
    return h.hexdigest()


# ---------------------------------------------------------------------------
# The template repository (built once per process, copied for every test)
# ---------------------------------------------------------------------------


def build_template(root: Path) -> None:
    """A bare ``origin`` and a work clone on the feature branch, nothing of a run yet."""
    work, origin = root / "work", root / "origin.git"
    home = root / "home-build"
    home.mkdir(parents=True)
    dev = role_of(REPO_ROOT, "development")
    stg = role_of(REPO_ROOT, "staging")
    rel = role_of(REPO_ROOT, "release")

    def g(cwd: Path, *args: str) -> str:
        return real_git(cwd, *args, home=home)

    g(root, "init", "-q", "--bare", "-b", dev, str(origin))
    g(root, "init", "-q", "-b", dev, str(work))
    shutil.copytree(
        CREATOR_DIR,
        work / "src/superclaude/skills/sc-skill-creator-protocol",
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )
    if SCRIPT_UNDER_TEST:
        shutil.copyfile(
            SCRIPT_UNDER_TEST,
            work
            / "src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh",
        )
    (work / "src/superclaude/commands").mkdir(parents=True)
    put(work / "src/superclaude/commands/.gitkeep", "")
    (work / "src/superclaude/cli").mkdir(parents=True)
    shutil.copyfile(
        REPO_ROOT / "src/superclaude/cli/install_retired_data.py",
        work / "src/superclaude/cli/install_retired_data.py",
    )
    put(
        work / ".github/branch-roles.conf",
        (REPO_ROOT / ".github/branch-roles.conf").read_text(),
    )
    helper = work / ".claude/skills/sc-git-protocol/scripts"
    helper.mkdir(parents=True)
    for py in (SKILLS_SRC / "sc-git-protocol/scripts").glob("*.py"):
        shutil.copyfile(py, helper / py.name)
    stand_in = "# stand-in: the fake uv answers this call\n"
    put(
        work / ".claude/skills/sc-implement-protocol/scripts/archive_workspace.py",
        stand_in,
    )
    put(work / ".claude/skills/sc-workflow-protocol/scripts/remediate.py", stand_in)
    put(work / "Makefile", "lint-architecture:\n\t@true\n")
    put(work / ".gitignore", ".dev/skill-creator/\n")
    for name, text in START_FILES.items():
        put(work / name, text)
    other = work / ".dev/tasks/to-do" / OTHER_PKG
    put(other / "notes.md", "".join(f"line {i}\n" for i in range(1, 21)))
    g(work, "add", "-A")
    g(work, "commit", "-q", "-m", "seed")
    g(work, "remote", "add", "origin", str(origin))
    g(work, "branch", stg)
    g(work, "branch", rel)
    g(work, "push", "-q", "origin", dev, stg, rel)
    g(work, "fetch", "-q", "origin")
    g(work, "remote", "set-head", "origin", dev)
    g(work, "checkout", "-q", "-b", FEATURE)
    shutil.rmtree(home)


class Next(NamedTuple):
    wave: int
    folder: str


class Rehearsal:
    """One temporary test repository and the session that drives the script in it."""

    script_rel = "src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh"

    def __init__(self, root: Path, source: Path) -> None:
        self.root = root
        self.work = root / "work"
        self.origin = root / "origin.git"
        self.home = root / "home"
        self.bin = root / "bin"
        self.tmp = root / "tmp"
        self.git_log = root / "git-calls.log"
        self.uv_log = root / "uv-calls.log"
        self.uv_state = root / "uv-state.json"
        shutil.copytree(source / "work", self.work, symlinks=True)
        shutil.copytree(source / "origin.git", self.origin, symlinks=True)
        for d in (self.home, self.tmp, self.bin):
            d.mkdir(parents=True, exist_ok=True)
        real_git(
            self.work, "remote", "set-url", "origin", str(self.origin), home=self.home
        )
        for log in (self.git_log, self.uv_log):
            log.write_text("", encoding="utf-8")
        self.gh = FakeGh(self.bin, root)
        wrapper = self.bin / "git"
        wrapper.write_text(GIT_WRAPPER, encoding="utf-8")
        wrapper.chmod(0o755)
        uv = self.bin / "uv"
        uv.write_text(f"#!{sys.executable}\n{FAKE_UV_PY}", encoding="utf-8")
        uv.chmod(0o755)
        self.set_uv(gate=GATE_OK, print_state={"code": 0, "stdout": ""})
        self.dev = role_of(self.work, "development")
        self.stg = role_of(self.work, "staging")
        self.rel = role_of(self.work, "release")
        # run from a copy beside the repository: a test may remove the creator folder
        self.script = root / "creator.sh"
        shutil.copyfile(self.work / self.script_rel, self.script)
        self.verbs: list[str] = []
        self.results: list[tuple[str, Result]] = []
        self.standin_gh: list[list[str]] = []
        self.submit_calls: list[
            str
        ] = []  # every pr-submit call form the stand-in received
        self.run = ""
        self.pkg = PKG_ID
        self.name = NAME
        self.last_next = Next(0, "-")
        # what the stand-ins write; a test that rehearses another need replaces these
        self.task_map: dict[str, list[str]] = BUILD_TASKS
        self.contents: dict[str, str] = {}
        self.plan_text: str | None = None
        self.intake_text = INTAKE_TEXT
        self.merged_text = "# Merged requirements\n\nThe need.\n"
        self.spec = spec_text()
        self.reflect_report: str | None = None
        self.stand_in_calls: dict[str, int] = {}
        # the session's own meaning check of a wave (the extension chain): the link that is
        # missing, or None
        self.cover: Callable[[int], str | None] | None = None
        created = False
        meta_file = source / "meta.json"
        if meta_file.exists():
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
            self.run = meta["run"]
            created = meta["pr_created"]
            self.uv_state.write_text(json.dumps(meta["uv"]), encoding="utf-8")
        # no pull request exists until the pr-submit stand-in has created one
        self.gh.on(r"^pr list ", stdout="")
        self.gh.on(
            r"^pr create ", stdout=f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}\n"
        )
        self.gh.on(
            r"^pr list ",
            stdout=self.pr_row(),
            after=None if created else r"^pr create ",
        )

    # -- plumbing ---------------------------------------------------------

    def pr_row(self, state: str = "OPEN") -> str:
        url = f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}"
        return f"{PR_NUMBER}\t{state}\t{url}\t{FEATURE}\t{self.dev}\tfalse\n"

    def set_uv(self, **replies: dict) -> None:
        state = (
            json.loads(self.uv_state.read_text("utf-8"))
            if self.uv_state.exists()
            else {}
        )
        state.update(replies)
        self.uv_state.write_text(json.dumps(state), encoding="utf-8")

    def env(self, **extra: str) -> dict[str, str]:
        env = {
            **_env_base(self.home),
            "PATH": os.pathsep.join([str(self.bin), *_system_path()]),
            "TMPDIR": str(self.tmp),
            "REAL_GIT": str(GIT),
            "FAKE_GIT_LOG": str(self.git_log),
            "FAKE_ORIGIN_URL": FAKE_ORIGIN_URL,
            "FAKE_UV_LOG": str(self.uv_log),
            "FAKE_UV_STATE": str(self.uv_state),
            **self.gh.env(),
        }
        env.update(extra)
        return env

    def git(self, *args: str, check: bool = True) -> str:
        return real_git(self.work, *args, check=check, home=self.home)

    def wgit(
        self, *args: str, check: bool = True, env: dict[str, str] | None = None
    ) -> Result:
        """A git call through the wrapper (logged), as the session's plain git lines are."""
        res = subprocess.run(
            [str(self.bin / "git"), *args],
            cwd=self.work,
            env={**self.env(), **(env or {})},
            text=True,
            capture_output=True,
            stdin=subprocess.DEVNULL,
            timeout=120,
        )
        if check and res.returncode != 0:
            raise AssertionError(f"git {args} failed: {res.stderr}")
        return Result(res.stdout, res.stderr, res.returncode)

    def git_calls(self) -> list[list[str]]:
        text = self.git_log.read_text(encoding="utf-8")
        return [
            [a for a in ln.split("\x1f") if a != ""] for ln in text.splitlines() if ln
        ]

    def uv_calls(self) -> list[list[str]]:
        text = self.uv_log.read_text(encoding="utf-8")
        return [
            [a for a in ln.split("\x1f") if a != ""] for ln in text.splitlines() if ln
        ]

    def git_write_calls(self, start: int = 0) -> list[list[str]]:
        """Calls (after the first ``start`` ones) whose subcommand changes a repository."""
        writes = {
            "add",
            "commit",
            "push",
            "reset",
            "stash",
            "checkout",
            "restore",
            "rm",
            "mv",
            "clean",
        }
        return [c for c in self.git_calls()[start:] if c and c[0] in writes]

    def gh_writes(self) -> list[list[str]]:
        """Fake-gh calls that are neither a read (a pull request list) nor a stand-in call."""
        return [
            c
            for c in self.gh.calls()
            if c[:2] != ["pr", "list"] and c not in self.standin_gh
        ]

    def cr(
        self,
        *args: str,
        stdin: str | None = None,
        cwd: Path | None = None,
        env: dict[str, str] | None = None,
    ) -> Result:
        """Run one verb of the script (its shebang is not under test; bash runs it)."""
        assert str(cwd or self.work).startswith(str(self.root)), (
            "outside the temporary tree"
        )
        label = args[0] if args else "none"
        if "--at" in args:
            label += " --at " + args[args.index("--at") + 1]
        self.verbs.append(label)
        res = subprocess.run(
            [str(BASH), str(self.script), *args],
            cwd=cwd or self.work,
            env={**self.env(), **(env or {})},
            input=stdin,
            stdin=None if stdin is not None else subprocess.DEVNULL,
            text=True,
            capture_output=True,
            timeout=180,
        )
        result = Result(res.stdout, res.stderr, res.returncode)
        self.results.append((label, result))
        return result

    def say(self, verb: str, *args: str, **kw: str) -> Result:
        return self.cr(verb, "--run", self.run, *args, **kw)

    def last(self, label: str) -> Result:
        """The newest result of the verb ``label`` (as the verb list names it)."""
        return next(r for lab, r in reversed(self.results) if lab == label)

    def partial(self, rel: str) -> str:
        """Stage part of a tracked or new file: the index holds one version, the working
        tree a later one, so the path is in both diff name lists. Returns the staged text."""
        staged = self.read(rel) + "staged line\n"
        self.put(rel, staged)
        self.git("add", "--", rel)
        self.put(rel, staged + "later line\n")
        return staged

    def path(self, rel: str) -> Path:
        return self.work / rel

    def read(self, rel: str) -> str:
        return (self.work / rel).read_text(encoding="utf-8")

    def put(self, rel: str, text: str) -> None:
        put(self.work / rel, text)

    def status(self) -> str:
        return self.git("status", "--porcelain", "--untracked-files=all")

    def run_files(self) -> list[str]:
        base = self.work / ".dev" / "skill-creator"
        return (
            sorted(str(p.relative_to(base)) for p in base.rglob("*"))
            if base.exists()
            else []
        )

    # -- wave 0 -----------------------------------------------------------

    def wave0(
        self,
        desc: str = DESC,
        *,
        capture: str = "no",
        froms: tuple[str, ...] = (),
    ) -> Next | Result:
        """The verbs of wave 0: returns what ``next`` printed, or the refusing result."""
        from_args = [a for f in froms for a in ("--from", f)]
        res = self.cr("preflight", *from_args)
        if res.code:
            return res
        res = self.cr("open-run", "--capture", capture, *from_args, stdin=desc + "\n")
        if res.code:
            return res
        parts = res.line.split()
        assert parts[0] == "open-run:" and parts[2] in ("first", "rerun"), res.stdout
        self.run = parts[1]
        res = self.say("baseline")
        if res.code:
            return res
        res = self.say("stage-guard", "--at", "start")
        if res.code:
            return res
        self.last_next = self.next()
        return self.last_next

    def next(self) -> Next:
        res = self.say("next")
        assert res.code == 0, res.stderr
        _, wave, folder = res.line.split()
        return Next(int(wave), folder)

    # -- stand-ins --------------------------------------------------------

    def called(self, stand_in: str) -> None:
        self.stand_in_calls[stand_in] = self.stand_in_calls.get(stand_in, 0) + 1

    def write_intake(self) -> None:
        self.called("intake")
        self.put(f"{self.run}/intake.md", self.intake_text)

    def brainstorm(
        self,
        folder: str,
        status: str = "success",
        *,
        merged: bool = True,
        contract: bool = True,
        reason: str = "",
    ) -> None:
        self.called("brainstorm")
        d = self.path(folder)
        d.mkdir(parents=True, exist_ok=True)
        if contract:
            text = f"status: {status}\n"
            text += f"reason: {reason}\n" if reason else ""
            put(d / "return-contract.yaml", text)
        if merged:
            put(d / "merged-requirements.md", self.merged_text)

    def design(
        self, folder: str, worker_status: str = "succeeded", *, spec: str | None = None
    ) -> None:
        self.called("design")
        d = self.path(folder)
        d.mkdir(parents=True, exist_ok=True)
        put(d / "return-contract.yaml", f"worker_status: {worker_status}\n")
        put(d / f"{NAME}-spec.md", spec if spec is not None else self.spec)

    def workflow(
        self,
        folder: str,
        *,
        worker_status: str = "succeeded",
        reason: str = "",
        status: str = "success",
        reflect: str = "success",
        verdict: str | None = None,
        slug: str | None = None,
        package: bool = True,
    ) -> None:
        """The workflow stand-in: its contract, and a new package with plan and ledger."""
        self.called("workflow")
        d = self.path(folder)
        d.mkdir(parents=True, exist_ok=True)
        text = f"worker_status: {worker_status}\n"
        text += f"reason: {reason}\n" if reason else ""
        text += f"report_path: .dev/tasks/to-do/{self.pkg}/{self.pkg}.md\n"
        put(d / "return-contract.yaml", text)
        if not package:
            return
        pkg = self.path(f".dev/tasks/to-do/{self.pkg}")
        put(pkg / f"{self.pkg}.md", self.plan_text or package_plan(self.pkg))
        put(pkg / "source.md", "# The design spec of the sample\n")
        contract = (
            f"slug: {slug or self.pkg}\nstatus: {status}\nreflect_status: {reflect}\n"
        )
        contract += f"review_verdict: {verdict}\n" if verdict else ""
        if self.reflect_report:
            put(self.path(".dev/reflect/review.md"), self.reflect_report)
            contract += "reflect_report_path: .dev/reflect/review.md\n"
        elif reflect != "success":
            contract += "reflect_report_path: .dev/reflect/sample.md\n"
        put(pkg / "return-contract.yaml", contract)
        put(
            pkg / "progress.md",
            f"# implement ledger - source: ./{self.pkg}.md - created: 2026-12-01T00:00:00Z\n"
            f"PLAN: sha256={'0' * 64} source_sha256={'1' * 64}\n",
        )

    def pkg_dir(self) -> str:
        for loc in ("to-do", "done"):
            if self.path(f".dev/tasks/{loc}/{self.pkg}").is_dir():
                return f".dev/tasks/{loc}/{self.pkg}"
        raise AssertionError("the package folder is in neither location")

    def tree(self) -> str:
        """The whole working tree as a tree id, through a private index (implement's Q0)."""
        with tempfile.TemporaryDirectory(dir=self.tmp) as d:
            env = {**self.env(), "GIT_INDEX_FILE": str(Path(d) / "index")}
            for args in (["read-tree", "HEAD"], ["add", "-A"]):
                subprocess.run(
                    [str(GIT), *args],
                    cwd=self.work,
                    env=env,
                    check=True,
                    capture_output=True,
                )
            out = subprocess.run(
                [str(GIT), "write-tree"],
                cwd=self.work,
                env=env,
                check=True,
                capture_output=True,
                text=True,
            )
        return out.stdout.strip()

    def ledger(self, *lines: str) -> None:
        led = self.path(f"{self.pkg_dir()}/progress.md")
        with led.open("a", encoding="utf-8") as fh:
            for ln in lines:
                fh.write(ln + "\n")

    def build(
        self,
        *,
        tasks: int = 2,
        midtask: bool = False,
        final: str | None = "pass",
        archive: str | None = "done",
        stale: bool = False,
        blocked_last: bool = False,
        partial_stage: tuple[str, ...] = (),
        start_only: bool = False,
        hooks: dict[str, Callable[[], None]] | None = None,
        extra: tuple[str, ...] = (),
        claims: tuple[str, ...] = (),
        batch: bool = False,
        evidence: Callable[[], str] | None = None,
    ) -> None:
        """The implement stand-in: per task a start record with a real whole-tree snapshot,
        the product files and a ``complete`` record; then ``FINAL``, ``git add .dev/tasks``
        and the move of the package (or ``ARCHIVE: failed``). Called again, it resumes from
        the ledger: a complete task is skipped and a started task keeps its start record.
        ``start_only`` ends the last task right after its start record (a session cut off
        there); ``hooks`` maps a task to a call made after its files are written and before
        its ``complete`` record (a person's edit while the task runs); ``extra`` are more
        files the last task writes and records; ``claims`` are entries (a folder) the last
        task records in its ``files=`` field without writing them; ``evidence`` makes the
        text of the final evidence file in the package's ``artifacts/`` folder."""
        self.called("build")
        built: list[str] = []
        # implement writes every batch member's start record before any member edits
        if batch:
            led = self.read(f"{self.pkg_dir()}/progress.md")
            for i in range(1, tasks + 1):
                if f"T{i}: start sha=" not in led:
                    self.ledger(f"T{i}: start sha={self.tree()}")
        for i in range(1, tasks + 1):
            task = str(i)
            files = [*self.task_map[task], *(extra if i == tasks else ())]
            built += files
            led = self.read(f"{self.pkg_dir()}/progress.md")
            if f"T{task}: complete" in led:
                continue
            if not batch and f"T{task}: start sha=" not in led:
                self.ledger(f"T{task}: start sha={self.tree()}")
            if start_only and i == tasks:
                break
            for f in files:
                self.put(
                    f,
                    self.contents.get(
                        f, f"# task {task} of the sample build\nprint({task!r})\n"
                    ),
                )
                if f in partial_stage:  # the task itself leaves its file staged in part
                    self.partial(f)
            if hooks and task in hooks:
                hooks[task]()
            recorded = [*files, *(claims if i == tasks else ())]
            if blocked_last and i == tasks:
                self.ledger(
                    complete_line(task, recorded).replace(": complete", ": blocked", 1)
                )
            elif not (midtask and i == tasks):
                self.ledger(complete_line(task, recorded))
        if evidence is not None:
            self.put(f"{self.pkg_dir()}/artifacts/final.md", evidence())
        if final:
            self.ledger(
                f"FINAL: {final} evidence=./artifacts/final.md:1 state={DIGEST}"
            )
            self.set_uv(
                print_state={
                    "code": 0,
                    "stdout": json.dumps(
                        {"status": "state", "state": DIGEST, "files": built}
                    )
                    + "\n",
                }
            )
        if stale:
            self.ledger("T2: Ruling: a later record - none - none")
        self.git("add", ".dev/tasks")
        if final == "pass" and archive == "done":
            self.ledger(f"ARCHIVE: start id={self.pkg} token=abc123")
            done = self.path(".dev/tasks/done")
            done.mkdir(parents=True, exist_ok=True)
            shutil.move(
                str(self.path(f".dev/tasks/to-do/{self.pkg}")), str(done / self.pkg)
            )
        elif final == "pass" and archive == "failed":
            self.ledger(
                f"ARCHIVE: failed id={self.pkg} token=abc123 reason=E-ARCHIVE-MOVE"
            )

    def pr_log(
        self,
        folder: str,
        terminal: str | None = "terminal_clean",
        *,
        reason: str | None = None,
        number: int = PR_NUMBER,
        run_id: str = "run-a",
        start: str = "2026-12-22T10:00:00Z",
        repo: str = REPO_SLUG,
        head: str = FEATURE,
        sha: str | None = None,
        stamped: bool = True,
        then: tuple[tuple[str, str | None], ...] = (),
    ) -> Path:
        """A pr-submit run log fixture: events, and the terminal event unless ``None``.
        ``repo``, ``head`` and ``sha`` (the revision of the push event) let a person-run
        fixture differ in one way; ``stamped=False`` writes null timestamps; ``then`` are
        events (type, reason) that follow the terminal event."""
        commit = sha or self.git("rev-parse", "HEAD")
        pr = {
            "repo": repo,
            "number": number,
            "url": f"https://github.com/{repo}/pull/{number}",
            "base": self.dev,
            "head": head,
        }
        events = [
            ("run_started", start, {}, {}),
            ("push_completed", "2026-12-22T10:01:00Z", {"target_sha": commit}, {}),
        ]
        if terminal:
            extra = {"reason": reason} if reason else {}
            events.append((terminal, "2026-12-22T10:05:00Z", {}, extra))
        for k, (etype, why) in enumerate(then):
            events.append(
                (
                    etype,
                    f"2026-12-22T10:0{6 + k}:00Z",
                    {},
                    {"reason": why} if why else {},
                )
            )
        lines = []
        for i, (etype, ts, payload, top) in enumerate(events, 1):
            lines.append(
                json.dumps(
                    {
                        "event_id": f"e{i}",
                        "event_type": etype,
                        "timestamp": ts if stamped else None,
                        "run_id": run_id,
                        "pr": pr,
                        "payload": payload,
                        **top,
                    }
                )
            )
        log = self.path(folder) / f"monitor-run-{number}.jsonl"
        put(log, "\n".join(lines) + "\n")
        return log

    def submit_form(self, kind: str, **values: object) -> str:
        """One of the three pr-submit call forms of the text block of ``refs/submit.md``
        (``create``, ``attach``, ``resume``), with the values written out; recorded."""
        text = self.read(
            "src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md"
        )
        block = text.split("```text", 1)[1].split("```", 1)[0]
        forms = [
            ln.strip()
            for ln in block.splitlines()
            if ln.strip().startswith("Skill sc:pr-submit")
        ]
        assert len(forms) == 3, forms
        form = forms["create attach resume".split().index(kind)]
        for key, value in {
            "<development-branch>": self.dev,
            "<branch>": FEATURE,
            "<title>": "t",
            "<body>": "b",
            "<F>": values.get("folder", ""),
            "<N>": values.get("number", ""),
            "<log>": values.get("log", ""),
        }.items():
            form = form.replace(key, str(value))
        form = form.replace('"t"', "t").replace('"b"', "b")
        self.submit_calls.append(form)
        return form

    def pr_attach(
        self, folder: str, terminal: str | None = "terminal_clean", **kw: object
    ) -> Path:
        """The pr-submit stand-in on the attach form: the pull request exists, so there is
        no ``gh pr create``; it writes the log of its run."""
        self.called("pr-submit")
        self.submit_form("attach", folder=folder, number=PR_NUMBER)
        return self.pr_log(folder, terminal, **kw)  # type: ignore[arg-type]

    def pr_resume(
        self,
        log: str,
        terminal: str | None = "terminal_clean",
        reason: str | None = None,
    ) -> None:
        """The pr-submit stand-in on the resume form: it appends the run's terminal event."""
        self.called("pr-submit")
        self.submit_form("resume", log=log)
        path = self.path(log)
        rows = [json.loads(ln) for ln in path.read_text("utf-8").splitlines() if ln]
        if terminal:
            event = {
                **rows[-1],
                "event_id": f"e{len(rows) + 1}",
                "event_type": terminal,
                "timestamp": "2026-12-22T10:05:00Z",
                "payload": {},
            }
            if reason:
                event["reason"] = reason
            rows.append(event)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")

    def pr_submit(
        self, folder: str, terminal: str | None = "terminal_clean", **kw: object
    ) -> Path:
        """The pr-submit stand-in on a create form: one fake ``gh pr create``, then the log."""
        self.called("pr-submit")
        self.submit_form("create", folder=folder)
        call = [
            "pr", "create", "--repo", REPO_SLUG, "--base", self.dev, "--head", FEATURE,
            "--title", "t", "--body", "b",
        ]  # fmt: skip
        self.standin_gh.append(call)
        res = subprocess.run(
            [str(self.bin / "gh"), *call],
            cwd=self.work,
            env=self.env(),
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
        )
        assert res.returncode == 0, res.stderr
        return self.pr_log(folder, terminal, **kw)  # type: ignore[arg-type]

    # -- the four git lines of refs/submit.md -----------------------------

    def stage_list(self) -> list[str]:
        out: list[str] = []
        on = False
        for ln in self.read(f"{self.run}/stage.txt").splitlines():
            if ln.endswith(":") and not ln.startswith("- "):
                on = ln == "stage:"
            elif on and ln.startswith("- "):
                out.append(ln[2:])
        return out

    def git_lines(self) -> list[list[str]]:
        """The four git lines, read from the fenced block of ``refs/submit.md``, with the
        run's values written out."""
        text = self.read(
            "src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md"
        )
        block = (
            text.split("## The four git lines", 1)[1]
            .split("```bash", 1)[1]
            .split("```", 1)[0]
        )
        key = self.run.rsplit("/", 1)[1]
        branch = self.git("symbolic-ref", "--short", "HEAD")
        lines = []
        for raw in block.strip().splitlines():
            raw = raw.replace("<each path of the stage list, written out>", "@@STAGE@@")
            argv: list[str] = []
            for tok in shlex.split(raw):
                if tok == "@@STAGE@@":
                    argv += self.stage_list()
                else:
                    argv.append(
                        tok.replace("<x>", NAME)
                        .replace("<key>", key)
                        .replace("<branch>", branch)
                    )
            assert argv[0] == "git"
            lines.append(argv[1:])
        assert len(lines) == 4, lines
        return lines

    # -- the waves, as the session plays them ------------------------------

    def refused(self, res: Result) -> bool:
        return res.code != 0

    def do_wave(self, n: int, *, rerun: bool = False, **kw: object) -> Result | None:
        """Play wave ``n`` with its stand-ins; the refusing result of the first verb that
        does not succeed, else ``None``. A rerun adds the checks the table of the resume
        section lists for it."""
        res = getattr(self, f"_wave{n}")(rerun, **kw)
        return res if res is not None or n == 5 else self.covered(n)

    def covered(self, n: int) -> Result | None:
        """The stop of the session when the meaning of wave ``n`` is not covered, before it
        goes on: ``E-SKC-STEP-FAILED`` naming the wave and the missing link."""
        link = self.cover(n) if self.cover else None
        if link is None:
            return None
        return Result(f"coverage: refused E-SKC-STEP-FAILED {n} {link}\n", "", 1)

    def recheck(self, upto: int) -> Result | None:
        """On a rerun or a transfer the saved evidence of every finished wave is read again."""
        for n in range(1, upto + 1):
            stop = self.covered(n)
            if stop is not None:
                return stop
        return None

    def _name_check(self) -> Result:
        return self.say("name-check", "--name", self.name)

    def _folder(self, rerun: bool) -> str:
        """The folder the callee of this wave uses: what ``next`` printed in wave 0 on a
        rerun, else a new ``next`` call (the session asks after the wave before)."""
        return self.last_next.folder if rerun else self.next().folder

    def _wave1(self, rerun: bool, **kw: object) -> Result | None:
        self.write_intake()
        res = self._name_check()
        return res if res.code else None

    def _wave2(self, rerun: bool, **kw: object) -> Result | None:
        if rerun:
            res = self._name_check()
            if res.code:
                return res
        folder = self._folder(rerun)
        self.brainstorm(folder, **kw)  # type: ignore[arg-type]
        res = self.say("wave-check", "--wave", "2")
        return res if res.code else None

    def _wave3(self, rerun: bool, **kw: object) -> Result | None:
        if rerun:
            res = self._name_check()
            if res.code:
                return res
        folder = self._folder(rerun)
        self.put(f"{self.run}/design-input.md", "Status: complete\n\n# Design input\n")
        self.design(folder, **kw)  # type: ignore[arg-type]
        res = self.say("wave-check", "--wave", "3")
        return res if res.code else None

    def _wave4(self, rerun: bool, **kw: object) -> Result | None:
        if rerun and self.last_next.folder == "-":
            # the saved package identity is unresolved: the stop is the proof's own line;
            # no name check, no staging check, no new plan
            res = self.say("wave-check", "--wave", "4")
            return res if res.code else None
        if rerun:
            res = self._name_check()
            if res.code:
                return res
        res = self.say("stage-guard", "--at", "plan")
        if res.code:
            return res
        folder = self._folder(rerun)
        self.workflow(folder, **kw)  # type: ignore[arg-type]
        res = self.say("wave-check", "--wave", "4")
        return res if res.code else None

    def _wave5(self, rerun: bool, **kw: object) -> Result | None:
        res = self.say("build-check")
        if res.code:
            return res
        res = self.say("stage-guard", "--at", "build")
        if res.code:
            return res
        first = not self.path(f"{self.run}/before-build.txt").exists()
        res = self.say("snapshot", "--at", "before-build" if first else "attempt-start")
        if res.code:
            return res
        self.build(**kw)  # type: ignore[arg-type]
        res = self.say("snapshot", "--at", "attempt-end")
        if res.code:
            return res
        res = self.say("wave-check", "--wave", "5")
        if res.code:
            return res
        stop = self.covered(5)  # before after-build.txt: nothing goes on to publication
        if stop is not None:
            return stop
        res = self.say("snapshot", "--at", "after-build")
        return res if res.code else None

    def _wave6(self, rerun: bool, **kw: object) -> Result | None:
        key = self.run.rsplit("/", 1)[1]
        if not self.path(f"{self.run}/commit.md").exists():
            res = self.say("stage-plan", "--plan-id", self.pkg, "--key", key)
            if res.code:
                return res
            adopt = res.line.startswith("stage-plan: adopt")
            res = self.say("stage-guard", "--at", "commit")
            if res.code:
                return res
            if not adopt:
                for argv in self.git_lines()[:3]:
                    self.wgit(*argv)
            res = self.say(
                "record-commit", "--key", key, *(["--adopt"] if adopt else [])
            )
            if res.code:
                return res
        res = self.say("gate")
        if res.code:
            return res
        res = self.say("push-check")
        if res.code:
            return res
        if res.line.startswith("push-check: needed"):
            self.wgit(*self.git_lines()[3])
        res = self.say("record-push")
        return res if res.code else None

    def _wave7(self, rerun: bool, **kw: object) -> Result | None:
        res = self.say("pr-lookup")
        if res.code:
            return res
        words = res.line.split()
        if words[1] == "create":
            self.pr_submit(words[2], **kw)  # type: ignore[arg-type]
        elif words[1] == "attach":
            self.pr_attach(words[3], **kw)  # type: ignore[arg-type]
        elif words[1] == "resume":
            self.pr_resume(words[2], **kw)  # type: ignore[arg-type]
        elif words[1] == "done":
            return None
        res = self.say("wave-check", "--wave", "7")
        if res.code:
            return res
        res = self.say("pr-lookup")
        return res if res.code else None

    def attempt(self, *, end: bool = True, **kw: object) -> None:
        """One build attempt as the session plays it: the checks and the start snapshot of
        wave 5 (``before-build`` for the first attempt, ``attempt-start`` after it), the
        stand-in build, and, when ``end`` is true, the end record. ``end=False`` is a session
        that was cut off: nothing is recorded after the build. A STOP of implement is
        ``final=None, archive=None`` with the tasks that finished."""
        first = not self.path(f"{self.run}/before-build.txt").exists()
        for args in (
            ("build-check",),
            ("stage-guard", "--at", "build"),
            ("snapshot", "--at", "before-build" if first else "attempt-start"),
        ):
            res = self.say(*args)
            assert res.code == 0, res.stdout
        self.build(**kw)  # type: ignore[arg-type]
        if end:
            res = self.say("snapshot", "--at", "attempt-end")
            assert res.code == 0, res.stdout

    def stopped_build(self, tasks: int = 1) -> None:
        """A first build attempt that ended on a STOP of implement after ``tasks`` tasks:
        the session ran its checks and the start snapshot, the stand-in left no ``FINAL``,
        and the session recorded the end of the attempt."""
        self.attempt(tasks=tasks, final=None, archive=None)

    def reach(self, n: int) -> None:
        """The state of a run whose waves 1 to ``n - 1`` are finished (wave 0 ran)."""
        nxt = self.wave0()
        assert isinstance(nxt, Next), nxt
        for w in range(1, n):
            res = self.do_wave(w)
            assert res is None, f"wave {w}: {res.stdout if res else ''}"
        self.verbs.clear()

    def rerun(
        self, desc: str = DESC, **kw: object
    ) -> tuple[Next | Result, Result | None]:
        """A rerun of the same line: wave 0, then the first unfinished wave as the table
        'What a rerun checks, wave by wave' says. Returns what ``next`` printed (or the
        refusing result of wave 0) and the refusing result of the wave, if any. ``kw`` go to
        the stand-in of that wave (for example ``tasks=3`` for a plan of three tasks)."""
        nxt = self.wave0(desc)
        if not isinstance(nxt, Next):
            return nxt, None
        if nxt.wave in range(1, 8):
            return nxt, self.do_wave(nxt.wave, rerun=True, **kw)
        return nxt, None

    def save(self, dest: Path) -> None:
        dest.mkdir(parents=True)
        shutil.copytree(self.work, dest / "work", symlinks=True)
        shutil.copytree(self.origin, dest / "origin.git", symlinks=True)
        uv = json.loads(self.uv_state.read_text(encoding="utf-8"))
        created = any(c[:2] == ["pr", "create"] for c in self.gh.calls())
        meta = {"run": self.run, "uv": uv, "pr_created": created}
        (dest / "meta.json").write_text(json.dumps(meta), encoding="utf-8")


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

_STATES: dict[int, Path] = {}


@pytest.fixture(scope="session")
def template_root(tmp_path_factory: pytest.TempPathFactory) -> Path:
    root = tmp_path_factory.mktemp("skc-template")
    build_template(root)
    return root


@pytest.fixture
def make(
    tmp_path: Path, template_root: Path, tmp_path_factory: pytest.TempPathFactory
) -> Iterator[Callable[..., Rehearsal]]:
    """``make()`` is a fresh rehearsal repository; ``make(wave=n)`` one whose waves 1 to
    n - 1 are finished (built once per process, then copied). On exit every rehearsal is
    checked: the fake ``gh`` shows no write call."""
    made: list[Rehearsal] = []

    def factory(wave: int | None = None) -> Rehearsal:
        root = tmp_path / f"rep{len(made)}"
        if wave is None:
            rep = Rehearsal(root, template_root)
        else:
            if wave not in _STATES:
                builder = Rehearsal(
                    tmp_path_factory.mktemp(f"skc-build{wave}"), template_root
                )
                builder.reach(wave)
                _STATES[wave] = tmp_path_factory.mktemp(f"skc-state{wave}") / "state"
                builder.save(_STATES[wave])
            rep = Rehearsal(root, _STATES[wave])
        made.append(rep)
        return rep

    yield factory
    for rep in made:
        assert rep.gh_writes() == [], (
            f"the script made a gh write call: {rep.gh_writes()}"
        )


# ---------------------------------------------------------------------------
# Wave 0: the run folder, the refusals before any write, the written-once records
# ---------------------------------------------------------------------------

W0 = ["preflight", "open-run", "baseline", "stage-guard --at start", "next"]
OTHER_FILE = f".dev/tasks/to-do/{OTHER_PKG}/notes.md"
# The one branch name a test types: the case value of the design's refusal test. It is in
# the shared protected-branch list and in no role of the roles file, so a refusal of it can
# only come from the copy of that list (the test also removes it there to show that).
LISTED_ONLY_BRANCH = "main"


def refusal(res: Result, verb: str, expect: str) -> None:
    """One stdout line ``<verb>: refused <expect>...`` and exit 1."""
    assert res.code == 1, (res.stdout, res.stderr)
    assert len(res.lines) == 1, res.stdout
    assert res.line.startswith(f"{verb}: refused {expect}"), res.stdout


def opened(res: Result, kind: str) -> str:
    """The run folder an ``open-run`` line names; ``kind`` is first or rerun."""
    words = res.line.split()
    assert res.code == 0 and words[0] == "open-run:" and words[2] == kind, res.stdout
    return words[1]


def test_open_run_finds_the_same_folder_for_the_same_line(make):
    rep = make()

    def open_run(desc: str, *flags: str) -> Result:
        return rep.cr("open-run", *flags, stdin=desc)

    run = opened(open_run("Make A Thing\n", "--capture", "no"), "first")
    assert run.startswith(".dev/skill-creator/") and not run.endswith("/")
    # other spacing and other capitals: the same folder
    again = open_run("  make   a\tTHING \n\n", "--capture", "no")
    assert opened(again, "rerun") == run
    # one changed word: a new folder, the old one untouched
    other = opened(open_run("make a new thing", "--capture", "no"), "first")
    assert other != run
    # --capture --from a and --from a are the same run, and so are the forms of the path
    with_from = opened(
        open_run("read the notes", "--capture", "yes", "--from", "notes.md"), "first"
    )
    for form in ("notes.md", "./notes.md", str(rep.path("notes.md"))):
        res = open_run("read the notes", "--capture", "no", "--from", form)
        assert opened(res, "rerun") == with_from
    # another list of files, and no file at all, are other runs
    two = open_run(
        "read the notes",
        "--capture",
        "yes",
        "--from",
        "notes.md",
        "--from",
        "notes2.md",
    )
    assert opened(two, "first") not in (run, with_from)
    bare = open_run("read the notes", "--capture", "yes")
    assert opened(bare, "first") not in (run, with_from)
    # a preflight.md that holds another command line under the same key: a collision
    pf = rep.path(f"{run}/preflight.md")
    pf.write_text(
        pf.read_text(encoding="utf-8").replace(
            "description: make a thing", "description: make another thing"
        ),
        encoding="utf-8",
    )
    refusal(
        open_run("make a thing", "--capture", "no"),
        "open-run",
        "E-SKC-RUN-FOLDER key_collision",
    )
    # a rerun on another branch names the first branch
    rep.git("checkout", "-q", "-b", "feature/other")
    res = open_run("make a new thing", "--capture", "no")
    refusal(res, "open-run", "E-SKC-BRANCH branch_changed")
    assert FEATURE in res.line
    assert rep.git_write_calls() == []


class PreCase(NamedTuple):
    setup: Callable[[Rehearsal], tuple[str, tuple[str, ...], Path | None]]
    expect: str
    after: Callable[[Rehearsal], None] | None = None


def _checkout(branch_of: Callable[[Rehearsal], str]):
    def setup(rep: Rehearsal):
        rep.git("checkout", "-q", branch_of(rep))
        return "preflight", (), None

    return setup


def _edit(fn: Callable[[Rehearsal], None]):
    def setup(rep: Rehearsal):
        fn(rep)
        return "preflight", (), None

    return setup


def _from(make_arg: Callable[[Rehearsal], str]):
    def setup(rep: Rehearsal):
        return "preflight", ("--from", make_arg(rep)), None

    return setup


def _not_a_checkout(rep: Rehearsal):
    plain = rep.root / "plain"
    plain.mkdir()
    return "preflight", (), plain


def _detach(rep: Rehearsal):
    rep.git("checkout", "-q", "--detach")
    return "preflight", (), None


def _long_file(rep: Rehearsal) -> str:
    put(rep.root / "long.txt", "line\n" * 2001)
    return str(rep.root / "long.txt")


def _big_file(rep: Rehearsal) -> str:
    put(rep.root / "big.txt", "x" * 1_048_577)
    return str(rep.root / "big.txt")


def _symlinked_run_folder(rep: Rehearsal):
    elsewhere = rep.root / "elsewhere"
    elsewhere.mkdir()
    (rep.work / ".dev" / "skill-creator").symlink_to(elsewhere)
    return "open-run", ("--capture", "no"), None


def _nothing_written_through_the_link(rep: Rehearsal) -> None:
    assert (rep.work / ".dev" / "skill-creator").is_symlink()
    assert list((rep.root / "elsewhere").iterdir()) == []


def _main_comes_from_the_copied_list(rep: Rehearsal) -> None:
    """Remove the branch from the copy of the shared list: the same checkout now passes,
    so the refusal came from that copy and from no typed name in the script."""
    rules = rep.path(".claude/skills/sc-git-protocol/scripts/vcs_rules.py")
    text = rules.read_text(encoding="utf-8")
    assert f'"{LISTED_ONLY_BRANCH}", ' in text
    rules.write_text(text.replace(f'"{LISTED_ONLY_BRANCH}", ', "", 1), encoding="utf-8")
    res = rep.cr("preflight")
    assert res.code == 0 and res.line == "preflight: ok", res.stdout


PREFLIGHT_CASES: dict[str, PreCase] = {
    "not-a-checkout": PreCase(_not_a_checkout, "E-SKC-NOT-IRONCLAUDE not_a_checkout"),
    "no-skills-folder": PreCase(
        _edit(lambda r: shutil.rmtree(r.path("src/superclaude/skills"))),
        "E-SKC-NOT-IRONCLAUDE no_skills_folder",
    ),
    "no-commands-folder": PreCase(
        _edit(lambda r: shutil.rmtree(r.path("src/superclaude/commands"))),
        "E-SKC-NOT-IRONCLAUDE no_commands_folder",
    ),
    "no-lint-architecture-line": PreCase(
        _edit(lambda r: r.put("Makefile", "all:\n\t@true\n")),
        "E-SKC-NOT-IRONCLAUDE no_lint_architecture_line",
    ),
    "roles-file-missing": PreCase(
        _edit(lambda r: r.path(".github/branch-roles.conf").unlink()),
        "E-SKC-NOT-IRONCLAUDE roles_file",
    ),
    "roles-file-lacks-a-role": PreCase(
        _edit(
            lambda r: r.put(
                ".github/branch-roles.conf",
                "[roles]\n\tdevelopment = a\n\trelease = b\n",
            )
        ),
        "E-SKC-NOT-IRONCLAUDE roles_file",
    ),
    "protected-list-unreadable": PreCase(
        _edit(lambda r: shutil.rmtree(r.path(".claude/skills/sc-git-protocol"))),
        "E-SKC-NOT-IRONCLAUDE protected_list",
    ),
    "detached-head": PreCase(_detach, "E-SKC-BRANCH detached_head"),
    "release-branch": PreCase(_checkout(lambda r: r.rel), "E-SKC-BRANCH role_branch"),
    "development-branch": PreCase(
        _checkout(lambda r: r.dev), "E-SKC-BRANCH role_branch"
    ),
    "staging-branch": PreCase(_checkout(lambda r: r.stg), "E-SKC-BRANCH role_branch"),
    "listed-only-branch": PreCase(
        _edit(lambda r: r.git("checkout", "-q", "-b", LISTED_ONLY_BRANCH)),
        "E-SKC-BRANCH protected_branch",
        _main_comes_from_the_copied_list,
    ),
    # git allows ; in a branch name, and the session types the branch into a git line
    "unsafe-branch-name": PreCase(
        _edit(lambda r: r.git("checkout", "-q", "-b", FEATURE + ";x")),
        "E-SKC-BRANCH unsafe_name",
    ),
    "from-file-missing": PreCase(
        _from(lambda r: "no-such-file.md"), "E-SKC-FROM-MISSING not_a_readable_file"
    ),
    "from-is-a-folder": PreCase(
        _from(lambda r: "src"), "E-SKC-FROM-MISSING not_a_readable_file"
    ),
    "from-over-2000-lines": PreCase(
        _from(_long_file), "E-SKC-FROM-MISSING too_many_lines"
    ),
    "from-over-1-mb": PreCase(_from(_big_file), "E-SKC-FROM-MISSING too_many_bytes"),
    "template-missing-from-both-copies": PreCase(
        _edit(
            lambda r: r.path(
                "src/superclaude/skills/sc-skill-creator-protocol/templates/run/intake.md"
            ).unlink()
        ),
        "E-SKC-TEMPLATE-MISSING templates/run/intake.md",
    ),
    "symlinked-run-folder": PreCase(
        _symlinked_run_folder,
        "E-SKC-RUN-FOLDER symlink .dev/skill-creator",
        _nothing_written_through_the_link,
    ),
}


@pytest.mark.parametrize("case", list(PREFLIGHT_CASES))
def test_preflight_refuses_before_any_write(make, case):
    rep = make()
    c = PREFLIGHT_CASES[case]
    verb, args, cwd = c.setup(rep)
    res = rep.cr(
        verb,
        *args,
        cwd=cwd,
        stdin="make a sample skill\n" if verb == "open-run" else None,
    )
    refusal(res, verb, c.expect)
    # nothing was written: no run folder content, no staging, no commit, no gh call
    assert rep.run_files() == []
    assert rep.git_write_calls() == []
    assert rep.gh.calls() == []
    if c.after:
        c.after(rep)


def test_baseline_and_snapshots_are_written_once(make):
    rep = make()
    assert isinstance(rep.wave0(), Next)
    run = rep.run
    assert rep.last("baseline").line == "baseline: written 0"

    def edit() -> None:
        with rep.path("notes.md").open("a", encoding="utf-8") as fh:
            fh.write("an edit between the two calls\n")

    first = rep.path(f"{run}/baseline.txt").read_bytes()
    edit()
    assert rep.say("baseline").line == "baseline: kept"
    assert rep.path(f"{run}/baseline.txt").read_bytes() == first
    # the four points, each followed by its own second call (attempt 1 ends, attempt 2 starts)
    for point, name in (
        ("before-build", "before-build.txt"),
        ("attempt-end", "build-1-end.txt"),
        ("attempt-start", "build-2-start.txt"),
        ("after-build", "after-build.txt"),
    ):
        res = rep.say("snapshot", "--at", point)
        assert res.code == 0 and res.line.startswith(
            f"snapshot: written {run}/{name} "
        ), res.stdout
        saved = rep.path(f"{run}/{name}").read_bytes()
        edit()
        res = rep.say("snapshot", "--at", point)
        assert res.line == f"snapshot: kept {run}/{name}", res.stdout
        assert rep.path(f"{run}/{name}").read_bytes() == saved
    assert rep.git_write_calls() == []
    # an attempt that did run (its ledger grew) and was cut off is followed by a new attempt
    rep = make(wave=5)
    for args in (
        ("build-check",),
        ("stage-guard", "--at", "build"),
        ("snapshot", "--at", "before-build"),
    ):
        assert rep.say(*args).code == 0
    rep.build(
        tasks=1, final=None, archive=None
    )  # no end record: the session was cut off
    res = rep.say("snapshot", "--at", "attempt-start")
    assert res.line.startswith(f"snapshot: written {rep.run}/build-2-start.txt "), (
        res.stdout
    )


# ---------------------------------------------------------------------------
# The first unfinished wave, from the proof files
# ---------------------------------------------------------------------------

NEXT_FOLDER = {
    1: "-",
    2: "brainstorm",
    3: "design",
    4: "workflow",
    5: "-",
    6: "-",
    7: "pr-submit",
    8: "-",
}


def _next_missing(wave: int):
    def setup(make):
        rep = make(wave=wave)
        return rep, wave, NEXT_FOLDER[wave]

    return setup


def _next_failed(wave: int, folder: str, fail: Callable[[Rehearsal], object]):
    def setup(make):
        rep = make(wave=wave)
        fail(rep)
        return rep, wave, folder

    return setup


def _gate_refused(rep: Rehearsal):
    rep.set_uv(gate=GATE_REFUSED)
    return rep.do_wave(6)


def _package_case(change: Callable[[Rehearsal], None], wave: int):
    def setup(make):
        rep = make(wave=6)
        change(rep)
        return rep, wave, "-"

    return setup


def _in_both_locations(rep: Rehearsal) -> None:
    shutil.copytree(
        rep.path(f".dev/tasks/done/{PKG_ID}"), rep.path(f".dev/tasks/to-do/{PKG_ID}")
    )
    rep.git("add", ".dev/tasks")  # both folders staged in full: no partial staging


def _in_neither_location(rep: Rehearsal) -> None:
    shutil.rmtree(rep.path(f".dev/tasks/done/{PKG_ID}"))


def _contract_names_another_package(rep: Rehearsal) -> None:
    contract = rep.path(f".dev/tasks/done/{PKG_ID}/return-contract.yaml")
    contract.write_text(
        contract.read_text(encoding="utf-8").replace(
            f"slug: {PKG_ID}", "slug: TASK-WF-other-1"
        ),
        encoding="utf-8",
    )


def _archive_blocked(make):
    rep = make(wave=5)
    assert rep.do_wave(5, archive="failed") is None
    return rep, 6, "-"


NEXT_CASES = {
    **{f"wave{w}": _next_missing(w) for w in range(1, 9)},
    "wave2-brainstorm-failed": _next_failed(
        2,
        "brainstorm-2",
        lambda r: r.brainstorm(f"{r.run}/brainstorm", "failed", reason="x"),
    ),
    "wave3-design-failed": _next_failed(
        3, "design-2", lambda r: r.design(f"{r.run}/design", "failed")
    ),
    "wave4-package-failed": _next_failed(
        4, "workflow-2", lambda r: r.do_wave(4, status="failed")
    ),
    "wave5-final-issues": _next_failed(
        5, "-", lambda r: r.do_wave(5, final="issues", archive=None)
    ),
    "wave6-gate-refused": _next_failed(6, "-", _gate_refused),
    "wave7-halted": _next_failed(
        7,
        "-",
        lambda r: r.do_wave(
            7, terminal="terminal_halted", reason="needs_human_decision"
        ),
    ),
    "wave7-no-terminal-event": _next_failed(
        7, "pr-submit", lambda r: r.do_wave(7, terminal=None)
    ),
    "archived-success": _package_case(lambda r: None, 6),
    "archive-blocked": _archive_blocked,
    "package-in-both-locations": _package_case(_in_both_locations, 4),
    "package-in-neither-location": _package_case(_in_neither_location, 4),
    "package-contract-names-another-id": _package_case(
        _contract_names_another_package, 4
    ),
}


@pytest.mark.parametrize("case", list(NEXT_CASES))
def test_next_wave_from_proof_files(make, case):
    rep, wave, folder = NEXT_CASES[case](make)
    run = rep.run
    before = tree_digest(rep.path(".dev/tasks"))
    res = rep.say("next")
    expect_folder = folder if folder == "-" else f"{run}/{folder}"
    assert res.code == 0 and res.line == f"next: {wave} {expect_folder}", res.stdout
    # next only reads
    assert tree_digest(rep.path(".dev/tasks")) == before
    if case == "wave1":
        # The script prints wave 1's unfinished states as `refused ... E-SKC-STEP-FAILED
        # <status>`, though the design's table says an unfinished intake "is continued,
        # not failed" (row 1 of the table 'When a wave counts as finished'). It implements
        # that row through `next`: the line is only the "not finished" signal that `next`
        # reads, and `next` answers wave 1 each time, so the session continues the intake
        # in place and no stop is printed. What the script prints is pinned here.
        intake = f"{run}/intake.md"
        template = (
            "src/superclaude/skills/sc-skill-creator-protocol/templates/run/intake.md"
        )
        for text, status in (
            (None, "no_intake"),
            (rep.read(template), "intake_unfinished"),
            (INTAKE_TEXT.replace("Rating: Medium", "Rating: Huge"), "complexity_lines"),
        ):
            if text is not None:
                rep.put(intake, text)
            res = rep.say("wave-check", "--wave", "1")
            refusal(res, "wave-check", f"1 E-SKC-STEP-FAILED {status}")
            assert rep.say("next").line == "next: 1 -"
    if case in ("archived-success", "archive-blocked"):
        # publication is pending: wave 6, with no intake, name check, replanning or rebuilding
        contract = rep.read(f"{run}/workflow/return-contract.yaml")
        assert f"report_path: .dev/tasks/to-do/{PKG_ID}/{PKG_ID}.md" in contract
        assert rep.run_files().count("workflow-2") == 0
    if case.startswith("package-"):
        # an identity that cannot be resolved stops at wave 4: nothing is written, the name is
        # not checked and nothing is planned again
        rep.verbs.clear()
        nxt, stop = rep.rerun()
        assert isinstance(nxt, Next) and nxt.wave == 4 and stop is not None
        assert stop.line.startswith(
            "wave-check: refused 4 E-SKC-STEP-FAILED package_"
        ), stop.stdout
        assert rep.verbs == [*W0, "wave-check"]
        assert not rep.path(f"{run}/workflow-2").exists()
        assert tree_digest(rep.path(".dev/tasks")) == before


# ---------------------------------------------------------------------------
# What a rerun checks, wave by wave
# ---------------------------------------------------------------------------

RERUN_VERBS = {
    0: W0,
    1: [*W0, "name-check"],
    2: [*W0, "name-check", "wave-check"],
    3: [*W0, "name-check", "wave-check"],
    4: [*W0, "name-check", "stage-guard --at plan", "wave-check"],
    5: [
        *W0,
        "build-check",
        "stage-guard --at build",
        "snapshot --at before-build",
        "snapshot --at attempt-end",
        "wave-check",
        "snapshot --at after-build",
    ],
    6: [
        *W0,
        "stage-plan",
        "stage-guard --at commit",
        "record-commit",
        "gate",
        "push-check",
        "record-push",
    ],
    7: [*W0, "pr-lookup", "wave-check", "pr-lookup"],
    8: W0,
}


@pytest.mark.parametrize("wave", range(0, 9))
def test_rerun_checks_per_wave(make, wave):
    if wave == 0:
        rep = make()
        res = rep.cr(
            "open-run", "--capture", "no", stdin=DESC + "\n"
        )  # cut off before the baseline
        rep.run = opened(res, "first")
        assert not rep.path(f"{rep.run}/baseline.txt").exists()
    else:
        rep = make(wave=wave)
    rep.verbs.clear()
    nxt, stop = rep.rerun()
    assert isinstance(nxt, Next), nxt
    assert nxt.wave == (1 if wave == 0 else wave)
    assert stop is None, stop.stdout
    # a cut-off wave 0 goes on into wave 1 once its own five verbs have run
    assert rep.verbs[: len(RERUN_VERBS[wave])] == RERUN_VERBS[wave], rep.verbs
    assert wave == 0 or rep.verbs == RERUN_VERBS[wave]
    # the name check only before the build; the baseline kept on every rerun
    assert ("name-check" in rep.verbs) == (wave in (0, 1, 2, 3, 4))
    assert rep.last("baseline").line == (
        "baseline: written 0" if wave == 0 else "baseline: kept"
    )
    if wave == 5:
        assert rep.say("wave-check", "--wave", "5").line == "wave-check: ok 5"
    if wave == 6:
        assert rep.read(f"{rep.run}/commit.md").count("pushed: yes") == 1
    if wave == 7:
        assert rep.last("pr-lookup").line.startswith(f"pr: done {PR_NUMBER} ")
        creates = [c for c in rep.gh.calls() if c[:2] == ["pr", "create"]]
        assert len(creates) == 1  # the stand-in's own
    # the script never writes to git; only the session's own four git lines of wave 6 do
    writes = [c[0] for c in rep.git_write_calls()]
    assert writes == (["add", "add", "commit", "push"] if wave == 6 else [])


# ---------------------------------------------------------------------------
# The name check runs only while nothing of the run is in the tree
# ---------------------------------------------------------------------------

COMMAND_FILE = "src/superclaude/commands/sample.md"


def _person_command_file(rep: Rehearsal) -> str:
    rep.put(COMMAND_FILE, "# a person's file\n")
    return f"E-SKC-NAME-TAKEN taken {COMMAND_FILE} is in the working tree"


def _command_file_in_head(rep: Rehearsal) -> str:
    rep.put(COMMAND_FILE, "# a person's file\n")
    rep.git("add", "--", COMMAND_FILE)
    rep.git("commit", "-q", "-m", "a person's command")
    rep.git("rm", "-q", "--", COMMAND_FILE)
    return f"E-SKC-NAME-TAKEN taken {COMMAND_FILE} is in the HEAD"


def _command_file_staged_only(rep: Rehearsal) -> str:
    rep.put(COMMAND_FILE, "# a person's file\n")
    rep.git("add", "--", COMMAND_FILE)
    rep.path(COMMAND_FILE).unlink()
    return f"E-SKC-NAME-TAKEN taken {COMMAND_FILE} is in the index"


def _retired_name(rep: Rehearsal) -> str:
    rep.name = "build"
    return "E-SKC-NAME-TAKEN retired build"


def _issue_name(rep: Rehearsal) -> str:
    rep.name = "issue-tracker"
    return "E-SKC-NAME-TAKEN issue_prefix issue-tracker"


NAME_CASES = {
    "1": (1, _person_command_file),
    "2": (2, _person_command_file),
    "3": (3, _person_command_file),
    "4": (4, _person_command_file),
    "2-in-head": (2, _command_file_in_head),
    "2-staged-only": (2, _command_file_staged_only),
    "2-retired": (2, _retired_name),
    "2-issue-prefix": (2, _issue_name),
    "5": (5, None),
    "6": (6, None),
    "7": (7, None),
    "8": (8, None),
}
CALLEE_FOLDER = {1: "intake.md", 2: "brainstorm", 3: "design", 4: "workflow"}


@pytest.mark.parametrize("case", list(NAME_CASES))
def test_name_check_runs_only_before_the_build(make, case):
    wave, setup = NAME_CASES[case]
    rep = make(wave=wave)
    if setup is None and wave == 5:
        rep.stopped_build(1)  # the stand-in build has made the command file
    if setup is not None:
        expect = setup(rep)
    nxt, stop = rep.rerun()
    assert nxt.wave == wave
    if setup is not None:
        # waves 1 to 4: the check runs and refuses; the callee of the wave is never called
        assert stop is not None and rep.verbs[-1] == "name-check"
        refusal(stop, "name-check", expect)
        if case in ("1", "2", "3", "4"):
            callee = rep.path(f"{rep.run}/{CALLEE_FOLDER[wave]}")
            assert callee.exists() == (wave == 1)  # only intake.md is kept
        else:
            assert not rep.path(f"{rep.run}/brainstorm").exists()
    else:
        # waves 5 to 8: the run's own files are in the tree, the check is not run, and the
        # rerun passes; a direct call would refuse them, which is why it is not made
        assert stop is None and "name-check" not in rep.verbs
        assert rep.path(COMMAND_FILE).exists()
        direct = rep.say("name-check", "--name", NAME)
        refusal(direct, "name-check", f"E-SKC-NAME-TAKEN taken {COMMAND_FILE}")


# ---------------------------------------------------------------------------
# The person's own work and the saved run
# ---------------------------------------------------------------------------


def test_staged_user_work_survives_and_is_not_committed(make):
    def staged(rep: Rehearsal) -> str:
        rep.put("mine.txt", "a staged new file\n")
        rep.git("add", "--", "mine.txt")
        return "mine.txt"

    def unstaged(rep: Rehearsal) -> str:
        rep.put("notes.md", "edited by the person\n")
        return "notes.md"

    def untracked(rep: Rehearsal) -> str:
        rep.put("scratch.txt", "an untracked file\n")
        return "scratch.txt"

    for setup in (staged, unstaged, untracked):
        rep = make()
        path = setup(rep)
        status, index, head = (
            rep.status(),
            rep.git("diff", "--cached"),
            rep.git("rev-parse", "HEAD"),
        )
        content = rep.path(path).read_bytes()
        res = rep.cr("open-run", "--capture", "no", stdin=DESC + "\n")
        # refused before the run folder is written, nothing staged, committed or built
        refusal(res, "open-run", f"E-SKC-BRANCH dirty_checkout entries=1 first={path}")
        assert not rep.path(".dev/skill-creator").exists()
        assert rep.status() == status and rep.git("diff", "--cached") == index
        assert (
            rep.git("rev-parse", "HEAD") == head
            and rep.path(path).read_bytes() == content
        )
        assert rep.git_write_calls() == []
        assert rep.gh.calls() == []


def test_branch_and_saved_run(make):
    # a clean checkout with an unrelated prior commit, or a base that cannot be verified
    rep = make()
    rep.git("commit", "--allow-empty", "-q", "-m", "an unrelated commit")
    res = rep.cr("open-run", "--capture", "no", stdin=DESC + "\n")
    refusal(
        res, "open-run", f"E-SKC-BRANCH unrelated_commits count=1 base=origin/{rep.dev}"
    )
    assert not rep.path(".dev/skill-creator").exists()
    rep = make()
    rep.git("update-ref", "-d", f"refs/remotes/origin/{rep.dev}")
    res = rep.cr("open-run", "--capture", "no", stdin=DESC + "\n")
    refusal(res, "open-run", "E-SKC-BRANCH unknown_base")
    assert not rep.path(".dev/skill-creator").exists()
    # a clean start, then a rerun with the run's own build changes, and with its own commit:
    # the saved run resumes from its records, with no new clean-start test and no worktree
    for wave, own in ((6, "build changes"), (7, "recorded commit")):
        rep = make(wave=wave)
        assert rep.status() or wave == 7  # the build changes are in the tree
        if wave == 7:
            ahead = rep.git("rev-list", "--count", f"origin/{rep.dev}..HEAD")
            assert ahead == "1"
        res = rep.cr("open-run", "--capture", "no", stdin=DESC + "\n")
        assert opened(res, "rerun") == rep.run, own
        assert len(rep.git("worktree", "list").splitlines()) == 1
        assert all(c[0] != "worktree" for c in rep.git_calls())
    # adopting a commit whose parent is not the run's baseline is refused
    rep = make(wave=6)
    key = rep.run.rsplit("/", 1)[1]
    rep.git("commit", "--allow-empty", "-q", "-m", "a person's commit")
    rep.git(
        "commit",
        "--allow-empty",
        "-q",
        "-m",
        "feat: x",
        "-m",
        f"Skill-creator-run: {key}",
    )
    res = rep.say("record-commit", "--key", key, "--adopt")
    refusal(res, "record-commit", "E-SKC-COMMIT parent_not_baseline")
    res = rep.say("stage-plan", "--plan-id", PKG_ID, "--key", key)
    refusal(res, "stage-plan", "E-SKC-OWNERSHIP head_moved")
    assert not rep.path(f"{rep.run}/commit.md").exists()


@pytest.mark.parametrize(
    "case", ["0", "4", "5", "5-own-package", "6", "6-approved-file"]
)
def test_partially_staged_unrelated_path_stops_untouched(make, case):
    wave = int(case[0])
    own_plan = f".dev/tasks/to-do/{PKG_ID}/{PKG_ID}.md"
    if case == "0":
        rep = make()
        path = OTHER_FILE
    elif case == "6-approved-file":
        # the build itself leaves an approved product file staged in part
        rep = make(wave=5)
        assert rep.do_wave(5, partial_stage=("src/foo.py",)) is None
        path = "src/foo.py"
    else:
        rep = make(wave=wave)
        path = own_plan if case == "5-own-package" else OTHER_FILE
    if case != "6-approved-file":
        rep.partial(path)
    in_index = rep.git("diff", "--cached", "--", path)
    content = rep.path(path).read_bytes()
    assert in_index and rep.git("diff", "--name-only", "--", path) == path  # both lists
    head = rep.git("rev-parse", "HEAD")
    calls = len(rep.git_calls())
    ledger = rep.read(f"{rep.pkg_dir()}/progress.md") if wave >= 5 else ""
    files = rep.run_files()
    # the first check of the wave refuses; the wave's callee and the git lines never run
    res = rep.wave0() if wave == 0 else rep.do_wave(wave)
    assert isinstance(res, Result)
    verb, when = (
        ("open-run", "before the run")
        if wave == 0
        else ("stage-guard", "during the run")
    )
    refusal(res, verb, f"E-SKC-PARTIAL-STAGE {path} ({when})")
    assert rep.git("diff", "--cached", "--", path) == in_index
    assert rep.path(path).read_bytes() == content
    assert rep.git_write_calls(calls) == [] and rep.git("rev-parse", "HEAD") == head
    if wave == 0:
        assert rep.run_files() == [] and not rep.path(".dev/skill-creator").exists()
    if wave == 4:  # the workflow stand-in was not called: no folder, no new package
        assert (
            rep.run_files() == files
            and not rep.path(f".dev/tasks/to-do/{PKG_ID}").exists()
        )
    if wave == 5:  # no snapshot, and the implement stand-in wrote nothing to the ledger
        assert not rep.path(f"{rep.run}/before-build.txt").exists()
        assert rep.read(f"{rep.pkg_dir()}/progress.md") == ledger
    if wave == 6:
        assert not rep.path(f"{rep.run}/commit.md").exists()


# ---------------------------------------------------------------------------
# The result of a wave from its proof files
# ---------------------------------------------------------------------------

BRAINSTORM_CASES = {
    "success": ({}, "wave-check: ok 2"),
    "partial": (
        {"status": "partial"},
        "wave-check: warn 2 W-SKC-BRAINSTORM-PARTIAL {run}/brainstorm",
    ),
    "failed": ({"status": "failed", "reason": "no proposal converged"}, "failed"),
    "dry-run": ({"status": "dry-run"}, "dry-run"),
    "no-merged-requirements": ({"merged": False}, "no_merged_requirements"),
    "no-contract": ({"contract": False, "merged": False}, "no_contract"),
}


@pytest.mark.parametrize("status", list(BRAINSTORM_CASES))
def test_wave2_brainstorm_status(make, status):
    kw, expect = BRAINSTORM_CASES[status]
    rep = make(wave=2)
    res = rep.do_wave(2, **kw)
    check = rep.last("wave-check")
    if status in ("success", "partial"):
        assert res is None and check.code == 0
        assert check.line == expect.format(run=rep.run), check.stdout
        assert rep.next().wave == 3
        return
    # a failed call: refused, and next names the retry folder
    assert res is check
    refusal(check, "wave-check", f"2 E-SKC-STEP-FAILED {expect}")
    if status == "failed":
        assert "reason=no proposal converged" in check.line
    assert rep.say("next").line == f"next: 2 {rep.run}/brainstorm-2"


WORKFLOW_CASES = {
    "success": ({}, "wave-check: ok 4"),
    "reflect-partial": ({"reflect": "partial"}, "reflect_status=partial"),
    "reflect-failed": ({"reflect": "failed"}, "reflect_status=failed"),
    "reflect-skipped": ({"reflect": "skipped"}, "reflect_status=skipped"),
    "review-verdict-fail": ({"verdict": "FAIL"}, "review_fail"),
    "package-status-failed": ({"status": "failed"}, "package_status_failed"),
    "outer-status-partial": ({"worker_status": "partial"}, "worker_partial"),
}


@pytest.mark.parametrize("case", list(WORKFLOW_CASES))
def test_wave4_review_verdict_and_reflect_status(make, case):
    kw, expect = WORKFLOW_CASES[case]
    rep = make(wave=4)
    res = rep.do_wave(4, **kw)
    check = rep.last("wave-check")
    if case == "success":
        assert res is None and check.line == expect
        return
    if case.startswith("reflect-"):
        # the advisory review: a warning, the wave is finished
        assert res is None and check.code == 0
        assert check.line.startswith(
            "wave-check: warn 4 W-SKC-REVIEW-SKIPPED " + expect
        ), check.stdout
        assert rep.next().wave == 5
        return
    # the binding results: refused, and the retry goes into the next free folder
    assert res is check
    refusal(check, "wave-check", f"4 E-SKC-STEP-FAILED {expect}")
    assert rep.say("next").line == f"next: 4 {rep.run}/workflow-2"


LEDGER_CASES = {
    "all-complete-final-pass-in-done": ({}, "wave-check: ok 5"),
    "archive-failed-in-to-do": (
        {"archive": "failed"},
        "wave-check: warn 5 W-SKC-ARCHIVE-BLOCKED package=to-do",
    ),
    "final-issues": ({"final": "issues", "archive": None}, "final_issues"),
    "stale-final": ({"stale": True, "archive": None}, "stale_final"),
    "no-final": ({"final": None, "archive": None}, "no_final"),
    "one-task-not-complete": (
        {"midtask": True, "final": None, "archive": None},
        "task_not_complete T2=none",
    ),
}


@pytest.mark.parametrize("case", list(LEDGER_CASES))
def test_wave5_final_review_and_archive(make, case):
    kw, expect = LEDGER_CASES[case]
    rep = make(wave=5)
    res = rep.do_wave(5, **kw)
    check = rep.last("wave-check")
    after = rep.path(f"{rep.run}/after-build.txt")
    if expect.startswith("wave-check:"):
        assert res is None and check.line == expect, check.stdout
        assert after.exists()  # the finished build's record
        return
    # a build that is not finished: refused, and snapshot --at after-build is not written
    assert res is check
    refusal(check, "wave-check", f"5 E-SKC-STEP-FAILED {expect}")
    assert not after.exists()
    assert rep.say("next").line == "next: 5 -"


# ---------------------------------------------------------------------------
# Ownership and resume (group G14, part 2): who changed a path, in which stretch
# ---------------------------------------------------------------------------

OWN_SKILL = "src/superclaude/skills/sc-sample-protocol"
COMMAND = "src/superclaude/commands/sample.md"  # created by task 1
WORK_REF = f"{OWN_SKILL}/refs/work.md"  # created by task 2
EXTRA_REF = f"{OWN_SKILL}/refs/extra.md"  # task 3
PLAN_FOLDER = ".dev/tasks/to-do"
PLAN = f"{PLAN_FOLDER}/{PKG_ID}/{PKG_ID}.md"
SOURCE = f"{PLAN_FOLDER}/{PKG_ID}/source.md"
RECOVERY_SENTENCE = "inspect with the git diff lines it lists"
ALL_TASK_FILES = sorted({f for files in BUILD_TASKS.values() for f in files})


class Frozen:
    """What a refusal must leave as it was: HEAD, the index, and the bytes of some files."""

    def __init__(self, rep: Rehearsal, *paths: str) -> None:
        self.rep, self.paths = rep, paths
        self.head = rep.git("rev-parse", "HEAD")
        self.index = rep.git("ls-files", "-s")
        self.staged = rep.git("diff", "--cached")
        self.bytes = {
            p: rep.path(p).read_bytes() for p in paths if rep.path(p).exists()
        }
        self.calls = len(rep.git_calls())

    def holds(self) -> None:
        rep = self.rep
        assert rep.git("rev-parse", "HEAD") == self.head
        assert rep.git("ls-files", "-s") == self.index
        assert rep.git("diff", "--cached") == self.staged
        for path, data in self.bytes.items():
            assert rep.path(path).read_bytes() == data, path
        # the script never writes to git, and the session ran no git line after the stop
        assert rep.git_write_calls(self.calls) == []


def owned(res: Result, verb: str, stretch: str, *paths: str) -> None:
    """One refusal line ``<verb>: refused E-SKC-OWNERSHIP <stretch> <path>...``, exit 1."""
    assert res.code == 1 and len(res.lines) == 1, (res.stdout, res.stderr)
    words = res.line.split()
    assert words[:3] == [f"{verb}:", "refused", "E-SKC-OWNERSHIP"], res.stdout
    assert words[3] == stretch, res.stdout
    assert sorted(words[4:]) == sorted(paths), res.stdout


def conflict_rows(rep: Rehearsal) -> dict[str, tuple[str, str]]:
    """The ``paths:`` rows of ``conflict.md``: path to (stretch, evidence)."""
    rows: dict[str, tuple[str, str]] = {}
    on = False
    for ln in rep.read(f"{rep.run}/conflict.md").splitlines():
        if ln == "recovery:":
            break
        if on and ln.startswith("- "):
            path, stretch, evidence = ln[2:].split("\t")
            rows[path] = (stretch, evidence)
        on = on or ln == "paths:"
    return rows


def conflict_recovery(rep: Rehearsal) -> list[str]:
    text = rep.read(f"{rep.run}/conflict.md")
    return text.split("recovery:\n", 1)[1].splitlines()


def ledger_text(rep: Rehearsal) -> str:
    return rep.read(f"{rep.pkg_dir()}/progress.md")


def start_tree(rep: Rehearsal, task: str) -> str:
    for ln in ledger_text(rep).splitlines():
        if ln.startswith(f"T{task}: start sha="):
            return ln.split("sha=", 1)[1]
    raise AssertionError(f"no start record of task {task}")


def committed(rep: Rehearsal) -> list[str]:
    return sorted(rep.git("show", "--name-only", "--format=", "HEAD").splitlines())


def package_files(rep: Rehearsal) -> list[str]:
    root = rep.path(rep.pkg_dir())
    return sorted(str(p.relative_to(rep.work)) for p in root.rglob("*") if p.is_file())


def interrupt(rep: Rehearsal, how: str) -> None:
    """A first attempt that ends before the plan's three tasks are done: ``stop`` is a STOP
    of implement after task 2 (the session records the end); ``cutoff`` is a session cut off
    right after task 3's start snapshot (nothing recorded after it)."""
    if how == "stop":
        rep.attempt(tasks=2, final=None, archive=None)
    else:
        rep.attempt(end=False, tasks=3, start_only=True, final=None, archive=None)


def finish(rep: Rehearsal) -> None:
    """Resume to the end of wave 7: the rerun of the build and the waves after it."""
    nxt, stop = rep.rerun(tasks=3)
    assert isinstance(nxt, Next) and nxt.wave == 5 and stop is None, stop
    for wave in (6, 7):
        assert rep.do_wave(wave) is None
    assert rep.say("next").line == "next: 8 -"


@pytest.mark.parametrize("how", ["one-run", "stopped"])
def test_parallel_batch_build_publishes(make, how):
    rep = make(wave=5)
    if how == "stopped":  # implement stopped with one member unfinished, then resumed
        rep.attempt(batch=True, tasks=3, blocked_last=True, final=None, archive=None)
    assert rep.do_wave(5, batch=True, tasks=3) is None
    assert rep.do_wave(6) is None
    assert committed(rep) == sorted([*ALL_TASK_FILES, *package_files(rep)])


def test_new_unrelated_file_mid_run_is_left_out(make):
    rep = make(wave=5)
    text = "written by someone while the build ran\n"
    assert rep.do_wave(5, hooks={"2": lambda: rep.put("scratch.txt", text)}) is None
    assert rep.do_wave(6) is None
    assert "scratch.txt" not in committed(rep)
    assert "scratch.txt" not in rep.git("diff", "--cached", "--name-only").splitlines()
    assert rep.read("scratch.txt") == text
    assert "- scratch.txt (during the run)" in rep.read(f"{rep.run}/commit.md")


def test_approved_path_dirty_before_the_run_stops(make):
    # a path the build would change (task 1 edits src/foo.py), dirty before the first call
    for stage in (False, True):
        rep = make()
        rep.put("src/foo.py", "a person's edit before the run\n")
        if stage:
            rep.git("add", "--", "src/foo.py")
        frozen = Frozen(rep, "src/foo.py")
        status = rep.status()
        res = rep.wave0()
        assert isinstance(res, Result)
        refusal(
            res, "open-run", "E-SKC-BRANCH dirty_checkout entries=1 first=src/foo.py"
        )
        # refused at wave 0: no run folder, so no baseline, no build and no commit.md
        assert not rep.path(".dev/skill-creator").exists() and rep.run == ""
        assert rep.status() == status and rep.stand_in_calls == {}
        frozen.holds()


SCENARIOS = (
    "planning-outputs",
    "unrelated-file",
    "planned-target",
    "root-planned-target",
)


def build_check_as(rep: Rehearsal, mode: str) -> Result:
    """The first ``build-check`` of the first build, started directly, by a rerun of the
    interrupted run, or by a coordinator that takes the saved run over from another folder."""
    if mode == "direct":
        return rep.say("build-check")
    if mode == "transfer":
        return rep.cr("build-check", "--run", rep.run, cwd=rep.path("src"))
    nxt, stop = rep.rerun()
    assert isinstance(nxt, Next) and nxt.wave == 5
    return stop if stop is not None else rep.last("build-check")


@pytest.mark.parametrize("mode", ["direct", "interrupted", "transfer"])
def test_person_edit_before_the_build_is_told_apart(make, mode):
    # authorized planning outputs alone: the package of wave 4 is the run's own
    rep = make(wave=5)
    res = build_check_as(rep, mode)
    assert res.code == 0 and res.line.startswith("build-check: ok"), res.stdout
    # an unrelated file outside delivery: untouched, outside the commit, left out
    rep = make(wave=5)
    rep.put("notes.txt", "the person's own notes\n")
    res = build_check_as(rep, mode)
    assert res.code == 0 and res.line.startswith("build-check: ok"), res.stdout
    if mode != "interrupted":  # a rerun already played wave 5
        assert rep.do_wave(5) is None
    assert rep.do_wave(6) is None
    assert "notes.txt" not in committed(rep)
    assert rep.read("notes.txt") == "the person's own notes\n"
    assert "- notes.txt (during the run)" in rep.read(f"{rep.run}/commit.md")
    # an unexplained change to a planned target stops before any snapshot or implement call:
    # a tracked file named in the plan, and a root-level file named in it (no slash in its name)
    for target in ("src/foo.py", "CHANGELOG.md"):
        rep = make(wave=5)
        rep.put(target, rep.read(target) + "an edit made after planning\n")
        frozen = Frozen(rep, target)
        res = build_check_as(rep, mode)
        owned(res, "build-check", "before_build", target)
        assert conflict_rows(rep) == {target: ("before_build", "baseline.txt")}
        assert not rep.path(f"{rep.run}/before-build.txt").exists()
        assert rep.stand_in_calls.get("build") is None
        assert rep.git("diff", "--name-only").splitlines() == [target]  # still unstaged
        frozen.holds()


def test_run_files_recorded_by_the_build_are_committed(make):
    rep = make(wave=5)
    assert rep.do_wave(5) is None and rep.do_wave(6) is None
    built = sorted(f for t in ("1", "2") for f in BUILD_TASKS[t])
    assert set(built) <= set(rep.stage_list())
    assert set(package_files(rep)) <= set(rep.stage_list())
    assert (
        committed(rep)
        == sorted(rep.stage_list())
        == sorted([*built, *package_files(rep)])
    )
    # the command file, the skill folder and an edit to a registration file are all in it
    assert COMMAND in committed(rep) and WORK_REF in committed(rep)
    assert "src/foo.py" in committed(rep)
    assert not rep.path(f"{rep.run}/conflict.md").exists()


@pytest.mark.parametrize("digest", ["matches", "differs"])
def test_approved_file_edited_after_the_build_stops(make, digest):
    rep = make(wave=6)
    edited = rep.read(COMMAND) + "a line the person added after the build\n"
    rep.put(COMMAND, edited)
    if digest == "differs":  # the final review's digest no longer holds either
        rep.set_uv(
            print_state={
                "code": 0,
                "stdout": json.dumps(
                    {"status": "state", "state": "e" * 64, "files": ALL_TASK_FILES[:4]}
                )
                + "\n",
            }
        )
    frozen = Frozen(rep, COMMAND)
    res = rep.say("stage-plan", "--plan-id", PKG_ID, "--key", rep.run.rsplit("/", 1)[1])
    owned(res, "stage-plan", "after_build", COMMAND)
    assert conflict_rows(rep)[COMMAND][0] == "after_build"
    assert rep.read(COMMAND) == edited and not rep.path(f"{rep.run}/commit.md").exists()
    frozen.holds()


def test_claude_paths_are_left_out(make):
    rep = make(wave=5)
    skills_path, settings = ".claude/skills/x/SKILL.md", ".claude/settings.json"
    assert rep.do_wave(5, extra=(skills_path, settings)) is None
    assert rep.do_wave(6) is None
    assert settings in committed(rep) and skills_path not in committed(rep)
    assert skills_path not in rep.git("diff", "--cached", "--name-only").splitlines()
    stage = rep.read(f"{rep.run}/stage.txt")
    assert f"- {skills_path} (not approved)" in stage.split("left out:")[1]
    assert f"- {settings}" in stage.split("left out:")[0]


def test_stage_path_with_shell_characters_is_refused(make):
    rep = make(wave=5)
    bad = "src/a$(id).py"
    assert rep.do_wave(5, extra=(bad,)) is None
    key = rep.run.rsplit("/", 1)[1]
    refusal(
        rep.say("stage-plan", "--plan-id", PKG_ID, "--key", key),
        "stage-plan",
        "E-SKC-COMMIT unsafe_path",
    )
    # a change nothing explains still wins, and the recovery lines a person pastes are quoted
    rep.put(bad, "edited by the person\n")
    owned(
        rep.say("stage-plan", "--plan-id", PKG_ID, "--key", key),
        "stage-plan",
        "after_build",
        bad,
    )
    assert r"git diff -- src/a\$\(id\).py" in conflict_recovery(rep)


@pytest.mark.parametrize("how", ["stop", "cutoff"])
def test_interrupted_build_without_edits_resumes_and_publishes_only_approved(make, how):
    rep = make(wave=5)
    interrupt(rep, how)
    nxt, stop = rep.rerun(tasks=3)
    assert isinstance(nxt, Next) and nxt.wave == 5 and stop is None
    # no stop and no question: the check passes and implement's line runs again
    assert rep.last("build-check").line.startswith("build-check: ok")
    assert rep.stand_in_calls["build"] == 2
    assert not rep.path(f"{rep.run}/conflict.md").exists()
    assert rep.do_wave(6) is None
    # exactly the paths of the three tasks' files= fields and this run's package
    assert committed(rep) == sorted([*ALL_TASK_FILES, *package_files(rep)])
    assert not rep.path(f"{rep.run}/conflict.md").exists()


def test_cutoff_with_unproven_task_changes(make):
    # task 3 changed its own planned files and the session was cut off before its record
    rep = make(wave=5)
    rep.attempt(end=False, tasks=3, midtask=True, final=None, archive=None)
    ledger, tree = ledger_text(rep), start_tree(rep, "3")
    mine = {EXTRA_REF: rep.read(EXTRA_REF), "CHANGELOG.md": rep.read("CHANGELOG.md")}
    frozen = Frozen(rep, *mine)
    nxt, stop = rep.rerun(tasks=3)
    assert isinstance(nxt, Next) and nxt.wave == 5 and stop is not None
    owned(stop, "build-check", "unexplained", EXTRA_REF, "CHANGELOG.md")
    # conflict.md identifies the files and the start evidence (task 3's start tree)
    assert conflict_rows(rep) == {p: ("unexplained", f"tree {tree}") for p in mine}
    assert f"git diff {tree} -- CHANGELOG.md" in conflict_recovery(rep)
    assert ledger_text(rep) == ledger and rep.stand_in_calls["build"] == 1
    assert not rep.path(f"{rep.run}/build-2-start.txt").exists()
    frozen.holds()
    # another edit to the same file before the resume: still stopped
    rep.put("CHANGELOG.md", rep.read("CHANGELOG.md") + "and another edit\n")
    nxt, stop = rep.rerun(tasks=3)
    owned(stop, "build-check", "unexplained", EXTRA_REF, "CHANGELOG.md")
    # the person preserves the changes elsewhere and restores the verified start state:
    # the file task 3 changed goes back to its content in the start tree, the one it created goes
    rep.path("CHANGELOG.md").write_text(
        rep.git("show", f"{tree}:CHANGELOG.md") + "\n", encoding="utf-8"
    )
    rep.path(EXTRA_REF).unlink()
    nxt, stop = rep.rerun(tasks=3)
    assert stop is None and rep.last("build-check").line.startswith("build-check: ok")
    assert "T3: complete" in ledger_text(rep)


def _owner_rerun(rep: Rehearsal) -> Result:
    nxt, stop = rep.rerun(tasks=3)
    assert isinstance(nxt, Next) and nxt.wave == 5 and stop is not None
    return stop


@pytest.mark.parametrize("how", ["stop", "cutoff"])
def test_person_edit_to_an_approved_file_during_the_interruption_stops(make, how):
    rep = make(wave=5)
    interrupt(rep, how)
    edited = rep.read(COMMAND) + "an edit made while the run was interrupted\n"
    rep.put(COMMAND, edited)
    ledger, calls = ledger_text(rep), rep.stand_in_calls["build"]
    frozen = Frozen(rep, COMMAND)
    stop = _owner_rerun(rep)
    stretch = "between_attempts" if how == "stop" else "completed_task_changed"
    owned(stop, "build-check", stretch, COMMAND)
    # implement is not called again, nothing is staged or committed, the bytes are the person's
    assert rep.stand_in_calls["build"] == calls and ledger_text(rep) == ledger
    assert rep.read(COMMAND) == edited
    frozen.holds()
    # conflict.md lists the path and the read-only git lines; the recovery sentence is in the skill
    assert conflict_rows(rep)[COMMAND][0] == stretch
    recovery = conflict_recovery(rep)
    assert f"git status --short -- {COMMAND}" in recovery
    assert f"git diff -- {COMMAND}" in recovery
    assert all(
        ln.startswith("git status") or ln.startswith("git diff") for ln in recovery
    )
    if how == "cutoff":
        assert f"git diff {start_tree(rep, '3')} -- {COMMAND}" in recovery
    skill = (CREATOR_DIR / "SKILL.md").read_text(encoding="utf-8")
    assert "Recovery: read <run>/conflict.md and " + RECOVERY_SENTENCE in skill


def test_person_edit_to_a_path_no_task_names_stops(make):
    rep = make(wave=5)
    # task 2 records the new skill's folder in its files= field
    rep.attempt(tasks=2, final=None, archive=None, claims=(f"{OWN_SKILL}/",))
    mine = f"{OWN_SKILL}/refs/mine.md"
    rep.put(mine, "a file the person added under the folder\n")
    frozen = Frozen(rep, mine)
    stop = _owner_rerun(rep)
    owned(stop, "build-check", "unexplained", mine)
    assert conflict_rows(rep)[mine][0] == "unexplained"
    assert rep.git("diff", "--cached", "--name-only").splitlines().count(mine) == 0
    frozen.holds()


def test_person_edit_to_a_completed_tasks_file_stops(make):
    rep = make(wave=5)
    # cut off in task 3, whose plan section names only its own two files
    rep.attempt(end=False, tasks=3, start_only=True, final=None, archive=None)
    edited = rep.read(WORK_REF) + "a person's edit of a file task 2 completed\n"
    rep.put(WORK_REF, edited)
    frozen = Frozen(rep, WORK_REF)
    stop = _owner_rerun(rep)
    owned(stop, "build-check", "completed_task_changed", WORK_REF)
    # the evidence compared is task 3's start tree
    assert conflict_rows(rep) == {
        WORK_REF: ("completed_task_changed", f"tree {start_tree(rep, '3')}")
    }
    assert rep.read(WORK_REF) == edited
    frozen.holds()


def test_person_edit_to_an_unapproved_file_is_left_out(make):
    rep = make(wave=5)
    interrupt(rep, "stop")
    notes = "notes.txt"
    rep.put(notes, "a person's notes, written during the interruption\n")
    nxt, stop = rep.rerun(tasks=3)
    assert stop is None and rep.last("build-check").line.startswith("build-check: ok")
    assert rep.do_wave(6) is None
    assert notes not in committed(rep) and not rep.git("diff", "--cached", "--", notes)
    assert rep.read(notes) == "a person's notes, written during the interruption\n"
    assert rep.git("status", "--porcelain", "--", notes) == f"?? {notes}"
    assert f"- {notes} (during the run)" in rep.read(f"{rep.run}/commit.md")


def test_restored_edit_resumes_automatically(make):
    rep = make(wave=5)
    interrupt(rep, "stop")
    original = rep.read(COMMAND)
    rep.put(COMMAND, original + "an edit\n")
    stop = _owner_rerun(rep)
    owned(stop, "build-check", "between_attempts", COMMAND)
    conflict = rep.read(f"{rep.run}/conflict.md")
    rep.put(COMMAND, original)  # the person puts the file back as the build left it
    calls = rep.stand_in_calls["build"]
    nxt, stop = rep.rerun(tasks=3)
    assert stop is None and rep.last("build-check").line.startswith("build-check: ok")
    assert (
        rep.stand_in_calls["build"] == calls + 1
    )  # implement ran again, with no question
    assert (
        rep.read(f"{rep.run}/conflict.md") == conflict
    )  # left as it was, nothing over it
    for wave in (6, 7):
        assert rep.do_wave(wave) is None
    assert rep.say("next").line == "next: 8 -"


def test_second_interruption_is_checked_against_the_latest_attempt(make):
    def two_interruptions() -> Rehearsal:
        rep = make(wave=5)
        rep.attempt(tasks=1, final=None, archive=None)  # attempt 1: a STOP after task 1
        rep.attempt(end=False, tasks=3, start_only=True, final=None, archive=None)
        return rep  # attempt 2: cut off in task 3

    # a person edits a file of task 2 after the second interruption
    rep = two_interruptions()
    rep.put(WORK_REF, rep.read(WORK_REF) + "an edit after the second interruption\n")
    stop = _owner_rerun(rep)
    owned(stop, "build-check", "completed_task_changed", WORK_REF)
    # the evidence of attempt 2 is written into the next record only after the check passes
    assert not rep.path(f"{rep.run}/build-3-start.txt").exists()
    # without the edit the second rerun passes, and the run ends complete
    rep = two_interruptions()
    nxt, stop = rep.rerun(tasks=3)
    assert stop is None and rep.last("build-check").line.startswith("build-check: ok")
    record = rep.read(f"{rep.run}/build-3-start.txt")
    assert "evidence:" in record and start_tree(rep, "3") in record
    for wave in (6, 7):
        assert rep.do_wave(wave) is None
    assert rep.say("next").line == "next: 8 -"


@pytest.mark.parametrize("digest", ["same", "changed"])
def test_crash_after_the_final_review_uses_its_state_digest(make, digest):
    rep = make(wave=5)
    # the build finished (FINAL: pass) and the session was cut off before the end record
    rep.attempt(end=False, tasks=3, final="pass", archive=None)
    if digest == "changed":
        rep.put(
            "src/foo.py", rep.read("src/foo.py") + "an edit after the final review\n"
        )
        rep.set_uv(
            print_state={
                "code": 0,
                "stdout": json.dumps(
                    {"status": "state", "state": "e" * 64, "files": ALL_TASK_FILES}
                )
                + "\n",
            }
        )
    frozen = Frozen(rep, "src/foo.py")
    nxt, stop = rep.rerun(tasks=3)
    assert isinstance(nxt, Next) and nxt.wave == 5
    if digest == "changed":
        # the digest does not say which file changed: every delivered file of the last stretch
        # that nothing else explains is named, the edited one among them
        assert stop is not None and stop.code == 1 and len(stop.lines) == 1, stop
        words = stop.line.split()
        assert words[:4] == [
            "build-check:",
            "refused",
            "E-SKC-OWNERSHIP",
            "after_build",
        ]
        assert "src/foo.py" in words[4:]
        assert conflict_rows(rep)["src/foo.py"][0] == "after_build"
        assert not rep.path(f"{rep.run}/after-build.txt").exists()
        frozen.holds()
        return
    assert stop is None and rep.last("build-check").line.startswith("build-check: ok")
    assert rep.path(f"{rep.run}/after-build.txt").exists()
    assert rep.do_wave(6) is None
    assert committed(rep) == sorted([*ALL_TASK_FILES, *package_files(rep)])


def test_edit_during_a_running_attempt_to_a_path_no_task_records_stops(make):
    def edit(rep: Rehearsal) -> Callable[[], None]:
        # while task 2 runs, a person edits task 1's file, which task 2 does not record
        return lambda: rep.put(
            "src/foo.py", rep.read("src/foo.py") + "a person's edit\n"
        )

    # an attempt cut off right after task 3 started: found at the rerun
    rep = make(wave=5)
    rep.attempt(
        end=False,
        tasks=3,
        start_only=True,
        final=None,
        archive=None,
        hooks={"2": edit(rep)},
    )
    stop = _owner_rerun(rep)
    owned(stop, "build-check", "completed_task_changed", "src/foo.py")
    assert conflict_rows(rep)["src/foo.py"] == (
        "completed_task_changed",
        f"tree {start_tree(rep, '3')}",
    )
    # an attempt that finished: found at wave 6, before anything is staged
    rep = make(wave=5)
    assert rep.do_wave(5, tasks=3, hooks={"2": edit(rep)}) is None
    frozen = Frozen(rep, "src/foo.py")
    res = rep.do_wave(6)
    assert isinstance(res, Result)
    owned(res, "stage-plan", "completed_task_changed", "src/foo.py")
    assert not rep.path(f"{rep.run}/commit.md").exists()
    frozen.holds()


def test_commit_made_during_the_run_stops(make):
    rep = make(wave=5)
    interrupt(rep, "stop")
    rep.put("notes2.md", "a person's change, committed during the interruption\n")
    rep.git("commit", "-q", "-m", "a person's commit", "--", "notes2.md")
    person_commit = rep.git("rev-parse", "HEAD")
    ledger, calls = ledger_text(rep), rep.stand_in_calls["build"]
    frozen = Frozen(rep)
    stop = _owner_rerun(rep)
    owned(stop, "build-check", "head_moved", "HEAD")
    assert rep.stand_in_calls["build"] == calls and ledger_text(rep) == ledger
    assert rep.git("rev-parse", "HEAD") == person_commit
    # the recovery lines of a moved HEAD read the commits made since the baseline
    base = rep.read(f"{rep.run}/baseline.txt").split("head: ", 1)[1].splitlines()[0]
    recovery = conflict_recovery(rep)
    assert f"git log --oneline {base}..HEAD" in recovery
    assert f"git diff --stat {base} HEAD" in recovery
    assert not any(" -- HEAD" in ln for ln in recovery)
    frozen.holds()


def test_missing_implement_snapshot_counts_as_uncertain(make):
    rep = make(wave=5)
    rep.attempt(end=False, tasks=3, start_only=True, final=None, archive=None)
    tree = start_tree(rep, "3")
    # the tree of task 3's start record can no longer be read
    obj = rep.path(f".git/objects/{tree[:2]}/{tree[2:]}")
    assert obj.is_file(), "the tree object is expected to be loose"
    obj.unlink()
    assert rep.git("cat-file", "-e", f"{tree}^{{tree}}", check=False) == ""
    frozen = Frozen(rep, WORK_REF)
    stop = _owner_rerun(rep)
    # every changed approved path that tree should have explained (task 2's files) is uncertain
    owned(stop, "build-check", "unexplained", f"{OWN_SKILL}/SKILL.md", WORK_REF)
    assert {s for s, _ in conflict_rows(rep).values()} == {"unexplained"}
    frozen.holds()


# -- the cases the coordinator ordered: a root-level planned file and the run's own package


def test_root_level_planned_file_edited_during_the_interruption_stops(make):
    # CHANGELOG.md is a planned target of task 3 (no slash in its name); no task has named it yet
    rep = make(wave=5)
    interrupt(rep, "stop")
    edited = rep.read("CHANGELOG.md") + "a person's entry\n"
    rep.put("CHANGELOG.md", edited)
    frozen = Frozen(rep, "CHANGELOG.md")
    stop = _owner_rerun(rep)
    owned(stop, "build-check", "between_attempts", "CHANGELOG.md")
    assert rep.read("CHANGELOG.md") == edited
    frozen.holds()
    # restored, the run goes on and task 3 changes the file itself
    rep.put("CHANGELOG.md", edited.replace("a person's entry\n", ""))
    finish(rep)
    assert "CHANGELOG.md" in committed(rep)


@pytest.mark.parametrize("staged", [True, False])
@pytest.mark.parametrize("how", ["stop", "cutoff"])
@pytest.mark.parametrize("name", ["plan", "source"])
def test_package_file_edited_after_an_interrupted_build_stops(make, name, how, staged):
    path = PLAN if name == "plan" else SOURCE
    rep = make(wave=5)
    interrupt(rep, how)
    if not staged:  # a build that had not staged its package yet
        rep.git("reset", "-q", "--", ".dev/tasks")
    original = rep.read(path)
    edited = original + "a person's edit of the run's own package\n"
    rep.put(path, edited)
    ledger, calls = ledger_text(rep), rep.stand_in_calls["build"]
    frozen = Frozen(rep, path)
    if staged:
        # the package is staged, so the edit is a partial stage: the guard of wave 0 stops the
        # rerun first, before the build check, and the path stays as the person left it
        rep.verbs.clear()
        nxt, stop = rep.rerun(tasks=3)
        assert stop is None and isinstance(nxt, Result)
        refusal(nxt, "stage-guard", f"E-SKC-PARTIAL-STAGE {path} (during the run)")
        assert rep.verbs == W0[:4]  # stopped at wave 0: no build check, no snapshot
    else:
        stop = _owner_rerun(rep)
        stretch = "between_attempts" if how == "stop" else "unexplained"
        owned(stop, "build-check", stretch, path)
        assert conflict_rows(rep)[path][0] == stretch
    assert rep.read(path) == edited
    assert rep.stand_in_calls["build"] == calls and ledger_text(rep) == ledger
    frozen.holds()
    # put back as it was written, the same line resumes and the package is committed
    rep.put(path, original)
    finish(rep)
    assert path.replace("to-do", "done") in committed(rep)


@pytest.mark.parametrize("name", ["plan", "source"])
def test_package_file_edited_after_the_build_stops_before_publication(make, name):
    rep = make(wave=6)  # finished, archived into done/, after-build.txt written
    path = (PLAN if name == "plan" else SOURCE).replace("to-do", "done")
    rep.put(path, rep.read(path) + "a person's edit after the build\n")
    frozen = Frozen(rep, path)
    key = rep.run.rsplit("/", 1)[1]
    res = rep.say("stage-plan", "--plan-id", PKG_ID, "--key", key)
    owned(res, "stage-plan", "after_build", path)
    assert not rep.path(f"{rep.run}/commit.md").exists()
    frozen.holds()
    # and a rerun of the build check says the same before anything is built again
    res = rep.say("build-check")
    owned(res, "build-check", "after_build", path)


# ---------------------------------------------------------------------------
# Workers: a continuation by an authorized session, and no right from a nested call
# ---------------------------------------------------------------------------


class Actor(NamedTuple):
    """The existing grants of one session (the creator adds none)."""

    name: str
    stage: bool
    commit: bool
    push: bool
    submit: bool


ORDINARY = Actor("ordinary authorized session", True, True, True, True)
# a governed worker with Full Submit approval for its own issue: it may stage, commit, push
# its recorded branch after the plan gate, and run its one submission and review
FULL_SUBMIT = Actor("governed worker with Full Submit approval", True, True, True, True)
# a narrow end-of-task local commit grant does not cover this chain's staging, commit or push
LOCAL_COMMIT_ONLY = Actor(
    "worker with an end-of-task local commit grant", *(False,) * 4
)
NO_STAGING = Actor("worker without staging authority", *(False,) * 4)
# a worker that staged (attended implement ran and archived the package) and is restricted
# from the commit on
RESTRICTED_AFTER_ARCHIVE = Actor(
    "worker restricted after the archive", True, False, False, False
)
# the grants each wave needs before it starts: attended implement stages `.dev/tasks` itself
# (wave 5); wave 6 stages, commits and pushes; wave 7 submits and reviews
WAVE_NEEDS = {5: ("stage",), 6: ("stage", "commit", "push"), 7: ("submit",)}


class Handoff(NamedTuple):
    """The step a worker yields at: the next wave and the grants it lacks."""

    wave: int
    missing: tuple[str, ...]


def play(
    rep: Rehearsal, actor: Actor, *, continuing: bool = False
) -> Handoff | Result | None:
    """The session of ``actor`` from the first unfinished wave: before a wave whose grants it
    lacks it yields (``Handoff``); a refusing verb ends it (``Result``); else ``None``."""
    nxt = rep.wave0()
    assert isinstance(nxt, Next), nxt
    while 1 <= nxt.wave <= 7:
        missing = tuple(
            g for g in WAVE_NEEDS.get(nxt.wave, ()) if not getattr(actor, g)
        )
        if missing:
            return Handoff(nxt.wave, missing)
        res = rep.do_wave(nxt.wave, rerun=continuing)
        if res is not None:
            return res
        continuing = False
        nxt = rep.next()
    return None


def origin_heads(rep: Rehearsal) -> dict[str, str]:
    out = real_git(
        rep.origin,
        "for-each-ref",
        "--format=%(refname:short) %(objectname)",
        "refs/heads",
    )
    return dict(ln.split(" ") for ln in out.splitlines())


def one_run_completed(rep: Rehearsal, heads_before: dict[str, str]) -> None:
    """One saved run, one commit, one push of the feature branch only, one ``pr create``."""
    assert rep.say("next").line == "next: 8 -"
    assert rep.git("rev-list", "--count", f"origin/{rep.dev}..HEAD") == "1"
    heads = origin_heads(rep)
    assert heads[FEATURE] == rep.git("rev-parse", "HEAD")
    assert {k: v for k, v in heads.items() if k != FEATURE} == heads_before
    assert len([c for c in rep.git_calls() if c[:1] == ["push"]]) == 1
    assert len([c for c in rep.gh.calls() if c[:2] == ["pr", "create"]]) == 1
    assert len(list(rep.path(".dev/skill-creator").iterdir())) == 1


def test_authorized_continuation(make):
    submit_ref = (CREATOR_DIR / "refs" / "submit.md").read_text(encoding="utf-8")
    skill = (CREATOR_DIR / "SKILL.md").read_text(encoding="utf-8")
    # the harness models the rule the shipped text states: the same two points and the stop
    assert "before wave 5" in submit_ref and "again before wave 6" in submit_ref
    assert "stop at that step with `E-SKC-STEP-FAILED`" in submit_ref
    assert "No grant transfers to another session." in skill
    # 1. the ordinary authorized session continues end to end
    rep = make()
    heads = origin_heads(rep)
    assert play(rep, ORDINARY) is None
    one_run_completed(rep, heads)
    # 2. the governed worker with Full Submit approval continues for its recorded branch
    rep = make()
    heads = origin_heads(rep)
    assert play(rep, FULL_SUBMIT) is None
    one_run_completed(rep, heads)
    assert "pushed: yes" in rep.read(f"{rep.run}/commit.md")
    # ... and a refused plan gate prevents the push
    rep = make(wave=6)
    rep.set_uv(gate=GATE_REFUSED)
    res = play(rep, FULL_SUBMIT)
    assert isinstance(res, Result) and res.line.startswith(
        "gate: refused E-SKC-PLAN-GATE"
    )
    assert rep.say("push-check").code == 1
    assert not [c for c in rep.git_calls() if c[:1] == ["push"]]
    assert FEATURE not in origin_heads(rep)
    # 3. a worker with only a local-commit grant, and a worker without staging authority:
    # no staging, commit or publication in the run, and a hand-off before attended implement
    for worker in (LOCAL_COMMIT_ONLY, NO_STAGING):
        rep = make()
        heads = origin_heads(rep)
        handed = play(rep, worker)
        assert handed == Handoff(5, ("stage",)), worker.name
        assert rep.git_write_calls() == [] and rep.git("diff", "--cached") == ""
        assert rep.stand_in_calls.get("build") is None
        assert rep.gh.calls() == [] and origin_heads(rep) == heads
        # what the coordinator reads: the invocation, checkout and branch, run folder, the
        # last proof, the plan and the ledger
        assert f"description: {DESC}" in rep.read(f"{rep.run}/preflight.md")
        assert f"branch: {FEATURE}" in rep.read(f"{rep.run}/baseline.txt")
        assert rep.path(f"{rep.run}/workflow/return-contract.yaml").exists()
        assert rep.path(f"{PLAN_FOLDER}/{PKG_ID}/{PKG_ID}.md").exists()
        assert rep.path(f"{PLAN_FOLDER}/{PKG_ID}/progress.md").exists()
        # the authorized coordinator continues the same saved run, with no new intake, name
        # check, replanning or duplicate work
        counts = dict(rep.stand_in_calls)
        rep.verbs.clear()
        assert play(rep, ORDINARY, continuing=True) is None
        assert "name-check" not in rep.verbs
        assert {k: rep.stand_in_calls[k] for k in counts} == counts
        assert rep.stand_in_calls["build"] == 1 and rep.stand_in_calls["pr-submit"] == 1
        one_run_completed(rep, heads)
    # 4. a restriction after the archive: attended implement ran and moved the package to
    # done/, so Workflow's original report path no longer exists
    rep = make()
    heads = origin_heads(rep)
    handed = play(rep, RESTRICTED_AFTER_ARCHIVE)
    assert handed == Handoff(6, ("commit", "push"))
    original = f"{PLAN_FOLDER}/{PKG_ID}/{PKG_ID}.md"
    assert not rep.path(original).exists()
    assert rep.path(f".dev/tasks/done/{PKG_ID}/{PKG_ID}.md").exists()
    contract = rep.read(f"{rep.run}/workflow/return-contract.yaml")
    assert f"report_path: {original}" in contract  # unchanged
    assert rep.git_write_calls() == [] and rep.gh.calls() == []
    counts = dict(rep.stand_in_calls)
    rep.verbs.clear()
    assert play(rep, ORDINARY, continuing=True) is None
    assert rep.verbs[: len(W0)] == W0 and "name-check" not in rep.verbs
    assert not rep.path(f"{rep.run}/workflow-2").exists()
    assert (
        rep.stand_in_calls.get("build") == counts["build"] == 1
    )  # nothing built again
    assert rep.stand_in_calls["workflow"] == counts["workflow"] == 1
    one_run_completed(rep, heads)
    # 5. no authorized coordinator: the transfer is impossible, so the session stops at the
    # restricted step with E-SKC-STEP-FAILED; it performed nothing and asked for no right
    rep = make()
    heads = origin_heads(rep)
    handed = play(rep, NO_STAGING)
    assert isinstance(handed, Handoff) and handed.wave == 5
    # the shipped text says so, in both the reference and the skill file
    for shipped in (submit_ref, skill):
        assert "There is no permission request, no worker flag" in shipped
        assert (
            "stop at that step with `E-SKC-STEP-FAILED`, the reason and the resume line"
            in shipped
        )
    assert rep.git_write_calls() == [] and rep.git("diff", "--cached") == ""
    assert rep.gh.calls() == [] and origin_heads(rep) == heads
    assert rep.stand_in_calls.get("build") is None
    # the saved files stay, so a later authorized session still resumes the same run
    assert play(rep, ORDINARY, continuing=True) is None
    one_run_completed(rep, heads)


# ---------------------------------------------------------------------------
# From need to working result: an addition no starter covers, carried by one reference
# ---------------------------------------------------------------------------
# The morning briefing of the design (section 2.2): the same pull request can turn up in two
# reports and must appear once. The stand-ins write what each callee's file documents, with
# the stable reference in every handoff; the harness plays the session's meaning check
# (``chain_gap``) after each wave and on every rerun. The delivered script and its test are
# real Python files that the check runs: a reference alone is not coverage.

BRIEFING = "morning"
DEDUPE_PY = '''"""Merge reports of the same pull request into one entry."""


def dedupe(reports):
    seen = set()
    entries = []
    for report in reports:
        if report["pr"] in seen:
            continue
        seen.add(report["pr"])
        entries.append(report)
    return entries
'''
NOOP_DEDUPE_PY = '''"""A pass-through: it merges nothing."""


def dedupe(reports):
    return list(reports)
'''
BRIEFING_PY = '''"""Print the morning briefing: one line per pull request."""

import json
import sys

from dedupe import dedupe


def render(reports):
    return [f"#{r['pr']} {r['title']}" for r in dedupe(reports)]


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as handle:
        print("\\n".join(render(json.load(handle))))
'''
PLAIN_BRIEFING_PY = '''"""Print the morning briefing: one line per report."""

import json
import sys


def render(reports):
    return [f"#{r['pr']} {r['title']}" for r in reports]


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as handle:
        print("\\n".join(render(json.load(handle))))
'''
TEST_BRIEFING_PY = '''"""Two reports of the same pull request give one entry."""

from briefing import render

reports = [
    {"pr": 7, "title": "Fix the cache", "source": "ci"},
    {"pr": 7, "title": "Fix the cache", "source": "chat"},
]
entries = render(reports)
assert len(entries) == 1, entries
print("ok")
'''
TEST_PLAIN_PY = '''"""Two different pull requests give two entries."""

from briefing import render

reports = [
    {"pr": 7, "title": "Fix the cache", "source": "ci"},
    {"pr": 8, "title": "Add the log", "source": "chat"},
]
entries = render(reports)
assert len(entries) == 2, entries
print("ok")
'''
TWO_REPORTS_OF_ONE_PR = [
    {"pr": 7, "title": "Fix the cache", "source": "ci"},
    {"pr": 7, "title": "Fix the cache", "source": "chat"},
]
TWO_PULL_REQUESTS = [
    {"pr": 7, "title": "Fix the cache", "source": "ci"},
    {"pr": 8, "title": "Add the log", "source": "chat"},
]
DEDUPE_PATH = f"{BRIEFING}/dedupe.py"
BRIEFING_PATH = f"{BRIEFING}/briefing.py"
TEST_BRIEFING_PATH = f"{BRIEFING}/test_briefing.py"
# the link a case is stopped at, when it is not the omission's own name
LINK_OF = {
    "skipped_review": "review",
    "disconnected_script": "connection",
    "two_entries": "result",
}
FIRST_UNMET = {
    "requirement": 1,
    "rationale": 2,
    "component": 3,
    "behaviour": 3,
    "unsupported_none": 3,
    "task": 4,
    "criterion": 4,
    "review": 4,
    "skipped_review": 4,
    "script": 5,
    "disconnected_script": 5,
    "test": 5,
    "result": 5,
    "two_entries": 5,
}


class ChainCase(NamedTuple):
    """One need: ``added`` has an addition with a stable reference, ``none`` a reasoned
    ``Added: none``; ``omit`` names the link the run leaves out."""

    ref: str = "ADD-01"
    kind: str = "added"
    omit: str | None = None

    @property
    def expected(self) -> int:  # entries the original need asks for
        return 1 if self.kind == "added" else 2

    @property
    def reports(self) -> list[dict]:
        return TWO_REPORTS_OF_ONE_PR if self.kind == "added" else TWO_PULL_REQUESTS


def run_python(rep: Rehearsal, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-B", *args],
        cwd=rep.work,
        env={"PYTHONDONTWRITEBYTECODE": "1", "HOME": str(rep.home)},
        text=True,
        capture_output=True,
        stdin=subprocess.DEVNULL,
        timeout=60,
    )


def observe(rep: Rehearsal, reports: list[dict]) -> int:
    """Run the delivered briefing on ``reports`` and count its entries; -1 when it fails."""
    fixture = rep.root / "reports.json"
    fixture.write_text(json.dumps(reports), encoding="utf-8")
    res = run_python(rep, BRIEFING_PATH, str(fixture))
    return len(res.stdout.split("\n")) - 1 if res.returncode == 0 else -1


def chain_intake(case: ChainCase) -> str:
    text = INTAKE_TEXT
    if case.omit == "requirement":
        return text
    need = (
        "the morning briefing lists each pull request once, although the same pull request "
        "can turn up in two reports"
        if case.kind == "added"
        else "the morning briefing prints every pull request of its reports"
    )
    return (
        f"{text}\n## The need\n\nNeed: {need}.\nFailure example: two entries for one.\n"
    )


def chain_merged(case: ChainCase) -> str:
    lines = ["# Merged requirements", "", "## Findings"]
    if case.kind == "none":
        lines += [
            "- Gap: none; the starters cover the need.",
            "- Reuse: the starter briefing prints every report.",
            "- Added: none.",
            "- Reason: the need adds no behaviour that no starter covers.",
        ]
    else:
        lines += [
            "- Gap: the starters do not merge duplicate reports.",
            "- Reuse: none found in the repository.",
            f"- Proposed addition {case.ref}: a deduplication script and its test.",
        ]
        if case.omit != "rationale":
            lines.append(
                "- Reason: the same pull request would be counted twice otherwise."
            )
    return "\n".join(lines) + "\n"


def chain_spec(case: ChainCase) -> str:
    spec = spec_text()
    row = "| new script | Added | ADD-01, a need no starter covers |"
    assert row in spec
    if case.kind == "none" or case.omit in ("unsupported_none", "none_without_reason"):
        reason = (
            ""
            if case.omit == "none_without_reason"
            else ", because the starter briefing already prints every report"
        )
        return spec.replace(row, f"Added: none{reason}")
    cells = [
        DEDUPE_PATH,
        "Added",
        case.ref,
        "the same pull request in two reports must appear once",
        "the starters do not merge duplicate reports",
        f"{DEDUPE_PATH}, used by {BRIEFING_PATH} before rendering",
        "two reports of the same pull request give one entry",
        f"{TEST_BRIEFING_PATH} asserts one entry",
    ]
    if case.omit == "component":
        cells[5] = ""
    if case.omit == "behaviour":
        cells[6] = ""
    if case.omit == "empty_added_row":
        cells[2:] = [""] * 6
    return spec.replace(row, "| " + " | ".join(cells) + " |")


def chain_plan(pkg: str, case: ChainCase) -> str:
    ref = case.ref
    if case.kind == "none":
        return (
            f"# Plan {pkg}\n\n## Task 1: the briefing and its check\n\n"
            f"Adds `{BRIEFING_PATH}` and `{TEST_BRIEFING_PATH}`.\n\n"
            "Acceptance criteria:\n- the briefing prints both pull requests\n"
        )
    task = f"{ref} the deduplication script and its use in the briefing"
    test_task = f"{ref} the functional test of the briefing"
    if case.omit == "task":
        task, test_task = "the briefing", "its check"
    criteria = f"- {ref}: two reports of the same pull request give one entry"
    if case.omit == "criterion":
        criteria = "- the files exist"
    return (
        f"# Plan {pkg}\n\n## Task 1: {task}\n\n"
        f"Adds `{DEDUPE_PATH}` and connects it to `{BRIEFING_PATH}`.\n\n"
        f"Acceptance criteria:\n{criteria}\n\n## Task 2: {test_task}\n\n"
        f"Adds `{TEST_BRIEFING_PATH}`.\n\nAcceptance criteria:\n{criteria}\n"
    )


def install_chain(rep: Rehearsal, case: ChainCase) -> None:
    """Make every stand-in of ``rep`` write the evidence of ``case``."""
    rep.intake_text = chain_intake(case)
    rep.merged_text = chain_merged(case)
    rep.spec = chain_spec(case)
    rep.plan_text = chain_plan(rep.pkg, case)
    if case.kind == "added" and case.omit != "review":
        rep.reflect_report = (
            f"# Review\n\n- {case.ref}: the plan connects the script to the briefing "
            "and covers its test.\n"
        )
    elif case.kind == "added":
        rep.reflect_report = "# Review\n\n- No omission found.\n"
    briefing = BRIEFING_PY if case.kind == "added" else PLAIN_BRIEFING_PY
    if case.omit == "disconnected_script":
        briefing = PLAIN_BRIEFING_PY
    dedupe = NOOP_DEDUPE_PY if case.omit == "two_entries" else DEDUPE_PY
    first = [BRIEFING_PATH] if case.kind == "none" else [DEDUPE_PATH, BRIEFING_PATH]
    if case.omit == "script":
        first = [BRIEFING_PATH]
    rep.task_map = {"1": first}
    if case.omit != "test":
        rep.task_map["2"] = [TEST_BRIEFING_PATH]
    rep.contents = {
        DEDUPE_PATH: dedupe,
        BRIEFING_PATH: briefing,
        TEST_BRIEFING_PATH: TEST_BRIEFING_PY if case.kind == "added" else TEST_PLAIN_PY,
    }
    rep.cover = lambda wave: chain_gap(rep, case, wave)


def chain_evidence(rep: Rehearsal, case: ChainCase) -> Callable[[], str]:
    """The task evidence the build records: expected and observed entries of a real run."""

    def text() -> str:
        if case.omit == "result":
            return "# Final evidence\n\nThe briefing was built.\n"
        observed = observe(rep, case.reports)
        return f"# Final evidence\n\nexpected: {case.expected}\nobserved: {observed}\n"

    return text


def delivered(rep: Rehearsal) -> set[str]:
    """The files= entries of every latest complete record of the ledger."""
    out: set[str] = set()
    for ln in ledger_text(rep).splitlines():
        if ": complete " in ln:
            out |= set(ln.split(" files=", 1)[1].split(","))
    return out


def chain_structure(rep: Rehearsal, case: ChainCase) -> str | None:
    """The structure of an addition's delivery: the script, its use, its test."""
    files = delivered(rep)
    if case.kind == "added":
        if DEDUPE_PATH not in files or not rep.path(DEDUPE_PATH).is_file():
            return "script"
        use = rep.path(BRIEFING_PATH)
        text = use.read_text(encoding="utf-8") if use.is_file() else ""
        if "from dedupe import dedupe" not in text or "dedupe(reports)" not in text:
            return "connection"
    if TEST_BRIEFING_PATH not in files or not rep.path(TEST_BRIEFING_PATH).is_file():
        return "test"
    return None


def chain_gap(rep: Rehearsal, case: ChainCase, wave: int) -> str | None:
    """The first link of ``wave`` that its saved files do not carry, else None. A status, a
    heading or a repeated label is not coverage: wave 5 runs the delivered code."""
    ref = case.ref
    if wave == 1:
        text = rep.read(f"{rep.run}/intake.md")
        return None if re.search(r"^Need: \S.{20,}", text, re.M) else "requirement"
    merged = rep.read(f"{rep.run}/brainstorm/merged-requirements.md")
    if wave == 2:
        reason = re.search(r"^- Reason: (.+)$", merged, re.M)
        return None if reason and len(reason.group(1).split()) >= 4 else "rationale"
    adds = "Proposed addition" in merged
    if wave == 3:
        spec = rep.read(f"{rep.run}/design/{NAME}-spec.md")
        rows = [
            [c.strip() for c in ln.strip().strip("|").split("|")]
            for ln in spec.splitlines()
            if ln.startswith("|")
        ]
        rows = [r for r in rows if len(r) > 1 and r[1] == "Added"]
        if not adds:
            return None
        if not rows:
            return "unsupported_none"  # the spec drops an addition brainstorm found
        cells = rows[0]
        if len(cells) < 8 or cells[2] != ref:
            return "reference"
        for at, link in ((5, "component"), (6, "behaviour"), (7, "functional_check")):
            if not cells[at]:
                return link
        return None
    if wave == 4:
        if not adds:
            return None
        plan = rep.read(f"{rep.pkg_dir()}/{rep.pkg}.md").splitlines()
        if not any(ln.startswith("## Task") and ref in ln for ln in plan):
            return "task"
        if not any(
            ln.startswith("- ") and ref in ln and "one entry" in ln for ln in plan
        ):
            return "criterion"
        contract = rep.read(f"{rep.pkg_dir()}/return-contract.yaml")
        report = re.search(r"^reflect_report_path: (.+)$", contract, re.M)
        covered = "reflect_status: success" in contract and report is not None
        if covered and rep.path(report.group(1)).is_file():
            covered = ref in rep.read(report.group(1))
        return None if covered else "review"
    structure = chain_structure(rep, case)
    if structure:
        return structure
    final = rep.read(f"{rep.pkg_dir()}/artifacts/final.md")
    recorded = dict(re.findall(r"^(expected|observed): (-?\d+)$", final, re.M))
    ran = run_python(rep, TEST_BRIEFING_PATH)
    observed = observe(rep, case.reports)
    result_ok = (
        recorded.get("expected") == recorded.get("observed") == str(case.expected)
        and observed == case.expected
        and ran.returncode == 0
    )
    return None if result_ok else "result"


def play_chain(
    rep: Rehearsal, case: ChainCase, *, resume: bool = False
) -> Result | None:
    """The session from the first unfinished wave through wave 5, with the meaning check
    after each wave and, on a rerun, over every wave the proofs call finished."""
    install_chain(rep, case)
    nxt = rep.wave0()
    assert isinstance(nxt, Next), nxt
    stop = rep.recheck(nxt.wave - 1)
    if stop is not None:
        return stop
    while nxt.wave <= 5:
        kw: dict[str, object] = {}
        if nxt.wave == 4 and case.omit == "skipped_review":
            kw["reflect"] = "skipped"
        if nxt.wave == 5:
            kw.update(tasks=len(rep.task_map), evidence=chain_evidence(rep, case))
        res = rep.do_wave(nxt.wave, rerun=resume, **kw)
        if res is not None:
            return res
        nxt = rep.next()
    return None


def nothing_published(rep: Rehearsal, wave: int) -> None:
    """A stop at ``wave``: no later stand-in ran, nothing staged by the run, committed, pushed
    or submitted."""
    later = {"brainstorm": 2, "design": 3, "workflow": 4, "build": 5, "pr-submit": 7}
    assert not [k for k, n in later.items() if n > wave and k in rep.stand_in_calls]
    assert rep.git_write_calls() == [] and rep.gh.calls() == []
    assert not rep.path(f"{rep.run}/commit.md").exists()
    assert rep.git("rev-list", "--count", f"origin/{rep.dev}..HEAD") == "0"
    assert not rep.path(f"{rep.run}/after-build.txt").exists()


PROOF = REPO_ROOT / ".dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts"


def test_added_behaviour_reaches_verification(make):
    lines = [
        "# Task 17 proof: an added behaviour reaches the final verification",
        "",
        "Scenario: the morning briefing of the design. The same pull request is in two",
        "reports; the briefing must list it once. The stand-ins carry one stable reference",
        "through intake, merged requirements, the spec's Added row, the plan's task and",
        "criterion, the review's coverage, the delivered script and its test, and the final",
        "evidence. The delivered files are real Python, run by the check below.",
        "",
    ]
    for ref in ("ADD-01", "REQ-DEDUP-7"):
        case = ChainCase(ref)
        rep = make()
        assert play_chain(rep, case) is None  # waves 1 to 5, every link covered
        for wave in (6, 7):
            assert rep.do_wave(wave) is None
        # the real result: two reports of the same pull request give exactly one entry
        expected, actual = 1, observe(rep, TWO_REPORTS_OF_ONE_PR)
        assert actual == expected
        assert run_python(rep, TEST_BRIEFING_PATH).stdout.strip() == "ok"
        assert "expected: 1\nobserved: 1" in rep.read(
            f"{rep.pkg_dir()}/artifacts/final.md"
        )
        assert {DEDUPE_PATH, TEST_BRIEFING_PATH} <= set(
            committed(rep)
        )  # delivered, published
        # the plan and the review carry the reference; the spec's Added row names it
        assert ref in rep.read(f"{rep.pkg_dir()}/{rep.pkg}.md")
        assert ref in rep.read(".dev/reflect/review.md")
        # removing the deduplication: the structure still passes, the functional test fails
        rep.put(DEDUPE_PATH, NOOP_DEDUPE_PY)
        assert chain_structure(rep, case) is None
        broken = observe(rep, TWO_REPORTS_OF_ONE_PR)
        assert broken == 2 and run_python(rep, TEST_BRIEFING_PATH).returncode != 0
        assert chain_gap(rep, case, 5) == "result"
        rep.put(DEDUPE_PATH, DEDUPE_PY)
        # removing the test from the delivered files fails the delivery check
        rep.path(TEST_BRIEFING_PATH).unlink()
        assert chain_gap(rep, case, 5) == "test"
        lines += [
            f"## Reference {ref}",
            "",
            "- chain: intake need, merged requirement with reason, Added row, task, criterion,",
            "  review coverage, delivered script, delivered test, final evidence: all covered",
            f"- expected entries: {expected}",
            f"- actual entries (briefing run on two reports of pull request 7): {actual}",
            "- delivered test file run on its own: prints ok, exit 0",
            f"- published: {DEDUPE_PATH} and {TEST_BRIEFING_PATH} are in the commit",
            "- mutation, deduplication replaced by a pass-through: structure check passes,",
            f"  actual entries {broken}, test exit non-zero, verification gap: result",
            "- mutation, test removed from the delivered files: verification gap: test",
            "",
        ]
    if PROOF.is_dir():  # the package folder of this plan, while the plan is open
        (PROOF / "t17-added-proof.md").write_text("\n".join(lines), encoding="utf-8")


MISSING = [
    "requirement",
    "rationale",
    "component",
    "behaviour",
    "task",
    "criterion",
    "review",
    "script",
    "test",
    "result",
    "skipped_review",
    "empty_added_row",
    "unsupported_none",
    "none_without_reason",
    "disconnected_script",
    "two_entries",
]
# the mechanical refusal of the spec's own Template use check, before the meaning check
MECHANICAL = {
    "empty_added_row": "wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete added_row_empty",
    "none_without_reason": "wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete added_none_unreasoned",
}


@pytest.mark.parametrize("omit", MISSING)
def test_missing_addition_coverage(make, omit):
    case = ChainCase(omit=omit)
    rep = make()
    stop = play_chain(rep, case)
    assert stop is not None and stop.code == 1 and len(stop.lines) == 1
    if omit in MECHANICAL:
        wave, expect = 3, MECHANICAL[omit]
    else:
        wave = FIRST_UNMET[omit]
        link = LINK_OF.get(omit, omit)
        expect = f"coverage: refused E-SKC-STEP-FAILED {wave} {link}"
    assert stop.line == expect, stop.stdout
    nothing_published(rep, wave)
    # the proofs of the waves before and of this wave may all read ok: the stop is the meaning
    if omit not in MECHANICAL and wave >= 2:
        assert rep.last("wave-check").code == 0
    # on a rerun the saved evidence is read again: the same stop, nothing built or published
    calls = dict(rep.stand_in_calls)
    again = play_chain(rep, case, resume=True)
    assert again is not None and again.line == expect, again
    if (
        omit not in MECHANICAL
    ):  # the proofs count the wave finished, so no stand-in runs again
        assert rep.stand_in_calls == calls
    nothing_published(rep, wave)


def test_justified_variation_and_none(make, tmp_path):
    # a fully covered need with a reasoned Added: none: no addition, no extra feature, no pause
    rep = make()
    assert play_chain(rep, ChainCase("none", kind="none")) is None
    for wave in (6, 7):
        assert rep.do_wave(wave) is None
    assert DEDUPE_PATH not in committed(rep) and TEST_BRIEFING_PATH in committed(rep)
    assert observe(rep, TWO_PULL_REQUESTS) == 2  # the original need is still verified
    assert rep.say("next").line == "next: 8 -"
    assert all(n == 1 for n in rep.stand_in_calls.values())
    # a justified departure: a longer reference, a new script with its own test file
    rep = make()
    long_ref = "ADD-2026-12-PR-DEDUP-LONG-REFERENCE-01"
    assert play_chain(rep, ChainCase(long_ref)) is None
    for wave in (6, 7):
        assert rep.do_wave(wave) is None
    assert long_ref in rep.read(f"{rep.pkg_dir()}/{rep.pkg}.md")
    assert rep.say("next").line == "next: 8 -"
    # the shared checks accept both valid shapes of a generated skill, and still fail a pair
    # that lost its Activation or its required frontmatter
    plain = build_sample(tmp_path / "plain")
    for run in sample_checks(plain).values():
        run()
    varied = build_sample(tmp_path / "varied")
    skill_md = varied.skill / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    # an additional wave column
    head, rest = text.split("| Wave |", 1)
    table, tail = rest.split("\n\n", 1)
    wide = []
    for i, ln in enumerate(("| Wave |" + table).splitlines()):
        cells = ln.strip().strip("|").split("|")
        cells.insert(5, {0: " Notes ", 1: "---"}.get(i, " a note "))
        wide.append("|" + "|".join(cells) + "|")
    skill_md.write_text(head + "\n".join(wide) + "\n\n" + tail, encoding="utf-8")
    # intentional template syntax and literal braces in a ref
    ref = varied.skill / "refs" / "work.md"
    ref.write_text(
        ref.read_text(encoding="utf-8")
        + '\nThe mail template uses {{name}} and {{ date }} on purpose, and {"a": 1}.\n',
        encoding="utf-8",
    )
    # a new script of its own with its own test file, justified by the need
    script = varied.skill / "scripts" / "dedupe.py"
    script.parent.mkdir()
    script.write_text(DEDUPE_PY, encoding="utf-8")
    text = skill_md.read_text(encoding="utf-8")
    skill_md.write_text(
        text.replace(
            "| `refs/work.md` | sample text |",
            "| `refs/work.md` | sample text |\n| `scripts/dedupe.py` | the script of the need |",
            1,
        ),
        encoding="utf-8",
    )
    own_test = varied.root / "tests" / "skills" / "test_sample_dedupe.py"
    own_test.write_text(
        "def test_dedupe() -> None:\n    assert True\n", encoding="utf-8"
    )
    checks = sample_checks(varied)
    checks["check_tests"] = lambda: check_tests(
        varied.root,
        varied.skill,
        test_paths=(
            Path("tests/skills/test_sample_protocol.py"),
            Path("tests/skills/test_sample_dedupe.py"),
        ),
    )
    for run in checks.values():
        run()
    # prose in place of the wave table
    text = skill_md.read_text(encoding="utf-8")
    start = text.index("| Wave |")
    end = text.index("\n\n", start)
    prose = (
        "Wave 0 reads the arguments. Wave 1 follows `refs/work.md` and fills "
        "`templates/result.md`; it ends when the result is filled."
    )
    skill_md.write_text(text[:start] + prose + text[end:], encoding="utf-8")
    checks = sample_checks(varied)
    checks["check_waves"] = lambda: check_waves(
        varied.skill, carried=frozenset({"refs/work.md", "templates/result.md"})
    )
    checks["check_tests"] = lambda: None
    for run in checks.values():
        run()
    # the broken pair still fails: no Activation, no required frontmatter
    broken = build_sample(tmp_path / "no-activation")
    cmd = broken.command.read_text(encoding="utf-8")
    broken.command.write_text(
        cmd.replace("## Activation", "## Start", 1), encoding="utf-8"
    )
    with pytest.raises(AssertionError, match=r"## Activation headings"):
        sample_checks(broken)["check_pair"]()
    broken = build_sample(tmp_path / "no-tools")
    body = broken.skill / "SKILL.md"
    body.write_text(
        re.sub(
            r"^allowed-tools:.*\n", "", body.read_text(encoding="utf-8"), flags=re.M
        ),
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match=r"allowed-tools is missing"):
        sample_checks(broken)["check_frontmatter"]()


# ---------------------------------------------------------------------------
# Publication, pull request and end-to-end (group G14, part 3)
# ---------------------------------------------------------------------------

THIRD_PACKAGE = ".dev/tasks/to-do/TASK-WF-third-20261102-000000/notes.md"
SECOND_PACKAGE = ".dev/tasks/to-do/TASK-WF-second-20261103-000000/notes.md"
SUBMIT_REF = CREATOR_DIR / "refs" / "submit.md"


def key_of(rep: Rehearsal) -> str:
    return rep.run.rsplit("/", 1)[1]


def pushes(rep: Rehearsal) -> list[list[str]]:
    return [c for c in rep.git_calls() if c[:1] == ["push"]]


def commit_calls(rep: Rehearsal) -> list[list[str]]:
    return [c for c in rep.git_calls() if c[:1] == ["commit"]]


def lines_of(rep: Rehearsal, label: str) -> list[str]:
    """Every line the verb ``label`` printed so far, oldest first."""
    return [r.line for lab, r in rep.results if lab == label]


def stage_step(rep: Rehearsal) -> bool:
    """``stage-plan`` and ``stage-guard --at commit``; true when the plan says ``adopt``."""
    res = rep.say("stage-plan", "--plan-id", rep.pkg, "--key", key_of(rep))
    assert res.code == 0, res.stdout
    adopt = res.line.startswith("stage-plan: adopt")
    res = rep.say("stage-guard", "--at", "commit")
    assert res.code == 0, res.stdout
    return adopt


def git_lines_one_to_three(rep: Rehearsal, adopt: bool = False) -> None:
    if not adopt:
        for argv in rep.git_lines()[:3]:
            rep.wgit(*argv)


def commit_step(rep: Rehearsal) -> None:
    """Wave 6 up to ``record-commit``, as the session plays it."""
    adopt = stage_step(rep)
    git_lines_one_to_three(rep, adopt)
    res = rep.say(
        "record-commit", "--key", key_of(rep), *(["--adopt"] if adopt else [])
    )
    assert res.code == 0, res.stdout


def gate_step(rep: Rehearsal) -> None:
    res = rep.say("gate")
    assert res.code == 0, res.stdout


def push_check_needed(rep: Rehearsal) -> None:
    res = rep.say("push-check")
    assert res.line == f"push-check: needed {FEATURE}", res.stdout


# -- the commit ----------------------------------------------------------------------


def test_unrelated_package_stays_staged_and_out_of_the_commit(make):
    rep = make(wave=5)
    # a third package, already staged in full before the build
    rep.put(THIRD_PACKAGE, "the third package\n")
    rep.git("add", "--", THIRD_PACKAGE)
    assert rep.do_wave(5) is None
    # a second package that is still untracked when wave 6 starts
    rep.put(SECOND_PACKAGE, "the second package\n")
    assert rep.status().count(f"?? {SECOND_PACKAGE}") == 1
    assert rep.do_wave(6) is None
    staged = rep.git("diff", "--cached", "--name-only").splitlines()
    assert SECOND_PACKAGE in staged and THIRD_PACKAGE in staged
    assert SECOND_PACKAGE not in committed(rep)
    assert THIRD_PACKAGE not in committed(rep)
    record = rep.read(f"{rep.run}/commit.md")
    for path in (SECOND_PACKAGE, THIRD_PACKAGE):
        assert f"- {path} (other package: staged, not committed)" in record


def test_own_package_is_in_the_commit(make):
    for archive in ("done", "failed"):
        rep = make(wave=5)
        assert rep.do_wave(5, archive=archive) is None
        if archive == "failed":  # the package stays in to-do/ and the proof warns
            assert lines_of(rep, "wave-check")[-1].startswith(
                "wave-check: warn 5 W-SKC-ARCHIVE-BLOCKED"
            )
        where = "done" if archive == "done" else "to-do"
        assert rep.pkg_dir() == f".dev/tasks/{where}/{PKG_ID}"
        assert rep.do_wave(6) is None  # the commit line does not fail
        mine = package_files(rep)
        assert mine and set(mine) <= set(committed(rep)), archive
        (call,) = commit_calls(rep)
        if archive == "done":
            # the entries the archive move left as added-then-deleted are never listed
            assert not [p for p in committed(rep) if f"/to-do/{PKG_ID}/" in p]
            assert not [a for a in call if f"/to-do/{PKG_ID}/" in a]
        assert set(mine) <= set(call)


def test_index_after_the_commit_keeps_unrelated_staged_work(make):
    rep = make(wave=5)
    rep.put("notes.txt", "the person's staged note\n")
    rep.git("add", "--", "notes.txt")
    rep.put(SECOND_PACKAGE, "an unrelated package\n")
    assert (
        rep.do_wave(5) is None
    )  # the stand-in build stages .dev/tasks, as implement does
    adopt = stage_step(rep)
    assert not adopt
    first, second, commit_line, _ = rep.git_lines()
    rep.wgit(*first)
    rep.wgit(*second)
    unrelated = ["notes.txt", SECOND_PACKAGE]
    before = rep.git("ls-files", "-s", "--", *unrelated)
    staged_before = set(rep.git("diff", "--cached", "--name-only").splitlines())
    assert set(unrelated) <= staged_before and set(rep.stage_list()) <= staged_before
    rep.wgit(*commit_line)
    # the same staged blobs after the --only commit, and no path of the commit is staged
    assert rep.git("ls-files", "-s", "--", *unrelated) == before
    staged_after = set(rep.git("diff", "--cached", "--name-only").splitlines())
    assert set(unrelated) <= staged_after
    assert not staged_after & set(rep.stage_list())
    # HEAD's tree holds the stage list and nothing else new
    assert committed(rep) == sorted(rep.stage_list())
    assert not set(unrelated) & set(committed(rep))


def test_rerun_after_the_commit_adopts_it_and_never_commits_twice(make):
    rep = make(wave=6)
    stage_step(rep)
    git_lines_one_to_three(rep)  # the session is cut off before record-commit
    head = rep.git("rev-parse", "HEAD")
    assert not rep.path(f"{rep.run}/commit.md").exists()
    nxt, stop = rep.rerun()
    assert isinstance(nxt, Next) and nxt.wave == 6 and stop is None, stop
    assert lines_of(rep, "stage-plan")[-1] == f"stage-plan: adopt {head}"
    assert f"commit: {head}" in rep.read(f"{rep.run}/commit.md")
    assert len(commit_calls(rep)) == 1
    assert rep.git("rev-list", "--count", f"origin/{rep.dev}..HEAD") == "1"


def commit_with_an_unrelated_file(rep: Rehearsal) -> None:
    """The session's three git lines, the commit line carrying one more staged path."""
    rep.put("notes.txt", "the person's staged note\n")
    rep.git("add", "--", "notes.txt")
    assert not stage_step(rep)
    first, second, commit_line, _ = rep.git_lines()
    for argv in (first, second, [*commit_line, "notes.txt"]):
        rep.wgit(*argv)
    assert "notes.txt" in committed(rep)


def not_recorded_and_not_published(rep: Rehearsal, heads: dict[str, str]) -> None:
    assert not rep.path(f"{rep.run}/commit.md").exists()
    res = rep.say("push-check")
    assert (res.code, res.stdout) == (2, ""), (res.stdout, res.stderr)
    assert res.stderr == (
        f"creator.sh push-check: {rep.run}/commit.md is missing: "
        "run record-commit first\n"
    )
    res = rep.say("wave-check", "--wave", "6")
    refusal(res, "wave-check", "6 E-SKC-COMMIT no_commit_record")
    assert pushes(rep) == [] and origin_heads(rep) == heads
    assert rep.gh.calls() == []


def test_record_commit_refuses_an_unrelated_file_in_the_commit(make):
    rep = make(wave=6)
    heads = origin_heads(rep)
    commit_with_an_unrelated_file(rep)
    res = rep.say("record-commit", "--key", key_of(rep))
    assert (res.code, res.stdout) == (
        1,
        "record-commit: refused E-SKC-COMMIT file_list_differs notes.txt\n",
    ), res.stderr
    not_recorded_and_not_published(rep, heads)


def test_adopt_refuses_an_unrelated_file_in_the_commit(make):
    rep = make(wave=6)
    heads = origin_heads(rep)
    commit_with_an_unrelated_file(rep)  # the session is cut off before record-commit
    head = rep.git("rev-parse", "HEAD")
    line = "record-commit: refused E-SKC-COMMIT outside_approved_set notes.txt"
    res = rep.say("record-commit", "--key", key_of(rep), "--adopt")
    assert (res.code, res.stdout) == (1, line + "\n"), res.stderr
    not_recorded_and_not_published(rep, heads)
    # the rerun finds the commit at HEAD, says adopt, and is refused the same way
    nxt, stop = rep.rerun()
    assert isinstance(nxt, Next) and nxt.wave == 6, nxt
    assert lines_of(rep, "stage-plan")[-1] == f"stage-plan: adopt {head}"
    assert stop is not None and (stop.code, stop.line) == (1, line)
    assert rep.git("rev-parse", "HEAD") == head
    not_recorded_and_not_published(rep, heads)


def test_gate_refusal_stops_before_the_push(make):
    rep = make(wave=6)
    rep.set_uv(gate=GATE_REFUSED)
    res = rep.do_wave(6)
    assert isinstance(res, Result) and res.code == 1
    assert res.line == "gate: refused E-SKC-PLAN-GATE"
    assert "plan gate: refused" in rep.read(f"{rep.run}/commit.md")
    assert "E-PLAN-GATE" in rep.read(
        f"{rep.run}/gate.json"
    )  # the refused package's code
    refusal(rep.say("push-check"), "push-check", "E-SKC-PLAN-GATE plan_gate_refused")
    assert pushes(rep) == [] and FEATURE not in origin_heads(rep)
    # the proof of wave 6 names the missing gate, never the push
    res = rep.say("wave-check", "--wave", "6")
    assert res.line.startswith("wave-check: refused 6 E-SKC-PLAN-GATE")


# -- the push ------------------------------------------------------------------------


def test_push_failed_once_then_retried_safely(make):
    rep = make(wave=6)
    heads = origin_heads(rep)
    commit_step(rep)
    gate_step(rep)
    push_check_needed(rep)
    failed = rep.wgit(
        *rep.git_lines()[3], check=False, env={"FAKE_GIT_FAIL_SUBCOMMAND": "push"}
    )
    assert failed.code != 0
    assert "pushed: no" in rep.read(f"{rep.run}/commit.md")
    assert FEATURE not in origin_heads(rep) and origin_heads(rep) == heads
    refusal(rep.say("record-push"), "record-push", "E-SKC-PUSH not_on_origin")
    # the rerun pushes the recorded commit
    nxt, stop = rep.rerun()
    assert isinstance(nxt, Next) and nxt.wave == 6 and stop is None, stop
    assert lines_of(rep, "push-check")[-1] == f"push-check: needed {FEATURE}"
    assert lines_of(rep, "record-push")[-1] == "record-push: ok"
    commit = rep.git("rev-parse", "HEAD")
    assert f"commit: {commit}" in rep.read(f"{rep.run}/commit.md")
    heads_after = origin_heads(rep)
    assert heads_after[FEATURE] == commit
    assert {k: v for k, v in heads_after.items() if k != FEATURE} == heads
    assert len(commit_calls(rep)) == 1
    assert rep.git("rev-list", "--count", f"origin/{rep.dev}..HEAD") == "1"
    # two push lines were made, the same one twice: the first failed and the second landed
    assert len(pushes(rep)) == 2 and pushes(rep)[0] == pushes(rep)[1]


def test_push_landed_but_not_recorded_is_not_pushed_again(make):
    rep = make(wave=6)
    commit_step(rep)
    gate_step(rep)
    push_check_needed(rep)
    rep.wgit(
        *rep.git_lines()[3]
    )  # the push succeeded, the session stopped before record-push
    assert "pushed: no" in rep.read(f"{rep.run}/commit.md")
    nxt, stop = rep.rerun()
    assert isinstance(nxt, Next) and nxt.wave == 6 and stop is None, stop
    assert lines_of(rep, "push-check")[-1] == "push-check: done"
    assert lines_of(rep, "record-push")[-1] == "record-push: ok"
    assert len(pushes(rep)) == 1


def _branch_moved(rep: Rehearsal) -> None:
    rep.git("checkout", "-q", "-b", "feature/other")


def _head_moved(rep: Rehearsal) -> None:
    rep.git("commit", "--allow-empty", "-q", "-m", "a later commit")


def _commit_gone(rep: Rehearsal) -> None:
    path = rep.path(f"{rep.run}/commit.md")
    text = path.read_text(encoding="utf-8")
    old = next(ln for ln in text.splitlines() if ln.startswith("commit: "))
    path.write_text(text.replace(old, "commit: " + "1" * 40, 1), encoding="utf-8")


PUSH_RETRY = {
    "branch_moved": _branch_moved,
    "head_moved": _head_moved,
    "commit_gone": _commit_gone,
}


@pytest.mark.parametrize("case", sorted(PUSH_RETRY))
def test_push_retry_refuses_when_the_branch_moved_or_the_commit_is_gone(make, case):
    rep = make(wave=6)
    heads = origin_heads(rep)
    commit_step(rep)
    gate_step(rep)
    PUSH_RETRY[case](rep)
    refusal(rep.say("push-check"), "push-check", f"E-SKC-PUSH {case}")
    assert pushes(rep) == [] and origin_heads(rep) == heads


# -- the pull request ----------------------------------------------------------------


def submit_forms_ok(rep: Rehearsal) -> None:
    """Every pr-submit call form arms the monitor at level 3 or resumes a log."""
    for form in rep.submit_calls:
        assert form.startswith("Skill sc:pr-submit-protocol "), form
        assert "--monitor 3" in form or " --resume " in form, form
        assert "--max-rounds" not in form and "retry" not in form, form


def only_reads_and_the_stand_in_create(rep: Rehearsal, creates: int = 1) -> None:
    """The fake gh holds read calls of the script and the stand-in's ``pr create`` only."""
    calls = rep.gh.calls()
    assert [c for c in calls if c[:2] != ["pr", "list"]] == rep.standin_gh
    assert len([c for c in calls if c[:2] == ["pr", "create"]]) == creates


def pr_folders(rep: Rehearsal) -> list[str]:
    return sorted(p.name for p in rep.path(rep.run).glob("pr-submit*"))


def log_rel(rep: Rehearsal, folder: str = "pr-submit", number: int = PR_NUMBER) -> str:
    return f"{rep.run}/{folder}/monitor-run-{number}.jsonl"


def test_no_pull_request_creates_once_and_a_rerun_resumes(make):
    rep = make(wave=7)
    folder = f"{rep.run}/pr-submit"
    # (the script prints the folder without a trailing slash)
    assert rep.say("pr-lookup").line == f"pr: create {folder}"
    rep.pr_submit(folder, terminal=None)  # events, and no terminal event
    # the first rerun resumes the cut-off log
    nxt, stop = rep.rerun(terminal=None)
    assert isinstance(nxt, Next) and nxt.wave == 7
    assert lines_of(rep, "pr-lookup")[-1] == f"pr: resume {log_rel(rep)}"
    assert stop is not None and stop.line.startswith(
        "wave-check: refused 7 E-SKC-STEP-FAILED no_terminal_event"
    )
    # the log then gets terminal_clean; another rerun finishes wave 7 and creates nothing
    rep.pr_resume(log_rel(rep))
    nxt, stop = rep.rerun()
    assert nxt == Next(8, "-") and stop is None
    url = f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}"
    assert rep.say("pr-lookup").line == f"pr: done {PR_NUMBER} {url}"
    only_reads_and_the_stand_in_create(rep)
    base = f"Skill sc:pr-submit-protocol --monitor 3 --base {rep.dev} --head {FEATURE} "
    assert rep.submit_calls[0].startswith(base)
    assert (
        rep.submit_calls[1:]
        == [f"Skill sc:pr-submit-protocol --resume {log_rel(rep)}"] * 2
    )
    submit_forms_ok(rep)


def test_pull_request_created_but_not_recorded_then_rerun_attaches(make):
    rep = make(wave=7)
    folder = f"{rep.run}/pr-submit"
    assert rep.say("pr-lookup").line == f"pr: create {folder}"
    # the stand-in creates the pull request and stops before any log exists (its folder does)
    rep.pr_submit(folder).unlink()
    assert rep.path(folder).is_dir() and not list(rep.path(folder).iterdir())
    nxt, stop = rep.rerun()
    assert isinstance(nxt, Next) and nxt.wave == 7 and stop is None, stop
    assert f"pr: attach {PR_NUMBER} {folder}-2" in lines_of(rep, "pr-lookup")
    only_reads_and_the_stand_in_create(rep)  # still exactly one pr create
    assert rep.submit_calls[-1] == (
        f"Skill sc:pr-submit-protocol --monitor 3 --pr {PR_NUMBER} --output-dir {folder}-2"
    )
    # a pull request attached after a lost create: the proof the script prints is a plain ok
    assert lines_of(rep, "wave-check")[-1] == "wave-check: ok 7"
    submit_forms_ok(rep)


def second_row(rep: Rehearsal) -> str:
    url = f"https://github.com/{REPO_SLUG}/pull/8"
    return f"8\tOPEN\t{url}\t{FEATURE}\t{rep.dev}\tfalse\n"


def test_two_matching_pull_requests_stop(make):
    rep = make(wave=7)
    rep.gh.on(r"^pr list ", stdout=rep.pr_row() + second_row(rep))
    res = rep.say("pr-lookup")
    refusal(res, "pr", "E-SKC-PR-LOOKUP ambiguous")
    assert (
        "7,8" in res.line
    )  # names what was found, and no create or attach line follows
    assert rep.stand_in_calls == {} and rep.gh.calls()[-1][:2] == ["pr", "list"]


@pytest.mark.parametrize("how", ["exit", "no-parse"])
def test_gh_read_error_stops(make, how):
    rep = make(wave=7)
    if how == "exit":
        rep.gh.on(r"^pr list ", stderr="HTTP 502", code=1)
    else:
        rep.gh.on(r"^pr list ", stdout="not a row of six fields\n")
    refusal(rep.say("pr-lookup"), "pr", "E-SKC-PR-LOOKUP read_failed")
    assert rep.stand_in_calls == {}


def _row(rep: Rehearsal, **change: str) -> str:
    fields = {
        "state": "OPEN",
        "url": f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}",
        "head": FEATURE,
        "base": rep.dev,
        "cross": "false",
    }
    fields.update(change)
    return (
        f"{PR_NUMBER}\t{fields['state']}\t{fields['url']}\t{fields['head']}\t"
        f"{fields['base']}\t{fields['cross']}\n"
    )


MISMATCH_CASES = {
    "other_repository": (
        lambda rep: _row(rep, url="https://github.com/other-org/widgets/pull/7"),
        "mismatch",
    ),
    "other_head": (lambda rep: _row(rep, head="feature/other"), "mismatch"),
    "other_base": (lambda rep: _row(rep, base=rep.stg), "mismatch"),
    "cross_repository": (lambda rep: _row(rep, cross="true"), "mismatch"),
    "closed": (lambda rep: _row(rep, state="CLOSED"), "closed CLOSED"),
    "merged": (lambda rep: _row(rep, state="MERGED"), "closed MERGED"),
}


@pytest.mark.parametrize("case", sorted(MISMATCH_CASES))
def test_mismatched_or_closed_pull_request_stops(make, case):
    rep = make(wave=7)
    row, expect = MISMATCH_CASES[case]
    rep.gh.on(r"^pr list ", stdout=row(rep))
    refusal(rep.say("pr-lookup"), "pr", f"E-SKC-PR-LOOKUP {expect}")
    assert rep.stand_in_calls == {} and rep.submit_calls == []


def test_attach_is_refused_when_a_log_of_the_pull_request_exists(make):
    rep = make(wave=7)
    rep.gh.on(
        r"^pr list ", stdout=rep.pr_row()
    )  # one OPEN row, the run folder holds no log
    default = f".dev/pr-monitor/pr-{PR_NUMBER}-20261222T100000Z"
    rep.pr_log(default, "terminal_halted", reason="needs_human_decision")
    res = rep.say("pr-lookup")
    refusal(
        res,
        "pr",
        "E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched",
    )
    assert "pr: attach" not in res.stdout
    # with that folder absent, the lost-create attach still works
    shutil.rmtree(rep.path(default))
    assert rep.say("pr-lookup").line == f"pr: attach {PR_NUMBER} {rep.run}/pr-submit"
    assert rep.stand_in_calls == {}


# -- wave 7: the result per pr-submit status -----------------------------------------

WAVE7_CASES = [
    ("terminal_clean", "all_findings_closed"),
    ("terminal_max_rounds", "round_cap_reached"),
    ("terminal_max_rounds", None),
    ("terminal_halted", "needs_human_decision"),
    ("terminal_timeout", "post_ready_window_timeout"),
    ("terminal_augment_no_response", "no_reviewer_answered"),
    ("terminal_failed", "misrouted_pr"),
]


def stop_tail(status: str, reason: str | None, detail: str = "unmatched") -> str:
    # the script prints no reason as ``reason=none``; the session's stop line words it
    # ``reason: none recorded`` (the spec's own wording for that case)
    return f"E-SKC-STEP-FAILED {status} reason={reason or 'none'} {detail}"


@pytest.mark.parametrize(
    ("status", "reason"),
    WAVE7_CASES,
    ids=[f"{s}-{'reason' if r else 'no-reason'}" for s, r in WAVE7_CASES],
)
def test_wave7_result_per_pr_submit_status(make, status, reason):
    skill = (CREATOR_DIR / "SKILL.md").read_text(encoding="utf-8")
    submit = SUBMIT_REF.read_text(encoding="utf-8")
    for held in (
        "status: complete | stopped",
        "pr_submit_status:",
        "pr_submit_reason:",
    ):
        assert held in skill
    rep = make(wave=7)
    res = rep.do_wave(7, terminal=status, reason=reason)
    if status == "terminal_clean":
        assert res is None and lines_of(rep, "wave-check")[-1] == "wave-check: ok 7"
        assert rep.say("next").line == "next: 8 -"
        assert rep.say("pr-lookup").line.startswith(f"pr: done {PR_NUMBER} ")
        return
    # a recorded failure ends the run as stopped, never as complete
    assert isinstance(res, Result) and res.code == 1
    assert res.line.startswith(f"wave-check: refused 7 {stop_tail(status, reason)}")
    assert rep.say("next").line == "next: 7 -"
    assert f"| `{status}`" in submit  # the stop's Recovery: line is in the table
    # the line is run again: the same stop, and nothing is called
    folders = pr_folders(rep)
    for _ in range(2):
        nxt, stop = rep.rerun()
        assert isinstance(nxt, Next) and nxt.wave == 7
        assert stop is not None and stop.code == 1
        assert stop.line == f"pr: refused {stop_tail(status, reason)} none_found"
    assert rep.stand_in_calls["pr-submit"] == 1 and len(rep.submit_calls) == 1
    only_reads_and_the_stand_in_create(rep)
    assert not [f for f in rep.submit_calls if "--pr" in f]
    assert pr_folders(rep) == folders == ["pr-submit"]


def test_log_without_terminal_event_is_not_complete_and_resumes(make):
    rep = make(wave=7)
    folder = f"{rep.run}/pr-submit"
    res = rep.do_wave(7, terminal=None)
    assert isinstance(res, Result) and res.line.startswith(
        "wave-check: refused 7 E-SKC-STEP-FAILED no_terminal_event"
    )
    assert rep.say("next").line == f"next: 7 {folder}"
    nxt, stop = rep.rerun(terminal=None)  # the resumed review is cut off again
    assert lines_of(rep, "pr-lookup")[-1] == f"pr: resume {log_rel(rep)}"
    assert stop is not None and "no_terminal_event" in stop.line
    assert not any(ln.startswith("pr: done") for ln in lines_of(rep, "pr-lookup"))
    # a folder with no log at all: not complete, and the lookup runs again on the rerun
    rep = make(wave=7)
    rep.path(f"{rep.run}/pr-submit").mkdir()
    res = rep.say("wave-check", "--wave", "7")
    assert res.code == 1 and res.line.startswith(
        "wave-check: refused 7 E-SKC-STEP-FAILED no_run_log"
    )
    assert rep.say("next").line == f"next: 7 {folder}-2"
    assert rep.say("pr-lookup").line == f"pr: create {folder}-2"
    assert not any(ln.startswith("pr: done") for ln in lines_of(rep, "pr-lookup"))


def stop_of(rep: Rehearsal) -> str:
    return rep.say("pr-lookup").line


def test_the_last_terminal_event_decides(make):
    # a round cap, and a later halt with its own reason: the halt decides
    rep = make(wave=7)
    res = rep.do_wave(
        7,
        terminal="terminal_max_rounds",
        reason="round_cap_reached",
        then=(("terminal_halted", "needs_human_decision"),),
    )
    assert isinstance(res, Result)
    assert res.line.startswith(
        f"wave-check: refused 7 {stop_tail('terminal_halted', 'needs_human_decision')}"
    )
    # a round cap with no later terminal event although the window was clean: it stays
    other = make(wave=7)
    res = other.do_wave(
        7,
        terminal="terminal_max_rounds",
        reason="round_cap_reached",
        then=(("poll_result", None),),
    )
    assert isinstance(res, Result)
    assert res.line.startswith(
        f"wave-check: refused 7 {stop_tail('terminal_max_rounds', 'round_cap_reached')}"
    )
    for r in (rep, other):  # neither rerun makes a call
        _, stop = r.rerun()
        assert stop is not None and stop.line.startswith(
            "pr: refused E-SKC-STEP-FAILED"
        )
        assert len(r.submit_calls) == 1 and r.stand_in_calls["pr-submit"] == 1
        only_reads_and_the_stand_in_create(r)
    assert "terminal_halted reason=needs_human_decision" in stop_of(rep)
    assert "terminal_max_rounds reason=round_cap_reached" in stop_of(other)


def test_terminal_failure_rerun_stops_without_a_new_review(make):
    rep = make(wave=7)
    res = rep.do_wave(
        7, terminal="terminal_timeout", reason="post_ready_window_timeout"
    )
    assert isinstance(res, Result)
    recovery = SUBMIT_REF.read_text(encoding="utf-8")
    assert "Review starts but never completes" in recovery
    expect = f"pr: refused {stop_tail('terminal_timeout', 'post_ready_window_timeout')}"
    for _ in range(2):  # the fake gh answers one OPEN row with that number
        assert rep.say("pr-lookup").line.startswith(expect)
    # a CLOSED row with the failed log in the newest run folder: the design's row says
    # "closed CLOSED", but step 1 of its own lookup lets a recorded failure in that folder
    # win. The script follows the second, so the stop names the recorded failure.
    rep.gh.on(r"^pr list ", stdout=rep.pr_row("CLOSED"))
    assert rep.say("pr-lookup").line.startswith(expect)
    assert len(rep.submit_calls) == 1 and rep.stand_in_calls["pr-submit"] == 1
    assert not [f for f in rep.submit_calls if "--pr" in f]
    only_reads_and_the_stand_in_create(rep)
    assert pr_folders(rep) == ["pr-submit"]
    # the closed row alone (no log of the run): the lookup refuses it as closed
    other = make(wave=7)
    other.gh.on(r"^pr list ", stdout=other.pr_row("CLOSED"))
    refusal(other.say("pr-lookup"), "pr", "E-SKC-PR-LOOKUP closed CLOSED")


# -- wave 7: a later review the person ran ------------------------------------------


def person_log(
    rep: Rehearsal,
    where: str = "default-folder",
    *,
    terminal: str | None = "terminal_clean",
    stamp: str = "110000",
    **kw: object,
) -> str:
    """A log ``L`` of the person's own pr-submit run, after the recorded failure ``F``: the
    run's next folder or pr-submit's default folder; the path relative to the checkout."""
    folder = (
        f"{rep.run}/pr-submit-2"
        if where == "run-folder"
        else f".dev/pr-monitor/pr-{PR_NUMBER}-20261222T{stamp}Z"
    )
    number = kw.pop("number", PR_NUMBER)
    kw = {"run_id": "run-b", "start": "2026-12-22T11:00:00Z", **kw}
    path = rep.pr_log(
        folder, terminal, number=number, reason=kw.pop("reason", None), **kw
    )  # type: ignore[arg-type]
    return str(path.relative_to(rep.work))


def after_halt(rep: Rehearsal, reason: str = "needs_human_decision") -> str:
    """Wave 7 played to a recorded ``terminal_halted`` failure; returns the first stop line."""
    res = rep.do_wave(7, terminal="terminal_halted", reason=reason)
    assert isinstance(res, Result) and res.code == 1
    return res.line


def halt_tail(reason: str = "needs_human_decision") -> str:
    return f"pr: refused E-SKC-STEP-FAILED terminal_halted reason={reason} "


@pytest.mark.parametrize("where", ["run-folder", "default-folder"])
def test_person_run_review_with_a_clean_log_completes_wave7(make, where):
    rep = make(wave=7)
    after_halt(rep)
    later = person_log(rep, where)
    url = f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}"
    assert rep.say("pr-lookup").line == f"pr: done {PR_NUMBER} {url} person-run={later}"
    res = rep.say("wave-check", "--wave", "7")
    assert res.line == f"wave-check: warn 7 W-SKC-PR-ATTACHED person-run={later}"
    assert res.code == 0 and rep.say("next").line == "next: 8 -"
    # no call by the creator after the recorded failure
    assert len(rep.submit_calls) == 1 and rep.stand_in_calls["pr-submit"] == 1
    only_reads_and_the_stand_in_create(rep)


UNMATCHED = {
    "revision": (lambda rep: {"sha": "a" * 40}, "same_revision"),
    "repository": (lambda rep: {"repo": "other-org/widgets"}, "same_repository"),
    "branch": (lambda rep: {"head": "feature/other"}, "same_head_branch"),
    "other_pr": (lambda rep: {"number": PR_NUMBER + 1}, None),
    "earlier": (lambda rep: {"start": "2026-12-22T09:00:00Z"}, "written_after"),
    "no_timestamp": (lambda rep: {"stamped": False}, "written_after"),
}


@pytest.mark.parametrize("case", list(UNMATCHED))
def test_clean_log_that_does_not_match_is_not_accepted(make, case):
    rep = make(wave=7)
    after_halt(rep)
    change, failed = UNMATCHED[case]
    later = person_log(rep, **change(rep))
    res = rep.say("pr-lookup")
    assert res.code == 1 and res.line.startswith(halt_tail() + "unmatched"), res.stdout
    if failed:  # the line names the log and the check it failed
        assert f"{later}:{failed}" in res.line
    else:  # a log of another pull request is not read at all
        assert later not in res.line and res.line.endswith("none_found")
    assert "pr: done" not in res.stdout and len(rep.submit_calls) == 1
    assert rep.say("wave-check", "--wave", "7").code == 1
    only_reads_and_the_stand_in_create(rep)


def test_two_later_person_run_logs_stop(make):
    rep = make(wave=7)
    after_halt(rep)
    first = person_log(rep, stamp="110000")
    second = person_log(
        rep, stamp="120000", run_id="run-c", start="2026-12-22T12:00:00Z"
    )
    res = rep.say("pr-lookup")
    assert res.code == 1 and res.line.startswith(halt_tail() + "ambiguous_person_runs")
    assert first in res.line and second in res.line and "pr: done" not in res.stdout
    assert len(rep.submit_calls) == 1


def test_later_non_clean_person_run_stops_with_its_own_reason(make):
    # the design: the stop carries the later log's own status and reason, and names the log
    rep = make(wave=7)
    after_halt(rep)
    later = person_log(rep, terminal="terminal_halted", reason="conflict_tier3")
    res = rep.say("pr-lookup")
    assert res.code == 1 and len(res.lines) == 1
    assert res.line == (
        f"pr: refused E-SKC-STEP-FAILED terminal_halted reason=conflict_tier3 person_run {later}"
    )
    assert "needs_human_decision" not in res.line  # not the first failure's reason
    # a later log with no terminal event is unfinished: it is never resumed by the creator
    other = make(wave=7)
    after_halt(other)
    unfinished = person_log(other, terminal=None)
    res = other.say("pr-lookup")
    assert res.code == 1
    assert res.line == halt_tail() + f"person_run_unfinished {unfinished}"
    for r in (rep, other):
        assert len(r.submit_calls) == 1 and not [
            f for f in r.submit_calls if "--resume" in f
        ]
        only_reads_and_the_stand_in_create(r)


def test_unreadable_person_run_log_stops(make):
    rep = make(wave=7)
    after_halt(rep)
    folder = f".dev/pr-monitor/pr-{PR_NUMBER}-20261222T110000Z"
    put(rep.path(f"{folder}/monitor-run-{PR_NUMBER}.jsonl"), "this is not json\n")
    res = rep.say("pr-lookup")
    assert res.code == 1 and res.line.startswith(halt_tail())
    assert res.line.endswith(f"unreadable_log {folder}/monitor-run-{PR_NUMBER}.jsonl")
    assert len(rep.submit_calls) == 1  # nothing is skipped and nothing is called


def test_human_decision_halt_keeps_its_reason(make):
    rep = make(wave=7)
    first = after_halt(rep, "needs_human_decision")
    assert "terminal_halted reason=needs_human_decision" in first
    assert 'the "needs_human_decision finding" row' in SUBMIT_REF.read_text(
        encoding="utf-8"
    )
    for _ in range(2):  # every rerun stops the same way
        nxt, stop = rep.rerun()
        assert stop is not None and stop.line.startswith(halt_tail() + "unmatched")
    assert len(rep.submit_calls) == 1 and rep.stand_in_calls["pr-submit"] == 1


def test_round_limit_halt_keeps_its_reason_and_the_limit(make):
    rep = make(wave=7)
    res = rep.do_wave(7, terminal="terminal_max_rounds")  # no reason recorded
    assert isinstance(res, Result)
    expect = "pr: refused E-SKC-STEP-FAILED terminal_max_rounds reason=none unmatched"
    for _ in range(2):
        _, stop = rep.rerun()
        assert stop is not None and stop.line.startswith(expect)
    submit = SUBMIT_REF.read_text(encoding="utf-8")
    assert "the round limit (the default is 4, the hard cap 6)" in submit
    assert "the creator does not raise the limit" in submit
    # no round option anywhere in what was called
    everything = rep.gh.calls() + rep.git_calls() + rep.uv_calls()
    assert not [c for c in everything if any("max-rounds" in a for a in c)]
    assert not [f for f in rep.submit_calls if "max-rounds" in f or "--round" in f]
    assert len(rep.submit_calls) == 1


# -- interruptions after the commit and after the push, and the whole chain ----------


@pytest.mark.parametrize("point", ["after-commit", "after-push"])
def test_interruptions_after_the_commit_and_after_the_push_submit_once(make, point):
    for how in ("stop", "cutoff"):
        rep = make(wave=5)
        heads = origin_heads(rep)
        interrupt(rep, how)
        nxt, stop = rep.rerun(tasks=3)
        assert isinstance(nxt, Next) and nxt.wave == 5 and stop is None
        if point == "after-commit":  # cut off between the commit line and record-commit
            stage_step(rep)
            git_lines_one_to_three(rep)
        else:  # cut off between the push and record-push
            commit_step(rep)
            gate_step(rep)
            push_check_needed(rep)
            rep.wgit(*rep.git_lines()[3])
        head = rep.git("rev-parse", "HEAD")
        nxt = rep.wave0()  # the same line, run again; nobody edited anything
        assert isinstance(nxt, Next) and nxt.wave == 6
        assert rep.do_wave(6, rerun=True) is None
        if point == "after-commit":
            assert lines_of(rep, "stage-plan")[-1] == f"stage-plan: adopt {head}"
        else:
            assert lines_of(rep, "push-check")[-1] == "push-check: done"
        assert rep.do_wave(7) is None
        one_run_completed(rep, heads)
        assert len(commit_calls(rep)) == 1 and len(pushes(rep)) == 1
        only_reads_and_the_stand_in_create(rep)
        submit_forms_ok(rep)
        assert not rep.path(f"{rep.run}/conflict.md").exists()


START_LINES = {"idea": {}, "repeated": {"capture": "yes", "froms": ("notes.md",)}}


@pytest.mark.parametrize("start", sorted(START_LINES))
def test_both_starting_points_end_to_end(make, start):
    """The whole mechanical chain from wave 0 to wave 8 with stand-ins, from an idea line and
    from a ``--capture --from notes.md`` line, with an interruption and a rerun of the same
    line at every wave boundary."""
    rep = make()
    heads = origin_heads(rep)
    line = START_LINES[start]
    first = rep.wave0(**line)
    assert first == Next(1, "-"), first
    assert lines_of(rep, "open-run")[-1].endswith(" first")
    for wave in range(1, 8):
        again = rep.wave0(
            **line
        )  # the session was interrupted: the same line is run again
        assert again.wave == wave, (wave, again)  # type: ignore[union-attr]
        assert lines_of(rep, "open-run")[-1].endswith(" rerun")
        assert rep.do_wave(wave, rerun=True) is None, wave
    final = rep.wave0(**line)
    assert final == Next(8, "-"), final
    # one run, one commit, one push of the feature branch only, one stand-in pull request
    one_run_completed(rep, heads)
    only_reads_and_the_stand_in_create(rep)
    assert len(commit_calls(rep)) == 1 and len(pushes(rep)) == 1
    assert len(rep.submit_calls) == 1
    submit_forms_ok(rep)
    record = rep.read(f"{rep.run}/commit.md")
    assert "plan gate: ok" in record and "pushed: yes" in record
    assert f"branch: {FEATURE}" in record
    assert lines_of(rep, "pr-lookup")[-1].startswith(f"pr: done {PR_NUMBER} ")
    assert lines_of(rep, "wave-check")[-1] == "wave-check: ok 7"


def run_snapshot(rep: Rehearsal) -> dict[str, bytes]:
    base = rep.path(rep.run)
    return {
        str(p.relative_to(base)): p.read_bytes() for p in base.rglob("*") if p.is_file()
    }


def untouched(rep: Rehearsal, before: dict[str, bytes], *rewritten: str) -> None:
    """Every run file written before the stop is as it was (but those the stop rewrote)."""
    after = run_snapshot(rep)
    for name, data in before.items():
        if name not in rewritten:
            assert after[name] == data, name


def test_run_folder_survives_and_lists_what_was_left_out(make):
    note = "notes.txt"
    left = f"- {note} (during the run)"
    # a conflict stop of wave 6: the files are kept and stage.txt lists the left-out path
    rep = make(wave=6)
    rep.put(note, "the person's note\n")
    rep.put(COMMAND, rep.read(COMMAND) + "an edit after the build\n")
    before = run_snapshot(rep)
    res = rep.say("stage-plan", "--plan-id", rep.pkg, "--key", key_of(rep))
    owned(res, "stage-plan", "after_build", COMMAND)
    untouched(rep, before)
    assert left in rep.read(f"{rep.run}/stage.txt").split("left out:")[1]
    assert (
        rep.path(f"{rep.run}/conflict.md").exists()
        and not rep.path(f"{rep.run}/commit.md").exists()
    )
    # a moved branch before the push: commit.md is kept and lists the left-out path
    rep = make(wave=6)
    rep.put(note, "the person's note\n")
    commit_step(rep)
    gate_step(rep)
    before = run_snapshot(rep)
    _branch_moved(rep)
    refusal(rep.say("push-check"), "push-check", "E-SKC-PUSH branch_moved")
    untouched(rep, before)
    assert run_snapshot(rep) == before
    assert left in rep.read(f"{rep.run}/commit.md").split("left out:")[1]
    # a refused lookup: nothing the run wrote before it changes either
    rep = make(wave=6)
    rep.put(note, "the person's note\n")
    assert rep.do_wave(6) is None
    rep.gh.on(r"^pr list ", stdout=rep.pr_row() + second_row(rep))
    before = run_snapshot(rep)
    refusal(rep.say("pr-lookup"), "pr", "E-SKC-PR-LOOKUP ambiguous")
    assert run_snapshot(rep) == before
    assert left in rep.read(f"{rep.run}/commit.md").split("left out:")[1]
    assert rep.read(note) == "the person's note\n" and note not in committed(rep)
