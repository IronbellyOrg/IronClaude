"""
MCP Server Installation Module for SuperClaude

Installs and manages MCP servers using the latest Claude Code API.
Based on the installer logic from commit d4a17fc but adapted for modern Claude Code.
"""

import json
import os
import platform
import re
import shlex
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlsplit

import click

from . import install_codegraph

# AIRIS MCP Gateway - Unified MCP solution (recommended)
AIRIS_GATEWAY = {
    "name": "airis-mcp-gateway",
    "description": "Unified MCP gateway with 60+ tools, HOT/COLD management, 98% token reduction",
    "transport": "sse",
    "endpoint": "http://localhost:9400/sse",
    "docker_compose_url": "https://raw.githubusercontent.com/agiletec-inc/airis-mcp-gateway/main/docker-compose.dist.yml",
    "mcp_config_url": "https://raw.githubusercontent.com/agiletec-inc/airis-mcp-gateway/main/config/mcp-config.template.json",
    "repository": "https://github.com/agiletec-inc/airis-mcp-gateway",
}

# Pinned Tavily MCP package version — single source of truth for the pin (review L3).
# Docs/YAML keep the literal `tavily-mcp@0.2.22`, guarded by test_tavily_version_single_pin.
TAVILY_MCP_VERSION = "0.2.22"

# Observed with Claude Code 2.1.358 for the user, local and project scopes: a server whose
# stored env holds `${NAME}` is started with the value of NAME (the literal text when NAME is unset).
ENV_REFERENCE_PROVEN = True

# Individual MCP Server Registry (legacy, for users who prefer individual servers)
# Adapted from commit d4a17fc with modern transport configuration
MCP_SERVERS = {
    "context7": {
        "name": "context7",
        "description": "Official library documentation and code examples",
        "transport": "stdio",
        "command": "npx -y @upstash/context7-mcp",
        "required": False,
    },
    "playwright": {
        "name": "playwright",
        "description": "Cross-browser E2E testing and automation",
        "transport": "stdio",
        "command": "npx -y @playwright/mcp@latest",
        "required": False,
    },
    "morphllm-fast-apply": {
        "name": "morphllm-fast-apply",
        "description": "Fast Apply capability for context-aware code modifications",
        "transport": "stdio",
        "command": "npx -y @morphllm/morphmcp",
        "required": False,
        "api_key_env": "MORPH_API_KEY",
        "api_key_description": "Morph API key for Fast Apply",
    },
    "tavily": {
        "name": "tavily",
        "description": "Web search and real-time information retrieval for deep research",
        "transport": "stdio",
        "command": f"npx -y tavily-mcp@{TAVILY_MCP_VERSION}",
        "required": False,
        "api_key_env": "TAVILY_API_KEY",
        "api_key_description": "Tavily API key for web search (get from https://app.tavily.com)",
        "default_parameters": {"search_depth": "basic", "max_results": 10},
    },
    "auggie": {
        "name": "auggie",
        "description": "Augment Code semantic codebase search (codebase-retrieval, ask_question)",
        "transport": "stdio",
        "command": "auggie --mcp --mcp-auto-workspace",
        "required": False,
        "requires_global_binary": {
            "binary": "auggie",
            "install_command": "npm install -g @augmentcode/auggie@0.36.0",
            "package": "@augmentcode/auggie",
            "version": "0.36.0",
            "min_node_version": 20,
        },
        "post_install_message": (
            "   🔑 Auggie requires one-time authentication.\n"
            "      Run: auggie login   (opens browser for OAuth)\n"
            "      Headless alternative: set AUGMENT_SESSION_AUTH env var\n"
            "      Docs: https://docs.augmentcode.com/context-services/mcp/quickstart-claude-code"
        ),
    },
    "codegraph": {
        "name": "codegraph",
        "description": "Code graph: symbols, callers, impact, file outlines (pinned, installed by superclaude install)",
        "transport": "stdio",
        "command": "codegraph",
        "args": ["serve", "--mcp"],
        "required": False,
    },
    # Appended last so the numbered install menu keeps its existing numbers.
    # The header value stays the literal ${LITELLM_API_KEY}: Claude Code expands it from the
    # environment at connect time, so no key is stored in the registration.
    "litellm": {
        "name": "litellm",
        "description": "LiteLLM MCP gateway: hosted Augment search, Tavily and Context7 behind one endpoint",
        "transport": "http",
        "url": "http://ibcore:4000/mcp/",
        "headers": {"x-litellm-api-key": "Bearer ${LITELLM_API_KEY}"},
        "required": False,
        "opt_in_only": True,
    },
}


def _run_command(cmd: List[str], **kwargs) -> subprocess.CompletedProcess:
    """
    Run a command and return its result.

    On macOS and Linux the program is started directly, with no shell between the
    installer and the program: a program that is missing gives a result with exit code
    127, and one that cannot be started gives 126, instead of an exception.

    On Windows the command goes through ``cmd /c``, so ``cmd`` reads special characters
    in the arguments and reports a missing program with its own exit code.

    A timeout still raises on every system.

    Args:
        cmd: Command as list of strings
        **kwargs: Additional subprocess.run arguments

    Returns:
        CompletedProcess result
    """
    # Ensure UTF-8 encoding on all platforms to handle Unicode output
    if "encoding" not in kwargs:
        kwargs["encoding"] = "utf-8"
    if "errors" not in kwargs:
        kwargs["errors"] = "replace"  # Replace undecodable bytes instead of raising

    if platform.system() == "Windows":
        # On Windows, wrap command in 'cmd /c' to properly handle commands like npx
        argv = ["cmd", "/c"] + cmd
    else:
        argv = [str(arg) for arg in cmd]
    # The error texts name no argument of the command: an argument may hold a secret.
    try:
        return subprocess.run(argv, **kwargs)
    except FileNotFoundError:
        return subprocess.CompletedProcess(argv, 127, "", "program not found")
    except OSError:
        return subprocess.CompletedProcess(
            argv, 126, "", "program could not be started"
        )


def check_docker_available() -> bool:
    """Check if Docker is available and running."""
    try:
        result = _run_command(
            ["docker", "info"], capture_output=True, text=True, timeout=10
        )
        return result.returncode == 0
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return False


def check_binary_available(
    binary_name: str, expected_version: Optional[str] = None
) -> bool:
    """Check that a PATH binary runs and, when requested, has an exact version.

    The name may come from a file (the plugin eval preconditions). A name with any
    character outside letters, digits, ``_``, ``.`` and ``-`` (a path included), or one
    that does not start with a letter or digit, starts no program: it counts as not
    available. The pattern is the one for server names.
    """
    if not isinstance(binary_name, str) or not _SERVER_NAME.fullmatch(binary_name):
        return False
    try:
        result = _run_command(
            [binary_name, "--version"], capture_output=True, text=True, timeout=10
        )
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return False

    if result.returncode != 0:
        return False
    if expected_version is None:
        return True

    output = result.stdout or ""
    return bool(re.search(rf"(?<!\d){re.escape(expected_version)}(?!\d)", output))


def check_node_version(minimum: int) -> bool:
    """Check that Node.js meets a package-specific minimum major version."""
    try:
        result = _run_command(
            ["node", "--version"], capture_output=True, text=True, timeout=10
        )
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return False

    if result.returncode != 0:
        return False
    try:
        return int((result.stdout or "").strip().lstrip("v").split(".")[0]) >= minimum
    except (ValueError, IndexError):
        return False


def ensure_global_binary(req: Dict, dry_run: bool) -> bool:
    """Ensure a required global binary is present at its pinned version."""
    binary = req["binary"]
    expected_version = req.get("version")
    min_node_version = req.get("min_node_version")
    if dry_run:
        click.echo(
            f"[DRY RUN] Would verify {binary} version {expected_version}; if missing or stale, request separate approval for: {req['install_command']}"
        )
        return True
    if min_node_version is not None and not check_node_version(min_node_version):
        click.echo(
            f"   ❌ Node.js {min_node_version}+ is required for {req['package']}",
            err=True,
        )
        return False
    if check_binary_available(binary, expected_version):
        return True

    version_note = f" version {expected_version}" if expected_version else ""
    click.echo(f"   ⚠️  '{binary}'{version_note} not available on PATH")
    click.echo(f"   Required: {req['install_command']}")
    if not click.confirm(f"   Install {req['package']} globally now?", default=True):
        click.echo(f"   ⏭️  Skipping {binary} (required binary unavailable)")
        return False

    click.echo(f"   📦 Running: {req['install_command']}")
    install_result = _run_command(
        shlex.split(req["install_command"]), capture_output=True, text=True, timeout=300
    )
    if install_result.returncode != 0:
        click.echo(f"   ❌ Global install failed: {install_result.stderr}", err=True)
        return False
    if not check_binary_available(binary, expected_version):
        click.echo(
            f"   ❌ '{binary}' did not report required version {expected_version} after install",
            err=True,
        )
        return False

    click.echo(f"   ✅ {req['package']} installed globally")
    return True


def install_airis_gateway(dry_run: bool = False) -> bool:
    """
    Install AIRIS MCP Gateway using Docker.

    Installs to ~/.superclaude/airis-mcp-gateway/ to avoid polluting the host.

    Returns:
        True if successful, False otherwise
    """
    from pathlib import Path

    click.echo("\n🚀 Installing AIRIS MCP Gateway (Recommended)")
    click.echo(
        "   This provides 60+ tools through a single endpoint with 98% token reduction.\n"
    )

    install_dir = Path.home() / ".superclaude" / "airis-mcp-gateway"
    compose_file = install_dir / "docker-compose.yml"
    if dry_run:
        click.echo(
            f"[DRY RUN] Would create {install_dir}, download {AIRIS_GATEWAY['docker_compose_url']}, create .env, start Docker Compose and register with Claude Code. Docker is required only for actual installation."
        )
        return True
    if not check_docker_available():
        click.echo("Docker is required but not available.", err=True)
        return False
    click.echo("Docker is available")

    # Create installation directory
    install_dir.mkdir(parents=True, exist_ok=True)
    click.echo(f"   📁 Installation directory: {install_dir}")

    # Download docker-compose file
    click.echo("   📥 Downloading docker-compose configuration...")
    try:
        result = _run_command(
            [
                "curl",
                "-fsSL",
                "-o",
                str(compose_file),
                AIRIS_GATEWAY["docker_compose_url"],
            ],
            capture_output=True,
            text=True,
            timeout=60,
        )
        if result.returncode != 0:
            click.echo(
                f"   ❌ Failed to download docker-compose file: {result.stderr}",
                err=True,
            )
            return False
    except Exception as e:
        click.echo(f"   ❌ Error downloading: {e}", err=True)
        return False

    # Download mcp-config.json (backend server definitions for the gateway)
    mcp_config_file = install_dir / "mcp-config.json"
    if not mcp_config_file.exists():
        click.echo("   📥 Downloading MCP server configuration...")
        try:
            result = _run_command(
                [
                    "curl",
                    "-fsSL",
                    "-o",
                    str(mcp_config_file),
                    AIRIS_GATEWAY["mcp_config_url"],
                ],
                capture_output=True,
                text=True,
                timeout=60,
            )
            if result.returncode != 0:
                click.echo(
                    f"   ⚠️  Failed to download mcp-config.json: {result.stderr}",
                    err=True,
                )
                # Create a minimal default config so the gateway can start
                import json

                default_config = {
                    "mcpServers": {
                        "memory": {
                            "command": "npx",
                            "args": ["-y", "@modelcontextprotocol/server-memory"],
                            "env": {},
                            "enabled": True,
                            "mode": "hot",
                            "description": "Session memory",
                        }
                    },
                    "log": {"level": "info"},
                }
                mcp_config_file.write_text(json.dumps(default_config, indent=2))
                click.echo("   ✅ Created minimal default mcp-config.json")
            else:
                # Disable servers that require containers not in docker-compose.dist.yml
                import json

                try:
                    config = json.loads(mcp_config_file.read_text())
                    servers_to_disable = ["airis-agent", "mindbase"]
                    changed = False
                    for server_name in servers_to_disable:
                        if server_name in config.get("mcpServers", {}):
                            config["mcpServers"][server_name]["enabled"] = False
                            changed = True
                    if changed:
                        mcp_config_file.write_text(json.dumps(config, indent=2))
                    click.echo("   ✅ MCP server configuration downloaded")
                except (json.JSONDecodeError, KeyError):
                    click.echo(
                        "   ⚠️  Could not parse mcp-config.json, using as-is",
                        err=True,
                    )
        except Exception as e:
            click.echo(f"   ❌ Error downloading mcp-config.json: {e}", err=True)
            # Create empty but valid config so Docker mount doesn't fail
            mcp_config_file.write_text('{"mcpServers": {}}')
    else:
        click.echo("   ✅ MCP server configuration already exists")

    # Create .env file if it doesn't exist
    env_file = install_dir / ".env"
    if not env_file.exists():
        click.echo("   📝 Creating .env file with default configuration...")
        workspace_dir = Path.home() / "github"
        env_content = f"""# AIRIS MCP Gateway Configuration
# Edit this file to customize your setup

# Workspace directory (host path mounted into containers)
HOST_WORKSPACE_DIR={workspace_dir}

# AIRIS mode (embedded = single-container gateway only)
AIRIS_MODE=embedded

# Mindbase URL (if using mindbase MCP server)
MINDBASE_URL=http://host.docker.internal:18003

# Tavily API key for web search (get from https://app.tavily.com)
TAVILY_API_KEY=
"""
        env_file.write_text(env_content)
        click.echo(f"   ✅ Created .env file at {env_file}")
        click.echo(
            f"   💡 Edit {env_file} to customize settings (e.g., add TAVILY_API_KEY)"
        )
    else:
        click.echo("   ✅ .env file already exists")

    # Start the gateway from the installation directory
    click.echo("   🐳 Starting AIRIS MCP Gateway containers...")
    try:
        result = _run_command(
            [
                "docker",
                "compose",
                "-f",
                str(compose_file),
                "--project-directory",
                str(install_dir),
                "up",
                "-d",
            ],
            capture_output=True,
            text=True,
            timeout=300,
        )
        if result.returncode != 0:
            click.echo(f"   ❌ Failed to start containers: {result.stderr}", err=True)
            return False
    except subprocess.TimeoutExpired:
        click.echo("   ❌ Timeout starting containers", err=True)
        return False

    click.echo("   ✅ Gateway containers started")

    # Wait for gateway to become healthy
    click.echo("   🔍 Checking gateway health...")
    import time

    gateway_healthy = False
    for attempt in range(1, 7):
        try:
            result = _run_command(
                ["curl", "-sf", "http://localhost:9400/health"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            if result.returncode == 0:
                click.echo("   ✅ Gateway is healthy")
                gateway_healthy = True
                break
        except Exception:
            pass

        if attempt < 6:
            click.echo(f"   ⏳ Waiting for gateway to start (attempt {attempt}/6)...")
            time.sleep(5)

    if not gateway_healthy:
        click.echo(
            "   ⚠️  Gateway may still be starting. Check with: curl http://localhost:9400/health",
            err=True,
        )

    # Register with Claude Code
    # SSE transport takes the URL directly (not via npx mcp-remote)
    click.echo("   📝 Registering with Claude Code...")
    registered = False
    try:
        cmd = [
            "claude",
            "mcp",
            "add",
            "--scope",
            "user",
            "--transport",
            "sse",
            AIRIS_GATEWAY["name"],
            AIRIS_GATEWAY["endpoint"],
        ]
        result = _run_command(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            registered = True
            click.echo("   ✅ Registered with Claude Code")
        elif "already exists" in (result.stderr or "").lower():
            # "Already exists" may be an entry with another address, or an entry
            # outside the user's settings: only the user's own entry counts.
            known, entry = read_user_mcp_entry(AIRIS_GATEWAY["name"])
            if not known:
                click.echo(
                    "   ❌ The existing registration could not be confirmed: "
                    "the user's Claude Code settings could not be read",
                    err=True,
                )
            elif entry is None:
                click.echo(
                    "   ❌ The gateway is not registered in the user's settings",
                    err=True,
                )
            elif (
                entry.get("type") == AIRIS_GATEWAY["transport"]
                and entry.get("url") == AIRIS_GATEWAY["endpoint"]
            ):
                registered = True
                click.echo("   ✅ Already registered with Claude Code")
            else:
                click.echo(
                    "   ❌ The existing registration has another address or transport "
                    f"(expected {AIRIS_GATEWAY['transport']} {AIRIS_GATEWAY['endpoint']})",
                    err=True,
                )
        else:
            click.echo(
                f"   ❌ The gateway is not registered: {result.stderr}", err=True
            )
    except Exception as e:
        click.echo(f"   ❌ The gateway is not registered: {e}", err=True)

    if not (gateway_healthy and registered):
        missing = []
        if not gateway_healthy:
            missing.append("not healthy (check: curl http://localhost:9400/health)")
        if not registered:
            missing.append("not registered with Claude Code")
        click.echo(f"\n❌ AIRIS MCP Gateway is {' and '.join(missing)}.", err=True)
        click.echo("   Run the same command again once it is fixed", err=True)
        return False

    click.echo("\n✅ AIRIS MCP Gateway installed successfully!")
    click.echo(f"\n📁 Installed to: {install_dir}")
    click.echo("\n📖 Next steps:")
    click.echo("   • Health check: curl http://localhost:9400/health")
    click.echo("   • Web UI: http://localhost:9400")
    click.echo(f"   • Manage: cd {install_dir} && docker compose logs -f")
    click.echo(f"   • Documentation: {AIRIS_GATEWAY['repository']}")
    return True


def _is_interactive() -> bool:
    return sys.stdin.isatty()


def check_prerequisites(
    selected_servers: Optional[List[str]] = None,
) -> Tuple[bool, List[str]]:
    """Check only selected requirements, before any selected installer runs."""
    selected = list(MCP_SERVERS) if selected_servers is None else selected_servers
    errors = []
    try:
        result = _run_command(
            ["claude", "--version"], capture_output=True, text=True, timeout=10
        )
        if result is None or result.returncode != 0:
            errors.append("Claude CLI not found - required for MCP server management")
    except (OSError, subprocess.SubprocessError):
        errors.append(
            "Claude CLI readiness failed - required for MCP server management"
        )

    node_min = 0
    needs_npx = False
    for name in selected:
        info: Dict = MCP_SERVERS.get(name, {})
        if info.get("command", "").startswith(("npx ", "npm ")):
            node_min = max(node_min, 18)
        needs_npx = needs_npx or info.get("command", "").startswith("npx ")
        node_min = max(
            node_min, info.get("requires_global_binary", {}).get("min_node_version", 0)
        )
    if node_min:
        try:
            if not check_node_version(node_min):
                errors.append(f"Node.js {node_min}+ required for selected npm servers")
        except (OSError, subprocess.SubprocessError):
            errors.append(f"Node.js {node_min}+ required for selected npm servers")
    try:
        if needs_npx and not check_binary_available("npx"):
            errors.append("npx/npm is required for selected npm servers")
        if "auggie" in selected:
            auggie: Dict = MCP_SERVERS["auggie"]
            requirement = auggie["requires_global_binary"]
            if not check_binary_available(
                requirement["binary"], requirement["version"]
            ) and not check_binary_available("npm"):
                errors.append("npm is required to acquire the selected Auggie binary")
    except (OSError, subprocess.SubprocessError):
        errors.append("Selected npm executable readiness failed")
    if "airis-mcp-gateway" in selected:
        try:
            if shutil.which("curl") is None:
                errors.append("curl is required for AIRIS MCP Gateway installation")
            if not check_docker_available():
                errors.append(
                    "Docker must be available and running for AIRIS MCP Gateway"
                )
        except (OSError, subprocess.SubprocessError):
            errors.append("Docker readiness failed for AIRIS MCP Gateway")
    return not errors, errors


def check_mcp_server_installed(server_name: str) -> bool:
    """True only when a server named exactly ``server_name`` is registered."""
    return _run_mcp_get(server_name) is not None


# A server or program name may come from a file (the plugin eval preconditions), and on
# Windows the command goes through `cmd /c`, which acts on `&`, `|`, `%` and the like in an
# argument. Used by `_run_mcp_get` and `check_binary_available`.
_SERVER_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")


def _run_mcp_get(server_name: str) -> Optional[str]:
    """Return the raw stdout of ``claude mcp get <name>``, or ``None``.

    ``claude mcp get`` is an EXACT-name lookup, so a non-``None`` return means a server named
    exactly ``server_name`` is registered. ``None`` means it is not registered (non-zero exit)
    or the command could not be run. :func:`check_mcp_server_installed` is this same lookup.
    A name with any character outside letters, digits, ``_``, ``.`` and ``-`` is never put
    into a command: it counts as not registered.
    """
    if not isinstance(server_name, str) or not _SERVER_NAME.fullmatch(server_name):
        return None
    try:
        result = _run_command(
            ["claude", "mcp", "get", server_name],
            capture_output=True,
            text=True,
            timeout=60,
        )
    except (subprocess.TimeoutExpired, subprocess.SubprocessError):
        return None

    if result is None or result.returncode != 0:
        return None
    return result.stdout or None


def _parse_mcp_get_command(output: str) -> Optional[str]:
    """Normalize the ``Command:`` / ``Args:`` lines of ``claude mcp get`` into a single
    ``"<command> <args>"`` string, e.g. ``"npx -y tavily-mcp@0.2.22"``.

    Returns ``None`` when no ``Command:`` line is present, OR when the ``Args:`` line has
    malformed/unbalanced quoting (``shlex.split`` raising ``ValueError``). The ValueError is
    swallowed deliberately: an unparseable registration must be treated as "cannot confirm
    up-to-date" and re-registered, never crash the install.
    """
    command_word: Optional[str] = None
    args_str = ""
    for line in output.splitlines():
        stripped = line.strip()
        if stripped.startswith("Command:"):
            command_word = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("Args:"):
            args_str = stripped.split(":", 1)[1].strip()

    if not command_word:
        return None

    try:
        tokens = [command_word] + (shlex.split(args_str) if args_str else [])
    except ValueError:
        return None
    return " ".join(tokens)


def _parse_mcp_get_url(output: str) -> Optional[str]:
    """Return the ``URL:`` line of ``claude mcp get`` for an HTTP server, or ``None``."""
    for line in output.splitlines():
        stripped = line.strip()
        if stripped.startswith("URL:"):
            return stripped.split(":", 1)[1].strip() or None
    return None


def _parse_mcp_get_headers(output: str) -> Dict[str, str]:
    """Return the ``Headers:`` block of ``claude mcp get`` as ``{name: value}``."""
    headers: Dict[str, str] = {}
    in_headers = False
    for line in output.splitlines():
        stripped = line.strip()
        if stripped == "Headers:":
            in_headers = True
        elif in_headers:
            if not stripped or ":" not in stripped:
                break
            name, value = stripped.split(":", 1)
            headers[name.strip()] = value.strip()
    return headers


def _http_signature(url: str, headers: Dict[str, str]) -> str:
    """One comparable string for an HTTP registration: the URL, then sorted headers."""
    pairs = (f"{name}: {value}" for name, value in sorted(headers.items()))
    return " ".join([url, *pairs])


_SHOWN_PROGRAM = re.compile(r"[A-Za-z0-9_.-]{1,20}")
_SHOWN_VERSION = re.compile(r"[0-9][A-Za-z0-9.+-]{0,19}")
_SHOWN_REFERENCE = re.compile(r"(?:[A-Za-z0-9_-]*=)?\$\{[A-Za-z0-9_]+\}")
_SHOWN_HEADER_REFERENCE = re.compile(r"(?:Bearer )?\$\{[A-Za-z0-9_]+\}")
_SHOWN_HEADER_NAME = re.compile(r"[A-Za-z0-9-]{1,20}")
_SHOWN_HOST = re.compile(r"[A-Za-z0-9.-]{1,64}")
_SHOWN_IPV6_HOST = re.compile(r"[0-9A-Fa-f:.]{2,45}")
_HIDDEN = "***"


def _package_and_version(word: str) -> Tuple[str, Optional[str]]:
    """Split ``name@version`` at the last ``@`` that is not the first character."""
    at = word.rfind("@")
    return (word[:at], word[at + 1 :]) if at > 0 else (word, None)


def _older_registration_text(
    server_info: Dict, registered_output: str, expected_command: str
) -> str:
    """Text of an older registration that is safe to print in the re-register line.

    A person may have typed a key into the older entry (an argument, a header value, a
    part of the address). So a part of it is shown only when the installer recognises it;
    every other part is printed as ``***``, whatever it looks like:

    - the program, when it is the installer's own program or a short plain name (letters,
      digits, ``_``, ``.``, ``-``; at most 20 characters);
    - a word the installer's own registration also holds;
    - a package of the installer's own registration (the part before the version of one
      of its words; the program and words that start with ``-`` are not packages), alone
      or with a version that is ``latest`` or a short plain version (starts with a digit;
      only letters, digits, ``.``, ``+``, ``-``; at most 20 characters);
    - a ``${NAME}`` reference (NAME made only of letters, digits and ``_``), alone or
      after ``name=`` (name made only of letters, digits, ``_`` and ``-``);
    - for an http server: the address when it is the installer's own, otherwise only its
      scheme (``http`` or ``https``), host and port, and only when the host is a plain
      name (letters, digits, ``.``, ``-``; at most 64 characters) or an IPv6 address
      (shown in square brackets), else ``***``; a header name that is the installer's
      own or a short plain name (letters, digits, ``-``; at most 20 characters); a
      header value that is the installer's own or such a ``${NAME}`` reference, alone
      or after ``Bearer ``.

    A package under another name is therefore shown as ``***``. Known limit: the place
    and the form of a part decide, not its meaning. So a typed key that stands in one
    of these places and has the form described there is still shown, for example in
    place of the program name, of the version of a package the installer knows, of the
    host of another address or of a header name.
    """
    if server_info["transport"] == "http":
        url = _parse_mcp_get_url(registered_output)
        if not url:
            return "<unparseable registration>"
        if url != server_info["url"]:
            try:
                parts = urlsplit(url)
                host = parts.hostname or ""
                port = f":{parts.port}" if parts.port else ""
                if parts.scheme not in ("http", "https"):
                    url = _HIDDEN
                elif _SHOWN_HOST.fullmatch(host):
                    url = f"{parts.scheme}://{host}{port}"
                elif _SHOWN_IPV6_HOST.fullmatch(host):
                    url = f"{parts.scheme}://[{host}]{port}"
                else:
                    url = _HIDDEN
            except ValueError:
                url = _HIDDEN
        expected_headers = server_info.get("headers", {})
        # Pairs, not a dict: two hidden names must not fold into one entry.
        pairs = sorted(
            (
                name
                if name in expected_headers or _SHOWN_HEADER_NAME.fullmatch(name)
                else _HIDDEN,
                value
                if value == expected_headers.get(name)
                or _SHOWN_HEADER_REFERENCE.fullmatch(value)
                else _HIDDEN,
            )
            for name, value in _parse_mcp_get_headers(registered_output).items()
        )
        return " ".join([url, *(f"{name}: {value}" for name, value in pairs)])

    registered = _parse_mcp_get_command(registered_output)
    if registered is None:
        return "<unparseable registration>"
    program, *words = registered.split(" ")
    expected = expected_command.split(" ")
    packages = {
        _package_and_version(word)[0]
        for word in expected[1:]
        if not word.startswith("-")
    }

    def shown(word: str) -> str:
        if word in expected or _SHOWN_REFERENCE.fullmatch(word):
            return word
        package, version = _package_and_version(word)
        if package in packages and (
            version is None or version == "latest" or _SHOWN_VERSION.fullmatch(version)
        ):
            return word
        return _HIDDEN

    first = (
        program
        if program == expected[0] or _SHOWN_PROGRAM.fullmatch(program)
        else _HIDDEN
    )
    return " ".join([first, *map(shown, words)])


def _parse_mcp_get_scope(output: str) -> Optional[str]:
    """Normalize the ``Scope:`` line of ``claude mcp get`` into ``local`` | ``user`` |
    ``project``, or ``None`` when absent/unrecognized.

    Used to target a re-register's ``claude mcp remove`` at the scope where the server
    actually lives — never the (possibly different, possibly empty) install-target scope.
    """
    for line in output.splitlines():
        stripped = line.strip()
        if stripped.startswith("Scope:"):
            words = stripped.split(":", 1)[1].strip().lower().split()
            first = words[0] if words else ""
            return first if first in ("local", "user", "project") else None
    return None


def get_registered_mcp_command(server_name: str) -> Optional[str]:
    """Return the normalized ``command + args`` string of a registered MCP server.

    Thin wrapper over ``claude mcp get`` parsing. Returns ``None`` when the server is not
    registered OR its registration cannot be parsed (including malformed quoting). Callers
    MUST treat ``None`` as "cannot confirm up-to-date" and reconcile — never as a match (fail
    toward correctness, never toward a silent stale skip).
    """
    output = _run_mcp_get(server_name)
    if output is None:
        return None
    return _parse_mcp_get_command(output)


def _missing_key_text(api_key_env: str, older: bool) -> Optional[str]:
    """Why a keyed server cannot be registered now, or ``None`` when it can.

    The key itself is never read into a command: the registration holds the text
    ``NAME=${NAME}``, which only works while ``NAME`` is set where Claude Code starts.
    """
    if not ENV_REFERENCE_PROVEN:
        return "cannot register this server without exposing its key"
    if os.environ.get(api_key_env):
        return None
    state = "kept the existing older registration" if older else "not installed"
    if platform.system() == "Windows":  # neither Windows shell knows `export`
        # No `<` or `>` in these lines: cmd.exe reads them as redirection.
        hint = (
            f"cmd.exe:    set {api_key_env}=your-api-key-here\n"
            f'PowerShell: $env:{api_key_env} = "your-api-key-here"'
        )
    else:
        hint = f'export {api_key_env}="<your key>"'
    return f"{state}: {api_key_env} is not set\n{hint}"


def _echo_missing_key(text: str, dry_run: bool) -> None:
    first, _, rest = text.partition("\n")
    prefix = "[DRY RUN] A real run would report: " if dry_run else "❌ "
    click.echo(f"   {prefix}{first}", err=not dry_run)
    if rest:
        click.echo(rest, err=not dry_run)  # the hint lines start at column 0


def _old_key_state(
    server_name: str, api_key_env: str, registered_scope: Optional[str]
) -> str:
    """``typed``, ``none`` or ``unknown`` for the key of an older entry; never its value."""
    if registered_scope != "user":
        return "unknown"
    known, entry = read_user_mcp_entry(server_name)
    if not known or entry is None:
        return "unknown"
    if "env" not in entry:
        return "none"
    env = entry["env"]
    if not isinstance(env, dict):
        return "unknown"
    if api_key_env not in env:
        return "none"
    value = env[api_key_env]
    if not isinstance(value, str):
        return "unknown"
    if value in ("", f"${{{api_key_env}}}"):
        return "none"
    return "unknown" if value.startswith("${") else "typed"


def read_user_mcp_servers() -> tuple[bool, dict]:
    """The top-level user ``mcpServers`` object; False means lookup is unknown."""

    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result

    try:
        config_dir = os.environ.get("CLAUDE_CONFIG_DIR")
        if config_dir == "":
            return False, {}
        path = (
            Path(config_dir).expanduser() if config_dir is not None else Path.home()
        ) / ".claude.json"
        try:
            root = json.loads(
                path.read_text(encoding="utf-8"), object_pairs_hook=unique_object
            )
        except FileNotFoundError:
            return (False, {}) if path.is_symlink() else (True, {})
        if not isinstance(root, dict):
            return False, {}
        servers = root.get("mcpServers", {})
        if not isinstance(servers, dict):
            return False, {}
        return True, servers
    except (OSError, ValueError, RuntimeError):
        # Never include file contents or exception text: either may contain keys.
        return False, {}


def read_user_mcp_entry(server_name: str) -> tuple[bool, dict | None]:
    """Read ONLY the exact top-level user entry; False means lookup is unknown.

    Unscoped `mcp get` can return a shadowing local/project entry and its text
    loses JSON fields. Keep existing legacy lookup behavior for other servers.
    No writer lives here: all mutations go through the scoped Claude CLI.
    """
    known, servers = read_user_mcp_servers()
    if not known:
        return False, None
    if server_name not in servers:
        return True, None
    entry = servers[server_name]
    return (True, entry) if isinstance(entry, dict) else (False, None)


def _run_registration_command(cmd: list[str]) -> bool:
    """Do not expose Claude output/exception argv, which can contain old secrets."""
    try:
        result = _run_command(cmd, capture_output=True, text=True, timeout=60)
        return result is not None and result.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def _bounded(argv: list[str], timeout: float, *, capture: bool) -> tuple[int, str]:
    """Run ``argv`` directly (no shell) in its own session; kill the group on timeout.

    stderr is always discarded; stdout is returned only when ``capture`` is true.
    Raises ``subprocess.TimeoutExpired`` after the process group is killed.
    """
    process = subprocess.Popen(
        argv,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE if capture else subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        text=True,
        errors="replace",
        start_new_session=True,
    )
    try:
        out, _ = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            process.kill()
        try:
            process.communicate(timeout=2)
        except subprocess.TimeoutExpired:
            pass
        raise
    return process.returncode, out or ""


def _exec_claude(argv: list[str], timeout: float) -> int:
    """Run ``claude`` bounded; output is discarded because it can contain old secrets."""
    return _bounded(argv, timeout, capture=False)[0]


def _run_argv(argv: list[str], timeout: float) -> tuple[int, str]:
    """Bounded argv runner that returns ``(returncode, stdout)``, e.g. ``--version``."""
    return _bounded(argv, timeout, capture=True)


def _remove_exact_user_entry(
    name: str,
    matcher,
    *,
    deadline: float | None = None,
    per_call_timeout: float = 10.0,
) -> str:
    """Remove the user-scope entry ``name`` only while ``matcher(entry)`` is true.

    The entry is re-read and re-matched right before ``claude mcp remove`` and read
    again afterwards. Returns one of: removed, absent, changed (no longer matches
    before removal; kept), replaced (a different shape appeared after removal; kept),
    unverified, unknown (lookup failed), timeout, failed, skipped (``deadline`` hit,
    a ``time.monotonic()`` value). Nothing is ever retried.
    """
    known, entry = read_user_mcp_entry(name)
    if not known:
        return "unknown"
    if entry is None:
        return "absent"
    if not matcher(entry):
        return "changed"
    timeout = per_call_timeout
    if deadline is not None:
        timeout = min(timeout, deadline - time.monotonic())
        if timeout <= 0:
            return "skipped"
    try:
        returncode = _exec_claude(
            ["claude", "mcp", "remove", name, "--scope", "user"], timeout
        )
    except subprocess.TimeoutExpired:
        return "timeout"
    except OSError:
        return "failed"
    if returncode != 0:
        return "failed"
    known, after = read_user_mcp_entry(name)
    if not known:
        return "unverified"
    if after is None:
        return "removed"
    return "unverified" if matcher(after) else "replaced"


_CODEGRAPH_ENV_KEYS = {
    "CODEGRAPH_TELEMETRY",
    "CODEGRAPH_NO_UPDATE_CHECK",
    "CODEGRAPH_MCP_TOOLS",
}
_CODEGRAPH_REMOVE = "claude mcp remove codegraph --scope user"


def _codegraph_entry(command: Path) -> dict:
    """The exact user-scope entry (spec 2.4); the tool list comes from MCP_TOOLS."""
    return {
        "type": "stdio",
        "command": str(command),
        "args": ["serve", "--mcp"],
        "alwaysLoad": True,
        "env": {
            "CODEGRAPH_TELEMETRY": "0",
            "CODEGRAPH_NO_UPDATE_CHECK": "1",
            "CODEGRAPH_MCP_TOOLS": install_codegraph.MCP_TOOLS,
        },
    }


def _codegraph_entry_kind(entry: dict, expected: dict) -> str:
    """equal | owned (only fields IronClaude writes, so safe to replace) | user."""
    if entry == expected:
        return "equal"
    env = entry.get("env", {})
    owned = (
        set(entry) <= set(expected)
        and entry.get("type", "stdio") == "stdio"
        and entry.get("args") == ["serve", "--mcp"]
        and isinstance(entry.get("command"), str)
        and isinstance(env, dict)
        and set(env) <= _CODEGRAPH_ENV_KEYS
    )
    return "owned" if owned else "user"


def _claude_user_entry_cmd(*args: str) -> bool:
    """One bounded ``claude mcp`` call; no output or exception text is kept."""
    try:
        return _exec_claude(["claude", "mcp", *args, "--scope", "user"], 60) == 0
    except (OSError, subprocess.SubprocessError):
        return False


def _add_user_entry(name: str, entry: dict) -> bool:
    return _claude_user_entry_cmd("add-json", name, json.dumps(entry))


def _restore_user_entry(name: str, previous: dict, attempted: dict) -> bool:
    known, current = read_user_mcp_entry(name)
    if not known:
        return False
    if current == previous:
        return True
    if current is not None:
        # A timed-out add may have written our entry. Do not overwrite a third
        # party's concurrent edit when its contents cannot be attributed to us.
        if current != attempted or not _claude_user_entry_cmd("remove", name):
            return False
    if not _add_user_entry(name, previous):
        return False
    known, current = read_user_mcp_entry(name)
    return known and current == previous


def install_codegraph_mcp(
    *, scope: str = "user", dry_run: bool = False
) -> tuple[bool, str]:
    """Required install phase: reuse or download the pinned codegraph, then register it."""
    if scope != "user":
        return False, "codegraph is registered at user scope only; use --scope user."
    if dry_run:
        return (
            True,
            f"[DRY RUN] Would reuse a codegraph {install_codegraph.VERSION} found on "
            f"PATH or in ~/.local/bin, otherwise download the pinned "
            f"{install_codegraph.TAG} release for this platform and verify its "
            "SHA-256, then ensure the exact user-scope registration "
            "(claude mcp add-json codegraph ... --scope user). No changes made.",
        )
    try:
        code, _ = _run_argv(["claude", "--version"], 10)
    except (OSError, subprocess.SubprocessError):
        code = 1
    if code != 0:
        return (
            False,
            "Prerequisites: Claude CLI is unavailable; codegraph discovery and "
            "download were not started. Install Claude Code, then rerun "
            "superclaude install.",
        )

    ok, message, launcher = install_codegraph.acquire(_run_argv)
    if not ok or launcher is None:
        return False, message
    click.echo(message)

    known, previous = read_user_mcp_entry("codegraph")
    if not known:
        return (
            False,
            "Registration lookup failed: cannot read the exact user entry from "
            "~/.claude.json; no registration change was attempted.",
        )
    expected = _codegraph_entry(launcher)
    done = (
        f"Registration: exact user stdio entry verified (codegraph "
        f"{install_codegraph.VERSION} at {launcher}). Restart Claude sessions to "
        "load it; no indexing or live MCP handshake was performed."
    )
    kind = "absent" if previous is None else _codegraph_entry_kind(previous, expected)
    if kind == "user":
        if shutil.which(str(previous.get("command", ""))):
            return (
                True,
                "user-managed codegraph entry kept; to let IronClaude manage it "
                f"run: {_CODEGRAPH_REMOVE}",
            )
        return (
            False,
            "Registration: the user-managed codegraph entry points at a command "
            f"that does not run, so it was not replaced. Remove it with "
            f"`{_CODEGRAPH_REMOVE}` and rerun superclaude install.",
        )
    if kind == "equal":
        _prune(launcher)
        return True, done
    if kind == "owned":
        removed = _remove_exact_user_entry("codegraph", lambda e: e == previous)
        if removed not in ("removed", "absent"):
            if removed in ("timeout", "failed", "unverified") and _restore_user_entry(
                "codegraph", previous, previous
            ):
                return (
                    False,
                    "Registration removal failed; previous user registration is "
                    "intact. No replacement was attempted.",
                )
            return (
                False,
                f"Registration removal {removed}; user registration may be partial "
                "or was changed by someone else. Inspect it before retrying.",
            )
    added = _add_user_entry("codegraph", expected)
    known, current = read_user_mcp_entry("codegraph")
    if added and known and current == expected:
        _prune(launcher)
        return True, done
    failure = "Registration verification failed" if added else "Registration add failed"
    if previous is not None:
        if _restore_user_entry("codegraph", previous, expected):
            return (
                False,
                f"{failure}; previous user registration restored. Retry the installation.",
            )
        return (
            False,
            f"{failure}; restoration failed. User registration may be partial; "
            "inspect it before retrying.",
        )
    return (
        False,
        f"{failure}; user registration may be partial. Inspect it before retrying.",
    )


def codegraph_ready() -> tuple[bool, str]:
    """Read-only: is codegraph registered and usable, so Serena may be retired?

    Shared by ``install``, ``install --list`` and ``doctor``. Returns
    ``(ready, reason)``; the reason says why not when ``ready`` is false.
    """
    known, entry = read_user_mcp_entry("codegraph")
    if not known:
        return False, "cannot read the user MCP configuration"
    if entry is None:
        return False, "codegraph is not registered"
    state, path, _ = install_codegraph.inspect_binary(_run_argv)
    expected = _codegraph_entry(path or Path("/missing/codegraph"))
    kind = _codegraph_entry_kind(entry, expected)
    if kind == "equal":
        return True, ""
    command = entry.get("command")
    if kind == "owned":
        if isinstance(command, str) and install_codegraph.reports_pinned_version(
            _run_argv, Path(command)
        ):
            return True, ""
        return (
            False,
            f"the registered codegraph does not print {install_codegraph.VERSION}",
        )
    if isinstance(command, str) and shutil.which(command):
        return True, ""  # user-managed: the user chose it, any version
    return False, "the user-managed codegraph entry's command does not run"


def codegraph_ready_line() -> str:
    ready, reason = codegraph_ready()
    return "Ready for Serena retirement: " + ("yes" if ready else f"no ({reason})")


def codegraph_list_lines() -> list[str]:
    """Read-only ``install --list`` block: no download, no ``claude mcp`` call."""
    state, path, version = install_codegraph.inspect_binary(_run_argv)
    if state == "ok":
        executable = f"{path} ({version})"
    elif state == "mismatch":
        executable = f"version mismatch at {path} ({version})"
    else:
        executable = "missing"

    owned = install_codegraph.owned_paths()
    if owned:
        owner = "owned (receipt) " + ", ".join(owned)
        if path is not None and not any(str(path).startswith(d) for d in owned):
            owner += f"; external: {path}, not owned"
    elif path is not None:
        owner = f"external: {path}, not owned"
    else:
        owner = "none"

    known, entry = read_user_mcp_entry("codegraph")
    if not known:
        registration = "unknown (read/parse failure)"
    elif entry is None:
        registration = "absent"
    else:
        kind = _codegraph_entry_kind(
            entry, _codegraph_entry(path or Path("/missing/codegraph"))
        )
        registration = {
            "equal": "matches",
            "owned": "owned but stale",
            "user": "user-managed",
        }[kind]
    return [
        f"codegraph MCP (pinned {install_codegraph.TAG}; user scope):",
        f"   Executable: {executable}",
        f"   Owner: {owner}",
        f"   User registration: {registration}",
        f"   {codegraph_ready_line()}",
    ]


def _prune(launcher: Path) -> None:
    """Best-effort cleanup of older owned version dirs after a verified registration."""
    try:
        install_codegraph.prune_old_versions(launcher)
    except OSError:
        pass


def install_mcp_server(
    server_info: Dict, scope: str = "user", dry_run: bool = False
) -> bool:
    """
    Install a single MCP server using modern Claude Code API.

    Args:
        server_info: Server configuration dictionary
        scope: Installation scope (local, project, user)
        dry_run: If True, only show what would be done

    Returns:
        True if successful, False otherwise
    """
    server_name = server_info["name"]
    if server_name == "codegraph":
        success, message = install_codegraph_mcp(scope=scope, dry_run=dry_run)
        click.echo(message, err=not success)
        return success
    transport = server_info["transport"]
    command = server_info.get("command")
    api_key_env = server_info.get("api_key_env")
    removed_old = False  # an older registration was removed and is being replaced
    old_key = "none"  # what that older entry held for the key: typed | none | unknown

    click.echo(f"📦 Installing MCP server: {server_name}")

    # Validate global executables before registration reconciliation so a matching
    # Claude MCP command cannot hide an outdated binary behind it.
    if "requires_global_binary" in server_info and not ensure_global_binary(
        server_info["requires_global_binary"], dry_run
    ):
        return False

    # Check if already installed — and, if so, reconcile version/command drift instead of
    # blindly skipping. A name-only short-circuit silently strands users on a stale pin when
    # the registry version is bumped (e.g. tavily-mcp 0.1.2 -> 0.2.22).
    #
    # check_mcp_server_installed() is the EXACT-name lookup `claude mcp get`. The second lookup
    # reads the entry itself, and we reconcile ONLY the precise server it returns — removing it
    # from the scope where it actually lives, never a different (possibly empty) scope that
    # would fail the install.
    if check_mcp_server_installed(server_name):
        registered_output = _run_mcp_get(server_name)
        if registered_output is None:
            # The entry went away between the two lookups (or the second one could not run).
            # Nothing of ours to remove — fall through and install fresh.
            click.echo(
                f"   ℹ️  No exact '{server_name}' registration to reconcile; installing fresh."
            )
        else:
            if transport == "http":
                expected_command = _http_signature(
                    server_info["url"], server_info.get("headers", {})
                )
                registered_url = _parse_mcp_get_url(registered_output)
                registered_command = (
                    _http_signature(
                        registered_url, _parse_mcp_get_headers(registered_output)
                    )
                    if registered_url
                    else None
                )
            else:
                expected_command = " ".join(shlex.split(command))
                registered_command = _parse_mcp_get_command(registered_output)
            if (
                registered_command is not None
                and registered_command == expected_command
            ):
                click.echo(f"   ✅ Already installed and up to date: {server_name}")
                return True

            # A keyed server is replaced only when its variable is set: otherwise the older
            # registration would be removed and nothing working put in its place.
            if api_key_env:
                missing_key = _missing_key_text(api_key_env, older=True)
                if missing_key:
                    _echo_missing_key(missing_key, dry_run)
                    return dry_run  # a dry run has reported it; a real run fails

            # Drift (version/command change) or an unparseable registration -> re-register.
            registered_scope = _parse_mcp_get_scope(registered_output)
            old_display = _older_registration_text(
                server_info, registered_output, expected_command
            )
            click.echo(
                f"   ♻️  Re-registering {server_name}: {old_display} → {expected_command}"
            )
            if dry_run:
                click.echo(
                    f"   [DRY RUN] Would re-register {server_name} "
                    f"({old_display} → {expected_command})"
                )
                return True

            # Remove from the scope where the server actually lives (parsed from
            # `claude mcp get`), NOT the install-target scope — the two can differ, and a
            # remove aimed at the wrong scope would fail and abort the install. When the scope
            # is unknown, omit --scope so the CLI removes it from whichever scope it exists in.
            if api_key_env:
                # Read before the removal: afterwards the older entry is gone.
                old_key = _old_key_state(server_name, api_key_env, registered_scope)
            remove_cmd = ["claude", "mcp", "remove", server_name]
            if registered_scope is not None and registered_scope != "local":
                remove_cmd.extend(["--scope", registered_scope])
            remove_result = _run_command(
                remove_cmd, capture_output=True, text=True, timeout=60
            )
            if remove_result is None or remove_result.returncode != 0:
                stderr = (
                    remove_result.stderr.strip()
                    if remove_result is not None and remove_result.stderr
                    else "unknown error"
                )
                click.echo(
                    f"   ❌ Could not remove stale {server_name} before re-register: {stderr}",
                    err=True,
                )
                return False
            removed_old = True
            # Fall through to the normal install path below to re-add at the expected version.

    # A keyed server is registered by reference: the command holds the text NAME=${NAME},
    # never the key, and nothing is registered while the variable is unset.
    env_args = []
    secret_env_names = set()  # env var names whose values must be masked in echoes (M1)
    if api_key_env:
        secret_env_names.add(api_key_env)
        if not removed_old:  # a fresh install; an older entry was checked above
            missing_key = _missing_key_text(api_key_env, older=False)
            if missing_key:
                _echo_missing_key(missing_key, dry_run)
                return dry_run  # a dry run has reported it; a real run fails
        env_args = ["-e", f"{api_key_env}=${{{api_key_env}}}"]

    # Inject server-level DEFAULT_PARAMETERS as a repeatable -e pair (M1).
    # Compact JSON (no spaces) keeps the value a single argv token; not a secret,
    # so it is shown in full in echoed commands.
    if "default_parameters" in server_info:
        default_params_json = json.dumps(
            server_info["default_parameters"], separators=(",", ":")
        )
        env_args.extend(["-e", f"DEFAULT_PARAMETERS={default_params_json}"])

    # Build installation command using modern Claude Code API
    # Format: claude mcp add [--transport <transport>] [--scope <scope>] <name> [-e KEY=VALUE]... -- <command>
    # NOTE: <name> must precede `-e` flags. The Claude CLI's `-e` is repeatable per env var
    # and positional binding requires the server name first; placing `-e` before <name>
    # causes the next positional to be parsed as a malformed env spec.

    cmd = ["claude", "mcp", "add", "--transport", transport]

    # Add scope if not default
    if scope != "local":
        cmd.extend(["--scope", scope])

    # Add server name BEFORE env flags (CLI grammar requirement)
    cmd.append(server_name)

    # Add environment variables if any (each as `-e KEY=VALUE`, repeatable)
    if env_args:
        cmd.extend(env_args)

    if transport == "http":
        # `--header` takes several values, so it must come after the URL.
        cmd.append(server_info["url"])
        for header, value in server_info.get("headers", {}).items():
            cmd.extend(["--header", f"{header}: {value}"])
    else:
        # Add separator
        cmd.append("--")

        # Add server command (split into parts)
        cmd.extend(shlex.split(command))

    # Build a display-safe command that masks secret env values (e.g. the API key)
    # while leaving non-secret tokens like DEFAULT_PARAMETERS visible in full (M1).
    def _mask_secret(token: str) -> str:
        if "=" in token:
            key = token.split("=", 1)[0]
            if key in secret_env_names:
                return f"{key}=***"
        return token

    display_cmd = " ".join(_mask_secret(tok) for tok in cmd)

    if dry_run:
        click.echo(f"   [DRY RUN] Would run: {display_cmd}")
        return True

    gone = (
        "; the old registration is gone; run the command again" if removed_old else ""
    )
    try:
        click.echo(f"   Running: {display_cmd}")
        result = _run_command(cmd, capture_output=True, text=True, timeout=120)

        if result.returncode == 0:
            click.echo(f"   ✅ Successfully installed: {server_name}")
            if api_key_env:
                replaced = (
                    f"the stored key was replaced by a reference to {api_key_env}"
                )
                if removed_old and old_key == "typed":
                    click.echo(f"   🔑 {replaced}")
                elif removed_old and old_key == "unknown":
                    click.echo(
                        f"   🔑 if the older registration held a typed key, {replaced}"
                    )
                click.echo(
                    f"   🔑 keep {api_key_env} exported wherever Claude Code starts"
                )
            if "post_install_message" in server_info:
                click.echo(server_info["post_install_message"])
            return True
        else:
            error_msg = result.stderr.strip() if result.stderr else "Unknown error"
            click.echo(
                f"   ❌ Failed to install {server_name}: {error_msg}{gone}", err=True
            )
            return False

    except subprocess.TimeoutExpired:
        click.echo(f"   ❌ Timeout installing {server_name}{gone}", err=True)
        return False
    except Exception as e:
        click.echo(f"   ❌ Error installing {server_name}: {e}{gone}", err=True)
        return False


def list_available_servers():
    """List all available MCP servers."""
    click.echo("📋 Available MCP Servers:\n")

    # Show gateway option first
    click.echo("   ┌─────────────────────────────────────────────────────────────┐")
    click.echo("   │  🚀 AIRIS MCP Gateway (Recommended)                         │")
    gateway_installed = check_mcp_server_installed("airis-mcp-gateway")
    gateway_status = "✅ installed" if gateway_installed else "⬜ not installed"
    click.echo(f"   │     Status: {gateway_status:40} │")
    click.echo("   │     60+ tools, 98% token reduction, Web UI                  │")
    click.echo("   │     Install: superclaude mcp --servers airis-mcp-gateway    │")
    click.echo("   └─────────────────────────────────────────────────────────────┘")
    click.echo()
    click.echo("   Individual Servers (legacy):\n")

    for server_key, server_info in MCP_SERVERS.items():
        name = server_info["name"]
        description = server_info["description"]
        api_key_note = ""

        if "api_key_env" in server_info:
            api_key_note = f" (requires {server_info['api_key_env']})"

        # Check if installed
        is_installed = check_mcp_server_installed(name)
        status = "✅ installed" if is_installed else "⬜ not installed"

        click.echo(f"   {name:25} {status}")
        click.echo(f"      {description}{api_key_note}")
        click.echo()

    click.echo(
        f"Total: {len(MCP_SERVERS)} individual servers + AIRIS Gateway available"
    )


def _show_mcp_install_choices() -> None:
    click.echo("g. AIRIS MCP Gateway (recommended): airis-mcp-gateway; requires Docker")
    for index, (name, info) in enumerate(MCP_SERVERS.items(), 1):
        key_note = f" (requires {info['api_key_env']})" if "api_key_env" in info else ""
        click.echo(f"{index}. {name}: {info['description']}{key_note}")
    click.echo("0. Install all individual servers (except opt-in ones such as litellm)")


def install_mcp_servers(
    selected_servers: Optional[List[str]] = None,
    scope: str = "user",
    dry_run: bool = False,
    use_gateway: Optional[bool] = None,
) -> Tuple[bool, str]:
    """Validate the whole selection, then install it.

    Dry-run never enters prerequisite/mutation paths.
    """
    if scope not in {"local", "project", "user"}:
        return False, "Invalid MCP scope"
    selected = list(dict.fromkeys(selected_servers or []))
    if not selected and use_gateway is True:
        selected = ["airis-mcp-gateway"]
    if not selected:
        if dry_run:
            click.echo("1. Install MCP servers (default)\n2. Cancel")
            _show_mcp_install_choices()
            return (
                True,
                "[DRY RUN] Available choices only; select servers explicitly to preview an operation.",
            )
        if not _is_interactive():
            return (
                False,
                "Explicit server selection is required; use --servers.",
            )
        click.echo("1. Install MCP servers (default)\n2. Cancel")
        action = click.prompt("Action", default="1", type=click.Choice(["1", "2"]))
        if action == "2":
            return True, "Cancelled; no changes made."
        _show_mcp_install_choices()
        choice = (
            click.prompt(
                "Select g for gateway, 0 for all, or comma-separated numbers",
                default="g",
            )
            .strip()
            .lower()
        )
        if choice == "g":
            selected = ["airis-mcp-gateway"]
        elif choice == "0":
            selected = [
                name
                for name, info in MCP_SERVERS.items()
                if not info.get("opt_in_only")
            ]
        else:
            try:
                indices = [int(value.strip()) for value in choice.split(",")]
                names = list(MCP_SERVERS)
                if not indices or any(
                    index < 1 or index > len(names) for index in indices
                ):
                    return False, "Invalid selection; no changes made."
                selected = list(dict.fromkeys(names[index - 1] for index in indices))
            except ValueError:
                return False, "Invalid selection; no changes made."
    unknown = [
        name
        for name in selected
        if name != "airis-mcp-gateway" and name not in MCP_SERVERS
    ]
    if unknown:
        return False, "Unknown MCP server selection: " + ", ".join(unknown)

    if not dry_run:
        ready, errors = check_prerequisites(selected)
        if not ready:
            return False, "Prerequisites not met:\n" + "\n".join(errors)
    completed = 0
    failed = []
    for name in selected:
        try:
            if name == "airis-mcp-gateway":
                success = install_airis_gateway(dry_run)
            else:
                success = install_mcp_server(MCP_SERVERS[name], scope, dry_run)
        except (OSError, subprocess.SubprocessError):
            click.echo(
                f"Process error while handling {name}; inspect its installation state before retrying.",
                err=True,
            )
            success = False
        if success:
            completed += 1
        else:
            failed.append(name)
    label = "previewed" if dry_run else "installed"
    if failed:
        return (
            False,
            f"Partially completed: {completed}/{len(selected)} {label}. Failed servers: {', '.join(failed)}",
        )
    return True, f"Successfully {label} {completed} MCP server(s)."
