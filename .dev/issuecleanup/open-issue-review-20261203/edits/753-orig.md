## What was tried
Nothing has been built yet. The owner's rule (2026-11-23): every maintainer and every admin of the repository must always be allowed to approve issues for the issue watcher.

Today the approvers list is a local file (`~/.config/superclaude/issue-watch.d/<repo>-approvers.txt`, mode 600, not committed). `src/superclaude/cli/issue_watch/generate.py` writes it once, from the fixed logins in the defaults plus `gh api repos/<repo>/collaborators?permission=maintain`, and then never touches it again (`approvers_file_exists`). Three gaps against the rule:
1. The list is never refreshed, so a maintainer promoted or demoted on GitHub is wrong until someone edits the file by hand.
2. `generate.py` (lines 243-245) removes the launch account from the generated list, so an admin who is also the launch account (here `ironbelly`) is not an approver. The owner's own approvals were ignored until the file was hand-edited on 2026-11-23.
3. `approval_of` (`src/superclaude/cli/issue_watch/predicates.py`) checks the actor id only against the file's ids, never against the actor's current repository permission.

## Relevant files and links
- `src/superclaude/cli/issue_watch/generate.py` (approver generation, launch-account exclusion)
- `src/superclaude/cli/issue_watch/predicates.py` (`approval_of`)
- `src/superclaude/cli/issue_watch/cycle.py` (`validate_approvers`, `load_config`, `approval_excluded_ids`)
- `src/superclaude/cli/issue_watch/cli.py` (`check-config`, which warns `approver_is_launch_account`)
- Repo: IronbellyOrg/IronClaude. Live roles on 2026-11-23: admin `ironbelly`; maintain `clayphi`, `IB-JonathanB`.

## Done when
- A person with maintain or admin permission on the repo is always accepted as an approver, with no hand edit, and a person who loses that permission stops being accepted within one watcher cycle.
- The launch account counts when it holds admin or maintain; the existing `approval_excluded_ids` setting still lets the owner exclude any account on purpose.
- A GitHub read failure never approves anyone: the cycle falls back to the last good list or skips, and records why.
- Tests cover promotion, demotion, the launch account as admin, an excluded id, and a failed read.

## Pick-up note
The list is read-only input to a security check (it decides who may start work), so absent or failed evidence must never count as approval. Whether to read permissions live each cycle or refresh the file on a schedule is open; live reads add GitHub calls per cycle. The Orca project id for this repo shows the upstream, so pass no Orca link flags and use `--repo IronbellyOrg/IronClaude` on every gh call.
