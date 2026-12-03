"""The opt-in ``--t2-engine panel`` text of the reflect skill (issue 1007): flag, default, authority, template, manifest, lint."""

from __future__ import annotations

import ast
import json
import re
import shutil
from pathlib import Path

import yaml
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.reflect import panel_lint as pl
from superclaude.cli.review import manifest as mf
from superclaude.cli.review import panel as pnl

ROOT = Path(__file__).resolve().parents[3]
SKILL = ROOT / "src/superclaude/skills/sc-reflect-protocol/SKILL.md"
REFLECT_PKG = ROOT / "src/superclaude/cli/reflect"
LEGACY = Path(__file__).parent / "fixtures" / "panel_lint_legacy"
HASH = "a" * 64


def text() -> str:
    return SKILL.read_text(encoding="utf-8")


def panel_block() -> str:
    t = text()
    return t[t.index("**Panel-mode steps") : t.index("### 4.5 ")]


def flag_line() -> str:
    return next(
        line for line in text().splitlines() if line.startswith("- `--t2-engine ")
    )


# (a) the flag accepts panel, the default is panel (G-Q1 PASS, issue 1007), legacy is the opt-out, the Stage 3 rejection is gone


def test_flag_line_accepts_panel_and_the_default_is_panel():
    line = flag_line()
    assert "`--t2-engine legacy | shadow | panel`" in line
    assert "default `panel`" in line
    assert "default `legacy`" not in line
    assert "`legacy` (opt-out)" in line
    assert "any other value STOPs" in line
    assert "ships in Stage 3" not in text()


def test_the_default_is_stated_the_same_way_everywhere_it_is_named():
    t = text()
    section = t[t.index("### 4.3a ") : t.index("**Shadow-mode steps")]
    assert "The default engine is `--t2-engine panel`" in section
    assert "`--t2-engine panel` (the default)" in section
    assert (
        "`--t2-engine legacy` (opt-out)" not in section
    )  # the opt-out is named once, in the sentence above
    assert "By default (`--t2-engine panel`)" in section
    assert "default `legacy`" not in t
    assert (
        "`panel` (the default) when the flag is absent" in t
    )  # section 5.4: requested engine without the flag


def test_legacy_still_never_calls_the_panel():
    t = text()
    section = t[t.index("### 4.3a ") : t.index("**Shadow-mode steps")]
    assert "With `--t2-engine legacy` the panel code is never called" in section
    assert (
        "with `--t2-engine legacy`, never" in section
    )  # the table row of --depth standard
    # every panel command still sits in the shadow and panel steps, so a legacy run (which skips them) never reaches one
    start, end = t.index("**Shadow-mode steps"), t.index("### 4.5 ")
    assert all(start <= m.start() < end for m in re.finditer(r"superclaude review ", t))


# (b) with legacy the panel code is never called


def test_every_panel_command_sits_in_the_shadow_and_panel_steps():
    t = text()
    start, end = t.index("**Shadow-mode steps"), t.index("### 4.5 ")
    hits = [m.start() for m in re.finditer(r"superclaude review ", t)]
    assert hits and all(start <= i < end for i in hits)
    assert "the panel code is never called" in t[t.index("### 4.3a ") : start]


def test_no_reflect_module_imports_the_review_kernel():
    for path in REFLECT_PKG.rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom):
                names = [node.module or ""]
                if node.level:  # a relative import such as ``from ..review import x``
                    names = ["." * node.level + names[0]]
            assert not any(
                n.startswith("superclaude.cli.review")
                or n.lstrip(".").startswith("review")
                for n in names
            ), f"{path.name} imports {names}"


# (c) the panel block states what is authoritative and what stays legacy


def test_panel_block_names_the_differences_and_keeps_the_legacy_debate():
    block = panel_block()
    for needle in (
        "--t2-engine-requested panel --t2-engine-effective panel",
        "`N_eff`",
        "`panel/resolution.json`",
        "`<output>/reviewer-cards/reviewer-<N>-card.yaml`",
        "`panel_fallback_reason`",
        "`telemetry:`",
        "Debate and verdict | legacy, unchanged",
        "`merge_method` keeps its two legal values",
        "`contract_version` stays 1.9.0",
    ):
        assert needle in block, needle
    assert "reviewer-<N>-card.md" not in block


# (d) the manifest recipe runs with panel, and a resolved count above the requested one is refused


def _invoke(*args: str):
    return CliRunner().invoke(main, ["review", "manifest", *args])


def _init(tmp_path: Path):
    snap = tmp_path / "artifacts" / "input-snapshot.yaml"
    snap.parent.mkdir(parents=True, exist_ok=True)
    snap.write_text(f"input_tree_sha256: {HASH}\nfile_list: []\n")
    out = ["--out", str(tmp_path)]
    res = _invoke(
        "init", *out, "--run-id", "r1", "--snapshot", str(snap),
        "--template-sha256", HASH, "--tiers-sha256", HASH, "--brief-template-sha256", HASH,
        "--schema-id", "review-panel/1", "--schema-id", "findings-v2",
        "--t2-engine-requested", "panel", "--t2-engine-effective", "panel",
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    return out


def _payload(tmp_path: Path, requested: int, resolved: int) -> str:
    p = tmp_path / "resolved.json"
    p.write_text(
        json.dumps({"reviewers_requested": requested, "reviewers_resolved": resolved})
    )
    return str(p)


def test_the_manifest_recipe_runs_with_panel_through_published(tmp_path):
    out = _init(tmp_path)
    res = _invoke(
        "advance", *out, "--stage", "resolved", "--payload", _payload(tmp_path, 2, 2)
    )
    assert res.exit_code == 0, res.output
    for stage in ("dispatched", "collected"):
        for rid in ("t5a-1", "t5b-1"):
            res = _invoke(
                "advance", *out, "--stage", stage, "--reviewer-id", rid,
                "--attempt-id", "1", "--completion", "complete",
            )  # fmt: skip
            assert res.exit_code == 0, res.output
        assert _invoke("advance", *out, "--stage", stage).exit_code == 0
    for stage in ("calibrated", "clustered", "debated", "validated"):
        assert _invoke("advance", *out, "--stage", stage).exit_code == 0
    for name in ("REPORT.md", "return-contract.yaml", "audit.log"):
        (tmp_path / name).write_text("legacy writer output\n")
    assert _invoke("advance", *out, "--stage", "published").exit_code == 0
    manifest = json.loads((tmp_path / "panel/manifest.json").read_text())
    assert manifest["state"] == "published"
    assert manifest["t2_engine_requested"] == manifest["t2_engine_effective"] == "panel"
    assert manifest["reviewers_requested"] == manifest["reviewers_resolved"] == 2


def test_a_resolved_count_above_the_requested_count_is_refused(tmp_path):
    out = _init(tmp_path)
    res = _invoke(
        "advance", *out, "--stage", "resolved", "--payload", _payload(tmp_path, 2, 3)
    )
    assert res.exit_code != 0
    assert "cannot exceed" in res.output


# (e) a panel run directory lints clean and cannot leak a field outside telemetry


def _panel_run(tmp_path: Path, n: int = 3) -> tuple[Path, dict]:
    run = tmp_path / "run"
    shutil.copytree(LEGACY, run)
    out = _init(run)
    assert (
        _invoke(
            "advance", *out, "--stage", "resolved", "--payload", _payload(run, n, n)
        ).exit_code
        == 0
    )
    return run, yaml.safe_load((LEGACY / "return-contract.yaml").read_text())


def test_a_panel_run_directory_passes_the_panel_lint(tmp_path):
    run, legacy = _panel_run(tmp_path)
    assert (run / "panel/manifest.json").is_file()
    assert pl.lint_panel_contract(run, legacy) == []


def test_a_top_level_key_outside_the_stable_list_fails_the_lint(tmp_path):
    run, legacy = _panel_run(tmp_path)
    contract = yaml.safe_load((run / "return-contract.yaml").read_text())
    contract["panel_parity"] = True  # a panel field belongs under telemetry:
    (run / "return-contract.yaml").write_text(yaml.safe_dump(contract, sort_keys=False))
    lines = pl.lint_panel_contract(run, legacy)
    assert any(
        line.startswith("L2 stable keys") and "panel_parity" in line for line in lines
    )


# (e2) the cards a panel run writes are the cards the unchanged Wave 4 call reads


def test_the_wave_4_call_and_the_panel_block_name_the_same_card_path():
    t = text()
    called = re.search(
        r"--compare <output>/(reviewer-cards/reviewer-1-card\.yaml),reviewer-2-card\.yaml",
        t,
    )
    assert called, "the Wave 4 --compare call no longer names the yaml cards"
    assert called.group(1).replace("1", "<N>") in panel_block()


def test_a_panel_run_reaches_wave_4_only_with_every_card_the_call_reads(tmp_path):
    run, legacy = _panel_run(tmp_path)
    n = 3  # the manifest of _panel_run says 3 reviewers resolved
    for i in range(1, n + 1):  # the cards the --compare call reads exist in the run
        assert (run / f"reviewer-cards/reviewer-{i}-card.yaml").is_file()
    verdict = yaml.safe_load((run / "adversarial/merged-verdict.yaml").read_text())
    assert verdict["merge_method"] == "adversarial"  # the legacy debate verdict
    assert pl.lint_panel_contract(run, legacy) == []
    # a card missing at the path the call reads is the EV-1 failure
    (run / "reviewer-cards/reviewer-3-card.yaml").unlink()
    assert any(
        line.startswith("L6 EV-1") for line in pl.lint_panel_contract(run, legacy)
    )


def test_a_two_reviewer_wonsol_run_needs_only_the_two_cards_the_call_names(tmp_path):
    assert "no `reviewer-3-card.yaml` is read" in panel_block()
    run, legacy = _panel_run(tmp_path, n=2)
    (run / "reviewer-cards/reviewer-3-card.yaml").unlink()
    for i in (1, 2):
        assert (run / f"reviewer-cards/reviewer-{i}-card.yaml").is_file()
    assert pl.lint_panel_contract(run, legacy) == []
    (run / "reviewer-cards/reviewer-2-card.yaml").unlink()
    assert any(
        line.startswith("L6 EV-1") for line in pl.lint_panel_contract(run, legacy)
    )


def test_the_panel_block_has_no_headless_only_workaround():
    block = panel_block()
    # the early stop of a headless run is handled by the harness (wait ceiling and Stop hook), not by prose
    assert "Run to the end" not in text()
    assert "never end a turn" not in block
    assert "**(f) Unchanged tail.**" in block
    assert "**(h) Record every attempt.**" in block


def test_the_panel_block_points_at_the_attempt_gate_of_the_manifest():
    block = panel_block()
    assert "**(h) Record every attempt.**" in block
    for word in (
        "`--reviewer-id`",
        "`--attempt-id 1`",
        "`--completion`",
        "`dispatched` stage",
        "`collected` stage",
        "advancing `collected` is refused until every resolved reviewer has a `collected` attempt",
    ):
        assert word in block, word
    # the old rule told the model to check after `calibrated`, which is too late to record an attempt
    assert "advance `calibrated`" not in block
    # the flags it names exist on the manifest command
    res = CliRunner().invoke(main, ["review", "manifest", "advance", "--help"])
    for flag in ("--reviewer-id", "--attempt-id", "--completion"):
        assert flag in res.output


def test_the_brief_line_names_the_findings_v2_fence_label():
    spec = (SKILL.parent / "refs/reviewer-spec.md").read_text(encoding="utf-8")
    assert 'label is exactly "findings-v2", never "json"' in spec


# (f) the three engine values agree between the manifest layer and the skill


def test_engine_values_match_the_manifest_layer():
    assert mf.ENGINES == ("legacy", "shadow", "panel")
    listed = re.search(r"`--t2-engine ([a-z| ]+)`", flag_line()).group(1)
    assert tuple(v.strip() for v in listed.split("|")) == mf.ENGINES


# (g) the panel engine resolves wonsol, shadow keeps reflect-pre


def test_the_wonsol_resolution_meets_the_reflect_profile_checks():
    res = CliRunner().invoke(
        main,
        [
            "review", "panel", "resolve", "--template", "@wonsol", "--run-id", "g1",
            "--kind", "first", "--env", "anthropic-only", "--strict-distinct",
        ],
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    reviewers = json.loads(res.output)["reviewers"]
    tiers = pnl.load_tiers()
    assert 2 <= len(reviewers) <= 3
    for r in reviewers:
        assert r["launch"] in ("sonnet", "opus", "haiku")
        assert r["model"] in tiers["classes"]
        assert not r["model"].startswith("claude-fable-")
        assert tiers["classes"][r["model"]] != "fable"
    # the reflect profile checks that run on reflect-* templates also hold for wonsol
    assert pnl.validate_reflect_profile(pnl.load_panel("@wonsol"), tiers) == []


def test_panel_block_uses_wonsol_and_shadow_keeps_reflect_pre():
    t = text()
    shadow = t[t.index("**Shadow-mode steps") : t.index("**Panel-mode steps")]
    block = panel_block()
    assert "--template @reflect-pre" in shadow and "--template @wonsol" not in shadow
    assert "--template @wonsol" in block and "--template @reflect-pre" not in block
    assert "the panel engine does not use it" in block
