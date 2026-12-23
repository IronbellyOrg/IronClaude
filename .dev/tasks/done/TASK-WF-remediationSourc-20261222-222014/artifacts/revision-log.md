# Revision 3 log

- old package: TASK-WF-remediationSourc-20261222-214955
- new package: TASK-WF-remediationSourc-20261222-222014
- old plan sha256: a13fce797c64a063157da8b09b0a3e733a28965d3e63a3c9d302e163d01a6b69
- review report: .dev/issues/1622/coordinator-plan-findings.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 0, "note": 0}

## Fix map

## Fix map

```fixmap-v1
{"id": "C1", "action": "applied", "reason": "Task 8 body now makes the lookup call with the github.com login helper option on that one call; the header-comment sentence, the l2_remote_oids residual comment (hosts other than github.com), the Constraints residual bullet, the new test test_ls_remote_call_carries_the_github_login_helper_option, its acceptance bullet and the Task 10 CHANGELOG sentence were edited to match."}
{"id": "C2", "action": "applied", "reason": "Task 8 body now runs ls-remote --get-url before the lookup, refusing with L2-PATHS-UNKNOWN on status not 0 or a differing address; the once-per-push assertion counts only --refs calls, test_rewritten_push_url_is_refused with its fallback and an unrewritten-URL control were added, and the acceptance bullets and Task 10 CHANGELOG sentence were edited to match."}
```
