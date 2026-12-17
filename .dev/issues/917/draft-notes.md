# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Proposed five agent filenames: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md:359` through 363.
- Existing review command and checking modules: Glob `src/superclaude/cli/review/**/*`.
- Codegraph and Auggie MCP tools were unavailable; the quick codebase pass used Glob and Grep.
- Medium priority follows the planned-feature trigger: `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:79`.
- Assumption: integration is the implementation base branch, to be confirmed at execution; project workflow in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md`.
- Assumption: a planned implementation and PR are wanted after the blocking owner decisions; workflow commands follow `/home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md`.
- Assumption: repository-wide pytest, lint and sync gates apply to the implementation; project commands in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md`.
- Assumption: exact new test paths are chosen with the implementation.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
