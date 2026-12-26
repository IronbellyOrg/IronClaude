"""The MCP setup reports what really happened (issue 1766, part 05).

No test here uses the network, Docker or the real ``claude`` program.
"""

import json
import subprocess
import sys
import time

import pytest

from superclaude.cli import install_mcp

GATEWAY = install_mcp.AIRIS_GATEWAY["name"]
GOOD_ENTRY = {"type": "sse", "url": "http://localhost:9400/sse"}
ALREADY = f"MCP server {GATEWAY} already exists in user config"


@pytest.fixture(autouse=True)
def throwaway_home(tmp_path, monkeypatch):
    home = tmp_path / "home"
    config = tmp_path / "config"
    home.mkdir()
    config.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(config))
    monkeypatch.delenv("TAVILY_API_KEY", raising=False)
    monkeypatch.delenv("MORPH_API_KEY", raising=False)
    return config


def write_user_settings(config, text):
    (config / ".claude.json").write_text(text, encoding="utf-8")


@pytest.fixture
def gateway(monkeypatch):
    """Fake every outside program of the gateway step; returns the settings to tune."""

    class State:
        commands: list = []
        healthy = True
        add = (0, "", "")  # exit code, standard output, error output

    state = State()
    state.commands = []

    def fake_run(cmd, **kwargs):
        state.commands.append(list(cmd))
        if cmd[:2] == ["curl", "-sf"]:
            return subprocess.CompletedProcess(cmd, 0 if state.healthy else 22, "", "")
        if cmd[:3] == ["claude", "mcp", "add"]:
            return subprocess.CompletedProcess(cmd, *state.add)
        return subprocess.CompletedProcess(cmd, 0, "", "")

    monkeypatch.setattr(install_mcp, "check_docker_available", lambda: True)
    monkeypatch.setattr(time, "sleep", lambda seconds: None)
    monkeypatch.setattr(install_mcp, "_run_command", fake_run)
    return state


def add_commands(state):
    return [c for c in state.commands if c[:3] == ["claude", "mcp", "add"]]


def test_unhealthy_gateway_is_a_failure(gateway, capsys):
    gateway.healthy = False

    assert install_mcp.install_airis_gateway() is False

    output = "".join(capsys.readouterr())
    assert "installed successfully" not in output
    assert "curl http://localhost:9400/health" in output
    assert "Run the same command again once it is fixed" in output
    assert add_commands(gateway)


def test_unregistered_gateway_is_a_failure(gateway, capsys):
    gateway.add = (1, "", "something else went wrong")

    assert install_mcp.install_airis_gateway() is False

    output = "".join(capsys.readouterr())
    assert "not registered" in output
    assert "installed successfully" not in output


def test_gateway_already_registered_is_a_success(gateway, throwaway_home, capsys):
    gateway.add = (1, "", ALREADY)
    write_user_settings(
        throwaway_home, json.dumps({"mcpServers": {GATEWAY: GOOD_ENTRY}})
    )

    assert install_mcp.install_airis_gateway() is True
    assert "installed successfully" in "".join(capsys.readouterr())


@pytest.mark.parametrize(
    "entry",
    [
        {"type": "sse", "url": "http://localhost:9999/sse"},
        {"type": "http", "url": "http://localhost:9400/sse"},
    ],
    ids=["another-url", "another-type"],
)
def test_already_exists_with_another_address_is_a_failure(
    gateway, throwaway_home, capsys, entry
):
    gateway.add = (1, "", ALREADY)
    write_user_settings(throwaway_home, json.dumps({"mcpServers": {GATEWAY: entry}}))

    assert install_mcp.install_airis_gateway() is False

    output = "".join(capsys.readouterr())
    assert "another address or transport" in output
    assert "installed successfully" not in output


def test_already_exists_without_a_user_entry_is_a_failure(
    gateway, throwaway_home, capsys
):
    gateway.add = (1, "", ALREADY)
    write_user_settings(throwaway_home, json.dumps({"mcpServers": {}}))

    assert install_mcp.install_airis_gateway() is False
    assert "not registered in the user's settings" in "".join(capsys.readouterr())


def test_unknown_lookup_is_not_a_registration(gateway, throwaway_home, capsys):
    gateway.add = (1, "", ALREADY)
    write_user_settings(throwaway_home, "{not json")

    assert install_mcp.install_airis_gateway() is False
    assert "could not be confirmed" in "".join(capsys.readouterr())


def test_project_entry_does_not_hide_a_different_user_entry(
    gateway, throwaway_home, capsys
):
    gateway.add = (1, "", ALREADY)
    write_user_settings(
        throwaway_home,
        json.dumps(
            {
                "mcpServers": {
                    GATEWAY: {"type": "sse", "url": "http://localhost:9999/sse"}
                },
                "projects": {"/some/project": {"mcpServers": {GATEWAY: GOOD_ENTRY}}},
            }
        ),
    )

    assert install_mcp.install_airis_gateway() is False
    assert "installed successfully" not in "".join(capsys.readouterr())


def test_similar_server_name_is_not_installed(monkeypatch):
    def fake_run(cmd, **kwargs):
        if cmd[:3] == ["claude", "mcp", "list"]:
            return subprocess.CompletedProcess(
                cmd, 0, "my-tavily-proxy: npx my-proxy - Connected\n", ""
            )
        if cmd[:4] == ["claude", "mcp", "get", "tavily"]:
            return subprocess.CompletedProcess(cmd, 1, "", "no such server")
        raise AssertionError(f"unexpected command: {cmd[:3]}")

    monkeypatch.setattr(install_mcp, "_run_command", fake_run)

    assert install_mcp.check_mcp_server_installed("tavily") is False


@pytest.mark.parametrize(
    "name", ["x&calc", "a b", "a|b", "a>b", "%PATH%", "--help", "", 'a"b', "a^b"]
)
def test_unusual_server_name_is_never_put_into_a_command(monkeypatch, name):
    # On Windows the command goes through `cmd /c`, which would act on such characters.
    def no_command(cmd, **kwargs):
        pytest.fail(f"a command was started for the name {name!r}")

    monkeypatch.setattr(install_mcp, "_run_command", no_command)

    assert install_mcp.check_mcp_server_installed(name) is False


def test_registry_server_names_pass_the_name_check():
    for name in install_mcp.MCP_SERVERS:
        assert install_mcp._SERVER_NAME.fullmatch(name), name


def test_commands_run_without_a_shell(tmp_path, monkeypatch):
    script = tmp_path / "write_arg.py"
    out = tmp_path / "arg.txt"
    script.write_text(
        "import sys\nopen(sys.argv[2], 'w').write(sys.argv[1])\n", encoding="utf-8"
    )
    seen = []
    real_run = subprocess.run

    def spy(*args, **kwargs):
        seen.append(kwargs)
        return real_run(*args, **kwargs)

    monkeypatch.setattr(subprocess, "run", spy)

    result = install_mcp._run_command(
        [sys.executable, str(script), "$HOME; echo x", str(out)],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert out.read_text() == "$HOME; echo x"
    assert len(seen) == 1
    assert "shell" not in seen[0]
    assert "executable" not in seen[0]


def test_missing_program_is_a_failed_result_not_an_exception(tmp_path, monkeypatch):
    result = install_mcp._run_command(
        ["no-such-program"], capture_output=True, text=True
    )
    assert result.returncode == 127

    empty = tmp_path / "empty-path"
    empty.mkdir()
    monkeypatch.setenv("PATH", str(empty))
    assert install_mcp.check_mcp_server_installed("tavily") is False


def test_program_that_cannot_start_is_a_failed_result(tmp_path):
    broken = tmp_path / "broken-program"
    broken.write_text("not a program\n", encoding="utf-8")
    broken.chmod(0o755)

    result = install_mcp._run_command([str(broken)], capture_output=True, text=True)

    assert result.returncode == 126
    assert str(broken) not in (result.stderr or "")


# --- Keyed servers: registered by reference, never asked for, never half-changed ---

KEYED = [("tavily", "TAVILY_API_KEY"), ("morphllm-fast-apply", "MORPH_API_KEY")]
MADE_UP = "made-up-value-1"
OLD_VALUE = "made-up-old-value"
USER_SCOPE = "User config (available in all your projects)"


def get_text(name, args, scope=USER_SCOPE):
    return f"{name}:\n  Scope: {scope}\n  Type: stdio\n  Command: npx\n  Args: {args}\n"


def older_get(name, scope=USER_SCOPE):
    return get_text(name, "-y some-older-package@0.0.1", scope)


def current_get(name):
    command = install_mcp.MCP_SERVERS[name]["command"]
    return get_text(name, command.split(" ", 1)[1])


@pytest.fixture
def keyed(monkeypatch, throwaway_home):
    """Recording fake for ``claude mcp get/remove/add``; any question fails the test."""

    class State:
        commands: list = []
        get = None  # text of `claude mcp get`, or None for "no such server"
        remove_rc = 0
        add_rc = 0
        delete_on_remove = None  # name of the user entry the fake deletes on remove

    state = State()
    state.commands = []

    def fake_run(cmd, **kwargs):
        state.commands.append(list(cmd))
        if cmd[:3] == ["claude", "mcp", "get"]:
            if state.get is None:
                return subprocess.CompletedProcess(cmd, 1, "", "no such server")
            return subprocess.CompletedProcess(cmd, 0, state.get, "")
        if cmd[:3] == ["claude", "mcp", "remove"]:
            if state.remove_rc == 0 and state.delete_on_remove:
                path = throwaway_home / ".claude.json"
                data = json.loads(path.read_text())
                data["mcpServers"].pop(state.delete_on_remove, None)
                path.write_text(json.dumps(data))
            return subprocess.CompletedProcess(
                cmd, state.remove_rc, "", "remove failed"
            )
        if cmd[:3] == ["claude", "mcp", "add"]:
            return subprocess.CompletedProcess(cmd, state.add_rc, "", "add failed")
        raise AssertionError(f"unexpected command: {cmd[:3]}")

    def no_question(*args, **kwargs):
        pytest.fail("the installer asked a question")

    monkeypatch.setattr(install_mcp, "_run_command", fake_run)
    monkeypatch.setattr(install_mcp.click, "prompt", no_question)
    monkeypatch.setattr(install_mcp.click, "confirm", no_question)
    return state


def changes(state):
    return [c for c in state.commands if c[2] in ("add", "remove")]


def install(name, dry_run=False):
    return install_mcp.install_mcp_server(
        install_mcp.MCP_SERVERS[name], scope="user", dry_run=dry_run
    )


@pytest.mark.parametrize("name,var", KEYED)
def test_unset_variable_registers_nothing(keyed, capsys, name, var):
    assert install(name) is False

    output = "".join(capsys.readouterr())
    assert changes(keyed) == []
    assert f"not installed: {var} is not set" in output
    assert any(line.startswith(f"export {var}=") for line in output.splitlines())


@pytest.mark.parametrize("name,var", KEYED)
def test_unset_variable_hint_on_windows_names_no_export(
    keyed, capsys, monkeypatch, name, var
):
    monkeypatch.setattr(install_mcp.platform, "system", lambda: "Windows")

    assert install(name) is False

    lines = "".join(capsys.readouterr()).splitlines()
    assert changes(keyed) == []
    assert not any("export" in line for line in lines)
    # No `<` or `>`: cmd.exe reads them as redirection in a pasted line.
    assert f"cmd.exe:    set {var}=your-api-key-here" in lines
    assert f'PowerShell: $env:{var} = "your-api-key-here"' in lines


@pytest.mark.parametrize("name,var", KEYED)
@pytest.mark.parametrize("value", [None, ""], ids=["unset", "empty"])
def test_unset_variable_keeps_the_existing_server(
    keyed, capsys, monkeypatch, name, var, value
):
    if value is not None:
        monkeypatch.setenv(var, value)
    keyed.get = older_get(name)

    assert install(name) is False

    output = "".join(capsys.readouterr())
    assert changes(keyed) == []
    assert "kept the existing older registration" in output
    assert any(line.startswith(f"export {var}=") for line in output.splitlines())


def test_missing_key_is_not_asked_for(keyed, monkeypatch):
    install("tavily")  # the variable is not set
    monkeypatch.setenv("TAVILY_API_KEY", MADE_UP)
    install("tavily")
    # Any question would have failed the test inside the two calls above.
    assert not hasattr(install_mcp, "prompt_for_api_key")


def test_failed_add_after_removal_says_the_old_entry_is_gone(
    keyed, capsys, monkeypatch
):
    monkeypatch.setenv("TAVILY_API_KEY", MADE_UP)
    keyed.get = older_get("tavily")
    keyed.add_rc = 1

    assert install("tavily") is False

    output = "".join(capsys.readouterr())
    assert [c[2] for c in changes(keyed)] == ["remove", "add"]
    assert "the old registration is gone" in output
    assert "run the command again" in output


@pytest.mark.parametrize("name,var", KEYED)
def test_up_to_date_keyed_server_is_left_alone(keyed, name, var):
    keyed.get = current_get(name)

    assert install(name) is True
    assert changes(keyed) == []


def test_dry_run_names_the_missing_variable(keyed):
    from click.testing import CliRunner

    from superclaude.cli.main import main

    for get, state in (
        (None, "not installed"),
        (older_get("tavily"), "kept the existing older registration"),
    ):
        keyed.get = get
        result = CliRunner().invoke(main, ["mcp", "-s", "tavily", "--dry-run"])
        assert result.exit_code == 0, result.output
        assert (
            f"[DRY RUN] A real run would report: {state}: TAVILY_API_KEY is not set"
            in result.output
        )
        # The preview must not also say the opposite of what a real run does.
        assert "Would re-register" not in result.output
        assert "Re-registering" not in result.output
        assert "Would run" not in result.output
    assert changes(keyed) == []


@pytest.mark.parametrize("name,var", KEYED)
@pytest.mark.parametrize("dry_run", [False, True], ids=["real", "dry-run"])
def test_key_from_the_environment_never_reaches_a_command(
    keyed, capsys, monkeypatch, name, var, dry_run
):
    monkeypatch.setenv(var, MADE_UP)

    assert install(name, dry_run=dry_run) is True

    output = "".join(capsys.readouterr())
    assert MADE_UP not in output
    assert not any(MADE_UP in element for cmd in keyed.commands for element in cmd)
    if not dry_run:
        (add,) = [c for c in keyed.commands if c[2] == "add"]
        reference = f"{var}=${{{var}}}"
        assert add[add.index(reference) - 1] == "-e"


def test_expansion_not_proven_registers_nothing(keyed, capsys, monkeypatch):
    monkeypatch.setattr(install_mcp, "ENV_REFERENCE_PROVEN", False, raising=False)
    monkeypatch.setenv("TAVILY_API_KEY", MADE_UP)

    for get in (None, older_get("tavily")):
        keyed.get = get
        assert install("tavily") is False
        output = "".join(capsys.readouterr())
        assert "cannot register this server without exposing its key" in output
    assert changes(keyed) == []


@pytest.mark.parametrize("name,var", KEYED)
@pytest.mark.parametrize("case", ["typed-key", "no-key", "unknown"])
def test_replaced_typed_key_is_reported(
    keyed, throwaway_home, capsys, monkeypatch, name, var, case
):
    monkeypatch.setenv(var, MADE_UP)
    env = {} if case == "no-key" else {var: OLD_VALUE}
    entry = {"type": "stdio", "command": "npx", "args": ["-y", "older"], "env": env}
    write_user_settings(throwaway_home, json.dumps({"mcpServers": {name: entry}}))
    if case == "unknown":
        keyed.get = older_get(name, scope="Project config (this project only)")
    else:
        keyed.get = older_get(name)
        keyed.delete_on_remove = name

    assert install(name) is True

    output = "".join(capsys.readouterr())
    assert OLD_VALUE not in output
    assert not any(OLD_VALUE in element for cmd in keyed.commands for element in cmd)
    if case == "typed-key":
        assert "the stored key was replaced by a reference to" in output
        assert "exported wherever Claude Code starts" in output
        assert "if the older registration held" not in output
    elif case == "no-key":
        assert "stored key was replaced" not in output
    else:
        assert "if the older registration held a typed key" in output


# --- The re-register line never repeats what a person typed into an older entry (part 12) ---

TYPED_A = "made-up-typed-value-".ljust(40, "a")
TYPED_B = "made-up-plain-value-".ljust(40, "b")
RUN_MODES = pytest.mark.parametrize("dry_run", [False, True], ids=["real", "dry-run"])


def table_package(name):
    """The package of the installer's own registration, without its version."""
    word = install_mcp.MCP_SERVERS[name]["command"].split()[-1]
    at = word.rfind("@")
    return word[:at] if at > 0 else word


def labelled_output(capsys):
    """The output with labels for the made-up values, so a failing assertion prints neither."""
    output = "".join(capsys.readouterr())
    return output.replace(TYPED_A, "<TYPED_A>").replace(TYPED_B, "<TYPED_B>")


def reregister_lines(output):
    return [line for line in output.splitlines() if "e-regist" in line]


@pytest.mark.parametrize("name,var", KEYED)
@RUN_MODES
def test_reregister_line_hides_typed_values(
    keyed, capsys, monkeypatch, name, var, dry_run
):
    monkeypatch.setenv(var, MADE_UP)
    older = f"{table_package(name)}@0.0.1"
    keyed.get = get_text(
        name, f"-y {older} -e {var}={TYPED_A} --api-key {TYPED_A} {TYPED_B}"
    )

    done = install(name, dry_run=dry_run)
    output = labelled_output(capsys)

    assert done is True
    assert "<TYPED_A>" not in output
    assert "<TYPED_B>" not in output
    lines = reregister_lines(output)
    assert len(lines) == (2 if dry_run else 1)
    for line in lines:
        assert f"npx -y {older} *** *** *** *** ***" in line


@pytest.mark.parametrize("package", ["tavily-mcp@latest", "tavily-mcp"])
@RUN_MODES
def test_reregister_line_keeps_the_known_package_readable(
    keyed, capsys, monkeypatch, package, dry_run
):
    monkeypatch.setenv("TAVILY_API_KEY", MADE_UP)
    keyed.get = get_text("tavily", f"-y {package} {TYPED_B}")

    done = install("tavily", dry_run=dry_run)
    output = labelled_output(capsys)

    assert done is True
    assert "<TYPED_B>" not in output
    for line in reregister_lines(output):
        assert f"npx -y {package} *** " in line
    assert reregister_lines(output)


@RUN_MODES
def test_reregister_line_hides_what_the_installer_does_not_recognise(
    keyed, capsys, monkeypatch, dry_run
):
    monkeypatch.setenv("TAVILY_API_KEY", MADE_UP)
    # Another package, a long program name and a long "version" are all shown as stars.
    keyed.get = (
        f"tavily:\n  Scope: {USER_SCOPE}\n  Type: stdio\n  Command: {TYPED_A}\n"
        f"  Args: -y some-older-package@0.0.1 tavily-mcp@{TYPED_B}\n"
    )

    done = install("tavily", dry_run=dry_run)
    output = labelled_output(capsys)

    assert done is True
    assert "<TYPED_A>" not in output
    assert "<TYPED_B>" not in output
    assert "some-older-package" not in output
    for line in reregister_lines(output):
        assert "tavily: *** -y *** *** " in line or "(*** -y *** *** " in line
    assert reregister_lines(output)


@RUN_MODES
def test_reregister_line_keeps_a_reference_and_hides_the_value_beside_it(
    keyed, capsys, monkeypatch, dry_run
):
    monkeypatch.setenv("TAVILY_API_KEY", MADE_UP)
    alone = "${TAVILY_API_KEY}"
    named = "TAVILY_API_KEY=${TAVILY_API_KEY}"
    flag = "--api-key=${TAVILY_API_KEY}"
    keyed.get = get_text(
        "tavily", f"-y tavily-mcp@0.0.1 {alone} {named} {flag} --api-key={TYPED_A}"
    )

    done = install("tavily", dry_run=dry_run)
    output = labelled_output(capsys)

    assert done is True
    assert "<TYPED_A>" not in output
    for line in reregister_lines(output):
        assert f"npx -y tavily-mcp@0.0.1 {alone} {named} {flag} *** " in line
    assert reregister_lines(output)


def http_get_text(url, headers):
    lines = "".join(f"    {name}: {value}\n" for name, value in headers.items())
    return f"litellm:\n  Scope: {USER_SCOPE}\n  Type: http\n  URL: {url}\n  Headers:\n{lines}"


@RUN_MODES
def test_reregister_line_hides_a_typed_header_value(keyed, capsys, dry_run):
    info = install_mcp.MCP_SERVERS["litellm"]
    keyed.get = http_get_text(
        info["url"], {"x-litellm-api-key": f"Bearer {TYPED_A}", "x-other": TYPED_B}
    )

    done = install("litellm", dry_run=dry_run)
    output = labelled_output(capsys)

    assert done is True
    assert "<TYPED_A>" not in output
    assert "<TYPED_B>" not in output
    for line in reregister_lines(output):
        assert f"{info['url']} x-litellm-api-key: *** x-other: *** " in line
    assert reregister_lines(output)


@RUN_MODES
def test_reregister_line_shows_only_the_host_of_another_address(keyed, capsys, dry_run):
    reference = install_mcp.MCP_SERVERS["litellm"]["headers"]["x-litellm-api-key"]
    keyed.get = http_get_text(
        f"https://user:{TYPED_A}@other.example:8443/mcp/{TYPED_B}?key={TYPED_B}",
        {"x-litellm-api-key": reference},
    )

    done = install("litellm", dry_run=dry_run)
    output = labelled_output(capsys)

    assert done is True
    assert "<TYPED_A>" not in output
    assert "<TYPED_B>" not in output
    for line in reregister_lines(output):
        assert f"https://other.example:8443 x-litellm-api-key: {reference} " in line
    assert reregister_lines(output)


@RUN_MODES
def test_reregister_line_does_not_take_the_program_or_a_flag_for_a_package(
    keyed, capsys, monkeypatch, dry_run
):
    monkeypatch.setenv("TAVILY_API_KEY", MADE_UP)
    # "npx" and "-y" are words of the new registration, but neither is a package.
    keyed.get = get_text("tavily", "-y tavily-mcp@0.0.1 npx@10.2.0 -y@1.0")

    done = install("tavily", dry_run=dry_run)
    output = labelled_output(capsys)

    assert done is True
    assert "10.2.0" not in output
    assert "-y@1.0" not in output
    for line in reregister_lines(output):
        assert "npx -y tavily-mcp@0.0.1 *** *** " in line
    assert reregister_lines(output)


@pytest.mark.parametrize(
    "address,shown",
    [
        ("https://other\x08.example:8443/mcp", "***"),
        ("https://other\u200b.example/mcp", "***"),
        ("https://other\u202e.example/mcp", "***"),
        (f"https://{'a' * 65}.example/mcp", "***"),
        ("ftp://other.example/mcp", "***"),
        ("https://other.example:port/mcp", "***"),
        ("https://[fd00::1]:4000/mcp", "https://[fd00::1]:4000"),
        ("http://10.0.0.7:4000/mcp", "http://10.0.0.7:4000"),
    ],
    ids=[
        "backspace",
        "zero-width",
        "right-to-left",
        "long",
        "scheme",
        "port",
        "ipv6",
        "ipv4",
    ],
)
@RUN_MODES
def test_reregister_line_shows_another_address_only_in_plain_form(
    keyed, capsys, address, shown, dry_run
):
    reference = install_mcp.MCP_SERVERS["litellm"]["headers"]["x-litellm-api-key"]
    keyed.get = http_get_text(address, {"x-litellm-api-key": reference})

    done = install("litellm", dry_run=dry_run)
    output = labelled_output(capsys)

    assert done is True
    for hidden in ("\x08", "\u200b", "\u202e", "a" * 65, "ftp", "port"):
        assert hidden not in "".join(reregister_lines(output))
    for line in reregister_lines(output):
        assert f" {shown} x-litellm-api-key: {reference} " in line or (
            f"({shown} x-litellm-api-key: {reference} " in line
        )
    assert reregister_lines(output)


@RUN_MODES
def test_reregister_line_hides_an_unusual_header_name(keyed, capsys, dry_run):
    info = install_mcp.MCP_SERVERS["litellm"]
    reference = info["headers"]["x-litellm-api-key"]
    keyed.get = http_get_text(
        info["url"],
        {
            TYPED_A: reference,
            "x-\x1b[31mred": reference,
            "x-other": TYPED_B,
            "x-litellm-api-key": reference,
        },
    )

    done = install("litellm", dry_run=dry_run)
    output = labelled_output(capsys)

    assert done is True
    assert "<TYPED_A>" not in output
    assert "<TYPED_B>" not in output
    assert "\x1b[31m" not in output
    for line in reregister_lines(output):
        assert (
            f"{info['url']} ***: {reference} ***: {reference} "
            f"x-litellm-api-key: {reference} x-other: *** "
        ) in line
    assert reregister_lines(output)


@RUN_MODES
def test_reregister_line_of_an_http_entry_without_an_address(keyed, capsys, dry_run):
    keyed.get = f"litellm:\n  Scope: {USER_SCOPE}\n  Type: http\n  Headers:\n    x-other: {TYPED_B}\n"

    done = install("litellm", dry_run=dry_run)
    output = labelled_output(capsys)

    assert done is True
    assert "<TYPED_B>" not in output
    for line in reregister_lines(output):
        assert "<unparseable registration>" in line
    assert reregister_lines(output)


# --- A program name is checked before any program is started (part 12) ---


@pytest.mark.parametrize(
    "name", ["a&b", "a|b", "%X%", "a b", 'a"b', "", "bin/tool", None]
)
def test_unusual_program_name_starts_no_program(monkeypatch, name):
    # On Windows the command goes through `cmd /c`, which would act on such characters.
    calls = []

    def record(cmd, **kwargs):
        calls.append(list(cmd))
        return subprocess.CompletedProcess(cmd, 0, "1.0.0", "")

    monkeypatch.setattr(install_mcp, "_run_command", record)

    assert install_mcp.check_binary_available(name) is False
    assert calls == []


def test_installer_program_names_pass_the_name_check(monkeypatch):
    calls = []

    def record(cmd, **kwargs):
        calls.append(list(cmd))
        return subprocess.CompletedProcess(cmd, 0, "1.0.0", "")

    monkeypatch.setattr(install_mcp, "_run_command", record)
    names = ["npx", "npm"] + [
        info["requires_global_binary"]["binary"]
        for info in install_mcp.MCP_SERVERS.values()
        if "requires_global_binary" in info
    ]

    assert "auggie" in names
    for name in names:
        assert install_mcp.check_binary_available(name) is True
    assert calls == [[name, "--version"] for name in names]
