"""Eval subcommands create their files owner-only, whatever umask the shell has."""

from __future__ import annotations

import os
import stat
from types import SimpleNamespace

from click.testing import CliRunner

from superclaude.cli.review.decide.eval import cases, cli


def test_a_subcommand_writes_private_files_owner_only_and_restores_the_umask(
    tmp_path, monkeypatch
):
    target = tmp_path / "keys" / "c01.key.json"
    fake = SimpleNamespace(
        harvest_main=lambda args: cases.write_json(target, {"owner_words": "x"})
    )
    monkeypatch.setattr(cli.importlib, "import_module", lambda name: fake)
    before = os.umask(0o022)  # a shell that lets others read
    try:
        result = CliRunner().invoke(cli.eval_group, ["harvest"])
        assert os.umask(0o022) == 0o022  # the shell's umask is back after the command
    finally:
        os.umask(before)
    assert result.exit_code == 0, result.output
    assert stat.S_IMODE(target.stat().st_mode) == 0o600
    assert stat.S_IMODE(target.parent.stat().st_mode) == 0o700
