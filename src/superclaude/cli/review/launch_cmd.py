"""`superclaude review check-launch`: may an agent type be started by name here?"""

from __future__ import annotations

import json
import sys

import click

from superclaude.cli.review import launch


@click.command(name="check-launch")
@click.option(
    "--launch-role",
    "launch_role",
    required=True,
    help="Agent type about to be started, such as reflect-reviewer.",
)
def command(launch_role) -> None:
    """Whether no project agent file may take that agent's name: prints JSON
    {"passed": bool, "file": the file or folder that stops the start, or null} and
    exits 1 when not passed. The check `review panel resolve --launch-role` makes, for a
    start that takes no resolved route."""
    found = launch.refused_file(launch_role)
    click.echo(json.dumps({"passed": found is None, "file": found}))
    if found is not None:
        sys.exit(1)
