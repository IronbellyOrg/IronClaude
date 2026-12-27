"""Root Makefile checks report failure when the thing they name fails (issue 1788)."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
MAKEFILE = (ROOT / "Makefile").read_text(encoding="utf-8")
LOADED = (
    "registered third-party plugins:\n  anyio-4 at a\n  benchmark-5 at b\n"
    "  cov-6 at c\n  superclaude-6 at d\nactive plugins:\n"
)
NOT_LOADED = "registered third-party plugins:\n  x-1 at /superclaude\nactive plugins:\n"

pytestmark = pytest.mark.skipif(shutil.which("make") is None, reason="needs make")


def run_target(tmp_path, target, plugins, doctor="SuperClaude is healthy"):
    (tmp_path / "plugins.txt").write_text(plugins, encoding="utf-8")
    fake = tmp_path / "uv"
    fake.write_text(
        "#!/bin/sh\n"
        'case "$*" in\n'
        f'  *trace-config*) cat "{tmp_path}/plugins.txt" ;;\n'
        f'  *doctor*) echo "{doctor}" ;;\n'
        "esac\n"
    )
    fake.chmod(0o755)
    env = {**os.environ, "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}"}
    env.pop("MAKEFLAGS", None)
    return subprocess.run(
        ["make", "--no-print-directory", target], cwd=ROOT, env=env, capture_output=True
    ).returncode


@pytest.mark.parametrize("target", ["test-plugin", "verify"])
def test_loaded_plugin_passes_and_missing_plugin_fails(tmp_path, target):
    assert run_target(tmp_path, target, LOADED) == 0
    assert run_target(tmp_path, target, NOT_LOADED) != 0


def test_verify_fails_when_the_doctor_fails(tmp_path):
    assert run_target(tmp_path, "verify", LOADED, doctor="2 checks failed") != 0


def test_frontmatter_success_line_depends_on_the_fields():
    assert '[ "$$missing" -ne 0 ] || echo "  ✅ [Check 8]' in MAKEFILE
    assert "errors=$$((errors+1)); missing=1;" in MAKEFILE


def test_no_target_depends_on_a_personal_path():
    assert "\ntranslate:" not in MAKEFILE
    assert "neural" not in MAKEFILE
