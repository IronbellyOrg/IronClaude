> DRAFT, NOT FILED (the launch guard of the issue 900 worker forbids filing issues; the coordinator files it). Repository: IronbellyOrg/Coder. Title: "Roll out the IronClaude watcher that reads its approvers list from the repo (issue 900)". Built from the backlog template `~/.claude/ISSUE-BACKLOG.md` (a filled copy; the installed template is unchanged).

## What was tried

IronClaude issue 900 (merged 2026-12-04, pull request 1212) changes the issue watcher (the poller that starts agent sessions for approved issues): each project's list of accounts that may approve work is now a file in the IronClaude repo, `.github/issue-watch-approvers/<project>.txt` on `integration`, read once per cycle and audited with the branch commit, instead of a local file the workspace user can edit. The config generator now writes `approvers_source` and no local list. On 2026-12-08 the owner applied the review rules on `integration` and `master` (1 approving review, code-owner review, dismiss on push). A read-only check on one workspace host (the one the owner works on) showed its installed build (SuperClaude 6.1.0) reads both lists from the repo. Which template version other and new workspaces get was not checked; any host with older code stops with `config_invalid` (fails closed) on a config that holds `approvers_source`, so the template must carry this version first.

## Relevant files and links

- IronClaude pull request 1212 (merged), and the follow-up documentation pull request for the review rules (number in the closeout).
- Migration runbook: `docs/designs/issue-watcher-setup.md` section 3.8 in IronClaude. Host plan with backups and rollback: `.dev/issues/900/migration-plan.md` in the issue 900 worktree.
- Settings: `~/.config/superclaude/issue-watch.d/<Project>.json` on each workspace.

## Done when

A Coder template release carries the IronClaude version that holds issue 900 (`superclaude issue-watch check-config` accepts a config with `approvers_source`), and a fresh workspace's generated config holds `approvers_source`, not a local approvers file.

## Pick-up note

Do not switch a project's config before the template is rolled out on that host. The owner (`@ironbelly`) decides each switch; the rollback is to restore the dated config backup. The shared owner login (IronClaude issues 722, 928) and the Free-plan limit for private repos (issue 839) are not part of this.
