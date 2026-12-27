"""Tests for ``scripts/live-session.sh`` of the sc-release-testing-protocol skill.

A fake ``coder`` (its ``ssh`` runs the command locally, its ``update`` and ``port-forward``
record their call) and a fake ``orca`` (records each call, answers from canned JSON) are put
first on ``PATH``. No network, no workspace, no Orca server.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import time
import uuid
from pathlib import Path

import pytest

from tests.skills.release_testing_fakes import BASH, JQ

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-release-testing-protocol"
    / "scripts"
    / "live-session.sh"
)
HEAD = "a" * 40
OLD = "b" * 40
WS = "nobody/rt-fake-ws-0"  # no real port forward can have this name

pytestmark = pytest.mark.skipif(
    BASH is None or JQ is None or shutil.which("setsid") is None,
    reason="bash, jq and setsid are needed",
)

FAKE_CODER = r"""#!/bin/bash
printf 'coder %s\n' "$*" >>"$FAKE_LOG"
case "$1" in
ssh)
    [ -z "${FAKE_SSH_DOWN:-}" ] || { echo "error: workspace not reachable" >&2; exit 255; }
    while [ "$1" != -- ]; do shift; done
    shift
    cmd="$*"
    exec bash -c "${cmd//\/etc\/aidev02\/ironclaude-provenance/$FAKE_PROV}" ;;
update) [ -z "${FAKE_UPDATE_SHA:-}" ] || printf 'git_sha=%s\n' "$FAKE_UPDATE_SHA" >"$FAKE_PROV" ;;
esac
exit 0
"""

FAKE_ORCA = r"""#!/bin/bash
printf 'orca %s\n' "$*" >>"$FAKE_LOG"
if [ -n "${FAKE_DOWN:-}" ]; then
    echo '{"ok":false,"error":{"code":"runtime_unavailable","message":"Could not connect"}}'
    exit 1
fi
case "$1 $2" in
"environment list")
    echo '{"ok":true,"result":{"environments":[{"name":"rt-env","endpoints":[{"endpoint":"ws://127.0.0.1:16768"}]}]}}' ;;
"worktree list")
    n=$(cat "$FAKE_SILENT" 2>/dev/null || echo 0)
    if [ "$n" -gt 0 ]; then echo $((n - 1)) >"$FAKE_SILENT"; exit 1; fi
    echo '{"ok":true}' ;;
"agent launch") echo '{"ok":true,"result":{"outcome":{"handle":"term_agent1"}}}' ;;
"terminal create") echo '{"ok":true,"result":{"terminal":{"handle":"term_shell1"}}}' ;;
"terminal wait") echo "${FAKE_WAIT:-{\"ok\":true,\"result\":{\"wait\":{\"satisfied\":true,\"status\":\"running\"}}}}" ;;
"terminal read") [ -z "${FAKE_READ_FAIL:-}" ] || { echo "error: runtime_unavailable"; exit 1; }
    printf 'handle: x\nstatus: %s\n\nthe screen text\n' "${FAKE_STATUS:-running}" ;;
"terminal close") [ -z "${FAKE_CLOSE_FAIL:-}" ] || { echo "$FAKE_CLOSE_FAIL"; exit 1; }
    echo '{"ok":true}' ;;
*) echo '{"ok":true}' ;;
esac
"""


class Live:
    """The fakes, the private state folder, and one way to run the script."""

    def __init__(self, tmp: Path) -> None:
        self.tmp = tmp
        bin_dir = tmp / "bin"
        bin_dir.mkdir()
        for name, text in (("coder", FAKE_CODER), ("orca", FAKE_ORCA)):
            (bin_dir / name).write_text(text, encoding="utf-8")
            (bin_dir / name).chmod(0o755)
        self.log = tmp / "calls.log"
        self.log.write_text("", encoding="utf-8")
        for decoy in (
            "shells",
            "sources",
            "path-firsts",
        ):  # match shell? source? path-first?
            (tmp / decoy).write_text("", encoding="utf-8")
        self.prov = tmp / "provenance"
        self.state = tmp / "state"
        self.scratch = Path(
            f"/tmp/rt-live-test-{uuid.uuid4().hex[:8]}"
        )  # this test's folders
        self.env = {
            **os.environ,
            "PATH": f"{bin_dir}:{os.environ['PATH']}",
            "XDG_STATE_HOME": str(self.state),
            "FAKE_LOG": str(self.log),
            "FAKE_PROV": str(self.prov),
            "FAKE_SILENT": str(tmp / "silent"),
            "RELEASE_TESTING_LIVE_POLL": "0",
        }

    def run(self, *args: str, **env: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [BASH, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            env={**self.env, **env},
            cwd=self.tmp,  # a folder holding the decoys
            timeout=60,
        )

    def calls(self, tool: str) -> list[str]:
        return [
            ln for ln in self.log.read_text().splitlines() if ln.startswith(tool + " ")
        ]

    def run_file(self) -> Path:
        return self.state / "rt-live" / "rt-env.handles"

    def ready(self, **env: str) -> subprocess.CompletedProcess[str]:
        return self.run(
            "ready",
            "--workspace",
            WS,
            "--environment",
            "rt-env",
            "--head",
            HEAD,
            "--version",
            "stg-v2",
            **env,
        )

    def setup(self, text: str, *extra: str) -> subprocess.CompletedProcess[str]:
        block = self.tmp / "block.sh"
        block.write_text(text, encoding="utf-8")
        args = ["--workspace", WS, "--environment", "rt-env", "--file", str(block)]
        return self.run("setup", *args, *extra)


@pytest.fixture()
def live(tmp_path: Path):
    made = Live(tmp_path)
    yield made
    # only what this test made: the prefix holds a name of its own
    for made_path in Path("/tmp").glob(
        f"{made.scratch.name}.*"
    ):  # folders and .rt-env files
        if made_path.is_dir():
            shutil.rmtree(made_path, ignore_errors=True)
        else:
            made_path.unlink(missing_ok=True)


def last(res: subprocess.CompletedProcess[str]) -> str:
    return res.stdout.rstrip("\n").splitlines()[-1]


def test_ready_updates_only_when_the_commit_differs(live: Live) -> None:
    live.prov.write_text(f"git_sha={HEAD}\n")
    res = live.ready()
    assert res.returncode == 0, res.stdout
    assert last(res) == f"LIVE ready workspace={WS} head={HEAD} version=stg-v2"
    assert not [c for c in live.calls("coder") if c.startswith("coder update")]
    live.prov.write_text(f"git_sha={OLD}\n")
    res = live.ready(FAKE_UPDATE_SHA=HEAD)
    assert res.returncode == 0, res.stdout
    assert last(res) == f"LIVE ready workspace={WS} head={HEAD} version=stg-v2"
    assert [c for c in live.calls("coder") if c.startswith("coder update")] == [
        f"coder update {WS} --template-version stg-v2 -y"
    ]


def test_ready_reports_commit_differs_at_the_bound(live: Live) -> None:
    live.prov.write_text(f"git_sha={OLD}\n")
    res = live.ready(RELEASE_TESTING_LIVE_READY_BOUND="0")
    assert res.returncode == 1
    assert last(res).startswith(f"LIVE not_ready why=commit_differs workspace={WS} ")


def test_ready_restarts_a_silent_forward(live: Live) -> None:
    live.prov.write_text(f"git_sha={HEAD}\n")
    (live.tmp / "silent").write_text("1")
    res = live.ready()
    assert res.returncode == 0, res.stdout
    assert last(res).startswith("LIVE ready ")
    want = f"coder port-forward {WS} --tcp 16768:6768"
    for _ in range(50):  # the forward starts in the background
        if want in live.calls("coder"):
            break
        time.sleep(0.1)
    assert want in live.calls("coder")
    assert len([c for c in live.calls("orca") if "worktree list" in c]) == 2


def test_ready_refuses_while_a_session_is_open(live: Live) -> None:
    live.run_file().parent.mkdir(parents=True)
    live.run_file().write_text("term_agent1\n")
    res = live.ready()
    assert res.returncode == 1
    assert last(res).startswith("LIVE refuse sessions_open: ")
    assert live.calls("coder") == []


def test_setup_saves_the_env_file_and_the_settings_with_path_first(live: Live) -> None:
    res = live.setup(
        f'S=$(mktemp -d {live.scratch}.XXXXXX)\nmkdir -p "$S/bin" "$S/w"\n'
        'export G_AUDIT="$S/audit log"\nstand_in() { echo hi; }\ncd "$S/w"\n',
        "--path-first",
        "../bin",
    )
    assert res.returncode == 0, res.stdout
    folder = last(res).split()[2].removeprefix("folder=")
    assert last(res) == f"LIVE setup folder={folder} env={folder}.rt-env"
    s = folder.removesuffix("/w")
    env = Path(f"{folder}.rt-env").read_text()
    assert f'declare -- S="{s}"' in env and "stand_in ()" in env
    assert "PATH=" not in env
    # a later --source reads it: no shell option variable such as SHELLOPTS is saved
    assert subprocess.run([BASH, "-c", f". '{folder}.rt-env'"]).returncode == 0
    settings = json.loads(Path(folder, ".claude", "settings.local.json").read_text())
    assert settings["env"]["G_AUDIT"] == f"{s}/audit log"
    assert settings["env"]["PATH"].startswith(f"{folder}/../bin:")
    add = f"orca repo add --path {folder} --kind folder --environment rt-env --json"
    assert add in live.calls("orca")


def test_setup_writes_no_settings_file_when_nothing_is_exported(live: Live) -> None:
    res = live.setup(f'S=$(mktemp -d {live.scratch}.XXXXXX)\ncd "$S"\n')
    assert res.returncode == 0, res.stdout
    folder = last(res).split()[2].removeprefix("folder=")
    assert os.listdir(folder) == []  # a check such as ls -A "$S" still holds
    assert Path(f"{folder}.rt-env").is_file()


def test_setup_refuses_a_block_whose_command_failed(live: Live) -> None:
    # the final cd succeeds, but the command before it failed: no save, no orca call
    res = live.setup(f'S=$(mktemp -d {live.scratch}.XXXXXX)\nfalse\ncd "$S"\n')
    assert res.returncode == 1
    assert last(res).startswith("LIVE refuse ssh_failed: ")
    assert live.calls("orca") == []


def test_setup_refuses_a_block_whose_pipeline_failed(live: Live) -> None:
    res = live.setup(f'S=$(mktemp -d {live.scratch}.XXXXXX)\nfalse | cat\ncd "$S"\n')
    assert res.returncode == 1
    assert last(res).startswith("LIVE refuse ssh_failed: ")
    assert live.calls("orca") == []


def test_setup_refuses_when_the_settings_file_cannot_be_written(live: Live) -> None:
    # a file where the .claude folder must go: with --path-first the shim PATH would be lost
    res = live.setup(
        f'S=$(mktemp -d {live.scratch}.XXXXXX)\n: >"$S/.claude"\ncd "$S"\n',
        "--path-first",
        "../bin",
    )
    assert res.returncode == 1
    assert "__RT_SAVE_FAILED settings" in last(res)
    assert live.calls("orca") == []


def test_setup_refuses_when_the_save_cannot_write(live: Live) -> None:
    # a folder where the env file must go: the save fails and leaves no temporary file
    res = live.setup(
        f'S=$(mktemp -d {live.scratch}.XXXXXX)\nmkdir "$S.rt-env"\ncd "$S"\n'
    )
    assert res.returncode == 1
    assert last(res).startswith("LIVE refuse ssh_failed: ")
    assert "__RT_SAVE_FAILED" in last(res)
    assert live.calls("orca") == []
    assert list(Path("/tmp").glob(f"{live.scratch.name}.*.rt-env.*")) == []
    assert [
        f
        for d in Path("/tmp").glob(f"{live.scratch.name}.*.rt-env")
        for f in d.iterdir()
    ] == []


def test_setup_refuses_a_folder_outside_tmp(live: Live) -> None:
    res = live.setup("cd /\n")
    assert res.returncode == 1
    assert last(res).startswith("LIVE refuse not_scratch: ")
    assert live.calls("orca") == []


def test_check_reports_the_block_exit_and_refuses_when_the_block_never_ran(
    live: Live,
) -> None:
    block = live.tmp / "check.sh"
    block.write_text("echo checked\nexit 3\n", encoding="utf-8")
    args = ["check", "--workspace", WS, "--file", str(block)]
    res = live.run(*args)
    assert res.returncode == 0, res.stdout
    assert res.stdout.splitlines()[-2:] == ["checked", "LIVE check exit=3"]
    res = live.run(*args, FAKE_SSH_DOWN="1")  # coder ssh fails before any bash runs
    assert res.returncode == 1
    assert last(res).startswith("LIVE refuse ssh_failed: ")


def test_open_launches_a_terminal_session_and_saves_the_screen(live: Live) -> None:
    out = live.tmp / "screens" / "g01.txt"
    args = ["--environment", "rt-env", "--folder", "/tmp/rt-x", "--line", "/sc:help"]
    res = live.run("open", *args, "--out", str(out))
    assert res.returncode == 0, res.stdout
    assert last(res) == f"LIVE idle terminal=term_agent1 screen={out}"
    calls = live.calls("orca")
    (launch,) = [c for c in calls if "agent launch" in c]
    (register,) = [c for c in calls if "repo add" in c]
    assert (
        register
        == "orca repo add --path /tmp/rt-x --kind folder --environment rt-env --json"
    )
    assert calls.index(register) < calls.index(launch)
    assert launch.startswith(
        "orca agent launch --agent claude --worktree path:/tmp/rt-x --surface terminal "
        "--prompt /sc:help --environment rt-env"
    )
    assert "the screen text" in out.read_text()
    assert live.run_file().read_text() == "term_agent1\n"


def test_send_to_a_blocked_session_prints_blocked(live: Live) -> None:
    live.run_file().parent.mkdir(parents=True)
    live.run_file().write_text("term_agent1\n")
    blocked = {
        "ok": True,
        "result": {
            "wait": {"satisfied": False, "status": "running", "blockedReason": "menu"}
        },
    }
    out = live.tmp / "s.txt"
    args = ["--environment", "rt-env", "--terminal", "term_agent1", "--line", "next"]
    res = live.run("send", *args, "--out", str(out), FAKE_WAIT=json.dumps(blocked))
    assert res.returncode == 1
    assert last(res) == f"LIVE blocked terminal=term_agent1 reason=menu screen={out}"
    assert [c for c in live.calls("orca") if "terminal send" in c]


def test_send_with_no_screen_is_never_idle(live: Live) -> None:
    live.run_file().parent.mkdir(parents=True)
    live.run_file().write_text("term_agent1\n")
    out = live.tmp / "s.txt"
    args = ["--environment", "rt-env", "--terminal", "term_agent1", "--line", "next"]
    res = live.run("send", *args, "--out", str(out), FAKE_READ_FAIL="1")
    assert res.returncode == 1
    assert (
        last(res)
        == f"LIVE blocked terminal=term_agent1 reason=read_failed screen={out}"
    )


def test_send_refuses_a_handle_this_run_did_not_open(live: Live) -> None:
    out = live.tmp / "s.txt"
    args = ["--environment", "rt-env", "--terminal", "term_someone_else"]
    res = live.run("send", *args, "--line", "hello", "--out", str(out))
    assert res.returncode == 1
    assert last(res).startswith("LIVE refuse not_opened: ")
    assert live.calls("orca") == []


def test_close_drops_the_handle_only_when_the_terminal_is_proved_gone(
    live: Live,
) -> None:
    live.run_file().parent.mkdir(parents=True)
    live.run_file().write_text("term_a\n")
    args = ["close", "--environment", "rt-env", "--terminal", "term_a"]
    res = live.run(*args, FAKE_DOWN="1")  # Orca answers nothing
    assert res.returncode == 1
    assert last(res).startswith("LIVE refuse orca_failed: ")
    assert live.run_file().read_text() == "term_a\n"
    res = live.run(*args, FAKE_CLOSE_FAIL='{"ok":false}', FAKE_STATUS="exited")
    assert res.returncode == 0, res.stdout
    assert last(res) == "LIVE closed terminal=term_a"
    assert live.run_file().read_text() == ""


@pytest.mark.parametrize(
    "verb,flag,value",
    [
        ("ready", "--workspace", "-x"),
        ("ready", "--workspace", "a/b/c"),
        ("ready", "--workspace", "a b"),
        ("ready", "--version", "-x"),
        ("ready", "--version", "v1;ls"),
        ("ready", "--version", "v1\nv2"),
        ("open", "--folder", "-x"),
        ("open", "--folder", "/tmp/a\tb"),
        ("send", "--terminal", "-x"),
        ("close", "--terminal", "term\x1b"),
    ],
)
def test_a_value_that_could_be_read_as_an_option_is_a_usage_error(
    live: Live, verb: str, flag: str, value: str
) -> None:
    flags = {
        "ready": {"--workspace": WS, "--head": HEAD, "--version": "stg-v2"},
        "open": {"--folder": "/tmp/rt-x", "--line": "x", "--out": "s.txt"},
        "send": {"--terminal": "term_a", "--line": "x", "--out": "s.txt"},
        "close": {"--terminal": "term_a"},
    }[verb]
    flags = {"--environment": "rt-env", **flags, flag: value}
    res = live.run(verb, *[word for pair in flags.items() for word in pair])
    assert res.returncode == 2, (res.stdout, res.stderr)
    assert live.log.read_text() == ""


def test_the_workspace_the_skill_names_is_still_accepted(live: Live) -> None:
    block = live.tmp / "check.sh"
    block.write_text("true\n", encoding="utf-8")
    res = live.run("check", "--workspace", "clay/rt-staging-1478", "--file", str(block))
    assert res.returncode == 0, (res.stdout, res.stderr)


def test_setup_keeps_both_saved_files_to_their_owner(live: Live) -> None:
    res = live.setup(
        f'umask 022\nS=$(mktemp -d {live.scratch}.XXXXXX)\nexport G_A=1\ncd "$S"\n'
    )
    assert res.returncode == 0, res.stdout
    folder = last(res).split()[2].removeprefix("folder=")
    for path in (
        Path(f"{folder}.rt-env"),
        Path(folder, ".claude", "settings.local.json"),
    ):
        assert path.stat().st_mode & 0o077 == 0, path


def test_setup_never_writes_through_a_link_at_a_guessable_name(live: Live) -> None:
    res = live.setup(
        f'S=$(mktemp -d {live.scratch}.XXXXXX)\nmkdir "$S/.claude"\n'
        'ln -s "$S/seen-env" "$S.rt-env.tmp"\n'
        'ln -s "$S/seen-settings" "$S/.claude/settings.local.json.tmp"\n'
        'export G_A=1\ncd "$S"\n'
    )
    assert res.returncode == 0, res.stdout
    folder = Path(last(res).split()[2].removeprefix("folder="))
    assert not (folder / "seen-env").exists()
    assert not (folder / "seen-settings").exists()


def test_the_site_specific_file_and_port_are_named(live: Live) -> None:
    header = SCRIPT.read_text().split("\nset -f", 1)[0]
    assert "/etc/aidev02/ironclaude-provenance" in header and "6768" in header
    res = live.ready(RELEASE_TESTING_LIVE_READY_BOUND="0")  # no provenance file
    assert res.returncode == 1
    assert "could not read /etc/aidev02/ironclaude-provenance" in last(res)
