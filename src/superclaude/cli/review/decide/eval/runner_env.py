"""Call environment, private HOME, redaction, atomic files and the injectable deps (LIVE layer).

Split out of `runner.py` (the entry module). No CORE module imports this file.

Requirements: FR-A-044, FR-A-051, FR-A-059 (isolation), FR-A-100 and FR-A-102 (durability,
redaction), FR-A-086 (re-hash of loaded inputs), M05 and L3 (`CLAUDE_CONFIG_DIR`).

The call environment is built explicitly (`build_call_env`). `ClaudeProcess.build_env` copies
the whole parent environment and `env_vars` can only add or replace (process.py lines 178 and
182), so a variable cannot be removed; the plan therefore points `CLAUDE_CONFIG_DIR` at a
folder inside the call's private HOME, which overrides whatever the parent sets.

Credentials: no credential value is written to any file by this module. The gateway
credentials reach a child through the inherited parent environment (names in
`GATEWAY_ENV_NAMES`) or, when the parent environment lacks them, are read at run time from the
`env` block of the gateway settings file (`settings_file`: `$CLAUDE_CONFIG_DIR/settings.json`,
else `~/.claude/settings.json`) and passed in memory through `env_vars`. Logs redact them.
"""

from __future__ import annotations

import hashlib
import ipaddress
import json
import os
import re
import subprocess
import threading
import time
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from superclaude.cli.pipeline.process import ClaudeProcess
from superclaude.cli.review.decide.eval import cases, evidence, freeze, proxy

CALL_TIMEOUT_S = 600
RETRY_DELAYS = (60, 300)  # FR-A-103: two retries, after 60 s and 300 s
MODEL_ENV = (
    "ANTHROPIC_MODEL",
    "ANTHROPIC_DEFAULT_OPUS_MODEL",
    "ANTHROPIC_DEFAULT_SONNET_MODEL",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL",
)
XDG_ENV = {
    "XDG_CONFIG_HOME": ".config",
    "XDG_DATA_HOME": ".local/share",
    "XDG_CACHE_HOME": ".cache",
    "XDG_STATE_HOME": ".local/state",
}
# Names only: values are never written anywhere by this module.
GATEWAY_ENV_NAMES = (
    "ANTHROPIC_AUTH_TOKEN",
    "ANTHROPIC_API_KEY",
    "ANTHROPIC_CUSTOM_HEADERS",
)
# LR-0 finding: the call's working folder sits under the owner's home tree, and Claude Code
# reads `.claude/` (skills, agents, commands) and `CLAUDE.md` of every ancestor folder as
# project files, so the private HOME alone does not isolate a call (about 65,000 to 115,000
# input tokens of owner context reached a 405-byte prompt). `--setting-sources user` limits
# loading to the call's private user folder; the plugin variable is emptied so no inline
# plugin of the launching session loads.
ISOLATION_ARGS = ("--setting-sources", "user")
ISOLATION_ENV = {"CLAUDE_CODE_PLUGIN_DIRS": ""}
REDACTED = "[REDACTED]"
_SECRET_NAME = re.compile(r"(?i)token|secret|passw|credential|api[_-]?key|auth")
_SECRET_PATTERNS = (
    re.compile(r"(?i)\b(bearer|basic)\s+[A-Za-z0-9._~+/=-]{8,}"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{8,}"),
    re.compile(
        r"(?i)((?:api[_-]?key|token|secret|password|authorization)\W{1,4})"
        r"[A-Za-z0-9._~+/=-]{8,}"
    ),
)
_EVAL_DIR = Path(__file__).resolve().parent


class RunnerError(Exception):
    """A named refusal; `code` is the label printed on exit 1."""

    code = "E-RUNNER"

    def __init__(self, message: str, code: str | None = None) -> None:
        super().__init__(message)
        if code:
            self.code = code


class SupervisorLocked(RunnerError):
    code = "E-LOCKED"


class InputChanged(RunnerError):
    code = "E-INPUT-CHANGED"


class ResumeMismatch(RunnerError):
    code = "E-RESUME-MISMATCH"


class DuplicateDispatch(RunnerError):
    code = "E-DUPLICATE-CALL"


# ---------------------------------------------------------------- the injectable deps


def _run_entry(argv: list[str], cwd: Path) -> tuple[int, str, str]:
    """Run the frozen entry script (`uv run --no-project python frozen_entry.py ...`)."""
    done = subprocess.run(  # noqa: S603 - fixed argv, no shell
        argv, cwd=str(cwd), capture_output=True, text=True, timeout=3600, check=False
    )
    return done.returncode, done.stdout, done.stderr


def _verify(
    study: Path, private: Path, probes_dir: Path | None, require_committed: bool
) -> dict[str, Any]:
    return freeze.verify_study(
        study, private, probes_dir=probes_dir, require_committed=require_committed
    )


@dataclass
class Deps:
    """Everything a test replaces: the process class, the proxy, evidence capture, the clock,
    `verify` and the frozen entry runner. The defaults are the real ones."""

    process_cls: Any = ClaudeProcess
    proxy_start: Callable[..., tuple[str, Path]] = proxy.start
    proxy_stop: Callable[..., None] = proxy.stop
    capture: Callable[..., evidence.Capture] = evidence.capture
    sleep: Callable[[float], None] = time.sleep
    monotonic: Callable[[], float] = time.monotonic
    now: Callable[[], datetime] = lambda: datetime.now(timezone.utc)  # noqa: E731
    verify: Callable[..., dict[str, Any]] = _verify
    entry_runner: Callable[[list[str], Path], tuple[int, str, str]] = _run_entry
    environ: Mapping[str, str] = field(default_factory=lambda: dict(os.environ))
    settings_path: Path | None = None  # None: `settings_file(environ)`

    def stamp(self) -> str:
        return self.now().strftime(cases.TIME_FORMAT)


# ---------------------------------------------------------------- small file helpers


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: str | os.PathLike[str]) -> str:
    return sha256_bytes(Path(path).read_bytes())


def atomic_write(path: Path, data: bytes | str) -> None:
    """Write under a temporary name in the same folder, then rename (FR-A-102)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = data.encode("utf-8") if isinstance(data, str) else data
    tmp = path.with_name(f".{path.name}.{os.getpid()}.{threading.get_ident()}.tmp")
    try:
        with open(tmp, "xb") as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise


def write_json_atomic(path: Path, obj: Any) -> None:
    atomic_write(
        path, json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    )


def seeded(seed: str, items: Iterable[str]) -> list[str]:
    """`items` in the order of `sha256("<seed>|<item>")`: reproducible, no `random` (FR-A-101)."""
    return sorted(
        items, key=lambda x: hashlib.sha256(f"{seed}|{x}".encode()).hexdigest()
    )


def repeat_seed(freeze_root: str, repeat: int) -> str:
    """`sha256(freeze_root | r)` (FR-A-101)."""
    return hashlib.sha256(f"{freeze_root}|{repeat}".encode()).hexdigest()


def run_order(
    freeze_root: str, repeat: int, case_ids: Iterable[str], arm_ids: Iterable[str]
) -> list[tuple[str, str]]:
    """`(case, arm)` launch order of one repeat: cases seeded by `sha256(freeze_root | r)`, the
    arms of each case seeded by that seed and the case id."""
    seed = repeat_seed(freeze_root, repeat)
    arms = list(arm_ids)
    out: list[tuple[str, str]] = []
    for cid in seeded(seed, case_ids):
        case_seed = hashlib.sha256(f"{seed}|{cid}".encode()).hexdigest()
        out.extend((cid, aid) for aid in seeded(case_seed, arms))
    return out


# ---------------------------------------------------------------- credentials


def redact(text: str, secrets: Iterable[str] = ()) -> str:
    """`text` with every known credential value and every credential-looking token replaced."""
    for value in sorted({s for s in secrets if s}, key=len, reverse=True):
        text = text.replace(value, REDACTED)
    for rx in _SECRET_PATTERNS:
        text = rx.sub(
            lambda m: (m.group(1) + REDACTED) if rx.groups else REDACTED, text
        )
    return text


def secret_values(*envs: Mapping[str, str]) -> list[str]:
    """Values of credential-looking variables (length 8 or more), longest first."""
    found = {
        v
        for env in envs
        for k, v in env.items()
        if isinstance(v, str) and len(v) >= 8 and _SECRET_NAME.search(k)
    }
    return sorted(found, key=len, reverse=True)


def settings_file(environ: Mapping[str, str]) -> Path:
    base = environ.get("CLAUDE_CONFIG_DIR")
    return (Path(base) if base else Path.home() / ".claude") / "settings.json"


def read_settings_env(path: Path) -> dict[str, str]:
    """The `env` block of a settings file as strings (empty when absent or unreadable)."""
    try:
        block = json.loads(path.read_text(encoding="utf-8")).get("env", {})
    except (OSError, ValueError, AttributeError):
        return {}
    if not isinstance(block, dict):
        return {}
    return {k: str(v) for k, v in block.items()}


def resolve_upstream(
    explicit: str | None, environ: Mapping[str, str], settings: Path
) -> str | None:
    """The proxy's explicit upstream: `--upstream`, else `GW_PROXY_UPSTREAM`, else the
    `ANTHROPIC_BASE_URL` of the gateway settings file, else `CCSESSION_GATEWAY_URL` (set by
    the ccsession wrapper in a shim session). The launching session's own
    `ANTHROPIC_BASE_URL` variable is never used (it may be that session's own proxy)."""
    for value in (
        explicit,
        environ.get("GW_PROXY_UPSTREAM"),
        read_settings_env(settings).get("ANTHROPIC_BASE_URL"),
        environ.get("CCSESSION_GATEWAY_URL"),
    ):
        if value and value.startswith(("http://", "https://")):
            if not gateway_is_allowed(value):
                raise RunnerError(
                    "the gateway upstream is a cleartext http address outside our own "
                    "networks; its credentials and every prompt would cross the network "
                    "unencrypted. Use an https address",
                    "E-UPSTREAM-CLEARTEXT",
                )
            return value
    return None


# Private and Tailscale ranges: our own model servers are on-prem and behind Tailscale, so
# plain `http` to them is allowed (owner decision, 2026-12-23).
OWN_NETWORKS = tuple(
    ipaddress.ip_network(net)
    for net in (
        "10.0.0.0/8",
        "172.16.0.0/12",
        "192.168.0.0/16",
        "100.64.0.0/10",
        "fc00::/7",
    )
)


def _upstream_is_safe(url: str) -> bool:
    """True for any `https` address and for `http` only on a loopback host (never echoes the URL)."""
    try:
        parts = urlsplit(url)
        host = parts.hostname
    except ValueError:
        return False
    if parts.scheme == "https":
        return bool(host)
    if parts.scheme != "http" or not host:
        return False
    if host == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def gateway_is_allowed(url: str) -> bool:
    """`_upstream_is_safe`, or plain `http` to an IP address of our own networks. For our model
    gateway only: a vendor's key keeps the strict rule. A host name over `http` is refused."""
    if _upstream_is_safe(url):
        return True
    try:
        parts = urlsplit(url)
        address = ipaddress.ip_address(parts.hostname or "")
    except ValueError:
        return False
    return parts.scheme == "http" and any(address in net for net in OWN_NETWORKS)


def gateway_credentials(environ: Mapping[str, str], settings: Path) -> dict[str, str]:
    """Credential variables the parent environment lacks, from the settings file `env` block
    (in memory only, for `env_vars`; never written to a file)."""
    block = read_settings_env(settings)
    return {n: block[n] for n in GATEWAY_ENV_NAMES if n in block and n not in environ}


# ---------------------------------------------------------------- the private HOME


def build_call_env(
    scratch: Path,
    proxy_url: str,
    model: str,
    gateway: Mapping[str, str] | None = None,
    *,
    bare: bool = False,
) -> dict[str, str]:
    """The explicit `env_vars` of one call (FR-A-051, FR-A-059, M05, L3).

    `scratch/home` is the private HOME; the XDG folders sit inside it and `CLAUDE_CONFIG_DIR`
    is `home/.claude`, whatever the parent environment sets. Under `bare` (the LR-0 `--bare`
    finding says the gateway is reachable that way) the HOME stays empty; otherwise it holds
    only the gateway settings: the call's own proxy URL, no credential value. `model` is the
    requested id, set for `ANTHROPIC_MODEL` and the three default-model variables so no other
    model is served for a background request.
    """
    home = scratch / "home"
    claude_dir = home / ".claude"
    claude_dir.mkdir(parents=True, exist_ok=True)
    for rel in XDG_ENV.values():
        (home / rel).mkdir(parents=True, exist_ok=True)
    if not bare:
        write_json_atomic(
            claude_dir / "settings.json", {"env": {"ANTHROPIC_BASE_URL": proxy_url}}
        )
        write_json_atomic(home / ".claude.json", {"hasCompletedOnboarding": True})
    env: dict[str, str] = dict(gateway or {})
    env["ANTHROPIC_BASE_URL"] = proxy_url
    env.update(dict.fromkeys(MODEL_ENV, model))
    env["HOME"] = str(home)
    env.update({name: str(home / rel) for name, rel in XDG_ENV.items()})
    env["CLAUDE_CONFIG_DIR"] = str(claude_dir)
    env.update(ISOLATION_ENV)
    return env


# ---------------------------------------------------------------- loaded inputs (FR-A-086)


class InputGuard:
    """The sha256 of every file a call loads, taken when the file is first loaded; `check()`
    re-hashes them all before each launch and raises `InputChanged` on any difference."""

    def __init__(self) -> None:
        self._seen: dict[str, str] = {}
        self._lock = threading.Lock()

    def track(self, path: str | os.PathLike[str]) -> str:
        digest = sha256_file(path)
        with self._lock:
            first = self._seen.setdefault(os.fspath(path), digest)
        if first != digest:
            raise InputChanged(f"{Path(path).name} changed after it was first loaded")
        return digest

    def read(self, path: str | os.PathLike[str]) -> bytes:
        data = Path(path).read_bytes()
        digest = sha256_bytes(data)
        with self._lock:
            first = self._seen.setdefault(os.fspath(path), digest)
        if first != digest:
            raise InputChanged(f"{Path(path).name} changed after it was first loaded")
        return data

    def check(self) -> None:
        with self._lock:
            items = list(self._seen.items())
        for path, digest in items:
            try:
                now = sha256_file(path)
            except OSError as exc:
                raise InputChanged(f"{Path(path).name} cannot be read: {exc}") from exc
            if now != digest:
                raise InputChanged(
                    f"{Path(path).name} changed after it was first loaded"
                )


def launcher_files() -> list[Path]:
    """The launcher modules (FR-A-086): every runner module, evidence, proxy and `process.py`."""
    import superclaude.cli.pipeline.process as process_module

    files = sorted(_EVAL_DIR.glob("runner*.py")) + [
        _EVAL_DIR / "evidence.py",
        _EVAL_DIR / "proxy.py",
    ]
    files.append(Path(process_module.__file__))
    return files
