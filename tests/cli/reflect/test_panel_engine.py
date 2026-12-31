"""The opt-in ``--t2-engine panel`` text of the reflect skill (issue 1007): flag, default, authority, template, manifest, lint."""

from __future__ import annotations

import ast
import json
import re
import shutil
from pathlib import Path

import pytest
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
    # every panel command still sits in the shadow and panel steps, so a legacy run (which skips them) never reaches one;
    # step 5.1's check is only for a requested panel, and with no manifest a legacy run publishes with the plain mv
    assert _panel_commands_outside_their_steps(t) == []


# (b) with legacy the panel code is never called


# Step 5.1 also names these two: the identity check and the publish command, with or without it.
STEP_5_1_COMMANDS = (
    "superclaude review identity check ",
    "superclaude review manifest advance --out <output> --stage published",
)


def step_5_1(t: str) -> str:
    return t[t.index("**Step 5.1 ") : t.index("### 4.6 ")]


def _panel_commands_outside_their_steps(t: str) -> list[str]:
    start, end = t.index("**Shadow-mode steps"), t.index("### 4.5 ")
    first, last = t.index("**Step 5.1 "), t.index("### 4.6 ")
    return [
        t[m.start() : m.start() + 60]
        for m in re.finditer(r"superclaude review ", t)
        if not (
            start <= m.start() < end
            # the agent-file check is no panel command: every start by name takes it
            or t.startswith("superclaude review check-launch ", m.start())
            or (
                first <= m.start() < last and t.startswith(STEP_5_1_COMMANDS, m.start())
            )
        )
    ]


def test_every_panel_command_sits_in_the_shadow_and_panel_steps():
    t = text()
    assert "superclaude review " in t and _panel_commands_outside_their_steps(t) == []
    assert (
        "the panel code is never called"
        in t[t.index("### 4.3a ") : t.index("**Shadow-mode steps")]
    )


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
    # no record names a model here, so the class floor is unmet and the file says so
    (tmp_path / "return-contract.yaml").write_text(
        "status: partial\ndegraded_components: [t2_floor_unmet]\n"
    )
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
    # the bullet that records `collected` names the agent id itself: a record without it
    # cannot be repaired, so following this bullet alone must not lose who answered
    bullet = block.split("**(h) Record every attempt.**", 1)[1].split("\n", 1)[0]
    assert (
        "make the `collected` record with `--agent-id <agent id of the started reviewer>`"
        in bullet
    )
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


# (i) the records of who answered each reviewer (issue 1086)


def record_rules() -> str:
    block = panel_block()
    return block[block.index("- **(i) Records of who answered.**") :]


@pytest.mark.parametrize(
    "rule",
    [
        "check before work starts, its final tier is 2 and `--t2-engine panel` was requested",
        "a check of finished work and a `--t2-engine legacy` run are unaffected",
        "the model requested, not proof of who answered",
        "a reviewer's own statement of its model never fills `served_model`",
        "run `superclaude review identity check --help` once",
        'set `status: partial` and open `REPORT.md` with the banner "model records are missing"',
        "`--agent-id <agent id of the started reviewer>`",
        "a reviewer that already has a `collected` attempt is not started again",
        "--resolution <output>/panel/resolution.json --reask",
        "when another model answered the re-ask, the report says so",
        "Once, after `collected` is advanced, run `superclaude review identity check --out <output> "
        "--run-id <reflect run id> --agent-id <agent id> --failed <reviewer id>`",
        "`--agent-id` for every started reviewer and `--failed` for every failed one",
        "Copy its values into the report draft and the result file",
        'asked for, answered by (or "unknown"), backup used',
        "When no reviewer's model was proved, one line at the top of that list says so",
        '"newer version of the same family"',
        "`telemetry.reviewer_identity` with `reviewers` (the printed `records`), "
        "`distinct_requested` and `distinct_served`",
        "`reviewer_models`, `identity_source` and `contract_version` do not change",
    ],
)
def test_the_panel_block_states_each_record_rule(rule):
    assert rule in record_rules()


def test_the_card_model_is_called_requested_not_proof_in_both_places():
    spec = (SKILL.parent / "refs/reviewer-spec.md").read_text(encoding="utf-8")
    assert "`model:` is the model requested, not proof of who answered" in spec
    assert "`model:` (the model requested, not proof of who answered)" in text()


def test_the_result_file_telemetry_names_the_reviewer_records():
    t = text()
    telemetry = t[t.index("### 9.2 ") : t.index("### 9.3 ")]
    for key in (
        "reviewer_identity:",
        "reviewers:",
        "distinct_requested:",
        "distinct_served:",
    ):
        assert key in telemetry


def publish_commands() -> tuple[list[str], list[str]]:
    """``(for a run in scope, for every other run)``: the command of each list line of step 5.1."""
    step = step_5_1(text())
    joined, plain = step.split("For every other run, and for a run whose probe")
    lines = [
        [line.split("`: `")[-1] if "`: `" in line else line.split(": `", 1)[1].rstrip("`")
         for line in part.splitlines() if line.startswith("- ")]
        for part in (joined, plain)
    ]  # fmt: skip
    return lines[0], lines[1]


def test_no_publish_command_of_a_run_in_scope_stands_without_the_check():
    joined, plain = publish_commands()
    assert len(joined) == len(plain) == 2
    for command, publish in zip(joined, plain):
        check, sep, then = command.partition(" && ")
        assert sep and then == publish
        assert check.startswith("superclaude review identity check ")
        for option in (
            "--agent-id <agent id>",
            "--failed <reviewer id>",
            "--contract ",
        ):
            assert option in check
    assert plain[0].startswith("superclaude review manifest advance ")
    assert plain[1] == "mv <output>/REPORT.md.draft <output>/REPORT.md"
    assert all("identity check" not in command for command in plain)


def test_the_commands_of_step_5_1_are_stated_nowhere_else():
    t = text()
    outside = t[: t.index("**Step 5.1 ")] + t[t.index("### 4.6 ") :]
    assert "mv <output>/REPORT.md.draft" not in outside
    assert "--stage published --report-draft" not in outside
    assert "publish the report as step 5.1 of section 4.5 says" in outside


# (i) reviewers start by the printed route, and the older list is loud (issue 1086)


def rule_d4() -> str:
    return next(line for line in text().splitlines() if line.startswith("- **D4.** "))


def difference(letter: str) -> str:
    block = panel_block()
    tail = block[block.index(f"- **({letter}) ") :]
    return tail.split(f"\n- **({chr(ord(letter) + 1)}) ", 1)[0]


@pytest.mark.parametrize(
    ("letter", "rule"),
    [
        ("a", "--strict-distinct --launch-role reflect-reviewer`"),
        ("a", "no reviewer has route kind `none`"),
        ("a", "no resolved model is a Fable model or sits in Tier 0"),
        ("a", "no more than 3 reviewers"),
        ("a", "every resolved model has a `classes` entry"),
        ("c", "kind `agent` starts the agent type the route names, with no `model` argument"),
        ("c", "kind `alias` starts `reflect-reviewer` with the route's name as `model`"),
        ("c", "A backup model is chosen at resolve time, never at start"),
        ("c", "A start failure is a `failed` attempt"),
        ("c", "`--failure-reason agent_type_not_found`"),
        ("c", "another code such as `model_error`"),
        ("c", "Never retry it and never replace it with the session's own review"),
        ("c", "set `SUPERCLAUDE_REVIEW_ENV=anthropic-only` and run it again"),
        # before manifest init
        ("a", "`reason: agent_file_differs` is the exception: difference (e) refuses the reviewer set"),
        ("e", "When the `launch_route` of any reviewer in the resolution has `reason: agent_file_differs`"),
        ("e", "no multi-reviewer set starts, whatever else the resolution breaks: not the older list"),
        ("e", "Give the single-agent result (the Tier 1 card) with `status: partial`"),
        ("e", "open `REPORT.md` with a banner: no reviewer set ran, the reason `agent_file_differs`"),
        ("e", "Before `manifest init`, any other cause of D4 runs the older list"),
        ("e", "The older list runs for no other cause"),
        ("e", "after the agent-file check of §7.1 passes: record `t2_engine_effective: legacy`"),
        ("e", "When the resolve command fails, does not know `--launch-role`, times out or prints no readable resolution"),
        ("e", "`panel_fallback_reason: resolve_failed`"),
        ("e", "The older list never runs for this"),
        ("e", "`REPORT.md` opens with a banner: the panel did not run"),
        ("e", "the models asked for"),
        ("e", "the names used, and the fix `superclaude update`. `status` is `partial`"),
        ("e", "--agent-id <agent id> --requested <short name> --replaced-panel <code>`"),
        ("e", "then run the check of (j) with their agent ids"),
        ("e", "record no older-list reviewer and run no check"),
        ("e", "An explicit `--t2-engine legacy` run and a shadow fallback show no banner and no `partial`"),
        # after manifest init
        ("e", "After `manifest init` the reviewer set is fixed and the older list never starts"),
        ("e", "`t2_engine_effective` stays `panel`"),
        ("e", "Fewer than 2 finished reviewers gives the single-agent result with `status: partial` and a banner"),
    ],
)  # fmt: skip
def test_the_panel_block_states_each_start_and_fallback_rule(letter, rule):
    assert rule in difference(letter)


def test_an_exhausted_first_reviewer_names_its_cause_and_not_an_update():
    assert "an `ExclusionExhausted` anchor is a failed resolve" in difference("a")
    assert "`ExclusionExhausted`" in rule_d4()
    bullets = difference("e").splitlines()
    cause = next(b for b in bullets if b.startswith("  - No eligible first reviewer."))
    for rule in (
        "fails with `ExclusionExhausted`",
        "the executor's model class (the plan's author)",
        "`panel_fallback_reason: resolve_failed`",
        "a banner that says no reviewer set ran because no first reviewer is eligible",
        "Do not tell the user to run `superclaude update`",
        "The older list never runs for this",
    ):
        assert rule in cause
    other = next(b for b in bullets if b.startswith("  - No readable resolve."))
    assert "for any other reason" in other


def test_the_fallback_rule_leaves_a_refused_route_out():
    assert "except a route refused with `reason: agent_file_differs`" in rule_d4()


def test_no_gateway_or_null_launch_is_left_as_an_unsupported_case():
    searched = rule_d4() + panel_block()
    assert "a null `launch`" not in searched
    # the one gateway left names the log that proves who answered, not a cell the panel refuses
    assert re.findall(r"gateway(?! proxy's `AGENT` line)", searched) == []
    assert "`launch` is `sonnet`" not in searched


def test_the_reviewer_types_are_named_in_both_places():
    spec = (SKILL.parent / "refs/reviewer-spec.md").read_text(encoding="utf-8")
    for source in (text(), spec):
        assert (
            "`reflect-reviewer` or a `reflect-reviewer-*` type, all with the same read-only tools"
            in source
        )
        assert "spawned as the fixed read-only `reflect-reviewer`" not in source


def test_the_skill_names_no_model_id_and_no_retired_word():
    for path in SKILL.parent.rglob("*.md"):
        body = path.read_text(encoding="utf-8")
        for word in ("claude-gw-", "T3Model01", "gateway_absent"):
            assert word not in body, f"{path.name}: {word}"


def test_the_options_the_start_and_fallback_rules_name_exist():
    runner = CliRunner()
    resolve_help = runner.invoke(main, ["review", "panel", "resolve", "--help"]).output
    assert "--launch-role" in resolve_help
    record_help = runner.invoke(main, ["review", "identity", "record", "--help"]).output
    for flag in ("--requested", "--replaced-panel", "--failure-reason"):
        assert flag in record_help
    for code in ("agent_file_missing", "launch_check_failed"):
        assert f"`{code}`" in difference("e")
        assert code in record_help.replace("\n", "").replace(" ", "")
    check_help = runner.invoke(main, ["review", "check-launch", "--help"])
    assert check_help.exit_code == 0
    assert "--launch-role" in check_help.output


def check_rule() -> str:
    body = text()
    start = body.index("**Agent-file check before any reviewer start")
    return body[start : body.index("| Reviewer count |", start)]


@pytest.mark.parametrize(
    "rule",
    [
        "no reviewer is started by agent name until the check has passed",
        "the older list after a panel fallback",
        "`--t2-engine legacy`",
        "a shadow run",
        "a check of finished work (post mode)",
        "a repeat start of any of them",
        "superclaude review check-launch --launch-role reflect-reviewer",
        'exits 0 and prints JSON with `"passed": true`',
        "another exit status, a timeout, a missing or older `superclaude` command, or output that is not that JSON",
        "give the single-agent result (the Tier 1 card) with `status: partial` and `tier_reached: 1`",
        "starts no agent by name at all",
        "run no Wave 4 debate and no Wave 6 hand-off",
    ],
)
def test_every_start_by_name_takes_the_check_first(rule):
    assert rule in check_rule()


@pytest.mark.parametrize(
    "start",
    ["- **D4.** ", "3. **Briefs and dispatch.**"],
)
def test_the_other_start_places_name_the_check(start):
    assert "agent-file check of §7.1 passes" in line_starting(start)


def test_an_unreadable_resolve_never_runs_the_older_list():
    assert "times out after 120 seconds or prints no readable resolution" in rule_d4()
    assert "no reviewer set runs at all" in rule_d4()
    assert (
        "the resolve command fails or does not know `--launch-role`, a reviewer"
        not in rule_d4()
    )


def test_one_finished_reviewer_of_three_keeps_the_panel_engine(tmp_path):
    out = _init(tmp_path)
    res = _invoke(
        "advance", *out, "--stage", "resolved", "--payload", _payload(tmp_path, 3, 3)
    )
    assert res.exit_code == 0, res.output
    done = {"t5a-1": "complete", "t5b-1": "failed", "t5c-1": "failed"}
    for stage in ("dispatched", "collected"):
        for rid, completion in done.items():
            res = _invoke(
                "advance", *out, "--stage", stage, "--reviewer-id", rid,
                "--attempt-id", "1", "--completion", completion,
            )  # fmt: skip
            assert res.exit_code == 0, res.output
        res = _invoke("advance", *out, "--stage", stage)
        assert res.exit_code == 0, res.output
    manifest = json.loads((tmp_path / "panel/manifest.json").read_text())
    assert manifest["state"] == "collected"
    assert manifest["t2_engine_effective"] == "panel"


# (j) seats and classes are counted by the reviewers that run (issue 1086)


def line_starting(start: str) -> str:
    return next(line for line in text().splitlines() if line.startswith(start))


def test_both_manifest_init_commands_carry_the_author_class():
    shadow_step = line_starting("1. **Resolve and freeze.**")
    assert (
        "--t2-engine-effective shadow --author-class <executor class>`" in shadow_step
    )
    assert "omit `--author-class` when the author's class is unknown" in shadow_step
    assert (
        "and `--author-class <executor class>` (omitted when the author's class is unknown)"
        in difference("a")
    )
    res = CliRunner().invoke(main, ["review", "manifest", "init", "--help"])
    assert "--author-class" in res.output


@pytest.mark.parametrize(
    "rule",
    [
        "When the printed `floor_unmet` is true, add `t2_floor_unmet` to `degraded_components`",
        "set `status: partial`, open `REPORT.md` with a banner naming the classes that reviewed, and keep the reviews",
        "`telemetry.reviewer_identity.classes`",
        "`t2_model_class_diversity` (`full` with 3 or more classes, else `degraded`)",
        "come from the finished reviewers, not from the aliases",
        "it reads `degraded`, and `REPORT.md` says that this is why",
    ],
)
def test_the_panel_block_states_each_class_rule(rule):
    assert rule in record_rules()


@pytest.mark.parametrize(
    ("start", "rule"),
    [
        ("**Panel pre-work check.**", "records the short-name count and does not force one reviewer"),
        ("**Panel pre-work check.**", "capped by the smaller of `--reviewers` and 3"),
        ("**Panel pre-work check.**", "the older list included, keep the cap of the table above"),
        ("- **D5.** ", "the smaller of `--reviewers` and 3 for reviewers started by agent name, whatever the short-name count"),
        ("- **D5.** ", "the older list included, it is `min(--reviewers, alias count, 3)`"),
        ("- **D3.** ", "A GPT author leaves `@wonsol` two Muse reviewers, one class"),
        ("- **D3.** ", "before `manifest init` and `executor_exclusion_degraded: true` is set"),
        ("- **D3.** ", "a pinned run starts both, adds `t2_floor_unmet`, sets `status: partial` and opens `REPORT.md` with the banner"),
        ("- **D3.** ", "an ordinary run gives the single-agent result with a warning"),
    ],
)  # fmt: skip
def test_the_seat_counts_and_the_gpt_author_rule(start, rule):
    assert rule in line_starting(start)


def test_the_telemetry_names_the_classes():
    t = text()
    assert "classes: [<class>]" in t[t.index("### 9.2 ") : t.index("### 9.3 ")]
