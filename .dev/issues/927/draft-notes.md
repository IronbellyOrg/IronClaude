# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Blank `ANTHROPIC_MODEL` also falls back, and explicit override takes precedence: `src/superclaude/cli/reflect/commands.py:365`.
- The existing alias policy test permits Opus and the D12 test only excludes an old dated model: `tests/skills/test_model_alias_policy.py:24,176-188`.
- D12 currently expects `--model opus` in the printed command: `docs/testing/v5.0.0/user/D12-reflect.md:223-243`.
- The command comment block also needs updating: `src/superclaude/cli/reflect/commands.py:26-36`.
- Inheritance must be checked against non-empty model validation and the `--model` path; no runtime semantics for `inherit` are assumed: `src/superclaude/cli/reflect/config.py:298-301`, `src/superclaude/cli/reflect/runner.py:496-506`.
- Alias diversity is calculated from the child environment after the dry-run gate: `src/superclaude/cli/reflect/runner.py:291-304,664-665`.
- Related issues #922 and #390: `.dev/issues/draft-20261127-211838-stop-sc-reflect-from-defaulting-its-orch/scout.md:48,57`.
- Medium priority follows the planned-feature trigger and explicit environment override provides a workaround: `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:73-82`, `src/superclaude/cli/reflect/commands.py:365`.
- Proposed tests cover unset and blank overrides, explicit Opus, launch argument behavior and alias diversity; focused and full-suite regression checks: `src/superclaude/cli/reflect/commands.py:365`, `src/superclaude/cli/reflect/runner.py:291-304,496-506,665`, `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:61-69`.
- Codegraph and Auggie MCP tools were unavailable; quick pass used Read and Grep, and did not run runtime tests. Source: available session tool list and analysis pass.
- Assumption: the normal planned implementation workflow is appropriate after the owner chooses the default; source: `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:68` and requested integration base.
- Assumption: existing reflect test fixtures can exercise the behavior without live model calls; source: `tests/cli/reflect/` and static codebase pass.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
