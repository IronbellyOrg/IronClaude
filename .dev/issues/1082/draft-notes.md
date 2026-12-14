# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- The guard refusal and G-Q1 result, including 0 of 42 runs and the independent model availability issue, come from `/home/coder/workspaces/worktrees/IronClaude/issue-1007/.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md:3-9`; PR #1073 is open according to `gh pr view 1073 --repo IronbellyOrg/IronClaude --json state,url`.
- Guard enforcement and its existing wording: `src/superclaude/hooks/scripts/launch-level-guard.sh:90-93,125-130`.
- Worker contract questions and no-fan-out boundary: `src/superclaude/core/WORKER-CONTRACT.md:53-69`.
- Worktree launch helper and coordinator session launch: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:48-61`.
- Tasklist generation candidate: `src/superclaude/skills/sc-workflow-protocol/SKILL.md:3,55`.
- Survey candidates include implement, reflect, cli-eval and pipeline; search results include `src/superclaude/skills/sc-implement-protocol/SKILL.md:17`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md:367`, `src/superclaude/commands/cli-eval.md:26-28`, `src/superclaude/cli/pipeline/executor.py:45`, `src/superclaude/cli/reflect/runner.py:501` and `src/superclaude/cli/eval/claude_process.py:48-58`. These are leads, not a claim each candidate starts a separate process.
- Related issue relationships and non-duplicate assessment: `scout.md:37-55`.
- Priority High uses the other-work-blocked trigger in `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:73-82` and the G-Q1 incident record above.
- Repo, integration base, workflow command sequence, guard boundary, regression gate and PR #1073 evidence were supplied in the drafting brief; focused tests are grounded in `tests/skills/test_worker_contract.py` and `tests/hooks/test_launch_level_guard_worker.py`, located by Glob.
- Codegraph MCP and Auggie lookup tools were unavailable; codegraph CLI reported a fresh index at 2026-12-02T15:08:29Z, and the pass used Grep and Read.
- Assumption: existing coordinator messaging can carry launch and monitoring information; verify before choosing the mechanism.
- Assumption: existing test fixtures can simulate coordinator and worker messages without launching live sessions.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value) so the contradiction question is asked. -->

- None
