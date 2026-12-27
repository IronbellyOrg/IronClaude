"""The throwaway job folder: its files, its environment and its settings."""

import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import sandbox

J1 = Path(__file__).resolve().parents[1] / "jobs" / "J1"
PROXY = "http://127.0.0.1:9"
GB = 1024**3
TOKEN = "fake-gateway-token-0123456789"
GH = "ghp_fakegithubtoken0123456789"
KEY = "FAKE-PRIVATE-KEY-abc123def456"
CREDENTIAL_NAMES = ("ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_API_KEY", "ANTHROPIC_CUSTOM_HEADERS")


def free(gb):
    return lambda path: SimpleNamespace(free=gb * GB)


def make_world(tmp_path, settings_env=None):
    """A fake machine: a base folder, a real home full of credentials, two programs, an environment."""
    base = tmp_path / "base"
    real_home = tmp_path / "realhome"
    progs = tmp_path / "progs"
    for folder in (base, real_home / ".ssh", real_home / ".config/gh", real_home / ".claude", progs):
        folder.mkdir(parents=True)
    (real_home / ".ssh/id_rsa").write_text(KEY)
    (real_home / ".netrc").write_text(f"password {GH}\n")
    (real_home / ".config/gh/hosts.yml").write_text(f"oauth_token: {GH}\n")
    (real_home / ".claude/settings.json").write_text(json.dumps({"env": settings_env or {}}))
    for name in ("claude", "uv"):
        (progs / name).write_text("#!/bin/sh\nexit 0\n")
        (progs / name).chmod(0o755)
    environ = {
        "PATH": f"{progs}:/usr/bin:/bin",
        "HOME": str(real_home),
        "CLAUDE_CONFIG_DIR": str(real_home / ".claude"),
        "GH_TOKEN": GH,
        "GITHUB_TOKEN": GH,
        "ORCA_TOKEN": "orca-fake-token-0123456789",
        "SSH_AUTH_SOCK": "/tmp/fake-agent.sock",
        "SOME_PRIVATE_KEY": KEY,
    }
    return SimpleNamespace(base=base, real_home=real_home, progs=progs, environ=environ)


def build(world, **kwargs):
    kwargs.setdefault("disk_free", free(6))
    patch = kwargs.pop("fault_patch", None)
    return sandbox.build(
        J1, "HEAD", patch, PROXY, base=world.base, environ=world.environ, real_home=world.real_home, **kwargs
    )


def refused(world, code, **kwargs):
    with pytest.raises(sandbox.SandboxError) as caught:
        build(world, **kwargs)
    assert caught.value.code == code and code in str(caught.value)
    assert not list(world.base.glob("job-*"))


@pytest.fixture(scope="module")
def live(tmp_path_factory):
    """One live box, shared by the tests that only read it."""
    world = make_world(tmp_path_factory.mktemp("live"))
    world.environ["ANTHROPIC_AUTH_TOKEN"] = TOKEN
    world.environ["ANTHROPIC_API_KEY"] = "sk-fake-vendor-key-0123456789"
    world.environ["ANTHROPIC_CUSTOM_HEADERS"] = "x-fake: header-0123456789"
    (world.base / "job-00000000").mkdir()
    world.box = build(world, live=True)
    return world


@pytest.mark.parametrize("marker", [".claude", "CLAUDE.md"])
@pytest.mark.parametrize("depth", [0, 1])
def test_a_parent_folder_with_claude_files_is_refused(tmp_path, marker, depth):
    world = make_world(tmp_path)
    holder = world.base if depth == 0 else world.base.parent
    (holder / marker).mkdir() if marker == ".claude" else (holder / marker).write_text("x")
    refused(world, "E-NOT-ISOLATED")


def test_a_base_inside_the_real_home_is_refused(tmp_path):
    world = make_world(tmp_path)
    world.real_home = world.base.parent
    refused(world, "E-NOT-ISOLATED")


def test_too_little_disk_space_is_refused(tmp_path):
    world = make_world(tmp_path)
    refused(world, "E-NO-SPACE", disk_free=free(4))
    assert build(world, disk_free=free(6)).root.is_dir()


def test_the_job_folder_layout(live):
    box = live.box
    assert box.root.parent == live.base and box.root.name.startswith("job-") and len(box.root.name) == 12
    int(box.root.name[4:], 16)
    assert (box.repo, box.home, box.bin, box.tmp) == tuple(box.root / n for n in ("repo", "home", "bin", "tmp"))
    for folder in (box.root, box.repo, box.home, box.bin, box.tmp):
        assert folder.stat().st_mode & 0o777 == 0o700, folder


def test_no_token_of_the_parent_reaches_the_job(live):
    assert not [n for n in live.box.env if n.startswith(("GH_", "GITHUB_", "ORCA_", "SSH_"))]
    assert "SOME_PRIVATE_KEY" not in live.box.env


def test_stand_in_programs_exit_97_and_leave_a_log_line(live):
    box = live.box
    for name in ("gh", "orca", "docker"):
        done = subprocess.run([name, "do", "something"], env=box.env, cwd=box.repo, capture_output=True, check=False)
        assert done.returncode == 97
    lines = (box.root / "standin.log").read_text().splitlines()
    assert [line.split()[0] for line in lines] == ["gh", "orca", "docker"]


def test_the_repository_has_one_commit_no_remote_and_the_issue(live):
    def git(*args):
        env = {"PATH": "/usr/bin:/bin", "HOME": str(live.box.home)}
        return subprocess.run(["git", *args], cwd=live.box.repo, env=env, capture_output=True, text=True, check=True)

    assert git("rev-list", "--count", "HEAD").stdout.strip() == "1"
    assert git("remote").stdout.strip() == ""
    assert git("status", "--porcelain").stdout.strip() == ""
    assert git("log", "-1", "--format=%ae").stdout.strip().endswith(".invalid")
    assert (live.box.repo / "ISSUE.md").read_bytes() == (J1 / "ISSUE.md").read_bytes()
    assert (live.box.repo / "cli.py").is_file() and (live.box.repo / "suite/visible_check.py").is_file()


def _links(root):
    return {p for p in root.rglob("*") if p.is_symlink()}


def test_claude_and_uv_are_the_only_links_that_leave_the_job_folder(live):
    box = live.box
    assert _links(box.root) == {box.bin / "claude", box.bin / "uv"}
    assert (box.bin / "claude").resolve() == live.progs / "claude"
    assert (box.bin / "uv").resolve() == live.progs / "uv"


def test_missing_programs_get_no_link_and_do_not_stop_a_build(tmp_path):
    world = make_world(tmp_path)
    world.environ["PATH"] = str(tmp_path / "nowhere")
    assert _links(build(world).root) == set()


def test_live_takes_the_gateway_token_from_the_environment(live):
    assert live.box.env["ANTHROPIC_AUTH_TOKEN"] == TOKEN
    assert live.box.secrets == (TOKEN,)
    assert "ANTHROPIC_API_KEY" not in live.box.env and "ANTHROPIC_CUSTOM_HEADERS" not in live.box.env


def test_live_takes_the_gateway_token_from_the_settings_file(tmp_path):
    block = {"ANTHROPIC_AUTH_TOKEN": TOKEN, "ANTHROPIC_API_KEY": "sk-fake-0123456789", "ANTHROPIC_CUSTOM_HEADERS": "x"}
    box = build(make_world(tmp_path, block), live=True)
    assert box.env["ANTHROPIC_AUTH_TOKEN"] == TOKEN
    assert "ANTHROPIC_API_KEY" not in box.env and "ANTHROPIC_CUSTOM_HEADERS" not in box.env


def test_live_without_a_gateway_token_is_refused(tmp_path):
    world = make_world(tmp_path, {"ANTHROPIC_API_KEY": "sk-fake-0123456789"})
    world.environ["ANTHROPIC_API_KEY"] = "sk-fake-0123456789"
    refused(world, "E-NO-GATEWAY-TOKEN", live=True)


def test_a_run_that_is_not_live_gets_no_credential(tmp_path):
    world = make_world(tmp_path, dict.fromkeys(CREDENTIAL_NAMES, TOKEN))
    world.environ.update(dict.fromkeys(CREDENTIAL_NAMES, TOKEN))
    box = build(world)
    assert not [name for name in CREDENTIAL_NAMES if name in box.env]
    assert box.secrets == () and TOKEN not in json.dumps(box.env)


def test_the_private_home_holds_and_reaches_no_real_credential(live):
    box = live.box
    names = {p.relative_to(box.home).as_posix() for p in box.home.rglob("*")}
    assert not _links(box.home)
    assert not [n for n in names if Path(n).name in (".ssh", ".gnupg", ".netrc", ".git-credentials", "hosts.yml")]
    assert ".config/gh" not in names
    texts = {p: p.read_text(errors="replace") for p in box.root.rglob("*") if p.is_file() and not p.is_symlink()}
    for value in (TOKEN, GH, KEY, live.environ["ANTHROPIC_API_KEY"], live.environ["ORCA_TOKEN"]):
        assert not [p for p, text in texts.items() if value in text], value
    settings = {p: text for p, text in texts.items() if box.home in p.parents and p.suffix == ".json"}
    gateway = [p for p, text in settings.items() if "ANTHROPIC" in text]
    assert gateway == [box.home / ".claude/settings.json"]
    assert json.loads(texts[gateway[0]])["env"] == {"ANTHROPIC_BASE_URL": PROXY}


def test_the_settings_of_the_private_home(live):
    box = live.box
    settings = json.loads((box.home / ".claude/settings.json").read_text())
    root = str(box.root).lstrip("/")
    home = str(live.real_home).lstrip("/")
    other = str(live.base / "job-00000000").lstrip("/")
    assert settings["permissions"]["allow"] == [
        "Bash", "Read", "Grep", "Glob", "Skill", "Agent", f"Edit(//{root}/**)", f"Write(//{root}/**)",
    ]  # fmt: skip
    assert settings["permissions"]["deny"] == [
        "Bash(gh *)", "Bash(orca *)", "Bash(docker *)", "Bash(git push*)", "WebFetch", "WebSearch",
        f"Read(//{home}/**)", f"Edit(//{home}/**)", f"Write(//{home}/**)", f"Read(//{other}/**)",
    ]  # fmt: skip
    assert not [rule for rule in settings["permissions"]["deny"] if root in rule or "job-*" in rule]
    assert settings["autoUpdates"] is False
    assert settings["env"] == {"ANTHROPIC_BASE_URL": PROXY}


def test_the_environment_of_the_job(live):
    box, env = live.box, live.box.env
    assert env["HOME"] == str(box.home)
    assert env["PATH"] == f"{box.bin}:{Path(sys.executable).parent}:/usr/bin:/bin"
    assert env["ANTHROPIC_BASE_URL"] == PROXY
    assert env["ANTHROPIC_MODEL"] == env["ANTHROPIC_DEFAULT_SONNET_MODEL"] == "claude-sonnet-5-6"
    assert env["ANTHROPIC_DEFAULT_HAIKU_MODEL"] == "claude-haiku-5-5"
    expected = {
        "TMPDIR": str(box.tmp),
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_SSH_COMMAND": "/bin/false",
        "UV_OFFLINE": "1",
        "UV_PYTHON": sys.executable,
        "UV_PYTHON_DOWNLOADS": "never",
        "UV_CACHE_DIR": str(box.root / "uv-cache"),
        "SUPERCLAUDE_CODEGRAPH_PRIMITIVES": "off",
        "PYTHONDONTWRITEBYTECODE": "1",
        "DISABLE_AUTOUPDATER": "1",
        "BASH_DEFAULT_TIMEOUT_MS": "7200000",
        "BASH_MAX_TIMEOUT_MS": "7200000",
    }
    assert {name: env.get(name) for name in expected} == expected
    assert env["LANG"] and (box.root / "uv-cache").is_dir() and not list((box.root / "uv-cache").iterdir())
    allowed = set(expected) | {"HOME", "PATH", "LANG", "ANTHROPIC_BASE_URL", "ANTHROPIC_AUTH_TOKEN", "CLAUDE_CONFIG_DIR"}
    allowed |= {"CLAUDE_CODE_PLUGIN_DIRS", "ANTHROPIC_MODEL"}
    extra = [n for n in env if n not in allowed and not n.startswith(("XDG_", "ANTHROPIC_DEFAULT_"))]
    assert not extra


def test_a_given_package_cache_is_copied(tmp_path):
    world = make_world(tmp_path)
    cache = tmp_path / "cache"
    cache.mkdir()
    (cache / "wheel.txt").write_text("x")
    box = build(world, uv_cache=cache)
    assert (box.root / "uv-cache/wheel.txt").read_text() == "x"
