# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Ready currently fails the Project check; accepted statuses are Research, Spec, Plan and Debug (`src/superclaude/cli/issue_watch/predicates.py:300-313`).
- Pipeline is a Project item single-select field rather than a label (`src/superclaude/cli/issue_watch/github.py:99-110`).
- Existing stage mappings and their stage commands are recorded (`src/superclaude/cli/issue_watch/launch.py:33-45`; `src/superclaude/skills/sc-issue-protocol/refs/claim.md:80-81`).
- The no-stage claim uses recommendation and prepares a next-steps chain (`src/superclaude/skills/sc-issue-protocol/refs/claim.md:80-84`).
- Full leaves changes uncommitted and unpushed; Full Submit commits, pushes and submits without merging (`src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:18-36`).
- Eligibility, normal claim steps, prompt validation, failed prerequisites and launch revalidation are explicit testable criteria (`src/superclaude/cli/issue_watch/cycle.py:1000-1037`, `:1055-1151`; `src/superclaude/skills/sc-issue-protocol/refs/claim.md:47-84`; `src/superclaude/cli/issue_watch/launch.py:33-37`).
- Existing None and Worktree boundaries and safety gates are retained (`src/superclaude/skills/sc-issue-protocol/refs/claim.md:82-84`, `:94-95`).
- The launch prompt is built in launch.py, not generate.py; inspect generate.py only for affected guidance (`src/superclaude/cli/issue_watch/launch.py:120-150`; `src/superclaude/cli/issue_watch/generate.py`).
- #891, #944 and #946 are the Implement precedent; #891's closeout states the full live pipeline behavior was not confirmed (command: `gh issue view 891 --repo IronbellyOrg/IronClaude --json title,body,comments,url`; `gh pr view 944 --repo IronbellyOrg/IronClaude --json title,files,url`).
- Possible overlaps #773, #770, #761, #717 and #918 come from the scout lookup (`scout.md:37-62`).
- Quick analysis used Glob, Grep and Read; Codegraph index was fresh at 2026-12-02T05:44:05Z but lookup MCP tools and Auggie were unavailable; no runtime verification was performed (command: guarded `codegraph status`; tool list).
- Medium priority follows the planned-feature trigger (`~/.claude/skills/sc-issue-protocol/refs/create.md:73-82`).
- The ordered workflow, integration base, source and test file list and regression gate are the proposed execution plan (`src/superclaude/cli/issue_watch/launch.py:120-150`; `~/.claude/skills/sc-issue-protocol/refs/create.md:63-69`).
- Assumption: Ready with an empty or `None` Pipeline keeps existing `none` behavior, and Ready with `Worktree` keeps the existing approval boundary (`src/superclaude/cli/issue_watch/launch.py:63-70`; `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:22-25`).
- Assumption: automated checks use mocked GitHub, Orca and agent calls rather than modifying a live Project or opening a live PR.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
