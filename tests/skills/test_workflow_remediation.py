"""Tests for the /sc:workflow remediation routing script."""

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

_SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"
)
_spec = importlib.util.spec_from_file_location("remediate", _SCRIPT)
rm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rm)


def _route(blocking, label_high, medium, **kw):
    """Call route() with the keyword-only state the new signature needs."""
    return rm.route(blocking, label_high, medium, **kw)


F = {"first_review": True}  # a first review: the package has no remediation_route


def _later(cycles, *, used=False, **extra):
    return {
        "first_review": False,
        "fix_cycles": cycles,
        "medium_pass_used": used,
        **extra,
    }


# Truth table of merged-requirements.md section 1.2 (22 rows) is the oracle. Each id carries
# the table row and the rule row (R1 to R9) of source section 4.1 that decides it.
_ROWS = [
    pytest.param((0, 0, 0), F, ("none", False), id="row01-R7-first-review-clean"),
    pytest.param(
        (0, 20, 3), F, ("medium", False), id="row02-R7-first-review-few-medium"
    ),
    pytest.param(
        (0, 0, 10), F, ("regenerate", False), id="row03-R7-first-review-10-medium"
    ),
    pytest.param(
        (0, 6, 0), F, ("none", False), id="row04-R7-first-review-six-high-no-medium"
    ),
    pytest.param((3, 5, 9), F, ("surgical", False), id="row05-R9-first-review-small"),
    pytest.param((4, 0, 0), F, ("regenerate", False), id="row06a-R8-four-blockers"),
    pytest.param((1, 6, 0), F, ("regenerate", False), id="row06b-R8-six-high"),
    pytest.param((1, 0, 10), F, ("regenerate", False), id="row06c-R8-ten-medium"),
    pytest.param((7, 0, 0), F, ("regenerate", False), id="row07a-R5-more-than-six"),
    pytest.param((10, 3, 3), F, ("regenerate", False), id="row07b-R5-ten-blockers"),
    pytest.param(
        (7, 0, 0),
        {**F, "forced": "surgical"},
        ("regenerate", False),
        id="row08-R5-forced-surgical-clamped",
    ),
    pytest.param(
        (7, 0, 0),
        {**F, "forced": "none"},
        ("regenerate", False),
        id="row08b-R5-forced-none-clamped",
    ),
    pytest.param(
        (7, 0, 0),
        {**F, "forced": "surgical", "owner_order": True},
        ("surgical", True),
        id="row09-R3-owner-order-wins",
    ),
    pytest.param(
        (7, 9, 12),
        _later(1),
        ("surgical", False),
        id="row10-R9-later-review-after-a-cycle",
    ),
    pytest.param(
        (0, 0, 10), _later(1), ("medium", False), id="row11-R7-later-zero-blockers"
    ),
    pytest.param((0, 0, 0), _later(1), ("none", False), id="row12-R7-later-clean"),
    pytest.param(
        (0, 0, 4), _later(0, used=True), ("none", False), id="row13a-R7-pass-used-c0"
    ),
    pytest.param(
        (0, 0, 4), _later(3, used=True), ("none", False), id="row13b-R7-pass-used-c3"
    ),
    pytest.param(
        (2, 0, 0),
        _later(1, used=True),
        ("surgical", False),
        id="row14-R9-final-review-blocker",
    ),
    pytest.param(
        (1, 0, 0),
        _later(2),
        ("surgical", False),
        id="row15d-R9-third-cycle-still-allowed-issue-1350",
    ),
    pytest.param(
        (1, 0, 0), _later(3), ("escalate", False), id="row15a-R1-blockers-at-cap"
    ),
    pytest.param(
        (5, 0, 0),
        _later(3, used=True, forced="regenerate", owner_order=True),
        ("escalate", False),
        id="row15b-R1-beats-forced-and-owner-order",
    ),
    pytest.param(
        (1, 0, 0),
        _later(3, forced="surgical", owner_order=True),
        ("escalate", False),
        id="row15c-R1-beats-owner-order",
    ),
    pytest.param(
        (0, 0, 5), _later(3), ("medium", False), id="row16-R7-zero-blockers-at-cap"
    ),
    pytest.param(
        (3, 0, 0),
        _later(1, forced="regenerate"),
        ("surgical", False),
        id="row17a-R2-R9-forced-regenerate-dropped",
    ),
    pytest.param(
        (3, 0, 0),
        _later(1, forced="regenerate", owner_order=True),
        ("surgical", False),
        id="row17b-R2-R9-forced-regenerate-dropped-owner-order",
    ),
    pytest.param(
        (0, 0, 3),
        {**F, "forced": "surgical"},
        ("medium", False),
        id="row18a-R4-forced-surgical-zero-blockers",
    ),
    pytest.param(
        (0, 0, 0),
        _later(1, forced="surgical"),
        ("none", False),
        id="row18b-R4-forced-surgical-no-medium",
    ),
    pytest.param(
        (0, 0, 3),
        _later(1, used=True, forced="surgical", owner_order=True),
        ("none", False),
        id="row18c-R4-forced-surgical-pass-used-owner-order",
    ),
    pytest.param(
        (3, 0, 0),
        {**F, "forced": "none"},
        ("none", True),
        id="row19a-R6-forced-none-first-review",
    ),
    pytest.param(
        (9, 0, 0),
        _later(1, forced="none"),
        ("none", True),
        id="row19b-R6-forced-none-later-review",
    ),
    pytest.param(
        (5, 0, 0),
        _later(1, forced="surgical"),
        ("surgical", True),
        id="row20-R6-forced-surgical-later-review",
    ),
    pytest.param(
        (9, 0, 0),
        _later(0),
        ("surgical", False),
        id="row22-R9-old-finished-package-regens-3",
    ),
    # issue 1414: row R0, a blocker that repeats one of the re-review before escalates
    pytest.param(
        (1, 0, 0),
        _later(1, forced="surgical", owner_order=True, repeats=1),
        ("escalate", False),
        id="row23a-R0-repeat-beats-forced-owner-order",
    ),
    pytest.param(
        (1, 0, 0),
        _later(3, repeats=1),
        ("escalate", False),
        id="row23b-R0-repeat-at-the-cap",
    ),
]


@pytest.mark.parametrize("args,kwargs,expected", _ROWS)
def test_route_rows(args, kwargs, expected):
    assert _route(*args, **kwargs) == expected


def test_route_rows_cover_every_rule_row():
    rows = {p.id.split("-")[1] for p in _ROWS}
    assert {"R0", "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8", "R9"} <= rows


# Facts the old route tests asserted that are still true under rows R1 to R9: each keeps an
# assertion here, so none of them is dropped with the old signature.
_KEPT_FACTS = [
    pytest.param(
        (1, 0, 0),
        {**F, "forced": "regenerate"},
        ("regenerate", True),
        id="R6-forced-regenerate-at-the-first-review",
    ),
    pytest.param(
        (1, 0, 0),
        {**F, "forced": "regenerate", "owner_order": True},
        ("regenerate", True),
        id="R3-forced-regenerate-owner-order-at-the-first-review",
    ),
    pytest.param(
        (5, 0, 0),
        {**F, "forced": "surgical"},
        ("surgical", True),
        id="R6-forced-surgical-five-blockers",
    ),
    pytest.param(
        (2, 0, 0),
        {**F, "forced": "none"},
        ("none", True),
        id="R6-forced-none-two-blockers",
    ),
    pytest.param(
        (7, 0, 0),
        {**F, "forced": "none", "owner_order": True},
        ("none", True),
        id="R3-owner-order-forced-none-beats-the-clamp",
    ),
    pytest.param(
        (7, 0, 0),
        {**F, "owner_order": True},
        ("regenerate", False),
        id="R5-owner-order-without-a-forced-route-changes-nothing",
    ),
    pytest.param(
        (3, 0, 0),
        {**F, "owner_order": True},
        ("surgical", False),
        id="R9-owner-order-without-a-forced-route-three-blockers",
    ),
    pytest.param(
        (6, 0, 0), F, ("regenerate", False), id="R8-six-blockers-is-not-the-clamp"
    ),
    pytest.param(
        (6, 0, 0),
        {**F, "forced": "surgical"},
        ("surgical", True),
        id="R6-six-blockers-keep-a-forced-route-seven-do-not",
    ),
    pytest.param((3, 0, 0), F, ("surgical", False), id="R9-three-blockers"),
    pytest.param((1, 5, 0), F, ("surgical", False), id="R9-five-high-labels"),
    pytest.param((1, 0, 9), F, ("surgical", False), id="R9-nine-medium"),
    pytest.param(
        (1, 0, 0),
        _later(1, forced="surgical"),
        ("surgical", True),
        id="R6-forced-surgical-later-review",
    ),
    pytest.param(
        (4, 0, 0),
        _later(1),
        ("surgical", False),
        id="R9-four-blockers-after-a-cycle-no-regenerate",
    ),
    pytest.param(
        (1, 0, 0),
        _later(1, forced="regenerate"),
        ("surgical", False),
        id="R2-forced-regenerate-after-a-cycle-is-dropped",
    ),
]


@pytest.mark.parametrize("args,kwargs,expected", _KEPT_FACTS)
def test_route_kept_facts_of_the_old_tests(args, kwargs, expected):
    assert _route(*args, **kwargs) == expected


def test_route_same_blocker_escalates_before_the_cap():
    # issue 1414: the same state, two answers. One blocker after two fix cycles is a third
    # repair today (row R9); a blocker that repeats one of the re-review before escalates (R0).
    assert _route(1, 0, 0, **_later(2)) == ("surgical", False)
    assert _route(1, 0, 0, **_later(2), repeats=1) == ("escalate", False)


def test_route_without_repeats_answers_as_today():
    """An explicit repeats=0 changes no answer of the truth tables.

    The two R0 params already carry repeats in their kwargs: a second repeats keyword would
    raise TypeError, and a dict override would send row23a to row R3 (("surgical", True)).
    They are skipped here and pinned by test_route_rows.
    """
    params = [*_ROWS, *_KEPT_FACTS]
    checked = 0
    for p in params:
        args, kwargs, expected = p.values
        if "repeats" in kwargs:
            continue
        assert _route(*args, repeats=0, **kwargs) == expected, p.id
        checked += 1
    assert checked == len(params) - 2


def test_route_repeat_rejects_bad_values():
    for bad in (-1, True, 1.5):
        with pytest.raises(ValueError):
            _route(1, 0, 0, **_later(1), repeats=bad)
    with pytest.raises(ValueError):  # a first review has no repeat
        _route(1, 0, 0, **F, repeats=1)
    with pytest.raises(ValueError):  # a repeat is an open blocker: repeats <= blocking
        _route(1, 0, 0, **_later(1), repeats=2)


@pytest.mark.parametrize(
    "args,kwargs,expected",
    [
        # seven blockers after a regeneration give surgical, whatever the counts
        pytest.param(
            (7, 0, 0),
            _later(1),
            ("surgical", False),
            id="seven-blockers-after-regeneration",
        ),
        pytest.param(
            (7, 9, 30),
            _later(1),
            ("surgical", False),
            id="seven-blockers-any-high-any-medium",
        ),
        pytest.param(
            (30, 20, 30),
            _later(1),
            ("surgical", False),
            id="thirty-blockers-after-a-cycle",
        ),
        # ten Medium after a regeneration give medium
        pytest.param(
            (0, 0, 10), _later(1), ("medium", False), id="ten-medium-after-regeneration"
        ),
        # zero blockers and a few Medium give medium
        pytest.param((0, 0, 3), F, ("medium", False), id="zero-blockers-three-medium"),
        pytest.param((0, 0, 0), F, ("none", False), id="zero-zero"),
        # a first review with zero blockers and ten Medium regenerates
        pytest.param(
            (0, 0, 10),
            F,
            ("regenerate", False),
            id="first-review-zero-blockers-ten-medium",
        ),
        # the Medium pass is used once
        pytest.param(
            (0, 0, 4), _later(0, used=True), ("none", False), id="pass-used-four-medium"
        ),
        # OQ-1: six HIGH labels alone, with zero blockers and zero Medium, give none
        pytest.param(
            (0, 6, 0), F, ("none", False), id="first-review-six-high-no-medium"
        ),
        # blockers at the cap escalate
        pytest.param(
            (1, 0, 0), _later(3), ("escalate", False), id="blockers-at-the-cap"
        ),
        pytest.param(
            (1, 0, 0), _later(2), ("surgical", False), id="blockers-below-the-cap"
        ),
        pytest.param(
            (0, 0, 0), _later(3), ("none", False), id="zero-blockers-at-the-cap"
        ),
    ],
)
def test_route_issue_cases(args, kwargs, expected):
    assert _route(*args, **kwargs) == expected


def test_route_constants():
    assert not hasattr(rm, "REGEN_CAP")
    assert rm.MAX_FIX_CYCLES == 3  # issue 1350: 3 fix cycles, 4 reviews
    assert rm.FORCED_ROUTES == ("none", "surgical", "regenerate")
    assert rm.ROUTES == ("none", "surgical", "regenerate", "medium")
    assert rm.PRINTED_ROUTES == ("none", "surgical", "regenerate", "medium", "escalate")


@pytest.mark.parametrize("bad", [-1, 1.5, "2", True])
def test_route_rejects_bad_counts(bad):
    for position in range(3):
        counts = [0, 0, 0]
        counts[position] = bad
        with pytest.raises(ValueError):
            _route(*counts, first_review=True)


@pytest.mark.parametrize("bad", [-1, 1.5, "1", True, None, 4])
def test_route_rejects_a_bad_fix_cycle_count(bad):
    with pytest.raises(ValueError):
        _route(1, 0, 0, first_review=False, fix_cycles=bad)


@pytest.mark.parametrize("bad", [1, "yes", None])
def test_route_rejects_a_non_bool_owner_order(bad):
    with pytest.raises(ValueError):
        _route(7, 0, 0, first_review=True, forced="surgical", owner_order=bad)


@pytest.mark.parametrize("bad", [1, "yes", None])
def test_route_rejects_a_non_bool_first_review_or_pass_flag(bad):
    with pytest.raises(ValueError):
        _route(1, 0, 0, first_review=bad)
    with pytest.raises(ValueError):
        _route(1, 0, 0, first_review=False, medium_pass_used=bad)


def test_route_rejects_inconsistent_state():
    # a first review cannot have used a fix cycle or the Medium pass
    with pytest.raises(ValueError):
        _route(1, 0, 0, first_review=True, fix_cycles=1)
    with pytest.raises(ValueError):
        _route(0, 0, 3, first_review=True, medium_pass_used=True)
    # more than three fix cycles never exist
    with pytest.raises(ValueError):
        _route(1, 0, 0, first_review=False, fix_cycles=4)
    # a bool count
    with pytest.raises(ValueError):
        _route(True, 0, 0, first_review=True)
    # medium is never a forced route
    with pytest.raises(ValueError):
        _route(0, 0, 3, first_review=True, forced="medium")
    with pytest.raises(ValueError):
        _route(0, 0, 3, first_review=True, forced="escalate")


def test_route_first_review_is_required_and_keyword_only():
    # an old positional call fails loudly instead of silently getting first-review behaviour
    with pytest.raises(TypeError):
        rm.route(1, 0, 0)
    with pytest.raises(TypeError):
        rm.route(1, 0, 0, False)
    with pytest.raises(TypeError):
        rm.route(1, 0, 0, regenerated_already=True)


def _walk(steps, *, forced=None):
    """Apply each printed route to the carried state and return the printed routes.

    State carried by the coordinator (source section 5): first review F, cycles C, pass used U.
    regenerate and surgical: F off, C + 1; medium: F off, U on; none and escalate end the loop.
    The driver asserts on every walk that regenerate occurs only at the first step of a loop and
    medium at most once.
    """
    first, cycles, used = True, 0, False
    printed = []
    for blocking, label_high, medium in steps:
        route, _ = rm.route(
            blocking,
            label_high,
            medium,
            first_review=first,
            fix_cycles=cycles,
            medium_pass_used=used,
            forced=forced,
        )
        printed.append(route)
        if route in ("regenerate", "surgical"):
            first, cycles = False, cycles + 1
        elif route == "medium":
            first, used = False, True
        else:
            break
    assert all(r != "regenerate" for r in printed[1:]), printed
    assert printed.count("medium") <= 1, printed
    return printed


@pytest.mark.parametrize(
    "steps,expected",
    [
        pytest.param(
            [(5, 0, 0), (7, 0, 0), (0, 0, 2), (0, 0, 1)],
            ["regenerate", "surgical", "medium", "none"],
            id="B5-first-B7-B0M2-final-B0M1",
        ),
        pytest.param(
            [(0, 0, 3), (1, 0, 0), (0, 0, 4)],
            ["medium", "surgical", "none"],
            id="B0M3-final-B1-rereview-B0M4-no-second-medium-pass",
        ),
        pytest.param(
            [(2, 0, 0), (2, 0, 0), (2, 0, 0), (1, 0, 0)],
            ["surgical", "surgical", "surgical", "escalate"],
            id="B2-B2-B2-B1",
        ),
        pytest.param(
            [(0, 0, 10), (0, 0, 10), (0, 0, 10)],
            ["regenerate", "medium", "none"],
            id="B0M10-three-times",
        ),
        pytest.param(
            [(1, 0, 0), (1, 0, 0), (1, 0, 0), (0, 0, 3), (1, 0, 0)],
            ["surgical", "surgical", "surgical", "medium", "escalate"],
            id="B1-B1-B1-B0M3-final-B1",
        ),
    ],
)
def test_route_scenarios(steps, expected):
    assert _walk(steps) == expected


def test_route_never_regenerates_after_the_first_review_and_never_loops():
    # every state a loop can reach, with every count shape: invariants of rows R1 to R9
    counts = [
        (b, h, m) for b in (0, 1, 3, 4, 7, 12) for h in (0, 6) for m in (0, 3, 10)
    ]
    states = [(True, 0, False)] + [
        (False, c, u) for c in (0, 1, 2, 3) for u in (False, True)
    ]
    for b, h, m in counts:
        for first, cycles, used in states:
            for forced in (None, "none", "surgical", "regenerate"):
                for owner in (False, True):
                    route, printed_forced = rm.route(
                        b,
                        h,
                        m,
                        first_review=first,
                        fix_cycles=cycles,
                        medium_pass_used=used,
                        forced=forced,
                        owner_order=owner,
                    )
                    assert route in rm.PRINTED_ROUTES
                    if route == "regenerate":
                        assert first
                    if route == "escalate":
                        assert b and cycles >= 3 and printed_forced is False
                    if b and cycles >= 3:
                        assert route == "escalate"
                    if route == "medium":
                        assert b == 0 and not used and m >= 1
                    if forced is None:
                        assert printed_forced is False


def _run(*args):
    return subprocess.run(
        [sys.executable, str(_SCRIPT), *args], capture_output=True, text=True
    )


# ---- fixtures for the CLI tests: a checkout with real package folders ----------
_DIGEST = "a" * 64


def _rid(n):
    """A valid package id; a higher n is a later package."""
    return f"TASK-WF-routeDemo-20261001-{n:02d}0000"


@pytest.fixture
def croot(tmp_path):
    root = tmp_path / "checkout"
    (root / ".git").mkdir(parents=True)
    return root


@pytest.fixture
def mkroot(tmp_path):
    """Factory for several independent checkouts inside one test."""
    made = []

    def make():
        root = tmp_path / f"checkout{len(made)}"
        (root / ".git").mkdir(parents=True)
        made.append(root)
        return root

    return make


def _contract(*lines):
    return 'contract_version: "1.1"\n' + "".join(f"{x}\n" for x in lines)


def _mkpkg(root, pid, contract=None, *, state="to-do", plan=True):
    pkg = root / ".dev/tasks" / state / pid
    pkg.mkdir(parents=True)
    if plan:
        (pkg / f"{pid}.md").write_text(
            f"---\nschema: workflow-plan/1.2\nslug: {pid}\n---\n# Demo\n"
        )
        (pkg / "source.md").write_text("the source\n")
    if contract is not None:
        (pkg / "return-contract.yaml").write_text(contract)
    return pkg


def _loop_start(root, n=1, *, state="archive", superseded_by=None, extra=()):
    lines = ["status: success", *extra]
    if superseded_by is not None:
        lines.append(f"superseded_by: {_rid(superseded_by)}")
    return _mkpkg(root, _rid(n), _contract(*lines), state=state)


def _link(root, n, prev, route, *, state="to-do", superseded_by=None, extra=()):
    """A placed (surgical or medium) or regenerated (regenerate) package."""
    lines = [f"supersedes: {_rid(prev)}", f"remediation_route: {route}"]
    if route == "regenerate":
        lines.append("regenerations: 1")
    lines += extra
    if superseded_by is not None:
        lines.append(f"superseded_by: {_rid(superseded_by)}")
    return _mkpkg(root, _rid(n), _contract(*lines), state=state)


def _route_cli(pkg, blocking, *extra, medium=0, cycles=0, label_high=0):
    return _run(
        "route",
        "--blocking",
        str(blocking),
        "--label-high",
        str(label_high),
        "--medium",
        str(medium),
        "--package",
        str(pkg),
        "--fix-cycles",
        str(cycles),
        *extra,
    )


def _printed(p):
    assert p.returncode == 0, p.stderr
    assert "Traceback" not in p.stderr
    return json.loads(p.stdout)


def _refused(p, code):
    assert p.returncode == 1, (p.returncode, p.stdout, p.stderr)
    assert code in p.stderr, p.stderr
    assert "Traceback" not in p.stderr, p.stderr
    assert p.stdout == ""


def test_cli_more_than_six_overrides_a_forced_route_and_prints_forced_false(croot):
    pkg = _mkpkg(croot, _rid(1))  # contract-free fresh package: a first review
    p = _route_cli(pkg, 8, "--forced", "surgical")
    assert _printed(p) == {"route": "regenerate", "forced": False}


def test_cli_takes_fix_cycles_and_owner_order(mkroot):
    # first review: an explicit owner order lets the forced route beat the more-than-six rule
    first = _mkpkg(mkroot(), _rid(1))
    p = _route_cli(first, 8, "--forced", "surgical", "--owner-order")
    assert _printed(p) == {"route": "surgical", "forced": True}
    # a later review: seven blockers are repaired surgically, never regenerated
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    later = _link(root, 2, 1, "surgical")
    assert _printed(_route_cli(later, 8, cycles=1)) == {
        "route": "surgical",
        "forced": False,
    }
    # a wrong --fix-cycles value and a bad count are refused (argparse exit 2)
    for bad in ("4", "-1", "x"):
        p = _run(
            "route",
            *("--blocking", "1", "--label-high", "0", "--medium", "0"),
            *("--package", str(later), "--fix-cycles", bad),
        )
        assert p.returncode == 2


def test_cli_prints_json(croot):
    pkg = _mkpkg(croot, _rid(1))
    p = _route_cli(pkg, 2, label_high=1)
    assert p.returncode == 0
    assert json.loads(p.stdout) == {"route": "surgical", "forced": False}


def test_cli_forced_and_escalate(mkroot):
    # R2: a forced regenerate at a later review is dropped (printed forced false)
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    later = _link(root, 2, 1, "surgical")
    p = _route_cli(later, 1, "--forced", "regenerate", cycles=1)
    assert _printed(p) == {"route": "surgical", "forced": False}
    # R1: blockers still open after 3 fix cycles (a regeneration counts as one) escalate,
    # forced false, even under an owner order (issue 1350: the cap was 2 before)
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    _link(root, 2, 1, "regenerate", state="archive", superseded_by=3)
    _link(root, 3, 2, "surgical", state="archive", superseded_by=4)
    head = _link(root, 4, 3, "surgical")
    for extra in (
        [],
        ["--forced", "regenerate"],
        ["--forced", "surgical", "--owner-order"],
    ):
        p = _route_cli(head, 1, *extra, cycles=3)
        assert _printed(p) == {"route": "escalate", "forced": False}


@pytest.mark.parametrize("bad", ["-1", "x", "1.5"])
def test_cli_rejects_bad_counts(bad, croot):
    pkg = _mkpkg(croot, _rid(1))
    p = _run(
        "route",
        *("--blocking", bad, "--label-high", "0", "--medium", "0"),
        *("--package", str(pkg), "--fix-cycles", "0"),
    )
    assert p.returncode == 2


def test_cli_route_requires_package_and_fix_cycles_and_refuses_forced_medium(croot):
    pkg = _mkpkg(croot, _rid(1))
    base = ["route", "--blocking", "1", "--label-high", "0", "--medium", "0"]
    p = _run(*base, "--fix-cycles", "0")
    assert p.returncode == 2 and "--package" in p.stderr and "required" in p.stderr
    p = _run(*base, "--package", str(pkg))
    assert p.returncode == 2 and "--fix-cycles" in p.stderr and "required" in p.stderr
    p = _route_cli(pkg, 1, "--forced", "medium")
    assert p.returncode == 2 and "invalid choice" in p.stderr
    for removed in (["--regenerated-already"], ["--regenerations", "0"]):
        p = _route_cli(pkg, 1, *removed)  # the old counter flags no longer exist
        assert p.returncode == 2 and "unrecognized arguments" in p.stderr


def test_cli_route_reads_lineage_from_the_package(mkroot):
    # a first review: no package contract, or a contract with no remediation_route key
    fresh = _mkpkg(mkroot(), _rid(1))
    assert _printed(_route_cli(fresh, 7)) == {"route": "regenerate", "forced": False}
    keyless = _mkpkg(
        mkroot(), _rid(1), _contract(f"slug: {_rid(1)}", "status: success")
    )
    assert _printed(_route_cli(keyless, 7))["route"] == "regenerate"
    assert _printed(_route_cli(keyless, 0, medium=10))["route"] == "regenerate"
    # a later review after a regeneration: seven blockers are repaired surgically
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    regen = _link(root, 2, 1, "regenerate")
    assert _printed(_route_cli(regen, 7, cycles=1)) == {
        "route": "surgical",
        "forced": False,
    }
    assert _printed(_route_cli(regen, 0, medium=10, cycles=1))["route"] == "medium"
    # the marker: a placed package that carries medium_pass: used never routes medium again
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    _link(root, 2, 1, "surgical", state="archive", superseded_by=3)
    marked = _link(root, 3, 2, "medium", extra=["medium_pass: used"])
    assert _printed(_route_cli(marked, 0, medium=4, cycles=1))["route"] == "none"
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    _link(root, 2, 1, "surgical", state="archive", superseded_by=3)
    unmarked = _link(root, 3, 2, "surgical")
    assert _printed(_route_cli(unmarked, 0, medium=4, cycles=2))["route"] == "medium"


def _unlinked_replacement(root):
    _mkpkg(root, _rid(1), _contract(f"superseded_by: {_rid(3)}"), state="archive")
    return _mkpkg(
        root, _rid(3), _contract("status: success")
    )  # reads as a first review


def _symlinked_package(root):
    real = _mkpkg(root, _rid(2))
    link = root / ".dev/tasks/to-do" / _rid(1)
    link.symlink_to(real, target_is_directory=True)
    return link


def _symlinked_plan(root):
    pkg = _mkpkg(root, _rid(1), plan=False)
    (pkg / "elsewhere.md").write_text("# plan\n")
    (pkg / f"{_rid(1)}.md").symlink_to(pkg / "elsewhere.md")
    return pkg


_BAD_PACKAGES = [
    pytest.param(
        lambda r: r / ".dev/tasks/to-do" / (_rid(1) + "x"),
        "E-REMEDIATE-SOURCE",
        id="mistyped-path",
    ),
    pytest.param(_symlinked_package, "E-REMEDIATE-SOURCE", id="symlinked-package"),
    pytest.param(_symlinked_plan, "E-REMEDIATE-SOURCE", id="symlinked-plan"),
    pytest.param(
        lambda r: _mkpkg(r, "not-an-id"), "E-REMEDIATE-SOURCE", id="name-breaks-id-rule"
    ),
    pytest.param(
        lambda r: _mkpkg(r, _rid(1), state="done"),
        "E-REMEDIATE-SOURCE",
        id="parent-is-not-to-do",
    ),
    pytest.param(
        lambda r: _mkpkg(r, _rid(1), _contract("status: success"), state="archive"),
        "E-REMEDIATE-SOURCE",
        id="archived-package",
    ),
    pytest.param(
        lambda r: _mkpkg(r, _rid(1), _contract(f"superseded_by: {_rid(2)}")),
        "E-REMEDIATE-SOURCE",
        id="superseded-package",
    ),
    pytest.param(
        lambda r: _mkpkg(r, _rid(1), plan=False),
        "E-REMEDIATE-SOURCE",
        id="empty-reserved-leaf",
    ),
    pytest.param(
        lambda r: _mkpkg(r, _rid(1), _contract(f"slug: {_rid(2)}")),
        "E-REMEDIATE-SOURCE",
        id="contract-slug-names-another-id",
    ),
    pytest.param(
        _unlinked_replacement, "E-REMEDIATE-CONTRACT", id="unlinked-replacement"
    ),
]


@pytest.mark.parametrize("build,code", _BAD_PACKAGES)
def test_cli_route_validates_the_package(croot, build, code):
    pkg = build(croot)
    _refused(_route_cli(pkg, 1), code)


def test_cli_route_accepts_a_fresh_package_and_a_slug_free_placed_contract(mkroot):
    fresh = _mkpkg(mkroot(), _rid(1))  # no contract yet: Wave 4 routes before Wave 5
    assert _printed(_route_cli(fresh, 0))["route"] == "none"
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    placed = _link(root, 2, 1, "surgical")  # `place` writes a contract with no slug
    assert "slug" not in (placed / "return-contract.yaml").read_text()
    assert _printed(_route_cli(placed, 1, cycles=1))["route"] == "surgical"


def test_cli_route_derives_the_cycle_count(mkroot):
    # a regenerate link plus a surgical link count 2: one cycle is still left (issue 1350)
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    _link(root, 2, 1, "regenerate", state="archive", superseded_by=3)
    head = _link(root, 3, 2, "surgical")
    assert _printed(_route_cli(head, 1, cycles=2))["route"] == "surgical"
    for wrong in (0, 1, 3):
        _refused(_route_cli(head, 1, cycles=wrong), "E-REMEDIATE-ARGS")
    # one more surgical link counts 3: the cap is reached and the route escalates
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    _link(root, 2, 1, "regenerate", state="archive", superseded_by=3)
    _link(root, 3, 2, "surgical", state="archive", superseded_by=4)
    head = _link(root, 4, 3, "surgical")
    assert _printed(_route_cli(head, 1, cycles=3))["route"] == "escalate"
    _refused(_route_cli(head, 1, cycles=2), "E-REMEDIATE-ARGS")
    # a medium link adds 0
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    _link(root, 2, 1, "surgical", state="archive", superseded_by=3)
    head = _link(root, 3, 2, "medium", extra=["medium_pass: used"])
    assert _printed(_route_cli(head, 0, medium=3, cycles=1))["route"] == "none"
    _refused(_route_cli(head, 0, medium=3, cycles=2), "E-REMEDIATE-ARGS")
    # a finished package that carries a digest starts at 0 (its ancestors add nothing)
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    _link(root, 2, 1, "surgical", state="archive", superseded_by=3)
    done = _link(root, 3, 2, "surgical", extra=[f"reviewed_plan_sha256: {_DIGEST}"])
    assert _printed(_route_cli(done, 1, cycles=0))["route"] == "surgical"
    _refused(_route_cli(done, 1, cycles=1), "E-REMEDIATE-ARGS")
    # a missing ancestor refuses and never defaults to zero
    root = mkroot()
    orphan = _link(root, 3, 2, "surgical")
    _refused(_route_cli(orphan, 1, cycles=0), "E-REMEDIATE-STATE")
    _refused(_route_cli(orphan, 1, cycles=1), "E-REMEDIATE-STATE")
    # a cycle refuses
    root = mkroot()
    _link(root, 2, 3, "surgical", state="archive")
    looped = _link(root, 3, 2, "surgical")
    _refused(_route_cli(looped, 1, cycles=0), "E-REMEDIATE-STATE")
    # a count above 3 refuses
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    _link(root, 2, 1, "surgical", state="archive", superseded_by=3)
    _link(root, 3, 2, "surgical", state="archive", superseded_by=4)
    _link(root, 4, 3, "surgical", state="archive", superseded_by=5)
    deep = _link(root, 5, 4, "surgical")
    _refused(_route_cli(deep, 1, cycles=3), "E-REMEDIATE-STATE")


@pytest.mark.parametrize("regenerations", ["3", "9"])
def test_cli_old_package_with_regenerations_3_routes_surgical(mkroot, regenerations):
    # a finished package of the old rule: the counter is audit only and is not read
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    old = _link(
        root,
        2,
        1,
        "regenerate",
        extra=[f"reviewed_plan_sha256: {_DIGEST}"],
    )
    text = (
        (old / "return-contract.yaml")
        .read_text()
        .replace("regenerations: 1", f"regenerations: {regenerations}")
    )
    (old / "return-contract.yaml").write_text(text)
    p = _route_cli(old, 7, cycles=0)
    assert _printed(p) == {"route": "surgical", "forced": False}


def test_cli_route_inconsistent_state_is_a_refusal_not_a_traceback(croot):
    # the marker without any remediation_route is inconsistent: route() raises ValueError,
    # and _cmd_route must turn it into a coded refusal
    pkg = _mkpkg(croot, _rid(1), _contract("medium_pass: used"))
    p = _route_cli(pkg, 0, medium=3)
    assert p.returncode == 1 and p.stdout == ""
    assert "Traceback" not in p.stderr and "ValueError" not in p.stderr
    assert "E-REMEDIATE-CONTRACT" in p.stderr or "E-REMEDIATE-STATE" in p.stderr


def _snapshot(root):
    return sorted(
        (
            str(p.relative_to(root)),
            p.read_bytes() if p.is_file() else None,
            p.stat().st_mtime_ns,
        )
        for p in root.rglob("*")
    )


def test_cli_route_writes_nothing(croot):
    _loop_start(croot, 1, superseded_by=2)
    placed = _link(croot, 2, 1, "surgical")
    bad = _mkpkg(croot, _rid(5), _contract(f"slug: {_rid(6)}"))
    before = _snapshot(croot)
    assert _printed(_route_cli(placed, 1, cycles=1))["route"] == "surgical"
    _refused(_route_cli(bad, 1), "E-REMEDIATE-SOURCE")
    assert _snapshot(croot) == before


# ---- the strict contract-key reader (called directly, not through the CLI) ---------


def _contract_file(tmp_path, *lines):
    p = tmp_path / "return-contract.yaml"
    p.write_text(_contract(*lines))
    return p


@pytest.mark.parametrize(
    "key,value",
    [
        ("medium_pass", "used"),
        ("remediation_route", "surgical"),
        ("remediation_route", "regenerate"),
        ("remediation_route", "medium"),
    ],
)
def test_reader_reads_the_valid_values(tmp_path, key, value):
    assert (
        rm._read_contract_key(_contract_file(tmp_path, f"{key}: {value}"), key) == value
    )


def test_reader_reads_the_counter_as_an_integer(tmp_path):
    assert (
        rm._read_contract_key(
            _contract_file(tmp_path, "regenerations: 3"), "regenerations"
        )
        == 3
    )


@pytest.mark.parametrize("key", ["medium_pass", "remediation_route", "regenerations"])
def test_reader_reads_a_missing_contract_or_key_as_none(tmp_path, key):
    assert rm._read_contract_key(tmp_path / "absent.yaml", key) is None
    assert (
        rm._read_contract_key(_contract_file(tmp_path, "status: success"), key) is None
    )


@pytest.mark.parametrize(
    "lines",
    [
        ["medium_pass: true"],
        ["medium_pass:"],
        ["medium_pass: null"],
        ["medium_pass: Used"],
        ["medium_pass: used", "medium_pass: used"],
        ["remediation_route:"],
        ["remediation_route: null"],
        ["remediation_route: none"],
        ["remediation_route: Surgical"],
        ["remediation_route: surgical", "remediation_route: surgical"],
        ["regenerations: x"],
        ["regenerations: -1"],
        ["regenerations: 1", "regenerations: 1"],
    ],
)
def test_reader_refuses_a_malformed_key(tmp_path, lines):
    contract = _contract_file(tmp_path, *lines)
    key = lines[0].split(":")[0]
    with pytest.raises(rm.RemediateError) as err:
        rm._read_contract_key(contract, key)
    assert err.value.code == "E-REMEDIATE-CONTRACT"


def test_reader_refuses_a_symlinked_contract(tmp_path):
    real = tmp_path / "real.yaml"
    real.write_text(_contract("medium_pass: used"))
    link = tmp_path / "return-contract.yaml"
    link.symlink_to(real)
    with pytest.raises(rm.RemediateError) as err:
        rm._read_contract_key(link, "medium_pass")
    assert err.value.code == "E-REMEDIATE-CONTRACT"


# --------------------------------------------------------------------------
# Task 4: package copy, archive, place, restore, mark, release
# --------------------------------------------------------------------------
import hashlib  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import shutil  # noqa: E402

OLD = "TASK-WF-authLogin-20261001-063000"
STAMP = "20261002-000000"
NEW = f"TASK-WF-authLogin-{STAMP}"
COUNTS = '{"blocking": 1, "label_high": 0, "medium": 2, "note": 3}'
BASE_CONTRACT = (
    f'contract_version: "1.1"\nstatus: success\nslug: {OLD}\n'
    f"plan_path: ./{OLD}.md\nsource_path: ./source.md\n"
)
PLAN = f"---\nschema: workflow-plan/1.2\nslug: {OLD}\n---\n# Demo\n\nOld  sentence.\nKeep me.\n"


def _kernel_ok(tmp_path):
    a, b = tmp_path / "probe-a", tmp_path / "probe-b"
    a.mkdir()
    try:
        rm._load_helper().rename_noreplace(str(a), str(b))
    except Exception:
        return False
    return True


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "checkout"
    (root / ".git").mkdir(parents=True)
    if not _kernel_ok(tmp_path):
        pytest.skip("kernel lacks renameat2 RENAME_NOREPLACE")
    return root


def make_pkg(root, contract=BASE_CONTRACT, pid=OLD):
    pkg = root / ".dev/tasks/to-do" / pid
    pkg.mkdir(parents=True)
    (pkg / f"{pid}.md").write_text(PLAN.replace(OLD, pid))
    (pkg / "source.md").write_text("the source\n")
    if contract is not None:
        (pkg / "return-contract.yaml").write_text(contract)
    return pkg


def top_keys(text):
    return [
        ln.split(":", 1)[0] for ln in text.splitlines() if re.match(r"^[A-Za-z_]+:", ln)
    ]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def repaired_copy(root, old=OLD, new=NEW):
    info = rm.prepare(root, old, new)
    copy = Path(info["copy_dir"])
    f = copy / f"{new}.md"
    f.write_text(f.read_text().replace("Old  sentence.", "New sentence."))
    return info, copy


def review_file(tmp_path):
    p = tmp_path / "REPORT.md"
    p.write_text("# review\nfinding B1\n")
    return p


@pytest.mark.parametrize("taken", [None, "archive", "done", "to-do"])
def test_end_to_end_surgical(repo, tmp_path, taken):
    pkg = make_pkg(repo)
    tasks = repo / ".dev/tasks"
    if taken:
        (tasks / taken / f"TASK-WF-authLogin-{STAMP}").mkdir(parents=True)
    old_sha = sha(pkg / f"{OLD}.md")
    new = rm.reserve(repo, OLD, now=STAMP)
    assert new == (NEW if taken is None else NEW + "-2")
    assert (tasks / "to-do" / new).is_dir() and not os.listdir(tasks / "to-do" / new)
    info, copy = repaired_copy(repo, new=new)
    assert info["old_plan_sha256"] == old_sha
    assert f"slug: {new}" in (copy / f"{new}.md").read_text()  # gate rule on the copy
    rm.archive(repo, pkg, new)
    arch = tasks / "archive" / OLD
    assert sha(arch / f"{OLD}.md") == old_sha
    assert not (tasks / "to-do" / OLD).exists()
    rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
    rm.mark(tasks / "to-do" / new, fix_cycles=1)
    newp = tasks / "to-do" / new
    contract = (newp / "return-contract.yaml").read_text()
    assert 'contract_version: "1.1"' in contract
    assert f"supersedes: {OLD}" in contract
    assert "remediation_route: surgical" in contract
    assert "fix_cycles: 1" in contract
    acontract = (arch / "return-contract.yaml").read_text()
    assert f"superseded_by: {new}" in acontract
    assert "## Revision 1" in (newp / "source.md").read_text()
    assert OLD in (newp / "source.md").read_text()
    assert (newp / "source.md").read_text().startswith("the source\n")
    for name in ("plan.diff", "prior-findings.md", "old-plan.md", "revision-log.md"):
        assert (newp / "artifacts" / name).is_file()
    assert sha(newp / "artifacts/old-plan.md") == old_sha
    diff = (newp / "artifacts/plan.diff").read_text()
    assert "-Old  sentence." in diff and "+New sentence." in diff
    for c in (contract, acontract):
        keys = top_keys(c)
        assert len(keys) == len(set(keys))


def test_revision_number_increments(repo, tmp_path):
    pkg = make_pkg(repo)
    (pkg / "source.md").write_text("src\n\n## Revision 1\n\nold\n")
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    rm.archive(repo, pkg, new)
    rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
    assert (
        "## Revision 2" in (repo / ".dev/tasks/to-do" / new / "source.md").read_text()
    )


_THREE_TASKS = (
    "---\nschema: workflow-plan/1.2\nslug: TASK-WF-authLogin-20261001-063000\n"
    "depth: deep\n---\n# Demo\n\nGoal: x\n\n## Constraints\n\n- keep it small\n\n"
    "## Task 1: First\n\nAcceptance criteria:\n- a\n\n"
    "## Task 2: Second\n\nAcceptance criteria:\n- criterion before\n\n"
    "## Task 3: Third\n\nAcceptance criteria:\n- c d\n"
)


def test_changed_sections_names_only_units_with_a_changed_line():
    new = _THREE_TASKS.replace("criterion before", "criterion after").replace(
        "- c d", "-   c    d"
    )
    assert rm.changed_sections(_THREE_TASKS, new) == [
        "Task 2"
    ]  # Task 3: whitespace only
    assert rm.changed_sections(_THREE_TASKS, _THREE_TASKS) == []


def test_changed_sections_lists_a_removed_task_and_a_global_heading():
    without_task_3 = _THREE_TASKS.split("## Task 3:")[0].rstrip("\n") + "\n"
    assert rm.changed_sections(_THREE_TASKS, without_task_3) == ["Task 3"]
    edited = _THREE_TASKS.replace("keep it small", "keep it tiny")
    assert rm.changed_sections(_THREE_TASKS, edited) == ["Constraints"]


def test_changed_sections_ignores_only_the_front_matter_slug_line():
    other_slug = _THREE_TASKS.replace(
        "authLogin-20261001-063000", "authLogin-20261002-000000"
    )
    assert rm.changed_sections(_THREE_TASKS, other_slug) == []
    other_depth = _THREE_TASKS.replace("depth: deep", "depth: quick")
    assert rm.changed_sections(_THREE_TASKS, other_depth) == ["preamble"]


def test_place_records_changed_sections(repo, tmp_path):
    pkg = make_pkg(repo)
    (pkg / f"{OLD}.md").write_text(_THREE_TASKS)
    new = rm.reserve(repo, OLD, now=STAMP)
    info = rm.prepare(repo, OLD, new)
    copy = Path(info["copy_dir"])
    f = copy / f"{new}.md"
    f.write_text(f.read_text().replace("criterion before", "criterion after"))
    rm.archive(repo, pkg, new)
    out = rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
    assert out["changed_sections"] == ["Task 2"]
    log = (repo / ".dev/tasks/to-do" / new / "artifacts/revision-log.md").read_text()
    assert log.count("- changed sections:") == 1
    assert "- changed sections: Task 2\n" in log


def test_place_after_prepare_records_no_changed_sections(repo, tmp_path):
    # prepare rewrites the front-matter slug line of every copy; an unedited copy is still "none"
    pkg = make_pkg(repo)
    (pkg / f"{OLD}.md").write_text(_THREE_TASKS)
    new = rm.reserve(repo, OLD, now=STAMP)
    copy = Path(rm.prepare(repo, OLD, new)["copy_dir"])
    rm.archive(repo, pkg, new)
    out = rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
    assert out["changed_sections"] == []
    log = (repo / ".dev/tasks/to-do" / new / "artifacts/revision-log.md").read_text()
    assert "- changed sections: none\n" in log


def _set_label(pkg, label):
    """Give a package a ``source.md`` that carries one ``- Complexity:`` line."""
    (Path(pkg) / "source.md").write_text(f"the source\n\n- Complexity: {label}\n")


def _complexity_cli(pkg, capsys):
    rc = rm.main(["complexity", "--package", str(pkg)])
    return rc, capsys.readouterr()


def test_complexity_parse_accepts_rubric_suffix():
    for text in (
        "- Complexity: simple (rubric: x)\n",
        "- Complexity: Simple\n",
        "intro\n- Complexity: simple,\nmore\n",
    ):
        assert rm._complexity(text) is True, text


def test_complexity_parse_two_lines_is_not_simple():
    assert rm._complexity("- Complexity: simple\n- Complexity: simple\n") is False
    assert rm._complexity("no label here\n") is False
    assert rm._complexity("- Complexity: medium\n") is False
    assert rm._complexity("  - Complexity: simple\n") is False  # not at line start
    # the word must follow the label on the same line: a line end is not a space
    assert rm._complexity("- Complexity:\nSimple\n") is False
    assert rm._complexity("- Complexity:\n\n  simple plan\n") is False
    assert rm._complexity("- Complexity:\tsimple\n") is True


def test_complexity_reads_source_not_front_matter(croot, capsys):
    pkg = _mkpkg(croot, _rid(1))
    plan = pkg / f"{_rid(1)}.md"
    plan.write_text(plan.read_text().replace("slug:", "complexity: simple\nslug:", 1))
    _set_label(pkg, "complex")
    rc, out = _complexity_cli(pkg, capsys)
    assert rc == 0 and json.loads(out.out) == {"simple": False}
    _set_label(pkg, "simple (rubric: x)")
    rc, out = _complexity_cli(pkg, capsys)
    assert rc == 0 and json.loads(out.out) == {"simple": True}


def test_complexity_cli_survives_non_utf8_source(croot, capsys):
    pkg = _mkpkg(croot, _rid(1))
    (pkg / "source.md").write_bytes(b"\xff\xfe\x80\n- Complexity: simple\n\xc3\x28\n")
    rc, out = _complexity_cli(pkg, capsys)
    assert rc == 0 and json.loads(out.out) == {"simple": True}
    assert "Traceback" not in out.err
    (pkg / "source.md").write_bytes(b"\xff\xfe\x80")
    rc, out = _complexity_cli(pkg, capsys)
    assert rc == 0 and json.loads(out.out) == {"simple": False}
    (pkg / "source.md").unlink()
    rc, out = _complexity_cli(pkg, capsys)  # a missing source.md is not Simple
    assert rc == 0 and json.loads(out.out) == {"simple": False}


def test_place_keeps_complexity_label_from_archived_source(repo, tmp_path):
    pkg = make_pkg(repo)
    _set_label(pkg, "complex")
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    _set_label(copy, "simple")  # place never reads the copy's source.md
    rm.archive(repo, pkg, new)
    rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
    leaf = repo / ".dev/tasks/to-do" / new
    placed = (leaf / "source.md").read_text()
    assert "- Complexity: complex" in placed and "- Complexity: simple" not in placed
    assert rm._complexity(placed) is False


def test_archive_none_appends_one_unrecorded_line(repo):
    pkg = make_pkg(repo)
    rm.archive(repo, pkg, "none")
    text = (repo / ".dev/tasks/archive" / OLD / "return-contract.yaml").read_text()
    assert text.count("replacement id is unrecorded") == 1
    assert "superseded_by" not in text
    assert text.count("SUPERSEDED") == 1


@pytest.mark.parametrize("word", ["SUPERSEDED", "superseded", "Superseded"])
def test_existing_superseded_gets_no_second_item(repo, word):
    contract = BASE_CONTRACT + f'unresolved:\n  - "{word} by hand"\nhandoff: none\n'
    pkg = make_pkg(repo, contract)
    rm.archive(repo, pkg, "none")
    out = (repo / ".dev/tasks/archive" / OLD / "return-contract.yaml").read_text()
    assert out == contract


@pytest.mark.parametrize("superseded_by", ["none", NEW])
@pytest.mark.parametrize(
    "tail",
    [
        # another package's "superseded" mentioned mid-sentence in an unresolved item
        'unresolved:\n  - "Written for X; another package is superseded."\nhandoff: none\n',
        # only the superseded_by key, no warning item
        "superseded_by: other-id\nhandoff: none\n",
    ],
)
def test_unrelated_superseded_mention_still_gets_the_warning(repo, tail, superseded_by):
    contract = BASE_CONTRACT + tail
    pkg = make_pkg(repo, contract)
    rm.archive(repo, pkg, superseded_by)
    out = (repo / ".dev/tasks/archive" / OLD / "return-contract.yaml").read_text()
    assert len(re.findall(r'^\s*- "SUPERSEDED', out, re.M)) == 1
    keys = top_keys(out)
    assert len(keys) == len(set(keys))
    rm.restore(repo, OLD)
    back = repo / ".dev/tasks/to-do" / OLD / "return-contract.yaml"
    assert back.read_text() == contract


def test_inline_list_warning_gets_no_second_item(repo):
    contract = BASE_CONTRACT + 'unresolved: ["SUPERSEDED by hand", "x"]\n'
    pkg = make_pkg(repo, contract)
    rm.archive(repo, pkg, "none")
    out = (repo / ".dev/tasks/archive" / OLD / "return-contract.yaml").read_text()
    assert out == contract


def test_single_quoted_inline_warning_with_doubled_quote_gets_no_second_item(repo):
    # YAML escapes a quote inside a single-quoted item by doubling it
    contract = BASE_CONTRACT + "unresolved: ['SUPERSEDED by an owner''s migration']\n"
    pkg = make_pkg(repo, contract)
    rm.archive(repo, pkg, "none")
    out = (repo / ".dev/tasks/archive" / OLD / "return-contract.yaml").read_text()
    assert out == contract


def test_comma_inside_one_quoted_inline_item_is_not_a_warning(repo):
    # one item whose text contains ", superseded": not a second item, not a warning
    contract = (
        BASE_CONTRACT + 'unresolved: ["unrelated, superseded by another package"]\n'
    )
    pkg = make_pkg(repo, contract)
    rm.archive(repo, pkg, "none")
    out = (repo / ".dev/tasks/archive" / OLD / "return-contract.yaml").read_text()
    assert out.count("SUPERSEDED") == 1
    rm.restore(repo, OLD)
    back = repo / ".dev/tasks/to-do" / OLD / "return-contract.yaml"
    assert back.read_text() == contract


@pytest.mark.parametrize(
    "tail",
    [
        "unresolved: []\nhandoff: none\n",
        "",
        'unresolved:\n  - "one"\nhandoff: none\n',
        'unresolved:\n  - "one"\n  - "two"\n',
        "handoff: none\nunresolved:\n- one\nreflect: ok\n",
        'unresolved: ["x"]\nreflect: ok\n',
        "unresolved:\nreflect: ok\n",
    ],
)
@pytest.mark.parametrize("newline", [True, False])
def test_unresolved_forms_and_restore_is_byte_identical(repo, tmp_path, tail, newline):
    contract = BASE_CONTRACT + tail
    if not newline:
        contract = contract.rstrip("\n")
    pkg = make_pkg(repo, contract)
    new = rm.reserve(repo, OLD, now=STAMP)
    rm.archive(repo, pkg, new)
    arch = repo / ".dev/tasks/archive" / OLD
    text = (arch / "return-contract.yaml").read_text()
    assert text.count("SUPERSEDED by") == 1
    keys = top_keys(text)
    assert len(keys) == len(set(keys))
    other = [
        k
        for k in keys
        if k not in top_keys(contract) and k not in ("superseded_by", "unresolved")
    ]
    assert other == []
    if "handoff: none" in tail and "unresolved:\n- one" in tail:
        assert '- one\n- "SUPERSEDED' in text  # same list style, list followed by keys
        assert text.index("SUPERSEDED by") < text.index("reflect: ok")
    # failed place (copy dir missing) -> release -> restore
    with pytest.raises(rm.RemediateError):
        rm.place(
            repo, OLD, new, str(tmp_path / "nope"), COUNTS, str(review_file(tmp_path))
        )
    rm.release(repo, new)
    assert not (repo / ".dev/tasks/to-do" / new).exists()
    rm.restore(repo, OLD)
    back = repo / ".dev/tasks/to-do" / OLD
    assert (back / "return-contract.yaml").read_text() == contract
    assert not (back / "artifacts").exists()
    assert (
        "SUPERSEDED" not in (back / "return-contract.yaml").read_text()
        or "SUPERSEDED" in contract
    )
    assert not (repo / ".dev/tasks/archive" / OLD).exists()


def test_missing_contract_gets_minimal_partial_and_restore_removes_it(repo):
    pkg = make_pkg(repo, contract=None)
    rm.archive(repo, pkg, "none")
    arch = repo / ".dev/tasks/archive" / OLD
    text = (arch / "return-contract.yaml").read_text()
    assert "status: partial" in text and 'contract_version: "1.1"' in text
    assert text.count("unrecorded") == 1
    assert (arch / "artifacts/archive-undo.txt").is_file()
    rm.restore(repo, OLD)
    back = repo / ".dev/tasks/to-do" / OLD
    assert not (back / "return-contract.yaml").exists()
    assert not (back / "artifacts").exists()


def test_restore_keeps_preexisting_artifacts_dir(repo):
    pkg = make_pkg(repo)
    (pkg / "artifacts").mkdir()
    (pkg / "artifacts/keep.txt").write_text("k")
    rm.archive(repo, pkg, "none")
    rm.restore(repo, OLD)
    back = repo / ".dev/tasks/to-do" / OLD
    assert os.listdir(back / "artifacts") == ["keep.txt"]
    assert (back / "return-contract.yaml").read_text() == BASE_CONTRACT


def test_reserve_collision_suffixes_and_exhaustion(repo):
    make_pkg(repo)
    tasks = repo / ".dev/tasks"
    (tasks / "archive" / NEW).mkdir(parents=True)
    assert rm.reserve(repo, OLD, now=STAMP) == NEW + "-2"
    for n in range(3, 10):
        (tasks / "done" / f"{NEW}-{n}").mkdir(parents=True, exist_ok=True)
    with pytest.raises(rm.RemediateError) as e:
        rm.reserve(repo, OLD, now=STAMP)
    assert e.value.code == "E-PACKAGE-COLLISION"
    # only the one leaf created earlier remains new
    assert sorted(p.name for p in (tasks / "to-do").iterdir()) == sorted(
        [OLD, NEW + "-2"]
    )


def test_reserve_uses_real_clock_id_rule(repo):
    make_pkg(repo)
    new = rm.reserve(repo, OLD)
    assert re.match(r"^TASK-WF-authLogin-\d{8}-\d{6}(-[2-9])?$", new)


def test_place_fails_when_leaf_missing_or_not_empty(repo, tmp_path):
    pkg = make_pkg(repo)
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    rm.archive(repo, pkg, new)
    rev = str(review_file(tmp_path))
    leaf = repo / ".dev/tasks/to-do" / new
    (leaf / "stray.txt").write_text("x")
    with pytest.raises(rm.RemediateError) as e:
        rm.place(repo, OLD, new, str(copy), COUNTS, rev)
    assert e.value.code == "E-REMEDIATE-LEAF"
    with pytest.raises(rm.RemediateError):  # release refuses foreign content
        rm.release(repo, new)
    assert (leaf / "stray.txt").exists()
    (leaf / "stray.txt").unlink()
    leaf.rmdir()
    with pytest.raises(rm.RemediateError) as e:
        rm.place(repo, OLD, new, str(copy), COUNTS, rev)
    assert e.value.code == "E-REMEDIATE-LEAF"


def test_place_refuses_while_old_package_is_still_in_to_do(repo, tmp_path):
    pkg = make_pkg(repo)
    tasks = repo / ".dev/tasks"
    plan_sha, contract = (
        sha(pkg / f"{OLD}.md"),
        (pkg / "return-contract.yaml").read_text(),
    )
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    with pytest.raises(rm.RemediateError) as e:  # no rm.archive call
        rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
    assert e.value.code == "E-REMEDIATE-SOURCE"
    assert sha(pkg / f"{OLD}.md") == plan_sha
    assert (pkg / "return-contract.yaml").read_text() == contract
    assert not (tasks / "archive").exists() or not os.listdir(tasks / "archive")
    assert os.listdir(tasks / "to-do" / new) == []


def test_archive_never_overwrites_existing_destination(repo):
    pkg = make_pkg(repo)
    dest = repo / ".dev/tasks/archive" / OLD
    dest.mkdir(parents=True)
    (dest / "marker").write_text("keep")
    before = (pkg / "return-contract.yaml").read_text()
    with pytest.raises(rm.RemediateError):
        rm.archive(repo, pkg, "none")
    assert (dest / "marker").read_text() == "keep" and os.listdir(dest) == ["marker"]
    assert (pkg / "return-contract.yaml").read_text() == before


def test_failed_place_release_restore_leaves_no_new_package(
    repo, tmp_path, monkeypatch
):
    pkg = make_pkg(repo)
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    rm.archive(repo, pkg, new)

    def boom(*a):
        raise RuntimeError("diff failed")

    monkeypatch.setattr(rm, "_diff_w", boom)
    with pytest.raises(RuntimeError):
        rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
    leaf = repo / ".dev/tasks/to-do" / new
    assert os.listdir(leaf)  # half filled
    assert rm.release(repo, new)["status"] == "released"
    rm.restore(repo, OLD)
    todo = sorted(p.name for p in (repo / ".dev/tasks/to-do").iterdir())
    assert todo == [OLD]
    assert not list((repo / ".dev/tasks/archive").iterdir())
    assert (
        repo / ".dev/tasks/to-do" / OLD / "return-contract.yaml"
    ).read_text() == BASE_CONTRACT


def test_release_removes_empty_leaf_and_is_idempotent(repo):
    make_pkg(repo)
    new = rm.reserve(repo, OLD, now=STAMP)
    assert rm.release(repo, new)["status"] == "released"
    assert rm.release(repo, new)["status"] == "absent"


def test_mark_regenerate_writes_link_fields(repo):
    pkg = make_pkg(repo)
    rm.mark(
        pkg,
        supersedes="TASK-WF-authLogin-20260901-000000",
        route_name="regenerate",
        finding_counts=COUNTS,
    )
    text = (pkg / "return-contract.yaml").read_text()
    assert "supersedes: TASK-WF-authLogin-20260901-000000" in text
    assert "remediation_route: regenerate" in text
    assert (
        'finding_counts: {"blocking": 1, "label_high": 0, "medium": 2, "note": 3}'
        in text
    )
    with pytest.raises(rm.RemediateError):  # the three go together
        rm.mark(pkg, supersedes="TASK-WF-authLogin-20260901-000000")


def test_mark_review_fail_replaces_and_never_duplicates(repo):
    pkg = make_pkg(repo, BASE_CONTRACT + "review_verdict: PASS\nfix_cycles: 0\n")
    rm.mark(pkg, review_fail=True, open_blockers="B1, B2", fix_cycles=2)
    rm.mark(pkg, review_fail=True, open_blockers="B2", fix_cycles=2, superseded_by=NEW)
    text = (pkg / "return-contract.yaml").read_text()
    keys = top_keys(text)
    assert len(keys) == len(set(keys))
    assert "review_verdict: FAIL" in text and 'open_blockers: ["B2"]' in text
    assert "fix_cycles: 2" in text and f"superseded_by: {NEW}" in text
    with pytest.raises(rm.RemediateError):
        rm.mark(pkg, review_fail=True)  # no blockers named
    with pytest.raises(rm.RemediateError):
        rm.mark(pkg, open_blockers="B1")  # blockers without FAIL


def test_mark_without_contract_creates_minimal_regenerate_links(repo):
    pkg = make_pkg(repo, contract=None)
    old = "TASK-WF-authLogin-20260901-000000"
    rm.mark(pkg, supersedes=old, route_name="regenerate", finding_counts=COUNTS)
    text = (pkg / "return-contract.yaml").read_text()
    keys = top_keys(text)
    assert keys == [
        "contract_version",
        "status",
        "slug",
        "supersedes",
        "remediation_route",
        "finding_counts",
        "regenerations",
    ]
    assert 'contract_version: "1.1"' in text and "status: partial" in text
    assert f"slug: {OLD}" in text and f"supersedes: {old}" in text
    assert "remediation_route: regenerate" in text
    assert "regenerations: 1" in text  # no superseded package on disk counts as 0


OLDER = "TASK-WF-authLogin-20260901-000000"


def _superseded(repo, state, contract):
    pkg = repo / ".dev/tasks" / state / OLDER
    pkg.mkdir(parents=True)
    if contract is not None:
        (pkg / "return-contract.yaml").write_text(contract)
    return pkg


def _regenerate(pkg):
    rm.mark(pkg, supersedes=OLDER, route_name="regenerate", finding_counts=COUNTS)
    return (pkg / "return-contract.yaml").read_text()


def test_mark_regenerate_refuses_label_raised_to_simple(repo):
    old = _superseded(repo, "archive", BASE_CONTRACT)
    pkg = make_pkg(repo)
    _set_label(old, "complex")
    _set_label(pkg, "simple")
    before = (pkg / "return-contract.yaml").read_bytes()
    with pytest.raises(rm.RemediateError) as exc:
        rm.mark(pkg, supersedes=OLDER, route_name="regenerate", finding_counts=COUNTS)
    assert exc.value.code == "E-REMEDIATE-SOURCE"
    assert (pkg / "return-contract.yaml").read_bytes() == before  # nothing written
    # a missing source.md of the superseded package counts as not Simple
    (old / "source.md").unlink()
    with pytest.raises(rm.RemediateError):
        rm.mark(pkg, supersedes=OLDER, route_name="regenerate", finding_counts=COUNTS)
    assert (pkg / "return-contract.yaml").read_bytes() == before
    # the reverse and equal labels are accepted
    for old_label, new_label in (
        ("simple", "complex"),
        ("simple", "simple"),
        ("complex", "complex"),
    ):
        _set_label(old, old_label)
        _set_label(pkg, new_label)
        (pkg / "return-contract.yaml").write_bytes(before)
        assert "remediation_route: regenerate" in _regenerate(pkg)


def test_mark_regenerate_ignores_a_symlinked_superseded_package(repo):
    # a symlink named like the superseded package, pointing at an unrelated Simple package,
    # must not lend its source.md: the old plan then counts as not Simple and the raise is refused
    decoy = repo / ".dev/tasks/archive/decoy-package"
    decoy.mkdir(parents=True)
    _set_label(decoy, "simple")
    (repo / ".dev/tasks/archive" / OLDER).symlink_to(decoy, target_is_directory=True)
    pkg = make_pkg(repo)
    _set_label(pkg, "simple")
    before = (pkg / "return-contract.yaml").read_bytes()
    with pytest.raises(rm.RemediateError) as exc:
        rm.mark(pkg, supersedes=OLDER, route_name="regenerate", finding_counts=COUNTS)
    assert exc.value.code == "E-REMEDIATE-SOURCE"
    assert (pkg / "return-contract.yaml").read_bytes() == before  # nothing written


def test_mark_regenerate_counts_one_from_an_old_contract_without_the_key(repo):
    _superseded(repo, "archive", BASE_CONTRACT)
    assert "regenerations: 1" in _regenerate(make_pkg(repo, contract=None))


def test_mark_regenerate_adds_one_to_the_old_counter(repo):
    _superseded(repo, "archive", BASE_CONTRACT + "regenerations: 2\n")
    text = _regenerate(make_pkg(repo, contract=None))
    assert "regenerations: 3" in text
    assert text.count("\nregenerations:") == 1


def test_mark_regenerate_finds_the_old_counter_in_to_do_when_not_archived(repo):
    _superseded(repo, "to-do", BASE_CONTRACT + "regenerations: 1\n")
    assert "regenerations: 2" in _regenerate(make_pkg(repo, contract=None))


def test_mark_regenerate_replaces_a_counter_already_on_the_new_package(repo):
    _superseded(repo, "archive", BASE_CONTRACT + "regenerations: 2\n")
    pkg = make_pkg(repo, BASE_CONTRACT + "regenerations: 9\n")
    text = _regenerate(pkg)
    assert "regenerations: 3" in text and "regenerations: 9" not in text


@pytest.mark.parametrize("bad", ["x", "-1", "1.5", '"2"', ""])
def test_mark_regenerate_refuses_a_malformed_old_counter(repo, bad):
    _superseded(repo, "archive", BASE_CONTRACT + f"regenerations: {bad}\n")
    with pytest.raises(rm.RemediateError) as e:
        _regenerate(make_pkg(repo, contract=None))
    assert e.value.code == "E-REMEDIATE-CONTRACT"


def test_mark_regenerate_refuses_a_duplicated_old_counter(repo):
    _superseded(repo, "archive", BASE_CONTRACT + "regenerations: 1\nregenerations: 2\n")
    with pytest.raises(rm.RemediateError):
        _regenerate(make_pkg(repo, contract=None))


def test_mark_without_the_regenerate_route_writes_no_counter(repo):
    pkg = make_pkg(repo)
    rm.mark(pkg, fix_cycles=1, review_digest=True)
    assert "regenerations" not in (pkg / "return-contract.yaml").read_text()


def _place_after(repo, tmp_path, old_contract):
    pkg = make_pkg(repo, old_contract)
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    rm.archive(repo, pkg, new)
    rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
    return (repo / ".dev/tasks/to-do" / new / "return-contract.yaml").read_text()


def test_place_copies_the_counter_forward_unchanged(repo, tmp_path):
    text = _place_after(repo, tmp_path, BASE_CONTRACT + "regenerations: 2\n")
    assert "regenerations: 2" in text and text.count("\nregenerations:") == 1


def test_place_writes_no_counter_when_the_old_contract_has_none(repo, tmp_path):
    assert "regenerations" not in _place_after(repo, tmp_path, BASE_CONTRACT)


def test_place_refuses_a_malformed_old_counter_before_writing_anything(repo, tmp_path):
    pkg = make_pkg(repo, BASE_CONTRACT + "regenerations: lots\n")
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    rm.archive(repo, pkg, new)
    with pytest.raises(rm.RemediateError) as e:
        rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
    assert e.value.code == "E-REMEDIATE-CONTRACT"
    assert os.listdir(repo / ".dev/tasks/to-do" / new) == []  # the leaf is still empty


def test_mark_still_writes_the_verdict_keys_exactly_as_before(repo):
    pkg = make_pkg(repo)
    rm.mark(pkg, review_fail=True, open_blockers="B1,B2", fix_cycles=2)
    text = (pkg / "return-contract.yaml").read_text()
    assert "review_verdict: FAIL" in text
    assert 'open_blockers: ["B1", "B2"]' in text and "fix_cycles: 2" in text
    assert "regenerations" not in text


def test_mark_review_fail_without_contract_creates_minimal_contract(repo):
    pkg = make_pkg(repo, contract=None)
    rm.mark(pkg, review_fail=True, open_blockers="B1,B2", fix_cycles=0)
    text = (pkg / "return-contract.yaml").read_text()
    keys = top_keys(text)
    assert len(keys) == len(set(keys))
    assert "status: partial" in text and f"slug: {OLD}" in text
    assert "review_verdict: FAIL" in text and 'open_blockers: ["B1", "B2"]' in text


def test_mark_without_contract_or_package_dir_still_fails(repo, tmp_path):
    with pytest.raises(rm.RemediateError) as e:
        rm.mark(tmp_path / "nope", fix_cycles=1)
    assert e.value.code == "E-REMEDIATE-CONTRACT"


def test_mark_fails_on_duplicate_key(repo):
    pkg = make_pkg(repo, BASE_CONTRACT + "fix_cycles: 1\nfix_cycles: 2\n")
    with pytest.raises(rm.RemediateError):
        rm.mark(pkg, fix_cycles=3)


def test_mark_review_digest_writes_the_plan_sha_alone(repo):
    pkg = make_pkg(repo)
    plan = pkg / f"{OLD}.md"
    # the flag is allowed alone: no "mark has nothing to write"
    assert rm.mark(pkg, review_digest=True)["keys"] == ["reviewed_plan_sha256"]
    text = (pkg / "return-contract.yaml").read_text()
    assert f"reviewed_plan_sha256: {sha(plan)}" in text


def test_mark_review_digest_is_replaced_not_duplicated(repo):
    pkg = make_pkg(repo)
    plan = pkg / f"{OLD}.md"
    rm.mark(pkg, review_digest=True)
    first = sha(plan)
    plan.write_text(plan.read_text() + "edited after its review\n")
    rm.mark(pkg, review_digest=True)
    text = (pkg / "return-contract.yaml").read_text()
    assert text.count("\nreviewed_plan_sha256:") == 1
    assert f"reviewed_plan_sha256: {sha(plan)}" in text and first not in text


def test_mark_review_digest_with_review_fail_writes_all_keys_in_one_pass(repo):
    pkg = make_pkg(repo)
    result = rm.mark(
        pkg, review_fail=True, open_blockers="B1", fix_cycles=2, review_digest=True
    )
    assert result["keys"] == [
        "review_verdict",
        "open_blockers",
        "fix_cycles",
        "reviewed_plan_sha256",
    ]
    text = (pkg / "return-contract.yaml").read_text()
    keys = top_keys(text)
    assert len(keys) == len(set(keys))
    assert "review_verdict: FAIL" in text and "fix_cycles: 2" in text


def test_mark_review_digest_needs_the_plan_file(repo):
    pkg = make_pkg(repo)
    (pkg / f"{OLD}.md").unlink()
    with pytest.raises(rm.RemediateError) as e:
        rm.mark(pkg, review_digest=True)
    assert e.value.code == "E-REMEDIATE-CONTRACT"


def test_place_never_copies_the_review_digest_forward(repo, tmp_path):
    pkg = make_pkg(repo)
    rm.mark(
        pkg, review_digest=True
    )  # the old package was reviewed and carries a digest
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    rm.archive(repo, pkg, new)
    rm.place(repo, OLD, new, str(copy), COUNTS, str(review_file(tmp_path)))
    text = (repo / ".dev/tasks/to-do" / new / "return-contract.yaml").read_text()
    assert "reviewed_plan_sha256" not in text


def test_cli_mark_accepts_review_digest_flag(repo):
    pkg = make_pkg(repo)
    r = _run("mark", "--package", str(pkg), "--review-digest")
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout)["keys"] == ["reviewed_plan_sha256"]


def _install_without_sibling(tmp_path):
    skills = tmp_path / "skills"
    dest = skills / "sc-workflow-protocol/scripts"
    dest.mkdir(parents=True)
    shutil.copy(_SCRIPT, dest / "remediate.py")
    return dest / "remediate.py"


def test_missing_sibling_helper_moves_nothing(repo, tmp_path):
    pkg = make_pkg(repo)
    script = _install_without_sibling(tmp_path)
    p = subprocess.run(
        [
            sys.executable,
            str(script),
            "archive",
            "--root",
            str(repo),
            "--package",
            str(pkg),
            "--superseded-by",
            "none",
        ],
        capture_output=True,
        text=True,
    )
    assert p.returncode == 1 and "E-REMEDIATE-HELPER" in p.stderr
    assert pkg.is_dir() and not (repo / ".dev/tasks/archive").exists()
    assert (pkg / "return-contract.yaml").read_text() == BASE_CONTRACT


def test_installed_layout_finds_sibling_helper(repo, tmp_path):
    pkg = make_pkg(repo)
    script = _install_without_sibling(tmp_path)
    helper_dir = tmp_path / "skills/sc-implement-protocol/scripts"
    helper_dir.mkdir(parents=True)
    shutil.copy(rm.HELPER_PATH, helper_dir / "archive_workspace.py")
    p = subprocess.run(
        [
            sys.executable,
            str(script),
            "archive",
            "--root",
            str(repo),
            "--package",
            str(pkg),
            "--superseded-by",
            "none",
        ],
        capture_output=True,
        text=True,
    )
    assert p.returncode == 0, p.stderr
    assert (repo / ".dev/tasks/archive" / OLD).is_dir()


def test_platform_without_renameat2_moves_nothing(repo, monkeypatch):
    pkg = make_pkg(repo)
    monkeypatch.setattr(sys, "platform", "darwin")
    with pytest.raises(rm.RemediateError) as e:
        rm.archive(repo, pkg, "none")
    monkeypatch.undo()
    assert e.value.code == "E-ARCHIVE-PLATFORM"
    assert pkg.is_dir() and not (repo / ".dev/tasks/archive" / OLD).exists()
    assert (pkg / "return-contract.yaml").read_text() == BASE_CONTRACT


def test_cli_reserve_prepare_archive_flow(repo):
    pkg = make_pkg(repo)
    r = _run("reserve", "--root", str(repo), "--old-id", OLD)
    assert r.returncode == 0
    new = r.stdout.strip()
    assert re.match(r"^TASK-WF-authLogin-\d{8}-\d{6}(-[2-9])?$", new)
    p = _run("prepare", "--root", str(repo), "--old-id", OLD, "--new-id", new)
    info = json.loads(p.stdout)
    assert Path(info["copy_dir"]).name == new
    assert info["old_plan_sha256"] == sha(pkg / f"{OLD}.md")
    assert Path(info["tmp_dir"]).name.startswith("sc-workflow-revise.")
    a = _run(
        "archive", "--root", str(repo), "--package", str(pkg), "--superseded-by", new
    )
    assert a.returncode == 0 and json.loads(a.stdout)["status"] == "archived"
    bad = _run(
        "archive", "--root", str(repo), "--package", str(pkg), "--superseded-by", "none"
    )
    assert bad.returncode == 1 and "E-REMEDIATE" in bad.stderr


_SKILL_DIR = _SCRIPT.parents[1]


def test_wave5_merges_into_existing_contract_and_keeps_review_verdict():
    skill = (_SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    contract = (_SKILL_DIR / "refs/return-contract.md").read_text(encoding="utf-8")
    wave5 = skill.split("## Wave 5", 1)[1].split("## Will / Will Not", 1)[0]
    assert "merges into the contract that `place` and `mark` already wrote" in wave5
    assert "never replaces the file" in wave5
    assert "final placed package" in wave5
    assert "`review_verdict`" in wave5.split("keeps every line of", 1)[1]
    assert "every rewrite merges into the existing file" in contract
    assert "`review_verdict`" in contract.split("keeps every other line", 1)[1]
    assert skill.index("## Wave 4R") < skill.index("## Wave 5")
    assert skill.index("## Wave 4 ") < skill.index("## Wave 4R")
    assert "never edit, delete, or regenerate" not in skill
    head = skill.split("---", 2)[1]
    assert "Agent" in head and "Task" in head


def test_revise_waives_source_and_enters_wave_4r_directly():
    parse = (_SKILL_DIR / "refs/input-parse.md").read_text(encoding="utf-8")
    skill = (_SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    assert "With `--revise` the source requirement is waived" in parse
    assert "STOP `E-BAD-FLAG`" in parse.split("With `--revise`", 1)[1].split("\n", 1)[0]
    wave0 = skill.split("## Wave 0", 1)[1].split("## Wave 1", 1)[0]
    assert "the source requirement is waived" in wave0
    assert "Waves 0 to 4 are skipped" in wave0
    assert "enters Wave 4R directly with `<old-id>` = the given package" in wave0


_IMPL_DIR = (
    Path(__file__).resolve().parents[2] / "src/superclaude/skills/sc-implement-protocol"
)


def test_implement_refuses_review_verdict_fail_before_ledger():
    m = (_IMPL_DIR / "refs/managed-workspace.md").read_text(encoding="utf-8")
    detection = m.split("## Detection", 1)[1].split("## Location resolution", 1)[0]
    assert "`review_verdict: FAIL`" in detection
    assert "STOP `E-MANAGED-REVIEW-FAIL`" in detection
    assert "`open_blockers`" in detection
    assert "before any write and before the ledger step" in detection
    assert m.index("E-MANAGED-REVIEW-FAIL") < m.index("## Ledger, artifacts, pins")


def test_review_fail_code_listed_in_every_managed_stop_list():
    skill = (_IMPL_DIR / "SKILL.md").read_text(encoding="utf-8")
    qa = (_IMPL_DIR / "refs/qa.md").read_text(encoding="utf-8")
    assert "| `E-MANAGED-REVIEW-FAIL` |" in skill
    assert "`E-MANAGED-CONFLICT`, `E-MANAGED-REVIEW-FAIL`" in qa
    plugin = (
        Path(__file__).resolve().parents[2]
        / "plugins/superclaude/skills/sc-implement-protocol"
    )
    for rel in ("SKILL.md", "refs/qa.md", "refs/managed-workspace.md"):
        assert (plugin / rel).read_bytes() == (_IMPL_DIR / rel).read_bytes(), rel


def test_contract_pin_and_locations_unchanged():
    m = (_IMPL_DIR / "refs/managed-workspace.md").read_text(encoding="utf-8")
    assert '`contract_version: "1.1"`' in m and 'contract_version: "1.2"' not in m
    arch = (_IMPL_DIR / "scripts/archive_workspace.py").read_text(encoding="utf-8")
    assert 'contract.get("contract_version") != "1.1"' in arch
    assert (
        "<checkout>/.dev/tasks/to-do/<slug>/<slug>.md` or `<checkout>/.dev/tasks/done/<slug>/<slug>.md`"
        in m
    )
    assert 'tasks / "archive"' not in arch and '"tasks" / "archive"' not in arch
    assert (
        "archive/"
        not in m.split("## Location resolution", 1)[1].split("## Ledger", 1)[0]
    )


def test_archive_refuses_symlinked_archive_dir(repo, tmp_path):
    pkg = make_pkg(repo)
    outside = tmp_path / "outside"
    outside.mkdir()
    (repo / ".dev/tasks/archive").symlink_to(outside)
    with pytest.raises(rm.RemediateError) as e:
        rm.archive(repo, pkg, "none")
    assert e.value.code == "E-REMEDIATE-ROOT"
    assert pkg.is_dir() and not os.listdir(outside)


def test_restore_refuses_symlinked_todo_dir(repo, tmp_path):
    pkg = make_pkg(repo)
    rm.archive(repo, pkg, "none")
    todo = repo / ".dev/tasks/to-do"
    todo.rmdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    todo.symlink_to(outside)
    with pytest.raises(rm.RemediateError) as e:
        rm.restore(repo, OLD)
    assert e.value.code == "E-REMEDIATE-ROOT"
    assert (repo / ".dev/tasks/archive" / OLD).is_dir() and not os.listdir(outside)


def test_archive_refuses_preexisting_undo_file_and_keeps_it(repo):
    pkg = make_pkg(repo)
    undo = pkg / "artifacts" / rm.UNDO_NAME
    undo.parent.mkdir()
    undo.write_bytes(b"precious\x00bytes")
    with pytest.raises(rm.RemediateError) as e:
        rm.archive(repo, pkg, "none")
    assert e.value.code == "E-REMEDIATE-CONFLICT"
    assert undo.read_bytes() == b"precious\x00bytes"
    assert not (repo / ".dev/tasks/archive" / OLD).exists()


def test_archive_rollback_deletes_only_undo_file_it_created(repo, monkeypatch):
    pkg = make_pkg(repo)
    (pkg / "artifacts").mkdir()
    (pkg / "artifacts" / "keep.txt").write_text("keep")

    def boom(*a, **k):
        raise OSError("contract write failed")

    monkeypatch.setattr(rm, "_write_atomic", boom)
    with pytest.raises(rm.RemediateError) as e:
        rm.archive(repo, pkg, "none")
    assert "rolled back" in e.value.msg
    assert (pkg / "artifacts" / "keep.txt").read_text() == "keep"
    assert not (
        pkg / "artifacts" / rm.UNDO_NAME
    ).exists()  # the run's own file is removed


def test_archive_rollback_removes_partial_undo_file_with_existing_artifacts(
    repo, monkeypatch
):
    pkg = make_pkg(repo)
    (pkg / "artifacts").mkdir()
    (pkg / "artifacts" / "keep.txt").write_text("keep")
    real = rm._write_new

    def partial(path, data):
        Path(path).write_text("par")  # created, then the write fails
        raise OSError("disk full")

    monkeypatch.setattr(rm, "_write_new", partial)
    with pytest.raises(rm.RemediateError) as e:
        rm.archive(repo, pkg, "none")
    assert "rolled back" in e.value.msg
    assert not (pkg / "artifacts" / rm.UNDO_NAME).exists()
    monkeypatch.setattr(rm, "_write_new", real)
    rm.archive(repo, pkg, "none")  # retry succeeds
    assert (repo / ".dev/tasks/archive" / OLD).is_dir()


def test_write_new_removes_its_partial_file_but_never_a_preexisting_one(tmp_path):
    p = tmp_path / "f.txt"
    with pytest.raises(TypeError):
        rm._write_new(p, 123)  # open succeeds, write fails
    assert not p.exists()
    p.write_bytes(b"mine")
    with pytest.raises(FileExistsError):
        rm._write_new(p, "x")
    assert p.read_bytes() == b"mine"


def test_place_finds_review_inside_old_package_after_archive(repo):
    pkg = make_pkg(repo)
    (pkg / "artifacts").mkdir()
    report = pkg / "artifacts" / "REPORT.md"
    report.write_text("# inside\n")
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    rm.archive(repo, pkg, new)
    assert not report.exists()
    rm.place(repo, OLD, new, str(copy), COUNTS, str(report))
    leaf = repo / ".dev/tasks/to-do" / new
    assert (leaf / "artifacts/prior-findings.md").read_text() == "# inside\n"


def test_place_still_fails_for_nonexistent_review_elsewhere(repo, tmp_path):
    pkg = make_pkg(repo)
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    rm.archive(repo, pkg, new)
    with pytest.raises(rm.RemediateError) as e:
        rm.place(repo, OLD, new, str(copy), COUNTS, str(tmp_path / "nope.md"))
    assert e.value.code == "E-REMEDIATE-SOURCE"


# --------------------------------------------------------------------------
# Task 3: place --route, the marker, medium-ids and failure injection
# --------------------------------------------------------------------------
_GOLDEN_OLD_SHA = "83af3b2de10666328823a8da3311d59694103e6fef47d06b01160e8784b5680a"
_FIXMAP = '{"id": "B1", "action": "applied", "reason": "x"}\n'


def _prepared(repo, tmp_path, contract=BASE_CONTRACT, fixmap=None):
    """reserve, prepare (and edit the copy), archive: everything `place` needs."""
    pkg = make_pkg(repo, contract)
    new = rm.reserve(repo, OLD, now=STAMP)
    info, copy = repaired_copy(repo, new=new)
    if fixmap is not None:
        (copy / "fixmap.md").write_text(fixmap)
    review = review_file(tmp_path)
    rm.archive(repo, pkg, new)
    return new, copy, review


def _tree(path):
    """Every file under path with its bytes (empty folders are not listed)."""
    return {
        str(p.relative_to(path)): p.read_bytes()
        for p in sorted(Path(path).rglob("*"))
        if p.is_file()
    }


def test_place_surgical_output_is_byte_equal_to_today(repo, tmp_path):
    """Golden guard: expected text captured from `place` before issue 1319 changed it."""
    new, copy, review = _prepared(repo, tmp_path, fixmap=_FIXMAP)
    rm.place(repo, OLD, new, str(copy), COUNTS, str(review))
    leaf = repo / ".dev/tasks/to-do" / new
    got = {
        str(p.relative_to(leaf)): p.read_text() for p in leaf.rglob("*") if p.is_file()
    }
    expected = {
        f"{new}.md": (
            f"---\nschema: workflow-plan/1.2\nslug: {new}\n---\n# Demo\n\n"
            "New sentence.\nKeep me.\n"
        ),
        "source.md": (
            "the source\n\n## Revision 1\n\n"
            f"- Replaces package: {OLD} (archived under .dev/tasks/archive/{OLD}/)\n"
            f"- Review report: {review}\n"
            "- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)\n"
        ),
        "return-contract.yaml": (
            'contract_version: "1.1"\n'
            f"supersedes: {OLD}\nremediation_route: surgical\nfinding_counts: {COUNTS}\n"
        ),
        "artifacts/plan.diff": (
            "--- old-plan\n+++ new-plan\n@@ -1,8 +1,8 @@\n ---\n"
            " schema: workflow-plan/1.2\n"
            f"-slug: {OLD}\n+slug: {new}\n"
            " ---\n # Demo\n \n-Old  sentence.\n+New sentence.\n Keep me.\n"
        ),
        "artifacts/prior-findings.md": "# review\nfinding B1\n",
        "artifacts/old-plan.md": PLAN,
        "artifacts/revision-log.md": (
            f"# Revision 1 log\n\n- old package: {OLD}\n- new package: {new}\n"
            f"- old plan sha256: {_GOLDEN_OLD_SHA}\n- review report: {review}\n"
            f"- finding_counts: {COUNTS}\n- changed sections: preamble\n\n## Fix map\n\n{_FIXMAP}"
        ),
    }
    assert got == expected


def _place_medium(repo, tmp_path, contract=BASE_CONTRACT, **kw):
    new, copy, review = _prepared(repo, tmp_path, contract)
    rm.place(repo, OLD, new, str(copy), COUNTS, str(review), **kw)
    return repo / ".dev/tasks/to-do" / new, review


def test_place_medium_route_writes_route_and_marker(repo, tmp_path):
    leaf, review = _place_medium(
        repo, tmp_path, BASE_CONTRACT + "regenerations: 2\n", route="medium"
    )
    contract = (leaf / "return-contract.yaml").read_text()
    lines = contract.splitlines()
    assert lines[0] == 'contract_version: "1.1"'
    for want in (
        f"supersedes: {OLD}",
        "remediation_route: medium",
        "medium_pass: used",
        "regenerations: 2",
        f"finding_counts: {COUNTS}",
    ):
        assert lines.count(want) == 1, want
    assert "remediation_route: surgical" not in contract
    keys = top_keys(contract)
    assert len(keys) == len(set(keys))
    assert "- route: medium\n" in (leaf / "artifacts/revision-log.md").read_text()
    assert "- route: medium\n" in (leaf / "source.md").read_text()


def test_place_surgical_route_carries_the_marker(repo, tmp_path):
    contract = BASE_CONTRACT + "remediation_route: medium\nmedium_pass: used\n"
    leaf, _ = _place_medium(repo, tmp_path, contract)  # the default route
    text = (leaf / "return-contract.yaml").read_text()
    assert "remediation_route: surgical" in text
    assert text.splitlines().count("medium_pass: used") == 1
    assert "- route:" not in (leaf / "artifacts/revision-log.md").read_text()
    assert "- route:" not in (leaf / "source.md").read_text()


def test_place_writes_no_marker_for_a_legacy_contract(repo, tmp_path):
    leaf, _ = _place_medium(repo, tmp_path)  # BASE_CONTRACT has none of the new keys
    text = (leaf / "return-contract.yaml").read_text()
    assert "medium_pass" not in text and "remediation_route: surgical" in text


@pytest.mark.parametrize(
    "bad", ["medium_pass: true", "medium_pass:", "medium_pass: used\nmedium_pass: used"]
)
def test_place_refuses_a_malformed_marker_before_writing(repo, tmp_path, bad):
    new, copy, review = _prepared(repo, tmp_path, BASE_CONTRACT + bad + "\n")
    leaf = repo / ".dev/tasks/to-do" / new
    with pytest.raises(rm.RemediateError) as err:
        rm.place(repo, OLD, new, str(copy), COUNTS, str(review))
    assert err.value.code == "E-REMEDIATE-CONTRACT"
    assert os.listdir(leaf) == []  # the reserved leaf is still empty


def test_place_medium_route_refuses_when_the_marker_is_already_used(repo, tmp_path):
    new, copy, review = _prepared(repo, tmp_path, BASE_CONTRACT + "medium_pass: used\n")
    leaf = repo / ".dev/tasks/to-do" / new
    with pytest.raises(rm.RemediateError) as err:
        rm.place(repo, OLD, new, str(copy), COUNTS, str(review), route="medium")
    assert err.value.code.startswith("E-REMEDIATE-")
    assert os.listdir(leaf) == []


def test_place_accepts_only_the_surgical_and_medium_routes(repo, tmp_path):
    new, copy, review = _prepared(repo, tmp_path)
    leaf = repo / ".dev/tasks/to-do" / new
    for bad in ("regenerate", "none", "Medium", ""):
        with pytest.raises(rm.RemediateError):
            rm.place(repo, OLD, new, str(copy), COUNTS, str(review), route=bad)
        assert os.listdir(leaf) == []


def test_place_cli_route_flag(repo, tmp_path):
    new, copy, review = _prepared(repo, tmp_path)
    base = ["place", "--root", str(repo), "--old-id", OLD, "--new-id", new]
    base += ["--copy-dir", str(copy), "--finding-counts", COUNTS]
    base += ["--review", str(review)]
    p = _run(*base, "--route", "regenerate")  # not a place route
    assert p.returncode == 2 and "invalid choice" in p.stderr
    p = _run(*base, "--route", "medium")
    assert p.returncode == 0, p.stderr
    contract = (repo / ".dev/tasks/to-do" / new / "return-contract.yaml").read_text()
    assert "remediation_route: medium" in contract and "medium_pass: used" in contract


# ---- failure injection: every interruption leaves the state release/restore expect ----


def test_inject_interruption_after_reserve_release_leaves_the_start_state(repo):
    pkg = make_pkg(repo)
    before = _tree(repo / ".dev/tasks")
    new = rm.reserve(repo, OLD, now=STAMP)
    assert (repo / ".dev/tasks/to-do" / new).is_dir()
    rm.release(repo, new)
    assert not (repo / ".dev/tasks/to-do" / new).exists()
    assert _tree(repo / ".dev/tasks") == before and (pkg / f"{OLD}.md").is_file()


def test_inject_interruption_after_archive_restore_then_release(repo):
    pkg = make_pkg(repo)
    before = _tree(repo / ".dev/tasks")
    new = rm.reserve(repo, OLD, now=STAMP)
    repaired_copy(repo, new=new)
    rm.archive(repo, pkg, new)
    assert not (repo / ".dev/tasks/to-do" / OLD).exists()
    rm.restore(repo, OLD)
    rm.release(repo, new)
    assert _tree(repo / ".dev/tasks") == before
    assert not (repo / ".dev/tasks/to-do" / new).exists()


def test_inject_interruption_after_place_a_repeat_refuses_and_undo_restores(
    repo, tmp_path
):
    pkg = make_pkg(repo)
    before = _tree(repo / ".dev/tasks")
    new = rm.reserve(repo, OLD, now=STAMP)
    info, copy = repaired_copy(repo, new=new)
    review = review_file(tmp_path)
    rm.archive(repo, pkg, new)
    rm.place(repo, OLD, new, str(copy), COUNTS, str(review), route="medium")
    placed = _tree(repo / ".dev/tasks")
    with pytest.raises(rm.RemediateError) as err:  # a repeated place on a filled leaf
        rm.place(repo, OLD, new, str(copy), COUNTS, str(review), route="medium")
    assert err.value.code == "E-REMEDIATE-LEAF"
    assert _tree(repo / ".dev/tasks") == placed  # nothing changed
    rm.release(repo, new)
    rm.restore(repo, OLD)
    assert _tree(repo / ".dev/tasks") == before


def test_inject_a_malformed_key_refuses_before_any_write(repo, tmp_path):
    new, copy, review = _prepared(repo, tmp_path, BASE_CONTRACT + "regenerations: x\n")
    before = _tree(repo / ".dev/tasks")
    with pytest.raises(rm.RemediateError) as err:
        rm.place(repo, OLD, new, str(copy), COUNTS, str(review), route="medium")
    assert err.value.code == "E-REMEDIATE-CONTRACT"
    assert _tree(repo / ".dev/tasks") == before


def test_inject_legacy_contracts_read_as_unused_and_first_review(repo):
    pkg = make_pkg(repo)  # a contract written before the new keys
    contract = pkg / "return-contract.yaml"
    assert rm._read_contract_key(contract, "medium_pass") is None
    assert rm._read_contract_key(contract, "remediation_route") is None


def test_inject_an_all_ids_rejected_medium_pass_releases_and_places_nothing(repo):
    pkg = make_pkg(repo)
    before = _tree(repo / ".dev/tasks")
    new = rm.reserve(repo, OLD, now=STAMP)
    repaired_copy(repo, new=new)  # the reviser rejected every id: the copy has no fix
    rm.release(repo, new)  # no archive, no place, no final review
    assert _tree(repo / ".dev/tasks") == before
    assert not (repo / ".dev/tasks/archive").exists()
    assert "medium_pass" not in (pkg / "return-contract.yaml").read_text()


# ---- medium-ids ------------------------------------------------------------------


def _v1_line(fid, severity, blocking, anchor, category="other", claim=None):
    return json.dumps(
        {
            "id": fid,
            "severity": severity,
            "blocking": blocking,
            "category": category,
            "anchor": anchor,
            "refs": [],
            "claim": f"claim of {fid}" if claim is None else claim,
        }
    )


def _v2_line(
    fid, severity, blocking, quote, *, category="other", path="plan.md", line=10
):
    return json.dumps(
        {
            "id": fid,
            "severity": severity,
            "blocking": blocking,
            "category": category,
            "lens": "reflect-pre",
            "claim": f"claim of {fid}",
            "refs": [],
            "citations": [
                {
                    "role": "plan",
                    "path": path,
                    "line_start": line,
                    "line_end": line,
                    "quote": quote,
                }
            ],
        }
    )


def _report(directory, lines=(), fence="findings-v1", *, counts=None):
    """A review report with a findings block (fence None: a Tier 1 report with none)."""
    directory.mkdir(parents=True, exist_ok=True)
    if fence is None:
        text = (
            "# Reflect review (Tier 1)\n\nVerdict: FAIL\n\n| # | Class | Grade |\n"
            "|---|---|---|\n| 1 | Drift | Medium: a finding in prose |\n"
        )
    else:
        block = "".join(f"{x}\n" for x in lines)
        text = f"# Review\n\nVerdict: FAIL\n\n## Findings block\n\n```{fence}\n{block}```\n"
    path = directory / "REPORT.md"
    path.write_text(text)
    if counts is not None:
        b, h, m, n = counts
        (directory / "return-contract.yaml").write_text(
            'contract_version: "1.9.0"\nstatus: success\n'
            f"finding_counts: {{blocking: {b}, label_high: {h}, medium: {m}, note: {n}}}\n"
        )
    return path


def _prior(pkg, text):
    (pkg / "artifacts").mkdir(exist_ok=True)
    (pkg / "artifacts/prior-findings.md").write_text(text)


def _live(pkg, *texts):
    plan = pkg / f"{pkg.name}.md"
    plan.write_text(plan.read_text() + "".join(f"{t}\n" for t in texts))


def _block_text(lines, fence="findings-v1"):
    return (
        f"## Findings block\n\n```{fence}\n"
        + "".join(f"{x}\n" for x in lines)
        + "```\n"
    )


def _mids(pkg, *reviews):
    args = ["medium-ids", "--package", str(pkg)]
    for r in reviews:
        args += ["--review", str(r)]
    return _run(*args)


_ANCHORS = [f"first review anchor number {i}" for i in range(1, 9)]


def _first_review_lines():
    """Two blockers, five Medium findings and one Note: findings-v1 first-review shape."""
    a = _ANCHORS
    return [
        _v1_line("F1", "MAJOR", True, a[0], "contradiction"),
        _v1_line("F2", "CRITICAL", True, a[1], "data-loss"),
        _v1_line("F3", "MAJOR", False, a[2], "contradiction"),
        _v1_line("F4", "MAJOR", False, a[3], "other"),
        _v1_line("F5", "MAJOR", False, a[4], "missing-requirement"),
        _v1_line("F6", "MAJOR", False, a[5], "other"),
        _v1_line("F7", "MAJOR", False, a[6], "unpassable-check"),
        _v1_line("F8", "MINOR", False, a[7], "other"),
    ]


def _scoped_pass(tmp_path, name="rr"):
    lines = [
        '{"prior": "F1", "status": "resolved"}',
        '{"prior": "F2", "status": "resolved"}',
    ]
    return _report(tmp_path / name, lines)


def test_medium_ids_after_a_scoped_re_review_selects_the_five_first_review_mediums(
    mkroot, tmp_path
):
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    pkg = _link(root, 2, 1, "surgical")
    _prior(pkg, _block_text(_first_review_lines()))
    _live(pkg, *_ANCHORS)
    p = _mids(pkg, _scoped_pass(tmp_path))
    assert _printed(p) == {
        "medium": 5,
        "ids": ["R2:F3", "R2:F4", "R2:F5", "R2:F6", "R2:F7"],
        "stale": [],
        "unreadable": 0,
    }


def test_medium_ids_a_rewritten_anchor_is_stale_and_stays_in_ids(mkroot, tmp_path):
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    pkg = _link(root, 2, 1, "surgical")
    _prior(pkg, _block_text(_first_review_lines()))
    _live(pkg, *(a for a in _ANCHORS if a != _ANCHORS[3]))  # F4's anchor was rewritten
    out = _printed(_mids(pkg, _scoped_pass(tmp_path)))
    assert out["stale"] == ["R2:F4"] and "R2:F4" in out["ids"]
    assert out["medium"] == 5 and out["unreadable"] == 0


def test_medium_ids_same_anchor_and_category_collapse_different_categories_stay(
    mkroot, tmp_path
):
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    pkg = _link(root, 2, 1, "surgical")
    anchor = "an anchor that two reviews both flag"
    _live(pkg, anchor)
    # the older row is the same finding as F1: same anchor, category and claim (issue 1937)
    _prior(
        pkg,
        _block_text(
            [_v1_line("F9", "MAJOR", False, anchor, "contradiction", "claim of F1")]
        ),
    )
    latest = _report(
        tmp_path / "latest",
        [
            _v1_line("F1", "MAJOR", False, anchor, "contradiction"),
            _v1_line("F2", "MAJOR", False, anchor, "other"),
        ],
    )
    out = _printed(_mids(pkg, latest))
    # the same anchor and category keep the latest report's id; another category stays
    assert out["ids"] == ["R1:F1", "R1:F2"] and out["medium"] == 2


def test_medium_ids_a_repeated_source_row_counts_once(mkroot, tmp_path):
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    pkg = _link(root, 2, 1, "surgical")
    anchor = "a medium finding read twice"
    _live(pkg, anchor)
    _prior(pkg, "# nothing\n" + _block_text([]))
    report = _report(tmp_path / "r", [_v1_line("F1", "MAJOR", False, anchor)])
    out = _printed(_mids(pkg, report, report))
    assert out["ids"] == ["R1:F1"] and out["medium"] == 1


# ---- issue 1937: different findings stay, a repeated finding or report counts once ----


def _panel_line(fid, severity, blocking, *, quote=None, category="other", line=10):
    """A findings-v2 line of a full-panel report; without a quote the key is path:line."""
    obj = json.loads(
        _v2_line(fid, severity, blocking, quote or "x", category=category, line=line)
    )
    if quote is None:
        del obj["citations"][0]["quote"]
    return json.dumps(obj)


def _panel_report(directory, *, counts=(2, 0, 10, 1)):
    """A made-up full-panel report: prose findings, then the findings block as last section."""
    lines = [
        _panel_line("N1", "CRITICAL", True, quote="blocking quote one"),
        _panel_line("N2", "MAJOR", True, quote="blocking quote two"),
        *(
            _panel_line(f"N{i}", "MAJOR", False, quote=f"panel plan quote {i}")
            for i in range(3, 11)
        ),
        # two different findings on the same plan line and category (recorded N12 and N16)
        _panel_line("N11", "MAJOR", False, category="contradiction", line=40),
        _panel_line("N12", "MAJOR", False, category="contradiction", line=40),
        _panel_line("N13", "MINOR", False, quote="a note quote"),
    ]
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "REPORT.md"
    path.write_text(
        "# Reflect review (Tier 2, panel)\n\nVerdict: FAIL\n\n## Findings\n\n"
        "1. **N1, Blocking (Decision):** prose of a finding.\n\n"
        + _block_text(lines, "findings-v2")
    )
    if counts is not None:
        b, h, m, n = counts
        (directory / "return-contract.yaml").write_text(
            'contract_version: "1.9.0"\nstatus: partial\n'
            f"finding_counts: {{blocking: {b}, label_high: {h}, medium: {m}, note: {n}}}\n"
        )
    return path


_PANEL_IDS = [f"N{i}" for i in range(3, 13)]


def test_medium_ids_reads_all_ten_medium_findings_of_a_full_panel_report(
    mkroot, tmp_path
):
    pkg = _mkpkg(mkroot(), _rid(1))
    out = _printed(_mids(pkg, _panel_report(tmp_path / "panel")))
    assert out["ids"] == [f"R1:{i}" for i in _PANEL_IDS]
    assert out["medium"] == 10 and out["unreadable"] == 0


def test_medium_ids_reads_the_full_panel_report_that_place_saved(repo, tmp_path):
    pkg = make_pkg(repo)
    report = _panel_report(tmp_path / "panel")
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    rm.archive(repo, pkg, new)
    counts = '{"blocking": 2, "label_high": 0, "medium": 10, "note": 1}'
    rm.place(repo, OLD, new, str(copy), counts, str(report))
    leaf = repo / ".dev/tasks/to-do" / new
    out = _printed(_mids(leaf, _report(tmp_path / "rr", [])))  # no open finding
    assert out["ids"] == [f"R2:{i}" for i in _PANEL_IDS]
    assert out["medium"] == 10 and out["unreadable"] == 0


def test_medium_ids_one_anchor_and_category_with_different_claims_are_two_findings(
    mkroot, tmp_path
):
    pkg = _mkpkg(mkroot(), _rid(1))
    anchor = "one plan sentence with two different faults"
    _live(pkg, anchor)
    report = _report(
        tmp_path / "r",
        [
            _v1_line("F1", "MAJOR", False, anchor, claim="the count is wrong"),
            _v1_line("F2", "MAJOR", False, anchor, claim="the  test\tis missing"),
            # the same finding again: whitespace runs in the claim do not matter
            _v1_line("F3", "MAJOR", False, anchor, claim=" the test is   missing "),
        ],
    )
    out = _printed(_mids(pkg, report))
    assert out["ids"] == ["R1:F1", "R1:F2"] and out["medium"] == 2
    assert out["unreadable"] == 0


def test_medium_ids_an_older_row_with_another_claim_stays_with_its_own_number(
    mkroot, tmp_path
):
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    pkg = _link(root, 2, 1, "surgical")
    anchor = "an anchor that two reviews flag for different reasons"
    _live(pkg, anchor)
    _prior(pkg, _block_text([_v1_line("F9", "MAJOR", False, anchor, claim="older")]))
    latest = _report(
        tmp_path / "latest", [_v1_line("F1", "MAJOR", False, anchor, claim="newer")]
    )
    out = _printed(_mids(pkg, latest))
    assert out["ids"] == ["R1:F1", "R2:F9"] and out["medium"] == 2


def test_medium_ids_one_id_on_two_different_rows_is_printed_once_and_counted(
    mkroot, tmp_path
):
    pkg = _mkpkg(mkroot(), _rid(1))
    _live(pkg, "first anchor of a reused id", "second anchor of a reused id")
    report = _report(
        tmp_path / "r",
        [
            _v1_line("F1", "MAJOR", False, "first anchor of a reused id"),
            _v1_line("F1", "MAJOR", False, "second anchor of a reused id"),
        ],
    )
    out = _printed(_mids(pkg, report))
    assert out["ids"] == ["R1:F1"]
    assert out["unreadable"] == 1 and out["medium"] == 2


def test_medium_ids_an_id_used_by_a_skipped_row_is_not_printed_for_another(
    mkroot, tmp_path
):
    """The first row repeats a finding of an earlier report; its id is still used."""
    pkg = _mkpkg(mkroot(), _rid(1))
    _live(pkg, "anchor listed earlier", "anchor of the other finding")
    repeated = _v1_line("F1", "MAJOR", False, "anchor listed earlier", claim="c")
    other = _v1_line("F1", "MAJOR", False, "anchor of the other finding")
    first = _report(tmp_path / "a", [repeated])
    second = _report(tmp_path / "b", [repeated, other])
    out = _printed(_mids(pkg, first, second))
    assert out["ids"] == ["R1:F1"]
    assert out["unreadable"] == 1 and out["medium"] == 2


def test_medium_ids_a_report_without_a_block_given_twice_counts_once(mkroot, tmp_path):
    pkg = _mkpkg(mkroot(), _rid(1))
    two = _report(tmp_path / "two", fence=None, counts=(0, 0, 2, 0))
    out = _printed(_mids(pkg, two, two))
    assert out["unreadable"] == 2 and out["medium"] == 2 and out["ids"] == []


_TWO_STATED = "finding_counts: {blocking: 0, label_high: 0, medium: 2, note: 0}"


def test_medium_ids_a_saved_copy_of_the_given_report_counts_once(mkroot, tmp_path):
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    pkg = _link(root, 2, 1, "surgical", extra=[_TWO_STATED])
    review = _report(tmp_path / "two", fence=None, counts=(0, 0, 2, 0))
    _prior(pkg, review.read_text())
    out = _printed(_mids(pkg, review))
    assert out["unreadable"] == 2 and out["medium"] == 2 and out["ids"] == []


def test_medium_ids_identical_copies_use_the_first_stated_count_among_them(
    mkroot, tmp_path
):
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    pkg = _link(root, 2, 1, "surgical", extra=[_TWO_STATED])
    review = _report(tmp_path / "bare", fence=None)  # no contract beside it
    _prior(pkg, review.read_text())
    out = _printed(_mids(pkg, review))
    assert out["unreadable"] == 2 and out["medium"] == 2 and out["ids"] == []


def test_medium_ids_k_follows_reviews_then_the_package_then_ancestors_nearest_first(
    mkroot, tmp_path
):
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    older = _link(root, 2, 1, "surgical", state="archive", superseded_by=3)
    pkg = _link(root, 3, 2, "surgical")
    names = {
        "older": "older cycle anchor text",
        "own": "own package anchor text",
        "a": "first given report anchor",
        "b": "second given report anchor",
    }
    _live(pkg, *names.values())
    _prior(older, _block_text([_v1_line("O1", "MAJOR", False, names["older"])]))
    _prior(pkg, _block_text([_v1_line("P1", "MAJOR", False, names["own"])]))
    ra = _report(tmp_path / "a", [_v1_line("A1", "MAJOR", False, names["a"])])
    rb = _report(tmp_path / "b", [_v1_line("B1", "MAJOR", False, names["b"])])
    out = _printed(_mids(pkg, ra, rb))
    assert out["ids"] == ["R1:A1", "R2:B1", "R3:P1", "R4:O1"]
    assert out["medium"] == 4 and out["unreadable"] == 0


def test_medium_ids_a_regenerate_link_cuts_the_walk(mkroot, tmp_path):
    root = mkroot()
    start = _loop_start(root, 1, superseded_by=2)
    _prior(
        start,
        _block_text([_v1_line("A1", "MAJOR", False, "cut walk anchor of package a")]),
    )
    regen = _link(root, 2, 1, "regenerate", state="archive", superseded_by=3)
    _prior(
        regen,
        _block_text([_v1_line("C1", "MAJOR", False, "cut walk anchor of package c")]),
    )
    head = _link(root, 3, 2, "surgical")
    _prior(
        head,
        _block_text([_v1_line("D1", "MAJOR", False, "cut walk anchor of package d")]),
    )
    _live(
        head,
        "cut walk anchor of package a",
        "cut walk anchor of package c",
        "cut walk anchor of package d",
    )
    out = _printed(_mids(head, _report(tmp_path / "rr", [])))
    assert (
        out["ids"] == ["R2:D1"] and out["medium"] == 1
    )  # the regenerate link and beyond are not read
    # a regenerated package that is itself the package under review: its own file is not read
    solo = mkroot()
    _loop_start(solo, 8, superseded_by=9)
    top = _link(solo, 9, 8, "regenerate")
    _prior(
        top,
        _block_text(
            [_v1_line("X1", "MAJOR", False, "a stray file of a regenerated package")]
        ),
    )
    out = _printed(_mids(top, _report(tmp_path / "r2", [])))
    assert out["medium"] == 0 and out["unreadable"] == 0


def test_medium_ids_stop_package_own_findings_are_not_read_and_none_is_no_gap(
    mkroot, tmp_path
):
    root = mkroot()
    start = _loop_start(root, 1, superseded_by=2)  # the loop start: a stop package
    _prior(
        start, _block_text([_v1_line("S1", "MAJOR", False, "an older loop's anchor")])
    )
    pkg = _link(root, 2, 1, "surgical")
    _live(pkg, "an older loop's anchor", "this loop's anchor text")
    _prior(
        pkg, _block_text([_v1_line("P1", "MAJOR", False, "this loop's anchor text")])
    )
    out = _printed(_mids(pkg, _scoped_pass(tmp_path)))
    assert out["ids"] == ["R2:P1"] and out["unreadable"] == 0
    # a fresh package never had a prior-findings.md: that adds nothing to unreadable
    fresh = _mkpkg(mkroot(), _rid(5))
    clean = _report(tmp_path / "clean", [], "findings-v2", counts=(0, 0, 0, 0))
    assert _printed(_mids(fresh, clean)) == {
        "medium": 0,
        "ids": [],
        "stale": [],
        "unreadable": 0,
    }


def test_medium_ids_a_placed_package_without_prior_findings_is_unreadable_never_zero(
    mkroot, tmp_path
):
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    older = _link(root, 2, 1, "surgical", state="archive", superseded_by=3)
    pkg = _link(root, 3, 2, "surgical")
    _prior(
        pkg, _block_text([_v1_line("P1", "MAJOR", False, "own anchor present here")])
    )
    _live(pkg, "own anchor present here")
    assert not (older / "artifacts/prior-findings.md").exists()
    out = _printed(_mids(pkg, _scoped_pass(tmp_path)))
    assert out["unreadable"] == 1 and out["ids"] == ["R2:P1"] and out["medium"] == 2
    # the package itself, placed and without the file, is unreadable too
    lone_root = mkroot()
    _loop_start(lone_root, 1, superseded_by=2)
    lone = _link(lone_root, 2, 1, "surgical")
    out = _printed(_mids(lone, _scoped_pass(tmp_path, "rr2")))
    assert out["unreadable"] == 1 and out["medium"] == 1 and out["ids"] == []


def test_medium_ids_a_gap_between_the_stated_count_and_the_rows_is_unreadable(
    mkroot, tmp_path
):
    pkg = _mkpkg(mkroot(), _rid(1))
    anchors = ["gap fixture anchor one", "gap fixture anchor two"]
    _live(pkg, *anchors)
    lines = [_v1_line(f"F{i}", "MAJOR", False, a) for i, a in enumerate(anchors, 1)]
    report = _report(tmp_path / "r", lines, counts=(0, 0, 3, 0))  # states 3, parses 2
    out = _printed(_mids(pkg, report))
    assert (
        out["ids"] == ["R1:F1", "R1:F2"]
        and out["unreadable"] == 1
        and out["medium"] == 3
    )
    # a report that states no count (a re-review) is not a gap
    again = _report(tmp_path / "again", lines)
    out = _printed(_mids(pkg, again))
    assert out["unreadable"] == 0 and out["medium"] == 2


# ---- issue 1937: what cannot be read is counted once -------------------------------


def _gap_rows(pkg, n):
    anchors = [f"count fixture anchor number {i}" for i in range(1, n + 1)]
    _live(pkg, *anchors)
    return [_v1_line(f"F{i}", "MAJOR", False, a) for i, a in enumerate(anchors, 1)]


def _block_form_contract(directory, *count_lines):
    (directory / "return-contract.yaml").write_text(
        'contract_version: "1.9.0"\nstatus: success\nfinding_counts:\n'
        + "".join(f"  {x}\n" for x in count_lines)
        + "tier_reached: 2\n  medium: 7\n"  # after the mapping ended: never read
    )


def test_medium_ids_a_malformed_row_inside_the_stated_count_counts_once(
    mkroot, tmp_path
):
    pkg = _mkpkg(mkroot(), _rid(1))
    lines = [*_gap_rows(pkg, 8), "this line is not JSON"]
    report = _report(tmp_path / "r", lines, counts=(0, 0, 9, 0))
    out = _printed(_mids(pkg, report))
    assert len(out["ids"]) == 8 and out["unreadable"] == 1 and out["medium"] == 9


def test_medium_ids_a_malformed_row_beyond_the_stated_count_is_not_a_medium_finding(
    mkroot, tmp_path
):
    pkg = _mkpkg(mkroot(), _rid(1))
    lines = [*_gap_rows(pkg, 2), "this line is not JSON"]
    report = _report(tmp_path / "r", lines, counts=(0, 0, 2, 1))
    out = _printed(_mids(pkg, report))
    assert out["ids"] == ["R1:F1", "R1:F2"]
    assert out["unreadable"] == 0 and out["medium"] == 2


def test_medium_ids_reads_a_stated_count_written_in_block_form(mkroot, tmp_path):
    pkg = _mkpkg(mkroot(), _rid(1))
    report = _report(tmp_path / "r", _gap_rows(pkg, 2))
    _block_form_contract(
        tmp_path / "r", "blocking: 0", "label_high: 0", "medium: 3", "note: 0"
    )
    out = _printed(_mids(pkg, report))
    assert out["ids"] == ["R1:F1", "R1:F2"]
    assert out["unreadable"] == 1 and out["medium"] == 3


def test_medium_ids_without_a_stated_count_a_malformed_row_counts_as_one(
    mkroot, tmp_path
):
    pkg = _mkpkg(mkroot(), _rid(1))
    lines = [*_gap_rows(pkg, 2), "this line is not JSON"]
    out = _printed(_mids(pkg, _report(tmp_path / "r", lines)))
    assert out["ids"] == ["R1:F1", "R1:F2"]
    assert out["unreadable"] == 1 and out["medium"] == 3


def test_medium_ids_a_block_form_contract_without_medium_states_no_count(
    mkroot, tmp_path
):
    pkg = _mkpkg(mkroot(), _rid(1))
    lines = [*_gap_rows(pkg, 2), "this line is not JSON"]
    bare = _printed(_mids(pkg, _report(tmp_path / "bare", lines)))
    report = _report(tmp_path / "r", lines)
    _block_form_contract(tmp_path / "r", "blocking: 0", "note: 0")
    assert _printed(_mids(pkg, report)) == bare


# ---- issue 1937: mark records how many Medium findings could not be read -----------

_UNREAD_ITEM = (
    "Medium findings could not be read and were not repaired; "
    "their count is the value of medium_unreadable"
)
_UNREAD_LINE = f"  - {json.dumps(_UNREAD_ITEM)}\n"


def _mark_cli(pkg, *args):
    return _run("mark", "--package", str(pkg), *args)


def _contract_text(pkg):
    return (pkg / "return-contract.yaml").read_text()


def _unread_lines(pkg):
    return [
        x
        for x in _contract_text(pkg).splitlines()
        if x.startswith("medium_unreadable:")
    ]


def test_mark_medium_unreadable_writes_the_count_and_the_item_once(repo):
    pkg = make_pkg(repo)
    out = _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", "3"))
    assert out["keys"] == ["reviewed_plan_sha256", "medium_unreadable"]
    assert _unread_lines(pkg) == ["medium_unreadable: 3"]
    assert _contract_text(pkg).count(_UNREAD_LINE) == 1
    _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", "1"))
    text = _contract_text(pkg)
    assert _unread_lines(pkg) == ["medium_unreadable: 1"]
    assert text.count(_UNREAD_ITEM) == 1 and top_keys(text).count("unresolved") == 1


def test_mark_records_what_the_final_review_after_a_medium_pass_could_not_read(
    repo, tmp_path
):
    pkg = make_pkg(repo)
    before = _report(tmp_path / "before", _gap_rows(pkg, 1), counts=(0, 0, 1, 0))
    assert _printed(_mids(pkg, before))["unreadable"] == 0
    new = rm.reserve(repo, OLD, now=STAMP)
    _, copy = repaired_copy(repo, new=new)
    rm.archive(repo, pkg, new)
    # the count given to place is the combined count of several reports
    combined = '{"blocking": 0, "label_high": 0, "medium": 3, "note": 0}'
    rm.place(repo, OLD, new, str(copy), combined, str(before), "medium")
    leaf = repo / ".dev/tasks/to-do" / new
    final = _report(tmp_path / "final", ["this line is not JSON"])
    out = _printed(
        _run("medium-ids", "--package", str(leaf), "--reviews-only", "--review", final)
    )
    assert out == {"medium": 1, "ids": [], "stale": [], "unreadable": 1}
    # without the flag the saved report is read too, with the combined count
    assert _printed(_mids(leaf, final))["unreadable"] == 3
    total = 0 + out["unreadable"]  # before the pass plus after it
    _printed(_mark_cli(leaf, "--review-digest", "--medium-unreadable", str(total)))
    assert _unread_lines(leaf) == ["medium_unreadable: 1"]
    assert _contract_text(leaf).count(_UNREAD_LINE) == 1


def test_mark_records_the_count_when_no_medium_finding_is_readable(repo, tmp_path):
    older = '  - "first older item"\n  - second older item\n'
    pkg = make_pkg(repo, BASE_CONTRACT + "unresolved:\n" + older)
    report = _report(tmp_path / "r", fence=None, counts=(0, 0, 2, 0))
    out = _printed(_mids(pkg, report))
    assert out["ids"] == [] and out["unreadable"] == 2 and out["medium"] == 2
    _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", "2"))
    assert _unread_lines(pkg) == ["medium_unreadable: 2"]
    assert "unresolved:\n" + older + _UNREAD_LINE in _contract_text(pkg)


@pytest.mark.parametrize("shape", ["no-block", "open-fence", "bad-line"])
def test_mark_records_the_unreadable_count_of_each_report_shape(repo, tmp_path, shape):
    pkg = make_pkg(repo)
    if shape == "no-block":
        report = _report(tmp_path / "r", fence=None)
    elif shape == "bad-line":
        report = _report(tmp_path / "r", ["this line is not JSON"])
    else:  # the findings fence is never closed
        report = _report(tmp_path / "r", [])
        row = _v1_line("F1", "MAJOR", False, "an anchor")
        report.write_text(f"# Review\n\n## Findings block\n\n```findings-v1\n{row}\n")
    n = _printed(_mids(pkg, report))["unreadable"]
    assert n >= 1
    _printed(_mark_cli(pkg, "--review-digest", "--medium-unreadable", str(n)))
    assert _unread_lines(pkg) == [f"medium_unreadable: {n}"]
    assert _contract_text(pkg).count(_UNREAD_LINE) == 1


@pytest.mark.parametrize(
    "tail", ["", "unresolved: []\n", 'unresolved:\n  - "an older item"\n']
)
def test_mark_medium_unreadable_adds_the_item_to_each_unresolved_shape(repo, tail):
    pkg = make_pkg(repo, BASE_CONTRACT + tail)
    rm.mark(pkg, medium_unreadable=1)
    text = _contract_text(pkg)
    assert top_keys(text).count("unresolved") == 1
    assert text.count(_UNREAD_LINE) == 1
    assert ('  - "an older item"\n' in text) == ("older" in tail)


def test_mark_medium_unreadable_alone_and_with_every_other_key(repo):
    pkg = make_pkg(repo)
    out = _printed(_mark_cli(pkg, "--medium-unreadable", "2"))
    assert out["keys"] == ["medium_unreadable"]
    assert "reviewed_plan_sha256" not in _contract_text(pkg)
    _printed(
        _mark_cli(
            pkg,
            "--review-fail",
            "--open-blockers",
            "F1",
            "--fix-cycles",
            "3",
            "--review-digest",
            "--medium-unreadable",
            "1",
        )
    )
    text = _contract_text(pkg)
    for key in (
        "review_verdict",
        "open_blockers",
        "fix_cycles",
        "reviewed_plan_sha256",  # top_keys does not read a key with digits
        "medium_unreadable",
        "unresolved",
    ):
        assert len(rm._key_idx(text.split("\n"), key)) == 1, key
    assert _unread_lines(pkg) == ["medium_unreadable: 1"]
    assert text.count(_UNREAD_ITEM) == 1


def test_mark_medium_unreadable_zero_adds_no_item_and_bad_values_are_refused(repo):
    pkg = make_pkg(repo)
    _printed(_mark_cli(pkg, "--medium-unreadable", "0"))
    text = _contract_text(pkg)
    assert _unread_lines(pkg) == ["medium_unreadable: 0"] and "unresolved" not in text
    for bad in ("-1", "many"):
        p = _mark_cli(pkg, "--review-digest", f"--medium-unreadable={bad}")
        assert p.returncode == 2 and p.stdout == ""
        assert _contract_text(pkg) == text
    rm.mark(pkg, medium_unreadable=2)
    rm.mark(pkg, medium_unreadable=0)  # 0 removes no item
    assert _unread_lines(pkg) == ["medium_unreadable: 0"]
    assert _contract_text(pkg).count(_UNREAD_LINE) == 1


def test_mark_medium_unreadable_without_a_contract_creates_the_minimal_one(repo):
    pkg = make_pkg(repo, contract=None)
    _printed(_mark_cli(pkg, "--medium-unreadable", "2", "--review-digest"))
    text = _contract_text(pkg)
    assert text.startswith(f'contract_version: "1.1"\nstatus: partial\nslug: {OLD}\n')
    assert _unread_lines(pkg) == ["medium_unreadable: 2"]
    assert text.count(_UNREAD_LINE) == 1 and "reviewed_plan_sha256: " in text
    keys = top_keys(text)
    assert len(keys) == len(set(keys))


def test_mark_without_the_option_leaves_medium_unreadable_alone(repo):
    pkg = make_pkg(repo)
    rm.mark(pkg, fix_cycles=1)
    assert "medium_unreadable" not in _contract_text(pkg)
    # a pin: the existing line is seeded as text, not written through the new option
    seeded = _contract_text(pkg) + "medium_unreadable: 2\nunresolved:\n" + _UNREAD_LINE
    (pkg / "return-contract.yaml").write_text(seeded)
    rm.mark(pkg, fix_cycles=2)
    assert _unread_lines(pkg) == ["medium_unreadable: 2"]
    assert _contract_text(pkg).count(_UNREAD_LINE) == 1


def test_place_writes_a_new_contract_without_medium_unreadable(repo, tmp_path):
    leaf, _ = _place_medium(
        repo, tmp_path, BASE_CONTRACT + "medium_unreadable: 2\n", route="medium"
    )
    assert "medium_unreadable" not in _contract_text(leaf)


# ---- issue 1937: the report of a full-panel review carries its findings block ------

_REFLECT_DIR = _SKILL_DIR.parent / "sc-reflect-protocol"


def _findings_block_section():
    text = (_REFLECT_DIR / "refs/report-template.md").read_text(encoding="utf-8")
    return text.split("\n## Findings block section", 1)[1]


def test_report_template_requires_the_findings_block_of_a_full_panel_report():
    section = _findings_block_section()
    assert "\n## " not in section  # the last section of the template
    flat = _squash(section)
    for want in (
        "`shadow` or `panel` engine",
        "`panel_fallback_reason`",
        "It is the last section of the report",
        "the exact heading line `## Findings block`",
        "exactly one fence labelled `findings-v2`",
        "a blocking finding has `blocking` true",
        "a Medium finding has severity `MAJOR` and `blocking` false",
        "a Note has severity `MINOR` and `blocking` false",
    ):
        assert want in flat, want


def test_medium_ids_reads_the_example_block_of_the_report_template(mkroot, tmp_path):
    body = _findings_block_section().split("```findings-v2\n", 1)[1].split("```", 1)[0]
    rows = [json.loads(x) for x in body.splitlines()]
    assert [(r["severity"], r["blocking"]) for r in rows] == [
        ("MAJOR", True),
        ("MAJOR", False),
        ("MINOR", False),
    ]
    report = tmp_path / "panel" / "REPORT.md"
    report.parent.mkdir()
    report.write_text(
        "# Reflect review (Tier 2, panel)\n\nVerdict: FAIL\n\n## Findings\n\n"
        "1. **Blocking (Decision):** prose of a finding.\n\n"
        f"## Findings block\n\n```findings-v2\n{body}```\n"
    )
    out = _printed(_mids(_mkpkg(mkroot(), _rid(1)), report))
    assert out["ids"] == [f"R1:{rows[1]['id']}"]
    assert out["unreadable"] == 0 and out["medium"] == 1


def test_reflect_step_5_1_writes_the_findings_block_into_the_draft():
    skill = (_REFLECT_DIR / "SKILL.md").read_text(encoding="utf-8")
    (para,) = [x for x in skill.split("\n") if x.startswith("**Step 5.1 ")]
    assert "`## Findings block` section of `refs/report-template.md`" in para
    assert "as the last section of the draft" in para
    assert "src/superclaude" not in para


def test_medium_ids_findings_v2_first_review_without_anchors(mkroot, tmp_path):
    """Shape of the recorded panel report (findings-v2: citations, no anchor)."""
    quotes = {
        "M-3": "Depends on: Task 9, Task 3, Task 5",
        "M-4": "for the exact stripped text",
        "M-5": "Run after every edit group",
        "M-6": "Edit `docs/designs/sc-closeout.md`",
    }
    lines = [
        _v2_line(
            "M-1",
            "MAJOR",
            True,
            "itself ends with its backticks",
            category="unpassable-check",
        ),
        _v2_line(
            "M-2",
            "MAJOR",
            True,
            "add the option row `--handback-clear`",
            category="contradiction",
        ),
        _v2_line("M-3", "MAJOR", False, quotes["M-3"]),
        _v2_line("M-4", "MAJOR", False, quotes["M-4"], category="unpassable-check"),
        _v2_line("M-5", "MAJOR", False, quotes["M-5"], category="missing-requirement"),
        _v2_line("M-6", "MAJOR", False, quotes["M-6"], category="contradiction"),
        _v2_line(
            "N-1",
            "MINOR",
            False,
            "which carries the requirement",
            category="contradiction",
        ),
    ]
    report = _report(tmp_path / "first", lines, "findings-v2", counts=(2, 0, 4, 1))
    pkg = _mkpkg(mkroot(), _rid(1))
    _live(pkg, *(q for k, q in quotes.items() if k != "M-4"))  # M-4's quote is gone
    out = _printed(_mids(pkg, report))
    assert out["ids"] == ["R1:M-3", "R1:M-4", "R1:M-5", "R1:M-6"]
    assert out["medium"] == 4 and out["unreadable"] == 0 and out["stale"] == ["R1:M-4"]


def test_medium_ids_findings_v2_keys_on_the_citation_when_it_has_no_quote(
    mkroot, tmp_path
):
    line = json.loads(_v2_line("M-1", "MAJOR", False, "x", path="src/a.py", line=7))
    del line["citations"][0]["quote"]
    twin = dict(line, id="M-2")
    report = _report(
        tmp_path / "r", [json.dumps(line), json.dumps(twin)], "findings-v2"
    )
    pkg = _mkpkg(mkroot(), _rid(1))
    out = _printed(_mids(pkg, report))
    # the same path:line_start and category collapse; no quote means nothing to look up
    assert out["medium"] == 1 and len(out["ids"]) == 1 and out["unreadable"] == 0
    assert out["stale"] == []


def test_medium_ids_findings_v2_keys_on_the_plan_citation_not_a_spec_one(
    mkroot, tmp_path
):
    """Recorded F4 and F10 of the 071027 report: the first citation is a spec quote."""
    spec_cite = {
        "role": "spec",
        "path": "refs/remediation.md",
        "line_start": 83,
        "line_end": 83,
        "quote": "a spec quote that is not in the plan",
    }
    plan_cite = dict(
        spec_cite, role="plan", path="plan.md", quote="a plan quote that is in the plan"
    )
    line = json.loads(_v2_line("M-1", "MAJOR", False, "x"))
    line["citations"] = [spec_cite, plan_cite]
    # a finding whose plan citation is absent from the live plan is still stale
    gone = json.loads(_v2_line("M-2", "MAJOR", False, "x", category="contradiction"))
    gone["citations"] = [
        spec_cite,
        dict(plan_cite, quote="a plan quote that was rewritten"),
    ]
    report = _report(
        tmp_path / "r", [json.dumps(line), json.dumps(gone)], "findings-v2"
    )
    pkg = _mkpkg(mkroot(), _rid(1))
    _live(pkg, "a plan quote that is in the plan")
    out = _printed(_mids(pkg, report))
    assert out["ids"] == ["R1:M-1", "R1:M-2"] and out["medium"] == 2
    assert out["stale"] == ["R1:M-2"]


def test_medium_ids_a_clean_findings_v2_first_review_gives_zero(mkroot, tmp_path):
    clean = _report(tmp_path / "clean", [], "findings-v2", counts=(0, 0, 0, 0))
    out = _printed(_mids(_mkpkg(mkroot(), _rid(1)), clean))
    assert out == {"medium": 0, "ids": [], "stale": [], "unreadable": 0}
    route = _route_cli(_mkpkg(mkroot(), _rid(1)), 0, medium=out["medium"])
    assert _printed(route)["route"] == "none"  # REQ-1319007: a clean plan routes none


def test_medium_ids_a_tier_1_report_without_a_block_reads_its_count_from_the_contract(
    mkroot, tmp_path
):
    pkg = _mkpkg(mkroot(), _rid(1))
    zero = _report(tmp_path / "zero", fence=None, counts=(0, 0, 0, 1))
    assert _printed(_mids(pkg, zero)) == {
        "medium": 0,
        "ids": [],
        "stale": [],
        "unreadable": 0,
    }
    two = _report(tmp_path / "two", fence=None, counts=(1, 0, 2, 0))
    assert _printed(_mids(pkg, two)) == {
        "medium": 2,
        "ids": [],
        "stale": [],
        "unreadable": 2,
    }
    # no block and no contract beside the report: the ids cannot be read, never zero
    alone = _report(tmp_path / "alone", fence=None)
    out = _printed(_mids(pkg, alone))
    assert out["unreadable"] >= 1 and out["medium"] >= 1


def test_medium_ids_writes_nothing_and_refuses_an_invalid_package(croot, tmp_path):
    _loop_start(croot, 1, superseded_by=2)
    pkg = _link(croot, 2, 1, "surgical")
    _prior(pkg, _block_text(_first_review_lines()))
    _live(pkg, *_ANCHORS)
    report = _scoped_pass(tmp_path)
    before = _snapshot(croot)
    assert _printed(_mids(pkg, report))["medium"] == 5
    archived = croot / ".dev/tasks/archive" / _rid(1)
    _refused(_mids(archived, report), "E-REMEDIATE-SOURCE")
    _refused(
        _mids(croot / ".dev/tasks/to-do" / "not-an-id", report), "E-REMEDIATE-SOURCE"
    )
    assert _snapshot(croot) == before
    p = _run("medium-ids", "--package", str(pkg))  # --review is required
    assert p.returncode == 2 and "--review" in p.stderr


def test_remediation_ref_coordinator_supplies_diff():
    ref = (_SKILL_DIR / "refs/remediation.md").read_text(encoding="utf-8")
    sec = ref.split("## 4. The re-review brief", 1)[1].split("## 5.", 1)[0]
    assert "The coordinator runs `diff -w <baseline> <candidate>` itself" in sec
    assert 'stands in for the prompt\'s "Run diff -w" step' in sec
    assert "runs no commands" in sec
    assert "It runs `diff -w" not in sec


def _ref():
    return (_SKILL_DIR / "refs/remediation.md").read_text(encoding="utf-8")


def _skill():
    return (_SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")


def _squash(text):
    return " ".join(text.split())


def _between(text, start, end):
    return _squash(text.split(start, 1)[1].split(end, 1)[0])


_REPO = Path(__file__).resolve().parents[2]
import inspect  # noqa: E402


def test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count():
    ref = _ref()
    assert (
        "REM route --blocking <B> --label-high <H> --medium <M> --package <dir> "
        "--fix-cycles <n> [--owner-order] [--forced none|surgical|regenerate]"
    ) in ref
    assert (
        "[--forced none|surgical|regenerate] [--review <REPORT.md>]\nREM medium-ids"
    ) in ref
    assert (
        "REM medium-ids --package <dir> --review <REPORT.md> [--review <REPORT.md> ...]"
    ) in ref
    assert (
        "Every `route` call passes `--package <dir>` (the package under review; "
        "`route` reads its `remediation_route` and `medium_pass` and counts its "
        "chain) and `--fix-cycles <n>`"
    ) in _squash(ref)
    # the removed counter flags and the removed cap are gone from the whole ref
    for old in ("--regenerated-already", "--regenerations <n>", "REGEN_CAP"):
        assert old not in ref


def test_remediation_ref_states_the_clamp_over_a_forced_route():
    ref = _squash(_ref())
    assert (
        "More than six blocking findings override a forced route unless the run's "
        "order is an explicit owner order passed with `--owner-order`; the printed "
        "`forced` is false when that rule decided."
    ) in ref
    assert (
        "That rule applies only at a first review (R5); at a later review a forced "
        "`surgical` or `none` is printed as forced (R6)."
    ) in ref
    assert (
        "The script cannot verify an order: pass `--owner-order` only when the run's "
        "brief quotes the owner's order."
    ) in ref


def test_remediation_ref_rows_match_route():
    ref_sec = _ref().split("## 1. The routing rule", 1)[1].split("## 2.", 1)[0]
    in_ref = set(re.findall(r"^\| (R\d+) \|", ref_sec, re.M))
    in_code = set(re.findall(r"#\s*(R\d+)\b", inspect.getsource(rm.route)))
    assert in_ref == in_code == {f"R{n}" for n in range(0, 10)}
    assert len(re.findall(r"^\| R\d+ \|", ref_sec, re.M)) == 10  # each id once


def test_remediation_ref_states_the_routing_rule_after_issue_1319():
    ref = _ref()
    sec1 = _between(ref, "## 1. The routing rule", "## 2.")
    assert (
        "A regenerate happens only on a first review: a package whose contract has "
        "`remediation_route` is never regenerated, and a forced `regenerate` at a "
        "later review is dropped, even under an owner order."
    ) in sec1
    intro = _squash(ref.split("\n", 3)[2])
    assert intro == (
        "How workflow repairs a reviewed plan. Blocking findings are repaired first; "
        "once no blocking finding is open, Medium findings get one Medium-only pass; "
        "Note findings are never repaired; a plan is never edited in place."
    )
    # the old statements the new rule makes false
    assert "no fix pass touches text for a Medium or Note finding" not in ref
    assert "whatever `H` and `M` are" not in ref
    assert (
        "At most 3 fix cycles (4 reviews in all, counting the first review); a "
        "regeneration counts as one cycle. The Medium pass and its final review sit "
        "outside this cap."
    ) in _squash(ref)


def test_remediation_ref_medium_route_and_briefs():
    ref = _ref()
    sec2a = _between(ref, "## 2a. The Medium route", "## 3.")
    assert (
        "the blocker process has finished and the last review showed no blocking "
        "finding"
    ) in sec2a
    assert "once per package history" in sec2a
    assert "outside the cap of 3 fix cycles" in sec2a
    assert "`REM medium-ids" in sec2a and "`place --route medium`" in sec2a
    assert "`release`" in sec2a and "declined <id>" in sec2a
    sec3 = _between(ref, "## 3. The reviser brief", "## 4.")
    assert "`pass_kind: blocking`" in sec3 and "`pass_kind: medium`" in sec3
    assert (
        "Medium pass. Repair only the Medium findings {{IDS}} in the candidate "
        "{{CANDIDATE}}; no blocking finding is open. Prefer deleting or narrowing "
        "text when the requirements are still met. Add no rule, mechanism or section "
        "that a listed finding does not call for, and cite the finding id on every "
        "addition. Report the bytes added and deleted per finding id. End your "
        "output with the fixmap-v1 block, one line per listed id, applied or "
        "rejected with one sentence of reason (a rejected reason starts with "
        "declined <id>). Leave Note findings and every unlisted finding alone. "
        "Return the candidate once and do not award yourself a PASS."
    ) in sec3
    assert (
        "The anchor text of {{STALE}} is no longer in the copy: answer each of them "
        "rejected with a reason that starts declined <id>: anchor text no longer in "
        "the copy."
    ) in sec3
    assert "one line per id in the brief" in sec3
    assert "the `fixmap-v1` ids equal the brief's ids" in sec3
    assert "the REVISE prompt" in sec3  # the blocking brief still uses it


def _skill_roots():
    """The skill folder and its plugin twin: issue 1937 wording is checked in both."""
    return (_SKILL_DIR, _REPO / "plugins/superclaude/skills/sc-workflow-protocol")


def test_remediation_ref_says_what_the_same_finding_is_and_which_source_is_skipped():
    for root in _skill_roots():
        ref = (root / "refs/remediation.md").read_text(encoding="utf-8")
        sec1 = _between(ref, "## 1. The routing rule", "## 2. The surgical route")
        assert "the same key, the same category and the same claim" in sec1, root
        assert (
            "The key is the row's `anchor` when it has one, else the quote of its "
            "first plan citation"
        ) in sec1, root
        assert (
            "A source with the same bytes as an earlier source is skipped and keeps "
            "its number"
        ) in sec1, root
        assert "carries its own findings block" in sec1, root
        assert "is counted by its stated count" in sec1, root


def test_remediation_ref_records_the_unreadable_count_through_mark():
    for root in _skill_roots():
        ref = (root / "refs/remediation.md").read_text(encoding="utf-8")
        sec2a = _between(ref, "## 2a. The Medium route", "## 3.")
        assert "per unreadable id" not in sec2a, root
        assert "recorded by the final `mark` call" in sec2a, root
        (bullet,) = [
            x
            for x in ref.split("\n")
            if x.startswith("- **An incomplete final review**")
        ]
        assert (
            "`REM mark --package <placed package dir> --medium-unreadable <n>`, "
            "without `--review-digest`"
        ) in bullet, root
        sec6 = _between(ref, "## 6. Cap, verdict and `mark`", "## 7.")
        assert "`medium_unreadable: <n>`" in sec6, root
        # the clean re-review, route none and escalate forms of the final call
        assert sec6.count("--review-digest --medium-unreadable <n>`") == 3, root
        assert "--reviews-only --review <report>" in sec6, root
        assert "`medium_pass: used`, no `reviewed_plan_sha256`" in sec6, root
        assert "names the reports given to the `medium-ids` call" in sec6, root


def test_skill_names_the_unreadable_count_in_wave_4r_and_wave_5():
    for root in _skill_roots():
        skill = (root / "SKILL.md").read_text(encoding="utf-8")
        wave4r = _between(skill, "## Wave 4R — Remediate", "## Wave 5 — Contract")
        assert "`--medium-unreadable <n>`" in wave4r, root
        wave5 = _between(skill, "## Wave 5 — Contract", "## Will / Will Not")
        assert "`medium_unreadable`" in wave5, root
        assert "the line that names its reports" in wave5, root


def test_remediation_ref_final_review_retry_then_partial():
    ref = _ref()
    sec = _between(ref, "## 4. The re-review brief", "## 5.")
    assert "review: final, outside the 4-review cap" in sec
    assert "context only; do not mark them resolved or open" in sec
    assert "takes N from the chain cycle count plus 1" in sec
    assert "retry once with identical inputs" in sec
    assert "stops the run `partial`" in sec
    assert "one `unresolved` line" in sec
    assert "the `medium_pass` marker kept" in sec
    assert "never mark FAIL with invented blocker ids" in sec
    assert "never start a second Medium repair" in sec


def test_skill_wave_4r_names_regeneration_only_after_the_first_review_and_the_medium_route():
    skill = _squash(_skill())
    assert (
        "at a first review, more than six blocking findings override a forced route "
        "unless"
    ) in skill
    assert "(no contract field stores the forced flag)" in skill
    assert "a forced `regenerate` after the first review is dropped" in skill
    assert "(only on the first review)" in skill
    assert (
        "Blocking findings are repaired first, at most 3 fix cycles (a regeneration "
        "counts as one), and the loop stops earlier when the same blocker returns "
        "twice; then one Medium pass and one final review, outside that cap"
    ) in skill
    assert (
        "Every `route` call passes `--package <dir>` and `--fix-cycles <n>`; when no "
        "blocker is open the Medium count comes from `remediate.py medium-ids`"
    ) in skill
    assert (
        "The route call for the re-review of a placed surgical package that carries no "
        "`reviewed_plan_sha256` also passes `--review <its REPORT.md>`: `route` checks "
        "the re-reviewer's `repeat_of` links and, in the narrow state (a surgical "
        "package and a surgical parent, no digest, below the cap, blockers open), "
        "answers `escalate` when the same blocker is open or regressed in two "
        "re-reviews in a row."
    ) in skill
    assert (
        "only for a package that `place` (surgical or medium) or `mark` (regenerate) "
        "wrote"
    ) in skill
    assert (
        "only for blocking findings, or for Medium findings in the one Medium pass, "
        "and only on a copy"
    ) in skill
    assert (
        "repair blocking findings, then Medium findings in one Medium pass, on a copy"
        in skill
    )
    assert (
        "change a plan for a Note finding, or for a Medium finding outside the one "
        "Medium pass"
    ) in skill
    wave5 = _between(_skill(), "## Wave 5 — Contract", "## Will / Will Not")
    assert "`medium_pass`" in wave5
    # Wave 0 has its own "once per run" (the codegraph check): only Wave 4R is pinned
    wave4r = _between(_skill(), "## Wave 4R — Remediate", "## Wave 5 — Contract")
    for old in ("once per run", "cap of 3", "the contract now stores that counter"):
        assert old not in wave4r
    assert "`--regenerations <n>`" not in skill
    # the rule that findings never change the workflow `status` is untouched
    assert "findings never change the workflow `status`" in skill


def test_return_contract_documents_the_route_values_and_the_marker():
    rc = _squash((_SKILL_DIR / "refs/return-contract.md").read_text(encoding="utf-8"))
    assert "remediation_route: surgical | regenerate | medium" in rc
    assert "medium_pass: used" in rc
    assert (
        "fix cycles run (0 to 3); a regeneration counts as one, the Medium pass none"
        in rc
    )
    assert "audit only; `route` does not read it" in rc
    assert "`medium_pass`" in rc.split("Handoff relocation rule", 1)[1]
    for root in _skill_roots():
        contract = _squash((root / "refs/return-contract.md").read_text("utf-8"))
        ref = _squash((root / "refs/remediation.md").read_text("utf-8"))
        assert "medium_unreadable: <n> # written by `mark --medium-unreadable <n>`" in (
            contract
        ), root
        for text in (contract, ref):
            assert "The eleven remediation fields are additive" in text, root
            assert "ten remediation" not in text, root
            assert "nine remediation" not in text, root


def test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop():
    """Issue 1350: 3 fix cycles (4 reviews) and a stop when the same blocker returns twice."""
    ref = _ref()
    for old in ("2 fix cycles", "2nd fix cycle", "N of 3", "3-review cap"):
        assert old not in ref, old
    squashed = _squash(ref)
    assert "keep the stop in place if it runs into the same block or twice" in squashed
    # issue 1414: the script applies the stop, no longer the run
    assert "applied by the run and not by `route`" not in squashed
    assert (
        "`route --review` checks the links and answers `escalate` (row R0), so the "
        "script applies this stop"
    ) in squashed
    assert "never put to the owner first" in squashed
    assert "`review: N of 4`" in ref


def test_remediation_ref_holds_the_stop_definition_once():
    """Issue 1147: a worker with no user stops by this one definition."""
    ref = _ref()
    assert ref.count("**Stop definition for a worker with no user.**") == 1
    sec = ref.split("**Stop definition for a worker with no user.**", 1)[1]
    sec = sec.split("\n", 1)[0]
    assert (
        "When the plan gate (`REM gate --root .`) refuses, or `route` prints "
        "`escalate` (blocking findings still open after 3 fix cycles, or the same "
        "blocker returned twice)"
    ) in sec
    assert "regeneration cap" not in sec
    assert "does not push and does not run `/sc:pr-submit`" in sec
    assert "outcome `partial`" in sec and "exactly three lines" in sec
    assert (
        "`DECISION NEEDED:` line that names the open blocker ids and the head sha"
        in sec
    )
    assert "A session that has a user keeps the report-to-the-user wording" in sec
    # the two "report to the user" sentences point at it
    assert ref.count("a worker with no user applies the stop definition") == 2


# --- pull request 1214, finding 1: the counter is written before the next routing -----


def test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed():
    """Without a link call right after each regeneration, route reads a first review again."""
    ref = _ref()
    sec = _between(ref, "## 5. The regenerate route", "## 6.")
    assert (
        "Link the new package at once, before its review is routed: right after the "
        "new package passes the Wave 3 gate and the old package is archived"
    ) in sec
    assert (
        "so the new package carries `remediation_route: regenerate` when `route` "
        "reads it"
    ) in sec
    assert "so the counter is on the new package when `route` reads it" not in sec
    assert (
        "Wave 4 reviews the new package; its contract now carries "
        "`remediation_route: regenerate`, so `route` never regenerates it again and "
        "every later review is surgical, whatever the counts. When `route` prints "
        "`escalate` (blocking findings still open after 3 fix cycles, or the same "
        "blocker returned twice; the regeneration counts as one), stop, report the open blocker ids to the user "
        "(a worker with no user applies the stop definition of section 6) and mark "
        "the package FAIL (section 6). The old plan is never edited."
    ) in sec
    for old in ("cap of 3", "a regenerate runs once per run"):
        assert old not in sec
    sec6 = _between(ref, "## 6. Cap, verdict and `mark`", "## 7.")
    assert (
        "the link flags `--supersedes <old-id> --route regenerate --finding-counts "
        "'<json>'` are repeated in the final `mark` only when the final package is "
        "the regenerated package itself"
    ) in sec6
    assert "`route` does not read `regenerations`; it is kept for audit." in sec6
    assert "`place` also carries `medium_pass`" in sec6
    for old in (
        "repeats the link flags unchanged",
        "so the cap can be reached",
        "Call it once, with the final verdict",
    ):
        assert old not in sec6


def test_the_link_calls_of_a_regenerate_chain_write_the_audit_counter_and_route_surgical(
    repo,
):
    """A, then B1, B2 and B3 each linked right after their creation: the counter counts 3 and route never regenerates."""
    ids = [f"TASK-WF-authLogin-2026100{n}-000000" for n in range(4)]
    a = repo / ".dev/tasks/archive" / ids[0]
    a.mkdir(parents=True)
    (a / "return-contract.yaml").write_text(
        BASE_CONTRACT
    )  # no counter on the first package
    for n in (1, 2, 3):
        pkg = make_pkg(repo, contract=None, pid=ids[n])
        rm.mark(
            pkg, supersedes=ids[n - 1], route_name="regenerate", finding_counts=COUNTS
        )
        text = (pkg / "return-contract.yaml").read_text()
        assert f"regenerations: {n}" in text
    # the counter is audit only: after a regeneration, seven blockers are repaired surgically
    assert rm.route(7, 0, 0, first_review=False, fix_cycles=1)[0] == "surgical"
    # the final verdict call repeats the link flags only when the final package is the
    # regenerated package itself: same counter, one key
    rm.mark(
        pkg,
        review_fail=True,
        open_blockers="F1",
        supersedes=ids[2],
        route_name="regenerate",
        finding_counts=COUNTS,
        fix_cycles=0,
    )
    text = (pkg / "return-contract.yaml").read_text()
    assert "regenerations: 3" in text and text.count("\nregenerations:") == 1
    assert "review_verdict: FAIL" in text


# --- the wording of the public documents and the plugin twin of remediate.py ----------


def test_workflow_wording_states_the_medium_pass():
    style = (_REPO / "src/superclaude/output-styles/pragmatic.md").read_text(
        encoding="utf-8"
    )
    assert (
        "Everything else is recorded and never blocks, never starts a fix pass and "
        "never appears in a reviser brief, except that the `/sc:workflow` plan review "
        "repairs its Medium findings in one separate Medium pass after no blocking "
        "finding is open, and then runs one final review outside the cap of 2 fix "
        "cycles."
    ) in style
    assert (
        "it never fails a review and, outside the `/sc:workflow` plan review, never "
        "triggers a fix pass and never appears in a reviser brief; that plan review "
        "repairs Medium findings once, in a separate Medium pass after no blocking "
        "finding is open, and reports, without repairing, any Medium finding its "
        "single final review finds"
    ) in style
    command = _squash(
        (_REPO / "src/superclaude/commands/workflow.md").read_text(encoding="utf-8")
    )
    assert (
        "After that review, Wave 4R routes the findings (`none`, `surgical`, "
        "`medium`, `regenerate` or `escalate`): blocking findings are repaired first, "
        "for at most 3 fix cycles, and a plan is regenerated only after its first "
        "review; once no blocking finding is open, Medium findings get one "
        "Medium-only pass and one final review, and Note findings are never repaired."
    ) in command
    assert (
        "except that rows R2 and R4" in command
    )  # the forced flag is printed false there
    assert (
        "edit a plan for a Note finding, or for a Medium finding outside the one "
        "Medium pass; edit a plan outside the surgical and Medium routes or beyond 3 "
        "fix cycles; regenerate after a plan's first review."
    ) in command
    guide = _squash((_REPO / "docs/user-guide/commands.md").read_text(encoding="utf-8"))
    assert "a plan is regenerated only after its first review" in guide
    assert "one Medium-only pass and one final review" in guide
    for doc in (command, guide):
        assert "counted and never repaired" not in doc
        assert "more than once per run" not in doc


def test_remediate_script_plugin_twin_is_byte_equal():
    twin = (
        _REPO / "plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"
    )
    assert twin.is_file() and twin.read_bytes() == _SCRIPT.read_bytes()


# ---------------------------------------------------------------- issue 1414: links
# Rules V3 to V9 of the current review (``_check_current_card``) and the link pattern.


def _card(lines, fence="findings-v1"):
    """A review report that ends in ``## Findings block`` and one fenced block."""
    block = "".join(f"{x}\n" for x in lines)
    return f"# Review\n\nVerdict: FAIL\n\n## Findings block\n\n```{fence}\n{block}```\n"


_FIRST_LINE = 8  # the report line of the first block line of ``_card``


def _fl(fid, blocking=True, **extra):
    """A findings-v1 finding line."""
    return json.dumps(
        {
            "id": fid,
            "severity": "MAJOR",
            "blocking": blocking,
            "category": "other",
            "anchor": f"anchor of {fid}",
            "refs": [],
            "claim": f"claim of {fid}",
            **extra,
        }
    )


def _pl(ident, status="open", **extra):
    """A prior line of a re-review."""
    return json.dumps({"prior": ident, "status": status, **extra})


_BEFORE = _card([_fl("F1"), _fl("F2", False)])  # the review before


def _check(review, before=_BEFORE, *, blocking=1, cycles=2):
    return rm._check_current_card(
        review,
        before,
        blocking=blocking,
        cycles=cycles,
        review_label="REVIEW.md",
        prior_label="PRIOR.md",
    )


def _refused_card(review, prefix, code="E-REMEDIATE-REPEAT", **kw):
    with pytest.raises(rm.RemediateError) as exc:
        _check(review, **kw)
    assert exc.value.code == code
    assert exc.value.msg.startswith(prefix), exc.value.msg


def test_repeat_id_pattern_matches_findings_py():
    from superclaude.cli.review import findings

    core = findings._ID.pattern.removeprefix("^").removesuffix("$")
    assert rm._LINK_RE.pattern == r"^([1-9][0-9]{0,2}):(" + core + r")\Z"
    assert rm._LINK_RE.match("2:F1") and not rm._LINK_RE.match("2:F1\n")


def test_repeat_whole_token_and_clean_fence_helpers():
    assert rm._whole_token("see F1, (F1) and F2", "F1")
    # an id character on either side (a dot and a hyphen are id characters) is no token
    assert not rm._whole_token("see F10 and xF1 and F1-b and F1.", "F1")
    assert rm._fence_problem(_card([_fl("F1")])) is None
    assert rm._fence_problem("no block at all\n") is None


def test_repeat_link_to_the_same_report_is_refused():
    # V3 runs before V4: a text without a block is refused as the review before
    same = "# Review\n\nno block\n"
    _refused_card(
        same,
        "the review under routing is the review before (PRIOR.md)",
        before=same,
    )


def test_repeat_review_needs_a_findings_v1_block():
    unclosed = f"## Findings block\n\n```findings-v1\n{_fl('F1')}\n"
    for text in (
        "# Review\n\nno block\n",
        _card([_fl("F1")], fence="findings-v2"),
        unclosed,
    ):
        _refused_card(
            text,
            "REVIEW.md has no findings-v1 block: a re-review must end with one",
        )


def test_repeat_review_unclosed_fence_after_a_closed_block_is_refused():
    closed = _card([_fl("F1")])
    opener = closed.count("\n") + 2  # one blank line, then the opening line
    for tail in (
        f"\n```findings-v1\n{_fl('F9')}\n",
        f"\n  ~~~findings-v1\n{_fl('F9')}\n  ~~~\n",
    ):
        _refused_card(
            closed + tail,
            f"REVIEW.md line {opener}: findings fence not closed or after the last block",
        )


def test_repeat_review_bad_json_line_is_refused():
    bad = _FIRST_LINE + 1
    for junk in ("not json", "[1, 2]", "42"):
        _refused_card(
            _card([_fl("F1"), junk]), f"REVIEW.md line {bad}: not a JSON object"
        )
    _refused_card(
        _card([_fl("F1"), _fl("F1", False)]), "REVIEW.md: duplicate finding id F1"
    )


def test_repeat_blank_line_inside_the_current_block_is_not_refused():
    finds, priors = _check(_card([_fl("F1"), "", _pl("F9"), "", _fl("F3", False)]))
    assert [o["id"] for _, o in finds] == ["F1", "F3"]
    assert [o["prior"] for _, o in priors] == ["F9"]


def test_repeat_blocking_count_must_match_the_card():
    review = _card([_fl("F1"), _fl("F3", False)])
    for wrong, expected in ((0, 1), (2, 1)):
        _refused_card(
            review,
            f"--blocking {wrong} differs from the {expected} blocking finding(s) in "
            f"REVIEW.md; expected {expected}",
            code="E-REMEDIATE-ARGS",
            blocking=wrong,
        )


def test_repeat_link_malformed_value_is_refused():
    for value in (
        "F4",
        17,
        "",
        "2:",
        "0:F4",
        "02:F4",
        "2:" + "A" * 17,
        ["2:F1"],
        "2:F1\n",
    ):
        _refused_card(
            _card([_fl("F3", repeat_of=value)]),
            'F3: repeat_of must be "<n>:<id>", got',
        )


def test_repeat_link_that_skips_a_review_is_refused():
    # F1 exists in review 1, but at two cycles a link names only cycle 2
    _refused_card(
        _card([_fl("F3", repeat_of="1:F1")]),
        "F3: repeat_of 1:F1 names review cycle 1; expected 2: a link names only the "
        "review immediately before",
    )


def test_repeat_link_on_a_non_blocking_finding_is_refused():
    _refused_card(
        _card([_fl("F4"), _fl("F3", False, repeat_of="2:F1")]),
        "F3: repeat_of on a non-blocking finding",
    )


def test_repeat_link_on_a_prior_line_is_refused():
    _refused_card(
        _card([_fl("F4"), _pl("F1", repeat_of="2:F1")]),
        "prior line F1: repeat_of is not allowed on a prior line",
    )


def test_repeat_link_duplicate_is_refused():
    _refused_card(
        _card([_fl("F3", repeat_of="2:F1"), _fl("F4", repeat_of="2:F1")]),
        "repeat_of 2:F1 is used by F3 and F4: one blocker, one line",
        blocking=2,
    )


def test_repeat_a_card_breaking_two_rules_shows_the_earlier_one():
    # V5 (bad JSON) before V6 (count), V6 before V7 (link grammar), V7 before V9 (duplicate)
    _refused_card(_card([_fl("F1"), "junk"]), "REVIEW.md line", blocking=5)
    _refused_card(
        _card([_fl("F3", repeat_of="x")]),
        "--blocking 3 differs",
        code="E-REMEDIATE-ARGS",
        blocking=3,
    )
    _refused_card(
        _card([_fl("F3", repeat_of="x"), _fl("F4", repeat_of="x")]),
        'F3: repeat_of must be "<n>:<id>"',
        blocking=2,
    )
    _refused_card(
        _card([_fl("F3", False, repeat_of="2:F1"), _fl("F4", repeat_of="2:F1")]),
        "F3: repeat_of on a non-blocking finding",
    )


def test_repeat_valid_card_passes_all_current_report_rules():
    finds, priors = _check(
        _card([_fl("F3", repeat_of="2:F1"), _fl("F4", False), _pl("F1"), _pl("F2")])
    )
    assert len(finds) == 2 and len(priors) == 2


# ----------------------------------------------------- issue 1414: counting (repeat_count)
# The worked example: review 1 is a prose table (blocker B1, no block); review 2 restates it as
# F1 with a link; review 3 restates it as F2 with a link to F1.
_R1 = "# Review 1\n\n| 1 | B1 | Blocking (Decision) |\n"
_R2 = _card([_fl("F1", repeat_of="1:B1"), _pl("B1")])
_R3 = _card([_fl("F2", repeat_of="2:F1"), _pl("F1")])


def _count(review, before, parent=_R1, *, blocking=1, cycles=2):
    return rm.repeat_count(
        review,
        before,
        cycles,
        parent,
        blocking=blocking,
        review_label="REVIEW.md",
        prior_label="PRIOR.md",
    )


def _refused_count(review, before, prefix, parent=_R1, **kw):
    with pytest.raises(rm.RemediateError) as exc:
        _count(review, before, parent, **kw)
    assert exc.value.code == "E-REMEDIATE-REPEAT"
    assert exc.value.msg.startswith(prefix), exc.value.msg


def test_repeat_count_consecutive_reviews_counts_one():
    assert _count(_R3, _R2) == (1, ["F2"])
    # the same chain, but review 3's blocker has no link: a new blocker, no repeat
    assert _count(_card([_fl("F2"), _pl("F1", "resolved")]), _R2) == (0, [])


def test_repeat_count_regressed_counts_like_open():
    before = _card([_fl("F1", repeat_of="1:B1"), _pl("B1", "regressed")])
    review = _card([_fl("F2", repeat_of="2:F1"), _pl("F1", "regressed")])
    assert _count(review, before) == (1, ["F2"])


def test_repeat_count_first_reopen_counts_zero():
    # the review before is a first review: no link of its own, so nothing to count
    firsts = (
        _card([_fl("F1")]),
        _card([_v2_line("F1", "MAJOR", True, "a quote")], fence="findings-v2"),
        "# Review 2\n\n| 1 | F1 | Blocking (Decision) |\n",
    )
    for before in firsts:
        assert _count(_R3, before) == (0, [])


def test_repeat_count_resolved_blocker_is_no_repeat():
    review = _card([_fl("F2", False), _pl("F1", "resolved")])
    assert _count(review, _R2, blocking=0) == (0, [])


def test_repeat_count_stray_link_on_a_first_review_is_ignored():
    # a first review that carries a link nobody asked for: it names no open prior line
    before = _card([_fl("F1", repeat_of="1:B0")])
    assert _count(_R3, before) == (0, [])


def test_repeat_count_unchecked_review_2_link_counts_zero():
    # review 2's own link is checked here, because it may never have been checked before
    non_blocker = _card([_fl("B1", False)])
    absent = _card([_fl("Z9")])
    wrong_n = _card([_fl("F1", repeat_of="2:B1"), _pl("B1")])
    for before, parent in (
        (
            _R2,
            non_blocker,
        ),  # the target of review 2's link is not a blocker of review 1
        (_R2, absent),  # review 1 holds no such id
        (wrong_n, _R1),  # review 2's link names the wrong cycle
        (_R2, None),  # no review 1 at all
    ):
        assert _count(_R3, before, parent) == (0, [])
    # a block-less review 1 that holds the id as a whole token still counts
    assert _count(_R3, _R2, "text with B1 in it") == (1, ["F2"])


def test_repeat_link_to_an_ambiguous_target_counts_zero():
    twice = _card([_fl("F1", repeat_of="1:B1"), _fl("F1", repeat_of="1:B1"), _pl("B1")])
    assert _count(_R3, twice) == (0, [])


def test_repeat_review_before_damaged_counts_zero_not_refused():
    line = _fl("F1", repeat_of="1:B1")
    for before in (
        _card([line, "not json", _pl("B1")]),
        f"## Findings block\n\n```findings-v1\n{line}\n{_pl('B1')}\n",
        _card([line, line, _pl("B1")]),
        # a valid closed block followed by an unclosed one: the earlier block is not read
        _card([line, _pl("B1")]) + f"\n```findings-v1\n{line}\n",
    ):
        assert _count(_R3, before) == (0, [])


def test_repeat_prior_line_with_a_bad_status_is_refused():
    bad = _FIRST_LINE + 1
    for prior in (_pl("F1", "OPEN"), json.dumps({"prior": "F1"})):
        _refused_count(
            _card([_fl("F2", repeat_of="2:F1"), prior]),
            _R2,
            f"REVIEW.md line {bad}: prior line needs a prior id and status",
        )


def test_repeat_count_accepts_regraded_prior_and_does_not_make_it_standing():
    # a regraded prior needs no repeat_of link and is neither open nor regressed
    before = _card([_fl("F1")])
    review = _card([_fl("F2"), _pl("F1", "regraded")])
    assert _count(review, before) == (0, [])
    # a status outside the four is still refused, and the message names regraded
    _refused_count(
        _card([_fl("F2"), _pl("F1", "maybe")]),
        before,
        f"REVIEW.md line {_FIRST_LINE + 1}: prior line needs a prior id and status "
        "resolved, open, regressed or regraded",
    )


def test_prior_status_lists_differ_only_by_regraded():
    from superclaude.cli.review import findings

    assert rm._PRIOR_STATUSES == findings.PRIOR_STATUSES + ("regraded",)


def test_repeat_link_missing_for_an_open_prior_is_refused():
    _refused_count(
        _card([_fl("F2"), _pl("F1")]),
        _R2,
        "prior line F1 is open but no blocking finding carries repeat_of F1",
    )


def test_repeat_link_without_open_prior_is_refused():
    msg = "F2: repeat_of F1 has no open or regressed prior line"
    _refused_count(
        _card([_fl("F2", repeat_of="2:F1"), _pl("F1", "resolved")]), _R2, msg
    )
    _refused_count(_card([_fl("F2", repeat_of="2:F1")]), _R2, msg)


def test_repeat_prior_status_coverage_is_refused():
    cover = "prior lines must cover the blocking findings of the review before exactly once: "
    _refused_count(_card([_fl("F2")]), _R2, cover + "missing prior line F1")
    _refused_count(
        _card([_fl("F2"), _pl("F1", "resolved"), _pl("F1", "resolved")]),
        _R2,
        cover + "duplicate prior line F1",
    )
    _refused_count(
        _card([_fl("F2"), _pl("F1", "resolved"), _pl("Q7", "resolved")]),
        _R2,
        "prior line Q7 names nothing in the review before (PRIOR.md)",
    )
    # the omitted-status escape: a prior line without a status is not a way to skip the link
    _refused_count(
        _card([_fl("F2"), json.dumps({"prior": "F1"})]),
        _R2,
        "REVIEW.md line",
    )


def test_repeat_block_less_review_before_skips_coverage():
    before = "# Review 2\n\n| 1 | F1 | Blocking (Decision) |\n"
    assert _count(_card([_fl("F2")]), before) == (0, [])
    _refused_count(
        _card([_fl("F2"), _pl("Q7", "resolved")]),
        before,
        "prior line Q7 names nothing in the review before (PRIOR.md)",
    )
    _refused_count(
        _card([_fl("F2"), _pl("F1", "resolved"), _pl("F1", "resolved")]),
        before,
        "prior lines must cover the blocking findings of the review before exactly once: ",
    )


def test_repeat_link_unknown_target_is_refused():
    # an id that occurs nowhere in the older report is a typo: refused, as a link target ...
    _refused_count(
        _card([_fl("F2", repeat_of="2:Q9"), _pl("Q9"), _pl("F1", "resolved")]),
        _R2,
        "F2: repeat_of Q9 names no finding of the review before (PRIOR.md); "
        "a link names only the review immediately before",
    )


def test_repeat_link_to_a_non_blocker_counts_zero_not_refused():
    # ... while an id the older block marks non-blocking counts 0 and is not refused (the pair)
    before = _card([_fl("F1", repeat_of="1:B1"), _fl("F3", False), _pl("B1")])
    review = _card([_fl("F2", repeat_of="2:F3"), _pl("F1", "resolved"), _pl("F3")])
    assert _count(review, before) == (0, [])
    # ... as does an extra prior line naming a non-blocking finding
    review = _card([_fl("F2", False), _pl("F1", "resolved"), _pl("F3", "resolved")])
    assert _count(review, before, blocking=0) == (0, [])


def test_repeat_shared_finding_and_prior_id_still_counts_one():
    # review 2 keeps the prior id B1 on its restated finding: a finding and a prior line share it
    before = _card([_fl("B1", repeat_of="1:B1"), _pl("B1")])
    review = _card([_fl("F2", repeat_of="2:B1"), _pl("B1")])
    assert _count(review, before) == (1, ["F2"])


def test_repeat_blank_line_in_review_2_still_counts_one():
    before = _card([_fl("F1", repeat_of="1:B1"), "", _pl("B1"), ""])
    assert _count(_R3, before) == (1, ["F2"])


def test_repeat_older_card_block_and_grades_disagree_counts_zero():
    # review 2's block says F1 is not blocking, its table says it is: the block decides, no refusal
    before = "# Review 2\n\n| 1 | F1 | Blocking (Decision) |\n\n" + _card(
        [_fl("F1", False, repeat_of="1:B1"), _pl("B1")]
    )
    assert _count(_R3, before) == (0, [])


# ------------------------------------------------ issue 1454: regraded priors (regraded_check)
# The review before holds F1 as a blocker and, outside its block, one table row whose first
# cell is the id; the review under routing regrades it with one MAJOR, non-blocking pair line.
_ROW_F1 = "| F1 | Blocking (Decision): claim of F1 |\n"
_RG_BEFORE = _card([_fl("F1")]) + "\n" + _ROW_F1
_RG_REVIEW = _card([_fl("M1", False, regraded_of="2:F1"), _pl("F1", "regraded")])


def _regraded(review, before=_RG_BEFORE, **kw):
    card = rm._card(review)
    return rm.regraded_check(
        card[1],
        card[2],
        before,
        review_label="REVIEW.md",
        prior_label="PRIOR.md",
        **{"simple": True, "cycles": 2, **kw},
    )


def _refused_regraded(review, prefix, before=_RG_BEFORE, **kw):
    with pytest.raises(rm.RemediateError) as exc:
        _regraded(review, before, **kw)
    assert exc.value.code == "E-REMEDIATE-REPEAT"
    assert exc.value.msg.startswith(prefix), exc.value.msg


def test_regraded_check_accepts_a_paired_simple_regrade():
    assert _regraded(_RG_REVIEW) == ["F1"]
    # no regraded prior: nothing to check, whatever the package is
    assert _regraded(_card([_fl("F2"), _pl("F1", "resolved")]), simple=False) == []


def test_regraded_check_refuses_non_simple():
    _refused_regraded(
        _RG_REVIEW, "regraded prior F1: the package is not Simple", simple=False
    )


def test_regraded_check_refuses_safety_and_data_loss_target():
    for category in ("safety", "data-loss"):
        before = _card([_fl("F1", category=category)]) + "\n" + _ROW_F1
        _refused_regraded(
            _RG_REVIEW, "regraded prior F1: its target is Safety or data-loss", before
        )


def test_regraded_check_refuses_safety_row_with_other_category_line():
    # the line says category other, the report row says Blocking (Safety): the row still refuses
    before = _card([_fl("F1", category="other")]) + "\n| F1 | Blocking (Safety): x |\n"
    _refused_regraded(
        _RG_REVIEW, "regraded prior F1: its target is Safety or data-loss", before
    )


def test_regraded_check_refuses_unreadable_grade():
    unreadable = "regraded prior F1: the grade of its target is unreadable"
    # a blocking line that no table row names
    _refused_regraded(_RG_REVIEW, unreadable, _card([_fl("F1", category="other")]))
    # a line that holds the id only as a token is not a row
    _refused_regraded(
        _RG_REVIEW,
        unreadable,
        _card([_fl("F1")]) + "\n| 1 | at F1 | Blocking (Decision) |\n",
    )
    # two rows for one id, neither Safety
    two = _RG_BEFORE + "| F1 | Blocking (Missing): again |\n"
    _refused_regraded(_RG_REVIEW, unreadable, two)
    # one row that shows no grade
    _refused_regraded(_RG_REVIEW, unreadable, _card([_fl("F1")]) + "\n| F1 | claim |\n")
    # a Medium row and no line to compare it with
    _refused_regraded(_RG_REVIEW, unreadable, "# R\n\n| F1 | Medium: claim |\n")


def test_regraded_check_refuses_a_target_that_is_not_a_blocker_or_disagrees():
    _refused_regraded(
        _RG_REVIEW,
        "regraded prior F1: its target is not a blocker of the review before",
        _card([_fl("F1", False)]) + "\n" + _ROW_F1,
    )
    _refused_regraded(
        _RG_REVIEW,
        "regraded prior F1: the sources disagree on whether its target is blocking",
        _card([_fl("F1")]) + "\n| F1 | Note: claim |\n",
    )


def test_regraded_check_reads_row_prefix_when_no_block():
    before = "# Review 1\n\n| F1 | Blocking (Decision): claim |\n"
    assert _regraded(_RG_REVIEW, before) == ["F1"]
    _refused_regraded(
        _RG_REVIEW,
        "regraded prior F1: its target is Safety or data-loss",
        "# Review 1\n\n| F1 | Blocking (Safety): claim |\n",
    )
    # the first cell is the id, as an exact match: a row for F10 is not a row for F1
    _refused_regraded(
        _RG_REVIEW,
        "regraded prior F1: the grade of its target is unreadable",
        "# Review 1\n\n| F10 | Blocking (Decision): claim |\n",
    )


def test_regraded_check_refuses_pair_errors():
    pair = _fl("M1", False, regraded_of="2:F1")
    prior = _pl("F1", "regraded")
    # missing, and two lines for one prior
    _refused_regraded(
        _card([prior]),
        "regraded prior F1: needs exactly one finding line with regraded_of",
    )
    _refused_regraded(
        _card([pair, _fl("M2", False, regraded_of="2:F1"), prior]),
        "regraded prior F1: needs exactly one finding line with regraded_of",
    )
    # orphan: no regraded prior line carries that id
    _refused_regraded(
        _card([pair, _fl("M2", False, regraded_of="2:F9"), prior]),
        "M2: regraded_of 2:F9 has no regraded prior line",
    )
    # wrong round
    _refused_regraded(
        _card([_fl("M1", False, regraded_of="3:F1"), prior]),
        "M1: regraded_of 3:F1 names review cycle 3; expected 2",
    )
    # wrong grade: blocking, or not MAJOR, or no anchor
    grade = "M1: the regraded_of line must be MAJOR, not blocking, with an anchor"
    for bad in (
        _fl("M1", True, regraded_of="2:F1"),
        _fl("M1", False, regraded_of="2:F1", severity="MINOR"),
        _fl("M1", False, regraded_of="2:F1", anchor=""),
    ):
        _refused_regraded(_card([bad, prior]), grade)
    # a regraded_of line that also carries repeat_of
    _refused_regraded(
        _card([_fl("M1", False, regraded_of="2:F1", repeat_of="1:F1"), prior]),
        "M1: a regraded_of line carries repeat_of",
    )


# ------------------------------------------------- issue 1414: the narrow state (cases a to i)


def _chain(root, routes, *, digest_at=()):
    """A loop start followed by one placed package per route; returns the packages, head last.

    Every package but the head is archived (as a repaired package is) and every one is
    ``superseded_by`` the next. ``digest_at`` lists the indexes that carry the digest.
    """
    pkgs = []
    n = len(routes) + 1
    for i in range(n):
        extra = (f"reviewed_plan_sha256: {_DIGEST}",) if i in digest_at else ()
        state = "to-do" if i == n - 1 else "archive"
        nxt = i + 2 if i < n - 1 else None
        if i == 0:
            pkgs.append(
                _loop_start(root, 1, state=state, superseded_by=nxt, extra=extra)
            )
        else:
            pkgs.append(
                _link(
                    root,
                    i + 1,
                    i,
                    routes[i - 1],
                    state=state,
                    superseded_by=nxt,
                    extra=extra,
                )
            )
    return pkgs


def _narrow(root, pkgs, blocking=1):
    head, tasks = pkgs[-1], root / ".dev/tasks"
    return rm._narrow_state(tasks, head, blocking, rm._chain_cycles(tasks, head))


def test_repeat_narrow_state_boundaries(mkroot):
    # a: surgical head, surgical parent, 2 cycles, a blocker: narrow, the parent is returned
    root = mkroot()
    pkgs = _chain(root, ["surgical", "surgical"])
    assert _narrow(root, pkgs) == pkgs[1]
    # g: no blocker open
    assert _narrow(root, pkgs, blocking=0) is None
    # f: the cap (3 cycles) is below the narrow state; route R1 decides there
    root = mkroot()
    pkgs = _chain(root, ["surgical", "surgical", "surgical"])
    assert rm._chain_cycles(root / ".dev/tasks", pkgs[-1]) == 3
    assert _narrow(root, pkgs) is None
    # b: a regenerate parent (2 cycles through a regeneration); c: a medium parent (1 cycle)
    for route, cycles in (("regenerate", 2), ("medium", 1)):
        root = mkroot()
        pkgs = _chain(root, [route, "surgical"])
        assert rm._chain_cycles(root / ".dev/tasks", pkgs[-1]) == cycles
        assert _narrow(root, pkgs) is None
    # d: a surgical parent that carries the digest: the head derives one cycle
    root = mkroot()
    pkgs = _chain(root, ["surgical", "surgical"], digest_at=(1,))
    assert rm._chain_cycles(root / ".dev/tasks", pkgs[-1]) == 1
    assert _narrow(root, pkgs) is None
    # e: one cycle, the parent is the loop start
    root = mkroot()
    pkgs = _chain(root, ["surgical"])
    assert _narrow(root, pkgs) is None
    # i: the first package of a --revise loop (the loop start carries the digest)
    root = mkroot()
    pkgs = _chain(root, ["surgical"], digest_at=(0,))
    assert _narrow(root, pkgs) is None
    # h: fresh, Medium, surgical, surgical (cycles 0, 0, 1, 2): narrow at the last package
    root = mkroot()
    pkgs = _chain(root, ["medium", "surgical", "surgical"])
    assert rm._chain_cycles(root / ".dev/tasks", pkgs[-1]) == 2
    assert _narrow(root, pkgs) == pkgs[2]
    # a surgical head with no supersedes line has no parent: None, not a TypeError
    root = mkroot()
    head = _mkpkg(root, _rid(2), _contract("remediation_route: surgical"))
    assert rm._narrow_state(root / ".dev/tasks", head, 1, 1) is None


# ------------------------------------------------------- issue 1414: the CLI with --review


def _with_reviews(pkg, before_text, parent_text=None):
    """Write the review before to ``pkg`` and, when given, the one before it to its parent.

    ``_mkpkg`` makes no ``artifacts/`` folder, so the folders are made here.
    """
    (pkg / "artifacts").mkdir(exist_ok=True)
    (pkg / "artifacts/prior-findings.md").write_text(before_text)
    if parent_text is not None:
        contract = (pkg / "return-contract.yaml").read_text()
        pid = re.search(r"^supersedes: (\S+)$", contract, re.M).group(1)
        parent = next(
            p
            for state in ("archive", "to-do")
            if (p := pkg.parent.parent / state / pid).exists()
        )
        (parent / "artifacts").mkdir(exist_ok=True)
        (parent / "artifacts/prior-findings.md").write_text(parent_text)


def _two_surgical(root):
    """The chain of section 4.4: loop start, surgical, surgical; reviews 1 and 2 on disk."""
    head = _chain(root, ["surgical", "surgical"])[-1]
    _with_reviews(head, _R2, _R1)
    return head


def _card_file(root, text):
    path = root / "REVIEW.md"
    path.write_text(text)
    return path


def test_cli_route_same_blocker_escalates_with_review(croot):
    head = _two_surgical(croot)
    card = _card_file(croot, _R3)
    p = _route_cli(head, 1, "--review", str(card), cycles=2)
    assert _printed(p) == {"route": "escalate", "forced": False}
    # the second surgical package is a narrow state: the same call without --review is refused
    _refused(_route_cli(head, 1, cycles=2), "E-REMEDIATE-ARGS")


def test_cli_route_review_without_repeat_answers_as_today(croot):
    head = _two_surgical(croot)
    new_blocker = _card_file(croot, _card([_fl("F2"), _pl("F1", "resolved")]))
    assert _printed(_route_cli(head, 1, "--review", str(new_blocker), cycles=2)) == {
        "route": "surgical",
        "forced": False,
    }
    no_blocker = _card_file(croot, _card([_pl("F1", "resolved")]))
    assert _printed(_route_cli(head, 0, "--review", str(no_blocker), cycles=2)) == {
        "route": "none",
        "forced": False,
    }


def test_cli_route_repeat_review_refused_outside_a_surgical_re_review(mkroot):
    cases = (
        ("fresh", [], 0),
        ("regenerate", ["regenerate"], 1),
        ("medium", ["medium"], 0),
        ("digest", ["surgical"], 0),
    )
    for name, routes, cycles in cases:
        root = mkroot()
        if name == "fresh":
            head = _mkpkg(root, _rid(1))
        else:
            head = _chain(root, routes, digest_at=(1,) if name == "digest" else ())[-1]
        card = _card_file(root, _R3)
        _refused(
            _route_cli(head, 1, "--review", str(card), cycles=cycles),
            "E-REMEDIATE-ARGS",
        )


def test_cli_route_repeat_narrow_state_boundaries(mkroot):
    # (name, routes, digest at, blocking, is the review required?) for the cases a to i
    cases = (
        ("a", ["surgical", "surgical"], (), 1, True),
        ("b", ["regenerate", "surgical"], (), 1, False),
        ("c", ["medium", "surgical"], (), 1, False),
        ("d", ["surgical", "surgical"], (1,), 1, False),
        ("e", ["surgical"], (), 1, False),
        ("f", ["surgical", "surgical", "surgical"], (), 1, False),
        ("g", ["surgical", "surgical"], (), 0, False),
        ("h", ["medium", "surgical", "surgical"], (), 1, True),
        ("i", ["surgical"], (0,), 1, False),
    )
    for name, routes, digest_at, blocking, required in cases:
        root = mkroot()
        head = _chain(root, routes, digest_at=digest_at)[-1]
        cycles = rm._chain_cycles(root / ".dev/tasks", head)
        p = _route_cli(head, blocking, cycles=cycles)
        if required:
            _refused(p, "E-REMEDIATE-ARGS")
        else:
            assert "route" in _printed(p), name
    # the cap still answers R1 and the call without --review is today's call
    root = mkroot()
    head = _chain(root, ["surgical", "surgical", "surgical"])[-1]
    assert _printed(_route_cli(head, 1, cycles=3)) == {
        "route": "escalate",
        "forced": False,
    }


def test_cli_route_repeat_refusal_is_coded_not_a_traceback(croot):
    head = _two_surgical(croot)
    unknown = _card_file(
        croot, _card([_fl("F2", repeat_of="2:Q9"), _pl("Q9"), _pl("F1", "resolved")])
    )
    _refused(
        _route_cli(head, 1, "--review", str(unknown), cycles=2), "E-REMEDIATE-REPEAT"
    )
    # a byte that is not valid UTF-8 cannot raise an uncaught UnicodeDecodeError
    junk = croot / "JUNK.md"
    junk.write_bytes(b"\xff\xfe not a report \x80\n")
    _refused(_route_cli(head, 1, "--review", str(junk), cycles=2), "E-REMEDIATE-REPEAT")
    # a missing file and a missing review before are coded source refusals
    _refused(
        _route_cli(head, 1, "--review", str(croot / "NOPE.md"), cycles=2),
        "E-REMEDIATE-SOURCE",
    )
    (head / "artifacts/prior-findings.md").unlink()
    _refused(
        _route_cli(head, 1, "--review", str(unknown), cycles=2), "E-REMEDIATE-SOURCE"
    )


def test_cli_route_repeat_at_the_cap_skips_link_checks(croot):
    head = _chain(croot, ["surgical", "surgical", "surgical"])[-1]
    garbage = _card_file(croot, "this is not a review at all\n")
    p = _route_cli(head, 1, "--review", str(garbage), cycles=3)
    assert _printed(p) == {"route": "escalate", "forced": False}


def test_cli_route_repeat_writes_nothing(croot):
    head = _two_surgical(croot)
    card = _card_file(croot, _R3)
    bad = croot / "BAD.md"
    bad.write_text("nothing\n")
    before = _snapshot(croot)
    assert _printed(_route_cli(head, 1, "--review", str(card), cycles=2))["route"] == (
        "escalate"
    )
    _refused(_route_cli(head, 1, "--review", str(bad), cycles=2), "E-REMEDIATE-REPEAT")
    assert _snapshot(croot) == before


# ------------------------------------------------ issue 1454: the regraded guard in route
_SURGICAL_CHAINS = {
    1: ["surgical"],
    2: ["surgical", "surgical"],
    3: ["surgical", "surgical", "surgical"],
}


def _regraded_route(
    mkroot,
    cycles,
    blocking,
    before=_RG_BEFORE,
    *,
    simple=True,
    review=True,
    **review_kw,
):
    """Run ``route`` on a surgical chain of ``cycles`` links; returns the process.

    The review regrades F1 and carries its Medium pair (and one new blocker when
    ``blocking`` is 1). ``review=False`` passes no ``--review``.
    """
    root = mkroot()
    head = _chain(root, _SURGICAL_CHAINS[cycles])[-1]
    if simple:
        _set_label(head, "simple")
    _with_reviews(head, before)
    lines = [_fl("F2")] if blocking else []
    lines += [_fl("M1", False, regraded_of=f"{cycles}:F1"), _pl("F1", "regraded")]
    extra = ("--review", str(_card_file(root, _card(lines)))) if review else ()
    return _route_cli(head, blocking, *extra, medium=1, cycles=cycles)


def _refused_with(p, code, text):
    _refused(p, code)
    assert text in p.stderr, p.stderr


def test_route_accepts_regraded_at_cycles_1_to_3_and_b0(mkroot):
    for cycles, blocking in ((1, 1), (2, 1), (3, 0), (1, 0)):
        p = _regraded_route(mkroot, cycles, blocking)
        assert "route" in _printed(p), (cycles, blocking)


def test_route_refuses_regraded_safety_at_cycle_1(mkroot):
    before = _card([_fl("F1", category="safety")]) + "\n" + _ROW_F1
    p = _regraded_route(mkroot, 1, 1, before)
    _refused_with(
        p, "E-REMEDIATE-REPEAT", "regraded prior F1: its target is Safety or data-loss"
    )


def test_route_refuses_regraded_when_grade_unreadable_at_cycle_1(mkroot):
    p = _regraded_route(mkroot, 1, 1, _card([_fl("F1")]))  # no table row names F1
    _refused_with(
        p,
        "E-REMEDIATE-REPEAT",
        "regraded prior F1: the grade of its target is unreadable",
    )


def test_route_refuses_regraded_on_non_simple_at_cycle_1(mkroot):
    p = _regraded_route(mkroot, 1, 1, simple=False)
    _refused_with(
        p, "E-REMEDIATE-REPEAT", "regraded prior F1: the package is not Simple"
    )


def test_route_cycle_3_blocking_0_refuses_regraded_on_non_simple(mkroot):
    # three cycles but no blocker: row R1 does not decide, so the guard still runs
    p = _regraded_route(mkroot, 3, 0, simple=False)
    _refused_with(
        p, "E-REMEDIATE-REPEAT", "regraded prior F1: the package is not Simple"
    )


def test_route_requires_review_for_simple_open_surgical_package(mkroot):
    need = "--review is required for the re-review of a Simple surgical package"
    for cycles, blocking in ((1, 1), (3, 0)):
        p = _regraded_route(mkroot, cycles, blocking, review=False)
        _refused_with(p, "E-REMEDIATE-ARGS", need)


def test_route_non_simple_without_review_routes_as_today(mkroot):
    p = _regraded_route(mkroot, 1, 1, simple=False, review=False)
    assert _printed(p) == {"route": "surgical", "forced": False}


def test_route_at_the_cap_with_blockers_needs_no_review_on_a_simple_package(mkroot):
    p = _regraded_route(mkroot, 3, 1, review=False)
    assert _printed(p) == {"route": "escalate", "forced": False}


def test_medium_ids_counts_regraded_pair(mkroot, tmp_path):
    root = mkroot()
    _loop_start(root, 1, superseded_by=2)
    pkg = _link(root, 2, 1, "surgical")
    _prior(pkg, _RG_BEFORE)
    _live(pkg, "anchor of M1")
    report = _report(
        tmp_path / "rr", [_fl("M1", False, regraded_of="1:F1"), _pl("F1", "regraded")]
    )
    out = _printed(_mids(pkg, report))
    assert (out["medium"], out["ids"]) == (1, ["R1:M1"])


# ------------------------------------------- issue 1454: rule 3 is decided, the stop stays
def test_remediation_ref_records_the_owner_decision_to_keep_the_stop():
    sec2 = _between(_ref(), "## 2. ", "## 2a.")
    assert "**Owner decision (issue 1454, rule 3): the stop stays.**" in sec2
    assert '"everything approved except 10 - hold until 80%"' in sec2
    assert '"keep the stop in place if it runs into the same block or twice"' in sec2
    assert "written by the coordinator and not by the owner" in sec2
    assert "That handoff was dropped and is not built." in sec2
    assert "Open owner decision" not in _ref()
    assert "Until the owner answers" not in _ref()


def test_route_r0_and_mark_fail_unchanged_after_issue_1454(repo):
    assert rm.route(1, 0, 0, first_review=False, fix_cycles=2, repeats=1) == (
        "escalate",
        False,
    )
    assert "handoff" not in rm.PRINTED_ROUTES
    pkg = make_pkg(repo)
    rm.mark(pkg, review_fail=True, open_blockers="F1")
    assert "review_verdict: FAIL" in (pkg / "return-contract.yaml").read_text()


def test_issue_1454_keeps_blocking_categories_and_cap():
    assert rm.MAX_FIX_CYCLES == 3
    reviewer = (_REPO / "src/superclaude/agents/reflect-reviewer.md").read_text()
    for text in (
        "**Decision.**",
        "**Missing.**",
        "**Safety.**",
        "This is never downgraded",
    ):
        assert text in reviewer, text
    assert "At most 3 fix cycles" in _ref()


def _repeat_route(croot, capsys):
    """Run ``route`` in this process on the chain that makes review 3 repeat F1."""
    head = _two_surgical(croot)
    card = _card_file(croot, _R3)
    rc = rm.main(
        ["route", "--blocking", "1", "--label-high", "0", "--medium", "0"]
        + ["--package", str(head), "--fix-cycles", "2", "--review", str(card)]
    )
    return rc, capsys.readouterr().out


def test_repeat_handoff_preconditions_hold(croot, capsys):
    rc, out = _repeat_route(croot, capsys)
    assert rc == 0
    assert json.loads(out)["route"] == "escalate"
    assert not hasattr(rm, "REPEAT_OUTCOME")


# ------------------------------------- issue 1454: the hunk surface and the Simple plan line
_SIMPLE_LINE = "written by the coordinator only from the output of `REM complexity --package <dir>`"
_SAFETY_BLOCKS = "a `Blocking (Safety):` finding blocks wherever it sits"


def _bullet(ref, start):
    """The one line of section 4 of ``remediation.md`` that starts with ``start``."""
    sec4 = ref.split("## 4. The re-review brief", 1)[1].split("## 5.", 1)[0]
    (line,) = [x for x in sec4.split("\n") if x.startswith(start)]
    return _squash(line)


_TWIN_DIR = _REPO / "plugins/superclaude/skills/sc-workflow-protocol"


def test_remediation_ref_re_review_scope_keeps_the_hunk_surface():
    for root in (_SKILL_DIR, _TWIN_DIR):
        ref = (root / "refs/remediation.md").read_text(encoding="utf-8")
        sec4 = _between(ref, "## 4. The re-review brief", "## 5.")
        assert (
            "a new finding outside that surface is never blocking, so it cannot "
            "start a fix cycle"
        ) in sec4
        assert (
            "the `changed sections` line of the placed package's "
            "`artifacts/revision-log.md`, as input only"
        ) in _bullet(ref, "- Inputs:")
        assert "unresolved" in _bullet(ref, "- Scope:")
    prompt = "rules/prompts/document_review_loop_prompts.md"
    for root in (_REPO / "src/superclaude", _REPO / "plugins/superclaude"):
        text = _squash((root / prompt).read_text(encoding="utf-8"))
        assert "a finding outside the surface is never blocking" in text


def test_rereview_and_final_review_keep_safety_blocking_outside_surface():
    ref = _ref()
    assert _SAFETY_BLOCKS in _bullet(ref, "- Scope:")
    assert _SAFETY_BLOCKS in _bullet(ref, "- **The final review**")


def test_remediation_ref_has_simple_plan_brief_line_and_regraded_sentence():
    ref = _ref()
    repeat = _bullet(ref, "- Repeat links")
    assert (
        'When the brief says "Simple plan: yes", mark a prior blocking finding '
        "`regraded` when the Simple-plan test-method exception of your severity rule "
        "covers it, and pair it with one non-blocking MAJOR finding line (graded "
        "`Medium:`) that carries `regraded_of`."
    ) in repeat
    brief = _bullet(ref, "- The reviewer is read-only")
    assert '"Simple plan: no"' in brief and _SIMPLE_LINE in brief
    # the regraded sentence alone does not satisfy the brief line
    assert _SIMPLE_LINE not in repeat


def test_remediation_ref_final_review_bullet_has_the_simple_plan_line():
    final = _bullet(_ref(), "- **The final review**")
    assert '"Simple plan: yes"' in final and "`REM complexity" in final


def test_quality_gates_and_template_define_the_after_merge_section():
    gates = _squash((_SKILL_DIR / "refs/quality-gates.md").read_text(encoding="utf-8"))
    assert (
        "items with `Acceptance criteria:`, and an optional last `## After merge` "
        "of plain bullets."
    ) in gates
    name = "00_mdtm_template_simple_task.md"
    copies = (
        _SKILL_DIR / "refs" / name,
        _TWIN_DIR / "refs" / name,
        _REPO / "src/superclaude/templates/workflow" / name,
    )
    for path in copies:
        text = _squash(path.read_text(encoding="utf-8"))
        for needle in (
            "one optional last section `## After merge`, after the last task",
            "why after merge: <reason>; runs: <role>; check:",
            "the merged default branch",
            "(a missing credential is not a reason)",
            "no requirement id (`REQ-`), no launch-context id (`LC-`)",
            "each task keeps at least one local `Acceptance criteria:` bullet",
            "`/sc:implement` never runs the section",
        ):
            assert needle in text, (path.name, needle)
        # the old rule stays; the section is the one named exception
        assert "no plan-wide Outputs/Success Criteria/Verification sections" in text
    assert len({p.read_bytes() for p in copies}) == 1


_REVIEWER = _REPO / "src/superclaude/agents/reflect-reviewer.md"


def _reviewer_bullet(start):
    (line,) = [
        x
        for x in _REVIEWER.read_text(encoding="utf-8").split("\n")
        if x.startswith(start)
    ]
    return _squash(line)


def test_reflect_reviewer_states_the_simple_plan_test_method_exception():
    text = _squash(_REVIEWER.read_text(encoding="utf-8"))
    simple = _reviewer_bullet("- **Simple-plan test-method exception")
    for needle in (
        "(`/sc:workflow` plan review only)",
        'When the brief says "Simple plan: yes", a finding whose only defect is test method',
        "is graded `Medium:`, because correcting it changes no product file and no product behaviour",
        "when the check fails loudly (it cannot start or it errors)",
        "a check that would pass while the product is wrong, a wrong expected value",
        "a defect whose correction changes the product, and text that would lose or expose data",
        "A `Blocking (Safety):` finding is never regraded by this exception.",
        'Without "Simple plan: yes" the exception does not apply.',
    ):
        assert needle in simple, needle
    broken = _reviewer_bullet("- **Broken plan check.**")
    assert broken.endswith(
        'When the brief says "Simple plan: yes", the Simple-plan test-method exception '
        "below is applied first, for a check that fails loudly."
    )
    assert "This is never downgraded" in text


def test_after_merge_definition_has_no_credential_clause():
    after = _reviewer_bullet("- **After-merge criteria")
    assert "credential" not in after
    assert "the merged default branch" in after and "time elapsed after merge" in after


def test_misplaced_after_merge_item_graded_missing_on_task():
    after = _reviewer_bullet("- **After-merge criteria")
    assert (
        "An `## After merge` item that could be checked before merge is graded "
        "`Blocking (Missing):` on its originating task, because that task lacks its "
        "local check."
    ) in after
    assert "Inside a task's `Acceptance criteria:` it is graded `Medium:`" in after
    assert "A `Blocking (Safety):` finding is never regraded by this rule." in after


def test_shared_prompt_scopes_regraded_to_simple_workflow_rereviews():
    from superclaude.cli.review import findings

    name = "rules/prompts/document_review_loop_prompts.md"
    src, twin = (
        _REPO / root / name for root in ("src/superclaude", "plugins/superclaude")
    )
    assert src.read_bytes() == twin.read_bytes()
    text = _squash(src.read_text(encoding="utf-8"))
    assert (
        "- `regraded`, `/sc:workflow` plan re-reviews of a Simple plan only: a prior "
        'line may carry status `regraded` (`{"prior": "L3", "status": "regraded"}`)'
    ) in text
    assert '`"regraded_of": "<n>:<id>"` (the same `n` rule as `repeat_of`)' in text
    assert "the pair line never carries `repeat_of`" in text
    # the older bullet that the spec-panel callers rely on is not widened
    assert "with status resolved, open or regressed, one line per prior" in text
    assert rm._PRIOR_STATUSES == findings.PRIOR_STATUSES + ("regraded",)


def test_managed_workspace_final_review_skips_the_after_merge_section():
    rel = "skills/sc-implement-protocol/refs/managed-workspace.md"
    copies = [
        (_REPO / root / rel).read_text(encoding="utf-8")
        for root in ("src/superclaude", "plugins/superclaude")
    ]
    assert copies[0] == copies[1]
    text = copies[0]
    assert (
        "It skips a `## After merge` section of the plan: its bullets are checks that "
        "cannot run before merge and are not task acceptance criteria."
    ) in text
    # the refusal wording of line 10 is unchanged
    assert (
        "A contract that carries `review_verdict: FAIL` is refused before any write and "
        "before the ledger step with STOP `E-MANAGED-REVIEW-FAIL`, which prints the "
        "`open_blockers` ids from that contract (the plan still has blocking review "
        "findings; repair it with `/sc:workflow`, do not run it)."
    ) in text


def test_skill_wave_4_names_the_two_exceptions():
    (para,) = [x for x in _skill().split("\n") if x.startswith("Final step of plan")]
    para = _squash(para)
    assert 'states "Simple plan: yes" or "Simple plan: no"' in para
    assert (
        "Before the reflect call the coordinator runs `REM complexity --package <pkg>`"
        in para
    )
    assert "the After-merge criteria rule of that severity rule for every plan" in para
    assert "UNVERIFIED" in para and "`sc-reflect-protocol` is not edited" in para
    for call in ("--mode pre", "--spec <pkg>/source.md", "--tasklist <pkg>/<id>.md"):
        assert call in para, call


def test_return_contract_scope_names_changed_sections():
    text = _squash((_SKILL_DIR / "refs/return-contract.md").read_text(encoding="utf-8"))
    assert (
        "changed sections plus addressed blockers (blocking stays with the changed "
        "hunks of those sections)"
    ) in text
    assert "changed lines plus prior blockers" not in text


# ------------------------------------------------------ issue 1414: the protocol text


def test_remediation_ref_same_blocker_stop_is_script_applied():
    # the old sentence that made the stop a hand-applied step is gone from both copies
    twin_dir = _REPO / "plugins/superclaude/skills/sc-workflow-protocol"
    for root in (_SKILL_DIR, twin_dir):
        for path in sorted(p for p in root.rglob("*") if p.is_file()):
            text = path.read_text(encoding="utf-8", errors="replace")
            assert "script cannot ma" not in text, path
    # no sentence about the same-blocker stop says the run applies it by hand or on its own
    for text in (_ref(), _skill()):
        for sentence in re.split(r"(?<=[.;:])\s", _squash(text)):
            if "same blocker" in sentence or "same block" in sentence:
                for hand in (
                    "applied by the run",
                    "by hand",
                    "separately from `route`",
                ):
                    assert hand not in sentence, sentence
    sec2 = _between(_ref(), "## 2. The surgical route", "## 2a.")
    assert "so the script applies this stop" in sec2
    assert "the earliest stop is the routing of review 3" in sec2
    assert "The stop applies in the narrow state" in sec2
    sec6 = _between(_ref(), "## 6. Cap, verdict and `mark`", "## 7.")
    assert (
        "or the same blocker open or regressed in two re-reviews in a row in the narrow state, row R0"
        in sec6
    )
    sec4 = _between(_ref(), "## 4. The re-review brief", "## 5.")
    assert "`repeat_of`" in sec4 and "`E-REMEDIATE-REPEAT`" in sec4
    assert (
        "run the re-review once more with identical inputs and the refusal text appended"
    ) in sec4
    assert "re-runs `route` once with no new review" in sec4
