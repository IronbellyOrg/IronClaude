"""`superclaude review replay`: recount recorded review panel runs from a hashed input list, with no model call.

Reads only under --root, apart from the input list itself, which may sit anywhere.
"""

from __future__ import annotations

import json
from pathlib import Path

import click

from superclaude.cli.review.caller_eval import replay as rp
from superclaude.cli.review.caller_eval.cases import no_link


def _write(folder: Path, path: Path, text: str) -> None:
    no_link(folder, path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@click.command(name="replay")
@click.option(
    "--root",
    required=True,
    type=click.Path(exists=True, file_okay=False, path_type=Path),
    help="Folder that holds the recorded runs.",
)
@click.option(
    "--inputs",
    required=True,
    type=click.Path(dir_okay=False, path_type=Path),
    help="The input list: every file of every run with its sha256.",
)
@click.option(
    "--out",
    type=click.Path(file_okay=False, path_type=Path),
    help="Output folder for replay.json.",
)
@click.option(
    "--write-inputs",
    is_flag=True,
    help="Find the runs under --root and write the input list; count nothing.",
)
def command(root: Path, inputs: Path, out: Path | None, write_inputs: bool) -> None:
    """Recount the recorded review runs listed in --inputs."""
    if write_inputs:
        _write(inputs.parent, inputs, rp.build_inputs(root))
        click.echo(json.dumps({"written": str(inputs)}))
        return
    if out is None:
        raise click.UsageError("--out is required unless --write-inputs is given")
    result = rp.replay(root, inputs)
    _write(
        out, out / "replay.json", json.dumps(result, indent=2, sort_keys=True) + "\n"
    )
    click.echo(
        json.dumps({"written": str(out / "replay.json"), "runs": result["runs"]})
    )
