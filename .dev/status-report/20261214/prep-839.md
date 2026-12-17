# Prep report: issue 839, decision record revised to option C

Worktree: /home/coder/workspaces/worktrees/IronClaude/issue-839 (branch ironbelly/issue-839)
Document: /home/coder/workspaces/worktrees/IronClaude/issue-839/docs/developer-guide/private-repo-protection-decision.md
Commit (local only, nothing pushed): adc66a745 "docs(branch-protection): record owner decision C for private repositories (issue 839)"

## Diff

`git diff HEAD~1 --stat`: 1 file changed, 144 insertions, 11 deletions (only the one document). Nothing under .dev/tasks needed staging.

## What changed in the text

1. New revision block "Decision record rev 2" added after rev 1, following the page's own bounded-block convention. It has Status: confirmed, "Decision: C: accepted, decided by the owner on 2026-12-14", Route: fixed, Scope: all private repositories in the organization, Event: confirmation, Supersedes rev 1.
2. Option C stated plainly: private repositories get no branch protection or rules on the Free plan; nothing is bought, moved or applied.
3. Accepted risk stated: anyone with write access can push to main or merge without review; the project's process rules and the pull request tool are the only guard.
4. What stays: public repositories keep their rulesets (PR 1255, F11), any protection that already exists, the process rules.
5. Options A and B rows kept and marked "(not chosen)"; row C marked chosen.
6. People steps: Clay's money call (FU-3) and the upgrade click (FU-5) are marked "not needed for option C", as are the FU-1, FU-2, FU-6, FU-7, FU-8 rollout steps and questions Q-7 to Q-11 and Q-13. The story-owner confirmation was not a follow-up row; it sits in Q-1 and the Evidence line (see UNVERIFIED below). FU-4 (post the record) stays open.
7. New risks R-15 (the accepted risk) and R-16 (the decision goes stale). Risks that only concerned option A were dropped from rev 2.
8. Page intro rewritten: rev 1 is superseded by rev 2, neither is posted.

## The plan-review problems fixed (second review, .dev/reflect/pre-designSpec-20261211180225/REPORT.md)

The review listed four Medium findings; N-05 concerns only the test file, so it was left alone. The four that concern this document:

- N-01: the two ASSUMPTION clauses and "covers only the chosen repositories" were missing from option rows A and B. Restored (rev 1 and rev 2).
- N-02: old values in the refresh log carried no label form. Now "unverified, date unknown" (and "historical" for the old F2 count) for F2, F3, F6, F10 (rev 1 and rev 2).
- N-03: verifier of F1 and F6 named the executor where REQ-20 asks for the organization owner. Verifier now reads "organization owner's account, run by the executor", and one sentence says how REQ-20 is read (no billing page was read, so F3 count and F4 price stay unverified). Rev 1 and rev 2.
- N-04: a second revision block repeats the section headings and trips markdownlint rule MD024. Rev 2 sits between `markdownlint-disable MD024` and `enable` comments, and the intro says why. Checked: 7 MD024 errors without the comments, 0 with them.

I edited rev 1 in place for N-01 to N-03 because it is an unposted draft, not a posted comment. N-10 (owner wording of FU-8 and FU-9) was already correct in the merged page.

## Test results

- `make lint`: architecture check pass (0 errors, 5 warnings that existed before), ruff "All checks passed".
- Docs test that mentions the page: tests/docs/test_private_repo_protection_decision.py (the only test file naming it).
- `uv run pytest tests/docs/test_private_repo_protection_decision.py tests/org_rulesets/test_page.py tests/docs/test_branch_protection_rulesets.py -q`: 46 passed, 2 skipped (the skips are in the two other files, not in the new test). The decision test reads the latest block, so it ran against rev 2.
- markdownlint 0.38.0 (the pre-commit version, installed in a temp dir, removed afterwards) with the repo's .markdownlint.json: exit 0, no findings.

## UNVERIFIED and open

- Who the story owner is (Q-1): the owner's choice reached me only through the coordinator's message. The page says the handle is UNVERIFIED.
- Evidence: no #839 comment of the owner exists, so the evidence link REQ-15 asks for is missing. I set Status: confirmed because the task said to record the decision as decided; REQ-14 and REQ-15 say status stays proposed until the handle and a comment link exist. The Evidence line says UNVERIFIED. If you want the strict reading, change the Status to proposed and drop the Decision line until the owner comments.
- Revision 2 is not posted on #839; it is a page draft. FU-4 stays open and needs a named poster.
- Not re-read: F4 price, F5 review-tool claim, F9 Team claim, F11 (#702, #900, PR 1255), billing seat count. All keep their "unverified as of 2026-12-11" labels; no fact was refreshed for rev 2.
- Number of people with write access, which private repositories hold sensitive work, whether any private repository has any protection today, and whether every private repository follows the process rules: all marked UNVERIFIED in the page.
- Spending and Execution lines say "not needed for option C", which is outside the REQ-12 value set (pending, given, declined); the test accepts it.
