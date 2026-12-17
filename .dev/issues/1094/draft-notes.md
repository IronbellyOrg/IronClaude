# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Reproduction steps are derived from observation 1 in description.md, not a new live reproduction.
- High impact severity and host-sharing blast radius are assessments based on the reported cross-project read and relay in description.md.
- Urgent security-exposure priority is an assessment based on the reported cross-project read and relay and the priority rules in /home/coder/.claude/skills/sc-issue-protocol/refs/create.md.
- Assumption: project scope is an intended information boundary, not just a convenience.
- Contract liveness, WC-16, WC-18 and issue pipeline context: src/superclaude/core/WORKER-CONTRACT.md:129, :322, :326, :353 as read from origin/integration.
- Routing guide Orca coordination context: src/superclaude/core/HOW-WE-WORK.md:367.
- Contract wording test pattern: tests/skills/test_worker_contract.py:25.
- Sweep skill delegates to the CLI and CLI validates root and Run IDs: src/superclaude/skills/sc-sweep-protocol/SKILL.md:15 and src/superclaude/cli/sweep/commands.py:64, :87.
- Coder launch prompt contains no listing filter: /usr/local/bin/coordinator-ensure:37.
- Analysis tool availability and fallback: codegraph status and session tool list; Auggie MCP tools were not listed.
- Related issues #725, #757, #761, #777, #716, #980, #801 and #781 are from scout.md; open #1091 and open pull request #1087 are from gh issue view.
- Repo, base branch, ordered workflow commands, source-first sync, plugin copy and test file requirements were supplied in the drafting task.
- Assumption: wording and regression tests can establish the rule without changing the sweep CLI in this issue.
- Test removal check, targeted test invocation and regression gate are derived from the requested test plan and tests/skills/test_worker_contract.py:25.
- Assumption: the test environment has the project's dependencies installed.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
