# Draft notes

## New material

- User story, acceptance checkboxes and grouping restate the requested flow as observable outcomes; source: description.md:3-36.
- The code-review research prompt and its pass/fail validation checks, branching, artifact and no-product-code instructions were added verbatim from recommend-code-review-prompt.md:37-52.
- The issue links and overlap warning come from scout.md:37-77; relatedness is based on their listed titles, not a full issue review.
- Existing evaluation options and output formats: src/superclaude/cli/eval/commands.py:1553-1604.
- Review Panel resolution: src/superclaude/cli/review/panel_cmd.py:1-24. Watcher predicates and discovered labels: src/superclaude/cli/issue_watch/predicates.py:1-5,87-95; watcher and review module paths from Glob.
- ccsession model list, existing workflows, eval workspace location and Swarm CLI paths from Glob and src/superclaude/cli/swarm/__init__.py:1-7,75-82. Specific prior experiments, proxy discovery interface and table implementation were not established.
- Codegraph status and fallback: codegraph status and date command, 2026-11-27T19:48:09Z; lookup MCP tools and Auggie were unavailable.
- Medium priority follows the planned-feature trigger in /home/coder/.claude/skills/sc-issue-protocol/refs/create.md:73-82.
- Ordered implementation workflow, repo and base branch, component-level steps and test plan are additions based on the codebase pass, template and delegation instructions; existing eval tests found under tests/cli/eval/ and regression commands from project CLAUDE.md.
- Assumption: Filing this issue requests the work; filing it does not itself change the watcher or build the pipeline. Source: description.md:3-36.
- Assumption: The implementation plan chooses the model discovery interface, table storage and scheduling details after investigation; these are not established by this quick pass. Source: codebase pass.
- Assumption: Exact new test paths follow the implementation design. Source: codebase pass and tests/cli/eval/test_eval_run.py discovered by Glob.

## Contradictions

None
