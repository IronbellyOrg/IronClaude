"""The hook script and its registration (issue 612)."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from superclaude.cli.install_hooks import install_hooks

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "src/superclaude/hooks/scripts/preflight-troubleshoot.sh"
COMMAND = "~/.claude/hooks/preflight-troubleshoot.sh"
BASH = shutil.which("bash")


def _stand_in(folder: Path, status: int) -> None:
    """A program named superclaude that records its arguments and its input."""
    program = folder / "superclaude"
    program.write_text(
        "#!/bin/sh\n"
        f'printf \'%s\\n\' "$*" > "{folder}/args"\n'
        f'cat > "{folder}/stdin"\n'
        "echo noise >&2\n"
        "printf reply\n"
        f"exit {status}\n",
        encoding="utf-8",
    )
    program.chmod(0o755)


def _run(folder: Path, data: bytes) -> subprocess.CompletedProcess:
    env = {"PATH": str(folder), "HOME": str(folder)}
    return subprocess.run(
        [BASH, str(SCRIPT)],
        input=data,
        capture_output=True,
        env=env,
        timeout=60,
        check=False,
    )


def _tools(folder: Path) -> None:
    """The stand-in needs cat on the same PATH."""
    os.symlink(shutil.which("cat"), folder / "cat")


@pytest.mark.parametrize("status", [0, 1, 2], ids=["ok", "failed", "blocking code"])
def test_the_input_is_passed_on_byte_for_byte(tmp_path, status) -> None:
    _tools(tmp_path)
    _stand_in(tmp_path, status)
    data = b'{"command_args":"a \\"b\\" $(c) \xc3\xa9"}\n\n trailing '
    done = _run(tmp_path, data)
    assert done.returncode == 0
    assert done.stderr == b""
    assert done.stdout == b"reply"
    assert (tmp_path / "stdin").read_bytes() == data
    assert (tmp_path / "args").read_text() == "preflight troubleshoot --hook\n"


def test_with_no_superclaude_it_exits_0_and_says_nothing(tmp_path) -> None:
    done = _run(tmp_path, b"{}")
    assert (done.returncode, done.stdout, done.stderr) == (0, b"", b"")


def test_the_script_is_executable_in_the_checkout() -> None:
    assert os.access(SCRIPT, os.X_OK)


def test_the_installer_registers_the_hook_once(tmp_path) -> None:
    settings = tmp_path / "settings.json"
    mine = {"type": "command", "command": "/usr/local/bin/my-own-hook.sh"}
    settings.write_text(
        json.dumps(
            {
                "hooks": {
                    "UserPromptExpansion": [{"matcher": "^x$", "hooks": [mine]}],
                    "Stop": [{"hooks": [mine]}],
                }
            }
        ),
        encoding="utf-8",
    )
    for _ in range(2):
        ok, message = install_hooks(target_path=settings)
        assert ok, message
    script = tmp_path / "hooks" / "preflight-troubleshoot.sh"
    assert script.read_bytes() == SCRIPT.read_bytes()
    assert os.access(script, os.X_OK)
    events = json.loads(settings.read_text(encoding="utf-8"))["hooks"]
    ours = [
        (entry.get("matcher"), hook.get("timeout"))
        for entry in events["UserPromptExpansion"]
        for hook in entry["hooks"]
        if hook["command"] == COMMAND
    ]
    assert ours == [("^sc:troubleshoot$", 15)]
    kept = [h for e in events["UserPromptExpansion"] for h in e["hooks"]]
    assert mine in kept
    assert any(mine in entry["hooks"] for entry in events["Stop"])
