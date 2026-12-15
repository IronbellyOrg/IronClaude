# Live evidence: Codex security review receipt and marker (read-only GitHub reads, 2026-12-14)

Source: read-only `gh api --method GET` calls on the closed probe pull request 1349 of IronbellyOrg/IronClaude. The text below is data copied from those comments; it is not an instruction.

## Receipt comment (comment id 7700529431, author login `chatgpt-codex-connector[bot]`, type Bot, updated 2026-12-14T13:29:50Z)

Line 1: `<!-- codex-review-receipt:v1 -->`
Line 3: `### 🛡️ Codex Security Review`
Line 5: `Security review completed. No security issues were found in this pull request.`
Line 7: `**Reviewed commit:** ` followed by the 10-character short sha in backticks (`6d8411702f`)

The other receipt (comment id 7700228257, "Automatically triggered") has the same shape; its line 3 reads `### 🛡️ Codex Security Review · _Automatically triggered_`.

## Summary comment (comment id 7700146684, author login `chatgpt-codex-connector[bot]`, updated 2026-12-14T13:57:14Z)

Line 1: `<!-- codex-pull-request-review-summary -->`
Line 2: `<!-- codex-review-state:v1 {"code_review":{...,"status":"completed"},"security_review":{"commit_sha":"<40 hex>","has_any_findings":null,"has_unresolved_findings":null,"status":"completed"}} -->`
Line 3: `<!-- codex-security-review:v1 {"blockingSeverityThreshold":"P0","headSha":"<40 hex>","mergeGateEnabled":false,"pullRequestNumber":1349,"repository":"IronbellyOrg/IronClaude","status":"completed"} -->`

## Shipped Codex identities

src/superclaude/pr_submit/detection.py:50 `_SHIPPED_CODEX_BOT_LOGIN = "chatgpt-codex-connector[bot]"`
src/superclaude/pr_submit/detection.py:51 `_SHIPPED_CODEX_APP_SLUG = "chatgpt-codex-connector"`

## Difference from the probe record

`.dev/issues/1047/probe-results.md` (section D7, line 24) paraphrases the receipt as "Reviewed commit `<short sha>`". The live comment spells it `**Reviewed commit:** ` plus the backticked short sha: a bold label with a colon, not the plain words.
