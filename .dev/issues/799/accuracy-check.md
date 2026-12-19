## Accuracy check for #799

**Verdict:** current

Checked against `origin/integration` at `37d470350c999b97a150c8b50de76ebb981bbfe0`, and the pull requests merged since the issue was opened (171, list truncated: no). Verdict applies to the updated 2026-12-03 kept scope, not dropped work or superseded design background.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | “In the Not-done duty of `src/superclaude/core/WORKER-CONTRACT.md`” | still true | `src/superclaude/core/WORKER-CONTRACT.md:423` checks worktree existence and idle empty prompt, writes remaining criteria and prompts the same agent. |
| 2 | “same idle agent ... leaving the merged branch untouched” | still true as kept work; same-agent part already exists | The duty creates no Task and starts no worker. It does not yet instruct a fresh `issue-<N>-r<n>` branch or explicitly preserve the merged branch. |
| 3 | “also refuses when `git status --porcelain --untracked-files=no` shows tracked changes” | still true as missing work | The duty checks existence and idle prompt only. Integration search of the contract and tests finds neither that command nor the proposed branch clause. Untracked files alone must remain allowed. |
| 4 | “named `worktree_unusable` ... named `replan_failed`” | still true as missing work | Neither name nor `HANDBACK STOPPED` occurs in the integration contract or `tests/skills/test_worker_contract.py`. Existing failed checks only tell the person and send nothing. |
| 5 | “one line in the coordinator's run note and sent ... in chat ... no entry line, no GitHub write” | still true as acceptance requirement | The run note exists, but neither exact requested stop line is present. The coordinator does not run the re-plan: `replan_failed` describes the agent's failed/blocked result after its own workflow. |
| 6 | “one contract test ... pins both stop lines and the branch clause” | still true as missing work | Existing post-merge phrase/mutation tests pin the same-agent limits but have none of the new stop names or fresh-branch clause. |
| 7 | Historical “local files, not pushed” wording | changed background, outside kept build scope | The spec, decisions and all fourteen section files are tracked on origin/integration. Historical design does not override the updated block. The scout found no dedicated #799 implementation plan. |
| 8 | Comment links round-2 findings as part of PR #860 | still true for artifact | `.dev/issuecleanup/b/6/799/findings.md` is tracked at the checked revision; the comment adds no kept requirement. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1012 | Post-merge finish rule and worktrees route | `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` | Supplies the same-agent hand-back and unnamed failed check; does not implement #799 additions. |
| #1029 | Worker brief rules and closeout audit | `src/superclaude/skills/sc-closeout-protocol/refs/result.md`, `src/superclaude/skills/sc-closeout-protocol/templates/result.md` | Supplies closeout remaining-work data. Correction to scout: changed files do not include WORKER-CONTRACT.md. |
| #1017 | C9 handoff rules in the launch prompt | `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/core/WORKER-CONTRACT.md` | Brief has round context, not the requested fresh-branch rule. |
| #1125 | Approve amendment A5, open full-submit | `src/superclaude/cli/issue_pipeline/handoff.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` | A5 is approved and merged. The review's dormant-until-A5 description is stale; kept #799 work is still missing. |
| #1123 | Load Orca's orchestration guide at startup | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` | Startup only, not hand-back rounds. #1124 is open, not merged. |

The reduced scope remains current. Used integration-ref file reads, searches and read-only GitHub queries; Augment/codegraph MCP tools were unavailable. No tests or live hand-back ran.

<!-- sc:issue:accuracy-check -->
