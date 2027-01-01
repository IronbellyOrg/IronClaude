"""Tests for the report renderer (Task 14). Every study here is synthetic: invented case ids,
option texts, picks, rationales and judge reasons; no owner text. The planted sentences below
are invented text used to prove what the public report leaves out."""

from __future__ import annotations

import ast
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import pytest
from click.testing import CliRunner

sys.path.insert(0, str(Path(__file__).resolve().parent / "fixtures"))

import synthetic_study as syn  # noqa: E402

from superclaude.cli.main import main  # noqa: E402
from superclaude.cli.review.decide.eval import report, score, stats  # noqa: E402

NOW = "2026-02-02T00:00:00Z"
V0, PANEL = "v0-t1b", "panel-small3"
PLANT_REASON = "PLANTED-REASON the invented queue is full of invented items."
PLANT_RATIONALE = (
    "PLANTED-RATIONALE the invented arm preferred the invented small queue."
)
LIMITS_SHA256 = "b1afad7516d4a6c4e4335d59f44acc936e56b581054bda5aff2a0594d0ef4c7d"
LIMITS_N16_SHA256 = "2cdc903199a38f952a5b1d8ed8573b73ad95c9a5c7637722d74c135db5dafe46"
LIMITS_N15_SHA256 = "9817936c371ce30b43f6b4595b5551d4a46fd9ae87c145f35ae5d2a394658594"
TRACK_A = Path(__file__).resolve().parents[4] / ".dev/issues/917/tracks/track-a"
REQUIREMENTS = TRACK_A / "merged-requirements.md"
SIX_CASE_N = 6  # the shared synthetic study has six cases; its text is the n = 30 text
COST_WORDS = re.compile(
    r"(?i)\b(cost|costs|price|prices|dollars?|budget|expensive|spend)\b"
)


def build(root: Path, *, reversed_cases=(), recommended=None):
    """A scored synthetic study. Returns (private root, committed folder, public scores, private scores).

    v0-t1b: c01 agrees with the owner (o3); c02 better; c03 worse; c04 equal; c05 unknown;
    c06 agrees once then two failed rows. panel-small3 varies its pick on c03 and c05."""
    picks: dict = {}
    for r in (1, 2, 3):
        for n, pick in ((1, "o3"), (2, "o1"), (3, "o2"), (4, "o1"), (5, "o1")):
            picks[(V0, n, r)] = pick
        for n, pick in ((1, "o3"), (2, "o3"), (4, "o2"), (6, "o3")):
            picks[(PANEL, n, r)] = pick
    picks[(V0, 6, 1)] = "o3"
    picks.update({(PANEL, 3, 1): "o1", (PANEL, 3, 2): "o1", (PANEL, 3, 3): "o2"})
    picks.update({(PANEL, 5, 1): "o2", (PANEL, 5, 2): "o2", (PANEL, 5, 3): "o3"})
    study = syn.make_study(
        root / "private",
        n_cases=6,
        picks=picks,
        arms=(V0, PANEL),
        cell_options={
            (V0, 6, 2): {"failed": True},
            (V0, 6, 3): {"failed": True},
            (V0, 1, 2): {"state": "complete-invalid"},
            (V0, 1, 3): {"state": "complete-invalid"},
        },
        verdicts={
            (2, "o1-vs-o3"): syn.agree("o1"),
            (3, "o2-vs-o3"): syn.agree("o3"),
            (3, "o1-vs-o3"): syn.agree("equal"),
            (3, "o1-vs-o2"): syn.agree("o1"),
            (4, "o1-vs-o3"): syn.agree("equal"),
            (4, "o2-vs-o3"): syn.agree("o3"),
            (4, "o1-vs-o2"): syn.agree("o2"),
            (5, "o1-vs-o3"): {"J1": ("unjudged", "unjudged"), "J2": ("equal", "equal")},
            (5, "o2-vs-o3"): syn.agree("o2"),
            (5, "o1-vs-o2"): syn.agree("equal"),
        },
        reversed_cases=reversed_cases,
        recommended=recommended,
    )
    # Plant one reason and one rationale (invented) where the private summary must show them.
    syn.write_json(
        study / "judgments/c02/o1-vs-o3/J1-1/verdict.json",
        {
            "freeze_root": syn.FREEZE_ROOT,
            "verdict": "o1",
            "decisive_factor": "planted factor",
            "reason": PLANT_REASON,
        },
    )
    result = study / f"runs/{V0}/c02/run-1/out/result.json"
    obj = json.loads(result.read_text(encoding="utf-8"))
    obj["decisions"][0]["rationale"] = PLANT_RATIONALE
    syn.write_json(result, obj)
    committed = root / "committed"
    committed.mkdir()
    public = score.score_study(
        study,
        syn.FREEZE_ROOT,
        calibration_passed=True,
        isolation_ok=True,
        public_dir=committed,
        plan=syn.PLAN,
        now=NOW,
    )
    private = json.loads(
        (study / "scores/scores-private.json").read_text(encoding="utf-8")
    )
    return study, committed, public, private


@pytest.fixture
def scored(tmp_path):
    return build(tmp_path)


@pytest.fixture(autouse=True)
def six_case_study_uses_the_n30_text(monkeypatch):
    """The shared study has n 6, which has no text file: it reads the n = 30 file. Every other
    n goes to the real resolver."""
    real = report.limits_file
    monkeypatch.setattr(
        report,
        "limits_file",
        lambda n: real(report.LIMITS_BASE_N if n == SIX_CASE_N else n),
    )


def with_n(root: Path, n: int, *, range_flag: bool = False):
    """A scored synthetic study whose public scores.json says `n` cases (and, on request, flags
    every arm's stability range). Returns (private root, committed folder)."""
    root.mkdir()
    study, committed, _, _ = build(root)
    path = committed / "scores/scores.json"
    obj = json.loads(path.read_text(encoding="utf-8"))
    obj["n"] = n
    if range_flag:
        for arm in obj["arms"]:
            arm["stability"]["range_exceeds_flag"] = True
    path.write_text(json.dumps(obj), encoding="utf-8")
    return study, committed


def outputs(study: Path, committed: Path) -> dict[str, str]:
    """Every report file by name, after rendering."""
    paths = report.render_study(study, committed)
    return {p.name: p.read_text(encoding="utf-8") for p in paths}


def arm_of(public, arm_id):
    (found,) = [a for a in public["arms"] if a["arm_id"] == arm_id]
    return found


# ---------------------------------------------------------------- what is written


def test_writes_the_report_each_summary_and_the_public_report(scored):
    study, committed, public, _ = scored
    got = report.render_study(study, committed)
    assert [p.name for p in got] == [
        "report.md",
        f"summary-{PANEL}.md",
        f"summary-{V0}.md",
        "report-public.md",
    ]
    assert (study / "report.md").is_file() and (study / f"summary-{V0}.md").is_file()
    assert (committed / "report-public.md").is_file()
    assert not (study / "report-public.md").exists()
    assert not (committed / "report.md").exists()


def test_a_symlink_planted_at_a_report_path_is_replaced_not_followed(scored, tmp_path):
    study, committed, _, _ = scored
    target = tmp_path / "elsewhere.txt"
    target.write_text("untouched", encoding="utf-8")
    (committed / "report-public.md").symlink_to(target)
    (study / "report.md.tmp").symlink_to(target)  # a planted temporary name too
    report.render_study(study, committed)
    assert target.read_text(encoding="utf-8") == "untouched"
    for planted in (committed / "report-public.md", study / "report.md"):
        assert planted.is_file() and not planted.is_symlink()
    # each write has its own temporary file, and none is left behind
    assert not [p for p in committed.iterdir() if p.name.endswith(".tmp")]
    assert [p.name for p in study.iterdir() if p.name.endswith(".tmp")] == [
        "report.md.tmp"
    ]


# ---------------------------------------------------------------- the limits text (AC-A-18)


def test_limits_data_file_is_pinned_and_matches_the_requirements():
    raw = (report.DATA_DIR / report.LIMITS_FILE).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == LIMITS_SHA256
    if not REQUIREMENTS.is_file():
        pytest.skip("the requirements file is not in this checkout")
    text = REQUIREMENTS.read_text(encoding="utf-8")
    start = text.index("**It can show:**")
    end = text.index("<!-- Source", start)
    assert report.limits_text(30) == text[start:end].rstrip("\n")


def test_every_report_prints_the_limits_text_verbatim(scored):
    study, committed, _, _ = scored
    text = report.limits_text(SIX_CASE_N)
    assert text == report.limits_text(30)
    assert "**Too small to call:**" in text and "Equivalence." in text
    for name, body in outputs(study, committed).items():
        assert f"## {report.limits_heading(SIX_CASE_N)}\n\n{text}\n" in body, name
        assert "Minimum significant split of each comparison" in body, name


def test_each_comparison_prints_its_minimum_significant_split(scored):
    study, committed, public, _ = scored
    (comp,) = public["comparisons"]
    body = outputs(study, committed)["report.md"]
    total = comp["k_plus"] + comp["k_minus"]
    assert f"- {PANEL} against {V0}: k+ + k- = {total}; smallest split" in body
    for line in score.comparison_lines(comp):
        assert f"- {line}" in body
    assert score.COVERAGE_LINE in body


def test_the_mandated_line_ends_every_report_and_no_word_equivalent_appears(scored):
    study, committed, _, _ = scored
    for name, body in outputs(study, committed).items():
        assert body.rstrip("\n").endswith(score.NOT_EQUIVALENCE_LINE), name
        assert not re.search(r"(?i)equivalent", body), name


def test_no_cost_warning_in_any_output(scored):
    study, committed, _, _ = scored
    for name, body in outputs(study, committed).items():
        # The verbatim section 10 text says tokens and time "are reported, not weighed".
        assert not COST_WORDS.search(
            body.replace(report.limits_text(SIX_CASE_N), "")
        ), name


# ---------------------------------------------------------------- the limits text by n


def n16_text() -> str:
    return report.limits_text(16)


def test_resolver_names_the_file_for_each_n():
    assert report.LIMITS_FILE == "limits-text.md"
    assert report.limits_file(30) == "limits-text.md"
    assert report.limits_file(16) == "limits-text-n16.md"
    assert report.limits_file(20) is None
    assert report.limits_heading(16) == "What the eval can and cannot show at n = 16"
    assert report.limits_heading(30) == "What the eval can and cannot show at n = 30"
    with pytest.raises(report.ReportError) as info:
        report.limits_text(20)
    assert info.value.code == "E-NO-LIMITS-TEXT"


def test_n16_limits_file_is_pinned():
    raw = (report.DATA_DIR / "limits-text-n16.md").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == LIMITS_N16_SHA256


def test_every_packaged_n_text_equals_its_section_10_file():
    found = sorted(report.DATA_DIR.glob("limits-text-n*.md"))
    assert found, "no limits-text-n<n>.md in data/"
    if not TRACK_A.is_dir():
        pytest.skip("the track-a folder is not in this checkout")
    for path in found:
        m = re.fullmatch(r"limits-text-n(\d+)\.md", path.name)
        assert m, path.name
        source = TRACK_A / f"section-10-n{m.group(1)}.md"
        assert source.is_file(), source.name
        assert path.read_bytes() == source.read_bytes(), path.name


def test_n16_text_figures_are_recomputed_with_the_stats_module():
    text = n16_text()
    lo, hi = stats.wilson(8, 16)
    assert f"is about ±{(hi - lo) / 2:.2f} at 8 of 16 ({lo:.2f} to {hi:.2f})" in text
    lo, hi = stats.wilson(11, 16)
    assert f"the interval for 11 of 16 is {lo:.2f} to {hi:.2f};" in text
    assert (
        "(0.28 to 0.72)" in text and "0.44 to 0.86" in text
    )  # the values as computed above
    assert f"under about 0.20 ({round(0.20 * 16)} cases of 16);" in text
    # The minimum significant split by discordant total, 6 to 16, and the floor of 6.
    assert stats.min_split(5) is None
    splits = [stats.min_split(total) for total in range(6, 17)]
    assert all(s is not None for s in splits)
    parts = [f"{a}-{b}" for a, b in splits]
    assert parts == [
        "6-0",
        "7-0",
        "8-0",
        "8-1",
        "9-1",
        "10-1",
        "10-2",
        "11-2",
        "12-2",
        "12-3",
        "13-3",
    ]
    assert (
        "by discordant total from 6 to 16, is "
        + ", ".join(parts[:-1])
        + " and "
        + parts[-1]
        in text
    )
    assert "needs at least 6 discordant cases" in text
    # The sign-test sentences that do not depend on n are kept, and their figures hold.
    for a, b in ((6, 0), (8, 1), (9, 1), (7, 1), (10, 2)):
        assert f"p = {stats.sign_test(a, b):.3f}" in text, (a, b)


def test_n16_text_differs_from_the_n30_text_only_in_the_two_n_dependent_lines():
    old, new = report.limits_text(30).split("\n"), n16_text().split("\n")
    assert len(old) == len(new)
    changed = [i for i, (a, b) in enumerate(zip(old, new, strict=True)) if a != b]
    assert changed == [
        7,
        20,
    ]  # the "Equivalence." bullet and the "Too small to call" line
    for line in new:
        assert "n = 30" not in line and "of 30" not in line
    # Every sentence of the changed lines that does not depend on n is kept word for word.
    for sentence in (
        "A 7 to 1 split gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039.",
        "two arms 2 or 3 cases apart cannot be told apart.",
        "any `b`, `w`, `e` rate when the repeat's differing count is below 10 (counts only, FR-A-073);",
    ):
        assert sentence in n16_text()


def test_n15_limits_file_is_pinned_and_served():
    raw = (report.DATA_DIR / "limits-text-n15.md").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == LIMITS_N15_SHA256
    assert report.limits_file(15) == "limits-text-n15.md"
    assert report.limits_heading(15) == "What the eval can and cannot show at n = 15"


def test_n15_text_figures_are_recomputed_with_the_stats_module():
    text = report.limits_text(15)
    lo, hi = stats.wilson(8, 15)
    assert f"is about ±{(hi - lo) / 2:.2f} at 8 of 15 ({lo:.2f} to {hi:.2f})" in text
    lo, hi = stats.wilson(10, 15)
    assert f"the interval for 10 of 15 is {lo:.2f} to {hi:.2f};" in text
    assert f"under about 0.20 ({round(0.20 * 15)} cases of 15);" in text
    assert stats.min_split(5) is None
    parts = [f"{a}-{b}" for a, b in (stats.min_split(total) for total in range(6, 16))]
    assert parts == [
        "6-0",
        "7-0",
        "8-0",
        "8-1",
        "9-1",
        "10-1",
        "10-2",
        "11-2",
        "12-2",
        "12-3",
    ]
    assert (
        "by discordant total from 6 to 15, is "
        + ", ".join(parts[:-1])
        + " and "
        + parts[-1]
        in text
    )
    assert "needs at least 6 discordant cases" in text


def test_n15_text_differs_from_the_n30_text_only_in_the_two_n_dependent_lines():
    old, new = report.limits_text(30).split("\n"), report.limits_text(15).split("\n")
    assert len(old) == len(new)
    assert [i for i, (a, b) in enumerate(zip(old, new, strict=True)) if a != b] == [
        7,
        20,
    ]
    for line in new:
        assert "n = 30" not in line and "of 30" not in line and "n = 16" not in line


def test_n16_study_reports_the_n16_text_under_the_n16_heading(tmp_path):
    study, committed = with_n(tmp_path / "s16", 16)
    text = n16_text()
    body = outputs(study, committed)
    assert sorted(body) == [
        "report-public.md",
        "report.md",
        f"summary-{PANEL}.md",
        f"summary-{V0}.md",
    ]
    for name, text_of in body.items():
        assert (
            f"## What the eval can and cannot show at n = 16\n\n{text}\n" in text_of
        ), name
        assert "at n = 30" not in text_of and "(6 cases of 30)" not in text_of, name
        assert not COST_WORDS.search(text_of.replace(text, "")), name


def test_n30_study_reports_the_old_text(tmp_path):
    study, committed = with_n(tmp_path / "s30", 30)
    text = report.limits_text(30)
    for name, text_of in outputs(study, committed).items():
        assert (
            f"## What the eval can and cannot show at n = 30\n\n{text}\n" in text_of
        ), name
        assert "n = 16" not in text_of, name


def test_n20_study_has_no_text_and_exits_1_with_a_code(tmp_path, capsys):
    study, committed = with_n(tmp_path / "s20", 20)
    assert run_main("--study", str(study), "--public-dir", str(committed)) == 1
    assert "E-NO-LIMITS-TEXT" in capsys.readouterr().err
    assert (
        not (study / "report.md").exists()
        and not (committed / "report-public.md").exists()
    )


def test_a_temporary_data_folder_with_an_n13_text_serves_n13(tmp_path, monkeypatch):
    data = tmp_path / "data"
    data.mkdir()
    invented = "**It can show:**\n- An invented limits text for thirteen cases.\n"
    (data / "limits-text-n13.md").write_text(invented, encoding="utf-8")
    monkeypatch.setattr(report, "DATA_DIR", data)
    assert (
        report.limits_file(13) == "limits-text-n13.md"
        and report.limits_file(16) is None
    )
    study, committed = with_n(tmp_path / "s13", 13)
    for name, body in outputs(study, committed).items():
        heading = "## What the eval can and cannot show at n = 13"
        assert f"{heading}\n\n{invented.rstrip()}\n" in body, name


@pytest.mark.parametrize(("n", "cases"), [(30, 6), (16, 3), (15, 3)])
def test_the_range_sentence_gives_the_case_count_of_the_studys_n(tmp_path, n, cases):
    study, committed = with_n(tmp_path / f"r{n}", n, range_flag=True)
    sentence = (
        f"  - The range exceeds 0.20 ({cases} cases): differences between this arm and any "
        "other below that size cannot be called."
    )
    out = outputs(study, committed)
    assert out["report.md"].count(sentence) == 2  # one per arm
    assert out[f"summary-{V0}.md"].count(sentence) == 1
    assert out["report-public.md"].count(sentence) == 2
    assert out["report.md"].count("The range exceeds") == 2


# ---------------------------------------------------------------- freeze_root (M10)


def test_every_output_records_the_scores_file_freeze_root(scored):
    study, committed, public, _ = scored
    root = json.loads((committed / "scores/scores.json").read_text())["freeze_root"]
    assert root == public["freeze_root"] == syn.FREEZE_ROOT
    for name, body in outputs(study, committed).items():
        assert f"freeze_root: {root}" in body, name


# ---------------------------------------------------------------- what the public side leaves out


def test_public_report_has_no_planted_text_option_text_or_reason(scored):
    study, committed, _, _ = scored
    body = outputs(study, committed)["report-public.md"]
    for needle in (
        PLANT_REASON,
        PLANT_RATIONALE,
        "planted factor",
        "Synthetic",  # invented owner words, rationales, reasons, excerpts
        "synthetic factor",
        "queue",  # option and excerpt text
        "decisive factor",
        "Judge J1, order",
        "Differing cases",
    ):
        assert needle not in body, needle


def test_private_summary_shows_the_reason_and_then_the_rationale_after_the_verdict(
    scored,
):
    study, committed, _, private = scored
    body = outputs(study, committed)[f"summary-{V0}.md"]
    assert PLANT_REASON in body and PLANT_RATIONALE in body
    assert "decisive factor: planted factor" in body
    block = body[body.index("### c02") : body.index("### c03")]
    assert "Owner's pick: o3" in block
    assert (
        "arm's pick o1" in block
        and "combined verdict o1 (outcome for the arm: better)" in block
    )
    assert (
        block.index("combined verdict")
        < block.index(PLANT_REASON)
        < block.index("The arm's own rationale, after the verdict")
        < block.index(PLANT_RATIONALE)
    )
    assert private["cases"]["c02"]["human_option_id"] == "o3"
    # An agreeing case is not a differing case; a failed row is listed as failed.
    assert "### c01" not in body
    assert "none (failed row)" in body


def test_committed_scores_copy_keeps_only_opaque_case_ids(scored):
    _, committed, _, _ = scored
    raw = (committed / "scores/scores.json").read_text(encoding="utf-8")
    ids: list[str] = []

    def walk(node):
        if isinstance(node, dict):
            ids.extend(v for k, v in node.items() if k == "case_id")
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    walk(json.loads(raw))
    assert ids and all(re.fullmatch(r"c[0-9]{2}", i) for i in ids)
    for needle in (PLANT_REASON, PLANT_RATIONALE, "Synthetic", "queue", "owner words"):
        assert needle not in raw
    assert not (committed / "scores/scores-private.json").exists()


# ---------------------------------------------------------------- per-arm items (M11) and stability (GAP-3)


def test_per_arm_items_render_from_the_scores_file(scored):
    study, committed, public, private = scored
    out = outputs(study, committed)
    for arm in public["arms"]:
        q, bwe, inv = arm["q"], arm["bwe"], arm["invalid"]
        cells = [r for r in private["rows"] if r["arm_id"] == arm["arm_id"]]
        wanted = [
            f"### Arm {arm['arm_id']}",
            f"- Q (not-worse rate): {q['value']:.3f}; 95 percent bootstrap interval "
            f"{q['boot_lo']:.3f} to {q['boot_hi']:.3f}",
            f"{q['unknown_lo']:.3f} to {q['unknown_hi']:.3f}",
            f"- Agreement with the owner: mean {arm['agreement']['mean']:.3f}",
            f"- Differing calls: better {bwe['b']}, worse {bwe['w']}, equal {bwe['e']}, "
            f"unknown {bwe['u']} (differing {bwe['differing']})",
            f"- Failed rows: {arm['failed']}",
            f"- INVALID: cases {inv['cases']}, calls {inv['calls']}, substitution rate "
            f"{inv['substitution_rate']:.3f}, timeouts {inv['timeouts']}",
            f"- Calls recorded: {len(cells)} (arm, case, repeat) cells",
            f"- Valid cases: {arm['valid_cases']}",
        ]
        for name in ("report.md", "report-public.md"):
            for item in wanted:
                assert item in out[name], (name, item)
        summary = out[f"summary-{arm['arm_id']}.md"]
        for item in wanted[1:]:
            assert item in summary.replace("### Arm", "## Arm"), item
    v0 = arm_of(public, V0)
    assert v0["failed"] == 2 and v0["bwe"]["b"] == 3
    assert (
        v0["valid_cases"] == 5
        and v0["invalid"]["cases"] == 1
        and v0["invalid"]["calls"] == 2
    )
    assert "counts only (fewer than 10 differing calls)" in out["report.md"]
    judges = public["judges"]
    for name in ("J1", "J2"):
        j = judges[name]
        assert (
            f"- {name}: position-flip rate {j['flip_rate']:.3f}; equal share {j['equal_share']:.3f}"
            in out["report-public.md"]
        )
    assert (
        f"- Combined equal share: {judges['combined_equal_share']:.3f}"
        in out["report.md"]
    )


def expected_all_agree(private, arm_id):
    """Recomputed from the private rows: valid cases whose valid repeats hold no failed row
    and one single pick."""
    by_case: dict[str, list] = {}
    for r in private["rows"]:
        if r["arm_id"] == arm_id and r["valid"]:
            by_case.setdefault(r["case_id"], []).append(r)
    valid = [c for c, rows in by_case.items() if len(rows) >= 2]
    agree = [
        c
        for c in valid
        if not any(r["failed"] for r in by_case[c])
        and len({r["pick_option_id"] for r in by_case[c]}) == 1
    ]
    return len(agree), len(valid)


@pytest.mark.parametrize(("arm_id", "agree", "valid"), [(V0, 4, 5), (PANEL, 4, 6)])
def test_all_repeats_agree_share_is_present_and_correct(scored, arm_id, agree, valid):
    study, committed, _, private = scored
    assert expected_all_agree(private, arm_id) == (agree, valid)
    line = f"- All repeats agree: {agree} of {valid} valid cases (share {agree / valid:.3f})"
    out = outputs(study, committed)
    for name in ("report.md", f"summary-{arm_id}.md", "report-public.md"):
        assert line in out[name], name
    assert "Stability range: per-repeat agreement" in out["report.md"]


def test_range_flag_line_appears_only_when_the_score_file_flags_it(scored):
    study, committed, public, _ = scored
    body = outputs(study, committed)["report.md"]
    flagged = [a for a in public["arms"] if a["stability"]["range_exceeds_flag"]]
    marker = "cannot be called."
    assert body.count(marker) == len(flagged)


# ---------------------------------------------------------------- later reversed and the recommendation


def test_later_reversed_and_recommendation_sections_render_from_the_private_file(
    tmp_path,
):
    study, committed, public, private = build(
        tmp_path, reversed_cases=(2, 3), recommended={1: "o3", 2: "o1", 4: "o3"}
    )
    out = outputs(study, committed)
    rec = private["recommendation"]
    assert (rec["cases_with_recommendation"], rec["owner_followed"]) == (3, 2)
    for name in ("report.md", "report-public.md"):
        body = out[name]
        assert "The owner followed it in 2 of 3 cases that had one." in body
        for arm, rate in rec["arms"].items():
            assert (
                f"- {arm} matched it: {rate['k']} of {rate['n']} ({rate['value']:.3f}"
            ) in body
        for arm, res in private["later_reversed"].items():
            assert res["cases"] == ["c02", "c03"] and res["calls"] == 6
            assert f"- {arm}: 2 case(s), 6 call(s);" in body
            assert f"Q on these calls {res['q']:.3f}" in body
    assert "cases c02, c03" in out["report.md"]
    assert "cases c02, c03" not in out["report-public.md"]


def test_a_study_without_later_reversed_cases_says_zero_cases(scored):
    study, committed, _, _ = scored
    assert "- v0-t1b: 0 case(s), 0 call(s);" in outputs(study, committed)["report.md"]


# ---------------------------------------------------------------- determinism


def test_same_inputs_give_the_same_bytes(scored):
    study, committed, _, _ = scored
    first = {p.name: p.read_bytes() for p in report.render_study(study, committed)}
    for p in list(study.glob("report.md")) + list(study.glob("summary-*.md")):
        p.unlink()
    (committed / "report-public.md").unlink()
    second = {p.name: p.read_bytes() for p in report.render_study(study, committed)}
    assert first == second


# ---------------------------------------------------------------- the entry: refusals and exits


def run_main(*args: str) -> int:
    with pytest.raises(SystemExit) as info:
        report.report_main(list(args))
    return info.value.code


def test_report_main_writes_and_exits_0(scored, capsys):
    study, committed, _, _ = scored
    assert run_main("--study", str(study), "--public-dir", str(committed)) == 0
    printed = capsys.readouterr().out.split()
    assert printed[-1] == str(committed / "report-public.md")
    assert (study / "report.md").is_file()


def test_the_click_group_routes_report_to_report_main(scored):
    study, committed, _, _ = scored
    result = CliRunner().invoke(
        main,
        [
            "review",
            "decide",
            "eval",
            "report",
            "--study",
            str(study),
            "--public-dir",
            str(committed),
        ],
    )
    assert result.exit_code == 0, result.output
    assert (committed / "report-public.md").is_file()


def test_usage_error_exits_2(capsys):
    assert run_main() == 2


def test_missing_scores_file_exits_1_with_a_code(tmp_path, capsys):
    study = tmp_path / "empty"
    study.mkdir()
    assert run_main("--study", str(study)) == 1
    assert "E-NO-SCORES" in capsys.readouterr().err


def test_missing_private_scores_file_exits_1(scored, capsys):
    study, committed, _, _ = scored
    (study / "scores/scores-private.json").unlink()
    assert run_main("--study", str(study), "--public-dir", str(committed)) == 1
    assert "E-NO-SCORES" in capsys.readouterr().err


@pytest.mark.parametrize("which", ["public", "private"])
def test_missing_freeze_root_exits_1(scored, capsys, which):
    study, committed, _, _ = scored
    path = (
        committed / "scores/scores.json"
        if which == "public"
        else study / "scores/scores-private.json"
    )
    obj = json.loads(path.read_text())
    del obj["freeze_root"]
    path.write_text(json.dumps(obj))
    assert run_main("--study", str(study), "--public-dir", str(committed)) == 1
    assert "E-NO-FREEZE-ROOT" in capsys.readouterr().err
    assert not (study / "report.md").exists()


def test_scores_files_with_different_freeze_roots_exit_1(scored, capsys):
    study, committed, _, _ = scored
    path = committed / "scores/scores.json"
    obj = json.loads(path.read_text())
    obj["freeze_root"] = "another-root"
    path.write_text(json.dumps(obj))
    assert run_main("--study", str(study), "--public-dir", str(committed)) == 1
    assert "E-FREEZE-ROOT" in capsys.readouterr().err


def test_a_pilot_scores_file_is_refused(scored, capsys):
    study, committed, _, _ = scored
    path = committed / "scores/scores.json"
    obj = json.loads(path.read_text())
    obj["pilot"] = True
    path.write_text(json.dumps(obj))
    assert run_main("--study", str(study), "--public-dir", str(committed)) == 1
    assert "E-PILOT" in capsys.readouterr().err


def test_the_private_root_inside_a_checkout_is_refused(tmp_path, capsys):
    repo = tmp_path / "repo"
    (repo / ".git").mkdir(parents=True)
    study = repo / "study"
    study.mkdir()
    assert run_main("--study", str(study)) == 1
    assert "E-PRIVATE-ROOT" in capsys.readouterr().err


def test_the_public_report_may_be_written_into_a_checkout(tmp_path):
    study, committed, _, _ = build(tmp_path)
    (
        committed / ".git"
    ).mkdir()  # the committed folder is part of a checkout: no guard on it
    assert run_main("--study", str(study), "--public-dir", str(committed)) == 0
    assert (committed / "report-public.md").is_file()
    assert (
        not list(committed.glob("summary-*")) and not (committed / "report.md").exists()
    )


# ---------------------------------------------------------------- keys and layers


def test_report_never_needs_the_key_folder(tmp_path):
    study, committed, _, _ = build(tmp_path)
    shutil.rmtree(study / "keys")
    shutil.rmtree(study / "cases")
    assert run_main("--study", str(study), "--public-dir", str(committed)) == 0


def test_report_module_names_no_key_folder_and_imports_no_live_module():
    source = Path(report.__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    assert not any(
        isinstance(n, ast.Constant) and n.value == "keys" for n in ast.walk(tree)
    )
    assert not any(
        isinstance(n, ast.Name) and n.id == "KEYS_DIRNAME" for n in ast.walk(tree)
    )
    pkg = "superclaude.cli.review.decide.eval"
    banned = {
        f"{pkg}.{m}"
        for m in (
            "runner",
            "runner_env",
            "runner_supervisor",
            "runner_decide",
            "runner_judge",
            "evidence",
            "proxy",
            "case_audit",
        )
    } | {"superclaude.cli.pipeline.process", "subprocess"}
    seen: set[str] = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            seen.update(a.name for a in n.names)
        elif isinstance(n, ast.ImportFrom):
            assert n.level == 0, "a relative import"
            seen.add(n.module or "")
            seen.update(f"{n.module}.{a.name}" for a in n.names)
    assert not seen & banned
