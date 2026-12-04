"""Pin the agent frontmatter policy of issue 769 (start-up token trim).

The rules describe the state shipped by PR 862 and kept since. A change to any of
them needs the issue 769 owner's yes before the table below is edited.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[2]
_AGENT_DIRS = {
    "src": _ROOT / "src/superclaude/agents",
    "plugin": _ROOT / "plugins/superclaude/agents",
}

_ARTIFACT_TOOLS = frozenset({"Artifact", "ArtifactComments", "ArtifactData"})
# The 20 agents with no `tools:` list that must keep the three Artifact tools out.
_ARTIFACT_BLOCKED = (
    "backend-architect",
    "business-panel-experts",
    "debate-orchestrator",
    "devops-architect",
    "frontend-architect",
    "learning-guide",
    "merge-executor",
    "performance-engineer",
    "pm-agent",
    "python-expert",
    "quality-engineer",
    "refactoring-expert",
    "repo-index",
    "requirements-analyst",
    "root-cause-analyst",
    "security-engineer",
    "self-review",
    "socratic-mentor",
    "system-architect",
    "technical-writer",
)
# `Skill` in disallowedTools would hide the whole skills listing; never on these three.
_SKILL_ALLOWED_IN_LIST = ("debate-orchestrator", "merge-executor", "quality-engineer")
_MEMORY_PROJECT = frozenset({"rf-task-builder", "rf-task-researcher"})
_OMIT_CLAUDE_MD = frozenset(
    {"audit-comparator", "audit-validator", "evidence-validator"}
)
_REPO_RULES_HEADING = "## Repo Rules (IronClaude)"
_RF_WITHOUT_SKILL = ("rf-analyst", "rf-qa", "rf-qa-qualitative")
_OWNER_YES = "the change needs the issue 769 owner's yes before the pin is refreshed"
# The plugin mirror has no copy of these two agents; any other missing copy is a failure.
_NO_PLUGIN_COPY = ("debate-orchestrator", "merge-executor")


def _split(text: str) -> tuple[str, str]:
    m = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    assert m, "no frontmatter"
    return m.group(1), m.group(2)


def _scalar(fm: str, key: str) -> str | None:
    m = re.search(rf"^{key}:[ \t]*([^\s#]+)", fm, re.M)
    return m.group(1) if m else None


def _items(fm: str, key: str) -> list[str] | None:
    """Items of a comma line (`k: A, B`, optional brackets) or a YAML list; None if absent."""
    m = re.search(rf"^{key}:[ \t]*(.*)$", fm, re.M)
    if not m:
        return None
    inline = m.group(1).split("#", 1)[0].strip().strip("[]")
    if inline:
        return [t.strip() for t in inline.split(",") if t.strip()]
    items: list[str] = []
    for line in fm[m.end() :].splitlines()[1:]:
        item = re.match(r"\s*-\s*([^\s#]+)", line)
        if item:
            items.append(item.group(1))
        elif line.strip() and not line.strip().startswith("#"):
            break
    return items


def _agent_names(root: Path) -> list[str]:
    return sorted(p.stem for p in root.glob("*.md") if p.name != "README.md")


def _read(root_key: str, name: str) -> str | None:
    path = _AGENT_DIRS[root_key] / f"{name}.md"
    return path.read_text(encoding="utf-8") if path.is_file() else None


def _missing_artifact_tools(text: str) -> set[str]:
    fm, _ = _split(text)
    return set(_ARTIFACT_TOOLS) - set(_items(fm, "disallowedTools") or [])


def _has_memory_project(text: str) -> bool:
    return _scalar(_split(text)[0], "memory") == "project"


def _omits_claude_md(text: str) -> bool:
    return _scalar(_split(text)[0], "omitClaudeMd") == "true"


_CASES = [
    (root, name) for root in _AGENT_DIRS for name in _agent_names(_AGENT_DIRS[root])
]


def test_agent_directories_are_populated() -> None:
    assert _agent_names(_AGENT_DIRS["src"]), (
        "no agent files under src/superclaude/agents"
    )
    assert _agent_names(_AGENT_DIRS["plugin"]), (
        "no agent files under plugins/superclaude/agents"
    )


@pytest.mark.parametrize("root", list(_AGENT_DIRS))
@pytest.mark.parametrize("name", _ARTIFACT_BLOCKED)
def test_artifact_tools_stay_disallowed(root: str, name: str) -> None:
    text = _read(root, name)
    if text is None:
        # Only the two known agents may lack a plugin copy; any other absence fails.
        assert root == "plugin" and name in _NO_PLUGIN_COPY, (
            f"{root} copy of {name} is missing; only {list(_NO_PLUGIN_COPY)} may lack "
            f"a plugin copy; {_OWNER_YES}"
        )
        pytest.skip(f"no {root} copy of {name}")
    missing = _missing_artifact_tools(text)
    assert not missing, (
        f"{root} {name}: disallowedTools lost {sorted(missing)}; {_OWNER_YES}"
    )


@pytest.mark.parametrize("root", list(_AGENT_DIRS))
def test_no_other_agent_carries_all_three_artifact_tools(root: str) -> None:
    """The 20 named agents are the whole set, not a floor."""
    holders = {
        name
        for name in _agent_names(_AGENT_DIRS[root])
        if not _missing_artifact_tools(_read(root, name) or "")
    }
    extra = holders - set(_ARTIFACT_BLOCKED)
    assert not extra, (
        f"{root}: agents outside the 20 now hold all three Artifact tools in "
        f"disallowedTools: {sorted(extra)}; {_OWNER_YES}"
    )
    if root == "src":
        assert holders == set(_ARTIFACT_BLOCKED), (
            f"src: expected exactly the 20 named agents, got {sorted(holders)}; "
            f"{_OWNER_YES}"
        )


@pytest.mark.parametrize("name", _SKILL_ALLOWED_IN_LIST)
def test_skill_is_not_disallowed_on_three_agents(name: str) -> None:
    for root in _AGENT_DIRS:
        text = _read(root, name)
        if text is not None:
            listed = _items(_split(text)[0], "disallowedTools") or []
            assert "Skill" not in listed, (
                f"{root} {name}: `Skill` was added to disallowedTools; {_OWNER_YES}"
            )


@pytest.mark.parametrize(("root", "name"), _CASES)
def test_memory_project_only_on_two_rf_agents(root: str, name: str) -> None:
    text = _read(root, name)
    assert text is not None
    assert _has_memory_project(text) == (name in _MEMORY_PROJECT), (
        f"{root} {name}: `memory: project` belongs only on {sorted(_MEMORY_PROJECT)}; "
        f"{_OWNER_YES}"
    )


@pytest.mark.parametrize(("root", "name"), _CASES)
def test_omit_claude_md_only_on_three_validators(root: str, name: str) -> None:
    text = _read(root, name)
    assert text is not None
    if root == "plugin":
        # The plugin mirror carries no copy of the three validators today; never more than src.
        assert not _omits_claude_md(text) or name in _OMIT_CLAUDE_MD, (
            f"plugin {name}: `omitClaudeMd: true` is allowed only on "
            f"{sorted(_OMIT_CLAUDE_MD)}; {_OWNER_YES}"
        )
    else:
        assert _omits_claude_md(text) == (name in _OMIT_CLAUDE_MD), (
            f"{name}: `omitClaudeMd: true` belongs only on {sorted(_OMIT_CLAUDE_MD)}; "
            f"{_OWNER_YES}"
        )


@pytest.mark.parametrize("name", sorted(_OMIT_CLAUDE_MD))
def test_omit_claude_md_agents_keep_the_repo_rules_block(name: str) -> None:
    text = _read("src", name)
    assert text is not None
    body = _split(text)[1]
    assert body.count(f"\n{_REPO_RULES_HEADING}\n") == 1, (
        f"{name}: the `{_REPO_RULES_HEADING}` block must stay while omitClaudeMd is on; "
        f"{_OWNER_YES}"
    )


@pytest.mark.parametrize("name", _RF_WITHOUT_SKILL)
def test_three_rf_agents_have_no_skill_tool(name: str) -> None:
    text = _read("src", name)
    assert text is not None
    tools = _items(_split(text)[0], "tools") or []
    assert "Skill" not in tools, f"{name}: `Skill` is back in tools; {_OWNER_YES}"


# --- negative checks on in-memory text: the rules above must be able to fail ---

_SAMPLE = "---\nname: x\ndisallowedTools: Artifact, ArtifactComments, ArtifactData\n---\nbody\n"


def test_missing_artifact_tool_is_detected() -> None:
    assert _missing_artifact_tools(_SAMPLE) == set()
    broken = _SAMPLE.replace(", ArtifactData", "")
    assert _missing_artifact_tools(broken) == {"ArtifactData"}


def test_extra_disallowed_tool_is_accepted() -> None:
    wider = _SAMPLE.replace("ArtifactData", "ArtifactData, WebSearch")
    assert _missing_artifact_tools(wider) == set()


def test_extra_memory_project_line_is_detected() -> None:
    assert not _has_memory_project(_SAMPLE)
    assert _has_memory_project(
        _SAMPLE.replace("name: x\n", "name: x\nmemory: project\n")
    )


def test_yaml_list_tools_are_read() -> None:
    fm = "name: x\ntools:\n  - Read   # note\n  - Skill\nmodel: inherit"
    assert _items(fm, "tools") == ["Read", "Skill"]


# --- body pins: sha256 of the text after the closing `---` of the frontmatter ---
# The frontmatter is outside the hash, so the `model:` lines of issue 916 do not matter.

_BODY_SHA256 = {
    "audit-analyzer": "e66772f34d3e60d907b3c20e6a302c0ba40c6a8a541105c1db350e41b19ddd23",
    "audit-comparator": "64d5757eae93aea50641ccd7c7961529e717ead6463f25649938b4dbaff19bc8",
    "audit-consolidator": "a6ea78d5b5ede90a642cfcd8ea6c7871f3677ae1cda13e7253f8c750b3c310c2",
    "audit-scanner": "a5cc7a0ae15128d78b4b56082b6a04c4dbdef4eea68f6c3445e1891ee319d0b9",
    "audit-validator": "5b0f1a7d6fac8c54dceae5cc74dda770fff6551e360d30fcf6f0d7b0d35ea07c",
    "auggie-reviewer": "7c8640e4f2213dddde74817f08dd281da0d089db4866eed593eb0d4094304e64",
    "backend-architect": "b3ea59305ca332d9d8d2d0326e09ce997de885167051e2bf52fae8e52496d961",
    "business-panel-experts": "e7c1bcc530fb9bb891dca482c7ed0118e7c1973650822de40b9f6f0fc172774e",
    "confidence-calibrator": "6ae391699c53c6ab9fa3d4db6d663b62f7f10056628256df974a7e975514abfc",
    "debate-orchestrator": "30d0e4e7f646db05646c48af643cf7258707b787f7487cf5ca356518795ee99d",
    "deep-research-agent": "398da94ac36a1018c1ac61f34aff417e737bf2f318c61177f8b5607e74df1d58",
    "deep-research": "7f0fb49af990a9aee5132e5ee737a756dccb7191c607e6eb43881bbfd4105e82",
    "devops-architect": "9aa0ae1329611824a71473b34191f5a8f6394082a5c403d9dfa5c733a1c216f2",
    "eval-docs-loader": "3899059ce135ecdf86ae67181d730861e72761529fcb5528ac3e9fe4ce63bef4",
    "eval-run-reporter": "e96646d2fe03e0331177aaad5c157f4c36cfb720c707180ceab97127faed0a45",
    "eval-suite-author": "e2d33832f8d257bb6a869c3c687c0ca83177cfe8c8286035c6c9a547250f6ff5",
    "evidence-validator": "474b3471081c4d5170b990b4ca9bb380239e4abeb3528cde8b531b2eb49bc69b",
    "finding-grader": "33baca0c1d0163e4285326ca6a9d84e88af8f6dd7b7a4ad77f322da56dc66166",
    "frontend-architect": "048a938cc4755a429ee14a9ff72d731a6527e76b70bb5b400c27035141f8a845",
    "implement-retry-adviser": "eabf519feba5e9eb673df8177bd2d39605016c47a392482399b2022afa0411d3",
    "issue-estimator": "718e479688419a6c12ee85c9070857d6f3e4f5ffd4b6de3e378d848c667e40ab",
    "issue-judge-t1": "c6a345d61c5d2aeb2dbb74103dbc6e871adff466a060061f42ec25e35b5a3588",
    "issue-judge-t2": "e7dee4d6be870d2c66e8fa45a72cbc739415e84c69b7e618a6f0a3b7d3962a9d",
    "issue-judge-t3": "e4a0b69b6ea5977f9e149f933be46e51a3af55dee5788fb0a4e645386e273ce4",
    "issue-worker-t1": "630da100a5d174b2dffd8970a7328adddc07f3fd41274ee2ed2629bb39babc10",
    "issue-worker-t2": "156a63725e914ea125ad6bab669702fcee850631225f3b1b095df340d8edfb90",
    "issue-worker-t3": "62adc5064594d37c733bcc96347c43cf8f4d46667af36bd88cdfdc503b554f80",
    "learning-guide": "8042276a727a0846b50c5199987455f2ca8581e3c80ad09c5937fb72b7777b57",
    "merge-executor": "faf63228a7d7198c88ab39a6ea4afcf4b5f2231d2fb503f65325d45a7047f433",
    "performance-engineer": "29222cebdc4b7a6287d7ef95e1f81edf07246db21ebd45f372a1b8750e9b98b8",
    "pm-agent": "de1a86fe3e3199dadff1a7db3eb2462111cf628ad598625eeca25d409fd36d1b",
    "python-expert": "a1569f6415eb03d608f8ead3405dbc07d7b7fa56506120e21598ffebea4c2114",
    "quality-engineer": "1a8fc15ad749d87f5dfff01dbd687a8654f61c334ece0e9ca62cc528cee030c7",
    "refactoring-expert": "7c25ff7fe24759da847ae3a210a7b6f5981e57cbff0fdf9d4673d1e9eeff86ab",
    "reflect-reviewer": "b54c9b45a7faf8903b6318002ee58a2e14df941ba6fde2f9ec36d68a2988a115",
    "repo-index": "d87d317bca699811b7e71ba7c7565178d651322795f5570a9ddb85778843a9e5",
    "requirements-analyst": "ff8ce4da3a648a5d23650f250a0c7f0866b36f0cfc8d7b81cd6b30a376ae0627",
    "reuse-auditor": "7b6e91be4a00082b086249170caced7511c7eb0508aa916aa893946838ded07e",
    "rf-analyst": "29fcd73a75d596f8c3976b9665f3aa4ec3b86b3ea4a496a27f7965ae3822ef33",
    "rf-assembler": "e4687fc9061b9c9756439534bd624c5bf24b387eeda9662429a34804395882db",
    "rf-qa-qualitative": "be94f9ee32ae3ea540d0d87e5de6daed7c2b17fb500960d62637735c057fbbd9",
    "rf-qa": "360619e44c1dddeb19d56249869e354ca16b2dabe8a1a39072c32312562a67a3",
    "rf-task-builder": "af6fb7997f6ccdaa175883c7d6ffb51b27dd35225c7fc417c5a36f1455e2d122",
    "rf-task-executor": "b0e0e802c4931de238db179352b35809f273eea841fd731cbe8461f1b01f9b24",
    "rf-task-researcher": "14200105d76ad6daed93190079f6521131d657fb112276ae3698641e3b4ddd74",
    "rf-team-lead": "ee2fdc3199d3f642e25135f27a00308f7298fd6c1dcd0822fadae8acdcc4aaf7",
    "root-cause-analyst": "102d1e2d5893572fa9c776f248864fd783900fcc0809690416454f9b74841aa5",
    "security-engineer": "65ed915eb893bff8e2ef553e3151d239a561afac762958aeb2a05cf290e6f35a",
    "self-review": "d6c683372c918b6699703ee27001087b2d675c144a6fc6d5de1c0a771cfccc5f",
    "socratic-mentor": "f89e0f24170e0d586c9c0ac2a8f35f33a03c17341a3fd93f22f7a0a30b65aab4",
    "system-architect": "3d6c894f89c93466eb7f23b019048ba61ad01ad9e0501a6f8d21e602f8d8864c",
    "technical-writer": "06eb72075b6fc30378a1199abeed4ec2d6ff532ce31c38f41d6573760e611ed9",
    "troubleshoot-analyst": "b1c6249ec7b7f9ab2eace44783c84fae769fcbec8f80108f6168c35560505e2f",
    "workflow-reviser": "809017050aeb5dacd58be051561e1658e8b15df0591a40d683209689823e9e30",
}


def _body_sha256(text: str) -> str:
    return hashlib.sha256(_split(text)[1].encode()).hexdigest()


def test_every_agent_file_has_a_body_pin_and_every_pin_a_file() -> None:
    files = set(_agent_names(_AGENT_DIRS["src"]))
    pins = set(_BODY_SHA256)
    assert files == pins, (
        f"unpinned agents: {sorted(files - pins)}; pins without a file: "
        f"{sorted(pins - files)}; {_OWNER_YES}"
    )


@pytest.mark.parametrize("name", sorted(_BODY_SHA256))
def test_agent_body_is_unchanged(name: str) -> None:
    text = _read("src", name)
    assert text is not None, f"src/superclaude/agents/{name}.md is missing"
    assert _body_sha256(text) == _BODY_SHA256[name], (
        f"{name}: the agent body changed; {_OWNER_YES}"
    )


def test_body_pin_detects_a_one_character_edit() -> None:
    assert _body_sha256(_SAMPLE) != _body_sha256(_SAMPLE.replace("body", "bodz"))
