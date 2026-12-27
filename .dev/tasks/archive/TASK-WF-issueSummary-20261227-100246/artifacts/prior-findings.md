# Plan review 2: TASK-WF-issueSummary-20261227-095828

## In plain words

Background: an independent reviewer checked the second plan. Verdict: FAIL.
What each answer does: No answer needed.
Risks: the reviewer ran no tests.

## Findings

- R1 Blocking (Decision): Task 1 cannot meet its acceptance criteria. tests/agents/test_tavily_tool_parity.py:142-159 requires every rf-*.md agent to contain mcp__tavily__tavily_search, Tavily-first, fallback and WebSearch. Task 1 must change that test so it exempts rf-qa and rf-qa-qualitative and asserts they name no web tool.
- R2 Blocking (Decision): Task 11 only records test results; the issue requires tests, lint and sync to pass. Its acceptance criteria must require them to pass.
- R3 Blocking (Missing): nothing puts the outcome lines, each with the fixing commit, into the pull request description. Task 11 must say its file is the description text, one line per finding, with the commit of each fix added after the commit is made and before the pull request is opened.
- M1 Medium: Task 2 misses save instructions in the cleanup-audit skill's rules/pass1-surface-scan.md:92-97, rules/pass2-structural-audit.md:105-107, rules/pass3-cross-cutting.md:89-91, rules/verification-protocol.md:85 and SKILL.md:76.
- M2 Medium: tests/audit/test_agent_regression.py:77-80 requires audit-scanner to keep the text "Incremental Save Protocol"; Task 2 must keep that heading.
- M3 Medium: Task 7 must keep exactly 2 matches of "Skill sc:task-protocol" in commands/task.md (docs/testing/release/G02-plan-implement.md:59) and update the comments at src/superclaude/cli/eval/suites/task_classification_contract.yaml:14-15 and 59-60.
- N1 Note: rf-qa.md SendMessage lines are 50 and 475, not 17 and 442.
