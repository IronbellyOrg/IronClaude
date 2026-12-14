## Accuracy check for #1143

**Verdict:** current

Checked against `origin/integration` at `27e91dc2d3e70d3da4e1c62e165f54983313793e`, after fetching origin, and the pull requests merged since the issue was opened (1 in scout.md, list truncated: no). The Coordinator checkout is older than integration, so this check reads the fetched reference rather than local source files. There were no issue comments to check.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "Follow-up of issue #771 (amendment A5, level full-submit), PR #1125" | still true | `src/superclaude/cli/issue_pipeline/handoff.py:525-528` records the A5 approval and sets `SUBMIT_AUTHORIZED = True`. Its use at `:623-624` permits the full-submit start reservation. This is the enablement switch, not the per-command decision. |
| 2 | "Codex Security Review on PR #1125 (`src/superclaude/cli/issue_pipeline/handoff.py:528`, thread unresolved) reproduced" the commands | still true | The [Codex security finding](https://github.com/IronbellyOrg/IronClaude/pull/1125#discussion_r4782991563) exists at line 528 and reports all three commands exiting 0. Current code supports the reported gap. Thread resolution state: Not known yet; the review-comment response does not expose it. No new runtime reproduction was performed. |
| 3 | "`git add -f .env`, an arbitrary commit" are allowed | still true | `src/superclaude/hooks/scripts/launch-level-guard.sh:720` classifies commits, `:727` accepts the add subcommand without a forced-add or ignored-path check, and `:813` allows `COMMIT:FS`. This confirms the launch guard gap, not permission to bypass independent repository hooks or secret scanners. |
| 4 | "`git push origin HEAD:attacker-controlled-branch`" is allowed | still true | `src/superclaude/hooks/scripts/launch-level-guard.sh:739-745` accepts a plain origin push and checks its destination against protected names, without comparing it to the issue branch. `:813` allows `PUSH:FS`. `src/superclaude/hooks/scripts/launch-level-pre-push.sh:155-161,196` allows a well-formed push with no protected destination. |
| 5 | "Only main, master and integration are blocked" | still true | For otherwise accepted push forms, `src/superclaude/hooks/scripts/launch-level-guard.sh:743,819` refuses these three destinations at every level. The second-layer hook lists exactly those three full refs at `src/superclaude/hooks/scripts/launch-level-pre-push.sh:17` and refuses governed pushes to them at `:197-199`. Other command forms can also be refused; the issue's wording concerns destination restrictions. |
| 6 | "the branch recorded for its issue" and "the launch-level guard hook and its level records" | still true | `src/superclaude/cli/issue_pipeline/handoff.py:67-76,167-170` stores and validates the branch. However, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1664-1684` publishes only the level word, and `:1691-1694` passes only `args.level` to that function. The guard's push decision has no recorded-branch comparison. |
| 7 | "An issue with adversarial text could make a full-submit agent publish ignored local secrets or off-scope content" | still true | The reported forced-add and off-branch push match the missing controls in rows 3-6. This is a plausible exposure path, not evidence that a real secret was published. |
| 8 | "Keep the existing refusals for main, master and integration. Do not widen any other level." | still true | These remain valid preservation requirements. `src/superclaude/hooks/scripts/launch-level-guard.sh:815-819` still refuses commits and pushes at the lower levels and protected destinations at every level. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1136 | feat(closeout): refuse token-shaped strings in the closeout text gate (issue 802) | No overlap. Its changed files comprise closeout settle scripts, done-check and settle references, plugin copies, `tests/skills/test_closeout_protocol.py`, and task/review evidence listed in scout.md. | The closeout text gate is separate from git staging and push restrictions. It fixes neither bypass. |

The scout's two post-creation integration commits, `27e91dc2d3e70d3da4e1c62e165f54983313793e` and `08044ed1b7e6704febada3142c7d9ea35f63d4e0`, concern #1136 and its closeout test, not these guard paths. The issue's acceptance criteria remain unmet. Answering and resolving the Codex thread remains a follow-up; its current resolution state was not verified.

Inspection used Git reference reads, Grep and Read because codegraph and Augment tools were unavailable in this worker. No source edits, test runs, staging, commits or pushes were performed.

<!-- sc:issue:accuracy-check -->
