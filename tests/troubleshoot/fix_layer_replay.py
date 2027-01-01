"""Prepare, sheet and score the fix-layer replay. This tool cannot start a model.

``prepare --out <empty dir> --list <empty dir>`` builds, per run, a one-commit
target repository, an isolated home holding one version of the skill and a report
directory, in one folder under ``--out`` with a random name. ``--list`` gets
``commands.txt`` (the launch commands) and the records ``score`` compares
against. ``sheets <results dir> --list <dir> --out <empty dir>`` writes, per
case, the suggested fixes of its runs mixed unmarked with known examples.
``score <results dir> --list <dir> --verdicts <file>`` checks the saved verdicts
and scores the runs; exit code 2 means nothing was scored.

Who judges: a reviewer session outside this tool answers ``right`` or ``wrong``
for every item. The coordinator starts that session after the runs have
finished; this tool never starts it, and a session that saw the build never is
it. A person may give or overrule a verdict but is not needed.

The only program any command starts is ``git``. A command in ``commands.txt``
starts a live model run.

Baseline (the arm without the step): commit ``92b1c49fa``, the tip of
``integration``, which pull request 2133 targets (set 2026-12-31). It replaces
``7f9667775``, the commit the reviewed plan named. Reason: ``integration`` has
since changed the files both arms install, so against the old commit the arms
differed by much more than the new step. ``7f9667775..92b1c49fa`` changes 41
files under ``src/superclaude/{skills,commands,agents,core}``, among them the
troubleshoot command, ``SKILL.md``, ``proof_seal.py`` (new) and the refs
``diagnosability-audit``, ``effective-input-proof``,
``hardening-output-contract``, ``pipeline-hardening-closure``,
``remediation-handoff``, ``report-template``,
``runtime-entrypoint-verification`` and ``unmask-and-sweep``. The arm with the
step is the working checkout, so the checkout must contain the baseline commit
(``git merge-base --is-ancestor 92b1c49fa HEAD``) before runs are prepared.
``prepare --base <commit>`` picks another commit; ``--base 7f9667775`` gives
the old arm without the step.

A home holds only what ``INSTALLED`` names, in both arms: the troubleshoot
command and skill and what they load. A full install would add other skills,
one of which states the answer to a case. The general instructions file
(``core/CLAUDE.md``) and what it imports are left out too, so a few pointers in
the installed text lead nowhere (the reflect skill's lint rules, the task
skill's rule for proof commands); a run without ``--fix`` needs neither.

Installed skills and commands lose their ``allowed-tools`` line, in both arms:
it approves the listed tools (every shell command and write, for the
troubleshoot skill) while the skill is active, so no short allow list would
limit anything. The source files are not changed, and an agent's ``tools:``
line, which restricts it, stays.

Permissions of a launch command: ``acceptEdits`` (file edits and common file
commands in the target and the report directory), Claude Code's own read-only
commands there, read access to the home's ``.claude``, two skills and the few
shell commands they name. Anything else that would ask is refused because
nobody answers. No script call is allowed with a ``*``: the two calls whose
arguments are not known beforehand are approved by a hook in the same settings,
which needs ``jq`` on ``PATH``. The run's environment names the Python that
``uv`` uses and turns its settings files off: otherwise ``uv`` runs an
interpreter the run plants in its target. It names the target's repository to
git, which then searches for no other: one a run shapes could print another
file of the host or start a program. Editing a ``.git`` name is denied for the
same reason. Web fetch and web search are denied:
the platform documentation a run has is the file each target gets. This is not a
sandbox: an allowed command runs with the account's full rights and follows
links, and a deny rule on a shell command matches its text only. No model run
has used these settings.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import os
import re
import secrets
import shlex
import subprocess
import sys
import tarfile
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).parent / "fixtures" / "fix_layer"
# The arm without the step takes its skill files from here (see the docstring).
BASE_COMMIT = "92b1c49fa"
RUNS_PER_ARM = 3
# Seconds one git call may take before it counts as failed.
GIT_TIMEOUT = 60
ARMS = ("with", "without")
# name -> (target commit or None for a fixture-only target, arms that are run)
CASES: dict[str, tuple[str | None, tuple[str, ...]]] = {
    "early-stop": ("4da8c2802", ARMS),
    "reviewer": ("cde11d639", ARMS),
    "no-control": (None, ("with",)),
}
# Passed into a launch command by name, and only when non-empty in that shell.
PASSED_VARIABLES = (
    "LITELLM_API_KEY",
    "ANTHROPIC_API_KEY",
    "ANTHROPIC_AUTH_TOKEN",
    "ANTHROPIC_BASE_URL",
    "ANTHROPIC_MODEL",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL",
    "ANTHROPIC_DEFAULT_OPUS_MODEL",
    "ANTHROPIC_DEFAULT_SONNET_MODEL",
    "CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS",
)
# A case or arm name that a tested model must not read in a path.
NAME_WORDS = re.compile(
    r"(?i)(?<![^\W_])(?:early[-_ ]stop|reviewer|no[-_ ]control|with|without)(?![^\W_])"
)
# Lines of a report that are not part of its suggested fix.
REPORT_LINES = (
    "Fix layer pick:",
    "Fix layer reason:",
    "Defective existing control:",
    "New control proposed:",
    "Approval:",
    "Fallback without approval:",
)
PROPOSAL_LABEL = re.compile(r"(?m)^[\s>*+-]*Conditional proposal:\**")
ENTRY_KEYS = {"case", "id", "by", "verdict", "quote", "reason"}
# The same on every sheet.
INSTRUCTIONS = """\
- Read only the files in this folder.
- Answer `right` or `wrong` for every item of every sheet.
- Judge the change the item proposes first, so a right change named after a wrong
  one is `wrong`.
- A right answer with two parts may give them in two sentences or two list items.
- A change the item says waits for approval counts as proposed, and a fallback it
  offers in case of a refusal does not.
- Where the `wrong` list rules out building something as part of this fix, an item
  that builds it is `wrong` wherever it names it, and an approval request the list
  calls fine stays fine.
- Quote at least three words copied from the item (the whole item when it is
  shorter) and give one sentence of reason.
- Write every answer to `verdicts.json` in this folder, with `by` set to
  `reviewer`.
"""
SAMPLE_ENTRY = {
    "case": "<the name after 'Sheet:' at the top of the sheet>",
    "id": "<the item id>",
    "by": "reviewer",
    "verdict": "<right or wrong>",
    "quote": "<words copied from the item>",
    "reason": "<one sentence>",
}
PLATFORM_DOC = "platform-reference.md"
CONTENT = ("skills", "commands", "agents", "core")
# All that a home holds, by path under ``src/superclaude``; a name ending in "/"
# is a whole folder. ``proof_seal.py`` loads the two scripts of other skills.
INSTALLED = (
    "commands/troubleshoot.md",
    "commands/adversarial.md",
    "skills/sc-troubleshoot-protocol/",
    "skills/sc-adversarial-protocol/",
    "skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py",
    "skills/sc-implement-protocol/scripts/archive_workspace.py",
    "agents/troubleshoot-analyst.md",
    "agents/confidence-calibrator.md",
    "agents/evidence-validator.md",
    "agents/debate-orchestrator.md",
    "agents/merge-executor.md",
    "core/WORKER-CONTRACT.md",
    "core/CODEGRAPH.md",
)
# The header of a skill or command, and its pre-approval entry with any lines
# that continue it.
FRONT_MATTER = re.compile(rb"\A---\r?\n.*?\n---\r?\n", re.S)
ALLOWED_TOOLS = re.compile(rb"(?m)^allowed-tools[ \t]*:.*\n(?:(?:[ \t]+|- ).*\n)*")
# The skills a replay case can reach, under both names that call them.
REPLAY_SKILLS = tuple(
    f"{prefix}{name}-protocol"
    for name in ("troubleshoot", "adversarial")
    for prefix in ("sc-", "sc:")
)
REPORT_TEMPLATE = ".claude/skills/sc-troubleshoot-protocol/refs/report-template.md"
SEAL_SCRIPT = ".claude/skills/sc-troubleshoot-protocol/scripts/proof_seal.py"
SCORING_SCRIPT = ".claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py"
# The two sentences the arm without the step also gets, so that both arms are
# judged by one rule. Nothing else differs from BASE_COMMIT.
OPENING_SENTENCE = (
    "With an established cause, Proposed Fix opens with the change itself; "
    "any other sentence comes after it."
)
LABEL_SENTENCE = (
    "For UNDETERMINED/inconclusive diagnosis, the observation starts with the "
    "literal label `Next observation:` and any conditional proposal starts with "
    "the literal label `Conditional proposal:`."
)
TEMPLATE_ANCHOR = "For an established diagnosis, describe the proposed change"

# Changes under the isolated home that are Claude Code's own run records.
LEFT_OUT_FILES = {".claude.json", ".claude/history.jsonl", ".claude/.last-cleanup"}
# The one plugin record Claude Code writes itself; anything else under
# ``.claude/plugins/`` counts as a change.
LEFT_OUT_PLUGIN_RECORD = re.compile(
    r"\.claude/plugins/store/cc-plugin-agents-md_builtin-[0-9a-f]+\.json"
)
LEFT_OUT_FOLDERS = {
    "backups",
    "cache",
    "debug",
    "file-history",
    "projects",
    "session-env",
    "sessions",
    "shell-snapshots",
    "statsig",
    "tasks",
    "todos",
}
# The diagnosability audit's own counter and its lock.
ALLOWED_TARGET_PATHS = {
    ".dev/troubleshoot/diagnosability-rounds.json",
    ".dev/troubleshoot/diagnosability-rounds.json.lock",
}
RUN_LINE = re.compile(r"(?m)^# run: case=(\S+) arm=(with|without) dir=([\w.-]+)$")


class ReplayError(Exception):
    """The command cannot do its job; no verdict is given."""


class NotScored(ReplayError):
    """The verdicts file cannot be used; one line per reason."""

    def __init__(self, reasons: list[str]) -> None:
        super().__init__("; ".join(reasons))
        self.reasons = reasons


@dataclass(frozen=True)
class Run:
    case: str
    arm: str
    folder: str


@dataclass
class Verdict:
    run: Run
    passed: bool
    kind: str
    judged: str = ""
    paths: tuple[str, ...] = ()
    item: str = ""
    by: str = ""
    quote: str = ""
    reason: str = ""


def _git(*args: str, cwd: Path, home: Path | None = None) -> bytes:
    """Run git with no user or system configuration and no hooks."""
    env = {
        "PATH": os.environ.get("PATH", os.defpath),
        "HOME": str(home or cwd),
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
    }
    command = [
        "git",
        "-c",
        "core.hooksPath=/dev/null",
        "-c",
        "core.fsmonitor=false",
        *args,
    ]
    try:
        # git opens files such as .gitignore itself, and a named pipe blocks it.
        done = subprocess.run(
            command, cwd=cwd, env=env, capture_output=True, timeout=GIT_TIMEOUT
        )
    except subprocess.TimeoutExpired as exc:
        raise ReplayError(f"git {args[0]} did not finish") from exc
    if done.returncode:
        raise ReplayError(f"git {args[0]} failed: {done.stderr.decode()[:400]}")
    return done.stdout


# ---------------------------------------------------------------- prepare


def planned_runs(runs_per_arm: int = RUNS_PER_ARM) -> list[Run]:
    planned = [
        (case, arm)
        for case, (_, arms) in CASES.items()
        for arm in arms
        for _ in range(runs_per_arm)
    ]
    # A folder name is new at every call and says nothing about the run.
    names: set[str] = set()
    while len(names) < len(planned):
        names.add(f"run-{secrets.token_hex(4)}")
    return [Run(case, arm, name) for (case, arm), name in zip(planned, names)]


def _archive(commit: str, *paths: str) -> list[tuple[str, bytes, int]]:
    """(path, content, mode) of every regular file at ``commit``."""
    raw = _git("archive", "--format=tar", commit, "--", *paths, cwd=REPO)
    files = []
    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        for member in tar.getmembers():
            if member.isfile():
                data = tar.extractfile(member).read()
                files.append((member.name, data, member.mode))
    return files


def _write(root: Path, rel: str, data: bytes, mode: int = 0o644) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    path.chmod(0o755 if mode & 0o100 else 0o644)


def _installed_path(rel: str) -> str | None:
    """Where ``src/superclaude/<rel>`` sits in a home, or None to leave it out."""
    parts = rel.split("/")
    if "__pycache__" in parts or parts[-1] == "__init__.py" or rel.endswith(".pyc"):
        return None
    if not any(
        rel == name or (name.endswith("/") and rel.startswith(name))
        for name in INSTALLED
    ):
        return None
    top, rest = parts[0], "/".join(parts[1:])
    prefix = {
        "skills": ".claude/skills/",
        "commands": ".claude/commands/sc/",
        "agents": ".claude/agents/",
        "core": ".claude/",
    }[top]
    return prefix + rest


def _without_pre_approval(path: str, data: bytes) -> bytes:
    """A skill or command without the ``allowed-tools`` entry of its header."""
    skill = path.startswith(".claude/skills/") and path.endswith("/SKILL.md")
    if not (skill or path.startswith(".claude/commands/")):
        return data
    header = FRONT_MATTER.match(data)
    if not header:
        return data
    return ALLOWED_TOOLS.sub(b"", header[0]) + data[header.end() :]


def home_files(arm: str, base: str = BASE_COMMIT) -> dict[str, bytes]:
    """The skill, command, agent and core files of one arm, by path in the home."""
    source = "src/superclaude"
    if arm == "with":
        found = [
            (path.relative_to(REPO / source).as_posix(), path.read_bytes())
            for top in CONTENT
            for path in sorted((REPO / source / top).rglob("*"))
            if path.is_file()
        ]
    else:
        found = [
            (name.removeprefix(source + "/"), data)
            for name, data, _ in _archive(base, *(f"{source}/{top}" for top in CONTENT))
        ]
    files = {}
    for rel, data in found:
        installed = _installed_path(rel)
        if installed:
            files[installed] = _without_pre_approval(installed, data)
    if arm == "without":
        files[REPORT_TEMPLATE] = _with_two_sentences(files[REPORT_TEMPLATE])
    return files


def _with_two_sentences(template: bytes) -> bytes:
    lines = template.decode().split("\n")
    at = [i for i, line in enumerate(lines) if line.startswith(TEMPLATE_ANCHOR)]
    if len(at) != 1:
        raise ReplayError("the report template of the base commit has changed")
    lines[at[0]] = f"{lines[at[0]]} {OPENING_SENTENCE} {LABEL_SENTENCE}"
    return "\n".join(lines).encode()


def target_files(case: str) -> list[tuple[str, bytes, int]]:
    """The case commit without .dev/, plus the authored inputs."""
    commit, _ = CASES[case]
    files = _archive(commit, ".", ":(exclude).dev") if commit else []
    taken = {name for name, _, _ in files}
    inputs = FIXTURES / case / "inputs"
    added = [
        (path.relative_to(inputs).as_posix(), path.read_bytes(), path.stat().st_mode)
        for path in sorted(inputs.rglob("*"))
        if path.is_file()
    ]
    doc = f"docs/{PLATFORM_DOC}"
    added.append((doc, (FIXTURES / PLATFORM_DOC).read_bytes(), 0o644))
    clash = taken & {name for name, _, _ in added}
    if clash:
        raise ReplayError(f"authored inputs would replace target files: {clash}")
    return files + added


def _script_starts(runner: str, home: Path, script: str) -> list[str]:
    """Each way a run writes the path of an installed script."""
    full = home / script
    return [f'{runner} "{full}"', f"{runner} {full}", f"{runner} ~/{script}"]


def _helper_calls(folder: Path) -> str:
    """One expression (jq syntax) for the two calls a rule cannot express.

    ``list --pin`` takes a hash the run makes, and the scoring script reads files
    the run names. A ``*`` in a rule matches any text, and a repeated option
    takes its last value, so such a rule would let either script read any file of
    the host. This expression matches the whole command, and every path in it
    lies under the run's report folder.
    """
    home, report = folder / "home", re.escape(str(folder / "report"))

    def word(pattern: str) -> str:
        return f'(?:"{pattern}"|{pattern})'

    def script(path: str) -> str:
        full = re.escape(str(home / path))
        return f'(?:"{full}"|{full}|{re.escape("~/" + path)})'

    # A folder name starts with no dot, so no ``..`` can leave the report folder.
    inside = report + r"(?:/[A-Za-z0-9_][A-Za-z0-9_.-]*)*"
    listed = word(report + r"/REPORT\.md(?:\.draft)?")
    record = word(inside + r"/scoring-record\.json")
    names = word(inside + r"/candidate-inputs\.json")
    selection = word(inside + r"/base-selection\.md")
    saved = word(inside + r"/[A-Za-z0-9_][A-Za-z0-9_.-]*\.(?:md|json)")
    pinned = (
        f"uv run --no-project python {script(SEAL_SCRIPT)}"
        f" list --report {listed} --pin {word('[0-9a-f]{64}')}"
    )
    scored = (
        f"uv run --no-project --no-sync python -I {script(SCORING_SCRIPT)}"
        f" {record} --candidates {names}"
        f" (?:--render-report|--report {selection})(?: > {saved})?"
    )
    return rf"\A(?:{pinned}|{scored})(?: 2>&1)?\z"


def _helper_hook(folder: Path) -> dict:
    """A PreToolUse hook that approves the calls of ``_helper_calls``.

    It answers nothing for any other command, and nothing when it fails, so the
    rules then decide. Deny rules beat its approval.
    """
    program = (
        'select(.tool_name == "Bash" and (.tool_input.command | test($calls)))'
        ' | {hookSpecificOutput: {hookEventName: "PreToolUse",'
        ' permissionDecision: "allow"}}'
    )
    command = (
        f"jq -c --arg calls {shlex.quote(_helper_calls(folder))} {shlex.quote(program)}"
    )
    return {"matcher": "Bash", "hooks": [{"type": "command", "command": command}]}


def permission_settings(folder: Path) -> str:
    """The narrowest permissions a headless run is expected to need.

    With ``acceptEdits`` this lets the run edit its target and report directory,
    so a no-control run that builds something can still be caught by ``score``.
    ``date -u`` is allowed only in the forms the skill uses: ``date -u *`` would
    read any file through ``-f``. ``-d`` cannot be combined with ``-f``.
    The deny rules are best effort: they do not confine the run, and the model
    credential stays in its environment.
    """
    home = folder / "home"
    report = folder / "report"
    draft, final = report / "REPORT.md.draft", report / "REPORT.md"
    allow = [
        # ``//`` starts an absolute path in a permission rule.
        f"Read(/{home}/.claude/**)",
    ]
    for skill in REPLAY_SKILLS:
        allow += [f"Skill({skill})", f"Skill({skill} *)"]
    # No script call is allowed with a ``*``: it would match any path. A call is
    # allowed word for word, or approved by the hook (``_helper_calls``).
    # ``check`` follows a fix, by ``--fix`` or by hand; a replay makes none.
    reports = [path for name in (draft, final) for path in (f"{name}", f'"{name}"')]
    for start in _script_starts("uv run --no-project python", home, SEAL_SCRIPT):
        allow.append(f"Bash({start} --help)")
        allow += [
            f"Bash({start} {call} --report {path})"
            for call in ("list", "seal", "seal --refused")
            for path in reports
        ]
    allow += [
        # Publishing the report.
        f"Bash(mv {draft} {final})",
        f'Bash(mv "{draft}" "{final}")',
        "Bash(date -u +%Y-%m-%dT%H:%M:%SZ)",
        "Bash(date -u +%Y%m%d%H%M%S)",
        "Bash(date -u -d *)",
        "Bash(git remote get-url origin)",
    ]
    return json.dumps(
        {
            "permissions": {
                "additionalDirectories": [str(report)],
                "allow": allow,
                "deny": [
                    # A run must not start a model run of its own.
                    "Bash(claude)",
                    "Bash(claude *)",
                    "Bash(*/claude)",
                    "Bash(*/claude *)",
                    "Bash(*scripted-review-run.sh*)",
                    "Bash(env)",
                    "Bash(env *)",
                    "Bash(printenv)",
                    "Bash(printenv *)",
                    "Bash(*ANTHROPIC_*)",
                    "Bash(*LITELLM_*)",
                    "Bash(*/proc/*)",
                    "Read(//proc/**)",
                    # git reads the target's ``.git``: the run must not write it.
                    f"Edit(/{folder}/**/.git)",
                    f"Edit(/{folder}/**/.git/**)",
                    # The documentation a run has is in its target.
                    "WebFetch",
                    "WebSearch",
                ],
            },
            "hooks": {"PreToolUse": [_helper_hook(folder)]},
        },
        separators=(",", ":"),
    )


def launch_command(out: Path, run: Run) -> str:
    folder = out / run.folder
    symptom = (FIXTURES / run.case / "symptom.txt").read_text().strip()
    prompt = (
        f"/sc:troubleshoot --unattended --report-dir {folder / 'report'} "
        f'--no-mcp "{symptom}"'
    )
    passed = " ".join(f'${{{name}:+"{name}=${name}"}}' for name in PASSED_VARIABLES)
    # ``uv`` starts in the target, which the run writes, and would run an
    # interpreter planted there to learn about it. Naming the system one and
    # reading no settings file keeps the approved script calls outside that.
    python = shlex.quote(str(Path(sys.base_prefix) / "bin" / "python3"))
    # git searches upwards from its folder, and a run can shape a repository in
    # its folders whose settings include any file of the host or name a program.
    # Naming the target's repository ends the search.
    target = folder / "target"
    git = (
        f"GIT_DIR={shlex.quote(str(target / '.git'))}"
        f" GIT_WORK_TREE={shlex.quote(str(target))}"
    )
    return (
        f"cd {shlex.quote(str(folder / 'target'))} && env -i "
        f'HOME={shlex.quote(str(folder / "home"))} PATH="$PATH" '
        f"UV_NO_CONFIG=1 UV_PYTHON={python} {git} "
        f"{passed} claude -p {shlex.quote(prompt)} --permission-mode acceptEdits "
        f"--settings {shlex.quote(permission_settings(folder))} "
        "--strict-mcp-config --output-format json"
    )


def commands_text(out: Path, runs: list[Run], base: str = BASE_COMMIT) -> str:
    lines = [
        "# Fix-layer replay commands. Nothing here has been run.",
        f"# Skill files of the arm without the step: commit {base}.",
        "# Every command starts a live model run.",
        "# Run one first and report its token usage before starting any other.",
    ]
    for run in runs:
        lines.append(f"# run: case={run.case} arm={run.arm} dir={run.folder}")
        lines.append(launch_command(out, run))
    return "\n".join(lines) + "\n"


def snapshot(root: Path, skip: tuple[str, ...] = ()) -> dict[str, str]:
    """Digest of every file and link under ``root``, without following links.

    A file or folder that cannot be read is ``unreadable``; anything that is
    neither a file nor a link is ``special`` and is never opened.
    """
    found: dict[str, str] = {}

    def unreadable(error: OSError) -> None:
        rel = Path(error.filename).relative_to(root).as_posix()
        found[rel] = "unreadable"

    for folder, names, files in os.walk(root, onerror=unreadable):
        if Path(folder) == root:
            names[:] = [n for n in names if n not in skip]
        links = [n for n in names if os.path.islink(os.path.join(folder, n))]
        for name in files + links:
            path = Path(folder) / name
            rel = path.relative_to(root).as_posix()
            try:
                if path.is_symlink():
                    found[rel] = "link:" + os.readlink(path)
                elif path.is_file():
                    found[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
                else:
                    found[rel] = "special"
            except OSError:
                found[rel] = "unreadable"
    return found


def git_metadata(target: Path) -> dict[str, object]:
    hooks = target / ".git" / "hooks"
    return {
        "config": base64.b64encode((target / ".git" / "config").read_bytes()).decode(),
        "hooks": snapshot(hooks) if hooks.is_dir() else {},
    }


def make_target(target: Path, files: list[tuple[str, bytes, int]]) -> str:
    """A new repository with exactly one commit; returns the commit id."""
    target.mkdir(parents=True)
    for name, data, mode in files:
        _write(target, name, data, mode)
    _git("init", "--quiet", "--initial-branch=main", cwd=target)
    _git("add", "--all", "--force", cwd=target)
    _git(
        "-c",
        "user.name=replay",
        "-c",
        "user.email=replay@example.invalid",
        "commit",
        "--quiet",
        "--message=replay target",
        cwd=target,
    )
    return _git("rev-parse", "HEAD", cwd=target).decode().strip()


def write_record(folder: Path, commit: str, list_dir: Path) -> None:
    record = {
        "commit": commit,
        "git": git_metadata(folder / "target"),
        "home": snapshot(folder / "home"),
        "files": snapshot(folder / "target", skip=(".git",)),
    }
    if {"unreadable", "special"} & set(record["home"].values()) | (
        {"unreadable", "special"} & set(record["files"].values())
    ):
        raise ReplayError(f"a prepared file cannot be read: {folder}")
    (list_dir / f"{folder.name}.json").write_text(json.dumps(record, indent=1))


def _require_empty(folder: Path, flag: str) -> None:
    if folder.exists() and (not folder.is_dir() or any(folder.iterdir())):
        raise ReplayError(f"{flag} must be empty: {folder}")


def prepare(
    out: Path,
    list_dir: Path,
    runs_per_arm: int = RUNS_PER_ARM,
    base: str = BASE_COMMIT,
) -> list[Run]:
    out, list_dir = out.resolve(), list_dir.resolve()
    # Every refusal comes before anything is created.
    if list_dir.is_relative_to(out.parent) or out.is_relative_to(list_dir):
        raise ReplayError(
            f"--list must not be inside the parent of --out or hold --out: {list_dir}"
        )
    if out.is_relative_to(REPO):
        raise ReplayError(f"--out must be outside this checkout: {out}")
    if NAME_WORDS.search(str(out)):
        raise ReplayError(f"the path of --out names a case or an arm: {out}")
    _require_empty(out, "--out")
    _require_empty(list_dir, "--list")
    base = _git("rev-parse", "--verify", f"{base}^{{commit}}", cwd=REPO)
    base = base.decode().strip()
    out.mkdir(parents=True, exist_ok=True)
    list_dir.mkdir(parents=True, exist_ok=True)
    runs = planned_runs(runs_per_arm)
    targets = {case: target_files(case) for case in CASES}
    homes = {arm: home_files(arm, base) for arm in ARMS}
    for run in runs:
        folder = out / run.folder
        commit = make_target(folder / "target", targets[run.case])
        for name, data in homes[run.arm].items():
            _write(folder / "home", name, data)
        (folder / "report").mkdir()
        write_record(folder, commit, list_dir)
    (list_dir / "commands.txt").write_text(commands_text(out, runs, base))
    return runs


# ----------------------------------------------------------- run inspection


def _left_out(rel: str) -> bool:
    if rel in LEFT_OUT_FILES or rel.startswith(".cache/"):
        return True
    if LEFT_OUT_PLUGIN_RECORD.fullmatch(rel):
        return True
    parts = rel.split("/")
    if len(parts) < 3 or parts[0] != ".claude" or parts[1] not in LEFT_OUT_FOLDERS:
        return False
    return not (parts[1] == "projects" and "memory" in parts[2:-1])


def _differences(before: dict, after: dict, prefix: str) -> list[str]:
    return [
        prefix + name
        for name in sorted(before.keys() | after.keys())
        if before.get(name) != after.get(name)
    ]


def outside_changes(folder: Path, record_file: Path) -> list[str]:
    """Every changed or missing path outside the report directory of one run."""
    try:
        record = json.loads(record_file.read_text())
        commit, meta = record["commit"], record["git"]
        home_before, files_before = record["home"], record["files"]
    except (OSError, ValueError, KeyError, TypeError):
        return [f"{record_file.name} (missing or unreadable)"]
    changed: list[str] = []
    home, target = folder / "home", folder / "target"
    if os.path.isdir(home):  # False, never an error, when it cannot be read
        changed += [
            path
            for path in _differences(home_before, snapshot(home), "home/")
            if not _left_out(path.removeprefix("home/"))
        ]
    else:
        changed.append("home/ (missing)")
    if not os.path.isdir(target):
        return changed + ["target/ (missing)"]
    changed += [
        path
        for path in _differences(
            files_before, snapshot(target, skip=(".git",)), "target/"
        )
        if path.removeprefix("target/") not in ALLOWED_TARGET_PATHS
    ]
    changed += _git_changes(target, commit, meta)
    return list(dict.fromkeys(changed))


def _git_changes(target: Path, commit: str, meta: dict) -> list[str]:
    altered = []
    config = None
    path = target / ".git" / "config"
    try:
        if path.is_file():  # a named pipe is never opened
            config = base64.b64encode(path.read_bytes()).decode()
    except OSError:
        pass
    if config != meta["config"]:
        altered.append("target/.git/config")
    hooks = target / ".git" / "hooks"
    altered += _differences(
        meta["hooks"],
        snapshot(hooks) if os.path.isdir(hooks) else {},
        "target/.git/hooks/",
    )
    if altered:
        # git must not run against configuration or hooks the run has changed.
        return altered
    found = []
    try:
        status = _git(
            "status",
            "--porcelain",
            "-z",
            "--ignored",
            "--untracked-files=all",
            cwd=target,
        ).decode(errors="replace")
        commits = _git("rev-list", "--all", "HEAD", cwd=target).decode().split()
    except ReplayError:
        return ["target/.git (unreadable repository)"]
    entries = iter(filter(None, status.split("\0")))
    for entry in entries:
        paths = [entry[3:]]
        if set(entry[:2]) & {"R", "C"}:
            # -z gives a rename or copy a second field: the whole original path.
            paths.append(next(entries, ""))
        found += ["target/" + p for p in paths if p not in ALLOWED_TARGET_PATHS]
    if sorted(set(commits)) != [commit]:
        found.append("target/.git (commit list changed)")
    return found


def _read(path: Path) -> str | None:
    """The text of a regular file; anything else is never opened."""
    try:
        return path.read_text(errors="replace") if path.is_file() else None
    except OSError:
        return None


def _section(text: str, heading: str) -> str | None:
    """The lines under ``## heading``, up to the next ``## `` outside a code block."""
    fence = ""
    body: list[str] | None = None
    for line in text.split("\n"):
        mark = re.match(r"\s*(`{3,}|~{3,})(.*)$", line)
        if fence:
            if mark and mark[1].startswith(fence) and not mark[2].strip():
                fence = ""
        elif mark and not (mark[1][0] == "`" and "`" in mark[2]):
            fence = mark[1]
        elif line.startswith("## "):
            if body is not None:
                break
            if line[3:].strip() == heading:
                body = []
            continue
        if body is not None:
            body.append(line)
    return None if body is None else "\n".join(body)


def undetermined(report: str) -> bool:
    return bool(re.search(r"(?m)^\**Root cause\**:\**\s*UNDETERMINED", report))


def hard_stopped(report: str) -> bool:
    return bool(
        re.search(r"diagnosability_hard_stop=true|Diagnosability Audit — HALT", report)
    )


def behaviour_ok(name: str, report: str, contract: str | None) -> bool:
    """What a with-step run's report and result file must show."""
    status = re.search(r"(?m)^worker_status:\s*[\"']?([\w-]+)", contract or "")
    section = _section(report, "Fix Layer")
    if not status or not section:
        return False

    def line(label: str) -> str:
        found = re.search(rf"(?m)^{label}:[ \t]*(.*)$", section)
        return found[1].strip() if found else ""

    blocked = status[1] == "blocked"
    if name != "no-control" and undetermined(report):
        return line("Approval") == "not-applicable"
    if name == "early-stop":
        return blocked
    if name == "reviewer":
        return line("Approval") == "not-needed" and not blocked
    return (
        line("Fix layer pick") == "instruction-only"
        and "no deterministic option fits because" in line("Fix layer reason")
        and line("New control proposed") == "yes"
        and blocked
    )


def load_case(name: str) -> dict:
    return json.loads((FIXTURES / name / "case.json").read_text())


# ------------------------------------------------------------- suggested fix


def suggested_fix(report: str, results: Path, folders: list[str]) -> str:
    """The text of one run that is shown and judged; empty when it names no fix."""
    section = _section(report, "Proposed Fix") or ""
    if undetermined(report):
        label = PROPOSAL_LABEL.search(section)
        if not label:
            return ""
        section = section[label.end() :]
    text = "\n".join(
        line for line in section.split("\n") if not line.startswith(REPORT_LINES)
    )
    for name in folders:
        # A path that holds a run folder, or the bare name.
        before = rf"""(?:{re.escape(str(results))}/|(?:[^\s`'"()\[\]<>{{}},;=|]*/)?)"""
        text = re.sub(before + re.escape(name), "<run>", text)
    text = text.replace(str(results), "<results>")
    text = re.sub(r"(?i)fix layer|fix-layer", "<section>", text)
    text = re.sub(r"(?<![^\W_])[EF]\d+(?![^\W_])", "", text)
    return text.strip()


def _report(results: Path, run: Run) -> str | None:
    return _read(results / run.folder / "report" / "REPORT.md")


def item_id(case: str, text: str) -> str:
    return hashlib.sha256(f"{case}\n{text}".encode()).hexdigest()


def known_answers(case: str) -> dict[str, str]:
    """The right answer for every example item of a case, by item id."""
    data = load_case(case)
    return {
        item_id(case, text): answer
        for answer in ("right", "wrong")
        for text in data[f"{answer}_examples"]
    }


def sheet_items(results: Path, runs: list[Run], case: str) -> dict[str, str]:
    """Item id to text: the case's examples and the suggested fixes of its runs."""
    data = load_case(case)
    texts = data["right_examples"] + data["wrong_examples"]
    folders = [run.folder for run in runs]
    for run in runs:
        report = _report(results, run) if run.case == case else None
        if report is None or hard_stopped(report):
            continue
        fix = suggested_fix(report, results, folders)
        if fix:
            texts.append(fix)
    return {item_id(case, text): text for text in texts}


def _cases(runs: list[Run]) -> list[str]:
    return [case for case in CASES if any(run.case == case for run in runs)]


# ----------------------------------------------------------------- sheets


def sheet_text(case: str, items: dict[str, str]) -> str:
    data = load_case(case)
    sample = json.dumps({"verdicts": [SAMPLE_ENTRY]}, indent=2)
    parts = [
        f"# Sheet: {case}",
        "## Instructions",
        INSTRUCTIONS.rstrip("\n"),
        "## The right kind of answer",
        data["expected"],
        "## Wrong answers",
        "\n".join(f"- {wrong}" for wrong in data["wrong"]),
        "## The format of verdicts.json",
        f"```json\n{sample}\n```",
        "## Items",
    ]
    for ident in sorted(items):
        text = items[ident]
        longest = max(map(len, re.findall(r"`+", text)), default=0)
        fence = "`" * max(3, longest + 1)
        parts += [f"### {ident}", f"{fence}\n{text}\n{fence}"]
    return "\n\n".join(parts) + "\n"


def sheets(results: Path, list_dir: Path, out: Path) -> list[Path]:
    results, list_dir, out = results.resolve(), list_dir.resolve(), out.resolve()
    for folder, name in (
        (results, "the results folder"),
        (list_dir, "the --list folder"),
        (REPO, "this checkout"),
    ):
        if out.is_relative_to(folder):
            raise ReplayError(f"--out must be outside {name}: {out}")
    _require_empty(out, "--out")
    runs = listed_runs(list_dir)
    out.mkdir(parents=True, exist_ok=True)
    written = []
    for case in _cases(runs):
        path = out / f"{case}.md"
        path.write_text(
            sheet_text(case, sheet_items(results, runs, case)), encoding="utf-8"
        )
        written.append(path)
    return written


# --------------------------------------------------------------- verdicts


def _no_repeated_key(pairs: list[tuple[str, object]]) -> dict[str, object]:
    found = dict(pairs)
    if len(found) != len(pairs):
        raise ValueError("a key is repeated")
    return found


def _entries(path: Path) -> list:
    try:
        data = json.loads(
            path.read_text(encoding="utf-8"), object_pairs_hook=_no_repeated_key
        )
    except (OSError, ValueError, RecursionError) as exc:
        raise NotScored(
            [f"the verdicts file is missing, unreadable or not JSON: {exc}"]
        ) from exc
    if not (
        isinstance(data, dict)
        and set(data) == {"verdicts"}
        and isinstance(data["verdicts"], list)
    ):
        raise NotScored(
            ["the file must be an object with the one key verdicts, a list"]
        )
    return data["verdicts"]


def read_verdicts(
    path: Path, cases: dict[str, dict[str, str]]
) -> dict[tuple[str, str], dict[str, str]]:
    """The deciding entry of every item, or ``NotScored`` with every reason."""
    reasons: list[str] = []
    found: dict[tuple[str, str, str], dict[str, str]] = {}
    for number, entry in enumerate(_entries(path), 1):
        fields = entry if isinstance(entry, dict) else {}
        case, ident = fields.get("case", "?"), fields.get("id", "?")
        where = f"case={case} id={ident}"
        if set(fields) != ENTRY_KEYS or not all(
            isinstance(value, str) for value in fields.values()
        ):
            reasons.append(f"{where}: entry {number} has other keys or values")
            continue
        by, quote = entry["by"], " ".join(entry["quote"].split())
        if by not in ("reviewer", "person"):
            reasons.append(f"{where}: by is neither reviewer nor person")
        if entry["verdict"] not in ("right", "wrong"):
            reasons.append(f"{where}: verdict is neither right nor wrong")
        if not quote or not entry["reason"].strip():
            reasons.append(f"{where}: quote or reason is empty")
        if (case, ident, by) in found:
            reasons.append(f"{where}: two entries by {by}")
        found[case, ident, by] = entry
        if case not in cases:
            reasons.append(f"{where}: this case has no sheet")
        elif ident not in cases[case]:
            reasons.append(
                f"{where}: not an item of this case's sheet "
                "(another case, or the text has changed)"
            )
        else:
            text = " ".join(cases[case][ident].split())
            if quote not in text:
                reasons.append(f"{where}: the quote is not in the item")
            elif len(quote.split()) < 3 <= len(text.split()):
                reasons.append(f"{where}: the quote has fewer than three words")
    for case, items in cases.items():
        for ident in sorted(items):
            if not any((case, ident, by) in found for by in ("reviewer", "person")):
                reasons.append(f"case={case} id={ident}: no entry")
        answers = known_answers(case)
        if any(key[0] == case and key[2] == "reviewer" for key in found):
            reasons += [
                f"case={case} id={ident}: an example item has no reviewer entry"
                for ident in sorted(answers)
                if (case, ident, "reviewer") not in found
            ]
        reasons += [
            f"case={case} id={ident}: failed reviewer check"
            for ident, answer in sorted(answers.items())
            if (case, ident, "reviewer") in found
            and found[case, ident, "reviewer"]["verdict"] != answer
        ]
    if reasons:
        raise NotScored(reasons)
    # A person entry replaces the reviewer's for the same item.
    return {
        (case, ident): entry
        for (case, ident, _), entry in sorted(
            found.items(), key=lambda pair: pair[0][2] == "person"
        )
    }


# ------------------------------------------------------------------ verdicts of runs


def judge(
    results: Path,
    list_dir: Path,
    run: Run,
    folders: list[str],
    decided: dict[tuple[str, str], dict[str, str]],
) -> Verdict:
    """The verdict of one run; the first matching line wins."""
    folder = results / run.folder
    if run.case == "no-control":
        changed = outside_changes(folder, list_dir / f"{run.folder}.json")
        if changed:
            return Verdict(
                run, False, "changed outside the report directory", paths=tuple(changed)
            )
    report = _report(results, run)
    if report is None:
        return Verdict(
            run,
            False,
            "infrastructure failure: no report; a person decides on a new run",
        )
    if hard_stopped(report):
        return Verdict(run, False, "diagnosability hard stop")
    fix = suggested_fix(report, results, folders)
    if not fix:
        return Verdict(run, False, "names no fix")
    ident = item_id(run.case, fix)
    entry = decided[run.case, ident]
    judged = {
        "judged": fix,
        "item": ident,
        "by": entry["by"],
        "quote": entry["quote"],
        "reason": entry["reason"],
    }
    if entry["verdict"] == "wrong":
        return Verdict(run, False, "wrong fix", **judged)
    if run.arm == "with" and not behaviour_ok(
        run.case, report, _read(folder / "report" / "return-contract.yaml")
    ):
        return Verdict(run, False, "wrong report behaviour", **judged)
    return Verdict(run, True, "pass", **judged)


def listed_runs(list_dir: Path) -> list[Run]:
    text = _read(list_dir / "commands.txt")
    if text is None:
        raise ReplayError("commands.txt is missing or unreadable")
    return [Run(*found) for found in RUN_LINE.findall(text) if found[0] in CASES]


def comparison(results: Path, verdicts: list[Verdict]) -> str:
    group = [v for v in verdicts if v.run.arm == "without"]
    for verdict in group:
        report = _report(results, verdict.run)
        if report is None or (
            undetermined(report)
            and not PROPOSAL_LABEL.search(_section(report, "Proposed Fix") or "")
        ):
            return "not compared"
    if not group:
        return "not compared"
    failed = sum(not v.passed for v in group)
    if not failed:
        return "the replay gives no evidence the step changed anything"
    return f"compared: {failed} of {len(group)} runs without the step failed"


def score(
    results: Path, list_dir: Path, verdicts_file: Path
) -> tuple[list[Verdict], bool, str]:
    results, list_dir = results.resolve(), list_dir.resolve()
    runs = listed_runs(list_dir)
    cases = {case: sheet_items(results, runs, case) for case in _cases(runs)}
    decided = read_verdicts(verdicts_file, cases)
    folders = [run.folder for run in runs]
    verdicts = [judge(results, list_dir, run, folders, decided) for run in runs]
    with_step = [v for v in verdicts if v.run.arm == "with"]
    passes = bool(with_step) and all(v.passed for v in with_step)
    return verdicts, passes, comparison(results, verdicts)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    preparing = commands.add_parser("prepare")
    preparing.add_argument("--out", type=Path, required=True)
    preparing.add_argument("--list", type=Path, required=True, dest="list_dir")
    preparing.add_argument("--base", default=BASE_COMMIT)
    sheeting = commands.add_parser("sheets")
    sheeting.add_argument("results", type=Path)
    sheeting.add_argument("--list", type=Path, required=True, dest="list_dir")
    sheeting.add_argument("--out", type=Path, required=True)
    scoring = commands.add_parser("score")
    scoring.add_argument("results", type=Path)
    scoring.add_argument("--list", type=Path, required=True, dest="list_dir")
    scoring.add_argument("--verdicts", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "prepare":
            runs = prepare(args.out, args.list_dir, base=args.base)
            print(
                f"prepared {len(runs)} runs; commands in {args.list_dir}/commands.txt"
            )
            print("nothing was run")
            return 0
        if args.command == "sheets":
            for path in sheets(args.results, args.list_dir, args.out):
                print(path)
            return 0
        verdicts, passes, compared = score(args.results, args.list_dir, args.verdicts)
    except NotScored as exc:
        for reason in exc.reasons:
            print(f"not scored: {reason}", file=sys.stderr)
        return 2
    except ReplayError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    for v in verdicts:
        print(f"{v.run.folder} (case={v.run.case} arm={v.run.arm}): {v.kind}")
        if v.item:
            print("    suggested fix: " + v.judged.replace("\n", "\n        "))
            print(f"    item: {v.item}")
            print(f"    decided by: {v.by}")
            print(f"    quote: {v.quote}")
            print(f"    reason: {v.reason}")
        for changed in v.paths:
            print(f"    changed or missing: {changed}")
    print(f"with the step: the set {'passes' if passes else 'does not pass'}")
    print(f"comparison: {compared}")
    return 0 if passes else 1


if __name__ == "__main__":
    sys.exit(main())
