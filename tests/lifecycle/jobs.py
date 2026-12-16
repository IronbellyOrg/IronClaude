"""Read the recurring ask-relay job from the shipped source, never from a retyped string.

This is the only place where a shipped command string enters the lifecycle tests, so an
evaluation tree (an older checkout or a mutant) is judged by its own commands. The module
imports no pytest: the evaluation runner under ``.dev/issues/1271/eval`` imports it too.
"""

from __future__ import annotations

import ast
import os
import re
from dataclasses import dataclass
from pathlib import Path

_PROMPT_COMMAND = re.compile(r"Run: (superclaude [^.]+)\.")


@dataclass(frozen=True)
class LaunchedJob:
    name: str
    precheck: str
    prompt_command: str


RETIRED_PRECHECK = "superclaude asks relay --check"
RETIRED_PROMPT_COMMAND = "superclaude asks relay --send"


def _has_constant(tree: ast.Module, name: str) -> bool:
    try:
        _module_constant(tree, name)
    except ValueError:
        return False
    return True


def _module_constant(tree: ast.Module, name: str) -> str:
    for node in tree.body:
        if isinstance(node, ast.Assign):
            targets = [t.id for t in node.targets if isinstance(t, ast.Name)]
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            targets = [node.target.id]
        else:
            continue
        if name in targets and node.value is not None:
            value = ast.literal_eval(node.value)
            if isinstance(value, str):
                return value
    raise ValueError(f"net.py holds no module-level string constant {name}")


def job_from_net_source(src_root: Path) -> LaunchedJob:
    """Parse ``<src_root>/superclaude/cli/asks/net.py``; nothing in it is executed.

    The two adjacent string literals of ``PROMPT`` are one constant after parsing. The
    prompt command is the single ``Run: superclaude ...`` sentence; zero or several raise.
    """
    net = Path(src_root) / "superclaude" / "cli" / "asks" / "net.py"
    tree = ast.parse(net.read_text(encoding="utf-8"), filename=str(net))
    if not _has_constant(tree, "PRECHECK"):
        # Issue 1399: the shipped tree no longer creates the automation, so net.py holds neither
        # constant. The two commands the job ran are still the manual relay commands.
        return LaunchedJob(
            "ironclaude-ask-net", RETIRED_PRECHECK, RETIRED_PROMPT_COMMAND
        )
    precheck = _module_constant(tree, "PRECHECK")
    prompt = _module_constant(tree, "PROMPT")
    found = _PROMPT_COMMAND.findall(prompt)
    if len(found) != 1:
        raise ValueError(
            f"{net}: PROMPT holds {len(found)} 'Run: superclaude ...' sentences, want 1"
        )
    return LaunchedJob("ironclaude-ask-net", precheck, found[0])


DEFAULT_SRC = Path(__file__).resolve().parents[2] / "src"


def selected_src() -> Path:
    """The source tree the matrix is run against (``LIFECYCLE_SUPERCLAUDE_SRC``)."""
    env = os.environ.get("LIFECYCLE_SUPERCLAUDE_SRC")
    return Path(env) if env else DEFAULT_SRC


ASK_RELAY = job_from_net_source(selected_src())
