# Research and validate a reviewer-first PR template

## Issue body

> **Updated 2026-12-03 after a relevance review.** Issues #921 and #923 are now closed as completed and #661 is merged, so step 1 now names the shipped issue-template changes (PRs #1032 and #1044) instead of treating them as pending. The current PR template content and the open state of draft #951 are recorded so the research starts from the right baseline. The original text is in the issue history.

## Goal
Make it easy for a reviewer to find what changed, what to review, and how the change was verified without reading a long implementation narrative first. In a pairing review of draft #951, the validator explanation drew attention away from evaluating the actual change. That is separate from #956, which tracks generated PRs omitting the existing checklist.

## Research and evaluation pipeline
1. Baseline the current .github/PULL_REQUEST_TEMPLATE.md and how humans and automated PR creation populate it. Issues #921 and #923 are closed as completed, and #661 is merged. The shipped issue-template changes are in PRs #1032 (three issue template tiers, rule 10 by tier, rewritten /sc:issue templates) and #1044 (follow-up template fixes), plus #661. Reuse useful wording, evidence conventions and complexity/scope decisions from them where they fit; distinguish what shipped from what was only proposed. Record that the current PR template (68 lines on integration) has a "Skill, command or agent changes (not available yet)" section and an `/sc:pr-submit --monitor 3` checklist line; every variant must keep or deliberately change them.
2. Compare several maintained public or internally approved PR templates. Link each source, identify what it helps a reviewer do, and separate useful ideas from conventions that do not fit this repository.
3. Brainstorm at least three concrete variants, including a minimal revision and a size-aware option. Keep required checklists, truthful test reporting, unverified or N/A cases, and non-closing references where work remains.
4. Render the incumbent and variants against the same real PRs: #951 (still an open draft; render it from its current body and say which version was used), a small fix, and a larger or multi-component change. Preserve the facts and evidence in every version. Compare time or steps to locate the change, relevant diff, verification and missing evidence, plus author effort and unnecessary text. Separate measured observations from judgments.
5. Post the baseline, rendered examples, comparison, tradeoffs and recommended exact template diff for review. Keep this issue claimable; no implementation, rollout or edits to old PRs until the recommendation is reviewed.

## Acceptance
A reviewer can locate change scope and validation quickly without losing evidence or checklist truth. The recommendation explains alignment or deliberate differences from the issue templates and how automated PRs would use it. Coordinate with #956 rather than duplicating its formatter fix.

## Related issues
- #956 (open): automated PR bodies omit the template checklist. It owns the formatter fix; this issue owns the template wording. Coordinate so the recommended diff and the formatter agree.
- #958 (open): mandatory PR-workflow enforcement versus direct CLI fallback. Related but different; the template's `/sc:pr-submit` checklist line touches it.

## Open decisions for the owner
- Should #958 be named in the acceptance text? Options: (a) keep it only under Related issues, (b) add it to the acceptance criteria.

## Comments

### Comment 1

### Relevancy scan 2026-12-16

**Still open; the baseline has changed.**

- The PR template on `integration` is now 72 lines, not 68 or 70: #1175 and #1255 added lines before 2026-12-09, and #1337 (merged 2026-12-13) added two launch-context and real-host checklist lines. It still pre-fills `Closes #`.
- #951, the PR the research renders, is merged (2026-12-10); its current body carries the template headings including Checklist.
- #956 is still open with no code, so the formatter side is unchanged.
- Not verified: the public template sources and measurements the research asks for; none has been posted on this issue.

---
_Posted by Claude Code for @ironbelly at their request: a read-only relevancy scan of this issue against merged pull requests and closed issues in IronClaude and Coder (2026-12-16). Claims were checked against the linked items; items marked "Not verified" were not._

<!-- sc:relevancy-scan:20261216 -->

### Comment 2

Open decisions for the owner
- no this issuenwas closed and is irrelevant

## Merged pull requests

- #1255 | State the review rule the new rulesets enforce | 2026-12-08T20:13:43Z | .github/PULL_REQUEST_TEMPLATE.md, docs/developer-guide/contributing-code.md
- #1202 | Raise the default Review Repair rounds | 2026-12-04T08:06:51Z | src/superclaude/commands/pr-submit.md, src/superclaude/pr_submit/fsm.py
- #1175 | Add ledger checklist line | 2026-12-03T22:39:32Z | .github/PULL_REQUEST_TEMPLATE.md

## Commits

- f10fd8e80 | .github/PULL_REQUEST_TEMPLATE.md
- eadb8e215 | .github/PULL_REQUEST_TEMPLATE.md
- 453f8592b | .github/PULL_REQUEST_TEMPLATE.md
- 387846836 | src/superclaude/commands/pr-submit.md, src/superclaude/pr_submit/fsm.py, src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
- 1a22ee509 | src/superclaude/commands/pr-submit.md, src/superclaude/pr_submit/fsm.py
- 3621637cc | src/superclaude/pr_submit/fsm.py
- 2852873e4 | src/superclaude/commands/pr-submit.md
- 351522d70 | src/superclaude/core/ISSUE-TIERS.md
- d5a99a088 | src/superclaude/core/ISSUE-TIERS.md
- 24a944a5b | docs/reference/complexity-framework.md
- c5857de52 | docs/reference/complexity-framework.md
