"""Cross-caller check (issue 1009, RP-12): spec-panel and the reflect panel engine share one review kernel.

Owner decision d5 (2026-12-02): both callers resolve the template ``wonsol``. The reflect shadow's
``reflect-pre`` difference is an RP-10 matter, not this test's. Each caller's resolve command is read out of
that caller's own instruction file, so editing either file changes the result, then run through the real CLI.

Legs that need code that is not built yet are skipped with the issue that builds it:
issue 1007 (RP-10, the reflect ``panel`` engine) and issue 1002 (RP-5, the shared finding model and grading).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review import findings as fnd
from superclaude.cli.review import findings_v2 as fv2

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).parent / "fixtures"
SPEC_PANEL_PROMPT = (
    ROOT / "src/superclaude/rules/prompts/document_review_loop_prompts.md"
)
REFLECT_SKILL = ROOT / "src/superclaude/skills/sc-reflect-protocol/SKILL.md"
WORKFLOW_SKILL = ROOT / "src/superclaude/skills/sc-workflow-protocol/SKILL.md"

RUN_ID = "cross-caller-1009"
EXPECTED_TEMPLATE = "wonsol"  # owner decision d5
_RESOLVE = re.compile(r"`superclaude review panel resolve ([^`]+)`")


def run(*args):
    return CliRunner().invoke(main, list(args))


@pytest.fixture(autouse=True)
def _isolated(tmp_path, monkeypatch):
    """Nothing on this machine can change what a resolve command returns."""
    for name in (
        "SUPERCLAUDE_REVIEW_ENV",
        "T3Model01",
        "SUPERCLAUDE_REVIEW_PANEL",
        "SUPERCLAUDE_REVIEW_TIERS",
    ):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.chdir(tmp_path)


def _resolve_args(text: str, where: str) -> list[str]:
    """The arguments of the first ``superclaude review panel resolve`` command in ``text``, with fixed values."""
    found = _RESOLVE.search(text)
    assert found, f"no `superclaude review panel resolve ...` command found in {where}"
    raw = found.group(1)
    raw = re.sub(
        r"--hard-exclude-class <[^>]+>", "", raw
    )  # the skill omits it when the executor class is unknown
    raw = raw.replace("<first or re-review>", "first").replace("<loop id>", RUN_ID)
    raw = raw.replace("<reflect run id>", RUN_ID)
    assert "<" not in raw, (
        f"an unfilled placeholder is left in the command from {where}: {raw}"
    )
    return raw.split()


def _resolve(args: list[str]) -> dict:
    res = run("review", "panel", "resolve", *args)
    assert res.exit_code == 0, res.output
    return json.loads(res.output)


def _flags(args: list[str]) -> list[str]:
    """The option names of a command, without values (the run id differs between callers)."""
    return sorted(a for a in args if a.startswith("--"))


def _spec_panel() -> tuple[list[str], dict]:
    args = _resolve_args(
        SPEC_PANEL_PROMPT.read_text(),
        "the spec-panel loop prompt, section 'Review panel'",
    )
    return args, _resolve(args)


def _reflect_panel_engine() -> tuple[list[str], dict]:
    text = REFLECT_SKILL.read_text()
    marker = "**Panel-mode steps"
    if marker not in text:
        pytest.skip(
            "waits for issue 1007 (RP-10, the reflect panel engine): the reflect skill has no "
            "'Panel-mode steps' block yet, only the shadow step"
        )
    block = text[text.index(marker) :]
    args = _resolve_args(block, "the reflect skill, 'Panel-mode steps' block")
    return args, _resolve(args)


def test_leg_a_spec_panel_resolves_the_owner_decided_template():
    args, out = _spec_panel()
    assert out["schema"] == "review-panel-resolution/1"
    assert out["template_id"] == EXPECTED_TEMPLATE, (
        f"spec-panel resolves {out['template_id']}, owner decision d5 says {EXPECTED_TEMPLATE}"
    )
    assert (
        "--template" not in args
    )  # it gets the packaged default through review-default.json


def test_leg_b_reflect_panel_engine_resolves_the_same_template():
    spec_args, spec = _spec_panel()
    reflect_args, reflect = _reflect_panel_engine()
    assert reflect["template_id"] == EXPECTED_TEMPLATE, (
        f"the reflect panel engine resolves {reflect['template_id']} but spec-panel resolves "
        f"{spec['template_id']}; owner decision d5 says both resolve {EXPECTED_TEMPLATE}"
    )
    assert reflect["template_sha256"] == spec["template_sha256"]
    assert reflect["tiers_sha256"] == spec["tiers_sha256"]
    assert reflect["schema"] == spec["schema"] == "review-panel-resolution/1"
    if _flags(reflect_args) == _flags(
        spec_args
    ):  # same flags: the reviewer lists must match
        assert reflect["reviewers"] == spec["reviewers"]


def test_a_missing_resolve_command_fails_with_a_clear_message():
    with pytest.raises(AssertionError, match="no `superclaude review panel resolve"):
        _resolve_args("text with no command in it", "a test text")


def test_the_reflect_resolve_command_can_be_read_and_run():
    """Mechanism check for leg B: the reflect skill's own resolve command is extracted, filled and runs.

    It reads the shadow step only to prove the extraction works; it does not read that step's template
    as a result (owner decision d5: that difference is an RP-10 matter).
    """
    block = REFLECT_SKILL.read_text().split("**Shadow-mode steps", 1)[1]
    out = _resolve(_resolve_args(block, "the reflect skill, 'Shadow-mode steps' block"))
    assert out["schema"] == "review-panel-resolution/1"
    assert out["template_id"] and out["template_sha256"]


# ---- leg C: both callers' findings reach the shared kernel through the parsers each caller really uses ----

COMMON_FIELDS = {"id", "severity", "blocking", "category", "refs", "claim"}
A_S1 = "The worker retries a failed delivery up to 8 times with exponential backoff"


def _v1_finding():
    return {
        "id": "F1",
        "severity": "CRITICAL",
        "blocking": True,
        "category": "contradiction",
        "anchor": A_S1,
        "refs": ["FR-3"],
        "claim": "wrong",
    }


def _v2_finding():
    return {
        "id": "F1",
        "severity": "CRITICAL",
        "blocking": True,
        "category": "contradiction",
        "refs": ["FR-3"],
        "claim": "wrong",
        "citations": [
            {"role": "plan", "path": "plan.md", "line_start": 10, "line_end": 12}
        ],
    }


def _report(info: str, finding: dict) -> str:
    block = f"```{info}\n{json.dumps(finding)}\n```\n"
    return f"review: 1 of 3\n\n## Findings block\n\n{block}\nverdict: FAIL\n"


def test_leg_c_both_formats_share_the_common_finding_fields():
    v1 = fnd.parse_block(_report("findings-v1", _v1_finding()))
    v2 = fv2.parse_block(_report("findings-v2", _v2_finding()))
    assert v1["ok"], v1["errors"]
    assert v2["ok"], v2["errors"]
    for parsed in (v1["findings"][0], v2["findings"][0]):
        assert COMMON_FIELDS <= set(parsed)
    assert {k: v1["findings"][0][k] for k in COMMON_FIELDS} == {
        k: v2["findings"][0][k] for k in COMMON_FIELDS
    }


def test_leg_c_spec_panel_report_merges_into_a_ledger(tmp_path):
    """The spec-panel route: the resolve command read from its prompt, then `review merge` into a ledger."""
    _, spec = _spec_panel()
    resolution = tmp_path / "panel.json"
    resolution.write_text(json.dumps(spec))
    doc = tmp_path / "spec.md"
    doc.write_text((FIXTURES / "seeded.md").read_text())
    args = ["review", "merge", "--ledger", str(tmp_path / "review" / "ledger.json")]
    args += ["--doc", str(doc), "--round", "1", "--resolution", str(resolution)]
    args += ["--out", str(tmp_path / "round1.md")]
    for reviewer in spec["reviewers"]:
        report = tmp_path / f"{reviewer['reviewer_id']}.md"
        report.write_text(_report("findings-v1", _v1_finding()))
        args += ["--report", f"{reviewer['reviewer_id']}={report}"]
    res = run(*args)
    assert res.exit_code == 0, res.output
    summary = json.loads(res.output)
    assert summary["verdict"] == "FAIL"
    assert all(summary["block_ok"].values())
    rows = json.loads((tmp_path / "review" / "ledger.json").read_text())["rows"]
    assert len(rows) == 1  # the same defect from every reviewer is one row
    assert rows[0]["lid"] == "L1" and rows[0]["anchor"] == A_S1
    assert rows[0]["status"] == "open" and rows[0]["blocking"] is True
    assert rows[0]["claim"] == "wrong" and rows[0]["refs"] == ["FR-3"]


def test_leg_c_reflect_report_parses_and_clusters(tmp_path):
    """The reflect route: findings-v2 through its own parser and `review cluster`, as reflect's shadow steps do.

    Reflect does not use `review merge`: that command reads findings-v1 only, so the joint merge of both
    callers into one ledger is a separate case that waits for issue 1002.
    """
    text = _report("findings-v2", _v2_finding())
    parsed = fv2.parse_block(text)
    assert parsed["ok"], parsed["errors"]
    cards = tmp_path / "cards"
    cards.mkdir()
    (cards / "reviewer-1.md").write_text(text)
    (tmp_path / "snapshot.yaml").write_text(
        "file_list:\n  - path: plan.md\n    sha256: abc\n"
    )
    res = run(
        "review", "cluster", str(cards),
        "--snapshot", str(tmp_path / "snapshot.yaml"), "--out", str(tmp_path / "out"),
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    data = json.loads((tmp_path / "out/panel/clusters.json").read_text())
    assert [c["state"] for c in data["cards"]] == ["complete"]
    members = [
        (m["reviewer_id"], m["id"]) for c in data["clusters"] for m in c["members"]
    ]
    assert members == [("reviewer-1", "F1")]


# ---- legs that wait for issue 1002 (RP-5, the shared finding model and grading statement) ----


def _wait_for_issue_1002(what: str):
    """Skip until RP-5 has put its grading statement on this branch (the marker for issue 1002)."""
    if not hasattr(fnd, "GRADING_STATEMENT"):
        pytest.skip(
            f"waits for issue 1002 (RP-5): {what}; GRADING_STATEMENT is not on this branch yet"
        )


def test_leg_c_joint_both_reports_merge_into_one_ledger(tmp_path):
    """Both callers' reports through `review merge` into one ledger (needs RP-5's shared finding model)."""
    _wait_for_issue_1002(
        "the joint merge of a findings-v1 and a findings-v2 report into one ledger"
    )
    _, spec = _spec_panel()
    ids = [r["reviewer_id"] for r in spec["reviewers"]]
    assert len(ids) >= 2
    resolution = tmp_path / "panel.json"
    resolution.write_text(json.dumps(spec))
    doc = tmp_path / "spec.md"
    doc.write_text((FIXTURES / "seeded.md").read_text())
    reports = {
        ids[0]: _report("findings-v1", _v1_finding()),
        ids[1]: _report("findings-v2", _v2_finding()),
    }
    args = ["review", "merge", "--ledger", str(tmp_path / "ledger.json")]
    args += ["--doc", str(doc), "--round", "1", "--resolution", str(resolution)]
    args += ["--out", str(tmp_path / "round1.md")]
    for rid, text in reports.items():
        path = tmp_path / f"{rid}.md"
        path.write_text(text)
        args += ["--report", f"{rid}={path}"]
    res = run(*args)
    assert res.exit_code == 0, res.output
    summary = json.loads(res.output)
    assert summary["verdict"] == "FAIL"
    assert all(summary["block_ok"].values()), summary["block_ok"]


def _v2_lines(*objs, assigned=None, observed=()):
    return fv2.parse_block(
        "## Findings block\n\n```findings-v2\n"
        + "\n".join(json.dumps(o) for o in objs)
        + "\n```\n",
        assigned_rows=assigned,
        observed_rows=observed,
    )


def _check_anchor_optional_when_citations_exist():
    assert _v2_lines(_v2_finding())["ok"]  # citations, no anchor
    no_evidence = {k: v for k, v in _v2_finding().items() if k != "citations"}
    assert not _v2_lines(no_evidence)["ok"]  # neither anchor nor citations


def _check_prior_lines_refused_inside_findings_v2():
    out = _v2_lines(_v2_finding(), {"prior": "F1", "status": "open"})
    assert not out["ok"]
    assert any("prior" in e["msg"] for e in out["errors"])


def _check_empty_block_needs_assigned_and_observed_rows():
    assert not _v2_lines()["ok"]  # no coverage slice assigned
    assert not _v2_lines(assigned=["R-1"], observed=[])["ok"]  # not fully observed
    assert _v2_lines(assigned=["R-1"], observed=["R-1"])["ok"]


def _check_reflect_category_makes_major_blocking():
    base = {**_v2_finding(), "severity": "MAJOR", "category": "missing-requirement"}
    base["reflect_category"] = "coverage"
    assert not _v2_lines({**base, "blocking": False})["ok"]
    assert _v2_lines({**base, "blocking": True})["ok"]


# rule -> (word its sentence in RP-5's grading statement must contain, check of the parser it applies to)
GRADING_CASES = {
    "anchor_optional_when_citations_exist": (
        "anchor",
        _check_anchor_optional_when_citations_exist,
    ),
    "prior_lines_refused_inside_findings_v2": (
        "prior",
        _check_prior_lines_refused_inside_findings_v2,
    ),
    "empty_v2_block_needs_assigned_and_observed_rows": (
        "coverage",
        _check_empty_block_needs_assigned_and_observed_rows,
    ),
    "reflect_category_makes_major_blocking": (
        "reflect_category",
        _check_reflect_category_makes_major_blocking,
    ),
}


@pytest.mark.parametrize("rule", sorted(GRADING_CASES))
def test_leg_d_grading_rule(rule):
    """Each case runs the parser its rule applies to (all four are findings-v2 rules today) and requires
    RP-5's grading statement to place the rule; this file defines no grading policy of its own."""
    _wait_for_issue_1002(f"grading rule {rule}")
    word, check = GRADING_CASES[rule]
    statement = fnd.GRADING_STATEMENT
    text = statement if isinstance(statement, str) else json.dumps(statement)
    assert word in text.lower(), (
        f"RP-5's grading statement does not place the rule {rule} (no {word!r} in it)"
    )
    check()


# ---- leg E: STATIC instruction-text check; it proves no agent follows the text ----


def test_leg_e_static_workflow_calls_reflect_with_defaults():
    """STATIC: checks instruction text only, not what an agent does (as tests/skills/test_spec_panel_review_loop.py).

    Owner answer D2-b: workflow keeps calling reflect with defaults and passes no engine flag, so issue 520
    item 4 stays recorded as not covered until reflect's default changes; revisit this test when it does.
    """
    workflow = WORKFLOW_SKILL.read_text()
    section = workflow.split("## Wave 4 — Reflect", 1)[1].split("## Wave 4R", 1)[0]
    assert "/sc:reflect --mode pre --spec" in section
    assert "--t2-engine" not in section
    reflect = REFLECT_SKILL.read_text()
    flag_line = next(
        line for line in reflect.splitlines() if line.startswith("- `--t2-engine")
    )
    assert "default `legacy`" in flag_line
