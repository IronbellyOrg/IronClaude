"""NEW=CATCH skip-guard -- gates the proxy half on impl-ref existence (research/06 §C).

The H-gate logic is pure markdown (refs under the skill dir), so there is nothing importable to
probe: each NEW=CATCH test is guarded by ``pytest.mark.skipif`` keyed on its ref file. All the refs
exist, so no guard skips today. A removed E1-E5 ref also fails test_catch_rate_aggregation.py, which
expects every escape to be caught; a removed hardening-output-contract.md (the waiver test's ref)
also fails test_path_resolution.py. The OLD=MISS half needs no ref. In e1 to e5 a module-level mark
skips both halves outside a git checkout or when the pre-fix commit is missing.

REPO_ROOT depth is ``parents[3]`` (NOT the impl suite's ``parents[2]``): our files live at
``tests/troubleshoot/backtest/<file>.py`` -- backtest -> troubleshoot -> tests -> repo root.
"""

from __future__ import annotations

from pathlib import Path

import pytest

# tests/troubleshoot/backtest/_impl_guard.py -> parents[3] == repo/worktree root.
# (test_path_resolution.py asserts (REPO_ROOT / "pyproject.toml").exists() to pin this depth.)
REPO_ROOT = Path(__file__).resolve().parents[3]

HARDENING_REFS = (
    REPO_ROOT / "src" / "superclaude" / "skills" / "sc-troubleshoot-protocol" / "refs"
)


def requires_impl_ref(ref_filename: str) -> pytest.MarkDecorator:
    """Build a ``skipif`` keyed on a SPECIFIC impl ref existing (e.g. ``unmask-and-sweep.md`` for H3).

    Used per NEW=CATCH proxy; the skip reason names the missing ref.
    """
    ref_path = HARDENING_REFS / ref_filename
    return pytest.mark.skipif(
        not ref_path.exists(),
        reason=f"NEW=CATCH proxy: impl ref {ref_filename!r} is missing (absent at {ref_path}).",
    )
