## Accuracy check for #789

**Verdict:** current

Checked against `origin/integration` at d06928211, and the pull requests merged since the issue was opened (194, list truncated: no).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "The coordinator already reads `claim-status` for every issue at every wake" | still true | `src/superclaude/core/WORKER-CONTRACT.md:453` (Wake order step 1 reads `claim-status`) |
| 2 | `claim_status.py` reports state, assignee and `edited_since_approval` | still true | `src/superclaude/cli/issue_pipeline/claim_status.py:66-68`, `:188-195` |
| 3 | "most of this test exists in `tests/issue_pipeline/test_claim_status.py`" (closed, reassigned, edited) | still true | `tests/issue_pipeline/test_claim_status.py:170` (closed), `:238` (reassigned), `:258` (edit after approval) |
| 4 | The reaction (report once to the person, stop sends and advances for an issue with a live worker) is missing | still true | `WORKER-CONTRACT.md:453`: a failed read stops that wake, but no sentence covers a successful read that shows closed, assignee other or edited for an issue with a live worker |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1167 | always accept maintainers and admins as approvers (issue 753) | claim_status.py, test_claim_status.py | Adds role-based approvers; the closed, assignee and edited fields are unchanged |
| #1165 | owner standing orders (issue 1154) | WORKER-CONTRACT.md | Adds the standing orders list; the Wake order sentence is still missing |
| #1156 | docs refresh (issue 774) | WORKER-CONTRACT.md | No change to the Wake order reaction |

<!-- sc:issue:accuracy-check -->
