b86492bd6ae1f6b9f3da2dcfa6048e23b31868b4
family=pin-messages
defect form: an assert of a pin has no message, or a message that does not name the issue 769 owner's yes
command: grep -nE '^ *assert ' tests/agents/test_agent_frontmatter_policy.py
coupled sites: the assert lines inside test_artifact_tools_stay_disallowed, test_skill_is_not_disallowed_on_three_agents, test_memory_project_only_on_two_rf_agents, test_omit_claude_md_only_on_three_validators, test_omit_claude_md_agents_keep_the_repo_rules_block, test_three_rf_agents_have_no_skill_tool
before:
56:    assert m, "no frontmatter"
111:    assert _agent_names(_AGENT_DIRS["src"]), (
114:    assert _agent_names(_AGENT_DIRS["plugin"]), (
125:        assert root == "plugin", f"src/superclaude/agents/{name}.md is missing"
128:    assert not missing, (
138:            assert "Skill" not in (_items(_split(text)[0], "disallowedTools") or [])
144:    assert text is not None
145:    assert _has_memory_project(text) == (name in _MEMORY_PROJECT), (
153:    assert text is not None
156:        assert not _omits_claude_md(text) or name in _OMIT_CLAUDE_MD
158:        assert _omits_claude_md(text) == (name in _OMIT_CLAUDE_MD), (
166:    assert text is not None
168:    assert body.count(f"\n{_REPO_RULES_HEADING}\n") == 1, (
176:    assert text is not None
177:    assert "Skill" not in (_items(_split(text)[0], "tools") or [])
186:    assert _missing_artifact_tools(_SAMPLE) == set()
188:    assert _missing_artifact_tools(broken) == {"ArtifactData"}
193:    assert _missing_artifact_tools(wider) == set()
197:    assert not _has_memory_project(_SAMPLE)
198:    assert _has_memory_project(
205:    assert _items(fm, "tools") == ["Read", "Skill"]
after:
57:    assert m, "no frontmatter"
112:    assert _agent_names(_AGENT_DIRS["src"]), (
115:    assert _agent_names(_AGENT_DIRS["plugin"]), (
126:        assert root == "plugin", f"src/superclaude/agents/{name}.md is missing"
129:    assert not missing, (
140:            assert "Skill" not in listed, (
148:    assert text is not None
149:    assert _has_memory_project(text) == (name in _MEMORY_PROJECT), (
158:    assert text is not None
161:        assert not _omits_claude_md(text) or name in _OMIT_CLAUDE_MD, (
166:        assert _omits_claude_md(text) == (name in _OMIT_CLAUDE_MD), (
175:    assert text is not None
177:    assert body.count(f"\n{_REPO_RULES_HEADING}\n") == 1, (
186:    assert text is not None
188:    assert "Skill" not in tools, f"{name}: `Skill` is back in tools; {_OWNER_YES}"
197:    assert _missing_artifact_tools(_SAMPLE) == set()
199:    assert _missing_artifact_tools(broken) == {"ArtifactData"}
204:    assert _missing_artifact_tools(wider) == set()
208:    assert not _has_memory_project(_SAMPLE)
209:    assert _has_memory_project(
216:    assert _items(fm, "tools") == ["Read", "Skill"]
