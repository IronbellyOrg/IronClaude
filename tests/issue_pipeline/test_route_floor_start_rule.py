"""The route floor reads the Project status and the spec evidence (issue 1101).

The start rule of the routing guide says where an issue starts. The claim-side route floor
only ever loosens for it: a status of Plan, a medium feature with evidence and a complex
feature with an official spec are exempt; no status word and no evidence word tightens it.
The tests import the production module; the default chains are read from ``refs/chains.md``.
"""

from __future__ import annotations

import itertools
import re
from pathlib import Path

import pytest

from superclaude.cli.issue_pipeline import route_floor as rf

ROOT = Path(__file__).resolve().parents[2]
CHAINS = ROOT / "src/superclaude/skills/sc-issue-protocol/refs/chains.md"

PLACEHOLDER = "<brainstorm dir>/design-spec.md"
WORKFLOW = f"/sc:workflow {PLACEHOLDER} --depth standard --handoff none"
IMPLEMENT = "/sc:implement <plan path>"
STAGE_PROMPT = "Launch prompt\nStage: plan. Write the plan only.\nLevel: worktree\n"


def summary(
    kind: str | None,
    complexity: str | None,
    status: str | None = None,
    evidence: str | None = None,
) -> str:
    """An issue-summary text; a status or evidence of ``None`` writes no line at all."""
    lines = []
    if kind:
        lines.append(f"- Type: {kind}")
    if complexity:
        lines.append(f"- Complexity: {complexity} (rubric: `refs/claim.md`)")
    if status is not None:
        lines.append(f"- Project status: {status} - option read")
    if evidence is not None:
        lines.append(f"- Spec evidence: {evidence} - section X")
    return "\n".join(lines) + "\n"


def steps(*spans: str) -> str:
    body = "\n".join(f"{i}. `{span}`" for i, span in enumerate(spans, 1))
    return f"Plan boundary: after step 2\n{body}\n"


def judge(summary_text, *spans, prompt=None):
    return rf.decide(summary_text, steps(*spans), launch_prompt_text=prompt)


def default_rows() -> dict[str, str]:
    """The default chain rows of refs/chains.md as next-steps text, keyed 'Feature, medium'."""
    rows = {}
    for line in CHAINS.read_text(encoding="utf-8").split("\n"):
        match = re.match(r"^\| ((?:Feature|Bug), (?:simple|medium|complex)) \|", line)
        if match:
            cell = re.split(r"(?<!\\)\|", line.strip().strip("|"))[2].strip()
            rows[match.group(1)] = cell.replace("\\|", "|").replace("<br>", "\n")
    return rows


ROWS = default_rows()

STATUS_WORDS = [
    None,
    "none",
    "research",
    "spec",
    "plan",
    "Plan",
    "PLAN",
    "Done",
    "Backlog",
]
EVIDENCE_WORDS = [
    None,
    "none",
    "official-spec",
    "spec",
    "design",
    "root-cause",
    "Spec",
    "plan",
]


# --- read_summary: status and evidence words ---


@pytest.mark.parametrize(
    "line,expected",
    [
        ("- Project status: plan - Plan", "plan"),
        ("- Project status: Plan - Plan", "plan"),
        ("- Project status: PLAN", "plan"),
        ("- Project status: research - Research", "research"),
        ("- Project status: spec - Spec", "spec"),
        ("- Project status: none - not read (--stage claim)", None),
        ("- Project status: Done - Done", None),
        ("- Project status: planned", None),
        ("Project status: plan", None),
        ("", None),
    ],
)
def test_status_words_read_as_specified(line, expected):
    assert rf.read_summary(line + "\n").status == expected


@pytest.mark.parametrize(
    "line,expected",
    [
        (
            "- Spec evidence: official-spec - .dev/brainstorms/x/design-spec.md",
            "official-spec",
        ),
        ("- Spec evidence: Spec - section 4", "spec"),
        ("- Spec evidence: design - section 4", "design"),
        ("- Spec evidence: root-cause - route_floor.py:199", "root-cause"),
        ("- Spec evidence: none - nothing named", None),
        ("- Spec evidence: fix-approach", None),
        ("", None),
    ],
)
def test_evidence_words_read_as_specified(line, expected):
    assert rf.read_summary(line + "\n").evidence == expected


def test_a_summary_without_the_new_lines_equals_the_old_two_field_facts():
    assert rf.read_summary("Type: feature\n") == rf.SummaryFacts(None, None)
    assert rf.read_summary("- Type: bug\n- Complexity: simple\n") == rf.SummaryFacts(
        "bug", "simple"
    )


# --- decide: the three exemptions and the cases that keep the floor ---


@pytest.mark.parametrize("complexity", ["simple", "medium", "complex", None])
@pytest.mark.parametrize("kind", ["feature", "bug", None])
@pytest.mark.parametrize("status", ["plan", "Plan"])
def test_status_plan_is_not_applicable_for_every_type_and_complexity(
    kind, complexity, status
):
    result = judge(summary(kind, complexity, status), WORKFLOW, IMPLEMENT)
    assert (result.floor, result.reason) == ("not-applicable", "status-plan")


@pytest.mark.parametrize("evidence", ["official-spec", "spec", "design", "root-cause"])
def test_a_medium_feature_with_evidence_is_not_applicable(evidence):
    result = judge(summary("feature", "medium", None, evidence), WORKFLOW, IMPLEMENT)
    assert (result.floor, result.reason) == ("not-applicable", "evidence")


@pytest.mark.parametrize("evidence", [None, "none"])
def test_a_medium_feature_without_evidence_keeps_brainstorm_and_design(evidence):
    result = judge(summary("feature", "medium", None, evidence), WORKFLOW, IMPLEMENT)
    assert (result.floor, result.reason) == ("violated", "missing-brainstorm")


def test_a_complex_feature_with_an_official_spec_is_not_applicable():
    result = judge(
        summary("feature", "complex", None, "official-spec"), WORKFLOW, IMPLEMENT
    )
    assert (result.floor, result.reason) == ("not-applicable", "evidence")


@pytest.mark.parametrize("evidence", [None, "none", "spec", "design", "root-cause"])
def test_a_complex_feature_without_an_official_spec_keeps_brainstorm_and_design(
    evidence,
):
    """An agent-written Fix approach is never evidence (REQ-1101001): evidence none or a
    plain spec word does not remove brainstorm and design for a complex feature."""
    result = judge(summary("feature", "complex", None, evidence), WORKFLOW, IMPLEMENT)
    assert (result.floor, result.reason) == ("violated", "missing-brainstorm")


@pytest.mark.parametrize("status", ["research", "spec", "none", None])
@pytest.mark.parametrize("complexity", ["medium", "complex"])
def test_status_research_and_spec_never_tighten_the_floor(status, complexity):
    result = judge(summary("feature", complexity, status, "none"), WORKFLOW, IMPLEMENT)
    assert (result.floor, result.reason) == ("violated", "missing-brainstorm")


@pytest.mark.parametrize("status", ["research", "spec", "none"])
def test_a_simple_feature_stays_not_applicable_at_any_status_but_plan(status):
    result = judge(summary("feature", "simple", status, "none"), WORKFLOW, IMPLEMENT)
    assert (result.floor, result.reason) == ("not-applicable", "simple")


@pytest.mark.parametrize("evidence", [None, "none", "official-spec", "root-cause"])
def test_a_bug_is_not_applicable_whatever_its_evidence(evidence):
    result = judge(summary("bug", "complex", None, evidence), WORKFLOW, IMPLEMENT)
    assert (result.floor, result.reason) == ("not-applicable", "bug")


def test_an_unreadable_complexity_keeps_the_floor_for_a_feature_and_a_bug_stays_a_bug():
    """R2-F1: a bug reaches the bug row on its type alone; a feature whose complexity
    cannot be read, and a claim whose type cannot be read, keep the floor even with evidence."""
    feature = judge(
        summary("feature", None, None, "official-spec"), WORKFLOW, IMPLEMENT
    )
    assert (feature.floor, feature.reason) == ("violated", "missing-brainstorm")
    bug = judge(summary("bug", None, None, "official-spec"), WORKFLOW, IMPLEMENT)
    assert (bug.floor, bug.reason) == ("not-applicable", "bug")
    untyped = judge(summary(None, "medium", None, "official-spec"), WORKFLOW, IMPLEMENT)
    assert (untyped.floor, untyped.reason) == ("violated", "missing-brainstorm")


# --- the --stage claim is unchanged (REQ-1101006) ---


@pytest.mark.parametrize("status", ["research", "spec", "plan", None])
def test_a_rendered_stage_block_returns_stage_before_anything_else(status):
    result = judge(
        summary("feature", "complex", status, "none"),
        WORKFLOW,
        IMPLEMENT,
        prompt=STAGE_PROMPT,
    )
    assert (result.floor, result.reason) == ("not-applicable", "stage")


# --- FR-14: the step 2a rewrite is never refused for any status or evidence word ---


def _default_row_key(kind: str | None, complexity: str | None) -> str:
    """The default row of chains.md for the same type and complexity; an unreadable type
    or complexity uses the Feature complex row (refs/claim.md step 2a)."""
    if kind == "bug":
        return f"Bug, {complexity or 'medium'}"
    if kind == "feature" and complexity:
        return f"Feature, {complexity}"
    return "Feature, complex"


@pytest.mark.parametrize(
    "kind,complexity,status,evidence",
    list(
        itertools.product(
            ["feature", "bug", None],
            ["simple", "medium", "complex", None],
            STATUS_WORDS,
            EVIDENCE_WORDS,
        )
    ),
)
def test_the_default_row_is_never_violated_for_any_status_or_evidence_word(
    kind, complexity, status, evidence
):
    text = summary(kind, complexity, status, evidence)
    result = rf.decide(text, ROWS[_default_row_key(kind, complexity)])
    assert result.floor in ("held", "not-applicable"), (text, result)


# --- FR-11: the floor is driven by the rows of the routing guide's start rule ---

GUIDE = ROOT / "src/superclaude/core/HOW-WE-WORK.md"
_BEGIN, _END = "<!-- start-rule:v1 -->", "<!-- /start-rule -->"
_TYPES = ("feature", "bug", None)
_COMPLEXITIES = ("simple", "medium", "complex", None)
_ALL_TYPE_CELLS = [(k, c) for k in _TYPES for c in _COMPLEXITIES]
# The type / complexity cells of the guide, as the (type, complexity) pairs they cover; an
# unknown cell fails the test loudly, so a reworded cell cannot slip past the parity check.
_TYPE_CELLS = {
    "any": _ALL_TYPE_CELLS,
    "feature, complex": [("feature", "complex")],
    "feature, medium": [("feature", "medium")],
    "feature, simple": [("feature", "simple")],
    "bug, simple or medium": [("bug", "simple"), ("bug", "medium")],
    "bug, complex": [("bug", "complex")],
    "bug, complex or complexity unreadable": [("bug", "complex"), ("bug", None)],
    "type unreadable, or feature with complexity unreadable": [
        (None, c) for c in _COMPLEXITIES
    ]
    + [("feature", None)],
}
_STATUS_CELLS = {
    "any": [None, "none", "research", "spec", "plan"],
    "Plan": ["plan"],
    "Research": ["research"],
    "Spec": ["spec"],
    "none": [None, "none"],
}
_ALL_EVIDENCE = [None, "none", "official-spec", "spec", "design", "root-cause"]


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def guide_rows() -> dict[str, dict[str, str]]:
    """The rows of the start-rule table of the guide, keyed by row id (R1 to R15)."""
    text = GUIDE.read_text(encoding="utf-8")
    block = text[text.index(_BEGIN) : text.index(_END)]
    lines = [ln for ln in block.split("\n") if re.match(r"^\| (?:row|R\d+) \|", ln)]
    names = _cells(lines[0])
    rows = {}
    for line in lines[1:]:
        cells = _cells(line)
        assert len(cells) == len(names), line[:60]
        rows[cells[0]] = dict(zip(names, cells, strict=True))
    return rows


GUIDE_ROWS = guide_rows()
# Rows a claim can reach: no recorded owner approval and no user's own executor selection.
CLAIM_ROWS = [
    rid
    for rid, row in GUIDE_ROWS.items()
    if row["recorded owner approval"] == "absent"
    and row["user's own executor selection"] == "absent"
]


def _evidence_words(cell: str) -> list[str | None]:
    if cell == "any":
        return _ALL_EVIDENCE
    words = re.findall(r"`([a-z-]+)`", cell)
    assert words, f"unreadable evidence cell: {cell}"
    return [w for word in words for w in ([None, "none"] if word == "none" else [word])]


def row_combos(rid: str):
    """Every (type, complexity, status, evidence) a guide row covers."""
    row = GUIDE_ROWS[rid]
    assert row["type / complexity"] in _TYPE_CELLS, (rid, row["type / complexity"])
    assert row["status"] in _STATUS_CELLS, (rid, row["status"])
    for (kind, complexity), status, evidence in itertools.product(
        _TYPE_CELLS[row["type / complexity"]],
        _STATUS_CELLS[row["status"]],
        _evidence_words(row["evidence"]),
    ):
        yield kind, complexity, status, evidence


def match_row(kind, complexity, status, evidence) -> str:
    """The first claim-reachable row of the guide that covers these facts."""
    for rid in CLAIM_ROWS:
        if (kind, complexity, status, evidence) in set(row_combos(rid)):
            return rid
    raise AssertionError(f"no row covers {(kind, complexity, status, evidence)}")


def _expected_floor(rid: str):
    """The (floor, reason) a row names, ``'applies'``, or ``None`` when it names another row."""
    cell = GUIDE_ROWS[rid]["floor"]
    exempt = re.match(r"^not-applicable, `([a-z-]+)`", cell)
    if exempt:
        return ("not-applicable", exempt.group(1))
    if cell.startswith("applies"):
        return "applies"
    return None


def test_the_guide_rows_a_claim_can_reach_are_the_expected_ones():
    assert CLAIM_ROWS == [f"R{i}" for i in range(3, 16)]


@pytest.mark.parametrize("rid", [r for r in CLAIM_ROWS if _expected_floor(r)])
def test_decide_gives_the_floor_word_of_every_guide_row(rid):
    expected = _expected_floor(rid)
    seen = 0
    for kind, complexity, status, evidence in row_combos(rid):
        text = summary(kind, complexity, status, evidence)
        where = f"row {rid} guide floor {GUIDE_ROWS[rid]['floor']!r} for {text!r}"
        assert match_row(kind, complexity, status, evidence) == rid, where
        chain = ROWS[_default_row_key(kind, complexity)]
        result = rf.decide(text, chain)
        if expected == "applies":
            assert result.floor == "held", (where, result)
            refused = judge(text, WORKFLOW, IMPLEMENT)
            assert (refused.floor, refused.reason) == (
                "violated",
                "missing-brainstorm",
            ), (where, refused)
        else:
            assert (result.floor, result.reason) == expected, (where, result)
        seen += 1
    assert seen > 0, rid


@pytest.mark.parametrize("rid", ["R4", "R5"])
def test_research_and_spec_rows_equal_the_status_none_row_they_name(rid):
    assert _expected_floor(rid) is None
    for kind, complexity, status, evidence in row_combos(rid):
        text = summary(kind, complexity, status, evidence)
        base = summary(kind, complexity, None, evidence)
        chain = ROWS[_default_row_key(kind, complexity)]
        for body in (chain, steps(WORKFLOW, IMPLEMENT)):
            with_status = rf.decide(text, body)
            without = rf.decide(base, body)
            assert (with_status.floor, with_status.reason) == (
                without.floor,
                without.reason,
            ), f"row {rid}: status {status} changed the floor for {text!r}"


def test_a_complex_feature_with_only_a_fix_approach_is_routed_by_r7_to_brainstorm_then_design():
    """REQ-1101001: evidence none and status none for a complex feature is row R7."""
    assert match_row("feature", "complex", None, None) == "R7"
    start = GUIDE_ROWS["R7"]["start"]
    assert start.index("/sc:brainstorm") < start.index("/sc:design")
    assert start.startswith("`/sc:brainstorm`")
    chain_only_workflow = judge(
        summary("feature", "complex", None, "none"), WORKFLOW, IMPLEMENT
    )
    assert (chain_only_workflow.floor, chain_only_workflow.reason) == (
        "violated",
        "missing-brainstorm",
    )


def test_every_claim_reachable_fact_matches_a_guide_row():
    """Review of PR 1601: no (type, complexity, status, evidence) a claim can carry is left
    without a start row; a bug whose complexity cannot be read, with an official spec, is R13."""
    for kind, complexity in _ALL_TYPE_CELLS:
        for status in (None, "research", "spec", "plan"):
            for evidence in _ALL_EVIDENCE:
                match_row(kind, complexity, status, evidence)
    assert match_row("bug", None, None, "official-spec") == "R13"
    assert match_row("bug", None, None, "none") == "R14"
    result = judge(summary("bug", None, None, "official-spec"), WORKFLOW, IMPLEMENT)
    assert (result.floor, result.reason) == ("not-applicable", "bug")


# --- the official-spec chain (rows R6 and R13; review of PR 1601) -----------------------

_SCRIPT = "~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py"


def _official_spec_chain(target: str):
    append = (
        f"uv run --no-project python {_SCRIPT} append "
        f"--criteria .dev/issues/1101/criteria.md --to '{target}'"
    )
    return judge(
        summary("feature", "complex", None, "official-spec"),
        append,
        "/sc:workflow .dev/issues/1101/design-spec.md --depth deep --handoff none",
        IMPLEMENT,
    )


def test_the_official_spec_copy_is_an_allowed_design_file_for_the_append_step():
    """The claim copies an official spec to ``.dev/issues/<N>/design-spec.md``; the append of
    the criteria block on it passes the parser, so the chain is not rewritten to the default."""
    result = _official_spec_chain(".dev/issues/1101/design-spec.md")
    assert (result.floor, result.reason, result.problems) == (
        "not-applicable",
        "evidence",
        (),
    )


def test_an_append_on_another_copy_path_stays_a_refused_shell_step():
    """The allowlist is closed: a copy under ``spec-evidence/`` is a shell step, so the claim
    text must never name it."""
    result = _official_spec_chain(".dev/issues/1101/spec-evidence/design-spec.md")
    assert (result.floor, result.reason) == ("violated", rf.SHELL_STEP)
    claim = (ROOT / "src/superclaude/skills/sc-issue-protocol/refs/claim.md").read_text(
        encoding="utf-8"
    )
    assert "spec-evidence" not in claim
