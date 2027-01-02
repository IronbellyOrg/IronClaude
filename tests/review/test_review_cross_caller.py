"""Cross-caller check (issue 1009, RP-12): spec-panel and the reflect panel engine share one review kernel.

Owner decision d5 (2026-12-02): both callers resolve the template ``wonsol``. The reflect shadow's
``reflect-pre`` difference is an RP-10 matter, not this test's. Each caller's resolve command is read out of
that caller's own instruction file, so editing either file changes the result, then run through the real CLI.

Legs C-joint and D read issue 1002's (RP-5) shared finding model and ``GRADING_STATEMENT``. Leg F (issue
1438) pins what each consumer resolves and which grader the panel command gives it.
"""

from __future__ import annotations

import json
import re
import sys
import tempfile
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
    assert marker in text, "the reflect skill has no 'Panel-mode steps' block"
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


# ---------------------------------------------------------------- the settings file gives today's panel

_ADDED = ("caller", "settings", "settings_sha256")


@pytest.mark.parametrize("env", ["anthropic-only", "gateway"])
def test_caller_rows_give_the_panel_each_command_resolves_today(env, monkeypatch):
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_ENV", env)
    spec_args, spec = _spec_panel()
    reflect_args, reflect = _reflect_panel_engine()
    for caller, args, today, extra in (
        ("spec-panel", spec_args, spec, []),
        (
            "reflect-pre",
            reflect_args,
            reflect,
            ["--hard-exclude-class", "opus"],
        ),
    ):
        if extra:
            today = _resolve([*args, *extra])
        named = _resolve(["--caller", caller, "--run-id", RUN_ID, *extra])
        assert {k: v for k, v in named.items() if k not in _ADDED} == today, caller
        assert named["caller"] == caller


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

    Reflect does not use `review merge`: that command reads findings-v1 only (the core format), so the
    joint round of both callers is a separate case (leg C-joint).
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


# ---- leg C-joint and leg D: the shared finding model and grading statement of issue 1002 (RP-5) ----


def _statement_rule(n: int) -> str:
    """The paragraph of ``Rule n`` in ``findings.GRADING_STATEMENT``, whitespace flattened."""
    parts = re.split(r"(?m)^(?=Rule \d \()", fnd.GRADING_STATEMENT)
    para = next((p for p in parts if p.startswith(f"Rule {n} (")), None)
    assert para, f"GRADING_STATEMENT has no 'Rule {n} (' paragraph"
    return " ".join(para.split())


def _stated(n: int, *clauses: str) -> str:
    """Require every clause to be in the statement's Rule n paragraph; return the paragraph for messages."""
    para = _statement_rule(n)
    for clause in clauses:
        assert clause in para, (
            f"GRADING_STATEMENT no longer says {clause!r} in Rule {n}: {para}"
        )
    return para


def _block(info: str, *objs: dict) -> str:
    lines = "\n".join(json.dumps(o) for o in objs)
    return f"review: 1 of 3\n\n## Findings block\n\n```{info}\n{lines}\n```\n\nverdict: FAIL\n"


def _both_parse(finding_v1: dict, finding_v2: dict) -> tuple[bool, bool]:
    return (
        fnd.parse_block(_block("findings-v1", finding_v1))["ok"],
        fv2.parse_block(_block("findings-v2", finding_v2))["ok"],
    )


def test_leg_c_joint_the_ledger_takes_the_core_format_only(tmp_path):
    """Both callers' reports in one `review merge` round.

    The grading statement says findings-v1 and review-ledger/1 are the core and findings-v2 is reflect's
    extension, so the findings-v1 report is merged into the ledger and the findings-v2 report is refused
    by `review merge` (reflect clusters it instead, leg C reflect half). This pins that boundary.
    """
    assert "findings-v2 is reflect's extension" in " ".join(
        fnd.GRADING_STATEMENT.split()
    ), fnd.GRADING_STATEMENT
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
    block_ok = json.loads(res.output)["block_ok"]
    assert block_ok[ids[0]] is True and block_ok[ids[1]] is False, block_ok
    rows = json.loads((tmp_path / "ledger.json").read_text())["rows"]
    assert [r["anchor"] for r in rows] == [
        A_S1
    ]  # only the findings-v1 report became a row


def _check_rule_1():
    """Core and findings-v2: an anchor or valid citations; a missing anchor only with passing citations."""
    para = _stated(
        1,
        "Applies to the core and to findings-v2",
        "a finding needs an anchor or citations",
        "a missing anchor is accepted only when every citation passes check_citation_shape",
    )
    cit = _v2_finding()["citations"]
    v1, v2 = _v1_finding(), _v2_finding()
    v1_no_anchor = {k: v for k, v in v1.items() if k != "anchor"}
    v2_none = {k: v for k, v in v2.items() if k != "citations"}
    bad = [dict(cit[0], path="../x.md")]
    assert _both_parse({**v1_no_anchor, "citations": cit}, v2) == (True, True), para
    assert _both_parse(v1_no_anchor, v2_none) == (False, False), para
    assert _both_parse(
        {**v1_no_anchor, "citations": bad}, {**v2, "citations": bad}
    ) == (
        False,
        False,
    ), para


def _check_rule_2():
    """Core only: findings-v1 accepts prior lines, findings-v2 refuses them."""
    para = _stated(
        2, "Core only", "findings-v1 accepts prior lines", "findings-v2 refuses them"
    )
    prior = {"prior": "L3", "status": "open"}
    core = fnd.parse_block(_block("findings-v1", _v1_finding(), prior))
    assert core["ok"] and core["priors"] == [prior], para
    ext = fv2.parse_block(_block("findings-v2", _v2_finding(), prior))
    assert not ext["ok"] and any("prior" in e["msg"] for e in ext["errors"]), para


def _check_rule_3():
    """Core: a bare empty block is no findings. Findings-v2 only: complete only with assigned, observed rows."""
    para = _stated(
        3,
        'a bare empty block means "no findings"',
        "Findings-v2 only: an empty block is complete only when coverage rows were assigned and every one is observed",
    )
    assert fnd.parse_block(_block("findings-v1"))["ok"], para
    empty = _block("findings-v2")
    assert not fv2.parse_block(empty)["ok"], para  # no coverage slice assigned
    assert not fv2.parse_block(empty, assigned_rows=["R-1"], observed_rows=[])["ok"], (
        para
    )
    assert fv2.parse_block(empty, assigned_rows=["R-1"], observed_rows=["R-1"])["ok"], (
        para
    )


def _check_rule_4():
    """Core: a MAJOR finding may be non-blocking. Findings-v2 with reflect_category: MAJOR must block."""
    para = _stated(
        4,
        "a MAJOR finding may be non-blocking",
        "Findings-v2 only, and only when reflect_category is set",
        "MAJOR or CRITICAL blocks, MINOR does not",
    )
    major = {"severity": "MAJOR", "category": "missing-requirement"}
    assert fnd.parse_block(
        _block("findings-v1", {**_v1_finding(), **major, "blocking": False})
    )["ok"], para
    v2 = {**_v2_finding(), **major, "reflect_category": "coverage"}
    assert not fv2.parse_block(_block("findings-v2", {**v2, "blocking": False}))[
        "ok"
    ], para
    assert fv2.parse_block(_block("findings-v2", {**v2, "blocking": True}))["ok"], para


GRADING_CASES = {
    "anchor_optional_when_citations_exist": _check_rule_1,
    "prior_lines_refused_inside_findings_v2": _check_rule_2,
    "empty_v2_block_needs_assigned_and_observed_rows": _check_rule_3,
    "reflect_category_makes_major_blocking": _check_rule_4,
}


@pytest.mark.parametrize("rule", sorted(GRADING_CASES))
def test_leg_d_grading_rule(rule):
    """Each case first requires the statement's own sentences for its rule (issue 1002's GRADING_STATEMENT,
    quoted in the failure message), then runs the parser or parsers that statement names. This file
    defines no grading policy of its own."""
    GRADING_CASES[rule]()


# ---- leg E: STATIC instruction-text check; it proves no agent follows the text ----


def test_leg_e_static_workflow_calls_reflect_with_defaults():
    """STATIC: checks instruction text only, not what an agent does (as tests/skills/test_spec_panel_review_loop.py).

    Owner answer D2-b: workflow keeps calling reflect with defaults and passes no engine flag. Reflect's default
    engine is now `panel` (G-Q1 PASS, issue 1007; owner ruling 2026-12-03), so these calls run the panel.
    """
    workflow = WORKFLOW_SKILL.read_text()
    section = workflow.split("## Wave 4 — Reflect", 1)[1].split("## Wave 4R", 1)[0]
    assert "/sc:reflect --mode pre --spec" in section
    assert "--t2-engine" not in section
    reflect = REFLECT_SKILL.read_text()
    flag_line = next(
        line for line in reflect.splitlines() if line.startswith("- `--t2-engine")
    )
    assert "default `panel`" in flag_line


# ---- leg F (issue 1438): every value a consumer can fill into its command, and the grader per judge ----

_SONNET, _HAIKU, _OPUS = "claude-sonnet-5-6", "claude-haiku-5-5", "claude-opus-5-6"
_WONDER, _SOL, _EMBER = "muse-wonder-1.0", "gpt-6.1-sol", "muse-ember-1.1"

# The command each instruction file holds today, placeholders included.
_LOOP_COMMAND = "--run-id <loop id> --kind <first or re-review>"
_REFLECT_COMMAND = (
    "--template @wonsol --run-id <reflect run id> --kind first --env anthropic-only "
    "--hard-exclude-class <executor class> --strict-distinct"
)

_WORKFLOW_CALL = (
    "/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md"
)

_RUN_IDS = (RUN_ID, "r1", "r2", "r3")
# What the machine can set: the loop's command has no --env, so this picks its environment.
_SHELLS = ({}, {"T3Model01": "x"}, {"SUPERCLAUDE_REVIEW_ENV": "gateway"})

# Reviewer rows: (model, stand_in, launch).
_AO_SONNET = (_SONNET, False, "sonnet")
_AO_HAIKU = (_HAIKU, True, "haiku")
_GATEWAY_ROWS = [(_WONDER, False, None), (_SOL, False, None), (_EMBER, False, None)]
_LOOP_ROWS = {
    ("first", "anthropic-only"): [_AO_SONNET, _AO_HAIKU, _AO_HAIKU],
    ("first", "gateway"): _GATEWAY_ROWS,
    ("re-review", "anthropic-only"): [_AO_SONNET],
    ("re-review", "gateway"): [(_WONDER, False, None)],
}

# Per executor class (None: unknown, option omitted): the anthropic-only rows and the gateway rows.
_BOTH = [_AO_SONNET, _AO_HAIKU]
_REFLECT_ROWS = {
    None: (_BOTH, _GATEWAY_ROWS),
    "opus": (_BOTH, _GATEWAY_ROWS),
    "fable": (_BOTH, _GATEWAY_ROWS),
    "glm": (_BOTH, _GATEWAY_ROWS),
    "grok": (_BOTH, _GATEWAY_ROWS),
    "qwen": (_BOTH, _GATEWAY_ROWS),
    "sonnet": (None, _GATEWAY_ROWS),  # anthropic-only refuses: no anchor is left
    "haiku": ([_AO_SONNET], _GATEWAY_ROWS),
    "gpt": (_BOTH, [(_WONDER, False, None), (_EMBER, False, None)]),
    "muse": (_BOTH, [(_SONNET, False, None), (_SOL, False, None)]),
}
_REFUSAL = "ExclusionExhausted: no model available for tier5a after exclusion"


def _rows(out: dict) -> list[tuple]:
    return [(r["model"], r["stand_in"], r["launch"]) for r in out["reviewers"]]


# The sha256 of the whole printed resolution of every form, recorded with the code from before issue
# 1438. It catches what the rows above do not name: seat order per run id, seeds, fallbacks, hashes.
_SAVED = FIXTURES / "consumer-resolutions.json"


def _same_as_saved(key: str, out: dict) -> None:
    from superclaude.cli.review import panel as pnl

    saved = json.loads(_SAVED.read_text())
    assert pnl.sha256_json(out) == saved[key], f"the resolution changed for {key}"


def record_saved_resolutions() -> None:
    """Write the saved file again, only after a deliberate change to the tier file or a template:
    cd tests/review && uv run python -c "import test_review_cross_caller as t; t.record_saved_resolutions()"
    """
    from superclaude.cli.review import panel as pnl

    module, saved = sys.modules[__name__], {}
    with tempfile.TemporaryDirectory() as tmp, pytest.MonkeyPatch.context() as mp:
        for name in ("T3Model01", "SUPERCLAUDE_REVIEW_ENV"):
            mp.delenv(name, raising=False)
        for name in ("SUPERCLAUDE_REVIEW_PANEL", "SUPERCLAUDE_REVIEW_TIERS"):
            mp.delenv(name, raising=False)
        mp.setenv("HOME", tmp)
        mp.chdir(tmp)
        mp.setattr(
            module,
            "_same_as_saved",
            lambda key, out: saved.__setitem__(key, pnl.sha256_json(out)),
        )
        mp.setattr(module, "_check_grader", lambda *a, **k: None)
        _check_loop_forms(_loop_command(), mp)
        _set_shell(mp, {})
        _check_reflect_forms(_reflect_command(), mp)
        _set_shell(mp, {})
        for case in DECIDE_CASES:
            test_leg_f_decide_templates_resolve_as_before_and_get_the_pinned_grader(
                *case
            )
    _SAVED.write_text(json.dumps(saved, indent=1, sort_keys=True) + "\n")


def _fill(command: str, values: dict) -> list[str]:
    """Every placeholder filled; None drops its option (reflect's unknown-executor rule)."""
    assert set(re.findall(r"<[^>]+>", command)) == set(values)
    for name, value in values.items():
        if value is None:
            command, n = re.subn(rf"--\S+ {re.escape(name)} ?", "", command)
            assert n == 1
        else:
            command = command.replace(name, value)
    return command.split()


def _loop_command() -> str:
    found = _RESOLVE.findall(SPEC_PANEL_PROMPT.read_text())
    assert found == [_LOOP_COMMAND]
    return found[0]


def _reflect_command() -> str:
    """Reflect's default Tier 2: the one command of the panel engine's steps."""
    text = REFLECT_SKILL.read_text()
    flag_line = next(
        line for line in text.splitlines() if line.startswith("- `--t2-engine")
    )
    assert "default `panel`" in flag_line
    start, end = "**Panel-mode steps", "### 4.5 "
    assert start in text and end in text.split(start, 1)[1]
    found = _RESOLVE.findall(text.split(start, 1)[1].split(end, 1)[0])
    assert found == [_REFLECT_COMMAND]
    return found[0]


def _workflow_command() -> str:
    """Workflow plan review has no resolve command: its Wave 4 line calls reflect, which has one."""
    section = WORKFLOW_SKILL.read_text().split("## Wave 4 — Reflect", 1)[1]
    section = section.split("## Wave 4R", 1)[0]
    assert re.findall(r"`(/sc:reflect[^`]*)`", section) == [_WORKFLOW_CALL]
    # `standard` and `deep` force the second tier (issue 2104); no other tier value.
    assert set(re.findall(r"--tier[^`]*", section)) == {"--tier 2"}
    assert "Those two depths pass `--tier 2` instead" in section
    for flag in (
        "--t2-engine",
        "--reviewers",
        "--executor-model",
        "--no-escalate",
    ):
        assert flag not in section, flag
    return _reflect_command()


def _set_shell(monkeypatch, shell: dict) -> None:
    for name in ("T3Model01", "SUPERCLAUDE_REVIEW_ENV"):
        monkeypatch.delenv(name, raising=False)
    for name, value in shell.items():
        monkeypatch.setenv(name, value)


def _check_loop_forms(command: str, monkeypatch) -> set[str]:
    """Both review kinds, every run id, every shell, exactly as written. Returns the models seen."""
    seen = set()
    for shell in _SHELLS:
        _set_shell(monkeypatch, shell)
        env = "gateway" if shell else "anthropic-only"
        for kind in ("first", "re-review"):
            for run_id in _RUN_IDS:
                values = {"<loop id>": run_id, "<first or re-review>": kind}
                out = _resolve(_fill(command, values))
                assert (out["template_id"], out["environment"], out["review_kind"]) == (
                    EXPECTED_TEMPLATE,
                    env,
                    kind,
                )
                assert _rows(out) == _LOOP_ROWS[kind, env], (kind, env, run_id)
                _same_as_saved(f"loop|{env}|{kind}|{run_id}", out)
                seen.update(row[0] for row in _rows(out))
    return seen


def _check_reflect_forms(command: str, monkeypatch) -> set[str]:
    """Every executor class and run id: as written in every shell, then with --env gateway."""
    from superclaude.cli.review import panel as pnl

    # A new class in the tier file fails here until its rows are pinned.
    assert set(_REFLECT_ROWS) - {None} == set(pnl.load_tiers()["classes"].values())
    seen = set()
    for executor, (own, gateway) in _REFLECT_ROWS.items():
        for run_id in _RUN_IDS:
            values = {"<reflect run id>": run_id, "<executor class>": executor}
            args = _fill(command, values)
            for (
                shell
            ) in _SHELLS:  # the command names its environment, so no shell moves it
                _set_shell(monkeypatch, shell)
                res = run("review", "panel", "resolve", *args)
                if own is None:
                    assert res.exit_code == 1 and _REFUSAL in res.output, res.output
                    continue
                assert res.exit_code == 0, res.output
                out = json.loads(res.output)
                assert (out["template_id"], out["environment"]) == (
                    EXPECTED_TEMPLATE,
                    "anthropic-only",
                )
                assert _rows(out) == own, (executor, run_id)
                _same_as_saved(f"reflect|{executor}|{run_id}|as-written", out)
            args[args.index("--env") + 1] = "gateway"
            out = _resolve(args)
            assert out["template_id"] == EXPECTED_TEMPLATE
            assert _rows(out) == gateway, (executor, run_id)
            _same_as_saved(f"reflect|{executor}|{run_id}|gateway", out)
            seen.update(row[0] for row in [*(own or []), *gateway])
    return seen


def _grader(judge: str, env: str, *extra: str):
    return run(
        "review",
        "panel",
        "grader",
        "--judge-model",
        judge,
        "--run-id",
        RUN_ID,
        "--env",
        env,
        *extra,
    )


def _check_grader(judge: str, env: str, expected: list[str] | None, *extra: str):
    """The one way these tests judge a grader result: exactly `expected`, or the named refusal."""
    from superclaude.cli.review import panel as pnl

    res = _grader(judge, env, *extra)
    if expected is None:
        assert res.exit_code == 1 and "FamilyCollision" in res.output, res.output
        return None
    assert res.exit_code == 0, res.output
    data = json.loads(res.output)
    picked = [r["model"] for r in data["resolution"]["reviewers"]]
    assert picked == data["arm"]["seats"] == expected
    classes = pnl.load_tiers()["classes"]
    assert classes[judge] not in {classes[m] for m in picked}
    return data


def _check_graders_for(judges: set[str]) -> None:
    from superclaude.cli.review import panel as pnl

    classes = pnl.load_tiers()["classes"]
    for judge in sorted(judges):
        # Both shipped graders are Muse models, so a Muse judge is refused.
        expected = None if classes[judge] == "muse" else [_WONDER]
        _check_grader(judge, "gateway", expected)
        # No passing arm is a Claude model, so anthropic-only refuses every judge.
        _check_grader(judge, "anthropic-only", None)


CONSUMERS = {
    "document review loop": (_loop_command, _check_loop_forms),
    "reflect default Tier 2": (_reflect_command, _check_reflect_forms),
    "workflow plan review": (_workflow_command, _check_reflect_forms),
}


@pytest.mark.parametrize("consumer", sorted(CONSUMERS))
def test_leg_f_every_form_of_the_consumer_command_is_unchanged(consumer, monkeypatch):
    read, check = CONSUMERS[consumer]
    judges = check(read(), monkeypatch)
    _set_shell(monkeypatch, {})
    _check_graders_for(judges)


def test_leg_f_reflect_refuses_an_executor_class_the_tier_file_does_not_know():
    values = {"<reflect run id>": RUN_ID, "<executor class>": "kimi"}
    res = run("review", "panel", "resolve", *_fill(_reflect_command(), values))
    assert res.exit_code != 0 and "unknown class" in res.output


def _one_seat(tmp_path, tier: str) -> str:
    path = tmp_path / f"{tier}.json"
    slot = {"slot_id": "g", "tier": tier, "count": 1, "strategy": "fixed"}
    path.write_text(
        json.dumps(
            {
                "schema": "review-panel/1",
                "template_id": tier,
                "version": "1.0.0",
                "distinct_across_slots": False,
                "apply_to": ["first"],
                "slots": [slot],
            }
        )
    )
    return str(path)


@pytest.mark.parametrize("consumer", sorted(CONSUMERS))
def test_leg_f_anthropic_only_refuses_stand_ins_and_takes_an_equal_arm(
    consumer, tmp_path
):
    """The environment the consumers resolve in. Every packaged passing arm is a non-Claude model,
    so the shipped graders are all refused there; a fixture arm shows what would pass."""
    read, _ = CONSUMERS[consumer]
    read()  # the consumer's instruction file still names its command
    stand_in_tiers = ["tier2", "tier2b", "tier3", "tier4", "tier5b", "tier5c"]
    candidates = ",".join(_one_seat(tmp_path, t) for t in [*stand_in_tiers, "tier1a"])
    evaluated = tmp_path / "evaluated.json"
    arm = {"id": "opus", "seats": [_OPUS], "mode": "majority"}
    evaluated.write_text(
        json.dumps({"schema": "review-grader-evaluated/1", "arms": [arm]})
    )
    for judge in (_SONNET, _HAIKU):  # the families the consumers resolve there
        data = _check_grader(
            judge,
            "anthropic-only",
            [_OPUS],
            "--candidates",
            candidates,
            "--evaluated",
            str(evaluated),
        )
        assert data["template_id"] == "tier1a"
        assert [r["template_id"] for r in data["rejected"]] == stand_in_tiers
        for row in data["rejected"]:
            tier = row["template_id"]
            if judge == _HAIKU:  # Haiku is the only stand-in, so nothing is left
                why = "no model left"
            else:
                why = f"stand-in seat in {tier} for environment anthropic-only"
            assert why in row["reason"], (tier, row["reason"])


# Decide: each template with the options the recorded studies use. The run id seeds the random seats,
# so the allowed model orders are listed and every one of them must occur.
_QWEN, _LUNA, _GROK = "qwen4-max", "gpt-6-luna", "grok-4.7"
_T3_STAND_INS = (_SOL, _GROK, _WONDER)  # a second Tier 3 seat; GLM is never seated
_STRICT = ("--strict-distinct",)
_NO_GPT_MUSE = _STRICT + ("--hard-exclude-class", "gpt", "--hard-exclude-class", "muse")
DECIDE_CASES = [
    ("decide-eval-solo-t1b", (), {(_SONNET,)}),
    ("decide-eval-solo-t3", (), {(_QWEN,)}),
    ("decide-eval-small2", (), {(_QWEN, m) for m in _T3_STAND_INS}),
    ("decide-eval-small2", _STRICT, {(_QWEN, m) for m in _T3_STAND_INS}),
    ("decide-eval-small3", (), {(_LUNA, _QWEN, m) for m in _T3_STAND_INS}),
    ("decide-eval-small3", _NO_GPT_MUSE, {(_HAIKU, _QWEN, _GROK)}),
]


@pytest.mark.parametrize("name,options,allowed", DECIDE_CASES)
def test_leg_f_decide_templates_resolve_as_before_and_get_the_pinned_grader(
    name, options, allowed
):
    seen, judges = set(), set()
    run_ids = (RUN_ID, *(f"decide-{n}" for n in range(20)))
    for run_id in (*run_ids, *(f"owner30-s{n}" for n in range(1, 5))):
        out = _resolve(
            ["--template", f"@{name}", "--run-id", run_id, "--env", "gateway", *options]
        )
        assert out["template_id"] == name
        _same_as_saved(f"decide|{name}|{' '.join(options)}|{run_id}", out)
        rows = _rows(out)
        assert all(row[2] is None for row in rows)
        # only a second Tier 3 seat is a stand-in
        assert [row[1] for row in rows] == [
            r["tier"] == "tier3" and r["model"] != _QWEN for r in out["reviewers"]
        ]
        order = tuple(row[0] for row in rows)
        seen.add(order)
        judges.update(order)
    assert seen == allowed
    for judge in sorted(judges):
        # The shipped graders are Muse models, so a Muse judge is refused.
        _check_grader(judge, "gateway", None if judge == _WONDER else [_WONDER])
