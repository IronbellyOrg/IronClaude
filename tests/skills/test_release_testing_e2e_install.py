"""Tests for docs/testing/release/e2e-install.sh, the install and upgrade script of rows U1 to U3 and A1 to A4.

Nothing here installs a real package or touches the network. The dry mode runs in a scratch git
repository whose ``PATH`` holds stubs for every network tool (``curl``, ``wget``, ``gh``, ``uv``,
``pipx``, ``claude`` and a thin ``git`` that fails on a network verb); each stub records its call and
exits 99, and the tests require the record to stay empty. The few runs of the real code path use
stand-in ``pipx``, ``superclaude`` and ``claude`` programs that write a small fake install into the
throwaway HOME, so the checks of the script (counts, second run, real-HOME proof, fake-token scan,
cleanup) are exercised without a download.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "docs" / "testing" / "release" / "e2e-install.sh"
README = REPO_ROOT / "docs" / "testing" / "release" / "README.md"

GIT = shutil.which("git")
BASH = shutil.which("bash")
JQ = shutil.which("jq")

pytestmark = pytest.mark.skipif(
    GIT is None or BASH is None or JQ is None,
    reason="git, bash and jq are all needed to run the install script",
)
not_root = pytest.mark.skipif(os.geteuid() == 0, reason="the script refuses root")

SCENARIOS = ["U1", "U2", "U3", "A1", "A2", "A3", "A4"]
# The two fake values row A4 builds: a prefix and a run of q, 36 characters each.
FAKE_GH = "ghp_" + "q" * 32
FAKE_AK = "sk-ant-" + "q" * 29
ORIGIN_URL = "git@github.com:Owner/Repo.git"
PACKAGE_URL = "git+https://github.com/Owner/Repo@"
GIT_ENV = {
    "GIT_CONFIG_GLOBAL": "/dev/null",
    "GIT_CONFIG_NOSYSTEM": "1",
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.invalid",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.invalid",
}


def _git(cwd: Path, *args: str) -> str:
    env = {**os.environ, **GIT_ENV}
    out = subprocess.run(
        [GIT, *args], cwd=cwd, env=env, capture_output=True, text=True, check=True
    )
    return out.stdout.strip()


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A scratch clone: 2 commands, 1 agent, 1 skill, 1 core file; origin is an ssh-style URL."""
    root = tmp_path / "clone"
    for rel in [
        "src/superclaude/commands/README.md",
        "src/superclaude/commands/a.md",
        "src/superclaude/commands/b.md",
        "src/superclaude/agents/README.md",
        "src/superclaude/agents/x.md",
        "src/superclaude/skills/s1/SKILL.md",
        "src/superclaude/skills/__init__.py",
        "src/superclaude/core/CLAUDE.md",
    ]:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x\n")
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "scratch")
    _git(root, "remote", "add", "origin", ORIGIN_URL)
    return root


def _write_exec(path: Path, text: str) -> None:
    path.write_text(text)
    path.chmod(0o755)


@pytest.fixture
def guard_bin(tmp_path: Path) -> Path:
    """Stubs for every tool that could reach the network; each records its call and fails."""
    bin_dir = tmp_path / "guard-bin"
    bin_dir.mkdir()
    log = tmp_path / "guard-calls.log"
    for name in ["curl", "wget", "gh", "uv", "pipx", "claude", "node", "make"]:
        _write_exec(
            bin_dir / name,
            f'#!/bin/sh\necho "{name} $*" >> "{log}"\nexit 99\n',
        )
    # A thin git: a network verb is recorded and fails, anything else goes to the real git.
    _write_exec(
        bin_dir / "git",
        "#!/bin/sh\n"
        'for a in "$@"; do\n'
        '  case "$a" in\n'
        f'    push|fetch|pull|clone|ls-remote|remote-update) echo "git $*" >> "{log}"; exit 99 ;;\n'
        "  esac\n"
        "done\n"
        f'exec "{GIT}" "$@"\n',
    )
    return bin_dir


def _env(
    tmp_path: Path, bin_dir: Path, extra: dict[str, str] | None = None
) -> dict[str, str]:
    home = tmp_path / "real-home"
    home.mkdir(exist_ok=True)
    env = {
        "PATH": f"{bin_dir}:/usr/bin:/bin",
        "HOME": str(home),
        "LANG": "C.UTF-8",
        **GIT_ENV,
    }
    env.update(extra or {})
    return env


def run_script(
    repo: Path, env: dict[str, str], *args: str
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [BASH, str(SCRIPT), *args],
        cwd=repo,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )


def _dry(repo, tmp_path, guard_bin, scenario, extra=None, baseline="HEAD"):
    args = ["--scenario", scenario, "--candidate", "HEAD", "--dry-run"]
    if baseline:
        args += ["--baseline", baseline]
    return run_script(repo, _env(tmp_path, guard_bin, extra), *args)


def _guard_calls(tmp_path: Path) -> str:
    log = tmp_path / "guard-calls.log"
    return log.read_text() if log.exists() else ""


# ---------------------------------------------------------------------------
# Syntax and text
# ---------------------------------------------------------------------------


def test_script_is_executable_and_passes_bash_n():
    assert os.access(SCRIPT, os.X_OK)
    result = subprocess.run([BASH, "-n", str(SCRIPT)], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr


def _code_lines() -> list[str]:
    return [
        line
        for line in SCRIPT.read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


def test_script_has_no_tag_literal_outside_comments():
    for line in _code_lines():
        assert not re.search(r"v?[0-9]+\.[0-9]+\.[0-9]+", line), line


def test_script_types_no_branch_name():
    for line in _code_lines():
        assert not re.search(r"\b(integration|master|main)\b", line), line


def test_script_has_no_banned_action_and_no_dash_characters():
    text = SCRIPT.read_text()
    for banned in [
        "--admin",
        "git push",
        "--squash",
        "--rebase",
        "--auto",
        "--delete-branch",
    ]:
        assert banned not in text, banned
    assert chr(0x2014) not in text and chr(0x2013) not in text
    assert (
        "src/superclaude" in text
    )  # the counts read the candidate's tree: a read, not a primitive path
    assert "set -x" not in text.replace("set +x", "")


def test_readme_contract_lines_appear_in_the_script_code():
    code = "\n".join(_code_lines())
    contract = [
        "ROOT=",
        "pinned claude:",
        "SOURCE: git-url",
        "SOURCE: local-archive (",
        "REAL_HOME_UNCHANGED",
        "REAL_HOME_CHANGED",
        "RESULT: GREEN",
        "RESULT: RED:",
        "HOOK before ",
        "HOOK after ",
        "A4: injected GH_TOKEN len=",
        "ANTHROPIC_API_KEY len=",
    ]
    for line in contract:
        assert line in code, line
    # and the README names the same forms
    readme = README.read_text()
    for line in [
        "ROOT=<dir>",
        "pinned claude: <version>",
        "SOURCE: git-url",
        "SOURCE: local-archive (<reason>)",
        "REAL_HOME_UNCHANGED",
        "HOOK before",
        "A4: injected GH_TOKEN len=<n>",
    ]:
        assert line in readme, line


def test_no_command_line_starts_a_package_tool_outside_the_clean_environment():
    # pipx and superclaude only ever run through run or runcap (which start `env -i`)
    assert "env -i HOME=" in SCRIPT.read_text()
    for line in _code_lines():
        assert not re.match(r"^\s*(pipx|superclaude|claude)\s", line), line


# ---------------------------------------------------------------------------
# Dry mode: no network, the plan, the line forms
# ---------------------------------------------------------------------------


@not_root
@pytest.mark.parametrize("scenario", SCENARIOS)
def test_dry_run_prints_the_plan_and_the_line_forms(
    repo, tmp_path, guard_bin, scenario
):
    extra = (
        {"GH_TOKEN": FAKE_GH, "ANTHROPIC_API_KEY": FAKE_AK}
        if scenario == "A4"
        else None
    )
    result = _dry(repo, tmp_path, guard_bin, scenario, extra)
    assert result.returncode == 0, result.stdout + result.stderr
    out = result.stdout
    root = re.search(r"^ROOT=(/tmp/rt-install\.[0-9a-f]{8})$", out, re.M)
    assert root, out
    assert not Path(root.group(1)).exists()
    assert re.search(r"^pinned claude: ", out, re.M)
    assert re.search(r"^REAL_HOME_UNCHANGED", out, re.M)
    assert re.search(r"^RESULT: GREEN \(dry run", out, re.M)
    assert not re.search(
        r"^RESULT: GREEN$", out, re.M
    )  # a dry plan is never a real GREEN
    assert "PLAN+ env -i HOME=" in out
    assert "repo counts at the candidate: Core=1 Commands=2 Agents=1 Skills=1" in out
    assert f"{PACKAGE_URL}{_git(repo, 'rev-parse', 'HEAD')}" in out
    assert _guard_calls(tmp_path) == ""


@not_root
def test_dry_run_u2_prints_the_hook_steps_and_a1_the_edit_steps(
    repo, tmp_path, guard_bin
):
    u2 = _dry(repo, tmp_path, guard_bin, "U2").stdout
    assert "print its hook commands before the upgrade" in u2
    assert "pipx install --force " in u2 and "superclaude install --force" in u2
    a1 = _dry(repo, tmp_path, guard_bin, "A1").stdout
    assert "edit a retired command and CLAUDE.md" in a1
    a3 = _dry(repo, tmp_path, guard_bin, "A3").stdout
    assert "read-only" in a3 and "symlink" in a3
    u3 = _dry(repo, tmp_path, guard_bin, "U3").stdout
    assert u3.count("./update.sh") == 2


@not_root
@pytest.mark.parametrize("scenario", ["U2", "A1", "A2"])
def test_scenarios_that_upgrade_need_a_baseline(repo, tmp_path, guard_bin, scenario):
    result = _dry(repo, tmp_path, guard_bin, scenario, baseline=None)
    assert result.returncode == 2
    assert "RESULT: RED: usage" in result.stdout


@not_root
def test_unknown_candidate_ends_red(repo, tmp_path, guard_bin):
    env = _env(tmp_path, guard_bin)
    result = run_script(
        repo, env, "--scenario", "U1", "--candidate", "no-such-ref", "--dry-run"
    )
    assert result.returncode == 1
    assert "RESULT: RED: candidate-not-found" in result.stdout


@not_root
def test_origin_credentials_never_reach_the_plan(repo, tmp_path, guard_bin):
    _git(
        repo,
        "remote",
        "set-url",
        "origin",
        "https://someuser:s3cretpw@github.com/Owner/Repo.git",
    )
    out = _dry(repo, tmp_path, guard_bin, "U1").stdout
    assert "s3cretpw" not in out and "someuser" not in out
    assert PACKAGE_URL in out


@not_root
@pytest.mark.parametrize(
    "url,want,secrets",
    [
        ("https://user:pw@github.com/O/R.git", "https://github.com/O/R", ["pw"]),
        # a password holding an unencoded at sign: the tail after it must go too
        ("https://user:p@ss@github.com/O/R.git", "https://github.com/O/R", ["ss"]),
        ("https://tok@github.com/O/R.git", "https://github.com/O/R", ["tok"]),
        ("https://github.com/O/R.git", "https://github.com/O/R", []),
        # an at sign in the path is not a credential and stays
        ("https://github.com/O/R@x", "https://github.com/O/R@x", []),
        ("ssh://git@github.com/O/R.git", "https://github.com/O/R", []),
        ("git@github.com:O/R.git", "https://github.com/O/R", []),
        ("ssh://u:p@ss@host/O/R", "https://host/O/R", ["ss"]),
    ],
)
def test_origin_url_loses_the_whole_user_info(
    repo, tmp_path, guard_bin, url, want, secrets
):
    _git(repo, "remote", "set-url", "origin", url)
    result = _dry(repo, tmp_path, guard_bin, "U1")
    assert result.returncode == 0, result.stdout + result.stderr
    out = result.stdout
    match = re.search(r"^scenario=U1 .* origin=(\S+) dry-run=1$", out, re.M)
    assert match, out
    origin = match.group(1)
    assert origin == want
    # an https URL with no at sign in its authority part (before the first slash after the scheme)
    assert origin.startswith("https://")
    assert "@" not in origin[len("https://") :].split("/", 1)[0]
    for secret in secrets:
        assert secret not in out + result.stderr


# ---------------------------------------------------------------------------
# The two fake values: scenario A4 only
# ---------------------------------------------------------------------------


@not_root
def test_a4_dry_run_prints_the_lengths_and_never_the_values(repo, tmp_path, guard_bin):
    result = _dry(
        repo,
        tmp_path,
        guard_bin,
        "A4",
        {"GH_TOKEN": FAKE_GH, "ANTHROPIC_API_KEY": FAKE_AK},
    )
    assert result.returncode == 0
    lines = result.stdout.splitlines()
    assert lines.count("A4: injected GH_TOKEN len=36 ANTHROPIC_API_KEY len=36") == 1
    combined = result.stdout + result.stderr
    assert FAKE_GH not in combined and FAKE_AK not in combined
    assert "GH_TOKEN=<fake len=36> ANTHROPIC_API_KEY=<fake len=36>" in result.stdout


@not_root
@pytest.mark.parametrize(
    "gh,ak",
    [
        (None, None),
        (FAKE_GH, None),
        (None, FAKE_AK),
        ("ghp_" + "q" * 10, FAKE_AK),  # too short
        (FAKE_GH, "sk-ant-" + "q" * 28 + "x"),  # not a run of q
        ("xxx_" + "q" * 32, FAKE_AK),  # wrong prefix
        ("real-looking-value-0123456789abcdef0123", FAKE_AK),
    ],
)
def test_a4_with_a_missing_or_wrong_shaped_value_ends_red_with_no_install(
    repo, tmp_path, guard_bin, gh, ak
):
    extra = {}
    if gh is not None:
        extra["GH_TOKEN"] = gh
    if ak is not None:
        extra["ANTHROPIC_API_KEY"] = ak
    for dry in (True, False):
        args = ["--scenario", "A4", "--candidate", "HEAD", "--baseline", "HEAD"]
        if dry:
            args.append("--dry-run")
        result = run_script(repo, _env(tmp_path, guard_bin, extra), *args)
        assert result.returncode == 1
        assert re.search(r"^RESULT: RED:", result.stdout, re.M)
        assert "A4: injected" not in result.stdout
        assert "PLAN+" not in result.stdout and "ROOT=" not in result.stdout
        combined = result.stdout + result.stderr
        for value in (gh, ak):
            if value:
                assert value not in combined
    assert _guard_calls(tmp_path) == ""


@not_root
@pytest.mark.parametrize("scenario", [s for s in SCENARIOS if s != "A4"])
def test_other_scenarios_ignore_the_callers_tokens(repo, tmp_path, guard_bin, scenario):
    real_looking = "ghp_" + "Zx9" * 12
    extra = {"GH_TOKEN": real_looking, "ANTHROPIC_API_KEY": FAKE_AK}
    result = _dry(repo, tmp_path, guard_bin, scenario, extra)
    assert result.returncode == 0
    out = result.stdout + result.stderr
    assert real_looking not in out and FAKE_AK not in out
    assert "GH_TOKEN" not in out and "ANTHROPIC_API_KEY" not in out
    assert "A4:" not in out
    plan = [line for line in out.splitlines() if line.startswith("PLAN+")]
    assert plan and all(line.startswith("PLAN+ env -i HOME=") for line in plan)


# ---------------------------------------------------------------------------
# The real code path with stand-in programs (no download)
# ---------------------------------------------------------------------------

STUB_SUPERCLAUDE = r"""#!/bin/sh
H="$HOME/.claude"
F="__FLAGS__"
case "$1" in
  --version) echo "superclaude stub"; exit 0 ;;
  doctor) if [ -f "$F/doctor_fails" ]; then echo "doctor: unhealthy"; exit 1; fi; echo "doctor: ok"; exit 0 ;;
  install)
    if [ "$2" = "--list" ]; then
      cmds=2; [ -f "$F/wrong_counts" ] && cmds=3
      echo "Core: 1 available, $(ls "$H"/*.md 2>/dev/null | wc -l) installed"
      echo "Commands: $cmds available, $(ls "$H/commands/sc" 2>/dev/null | wc -l) installed"
      echo "Agents: 1 available, $(ls "$H/agents" 2>/dev/null | wc -l) installed"
      echo "Skills: 1 available, $(ls "$H/skills" 2>/dev/null | wc -l) installed"
      exit 0
    fi
    mkdir -p "$H/commands/sc" "$H/agents" "$H/skills/s1" "$H/hooks"
    : > "$H/commands/sc/a.md"; : > "$H/commands/sc/b.md"; : > "$H/agents/x.md"
    : > "$H/skills/s1/SKILL.md"; : > "$H/CLAUDE.md"
    if [ -f "$H/settings.json" ]; then cp "$H/settings.json" "$H/settings.json.bak.$(date +%s%N)"; fi
    echo '{"hooks":{}}' > "$H/settings.json"
    echo '{"mcpServers":{"codegraph":{"command":"x"}}}' > "$HOME/.claude.json"
    if [ -f "$F/leak" ]; then echo "token=$GH_TOKEN"; fi
    if [ -f "$F/drift" ]; then date +%s%N > "$H/drift.txt"; fi
    exit 0 ;;
esac
"""


@pytest.fixture
def stub_bin(tmp_path: Path, repo: Path) -> tuple[Path, Path]:
    flags = tmp_path / "flags"
    flags.mkdir()
    bin_dir = tmp_path / "stub-bin"
    bin_dir.mkdir()
    template = tmp_path / "superclaude.template"
    _write_exec(template, STUB_SUPERCLAUDE.replace("__FLAGS__", str(flags)))
    calls = tmp_path / "pipx-calls.log"
    listing = tmp_path / "pipx-archive-listing.log"
    lsremote = tmp_path / "git-ls-remote.log"
    _write_exec(bin_dir / "claude", '#!/bin/sh\necho "9.9.9 (Claude Code stub)"\n')
    for name in ["node", "uv", "make"]:
        _write_exec(bin_dir / name, "#!/bin/sh\nexit 0\n")
    # A git stand-in: `ls-remote` is the one network verb, answered from the flag files
    # (default: origin lists every commit of the scratch clone; `unreachable` fails like a
    # private origin asked without a credential; `unpublished` lists only another commit).
    # Everything else goes to the real git.
    _write_exec(
        bin_dir / "git",
        "#!/bin/sh\n"
        'if [ "$1" = ls-remote ]; then\n'
        f'  echo "$* GH_TOKEN=${{GH_TOKEN-unset}} HOME=$HOME NOSYSTEM=${{GIT_CONFIG_NOSYSTEM-unset}} CWD=$(pwd)" >> "{lsremote}"\n'
        f'  if [ -f "{flags}/unreachable" ]; then echo "fatal: could not read Username" >&2; exit 128; fi\n'
        f"  if [ -f \"{flags}/unpublished\" ]; then printf '%s\\trefs/heads/other\\n' "
        "0000000000000000000000000000000000000000; exit 0; fi\n"
        f'  "{GIT}" -C "{repo}" rev-list --all | while read -r c; do printf \'%s\\trefs/heads/dev\\n\' "$c"; done\n'
        "  exit 0\n"
        "fi\n"
        f'exec "{GIT}" "$@"\n',
    )
    _write_exec(
        bin_dir / "pipx",
        "#!/bin/sh\n"
        'case "$1" in\n'
        "  install)\n"
        f'    for a in "$@"; do case "$a" in git+*) echo "$a" >> "{calls}" ;; /*) echo "$a" >> "{calls}"; ls -A "$a" >> "{listing}" ;; esac; done\n'
        '    mkdir -p "$PIPX_BIN_DIR" && cp "'
        + str(template)
        + '" "$PIPX_BIN_DIR/superclaude" && chmod +x "$PIPX_BIN_DIR/superclaude" ;;\n'
        "  *) exit 0 ;;\n"
        "esac\n",
    )
    return bin_dir, flags


def _root_of(out: str) -> Path:
    return Path(re.search(r"^ROOT=(\S+)$", out, re.M).group(1))


@not_root
def test_u1_real_path_is_green_and_removes_its_root(repo, tmp_path, stub_bin):
    bin_dir, _flags = stub_bin
    env = _env(tmp_path, bin_dir)
    result = run_script(repo, env, "--scenario", "U1", "--candidate", "HEAD")
    out = result.stdout
    root = _root_of(out)
    try:
        assert result.returncode == 0, out + result.stderr
        assert re.search(r"^pinned claude: 9\.9\.9", out, re.M)
        assert re.search(r"^REAL_HOME_UNCHANGED$", out, re.M)
        assert re.search(r"^RESULT: GREEN$", out, re.M)
        assert (
            "check counts_fresh: ok" in out and "check second_run_unchanged: ok" in out
        )
        assert f"cleanup: removed {root}" in out
        assert not root.exists()
        pinned = (tmp_path / "pipx-calls.log").read_text()
        assert f"{PACKAGE_URL}{_git(repo, 'rev-parse', 'HEAD')}" in pinned
    finally:
        shutil.rmtree(root, ignore_errors=True)


@not_root
def test_u1_real_path_names_each_failed_check_and_keeps_the_root(
    repo, tmp_path, stub_bin
):
    bin_dir, flags = stub_bin
    (flags / "doctor_fails").write_text("")
    (flags / "wrong_counts").write_text("")
    (flags / "drift").write_text("")
    result = run_script(
        repo, _env(tmp_path, bin_dir), "--scenario", "U1", "--candidate", "HEAD"
    )
    out = result.stdout
    root = _root_of(out)
    try:
        assert result.returncode == 1
        red = re.search(r"^RESULT: RED:(.*)$", out, re.M)
        assert red, out
        assert "superclaude_doctor(exit=1,want=0)" in red.group(1)
        assert "counts_fresh" in red.group(1)
        assert "second_run_unchanged" in red.group(1)
        assert "RESULT: GREEN" not in out
        assert root.is_dir() and f"kept for inspection: {root}" in out
    finally:
        shutil.rmtree(root, ignore_errors=True)


@not_root
def test_real_home_change_is_reported_red(repo, tmp_path, stub_bin):
    bin_dir, _flags = stub_bin
    env = _env(tmp_path, bin_dir)
    # a stand-in install that writes into the real HOME the script was started with
    real_skills = Path(env["HOME"]) / ".claude" / "skills"
    pipx = bin_dir / "pipx"
    pipx.write_text(
        pipx.read_text().replace(
            "  install)\n",
            f'  install)\n    mkdir -p "{real_skills}" && echo x > "{real_skills}/intruder"\n',
            1,
        )
    )
    result = run_script(repo, env, "--scenario", "U1", "--candidate", "HEAD")
    root = _root_of(result.stdout)
    try:
        assert result.returncode == 1
        assert re.search(r"^REAL_HOME_CHANGED$", result.stdout, re.M)
        assert "real_home" in re.search(
            r"^RESULT: RED:(.*)$", result.stdout, re.M
        ).group(1)
    finally:
        shutil.rmtree(root, ignore_errors=True)


@not_root
def test_a4_real_path_is_green_when_nothing_leaks_and_keeps_its_root(
    repo, tmp_path, stub_bin
):
    bin_dir, _flags = stub_bin
    env = _env(tmp_path, bin_dir, {"GH_TOKEN": FAKE_GH, "ANTHROPIC_API_KEY": FAKE_AK})
    result = run_script(repo, env, "--scenario", "A4", "--candidate", "HEAD")
    out = result.stdout
    root = _root_of(out)
    try:
        assert result.returncode == 0, out + result.stderr
        assert (
            out.splitlines().count(
                "A4: injected GH_TOKEN len=36 ANTHROPIC_API_KEY len=36"
            )
            == 1
        )
        assert FAKE_GH not in out + result.stderr and FAKE_AK not in out + result.stderr
        assert (
            "A4 leak scan: files under the throwaway root holding either value: 0"
            in out
        )
        assert root.is_dir() and "row A4 greps it" in out
        assert "RESULT: GREEN" in out
    finally:
        shutil.rmtree(root, ignore_errors=True)


@not_root
def test_install_scenario_installs_the_candidate_and_keeps_its_root(
    repo, tmp_path, stub_bin
):
    bin_dir, _flags = stub_bin
    result = run_script(
        repo, _env(tmp_path, bin_dir), "--scenario", "INSTALL", "--candidate", "HEAD"
    )
    out = result.stdout
    root = _root_of(out)
    try:
        assert result.returncode == 0, out + result.stderr
        assert re.search(r"^REAL_HOME_UNCHANGED$", out, re.M)
        assert "RESULT: GREEN" in out
        assert (
            root / "inst" / "home" / ".claude" / "commands" / "sc" / "a.md"
        ).is_file()
        assert (root / "inst" / "home" / ".local" / "bin" / "superclaude").is_file()
    finally:
        shutil.rmtree(root, ignore_errors=True)


@not_root
def test_a4_real_path_is_red_when_the_install_prints_the_token(
    repo, tmp_path, stub_bin
):
    bin_dir, flags = stub_bin
    (flags / "leak").write_text("")
    env = _env(tmp_path, bin_dir, {"GH_TOKEN": FAKE_GH, "ANTHROPIC_API_KEY": FAKE_AK})
    result = run_script(repo, env, "--scenario", "A4", "--candidate", "HEAD")
    root = _root_of(result.stdout)
    try:
        assert result.returncode == 1
        assert "a4_no_leak" in re.search(
            r"^RESULT: RED:(.*)$", result.stdout, re.M
        ).group(1)
        assert "holding either value: 0" not in result.stdout
    finally:
        shutil.rmtree(root, ignore_errors=True)


@not_root
def test_other_scenario_real_path_never_forwards_the_callers_tokens(
    repo, tmp_path, stub_bin
):
    bin_dir, flags = stub_bin
    (flags / "leak").write_text(
        ""
    )  # the stand-in install prints $GH_TOKEN: empty when nothing is forwarded
    env = _env(
        tmp_path,
        bin_dir,
        {"GH_TOKEN": "ghp_" + "Zx9" * 12, "ANTHROPIC_API_KEY": FAKE_AK},
    )
    result = run_script(repo, env, "--scenario", "U1", "--candidate", "HEAD")
    root = _root_of(result.stdout)
    try:
        assert result.returncode == 0, result.stdout
        assert "token=\n" in result.stdout
        assert "Zx9" not in result.stdout
    finally:
        shutil.rmtree(root, ignore_errors=True)


# ---------------------------------------------------------------------------
# Where the package comes from: the git URL, or a local archive of the commit
# ---------------------------------------------------------------------------


def _source_lines(out: str) -> list[str]:
    return [line for line in out.splitlines() if line.startswith("SOURCE:")]


def _pipx_args(tmp_path: Path) -> list[str]:
    log = tmp_path / "pipx-calls.log"
    return log.read_text().split() if log.exists() else []


def _ls_remote_calls(tmp_path: Path) -> list[str]:
    log = tmp_path / "git-ls-remote.log"
    return log.read_text().splitlines() if log.exists() else []


@not_root
def test_dry_run_leaves_the_source_to_run_time_and_makes_no_call(
    repo, tmp_path, guard_bin
):
    for scenario in ["U1", "U2"]:
        out = _dry(repo, tmp_path, guard_bin, scenario).stdout
        assert _source_lines(out) == []
        plan = [line for line in out.splitlines() if line.startswith("PLAN? source:")]
        assert len(plan) == 1 and "decided at run time" in plan[0]
        assert f"{PACKAGE_URL}{_git(repo, 'rev-parse', 'HEAD')}" in out
        assert "pkg-" not in out
    assert _guard_calls(tmp_path) == ""


@not_root
def test_a_reachable_origin_installs_from_the_git_url(repo, tmp_path, stub_bin):
    bin_dir, _flags = stub_bin
    result = run_script(
        repo, _env(tmp_path, bin_dir), "--scenario", "U1", "--candidate", "HEAD"
    )
    root = _root_of(result.stdout)
    try:
        assert result.returncode == 0, result.stdout + result.stderr
        assert _source_lines(result.stdout) == ["SOURCE: git-url"]
        assert _pipx_args(tmp_path) == [
            f"{PACKAGE_URL}{_git(repo, 'rev-parse', 'HEAD')}"
        ]
        calls = _ls_remote_calls(tmp_path)
        assert len(calls) == 1
        # the credential-free https URL, no token, and the scenario's empty HOME
        assert calls[0].startswith("ls-remote https://github.com/Owner/Repo ")
        assert "GH_TOKEN=unset" in calls[0] and f"HOME={root}/u1/home" in calls[0]
        # run outside the checkout (its .git/config may hold an auth header) and without
        # the system git config (a credential helper)
        assert "NOSYSTEM=1" in calls[0]
        cwd = calls[0].split("CWD=", 1)[1].strip()
        assert Path(cwd).resolve() == (root / "u1").resolve()
        assert not Path(cwd).resolve().is_relative_to(repo.resolve())
    finally:
        shutil.rmtree(root, ignore_errors=True)


@not_root
def test_the_source_is_decided_once_for_a_run_with_two_installs(
    repo, tmp_path, stub_bin
):
    bin_dir, _flags = stub_bin
    # U2 installs the baseline and then the candidate; the stand-in settings.json holds no hook,
    # so the verdict is RED, which is not what is checked here.
    result = run_script(
        repo,
        _env(tmp_path, bin_dir),
        "--scenario",
        "U2",
        "--candidate",
        "HEAD",
        "--baseline",
        "HEAD",
    )
    root = _root_of(result.stdout)
    try:
        assert len(_pipx_args(tmp_path)) == 2
        assert _source_lines(result.stdout) == ["SOURCE: git-url"]
        assert len(_ls_remote_calls(tmp_path)) == 1
    finally:
        shutil.rmtree(root, ignore_errors=True)


@not_root
@pytest.mark.parametrize(
    "flag,reason",
    [
        ("unreachable", "origin cannot be read without a credential"),
        ("unpublished", "origin lists no ref at commit "),
    ],
)
def test_an_origin_that_cannot_serve_the_commit_installs_from_a_local_archive(
    repo, tmp_path, stub_bin, flag, reason
):
    bin_dir, flags = stub_bin
    (flags / flag).write_text("")
    (flags / "leak").write_text("")
    env = _env(
        tmp_path,
        bin_dir,
        {"GH_TOKEN": "ghp_" + "Zx9" * 12, "ANTHROPIC_API_KEY": FAKE_AK},
    )
    result = run_script(repo, env, "--scenario", "U1", "--candidate", "HEAD")
    out = result.stdout
    root = _root_of(out)
    try:
        assert result.returncode == 0, out + result.stderr
        assert re.search(r"^RESULT: GREEN$", out, re.M)
        source = _source_lines(out)
        assert len(source) == 1
        assert source[0].startswith(f"SOURCE: local-archive ({reason}")
        # the install step got a folder of the candidate, never a git URL
        sha = _git(repo, "rev-parse", "HEAD")
        assert _pipx_args(tmp_path) == [f"{root}/u1/pkg-{sha[:12]}"]
        assert "src" in (tmp_path / "pipx-archive-listing.log").read_text().split()
        # no credential reached the ls-remote or the install, and none was printed
        assert "GH_TOKEN=unset" in _ls_remote_calls(tmp_path)[0]
        assert "token=\n" in out
        assert "Zx9" not in out + result.stderr
    finally:
        shutil.rmtree(root, ignore_errors=True)


@not_root
def test_a4_with_a_private_origin_keeps_its_injection_and_goes_green(
    repo, tmp_path, stub_bin
):
    bin_dir, flags = stub_bin
    (flags / "unreachable").write_text("")
    env = _env(tmp_path, bin_dir, {"GH_TOKEN": FAKE_GH, "ANTHROPIC_API_KEY": FAKE_AK})
    result = run_script(repo, env, "--scenario", "A4", "--candidate", "HEAD")
    out = result.stdout
    root = _root_of(out)
    try:
        assert result.returncode == 0, out + result.stderr
        assert len(_source_lines(out)) == 1 and "local-archive" in out
        assert (
            out.splitlines().count(
                "A4: injected GH_TOKEN len=36 ANTHROPIC_API_KEY len=36"
            )
            == 1
        )
        assert (
            "A4 leak scan: files under the throwaway root holding either value: 0"
            in out
        )
        assert FAKE_GH not in out + result.stderr and FAKE_AK not in out + result.stderr
        # the fake values stay out of the ls-remote call; only the install steps carry them
        assert "GH_TOKEN=unset" in _ls_remote_calls(tmp_path)[0]
    finally:
        shutil.rmtree(root, ignore_errors=True)


# ---------------------------------------------------------------------------
# The release-testing skill folder reaches the installed skills folder whole
# ---------------------------------------------------------------------------


def test_the_installed_skill_folder_holds_common_sh_next_to_the_scripts(
    tmp_path,
):
    """The scripts source ``common.sh`` from their own folder, so the install must carry it."""
    from superclaude.cli.install_skill import install_skill_command

    skills = tmp_path / "installed-skills"
    ok, message = install_skill_command("sc-release-testing-protocol", skills)
    assert ok, message
    scripts = skills / "sc-release-testing-protocol" / "scripts"
    assert sorted(p.name for p in scripts.iterdir()) == [
        "build-template.sh",
        "common.sh",
        "file-tests.sh",
        "live-session.sh",
        "preflight.sh",
        "promote.sh",
        "record.sh",
        "run-test.sh",
    ]
    for name in (
        "build-template.sh",
        "common.sh",
        "file-tests.sh",
        "preflight.sh",
        "promote.sh",
        "record.sh",
        "run-test.sh",
    ):
        syntax = subprocess.run(
            [BASH, "-n", str(scripts / name)], capture_output=True, text=True
        )
        assert syntax.returncode == 0, (name, syntax.stderr)
    # Run from the installed folder, each script loads its library and prints its own usage.
    for name in (
        "build-template.sh",
        "file-tests.sh",
        "promote.sh",
        "record.sh",
        "run-test.sh",
    ):
        run = subprocess.run(
            [BASH, str(scripts / name)],
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
            timeout=60,
        )
        assert run.returncode == 2, (name, run.stdout, run.stderr)
        assert f"usage: {name}" in run.stderr, (name, run.stderr)


# ---------------------------------------------------------------------------
# Row A1: find_retired compares two sorted lists (issue 1536)
# ---------------------------------------------------------------------------


def _run_find_retired(
    tmp_path: Path, shipped: list[str], installed: list[str]
) -> tuple[str, str]:
    """Run the script's own ``find_retired`` against a scratch candidate and a fake baseline install.

    ``shipped`` are the command names the candidate commit holds, ``installed`` the ones the
    baseline put in the throwaway home. Returns (RETIRED, stderr).
    """
    cand = tmp_path / "cand"
    for name in [*shipped, "README"]:
        path = cand / "src/superclaude/commands" / f"{name}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x\n")
    _git(cand, "init", "-q")
    _git(cand, "add", "-A")
    _git(cand, "commit", "-q", "-m", "scratch")
    cmds = tmp_path / "scenario/home/.claude/commands/sc"
    cmds.mkdir(parents=True)
    for name in [*installed, "README"]:
        (cmds / f"{name}.md").write_text("x\n")
    text = SCRIPT.read_text()
    funcs = [
        re.search(rf"^{name}\(\).*$", text, re.M).group(0)
        for name in ("tree_names", "md_names")
    ]
    funcs.append(re.search(r"^find_retired\(\) \{.*?^\}", text, re.M | re.S).group(0))
    snippet = (
        "COMMIT=HEAD\n"
        + "\n".join(funcs)
        + '\nfind_retired "$1"\nprintf "%s" "$RETIRED"\n'
    )
    env = {**os.environ, **GIT_ENV, "LC_ALL": "C"}
    run = subprocess.run(
        [BASH, "-c", snippet, "bash", str(tmp_path / "scenario")],
        cwd=cand,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )
    return run.stdout, run.stderr


# "cleanup-audit.md" sorts before "cleanup.md", but "cleanup" sorts before "cleanup-audit":
# the order of the names changes when ".md" is stripped, as the real v6.5.0 command set does.
SHIPPED = ["a", "cleanup", "cleanup-audit", "z"]


def test_a1_find_retired_selects_nothing_when_every_installed_command_is_shipped(
    tmp_path,
):
    retired, err = _run_find_retired(tmp_path, SHIPPED, SHIPPED)
    assert "not in sorted order" not in err, err
    assert retired == ""


def test_a1_find_retired_selects_the_command_the_candidate_dropped(tmp_path):
    retired, err = _run_find_retired(tmp_path, SHIPPED, [*SHIPPED, "old"])
    assert "not in sorted order" not in err, err
    assert retired == "old"
