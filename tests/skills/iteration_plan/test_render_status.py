# ruff: noqa: F811
"""The owner-facing text of `status` and of `render.py`: an issue is always `<repository> #<number> (<title>)`,
no dash wider than a hyphen appears, and every `status` call writes a new report from a live read."""

import iterplan  # noqa: E402
import pytest
from lib import closeout, render, state  # noqa: E402

from .snapworld import issue
from .test_ongoing_live import build_live_box, world  # noqa: E402,F401

EM, EN = chr(0x2014), chr(0x2013)


@pytest.fixture
def live_box(world, tmp_path, monkeypatch, capsys):  # noqa: F811
    """The live-read run."""
    return build_live_box(world, tmp_path, monkeypatch, capsys)


def status(run, capsys, *extra):
    code = iterplan.main(["status", "--run", str(run.path), *extra])
    return code, capsys.readouterr().out


# ---------------------------------------------------------------- render.py
def test_an_issue_and_a_pull_request_are_always_named_in_full():
    assert (
        render.issue_ref("sample-org/web", 12, "Fix the  total\n today")
        == "sample-org/web #12 (Fix the total today)"
    )
    assert render.pr_ref("sample-org/web", 7, "Tidy") == "sample-org/web PR 7 (Tidy)"
    for text in (
        render.issue_ref("sample-org/web", 12, "Fix"),
        render.pr_ref("sample-org/web", 7, "Tidy"),
    ):
        assert render.problems(text) == [] and render.check_text(text) == text


@pytest.mark.parametrize(
    "text,fragment",
    [
        (f"a wide dash {EM} here", "a dash wider than a hyphen"),
        (f"a range 1{EN}2", "a dash wider than a hyphen"),
        ("see #12 for it", "a bare issue number"),
        ("see PR 7 for it", "a bare pull request number"),
        (
            "sample-org/web #12 (Fix) and #13",
            "a bare issue number",
        ),  # a good reference does not excuse another bare number
    ],
)
def test_text_with_a_wide_dash_or_a_bare_number_is_refused(text, fragment):
    assert any(fragment in p for p in render.problems(text))
    with pytest.raises(render.RenderError):
        render.check_text(text)


def test_a_time_is_shown_in_the_configured_zone_with_its_label():
    assert render.time_label("2026-12-12T05:56:00Z", "Europe/Lisbon").startswith(
        "2026-12-12 05:56 "
    ) and "(Europe/Lisbon)" in render.time_label(
        "2026-12-12T05:56:00Z", "Europe/Lisbon"
    )
    assert (
        render.problems(render.time_label("2026-12-12T05:56:00Z", "Asia/Tokyo")) == []
    )


# ---------------------------------------------------------------- the status verb
def test_status_prints_where_the_run_resumes_and_the_block_last_without_wide_dashes(
    world, live_box, capsys
):  # noqa: F811
    world.issues["sample-org/web"][0] = issue(
        12, ["lou-sample"], title=f"Fix the total {EM} see #99 and PR 7"
    )
    code, out = status(live_box, capsys)
    wave = state.next_wave(live_box)
    assert code == 0 and out.rstrip().endswith("```")
    assert f"resume={wave}" in out and f"wave {wave} has not ended" in out
    assert list(closeout.parse_block(out)) == closeout.BLOCK_KEYS
    assert render.problems(out) == [] and EM not in out and EN not in out
