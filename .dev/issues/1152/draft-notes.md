# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- The named coordinator skill directory and command are absent in this checkout; inspect merged PR #1124 before implementation. Source: Glob `src/superclaude/skills/sc-coordinator-protocol/**`; source tree discovery `src/superclaude/**`.
- Reflect shadow mode adds panel telemetry without changing the authoritative legacy verdict, rather than showing two alternative skill pipelines in one eval. Source: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:338-342`.
- The shadow model-combinations experiment compared separately launched runs; it does not establish two pipeline variants in one run. Sources: `.dev/eval-workspaces/shadow-model-combos/PLAN.md:122-127`, `.dev/eval-workspaces/shadow-model-combos/FINDINGS.md:1-3`.
- `/sc:cli-eval` supports suite creation and supervision of existing suite runs, with `superclaude eval` entry points. Sources: `~/.claude/commands/sc/cli-eval.md:14-28,43-54`; `src/superclaude/cli/eval/commands.py:1-5`.
- Related candidates #531, #487, #550, #920, #924, #992, #1115, #290, #716, #917 and #520 are possible related work, not confirmed duplicates. Source: `scout.md:37-53` in this draft directory.
- Quick analysis used Glob, Grep and Read because codegraph lookup and Auggie MCP were unavailable; graph CLI status was fresh at 2026-12-03T15:33:12Z and lookup access was unlisted. Source: session tool list and guarded `codegraph status`.
- Medium priority follows the planned feature trigger. Source: `~/.claude/skills/sc-issue-protocol/refs/create.md:73-82`.
- Assumption: integration is the base branch for later development PRs; check the current base before planning. Source: project `CLAUDE.md`, Git Workflow.
- Assumption: brainstorm, workflow, implement and PR submission are later steps after the brief and owner decisions, not permission to create sub-issues now. Sources: description.md:5 and project `CLAUDE.md`, development workflow.
- Assumption: focused tests can be added alongside `tests/cli/eval/test_eval_run.py` if that eval integration changes, and coordinator contract checks should cover placeholders and templates; exact names depend on the design. Source: `tests/cli/eval/test_eval_run.py`, description.md:67-74.
- Assumption: run `uv run pytest tests/cli/eval/test_eval_run.py -v` if that integration is changed, and require passing focused tests and regression gates. Sources: `tests/cli/eval/test_eval_run.py`, project `CLAUDE.md`, Required Commands.
- The proposed full regression gates are `make test`, `make lint`, and `make verify-sync`. Source: project `CLAUDE.md`, Essential Commands.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

None
