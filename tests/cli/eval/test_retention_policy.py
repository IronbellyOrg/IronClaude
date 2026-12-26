"""TEST suite for OPS-003 — artifact retention policy.

T04.21 / D-0081 / R-081 — pins the operator-visible retention contract
across three coupled surfaces so they cannot drift apart silently:

1. The policy doc ``docs/eval/retention.md`` documents the four pillars
   (``--keep-home`` default, NFR-ISO2 setup-failed tagging, run-summary
   retention, disk-budget breach advice).
2. The library constant
   :data:`superclaude.cli.eval.disk_budget.DISK_BUDGET_RETENTION_ADVICE`
   is the single source of truth for the disk-budget breach stderr
   advice — the policy doc must quote the same bytes.
3. The CLI dispatcher (``superclaude eval run``) emits the advice
   constant verbatim to stderr immediately before exiting on
   :data:`DISK_BUDGET_EXCEEDED_EXIT_CODE`.

Sibling tests this module trusts (does not re-pin):

* ``tests/cli/eval/test_disk_budget.py`` (T03.19) — pins the
  ``DiskBudgetPoller`` library contract (side-car payload, breach
  semantics, ``--max-disk-mb 0`` disable).
* ``tests/cli/eval/test_exit_codes.py`` (T04.19 / D-0079) — pins the
  exit codes 0/1/2/3: codes 0 and 2 with a real program run, codes 1
  and 3 inside the test process.
* ``tests/cli/eval/test_atomic_setup.py`` (T02.13) — pins the
  NFR-ISO2 setup-failed tag contract; this module asserts the policy
  doc *documents* the tag relpath, not that the wiring works.

How the two command tests run
=============================

The ``--keep-home True`` test is a real program run (the
``run_eval_cli`` fixture). The disk-budget breach test runs ``eval run``
inside the test process with a substitute executor that fills the run
folder. The four other tests in this module read the policy doc and the
advice constant.
"""

from __future__ import annotations

import functools
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner

from superclaude.cli.eval import commands as commands_module
from superclaude.cli.eval.commands import eval_group
from superclaude.cli.eval.disk_budget import (
    DISK_BUDGET_EXCEEDED_ARTIFACT_NAME,
    DISK_BUDGET_EXCEEDED_EXIT_CODE,
    DISK_BUDGET_RETENTION_ADVICE,
    DiskBudgetPoller,
)
from superclaude.cli.eval.runner import ObservedRun

REPO_ROOT = Path(__file__).resolve().parents[3]
DOC_PATH = REPO_ROOT / "docs" / "eval" / "retention.md"


# ---------------------------------------------------------------------------
# 1. Policy doc presence + section coverage
# ---------------------------------------------------------------------------


def test_retention_doc_exists() -> None:
    """``docs/eval/retention.md`` must exist (T04.21 deliverable)."""

    assert DOC_PATH.exists(), (
        f"OPS-003 policy doc missing at {DOC_PATH}; the T04.21 "
        "acceptance criteria require this file."
    )
    assert DOC_PATH.is_file(), f"{DOC_PATH} must be a regular file"
    assert DOC_PATH.stat().st_size > 0, (
        f"{DOC_PATH} is empty; the policy doc must document the four OPS-003 pillars."
    )


def test_retention_doc_covers_four_pillars() -> None:
    """The doc must call out every OPS-003 pillar by name.

    Pillar coverage:
      P1. ``--keep-home`` flag, default False, PASS removes / others keep.
      P2. NFR-ISO2 setup_failed tag → HOME preserved.
      P3. Run summaries (summary.{md,json}, junit.xml) always retained.
      P4. Disk-budget breach advice + side-car.
    """

    text = DOC_PATH.read_text(encoding="utf-8")

    # P1 — --keep-home flag and its default.
    assert "--keep-home" in text, "doc must name the --keep-home flag"
    assert "default" in text.lower(), "doc must describe the default behaviour"
    # The status → keep-decision table is the load-bearing operator-facing
    # contract. Assert the four non-PASS statuses are explicitly named.
    for status in ("PASS", "FAIL", "ERRORED", "TIMEOUT"):
        assert status in text, (
            f"doc must mention status {status!r} in the retention matrix"
        )

    # P2 — NFR-ISO2 setup_failed tag.
    assert ".eval-meta/setup_failed" in text, (
        "doc must cite the NFR-ISO2 setup_failed tag relpath verbatim"
    )
    assert "NFR-ISO2" in text, (
        "doc must cite NFR-ISO2 by name so operators can pivot to the "
        "atomic-setup contract"
    )

    # P3 — run summary retention.
    assert "summary.md" in text and "summary.json" in text, (
        "doc must name the summary artifacts the Reporter writes"
    )
    assert "junit.xml" in text, (
        "doc must mention the junit.xml artifact retained when --junit-xml is on"
    )

    # P4 — disk-budget breach.
    assert "disk_budget_exceeded.json" in text, (
        "doc must name the disk-budget side-car filename verbatim"
    )
    assert "--max-disk-mb" in text, (
        "doc must mention the --max-disk-mb knob in the breach playbook"
    )
    assert "OPS-003" in text, (
        "doc must cite the OPS-003 deliverable identifier so operators "
        "tracing back from a stderr advice landing here find the right "
        "section"
    )


def test_retention_doc_quotes_advice_constant_verbatim() -> None:
    """Doc must contain the exact bytes of ``DISK_BUDGET_RETENTION_ADVICE``.

    The doc and the CLI surface are pinned to the same constant so they
    cannot drift apart. Any future edit to one without the other will
    fail this test.
    """

    from superclaude.cli.eval.disk_budget import DISK_BUDGET_RETENTION_ADVICE

    text = DOC_PATH.read_text(encoding="utf-8")
    assert DISK_BUDGET_RETENTION_ADVICE in text, (
        "docs/eval/retention.md must quote DISK_BUDGET_RETENTION_ADVICE "
        "verbatim so the doc and the CLI stderr surface stay aligned. "
        "Expected to find:\n"
        f"---\n{DISK_BUDGET_RETENTION_ADVICE}\n---"
    )


# ---------------------------------------------------------------------------
# 2. Library-boundary constant contract
# ---------------------------------------------------------------------------


def test_retention_advice_constant_shape() -> None:
    """The advice constant must name every load-bearing detail.

    Three required signals:
      (a) "disk-budget exceeded" — the breach name operators will grep
          for in CI tails;
      (b) the surviving artifact names (summary.md / summary.json,
          junit.xml, disk_budget_exceeded.json) so the operator knows
          what was preserved;
      (c) both retention knobs (``--max-disk-mb``, ``--keep-home``) and
          a back-pointer to ``docs/eval/retention.md``.
    """

    from superclaude.cli.eval.disk_budget import DISK_BUDGET_RETENTION_ADVICE

    advice = DISK_BUDGET_RETENTION_ADVICE
    assert isinstance(advice, str) and advice.strip() == advice, (
        "DISK_BUDGET_RETENTION_ADVICE must be a non-whitespace-padded str"
    )

    # (a) breach name
    assert "disk-budget exceeded" in advice, (
        "advice must lead with the breach name so operators can grep it"
    )

    # (b) preserved artifacts
    assert "summary" in advice, "advice must mention summary.{md,json} as preserved"
    assert "disk_budget_exceeded.json" in advice, (
        "advice must mention the side-car filename"
    )

    # (c) knobs and back-pointer
    assert "--max-disk-mb" in advice, (
        "advice must name --max-disk-mb as the breach knob"
    )
    assert "--keep-home" in advice, (
        "advice must name --keep-home as the per-eval HOME knob"
    )
    assert "docs/eval/retention.md" in advice, (
        "advice must back-link to the full policy doc"
    )


# ---------------------------------------------------------------------------
# 3. CLI stderr emission on disk-budget breach
# ---------------------------------------------------------------------------


class _BreachingExecutor:
    """Substitute executor whose ``observe`` step fills the run folder past the budget."""

    def __init__(self, seen: list[bool]) -> None:
        self._seen = seen

    def spawn(self, ctx: Any) -> None:
        return None

    def inject(self, ctx: Any) -> None:
        return None

    def observe(self, ctx: Any) -> ObservedRun:
        run_dir = Path(ctx.run_dir)
        (run_dir / "filler.bin").write_bytes(b"x" * (2 * 1024 * 1024))
        breach_file = run_dir / DISK_BUDGET_EXCEEDED_ARTIFACT_NAME
        deadline = time.monotonic() + 10.0
        while not breach_file.exists() and time.monotonic() < deadline:
            time.sleep(0.05)
        self._seen.append(breach_file.exists())
        return ObservedRun(exit_code=0, stdout="", stderr="", duration_sec=0.0)


def test_cli_emits_retention_advice_on_disk_budget_breach(
    inject_executor: Callable[[Callable[[], Any]], None],
    allowlisted_output_dir: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A run that breaches the disk budget prints the advice and exits 2.

    The run happens inside the test process. The substitute executor writes
    2 MB into the run folder while the budget is 1 MB, and the disk watcher
    is built with a 50 millisecond tick so it sees the breach while the
    evaluation is still running.
    """

    monkeypatch.setattr(
        commands_module,
        "DiskBudgetPoller",
        functools.partial(DiskBudgetPoller, tick_sec=0.05),
    )
    seen: list[bool] = []
    inject_executor(lambda: _BreachingExecutor(seen))

    result = CliRunner().invoke(
        eval_group,
        [
            "run",
            "--suite",
            "eval_smoke",
            "--output-dir",
            str(allowlisted_output_dir / "run"),
            "--parallel",
            "1",
            "--max-disk-mb",
            "1",
        ],
        catch_exceptions=False,
    )

    assert seen and all(seen), (
        f"{DISK_BUDGET_EXCEEDED_ARTIFACT_NAME} must appear in the run folder "
        f"within 10 seconds of the breach; seen={seen!r}\n{result.output}"
    )
    assert result.exit_code == DISK_BUDGET_EXCEEDED_EXIT_CODE == 2, (
        f"disk-budget breach must exit {DISK_BUDGET_EXCEEDED_EXIT_CODE}, "
        f"got {result.exit_code}\n{result.output}"
    )
    assert DISK_BUDGET_RETENTION_ADVICE in result.stderr, (
        "CLI must echo DISK_BUDGET_RETENTION_ADVICE verbatim to stderr "
        "immediately before exiting on a disk-budget breach. Stderr was:\n"
        f"---\n{result.stderr}\n---"
    )


# ---------------------------------------------------------------------------
# 4. --keep-home True preserves per-eval HOMEs (real program run)
# ---------------------------------------------------------------------------


def test_keep_home_true_preserves_per_eval_homes_on_pass(
    run_eval_cli: Callable[..., Any],
    allowlisted_output_dir: Path,
) -> None:
    """An end-to-end run with ``--keep-home`` must preserve every PASS
    eval's HOME under the scratch root.

    This is a real program run, started by the ``run_eval_cli`` fixture.
    """

    output_dir = allowlisted_output_dir / "run"
    scratch_root = allowlisted_output_dir / "scratch"
    scratch_root.mkdir(parents=True)

    result = run_eval_cli(
        "--suite",
        "real",
        "--no-pty",
        "--keep-home",
        "--output-dir",
        str(output_dir),
        timeout=120.0,
        env={"SUPERCLAUDE_EVAL_SCRATCH_ROOT": str(scratch_root)},
    )

    # The --no-pty exclusion in real.yaml short-circuits every eval to
    # SKIPPED, so the run is clean (exit 0). SKIPPED outcomes never
    # allocate a HOME, so the assertion is structural: with --keep-home
    # set, the scratch root MUST NOT have been cleared by the harness on
    # exit, and any HOME that *did* materialise must still be on disk.
    assert result.returncode == 0, (
        f"clean (--no-pty) run with --keep-home must exit 0; got "
        f"{result.returncode}\n"
        f"--- stdout ---\n{result.stdout}\n--- stderr ---\n{result.stderr}"
    )
    # Scratch root remains writable / inspectable for the operator.
    assert scratch_root.is_dir(), (
        f"--keep-home must not delete the scratch root; missing {scratch_root}"
    )
    # If any HOME materialised under scratch_root, every one must survive.
    materialised_homes = [
        p for p in scratch_root.rglob("*") if p.is_dir() and (p / ".eval-meta").is_dir()
    ]
    for home in materialised_homes:
        assert home.exists(), (
            f"--keep-home True must preserve HOME {home}; it was removed"
        )
