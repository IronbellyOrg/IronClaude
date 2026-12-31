"""Starting the command line tool must not load the HTTP client."""

from __future__ import annotations

import subprocess
import sys


def test_importing_the_command_line_tool_loads_no_http_client():
    # A fresh interpreter, so modules that other tests imported do not count.
    probe = (
        "import sys, superclaude.cli.main\n"
        "print([m for m in sys.modules if m.split('.')[0] == 'httpx'])"
    )
    done = subprocess.run(
        [sys.executable, "-c", probe], capture_output=True, text=True, check=True
    )
    assert done.stdout.strip() == "[]"
