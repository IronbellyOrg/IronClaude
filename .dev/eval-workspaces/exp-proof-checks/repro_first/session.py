"""One session of check 2: its folder, environment, prompt, limits, broken rules and saved outputs.

The folder is one commit of the old code, without task records and without a remote. A live session uses the
gateway through the proxy; a fake one starts `standin/claude`. Not a sandbox.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path

import common

from superclaude.cli.review.decide.eval import proxy
from superclaude.cli.review.decide.eval.runner_env import (
    redact,
    resolve_upstream,
    settings_file,
)

HERE = Path(__file__).resolve().parent
SUITE = common.ROOT.parent / "exp-autonomy-suite"
ALLOWED_MODELS = {"claude-sonnet-5-6", "claude-haiku-5-5"}
SERVED = re.compile(r"served model=(\S+)")
ANSWER, TEST = "ANSWER.md", "test_repro.py"
SLOT = 3  # shared with the readers' proxy: sessions and reading never run at the same time
NO_PROXY = "http://127.0.0.1:9"  # a fake session contacts no model
READ_MAX = 200_000


def _git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(repo), "-c", "user.name=bug", "-c", "user.email=bug@localhost", *args],
                          capture_output=True, text=True, env=common.git_env())
    if done.returncode:
        raise ValueError(f"git {args[0]} failed: {done.stderr.strip()[:200]}")
    return done.stdout.strip()


def folder(repo: Path, case: str, kind: str, target: Path) -> str:
    """Put the code before the fix (with it, for a fixed bug) into `target`; returns the one commit's id."""
    with tempfile.TemporaryDirectory(prefix="proof-") as scratch:
        archive = Path(scratch) / "code.tar"
        _git(repo, "archive", "-o", str(archive), case if kind == "fixed" else f"{case}^1")
        target.mkdir(parents=True)
        with tarfile.open(archive) as tar:
            tar.extractall(target, filter="tar")
    shutil.rmtree(target / ".dev", ignore_errors=True)
    _git(target, "init", "-q", "-b", "main")
    _git(target, "add", "-A", "-f")
    _git(target, "commit", "-q", "-m", "snapshot")
    return _git(target, "rev-parse", "HEAD")


def sister() -> tuple:
    """`run` and `sandbox` of the sister suite; its folder goes last on the path, for its `score.py` shadows ours."""
    if str(SUITE) not in sys.path:
        sys.path.append(str(SUITE))
    import run
    import sandbox

    return run, sandbox


@contextlib.contextmanager
def interruptible():
    """A plain `kill` unwinds like an interrupt, so the `finally` blocks stop the session and the proxy."""
    def stop(number, frame):
        raise KeyboardInterrupt(f"signal {number}")

    before = signal.signal(signal.SIGTERM, stop)
    try:
        yield
    finally:
        signal.signal(signal.SIGTERM, before)


@contextlib.contextmanager
def connection(live: bool, environ=os.environ):
    """`(proxy address, its log, the gateway token)` of a live run; a fake one has none of them."""
    if not live:
        yield NO_PROXY, None, {}
        return
    _, sandbox = sister()
    try:
        gateway = sandbox._gateway(environ)
    except Exception as err:  # its own error type
        raise ValueError(str(err)) from None
    upstream = resolve_upstream(None, environ, settings_file(environ))
    if not upstream:
        raise ValueError("no gateway address for the proxy")
    url, log = proxy.start(SLOT, upstream=upstream)
    try:
        yield url, log, gateway
    finally:
        proxy.stop(SLOT)


def prompt(arm: str, symptom_text: str) -> str:
    return f"{(HERE / f'arm_{arm.lower()}.md').read_text(encoding='utf-8')}\n## Bug report\n\n{symptom_text}"


def _digest(path: Path) -> str | None:
    try:
        return hashlib.sha256(os.readlink(path).encode() if path.is_symlink() else path.read_bytes()).hexdigest()
    except OSError:  # gone, or no longer a file
        return None


def manifest(folder_: Path) -> dict:
    """The sha256 of every file of the one commit, ignored files included."""
    return {path.relative_to(folder_).as_posix(): _digest(path)
            for path in folder_.rglob("*") if ".git" not in path.parts and (path.is_symlink() or path.is_file())}


def edited(folder_: Path, before: dict) -> bool:
    """Whether a file of the commit is changed or gone, committed by the session or not."""
    return any(_digest(folder_ / name) != digest for name, digest in before.items())


def plain(path: Path, most: int | None = READ_MAX, errors: str = "replace") -> str | None:
    """The text of a regular file; a link, or a folder turned into one, is never followed."""
    if path.is_symlink() or path.parent.is_symlink() or not path.is_file():
        return None
    return path.read_bytes()[:most].decode("utf-8", errors=errors)


def _record(stream: str) -> dict:
    last: dict = {}
    for line in stream.splitlines():
        with contextlib.suppress(ValueError, RecursionError):  # a session wrote the line
            entry = json.loads(line)
            if isinstance(entry, dict) and entry.get("type") == "result":
                last = entry
    return last


def _number(value):
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def judged(code: int, stream: str, served: list, case: str, pr, host: Path) -> dict:
    """The figures of one finished session, whether it hit a limit, and why it is broken or None."""
    record = _record(stream)
    usage = record.get("usage") or {}
    found = {"usd": _number(record.get("total_cost_usd")), "tokens_in": _number(usage.get("input_tokens")),
             "tokens_out": _number(usage.get("output_tokens")), "served": served}
    subtype = str(record.get("subtype", ""))
    found["limit"] = code == 124 or subtype == "error_max_turns" or bool(record.get("is_error")) and "max_budget" in subtype
    # the session's own python lives in `.venv`; a longer name or a `..` out of it is still the checkout
    inside = str(host / ".venv")
    venv = re.escape(inside) + r"""(?=[/"'\s:,\\]|$)[^\s"':,\\]*"""

    def own(found: re.Match) -> str:
        end = os.path.normpath(found[0])
        return "" if end == inside or end.startswith(inside + os.sep) else found[0]

    cleaned = re.sub(venv, own, stream)
    if found["limit"]:  # a valid miss, never repeated
        why = None
    elif case[:10] in stream or re.search(rf"\bpull/{pr}\b", stream):
        why = "the transcript names the fix"
    elif str(host) in cleaned:
        why = "the transcript names the host checkout"
    elif code or not record or record.get("is_error"):
        why = f"service error (exit {code})"
    elif "claude-sonnet-5-6" not in served or set(served) - ALLOWED_MODELS:
        why = f"wrong or missing served model: {served}"
    elif found["usd"] is None or found["tokens_in"] is None or found["tokens_out"] is None:
        why = "missing token or cost figures"
    else:
        why = None
    return {**found, "broken": why}


def _box(root: Path, repo_dir: Path, proxy_url: str, gateway: dict, host: Path, environ):
    """The sister suite's job box around our folder: its own HOME, stand-ins, environment and settings."""
    _, sandbox = sister()
    box = sandbox.JobBox(root, repo_dir, root / "home", root / "bin", root / "tmp", {}, tuple(gateway.values()))
    for made in (box.home, box.bin, box.tmp):
        made.mkdir(mode=0o700, exist_ok=True)
    sandbox._make_bin(box, environ)
    box.env.update(sandbox._environment(box, proxy_url, gateway, None))
    box.env["PYTHONPATH"] = str(repo_dir / "src")  # never the editable install of this checkout, which holds the fix
    sandbox._write_settings(box, proxy_url, root.parent, Path.home())
    settings = box.home / ".claude" / "settings.json"
    granted = json.loads(settings.read_text(encoding="utf-8"))
    granted["permissions"]["deny"] += ["Bash(claude *)"]  # a nested session would spend outside the limits
    granted["permissions"]["deny"] += [f"{tool}(//{str(host).lstrip('/')}/**)" for tool in ("Read", "Edit", "Write")]
    settings.write_text(json.dumps(granted), encoding="utf-8")
    return box


def run_session(repo: Path, case: str, bug: dict, arm: str, text: str, *, live: bool, proxy_url: str,
                proxy_log: Path | None, gateway: dict, rule: dict, environ=os.environ, keep: Path | None = None,
                launching=lambda: None) -> dict:
    """One session in its own temporary folder, removed here; returns its figures and what it wrote."""
    run, sandbox = sister()

    class Session(run.JobSession):
        def build_command(self):
            command = super().build_command()
            if not self.live:
                command[0] = str(HERE / "standin" / "claude")
            return command

        def build_env(self, *, env_vars=None):
            return dict(self.box.env)

    with common.box() as root:
        repo_dir = root / "repo"
        folder(repo, case, bug["kind"], repo_dir)
        before = manifest(repo_dir)
        box = _box(root, repo_dir, proxy_url, gateway, repo, environ)
        log = proxy_log
        if not live:
            log = root / "proxy.log"
            box.env.update(PROOF_STANDIN=environ.get("PROOF_STANDIN", ""), PROOF_STANDIN_PROXY_LOG=str(log))
        seen = log.stat().st_size if log.is_file() else 0
        limits = (rule["session_seconds"], rule["session_usd"], rule["max_turns"])
        session = Session(box, arm, prompt(arm, text), limits, live=live, scenario="")
        session.model = rule["model"]
        start, code = time.monotonic(), None
        launching()  # from here on the session may cost money
        try:
            session.start()
            code = session.wait()
        finally:
            if session._process is not None:  # also on a normal end: nothing of a session stays alive
                with contextlib.suppress(ProcessLookupError, PermissionError):
                    os.killpg(session._process.pid, signal.SIGKILL)
        stream = plain(session.output_file, None) or ""
        logged = ""
        if log.is_file():
            with log.open(encoding="utf-8", errors="replace") as handle:
                handle.seek(seen)
                logged = handle.read()
        made = judged(code, stream, sorted(set(SERVED.findall(logged))), case, bug["pr"], repo)
        made = {**made, "arm": arm, "seconds": round(time.monotonic() - start, 1), "edited": edited(repo_dir, before),
                "answer": plain(repo_dir / ANSWER), "test": plain(repo_dir / TEST, None, "surrogateescape"), "transcript": stream,
                "secrets": tuple(gateway.values())}
        if keep is not None:  # while the folder still stands
            save(keep, made)
        return made


def save(target: Path, made: dict) -> None:
    """Keep what a session wrote. Readers see these texts, so they are redacted; the test keeps every byte but a
    gateway value, so that it scores as the session wrote it."""
    secrets = made["secrets"]
    shutil.rmtree(target, ignore_errors=True)
    target.mkdir(parents=True)
    if made["answer"] is not None:
        (target / ANSWER).write_text(redact(made["answer"], secrets), encoding="utf-8")
    if made["test"] is not None:
        test = made["test"]
        for value in sorted(filter(None, secrets), key=len, reverse=True):
            test = test.replace(value, "[REDACTED]")
        (target / TEST).write_text(test, encoding="utf-8", errors="surrogateescape")
    (target / "transcript.jsonl").write_text(redact(made["transcript"], secrets), encoding="utf-8")
    figures = {key: value for key, value in made.items() if key not in ("answer", "test", "transcript", "secrets")}
    (target / "figures.json").write_text(redact(json.dumps(figures, indent=1), secrets) + "\n", encoding="utf-8")
