# Issue 753: next-step plan (agent, 2026-12-08)

Issue: https://github.com/IronbellyOrg/IronClaude/issues/753 (always accept maintainers and admins as approvers).
Branch: ironbelly/issue-753. Base: integration. PR target: IronbellyOrg/IronClaude only.

## What is really still open (verified today)

- The role rule is built and merged (PR 1167). Every "Done when" line is met in code and tests, except that the rule is OFF.
- All four live watcher configs on this host have `approver_roles` unset (checked: `~/.config/superclaude/issue-watch.d/{IronClaude,Coder,IronOrca,orchestrator-sandbox}.json`). So today no maintainer is accepted by role and no demotion is caught. This is the whole remaining gap.
- Gates still open in `docs/designs/issue-watcher-setup.md` section 3.6: U-4, U-5, U-6, U-8, U-9, U-10 (and FU-9: token of every host).
- Read-only run today (`superclaude issue-watch check-config --roles` on the IronClaude config): `approver_roles_read: readable (4 holders)`, 0 file ids without a role, 0 lose authority, 1 gains authority (id 363222915). The roster has grown from 3 to 4 holders since 2026-12-03.
- Gate U-10 is observed today: `gh api ... --include --jq` prints the header block, a blank line, then the filtered JSON, and the code read it as `readable`.

## Steps (3 tasks, so no /sc:workflow)

1. Close what a read-only run can close, and record it.
   - Run `check-config --roles` for each of the 4 configs (read-only, writes nothing). Run the per-user endpoint once (`gh api repos/IronbellyOrg/IronClaude/collaborators/<login>/permission`, GET) for gate U-5. Check whether this account owns a personal repo to read for gate U-4.
   - Edit `docs/designs/issue-watcher-setup.md` section 3.6 table and `docs/designs/issue-watcher.md` FU-9 row: U-10 becomes Observed (with date and layout), U-5 and U-4 get their result or stay Open with the reason. U-6 (needs a real role change, a GitHub write) and U-8/U-9 (needs more than 100 holders) stay Open and say why they cannot be observed read-only.
   - Test: add one test in `tests/issue_watch/test_github.py` that feeds the real captured header-plus-blank-line-plus-body layout through the roster read and expects `readable`. Show: `uv run pytest tests/issue_watch/test_github.py -v` passes, and `make lint` passes.
2. Get the owner's switch-on answer (this is the activation the closeout says is missing).
   - Send the coordinator a line `DECISION NEEDED:` with the transition report per config (who gains authority, who loses) and my recommendation: yes, set `"approver_roles": "on"` for IronClaude first, then Coder, IronOrca, orchestrator-sandbox.
   - Only after the owner's yes (chat, or relay by the coordinator): edit each config key (backup first, mode 600, nothing else changed), run `check-config` (must exit 0, `approver_roles: on`, `approver_roles_read: readable`), then `superclaude issue-watch status` (no `approver_roles_warning`). Show: the command outputs pasted into `.dev/issues/753/activation-evidence.md`.
   - Rollback is one key (`"off"`); stated in setup doc section 3.4.
3. Pull request and report.
   - Stage `.dev/issues/753` and `.dev/tasks`. Open the PR with `/sc:pr-submit --monitor 3` against IronbellyOrg/IronClaude, base integration. Report the PR number to the coordinator. No merge, no issue close.

## What stays open after this plan (honest list)

- U-6 propagation delay and U-8/U-9 large rosters: cannot be observed without a GitHub write or a bigger roster. They fail closed in code. Recommendation: accept as documented open gates; they do not block the switch-on.
- The stored-plan-approval gap (owner decision 5) is accepted and not filed. Stricter rule is issue 1138.

## Costs

No model runs. About 10 read-only GitHub calls (rate limit 4708 of 5000 left).
