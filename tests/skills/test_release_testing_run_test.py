"""Tests for ``scripts/run-test.sh`` of the sc-release-testing-protocol skill.

Each test builds a scratch git repository (``ScratchRepo``) that also holds small step files of
its own under ``docs/testing/release/``, named as the real catalogue names them, and runs the real
script on the commit that holds them. The install of a group row is a stand-in ``e2e-install.sh``
committed with the fixture. ``record.sh result`` runs against the fake ``gh``. No network.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest

from tests.skills.release_testing_fakes import (
    BASH,
    FAKE_UV,
    GIT,
    JQ,
    ScratchRepo,
    random_roles,
)
from tests.skills.test_release_testing_record import ROW_N, SCAN_SCRIPT, arm, sub

SKILL_DIR = (
    Path(__file__).resolve().parents[2]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-release-testing-protocol"
)
RUNNER = SKILL_DIR / "scripts" / "run-test.sh"
RECORD = SKILL_DIR / "scripts" / "record.sh"

pytestmark = pytest.mark.skipif(
    GIT is None or BASH is None or JQ is None,
    reason="git, bash and jq are all needed to run the runner",
)

STUB_INSTALL = """#!/bin/bash
R=$(mktemp -d /tmp/rt-install.XXXXXXXX)
mkdir -p "$R/inst/home/.local/bin" "$R/inst/shims"
printf '#!/bin/sh\\necho candidate superclaude\\n' > "$R/inst/home/.local/bin/superclaude"
chmod +x "$R/inst/home/.local/bin/superclaude"
echo "ROOT=$R"; echo REAL_HOME_UNCHANGED; echo "RESULT: GREEN"
"""

GROUP_STEPS = """# G05 fixture

## Steps

### Tier A - smoke

#### Step 1 - a helper and a write to the home

**Do:**

```bash
show() { echo "home=$HOME bin=$(command -v superclaude) token=${GH_TOKEN-unset} <R> <staging> <head> <baseline>"; }
touch ~/probe
```

**Expected result:** nothing.

#### cmd: second

**Do:**

```bash
show
touch __RAN__
```

reuse: docs/testing/v5.0.0/user/D09.md Steps 6 to 10 (Do blocks)

**Expected result:** one line.

#### Step 3 - pointer only

**Do:**

reuse: docs/testing/v5.0.0/user/D09.md Steps 4 to 15 (Do blocks)

**Expected result:** a line.

### Tier B - scripts

#### Step 4 - headless [NOT RUN: 16 Nov ruling]

**Do:**

```bash
touch __MARK__
```

**Expected result:** NOT RUN: 16 Nov ruling.

#### Step 5 - own shell

**Do:**

```bash
type show >/dev/null 2>&1 && echo leaked || echo own-shell
```

**Expected result:** one line.
"""

CROSS_STEPS = """# Cross-cutting

## Rows

#### row: C1

**Do:**

```bash
echo "session=$RT_SESSION_VAR"
cd /tmp
```

```bash
echo "second block in $PWD"
```

**Expected result:** a line.
"""


class Fixture:
    def __init__(self, tmp_path: Path) -> None:
        r = self.r = ScratchRepo(tmp_path, random_roles())
        uv = r.bin_dir / "uv"
        uv.write_text(FAKE_UV, encoding="utf-8")
        uv.chmod(0o755)
        (tmp_path / "uv-calls.log").write_text("", encoding="utf-8")
        r.extra_env.update(
            {
                "RELEASE_TESTING_COMMENT_SCAN_SCRIPT": str(SCAN_SCRIPT),
                "FAKE_UV_LOG": str(tmp_path / "uv-calls.log"),
                "REAL_PYTHON": sys.executable,
            }
        )
        self.mark = tmp_path / "must-not-exist"  # touched by a NOT RUN step
        self.ran = tmp_path / "ran"  # touched by a block that is in scope
        steps = r.work / "docs" / "testing" / "release"
        steps.mkdir(parents=True)
        (steps / "G05-ideation-panels.md").write_text(
            GROUP_STEPS.replace("__MARK__", str(self.mark)).replace(
                "__RAN__", str(self.ran)
            ),
            encoding="utf-8",
        )
        (steps / "XC-cross-cutting.md").write_text(CROSS_STEPS, encoding="utf-8")
        (steps / "e2e-install.sh").write_text(STUB_INSTALL, encoding="utf-8")
        r.git(r.work, "add", "-A")
        r.git(r.work, "commit", "-q", "-m", "fixture steps")
        self.sha = r.git(r.work, "rev-parse", "HEAD")
        self.staging = r.roles.staging
        self.evidence = tmp_path / "evidence.md"

    def runner(self, sub_cmd: str, row: str, *extra: str, env=None):
        args = [sub_cmd, "--row", row, "--commit", self.sha, "--staging", self.staging]
        return self.r.run(RUNNER, *args, *extra, env=env)

    def run_row(self, row: str, env=None):
        res = self.runner(
            "run", row, "--baseline", "v5.0.0", "--file", str(self.evidence), env=env
        )
        assert res.code == 0, (res.stdout, res.stderr)
        return Path(f"{self.evidence}.out")

    def post(self, row: str):
        return self.r.run(
            RECORD,
            "result",
            "--row",
            row,
            "--file",
            str(self.evidence),
            "--commit",
            self.sha,
            *self.r.roles.args(),
        )


@pytest.fixture()
def fx(tmp_path: Path) -> Fixture:
    return Fixture(tmp_path)


def test_plan_prints_the_filled_blocks_and_lists_what_it_does_not_run(fx):
    res = fx.runner("plan", "G05", "--baseline", "v5.0.0")
    assert res.code == 0, res.stderr
    assert "<R>" not in res.stdout and "<head>" not in res.stdout
    assert f"acme/widgets {fx.staging} {fx.sha} v5.0.0" in res.stdout
    assert "NOT RUN: Step 4 - headless" in res.stdout
    assert "NOT RUN BY THE RUNNER: Step 3 - pointer only" in res.stdout
    assert "NOT RUN BY THE RUNNER: cmd: second (its reuse: part" in res.stdout
    assert not fx.ran.exists() and not fx.mark.exists()  # plan runs no block
    assert fx.runner("plan", "G05").stdout.startswith("REFUSE need_baseline")
    # A5 has interactive sessions between its blocks: the session runs it by hand
    assert fx.runner("plan", "A5").stdout.startswith("REFUSE not_a_runner_row")


def test_a_cross_cutting_run_keeps_the_session_environment_and_its_evidence_posts(fx):
    arm(fx.r, head=fx.sha, subs=[sub(ROW_N, "C1")])
    out = fx.run_row("C1", env={"RT_SESSION_VAR": "kept"})
    assert "session=kept" in (out / "row-001.out").read_text()
    assert "second block in /tmp" in (out / "row-002.out").read_text()  # one shell
    lines = fx.evidence.read_text().splitlines()
    assert lines[0] == f"RESULT C1 {fx.sha} {{{{VERDICT}}}}"
    assert sum(line.startswith("cmd: ") for line in lines) == 3
    assert fx.post("C1").stdout.startswith("REFUSE bad_form")  # no verdict yet
    lines[0] = f"RESULT C1 {fx.sha} PASS"
    fx.evidence.write_text("\n".join(lines) + "\n", encoding="utf-8")
    assert fx.post("C1").stdout == f"POSTED C1 #{ROW_N} PASS {fx.sha}\n"


def test_a_group_run_uses_the_throwaway_install_and_leaves_the_real_home(fx):
    home = fx.r.home
    before = sorted(p.name for p in home.rglob("*"))
    out = fx.run_row("G05")
    show = (out / "A-002.out").read_text()
    install_home = show.split("home=")[1].split(" ")[0]
    assert install_home.startswith("/tmp/rt-install.") and install_home.endswith(
        "/inst/home"
    )
    assert f"bin={install_home}/.local/bin/superclaude" in show
    assert "token=unset" in show  # the session's GH_TOKEN (a canary) is not passed on
    assert (out / "B-001.out").read_text() == "own-shell\n"  # one shell per tier
    assert "REAL_HOME_UNCHANGED" in (out / "install.out").read_text()
    assert (
        sorted(p.name for p in home.rglob("*")) == before
        and not (home / "probe").exists()
    )
    assert not Path(install_home).parent.parent.exists()  # the install root is removed
    assert fx.ran.exists() and not fx.mark.exists()  # NOT RUN steps stay unrun
    evidence = fx.evidence.read_text()  # what the session must still run is listed
    assert "not run: cmd: second: its reuse: part, the session runs it" in evidence
    assert "not run: Step 3 - pointer only: no fenced Do block" in evidence
    shutil.rmtree(Path(install_home).parent.parent, ignore_errors=True)
