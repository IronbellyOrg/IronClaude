"""The driver runs from the installed skill by the documented command, from any working directory (design section 8)."""

import shutil
import subprocess
from pathlib import Path

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
DRIVER = SKILL / "scripts" / "iterplan.py"


def run_driver(cwd, *argv):
    cmd = ["uv", "run", "--no-project", "python", str(DRIVER), *argv]
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=120)


def test_the_driver_runs_by_the_documented_command_from_another_directory_and_the_library_imports(
    tmp_path,
):
    other = tmp_path / "elsewhere"
    other.mkdir()
    # a planted module in the working directory must not shadow the skill's own library
    (other / "lib").mkdir()
    (other / "lib" / "__init__.py").write_text(
        "raise SystemExit('the working directory was imported')\n"
    )
    done = run_driver(other, "ruling", "list", "--run", str(tmp_path / "no-such-run"))
    assert done.returncode == 2, done.stderr
    lines = [ln for ln in done.stdout.splitlines() if ln.startswith("ITERPLAN ")]
    assert len(lines) == 1 and "E-ITER-RUN-NOT-FOUND" in lines[0], (
        done.stdout + done.stderr
    )


def test_a_full_verb_round_trip_through_the_command_line(tmp_path):
    import sys
    from datetime import datetime, timezone

    sys.path.insert(0, str(SKILL / "scripts"))
    from lib import state

    run = state.create_run(
        tmp_path / "runs",
        "Iteration 4",
        datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc),
        "s1",
    )
    shutil.copy(
        Path(__file__).parent / "fixtures" / "team-sample.json",
        run.path / "config.lock.json",
    )
    done = run_driver(
        tmp_path,
        "ruling",
        "add",
        "--kind",
        "route",
        "--key",
        "WEB-12",
        "--value",
        "manual",
        "--reason",
        "r",
        "--source",
        "s",
        "--run",
        str(run.path),
        "--session",
        "s1",
    )
    assert done.returncode == 0, done.stdout + done.stderr
    listed = run_driver(
        tmp_path, "ruling", "list", "--run", str(run.path), "--session", "s1"
    )
    assert (
        listed.returncode == 0
        and "route" in listed.stdout
        and "WEB-12" in listed.stdout
    )
    other = run_driver(
        tmp_path, "ruling", "list", "--run", str(run.path), "--session", "intruder"
    )
    assert other.returncode == 4 and "E-ITER-RUN-LOCKED" in other.stdout
