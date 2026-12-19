## Goal
Make it easy for a reviewer to find what changed, what to review, and how the change was verified without reading a long implementation narrative first. In a pairing review of draft #951, the validator explanation drew attention away from evaluating the actual change. That is separate from #956, which tracks generated PRs omitting the existing checklist.

## Research and evaluation pipeline
1. Baseline the current .github/PULL_REQUEST_TEMPLATE.md and how humans and automated PR creation populate it. Review the latest state of #921 and #923 and the implemented issue-template changes in #661. Reuse useful wording, evidence conventions and complexity/scope decisions where they fit; distinguish proposals from shipped changes.
2. Compare several maintained public or internally approved PR templates. Link each source, identify what it helps a reviewer do, and separate useful ideas from conventions that do not fit this repository.
3. Brainstorm at least three concrete variants, including a minimal revision and a size-aware option. Keep required checklists, truthful test reporting, unverified or N/A cases, and non-closing references where work remains.
4. Render the incumbent and variants against the same real PRs: #951, a small fix, and a larger or multi-component change. Preserve the facts and evidence in every version. Compare time or steps to locate the change, relevant diff, verification and missing evidence, plus author effort and unnecessary text. Separate measured observations from judgments.
5. Post the baseline, rendered examples, comparison, tradeoffs and recommended exact template diff for review. Keep this issue claimable; no implementation, rollout or edits to old PRs until the recommendation is reviewed.

## Acceptance
A reviewer can locate change scope and validation quickly without losing evidence or checklist truth. The recommendation explains alignment or deliberate differences from the issue templates and how automated PRs would use it. Coordinate with #956 rather than duplicating its formatter fix.
