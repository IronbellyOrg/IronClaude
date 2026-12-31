"""Guards for /sc:workflow v3: thin command + skill refs (SPEC §8).

Managed-package policy (schema 1.2, to-do root, retired --output, naming) lives
in the refs; these are STATIC protocol guards. Executable archive behavior is in
tests/skills/test_workflow_archive.py.
"""

import re
from pathlib import Path

from superclaude.cli.install_skill import install_skill_command

_REPO = Path(__file__).resolve().parents[2]
_CMD = _REPO / "src" / "superclaude" / "commands" / "workflow.md"
_SKILL = _REPO / "src" / "superclaude" / "skills" / "sc-workflow-protocol"
_TPL00 = (
    _REPO
    / "src"
    / "superclaude"
    / "templates"
    / "workflow"
    / "00_mdtm_template_simple_task.md"
)
_REFS = (
    "input-parse.md",
    "phase-templates.md",
    "overlap-routing.md",
    "quality-gates.md",
    "return-contract.md",
)


def _workflow_texts():
    yield "command", _CMD.read_text(encoding="utf-8")
    yield "skill", (_SKILL / "SKILL.md").read_text(encoding="utf-8")
    for name in _REFS:
        yield name, (_SKILL / "refs" / name).read_text(encoding="utf-8")


def _ref(name):
    return (_SKILL / "refs" / name).read_text(encoding="utf-8")


def test_activation_handoff():
    text = _CMD.read_text(encoding="utf-8")
    assert "## Activation" in text
    assert "Skill sc:workflow-protocol" in text


def test_command_has_no_execute_step():
    text = _CMD.read_text(encoding="utf-8")
    assert "**Execute**" not in text
    assert "Analyze→Plan" not in text


def test_skill_and_five_refs_exist():
    assert (_SKILL / "SKILL.md").is_file()
    for name in _REFS:
        assert (_SKILL / "refs" / name).is_file(), name


def test_mcp_servers_codegraph_only():
    text = _CMD.read_text(encoding="utf-8")
    assert "mcp-servers: [codegraph]" in text
    assert "morphllm" not in text


def test_plan_uses_template_00():
    skill = (_SKILL / "SKILL.md").read_text(encoding="utf-8")
    gates = _ref("quality-gates.md")
    assert "00_mdtm_template_simple_task.md" in skill
    assert "03_project_plan_template" not in skill + gates
    for key in ("schema: workflow-plan/1.2", "version:", "priority:", "created_date:"):
        assert key in gates, key
    assert "workflow-plan/1.1" not in gates


def test_workflow_template_is_bundled_and_installed(tmp_path):
    bundled = _SKILL / "refs" / _TPL00.name
    skill = (_SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert f"refs/{_TPL00.name}" in skill
    assert "src/superclaude/templates/workflow/" not in skill
    assert bundled.read_bytes() == _TPL00.read_bytes()

    ok, message = install_skill_command("sc-workflow-protocol", tmp_path / "skills")
    assert ok, message
    installed = tmp_path / "skills" / "sc-workflow-protocol"
    assert (installed / "refs" / _TPL00.name).read_bytes() == _TPL00.read_bytes()
    assert f"refs/{_TPL00.name}" in (installed / "SKILL.md").read_text(encoding="utf-8")


# --- managed package policy (design R1-R2) ---------------------------------------
def test_all_creation_paths_target_to_do_not_workflow_root():
    for name, text in _workflow_texts():
        assert ".dev/workflow/" not in text, name
    for name in ("input-parse.md", "return-contract.md", "overlap-routing.md"):
        assert ".dev/tasks/to-do/" in _ref(name), name
    assert ".dev/tasks/to-do/" in _CMD.read_text(encoding="utf-8")


def test_output_flag_is_retired_everywhere():
    assert "--output" not in re.search(
        r"^argument-hint:.*$", _CMD.read_text(encoding="utf-8"), re.M
    ).group(0)
    skill = (_SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert "--output" not in re.search(r"^argument-hint:.*$", skill, re.M).group(0)
    for name, text in _workflow_texts():
        for line in text.splitlines():
            if "--output" in line:
                assert re.search(r"retired|E-LEGACY|Never", line), (name, line)
    parse = _ref("input-parse.md")
    assert re.search(r"`E-LEGACY`\s*\|[^|]*`--output`", parse)
    assert "E-OUTPUT-PATH" not in parse and "E-MISSING-DIR" not in parse
    # validation precedes any write
    assert "Validate every input and flag **before any write**" in parse


def test_worker_flags_and_worker_contract_are_documented_in_refs():
    parse, contract = _ref("input-parse.md"), _ref("return-contract.md")
    worker_flags = parse.split("## Worker flags", 1)[1].split("\n## ", 1)[0]
    assert "--report-dir" in worker_flags
    assert "## Worker contract (`--unattended`)" in contract
    assert "no package directory, no yaml" in contract


def test_naming_and_collision_policy_is_specified():
    parse = _ref("input-parse.md")
    for token in (
        "TASK-WF-<subject>-<YYYYMMDD>-<HHMMSS>",
        "UTC",
        "lower camelCase",
        "**max 16**",
        "truncate to **16**",
        "`plan`",
        "full directory basename + `.md`",
        "Never `plan.md`",
        "`.dev/tasks/to-do/<id>` **or** `.dev/tasks/done/<id>`",
        "`test -L`",
        "dangling symlinks",
        "`-2`",
        "`-9`",
        "never `mkdir -p`",
        "E-PACKAGE-COLLISION",
        "Regeneration never reuses",
    ):
        assert token in parse, token


def test_early_stop_creates_no_package_and_failures_are_separated():
    parse, contract = _ref("input-parse.md"), _ref("return-contract.md")
    assert re.search(r"`E-LEGACY`[^\n]*\| none \|", parse)
    assert re.search(r"`E-NO-SOURCE`[^\n]*\| none \|", parse)
    assert "no package directory, no yaml" in contract
    assert re.search(r"\| `failed` \| `null`", contract)
    assert re.search(
        r"failed.*`partial`.*stays valid and executable", contract.replace("\n", " ")
    )
    assert "never mark a valid gated plan `failed`" in contract


def test_contract_and_plan_use_stable_portable_identity():
    contract, gates = _ref("return-contract.md"), _ref("quality-gates.md")
    for token in (
        'contract_version: "1.1"',
        "slug: <id>",
        "plan_path: ./<id>.md",
        "source_path: ./source.md",
    ):
        assert token in contract, token
    for token in ("schema: workflow-plan/1.2", "source: ./source.md", "slug: <id>"):
        assert token in gates, token
    assert "never the original absolute path" in gates
    assert "plan_path: .dev/" not in contract


def test_template_00_authoring_contract():
    text = _TPL00.read_text(encoding="utf-8")
    comment = re.search(r"<!--(.*?)-->", text, re.S).group(1)
    assert "./artifacts/" in comment and "repo-relative" in comment
    assert "executor-owned" in comment
    body = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    assert not re.search(r"^\s*([-*] \[[ xX]\]|\d+[.)] )", body, re.M)
    assert not re.search(r"^status:", text, re.M)
    assert re.findall(r"^## Task \d+:", body, re.M)
    assert not re.search(r"^## Task \d+:.*\b(verify|verification)\b", body, re.M | re.I)
    for key in ("version:", "priority:", "created_date:"):
        assert re.search(rf"^{key}", text, re.M), key


def test_both_template_copies_hold_the_launch_task_rule():
    refs_copy = _SKILL / "refs" / _TPL00.name
    assert refs_copy.read_bytes() == _TPL00.read_bytes()
    text = _TPL00.read_text(encoding="utf-8")
    comment = re.search(r"<!--(.*?)-->", text, re.S).group(1)
    for token in (
        '"Do not start this process yourself. If you have a coordinator, send it the launch '
        "request of WC-24 in `~/.claude/WORKER-CONTRACT.md`, wait for its start confirmation, "
        "watch the run to its end and react to the result. If you have none, end your message "
        'with a `DECISION NEEDED:` line that names this request."',
        "Each id in `pins=` is one the gateway itself serves, such as `claude-opus-5-6`, "
        "`claude-sonnet-5-6` or `claude-haiku-5-5`, never a tier or picker id of the local "
        "alias proxy.",
        "never write its start command as a step",
        "its own task, never `independent`, with one `Launch request:` line",
        "kinds: WC-25 of `~/.claude/WORKER-CONTRACT.md`",
        "`~/.claude/skills/sc-coordinator-protocol/refs/launch-request.md`",
        "the project copy `.claude/skills/sc-coordinator-protocol/refs/launch-request.md`",
        "`kind=none; needs: <what>`",
        "a criterion naming the result file",
        "`./artifacts/t<N>-launch.md` in the plan package",
        'its Constraints hold: "A worker never starts a separate Claude process, directly or '
        'through a wrapper."',
        "A second exception is a launch task (next rule), because it only runs a live "
        "evaluation.",
    ):
        assert token in comment, token


def test_the_gate_stops_a_plan_that_starts_a_claude_process():
    gates = _ref("quality-gates.md")
    schema_min = gates.split("## Schema-min (quick)", 1)[1].split("\n## ", 1)[0]
    assert (
        "\n- A task that tells the implementer to start a separate Claude process, or a "
        "launch task without its `Launch request:` line or its fixed sentence, is a STOP "
        "`E-GATE`.\n"
    ) in schema_min
    assert "A second exception is the launch task of that comment" in gates


def test_digit_prefix_precedes_final_subject_truncation():
    parse = _ref("input-parse.md")
    assert "Before concatenation or truncation" in parse
    assert "`1234567890123456` → `plan123456789012`" in parse


def test_handoff_choices_are_none_design_implement():
    parse = _ref("input-parse.md")
    assert "handoff `none|design|implement`." in parse
    assert "handoff_action: none | design | implement\n" in _ref("return-contract.md")
    assert "[--handoff none|design|implement]" in _CMD.read_text(encoding="utf-8")


def test_overlap_routing_names_only_kept_neighbors():
    rows = [
        line.split(" | ")[0]
        for line in _ref("overlap-routing.md").splitlines()
        if line.startswith("| `/")
    ]
    assert rows == ["| `/sc:implement`", "| `/sc:design`"]


def test_wave_4_names_the_nested_reflect_directory_under_unattended():
    skill = (_SKILL / "SKILL.md").read_text(encoding="utf-8")
    wave4 = skill.split("## Wave 4 — Reflect", 1)[1].split("\n## ", 1)[0]
    assert any(
        "nested/reflect-" in ln and "--unattended" in ln for ln in wave4.splitlines()
    )


def test_final_reflect_pre_precedes_contract_and_handoff():
    skill = (_SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert skill.index("## Wave 3 — Gate") < skill.index("## Wave 4 — Reflect")
    assert skill.index("## Wave 4 — Reflect") < skill.index("## Wave 5 — Contract")
    assert (
        "/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md"
        in skill
    )
    contract = _ref("return-contract.md")
    assert "reflect_status:" in contract and "reflect_report_path:" in contract
    assert "/sc:reflect --mode pre" in _CMD.read_text(encoding="utf-8")


# --- issue 898: the workflow depth reaches the Wave 4 reflect call ----------------
_REFLECT_CALL = "/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md"


def _wave4():
    skill = (_SKILL / "SKILL.md").read_text(encoding="utf-8")
    return skill.split("## Wave 4 — Reflect", 1)[1].split("\n## ", 1)[0]


def _wave4_paragraph(marker):
    (para,) = [p for p in _wave4().split("\n\n") if marker in p]
    return para


def test_wave_4_quick_run_passes_depth_quick_to_reflect():
    para = _wave4_paragraph(_REFLECT_CALL)
    depth = para.split("**Depth:**", 1)[1].split("Record reflect's", 1)[0]
    assert "depth is `quick`" in depth
    assert "also passes `--depth quick`" in depth


def test_wave_4_standard_and_deep_runs_pass_no_depth_to_reflect():
    para = _wave4_paragraph(_REFLECT_CALL)
    depth = para.split("**Depth:**", 1)[1].split("Record reflect's", 1)[0]
    assert "For `standard` and `deep` the call passes no `--depth`" in depth
    # the call itself, before the Depth rule, is still flag-free apart from the pins
    call = para.split("**Depth:**", 1)[0]
    assert _REFLECT_CALL in call and "--depth" not in call
    assert "no `--remediate`" in call


def test_wave_4_unattended_call_keeps_its_flags_and_forwards_quick():
    (line,) = [
        ln
        for ln in _wave4().splitlines()
        if "nested/reflect-" in ln and "--unattended" in ln
    ]
    assert "--unattended --output <report-dir>/nested/reflect-<n>/" in line
    assert "still without `--remediate`" in line
    assert "`--depth quick` when this run's depth is `quick`" in line
