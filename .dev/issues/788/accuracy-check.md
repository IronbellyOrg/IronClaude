## Accuracy check for #788

**Verdict:** current

Checked against `origin/integration` at d06928211, and the pull requests merged since the issue was opened (194, list truncated: no; the per-file relevance filter could not run because GitHub returned HTTP 504, so only the pull request the issue names was checked).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "The start path this item tests is already built by PR 968 (issue 949): handoff duty H1 to H10 in `src/superclaude/core/WORKER-CONTRACT.md`" | still true | src/superclaude/core/WORKER-CONTRACT.md:429-435 (H4 to H10) |
| 2 | "the adoption row in `src/superclaude/cli/issue_pipeline/approval_record.py`" with an uncertain state and never-retry | still true | src/superclaude/cli/issue_pipeline/approval_record.py:44 (`ADOPTION_STATES = ("reserved", "started", "uncertain")`), :240-252 (`uncertain-launch` refusal) |
| 3 | "the handoff record and by-dispatch pointer in `src/superclaude/cli/issue_pipeline/handoff.py`" | still true | src/superclaude/cli/issue_pipeline/handoff.py:523-549 (`DISPATCH_DIR = "by-dispatch"`) |
| 4 | "the uncertain path in `tests/issue_pipeline/test_approval_record.py`" | still true; it covers the adoption row alone, not the lost reply followed by a second wake across the handoff record and the by-dispatch pointer, which is what this issue adds | tests/issue_pipeline/test_approval_record.py:148 (`test_adoption_reserve_start_and_uncertain_paths`) |
| 5 | H8: "A reply that is lost or not ready: `adopt-mark --state uncertain`, then H9"; H9: "A start is never retried for an `uncertain` adoption row" | still true | src/superclaude/core/WORKER-CONTRACT.md:433-434 |
| 6 | Owner ruling 2026-12-03: the adoption row is the one record of an issue's start; no second store | still true (recorded on the issue, comment 7371507927) | issue #788 comments |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #968 | Start path for issue 949 | WORKER-CONTRACT.md, approval_record.py, handoff.py, test_approval_record.py | Built the code the fault test drives; the test itself is not built |

<!-- sc:issue:accuracy-check -->
