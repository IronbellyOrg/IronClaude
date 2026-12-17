# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- The design specifies the coordinator naming and launch-prompt handoff: `docs/designs/issue-watcher-zero-setup-coder-handoff.md:11-13,51-53`.
- The integration contract contains WC-18 and the opening sentence applying it to every issue-pipeline duty: `git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md`.
- Orca coordination and its contract relationship are described in `src/superclaude/core/HOW-WE-WORK.md:367-377`.
- Existing launch-level guard hooks are registered for prompt and tool events and apply to claim-launched sessions, not all sessions: `src/superclaude/hooks/scripts/launch-level-guard.sh:2-7`.
- The issue 725 launch-surface record identifies outstanding evidence and states the earlier real-prompt caveat: `/home/coder/workspaces/worktrees/IronClaude/issue-725/.dev/tasks/done/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md:11-15,32-41`.
- Related issues #757 and #761 are possible related hits, not confirmed duplicates: `scout.md:37-45`.
- `/sc:research` is an installed research command: `/home/coder/.claude/commands/sc/research.md:1-5,22-26`.
- The component list includes the contract tests and hook registration as investigation surfaces, not a claim of peer enforcement: `tests/skills/test_worker_contract.py`, `src/superclaude/hooks/hooks.json`.
- Codegraph and Auggie tools were unavailable; the pass used Git, Glob, Grep and Read.
- Assumption: the unverified points do not presently block other work or indicate a documented command or gate failure; priority is Medium for a planned feature.
- Assumption: the research record can be submitted as documentation, with evidence-file locations selected during the work; any later code change is separately chosen.
- Assumption: manual or documented checks suffice unless a follow-up code change is chosen.
- Evidence records should include date, method, observed result, source or output and limitations, distinguish inconclusive checks, and support reviewer verification.
- Review contract regression coverage if a later contract change is chosen; run the specified regression gate when files change.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

None
