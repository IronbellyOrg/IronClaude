# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Medium severity and priority: degraded behaviour with an owner-described manual handoff workaround; priority rule in `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:79`.
- Contract also names full submit and its single-coordinator and launch duties: `src/superclaude/core/WORKER-CONTRACT.md:300`–`305`.
- Claim waves create/reuse the worktree and launch the agent, with copy-before-launch and enforcement: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:99`–`126`; `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:29`–`58`.
- Related integration points are coordinator brief construction and watcher candidate ordering: `src/superclaude/cli/issue_pipeline/brief.py:52`; `src/superclaude/cli/issue_watch/predicates.py:347`.
- Related issue relationships: `scout.md:41`–`46`.
- Repo and base branch: task brief and `git branch -r` (origin/integration exists).
- Proposed workflow, affected components, tests, failure/retry coverage and regression commands are recommendations from the static pass: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:99`–`126`; `tests/skills/test_issue_orca_worktree.py`; `tests/issue_watch/`; project CLAUDE.md required commands.
- Graph status and unavailable lookup tools: guarded `codegraph status`, `codegraph --version`, `date -u`; session tool list. No live reproduction was performed.
- Assumption: preserve existing behavior for pipeline none and full submit unless implementation analysis establishes a necessary change; acceptance criteria explicitly name worktree and full.
- Assumption: the existing manual takeover is a usable workaround until this change ships.
- Assumption: existing test seams can simulate the agent lifecycle; otherwise add an appropriate integration test.
- Assumption: a suitable authorized Orca test environment is available for the live check.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None

## Additions from the coordinator, 2026-11-30 (owner asked for this to be appended)

Evidence files: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/766/run-id-research.md` and the closeout of pull request 948 on issue 766.

- Gap 1, no Orca task for levels worktree and full: a watcher claim at these levels launches its agent with `orca agent launch`, never `worker-start`, so no Orca Task and no Dispatch id exist for it. `/sc:closeout`'s task item cannot be reached for these claims (it needs `--dispatch`, or an issue that closed done and a task titled `<owner>/<repo>#<N>`). Seen on issue 766: the old agent had no task to settle; the only 766 task was the replacement worker started today.
- Gap 2, one Run per coordinator: a coordinator terminal is bound to one Orca Run, and `check` on another Run is refused with `consumer_fenced`. A finished worker in an unbound Run is never seen at admit. Read-only views of other Runs exist (`worker-list --run`, `task-list --run`, `run-list`, `inbox`). The single-coordinator design must say how many Runs the coordinator holds and how it rebinds after a restart. Related open issues: 755 and 786.
- Gap 3, worktrees span Runs: 12 of 162 worktrees had workers from more than one Run (one had 13). A handoff keyed on worktree or on Run alone can miss an attempt; the Dispatch id is unique across all 759 workers read.
- Gap 4, handoff is not in the contract: the takeover of the agents in issue-468, issue-766, issue-891, issue-942 and run-ledger was done by hand (ask the old agent for `handoff.md` and `new-session-prompt.md`, start a worker, close the old terminal). It worked, with one caveat: a closed terminal's Task never existed, so nothing recorded the handover.
