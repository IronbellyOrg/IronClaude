"""Tests for the statistics module (Task 7). Pinned values come from requirements section 8.1;
all data here is invented."""

from __future__ import annotations

import ast
import json
import math
import sys
from pathlib import Path

import pytest

from superclaude.cli.review.decide.eval import stats


def r3(pair):
    return tuple(round(v, 3) for v in pair)


# ---------------------------------------------------------------- pinned values (first)


def test_wilson_pinned_values():
    assert r3(stats.wilson(20, 30)) == (0.488, 0.808)
    assert r3(stats.wilson(15, 30)) == (0.332, 0.668)
    assert r3(stats.wilson(24, 30)) == (0.627, 0.905)


def test_sign_test_pinned_values():
    assert stats.sign_test(6, 0) == 0.03125
    assert round(stats.sign_test(8, 1), 4) == 0.0391
    assert round(stats.sign_test(7, 1), 4) == 0.0703
    assert stats.sign_test(0, 0) == 1.0


@pytest.mark.parametrize(
    ("a", "b", "p", "places"),
    [
        (5, 0, 0.0625, 4),
        (8, 0, 0.0078, 4),
        (9, 1, 0.0215, 4),
        (10, 2, 0.039, 3),
        (9, 3, 0.146, 3),
    ],
)
def test_sign_test_reference_p_values(a, b, p, places):
    assert round(stats.sign_test(a, b), places) == p
    assert stats.sign_test(a, b) == stats.sign_test(
        b, a
    )  # two-sided: order does not matter


def test_sign_test_even_split_is_capped_at_one():
    assert stats.sign_test(5, 5) == 1.0


# ---------------------------------------------------------------- null intervals


def test_null_intervals_when_n_is_zero():
    assert stats.wilson(0, 0) is None
    assert stats.clopper_pearson(0, 0) is None


def test_wilson_edges_stay_inside_unit_interval():
    lo, hi = stats.wilson(0, 10)
    assert lo == 0.0 or lo < 1e-12
    assert 0 < hi < 1
    lo, hi = stats.wilson(10, 10)
    assert 0 < lo < 1
    assert hi == 1.0 or hi > 1 - 1e-12


# ---------------------------------------------------------------- Clopper-Pearson


def test_clopper_pearson_zero_successes_hand_computed():
    # k=0: lower 0; upper solves (1-p)^n = 0.025, so p = 1 - 0.025^(1/n).
    # n=10: 0.025^(0.1) = exp(ln(0.025)/10) = exp(-3.688879/10) = 0.69151, upper = 0.30849.
    lo, hi = stats.clopper_pearson(0, 10)
    assert lo == 0.0
    assert hi == pytest.approx(1 - 0.025 ** (1 / 10), abs=1e-9)
    assert round(hi, 4) == 0.3085


def test_clopper_pearson_all_successes_hand_computed():
    # k=n: upper 1; lower solves p^n = 0.025, so p = 0.025^(1/n). n=10: 0.69151.
    lo, hi = stats.clopper_pearson(10, 10)
    assert hi == 1.0
    assert lo == pytest.approx(0.025 ** (1 / 10), abs=1e-9)
    assert round(lo, 4) == 0.6915


def test_clopper_pearson_middle_value_brackets_the_point_estimate():
    lo, hi = stats.clopper_pearson(5, 10)
    assert (
        round(lo, 4) == 0.1871
    )  # published exact interval for 5 of 10: 0.187 to 0.813
    assert round(hi, 4) == 0.8129
    assert lo < 0.5 < hi


def test_clopper_pearson_rejects_bad_counts():
    with pytest.raises(ValueError):
        stats.clopper_pearson(11, 10)
    with pytest.raises(ValueError):
        stats.wilson(-1, 10)


# ---------------------------------------------------------------- min_split


def test_min_split_totals():
    assert stats.min_split(0) is None
    assert stats.min_split(5) is None  # 5-0 gives 0.0625
    assert stats.min_split(6) == (6, 0)  # 0.03125
    assert stats.min_split(7) == (7, 0)  # 6-1 gives 0.125
    assert stats.min_split(8) == (8, 0)  # 7-1 gives 0.0703
    assert stats.min_split(10) == (9, 1)  # 0.0215; 8-2 gives 0.109
    assert stats.min_split(12) == (10, 2)  # 0.0386; 9-3 gives 0.146
    for total in range(6, 40):
        a, b = stats.min_split(total)
        assert a + b == total
        assert stats.sign_test(a, b) < 0.05
        if b + 1 <= a - 1:  # the next less lopsided split must not reach 0.05
            assert stats.sign_test(a - 1, b + 1) >= 0.05


# ---------------------------------------------------------------- bootstrap


def _mean(values):
    return sum(values) / len(values)


CASES = [0.0, 1.0, 1.0, 0.5, 1.0, 0.0, 1.0, 1.0, 0.5, 1.0]


def test_bootstrap_same_seed_is_byte_identical():
    first = json.dumps(stats.bootstrap(CASES, _mean, 20261218, n=500))
    second = json.dumps(stats.bootstrap(CASES, _mean, 20261218, n=500))
    assert first == second


def test_bootstrap_different_seed_differs():
    a = stats.bootstrap(CASES, _mean, 1, n=500)
    b = stats.bootstrap(CASES, _mean, 2, n=500)
    assert json.dumps(a) != json.dumps(b)


def test_bootstrap_endpoints_bracket_the_statistic_and_use_nearest_rank():
    lo, hi = stats.bootstrap(CASES, _mean, 7, n=1000)
    assert lo <= _mean(CASES) <= hi
    # nearest-rank index rule: lo = sorted[ceil(0.025 n) - 1], hi = sorted[ceil(0.975 n) - 1]
    assert stats._rank_index(1000, 25) == 24
    assert stats._rank_index(1000, 975) == 974
    assert stats._rank_index(10000, 25) == 249
    assert stats._rank_index(10000, 975) == 9749


def test_bootstrap_constant_and_empty_inputs():
    assert stats.bootstrap([1.0, 1.0, 1.0], _mean, 3, n=100) == (1.0, 1.0)
    assert stats.bootstrap([], _mean, 3, n=100) is None


def test_bootstrap_default_resample_count_is_ten_thousand():
    import inspect

    assert inspect.signature(stats.bootstrap).parameters["n"].default == 10000


# ---------------------------------------------------------------- standard library only


def test_module_imports_only_the_standard_library():
    tree = ast.parse(Path(stats.__file__).read_text(encoding="utf-8"))
    roots = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            roots |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom):
            assert node.level == 0, "relative imports are not allowed"
            roots.add((node.module or "").split(".")[0])
    assert roots, "expected at least one import"
    assert roots <= set(sys.stdlib_module_names) | {"__future__"}
    assert math.isfinite(stats.Z)
