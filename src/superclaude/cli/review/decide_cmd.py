"""`superclaude review decide`: registration shim for the decide command group."""

from __future__ import annotations

from superclaude.cli.review.decide.commands import decide_group as command
from superclaude.cli.review.decide.pipeline.preflight import HELP as _PREFLIGHT_HELP

# `commands.py` is edited by Tasks 1 and 2 only (plan 2, M03) and gives each new subcommand a
# one-line summary. The preflight command has two modes, and click prints only this text for
# `preflight --help`, so the longer text lives with the code it describes and is set here.
command.commands["preflight"].help = _PREFLIGHT_HELP

__all__ = ["command"]
