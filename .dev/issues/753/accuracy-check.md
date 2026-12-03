## Accuracy check for #753

Handled by issue-worker-t1 (tier 1).

**Verdict:** current

Checked against `origin/integration` at `c3b20c856` (the local Coordinator checkout is 466 commits behind it, so every reading below is of `origin/integration`, not of the working tree), and the pull requests merged since the issue was opened (186, list truncated: no).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "`generate.py` writes it once ... `gh api repos/<repo>/collaborators?permission=maintain` (line 123, ids only, first 100)" | still true | `src/superclaude/cli/issue_watch/generate.py:123` (`permission=maintain&per_page=100`); only `maintain` is read, no admin read, no pagination |
| 2 | "then never touches it again (`approvers_file_exists`, line 214)" | still true | `generate.py:214` returns `_skip(name, "approvers_file_exists")`; no refresh path found |
| 3 | "`generate.py` (lines 243-245) removes the launch account from the generated list" | still true | `generate.py:243-245` `approvers.discard(account)  # the launch account never approves from a generated file` |
| 4 | "`approval_of` ... checks the actor id only against the file's ids, never against the actor's current repository permission" | still true | `predicates.py` `approval_of`: `approval.actor_id not in approvers or approval.actor_id in excluded_ids`; no permission lookup anywhere in `issue_watch/` or `issue_pipeline/` |
| 5 | "`cycle.py` ... the Implement re-arm mover check near line 1086 takes the approver list only" | still true | `cycle.py:1086` `predicates.implement_mover_check(status_events, cfg.project_id, self.approvers)`; `predicates.py:382` `implement_mover_check` has no `excluded_ids` parameter. It was added by the merged Implement re-arm work (commits `d50de8e6e`, `053b77198`) and is a reader the issue already names |
| 6 | "`cli.py` (`check-config`, which warns `approver_is_launch_account`, around lines 237-247) and `first_run.py` (around lines 243-245)" | still true | `issue_watch/cli.py:238-247`, `issue_watch/first_run.py:243-245` |
| 7 | "`issue_pipeline/cli.py` ... reads the approvers file minus `approval_excluded_ids`, around lines 516-523 and 750" | still true, with one nuance | `issue_pipeline/cli.py:523` subtracts `config.approval_excluded_ids`; at `:750` the approvers are read whole and `excluded_ids=config.approval_excluded_ids` is passed to `claim_status` separately. Both readers therefore apply the exclusion |
| 8 | "Issue 900 (open)" | still true | issue 900 is OPEN: "Issue watcher: read each project's approvers list from a protected file in the IronClaude repo" |
| 9 | "698 (closed; plan-approval route)" | still true | issue 698 is CLOSED |
| 10 | "R19 (`docs/designs/issue-watcher-setup.md`, line 772 ...)" | still true | `docs/designs/issue-watcher-setup.md:772` row R19 cites #722 and #753 |
| 11 | "Nothing in this issue has been built" | still true | no role-based or permission-based approver code, no refresh of the file, and no tests for promotion or demotion in `tests/issue_watch` on `origin/integration` |
| 12 | Backlog review comment (2026-11-24) cites `Issuecleanup` worktree paths and `cli.py:214-224`, `first_run.py:187-190`, `issue_pipeline/cli.py:274` | changed (line numbers only) | Those paths are another worktree's older copy. On `origin/integration` the lines are `cli.py:238-247`, `first_run.py:243-245` and `issue_pipeline/cli.py:274` (still present in the older checkout); the substance is unchanged. The issue body already carries the newer numbers |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1092 | fix(issue-watch): read the operation id at result.operationId; record the live test Part A (#819) | `issue_watch/launch.py`, `tests/issue_watch/test_launch.py` | None on who counts as an approver |
| #1116 | docs(issue-watch): record the U2 PASS from a normal watcher launch (#819) | `docs/designs/issue-watcher-live-test.md`, `docs/designs/issue-watcher-setup.md` | None |
| #1106 | docs(design): record answers to owner slots S1 and S3 to S18 of issue 761 | `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` | Source of the S17 answer ("shared login accepted for now") the issue already quotes |
| commits `053b77198`, `83eaa6b7b`, `d50de8e6e`, `92337992f`, `207a915d5` | Implement re-arm, Status movement, replay | `issue_watch/{cycle,predicates,audit,launch,github}.py`, `issue_pipeline/{claim_status,cli,complete}.py` | Added `implement_mover_check` and more readers of the approvers list; they use the static list, so they are covered by the "every reader uses the same membership" line, which the issue already has |
| commit `c739bc035` | release-worker approval route | `issue_pipeline/{cli,release,stage_predicates}.py` | Another consumer of the static approvers set (`stage_predicates._is_allowed_actor`); the issue's plan-approval scope line covers it |

No merged change implements any of the three gaps. No analysis ran because the verdict is `current`.

<!-- sc:issue:accuracy-check -->
