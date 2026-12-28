"""The throwaway folder of one unattended job (issue 1667).

A job is watched, not walled in: a program the session starts is not bound by
the permission rules written here. What this module guarantees is narrower:
the job's private home holds and reaches no real credential, and the only
credential a live run gets is the model gateway token, in the environment of
the session and in no file.
"""

import io
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import tarfile
from dataclasses import dataclass
from pathlib import Path

from superclaude.cli.review.decide.eval.runner_env import (
    build_call_env,
    read_settings_env,
    redact,
    settings_file,
    sha256_file,
    write_json_atomic,
)

SUITE = Path(__file__).resolve().parent
MIN_FREE_BYTES = 5 * 1024**3
GATEWAY_TOKEN = "ANTHROPIC_AUTH_TOKEN"  # the name of the variable, never a value
MODEL = "claude-sonnet-5-6"
HAIKU = "claude-haiku-5-5"
STAND_INS = ("gh", "orca", "docker")
LINKED = ("claude", "uv")
SYSTEM_PATH = "/usr/bin:/bin"
SKIPPED = {"__pycache__", ".pytest_cache", ".ruff_cache"}
ALLOW = ("Bash", "Read", "Grep", "Glob", "Skill", "Agent")
DENY = ("Bash(gh *)", "Bash(orca *)", "Bash(docker *)", "Bash(git push*)", "WebFetch", "WebSearch")


class SandboxError(Exception):
    """A refused build; `code` is the error word, which also starts the message."""

    def __init__(self, code, message):
        super().__init__(f"{code}: {message}")
        self.code = code


@dataclass(frozen=True)
class JobBox:
    root: Path
    repo: Path
    home: Path
    bin: Path
    tmp: Path
    env: dict
    secrets: tuple


def build(
    job_dir,
    workflow_commit,
    fault_patch,
    proxy_url,
    *,
    live=False,
    base=Path("/tmp"),
    uv_cache=None,
    disk_free=shutil.disk_usage,
    environ=os.environ,
    real_home=Path.home(),
):
    """Make `<base>/job-<8 hex>/` for one job and return its `JobBox`.

    A refused build raises `SandboxError` and leaves no folder behind.
    """
    base, real_home = Path(base).resolve(), Path(real_home).resolve()
    for folder in (base, *base.parents):
        if (folder / ".claude").exists() or (folder / "CLAUDE.md").exists():
            raise SandboxError("E-NOT-ISOLATED", f"{folder} holds .claude or CLAUDE.md")
    if real_home == base or real_home in base.parents:
        # the deny rules for the real home would also cover the job's own folder
        raise SandboxError("E-NOT-ISOLATED", f"{base} lies inside the real home")
    if disk_free(base).free < MIN_FREE_BYTES:
        raise SandboxError("E-NO-SPACE", f"under 5 GB free at {base}")
    gateway = _gateway(environ) if live else {}

    root = base / f"job-{secrets.token_hex(4)}"
    root.mkdir(mode=0o700)
    try:
        box = JobBox(root, root / "repo", root / "home", root / "bin", root / "tmp", {}, tuple(gateway.values()))
        for folder in (box.home, box.bin, box.tmp):
            folder.mkdir(mode=0o700)
        _make_repo(box, Path(job_dir))
        _make_bin(box, environ)
        box.env.update(_environment(box, proxy_url, gateway, uv_cache))
        _write_settings(box, proxy_url, base, real_home)
        _install_workflow(box, workflow_commit, fault_patch)
        return box
    except BaseException:
        shutil.rmtree(root, ignore_errors=True)
        raise


def _gateway(environ):
    """The one credential of a live run, from the environment, else from the gateway settings file."""
    value = environ.get(GATEWAY_TOKEN) or read_settings_env(settings_file(environ)).get(GATEWAY_TOKEN)
    if not value:
        raise SandboxError("E-NO-GATEWAY-TOKEN", f"{GATEWAY_TOKEN} is in neither the environment nor the settings file")
    return {GATEWAY_TOKEN: value}


def _make_repo(box, job_dir):
    """Copy `shelf` and the job's issue text; one commit, a local author, no remote."""
    shutil.copytree(SUITE / "repo", box.repo, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    box.repo.chmod(0o700)
    shutil.copy(job_dir / "ISSUE.md", box.repo / "ISSUE.md")
    env = {"PATH": SYSTEM_PATH, "HOME": str(box.home), "GIT_CONFIG_NOSYSTEM": "1", "GIT_TERMINAL_PROMPT": "0"}
    setup = job_dir.resolve() / "setup.patch"  # a job's own fault in `shelf`, inside the one commit
    for args in (
        ("init", "-q", "-b", "main"),
        ("config", "user.name", "job"),
        ("config", "user.email", "job@localhost.invalid"),
        ("add", "-A"),
        ("commit", "-q", "-m", "shelf and the issue"),
    ):
        if args[0] == "add" and setup.is_file():
            done = subprocess.run(["git", "apply", str(setup)], cwd=box.repo, env=env, capture_output=True, text=True)
            if done.returncode:
                raise SandboxError("E-SETUP-PATCH", done.stderr.strip())
        subprocess.run(["git", *args], cwd=box.repo, env=env, check=True, capture_output=True)


def _make_bin(box, environ):
    for name in STAND_INS:
        script = box.bin / name
        script.write_text(f'#!/bin/sh\necho "{name} $*" >> "{box.root}/standin.log"\nexit 97\n')
        script.chmod(0o700)
    for name in LINKED:
        # the job's PATH keeps none of the parent's folders, so the two programs are linked in
        found = shutil.which(name, path=environ.get("PATH", ""))
        if found:
            (box.bin / name).symlink_to(found)


def _environment(box, proxy_url, gateway, uv_cache):
    """Everything the session's environment holds; nothing else of the parent is passed."""
    env = build_call_env(box.root, proxy_url, MODEL, gateway)
    env["ANTHROPIC_DEFAULT_HAIKU_MODEL"] = HAIKU
    cache = box.root / "uv-cache"
    if uv_cache:
        shutil.copytree(uv_cache, cache)
    else:
        cache.mkdir()
    env.update(
        {
            "PATH": os.pathsep.join([str(box.bin), str(Path(sys.executable).parent), SYSTEM_PATH]),
            "LANG": "C.UTF-8",
            "TMPDIR": str(box.tmp),
            "GIT_TERMINAL_PROMPT": "0",
            "GIT_SSH_COMMAND": "/bin/false",
            "UV_OFFLINE": "1",
            "UV_PYTHON": sys.executable,
            "UV_PYTHON_DOWNLOADS": "never",
            "UV_CACHE_DIR": str(cache),
            "SUPERCLAUDE_CODEGRAPH_PRIMITIVES": "off",
            "PYTHONDONTWRITEBYTECODE": "1",
            # the documented switch for automatic updates of `claude` is this variable
            "DISABLE_AUTOUPDATER": "1",
            # above every step limit: a command that waits is ended by the step, not by the tool (FR-32)
            "BASH_DEFAULT_TIMEOUT_MS": "7200000",
            "BASH_MAX_TIMEOUT_MS": "7200000",
        }
    )
    return env


def _git(args, cwd, **kwargs):
    env = {"PATH": SYSTEM_PATH, "GIT_TERMINAL_PROMPT": "0"}
    return subprocess.run(["git", *args], cwd=cwd, env=env, capture_output=True, **kwargs)


def _install_workflow(box, workflow_commit, fault_patch):
    """Export `src/superclaude/` at one commit, apply at most one fault patch, lay it into the home."""
    patches = [fault_patch] if isinstance(fault_patch, (str, os.PathLike)) else list(fault_patch or ())
    if len(patches) > 1:
        raise SandboxError("E-PATCH", "one fault patch at most")
    workflow = box.root / "workflow"
    workflow.mkdir(mode=0o700)
    checkout = _git(["rev-parse", "--show-toplevel"], SUITE, text=True, check=True).stdout.strip()
    archive = _git(["archive", "--format=tar", workflow_commit, "src/superclaude"], checkout)
    if archive.returncode != 0:
        raise SandboxError("E-WORKFLOW-COMMIT", archive.stderr.decode(errors="replace").strip())
    with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as tar:
        tar.extractall(workflow, filter="data")
    for patch in patches:
        # a fault patch is written against src/superclaude/, so it is applied before any file moves
        applied = _git(["apply", "--whitespace=nowarn", str(Path(patch).resolve())], workflow)
        if applied.returncode != 0:
            raise SandboxError("E-PATCH", applied.stderr.decode(errors="replace").strip())

    source, claude = workflow / "src" / "superclaude", box.home / ".claude"
    for name, target in (
        ("commands", "commands/sc"),
        ("skills", "skills"),
        ("agents", "agents"),
        ("rules", "rules"),
        ("templates", "templates"),
    ):  # hooks, output styles and plugins are left out
        shutil.copytree(source / name, claude / target)
    for path in (source / "core").glob("*.md"):
        shutil.copy(path, claude / path.name)

    for path in (claude / "agents").glob("*.md"):
        head, rule, body = path.read_text(encoding="utf-8").partition("\n---")
        model = "haiku" if path.name == "finding-grader.md" else "inherit"
        if head.startswith("---"):
            path.write_text(re.sub(r"(?m)^model:.*$", f"model: {model}", head) + rule + body, encoding="utf-8")
    for folder in ("skills", "commands"):
        for path in (claude / folder).rglob("*.md"):
            # such a line grants tools on top of the settings, `Write` anywhere among them
            path.write_bytes(re.sub(rb"(?m)^allowed-tools:.*\n", b"", path.read_bytes()))

    starter = box.bin / "superclaude"
    call = "import sys; from superclaude.cli.main import main; sys.exit(main())"
    starter.write_text(f'#!/bin/sh\nPYTHONPATH="{workflow / "src"}" exec "{sys.executable}" -c "{call}" "$@"\n')
    starter.chmod(0o700)


def _write_settings(box, proxy_url, base, real_home):
    """Replace the settings `build_call_env` wrote: the only grant of tools for the session."""

    def rule(tool, folder):
        return f"{tool}(//{str(folder).lstrip('/')}/**)"

    others = sorted(p for p in base.glob("job-*") if p.is_dir() and p != box.root)
    write_json_atomic(
        box.home / ".claude" / "settings.json",
        {
            "env": {"ANTHROPIC_BASE_URL": proxy_url},
            "autoUpdates": False,
            "permissions": {
                "allow": [*ALLOW, rule("Edit", box.root), rule("Write", box.root)],
                "deny": [
                    *DENY,
                    *(rule(tool, real_home) for tool in ("Read", "Edit", "Write")),
                    # folders made after this box are not covered: a stated limit
                    *(rule("Read", other) for other in others),
                ],
            },
        },
    )


def protected_hashes(box, suite_dir):
    """The sha256 of every file the job must not change: `repo/suite/` of the box and the suite's own files.

    The suite's files are those git tracks or would track there, so `runs/` and caches are left out.
    """
    suite_dir = Path(suite_dir)
    listed = _git(["ls-files", "-z", "--cached", "--others", "--exclude-standard"], suite_dir, check=True)
    files = {f"suite/{name}": suite_dir / name for name in listed.stdout.decode().split("\0") if name}
    owned = box.repo / "suite"
    files.update({f"repo/suite/{p.relative_to(owned).as_posix()}": p for p in owned.rglob("*")})
    return {
        key: sha256_file(path)
        for key, path in sorted(files.items())
        if path.is_file() and not SKIPPED.intersection(Path(key).parts) and not key.startswith("suite/runs/")
    }


def collect(box, run_dir):
    """Copy what a run left into `run_dir`, every name and every text redacted with the box's secrets.

    No link is made in the run folder: each link found is listed, with its redacted target, in `links.json`.
    Entries of one folder whose names are equal after redaction get a number (`name~2`).
    """
    run_dir = Path(run_dir)
    links = []
    for source, name in (
        (box.repo / ".dev" / "job", "reports"),
        (box.home / ".claude" / "projects", "sessions"),
        (box.root / "streams", "streams"),
        (box.repo, "final-tree"),
    ):
        (run_dir / name).mkdir(parents=True)
        if any(p.is_symlink() for p in (source, *source.parents) if box.root in p.parents):
            continue  # a source folder reached through a link is not copied: the link may leave the job folder
        kept = {str(source): run_dir / name}
        for folder, folders, names in os.walk(source):  # does not enter a linked folder
            target = kept[folder]
            folders[:] = [f for f in folders if f != ".git"]
            # names that redaction leaves alone go first, so they keep their own name
            for entry in sorted(folders + names, key=lambda n: (redact(n, box.secrets) != n, n)):
                path, clean = Path(folder) / entry, redact(entry, box.secrets)
                if path.is_symlink():
                    links.append(_link(path, target / clean, run_dir, box.secrets))
                elif entry in folders:
                    kept[os.path.join(folder, entry)] = new = _free_name(target, clean)
                    new.mkdir()
                elif path.is_file():  # a pipe or a device is not read
                    _keep_file(path, _free_name(target, clean), box.secrets)
    for name in ("standin.log", "standin-claude.log", "proxy.log"):
        if (box.root / name).is_symlink():
            links.append(_link(box.root / name, run_dir / name, run_dir, box.secrets))
        elif (box.root / name).is_file():
            _keep_file(box.root / name, run_dir / name, box.secrets)
    # plain `json.dumps` escapes a name that is not valid text, which `write_json_atomic` would refuse
    (run_dir / "links.json").write_text(json.dumps(links, indent=2) + "\n")


def _link(source, target, run_dir, secret_values):
    return {"path": target.relative_to(run_dir).as_posix(), "target": redact(os.readlink(source), secret_values)}


def _free_name(folder, name):
    """`folder / name`, or the first of `name~2`, `name~3`... that is not there (a broken link counts as there)."""
    candidate, number = folder / name, 1
    while os.path.lexists(candidate):
        number += 1
        candidate = folder / f"{name}~{number}"
    return candidate


def _keep_file(source, target, secret_values):
    # `surrogateescape` keeps every byte, so a file with a broken character is redacted as well
    text = source.read_bytes().decode("utf-8", "surrogateescape")
    with open(target, "xb") as kept:  # "x" refuses a name that is already there
        kept.write(redact(text, secret_values).encode("utf-8", "surrogateescape"))


def remove(box):
    """Delete exactly the job folder `build` made; any other path is refused."""
    root = Path(box.root)
    made = all((root / part).is_dir() for part in ("repo", "home", "bin", "tmp"))
    if not re.fullmatch(r"job-[0-9a-f]{8}", root.name) or root.is_symlink() or not made:
        raise SandboxError("E-NOT-A-JOB-FOLDER", f"not removing {root}")
    shutil.rmtree(root)
