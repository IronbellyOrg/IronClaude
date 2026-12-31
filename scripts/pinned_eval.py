#!/usr/bin/env python3
"""Run one Claude Code evaluation on pinned Claude models.

The program's environment and settings folder are built from nothing, so no setting in the
person's shell or settings files can reach the run, and there is no list of bad names to keep
up. See docs/reference/model-aliases.md, "Launching an evaluation run on pinned Claude models".

    uv run --project <checkout> python <checkout>/scripts/pinned_eval.py \\
        --review-env <anthropic-only|gateway> [--permission-mode <default|acceptEdits>] \\
        [--allowed-tools <rule>]... <prompt-file>

It replaces itself with the real program. It stops with exit code 2, before the program is
started, with a reason code in brackets and the variable or file at fault, never a value.
"""

from __future__ import annotations

import argparse
import http.client
import json
import os
import re
import sys
import tempfile
import urllib.request
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any, NoReturn

CHECKOUT = Path(__file__).resolve().parents[1]
# every one of these must be set; PATH is read too
REQUIRED = (
    "LITELLM_API_KEY",
    "EVAL_CLAUDE_BIN",
    "EVAL_PROXY_URL",
    "EVAL_GATEWAY_URL",
    "EVAL_OPUS_MODEL",
    "EVAL_SONNET_MODEL",
    "EVAL_HAIKU_MODEL",
)
MODEL_PREFIXES = {
    "EVAL_OPUS_MODEL": "claude-opus-",
    "EVAL_SONNET_MODEL": "claude-sonnet-",
    "EVAL_HAIKU_MODEL": "claude-haiku-",
}
PROXY_URL = re.compile(r"http://127\.0\.0\.1:([0-9]{1,5})/?")
PROXY_SERVICE = "ccsession-gateway-alias-proxy"
# the only administrator settings that leave a run as built
MANAGED_KEYS = {"cleanupPeriodDays", "env"}
MANAGED_ENV_KEYS = {"DISABLE_AUTOUPDATER"}
_ONE_M = re.compile(r"\[1m\]$")


def _stop(code: str, fault: str) -> NoReturn:
    print(f"pinned_eval: stopped [{code}] {fault}", file=sys.stderr)
    raise SystemExit(2)


def _arguments(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="pinned_eval.py", allow_abbrev=False)
    parser.add_argument(
        "--review-env", required=True, choices=("anthropic-only", "gateway")
    )
    parser.add_argument(
        "--permission-mode", default="default", choices=("default", "acceptEdits")
    )
    parser.add_argument("--allowed-tools", action="append", default=[], metavar="RULE")
    parser.add_argument("prompt_file")
    return parser.parse_args(argv)


def _check_local(
    args: argparse.Namespace,
    environ: Mapping[str, str],
    managed_dir: Path,
) -> None:
    for name in REQUIRED:
        if not environ.get(name):
            _stop("unset", name)
    prompt = Path(args.prompt_file)
    try:
        if not prompt.is_file() or prompt.stat().st_size == 0:
            _stop("no_prompt", str(prompt))
    except OSError:
        _stop("no_prompt", str(prompt))
    program = environ["EVAL_CLAUDE_BIN"]
    if not (os.path.isfile(program) and os.access(program, os.X_OK)):
        _stop("no_program", "EVAL_CLAUDE_BIN")
    own = CHECKOUT / ".venv" / "bin" / "superclaude"
    if not own.is_file():
        _stop("no_superclaude", str(own))
    import superclaude

    if (
        not Path(superclaude.__file__)
        .resolve()
        .is_relative_to((CHECKOUT / "src").resolve())
    ):
        _stop("foreign_package", str(CHECKOUT / "src"))
    port = PROXY_URL.fullmatch(environ["EVAL_PROXY_URL"])
    if not port or not 0 < int(port.group(1)) < 65536:
        _stop("bad_proxy_url", "EVAL_PROXY_URL")
    for name, prefix in MODEL_PREFIXES.items():
        if not environ[name].startswith(prefix):
            _stop("bad_model_id", name)
    if any(rule.startswith("-") for rule in args.allowed_tools):
        _stop("bad_rule", "--allowed-tools")
    _check_managed(managed_dir)


def _check_managed(folder: Path) -> None:
    """Administrator settings override everything built here, so only two keys may be there."""

    def fail(path: Path | str) -> NoReturn:
        _stop("managed_settings", str(path))

    def unreadable(error: OSError) -> NoReturn:
        fail(error.filename or folder)

    try:
        if not os.path.lexists(folder):
            return
        if not folder.is_dir():
            fail(folder)
        for root, dirs, files in os.walk(folder, onerror=unreadable):
            here = Path(root)
            for name in dirs:
                if (here / name).is_symlink():  # os.walk would not look inside it
                    fail(here / name)
            for name in files:
                path = here / name
                main = here == folder and name == "managed-settings.json"
                drop_in = here == folder / "managed-settings.d" and name.endswith(
                    ".json"
                )
                if not (main or drop_in):
                    fail(path)
                try:
                    settings = json.loads(path.read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    fail(path)
                if not isinstance(settings, dict) or set(settings) - MANAGED_KEYS:
                    fail(path)
                env = settings.get("env", {})
                if not isinstance(env, dict) or set(env) - MANAGED_ENV_KEYS:
                    fail(path)
    except OSError:
        fail(folder)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args: Any, **kwargs: Any) -> None:
        return None


def _health(environ: Mapping[str, str]) -> dict[str, Any]:
    """The proxy's health answer, asked with no credential, no HTTP proxy and no redirect."""
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())
    url = environ["EVAL_PROXY_URL"].rstrip("/") + "/__ccsession_shim"
    try:
        with opener.open(url, timeout=10) as response:
            if response.status != 200:
                _stop("health_failed", "EVAL_PROXY_URL")
            health = json.loads(response.read())
    except (OSError, ValueError, http.client.HTTPException):
        _stop("health_failed", "EVAL_PROXY_URL")
    if not isinstance(health, dict):
        _stop("health_failed", "EVAL_PROXY_URL")
    return health


def _check_proxy(environ: Mapping[str, str]) -> str:
    """Refuse a proxy that is not the expected one; return the path of its log."""
    health = _health(environ)
    if health.get("service") != PROXY_SERVICE:
        _stop("health_service", "EVAL_PROXY_URL")
    upstream = health.get("upstream")
    if not isinstance(upstream, str) or upstream.rstrip("/") != environ[
        "EVAL_GATEWAY_URL"
    ].rstrip("/"):
        _stop("health_upstream", "EVAL_GATEWAY_URL")
    tiers = health.get("tiers")
    if not isinstance(tiers, dict) or not all(
        isinstance(models, list) for models in tiers.values()
    ):
        _stop("health_tiers", "EVAL_PROXY_URL")
    # for a listed model the proxy may answer the session with a backup, and no record would show it
    session = _ONE_M.sub("", environ["EVAL_OPUS_MODEL"])
    if any(
        _ONE_M.sub("", str(model)) == session
        for models in tiers.values()
        for model in models
    ):
        _stop("session_has_backup", "EVAL_OPUS_MODEL")
    log = health.get("log")
    if not isinstance(log, str) or not log:
        _stop("no_log", "EVAL_PROXY_URL")
    return log


def _settings_folder() -> Path:
    """A new HOME holding this checkout's installed files and nothing of the person's."""
    from superclaude.cli.install_agents import install_agents
    from superclaude.cli.install_commands import install_commands
    from superclaude.cli.install_core import install_core_files
    from superclaude.cli.install_skills import install_all_skills
    from superclaude.cli.install_templates import install_templates
    from superclaude.cli.install_user_setup import install_rules

    home = Path(tempfile.mkdtemp(prefix="pinned-eval-"))
    claude = home / ".claude"
    claude.mkdir()
    steps = (
        (install_core_files, claude),
        (install_agents, claude / "agents"),
        (install_commands, claude / "commands" / "sc"),
        (install_all_skills, claude / "skills"),
        (install_templates, claude / "templates"),
        (install_rules, home),  # also writes settings.json, with claudeMdExcludes only
    )
    for copy, target in steps:
        done, _message = copy(target)
        if not done:
            _stop("copy_failed", copy.__name__)
    return home


def main(
    argv: Sequence[str],
    environ: Mapping[str, str],
    managed_dir: Path = Path("/etc/claude-code"),
    platform: str = sys.platform,
) -> NoReturn:
    """Check everything, build the run's folder and replace this process with the program."""
    args = _arguments(argv)
    if platform != "linux":
        _stop("not_linux", "the platform")
    _check_local(args, environ, managed_dir)
    log = _check_proxy(environ)
    home = _settings_folder()

    env = {
        "HOME": str(home),
        "CLAUDE_CONFIG_DIR": str(home / ".claude"),
        "PATH": os.pathsep.join(
            p for p in (str(CHECKOUT / ".venv" / "bin"), environ.get("PATH")) if p
        ),
        "ANTHROPIC_BASE_URL": environ["EVAL_PROXY_URL"],
        "ANTHROPIC_AUTH_TOKEN": environ["LITELLM_API_KEY"],
        "ANTHROPIC_DEFAULT_OPUS_MODEL": environ["EVAL_OPUS_MODEL"],
        "ANTHROPIC_DEFAULT_SONNET_MODEL": environ["EVAL_SONNET_MODEL"],
        "ANTHROPIC_DEFAULT_HAIKU_MODEL": environ["EVAL_HAIKU_MODEL"],
        "SUPERCLAUDE_REVIEW_ENV": args.review_env,
        "GW_PROXY_LOGFILE": log,
        "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
        "CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS": "1",
    }
    program = environ["EVAL_CLAUDE_BIN"]
    command = [
        program, "-p", "--setting-sources", "user", "--strict-mcp-config",
        "--model", environ["EVAL_OPUS_MODEL"], "--permission-mode", args.permission_mode,
    ]  # fmt: skip
    if args.allowed_tools:
        command += ["--allowedTools", *args.allowed_tools]

    # the prompt is standard input, so it is never read as an option
    prompt = os.open(args.prompt_file, os.O_RDONLY)
    os.dup2(prompt, 0)
    print(f"pinned_eval: settings folder {home}", file=sys.stderr)
    print(f"pinned_eval: environment names: {', '.join(env)}", file=sys.stderr)
    sys.stdout.flush()
    sys.stderr.flush()
    os.execve(program, command, env)


if __name__ == "__main__":
    main(sys.argv[1:], os.environ)
