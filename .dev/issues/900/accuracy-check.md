## Accuracy check for #900

**Verdict:** out_of_date

Checked against `origin/integration` at d06928211, and the pull requests merged since the issue was opened (177 plus #1167 from the user's note, list truncated: no).

The core ask is still unbuilt and still valid. What changed is the approver code the issue cites: line numbers have moved, and PR #1167 (issue 753) changed how the generator and the cycle treat the approvers file.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "no CODEOWNERS file, no `.github/issue-watch-approvers/` directory, no `approvers_source` on `integration`" | still true | `git ls-tree` of origin/integration: only `.github/rulesets/*`; no CODEOWNERS; no `approvers_source` in `src/superclaude/cli/issue_watch/` |
| 2 | "`cycle.py` `validate_approvers(path)` (line 323) ... at least one id" | changed | Now `cycle.py:338`. Takes `allow_empty`; an empty file is accepted when `approver_roles` is on (PR #1167, f159b3b61). Other checks (regular file, no symlink, owner, not group/other-writable, size, decimal id lines) unchanged |
| 3 | "`validate_setup` (line 396) calls it with `config.approvers_file`, `approvers_summary` (line 389)" | changed | `validate_setup` is `cycle.py:416`, `approvers_summary` `cycle.py:407`; both pass `allow_empty=config.approver_roles` |
| 4 | "`generate.py` `ensure_config` (line 196) writes `<name>-approvers.txt` from configured approver logins plus the repo's maintainers" | changed | `generate.py:174`. Repository roles are no longer written into the file: the config gets `"approver_roles": "on"` and the loop reads maintain/admin holders itself (`generate.py` module docstring; `cycle.py` `approver_roles`, `github.py:354` `argv_role_holders`). The file holds the fixed default logins only, or one comment line (PR #1167) |
| 5 | "skips a project with the reason `approvers_file_exists` ... (line 214)" | still true (line moved) | `generate.py:192` |
| 6 | "The config has the key `approvers_file` (line 257)" | still true (line moved) | `generate.py:230`; required key in `cycle.py:293` |
| 7 | "`predicates.py` `approval_of` (line 241) accepts an approval only when the account is in the approvers set and not in `approval_excluded_ids`" | changed | `approval_of` is `predicates.py:334`; the decision is now `verdict(snapshot, approval.actor_id)` over an `ApproverSnapshot` (`predicates.py:234`, `266`), which merges the static ids with role holders |
| 8 | "`check-config` warns `approver_is_launch_account`" | still true, extended | `cycle.py:468` (static list) and `cycle.py:470` (role opt-in); `cli.py:240-258` also reports role reads |
| 9 | "`protect-master` and `protect-integration` ... `required_approving_review_count` 0, `require_code_owner_review` false, and a bypass for a repository role" | still true | `.github/rulesets/protect-integration.json` and `protect-master.json` on origin/integration |
| 10 | "The three rulesets are kept as files in `.github/rulesets/` ... applied with `scripts/apply_org_rulesets.py`" | still true | `.github/rulesets/protect-{master,integration,release-tags}.json`; PRs #892, #904, #910. An `other-repos/` subfolder now also exists |
| 11 | Related: "#753 stays behind #722 ... coordinate the order" | changed | #753 is delivered: PR #1167 merged 2026-12-03T17:31:08Z. The order question is settled; #900 now builds on the combined list |
| 12 | "`first_run.py` (warning `approver_is_launch_account`)" | changed | The warning is raised in `cycle.py:468-470`; `first_run.py:249` only reads the roster (`read=config.approver_roles`) |
| 13 | "Audit log was changed by PR 1031, so extend its current format" | still true | `audit.py` changed by #1031 and #1066; no `approvers_stale` reason or commit-SHA field exists yet |

What 753 already delivered: maintain and admin holders are approvers without being listed (roster read each cycle, `approver_roles`), an empty approvers file is valid when roles are on, and the generator no longer writes role holders into the file. What 900 still needs: the protected file in the repo, CODEOWNERS and the ruleset change, `approvers_source`, the per-cycle fetch with a recorded SHA, the fail-closed and stale-copy rules, the generator skip reason, and the migration. Step 7 and the "Related issues" text should be reworded: the roles part is done, the remaining local file is only the static extras list.

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1167 | feat(issue-watch): always accept maintainers and admins as approvers (issue 753) | `cycle.py`, `generate.py`, `predicates.py`, `github.py`, `cli.py` | Moves every cited line; makes an empty approvers file valid with roles on; step 7 now rests on this code |
| #1066 | Claim a Ready issue with no --stage | `issue_watch/audit.py`, `cycle.py`, `launch.py`, `predicates.py` | Cycle and audit code moved; re-read before planning |
| #1031 | Alert on bad cycles, audit tail and shadow check | `issue_watch/audit.py`, `cli.py`, `cycle.py` | Audit format to extend for the SHA and `approvers_stale` lines |
| #946 | Require an approver's Status move to re-arm an Implement claim | `audit.py`, `cycle.py`, `github.py`, `predicates.py` | Approver checks reach the Status move; same set must come from the protected list |
| #910 | Accept the default parameters GitHub adds to a rule | `scripts/apply_org_rulesets.py`, `tests/org_rulesets/` | Apply script that the ruleset change will use |
| #904 | Apply branch rulesets to one repo per run | `docs/developer-guide/branch-protection*.md` | Ruleset apply process stays as the issue describes |

<!-- sc:issue:accuracy-check -->
