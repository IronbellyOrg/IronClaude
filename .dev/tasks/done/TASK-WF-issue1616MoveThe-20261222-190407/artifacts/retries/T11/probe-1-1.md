3ce46422a57f75f62dca61abb2d4c209c5e12a6b
## family named-model-not-guaranteed
form: a sentence that says a named model pin is the model that serves the agent.
command: grep -n -F "is the model that serves you" src/superclaude/agents/issue-allowed-files.md
before: src/superclaude/agents/issue-allowed-files.md:11
coupled: tests/agents/test_agent_frontmatter_policy.py (body hash of this agent). The same sentence in six older agent files is outside this task.
after: no hit

## family eval-model-count
form: the eval named by the required minimum of six, although eight candidates ran.
command: grep -n -i -F "six-model" docs/reference/model-aliases.md tests/skills/test_model_alias_policy.py src/superclaude/agents/issue-allowed-files.md
before: docs/reference/model-aliases.md:43, tests/skills/test_model_alias_policy.py:38
coupled: none
after: no hit
