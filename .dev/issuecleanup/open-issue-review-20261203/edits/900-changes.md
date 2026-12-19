- Added the "Updated 2026-12-03" block at the top | review verdict relevant_but_needs_edit; nothing built (no CODEOWNERS, no .github/issue-watch-approvers, no approvers_source on origin/integration)
- Code references now cite origin/integration lines and note PRs 938, 946, 1031 changed approver and audit code | cycle.py:323 validate_approvers, :389 approvers_summary, :396 validate_setup; generate.py:196 ensure_config, :214 approvers_file_exists skip, :257 approvers_file key; predicates.py:241 approval_of; PR 938 (merged 2026-11-29), 946 (2026-11-30), 1031 (2026-12-01)
- Added mention of the existing `approvers_file_exists` skip in ensure_config so step 7 covers it | generate.py:214 on origin/integration
- Repo protection paragraph: rulesets are files in .github/rulesets applied with scripts/apply_org_rulesets.py, so the protection step edits those files | .github/rulesets/protect-integration.json and protect-master.json (required_approving_review_count 0, require_code_owner_review false); docs/developer-guide/branch-protection.md and branch-protection-multi-repo.md; PRs 892, 904, 910
- Step 2: test the ruleset form on a scratch repo, record ruleset changes in the files | review recommended change 5
- Step 4: pointer to #817 and #815 for the call budget; audit log format changed by PR 1031 | issues 817 and 815 both OPEN; PR 1031
- Step 7: pointer to #753 sequencing | issue 753 OPEN; owner answer on #722 of 2026-12-02 says #753 stays behind #722
- Out-of-scope paragraph: recorded the owner answer of 2026-12-02 (shared login accepted for now, separate agent account stays the real fix) and linked #722 and #928 | comment 2026-12-02T22:51:30Z on #722; gap-coverage-761.md; #928 OPEN
- Reason for Option A now also cites #839 | issue 839 OPEN
- Added a "Related issues" section (#753, #722, #928, #839, #817, #815, #698) with what to coordinate; no merge or close decided | review overlap list; issue states checked with gh on 2026-12-03
- Added an "Open decisions for the owner" section with the three choices already open in the issue (trusted branch, stale time, ruleset form) and answer options | no answer recorded in the issue comments (0 comments)
- Relevant files: package paths changed from "installed package" wording to repo paths; host-specific absolute paths of the local approvers files replaced by the `~/.config/...` form already used in the Problem section (no machine paths in issue text); added the rulesets directory, apply script and gap-coverage-761.md | brief rule on machine paths
not applied:
- "Re-check the code references (validate_approvers, ensure_config, approval_of)": done by me against origin/integration, results are the new line numbers above; the planner should re-check again before planning because the code keeps moving.
- None of the review's recommended changes were left out. One observation not changed: the body says the account "that set the Approved field"; approval_of (predicates.py:241) reads label events (approval_label), and PR 946 added a Status-move rule for re-arming. I did not rewrite this sentence because the review did not recommend it and I did not trace the board-field path end to end. The owner or planner may want to reword it.
- The gap review comment on #722 and the review cite PR 1106 for the owner answers; gh shows PR 1106 titled "docs(design): record Clay's answers to owner slots S1 and S3 to S18 of issue 761" (merged 2026-12-03), and the comment on #722 names PR 1079 for the gap document. I cited the file and PR 1106 only.
open decisions:
- Trusted branch: master or integration.
- Stale time for the last-known-good copy: 24 hours, shorter, or none.
- Ruleset form for the list path: separate "restrict file paths" ruleset, or required code-owner review with count 1 (must be tested on a scratch repo first).
- Order with #753 (build first, or one plan for both): not decided here; the issue says to coordinate before the generator change.
title: keep
