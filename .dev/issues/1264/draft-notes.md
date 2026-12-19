# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Contract S3, S11, S12, L1–L5, protections, sweep cadence and failover evidence limits: `src/superclaude/core/WORKER-CONTRACT.md:139-143,160-175,194-222`.
- `/sc:sweep` is read-only, project-scoped and not automatically started: `src/superclaude/commands/sweep.md:12-22,42`.
- Coordinator protocol defers to the worker contract: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:96-100`.
- Observer adapter is read-only and forbids send, and parser reads worker-list pages: `src/superclaude/cli/observe/adapter.py:1-6,29-49`, `src/superclaude/cli/observe/parse.py:1-5`.
- Orca documents raw control bytes, interrupt-style input, and typed-send observation; actual key delivery is unverified: `orca terminal send --help`.
- Issue details for #757 and #1210 were not fetched; descriptions and states are attributed to the user's description rather than independently verified.
- Codegraph status was fresh but MCP lookup tools and Auggie were unavailable; used Glob, Grep and Read: `codegraph status`, `~/.claude/commands/sc/analyze.md:28-36`.
- Positive evidence, immediate recheck, fail-closed behavior, protected sessions, incomplete discovery reporting and preservation of the read-only boundary are proposed safety constraints derived from `src/superclaude/core/WORKER-CONTRACT.md:215-223` and `src/superclaude/commands/sweep.md:12-22`.
- Proposed allowed paths, 500-line estimate, stop-and-ask rule, workflow commands, rollback and test gates follow the filing template and `~/.claude/skills/sc-issue-protocol/refs/create.md:78-99`; test file exists at `tests/skills/test_worker_contract.py`.
- Assumption: an existing host can cover all session categories within the allowed files; otherwise stop and ask.
- Assumption: one recovery attempt per incident, counting uncertain sends, is an initial cap; substantive resumed work followed by a distinct hang defines a new incident.
- Assumption: a no-progress threshold greater than 45 seconds is a starting proposal, not proof of failover completion; require positive evidence or fail closed.
- Assumption: detector tests can live under `tests/observe/`; ask if the selected host needs another test path.
- Proposed verification of literal Escape, safe prompt, receipt handling, durable accounting and negative detector cases follows the contract safety constraints and `orca terminal send --help`.
- High priority uses the blocked-work trigger in `~/.claude/skills/sc-issue-protocol/refs/create.md:90-99`.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

None
