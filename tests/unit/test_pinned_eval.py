"""`scripts/pinned_eval.py`: an evaluation run built from nothing, with stand-in values only."""

from __future__ import annotations

import http.server
import json
import re
import shutil
import subprocess
import sys
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "pinned_eval.py"
DOC = ROOT / "docs" / "reference" / "model-aliases.md"
KEY = "stand-in-key-not-a-secret"
GATEWAY = "https://gateway.invalid/cli"
OPUS, SONNET, HAIKU = "claude-opus-5-6", "claude-sonnet-5-6", "claude-haiku-5-5"
TWELVE = {
    "HOME",
    "CLAUDE_CONFIG_DIR",
    "PATH",
    "ANTHROPIC_BASE_URL",
    "ANTHROPIC_AUTH_TOKEN",
    "ANTHROPIC_DEFAULT_OPUS_MODEL",
    "ANTHROPIC_DEFAULT_SONNET_MODEL",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL",
    "SUPERCLAUDE_REVIEW_ENV",
    "GW_PROXY_LOGFILE",
    "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC",
    "CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS",
}
# Loads the script by path and calls its entry, as a process the script may replace.
CHILD = """
import importlib.util, json, os, sys
from pathlib import Path
spec_ = json.loads(sys.argv[1])
spec = importlib.util.spec_from_file_location("pinned_eval", spec_["script"])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
if spec_["failing_copy"]:
    import superclaude.cli.install_agents as agents
    def install_agents(target):
        return False, "stand-in failure"
    agents.install_agents = install_agents
module.main(spec_["argv"], os.environ,
            managed_dir=Path(spec_["managed"]), platform=spec_["platform"])
"""


class Listener:
    """A local HTTP server that records every request's headers."""

    def __init__(self) -> None:
        self.requests: list[tuple[str, dict[str, str]]] = []
        self.routes: dict[str, tuple[int, dict, bytes]] = {}
        outer = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                outer.requests.append((self.path, dict(self.headers)))
                status, headers, body = outer.routes.get(self.path, (404, {}, b""))
                self.send_response(status)
                for name, value in headers.items():
                    self.send_header(name, value)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def answer(self, health, path="/__ccsession_shim", status=200) -> None:
        body = health if isinstance(health, bytes) else json.dumps(health).encode()
        self.routes[path] = (status, {"Content-Type": "application/json"}, body)

    def close(self) -> None:
        self.server.shutdown()
        self.server.server_close()


class Bench:
    """One evaluation run with stand-ins: proxy, program, `claude` wrapper and caller."""

    def __init__(self, tmp: Path, proxy: Listener) -> None:
        self.tmp, self.proxy = tmp, proxy
        self.home, self.work = tmp / "caller-home", tmp / "work"
        self.managed, self.record = tmp / "managed", tmp / "program-saw.json"
        self.wrapper_called = tmp / "wrapper-called"
        for folder in (self.home, self.work, tmp / "bin", tmp / "made"):
            folder.mkdir()
        self.program = self._executable(
            tmp / "program",
            f"#!{sys.executable}\n"
            "import json, sys\n"
            "raw = open('/proc/self/environ', 'rb').read().split(b'\\0')\n"
            "env = dict(e.decode().split('=', 1) for e in raw if e)\n"
            f"json.dump({{'args': sys.argv[1:], 'stdin': sys.stdin.read(), 'env': env}},\n"
            f"          open({str(self.record)!r}, 'w'))\n",
        )
        self._executable(
            tmp / "bin" / "claude",
            f"#!{sys.executable}\nopen({str(self.wrapper_called)!r}, 'w').close()\n",
        )
        self.prompt = self.work / "prompt.txt"
        self.prompt.write_text("--dangerously-skip-permissions is only text here\n")
        self.health = {
            "service": "ccsession-gateway-alias-proxy",
            "upstream": GATEWAY + "/",
            "tiers": {"tier1b": ["claude-sonnet-5-6", "gpt-6.1-sol"]},
            "log": str(tmp / "proxy-does-not-exist-yet.log"),
        }
        proxy.answer(self.health)
        self.env = {
            "PATH": f"{tmp / 'bin'}:/usr/bin:/bin",
            "HOME": str(self.home),
            "TMPDIR": str(tmp / "made"),
            "LITELLM_API_KEY": KEY,
            "EVAL_CLAUDE_BIN": str(self.program),
            "EVAL_PROXY_URL": proxy.url,
            "EVAL_GATEWAY_URL": GATEWAY,
            "EVAL_OPUS_MODEL": OPUS,
            "EVAL_SONNET_MODEL": SONNET,
            "EVAL_HAIKU_MODEL": HAIKU,
        }

    @staticmethod
    def _executable(path: Path, text: str) -> Path:
        path.write_text(text)
        path.chmod(0o755)
        return path

    def run(
        self,
        *options: str,
        review_env: str = "gateway",
        platform: str = "linux",
        script: Path = SCRIPT,
        failing_copy: bool = False,
    ) -> subprocess.CompletedProcess:
        spec = {
            "script": str(script),
            "argv": ["--review-env", review_env, *options, str(self.prompt)],
            "managed": str(self.managed),
            "platform": platform,
            "failing_copy": failing_copy,
        }
        return subprocess.run(
            [sys.executable, "-c", CHILD, json.dumps(spec)],
            env=self.env,
            cwd=self.work,
            capture_output=True,
            text=True,
            timeout=180,
        )

    def saw(self) -> dict:
        return json.loads(self.record.read_text())


@pytest.fixture
def proxy():
    listener = Listener()
    yield listener
    listener.close()


@pytest.fixture
def bench(tmp_path, proxy):
    return Bench(tmp_path, proxy)


def files_under(folder: Path) -> dict[str, bytes]:
    return {
        str(p.relative_to(folder)): p.read_bytes()
        for p in sorted(folder.rglob("*"))
        if p.is_file()
    }


def assert_no_key(bench: Bench, result: subprocess.CompletedProcess) -> None:
    assert KEY not in result.stdout + result.stderr
    for _path, headers in bench.proxy.requests:
        assert not any(KEY in value for value in headers.values())


@pytest.mark.parametrize("review_env", ["anthropic-only", "gateway"])
def test_a_good_run_gets_the_twelve_names_the_arguments_and_the_prompt(
    bench, review_env
):
    bench.env["GW_PROXY_LOGFILE"] = "/somewhere/else.log"
    result = bench.run(
        "--permission-mode", "acceptEdits",
        "--allowed-tools", "Skill", "--allowed-tools", "Bash(superclaude:*)",
        review_env=review_env,
    )  # fmt: skip
    assert result.returncode == 0, result.stderr
    saw = bench.saw()
    env = saw["env"]
    assert set(env) == TWELVE
    made = Path(env["HOME"])
    assert made.parent == bench.tmp / "made"
    assert env["CLAUDE_CONFIG_DIR"] == str(made / ".claude")
    assert env["PATH"] == f"{ROOT / '.venv/bin'}:{bench.env['PATH']}"
    assert env["ANTHROPIC_BASE_URL"] == bench.proxy.url
    assert env["ANTHROPIC_AUTH_TOKEN"] == KEY
    assert env["ANTHROPIC_DEFAULT_OPUS_MODEL"] == OPUS
    assert env["ANTHROPIC_DEFAULT_SONNET_MODEL"] == SONNET
    assert env["ANTHROPIC_DEFAULT_HAIKU_MODEL"] == HAIKU
    assert env["SUPERCLAUDE_REVIEW_ENV"] == review_env
    assert env["GW_PROXY_LOGFILE"] == bench.health["log"]
    assert env["CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC"] == "1"
    assert env["CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS"] == "1"
    assert saw["args"] == [
        "-p", "--setting-sources", "user", "--strict-mcp-config", "--model", OPUS,
        "--permission-mode", "acceptEdits",
        "--allowedTools", "Skill", "Bash(superclaude:*)",
    ]  # fmt: skip
    assert saw["stdin"] == bench.prompt.read_text()
    assert not any(KEY in arg for arg in saw["args"])
    assert_no_key(bench, result)
    assert str(made) in result.stderr
    assert not bench.wrapper_called.exists()
    assert files_under(bench.home) == {}


def test_the_default_mode_passes_no_tool_rules(bench):
    result = bench.run()
    assert result.returncode == 0, result.stderr
    args = bench.saw()["args"]
    assert args[-2:] == ["--permission-mode", "default"]
    assert "--allowedTools" not in args


def test_nothing_from_the_callers_environment_reaches_the_program(bench):
    markers = (
        "ANTHROPIC_API_KEY", "ANTHROPIC_CUSTOM_HEADERS", "ANTHROPIC_MODEL",
        "ANTHROPIC_BASE_URL", "CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_SUBAGENT_MODEL",
        "CLAUDE_CODE_SUBAGENT_MODEL_FORCE", "HTTPS_PROXY", "MADE_UP_NAME_FOR_THE_TEST",
    )  # fmt: skip
    for name in markers:
        bench.env[name] = f"marker-{name}"
    result = bench.run()
    assert result.returncode == 0, result.stderr
    env = bench.saw()["env"]
    assert set(env) == TWELVE
    assert not any("marker-" in value for value in env.values())


def test_no_settings_file_of_the_caller_is_used(bench):
    for base in (bench.home, bench.work):
        (base / ".claude").mkdir()
        for name in ("settings.json", "settings.local.json"):
            (base / ".claude" / name).write_text(
                json.dumps({"env": {"ANTHROPIC_BASE_URL": "marker"}})
            )
    before = files_under(bench.home)
    result = bench.run()
    assert result.returncode == 0, result.stderr
    saw = bench.saw()
    made = Path(saw["env"]["HOME"])
    assert not made.is_relative_to(bench.home)
    settings = sorted(made.rglob("settings*.json"))
    assert settings == [made / ".claude" / "settings.json"]
    assert list(json.loads(settings[0].read_text())) == ["claudeMdExcludes"]
    assert not [p for p in made.rglob("*") if "credential" in p.name.lower()]
    assert saw["args"][1:3] == ["--setting-sources", "user"]
    assert files_under(bench.home) == before
    for installed in (
        "rules/prompts/document_review_loop_prompts.md",
        "agents/reflect-reviewer.md",
        "commands/sc/reflect.md",
        "skills/sc-reflect-protocol/SKILL.md",
    ):
        assert (made / ".claude" / installed).is_file(), installed


def assert_stopped(bench, result, code: str, fault: str | None = None) -> None:
    assert result.returncode == 2, result.stderr
    assert f"[{code}]" in result.stderr
    if fault:
        assert fault in result.stderr
    assert not bench.record.exists()
    assert_no_key(bench, result)


@pytest.mark.parametrize(
    "name",
    [
        "LITELLM_API_KEY",
        "EVAL_CLAUDE_BIN",
        "EVAL_PROXY_URL",
        "EVAL_GATEWAY_URL",
        "EVAL_OPUS_MODEL",
        "EVAL_SONNET_MODEL",
        "EVAL_HAIKU_MODEL",
    ],  # fmt: skip
)
@pytest.mark.parametrize("value", [None, ""])
def test_an_unset_variable_stops(bench, name, value):
    if value is None:
        del bench.env[name]
    else:
        bench.env[name] = value
    assert_stopped(bench, bench.run(), "unset", name)


@pytest.mark.parametrize("state", ["missing", "empty"])
def test_a_missing_or_empty_prompt_stops(bench, state):
    bench.prompt.unlink() if state == "missing" else bench.prompt.write_text("")
    assert_stopped(bench, bench.run(), "no_prompt", "prompt.txt")


@pytest.mark.parametrize("state", ["missing", "not-executable"])
def test_a_program_that_cannot_run_stops(bench, state):
    bench.program.unlink() if state == "missing" else bench.program.chmod(0o644)
    assert_stopped(bench, bench.run(), "no_program", "EVAL_CLAUDE_BIN")


@pytest.mark.parametrize("with_venv", [False, True])
def test_a_folder_that_is_not_the_checkout_stops(bench, with_venv):
    other = bench.tmp / "other-checkout"
    (other / "scripts").mkdir(parents=True)
    shutil.copy(SCRIPT, other / "scripts")
    if with_venv:
        (other / ".venv" / "bin").mkdir(parents=True)
        (other / ".venv" / "bin" / "superclaude").write_text("stand-in\n")
    result = bench.run(script=other / "scripts" / SCRIPT.name)
    if with_venv:
        assert_stopped(bench, result, "foreign_package", str(other / "src"))
    else:
        assert_stopped(bench, result, "no_superclaude", "superclaude")


@pytest.mark.parametrize(
    "url",
    [
        "http://localhost:{port}",
        "http://10.0.0.1:{port}",
        "https://127.0.0.1:{port}",
        "http://127.0.0.1:{port}/cli",
        "http://key@127.0.0.1:{port}",
    ],
)
def test_a_proxy_address_that_is_not_the_loopback_one_stops(bench, url):
    bench.env["EVAL_PROXY_URL"] = url.format(port=bench.proxy.server.server_port)
    assert_stopped(bench, bench.run(), "bad_proxy_url", "EVAL_PROXY_URL")
    assert bench.proxy.requests == []


def test_a_final_slash_on_the_proxy_address_is_accepted(bench):
    bench.env["EVAL_PROXY_URL"] = bench.proxy.url + "/"
    result = bench.run()
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize(
    ("change", "code", "fault"),
    [
        ({"service": "another"}, "health_service", "EVAL_PROXY_URL"),
        ({"upstream": "https://elsewhere.invalid/cli"}, "health_upstream", "EVAL_GATEWAY_URL"),
        ({"tiers": None}, "health_tiers", "EVAL_PROXY_URL"),
        ({"tiers": {"tier1a": [OPUS, "gpt-6.1-sol"]}}, "session_has_backup", "EVAL_OPUS_MODEL"),
        ({"log": None}, "no_log", "EVAL_PROXY_URL"),
    ],
)  # fmt: skip
def test_a_health_answer_that_does_not_fit_stops(bench, change, code, fault):
    health = {**bench.health, **change}
    bench.proxy.answer({k: v for k, v in health.items() if v is not None})
    assert_stopped(bench, bench.run(), code, fault)


def test_the_context_mark_does_not_hide_a_backup(bench):
    bench.env["EVAL_OPUS_MODEL"] = OPUS + "[1m]"
    bench.proxy.answer({**bench.health, "tiers": {"t": [OPUS]}})
    assert_stopped(bench, bench.run(), "session_has_backup", "EVAL_OPUS_MODEL")


@pytest.mark.parametrize(
    ("status", "body"), [(500, {}), (200, b"not json"), (200, ["a", "list"])]
)
def test_a_proxy_that_does_not_answer_health_stops(bench, status, body):
    bench.proxy.answer(body, status=status)
    assert_stopped(bench, bench.run(), "health_failed", "EVAL_PROXY_URL")


def test_no_listener_stops(bench, proxy):
    proxy.close()
    assert_stopped(bench, bench.run(), "health_failed", "EVAL_PROXY_URL")


def test_a_redirect_is_not_followed(bench):
    bench.proxy.answer(bench.health, path="/would-pass")
    bench.proxy.routes["/__ccsession_shim"] = (
        302,
        {"Location": bench.proxy.url + "/would-pass"},
        b"",
    )
    assert_stopped(bench, bench.run(), "health_failed", "EVAL_PROXY_URL")
    assert [path for path, _ in bench.proxy.requests] == ["/__ccsession_shim"]


def test_an_http_proxy_of_the_shell_receives_nothing(bench):
    other = Listener()
    try:
        bench.env.pop("no_proxy", None)
        bench.env.pop("NO_PROXY", None)
        bench.env["http_proxy"] = bench.env["HTTP_PROXY"] = other.url
        result = bench.run()
        assert result.returncode == 0, result.stderr
        assert other.requests == []
        assert [path for path, _ in bench.proxy.requests] == ["/__ccsession_shim"]
        assert_no_key(bench, result)
    finally:
        other.close()


@pytest.mark.parametrize(
    ("name", "model"),
    [
        ("EVAL_OPUS_MODEL", SONNET),
        ("EVAL_SONNET_MODEL", HAIKU),
        ("EVAL_HAIKU_MODEL", "claude-gw-tier4"),
    ],
)
def test_a_model_id_of_the_wrong_family_stops(bench, name, model):
    bench.env[name] = model
    assert_stopped(bench, bench.run(), "bad_model_id", name)


def test_a_rule_that_would_be_read_as_an_option_stops(bench):
    result = bench.run("--allowed-tools=--dangerously-skip-permissions")
    assert_stopped(bench, result, "bad_rule", "--allowed-tools")


def test_a_copy_that_fails_stops_and_names_the_function(bench):
    result = bench.run(failing_copy=True)
    assert_stopped(bench, result, "copy_failed", "install_agents")


def test_another_platform_stops(bench):
    assert_stopped(bench, bench.run(platform="darwin"), "not_linux")


def managed(bench, name: str, text: str) -> None:
    path = bench.managed / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def test_the_two_allowed_administrator_settings_pass(bench):
    allowed = json.dumps({"cleanupPeriodDays": 30, "env": {"DISABLE_AUTOUPDATER": "1"}})
    managed(bench, "managed-settings.json", allowed)
    managed(bench, "managed-settings.d/10-keep.json", allowed)
    result = bench.run()
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize(
    ("name", "text"),
    [
        ("managed-settings.json", '{"env": {"ANTHROPIC_BASE_URL": "x"}}'),
        ("managed-settings.json", '{"model": "opus"}'),
        ("managed-settings.json", "not json"),
        ("managed-settings.json", "[]"),
        ("managed-settings.d/10.json", '{"permissions": {}}'),
        ("CLAUDE.md", "a rule"),
        ("other/managed-settings.json", "{}"),
    ],
)
def test_any_other_administrator_setting_stops(bench, name, text):
    managed(bench, name, text)
    assert_stopped(bench, bench.run(), "managed_settings", str(bench.managed / name))


def test_an_unreadable_settings_file_is_named(bench):
    managed(bench, "managed-settings.json", "{}")
    (bench.managed / "managed-settings.json").chmod(0o000)
    result = bench.run()
    assert_stopped(
        bench, result, "managed_settings", str(bench.managed / "managed-settings.json")
    )


def test_the_launcher_names_every_variable_it_reads_and_sets_in_the_document():
    text = DOC.read_text(encoding="utf-8")
    start = text.index("## Launching an evaluation run on pinned Claude models")
    section = text[start : text.index("\n## ", start + 3)]
    source = SCRIPT.read_text(encoding="utf-8")
    names = set(re.findall(r"\bEVAL_[A-Z]+(?:_[A-Z]+)*\b", source))
    names |= TWELVE | {"LITELLM_API_KEY"}
    for name in names:
        assert f"`{name}`" in section, name
    for needle in (
        "wrapper that resets the three short-name variables",
        "runs on Linux only",
        "`cleanupPeriodDays`",
        "`env.DISABLE_AUTOUPDATER`",
        "`default`",
        "`acceptEdits`",
        "`Skill`",
        "`Bash(superclaude:*)`",
        "`Bash(git diff:*)`",
        "`Bash(git log:*)`",
        "`Bash(git status:*)`",
        "`CCSESSION_SHIM_URL`",
        "are not recorded",
        "paid call",
        "issue 1082",
        "a run that needs exact models is then invalid",
        "`EVAL_SONNET_MODEL` and `EVAL_HAIKU_MODEL` must equal the ids",
        "not how reflect starts gateway reviewers",
    ):
        assert needle in section, needle
    assert not re.search(r"(?:claude|versions)/[0-9]+\.[0-9]+", section)
    assert not re.search(r"\bsk-[A-Za-z0-9_-]{8,}", section)
