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
# The 17 agents with no `tools:` list that must keep the three Artifact tools out.
_ARTIFACT_BLOCKED = (
    "backend-architect",
    "debate-orchestrator",
    "devops-architect",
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
_MEMORY_PROJECT = frozenset()
_OMIT_CLAUDE_MD = frozenset(
    {"audit-comparator", "audit-validator", "evidence-validator"}
)
_REPO_RULES_HEADING = "## Repo Rules (IronClaude)"
_RF_WITHOUT_SKILL = ("rf-qa", "rf-qa-qualitative")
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
    """The 17 named agents are the whole set, not a floor."""
    holders = {
        name
        for name in _agent_names(_AGENT_DIRS[root])
        if not _missing_artifact_tools(_read(root, name) or "")
    }
    extra = holders - set(_ARTIFACT_BLOCKED)
    assert not extra, (
        f"{root}: agents outside the 17 now hold all three Artifact tools in "
        f"disallowedTools: {sorted(extra)}; {_OWNER_YES}"
    )
    if root == "src":
        assert holders == set(_ARTIFACT_BLOCKED), (
            f"src: expected exactly the 17 named agents, got {sorted(holders)}; "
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
def test_no_agent_carries_memory_project(root: str, name: str) -> None:
    text = _read(root, name)
    assert text is not None
    assert _has_memory_project(text) == (name in _MEMORY_PROJECT), (
        f"{root} {name}: `memory: project` is allowed on no agent {sorted(_MEMORY_PROJECT)}; "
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
def test_rf_qa_agents_have_no_skill_tool(name: str) -> None:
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
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "audit-analyzer": "4f8209101fe52351da6e3e4db1b9f0b5e32d45465379932d9d4a8647c8991cc5",
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "audit-comparator": "84013e7d8d01932de75a46173be5adf0a7b90fe65e0f650439586d0ded917dfd",
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "audit-consolidator": "99ee4422b4b36d1aa5ec694e71a8af170df295b6f03601244c79d91d951583ea",
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "audit-scanner": "d18572fb7a97a62e1ebf7038dc52c6120c7d580db548b86e198a520ee1bacbee",
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "audit-validator": "30fd82c4a33d89a9111a8e0ee9f206f85c30ec2d03172c08d77e8e589b756960",
    # Issue 1793: the agent is now the blind second reviewer of /sc:auggie-review, with no
    # shell and no write tool. Owner's yes to the new text and to refreshing this pin:
    # "1793 - yes.", chat, 2026-12-25, relayed by the coordinator. Refreshed once more for
    # the rule that lets the agent ask for a copy of a file outside the diff.
    "auggie-reviewer": "6bf9b512ef1bb99b30780b060db3e8c3f97f60d0837dda5b4147fbe022849171",
    "backend-architect": "b3ea59305ca332d9d8d2d0326e09ce997de885167051e2bf52fae8e52496d961",
    "confidence-calibrator": "6ae391699c53c6ab9fa3d4db6d663b62f7f10056628256df974a7e975514abfc",
    # Issue 1689: the "Model Preference" text now says the session's model. Owner's yes to
    # rewording it and refreshing this pin: "1689 - yes", chat, 2026-12-24, relayed by the
    # coordinator.
    "debate-orchestrator": "38f467903ffd1690c3915b2e69ae3c1b860e640c71f80f035890a09e94f05f83",
    # The thirteen Decide agent files (issue 917, plan 2 Task 4). The owner answered G-769
    # "Go with glm5.4 over Grok, add the agent files"
    # (`.dev/issues/917/owner-direction-20261217-addendum-3.md`, decision 3). The ten seat
    # files share one body, so they share one pin.
    # decide-collector was refreshed for issue 1720 (the Write tool and its new rules, so it
    # can write `evidence.json`, `legend-map.json` and the snapshots). The question put to
    # the owner in chat on 2026-12-25 at 02:10 UTC: "May the Decide evidence collector get
    # the Write tool and the proposed new rules, limited to three places in its run
    # folder?" The owner's answer, typed in chat on 2026-12-25 at 02:12 UTC, relayed by the
    # coordinator: "yes".
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "decide-collector": "1641c378af0603428eda05795c186c7dfc87ec2be69ac0b093f1fcf28a6fbdd6",
    "decide-grader": "47de37a16aaf2eb8320e78a47b327e4e05328e21b1f53b10553577db6ce7eacd",
    "decide-reader": "0c8f5709d37b437c82d4e4bda21766c3a048b703a93185650687026fd70cef61",
    "decide-seat-claude-sonnet-5-6": "8400f3ddba64451f4305aa36e091ee7e8429cb9025fc9a22188c618ad8acb8e9",
    "decide-seat-glm-5-4": "8400f3ddba64451f4305aa36e091ee7e8429cb9025fc9a22188c618ad8acb8e9",
    "decide-seat-gpt-6-1-sol": "8400f3ddba64451f4305aa36e091ee7e8429cb9025fc9a22188c618ad8acb8e9",
    "decide-seat-gpt-6-1-terra": "8400f3ddba64451f4305aa36e091ee7e8429cb9025fc9a22188c618ad8acb8e9",
    "decide-seat-gpt-6-luna": "8400f3ddba64451f4305aa36e091ee7e8429cb9025fc9a22188c618ad8acb8e9",
    "decide-seat-grok-4-7": "8400f3ddba64451f4305aa36e091ee7e8429cb9025fc9a22188c618ad8acb8e9",
    "decide-seat-muse-ember-1-1": "8400f3ddba64451f4305aa36e091ee7e8429cb9025fc9a22188c618ad8acb8e9",
    "decide-seat-muse-wonder-1-0": "8400f3ddba64451f4305aa36e091ee7e8429cb9025fc9a22188c618ad8acb8e9",
    "decide-seat-muse-wonder-full-1-0": "8400f3ddba64451f4305aa36e091ee7e8429cb9025fc9a22188c618ad8acb8e9",
    "decide-seat-qwen4-max": "8400f3ddba64451f4305aa36e091ee7e8429cb9025fc9a22188c618ad8acb8e9",
    "deep-research-agent": "398da94ac36a1018c1ac61f34aff417e737bf2f318c61177f8b5607e74df1d58",
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "deep-research": "3ff8c503737245a6b3e0042d76519d3353b64e490bafdf01d22fd0a9d3c6b7ee",
    "devops-architect": "9aa0ae1329611824a71473b34191f5a8f6394082a5c403d9dfa5c733a1c216f2",
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "eval-docs-loader": "2d7964ef8d4d6f9d861d461cf457d192c28fbbe0740192fb0b4ea8a7dc584817",
    "eval-run-reporter": "e96646d2fe03e0331177aaad5c157f4c36cfb720c707180ceab97127faed0a45",
    "eval-suite-author": "e2d33832f8d257bb6a869c3c687c0ca83177cfe8c8286035c6c9a547250f6ff5",
    "evidence-validator": "474b3471081c4d5170b990b4ca9bb380239e4abeb3528cde8b531b2eb49bc69b",
    "finding-grader": "33baca0c1d0163e4285326ca6a9d84e88af8f6dd7b7a4ad77f322da56dc66166",
    # The eight handoff agents are new with issue 1402: owner 2026-12-23, relayed by the
    # coordinator in chat, "yes worker updates all four and 3 tests should pass".
    "handoff-claude-haiku": "1b92e9b7bbe84e929680194e2c43b5c36a64557c8702af8eaa8b9b7f1cf123b9",
    "handoff-gpt-6-1-sol": "1b92e9b7bbe84e929680194e2c43b5c36a64557c8702af8eaa8b9b7f1cf123b9",
    "handoff-gpt-6-1-terra": "1b92e9b7bbe84e929680194e2c43b5c36a64557c8702af8eaa8b9b7f1cf123b9",
    "handoff-gpt-6-luna": "1b92e9b7bbe84e929680194e2c43b5c36a64557c8702af8eaa8b9b7f1cf123b9",
    "handoff-grok-4-7": "1b92e9b7bbe84e929680194e2c43b5c36a64557c8702af8eaa8b9b7f1cf123b9",
    "handoff-muse-ember-1-1": "1b92e9b7bbe84e929680194e2c43b5c36a64557c8702af8eaa8b9b7f1cf123b9",
    "handoff-muse-spark-1-3": "1b92e9b7bbe84e929680194e2c43b5c36a64557c8702af8eaa8b9b7f1cf123b9",
    "handoff-muse-wonder-1-0": "1b92e9b7bbe84e929680194e2c43b5c36a64557c8702af8eaa8b9b7f1cf123b9",
    # the ninth, for the route proof the coordinator ordered on 2026-12-24
    "handoff-qwen4-max": "1b92e9b7bbe84e929680194e2c43b5c36a64557c8702af8eaa8b9b7f1cf123b9",
    "implement-retry-adviser": "1970b4128e255056ce1dbd23e51273f7c40dbc7736245dcd87927ff7c7b008a5",
    "issue-allowed-files": "42fc55683abbac6da8234a1ebf5a3f81996bcc3c009285b97cea5e7d83c8aa72",
    # Issue 1796: the agent writes its output file once, complete, and may read it back.
    # Owner's yes to the new text and to refreshing this pin: "1796 - yes", chat,
    # 2026-12-25, relayed by the coordinator.
    "issue-estimator": "8cb6e061630edeb5b04b821942323e5ae24706b0d14262e120039fd150312169",
    "issue-judge-t2": "7c3eb062c582233d6ba46a412071c441f5faf74af81df6812126e87d1e1e781b",
    "iterplan-worker": "fb74c9e4ce54bd925d7188fcf0134d0cc06177d17f4f263958ada712a028007e",
    "issue-worker-t1": "873dad828e2c8720f3b25cd08e06db4da9e08a5fb17a1e4a51dd9499e2e925ba",
    "issue-worker-t2": "89bd314da9a8c75ddf6e1ffb5b16ee08eb5b2218a70a8ef7a17af83e40bc3fbd",
    "issue-worker-t3": "b2d03868f848d78815ef76acd5de215c4ad7403a812d8e8248e9c7ffc9631222",
    "merge-executor": "faf63228a7d7198c88ab39a6ea4afcf4b5f2231d2fb503f65325d45a7047f433",
    "performance-engineer": "29222cebdc4b7a6287d7ef95e1f81edf07246db21ebd45f372a1b8750e9b98b8",
    # pm-agent was refreshed for issue 1361 (one line: summary-<timestamp>.md became
    # session-<timestamp>.md): owner 2026-12-23 02:10 UTC, relayed by the coordinator in
    # chat, "2) yes", to the question whether he approves that one-line change with the
    # refreshed body hash.
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "pm-agent": "86e5a553994c4ac54f07cc91d8078a4c6af4fb8e81f8a487993303f77dd7d813",
    "python-expert": "a1569f6415eb03d608f8ead3405dbc07d7b7fa56506120e21598ffebea4c2114",
    "quality-engineer": "1a8fc15ad749d87f5dfff01dbd687a8654f61c334ece0e9ca62cc528cee030c7",
    "refactoring-expert": "7c25ff7fe24759da847ae3a210a7b6f5981e57cbff0fdf9d4673d1e9eeff86ab",
    # The three review agents below were refreshed for issue 733 (review cap 3 to 4
    # reviews): owner decision 2026-12-14, "Cap change (3 to 4 reviews): I approve".
    # reflect-reviewer was refreshed again for issue 1454 (two grading bullets): owner
    # 2026-12-22, relayed by the coordinator in chat, "1454 and 1301 - yes the plans can
    # change the extra files" (decision D-3 of the plan, which names this agent file).
    # All three were refreshed again for issue 1413 (one clause became "outside the
    # fix-cycle cap"): owner 2026-12-26 22:03 UTC, relayed by the coordinator in chat,
    # "A4 - d1-b and yes.  Confirm that these are the only locations where the fixed
    # cycle was still listed as two."
    "reflect-reviewer": "3a462869f51c2eb1d46596277e384f2ecb4a5fb8c58d367d416e1226b1d5bb08",
    # repo-index was refreshed for issue 1788 (the index files were removed): owner chat,
    # 2026-12-27, "for my approvals coming up, run /sc:decide and decide for yourself",
    # relayed by the coordinator with decision D3-a (run 20261227T082756Z-1788-1969-1674).
    "repo-index": "e3e00b9bdd029140d16440a042dadf06925885ce2cab8734b75ea27c7f93d503",
    "requirements-analyst": "ff8ce4da3a648a5d23650f250a0c7f0866b36f0cfc8d7b81cd6b30a376ae0627",
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "reuse-auditor": "c33447acf0ee336260e58783c1d1ffe82e5fa6d1e52562f2d5ff30b821223862",
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "rf-qa-qualitative": "15e7e36b50fc9aa2adb1173362db0f92d24cfc113bce9fa272a9f988ff93aa77",
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "rf-qa": "9a74e46d21ce2fe8682d8650ea3a26f1eeefae3f21cc8f9fa959f804d5b333ef",
    "root-cause-analyst": "102d1e2d5893572fa9c776f248864fd783900fcc0809690416454f9b74841aa5",
    "security-engineer": "65ed915eb893bff8e2ef553e3151d239a561afac762958aeb2a05cf290e6f35a",
    "self-review": "d6c683372c918b6699703ee27001087b2d675c144a6fc6d5de1c0a771cfccc5f",
    # issue 1783: decided by /sc:decide under the owner's chat words of 2026-12-27,
    # "for my approvals coming up, run /sc:decide and decide for yourself".
    "socratic-mentor": "ed8f5a0d18ccd9b1c7a77d3d576b316e4460fb60a2a45aeed623d906d2f47851",
    "system-architect": "3d6c894f89c93466eb7f23b019048ba61ad01ad9e0501a6f8d21e602f8d8864c",
    "technical-writer": "06eb72075b6fc30378a1199abeed4ec2d6ff532ce31c38f41d6573760e611ed9",
    "troubleshoot-analyst": "b1c6249ec7b7f9ab2eace44783c84fae769fcbec8f80108f6168c35560505e2f",
    "workflow-reviser": "3bd2fb48e628e7fa2ca88e60a5df27326cc99cbdbaa0c065961c432774cc2eef",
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
