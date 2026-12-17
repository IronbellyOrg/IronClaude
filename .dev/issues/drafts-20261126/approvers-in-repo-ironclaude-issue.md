# DRAFT (not filed). Repo: IronbellyOrg/IronClaude

Title: Issue watcher: read each project's approvers list from a protected file in the IronClaude repo, not from a local file

Proposed: assignee ironbelly, label `enhancement`, Complexity Medium (a watcher change, a generator change, a ruleset change, a migration and tests; Complex is defensible because it is the trust root), no `issue-watch:trigger` label (the watcher would claim a security change before the owner has reviewed the design; the owner adds the label when ready). The Coder side is a later, short Coder issue for the template release only.

## What was tried

**Problem.** The list of accounts allowed to approve work for the issue watcher (`superclaude issue-watch`) is a plain local file per project: `~/.config/superclaude/issue-watch.d/<Project>-approvers.txt`. It is the trust root for "who may approve", and it has no protection that matters:
- It was edited in a coordinator session on 2026-11-26 (account 7361222 added to `Coder-approvers.txt`, backup left beside it). Any agent session running as the same user can do the same.
- It is not versioned, not reviewed, and has no history of who changed it or why.

**Owner decision (2026-11-26):** keep the list in the GitHub repo, protected, for both IronClaude and Coder. Option A chosen: one list per project, all stored in the IronClaude repo (public, already has rulesets, and the watcher is IronClaude code). Coder cannot protect a file in its own repo: its repository is private and the GitHub API answers "Upgrade to GitHub Pro or make this repository public" for branch protection and rulesets.

**What the code does today** (installed package `superclaude`, read on 2026-11-26):
- `cycle.py` `validate_approvers(path)` reads a local file and enforces: regular file, no symlink, owned by the effective user, not group- or other-writable, at most a size limit, one decimal account id per line, blank and `#` lines ignored, at least one id. Any failure is `approvers_invalid` and the cycle refuses to run.
- `generate.py` `ensure_config` writes `<name>-approvers.txt` from configured approver logins plus the repo's maintainers, and removes the launch account ("the launch account never approves from a generated file"). The config has the key `approvers_file` (a path).
- `predicates.py` accepts an approval only when the account that set the `Approved` field is in that set. `check-config` warns `approver_is_launch_account` when the list holds the launch account (the owner's account 7361222 is in both current lists on purpose).

**What the repo protection looks like today** (rulesets read from GitHub on 2026-11-26): `protect-master` and `protect-integration` both require a pull request but with 0 required approvals, `require_code_owner_review` false, and a bypass for a repository role. So a file in the repo is not protected by them as they stand: a contributor with write access can merge a change to it without anyone reviewing. IronClaude has no CODEOWNERS file. The default branch is `integration`.

**Approach (to refine in the brainstorm):**
1. **Where the lists live:** `.github/issue-watch-approvers/<ProjectName>.txt` in this repo (ids only, same line format as today). Seed them from the current local files: IronClaude = 193966884, 254764696, 7361222; Coder = 193966884, 7361222.
2. **Protection:** add `.github/CODEOWNERS` with `/.github/issue-watch-approvers/ @ironbelly` and make review by a code owner mandatory for that path on the protected branch. Because the current rulesets require 0 approvals, check what is possible without forcing a review on every change in the repo: a separate ruleset with the "restrict file paths" rule, or required code-owner review with a count of 1. Which of these GitHub offers on this plan is UNVERIFIED and must be tested first.
3. **Which branch the watcher trusts:** one named protected branch (to decide: `master` or `integration`), set in the project's watcher config as `approvers_source` (repo, branch, path). The watcher never reads the list from a working tree, because any agent can edit a worktree.
4. **Fetch:** one GitHub read per cycle for the file on that branch (the contents API with the branch, or `git show` from a fetched ref), recording the commit SHA in the audit log.
5. **Verify:** reuse the existing line parser and size limit on the fetched text. Keep the owner, mode and no-symlink checks for the local cached copy the watcher writes into its own state directory (mode 600).
6. **Fail closed:** if the fetch fails, the text is invalid or it holds no id, accept no approval. Allow a last-known-good copy only for a short, fixed time (a default of 24 hours, to decide), write an `approvers_stale` audit line, and refuse after that.
7. **Generator:** stop writing a local approvers file. `ensure_config` writes the `approvers_source` and skips the project with a closed reason (for example `no_approvers_in_repo`) when the list file is absent.
8. **Migration:** add the two list files and CODEOWNERS, switch each project's config to `approvers_source`, run `check-config`, and only then retire the local files (keep the backups).

**Not yet verified:** which ruleset form can protect one path on this plan; whether a code-owner review requirement can be limited to that path without forcing reviews everywhere; the watcher's GitHub call budget per cycle (a cycle makes about 5 calls today); the right stale time.

**Out of scope, noted for the owner:** protecting the file does not stop an agent that runs with the owner's own GitHub login from setting `Approved = Yes` itself, because the watcher sees the owner's account either way. This was done once on 2026-11-26 on the owner's typed instruction (Coder 545). Separating approval from agent action needs a different identity for agents and is not part of this issue.

## Relevant files and links

- Installed package paths: `superclaude/cli/issue_watch/cycle.py` (`validate_approvers`, `validate_setup`), `generate.py` (`ensure_config`), `predicates.py` (approval check), `cli.py` (`check-config`), `first_run.py` (warning `approver_is_launch_account`); in the repo under `src/superclaude/cli/issue_watch/`.
- Current local files on the workspace host: `/home/coder/.config/superclaude/issue-watch.d/IronClaude-approvers.txt`, `/home/coder/.config/superclaude/issue-watch.d/Coder-approvers.txt`, and `Coder-approvers.txt.bak.20261126`.
- Rulesets on this repo: `protect-master`, `protect-integration`, `protect-release-tags`.
- Coder issue 545 (its approval on 2026-11-26 was the first use of 7361222 as an approver on Coder).

## Done when

- The watcher reads the approvers list for a project from a file on a named protected branch of this repo, and no longer from a local path, shown by `check-config` and one live watcher cycle that accepts an approval from a listed account and rejects one from an unlisted account.
- A change to a list file needs a reviewed pull request from the code owner, shown by a test pull request that GitHub refuses to merge without that review.
- Failure paths are tested and fail closed: fetch error, empty list, a malformed line, a line that is not an account id, a stale last-known-good copy.
- `ensure_config` no longer writes a local approvers file and skips a project with a closed reason when its list file is missing.
- IronClaude and Coder run on the repo lists, the local files are retired with backups kept, and the migration steps are written down.
- A short Coder issue exists for rolling the new version out through a template release.

## Who it is for

The owner (ironbelly), through a worker agent. Related companion work: the Coder release issue, filed after this one is built.
