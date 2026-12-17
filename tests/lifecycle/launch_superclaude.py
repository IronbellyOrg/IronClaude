"""The ``superclaude`` entry the matrix puts first on ``PATH`` (run through a two-line shim).

Call form: ``launch_superclaude.py --shim-id <id> <superclaude argv...>``. It puts the selected
source tree (``LIFECYCLE_SUPERCLAUDE_SRC``, default the checkout's ``src``) first on
``sys.path``, records which copy of the package answered, runs the real command with click's
default standalone mode (so exit codes, usage errors and what the parent reads on stdout and
stderr stay the same) and, for ``sweep run`` only, records what the sweep found. Receipt lines
are opened with ``O_APPEND``, written in one ``write`` and kept under 4096 bytes. The shim id is
a literal argument, never an environment variable: ``relay.run_sweep`` passes no ``env``, and a
variable would reach the grandchild whichever executable ``shutil.which`` picked.
Standard library plus the selected tree's ``superclaude`` (Python 3.10).
"""

from __future__ import annotations

import io
import json
import os
import sys
from pathlib import Path


def _receipt(entry: dict) -> None:
    path = os.environ.get("LIFECYCLE_RECEIPT", "")
    if not path:
        return
    data = (json.dumps(entry) + "\n").encode("utf-8")
    if (
        len(data) >= 4096
    ):  # ids and counts only: drop the long list rather than split a line
        entry = {k: v for k, v in entry.items() if k != "ask_ids"}
        data = (json.dumps(entry) + "\n").encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)


def _sweep_result(text: str, code: int) -> dict:
    entry = {"kind": "sweep-result", "pid": os.getpid(), "exit": code}
    try:
        payload = json.loads(text)
        scope = payload["scope"]
        entry.update(
            scope_root=scope["root"],
            scope_runs=list(scope["runs"]),
            ask_ids=[a["ask_id"] for a in payload["asks"]],
            coverage_complete=payload["ask_coverage"]["complete"],
        )
    except (ValueError, KeyError, TypeError):
        entry["parse"] = False
    return entry


def main(argv: list[str]) -> None:
    if argv[:1] != ["--shim-id"] or len(argv) < 2:
        sys.exit("usage: launch_superclaude.py --shim-id <id> <superclaude argv...>")
    shim_id, args = argv[1], argv[2:]
    src = os.environ.get("LIFECYCLE_SUPERCLAUDE_SRC")
    sys.path.insert(0, src or str(Path(__file__).resolve().parents[2] / "src"))
    import superclaude

    _receipt(
        {
            "kind": "superclaude",
            "shim": shim_id,
            "argv": args,
            "module_file": superclaude.__file__,
            "pid": os.getpid(),
            "ppid": os.getppid(),
        }
    )
    from superclaude.cli.main import main as cli_main

    sweeping = args[:2] == ["sweep", "run"]
    real_stdout = sys.stdout
    if sweeping:
        sys.stdout = captured = io.StringIO()
    code: object = 0
    try:
        cli_main(args=args, prog_name="superclaude")
    except SystemExit as exc:
        code = exc.code
    finally:
        if sweeping:
            sys.stdout = real_stdout
            text = captured.getvalue()
            real_stdout.write(text)
            real_stdout.flush()
            exit_code = code if isinstance(code, int) else (0 if code is None else 1)
            _receipt(_sweep_result(text, exit_code))
    sys.exit(code)


if __name__ == "__main__":
    main(sys.argv[1:])
