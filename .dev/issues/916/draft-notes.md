# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. -->

- The 50 Markdown files include `README.md`, which is not an agent definition; counts otherwise match the stated 12/2/3/33 breakdown. Source: Glob `src/superclaude/agents/*.md`, Grep `^model:` under that directory.
- The only model-setting skill in the specified scope is `src/superclaude/skills/sc-bare-review/SKILL.md:5` (`sonnet`); no direct `src/superclaude/commands/*.md` file has a `model:` line. Source: Grep `^model:` in those scopes.
- The policy tests enforce aliases and exceptions and contain a specific audit-scanner assertion. Source: `tests/skills/test_model_alias_policy.py:24-33`, `:83-101`, `:199-206`.
- The model alias reference documents the existing policy and workspace behavior. Source: `docs/reference/model-aliases.md:3-18`, `:20-40`.
- Additional possible related issues #393, #546, #408, #395, #517, #392, #737, #769, #879, #339, #609, #710, #523, #901, #834, #668, #512, #346 and #655. Source: `scout.md:45-65`.
- Medium priority is assigned for a planned feature; no work blocked by this feature itself is established. Source: `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:73-82`, `description.md:15-17`.
- Base branch is integration. Source: orchestrator instruction.
- The ordered workflow, full test suite, lint, sync verification and focused policy test are proposed execution and verification steps. Source: `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:63-69`, `tests/skills/test_model_alias_policy.py:83-101`, project CLAUDE.md required commands.
- Assumption: the workflow and implementation commands are appropriate once the parent decisions are available; exact model choices and fallback remain owner/parent decisions. Source: `description.md:15-25` and `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:65-71`.
- Assumption: live validation is available in a suitable workspace; exact live commands depend on #915 and are not yet determined. Source: `description.md:15-25` and `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:65-71`.
- Quick analysis used Glob, Grep and Read because codegraph and Auggie MCP tools were unavailable. Source: available tool set and analysis pass.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category, quoted user words and conflicting path:line evidence. -->

- None
