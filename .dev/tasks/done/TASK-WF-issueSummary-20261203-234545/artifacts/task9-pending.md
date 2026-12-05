# Task 9 pending: no open pull request carries the runbook change yet

**Resolved 2026-12-04 (re-run).** Pull request 1217 was opened for the work of Tasks 6 to 8 and is open; its diff lists `docs/designs/issue-watcher-setup.md`. Task 9 was re-run, found exactly one open qualifying pull request (1217), and added the line "Runbook rewrite for issue 823: pull request 1217" to `docs/designs/issue-watcher-live-test.md`. The text below is the state of the first run, kept as it was.

Checked 2026-12-04T23:26Z by the implement run, before Task 9 started. Task 9 names the pull request that carries the runbook change in the live-test record, so it needs one open pull request whose diff lists `docs/designs/issue-watcher-setup.md`.

State of the pull requests for branch `ironbelly/issue-823` (read with `gh pr list --repo IronbellyOrg/IronClaude --head ironbelly/issue-823 --state all`):

- Pull request 1185 (merged): the plan only; its diff lists `.dev/` files and no runbook file, so it does not qualify.
- Pull request 1195 (merged): the first part of the runbook rewrite (Tasks 1 to 5); its diff lists `docs/designs/issue-watcher-setup.md`, so it qualifies, but it is merged and Task 9 counts open pull requests only.
- No open pull request exists for the work of Tasks 6 to 8 (the captured results, the citations, the pin test), which is built and committed on this branch but not yet opened.

Result: no open pull request qualifies yet. The record `docs/designs/issue-watcher-live-test.md` gains no line, and Task 9 ends partial. Task 9 is re-runnable: after the branch is pushed and its pull request is open, the same task is run again (the next step of this run), and it adds the one line "Runbook rewrite for issue 823: pull request <number>" for the open qualifying pull request.
