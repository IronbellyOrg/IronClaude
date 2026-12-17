# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Existing first-run setup creates the trigger label and checks the Approved field and Yes option without creating the field: `src/superclaude/cli/issue_watch/repo_init.py:1-9`; trigger label default: `src/superclaude/cli/issue_watch/defaults.py:29`.
- Watcher allowed statuses are Research, Spec, Plan and Debug, not Implement: `src/superclaude/cli/issue_watch/predicates.py:300`; Project Status and Pipeline reads: `src/superclaude/cli/issue_watch/github.py:106-118`.
- Issue skill classifications and Complexity options: `src/superclaude/skills/sc-issue-protocol/refs/labels.md:7-36`.
- Existing watcher design and setup runbooks and Coder handoff, including cron and coordinator responsibilities: `docs/designs/issue-watcher.md:21-30`, `docs/designs/issue-watcher-setup.md:1-5`, `docs/designs/issue-watcher-zero-setup-coder-handoff.md:5-11`.
- Existing workflows, issue templates and installer to assess: `.github/workflows/README.md:5-39`, `.github/ISSUE_TEMPLATE/config.yml:1`, Glob of `.github/ISSUE_TEMPLATE/` and `src/superclaude/cli/install_user_setup.py`.
- Related issues are search hits, not confirmed duplicates: `scout.md:37-59`.
- Medium priority is assigned for the planned-feature trigger: `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:73-82`.
- Repo, base branch, ordered workflow commands and regression gate were specified in the worker brief.
- Codegraph was fresh at the stated check time but MCP lookup tools were unavailable; Auggie was unavailable, so the pass used Glob, Grep and Read: `/home/coder/.claude/commands/sc/analyze.md:30-36` and session tool list.
- Assumption: the implementation location and exact workflow selection will be decided during brainstorming, not predetermined.
- Assumption: add automated tests alongside the selected implementation covering missing and existing settings, required Project fields and statuses, runbook and confirmation, verification failure, repeat runs and watcher/local integration; include a manual setup walkthrough where a GitHub operation cannot be safely simulated.
- Assumption: a suitably isolated test project and authorized operator are available for any live verification.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

None
