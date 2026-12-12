# Build /sc:release-testing (issue 1267, piece 2 of the release plan)

Priority: High

Goal: build the command `/sc:release-testing` and the skill `sc-release-testing-protocol` exactly as the closed design says, with its three scripts, catalogue, step files, tests and registration, in pull requests that each go through `/sc:pr-submit --monitor 3` and none of which is merged by the builder.

## Inputs to read in full before any task

- The design (the specification; section numbers D1 to D21 below mean its sections): `.dev/designs/20261210-release-testing/design.md`
- Its plain-English summary and the owner's assumed answers (questions 1 to 24, all accepted): `.dev/designs/20261210-release-testing/summary.md`
- Research behind it: `.dev/designs/20261210-release-testing/research/` (reuse-A to reuse-D list the exact existing tools and file lines to call or extend) and `.dev/designs/20261210-release-testing/review/`
- The brainstorm: `.dev/brainstorms/20261210-release-testing/merged-requirements.md` (not to be edited)
- Sibling designs, for the contracts this skill must meet: release `/home/coder/workspaces/worktrees/IronClaude/release-skill/.dev/designs/20261210-release/design.md`; post-release `/home/coder/workspaces/worktrees/IronClaude/release-post-release-update/.dev/designs/20261210-post-release-update/design.md`; identity file `/home/coder/workspaces/worktrees/IronClaude/release-identity-file/.dev/designs/20261210-identity-file/design.md`
- The packaging design (prep is the separate command `/sc:release-prep`; it ends with `next: /sc:release-testing --commit <sha>`): `/home/coder/workspaces/worktrees/IronClaude/release-packaging/.dev/designs/20261211-release-packaging/design.md` and its `summary.md` section 7
- The issue: https://github.com/IronbellyOrg/IronClaude/issues/1267 (acceptance criteria and test plan)

## Facts about the checkout on 12 Dec 2026

- Build branch `clayphi/issue-1267` is cut from `origin/integration`. The `--frozen-head` option of pr-submit is merged (PR 1311). The branch-names (identity) file of piece 1 (issue 1268) and the staging branch do not exist yet, so the skill stops `E-NO-ROLE` when the role file is missing and every script test uses a fake `gh`, a thin `git` and fixture role values.
- The team file of the iteration planning skill does not exist and that skill is a design only; `file-tests.sh propose` reads the JSON directly (D4.6).
- The design speaks of three roles (development, staging, release), and no file in the skill, its templates, scripts, steps or tests may type a branch name; the role values come from the identity file and tests use fixture values (D11, section 13 item 4).

## What to build (each bullet is a requirement; design section in brackets)

- The settings helper `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` gains `--assignee`, `--no-assign`, `--no-label`, `--complexity`, `--priority` and `--iteration current`, its call cap becomes 30, with about 20 tests in `tests/skills/test_issue_prepare.py` and the matching lines of `refs/prepare.md` and `SKILL.md` [D4.5, D12 item 14]. Own pull request, independent of the rest.
- `scripts/promote.sh` with `check`, `run` and `merge`: the six checks with the three-case `version_not_ready` text that names `/sc:release-prep V` and `--commit <sha>`, the bookmark branch `promote-<sha7>` and its temporary checkout, the loop over `poll-ci-checks.sh`, the pinned `gh pr merge --merge --match-head-commit`, the verify step `M^2 == X` and tree equality, every refusal token, `NEXT open_pr`, `WAITING needs_approval`, `already_final` [D3.1 to D3.6, D19].
- `scripts/file-tests.sh` with `propose`, `open` and `rows`: the parent issue as the only lock, the author filter, the assignee question and its block in the parent, `gh issue create --type --label --parent`, the row marker, the settings pass through `issue_prepare.py` with every failed set an `UNSET` line and exit 1, the 11-heading bodies [D4.1 to D4.6].
- `scripts/record.sh` with `result`, `build`, `post` and `check`: the evidence form, `comment_scan.py` plus the environment-dump test, the stale-head and pass-cap refusals, row statuses, the binary verdict with exit codes 0, 10, 11, coverage `scorecard: v1`, waivers with the owner's quoted words, the record comment, and the unchanged one-line `RECORD ok commit= version= parent=` or `RECORD refuse why=` handoff check [D6, D9].
- The skill folder: `SKILL.md`, `refs/promote.md`, `refs/run.md`, `templates/catalogue.md` (18 groups, 13 cross-cutting rows, columns `id`, `name`, `covers`, `steps`, `paths`, `safety`, `complexity`), `templates/parent-body.md`, `templates/test-body.md`, `templates/record.md`, `templates/result.md` whose key set ends with `next:`; and `src/superclaude/commands/release-testing.md` with the options `--commit` and `--team`, the never-as-worker sentence and a blocking `## Activation` [D1, D2, D12].
- The step files under `docs/testing/release/`: `README.md`, one file per group `G01` to `G18` with an entry for every shipped name by the floor of D5.4 and `reuse:` references to the 5.0.0 guides, `e2e-install.sh` (one parametrised copy of the 6.0.0 install run), `plugin-drift.md`, `a6-baseline.md` [D5.7, D5.6, D21].
- Tests: `tests/skills/test_release_testing_coverage.py` (the coverage rule of D5.5 and the template-heading check of D4.4), command and skill tests copied from closeout's, script tests of section 13 including item 3a, the CLI roster test of `tests/cli/test_cli_registration.py` made complete, the plugin baseline compare and the `gh --repo` scan beside `tests/pr_submit/test_static_grep.py` [D13, D12 items 11 to 16].
- Registration: `WORKER-CONTRACT.md` line 24 and `tests/skills/test_worker_contract.py` (`NEVER_AS_WORKER` and its pinned sentence), `HOW-WE-WORK.md` and its plugin copy byte for byte, `_OTHER_COMMANDS`, `_POST_REFRESH_ADDITIONS`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/designs/sc-release-testing.md`, the temporary-checkout paragraph of `CLAUDE.md`, then `make sync-dev` and `make verify-sync`. The release-testing, release and prep pull requests all edit the same shared files; the last to land keeps every addition [D12].

## Constraints

- UV only for Python (`uv run`). No branch name typed in any shipped file. No `src/superclaude/` path inside an installed primitive. Never stage `.claude/` contents. `.dev/tasks/` is staged.
- The skill is never-as-worker. It never approves its own pull request, never uses `--admin`, `--squash`, `--rebase`, `--auto` or `--delete-branch`, and never writes to the upstream repository or the Coder repository.
- Every pull request is opened with `/sc:pr-submit --monitor 3` and the builder merges nothing. The pull request body ends with the Claude Code attribution line; a pull request that touches a gate or validator file carries a `## Generator-Constraint Considered` section.
- Split the work into three pull requests: A the settings helper; B the skill, command, scripts, templates, catalogue, tests and registration; C the step files, `e2e-install.sh`, baselines and the coverage test, stacked on B. Progress is written to `.dev/issues/1267/progress.md`.
- Nothing may be claimed as run that was not run: a live session, a real promotion and the rehearsal of prerequisite P6 are not part of this build.

## Revision 1: review findings the plan must fix (regeneration 1, 12 Dec 2026)

The first plan was reviewed by an independent reader. Its eight blocking findings must be fixed in the new plan; the plan must also not repeat the eight medium findings. The design is the authority on each point.

- Roles are arguments, not a file read by the scripts: D11 says only SKILL.md Wave 0 reads the identity file (and stops `E-NO-ROLE`); `promote.sh`, `file-tests.sh` and `record.sh` take `--development`, `--staging` and `--release` as arguments (the remote is the typed word `origin`), with no default and no file path or `--role-file` option. Tests pass fixture role values as arguments.
- The verify step of `promote.sh run` has one refusal token for a wrong second parent or a different tree: `tree_differs`. The token `merge_commit_off` was cut from the design and must not appear.
- The temporary checkout and the bookmark branch are kept on `NEXT open_pr`, `WAITING needs_approval`, `checks_not_green` and `pr_head_moved`; they are removed only in step 6 after a verified merge (a failed cleanup is a warning), together with the line `PROMOTED commit=<M> source=<X> pr=<n>` and `git push origin --delete promote-<sha7>`.
- `file-tests.sh` reads back the type, the label, the absence of the watcher's trigger label and the body (both markers and the 11 headings) after creating an issue, before it files anything checks `gh api repos/<R>/issue-types` and `gh label list`, and prints `UNSET type`, `UNSET label` or `UNSET body` with exit 1 when one did not take; D13 item 3a lists the test for each.
- `rows` reads the per-row assignee lines from the parent's block and refuses `no_assignees` before any create when the block is missing; each row gets its own login or `--no-assign`.
- Catalogue tests of D13 item 2: ids unique, `safety` in yes or no, the safety set pinned to exactly C1, U1 to U3 and A1 to A6, every row id named in the skill text exists, and a text check that `claude -p` and `claude --print` appear in the step files only on a step marked `[NOT RUN: 16 Nov ruling]`.
- `plugin-drift.md` also holds the four counts of the plugin copy (commands, skills, agents, hook scripts) and the plugin test fails on a changed count as well as on a new or a healed drift (D5.6 row P1).
- Order tasks so that nothing uses a file before the task that creates it: templates and the catalogue before the scripts that read them; the command file in the same task as, or before, the `make lint-architecture` acceptance (that check fails for a protocol skill without its command); the registration task depends on the skill and the command; the full-suite task depends on every earlier task.
- Medium findings not to repeat: add the real-catalogue row count check to the coverage test; put the attribution line, the conditional `## Generator-Constraint Considered` section and a "Not run" paragraph (live session, real promotion, rehearsal P6) into all three pull request bodies; append a progress line to `.dev/issues/1267/progress.md` at the end of each phase; add `docs/user-guide/orchestrator-mode.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` to the never-as-worker edits; ban only `integration`, `master` and the literal role values as typed branch names (refusal tokens such as `no_staging` are allowed) and compare refs in the check test outside `refs/remotes/` after the fixture's own fetch; keep the HANDOFF block in `refs/run.md` and test it there, name the three branches (A `<login>/issue-1267-flags`, B `<login>/issue-1267` cut from A, C `<login>/issue-1267-steps` cut from B, each stacked pull request based on the one before until that one merges); require the output `never_waived` for a waiver of a safety id, the follow-up question for Medium findings (D6.8), the printed Coder pin lines of D8 that the skill never runs, and the place of a fix's changelog line (`refs/promote.md`); add the call-cap and closed-issue tests of D12 item 14 to the helper tasks.

## Revision 2

- Replaces package: TASK-WF-releaseTesting-20261212-051957 (archived under .dev/tasks/archive/TASK-WF-releaseTesting-20261212-051957/)
- Review report: .dev/reflect/pre-releaseTesting-20261212050717/REPORT-rereview-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
