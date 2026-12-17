# ruff: noqa: F811
"""The owner-facing text of `status` and of `render.py` (design section 7, REQ 8.5, and section 12): an issue is always `<repository> #<number> (<title>)`,
no dash wider than a hyphen appears, and every `status` call writes a new report from a live read."""

import iterplan  # noqa: E402
import pytest
from lib import closeout, intake, render, state  # noqa: E402

from .snapworld import issue
from .test_ongoing_live import build_live_box, world  # noqa: E402,F401

EM, EN = chr(0x2014), chr(0x2013)


@pytest.fixture
def live_box(world, tmp_path, monkeypatch, capsys):  # noqa: F811
    """The live-read run, with the unbuilt-wave lines of the record that a real intake writes."""
    run = build_live_box(world, tmp_path, monkeypatch, capsys)
    intake.ensure_unbuilt_lines(run)
    return run


def status(run, capsys, *extra):
    code = iterplan.main(["status", "--run", str(run.path), "--session", "s1", *extra])
    return code, capsys.readouterr().out


def report_files(run):
    return sorted(run.p("status").glob("*.md")) if run.p("status").is_dir() else []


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


# ---------------------------------------------------------------- the status report
def test_every_status_call_writes_a_new_report_from_a_live_read_and_prints_the_block(
    world, live_box, capsys
):  # noqa: F811
    code, out = status(live_box, capsys)
    assert (
        code == 0 and out.rstrip().endswith("```") and len(report_files(live_box)) == 1
    )
    first = report_files(live_box)[0].read_text(encoding="utf-8")
    for heading in (
        "# Status of run",
        "## Where it resumes",
        "## End checks",
        "## Reviews",
        "## Approval",
        "## Live read",
        "## Waiting on a person",
    ):
        assert heading in first, heading
    assert (
        "stories read now" in first
        and "| Wave | End check holds | Note |" in first
        and "not built in this version" in first
    )
    assert (
        "No approval is recorded." in first
        and "No review round has been prepared." in first
    )
    code, out = status(live_box, capsys)
    code, out2 = status(live_box, capsys)
    assert (
        len(report_files(live_box)) == 3
        and len({f.name for f in report_files(live_box)}) == 3
    )  # a new file per call, even in the same second
    assert (
        report_files(live_box)[0].read_text(encoding="utf-8") == first
    )  # an earlier report is never rewritten


def test_the_report_and_the_block_hold_no_wide_dash_and_no_bare_issue_number(
    world, live_box, capsys
):  # noqa: F811
    world.issues["sample-org/web"][0] = issue(
        12, ["lou-sample"], title=f"Fix the total {EM} see #99 and PR 7"
    )
    code, out = status(live_box, capsys)
    report = report_files(live_box)[0].read_text(encoding="utf-8")
    assert code == 0
    for text in (report, out):
        assert render.problems(text) == [], render.problems(text)
        assert EM not in text and EN not in text


def test_a_live_read_that_fails_is_said_in_the_report_and_the_report_is_still_written(
    world, live_box, capsys, monkeypatch
):  # noqa: F811
    def broken(*a, **k):
        raise closeout.ghmod.GhError(
            "E-ITER-GH-READ", "a GitHub read failed 3 times: gh api (HTTP 500)", 3
        )

    monkeypatch.setattr(closeout.live, "read", broken)
    code, out = status(live_box, capsys)
    assert code == 0 and "The live read failed:" in report_files(live_box)[0].read_text(
        encoding="utf-8"
    )


def test_a_run_without_the_plan_files_says_there_is_no_live_read(
    world, live_box, capsys
):  # noqa: F811
    live_box.p("plan", "assignment.tsv").unlink()
    code, out = status(live_box, capsys)
    assert (
        code == 0
        and "No live read: the plan files it compares with are not built yet."
        in report_files(live_box)[0].read_text(encoding="utf-8")
    )


def test_status_says_where_the_run_resumes_and_what_waits_on_a_person(
    world, live_box, capsys
):  # noqa: F811
    code, out = status(live_box, capsys)
    report = report_files(live_box)[0].read_text(encoding="utf-8")
    wave, reason = state.next_wave(live_box)
    assert f"Resume at wave {wave} ({reason})." in report
    assert "wave 8 is not built" in report and "wave 12 is not built" in report
    assert "wave 11 is not built" not in report
