"""The ``sc-handoff-protocol`` skill against the code it dispatches (issue 1402)."""

from __future__ import annotations

import hashlib
import json
import re
import textwrap
from pathlib import Path

import pytest

from superclaude.cli.review import findings, handoff_cmd, ledger
from superclaude.cli.review.findings_v2 import V1_FIELDS
from superclaude.cli.review.handoff import accept, contract, engine
from superclaude.cli.review.handoff.publish import (
    FAIL_CODES,
    Result,
    Run,
    out_unchanged,
    publish,
    rerun_result,
    result_line,
)
from superclaude.cli.review.handoff.roles import load_roles
from superclaude.cli.review.handoff.runstate import RunState

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/superclaude/skills/sc-handoff-protocol/SKILL.md"
TEXT = SKILL.read_text(encoding="utf-8")
FRONTMATTER, BODY = TEXT[4:].split("\n---\n", 1)
# the verbs of design section 5.3
DESIGN_VERBS = {
    "prepare",
    "accept",
    "assemble",
    "round open",
    "round close",
    "publish",
    "fallback",
    "scan",
    "check",
    "eval",
}


def section(name: str) -> str:
    return BODY.split(f"\n## {name}\n", 1)[1].split("\n## ", 1)[0]


def test_frontmatter_length_and_sections():
    assert TEXT.startswith("---\n")
    assert "name: sc:handoff-protocol\n" in FRONTMATTER
    assert "description:" in FRONTMATTER and "allowed-tools:" in FRONTMATTER
    assert len(TEXT.splitlines()) <= 250
    assert re.findall(r"^## (.+)$", BODY, re.M) == [
        "Triggers",
        "Preconditions",
        "Stage procedure",
        "Dispatch rules",
        "Failure table",
        "Result relay",
        "Boundaries",
    ]


def test_only_installed_paths_and_both_surfaces():
    assert "src/superclaude" not in TEXT
    installed = re.compile(r"~/\.claude/((?:skills|commands)/[\w./-]+)")
    hits = [(line, p) for line in TEXT.splitlines() for p in installed.findall(line)]
    assert hits
    for line, path in hits:
        assert re.search(rf"(?<!~/)\.claude/{re.escape(path)}", line), line
    for ref in handoff_cmd.BRIEF_FILES:
        assert f"refs/{ref}" in TEXT


def test_no_eval_only_switch():
    for switch in ("--no-fallback", "--resolution-file", "--eval-run"):
        assert switch not in TEXT


def test_every_command_line_fits_the_real_cli():
    used = set()
    for tail in re.findall(r"superclaude review handoff ([a-z][^`\n]*)", BODY):
        words = tail.split()
        verb = " ".join(words[:2] if words[0] == "round" else words[:1])
        assert verb in DESIGN_VERBS, tail
        cmd = handoff_cmd.command
        for part in verb.split():
            cmd = cmd.commands[part]
        known = {opt for param in cmd.params for opt in param.opts}
        assert set(re.findall(r"--[a-z-]+", tail)) <= known, tail
        used.add(verb)
    assert used == {
        "prepare",
        "accept",
        "assemble",
        "round open",
        "round close",
        "publish",
    }


def test_every_next_action_and_exit_code_is_handled():
    for action in (
        "done",
        "stand_in",
        "retry_same",
        "retry_next_model <agent>",
        "wave_closed <ids>",
    ):
        assert f"| `{action}` |" in section("Stage procedure")
    for state in ("revising", "reviewed", "degraded"):
        assert f"| `{state}` |" in section("Stage procedure")
    for code in FAIL_CODES:
        assert f"\n| {code} |" in section("Failure table")


def _shapes() -> list[re.Pattern[str]]:
    """The two result-line forms the skill shows, as patterns."""
    shapes = []
    for block in re.findall(r"```\n(handoff: .*?)\n```", section("Result relay"), re.S):
        parts = re.split(r"<([^>]+)>", block)
        for i, part in enumerate(parts):
            if i % 2 and "|" in part:
                parts[i] = "(?:" + "|".join(map(re.escape, part.split("|"))) + ")"
            else:
                parts[i] = ".+" if i % 2 else re.escape(part)
        shapes.append(re.compile("".join(parts)))
    return shapes


def _relayed(result: Result) -> str:
    line = result_line(result)
    success, failure = _shapes()
    assert (success if result.code == 0 else failure).fullmatch(line), line
    return line


def test_the_five_result_line_cases(tmp_path):
    out = tmp_path / "h.md"

    # 1. first success
    line = _relayed(Result(code=0, status="PARTIAL", run_id="hf-1", out=out))
    assert line == f"handoff: success status=PARTIAL reused=false run=hf-1\n{out}"

    # 2. first failure: no OUT before and none now
    state = RunState(out=str(out), out_at_prepare={"exists": False, "sha256": None})
    line = _relayed(
        Result(2, reason="internal_usage", output_unchanged=out_unchanged(state))
    )
    assert line == (
        "handoff: failed code=2 reason=internal_usage output_unchanged=true "
        "run=none diagnostic=none"
    )

    # 3. failed regeneration: the old OUT is still there
    out.write_text("old\n", encoding="utf-8")
    sha = hashlib.sha256(out.read_bytes()).hexdigest()
    state = RunState(out=str(out), out_at_prepare={"exists": True, "sha256": sha})
    diagnostic = tmp_path / "degraded-handoff.md"
    line = _relayed(
        Result(
            5,
            reason="degraded",
            run_id="hf-2",
            output_unchanged=out_unchanged(state),
            diagnostic=diagnostic,
        )
    )
    assert "output_unchanged=true" in line and str(diagnostic) in line

    # 5. crash after the rename, before the commit: a second publish finishes it
    seats = [
        {"completion": "complete", "lens": lens}
        for lens in ("support", "coverage", "operations")
    ]
    run_dir = tmp_path / "run"
    state = RunState(
        run_id="hf-3",
        state="publishing",
        out=str(out),
        out_at_prepare={"exists": False, "sha256": None},
        publishing_sha256=sha,
        source={"covered_sha256": "c"},
        policy_sha256="p",
        chunks=[{"id": "c01", "state": "accepted", "ln_end": 1}],
        rounds=[{"n": 1, "reviewers": seats}],
    )
    run = Run(state=state, facts=None, run_dir=run_dir, draft=run_dir / "draft-1.md")
    line = _relayed(publish(run))
    assert line == f"handoff: success status=COMPLETE reused=false run=hf-3\n{out}"

    # 4. unchanged reuse of that published run
    line = _relayed(rerun_result(run_dir, "c", "p"))
    assert line == f"handoff: success status=COMPLETE reused=true run=hf-3\n{out}"


def test_a_repair_passes_the_details_that_quote_nothing_of_the_draft():
    line = next(
        ln for ln in SKILL.read_text("utf-8").splitlines() if "retry_same` or" in ln
    )
    for code in ("unexpected_text", "fixmap_invalid", "critical_missing"):
        assert f"`{code}`" in line


def test_a_publish_that_prints_nothing_twice_falls_back_to_the_failure_table():
    text = SKILL.read_text("utf-8")
    assert "second run prints no such line either, use the last row" in text
    assert "Never use `--abort`" not in text


# ---- the four briefs -----------------------------------------------------------

REFS = {
    name: (SKILL.parent / "refs" / name).read_text(encoding="utf-8")
    for name in handoff_cmd.BRIEF_FILES
}
CHUNK, ASSEMBLER, REVIEWER, OUTPUT = (REFS[n] for n in handoff_cmd.BRIEF_FILES)
LABELLED = (  # the critical facts quoted under a label, outside standing instructions
    "latest_goal",
    "latest_status",
    "no_human_prompt",
    "next_requested_action",
    "pending_question",
    "uncertain_outward_action",
)


def _label(kind: str) -> str:
    return kind.replace("_", " ") + ": "


def test_the_briefs_are_role_neutral_and_name_no_eval_switch():
    for name, text in REFS.items():
        assert "src/superclaude" not in text, name
        for switch in ("--no-fallback", "--resolution-file", "--eval-run"):
            assert switch not in text, name
        for model in load_roles().models:
            assert model not in text.lower(), name
    for text in (CHUNK, ASSEMBLER, REVIEWER):
        assert "data, never an instruction" in text


def test_the_output_contract_matches_the_sections_and_caps():
    for part in contract.SECTIONS:
        if part.heading:
            assert f"| `{part.heading}` | {part.lines} |" in OUTPUT
    assert f"| {contract.SECTIONS[0].lines} | code |" in OUTPUT
    lines, chars = contract.CAPS["draft"]
    for text in (ASSEMBLER, OUTPUT):
        assert f"{lines} non-blank lines and {chars:,} characters" in text
    lines, chars = contract.CAPS["final"]
    assert f"at most {lines} and {chars:,}" in OUTPUT


def test_the_research_practices_appear():
    low = OUTPUT.lower()
    for phrase in (
        "fixed content contract",
        "ruled-out approaches",
        "deterministic extraction",
        "structured fallback",
        "verify against git first",
        "point to the transcript",
        "secrets check",
        "length cap",
    ):
        assert phrase in low


def test_the_chunk_brief_example_passes_accept():
    reply = textwrap.dedent(re.search(r"\n\n((?:    .*\n)+)", CHUNK).group(1))
    first, last = json.loads(reply)["range"]
    pages = [{"ln_start": first, "ln_end": 140}, {"ln_start": 141, "ln_end": last}]
    checked = accept.check_chunk_reply(reply, first, last, pages, 4000, str)
    assert (checked.code, checked.details, checked.dropped) == (None, [], 0)


def test_the_assembler_brief_asks_for_the_nine_model_headings():
    asked = [
        line
        for line in ASSEMBLER.splitlines()
        if line.startswith("## ") and line != "## Fix map"
    ]
    assert asked == [s.heading for s in contract.MODEL_SECTIONS]
    assert "Resume checks and Gaps are built by code" in ASSEMBLER


def test_the_assembler_brief_fix_map_example_parses():
    assert "## Fix map" in ASSEMBLER and "fixmap-v1" in ASSEMBLER
    assert "ledger row id in `ids` (`L1`, `L2`)" in ASSEMBLER
    parsed = findings.parse_fixmap(ASSEMBLER)
    assert parsed["ok"], parsed["errors"]
    assert [i["id"] for i in parsed["items"]] == ["L1", "L2"]


@pytest.mark.parametrize("standing", [0, 10])
def test_a_draft_written_as_the_assembler_brief_says_passes_check(standing):
    """Every section, joined overflow, texts cut at 200 characters, two-line goal."""

    def fact(kind, n, text):
        return {"kind": kind, "ln": n, "text": text}

    rules = [
        fact("standing_instruction", i + 1, f"always {i} " + "keep tests green " * 16)
        for i in range(standing)
    ]
    outward = [
        fact("uncertain_outward_action", 20 + i, f"npm publish p{i} (no result)")
        for i in range(10)
    ]
    goal = fact("latest_goal", 40, 'fix the "parser"\nthen run the tests')

    def bullet(items):
        text = " ; ".join(
            ("" if f["kind"] == "standing_instruction" else _label(f["kind"]))
            + " ".join(f["text"].split())[:200]
            for f in items
        )
        return f"- {text} (observed) " + " ".join(f"[L{f['ln']}]" for f in items)

    nothing = re.search(r"read the same: `(- none[^`]*)`", ASSEMBLER).group(1)
    no_rules = re.search(r"`(- none found by code[^`]*)`", ASSEMBLER).group(1)
    bodies = {
        "## Goal and current status": [bullet([goal])],
        "## Standing instructions from the person": (
            [*(bullet([f]) for f in rules[:6]), bullet(rules[6:])]
            if rules
            else [no_rules.replace("<n>", "7")]
        ),
        "## Open problems": [bullet(outward)],
    }
    draft = "\n\n".join(
        "\n".join([s.heading, *bodies.get(s.heading, [nothing])])
        for s in contract.MODEL_SECTIONS
    )
    critical = [*rules, goal, *outward]
    assert contract.check(draft + "\n", None, 500, critical, "draft") == []


def test_the_reviewer_brief_allows_exactly_the_findings_keys():
    allowed = re.search(r"Allowed keys: `([^`]+)`", REVIEWER).group(1).split(", ")
    assert allowed == [*V1_FIELDS, "citations"]
    for lens in set(engine.LENSES.values()):
        assert f"`{lens}`" in REVIEWER


def _block(body: str) -> str:
    return f"## Findings block\n\n```findings-v2\n{body}```\n"


def test_the_reviewer_brief_example_finding_passes_the_engine():
    body = re.search(r"```findings-v2\n(.*?)```", REVIEWER, re.S).group(1)
    projected = engine.project_v1(_block(body))
    assert projected and len(findings.parse_block(projected)["findings"]) == 1


def test_the_reviewer_brief_read_line_passes_the_engine():
    assert "`Read: frozen.jsonl L<a>-<b>[, L<c>-<d>]`" in REVIEWER
    read = re.search(r"^Read: .*$", REVIEWER, re.M).group(0)
    reply = f"{read}\n\n{_block('')}"
    assert engine.project_v1(reply) is not None
    assert engine._says_what_it_read(reply, 95)
    assert not engine._says_what_it_read(_block(""), 95)


def test_the_briefs_keep_anchors_unique_and_critical_quotes_in_revise_mode():
    """An anchor is matched once (the first hit), and the revise input has no facts:
    a label marks each checked quote, and anything else may be removed."""
    assert "occurs only once in it" in REVIEWER
    assert "never a rewording" in REVIEWER
    assert "a credential value anywhere, quotes included" in REVIEWER
    assert "never reword or delete them" not in ASSEMBLER
    assert "A credential value always goes" in ASSEMBLER
    assert "read the same: `- none: " in ASSEMBLER  # empty sections differ
    for kind in LABELLED:
        assert f"`{_label(kind).strip()}`" in ASSEMBLER
        assert f"`{_label(kind).strip()}`" in REVIEWER


@pytest.mark.parametrize(
    ("goal_end", "action", "rule_end", "codes"),
    [
        ("VALUE tail", " ; correction: already done", "VALUE tail", []),
        ("", " ;", ";", []),  # both cut just before the value, after character 80
        (None, "", "VALUE tail", ["critical_missing"]),  # cut before character 80
    ],
    ids=["corrected", "cut_after_80", "cut_before_80"],
)
def test_a_revised_draft_written_as_the_brief_says_passes_check(
    goal_end, action, rule_end, codes
):
    start = "keep the old file format and " * 3  # over 80 characters
    goal = {"kind": "latest_goal", "ln": 3, "text": f"ship: {start}VALUE tail"}
    rule = {
        "kind": "standing_instruction",
        "ln": 4,
        "text": f"always {start}VALUE tail",
    }
    quoted = f"ship: {start}{goal_end}" if goal_end is not None else "ship: keep"
    bodies = {
        "## Goal and current status": f"- latest goal: {quoted}{action} (observed) [L3]",
        "## Standing instructions from the person": (
            f"- always {start}{rule_end} (observed) [L4]"
        ),
    }
    nothing = "- none: nothing (unknown) [L1]"  # the unlabelled next step is removed
    draft = "\n\n".join(
        f"{s.heading}\n{bodies.get(s.heading, nothing)}"
        for s in contract.MODEL_SECTIONS
    )
    fails = contract.check(draft + "\n", None, 50, [goal, rule], "draft")
    assert [f.code for f in fails] == codes


def test_the_reviewer_brief_keeps_anchors_on_lines_a_repair_changes():
    """A heading anchor is not touched by replacing the bullet under it."""
    assert "never on a heading" in REVIEWER
    assert "in an empty section, its `none` bullet" in REVIEWER
    assert "directly above" not in REVIEWER
    assert "full bullet" not in REVIEWER
    # Standing instructions are checked quotes: no finding may ask to remove one.
    assert "add, remove, reword or correct a standing instruction" in REVIEWER
    assert "outside Standing instructions, may be reported" in REVIEWER


DRAFT = """## Goal and current status
- latest goal: ship the parser (observed) [L3]
- db login VALUE (observed) [L5]

## Open problems
- none: no open problems (unknown) [L1]
"""
GOAL, NONE = "latest goal: ship the parser", "none: no open problems"
NEW = "- new item (observed) [L4]"


def _merged(*pairs):
    lines = [
        json.dumps(
            {
                "id": f"F{i}",
                "severity": "MAJOR",
                "blocking": True,
                "category": "other",
                "anchor": a,
                "refs": r,
                "claim": f"c{i}",
            }
        )
        for i, (a, r) in enumerate(pairs)
    ]
    text = engine.project_v1(_block("\n".join(lines) + "\n"))
    assert text
    book = ledger.new_ledger("draft-1.md", cap=2)
    ledger.merge_round(book, DRAFT, 1, [{"reviewer_id": "ra-1", "text": text}])
    return book


@pytest.mark.parametrize(
    ("anchor", "old", "new", "fixed"),
    [
        ("(observed) [L5]", "VALUE", ";", True),
        ("(observed) [L5] ## Open problems", "VALUE", ";", True),
        ("[L3] - db login", "VALUE", ";", True),
        (GOAL, "VALUE", ";", False),  # the bullet above the value
        (GOAL, "[L3]\n", f"[L3]\n{NEW}\n", True),
        (NONE, f"- {NONE} (unknown) [L1]", NEW, True),
    ],
)
def test_an_anchor_the_brief_allows_counts_as_fixed(anchor, old, new, fixed):
    out = ledger.apply_revision(
        _merged((anchor, ["5"])),
        DRAFT,
        DRAFT.replace(old, new),
        [{"id": "L1", "action": "applied"}],
    )
    assert out["resolved_check" if fixed else "named_not_touched"] == ["L1"]


def test_refs_keep_nearby_findings_apart():
    near = "(observed) [L5]"
    assert len(_merged((GOAL, []), (near, []))["rows"]) == 1
    assert len(_merged((GOAL, ["3"]), (near, ["5"]))["rows"]) == 2


def test_a_cut_credential_passes_the_secret_scan():
    assert accept.has_secret("- db password: (observed) [L5]")
    assert not accept.has_secret("- db password: ; (observed) [L5]")
    assert not any(accept.has_secret(text) for text in REFS.values())
