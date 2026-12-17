# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Versioned, declarative, source-agnostic contract, such as JSON Schema with a schema version; and independence from report entries and the work report skill: drafting instructions.
- Related issues #409, #706, #716 and #718, and #718's dropped report entries: scout.md:38-47 and drafting instructions.
- #795 and #720 closed as not planned: drafting instructions.
- Observer view model: src/superclaude/cli/observe/view.py:1-6.
- Sweep Markdown and versioned JSON renderer: src/superclaude/cli/sweep/report.py:1-6.
- Task ledger and tasklist examples: src/superclaude/skills/sc-implement-protocol/refs/ledger.md:29-60; .dev/tasks/done/TASK-WF-addTheSharedCode-20261111-193909/progress.md:1-6; .dev/tasks/done/TASK-WF-addTheSharedCode-20261111-193909/TASK-WF-addTheSharedCode-20261111-193909.md:24-38.
- Watcher status and stage routing differs from the proposed three-stage progress measure: docs/designs/issue-watcher-status-pipelines.md:5-22.
- #409 documentation pointer: docs/designs/orchestrator-mode.md, search for #409.
- No bmad command found under /home/coder/.claude/commands: Glob **/*bmad*.
- Quick analysis used file search and reads because codegraph and Auggie tools were unavailable; graph readiness was not established: session tool list.
- Medium priority for a planned feature: /home/coder/.claude/skills/sc-issue-protocol/refs/create.md:73-82.
- Repo, integration base, ordered command sequence, tests and regression gates: drafting instructions.
- Assumption: no documented command or gate failure or blocked work is established by the description or quick pass.
- Assumption: brainstorming determines the dashboard, storage, spec sub-stage source and exact update mechanism.
- Assumption: fixture-based tests can exercise the selected data source and UI without requiring a live central database.
- Reviewer checks displayed fixture counts and compact KPIs alongside automated tests: proposed verification.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed under Contradictions. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
